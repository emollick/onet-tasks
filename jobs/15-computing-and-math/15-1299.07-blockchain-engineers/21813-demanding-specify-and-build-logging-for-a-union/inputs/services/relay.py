"""Ballot relay. Takes sealed ballots, groups them, anchors each group on chain.

Contract (deployed, audited February, not ours to change this year):
    event BatchAnchored(bytes32 indexed electionId, uint256 indexed batchNo,
                        bytes32 root, uint256 count);
"""
import hashlib
import logging

from common import RpcError, RpcTimeout

log = logging.getLogger("relay")


def token_digest(token_hex, n):
    """Full-domain hash of the token, as the browser computes it before blinding."""
    size = (n.bit_length() + 7) // 8
    return int.from_bytes(hashlib.shake_256(bytes.fromhex(token_hex)).digest(size), "big") % n


def merkle_root(leaves):
    level = [bytes.fromhex(x) for x in leaves]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(b"\x01" + min(a, b) + max(a, b)).digest()
                 for a, b in zip(level[::2], level[1::2])]
    return level[0].hex()


class Batch:
    def __init__(self, no, nonce, receipts):
        self.no = no
        self.nonce = nonce
        self.receipts = receipts
        self.root = merkle_root(receipts)
        self.state = "unsent"               # unsent -> sent -> mined -> final
        self.fee = 2_000_000_000            # wei, maxFeePerGas
        self.attempts = []                  # tx hashes, oldest first
        self.sent_at = None
        self.block = None
        self.block_hash = None


class Relay:
    def __init__(self, cfg, clock, rpc, signer, desk_public_key, first_nonce):
        self.cfg = cfg
        self.clock = clock
        self.rpc = rpc
        self.signer = signer
        self.n, self.e = desk_public_key
        self.nonce = first_nonce
        self.spent = set()                  # relay.db: spent tokens, pending, batches
        self.pending = []
        self.oldest = None
        self.batches = []
        log.info("relay starting")
        log.debug("config %s", cfg)

    # ---- voters --------------------------------------------------------------

    def submit(self, req):
        """req: token, token_sig, ballot (sealed, hex), sid, ip, ua  ->  (status, body)"""
        log.debug("REQ ballot ip=%s sid=%s ua=%r", req["ip"], req["sid"], req["ua"])
        now = self.clock.now()
        minutes_over = (now - self.cfg["POLLS_CLOSE"]).total_seconds() / 60
        if now < self.cfg["POLLS_OPEN"] or minutes_over >= self.cfg["GRACE_MIN"]:
            return 403, {"error": "voting has ended"}

        token = req["token"]
        if pow(int(req["token_sig"], 16), self.e, self.n) != token_digest(token, self.n):
            log.warning("BALLOT BAD TOKEN sid=%s", req["sid"])
            return 403, {"error": "credential not recognised"}
        if token in self.spent:
            log.info("BALLOT DUP sid=%s", req["sid"])
            return 409, {"error": "credential already used"}

        receipt = hashlib.sha256(bytes.fromhex(req["ballot"])).hexdigest()
        self.spent.add(token)
        self.pending.append(receipt)
        if self.oldest is None:
            self.oldest = now
        log.info("BALLOT OK rcpt=%s sid=%s", receipt, req["sid"])
        return 200, {"receipt": receipt}

    # ---- every 15 seconds ----------------------------------------------------

    def tick(self):
        now = self.clock.now()
        log.debug("tick pending=%d", len(self.pending))
        if self.pending:
            waited = (now - self.oldest).total_seconds()
            if len(self.pending) >= self.cfg["MAX_BATCH"] or waited >= self.cfg["FLUSH_AFTER_S"]:
                self.flush()
        self.watch()

    def flush(self):
        # sorted, so a ballot's place in the batch says nothing about when it came in
        group = sorted(self.pending[:self.cfg["MAX_BATCH"]])
        self.pending = []
        self.oldest = None
        b = Batch(len(self.batches) + 1, self.nonce, group)
        self.nonce += 1
        self.batches.append(b)
        log.info("BATCH %d FLUSH n=%d root=%s", b.no, len(group), b.root)
        self.send(b)

    def send(self, b):
        raw, tx_hash = self.signer.sign({
            "chainId": self.cfg["CHAIN_ID"], "to": self.cfg["ANCHOR_CONTRACT"],
            "nonce": b.nonce, "maxFeePerGas": b.fee,
            "data": [self.cfg["ELECTION_ID"], b.no, b.root, len(b.receipts)]})
        if tx_hash not in b.attempts:
            b.attempts.append(tx_hash)
        try:
            log.debug("RPC eth_sendRawTransaction %s", raw)
            self.rpc.send_raw(raw)
        except RpcTimeout as e:
            log.error("BATCH %d FAILED %s", b.no, e)
            b.state = "unsent"              # next tick tries again
            return
        except RpcError as e:
            if "already known" not in str(e) and "nonce too low" not in str(e):
                log.error("BATCH %d FAILED %s", b.no, e)
                b.state = "unsent"
                return
        b.state = "sent"
        b.sent_at = self.clock.now()
        log.info("BATCH %d SENT tx=%s", b.no, tx_hash)

    def watch(self):
        """Follow every batch until the block that holds it is finalized."""
        waiting = [b for b in self.batches if b.state != "final"]
        if not waiting:
            return
        try:
            finalized = self.rpc.finalized_block()
            for b in waiting:
                if b.state == "unsent":
                    self.send(b)
                else:
                    self.follow(b, finalized)
        except (RpcError, RpcTimeout) as e:
            log.error("RPC ERR %s", e)

    def follow(self, b, finalized):
        receipt = None
        for h in b.attempts:
            receipt = self.rpc.tx_receipt(h)
            log.debug("RPC eth_getTransactionReceipt %s -> %s", h, "found" if receipt else "null")
            if receipt:
                break

        if receipt is None:
            if b.state == "mined":          # it was in a block and now it is not
                b.state = "sent"
                b.sent_at = self.clock.now()
                b.block = b.block_hash = None
            elif (self.clock.now() - b.sent_at).total_seconds() >= self.cfg["REPRICE_AFTER_S"]:
                b.fee = b.fee * 125 // 100  # same nonce, so only one of them can land
                self.send(b)
            return

        if b.state == "sent":
            b.state = "mined"
            b.block, b.block_hash = receipt["blockNumber"], receipt["blockHash"]
            log.info("BATCH %d CONFIRMED tx=%s", b.no, b.attempts[-1])
        if b.block <= finalized:
            b.state = "final"
