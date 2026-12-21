#!/usr/bin/env python3
"""Stand-in for Besu + Web3signer on a laptop. Not deployed anywhere.

    python devnode.py            listens on 127.0.0.1:8545, Ctrl-C to stop

/node answers like Besu, /signer like Web3signer. It keeps the CustodyLedger
rules in memory, makes a block every 0.25 s and misbehaves on purpose for a few
refs in sample_handoffs.jsonl (tables below) so you can see the unhappy paths.
Each request gets an access line on stderr like the ones from the proxy in
front of the real nodes: path, method, status, X-Correlation-ID (- if none).
All state is lost on exit, so restart it whenever you delete state.db.
"""
import hashlib
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import chain

BLOCK_SECS = 0.25
PARTIES = {"CCBL", "CCIN", "GNRR", "OVMD", "PTPL", "MRSL", "HWTS"}
HOLDS = {"CCHX 30552": 2}

SIGNER_503 = {"HO-260908-0011": 2, "HO-260908-0019": 4}   # this many 503s, then fine
NONCE_LOW = {"HO-260908-0014"}                            # once
STALL = {"HO-260908-0023": 4.0}                           # chain stops this long
DROPPED = {"HO-260908-0031"}                              # accepted, never mined
RACED = {"HO-260908-0027"}                                # someone else records it first
ESTIMATE_504 = {"HO-260908-0034"}                         # once
RECEIPT_504 = {"HO-260908-0008"}                          # once

lock = threading.RLock()
block = {"number": 4118200, "timestamp": int(time.time())}
stalled_until = 0.0
custody, last_at, recorded = {}, {}, set()
seq = 88410
nonce = 20977
pool, receipts, ref_of = [], {}, {}


def text(word):
    return bytes.fromhex(word).rstrip(b"\0").decode()


def decode(data):
    w = [data[10 + i * 64:74 + i * 64] for i in range(7)]
    return {"ref": text(w[0]), "car": text(w[1]), "type": int(w[2], 16),
            "from": text(w[3]), "to": text(w[4]), "at": int(w[6], 16)}


def check(h):
    """Revert data, or None if the contract would take it."""
    if h["ref"] in recorded:
        return "0x3619c041" + chain.b32(h["ref"])
    for p in (h["from"], h["to"]):
        if p not in PARTIES:
            return "0x2b80b566" + chain.b32(p)
    if h["car"] in HOLDS:
        return "0xe91f58a1" + chain.b32(h["car"]) + chain.uint(HOLDS[h["car"]])
    if custody.get(h["car"], h["from"]) != h["from"]:
        return "0x4a432741" + chain.b32(h["car"]) + chain.b32(custody[h["car"]])
    if h["at"] < last_at.get(h["car"], 0):
        return "0x3cb78b92" + chain.uint(last_at[h["car"]]) + chain.uint(h["at"])
    return None


def apply(h):
    global seq
    seq += 1
    recorded.add(h["ref"])
    custody[h["car"]] = h["to"]
    last_at[h["car"]] = h["at"]


def mine():
    while True:
        time.sleep(BLOCK_SECS)
        with lock:
            if time.time() < stalled_until:
                continue
            block["number"] += 1
            block["timestamp"] = int(time.time())
            for tx_hash, tx, h in pool:
                if h["ref"] in RACED:
                    RACED.discard(h["ref"])
                    apply(h)
                bad = check(h)
                r = {"transactionHash": tx_hash, "blockNumber": hex(block["number"]),
                     "transactionIndex": "0x0", "gasUsed": hex(31240 if bad else 128416),
                     "status": "0x0" if bad else "0x1", "logs": []}
                if bad:
                    r["revertReason"] = bad
                else:
                    apply(h)
                    r["logs"].append({
                        "address": tx["to"], "logIndex": "0x0",
                        "topics": [chain.TOPIC_HANDOFF_RECORDED, "0x" + chain.b32(h["ref"]),
                                   "0x" + chain.b32(h["car"])],
                        "data": "0x" + chain.uint(seq) + tx["from"][2:].rjust(64, "0")})
                receipts[tx_hash] = r
            pool.clear()


class Fail(Exception):
    pass


def node(method, params):
    if method == "eth_estimateGas":
        h = decode(params[0]["data"])
        if h["ref"] in ESTIMATE_504:
            ESTIMATE_504.discard(h["ref"])
            raise Fail(504)
        bad = check(h)
        if bad:
            return {"error": {"code": -32000, "message": "Execution reverted", "data": bad}}
        return {"result": hex(128416)}
    if method == "eth_getTransactionCount":
        return {"result": hex(nonce)}
    if method == "eth_getTransactionReceipt":
        ref = ref_of.get(params[0])
        if ref in RECEIPT_504:
            RECEIPT_504.discard(ref)
            raise Fail(504)
        return {"result": receipts.get(params[0])}
    if method == "eth_getBlockByNumber":
        return {"result": {"number": hex(block["number"]), "timestamp": hex(block["timestamp"])}}
    if method == "net_peerCount":
        return {"result": "0x5"}
    return {"error": {"code": -32601, "message": "Method not found"}}


def signer(method, params):
    global nonce, stalled_until
    tx = params[0]
    h = decode(tx["data"])
    if SIGNER_503.get(h["ref"], 0) > 0:
        SIGNER_503[h["ref"]] -= 1
        raise Fail(503)
    if h["ref"] in NONCE_LOW:
        NONCE_LOW.discard(h["ref"])
        nonce += 1
    if int(tx["nonce"], 16) < nonce:
        return {"error": {"code": -32001, "message": "Nonce too low"}}
    tx_hash = "0x" + hashlib.sha3_256((tx["data"] + tx["nonce"]).encode()).hexdigest()
    ref_of[tx_hash] = h["ref"]
    if h["ref"] in DROPPED:
        return {"result": tx_hash}
    if h["ref"] in STALL:
        stalled_until = time.time() + STALL.pop(h["ref"])
    nonce += 1
    pool.append((tx_hash, tx, h))
    return {"result": tx_hash}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        status = 200
        try:
            with lock:
                out = (signer if self.path == "/signer" else node)(req["method"], req["params"])
            out = {"jsonrpc": "2.0", "id": req["id"], **out}
        except Fail as f:
            status, out = f.args[0], {"message": "upstream unavailable"}
        body = json.dumps(out).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        corr = self.headers.get("X-Correlation-ID", "-")
        sys.stderr.write(f"{self.path} {req['method']} {status} {corr}\n")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    threading.Thread(target=mine, daemon=True).start()
    try:
        ThreadingHTTPServer(("127.0.0.1", 8545), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
