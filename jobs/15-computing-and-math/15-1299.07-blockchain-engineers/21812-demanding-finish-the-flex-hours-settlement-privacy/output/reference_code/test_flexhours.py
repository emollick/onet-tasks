#!/usr/bin/env python3
"""
test_flexhours.py - checks the code against the vectors, the channel rules
against deliberate mistakes, and shows on invented data why v0.4 had to change.

    python3 test_flexhours.py
"""
import hashlib
import hmac
import json
import os
import unittest

import flexhours as fh
import make_vectors
from channel import Channel
from headend import HeadEnd, check_packet

with open(make_vectors.OUT) as f:
    V = json.load(f)
by = bytes.fromhex


def pt(h):
    return fh.dec(by(h))


class Vectors(unittest.TestCase):
    def test_file_rebuilds_byte_for_byte(self):
        self.assertEqual(json.loads(json.dumps(make_vectors.build())), V)

    def test_rfc9380_published_points(self):
        # RFC 9380 appendix J.1.1, typed in here and not computed.
        want = {"": "032c15230b26dbc6fc9a37051158c95b79656e17a1a920b11394ca91c44247d3e4",
                "abc": "020bb8b87485551aa43ed54f009230450b492fead5f1cc91658775dac4a3388a0f"}
        for c in V["hash_to_curve_rfc9380_J_1_1"]:
            self.assertEqual(c["point"], want[c["msg"]])
            self.assertEqual(fh.enc(fh.hash_to_curve(c["msg"].encode(), c["dst"].encode())).hex(), want[c["msg"]])

    def test_credit_proofs(self):
        for c in V["credit_proofs"]:
            x = fh.verify_credit(tuple(c["context"]), pt(c["C_B"]), pt(c["C_A"]), by(c["proof"]))
            self.assertEqual(x, fh.commit(c["credit_wh"], int(c["r"]["X"], 16)), c["name"])
            self.assertTrue(fh.verify_opening(c["C_A"], c["actual_wh"], c["r"]["A"]))
            self.assertFalse(fh.verify_opening(c["C_A"], c["actual_wh"] + 1, c["r"]["A"]))

    def test_credit_proofs_to_reject(self):
        for c in V["credit_proofs_to_reject"]:
            with self.assertRaises(fh.Reject, msg=c["name"]) as e:
                fh.verify_credit(tuple(c["context"]), pt(c["C_B"]), pt(c["C_A"]), by(c["proof"]))
            self.assertEqual(e.exception.code, c["code"], c["name"])

    def test_replay_settlement_transactions(self):
        s, ch = V["settlement"], Channel("flexhours-test", ["TST"])
        acks = [t for t in s["transactions"] if t["fn"] == "ack"]
        for t in s["transactions"]:
            if t["fn"] != "ack":
                getattr(ch, t["fn"])(t["caller"], t["ts"], t["header"], *([by(t["proofs"])] if "proofs" in t else []))
        for p in s["packets"]:
            if "packet" in p:
                self.assertEqual(check_packet(ch, "TST", p["packet"].encode())["cents_payable"], p["cents_payable"])
                with self.assertRaises(fh.Reject):
                    check_packet(ch, "TST", p["packet"].replace('"cents_due": ', '"cents_due": 1').encode())
        for t in acks:
            ch.ack(t["caller"], t["ts"], t["header"])
        self.assertEqual(ch.state, s["final_state"])
        # The amount agrees with the tariff worked by hand from the invented readings.
        r = s["invented_readings"]
        want = 210 * sum(v["credit_wh"] for v in r["TE-01"].values()) \
            - 210 * r["TE-01"]["TST-0003 after correction"]["credit_wh"] \
            + 350 * sum(v["credit_wh"] for v in r["TP-01"].values())
        self.assertEqual(json.loads(s["packets"][0]["packet"])["M"], str(want))


