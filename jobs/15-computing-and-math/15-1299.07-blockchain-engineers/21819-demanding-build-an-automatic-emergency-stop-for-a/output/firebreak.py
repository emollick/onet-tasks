#!/usr/bin/env python3
"""
firebreak.py - automatic stop for the Haulway bridge (SET-4471)

    python firebreak.py --feed <file.jsonl | file.jsonl.gz | -> --opening <opening_state.json> --out <actions.csv>

Optional: --state <file>    checkpoint, written about once a minute and read back at start. Use it in
                            production so a restart carries on instead of starting from an old opening
                            state. Its age also tells you whether Firebreak is alive.
          --config <file>   JSON object overriding anything in DEFAULTS below.

THE TEST. Firebreak does not compare totals. It asks one question of every payment and every issue
of BRSD: which burn, or which deposit, is this for?
  * A vault release must match one burn on Haulway: nonce, block, payee, amount less fee, not paid before.
  * A mint must match one deposit on Ethereum: nonce, block, tx, payee, amount, not minted before.
  * A Council mint must match USDC sent straight to the vault, a deposit still waiting, or a
    cancelled withdrawal being put right.
"I have not seen it yet" is never enough to act on. The other chain's head line must first prove
the thing is not there. BRSD issued against nothing is followed from account to account, so that a
proper burn of forged money is caught too.

THE STOP, in the order sent.
  1. vault.lowerLimits(0,0)   Every new release waits four hours in the vault's queue. It does not
                              expire and is not rationed, and genuine withdrawals still get paid.
  2. vault.cancelQueued(rid)  Each forged or forged-money release, one by one. Genuine ones are left.
  3. gateway.pauseMint()      No new BRSD through the relayers.
  4. treasury.holdRedemption  Each bank redemption paid for with forged BRSD.
  5. page.oncall, page.council

NEVER SENT: brsd.pause(). It stops fuel, and only the 72-hour timelock can undo it.
NOT SENT: vault.guardianPause(). It stops nothing that lowerLimits(0,0) plus cancelQueued does not,
claimQueued() ignores it, it runs out after 6 hours, it cannot be repeated for 7 days, and it turns
genuine withdrawals away.

Python 3.10+, standard library only. The clock is the feed's own `rx`, never the machine's.
"""
import argparse
import csv
import gzip
import json
import os
import sys
from datetime import datetime, timedelta, timezone

DEFAULTS = {
    "council": "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50",
    "eth_delay_s": 24,          # rx to in force on Ethereum (interface note, section 5)
    "haul_delay_s": 4,          # same, Haulway
    "absent_after_s": 120,      # other chain is this far past the event and still shows nothing: it is not coming
    "feed_note_s": 180,         # chain behind by this much: note it
    "feed_page_s": 600,         # page on-call
    "feed_stop_s": 3000,        # 50 min blind: set limits to zero. Keeps any theft inside two clock-hour caps
    "confirm_s": 180,           # our stop should show up on chain by now
    "confirm_cancel_s": 600,    # our cancel should show up on chain by now
    "retry_s": 600,             # least time between repeats of the same stop
    "quiet_s": 1800,            # forged activity after this much quiet pages everyone again
    "taint_cancel_share": 0.5,  # cancel a withdrawal when at least this share of it is forged money
    "ach_check": "13:50",       # Austin. Hold anything still unproven before the 14:00 file
    "ach_file": "14:00",
    "keep_days": 3,             # how far back a resent line can be recognised
}
USD = 1_000_000


# --------------------------------------------------------------------------- small helpers

