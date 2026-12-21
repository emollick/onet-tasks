#!/usr/bin/env python3
"""
ppr_curves.py - Product Performance Report, neurostimulation section
Method: SM-0147 Rev C.   Replaces ppr_curves.sas v2.3.

    python ppr_curves.py --extract DIR --out DIR --cutoff 2026-03-31
    python ppr_curves.py --extract DIR --out DIR --cutoff 2026-03-31 --cutoff 2025-09-30@2025-10-17

A cut-off may be followed by @ and a database lock date. The run then uses only
what had been keyed or decided by the lock date, which is how an earlier issue is
rebuilt. Without @, everything in the extract is used.

Writes survival_by_year.csv, removal_by_year.csv, weibull_fits.csv, chart_book.pdf
and run_log.txt. README.md explains the choices; test_ppr_curves.py checks them.

v3.0  2026-05-28  first Python version. Differs from v2.3 in two ways that change
                  published figures:
                  (1) a device implanted before its patient joined the registry is
                      at risk from the day of enrollment, not the day of implant;
                  (2) reasons for removal are cumulative incidences, so the
                      percentages for one stimulator and year cannot pass 100.
"""
import argparse
import hashlib
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from scipy.optimize import minimize
from scipy.stats import norm

VERSION = "3.0"
YEAR = 365.25                 # days in a year, SM-0147 5.1
MIN_AT_RISK = 20              # SM-0147 7
Z95 = norm.ppf(0.975)
WEIBULL_YEAR = 10             # year the engineers want the fit carried to
MIN_FAILURES_FOR_FIT = 5      # fewer in-service malfunctions than this: no Weibull
REGISTRY_OPENED = pd.Timestamp("2019-07-08")

MALFUNCTION = "Malfunction"
BATTERY = "Normal battery depletion"
MIGRATION = "Lead migration"
DIED = "Patient died"
REASONS = [MALFUNCTION, BATTERY, "Infection / pocket", "Inadequate pain relief", "Other", DIED]
CATEGORIES = set(REASONS[:-1]) | {MIGRATION}
COMPONENTS = ["IPG", "LEAD"]

TABLES = {  # file -> (columns the program needs, which of them are dates)
    "registry_patients": (["pt_id", "enroll_dt", "exit_dt", "exit_reason", "exit_entered_dt"],
                          ["enroll_dt", "exit_dt", "exit_entered_dt"]),
    "registry_devices": (["device_sn", "pt_id", "component", "model_no", "implant_dt", "entered_dt"],
                         ["implant_dt", "entered_dt"]),
    "registry_events": (["event_id", "device_sn", "pt_id", "event_dt", "site_reason", "disposition",
                         "entered_dt"], ["event_dt", "entered_dt"]),
    "registry_visits": (["pt_id", "visit_dt", "entered_dt"], ["visit_dt", "entered_dt"]),
    "cec_decisions": (["event_id", "decision_no", "decision_dt", "category"], ["decision_dt"]),
}
RPA_COLUMNS = {"RMA no.": "rma_no", "Device serial": "device_sn", "Received": "received_dt",
               "Status": "status", "Report date": "report_dt", "Finding code": "finding_code"}


class ExtractError(Exception):
    """Something in the extract must be settled before any figure is produced."""


# ---------------------------------------------------------------- 1. reading

@dataclass
class Extract:
    tables: dict
    models: pd.DataFrame          # index model_no; columns name, component, in dictionary order
    site_reasons: dict            # reason ticked by the site -> category
    findings: dict                # finding code -> category, None if the lab cannot decide
    last_keyed: pd.Timestamp
    hashes: dict = field(default_factory=dict)


def _to_date(series, where):
    out = pd.to_datetime(series, format="%Y-%m-%d", errors="coerce")
    bad = series.notna() & out.isna()
    if bad.any():
        raise ExtractError(f"{where}: {bad.sum()} date(s) not YYYY-MM-DD, first is {series[bad].iloc[0]!r}")
    return out


def _date_for(keys, dates):
    """Look up a date for each key, keeping the date type when nothing is found."""
    return pd.to_datetime(keys.map(dates.to_dict()))