class ChannelRules(unittest.TestCase):
    """What the chaincode must refuse. Times are in seconds."""

    def setUp(self):
        self.ch = ch = Channel("t", ["AAA", "BBB"])
        self.slots = ["AAA-%04d" % i for i in range(1, 19)]
        ch.put_event("VPL", 0, {"event_id": "E1", "season": "S", "mode": "LIVE", "rate": 210,
                                "notice_ts": 100, "start_ts": 200, "end_ts": 300})
        ch.put_roster("VPL", 0, {"season": "S", "agg": "AAA", "version": 1, "slots": self.slots, "file_sha256": "0" * 64})
        self.he = HeadEnd(ch)
        self.b = {s: 10000 + i for i, s in enumerate(self.slots)}
        self.a = {s: 7000 if i else 12000 for i, s in enumerate(self.slots)}

    def refuse(self, code, f, *a, **k):
        with self.assertRaises(fh.Reject) as e:
            f(*a, **k)
        self.assertEqual(e.exception.code, code)

    def test_order_and_completeness(self):
        he, s0 = self.he, self.slots[0]
        self.refuse("E06", he.baselines, 100, "E1", "AAA", self.b)                       # after notice
        self.refuse("E08", he.baselines, 50, "E1", "AAA", {s: 1 for s in self.slots[1:]})  # one left out
        self.refuse("E03", he.readings, 400, "E1", "AAA", self.a)                        # baselines not closed
        rec = he._record(self.ch.get("EVENT", "E1"), "AAA", s0, "B", 1, self.b[s0])
        self.ch.post_base("VPL", 60, {"event_id": "E1", "agg": "AAA", "rows": [rec]})
        self.ch.close_base("VPL", 60, {"event_id": "E1", "agg": "AAA", "n": 18, "roster_version": 1})
        self.refuse("E06", self.ch.post_base, "VPL", 70, {"event_id": "E1", "agg": "AAA", "rows": [rec]})
        self.refuse("E03", he.readings, 250, "E1", "AAA", self.a)                        # event still running
        self.refuse("E01", self.ch.post_read, "AAA", 400, {"event_id": "E1", "agg": "AAA", "rows": []})

    def ready(self):
        self.he.baselines(50, "E1", "AAA", self.b)
        self.he.readings(400, "E1", "AAA", {s: v for s, v in self.a.items() if s != self.slots[5]})
        self.he.readings(400, "E1", "AAA", {self.slots[5]: 0}, "PROVISIONAL", "R02")

    def test_provisional_then_settle(self):
        he, s5 = self.he, self.slots[5]
        self.ready()
        self.refuse("E09", he.credits, 500, "E1", "AAA", self.slots)                     # zero placeholder never pays
        he.readings(450, "E1", "AAA", {s5: 7000}, "FINAL", "R02")
        self.refuse("E08", he.settle, 500, "S", "AAA", "E1", "E1/AAA/1")                # no credits yet
        he.credits(500, "E1", "AAA", self.slots)
        he.readings(510, "E1", "AAA", {s5: 7100}, "FINAL", "R02")
        self.refuse("E08", he.settle, 520, "S", "AAA", "E1", "E1/AAA/1")                # credit out of date
        he.credits(530, "E1", "AAA", [s5])
        pk = he.settle(540, "S", "AAA", "E1", "E1/AAA/1")
        due = sum(max(0, self.b[s] - (7100 if s == s5 else self.a[s])) for s in self.slots)
        self.assertEqual(check_packet(self.ch, "AAA", pk)["M"], str(210 * due))
        self.refuse("E11", he.settle, 550, "S", "AAA", "E1", "E1/AAA/2")
        self.refuse("E01", self.ch.ack, "BBB", 560, {"settlement_id": "E1/AAA/1"})
        # a single customer's later correction may not go out on its own
        he.readings(600, "E1", "AAA", {s5: 7300}, "FINAL", "R01")
        he.credits(600, "E1", "AAA", [s5])
        self.refuse("GATE", he.settle, 610, "S", "AAA", None, "C/AAA/1", [{"event_id": "E1", "slot": s5}])

    def test_event_held_by_the_gate_is_carried_whole(self):
        he, big = self.he, self.slots[1]
        self.b[big] = 900000                                                             # one customer over 15 percent
        self.ready()
        he.readings(450, "E1", "AAA", {self.slots[5]: 7000}, "FINAL", "R02")
        he.credits(500, "E1", "AAA", self.slots)
        self.refuse("GATE", he.settle, 510, "S", "AAA", "E1", "E1/AAA/1")
        self.ch.put_event("VPL", 600, {"event_id": "E2", "season": "S", "mode": "LIVE", "rate": 210,
                                       "notice_ts": 700, "start_ts": 800, "end_ts": 900})
        he.baselines(650, "E2", "AAA", {s: 800000 for s in self.slots})
        he.readings(950, "E2", "AAA", {s: 100000 for s in self.slots})
        he.credits(960, "E2", "AAA", self.slots)
        carry = [{"event_id": "E1", "slot": s} for s in self.slots]
        self.refuse("E12", he.settle, 970, "S", "AAA", "E2", "E2/AAA/1", carry[1:])
        self.refuse("E12", he.settle, 970, "S", "AAA", "E2", "E2/AAA/1", carry, 100)     # nothing was paid before
        p = check_packet(self.ch, "AAA", he.settle(970, "S", "AAA", "E2", "E2/AAA/1", carry))
        due = 18 * 700000 + sum(max(0, self.b[s] - (7000 if s == self.slots[5] else self.a[s])) for s in self.slots)
        self.assertEqual(p["M"], str(210 * due))

    def test_batch_limit(self):
        row = {"slot": "x", "C": "", "salt": "", "rev": 1, "status": "FINAL", "code": ""}
        rows = [dict(row, slot="AAA-%04d" % i) for i in range(201)]
        self.refuse("E10", self.ch.post_credit, "VPL", 1, {"event_id": "E1", "agg": "AAA", "rows": rows}, b"")


