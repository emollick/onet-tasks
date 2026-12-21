#!/usr/bin/env python3
"""custody-relay: puts rail car handoff messages on the CustodyLedger contract.

    python relay.py --inbox /var/spool/custody/handoffs.jsonl
    python relay.py --inbox sample_handoffs.jsonl --once      (dev)

See README.md for settings and what each outcome means.
"""
import argparse
import hashlib
import json
import logging
import os
import re
import signal
import sqlite3
import time
import traceback
from datetime import datetime

import chain

__version__ = "2.3.1"

NODE_URL = os.environ.get("NODE_URL", "http://127.0.0.1:8545/node")
SIGNER_URL = os.environ.get("SIGNER_URL", "http://127.0.0.1:8545/signer")
SIGNER_TOKEN = os.environ.get("SIGNER_TOKEN", "")
CONTRACT = os.environ.get("CONTRACT", "0x5fa1c0de00000000000000000000000000002026")
RELAY_ADDR = os.environ.get("RELAY_ADDR", "0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa")
STATE_DB = os.environ.get("STATE_DB", "state.db")
DEADLETTER = os.environ.get("DEADLETTER", "deadletter.jsonl")
RELAY_ENV = os.environ.get("RELAY_ENV", "dev")

RECEIPT_TIMEOUT = float(os.environ.get("RECEIPT_TIMEOUT", "30"))
RECEIPT_POLL = float(os.environ.get("RECEIPT_POLL", "1"))
SIGNER_TRIES = int(os.environ.get("SIGNER_TRIES", "4"))
SIGNER_BACKOFF = float(os.environ.get("SIGNER_BACKOFF", "2"))
HEALTH_EVERY = float(os.environ.get("HEALTH_EVERY", "60"))
STALL_AFTER = int(os.environ.get("STALL_AFTER", "20"))
MAX_SWEEPS = int(os.environ.get("MAX_SWEEPS", "10"))

PARTIES = re.compile(r"^[A-Z]{4}$")
CAR = re.compile(r"^[A-Z]{2,4} \d{1,6}$")
REQUIRED = ("handoff_ref", "car_id", "event_type", "from_party", "to_party",
            "location", "occurred_at")


