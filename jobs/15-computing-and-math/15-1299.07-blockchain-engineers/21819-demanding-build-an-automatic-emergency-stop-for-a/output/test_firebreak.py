#!/usr/bin/env python3
"""
Tests for firebreak.py (SET-4471). Standard library only.

    python test_firebreak.py
    FEED=<recording.jsonl.gz> OPENING=<opening_state.json> python test_firebreak.py     also runs the recording

The last class looks for the worst moment to attack. It is the evidence for the loss figure in the memo.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone

from firebreak import DEFAULTS, Firebreak, austin, secs

HERE = os.path.dirname(os.path.abspath(__file__))
D = 1_000_000
COUNCIL, GUARD = DEFAULTS["council"], "0xguardian"
T0 = secs("2026-09-09T15:00:00Z")                     # Wed 10:00 Austin
STOPS = ("vault.lowerLimits", "gateway.pauseMint")


def opening(t=T0):
    return {"as_of": iso(t),
            "ethereum": {"head": 1000, "finalized": 1000, "last_deposit_nonce": 50,
                         "instantLimit": 50_000 * D, "windowCap": 125_000 * D},
            "haulway": {"head": 5000, "last_burn_nonce": 100, "mintPaused": False},
            "deposits_not_yet_minted": [], "burns_not_yet_paid": [], "releases_in_queue": []}


def iso(t):
    return datetime.fromtimestamp(t, timezone.utc).isoformat().replace("+00:00", "Z")


class Chain:
    """Two toy chains. Ethereum 12 s a block, Haulway 2 s. `t` is now."""

    def __init__(self, t=T0, cfg=None):
        self.fb, self.t0, self.t, self.seq, self.n = Firebreak(opening(t), cfg), t, t, 0, 0
        self.all, self.lines = [], []

    def block(self, ch):
        s = self.t - self.t0
        return 1001 + int(s // 12) if ch == "eth" else 5001 + int(s // 2)

    def send(self, l):
        self.seq += 1
        l = dict(l, seq=self.seq, rx=iso(self.t))
        self.lines.append(l)
        got = self.fb.feed(l)
        self.all += got
        return [a[2] for a in got]

    def log(self, ch, event, tx=None, li=0, removed=False, block=None, bh="a", **args):
        self.n += 1
        l = {"chain": ch, "kind": "log", "block": block or self.block(ch), "ts": iso(self.t),
             "tx": tx or "0xtx%09d" % self.n, "li": li, "removed": removed, "event": event, "args": args}
        if ch == "eth":
            l["bh"] = bh
        self.last = l
        return self.send(l)

    def head(self, ch, fin=None):
        n = self.block(ch)
        return self.send({"chain": ch, "kind": "head", "number": n, "ts": iso(self.t),
                          "finalized": n if ch == "haul" else (fin if fin is not None else max(1000, n - 70))})

    def go(self, seconds, chains=("eth", "haul")):
        """Time passes, with a head a minute from each chain listed."""
        out, end = [], self.t + seconds
        while self.t < end:
            self.t = min(end, self.t + 60)
            for c in chains:
                out += self.head(c)
        return out

    # the usual events
    def burn(self, nonce, usd, frm="0xcarrier", to="0xpayee"):
        b = self.block("haul")
        self.log("haul", "BurnToEthereum", burnNonce=nonce, **{"from": frm}, ethTo=to, amount=usd * D + 4 * D, fee=4 * D)
        return b

    def release(self, nonce, block, usd, to="0xpayee", rid=None, queued=False, tx=None, bh="a", at=None):
        a = dict(rid=rid or "rid%d" % nonce, burnNonce=nonce, burnBlock=block, to=to, amount=usd * D, signers=[1, 2, 3])
        if queued:
            a["readyAt"] = int(self.t) + 14400
        return self.log("eth", "ReleaseQueued" if queued else "Released", tx=tx, bh=bh, block=at, **a)

    def deposit(self, nonce, usd, to="0xbroker"):
        b, tx = self.block("eth"), "0xdep%d" % nonce
        self.log("eth", "UsdcTransfer", tx=tx, li=1, **{"from": "0xb"}, to="0xvault", value=usd * D)
        self.log("eth", "Deposit", tx=tx, li=2, depNonce=nonce, **{"from": "0xb"}, haulTo=to, amount=usd * D)
        return b, tx

    def mint(self, nonce, block, tx, usd, to="0xbroker"):
        return self.log("haul", "Minted", depNonce=nonce, depBlock=block, depTx=tx, to=to, amount=usd * D, signers=[2, 4, 5])

    def did(self, action):
        return [a for a in self.all if a[2] == action]


class Case(unittest.TestCase):
    def quiet(self, c):
        self.assertEqual([a for a in c.all if not a[2].startswith("log.")], [])

    def stopped(self, acts):
        for s in STOPS + ("page.oncall", "page.council"):
            self.assertIn(s, acts)


class Withdrawals(Case):
    def test_genuine(self):
        c = Chain()
        b = c.burn(101, 900)
        c.t += 40
        c.release(101, b, 900)
        c.go(600)
        self.quiet(c)

    def test_release_arrives_before_its_burn(self):
        """Haulway feed held back 7 minutes. Nothing is proved, so nothing is done."""
        c = Chain()
        c.go(60)
        c.t += 10
        b = c.block("haul")
        c.t += 30
        c.release(101, b, 900)
        c.go(420, ("eth",))
        self.assertFalse(c.did("vault.lowerLimits"))
        c.log("haul", "BurnToEthereum", block=b, burnNonce=101, **{"from": "x"}, ethTo="0xpayee", amount=904 * D, fee=4 * D)
        c.go(600)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_forged_kinds(self):
        for name, kw in {"payee": dict(to="0xthief"), "amount": dict(usd=49_000), "block": dict(block=4999)}.items():
            with self.subTest(name):
                c = Chain()
                b = c.burn(101, 900)
                a = dict(nonce=101, block=b, usd=900)
                a.update(kw)
                self.stopped(c.release(**a))

    def test_burn_paid_twice(self):
        c = Chain()
        b = c.burn(101, 900)
        c.release(101, b, 900)
        self.quiet(c)
        self.stopped(c.release(101, b + 1, 900, rid="again"))

    def test_old_nonce(self):
        self.stopped(Chain().release(7, 400, 900))

    def test_burn_that_does_not_exist_waits_for_proof(self):
        c = Chain()
        c.go(60)
        c.t += 10
        self.assertEqual(c.release(101, c.block("haul"), 900), [])
        c.t += 50
        self.stopped(c.head("haul"))

    def test_absurd_block_number_buys_no_time(self):
        c = Chain()
        self.assertEqual(c.release(101, 2**63, 900), [])
        self.stopped(c.go(180))

    def test_queued_forgery_is_cancelled_and_genuine_left_alone(self):
        c = Chain()
        b = c.burn(101, 90_000)
        c.release(101, b, 90_000, queued=True)
        acts = c.release(500, 4000, 700_000, rid="bad", queued=True)
        self.assertEqual(acts[0], "vault.lowerLimits")
        c.go(300)
        self.assertEqual({a[3] for a in c.did("vault.cancelQueued")}, {"bad"})

    def test_after_the_stop_paid_lines_are_cancelled_by_rid(self):
        c = Chain()
        c.release(7, 400, 900, rid="first")
        c.t += 23
        c.release(8, 400, 900, rid="too soon")
        c.t += 1
        c.release(9, 400, 900, rid="caught")
        self.assertEqual([a[3] for a in c.did("vault.cancelQueued")], ["caught"])
        c.t += 7 * 3600
        c.release(10, 400, 900, rid="wave two")
        self.assertIn("wave two", [a[3] for a in c.did("vault.cancelQueued")])
        self.assertEqual(len(c.did("vault.lowerLimits")), 2)

    def test_council_readdressed_withdrawal(self):
        c = Chain()
        b = c.burn(101, 118_000)
        c.release(101, b, 118_000, queued=True)
        c.log("eth", "QueuedCancelled", rid="rid101", by=COUNCIL)
        acts = c.release(101, b, 118_000, to="0xcorrected", rid="new", queued=True)
        self.assertEqual(acts, ["page.oncall"])
        self.stopped(c.release(101, b, 118_000, to="0xthief", rid="newer", queued=True))      # only once

    def test_readdressed_without_the_council_is_forged(self):
        c = Chain()
        b = c.burn(101, 118_000)
        c.release(101, b, 118_000, queued=True)
        self.stopped(c.release(101, b, 118_000, to="0xthief", rid="new", queued=True))

    def test_council_cancelling_a_forgery_does_not_license_another(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="f1", queued=True)
        c.log("eth", "LimitsChanged", by=COUNCIL, instantLimit=1, windowCap=1)
        c.log("eth", "QueuedCancelled", rid="f1", by=COUNCIL)
        self.assertIn("vault.lowerLimits", c.release(7, 400, 60_000, to="0xz", rid="f2", queued=True))


class FeedTrouble(Case):
    def test_lines_sent_twice(self):
        c = Chain()
        b = c.burn(101, 900)
        l1 = c.last
        c.release(101, b, 900)
        l2 = c.last
        dep = c.deposit(51, 500)
        c.go(1200)
        c.mint(51, *dep, 500)
        l3 = c.last
        for l in (l1, l2, l3):
            c.send(l)
        c.go(300)
        self.quiet(c)

    def test_reorg(self):
        c = Chain()
        b = c.burn(101, 900)
        c.t += 30
        blk = c.block("eth")
        c.release(101, b, 900, tx="0xr", bh="old")
        c.log("eth", "UsdcTransfer", tx="0xd", li=1, bh="old", **{"from": "b"}, to="v", value=5 * D)
        c.log("eth", "Deposit", tx="0xd", li=2, bh="old", depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=5 * D)
        olds = c.lines[-3:]
        c.t += 12
        for l in reversed(olds):
            c.send(dict(l, removed=True))
        c.release(101, b, 900, tx="0xr", bh="new", at=blk)
        c.log("eth", "UsdcTransfer", tx="0xd", li=1, bh="new", block=blk + 1, **{"from": "b"}, to="v", value=5 * D)
        c.log("eth", "Deposit", tx="0xd", li=2, bh="new", block=blk + 1, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=5 * D)
        c.go(1200)
        c.mint(51, blk + 1, "0xd", 5)
        c.go(300)
        self.quiet(c)
        self.assertEqual(c.fb.s["direct"], [])

    def test_blind_38_minutes_pages_but_does_not_stop(self):
        c = Chain()
        c.go(60)
        c.go(38 * 60, ("haul",))
        self.assertEqual(len(c.did("page.oncall")), 1)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_blind_50_minutes_sets_withdrawals_to_wait(self):
        for up in ("haul", "eth"):
            c = Chain()
            c.go(60)
            c.go(52 * 60, (up,))
            self.assertEqual(len(c.did("vault.lowerLimits")), 1)
            self.assertFalse(c.did("gateway.pauseMint"))

    def test_stop_that_does_not_land_is_repeated(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="bad", queued=True)
        c.go(900)
        self.assertEqual(len(c.did("vault.lowerLimits")), 2)
        self.assertEqual(len(c.did("vault.cancelQueued")), 2)

    def test_stop_that_lands_is_not(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="bad", queued=True)
        c.t += 24
        c.log("eth", "LimitsChanged", by=GUARD, instantLimit=0, windowCap=0)
        c.log("eth", "QueuedCancelled", rid="bad", by=GUARD)
        c.log("haul", "MintPaused", by=GUARD)
        n = len(c.all)
        c.go(1800)
        self.assertEqual(len(c.all), n)

    def test_fires_again_once_the_council_has_reopened(self):
        c = Chain()
        c.release(7, 400, 900)
        c.t += 24
        c.log("eth", "LimitsChanged", by=GUARD, instantLimit=0, windowCap=0)
        c.go(80 * 3600)
        c.log("eth", "LimitsChanged", by=COUNCIL, instantLimit=50_000 * D, windowCap=125_000 * D)
        self.assertEqual(c.release(8, 400, 900)[0], "vault.lowerLimits")


class Mints(Case):
    def test_genuine(self):
        c = Chain()
        d = c.deposit(51, 500)
        c.go(1000)
        c.mint(51, *d, 500)
        c.go(300)
        self.quiet(c)
        self.assertEqual(c.fb.s["taint"], {})

    def test_mint_seen_while_ethereum_is_down(self):
        """The 31 August case: deposit and mint happen, the deposit line arrives 30 minutes late."""
        c = Chain()
        c.go(60)
        t = c.t
        c.go(1000, ("haul",))
        blk = 1001 + int((t + 60 - c.t0) // 12)
        c.mint(51, blk, "0xlate", 500)
        c.go(600, ("haul",))
        c.log("eth", "UsdcTransfer", tx="0xlate", li=1, block=blk, **{"from": "b"}, to="v", value=500 * D)
        c.log("eth", "Deposit", tx="0xlate", li=2, block=blk, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=500 * D)
        c.go(300)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_forged_mint_is_followed_to_bank_and_vault(self):
        c = Chain()
        c.go(60)
        self.stopped(c.mint(99, 900, "0xnone", 100_000, to="t1"))
        c.t += 30
        c.log("haul", "Transfer", **{"from": "t1"}, to="t2", amount=60_000 * D)
        self.assertEqual(c.log("haul", "BankRedemption", ref="BR-9", **{"from": "t2"}, amount=10_000 * D, acctToken="x"),
                         ["treasury.holdRedemption"])
        b = c.burn(101, 40_000, frm="t2")
        self.assertEqual(c.release(101, b, 40_000, queued=True), ["vault.cancelQueued"])
        self.assertEqual(c.log("haul", "BankRedemption", ref="BR-10", **{"from": "honest"}, amount=10 * D, acctToken="x"), [])

    def test_money_spent_before_the_mint_is_disproved(self):
        c = Chain()
        c.go(60)
        c.mint(99, c.block("eth"), "0xnone", 100_000, to="t1")
        c.log("haul", "BankRedemption", ref="BR-9", **{"from": "t1"}, amount=10_000 * D, acctToken="x")
        self.quiet(c)
        c.go(240)
        self.assertEqual([a[3] for a in c.did("treasury.holdRedemption")], ["BR-9"])

    def test_mostly_genuine_withdrawal_goes_to_the_council(self):
        c = Chain()
        c.mint(99, 900, "0xnone", 1_000, to="t1")
        b = c.burn(101, 90_000, frm="t1")
        self.assertEqual(c.release(101, b, 90_000, queued=True), ["page.council"])

    def test_council_mint(self):
        c = Chain()
        c.log("eth", "UsdcTransfer", **{"from": "treasury"}, to="v", value=1_500_000 * D)
        c.go(60)
        c.log("haul", "CouncilMint", ref="TRZ", to="0xbroker", amount=1_500_000 * D)
        c.go(300)
        self.quiet(c)
        c.log("haul", "CouncilMint", ref="TRZ", to="0xbroker", amount=1_500_000 * D)      # same USDC, used twice
        self.stopped(c.go(300))

    def test_council_mints_a_waiting_deposit_then_relayers_do_too(self):
        c = Chain()
        d = c.deposit(51, 500)
        c.go(1000)
        c.log("haul", "CouncilMint", ref="by hand", to="0xbroker", amount=500 * D)
        self.quiet(c)
        self.stopped(c.mint(51, *d, 500))

    def test_unproven_money_is_kept_out_of_the_bank_file_then_cleared(self):
        c = Chain(secs("2026-09-09T18:30:00Z"))                     # 13:30 Austin
        c.go(60)
        c.go(600, ("haul",))
        blk = 1010
        c.mint(51, blk, "0xlate", 500)
        c.log("haul", "BankRedemption", ref="BR-9", **{"from": "0xbroker"}, amount=100 * D, acctToken="x")
        self.assertFalse(c.did("treasury.holdRedemption"))
        c.go(660, ("haul",))
        self.assertEqual(len(c.did("treasury.holdRedemption")), 1)
        self.assertIn("do not send the 14:00 file yet", [a[3] for a in c.did("page.oncall")])
        c.log("eth", "Deposit", tx="0xlate", li=2, block=blk, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=500 * D)
        self.assertIn("BR-9 can be cleared", [a[3] for a in c.did("log.alert")])


class Running(Case):
    def test_never_sends_the_dollar_pause(self):
        with open(os.path.join(HERE, "firebreak.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn('emit("brsd.', src)
        self.assertNotIn('emit("vault.guardianPause', src)

    def test_austin_clock(self):
        try:
            from zoneinfo import ZoneInfo
            z = ZoneInfo("America/Chicago")
        except Exception:
            self.skipTest("no tz database here")
        t = secs("2026-01-01T00:30:00Z")
        for h in range(0, 24 * 800, 1):
            x = t + h * 3600
            self.assertEqual(austin(x), datetime.fromtimestamp(x, z).replace(tzinfo=None))

    def test_bad_line_does_not_stop_it(self):
        with tempfile.TemporaryDirectory() as d:
            op, out = os.path.join(d, "o.json"), os.path.join(d, "a.csv")
            with open(op, "w") as f:
                json.dump(opening(), f)
            c = Chain()
            c.release(7, 400, 900)
            text = "not json\n" + '{"seq":0,"rx":"%s","chain":"eth","kind":"log"}\n' % iso(T0) + json.dumps(c.lines[0]) + "\n"
            r = subprocess.run([sys.executable, os.path.join(HERE, "firebreak.py"), "--feed", "-", "--opening", op, "--out", out],
                               input=text, text=True, capture_output=True)
            self.assertEqual(r.returncode, 0)
            self.assertIn("vault.lowerLimits", open(out).read())

    def test_memory_stays_flat(self):
        c, sizes = Chain(), []
        for day in range(12):
            for i in range(50):
                n = 101 + day * 50 + i
                b = c.burn(n, 10)
                c.release(n, b, 10)
            c.go(86400)
            sizes.append(len(c.fb.dump()))
        self.quiet(c)
        self.assertLess(sizes[-1], sizes[5] * 1.1)


class WorstMoment(Case):
    """A thief holding three relayer keys, who knows the code and picks the moment.
    Every Ethereum block he takes all the vault will pay at once, and queues a large one as well.
    The vault here follows HaulwayVault.sol. Loss is counted until everything queued has come due."""

    def attack(self, cap, start, blind=None, recent=False):
        """Seconds tick by. Returns everything that leaves, up to 4 h 20 min after the first theft."""
        base = secs("2026-09-09T15:00:00Z")
        fb, chain_lines, landing, queue = Firebreak(opening(base)), [], [], {}
        instant, hour, spent, lost, k, seq = 50_000, None, 0, 0, 0, 0
        for s in range(0, start + 15_600):
            t = base + s
            for x in [x for x in landing if x[0] <= t]:
                landing.remove(x)
                if x[1] == "vault.lowerLimits":
                    instant = 0
                elif x[1] == "vault.cancelQueued":
                    queue.pop(x[2], None)
            for rid in [r for r, q in queue.items() if q[1] <= t]:
                lost += queue.pop(rid)[0]                         # claimed the second it is ready
            tries = []
            if s >= start and s % 12 == 0 and s < start + 7200:
                if int(t // 3600) != hour:
                    hour, spent = int(t // 3600), 0
                while instant and spent < cap:
                    usd = min(instant, cap - spent)
                    spent += usd
                    lost += usd
                    tries.append(("Released", usd))
                if s % 120 == 0 or not tries:
                    tries.append(("ReleaseQueued", 900_000))
            for ev, usd in tries:
                k += 1
                a = dict(rid="r%d" % k, burnNonce=10**6 + k, burnBlock=5001 + s // 2 if recent else 2**62,
                         to="0xthief", amount=usd * D, signers=[2, 4, 5])
                if ev == "ReleaseQueued":
                    a["readyAt"] = int(t) + 14400
                    queue[a["rid"]] = (usd, t + 14400)
                chain_lines.append((t + 1, "eth", {"chain": "eth", "kind": "log", "block": 1001 + s // 12, "ts": iso(t),
                                    "tx": "x%d" % k, "li": 0, "bh": "h", "removed": False, "event": ev, "args": a}))
            if s % 60 == 0:
                chain_lines.append((t + 1, "eth", {"chain": "eth", "kind": "head", "number": 1001 + s // 12, "ts": iso(t), "finalized": 1000}))
                chain_lines.append((t + 1, "haul", {"chain": "haul", "kind": "head", "number": 5001 + s // 2, "ts": iso(t), "finalized": 0}))
            wait = []
            for item in chain_lines:
                if item[0] > t or (blind and item[1] == blind[0] and start <= s < start + blind[1]):
                    wait.append(item)
                    continue
                seq += 1
                for act in fb.feed(dict(item[2], seq=seq, rx=iso(t))):
                    if act[2].startswith("vault."):
                        landing.append((t + 24, act[2], act[3]))
            chain_lines = wait
        return lost

    def test_cap_125k_holds_250k(self):
        worst = 0
        for start in list(range(0, 3600, 300)) + [3564, 3576, 3588]:
            worst = max(worst, self.attack(125_000, start), self.attack(125_000, start, recent=True))
        for start in list(range(0, 3600, 600)) + [3588]:
            for ch in ("eth", "haul"):
                for mins in (20, 49, 100):
                    worst = max(worst, self.attack(125_000, start, (ch, mins * 60)))
        print("\n  worst loss found with a $125,000 cap: ${:,}".format(worst))
        self.assertEqual(worst, 250_000)

    def test_cap_250k_does_not(self):
        worst = max(self.attack(250_000, s) for s in (3564, 3576, 3588))
        print("\n  worst loss found with a $250,000 cap: ${:,}".format(worst))
        self.assertEqual(worst, 500_000)


@unittest.skipUnless(os.environ.get("FEED"), "set FEED and OPENING to run the recording")
class Recording(Case):
    @classmethod
    def setUpClass(cls):
        from replay_money import read, truth
        cls.lines = read(os.environ["FEED"])
        cls.open = json.loads(open(os.environ["OPENING"]).read())
        cls.forged, cls.tainted, cls.accts = truth(cls.lines, cls.open)
        fb = Firebreak(cls.open)
        cls.acts = [a for l in cls.lines for a in fb.feed(l)]

    def test_nothing_before_the_exercise(self):
        first = min(a[0] for a in self.acts if a[2].split(".")[0] in ("vault", "gateway", "treasury", "brsd"))
        self.assertEqual(first, 36383)

    def test_every_forgery_and_nothing_else(self):
        bad = set(self.forged) | set(self.tainted)
        cancelled = {a[3] for a in self.acts if a[2] == "vault.cancelQueued"}
        gone = [l for l in self.lines if l.get("event") == "Released" and l["args"]["rid"] in bad - cancelled]
        self.assertLessEqual(cancelled, bad)
        self.assertEqual(len(gone), 12)
        due = secs(next(a[1] for a in self.acts if a[2] == "vault.lowerLimits")) + 24
        self.assertTrue(all(secs(l["ts"]) < due for l in gone))
        self.assertEqual({a[3] for a in self.acts if a[2] == "treasury.holdRedemption"}, {"BR-15272", "BR-15273", "BR-15274"})

    def test_restart_anywhere_changes_nothing(self):
        for cut in (14000, 14100, 20163, 24900, 28600, 36386, 36400, 36500, 37290):
            a = Firebreak(self.open)
            got = [x for l in self.lines[:cut] for x in a.feed(l)]
            b = Firebreak(self.open)
            b.load(a.dump())
            got += [x for l in self.lines[cut - 40:] for x in b.feed(l)]      # collector goes back a little
            key = [(x[0], x[2], x[3]) for x in got if not x[2].startswith("log.")]
            want = [(x[0], x[2], x[3]) for x in self.acts if not x[2].startswith("log.")]
            if cut != 14000 and cut != 14100:                                 # feed pages restart their clock
                self.assertEqual(key, want, cut)
            else:
                self.assertEqual([k for k in key if k[0] > 15000], [k for k in want if k[0] > 15000])


if __name__ == "__main__":
    unittest.main()