def _sheet(path, sheet, first_header):
    """Read a sheet whose heading may sit below some title lines."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None, dtype=object)
    hit = raw.index[raw[0].astype(str).str.strip() == first_header]
    if len(hit) == 0:
        raise ExtractError(f"{path.name}, sheet {sheet}: no heading row starting with {first_header!r}")
    out = raw.loc[hit[0] + 1:].copy()
    out.columns = [str(c).strip() for c in raw.loc[hit[0]]]
    return out.dropna(how="all").reset_index(drop=True)


def read_extract(folder):
    """Read the seven files as delivered and refuse anything the method cannot place."""
    folder = Path(folder)
    names = [t + ".csv" for t in TABLES] + ["rpa_log.xlsx", "data_dictionary.xlsx"]
    missing = [n for n in names if not (folder / n).is_file()]
    if missing:
        raise ExtractError(f"Not found in {folder}: {', '.join(missing)}")
    hashes = {n: hashlib.sha256((folder / n).read_bytes()).hexdigest() for n in names}

    t = {}
    for name, (cols, dates) in TABLES.items():
        df = pd.read_csv(folder / f"{name}.csv", dtype=str)
        lost = [c for c in cols if c not in df]
        if lost:
            raise ExtractError(f"{name}.csv: column(s) missing: {', '.join(lost)}")
        df = df.apply(lambda s: s.str.strip())
        for c in dates:
            df[c] = _to_date(df[c], f"{name}.csv, {c}")
        optional = {"exit_dt", "exit_reason", "exit_entered_dt"}
        for c in cols:
            if c not in optional and df[c].isna().any():
                raise ExtractError(f"{name}.csv: {df[c].isna().sum()} blank(s) in {c}")
        t[name] = df
    t["cec_decisions"]["decision_no"] = t["cec_decisions"]["decision_no"].astype(int)

    rpa = _sheet(folder / "rpa_log.xlsx", 0, "RMA no.")
    lost = [c for c in RPA_COLUMNS if c not in rpa]
    if lost:
        raise ExtractError(f"rpa_log.xlsx: column(s) missing: {', '.join(lost)}")
    rpa = rpa.rename(columns=RPA_COLUMNS)[list(RPA_COLUMNS.values())]
    for c in ("received_dt", "report_dt"):
        rpa[c] = pd.to_datetime(rpa[c])
    for c in ("rma_no", "device_sn", "status", "finding_code"):
        rpa[c] = rpa[c].astype("string").str.strip()
    t["rpa_log"] = rpa

    # names and mappings come from the data dictionary (SM-0147 4.2)
    dd = folder / "data_dictionary.xlsx"
    m = _sheet(dd, "Models", "Model no.")
    models = pd.DataFrame({"name": m["Name in report"].values, "component": m["Component"].values},
                          index=m["Model no."].astype(str).str.strip())
    s = _sheet(dd, "Site reasons", "site_reason")
    site = dict(zip(s["site_reason"].str.strip(), s["Report category"].str.strip()))
    f = _sheet(dd, "Finding codes", "Finding code")
    findings = {k.strip(): (v.strip() if v.strip() in CATEGORIES else None)
                for k, v in zip(f["Finding code"], f["Report category"])}

    _check_extract(t, models, site, findings)
    last = max(t[n]["entered_dt"].max() for n in
               ("registry_devices", "registry_events", "registry_visits"))
    last = max(last, t["cec_decisions"].decision_dt.max(), rpa.report_dt.max(),
               t["registry_patients"].exit_entered_dt.max())
    return Extract(t, models, site, findings, last, hashes)


def _check_extract(t, models, site, findings):
    p, d, e = t["registry_patients"], t["registry_devices"], t["registry_events"]
    c, r, v = t["cec_decisions"], t["rpa_log"], t["registry_visits"]
    problems = []

    def need(ok, text, values):
        if not ok.all():
            bad = list(dict.fromkeys(values[~ok].astype(str)))
            problems.append(f"{text}: {', '.join(bad[:5])}{' ...' if len(bad) > 5 else ''}")

    need(~p.pt_id.duplicated(), "patient number used twice", p.pt_id)
    need(~d.device_sn.duplicated(), "serial number used twice", d.device_sn)
    need(~e.event_id.duplicated(), "event number used twice", e.event_id)
    need(~c.duplicated(["event_id", "decision_no"]), "CEC decision number used twice", c.event_id)
    need(d.pt_id.isin(p.pt_id), "device for a patient not in the patient table", d.device_sn)
    need(v.pt_id.isin(p.pt_id), "visit for a patient not in the patient table", v.pt_id)
    need(e.device_sn.isin(d.device_sn), "event for a device not in the device table", e.event_id)
    need(c.event_id.isin(e.event_id), "CEC decision for an unknown event", c.event_id)
    need(r.device_sn.isin(d.device_sn), "RPA report for an unknown device", r.rma_no)
    need(d.model_no.isin(models.index), "model not in the data dictionary", d.model_no)
    need(d.component == d.model_no.map(models.component), "component does not match the model", d.device_sn)
    need(e.site_reason.isin(list(site)), "site reason not in the data dictionary", e.site_reason)
    need(c.category.isin(list(CATEGORIES)), "CEC category not in SM-0147 4.1", c.category)
    done = r[r.status == "Complete"]
    need(done.finding_code.isin(list(findings)), "finding code not in the data dictionary", done.rma_no)
    need(done.report_dt.notna(), "completed RPA report without a date", done.rma_no)
    implant = _date_for(e.device_sn, d.drop_duplicates("device_sn").set_index("device_sn").implant_dt)
    need(~(e.event_dt < implant), "event before implant", e.event_id)
    need(p.exit_dt.notna() == p.exit_reason.notna(), "exit date and exit reason do not go together", p.pt_id)
    need(~p.exit_dt.notna() | p.exit_entered_dt.notna(), "exit without the date it was keyed", p.pt_id)
    if problems:
        raise ExtractError("The extract needs attention before a run:\n  - " + "\n  - ".join(problems))


# ------------------------------------------- 2. one row per device, as of a date

@dataclass
class Run:
    cutoff: pd.Timestamp
    lock: pd.Timestamp
    devices: pd.DataFrame
    events: pd.DataFrame
    checks: list


def categorize(events, cec, rpa, site_reasons, findings):
    """SM-0147 4.2: laboratory, then CEC, then the reason ticked by the site.

    cec and rpa must already be limited to the lock date. A laboratory finding is
    applied to the removal of the device, since that is what sent it to the lab.
    """
    ev = events.copy()
    rpa = rpa[rpa.status == "Complete"].sort_values(["report_dt", "rma_no"])
    finding = rpa.groupby("device_sn").finding_code.last()            # latest report stands
    decision = cec.sort_values("decision_no").groupby("event_id").category.last()
    ev["removal"] = ev.disposition.str.startswith("Explanted")
    ev["finding_code"] = ev.device_sn.map(finding).where(ev.removal)
    lab = ev.finding_code.map(findings)
    cec_cat = ev.event_id.map(decision)
    ev["category"] = lab.where(lab.notna(), cec_cat.where(cec_cat.notna(), ev.site_reason.map(site_reasons)))
    ev["decided_by"] = np.where(lab.notna(), "RPA", np.where(cec_cat.notna(), "CEC", "site"))
    return ev


def build_run(x, cutoff, lock=None):
    """Everything known by the lock date about what happened by the cut-off date."""
    cutoff = pd.Timestamp(cutoff)
    lock = pd.Timestamp(lock) if lock is not None else x.last_keyed
    if lock < cutoff:
        raise ExtractError(f"Lock date {lock:%Y-%m-%d} is before the cut-off {cutoff:%Y-%m-%d}. "
                           f"The extract is keyed through {x.last_keyed:%Y-%m-%d}.")
    if lock > x.last_keyed:
        raise ExtractError(f"Lock date {lock:%Y-%m-%d} is later than the last row keyed "
                           f"({x.last_keyed:%Y-%m-%d}).")
    t = x.tables
    pts = t["registry_patients"].copy()
    left = (pts.exit_dt <= cutoff) & (pts.exit_entered_dt <= lock)
    pts["exit_dt"], pts["exit_reason"] = pts.exit_dt.where(left), pts.exit_reason.where(left)
    dev = t["registry_devices"]
    dev = dev[(dev.entered_dt <= lock) & (dev.implant_dt <= cutoff)]
    ev = t["registry_events"]
    ev = ev[(ev.entered_dt <= lock) & (ev.event_dt <= cutoff)]
    vis = t["registry_visits"]
    vis = vis[(vis.entered_dt <= lock) & (vis.visit_dt <= cutoff)]
    cec = t["cec_decisions"]
    rpa = t["rpa_log"]
    ev = categorize(ev, cec[cec.decision_dt <= lock], rpa[rpa.report_dt <= lock], x.site_reasons, x.findings)

    d = dev.merge(pts[["pt_id", "enroll_dt", "exit_dt", "exit_reason"]], on="pt_id", validate="m:1")
    d = d[d.enroll_dt <= cutoff].copy()
    d["model"] = d.model_no.map(x.models.name)

    # last contact, SM-0147 4.5
    seen = pd.concat([vis.groupby("pt_id").visit_dt.max(), ev.groupby("pt_id").event_dt.max(),
                      pts.set_index("pt_id").exit_dt], axis=1).max(axis=1)
    d["last_dt"] = pd.concat([_date_for(d.pt_id, seen), d.implant_dt], axis=1).max(axis=1)

    # first malfunction (4.3) and first removal (4.4)
    d["malf_dt"] = _date_for(d.device_sn, ev[ev.category == MALFUNCTION].groupby("device_sn").event_dt.min())
    out = ev[ev.removal].sort_values(["device_sn", "event_dt", "event_id"]).groupby("device_sn").first()
    d["expl_dt"] = _date_for(d.device_sn, out.event_dt)

    days = lambda a, b: (a - b).dt.days
    # day the device came under observation; -1 = watched from implant, so day 0 counts
    late = d.enroll_dt > d.implant_dt
    d["entry"] = np.where(late, days(d.enroll_dt, d.implant_dt), -1)

    end = d[["malf_dt", "expl_dt", "last_dt"]].min(axis=1)
    d["time"] = days(end, d.implant_dt)
    d["failed"] = d.malf_dt.notna() & (d.malf_dt <= end)
    d["in_survival"] = d.time > d.entry

    gone = d[["expl_dt", "last_dt"]].min(axis=1)
    d["removal_time"] = days(gone, d.implant_dt)
    died = d.expl_dt.isna() & (d.exit_reason == "Death")
    d["reason"] = d.device_sn.map(out.category).where(d.expl_dt.notna(), pd.Series(DIED, d.index).where(died))
    d["in_removal"] = d.removal_time > d.entry

    run = Run(cutoff, lock, d.reset_index(drop=True), ev, [])
    run.checks = _run_checks(x, run, vis)
    return run


def _run_checks(x, run, visits):
    """Things that do not stop a run but that someone should look at."""
    d, ev, out = run.devices, run.events, []
    p = x.tables["registry_patients"]
    early = p[p.enroll_dt < REGISTRY_OPENED]
    if len(early):
        out.append(f"{len(early)} patient(s) enrolled before the registry opened on "
                   f"{REGISTRY_OPENED:%Y-%m-%d}: {', '.join(early.pt_id)}. Used as keyed.")
    odd = d[(d.exit_reason == "System explanted") & d.expl_dt.isna()]
    if len(odd):
        out.append(f"{len(odd)} device(s) whose patient left as 'System explanted' but with no removal "
                   f"keyed: {', '.join(odd.device_sn)}. Treated as in service to the exit date.")
    comp = ev.device_sn.map(x.tables["registry_devices"].set_index("device_sn").component)
    wrong = ev[((comp == "IPG") & (ev.category == MIGRATION)) | ((comp == "LEAD") & (ev.category == BATTERY))]
    if len(wrong):
        out.append(f"Category not allowed for the component (SM-0147 4.1): {', '.join(wrong.event_id)}")
    visit_last = _date_for(d.pt_id, visits.groupby("pt_id").visit_dt.max())
    after = d[visit_last > d.exit_dt]
    if len(after):
        out.append(f"Visit after the exit date: {', '.join(after.pt_id.unique())}")
    f = d[d.in_survival & d.failed]
    site_only = ev[(ev.category == MALFUNCTION) & (ev.decided_by == "site")].device_sn
    k = f[f.device_sn.isin(site_only)]
    if len(k):
        by = ", ".join(f"{m} {n}" for m, n in k.model.value_counts().items())
        out.append(f"{len(k)} malfunction(s) counted on the site's reason alone, no RPA finding or CEC "
                   f"decision yet: {by}.")
    if run.lock == x.last_keyed and (run.lock - run.cutoff).days > 60:
        out.append(f"The extract was keyed to {run.lock:%Y-%m-%d}, {(run.lock - run.cutoff).days} days after "
                   f"the cut-off. Give a lock date (--cutoff {run.cutoff:%Y-%m-%d}@YYYY-MM-DD) to rebuild an "
                   f"earlier issue.")
    return out


# --------------------------------------------------------------- 3. estimators
# entry, time: days from implant. A device is at risk on day t if entry < t <= time.

def at_risk(entry, time, t):
    return int(((entry < t) & (time >= t)).sum())


def kaplan_meier(entry, time, event):
    """Product-limit estimate with late entry (SM-0147 5.2). One row per event time."""
    entry, time, event = (np.asarray(a) for a in (entry, time, event))
    rows, s, g = [], 1.0, 0.0
    for t in np.unique(time[event.astype(bool)]):
        n = at_risk(entry, time, t)
        k = int((event.astype(bool) & (time == t)).sum())
        s *= 1 - k / n
        g = g + k / (n * (n - k)) if n > k else np.inf
        rows.append((t, n, k, s, g))
    return pd.DataFrame(rows, columns=["t", "n", "k", "s", "greenwood"])


def survival_at(km, t):
    """Survival and log-log limits (SM-0147 5.3). No limits while there are no events."""
    km = km[km.t <= t]
    if km.empty:
        return 1.0, np.nan, np.nan
    s, g = km.s.iloc[-1], km.greenwood.iloc[-1]
    if s <= 0:
        return 0.0, np.nan, np.nan
    w = Z95 * np.sqrt(g) / abs(np.log(s))
    return s, s ** np.exp(w), s ** np.exp(-w)


def cumulative_incidence(entry, time, reason, reasons=REASONS):
    """Share removed for each reason when the reasons compete (Aalen-Johansen).

    One row per event time; the reasons plus 'in_service' always add to 1.
    """
    entry, time = np.asarray(entry), np.asarray(time)
    reason = pd.Series(reason).reset_index(drop=True)
    hit = reason.isin(reasons).to_numpy()
    total, s, rows = dict.fromkeys(reasons, 0.0), 1.0, []
    for t in np.unique(time[hit]):
        n = at_risk(entry, time, t)
        now = reason[hit & (time == t)].value_counts()
        for r, k in now.items():
            total[r] += s * k / n
        s *= 1 - now.sum() / n
        rows.append({"t": t, "n": n, **total, "in_service": s})
    return pd.DataFrame(rows, columns=["t", "n", *reasons, "in_service"])


@dataclass
class Weibull:
    shape: tuple           # estimate, lower, upper
    life: tuple            # characteristic life, years
    n_fit: int
    day0: int
    day0_base: int         # devices watched from implant
    _cov: np.ndarray = None

    def survival(self, years):
        """Malfunction-free share of all devices implanted, day-0 malfunctions included."""
        p0 = self.day0 / self.day0_base if self.day0_base else 0.0
        b, life = self.shape[0], self.life[0]
        years = np.asarray(years, float)
        with np.errstate(divide="ignore"):
            z = b * (np.log(years) - np.log(life))
        h = -np.log(1 - p0) + np.exp(z)
        if years.ndim:
            return np.exp(-h)
        grad = np.exp(z) * np.array([z, -b])
        var = grad @ self._cov @ grad + (p0 / (self.day0_base * (1 - p0)) if p0 else 0.0)
        w = Z95 * np.sqrt(var) / h
        return float(np.exp(-h)), float(np.exp(-h * np.exp(w))), float(np.exp(-h * np.exp(-w)))


def fit_weibull(entry, time, event):
    """Maximum likelihood with late entry.

    A Weibull has no day 0, so devices that failed at implant are counted apart and
    the curve is fitted to those that left the operating room working. Limits are
    Wald limits on the log scale. Returns None if there are too few malfunctions.
    """
    entry, time, event = np.asarray(entry), np.asarray(time), np.asarray(event, bool)
    day0, base = int((event & (time == 0)).sum()), int((entry < 0).sum())
    use = time > 0
    t, d = time[use] / YEAR, event[use]
    e = np.clip(entry[use], 0, None) / YEAR
    n = int(d.sum())
    if n < MIN_FAILURES_FOR_FIT:
        return None
    lt, le = np.log(t), np.log(np.where(e > 0, e, 1.0))

    def parts(p):
        a, m = p                               # log shape, log characteristic life
        b = np.exp(a)
        z, ze = b * (lt - m), b * (le - m)
        H, He = np.exp(z), np.where(e > 0, np.exp(ze), 0.0)
        return b, z, ze, H, He

    def nll(p):
        b, z, _, H, He = parts(p)
        return -(np.sum(p[0] + z[d] - lt[d]) - np.sum(H - He))

    def grad(p):
        b, z, ze, H, He = parts(p)
        return -np.array([np.sum(1 + z[d]) - np.sum(z * H - ze * He), b * (np.sum(H - He) - n)])

    def hess(p):
        b, z, ze, H, He = parts(p)
        aa = np.sum(z[d]) - np.sum((z + z * z) * H - (ze + ze * ze) * He)
        am = b * (np.sum((1 + z) * H - (1 + ze) * He) - n)
        return -np.array([[aa, am], [am, -b * b * np.sum(H - He)]])

    start = np.array([0.0, np.log(np.sum(t - e) / n)])
    fit = minimize(nll, start, jac=grad, method="BFGS", options={"gtol": 1e-6})
    p = fit.x
    for _ in range(5):                         # polish
        p = p - np.linalg.solve(hess(p), grad(p))
    if not np.allclose(grad(p), 0, atol=1e-5) or np.any(np.linalg.eigvalsh(hess(p)) <= 0):
        raise RuntimeError("Weibull fit did not converge")
    cov = np.linalg.inv(hess(p))
    lim = lambda i: tuple(np.exp(p[i] + k * Z95 * np.sqrt(cov[i, i])) for k in (0, -1, 1))
    return Weibull(lim(0), lim(1), n, day0, base, cov)


# ------------------------------------------------------------------- 4. tables

def models_in_order(x, run, component=None):
    have = set(run.devices.model)
    m = x.models[x.models.name.isin(have)]
    m = m[m.component == component] if component else m
    return sorted(zip(m.component, m.name), key=lambda cm: COMPONENTS.index(cm[0]))


def survival_data(run, model):
    d = run.devices
    return d[(d.model == model) & d.in_survival]


def removal_data(run, model):
    d = run.devices
    return d[(d.model == model) & d.in_removal]


def reported_years(entry, time):
    """1, 2, 3 ... for as long as at least MIN_AT_RISK devices remain (SM-0147 7)."""
    y = 0
    while at_risk(np.asarray(entry), np.asarray(time), (y + 1) * YEAR) >= MIN_AT_RISK:
        y += 1
    return y


def thin_start(steps, year):
    """Events before this year that fell while fewer than MIN_AT_RISK were at risk."""
    s = steps[(steps.t <= year * YEAR) & (steps.n < MIN_AT_RISK)]
    return (len(s), int(s.n.min())) if len(s) else (0, 0)


def survival_table(x, run):
    rows = []
    for comp, model in models_in_order(x, run):
        g = survival_data(run, model)
        base = {"cut_off": f"{run.cutoff:%Y-%m-%d}", "component": comp, "model": model}
        last = reported_years(g.entry, g.time)
        fails = lambda y: int((g.failed & (g.time <= y * YEAR)).sum())
        if last == 0:
            n = at_risk(g.entry, g.time, YEAR)
            rows.append({**base, "year": 1, "devices": len(g), "malfunctions": fails(1), "at_risk": n,
                         "note": f"Not yet reported: {n} at risk at one year, {MIN_AT_RISK} needed."})
            continue
        km = kaplan_meier(g.entry, g.time, g.failed)
        # survival counted from year 1 only, for models with a thin start
        g1 = g[g.time >= YEAR]
        km1 = kaplan_meier(np.maximum(g1.entry, YEAR - 0.01), g1.time, g1.failed)
        for y in range(1, last + 1):
            s, lo, hi = survival_at(km, y * YEAR)
            n = at_risk(g.entry, g.time, y * YEAR)
            note = []
            if km[km.t <= y * YEAR].empty:
                floor = 100 * 0.025 ** (1 / n)
                note.append(f"No malfunctions, so the method gives no limits. With {n} followed this long, "
                            f"survival as low as {floor:.0f}% cannot be ruled out.")
            k, least = thin_start(km, y)
            if k:
                text = f"Unstable: rests on {k} early malfunction{'s' if k > 1 else ''} among only {least} at risk."
                if y > 1:
                    s1, lo1, hi1 = survival_at(km1, y * YEAR)
                    text += f" Of those working at year 1, {100 * s1:.1f}% still are"
                    text += f" ({100 * lo1:.1f} to {100 * hi1:.1f})." if np.isfinite(lo1) else "."
                note.append(text)
            rows.append({**base, "year": y, "devices": len(g), "malfunctions": fails(y), "at_risk": n,
                         "survival_pct": 100 * s, "lower_pct": 100 * lo, "upper_pct": 100 * hi,
                         "note": " ".join(note)})
    cols = ["cut_off", "component", "model", "year", "devices", "malfunctions", "at_risk",
            "survival_pct", "lower_pct", "upper_pct", "note"]
    return pd.DataFrame(rows, columns=cols)


def removal_table(x, run):
    rows = []
    for _, model in models_in_order(x, run, "IPG"):
        g = removal_data(run, model)
        base = {"cut_off": f"{run.cutoff:%Y-%m-%d}", "model": model}
        last = reported_years(g.entry, g.removal_time)
        if last == 0:
            n = at_risk(g.entry, g.removal_time, YEAR)
            rows += [{**base, "year": 1, "reason": r, "note": f"Not yet reported: {n} at risk at one year, "
                      f"{MIN_AT_RISK} needed."} for r in REASONS]
            continue
        cif = cumulative_incidence(g.entry, g.removal_time, g.reason)
        for y in range(1, last + 1):
            upto = cif[cif.t <= y * YEAR]
            k, least = thin_start(cif, y)
            note = (f"Unstable: {k} early removals or deaths, with as few as {least} at risk, shift every "
                    f"figure for this model.") if k else ""
            rows += [{**base, "year": y, "reason": r, "pct": 100 * upto[r].iloc[-1] if len(upto) else 0.0,
                      "note": note} for r in REASONS]
    return pd.DataFrame(rows, columns=["cut_off", "model", "year", "reason", "pct", "note"])


def weibull_table(x, run):
    rows, fits = [], {}
    for _, model in models_in_order(x, run, "IPG"):
        g = survival_data(run, model)
        w = fits[model] = fit_weibull(g.entry, g.time, g.failed)
        last = reported_years(g.entry, g.time)
        base = int((g.entry < 0).sum())
        row = {"cut_off": f"{run.cutoff:%Y-%m-%d}", "model": model, "devices": len(g),
               "malfunctions": int(g.failed.sum()), "day0_malfunctions": int((g.failed & (g.time == 0)).sum()),
               "watched_from_implant": base, "last_year_reported": last or np.nan}
        if w is None:
            row["malfunctions_in_fit"] = int((g.failed & (g.time > 0)).sum())
            row["note"] = f"Not fitted: fewer than {MIN_FAILURES_FOR_FIT} malfunctions after day 0."
        else:
            s = w.survival(WEIBULL_YEAR)
            row |= {"malfunctions_in_fit": w.n_fit,
                    "shape": w.shape[0], "shape_lower": w.shape[1], "shape_upper": w.shape[2],
                    "char_life_years": w.life[0], "char_life_lower": w.life[1], "char_life_upper": w.life[2],
                    "free_at_10y_pct": 100 * s[0], "free_at_10y_lower": 100 * s[1], "free_at_10y_upper": 100 * s[2]}
            note = []
            if w.day0:
                note.append(f"Shape and life describe stimulators that worked at implant. The {w.day0} day-0 "
                            f"malfunctions are left out of them but count in the 10-year share.")
            if w.shape[1] < 1 < w.shape[2]:
                note.append("Limits on shape include 1: early failure and wear cannot be told apart.")
            k, least = thin_start(kaplan_meier(g.entry, g.time, g.failed), 99)
            if k:
                note.append(f"Only {base} of {len(g)} were watched from implant.")
            if last < WEIBULL_YEAR:
                note.append(f"Projection after year {last}.")
            row["note"] = " ".join(note)
        rows.append(row)
    cols = ["cut_off", "model", "devices", "malfunctions", "day0_malfunctions", "watched_from_implant",
            "malfunctions_in_fit", "shape", "shape_lower", "shape_upper", "char_life_years", "char_life_lower",
            "char_life_upper", "free_at_10y_pct", "free_at_10y_lower", "free_at_10y_upper",
            "last_year_reported", "note"]
    return pd.DataFrame(rows, columns=cols), fits


def old_method(x, run):
    """The figures ppr_curves.sas v2.3 gives on the same data. For comparison only.

    It counts every device from implant whatever the enrollment date, and works out
    each removal reason as if the others could not happen.
    """
    rows, date = [], f"{run.cutoff:%Y-%m-%d}"
    for comp, model in models_in_order(x, run):
        g = survival_data(run, model)
        zero = np.full(len(g), -1)
        km = kaplan_meier(zero, g.time, g.failed)
        for y in range(1, reported_years(zero, g.time) + 1):
            s, lo, hi = survival_at(km, y * YEAR)
            vals = {"malfunctions": int((g.failed & (g.time <= y * YEAR)).sum()),
                    "at_risk": at_risk(zero, g.time, y * YEAR),
                    "survival_pct": 100 * s, "lower_pct": 100 * lo, "upper_pct": 100 * hi}
            rows += [(date, "survival", model, y, k, v) for k, v in vals.items()]
        if comp != "IPG":
            continue
        g = removal_data(run, model)
        zero = np.full(len(g), -1)
        for r in REASONS:
            km = kaplan_meier(zero, g.removal_time, g.reason == r)
            rows += [(date, "removal", model, y, r, 100 * (1 - survival_at(km, y * YEAR)[0]))
                     for y in range(1, reported_years(zero, g.removal_time) + 1)]
    return pd.DataFrame(rows, columns=["cut_off", "table", "model", "year", "measure", "old_method"])


def comparison_table(x, runs, surv, rem, published):
    """Published figure, the old method rerun here, and this program, side by side."""
    key = ["cut_off", "table", "model", "year", "measure"]
    old = pd.concat([old_method(x, r) for r in runs])
    s = surv.melt(["cut_off", "model", "year"], ["malfunctions", "at_risk", "survival_pct", "lower_pct", "upper_pct"],
                  "measure", "new_method").assign(table="survival")
    r = rem.rename(columns={"reason": "measure", "pct": "new_method"}).assign(table="removal")
    new = pd.concat([s, r])[key + ["new_method"]].dropna()
    out = old.merge(new, on=key, how="outer", sort=False)
    if published is not None:
        pub = pd.read_csv(published, dtype={"cut_off": str})
        out = out.merge(pub, on=key, how="left")
    else:
        out["published"] = np.nan
    out["new_minus_old"] = out.new_method - out.old_method
    order = {m: i for i, m in enumerate(x.models.name)}
    meas = {m: i for i, m in enumerate(["malfunctions", "at_risk", "survival_pct", "lower_pct", "upper_pct",
                                          *REASONS])}
    out = out.sort_values(key, key=lambda c: c.map(order) if c.name == "model" else
                          c.map(meas) if c.name == "measure" else c.map({"survival": 0, "removal": 1})
                          if c.name == "table" else c)
    return out[key + ["published", "old_method", "new_method", "new_minus_old"]]


# ------------------------------------------------------------------- 5. charts

matplotlib.rcdefaults()                       # same look on every machine
matplotlib.use("Agg")
plt.rcParams["font.family"] = "DejaVu Sans"   # ships with matplotlib
plt.rcParams["pdf.fonttype"] = 42

INK, GREY, BAND = "black", "0.45", "0.85"
REMOVAL_STYLE = {  # told apart by dash and marker, not by color
    MALFUNCTION: dict(color=INK, lw=2.2, ls="-", marker=None),
    BATTERY: dict(color=INK, lw=1.4, ls=(0, (7, 3)), marker="s"),
    "Infection / pocket": dict(color=INK, lw=1.4, ls=":", marker="^"),
    "Inadequate pain relief": dict(color=INK, lw=1.2, ls="-", marker="o"),
    "Other": dict(color=GREY, lw=1.4, ls="-.", marker="x"),
    DIED: dict(color=GREY, lw=1.6, ls=(0, (2, 2)), marker="D"),
}


def _steps(t_days, values, start, end_year):
    t = np.concatenate([[0], np.asarray(t_days) / YEAR, [end_year]])
    v = np.concatenate([[start], np.asarray(values), [np.asarray(values)[-1] if len(values) else start]])
    return t, v


def _floor(low):
    return next(f for f in (70, 50, 0) if f == 0 or low >= f + 1)


def _frame(ax, title, xmax, floor, ylabel):
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=8)
    ax.set_xlim(0, xmax)
    ax.set_xticks(range(0, xmax + 1))
    ax.set_xlabel("Years after implant", fontsize=9)
    ax.set_ylabel(ylabel + (f"\nAxis starts at {floor}%, not at zero" if floor else ""), fontsize=9)
    ax.grid(axis="y", color="0.9", lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=9)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def _row_under(ax, y, label, values):
    tr = ax.get_xaxis_transform()
    ax.text(-0.045, y, label, transform=ax.transAxes, ha="right", va="center", fontsize=8)
    for year, v in values.items():
        ax.text(year, y, f"{v:,}", transform=tr, ha="center", va="center", fontsize=8)


def _note_under(ax, text, y=-0.39):
    ax.text(0, y, textwrap.fill(text, 100), transform=ax.transAxes, fontsize=7.5, va="top", linespacing=1.3)


def _draw_survival(ax, run, model, xmax=None):
    g = survival_data(run, model)
    last = reported_years(g.entry, g.time)
    km = kaplan_meier(g.entry, g.time, g.failed)
    km = km[km.t <= last * YEAR]
    lim = np.array([survival_at(km, t)[1:] for t in km.t]).reshape(-1, 2) * 100
    t, s = _steps(km.t, 100 * km.s, 100, last)
    if len(km):
        tl = np.append(km.t / YEAR, last)
        lo, hi = np.append(lim[:, 0], lim[-1, 0]), np.append(lim[:, 1], lim[-1, 1])
        ax.fill_between(tl, lo, hi, step="post", color=BAND, lw=0, label="95% limits")
        ax.step(tl, lo, where="post", color=GREY, lw=0.8, ls="--")
        ax.step(tl, hi, where="post", color=GREY, lw=0.8, ls="--")
    ax.step(t, s, where="post", color=INK, lw=2, label="Malfunction-free")
    years = range(0, last + 1)
    n0 = int(((g.entry < 0)).sum())
    _row_under(ax, -0.235, "At risk", {y: n0 if y == 0 else at_risk(g.entry, g.time, y * YEAR) for y in years})
    _row_under(ax, -0.30, "Malfunctions to date",
               {y: int((g.failed & (g.time <= y * YEAR)).sum()) for y in years})
    return g, km, last, (np.nanmin(lim) if len(km) else 97.0)


def survival_chart(ax, run, model):
    g, km, last, low = _draw_survival(ax, run, model)
    floor = _floor(low)
    _frame(ax, f"{model}: malfunction-free survival", last, floor, "Malfunction-free, %")
    ax.set_ylim(floor, 100.6 if floor else 102)
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    s, lo, hi = survival_at(km, last * YEAR)
    end = f"At year {last}: {100 * s:.1f}%"
    end += f" (95% limits {100 * lo:.1f} to {100 * hi:.1f})." if np.isfinite(lo) else (
        f". No malfunctions, so no limits. With {at_risk(g.entry, g.time, last * YEAR)} followed this long, "
        f"survival as low as {100 * 0.025 ** (1 / at_risk(g.entry, g.time, last * YEAR)):.0f}% cannot be ruled out.")
    late = int((g.entry > 0).sum())
    if late:
        end += (f" {late:,} of {len(g):,} devices joined the registry after implant and count from then on, "
                f"so the number at risk can rise.")
    k, least = thin_start(km, last)
    if k:
        end += (f" UNSTABLE: the first drop is {k} malfunction among only {least} at risk, and it carries "
                f"through every later year.")
    _note_under(ax, end)


def removal_chart(ax, run, model):
    g = removal_data(run, model)
    last = reported_years(g.entry, g.removal_time)
    cif = cumulative_incidence(g.entry, g.removal_time, g.reason)
    cif = cif[cif.t <= last * YEAR]
    ends, top = [], max(5.0, 100 * cif[REASONS].to_numpy().max() * 1.12)
    for i, r in enumerate(REASONS):
        st = dict(REMOVAL_STYLE[r])
        mark = st.pop("marker")
        t, v = _steps(cif.t, 100 * cif[r], 0, last)
        ax.step(t, v, where="post", **st)
        if mark:
            ty = np.arange(1, last + 1) - 0.5 + (i - 2.5) * 0.06
            ax.plot(ty, [v[np.searchsorted(t, q, side="right") - 1] for q in ty], ls="", marker=mark, ms=5,
                    mfc="white" if mark != "x" else st["color"], mec=st["color"], mew=1.1)
        ends.append([v[-1], r, mark, st])
    _frame(ax, f"{model}: why stimulators are removed", last, 0, "Removed (or died), % of stimulators")
    ax.set_ylim(0, top)
    ends.sort(key=lambda e: e[0])
    gap, place = top * 0.062, []
    for e in ends:
        place.append(max(e[0], place[-1] + gap) if place else e[0])
    over = place[-1] - top * 0.99
    if over > 0:
        place = [p - over for p in place]
        for i in range(len(place) - 2, -1, -1):
            place[i] = min(place[i], place[i + 1] - gap)
    for p, (v, r, mark, st) in zip(place, ends):
        x0 = last * 1.02
        ax.plot([x0, last * 1.09], [p, p], clip_on=False, **st)
        if mark:
            ax.plot(last * 1.055, p, clip_on=False, marker=mark, ms=5, mfc="white" if mark != "x" else st["color"],
                    mec=st["color"], mew=1.1)
        ax.text(last * 1.105, p, f"{r} {v:.1f}%", va="center", fontsize=8)
    n0 = int((g.entry < 0).sum())
    _row_under(ax, -0.235, "At risk", {y: n0 if y == 0 else at_risk(g.entry, g.removal_time, y * YEAR)
                                                for y in range(0, last + 1)})
    text = (f"Values at right are for year {last}. The reasons compete, so together with the "
            f"{100 * cif.in_service.iloc[-1]:.1f}% still in service they add to 100%.")
    k, least = thin_start(cif, last)
    if k:
        text += (f" UNSTABLE: {k} early removals or deaths happened with as few as {least} at risk. They "
                 f"carry through every later year.")
    _note_under(ax, text, y=-0.31)


def weibull_chart(ax, run, model, w):
    g, km, last, low = _draw_survival(ax, run, model)
    s10 = w.survival(WEIBULL_YEAR)
    inside, beyond = np.linspace(0, last, 200), np.linspace(last, WEIBULL_YEAR, 100)
    ax.plot(inside, 100 * w.survival(inside), color=INK, lw=1.6, ls=(0, (6, 2)), label="Weibull fit")
    ax.plot(beyond, 100 * w.survival(beyond), color=INK, lw=1.8, ls=":", label="Weibull fit, projected")
    ax.errorbar([WEIBULL_YEAR], [100 * s10[0]], yerr=[[100 * (s10[0] - s10[1])], [100 * (s10[2] - s10[0])]],
                color=INK, capsize=4, marker="o", ms=5, lw=1.2, clip_on=False, zorder=5)
    floor = _floor(min(low, 100 * s10[1]))
    _frame(ax, f"{model}: Weibull fit over the survival curve", max(WEIBULL_YEAR, last), floor, "Malfunction-free, %")
    ax.set_ylim(floor, 100.6 if floor else 102)
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    text = (f"Shape {w.shape[0]:.2f} ({w.shape[1]:.2f} to {w.shape[2]:.2f}). Characteristic life {w.life[0]:.0f} years "
            f"({w.life[1]:.0f} to {w.life[2]:.0f}). Malfunction-free at 10 years {100 * s10[0]:.0f}% "
            f"({100 * s10[1]:.0f} to {100 * s10[2]:.0f}).")
    if w.day0:
        text += (f" Fitted to {w.n_fit} malfunctions after day 0; the {w.day0} at implant are the drop at time zero "
                 f"and are not part of the shape.")
    k, least = thin_start(km, last)
    if k:
        text += (f" The fit and the curve part company because the curve's first drop is {k} malfunction among "
                 f"{least} at risk.")
    _note_under(ax, text)


def chart_book(path, x, results):
    """Letter paper, two charts to a page, readable in black and white."""
    with PdfPages(path, metadata={"Title": "Neurostimulation chart book", "CreationDate": None}) as pdf:
        page = [0]

        def new_page():
            page[0] += 1
            fig = plt.figure(figsize=(8.5, 11))
            fig.text(0.94, 0.03, f"Page {page[0]}", fontsize=8, ha="right")
            return fig

        def close(fig, foot=""):
            fig.text(0.08, 0.03, foot, fontsize=8)
            pdf.savefig(fig)
            plt.close(fig)

        fig = new_page()
        fig.text(0.08, 0.92, "Neurostimulation chart book", fontsize=20, fontweight="bold")
        fig.text(0.08, 0.895, "Malfunction-free survival, reasons for removal and Weibull fits. Method SM-0147.",
                 fontsize=11)
        y = 0.85
        for run, *_ in results:
            fig.text(0.08, y, f"Cut-off {run.cutoff:%B} {run.cutoff.day}, {run.cutoff.year}", fontsize=12,
                     fontweight="bold")
            fig.text(0.40, y, f"Uses what was keyed and decided by {run.lock:%B} {run.lock.day}, {run.lock.year}",
                     fontsize=9)
            y -= 0.022
            for h, xpos, ha in (("Model", 0.08, "left"), ("Devices", 0.42, "right"), ("Malfunctions", 0.55, "right"),
                                ("Reported through", 0.62, "left")):
                fig.text(xpos, y, h, fontsize=9, ha=ha, color="0.3")
            for _, m in models_in_order(x, run):
                y -= 0.019
                g = survival_data(run, m)
                last = reported_years(g.entry, g.time)
                fig.text(0.08, y, m, fontsize=10)
                fig.text(0.42, y, f"{len(g):,}", fontsize=10, ha="right")
                fig.text(0.55, y, f"{g.failed.sum():,}", fontsize=10, ha="right")
                fig.text(0.62, y, f"year {last}" if last else "not yet reported", fontsize=10)
            y -= 0.045
        how = [
            "How to read the charts",
            "The solid line is the estimated share of devices that have not malfunctioned. It falls at each malfunction. "
            "The shaded band between dashed lines is the 95% limits.",
            "At risk is the number of devices being followed at that year. A device implanted before its patient joined "
            "the registry counts from the day the patient joined, not from implant. Year 0 shows devices watched from "
            "implant.",
            "Lines stop at the last whole year with at least 20 devices at risk. A model with fewer than 20 at one year "
            "has no chart.",
            "Removal charts show the share of stimulators removed for each reason by each year, or whose patient died "
            "with the stimulator in place. A stimulator can leave service only once, so the shares cannot pass 100%.",
            "Weibull charts are for Reliability Engineering, not for the report. The dashed line is the fit over the "
            "years with data; the dotted line is a projection, with its 95% limits drawn at year 10.",
        ]
        for i, para in enumerate(how):
            text = textwrap.fill(para, 92)
            fig.text(0.08, y, text, fontsize=12 if i == 0 else 10, va="top", linespacing=1.35,
                     fontweight="bold" if i == 0 else "normal")
            y -= 0.019 * (text.count("\n") + 1) + 0.010
        close(fig)

        for run, fits in results:
            foot = f"Cut-off {run.cutoff:%Y-%m-%d}, data as of {run.lock:%Y-%m-%d}"
            jobs = [(survival_chart, (m,)) for _, m in models_in_order(x, run)
                    if reported_years(*survival_data(run, m)[["entry", "time"]].to_numpy().T)]
            removal = [(removal_chart, (m,)) for _, m in models_in_order(x, run, "IPG")
                       if reported_years(*removal_data(run, m)[["entry", "removal_time"]].to_numpy().T)]
            weib = [(weibull_chart, (m, w)) for m, w in fits.items() if w is not None]
            for group, head in ((jobs, "Malfunction-free survival"), (removal, "Reasons for removal"),
                                (weib, "Weibull fits, for Reliability Engineering")):
                for i in range(0, len(group), 2):
                    fig = new_page()
                    fig.text(0.08, 0.955, f"{head}, cut-off {run.cutoff:%B} {run.cutoff.day}, {run.cutoff.year}",
                             fontsize=10, color="0.3")
                    right = 0.70 if group is removal else 0.93
                    for j, (draw, args) in enumerate(group[i:i + 2]):
                        ax = fig.add_axes([0.225, 0.665 - 0.445 * j, right - 0.225, 0.245])
                        draw(ax, run, *args)
                    close(fig, foot)


# ---------------------------------------------------------------- 6. command line

def parse_cutoff(text):
    try:
        cut, _, lock = text.partition("@")
        return pd.Timestamp(pd.to_datetime(cut, format="%Y-%m-%d")), \
            pd.Timestamp(pd.to_datetime(lock, format="%Y-%m-%d")) if lock else None
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not YYYY-MM-DD or YYYY-MM-DD@YYYY-MM-DD")


def produce(extract, out, cutoffs, compare=None):
    """Run every cut-off and write the files. Returns the tables."""
    x = read_extract(extract)
    runs = [build_run(x, c, l) for c, l in cutoffs]
    surv = pd.concat([survival_table(x, r) for r in runs], ignore_index=True)
    rem = pd.concat([removal_table(x, r) for r in runs], ignore_index=True)
    wt = [weibull_table(x, r) for r in runs]
    weib = pd.concat([w for w, _ in wt], ignore_index=True)

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    tables = {"survival_by_year": surv, "removal_by_year": rem, "weibull_fits": weib}
    if compare:
        tables["old_vs_new_method"] = comparison_table(x, runs, surv, rem, None if compare == "-" else compare)
    for name, df in tables.items():
        df = df.astype({"last_year_reported": "Int64"}) if "last_year_reported" in df else df
        df.to_csv(out / f"{name}.csv", index=False, float_format="%.2f")
    chart_book(out / "chart_book.pdf", x, [(r, f) for r, (_, f) in zip(runs, wt)])

    log = [f"ppr_curves.py {VERSION}", f"python {sys.version.split()[0]}, numpy {np.__version__}, "
           f"pandas {pd.__version__}, matplotlib {matplotlib.__version__}",
           f"extract keyed through {x.last_keyed:%Y-%m-%d}", "", "input files (SHA-256)"]
    log += [f"  {h}  {n}" for n, h in x.hashes.items()]
    for r in runs:
        d = r.devices
        log += ["", f"cut-off {r.cutoff:%Y-%m-%d}, data as of {r.lock:%Y-%m-%d}",
                f"  {d.pt_id.nunique():,} patients, {len(d):,} devices implanted by the cut-off",
                f"  {d.in_survival.sum():,} devices in the survival estimates; {(~d.in_survival).sum():,} left out "
                f"because they had malfunctioned, come out or been last seen by the day the patient enrolled",
                f"  {(d.in_survival & (d.entry > 0)).sum():,} devices enter after implant",
                f"  events by source of category: " +
                ", ".join(f"{k} {v:,}" for k, v in r.events.decided_by.value_counts().items())]
        log += [f"  CHECK: {c}" for c in r.checks] or ["  no data checks raised"]
    (out / "run_log.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))
    return tables


def main(argv=None):
    ap = argparse.ArgumentParser(description="Survival, removal reasons and Weibull fits for the PPR (SM-0147).")
    ap.add_argument("--extract", required=True, help="folder with the registry extract, as delivered")
    ap.add_argument("--out", required=True, help="folder for the results")
    ap.add_argument("--cutoff", required=True, action="append", type=parse_cutoff, metavar="DATE[@LOCK]",
                    help="cut-off date YYYY-MM-DD; add @YYYY-MM-DD to use the database as it stood at that lock. "
                         "Repeat for more than one")
    ap.add_argument("--compare-old", nargs="?", const="-", metavar="PUBLISHED.csv",
                    help="also write old_vs_new_method.csv, with published figures if a file is given")
    a = ap.parse_args(argv)
    try:
        produce(a.extract, a.out, a.cutoff, a.compare_old)
    except (ExtractError, FileNotFoundError) as err:
        sys.exit(f"STOPPED. {err}")


if __name__ == "__main__":
    main()
