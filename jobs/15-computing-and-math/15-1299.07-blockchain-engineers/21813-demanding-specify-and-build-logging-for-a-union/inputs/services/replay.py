"""Run a recorded election through the desk and the relay.

    python3 replay.py ../rehearsal_tape.jsonl  [--out service.log]

The tape holds what browsers and staff sent, and how the chain treated each batch
transaction. The node and the signer are stand-ins; desk.py and relay.py are the real
thing. Takes under a minute. Standard library only.

If your logging has to be started, rolled over or closed, do it where main() sets up
and finishes.
"""
import argparse
import hashlib
import json
from datetime import datetime, timedelta

import common
from desk import Desk
from relay import Relay

SLOT = 12           # seconds per block
FINAL_LAG = 68      # finalized block trails the head by a bit over two epochs


class FakeSigner:
    def sign(self, tx):
        body = json.dumps(tx, sort_keys=True).encode()
        h = "0x" + hashlib.sha256(b"tx" + body).hexdigest()
        return "0x02f8" + body.hex(), h


class FakeNode:
    def __init__(self, clock, url, head0, t0, special, outages):
        self.clock, self.url, self.head0, self.t0 = clock, url, head0, t0
        self.special, self.outages = special, outages
        self.by_nonce = {}                  # nonce -> {"first":time, "hashes":[...], "calls":n}

    def _up(self):
        now = self.clock.now()
        if any(a <= now < b for a, b in self.outages):
            raise common.RpcError("429 compute units exceeded: POST %s" % self.url)

    def _head(self, at):
        return self.head0 + int((at - self.t0).total_seconds() // SLOT)

    def finalized_block(self):
        self._up()
        return self._head(self.clock.now()) - FINAL_LAG

    def send_raw(self, raw):
        self._up()
        tx = json.loads(bytes.fromhex(raw[6:]))
        h = "0x" + hashlib.sha256(b"tx" + bytes.fromhex(raw[6:])).hexdigest()
        case = self.special.get(tx["nonce"], {})
        st = self.by_nonce.setdefault(tx["nonce"], {"first": self.clock.now(), "hashes": [], "calls": 0, "tx": tx})
        st["calls"] += 1
        if st["calls"] == 1 and case.get("first_send") in ("timeout_landed", "timeout_lost"):
            if case["first_send"] == "timeout_landed":
                st["hashes"].append(h)
            else:
                st["first"] = None
            raise common.RpcTimeout("no answer in 10s: POST %s" % self.url)
        if h in st["hashes"]:
            raise common.RpcError("-32000 already known")
        if st["first"] is None:
            st["first"] = self.clock.now()
        st["hashes"].append(h)
        return h

    def tx_receipt(self, h):
        self._up()
        for nonce, st in self.by_nonce.items():
            if h in st["hashes"]:
                break
        else:
            return None
        case = self.special.get(nonce, {})
        winner = case.get("winning_attempt", 1)
        if len(st["hashes"]) < winner or st["hashes"][winner - 1] != h:
            return None
        delay = case.get("mined_after_s", 14 + int(h[2:4], 16) % 24)
        mined = st["first"] + timedelta(seconds=delay)
        now, fork = self.clock.now(), "a"
        if now < mined:
            return None
        if "dropped_after_s" in case:
            gone = mined + timedelta(seconds=case["dropped_after_s"])
            back = gone + timedelta(seconds=case["back_after_s"])
            if gone <= now < back:
                return None
            if now >= back:
                mined, fork = back, "b"
        number = self._head(mined)
        return {"transactionHash": h, "blockNumber": number, "status": 1,
                "blockHash": "0x" + hashlib.sha256(("%d%s" % (number, fork)).encode()).hexdigest(),
                "logs": [{"event": "BatchAnchored", "logIndex": int(h[4:6], 16),
                          "batchNo": st["tx"]["data"][1], "root": st["tx"]["data"][2],
                          "count": st["tx"]["data"][3]}]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tape")
    ap.add_argument("--out", default="service.log")
    args = ap.parse_args()

    cfg = common.load_config()
    meta, special, outages, events = None, {}, [], []
    with open(args.tape) as f:
        for line in f:
            r = json.loads(line)
            if r["src"] == "meta":
                meta = r
            elif r["src"] == "chain":
                if "outage" in r:
                    outages.append([datetime.fromisoformat(x) for x in r["outage"]])
                else:
                    special[r["nonce"]] = r
            else:
                r["at"] = datetime.fromisoformat(r["at"])
                events.append(r)
    events.sort(key=lambda r: r["at"])

    clock = common.clock
    start = datetime.fromisoformat(meta["start"])
    end = datetime.fromisoformat(meta["end"])
    clock.fixed = start

    out = open(args.out, "w")
    common.setup_logging(cfg["LOG_LEVEL"], out)

    key = meta["desk_key"]
    n = int(key["n"], 16)
    desk = Desk(cfg, clock, dict(meta["roll"]), (n, int(key["d"], 16)))
    node = FakeNode(clock, cfg["RPC_URL"], meta["head_block"], start, special, outages)
    relay = Relay(cfg, clock, node, FakeSigner(), (n, key["e"]), meta["first_nonce"])

    handlers = {"signin": desk.signin, "admin": desk.admin, "ballot": relay.submit}
    i, t = 0, start
    while t <= end:
        while i < len(events) and events[i]["at"] <= t:
            clock.fixed = events[i]["at"]
            handlers[events[i]["src"]](events[i])
            i += 1
        clock.fixed = t
        relay.tick()
        t += timedelta(seconds=15)

    out.close()
    print("polls closed, %d batches on chain" % len(relay.batches))


if __name__ == "__main__":
    main()
