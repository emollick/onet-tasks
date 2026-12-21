"""
Tests for ppr_curves.py. Standard library unittest, nothing to install.

    python test_ppr_curves.py                          calculations and rules
    PPR_EXTRACT=/path/to/extract python test_ppr_curves.py    also rebuilds PPR-2025-F

The second form needs the spring 2026 extract or a later one, because it goes back to
the database as it stood on 17 October 2025.
"""
import contextlib
import csv
import io
import os
import tempfile
import unittest
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy.stats import CensoredData, ecdf

import ppr_curves as p

HERE = Path(__file__).resolve().parent
EXTRACT = os.environ.get("PPR_EXTRACT")
WATCHED = -1      # entry value for a device followed from implant


# ------------------------------------------------------------------ estimators

class KaplanMeier(unittest.TestCase):
    def test_by_hand(self):
        # 5 devices; fail at 10 and 30; one censored at 10 (still at risk at 10), 20, 40
        km = p.kaplan_meier([WATCHED] * 5, [10, 10, 20, 30, 40], [1, 0, 0, 1, 0])
        self.assertEqual(list(km.n), [5, 2])
        np.testing.assert_allclose(km.s, [4 / 5, 4 / 5 * 1 / 2])
        np.testing.assert_allclose(km.greenwood, [1 / 20, 1 / 20 + 1 / 2])

    def test_late_entry_by_hand(self):
        # second device joins on day 15, so only 2 are at risk on day 10, then 2 on day 30
        km = p.kaplan_meier([WATCHED, 15, WATCHED], [10, 40, 30], [1, 0, 1])
        self.assertEqual(list(km.n), [2, 2])
        np.testing.assert_allclose(km.s, [1 / 2, 1 / 4])

    def test_not_at_risk_on_day_of_entry(self):
        self.assertEqual(p.at_risk(np.array([15]), np.array([40]), 15), 0)
        self.assertEqual(p.at_risk(np.array([15]), np.array([40]), 16), 1)

    def test_day_zero_counts(self):
        km = p.kaplan_meier([WATCHED] * 4, [0, 50, 60, 70], [1, 0, 0, 0])
        np.testing.assert_allclose(km.s, [3 / 4])

    def test_agrees_with_scipy(self):
        rng = np.random.default_rng(3)
        fail, cens = np.ceil(rng.exponential(900, 300)), np.ceil(rng.uniform(1, 1500, 300))
        time, event = np.minimum(fail, cens), fail <= cens
        km = p.kaplan_meier(np.full(300, WATCHED), time, event)
        ref = ecdf(CensoredData(uncensored=time[event], right=time[~event])).sf
        limits = ref.confidence_interval(0.95, method="log-log")
        for t in (100, 400, 900):
            s, lo, hi = p.survival_at(km, t)
            self.assertAlmostEqual(s, float(ref.evaluate(t)), 12)
            self.assertAlmostEqual(lo, float(limits.low.evaluate(t)), 9)
            self.assertAlmostEqual(hi, float(limits.high.evaluate(t)), 9)

    def test_late_entry_removes_the_bias(self):
        # devices that failed before their patient could enroll are never seen
        rng = np.random.default_rng(11)
        n = 40000
        life, joined = rng.exponential(8 * p.YEAR, n), rng.uniform(0, 6 * p.YEAR, n)
        joined[:8000] = WATCHED
        seen = life > joined
        entry, time = joined[seen], np.minimum(life[seen], 9 * p.YEAR)
        event = life[seen] <= 9 * p.YEAR
        truth = np.exp(-4 / 8)
        new = p.survival_at(p.kaplan_meier(entry, time, event), 4 * p.YEAR)[0]
        old = p.survival_at(p.kaplan_meier(np.full(len(time), WATCHED), time, event), 4 * p.YEAR)[0]
        self.assertAlmostEqual(new, truth, delta=0.01)
        self.assertGreater(old, truth + 0.05)

    def test_no_events_no_limits(self):
        s, lo, hi = p.survival_at(p.kaplan_meier([WATCHED], [400], [0]), 365.25)
        self.assertEqual(s, 1.0)
        self.assertTrue(np.isnan(lo) and np.isnan(hi))


