"""Checks on a small made-up site. Run from the tankrec folder:
   python -m unittest discover tests
"""
import csv
import datetime as dt
import os
import sys
import tempfile
import unittest
import zipfile

import openpyxl

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tankrec  # noqa: E402
from tr_calc import Calc, assign  # noqa: E402
from tr_correct import COLUMNS  # noqa: E402
from tr_db import connect  # noqa: E402

D0 = dt.date(2026, 3, 31)
SALE = 100.0     # gallons a day of 85 and of 87; none of 91


def day(i):
    return D0 + dt.timedelta(days=i)


class Site:
    """Site 01: 85 in T1, 91 in T2, one dispenser that blends 87. All fuel is at 60 F."""

    def __init__(self, days=61):
        self.n = days
        self.level = {1: [], 2: []}
        self.skip_poll, self.skip_tot, self.late = set(), set(), set()
        self.bills = [("B1", 0, day(10), 3000, ""), ("B2", 0, day(40), 3000, "")]
        self.drops = {10: 3000, 40: 3000}
        self.reset = None
        a, b = 8000.0, 5000.0
        for i in range(days):
            if i:
                a += self.drops.get(i, 0) - SALE - SALE * 2 / 3
                b -= SALE / 3
            self.level[1].append(round(a))
            self.level[2].append(round(b))

    def poll(self, i, complete=True):
        at = dt.datetime.combine(day(i), dt.time(23, 58))
        if i in self.late:
            at = dt.datetime.combine(day(i + 1), dt.time(0, 17))
        f = lambda t: "%s %2d, %d %2d:%02d %s" % (t.strftime("%b").upper(), t.day, t.year, t.hour % 12 or 12,
                                                  t.minute, "PM" if t.hour > 11 else "AM")
        out = ["I20100", f(at), "", "PLATEAU CREEK 01", "", "IN-TANK INVENTORY", ""]
        for t, name in ((1, "UNLEADED 85"), (2, "PREMIUM 91")):
            g = self.level[t][i]
            out.append("  %d  %-17s%8d%10d%9d%9.2f%9.2f%9.2f" % (t, name, g, g, 10000 - g, g / 100, 0, 60))
        out += ["", "I20200", "T 1:UNLEADED 85"]
        for j, q in self.drops.items():
            if j <= i:
                s = dt.datetime.combine(day(j), dt.time(8, 0))
                h = self.level[1][j - 1]
                out.append("      END: %s  %8d %8d 0.00 60.00 %.2f" % (f(s + dt.timedelta(minutes=10)), h + q, h + q, (h + q) / 100))
                out.append("    START: %s  %8d %8d 0.00 60.00 %.2f" % (f(s), h, h, h / 100))
        return "\n".join(out + (["*** POLL COMPLETE 2 TANKS ***", ""] if complete else []))

    def write(self, folder, tag="A", first=0, last=None):
        last = self.n if last is None else last
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Sites"
        for r in (["site", "name"], ["01", "Test"]):
            ws.append(r)
        ws = wb.create_sheet("Tanks")
        ws.append(["site", "tank", "product", "capacity_gal", "diameter_in", "remarks"])
        ws.append(["01", 1, "Unleaded 85 (E10)", 10000, 100, None])
        ws.append(["01", 2, "Premium 91 (E10)", 10000, 100, None])
        ws = wb.create_sheet("Dispensers")
        ws.append(["site", "disp", "grades", "remarks"])
        ws.append(["01", 1, "85 / 87 / 91", None])
        wb.save(os.path.join(folder, "site_tank_master.xlsx"))
        with open(os.path.join(folder, "tank_charts.csv"), "w") as f:
            f.write("site,tank,height_in,gallons\n")
            for t in (1, 2):
                for h in range(101):
                    f.write("01,%d,%d,%d\n" % (t, h, h * 100))
        with zipfile.ZipFile(os.path.join(folder, "atg_polls_%s.zip" % tag), "w") as z:
            for i in range(first, last):
                z.writestr("S01_%s.txt" % day(i).strftime("%Y%m%d"), self.poll(i, i not in self.skip_poll))
        with open(os.path.join(folder, "pump_totals_%s.csv" % tag), "w") as f:
            f.write("site,disp,grade,read_dt,totalizer_gal\n")
            for i in range(first, last):
                if i in self.skip_tot:
                    continue
                for g, q, base in (("85", SALE, 999000.0), ("87", SALE, 100.0), ("91", 0, 5.0)):
                    v = (base + q * i) % 1000000
                    if self.reset and g == "85" and i >= self.reset:
                        v = 1.0 + q * (i - self.reset) + SALE - 50
                    f.write("01,1,%s,%s 23:58,%.1f\n" % (g, day(i).strftime("%m/%d/%Y"), v))
        self.write_bills(folder, tag)

    def write_bills(self, folder, tag):
        with open(os.path.join(folder, "bol_lines_%s.csv" % tag), "w") as f:
            f.write("bol_no,rev,load_dt,rack,site,product,gross_gal,temp_f,api,net_gal_60,truck,driver,entered,status\n")
            for no, rev, d, q, st in self.bills:
                f.write("%s,%d,%s 06:00,GJ,01,E10 85 OCT,%d,60,58,%d,T,X,%s,%s\n" % (
                    no, rev, d.strftime("%m/%d/%Y"), q, q, d.strftime("%m/%d/%Y"), st))


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name
        self.db = os.path.join(self.dir, "t.db")

    def tearDown(self):
        for h in tankrec.log.handlers:
            h.close()
        tankrec.log.handlers[:] = []
        self.tmp.cleanup()

    def folder(self, name="in"):
        p = os.path.join(self.dir, name)
        os.makedirs(p, exist_ok=True)
        return p

    def run_(self, *args):
        return tankrec.main(list(args) + ["--db", self.db])

    def load(self, site, name="in", **kw):
        site.write(self.folder(name), **kw)
        return self.run_("load", self.folder(name))

    def month(self, m, tank="1"):
        con = connect(self.db)
        try:
            rep, _ = tankrec.get_month(con, Calc(con), m)
            return [r for r in rep["summary"] if r["tank"] == tank][0], rep
        finally:
            con.close()

    def correct(self, **kw):
        p = os.path.join(self.dir, "c.csv")
        with open(p, "w", newline="") as f:
            w = csv.DictWriter(f, COLUMNS, restval="")
            w.writeheader()
            w.writerow(dict(dict(corr_id="C1", reason="r", evidence="e", entered_by="x"), **kw))
        return self.run_("correct", p)

    def test_month_blend_rollover(self):
        self.assertEqual(self.load(Site()), 0)
        r, _ = self.month("2026-04")
        self.assertAlmostEqual(r["sales"], 30 * SALE * 5 / 3, delta=1)     # 85 plus two thirds of 87
        self.assertEqual((r["receipts"], r["result"]), (3000, "Pass"))
        self.assertLess(abs(r["variance"]), 2)
        self.assertAlmostEqual(self.month("2026-04", "2")[0]["sales"], 30 * SALE / 3, delta=1)

    def test_files_twice_and_in_any_order(self):
        s = Site()
        self.load(s, "b", tag="B", first=30)
        self.load(s, "a", tag="A", last=35)
        self.load(s, "b")
        got = self.month("2026-04")[0], self.month("2026-05")[0]
        self.db = os.path.join(self.dir, "u.db")
        self.load(s, "all")
        self.assertEqual(got, (self.month("2026-04")[0], self.month("2026-05")[0]))

    def test_missing_readings_are_carried(self):
        s = Site()
        s.skip_poll, s.skip_tot, s.late = {12}, {15}, {20}
        self.assertEqual(self.load(s), 0)
        r, rep = self.month("2026-04")
        self.assertLess(abs(r["variance"]), 2)
        d = {x["date"]: x for x in rep["daily"] if x["tank"] == "1"}
        self.assertIsNone(d["2026-04-12"]["physical"])
        self.assertLess(abs(d["2026-04-13"]["variance"]), 2)
        self.assertEqual(d["2026-04-15"]["sales"], 0)
        self.assertAlmostEqual(d["2026-04-16"]["sales"], 2 * SALE * 5 / 3, delta=0.2)
        self.assertIsNotNone(d["2026-04-20"]["physical"])                  # poll at 00:17 next day
        self.assertEqual(len([e for e in rep["exceptions"] if e["category"] == "Gap"]), 2)

    def test_revisions_voids_repeats(self):
        s = Site()
        s.bills += [("B1", 1, day(10), 2990, ""), ("B3", 0, day(11), 3000, "VOID"), ("B2", 0, day(40), 3000, "")]
        self.load(s)
        self.assertEqual(self.month("2026-04")[0]["receipts"], 2990)
        self.assertEqual(self.month("2026-05")[0]["receipts"], 3000)

    def test_month_end_gap_loses_nothing(self):
        s = Site()
        s.skip_poll = {30}
        self.load(s)
        a, b = self.month("2026-04")[0], self.month("2026-05")[0]
        self.assertEqual(b["opening"], a["physical"])
        self.assertAlmostEqual(a["sales"] + b["sales"], 60 * SALE * 5 / 3, delta=2)
        # closed on the short month, then the missing poll turns up: still nothing lost
        self.run_("close", "2026-04")
        s.skip_poll = set()
        self.load(s, "late", tag="L", first=30, last=31)
        c, d = self.month("2026-04")[0], self.month("2026-05")[0]
        self.assertEqual(a, c)
        self.assertAlmostEqual(d["sales"], b["sales"], delta=0.2)

    def test_closed_month_is_fixed(self):
        s = Site()
        bills, s.bills = s.bills, s.bills[1:]
        self.load(s)
        before = self.month("2026-04")[0]
        self.assertEqual(before["receipts"], 0)
        self.assertEqual(self.run_("close", "2026-04"), 0)
        self.assertEqual(self.run_("close", "2026-04"), 1)
        s.bills = bills
        s.write_bills(self.folder("late"), "L")
        self.assertEqual(self.run_("load", self.folder("late")), 0)
        self.assertEqual(self.month("2026-04")[0], before)
        con = connect(self.db)
        ch = Calc(con).closed_changes()
        con.close()
        self.assertEqual([(c["month"], c["tank"], c["diff"]["receipts"]) for c in ch], [("2026-04", "1", 3000)])
        self.assertEqual(self.run_("report", "2026-05", "--out", self.dir), 0)
        ws = openpyxl.load_workbook(os.path.join(self.dir, "tankrec_2026-05.xlsx"))["Exceptions"]
        self.assertEqual(ws["A2"].value, "Closed month changed")

    def test_unfinished_month(self):
        self.load(Site(days=20))
        self.assertEqual(self.month("2026-04")[0]["result"], "Not complete")
        self.assertEqual(self.run_("close", "2026-04"), 1)

    def test_head_change(self):
        s = Site()
        s.reset = 20
        self.load(s)
        self.assertGreater(abs(self.month("2026-04")[0]["variance"]), 60)      # a reset is not a rollover
        old = (999000 + SALE * 19) % 1000000 + 50
        self.assertEqual(self.correct(kind="meter_change", site="01", disp="1", grade="85", date=day(20).isoformat(),
                                      original=str(old), corrected="1.0"), 0)
        r = self.month("2026-04")[0]
        self.assertLess(abs(r["variance"]), 2)
        self.assertEqual(r["corrected"], "Y")

    def test_correction_must_fit_the_record(self):
        self.load(Site())
        self.assertEqual(self.correct(kind="bol_value", record="B1/0", product="E10 85 OCT", field="net_gal_60",
                                      original="2500", corrected="2990"), 1)
        self.assertEqual(self.correct(kind="bol_value", record="B1/0", product="E10 85 OCT", field="net_gal_60",
                                      original="3000", corrected="2990"), 0)
        self.assertEqual(self.month("2026-04")[0]["receipts"], 2990)

    def test_bad_input_gives_exit_code_1(self):
        f = self.folder()
        self.assertEqual(self.run_("load", f), 1)
        Site().write(f)
        with open(os.path.join(f, "atg_polls_bad.zip"), "wb") as z:
            z.write(b"PK not a zip")
        with open(os.path.join(f, "pump_totals_A.csv"), "a") as z:
            z.write("01,1,85,06/01/2026 23:5")
        self.assertEqual(self.run_("load", f), 1)
        self.assertEqual(self.month("2026-04")[0]["result"], "Pass")           # the good files went in
        os.remove(os.path.join(f, "atg_polls_bad.zip"))
        self.assertEqual(self.run_("load", f), 0)

    def test_assignment(self):
        self.assertEqual(assign([[4, 1, 3], [2, 0, 5], [3, 2, 2]]), [1, 0, 2])


if __name__ == "__main__":
    unittest.main()