class WhyNotV04(unittest.TestCase):
    """The two breaks in the v0.4 draft, on invented readings."""

    def setUp(self):
        self.h = int.from_bytes(hashlib.sha256(b"VPL-FLEXHOURS-PILOT-H").digest(), "big")
        self.H = fh.mul(self.h, fh.G)

    def com(self, v, r):
        return fh.add(fh.mul(v, fh.G), fh.mul(r, self.H))

    def test_total_can_be_opened_to_any_number(self):
        s, r = 300000, fh.fresh_nonce()
        false_s = 100000
        false_r = (r + (s - false_s) * pow(self.h, fh.Q - 2, fh.Q)) % fh.Q
        self.assertEqual(self.com(s, r), self.com(false_s, false_r))

    def test_repost_shows_the_change(self):
        r = int.from_bytes(hmac.new(b"k" * 32, b"EV|A", hashlib.sha256).digest(), "big") % fh.Q
        c1, c2 = self.com(0, r), self.com(4321, r)           # code R02: zero, then the reading
        diff, n, acc = fh.sub(c2, c1), 0, fh.INF
        while acc != diff:
            acc, n = fh.add(acc, fh.G), n + 1
        self.assertEqual(n, 4321)                            # found from the two ledger records alone

    def test_v1_repost_shows_nothing_usable(self):
        k = b"k" * 32
        a = ("c", "s", "AAA", "E1", "AAA-0001", "A")
        self.assertNotEqual(fh.blinding(k, *a, 1, b"1" * 16), fh.blinding(k, *a, 2, b"2" * 16))
        self.assertNotEqual(fh.blinding(k, *a, 1, b"1" * 16), fh.blinding(k, *a, 1, b"2" * 16))

    def test_log_of_new_h_is_not_the_label_hash(self):
        for m in (fh.H_MSG, fh.H_DST, fh.H_DST + fh.H_MSG):
            self.assertNotEqual(fh.mul(int.from_bytes(hashlib.sha256(m).digest(), "big"), fh.G), fh.H)


if __name__ == "__main__":
    unittest.main(verbosity=2)
