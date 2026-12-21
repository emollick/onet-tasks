"""Checks against answers printed in the manuals, the flume report and the Rules.

Run from the program folder:  python -m unittest discover tests
"""
import datetime as dt
import sys
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pbid import billing, levels, radio                       # noqa: E402
from pbid.common import Settings, rounded                     # noqa: E402

S = Settings()
OLD = ":12318L40722060808091De??}@@B///@Mg@O?@O}@Oz@O|*503E"
NEW = ":12402L01825042214242Ah@PQ@PP`PP`PP@PT@PVp@@W??O?|@@@@IZ@I]@I[@I^p@@@IV*22B2"


class Tessel(unittest.TestCase):
    def test_check_code(self):
        self.assertEqual(radio.check_code("123456789"), 0x29B1)
        self.assertEqual(radio.decode(OLD.replace("@Mg", "@Mh"))[1], "check code")

    def test_manual_example(self):
        f, bad = radio.decode(OLD)
        self.assertIsNone(bad)
        self.assertEqual((f.station, f.firmware, f.seq, f.volts), (12, 318, 407, 12.7))
        self.assertEqual([a[1] for a, _ in f.levels], [1020, 1018, 1021, 1023, 871, None, 2, -3])

    def test_bulletin_example(self):
        f, bad = radio.decode(NEW)
        self.assertIsNone(bad)
        self.assertTrue(f.keyed and not f.daylight and not f.metric and not f.unset)
        self.assertEqual([a for a, _ in f.levels],
                         [(0, 1041), (0, 1040), (2, 1040), (2, 1040), (0, 1044), (0, 1046), (3, None), (1, 32767)])
        self.assertEqual([b[1] for _, b in f.levels], [-4, 0, 602, 605, 603, 606, None, 598])


class Flume(unittest.TestCase):
    def test_table_2(self):
        for w, row in {2: (2.73, 8.00, 15.00), 3: (4.05, 12.00, 22.64), 4: (5.36, 16.00, 30.34)}.items():
            for ha, q in zip((0.5, 1.0, 1.5), row):
                self.assertAlmostEqual(levels.free_flow(w, ha), q, delta=0.006)

    def test_table_4_from_table_column(self):
        for w, ha, hb, q in [(2, .62, .21, 3.81), (3, 1.15, .66, 14.94), (3, 1.12, .63, 14.33), (4, 1.06, .62, 17.54),
                             (4, 1.04, .79, 16.68), (4, 1.00, .86, 14.51)]:
            self.assertAlmostEqual(levels.free_flow(w, ha) * levels.share(S, hb / ha), q, delta=0.011)


class Rules(unittest.TestCase):
    def run_of(self, af, rate=320, hours=30, est=0.0):
        r = types.SimpleNamespace(rate=rate, hours=hours, af=af, est_hours=est)
        billing.bill(r, S)
        return r

    def test_rule_7(self):
        self.assertEqual(self.run_of(20.22).ordered_af, 19.83)
        self.assertEqual((self.run_of(20.82).billed_on, self.run_of(20.82).billed_af), ("ORDER", 19.83))
        self.assertEqual((self.run_of(20.83).billed_on, self.run_of(20.83).billed_af), ("DELIVERED", 20.83))
        self.assertEqual(self.run_of(19.0, est=3.0).billed_on, "ORDER")          # exactly 10% is not more than 10%
        self.assertEqual((self.run_of(19.0, est=3.25).billed_on, self.run_of(19.0, est=3.25).billed_af), ("ESTIMATE", 19.0))
        self.assertEqual(self.run_of(25.0, est=5).billed_af, 19.83)

    def test_charge(self):
        runs = [types.SimpleNamespace(order="x", account=1, name="a", billed_af=80.0, billed_on="ORDER")]
        a = billing.charge_accounts(runs, {1: ("a", 70.8)}, (34.5, 58.0), None)[0]
        self.assertEqual((a["excess"], a["charge"]), (9.2, rounded(70.8 * 34.5 + 9.2 * 58)))

    def test_half_up(self):
        self.assertEqual((rounded(0.125), rounded(2.675), rounded(1.005)), (0.13, 2.68, 1.01))


if __name__ == "__main__":
    unittest.main()
