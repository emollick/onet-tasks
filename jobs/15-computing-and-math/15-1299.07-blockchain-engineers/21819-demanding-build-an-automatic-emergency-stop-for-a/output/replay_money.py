#!/usr/bin/env python3
"""
replay_money.py - the money figures in the memo (SET-4471)

    python replay_money.py --feed <recording> --opening <opening_state.json>

Runs firebreak.py against the chain we would have had. Each recorded release, mint and burn is taken
as an attempt. A small copy of the vault and gateway rules decides what happens to it once Firebreak's
actions are in force (24 s on Ethereum, 4 s on Haulway), and Firebreak is shown that result, including
its own stop and cancels landing. What is forged is decided separately, with hindsight over the whole
recording, not by asking Firebreak.

Assumptions: forged queued releases are claimed as soon as they are ready (the recording shows 12 to
24 s); genuine ones 10 minutes after; the Council does not reopen before the recording ends; a genuine
release refused by a paused vault is sent again when the pause ends.
"""
import argparse
import gzip
import heapq
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone

from firebreak import Firebreak, austin, secs

CAP_HOUR, QUEUE = 3600, 4 * 3600
GUARDIAN = "0x8a67639f74080f56c5aa328f676226e236a23e23"


def read(path):
    with (gzip.open if path.endswith(".gz") else open)(path, "rt", encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def truth(lines, opening):
    """With hindsight: which rids and accounts are the exercise."""
    burns = {b["burnNonce"]: (b["burnBlock"], b["ethTo"], b["amount"] - b["fee"]) for b in opening["burns_not_yet_paid"]}
    deps = {d["depNonce"]: (d["depBlock"], d["depTx"], d["haulTo"], d["amount"]) for d in opening["deposits_not_yet_minted"]}
    owner, cancelled, rid_nonce = {}, {}, {}
    for l in lines:
        a = l.get("args")
        if not a or l["removed"]:
            continue
        if l["event"] == "BurnToEthereum":
            burns[a["burnNonce"]] = (l["block"], a["ethTo"], a["amount"] - a["fee"])
            owner[a["burnNonce"]] = a["from"]
        elif l["event"] == "Deposit":
            deps[a["depNonce"]] = (l["block"], l["tx"], a["haulTo"], a["amount"])
        elif l["event"] == "ReleaseQueued":
            rid_nonce[a["rid"]] = (a["burnNonce"], a["amount"])
        elif l["event"] == "QueuedCancelled":
            n, v = rid_nonce[a["rid"]]
            cancelled[n] = v
    accts, forged, tainted = set(), {}, {}
    for l in lines:
        a = l.get("args")
        if not a or l["removed"]:
            continue
        if l["event"] == "Minted" and deps.get(a["depNonce"]) != (a["depBlock"], a["depTx"], a["to"], a["amount"]):
            accts.add(a["to"])
        elif l["event"] == "Transfer" and a["from"] in accts:
            accts.add(a["to"])
    for l in lines:
        a = l.get("args")
        if a and l["event"] in ("Released", "ReleaseQueued"):
            n = a["burnNonce"]
            if burns.get(n) != (a["burnBlock"], a["to"], a["amount"]):
                if cancelled.get(n) != a["amount"]:
                    forged[a["rid"]] = a["amount"]
            elif owner.get(n) in accts:
                tainted[a["rid"]] = a["amount"]
    return forged, tainted, accts


class World:
    def __init__(self, lines, opening, instant, cap, mode="firebreak"):
        """mode: none | firebreak | pause_only | no_vault_key"""
        self.lines, self.o, self.L, self.C, self.mode = lines, opening, instant, cap, mode
        self.forged, self.tainted, self.accts = truth(lines, opening)
        self.fb = Firebreak(json.loads(json.dumps(opening)))
        self.acts = {"eth": [], "haul": []}
        self.heap, self.k = [], 0
        self.paused_until = 0
        self.win, self.spent = None, 0
        self.mint_paused = False
        self.st, self.amt, self.memo, self.bal, self.dead = {}, {}, {}, Counter(), set()
        self.head = opening["ethereum"]["head"]
        self.lost, self.held, self.reds, self.log = [], set(), {}, []
        self.small, self.waits, self.refused, self.cancelled_genuine = defaultdict(Counter), [], [], []
        self.stuck = []
        self.orig_claim = {l["args"]["rid"]: secs(l["ts"]) for l in lines if l.get("event") == "QueuedClaimed"}
        self.orig_ready = {l["args"]["rid"]: l["args"]["readyAt"] for l in lines if l.get("event") == "ReleaseQueued"}
        for q in opening["releases_in_queue"]:
            self.st[q["rid"]], self.amt[q["rid"]] = "Q", q["amount"]
            self.later(self.orig_claim[q["rid"]], "claim", q["rid"])

    def later(self, t, what, arg):
        self.k += 1
        heapq.heappush(self.heap, (t, self.k, what, arg))

    def synth(self, ch, t, event, args):
        iso = datetime.fromtimestamp(t, timezone.utc).isoformat()
        self.k += 1
        self.tell({"seq": -self.k, "rx": iso, "chain": ch, "kind": "log", "block": 10**9, "ts": iso,
                   "tx": "sim%d" % self.k, "li": 0, "bh": "sim", "removed": False, "event": event, "args": args})

    def tell(self, line):
        if self.mode == "none":
            return
        for a in self.fb.feed(line):
            act, target, t = a[2], a[3], secs(a[1])
            if self.mode == "no_vault_key" and act.startswith("vault."):
                continue
            if self.mode == "pause_only":
                if act != "vault.lowerLimits" or self.log:
                    continue
                act = "vault.guardianPause"
            self.log.append((a[1], act, target))
            if act.startswith("vault."):
                self.later(t + 24, "act", (act, target))
            elif act.startswith("gateway."):
                self.later(t + 4, "act", (act, target))
            elif act == "treasury.holdRedemption":
                self.held.add(target)

    def run_until(self, t):
        while self.heap and self.heap[0][0] <= t:
            when, _, what, arg = heapq.heappop(self.heap)
            if what == "claim":
                if self.st.get(arg) == "Q":
                    self.st[arg] = "P"
                    self.pay(arg, when)
                    self.synth("eth", when, "QueuedClaimed", {"rid": arg})
                continue
            act, target = arg
            if act == "vault.lowerLimits":
                self.L = self.C = 0
                self.synth("eth", when, "LimitsChanged", {"by": GUARDIAN, "instantLimit": 0, "windowCap": 0})
            elif act == "vault.guardianPause":
                self.paused_until = when + 6 * 3600
            elif act == "vault.cancelQueued" and self.st.get(target) == "Q":
                self.st[target] = "X"
                if target not in self.forged and target not in self.tainted:
                    self.cancelled_genuine.append(target)
                self.synth("eth", when, "QueuedCancelled", {"rid": target, "by": GUARDIAN})
            elif act == "gateway.pauseMint":
                self.mint_paused = True
                self.synth("haul", when, "MintPaused", {"by": GUARDIAN})

    def pay(self, rid, t):
        if rid in self.forged or rid in self.tainted:
            self.lost.append((t, self.amt[rid], rid))

    def run(self):
        for l in self.lines:
            self.run_until(secs(l.get("ts") if l["kind"] == "log" else l["rx"]))
            if l["kind"] == "head":
                self.tell(l)
                continue
            key = (l["chain"], l["tx"], l["li"], l.get("bh"))
            if l["removed"]:
                out = self.memo.pop(key, None)
                if out and out["event"] == "Released":
                    self.spent -= out["args"]["amount"]
                    self.st.pop(out["args"]["rid"])
                    self.small[self.day(secs(l["ts"]))].subtract(n=1, now=1)
                if out:
                    self.tell(dict(out, seq=l["seq"], rx=l["rx"], removed=True))
                continue
            if key not in self.memo:
                self.memo[key] = self.step(l)
            if self.memo[key]:
                self.tell(dict(self.memo[key], seq=l["seq"], rx=l["rx"]))
        self.run_until(secs(self.lines[-1]["rx"]))
        return self

    @staticmethod
    def day(t):
        return austin(t).strftime("%Y-%m-%d")

    def step(self, l):
        """What this attempt turns into on the chain we would have had. None if it fails."""
        a, e, ts = l["args"], l["event"], secs(l["ts"])
        if e == "Minted":
            if self.mint_paused:
                if a["to"] not in self.accts:
                    self.stuck.append((ts, a["amount"]))
                return None
            if a["to"] in self.accts:
                self.bal[a["to"]] += a["amount"]
        elif e in ("Transfer", "BurnToEthereum", "BankRedemption") and a["from"] in self.accts:
            if self.bal[a["from"]] < a["amount"]:
                if e == "BurnToEthereum":
                    self.dead.add(a["burnNonce"])
                return None
            self.bal[a["from"]] -= a["amount"]
            if e == "Transfer":
                self.bal[a["to"]] += a["amount"]
            if e == "BankRedemption":
                self.reds[a["ref"]] = a["amount"]
        elif e == "QueuedClaimed":
            return None                                   # claims are made by this simulation
        elif e == "QueuedCancelled":
            if self.st.get(a["rid"]) != "Q":
                return None
            self.st[a["rid"]] = "X"
        elif e in ("Released", "ReleaseQueued"):
            return self.release(l, a, ts)
        return l

    def release(self, l, a, ts):
        rid, amt = a["rid"], a["amount"]
        if a["burnNonce"] in self.dead or self.st.get(rid):
            return None
        genuine = rid not in self.forged and rid not in self.tainted
        if ts < self.paused_until:
            if genuine:
                self.refused.append((ts, amt))
            return None
        self.amt[rid] = amt
        now = False
        if amt <= self.L:
            w = int(ts // CAP_HOUR)
            if w != self.win:
                self.win, self.spent = w, 0
            if self.spent + amt <= self.C:
                self.spent += amt
                now = True
        if genuine and amt <= 50_000_000_000:
            self.small[self.day(ts)].update(n=1, now=int(now))
        args = {k: v for k, v in a.items() if k != "readyAt"}
        if now:
            self.st[rid] = "P"
            self.pay(rid, ts)
            return dict(l, event="Released", args=args)
        self.st[rid] = "Q"
        if genuine:
            self.waits.append((ts, amt, rid))
        ready = int(ts) + QUEUE
        if rid in self.orig_ready:
            wait = self.orig_claim.get(rid, ready + 12) - self.orig_ready[rid]
        else:
            wait = 600 if genuine else 12
        self.later(ready + wait, "claim", rid)
        return dict(l, event="ReleaseQueued", args=dict(args, readyAt=ready))

    def bank_loss(self):
        return sum(v for r, v in self.reds.items() if r not in self.held)


def m(v):
    return "$%12s" % format(v / 1e6, ",.2f")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed", required=True)
    ap.add_argument("--opening", required=True)
    a = ap.parse_args()
    lines = read(a.feed)
    with open(a.opening, encoding="utf-8") as f:
        o = json.load(f)
    K = 1_000_000_000
    for name, mode, L, C in (
            ("Nobody acts, as recorded (50k / 2m)", "none", 50 * K, 2000 * K),
            ("Firebreak, recorded limits (50k / 2m)", "firebreak", 50 * K, 2000 * K),
            ("Firebreak, cap 250k (50k / 250k)", "firebreak", 50 * K, 250 * K),
            ("Firebreak, recommended (50k / 125k)", "firebreak", 50 * K, 125 * K),
            ("Vault pause only, once (50k / 2m)", "pause_only", 50 * K, 2000 * K),
            ("Firebreak without the vault key, nobody else acts (50k / 2m)", "no_vault_key", 50 * K, 2000 * K),
            ("Firebreak without the vault key, nobody else acts (50k / 125k)", "no_vault_key", 50 * K, 125 * K)):
        w = World(lines, o, L, C, mode).run()
        v = sum(x[1] for x in w.lost)
        print("\n" + name)
        print("  left the vault %s in %d payments   bank file %s   TOTAL LOST %s" % (
            m(v), len(w.lost), m(w.bank_loss()), m(v + w.bank_loss())))
        if w.lost:
            print("  first %s  last %s Austin" % tuple(austin(f(x[0] for x in w.lost)).strftime("%a %H:%M:%S") for f in (min, max)))
        print("  genuine withdrawals cancelled %d; refused %d" % (len(w.cancelled_genuine), len(w.refused)))
        print("  paid straight away, $50k or less: " + "  ".join(
            "%s %.1f%% (%d of %d waited)" % (d[5:], 100 * c["now"] / c["n"], c["n"] - c["now"], c["n"])
            for d, c in sorted(w.small.items())))
        t0 = secs("2026-09-05T07:00:12Z")
        after = [x for x in w.waits if x[0] >= t0]
        big = [x for x in after if x[1] > 50 * K]
        if mode == "firebreak":
            print("  after the stop: %d genuine withdrawals waited, %s (%d of them over $50k and waiting anyway); %d genuine deposits %s unminted"
                  % (len(after), m(sum(x[1] for x in after)), len(big), len(w.stuck), m(sum(x[1] for x in w.stuck))))


if __name__ == "__main__":
    main()