class CumulativeIncidence(unittest.TestCase):
    R = ["A", "B"]

    def test_by_hand(self):
        # 4 devices: A at 1, B at 2, censored at 3, A at 4
        c = p.cumulative_incidence([WATCHED] * 4, [1, 2, 3, 4], ["A", "B", None, "A"], self.R)
        np.testing.assert_allclose(c.A, [1 / 4, 1 / 4, 1 / 4 + 1 / 2])
        np.testing.assert_allclose(c.B, [0, 1 / 4, 1 / 4])
        np.testing.assert_allclose(c.in_service, [3 / 4, 1 / 2, 0], atol=1e-15)

    def test_always_adds_to_one(self):
        rng = np.random.default_rng(5)
        entry = np.where(rng.random(500) < 0.5, WATCHED, rng.integers(1, 800, 500))
        time = np.maximum(entry, 0) + rng.integers(1, 1500, 500)
        reason = rng.choice(np.array(p.REASONS + [None], object), 500)
        c = p.cumulative_incidence(entry, time, reason)
        np.testing.assert_allclose(c[p.REASONS].sum(axis=1) + c.in_service, 1)

    def test_one_reason_is_one_minus_survival(self):
        t = [3, 5, 5, 8, 9]
        c = p.cumulative_incidence([WATCHED] * 5, t, ["A", "A", None, "A", None], self.R)
        km = p.kaplan_meier([WATCHED] * 5, t, [1, 1, 0, 1, 0])
        np.testing.assert_allclose(c.A, 1 - km.s)


class WeibullFit(unittest.TestCase):
    @staticmethod
    def sample(shape, life, n, late, seed):
        """Draws from the Weibull given survival to entry, which is what late entry means."""
        rng = np.random.default_rng(seed)
        entry = np.where(rng.random(n) < late, rng.uniform(0.1, 5, n), 0)
        t = life * ((entry / life) ** shape - np.log(rng.random(n))) ** (1 / shape)
        end = entry + rng.uniform(1, 9, n)
        e = np.where(entry > 0, entry * p.YEAR, WATCHED)
        return e, np.minimum(t, end) * p.YEAR, t <= end

    def test_recovers_known_values_with_late_entry(self):
        for shape in (0.7, 1.0, 2.0):
            w = p.fit_weibull(*self.sample(shape, 12, 20000, 0.6, 7))
            self.assertAlmostEqual(w.shape[0], shape, delta=0.05 * shape)
            self.assertAlmostEqual(w.life[0], 12, delta=0.8)
            self.assertAlmostEqual(w.survival(10)[0], np.exp(-(10 / 12) ** shape), delta=0.015)

    def test_limits_cover_about_95_percent(self):
        hits, n = np.zeros(2), 200
        for i in range(n):
            w = p.fit_weibull(*self.sample(1.7, 25, 600, 0.4, 100 + i))
            s = w.survival(10)
            hits += [w.shape[1] <= 1.7 <= w.shape[2], s[1] <= np.exp(-(10 / 25) ** 1.7) <= s[2]]
        self.assertTrue((hits / n > 0.90).all() and (hits / n < 0.99).all(), hits / n)

    def test_day_zero_kept_out_of_shape_but_in_survival(self):
        e, t, d = self.sample(1.8, 15, 2000, 0, 9)
        plain = p.fit_weibull(e, t, d)
        dead = p.fit_weibull(np.append(e, [WATCHED] * 20), np.append(t, [0] * 20), np.append(d, [True] * 20))
        self.assertAlmostEqual(plain.shape[0], dead.shape[0], 9)
        self.assertAlmostEqual(dead.survival(10)[0], plain.survival(10)[0] * 2000 / 2020, 9)

    def test_too_few(self):
        self.assertIsNone(p.fit_weibull([WATCHED] * 50, [400] * 50, [1] * 4 + [0] * 46))


# ------------------------------------------------- rules, on a small made-up extract

MODELS = [("AR-1", "Alpha", "IPG"), ("AL-1", "Lead A", "LEAD")]