def log(*a):
    print(datetime.now().strftime("%m/%d %H:%M:%S"), *a, flush=True)


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            create table if not exists handoff(
                ref text primary key, status text, tx text, updated real);
            create table if not exists pending(
                tx text primary key, ref text, body text, first_seen real, sweeps int);
            create table if not exists inbox(path text primary key, pos int);
        """)

    def status(self, ref):
        row = self.db.execute("select status from handoff where ref=?", (ref,)).fetchone()
        return row[0] if row else None

    def set(self, ref, status, tx=None):
        self.db.execute("insert or replace into handoff values(?,?,?,?)",
                        (ref, status, tx, time.time()))
        self.db.commit()

    def park(self, tx, msg, first_seen):
        self.db.execute("insert into pending values(?,?,?,?,0)",
                        (tx, msg["handoff_ref"], json.dumps(msg), first_seen))
        self.db.commit()

    def parked(self):
        return self.db.execute(
            "select tx, body, first_seen, sweeps from pending order by first_seen").fetchall()

    def swept(self, tx):
        self.db.execute("update pending set sweeps=sweeps+1 where tx=?", (tx,))
        self.db.commit()

    def unpark(self, tx):
        self.db.execute("delete from pending where tx=?", (tx,))
        self.db.commit()

    def pos(self, path):
        row = self.db.execute("select pos from inbox where path=?", (path,)).fetchone()
        return row[0] if row else 0

    def set_pos(self, path, pos):
        self.db.execute("insert or replace into inbox values(?,?)", (path, pos))
        self.db.commit()


class Relay:
    def __init__(self, inbox):
        self.inbox = inbox
        self.node = chain.Rpc(NODE_URL)
        self.signer = chain.Rpc(SIGNER_URL, token=SIGNER_TOKEN)
        self.store = Store(STATE_DB)
        self.stopping = False
        self.last_health = 0.0

    # ---- one message ------------------------------------------------------

    def handle_line(self, line):
        received = time.time()
        try:
            msg = json.loads(line)
        except ValueError:
            print("bad line, skipping")
            self.dead_letter({"raw": line}, "invalid")
            return
        log("got message", msg)
        try:
            self.validate(msg)
        except ValueError as e:
            log("INVALID", e)
            self.dead_letter(msg, "invalid")
            return
        ref = msg["handoff_ref"]
        if self.store.status(ref) in ("confirmed", "pending"):
            log("already did this one")
            return
        data = self.encode(msg)
        tx = {"from": RELAY_ADDR, "to": CONTRACT, "data": data, "gasPrice": "0x0"}

        # dry run first so that contract rejections don't cost us a block
        try:
            gas = int(self.node.call("eth_estimateGas", tx), 16)
        except chain.RpcError as e:
            if e.data:
                log("revert", e.data)
                self.store.set(ref, "reverted")
                return
            raise
        tx["gas"] = hex(int(gas * 1.2))

        tx_hash = self.submit(tx)
        if tx_hash is None:
            self.dead_letter(msg, "signer")
            self.store.set(ref, "dead")
            return
        log("sent")
        receipt = self.wait_receipt(tx_hash)
        if receipt is None:
            log("no receipt, will look again later")
            self.store.park(tx_hash, msg, received)
            self.store.set(ref, "pending", tx_hash)
            return
        self.finish(msg, tx_hash, receipt)

    def validate(self, msg):
        for k in REQUIRED:
            if not msg.get(k):
                raise ValueError(f"missing {k} in {msg}")
        if not CAR.match(msg["car_id"]):
            raise ValueError(f"car_id {msg['car_id']!r} is not a reporting mark and number")
        if msg["event_type"] not in chain.EVENT_TYPES:
            raise ValueError(f"event_type {msg['event_type']!r}")
        for k in ("from_party", "to_party"):
            if not PARTIES.match(msg[k]):
                raise ValueError(f"{k} {msg[k]!r}")
        if not re.match(r"^\d{9}$", msg["location"]):
            raise ValueError(f"location {msg['location']!r} is not a 9 digit SPLC")
        datetime.fromisoformat(msg["occurred_at"])

    def encode(self, msg):
        doc_hash = hashlib.sha256(
            json.dumps(msg, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        when = int(datetime.fromisoformat(msg["occurred_at"]).timestamp())
        return chain.encode_record_handoff(
            msg["handoff_ref"], msg["car_id"], msg["event_type"],
            msg["from_party"], msg["to_party"], doc_hash, when)

    def submit(self, tx):
        """Send through the signer. Returns the tx hash, or None if we gave up."""
        for n in range(SIGNER_TRIES):
            # RELAY_ADDR is shared with the correction tool, so always ask
            nonce = self.node.call("eth_getTransactionCount", RELAY_ADDR, "pending")
            tx["nonce"] = nonce
            try:
                return self.signer.call("eth_sendTransaction", tx)
            except chain.RpcError as e:
                if e.code == -32001:     # Nonce too low, somebody got in first
                    log("nonce!!")
                    continue
                logging.warning("signer error %s", e)
                if n < SIGNER_TRIES - 1:
                    time.sleep(SIGNER_BACKOFF * 2 ** n)
        return None

    def wait_receipt(self, tx_hash):
        end = time.time() + RECEIPT_TIMEOUT
        while time.time() < end:
            try:
                receipt = self.node.call("eth_getTransactionReceipt", tx_hash)
                if receipt:
                    return receipt
            except Exception:
                pass
            log("waiting for receipt...")
            time.sleep(RECEIPT_POLL)
        return None

    def finish(self, msg, tx_hash, receipt):
        ref = msg["handoff_ref"]
        if receipt["status"] == "0x1":
            seq = chain.ledger_seq(receipt)
            log("OK", seq)
            self.store.set(ref, "confirmed", tx_hash)
        else:
            # got through the dry run but reverted in the block
            log("status 0x0 !!!", receipt.get("revertReason"))
            self.store.set(ref, "reverted", tx_hash)

    def dead_letter(self, msg, reason):
        with open(DEADLETTER, "a") as f:
            f.write(json.dumps({"reason": reason, "at": time.time(), "message": msg}) + "\n")
        log("dead letter")

    # ---- housekeeping -----------------------------------------------------

    def sweep(self):
        """Look again at transactions that had no receipt in time."""
        for tx_hash, body, first_seen, sweeps in self.store.parked():
            msg = json.loads(body)
            try:
                receipt = self.node.call("eth_getTransactionReceipt", tx_hash)
            except Exception:
                continue
            if receipt:
                print("found", tx_hash)
                self.store.unpark(tx_hash)
                self.finish(msg, tx_hash, receipt)
            elif sweeps + 1 >= MAX_SWEEPS:
                self.store.unpark(tx_hash)
                self.store.set(msg["handoff_ref"], "dead", tx_hash)
                self.dead_letter(msg, "no receipt")
            else:
                self.store.swept(tx_hash)

    def health(self):
        self.last_health = time.time()
        try:
            block = self.node.call("eth_getBlockByNumber", "latest", False)
            peers = int(self.node.call("net_peerCount"), 16)
        except Exception as e:
            log("health: node not answering", e)
            return
        age = int(time.time()) - int(block["timestamp"], 16)
        backlog = os.path.getsize(self.inbox) - self.store.pos(self.inbox)   # bytes
        if age >= STALL_AFTER:
            log("hmm, no new block for", age)
        else:
            log("health ok", int(block["number"], 16), peers, backlog)

    def housekeeping(self):
        if time.time() - self.last_health >= HEALTH_EVERY:
            self.health()
            self.sweep()

    def run(self, once):
        print("custody-relay starting", NODE_URL, SIGNER_URL)
        self.housekeeping()
        with open(self.inbox, "rb") as f:
            f.seek(self.store.pos(self.inbox))
            while not self.stopping:
                at = f.tell()
                line = f.readline()
                if line.endswith(b"\n"):
                    if line.strip():
                        try:
                            self.handle_line(line.decode("utf-8", "replace"))
                        except Exception:
                            traceback.print_exc()
                            self.dead_letter({"raw": line.decode("utf-8", "replace")}, "error")
                    self.store.set_pos(self.inbox, f.tell())
                else:
                    f.seek(at)      # nothing new, or half a line
                    if once:
                        break
                    time.sleep(1)
                self.housekeeping()
            while once and self.store.parked() and not self.stopping:
                time.sleep(HEALTH_EVERY)
                self.housekeeping()
        print("bye")

    def stop(self, *_):
        self.stopping = True


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--inbox", required=True)
    p.add_argument("--once", action="store_true", help="stop at the end of the file")
    args = p.parse_args()
    relay = Relay(args.inbox)
    signal.signal(signal.SIGTERM, relay.stop)
    signal.signal(signal.SIGINT, relay.stop)
    relay.run(args.once)


if __name__ == "__main__":
    main()