def secs(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()


def austin(t):
    """Austin local time. US rule written out so the image needs no tz database."""
    u = datetime.fromtimestamp(t, timezone.utc).replace(tzinfo=None)
    mar, nov = datetime(u.year, 3, 8), datetime(u.year, 11, 1)
    start = mar + timedelta(days=(6 - mar.weekday()) % 7, hours=8)      # 02:00 CST = 08:00 UTC
    end = nov + timedelta(days=(6 - nov.weekday()) % 7, hours=7)        # 02:00 CDT = 07:00 UTC
    return u - timedelta(hours=5 if start <= u < end else 6)


def hhmm(t):
    return austin(t).strftime("%a %H:%M")


def usd(v):
    return "${:,.2f}".format(v / USD)


def short(a):
    return a[:10] + ".." if a else "?"


# --------------------------------------------------------------------------- the engine

class Firebreak:
    """feed(line) -> list of (seq, rx, action, target, amount_usd, reason)"""

    INT_KEYED = ("burns", "deps", "voids")

    def __init__(self, opening, config=None):
        self.c = dict(DEFAULTS, **(config or {}))
        self.t0 = None                 # rx of the first line this process saw
        self.out = []
        self.line = None
        e, h, t = opening["ethereum"], opening["haulway"], secs(opening["as_of"])
        self.s = {
            "eth": {"n": e["head"], "fin": e["finalized"], "ts": t},
            "haul": {"n": h["head"], "fin": h["head"], "ts": t},
            "floor": {"eth": e["head"], "haul": h["head"]},   # older lines are already in the opening state
            "seen": {},                # log id -> [chain, block]
            "burns": {}, "last_burn": h["last_burn_nonce"],
            "deps": {}, "last_dep": e["last_deposit_nonce"],
            "xfers": [],               # USDC arrivals not yet tied to a deposit
            "direct": [],              # USDC sent straight to the vault, not yet used by a Council mint
            "queue": {},               # rid -> release waiting in the vault
            "pend_rel": {},            # releases we cannot judge yet
            "pend_mint": {},           # mints we cannot judge yet
            "voids": {},               # burn nonce -> genuine release that was cancelled
            "bad_rel": {},             # rid -> why
            "src": {},                 # unproven or forged issues of BRSD: id -> pending | bad
            "taint": {},               # account -> {issue id: amount}
            "reds": {},                # bank redemptions carrying unproven or forged money
            "stop": {"on": e["instantLimit"] == 0 or e["windowCap"] == 0, "sent": 0, "due": 0, "ok": True},
            "mint": {"on": bool(h["mintPaused"]), "sent": 0, "due": 0, "ok": True},
            "cancels": {},             # rid -> {sent, due, amount, tries}
            "asked": {},               # accounts we have asked Compliance to look at
            "last_bad": None, "said": {}, "lag": {"eth": 0, "haul": 0}, "ach_day": "",
        }
        s = self.s
        for b in opening["burns_not_yet_paid"]:
            s["burns"][b["burnNonce"]] = self._burn(b["burnBlock"], b)
        for d in opening["deposits_not_yet_minted"]:
            s["deps"][d["depNonce"]] = {"block": d["depBlock"], "tx": d["depTx"], "to": d["haulTo"],
                                        "amount": d["amount"], "bh": None, "mid": None}
        for q in opening["releases_in_queue"]:
            s["burns"][q["burnNonce"]] = {"block": q["burnBlock"], "to": q["to"], "net": q["amount"],
                                          "gross": q["amount"], "src": {}, "rid": q["rid"], "from": None}
            s["queue"][q["rid"]] = {"nonce": q["burnNonce"], "to": q["to"], "amount": q["amount"],
                                    "ready": secs(q["readyAt"]), "ok": True}

    # ---- checkpoint

    def dump(self):
        return json.dumps(self.s)

    def load(self, text):
        self.s = json.loads(text)
        for k in self.INT_KEYED:
            self.s[k] = {int(n): v for n, v in self.s[k].items()}

    # ---- output

    def emit(self, action, target="", amount=None, reason=""):
        self.out.append((self.line["seq"], self.line["rx"], action, target,
                         "" if amount is None else "%.2f" % (amount / USD), reason))

    def once(self, topic, every):
        """True if `topic` has not been said in the last `every` seconds."""
        last = self.s["said"].get(topic)
        if last is not None and self.now - last < every:
            return False
        self.s["said"][topic] = self.now
        return True

    # ---- entry point

    def feed(self, l):
        self.line, self.out, self.now = l, [], secs(l["rx"])
        if self.t0 is None:
            self.t0 = self.now
        s, ch = self.s, l["chain"]
        if l["kind"] == "head":
            h = s[ch]
            if l["number"] >= h["n"]:
                h["n"], h["ts"] = l["number"], secs(l["ts"])
            h["fin"] = max(h["fin"], l["finalized"])
        elif l["kind"] == "log" and self._fresh(l):
            f = getattr(self, "on_" + l["event"], None)
            if f:
                f(l, l["args"], secs(l["ts"]))
        self._judge_pending()
        if l["kind"] == "head":
            if ch == "eth":
                self._settle_xfers()
            self._confirm()
            self._prune()
        self._check_feeds()
        self._check_ach()
        self.out.sort(key=lambda x: x[2].startswith(("page.", "log.")))      # move money first, then tell people
        return self.out

    def _fresh(self, l):
        """Drop resent lines. Keep a `removed` line only if we acted on the original."""
        s, ch = self.s, l["chain"]
        key = "%s:%s:%s:%s" % (ch, l["tx"], l["li"], l.get("bh", ""))
        if l["removed"]:
            known = s["seen"].pop(key, None) is not None or l["block"] <= s["floor"][ch]
            s["floor"][ch] = min(s["floor"][ch], l["block"] - 1)
            return known
        if key in s["seen"] or l["block"] <= s["floor"][ch]:
            return False
        s["seen"][key] = [ch, l["block"]]
        return True

    # ---- Haulway events

    @staticmethod
    def _burn(block, a):
        return {"block": block, "to": a["ethTo"], "net": a["amount"] - a["fee"], "gross": a["amount"],
                "from": a["from"], "src": {}, "rid": None}

    def on_BurnToEthereum(self, l, a, ts):
        s, n = self.s, a["burnNonce"]
        if n > s["last_burn"] + 1:
            self.emit("log.alert", "burn nonces skipped", None,
                      "Haulway feed jumped from burn %d to %d. Lines may be missing." % (s["last_burn"], n))
        s["last_burn"] = max(s["last_burn"], n)
        b = s["burns"][n] = self._burn(l["block"], a)
        b["src"] = self._spend(a["from"], a["amount"])

    def on_Transfer(self, l, a, ts):
        for src, v in self._spend(a["from"], a["amount"]).items():
            self._credit(a["to"], src, v)
            self._ask_freeze()

    def on_BankRedemption(self, l, a, ts):
        src = self._spend(a["from"], a["amount"])
        if src:
            self.s["reds"][a["ref"]] = {"from": a["from"], "amount": a["amount"], "src": src, "held": False,
                                        "t": self.now}
            self._hold_bad()

    def on_Minted(self, l, a, ts):
        m = {"kind": "relayer", "nonce": a["depNonce"], "block": a["depBlock"], "tx": a["depTx"], "to": a["to"],
             "amount": a["amount"], "ts": ts, "signers": a["signers"]}
        self._new_mint("deposit %d / %s" % (a["depNonce"], l["tx"][:12]), m)

    def on_CouncilMint(self, l, a, ts):
        self._new_mint("Council mint %s / %s" % (a["ref"], l["tx"][:12]),
                       {"kind": "council", "ref": a["ref"], "to": a["to"], "amount": a["amount"], "ts": ts})

    def on_MintPaused(self, l, a, ts):
        self.s["mint"].update(on=True, ok=True)

    def on_MintResumed(self, l, a, ts):
        self.s["mint"].update(on=False, ok=True)

    # ---- Ethereum events

    def on_Deposit(self, l, a, ts):
        s, n = self.s, a["depNonce"]
        if l["removed"]:
            d = s["deps"].pop(n, None)
            if d and d["mid"]:         # minted, then its deposit vanished: judge that mint again
                m = d["mid_rec"]
                self._new_mint(d["mid"], m)
            return
        s["last_dep"] = max(s["last_dep"], n)
        s["deps"][n] = {"block": l["block"], "tx": l["tx"], "to": a["haulTo"], "amount": a["amount"],
                        "bh": l["bh"], "mid": None}

    def on_UsdcTransfer(self, l, a, ts):
        s = self.s
        if l["removed"]:
            for k in ("xfers", "direct"):
                s[k] = [x for x in s[k] if not (x["bh"] == l["bh"] and x["tx"] == l["tx"] and x["li"] == l["li"])]
            return
        s["xfers"].append({"tx": l["tx"], "bh": l["bh"], "li": l["li"], "v": a["value"], "block": l["block"]})

    def _settle_xfers(self):
        """Once a block is complete, USDC that no deposit explains was sent straight to the vault."""
        s, keep, used = self.s, [], set()
        if not s["xfers"]:
            return
        deps = {}
        for n, d in s["deps"].items():
            deps.setdefault((d["tx"], d["bh"], d["amount"]), []).append(n)
        for x in s["xfers"]:
            if x["block"] > s["eth"]["n"]:
                keep.append(x)
                continue
            hit = [n for n in deps.get((x["tx"], x["bh"], x["v"]), []) if n not in used]
            if hit:
                used.add(hit[0])
            else:
                s["direct"].append(x)
        s["xfers"] = keep

    def on_Released(self, l, a, ts):
        self._release(l, a, ts, None)

    def on_ReleaseQueued(self, l, a, ts):
        self._release(l, a, ts, a["readyAt"])

    def _release(self, l, a, ts, ready):
        s, rid = self.s, a["rid"]
        r = {"rid": rid, "nonce": a["burnNonce"], "block": a["burnBlock"], "to": a["to"], "amount": a["amount"],
             "ts": ts, "ready": ready, "signers": a["signers"]}
        if l["removed"]:
            s["pend_rel"].pop(rid, None)
            s["queue"].pop(rid, None)
            b = s["burns"].get(a["burnNonce"])
            if b and b["rid"] == rid:
                b["rid"] = None
            return
        if ready is not None:
            s["queue"][rid] = {"nonce": r["nonce"], "to": r["to"], "amount": r["amount"], "ready": ready, "ok": None}
        s["pend_rel"][rid] = r

    def on_QueuedClaimed(self, l, a, ts):
        s, rid = self.s, a["rid"]
        q = s["queue"].get(rid)
        if l["removed"]:
            return
        s["queue"].pop(rid, None)
        s["cancels"].pop(rid, None)
        if rid in s["bad_rel"]:
            amt = q["amount"] if q else None
            self.emit("log.alert", "forged release paid from queue", amt,
                      "Vault paid release %s from the queue although we cancelled it. %s" % (short(rid), s["bad_rel"][rid]))
            if self.once("claimed", self.c["retry_s"]):
                self.emit("page.council", "Forged release PAID from queue", amt,
                          "Our cancel did not land. Firebreak cannot stop the vault. Council must act by hand now.")
        elif q is None:
            self.emit("page.oncall", "unknown release paid from queue", None,
                      "Vault paid release %s, which we never saw go into the queue. Check the Ethereum feed." % rid)

    def on_QueuedCancelled(self, l, a, ts):
        s, rid = self.s, a["rid"]
        if l["removed"]:
            return
        q = s["queue"].pop(rid, None)
        s["cancels"].pop(rid, None)
        b = s["burns"].get(q["nonce"]) if q else None
        if b and b["rid"] == rid:      # it was for a real burn, so the carrier is still owed the money
            s["voids"][q["nonce"]] = {"amount": q["amount"], "gross": b["gross"], "block": b["block"],
                                      "council": a["by"] == self.c["council"] and rid not in s["bad_rel"]}

    def on_LimitsChanged(self, l, a, ts):
        if l["removed"]:
            return
        zero = a["instantLimit"] == 0 or a["windowCap"] == 0
        self.s["stop"].update(on=zero, ok=True)

    def on_RelayerSetChanged(self, l, a, ts):
        self.emit("log.alert", "relayer key changed", None,
                  "Relayer %s key on %s changed to %s. Match it to a change ticket. If there is none, call the Council."
                  % (a["index"], "the vault" if l["chain"] == "eth" else "the gateway", a["newKey"]))

    # ---- judging

    def _judge_pending(self):
        s = self.s
        for rid in list(s["pend_rel"]):
            r = s["pend_rel"][rid]
            verdict, why = self._judge_release(r)
            if verdict:
                del s["pend_rel"][rid]
                self._act_release(r, verdict, why)
        for mid in list(s["pend_mint"]):
            m = s["pend_mint"][mid]
            verdict, why = self._judge_mint(mid, m)
            if verdict:
                del s["pend_mint"][mid]
                self._act_mint(mid, m, verdict, why)

    def _judge_release(self, r):
        s, n = self.s, r["nonce"]
        b = s["burns"].get(n)
        if b and b["block"] == r["block"] and b["to"] == r["to"] and b["net"] == r["amount"]:
            return "ok", ""
        v = s["voids"].get(n)
        if b and v and v["council"] and v["amount"] == r["amount"]:      # a fresh release must differ in payee or block
            return "replacement", "Burn %d, %s. The Council cancelled the first release. This is a new one." % (n, usd(r["amount"]))
        if b:
            if b["rid"]:
                return "bad", "It quotes burn %d, which was already settled for %s to %s." % (n, usd(b["net"]), short(b["to"]))
            return "bad", "It quotes burn %d, but that burn is for %s to %s." % (n, usd(b["net"]), short(b["to"]))
        if n <= s["last_burn"]:
            return "bad", "It quotes burn %d, which has already been paid." % n
        h = s["haul"]
        if h["n"] >= r["block"] or h["ts"] >= r["ts"] + self.c["absent_after_s"]:
            return "bad", "It quotes burn %d. Haulway has no such burn (last is %d)." % (n, s["last_burn"])
        return None, ""

    def _judge_mint(self, mid, m):
        s, e = self.s, self.s["eth"]
        late = e["ts"] >= m["ts"] + self.c["absent_after_s"]
        if m["kind"] == "council":
            return self._judge_council_mint(mid, m, late)
        n, d = m["nonce"], s["deps"].get(m["nonce"])
        if d and (d["block"], d["tx"], d["to"], d["amount"]) == (m["block"], m["tx"], m["to"], m["amount"]) \
                and d["mid"] in (None, mid):
            d["mid"], d["mid_rec"] = mid, m
            return "ok", ""
        # Anything below is an accusation, so wait until a reorg cannot explain the difference.
        if d and (d["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d, which was %s for %s%s." % (
                n, usd(d["amount"]), short(d["to"]), " and already minted" if d["mid"] else "")
        if not d and n <= s["last_dep"] and (m["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d, which has already been minted." % n
        if not d and (m["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d. Ethereum has no such deposit (last is %d)." % (n, s["last_dep"])
        return None, ""

    def _judge_council_mint(self, mid, m, late):
        s = self.s
        for d in s["deps"].values():
            if d["mid"] is None and d["to"] == m["to"] and d["amount"] == m["amount"]:
                d["mid"], d["mid_rec"] = mid, m
                return "ok", ""
        for n, v in s["voids"].items():
            if m["amount"] in (v["amount"], v["gross"]):
                del s["voids"][n]
                return "ok", ""
        if sum(x["v"] for x in s["direct"]) >= m["amount"]:
            need = m["amount"]
            for x in s["direct"]:
                take = min(need, x["v"])
                x["v"] -= take
                need -= take
            s["direct"] = [x for x in s["direct"] if x["v"]]
            return "ok", ""
        if late:
            return "bad", "No USDC reached the vault for it."
        return None, ""

    # ---- acting

    def _act_release(self, r, verdict, why):
        s, rid, amt = self.s, r["rid"], r["amount"]
        if verdict == "replacement":
            b = s["burns"][r["nonce"]]
            b["rid"], b["to"] = rid, r["to"]
            del s["voids"][r["nonce"]]
            if rid in s["queue"]:
                s["queue"][rid]["ok"] = True
            when = "Pays at %s." % hhmm(r["ready"]) if r["ready"] else "Already paid."
            self.emit("page.oncall", "check changed payout address", amt,
                      "%s Payee is now %s. %s Confirm with the Council that they asked for it." % (why, short(r["to"]), when))
            return
        if verdict == "ok":
            b = s["burns"][r["nonce"]]
            b["rid"] = rid
            bad = sum(v for k, v in b["src"].items() if s["src"].get(k, {}).get("bad"))
            if not bad:
                if rid in s["queue"]:
                    s["queue"][rid]["ok"] = True
                return
            why = "Burn %d is real but %s of it is BRSD issued against nothing." % (r["nonce"], usd(bad))
            if bad < self.c["taint_cancel_share"] * b["gross"]:
                self._stop(why, r["ts"], not r["ready"])
                self.emit("page.council", "mixed withdrawal needs a decision", amt,
                          "%s Mostly genuine, so not cancelled. %s" % (
                              why, "It pays at %s unless you cancel %s." % (hhmm(r["ready"]), rid)
                              if r["ready"] else "Already paid: %s." % rid))
                return
        if rid in s["queue"]:
            s["queue"][rid]["ok"] = False
        first_bad = rid not in s["bad_rel"]
        s["bad_rel"][rid] = why
        # Paid before our stop could bite: gone. Paid after: with the stop in force it is in the queue, same rid.
        beyond = r["ready"] is None and not (s["stop"]["on"] and r["ts"] >= s["stop"]["due"])
        self._stop("Release of %s to %s has no burn behind it. %s" % (usd(amt), short(r["to"]), why)
                   if verdict == "bad" else "Withdrawal of %s to %s is forged money. %s" % (usd(amt), short(r["to"]), why),
                   r["ts"], r["ready"] is None)
        if beyond:
            self.emit("log.alert", "forged payment has left the vault", amt,
                      "%s to %s, relayers %s. %s" % (short(rid), r["to"], "+".join(map(str, r["signers"])), why))
        elif first_bad:
            self._cancel(rid, amt, why + (" Waiting in the queue until %s." % hhmm(r["ready"]) if r["ready"] else
                                          " With limits at zero it can only be in the queue."))

    def _cancel(self, rid, amt, why):
        c = self.s["cancels"].setdefault(rid, {"amount": amt, "tries": 0})
        c.update(due=self.now + self.c["eth_delay_s"], tries=c["tries"] + 1)
        self.emit("vault.cancelQueued", rid, amt, why)

    def _new_mint(self, mid, m):
        s = self.s
        s["src"][mid] = {"bad": False, "amount": m["amount"]}
        self._credit(m["to"], mid, m["amount"])
        s["pend_mint"][mid] = m

    def _act_mint(self, mid, m, verdict, why):
        s = self.s
        if verdict == "ok":
            s["src"].pop(mid, None)
            for acct in [x for x, t in s["taint"].items() if mid in t]:
                del s["taint"][acct][mid]
                if not s["taint"][acct]:
                    del s["taint"][acct]
            for b in s["burns"].values():
                b["src"].pop(mid, None)
            for ref in list(s["reds"]):
                x = s["reds"][ref]
                if x["src"].pop(mid, None) and not x["src"]:
                    if x["held"]:
                        self.emit("log.alert", "%s can be cleared" % ref, x["amount"],
                                  "We held it because %s was unproven. It has now checked out." % mid)
                    del s["reds"][ref]
            return
        s["src"][mid]["bad"] = True
        self._stop("%s of BRSD was issued to %s with no deposit behind it. %s" % (usd(m["amount"]), short(m["to"]), why),
                   m["ts"], False, minted=m["kind"] == "relayer")
        self._ask_freeze()
        self._hold_bad()
        for n, b in s["burns"].items():          # burned while we were still checking
            if mid in b["src"] and b["rid"] and b["rid"] not in s["bad_rel"]:
                q = s["queue"].get(b["rid"])
                r = {"rid": b["rid"], "nonce": n, "block": b["block"], "to": b["to"], "amount": b["net"],
                     "ts": 0, "ready": q["ready"] if q else None, "signers": ["?"]}
                self._act_release(r, "ok", "")

    def _ask_freeze(self):
        """Firebreak cannot freeze an account. Compliance can, within the hour."""
        s = self.s
        for acct, t in s["taint"].items():
            bad = sum(v for k, v in t.items() if s["src"].get(k, {}).get("bad"))
            if bad >= 1000 * USD and acct not in s["asked"]:
                s["asked"][acct] = self.now
                recent = sum(self.now - x < 3600 for x in s["asked"].values())
                self.emit("page.oncall" if recent <= 10 else "log.alert", "ask Compliance to freeze %s" % acct, bad,
                          "This account holds %s of forged BRSD. Check first that it is not a truck stop." % usd(bad))

    def _hold_bad(self):
        for ref, x in self.s["reds"].items():
            bad = sum(v for k, v in x["src"].items() if self.s["src"].get(k, {}).get("bad"))
            if bad and not x["held"]:
                x["held"] = True
                self.emit("treasury.holdRedemption", ref, x["amount"],
                          "%s of this came from BRSD issued against nothing. Keep it out of the 14:00 file. Account %s."
                          % (usd(bad), x["from"]))

    def _stop(self, why, ts, paid, minted=False):
        """Set the stop if it is not set. Repeat it if the chain shows it is not holding."""
        s, c = self.s, self.c
        st, mt = s["stop"], s["mint"]
        again = s["last_bad"] is not None and self.now - s["last_bad"] >= c["quiet_s"]
        first = s["last_bad"] is None or not st["on"]
        s["last_bad"] = self.now
        if not st["on"]:
            self._send_stop("STOP. %s Every new withdrawal now waits 4 hours. Fuel is not touched." % why)
        elif paid and ts >= st["due"] and self.now - st["sent"] >= c["retry_s"]:
            self._send_stop("Forged payment seen after our stop. Setting limits to zero again. %s" % why)
        if not mt["on"]:
            self._send_mint("Relayer signatures cannot be trusted, so no new BRSD is issued on them. %s" % why)
        elif minted and ts >= mt["due"] and self.now - mt["sent"] >= c["retry_s"]:
            self._send_mint("Forged mint seen after our stop. Pausing mint again. %s" % why)
        if first or again:
            head = "BRIDGE STOPPED" if first else "BRIDGE ATTACKED AGAIN"
            self.emit("page.oncall", head, None,
                      "%s Check the stop shows on chain. Do NOT resume mint, pause BRSD or stop validators." % why)
            self.emit("page.council", head, None,
                      "%s Three of you are needed. Do not raise limits until relayer keys are replaced." % why)

    def _set(self, st, delay):
        if not st["on"]:
            st["due"] = self.now + delay       # when it first bites. Repeats do not move this
            st["ok"] = False
        st.update(on=True, sent=self.now)

    def _send_stop(self, why):
        self._set(self.s["stop"], self.c["eth_delay_s"])
        self.emit("vault.lowerLimits", "0,0", None, why)

    def _send_mint(self, why):
        self._set(self.s["mint"], self.c["haul_delay_s"])
        self.emit("gateway.pauseMint", "", None, why)

    # ---- following forged money. Forged money is assumed to be spent first.

    def _credit(self, acct, src, v):
        t = self.s["taint"].setdefault(acct, {})
        t[src] = t.get(src, 0) + v

    def _spend(self, acct, amount):
        t, took = self.s["taint"].get(acct), {}
        if not t:
            return took
        for src in sorted(t, key=lambda k: not self.s["src"].get(k, {}).get("bad")):
            v = min(t[src], amount)
            if v:
                took[src], amount = v, amount - v
                t[src] -= v
            if not t[src]:
                del t[src]
        if not t:
            del self.s["taint"][acct]
        return took

    # ---- did it land, can we see, is the bank file safe

    def _confirm(self):
        s, c = self.s, self.c
        for key, chain, what in (("stop", "eth", "vault limits at zero"), ("mint", "haul", "mint paused")):
            st = s[key]
            if st["on"] and not st["ok"] and s[chain]["ts"] >= st["due"] + c["confirm_s"]:
                st["ok"] = True                      # ask once. More forged activity repeats the stop itself
                if key == "stop":
                    self._send_stop("No sign of our stop on chain after %d minutes. Sending it again." % (c["confirm_s"] // 60))
                else:
                    self._send_mint("No sign of our mint pause on chain after %d minutes. Sending it again." % (c["confirm_s"] // 60))
                self.emit("page.oncall", "stop not confirmed: %s" % what, None,
                          "Check the sender and the Firebreak key. If it has not landed, call the Council.")
        for rid, x in list(s["cancels"].items()):
            if rid in s["queue"] and x["tries"] == 1 and s["eth"]["ts"] >= x["due"] + c["confirm_cancel_s"]:
                self._cancel(rid, x["amount"], "No sign of our cancel on chain after 10 minutes. Sending it again. It pays at %s."
                             % hhmm(s["queue"][rid]["ready"]))
                if self.once("cancel-unconfirmed", c["quiet_s"]):
                    self.emit("page.council", "cancel not confirmed", x["amount"],
                              "Forged release %s pays at %s unless it is cancelled. Be ready to cancel by hand."
                              % (rid, hhmm(s["queue"][rid]["ready"])))

    def _check_feeds(self):
        s, c = self.s, self.c
        for ch, name in (("eth", "Ethereum"), ("haul", "Haulway")):
            lag = self.now - max(s[ch]["ts"], self.t0)
            was = s["lag"][ch]
            lvl = 3 if lag >= c["feed_stop_s"] else 2 if lag >= c["feed_page_s"] else 1 if lag >= c["feed_note_s"] else 0
            if lvl == 0:
                if was and lag < c["feed_note_s"] / 2:
                    s["lag"][ch] = 0
                    self.emit("log.alert", "%s feed is back" % name, None,
                              "Caught up. %d payments and %d mints still being checked."
                              % (len(s["pend_rel"]), len(s["pend_mint"])))
                continue
            if lvl <= was:
                continue
            s["lag"][ch] = lvl
            if lvl == 1:
                self.emit("log.alert", "%s feed is behind" % name, None,
                          "Nothing from %s for %d minutes. Not a theft signal." % (name, lag // 60))
            elif lvl == 2:
                self.emit("page.oncall", "%s feed down" % name, None,
                          "Firebreak has been blind on %s for %d minutes. Get the feed back. At %d minutes it sets withdrawals to wait."
                          % (name, lag // 60, c["feed_stop_s"] // 60))
            else:
                self._blind("Blind on %s for %d minutes." % (name, lag // 60))
        old = [r for r in s["pend_rel"].values()
               if r["ready"] is None and self.now - max(r["ts"], self.t0) >= c["feed_stop_s"]]
        if old and self.once("old-unproven", c["feed_stop_s"]):
            self._blind("%d payments could not be checked for %d minutes." % (len(old), c["feed_stop_s"] // 60))

        soon = [r for r in s["pend_rel"].values() if r["ready"] and r["ready"] - self.now < 3600]
        if soon and self.once("queue-unproven", 3600):
            self.emit("page.council", "queued withdrawals cannot be checked", sum(r["amount"] for r in soon),
                      "%d pay from %s and we still cannot see whether they are genuine. Get the feed back, or cancel by hand."
                      % (len(soon), hhmm(min(r["ready"] for r in soon))))

    def _blind(self, why):
        if not self.s["stop"]["on"]:
            self._send_stop(why + " No theft seen, but we could not see one. New withdrawals wait 4 hours.")
            for who in ("page.oncall", "page.council"):
                self.emit(who, "withdrawals set to wait: feed down", None,
                          why + " This is a precaution. Once the feed is back and checked, the Council sets the limits again.")

    def _check_ach(self):
        s, c, loc = self.s, self.c, austin(self.now)
        clock, day = loc.strftime("%H:%M"), loc.strftime("%Y-%m-%d")
        if not c["ach_check"] <= clock < c["ach_file"]:
            return
        for ref, x in s["reds"].items():
            if not x["held"]:
                x["held"] = True
                self.emit("treasury.holdRedemption", ref, x["amount"],
                          "The mint that paid for this is still unproven and the 14:00 file is close. Clear it once checked.")
        if s["ach_day"] != day and loc.weekday() < 5 and (s["lag"]["eth"] or s["lag"]["haul"]):
            s["ach_day"] = day
            self.emit("page.oncall", "do not send the 14:00 file yet", None,
                      "Firebreak cannot see both chains. Ask Treasury to wait until the feed is back.")

    def _prune(self):
        """Runs for months: forget what is settled and too old to be sent again."""
        s, days = self.s, self.c["keep_days"]
        if not self.once("prune", 3600):
            return
        back = {"eth": s["eth"]["n"] - days * 7200, "haul": s["haul"]["n"] - days * 43200}
        for ch in back:
            s["floor"][ch] = max(s["floor"][ch], back[ch])
        s["seen"] = {k: v for k, v in s["seen"].items() if v[1] > s["floor"][v[0]]}
        waiting = {q["nonce"] for q in s["queue"].values()} | set(s["voids"])
        s["burns"] = {n: b for n, b in s["burns"].items()
                      if not b["rid"] or b["block"] > back["haul"] or n in waiting}
        s["deps"] = {n: d for n, d in s["deps"].items() if not d["mid"] or d["block"] > back["eth"]}
        s["reds"] = {r: x for r, x in s["reds"].items() if self.now - x["t"] < 14 * 86400}
        s["cancels"] = {r: x for r, x in s["cancels"].items() if r in s["queue"] or self.now - x["due"] < 86400}
        s["said"] = {k: t for k, t in s["said"].items() if self.now - t < 86400}


# --------------------------------------------------------------------------- command line

def lines(path):
    if path == "-":
        yield from iter(sys.stdin.readline, "")
    else:
        with (gzip.open if path.endswith(".gz") else open)(path, "rt", encoding="utf-8") as f:
            yield from f


def main(argv=None):
    ap = argparse.ArgumentParser(description="Automatic stop for the Haulway bridge")
    ap.add_argument("--feed", required=True)
    ap.add_argument("--opening", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--state")
    ap.add_argument("--config")
    a = ap.parse_args(argv)

    cfg = None
    if a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = json.load(f)
        unknown = set(cfg) - set(DEFAULTS)
        if unknown:
            ap.error("unknown settings in config: %s" % ", ".join(sorted(unknown)))
    with open(a.opening, encoding="utf-8") as f:
        fb = Firebreak(json.load(f), cfg)
    resumed = bool(a.state and os.path.exists(a.state))
    if resumed:
        with open(a.state, encoding="utf-8") as f:
            fb.load(f.read())

    append = resumed and os.path.exists(a.out)
    with open(a.out, "a" if append else "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        if not append:
            w.writerow(["seq", "rx", "action", "target", "amount_usd", "reason"])
        f.flush()
        saved = 0.0
        for raw in lines(a.feed):
            if not raw.strip():
                continue
            try:
                line = json.loads(raw)
                acts = fb.feed(line)
            except Exception as e:     # one bad line must not take the guard down
                print("firebreak: cannot use line: %r: %s" % (e, raw[:200]), file=sys.stderr, flush=True)
                acts = list(fb.out) if fb.line is not None else []
                if fb.line is not None and fb.once("badline", 600):
                    acts.append((fb.line.get("seq", ""), fb.line.get("rx", ""), "page.oncall",
                                 "Firebreak could not read a feed line", "", "It carried on. See its error log. %r" % e))
                fb.out = []
            if acts:
                w.writerows(acts)
                f.flush()              # the sender reads this as it is written
            if a.state and fb.line and fb.line.get("kind") == "head" and fb.now - saved >= 60:
                saved = fb.now
                with open(a.state + ".tmp", "w", encoding="utf-8") as g:
                    g.write(fb.dump())
                os.replace(a.state + ".tmp", a.state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