def write_extract(folder, patients, devices, events=(), visits=(), cec=(), rpa=()):
    def table(name, head, rows):
        with open(Path(folder) / f"{name}.csv", "w", newline="") as f:
            csv.writer(f).writerows([head.split(","), *rows])
    table("registry_patients", "pt_id,enroll_dt,exit_dt,exit_reason,exit_entered_dt", patients)
    table("registry_devices", "device_sn,pt_id,component,model_no,implant_dt,entered_dt", devices)
    table("registry_events", "event_id,device_sn,pt_id,event_dt,site_reason,disposition,entered_dt", events)
    table("registry_visits", "pt_id,visit_dt,entered_dt", visits)
    table("cec_decisions", "event_id,decision_no,decision_dt,category", cec)
    wb = openpyxl.Workbook()
    for row in [["Log"], ["Printed"], [], ["RMA no.", "Device serial", "Received", "Status", "Report date",
                                           "Finding code", "Finding"]]:
        wb.active.append(row)
    for row in rpa:
        wb.active.append([pd.Timestamp(v).to_pydatetime() if i in (2, 4) and v else v for i, v in enumerate(row)])
    wb.save(Path(folder) / "rpa_log.xlsx")
    dd = openpyxl.Workbook()
    sheets = {"Models": [["Model no.", "Name in report", "Component"], *MODELS],
              "Site reasons": [["site_reason", "Report category"], ["Device not working", "Malfunction"],
                               ["Battery depleted", p.BATTERY], ["Infection", "Infection / pocket"]],
              "Finding codes": [["Finding code", "Finding", "Report category"], ["F11", "Weld", "Malfunction"],
                                ["F41", "Depleted", p.BATTERY], ["F90", "None", "Not decided by analysis"]]}
    for name, rows in sheets.items():
        ws = dd.create_sheet(name)
        for row in rows:
            ws.append(row)
    dd.save(Path(folder) / "data_dictionary.xlsx")


class Rules(unittest.TestCase):
    def run_one(self, cutoff="2023-12-31", lock=None, patients=None, devices=None, **kw):
        patients = patients or [("P1", "2020-01-01", "", "", "")]
        devices = devices or [("S1", "P1", "IPG", "AR-1", "2020-01-10", "2020-01-12")]
        kw.setdefault("visits", [("P1", "2022-06-01", "2022-06-02"), ("P1", "2024-03-01", "2024-03-02")])
        with tempfile.TemporaryDirectory() as tmp:
            write_extract(tmp, patients, devices, **kw)
            return p.build_run(p.read_extract(tmp), cutoff, lock)

    EVENT = [("E1", "S1", "P1", "2021-01-09", "Battery depleted", "Explanted - replaced", "2021-01-20")]

    def category(self, **kw):
        return self.run_one(events=self.EVENT, **kw).events.category.iloc[0]

    def test_site_reason_when_nothing_else(self):
        self.assertEqual(self.category(), p.BATTERY)

    def test_cec_over_site_and_latest_decision_stands(self):
        cec = [("E1", 2, "2021-06-01", "Other"), ("E1", 1, "2021-03-01", "Malfunction")]
        self.assertEqual(self.category(cec=cec), "Other")
        self.assertEqual(self.category(cec=cec, lock="2024-01-31"), "Other")
        # an early lock must not see the second decision
        self.assertEqual(self.category(cec=cec, cutoff="2021-03-31", lock="2021-04-15"), "Malfunction")

    def test_laboratory_over_cec_unless_it_cannot_decide(self):
        cec = [("E1", 1, "2021-03-01", "Other")]
        rma = lambda code, when="2021-04-01", no="R1": (no, "S1", "2021-02-01", "Complete", when, code, "")
        self.assertEqual(self.category(cec=cec, rpa=[rma("F11")]), "Malfunction")
        self.assertEqual(self.category(cec=cec, rpa=[rma("F90")]), "Other")
        self.assertEqual(self.category(cec=cec, rpa=[rma("F41", "2021-07-01", "R1-A"), rma("F11")]), p.BATTERY)
        self.assertEqual(self.category(cec=cec, rpa=[("R1", "S1", "2021-02-01", "In analysis", None, None, None)]),
                         "Other")

    def test_laboratory_finding_belongs_to_the_removal(self):
        ev = [("E0", "S1", "P1", "2020-06-01", "Infection", "Left in service - reprogrammed", "2020-06-02")]
        r = self.run_one(events=ev + self.EVENT, rpa=[("R1", "S1", "2021-02-01", "Complete", "2021-04-01", "F11", "")])
        self.assertEqual(r.devices.time.iloc[0], 365)

    def test_malfunction_without_removal_still_fails(self):
        ev = [("E1", "S1", "P1", "2021-01-09", "Device not working", "Left in service - reprogrammed", "2021-01-10")]
        d = self.run_one(events=ev).devices.iloc[0]
        self.assertTrue(d.failed)
        self.assertEqual(d.time, 365)
        self.assertTrue(pd.isna(d.reason))
        self.assertGreater(d.removal_time, 365)

    def test_last_contact_respects_cutoff_and_lock(self):
        self.assertEqual(self.run_one().devices.last_dt.iloc[0], pd.Timestamp("2022-06-01"))
        self.assertEqual(self.run_one(cutoff="2024-03-01").devices.last_dt.iloc[0], pd.Timestamp("2024-03-01"))
        self.assertEqual(self.run_one(cutoff="2022-05-31").devices.time.iloc[0], 0)

    def test_death(self):
        r = self.run_one(patients=[("P1", "2020-01-01", "2022-08-01", "Death", "2022-09-01")])
        self.assertEqual(r.devices.reason.iloc[0], p.DIED)
        self.assertEqual(r.devices.removal_time.iloc[0], (pd.Timestamp("2022-08-01") - pd.Timestamp("2020-01-10")).days)

    def test_out_before_enrollment_is_not_counted(self):
        r = self.run_one(patients=[("P1", "2021-05-01", "", "", "")], events=self.EVENT)
        self.assertFalse(r.devices.in_survival.iloc[0] or r.devices.in_removal.iloc[0])

    def test_enters_on_enrollment(self):
        r = self.run_one(patients=[("P1", "2020-01-20", "", "", "")])
        self.assertEqual(r.devices.entry.iloc[0], 10)

    def test_twenty_at_risk(self):
        e = np.full(40, WATCHED)
        t = np.array([400] * 20 + [800] * 20)
        self.assertEqual(p.reported_years(e, t), 2)
        self.assertEqual(p.reported_years(e[1:], np.sort(t)[:-1]), 1)
        self.assertEqual(p.reported_years(e[:19], t[:19]), 0)

    def stops(self, word, **kw):
        with self.assertRaises(p.ExtractError) as err:
            self.run_one(**kw)
        self.assertIn(word, str(err.exception))

    def test_stops_on_what_it_cannot_place(self):
        dev = lambda sn, model="AR-1", comp="IPG": (sn, "P1", comp, model, "2020-01-10", "2020-01-12")
        self.stops("model not in", devices=[dev("S1", "AR-9")])
        self.stops("serial number used twice", devices=[dev("S1"), dev("S1")])
        self.stops("component does not match", devices=[dev("S1", comp="LEAD")])
        self.stops("site reason", events=[(*self.EVENT[0][:4], "Fell out", *self.EVENT[0][5:])])
        self.stops("event before implant", events=[(*self.EVENT[0][:3], "2019-01-01", *self.EVENT[0][4:])])
        self.stops("not YYYY-MM-DD", visits=[("P1", "06/01/2022", "2022-06-02")])
        self.stops("before the cut-off", lock="2023-01-01")


# ------------------------------------------------- the real extract

@unittest.skipUnless(EXTRACT, "set PPR_EXTRACT to the extract folder to run these")
class RealExtract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            cls.t = p.produce(EXTRACT, tmp, [(pd.Timestamp("2025-09-30"), pd.Timestamp("2025-10-17"))],
                              HERE / "published_2025F.csv")
            cls.files = {f.name: f.stat().st_size for f in Path(tmp).iterdir()}
            cls.head = {n: (Path(tmp) / n).read_text().splitlines()[0]
                        for n in ("survival_by_year.csv", "removal_by_year.csv")}

    def test_old_method_rebuilds_every_published_figure(self):
        c = self.t["old_vs_new_method"]
        c = c[c.published.notna()]
        self.assertEqual(len(c), 335)
        self.assertLessEqual((c.old_method - c.published).abs().max(), 0.05 + 1e-9)

    def test_models_never_enrolled_late_do_not_change(self):
        c = self.t["old_vs_new_method"]
        c = c[(c.table == "survival") & c.model.isin(["Solace", "Arc-8S"])]
        self.assertGreater(len(c), 0)
        self.assertLess(c.new_minus_old.abs().max(), 1e-9)

    def test_removal_never_passes_100(self):
        r = self.t["removal_by_year"].dropna(subset="pct")
        self.assertLessEqual(r.groupby(["model", "year"]).pct.sum().max(), 100)

    def test_layout_is_appendix_a(self):
        self.assertEqual(self.head["survival_by_year.csv"], "cut_off,component,model,year,devices,malfunctions,"
                         "at_risk,survival_pct,lower_pct,upper_pct,note")
        self.assertEqual(self.head["removal_by_year.csv"], "cut_off,model,year,reason,pct,note")
        self.assertGreater(self.files["chart_book.pdf"], 10000)


if __name__ == "__main__":
    unittest.main()
