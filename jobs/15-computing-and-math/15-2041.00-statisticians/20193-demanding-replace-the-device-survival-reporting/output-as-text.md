# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PPR\_spring\_2026\_memo.docx

[Open the file](output/PPR_spring_2026_memo.docx) · Word document, 39 KB

**Memo**

**To:** Raul Contreras (for Katherine Turner, Regulatory Affairs)  
**From:** Amy Morales, Biostatistics  
**Date:** May 28, 2026  
**Subject:** Neurostimulation section, spring 2026: results, and an error in the fall report

The new program is ready and the spring figures are done. **They should not go out until Regulatory and Quality have been told of the method change and Regulatory has decided what to do about the fall report.** The old program overstated malfunction-free survival for four of the seven models, and the error is in print. Astrid should not use the Meridian 16 line or Table 4.

##### Where spring lands, and how fall compares

| **Model**     | **Year** | **Fall, as published** | **Fall, corrected** | **Spring (March 31, 2026)** | **95% limits** |
|---------------|----------|------------------------|---------------------|-----------------------------|----------------|
| Meridian 16   | 4        | 98.3                   | 83.3                | 83.3 (unstable)             | 45.9 to 95.8   |
| Meridian 32R  | 4        | 97.3                   | 96.9                | 96.8                        | 94.5 to 98.2   |
| Solace        | 4        | 93.9                   | 93.9                | 94.6                        | 90.2 to 97.1   |
| Solace Mini   | 1        | not reported           | not reported        | 100.0                       | none yet       |
| Arc-8 lead    | 5        | 91.8                   | 85.0                | 85.0                        | 81.8 to 87.7   |
| Arc-8S lead   | 4        | 92.9                   | 92.9                | 91.6                        | 88.1 to 94.1   |
| Plano-16 lead | 5        | 94.5                   | 91.8                | 91.7                        | 86.2 to 95.1   |

Malfunction-free survival, %. Solace Mini has no malfunctions, so limits cannot be calculated; with 36 followed for a year, survival as low as 90% is possible. Every year and model is in survival_by_year.csv.

On the corrected method, little has moved since fall. Solace and Arc-8S, both current products, each drop about four points in the fourth year: Solace from 98.4% to 94.6%, Arc-8S from 96.0% to 91.6%. Solace Mini is reported for the first time, with no malfunctions in 131 devices.

##### Why the published fall figures are wrong

It is the method, not the data. Using the database as it stood at the October 17 lock, the old calculation gives all 335 figures in Tables 1 to 4 exactly. It has two faults.

**Survival.** Patients may join the registry years after implant, and their devices had to be working that day. The old program counted the years before they joined as years we had watched without a malfunction, although an earlier failure would never have reached us. This affects 975 of 1,335 Arc-8 leads and 415 of 423 Meridian 16s. The new program counts each device from the day its patient joined. Arc-8 at five years falls from 91.8% to 85.0%, below its published limits of 90.0 to 93.3. Solace, Solace Mini and Arc-8S had no such devices, so their survival does not change.

**Table 4.** The old program worked out each removal reason as if the others could not happen. For Meridian 16 at year 9 the published row adds to 136 out of 100, with 81 for battery depletion alone. This affects every stimulator: Solace malfunction removals at four years fall from 6.1% to 4.9%.

Data keyed since the lock matter much less. At the fall cut-off they move corrected survival by less than half a point, except Meridian 16 at year 9, which rises 3.4 points.

I checked the new calculations against hand-worked examples, simulated data with known answers and, for survival, separate statistical software. They agree.

**Meridian 16 needs its own decision.** Only 8 of 423 were followed from implant, and one of those failed at four months. That single device takes the curve to 87.5% and holds it down for good, which is why the limits at year 4 run from 46 to 96. Counted from year 1, 95.1% are still malfunction-free at year 4 (89.1 to 97.9). On that footing Meridian 32R is at 97.4% and Solace at 95.6%, so nothing supports calling Meridian 16 the best.

##### To settle before this goes out

1.  **Fall report (Katherine).** Decide whether to correct PPR-2025-F. It is on the website, and two “At a glance” lines are affected: the Meridian 16 ranking and Arc-8 at five years. SM-0147 section 9 makes this Regulatory’s decision. I recommend correcting it. The change log shows no earlier fix, so older issues probably carry the same error.

2.  **Method (Katherine and Quality).** Section 9 also requires that both be told before release. I recommend a Rev D that adds to 5.2, “a device implanted before enrollment is at risk from the day of enrollment,” and to section 6, “percentages are cumulative incidences, with the other reasons and death as competing events.” Spring figures on the old method are in old_vs_new_method.csv for comparison.

3.  **Meridian 16 (Katherine and Raul).** It just meets the 20-device rule at year 1, with 21. I recommend leaving its from-implant survival and removal tables out of spring and printing survival from year 1, labeled as such.

4.  **Unconfirmed malfunctions (Raul).** Eight spring malfunctions rest on the site’s word alone: Arc-8S 4, Meridian 16 2, Solace 1, Plano-16 1. The report says every malfunction is confirmed by the laboratory or the committee. Get decisions on these eight or change that sentence.

5.  **Data queries (Keith).** Patient TR-118-071 left as “System explanted” with no removal keyed. Four patients have enrollment dates before the registry opened. Neither changes the conclusions.

##### Astrid’s leaflet: no to both

**Meridian 16 at four years:** the ranking does not hold and 98.3% is not supportable. I would not rank the stimulators at all; the limits for Meridian 32R and Solace overlap too. **Table 4:** do not reuse the published version. After Regulatory clears the new method, she can use the corrected spring tables for Solace and Meridian 32R, worded as “out of 100 stimulators,” since some patients have had more than one. She should not use Meridian 16.

##### For Kelly

Solace’s shape is **1.82 (1.18 to 2.81)**, which points to wear, but it does not settle the argument. It covers the 13 malfunctions after implant day. Another 5 of 887 did not work at implant and were swapped during the procedure, which a Weibull cannot represent. Forcing those in as half-day failures would give 0.48 and the opposite answer. She has two problems: failures at implant, which screening might catch, and a rise in year 4. Nor does wear mean the header: of 15 Solace malfunctions with a laboratory finding, 2 were header welds and 6 were telemetry coils. The 10-year figure, 80% (54 to 93), is projected from four years of data.

Meridian 32R also looks like wear: shape 1.69 (1.12 to 2.55), 88% at 10 years (80 to 93). Meridian 16 cannot be called: shape 1.06 (0.53 to 2.10), 75% at 10 years (66 to 82).

## program/ppr\_curves.py

[Open the file](output/program/ppr_curves.py) · Python code, 46 KB

```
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

… (the rest is in the original file)
```

## program/published\_2025F.csv

[Open the file](output/program/published_2025F.csv) · CSV table, 16 KB

| cut\_off | table | model | year | measure | published |
|---|---|---|---|---|---|
| 2025-09-30 | survival | Meridian 16 | 1 | at\_risk | 419 |
| 2025-09-30 | survival | Meridian 16 | 1 | malfunctions | 1 |
| 2025-09-30 | survival | Meridian 16 | 1 | survival\_pct | 99.8 |
| 2025-09-30 | survival | Meridian 16 | 1 | lower\_pct | 98.3 |
| 2025-09-30 | survival | Meridian 16 | 1 | upper\_pct | 100.0 |
| 2025-09-30 | survival | Meridian 16 | 2 | at\_risk | 410 |
| 2025-09-30 | survival | Meridian 16 | 2 | malfunctions | 1 |
| 2025-09-30 | survival | Meridian 16 | 2 | survival\_pct | 99.8 |
| 2025-09-30 | survival | Meridian 16 | 2 | lower\_pct | 98.3 |
| 2025-09-30 | survival | Meridian 16 | 2 | upper\_pct | 100.0 |
| 2025-09-30 | survival | Meridian 16 | 3 | at\_risk | 395 |
| 2025-09-30 | survival | Meridian 16 | 3 | malfunctions | 4 |
| 2025-09-30 | survival | Meridian 16 | 3 | survival\_pct | 99.0 |
| 2025-09-30 | survival | Meridian 16 | 3 | lower\_pct | 97.4 |
| 2025-09-30 | survival | Meridian 16 | 3 | upper\_pct | 99.6 |
| 2025-09-30 | survival | Meridian 16 | 4 | at\_risk | 362 |
| 2025-09-30 | survival | Meridian 16 | 4 | malfunctions | 7 |
| 2025-09-30 | survival | Meridian 16 | 4 | survival\_pct | 98.3 |
| 2025-09-30 | survival | Meridian 16 | 4 | lower\_pct | 96.4 |
| 2025-09-30 | survival | Meridian 16 | 4 | upper\_pct | 99.2 |
| 2025-09-30 | survival | Meridian 16 | 5 | at\_risk | 315 |
| 2025-09-30 | survival | Meridian 16 | 5 | malfunctions | 17 |
| 2025-09-30 | survival | Meridian 16 | 5 | survival\_pct | 95.4 |
| 2025-09-30 | survival | Meridian 16 | 5 | lower\_pct | 92.6 |
| 2025-09-30 | survival | Meridian 16 | 5 | upper\_pct | 97.1 |
| 2025-09-30 | survival | Meridian 16 | 6 | at\_risk | 258 |
| 2025-09-30 | survival | Meridian 16 | 6 | malfunctions | 24 |
| 2025-09-30 | survival | Meridian 16 | 6 | survival\_pct | 93.1 |
| 2025-09-30 | survival | Meridian 16 | 6 | lower\_pct | 89.9 |
| 2025-09-30 | survival | Meridian 16 | 6 | upper\_pct | 95.4 |
| 2025-09-30 | survival | Meridian 16 | 7 | at\_risk | 181 |
| 2025-09-30 | survival | Meridian 16 | 7 | malfunctions | 28 |
| 2025-09-30 | survival | Meridian 16 | 7 | survival\_pct | 91.4 |
| 2025-09-30 | survival | Meridian 16 | 7 | lower\_pct | 87.7 |
| 2025-09-30 | survival | Meridian 16 | 7 | upper\_pct | 94.0 |
| 2025-09-30 | survival | Meridian 16 | 8 | at\_risk | 80 |
| 2025-09-30 | survival | Meridian 16 | 8 | malfunctions | 31 |
| 2025-09-30 | survival | Meridian 16 | 8 | survival\_pct | 89.6 |
| 2025-09-30 | survival | Meridian 16 | 8 | lower\_pct | 85.3 |
| 2025-09-30 | survival | Meridian 16 | 8 | upper\_pct | 92.7 |
| 2025-09-30 | survival | Meridian 16 | 9 | at\_risk | 20 |
| 2025-09-30 | survival | Meridian 16 | 9 | malfunctions | 34 |
| 2025-09-30 | survival | Meridian 16 | 9 | survival\_pct | 81.7 |
| 2025-09-30 | survival | Meridian 16 | 9 | lower\_pct | 69.1 |
| 2025-09-30 | survival | Meridian 16 | 9 | upper\_pct | 89.5 |
| 2025-09-30 | survival | Meridian 32R | 1 | at\_risk | 568 |
| 2025-09-30 | survival | Meridian 32R | 1 | malfunctions | 2 |
| 2025-09-30 | survival | Meridian 32R | 1 | survival\_pct | 99.7 |
| 2025-09-30 | survival | Meridian 32R | 1 | lower\_pct | 98.6 |
| 2025-09-30 | survival | Meridian 32R | 1 | upper\_pct | 99.9 |
| 2025-09-30 | survival | Meridian 32R | 2 | at\_risk | 518 |
| 2025-09-30 | survival | Meridian 32R | 2 | malfunctions | 4 |
| 2025-09-30 | survival | Meridian 32R | 2 | survival\_pct | 99.3 |
| 2025-09-30 | survival | Meridian 32R | 2 | lower\_pct | 98.1 |
| 2025-09-30 | survival | Meridian 32R | 2 | upper\_pct | 99.7 |
| 2025-09-30 | survival | Meridian 32R | 3 | at\_risk | 418 |
| 2025-09-30 | survival | Meridian 32R | 3 | malfunctions | 5 |
| 2025-09-30 | survival | Meridian 32R | 3 | survival\_pct | 99.1 |
| 2025-09-30 | survival | Meridian 32R | 3 | lower\_pct | 97.8 |

… (276 more rows in the original file)

## program/README.md

[Open the file](output/program/README.md) · text, 5 KB

# PPR curves, neurostimulation

`ppr_curves.py` reads the TRAILHEAD extract and writes the tables and charts for the neurostimulation section of the Product Performance Report. Method: SM-0147 Rev C. It replaces `ppr_curves.sas` v2.3.

It needs Python 3.10 or later with numpy, pandas, scipy, matplotlib and openpyxl.

## Run it

```
python ppr_curves.py --extract EXTRACT_FOLDER --out RESULTS_FOLDER --cutoff 2026-03-31
```

The extract folder holds the seven files as Keith's group sends them: five CSV tables, `rpa_log.xlsx` and `data_dictionary.xlsx`. Do not resave or rename them.

| Option | Use |
|---|---|
| `--cutoff DATE` | Uses everything in the extract. Repeat it for more than one date. |
| `--cutoff DATE@LOCK` | Uses only what had been keyed or decided by the lock date. This is how to rebuild an earlier issue; no frozen copy is needed. |
| `--compare-old [FILE]` | Also writes the SAS program's figures beside the new ones, with the published figures if you give a file. |

The spring 2026 results were made with:

```
python ppr_curves.py --extract EXTRACT_FOLDER --out RESULTS_FOLDER \
    --cutoff 2026-03-31 --cutoff 2025-09-30@2025-10-17 --compare-old published_2025F.csv
```

## Every six months

1. Run the tests: `PPR_EXTRACT=EXTRACT_FOLDER python test_ppr_curves.py`. All 29 should pass. Without `PPR_EXTRACT`, 25 run and 4 are skipped.
2. Run the program for the new cut-off. Include the last issue's cut-off with its lock date, so both are in one file.
3. Read `run_log.txt`. Follow up each line marked CHECK.
4. Read the `note` column before quoting any row. "Unstable" means the figure should not be quoted alone.
5. Keep the log with the results. It records the program version and a fingerprint (SHA-256) of each input file.

## What you get

| File | Contents |
|---|---|
| `survival_by_year.csv`, `removal_by_year.csv` | Laid out as SM-0147 Appendix A |
| `weibull_fits.csv` | Shape, characteristic life and share malfunction-free at 10 years, with 95% limits |
| `chart_book.pdf` | Letter paper, readable without color |
| `run_log.txt` | Inputs, counts and data checks |
| `old_vs_new_method.csv` | Only with `--compare-old` |

## If it stops

The message starts with STOPPED and names the rows. It stops for a repeated serial number, an unknown model, site reason or finding code, an event before implant, a date not written YYYY-MM-DD, or a missing file or column. Have the source corrected. A new model needs only a row in the dictionary's Models sheet; the program has no list of its own.

## Where it differs from the SAS program

1. **Late entry.** A device implanted before its patient enrolled is at risk from the day of enrollment. The SAS program counted it from implant, although a device that failed before enrollment could never have been seen.
2. **Removal reasons.** Each percentage is a cumulative incidence (Aalen-Johansen), with the other reasons and death as competing events. The SAS program treated the other reasons as censoring, so a row could add to more than 100.

`--compare-old` still carries out the old calculation. On the database as of 17 October 2025 it gives all 335 figures in Tables 1 to 4 of PPR-2025-F, to the decimal printed.

## Choices where SM-0147 is silent

- **At risk.** A device is at risk on day *t* if it entered before *t* and was still followed on *t*. Devices followed from implant are at risk on day 0.
- **Malfunctioned before enrollment.** The device is left out of the survival estimate even if it is still in place. It stays in the removal estimate.
- **RPA finding.** It is applied to the removal, not to an earlier reprogramming of the same device. This changes no figure in either run.
- **No malfunctions yet.** The log-log limits do not exist, so they are left blank. The note says how low survival could be.
- **Thin start.** If a malfunction fell while fewer than 20 devices were at risk, the rows are still reported, as section 7 says, but marked "Unstable". The note also gives survival counted from year 1.
- **Weibull.** Maximum likelihood with late entry; limits are Wald limits on the log scale. A Weibull cannot hold failures on day 0, so those are counted apart. They are outside the shape and characteristic life, but inside the 10-year share and the drawn curve. Fewer than 5 later malfunctions: no fit.

## Limits to know about

- Late entry assumes that patients who enrolled late have devices like the rest at the same age.
- Two leads in one patient are treated as independent, so limits for leads may be slightly narrow.
- About half of events are keyed more than 18 days after they happen, so the last months before a cut-off are always a little short of events.

## program/test\_ppr\_curves.py

[Open the file](output/program/test_ppr_curves.py) · Python code, 15 KB

```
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
```

## results/chart\_book.pdf

[Open the file](output/results/chart_book.pdf) · PDF, 155 KB

```
--- page 1 of 16 ---
Page 1
Neurostimulation chart book
Malfunction-free survival, reasons for removal and Weibull fits. Method SM-0147.
Cut-off March 31, 2026
Uses what was keyed and decided by April 20, 2026
Model
Devices
Malfunctions
Reported through
Meridian 16
423
36
year 9
Meridian 32R
604
20
year 8
Solace
887
18
year 4
Solace Mini
131
0
year 1
Arc-8
1,335
126
year 10
Arc-8S
1,408
45
year 4
Plano-16
403
15
year 9
Cut-off September 30, 2025
Uses what was keyed and decided by October 17, 2025
Model
Devices
Malfunctions
Reported through
Meridian 16
423
34
year 9
Meridian 32R
604
19
year 7
Solace
830
16
year 4
Solace Mini
109
0
not yet reported
Arc-8
1,335
120
year 10
Arc-8S
1,317
34
year 4
Plano-16
388
13
year 9
How to read the charts
The solid line is the estimated share of devices that have not malfunctioned. It falls at
each malfunction. The shaded band between dashed lines is the 95% limits.
At risk is the number of devices being followed at that year. A device implanted before its
patient joined the registry counts from the day the patient joined, not from implant. Year 0
shows devices watched from implant.
Lines stop at the last whole year with at least 20 devices at risk. A model with fewer than
20 at one year has no chart.
Removal charts show the share of stimulators removed for each reason by each year, or whose
patient died with the stimulator in place. A stimulator can leave service only once, so the
shares cannot pass 100%.
Weibull charts are for Reliability Engineering, not for the report. The dashed line is the
fit over the years with data; the dotted line is a projection, with its 95% limits drawn at
year 10.

--- page 2 of 16 ---
0
1
2
3
4
5
6
7
8
9
Years after implant
0
20
40
60
80
100
Malfunction-free, %
At risk
8
21
76
155
200
232
227
184
94
22
Malfunctions to date
0
1
1
4
7
17
24
27
31
35
At year 9: 68.4% (95% limits 45.0 to 83.5). 415 of 423 devices joined the registry after implant and
count from then on, so the number at risk can rise. UNSTABLE: the first drop is 1 malfunction among
only 8 at risk, and it carries through every later year.
Meridian 16: malfunction-free survival
95% limits
Malfunction-free
0
1
2
3
4
5
6
7
8
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
354
357
399
429
311
224
164
88
32
Malfunctions to date
0
2
4
6
12
12
14
17
20
At year 8: 89.1% (95% limits 81.5 to 93.7). 250 of 604 devices joined the registry after implant and
count from then on, so the number at risk can rise.
Meridian 32R: malfunction-free survival
95% limits
Malfunction-free
Page 2
Malfunction-free survival, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 3 of 16 ---
0
1
2
3
4
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
887
609
397
221
89
Malfunctions to date
5
8
11
11
17
At year 4: 94.6% (95% limits 90.2 to 97.1).
Solace: malfunction-free survival
95% limits
Malfunction-free
0
1
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
131
36
Malfunctions to date
0
0
At year 1: 100.0%. No malfunctions, so no limits. With 36 followed this long, survival as low as 90%
cannot be ruled out.
Solace Mini: malfunction-free survival
Malfunction-free
Page 3
Malfunction-free survival, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 4 of 16 ---
0
1
2
3
4
5
6
7
8
9
10
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
360
390
545
727
731
675
589
465
284
145
71
Malfunctions to date
0
13
32
49
69
91
104
113
119
123
126
At year 10: 76.9% (95% limits 72.3 to 80.8). 975 of 1,335 devices joined the registry after implant
and count from then on, so the number at risk can rise.
Arc-8: malfunction-free survival
95% limits
Malfunction-free
0
1
2
3
4
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
1,408
983
633
393
135
Malfunctions to date
1
18
28
34
45
At year 4: 91.6% (95% limits 88.1 to 94.1).
Arc-8S: malfunction-free survival
95% limits
Malfunction-free
Page 4
Malfunction-free survival, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 5 of 16 ---
0
1
2
3
4
5
6
7
8
9
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
255
184
175
173
133
99
86
71
47
25
Malfunctions to date
0
6
7
8
11
14
15
15
15
15
At year 9: 90.8% (95% limits 84.9 to 94.4). 148 of 403 devices joined the registry after implant and
count from then on, so the number at risk can rise.
Plano-16: malfunction-free survival
95% limits
Malfunction-free
Page 5
Malfunction-free survival, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 6 of 16 ---
0
1
2
3
4
5
6
7
8
9
Years after implant
0
5
10
15
20
25
Removed (or died), % of stimulators
Infection / pocket 3.3%
Other 9.9%
Inadequate pain relief 12.2%
Malfunction 19.7%
Patient died 24.7%
Normal battery depletion 25.8%
At risk
8
21
76
155
200
232
227
184
94
22
Values at right are for year 9. The reasons compete, so together with the 4.4% still in service they
add to 100%. UNSTABLE: 4 early removals or deaths happened with as few as 8 at risk. They carry
through every later year.
Meridian 16: why stimulators are removed
0
1
2
3
4
5
6
7
8
Years after implant
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Removed (or died), % of stimulators
Normal battery depletion 0.5%
Infection / pocket 3.2%
Other 6.0%
Malfunction 7.1%
Patient died 16.6%
Inadequate pain relief 19.7%
At risk 354
357
399
429
311
224
164
88
32
Values at right are for year 8. The reasons compete, so together with the 47.0% still in service
they add to 100%.
Meridian 32R: why stimulators are removed
Page 6
Reasons for removal, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 7 of 16 ---
0
1
2
3
4
Years after implant
0
2
4
6
8
10
12
Removed (or died), % of stimulators
Normal battery depletion 3.2%
Other 3.4%
Malfunction 4.3%
Infection / pocket 4.3%
Inadequate pain relief 11.0%
Patient died 11.4%
At risk 887
609
397
221
89
Values at right are for year 4. The reasons compete, so together with the 62.5% still in service
they add to 100%.
Solace: why stimulators are removed
0
1
Years after implant
0
2
4
6
8
10
Removed (or died), % of stimulators
Malfunction 0.0%
Normal battery depletion 0.0%
Other 0.0%
Infection / pocket 1.9%
Patient died 6.8%
Inadequate pain relief 10.1%
At risk 131
36
Values at right are for year 1. The reasons compete, so together with the 81.2% still in service
they add to 100%.
Solace Mini: why stimulators are removed
Page 7
Reasons for removal, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 8 of 16 ---
0
1
2
3
4
5
6
7
8
9
10
Years after implant
0
20
40
60
80
100
Malfunction-free, %
At risk
8
21
76
155
200
232
227
184
94
22
Malfunctions to date
0
1
1
4
7
17
24
27
31
35
Shape 1.06 (0.53 to 2.10). Characteristic life 32 years (16 to 66). Malfunction-free at 10 years 75%
(66 to 82). The fit and the curve part company because the curve's first drop is 1 malfunction among
8 at risk.
Meridian 16: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
0
1
2
3
4
5
6
7
8
9
10
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
354
357
399
429
311
224
164
88
32
Malfunctions to date
0
2
4
6
12
12
14
17
20
Shape 1.69 (1.12 to 2.55). Characteristic life 33 years (16 to 71). Malfunction-free at 10 years 88%
(80 to 93).
Meridian 32R: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
Page 8
Weibull fits, for Reliability Engineering, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 9 of 16 ---
0
1
2
3
4
5
6
7
8
9
10
Years after implant
50
60
70
80
90
100
Malfunction-free, %
Axis starts at 50%, not at zero
At risk
887
609
397
221
89
Malfunctions to date
5
8
11
11
17
Shape 1.82 (1.18 to 2.81). Characteristic life 23 years (9 to 58). Malfunction-free at 10 years 80%
(54 to 93). Fitted to 13 malfunctions after day 0; the 5 at implant are the drop at time zero and
are not part of the shape.
Solace: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
Page 9
Weibull fits, for Reliability Engineering, cut-off March 31, 2026
Cut-off 2026-03-31, data as of 2026-04-20

--- page 10 of 16 ---
0
1
2
3
4
5
6
7
8
9
Years after implant
0
20
40
60
80
100
Malfunction-free, %
At risk
8
21
76
155
200
232
226
171
80
20
Malfunctions to date
0
1
1
4
7
17
24
28
31
34
At year 9: 67.6% (95% limits 43.7 to 83.0). 415 of 423 devices joined the registry after implant and
count from then on, so the number at risk can rise. UNSTABLE: the first drop is 1 malfunction among
only 8 at risk, and it carries through every later year.
Meridian 16: malfunction-free survival
95% limits
Malfunction-free
0
1
2
3
4
5
6
7
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
354
357
399
392
289
201
137
64
Malfunctions to date
0
2
4
5
11
11
13
16
At year 7: 93.0% (95% limits 87.9 to 96.0). 250 of 604 devices joined the registry after implant and
count from then on, so the number at risk can rise.
Meridian 32R: malfunction-free survival
95% limits
Malfunction-free
Page 10
Malfunction-free survival, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 11 of 16 ---
0
1
2
3
4
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
830
527
326
162
45
Malfunctions to date
5
8
11
11
16
At year 4: 93.9% (95% limits 88.4 to 96.9).
Solace: malfunction-free survival
95% limits
Malfunction-free
0
1
2
3
4
5
6
7
8
9
10
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
360
390
545
727
719
636
549
394
226
125
49
Malfunctions to date
0
13
32
49
69
90
100
109
114
117
120
At year 10: 76.8% (95% limits 71.9 to 80.9). 975 of 1,335 devices joined the registry after implant
and count from then on, so the number at risk can rise.
Arc-8: malfunction-free survival
95% limits
Malfunction-free
Page 11
Malfunction-free survival, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 12 of 16 ---
0
1
2
3
4
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
1,317
828
553
275
52
Malfunctions to date
1
15
24
29
34
At year 4: 92.9% (95% limits 88.8 to 95.6).
Arc-8S: malfunction-free survival
95% limits
Malfunction-free
0
1
2
3
4
5
6
7
8
9
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
240
173
164
147
117
91
81
63
35
21
Malfunctions to date
0
6
7
8
11
13
13
13
13
13
At year 9: 91.8% (95% limits 86.2 to 95.2). 148 of 388 devices joined the registry after implant and
count from then on, so the number at risk can rise.
Plano-16: malfunction-free survival
95% limits
Malfunction-free
Page 12
Malfunction-free survival, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 13 of 16 ---
0
1
2
3
4
5
6
7
8
9
Years after implant
0
5
10
15
20
25
Removed (or died), % of stimulators
Infection / pocket 3.3%
Other 9.9%
Inadequate pain relief 12.2%
Malfunction 19.7%
Patient died 24.8%
Normal battery depletion 25.3%
At risk
8
21
76
155
200
232
226
171
80
20
Values at right are for year 9. The reasons compete, so together with the 4.7% still in service they
add to 100%. UNSTABLE: 4 early removals or deaths happened with as few as 8 at risk. They carry
through every later year.
Meridian 16: why stimulators are removed
0
1
2
3
4
5
6
7
Years after implant
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
Removed (or died), % of stimulators
Normal battery depletion 0.6%
Infection / pocket 3.3%
Malfunction 5.0%
Other 6.4%
Inadequate pain relief 15.8%
Patient died 16.7%
At risk 354
357
399
392
289
201
137
64
Values at right are for year 7. The reasons compete, so together with the 52.2% still in service
they add to 100%.
Meridian 32R: why stimulators are removed
Page 13
Reasons for removal, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 14 of 16 ---
0
1
2
3
4
Years after implant
0
2
4
6
8
10
12
Removed (or died), % of stimulators
Normal battery depletion 2.4%
Other 2.9%
Infection / pocket 3.4%
Malfunction 4.9%
Inadequate pain relief 10.9%
Patient died 11.9%
At risk 830
527
326
162
45
Values at right are for year 4. The reasons compete, so together with the 63.7% still in service
they add to 100%.
Solace: why stimulators are removed
Page 14
Reasons for removal, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 15 of 16 ---
0
1
2
3
4
5
6
7
8
9
10
Years after implant
0
20
40
60
80
100
Malfunction-free, %
At risk
8
21
76
155
200
232
226
171
80
20
Malfunctions to date
0
1
1
4
7
17
24
28
31
34
Shape 0.95 (0.45 to 1.99). Characteristic life 37 years (16 to 85). Malfunction-free at 10 years 75%
(65 to 82). The fit and the curve part company because the curve's first drop is 1 malfunction among
8 at risk.
Meridian 16: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
0
1
2
3
4
5
6
7
8
9
10
Years after implant
70
75
80
85
90
95
100
Malfunction-free, %
Axis starts at 70%, not at zero
At risk
354
357
399
392
289
201
137
64
Malfunctions to date
0
2
4
5
11
11
13
16
Shape 1.86 (1.23 to 2.81). Characteristic life 28 years (14 to 55). Malfunction-free at 10 years 86%
(76 to 92).
Meridian 32R: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
Page 15
Weibull fits, for Reliability Engineering, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17

--- page 16 of 16 ---
0
1
2
3
4
5
6
7
8
9
10
Years after implant
50
60
70
80
90
100
Malfunction-free, %
Axis starts at 50%, not at zero
At risk
830
527
326
162
45
Malfunctions to date
5
8
11
11
16
Shape 1.70 (1.06 to 2.73). Characteristic life 25 years (8 to 76). Malfunction-free at 10 years 81%
(51 to 94). Fitted to 11 malfunctions after day 0; the 5 at implant are the drop at time zero and
are not part of the shape.
Solace: Weibull fit over the survival curve
95% limits
Malfunction-free
Weibull fit
Weibull fit, projected
Page 16
Weibull fits, for Reliability Engineering, cut-off September 30, 2025
Cut-off 2025-09-30, data as of 2025-10-17
```

## results/old\_vs\_new\_method.csv

[Open the file](output/results/old_vs_new_method.csv) · CSV table, 44 KB

| cut\_off | table | model | year | measure | published | old\_method | new\_method | new\_minus\_old |
|---|---|---|---|---|---|---|---|---|
| 2025-09-30 | survival | Meridian 16 | 1 | malfunctions | 1.00 | 1.00 | 1.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 1 | at\_risk | 419.00 | 419.00 | 21.00 | -398.00 |
| 2025-09-30 | survival | Meridian 16 | 1 | survival\_pct | 99.80 | 99.76 | 87.50 | -12.26 |
| 2025-09-30 | survival | Meridian 16 | 1 | lower\_pct | 98.30 | 98.33 | 38.70 | -59.63 |
| 2025-09-30 | survival | Meridian 16 | 1 | upper\_pct | 100.00 | 99.97 | 98.14 | -1.83 |
| 2025-09-30 | survival | Meridian 16 | 2 | malfunctions | 1.00 | 1.00 | 1.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 2 | at\_risk | 410.00 | 410.00 | 76.00 | -334.00 |
| 2025-09-30 | survival | Meridian 16 | 2 | survival\_pct | 99.80 | 99.76 | 87.50 | -12.26 |
| 2025-09-30 | survival | Meridian 16 | 2 | lower\_pct | 98.30 | 98.33 | 38.70 | -59.63 |
| 2025-09-30 | survival | Meridian 16 | 2 | upper\_pct | 100.00 | 99.97 | 98.14 | -1.83 |
| 2025-09-30 | survival | Meridian 16 | 3 | malfunctions | 4.00 | 4.00 | 4.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 3 | at\_risk | 395.00 | 395.00 | 155.00 | -240.00 |
| 2025-09-30 | survival | Meridian 16 | 3 | survival\_pct | 99.00 | 99.03 | 84.70 | -14.33 |
| 2025-09-30 | survival | Meridian 16 | 3 | lower\_pct | 97.40 | 97.43 | 44.18 | -53.24 |
| 2025-09-30 | survival | Meridian 16 | 3 | upper\_pct | 99.60 | 99.63 | 96.68 | -2.95 |
| 2025-09-30 | survival | Meridian 16 | 4 | malfunctions | 7.00 | 7.00 | 7.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 4 | at\_risk | 362.00 | 362.00 | 200.00 | -162.00 |
| 2025-09-30 | survival | Meridian 16 | 4 | survival\_pct | 98.30 | 98.25 | 83.26 | -15.00 |
| 2025-09-30 | survival | Meridian 16 | 4 | lower\_pct | 96.40 | 96.37 | 45.87 | -50.50 |
| 2025-09-30 | survival | Meridian 16 | 4 | upper\_pct | 99.20 | 99.16 | 95.78 | -3.38 |
| 2025-09-30 | survival | Meridian 16 | 5 | malfunctions | 17.00 | 17.00 | 17.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 5 | at\_risk | 315.00 | 315.00 | 232.00 | -83.00 |
| 2025-09-30 | survival | Meridian 16 | 5 | survival\_pct | 95.40 | 95.37 | 79.52 | -15.86 |
| 2025-09-30 | survival | Meridian 16 | 5 | lower\_pct | 92.60 | 92.65 | 48.00 | -44.65 |
| 2025-09-30 | survival | Meridian 16 | 5 | upper\_pct | 97.10 | 97.10 | 93.09 | -4.01 |
| 2025-09-30 | survival | Meridian 16 | 6 | malfunctions | 24.00 | 24.00 | 24.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 6 | at\_risk | 258.00 | 258.00 | 226.00 | -32.00 |
| 2025-09-30 | survival | Meridian 16 | 6 | survival\_pct | 93.10 | 93.14 | 77.23 | -15.91 |
| 2025-09-30 | survival | Meridian 16 | 6 | lower\_pct | 89.90 | 89.91 | 48.29 | -41.63 |
| 2025-09-30 | survival | Meridian 16 | 6 | upper\_pct | 95.40 | 95.36 | 91.24 | -4.12 |
| 2025-09-30 | survival | Meridian 16 | 7 | malfunctions | 28.00 | 28.00 | 28.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 7 | at\_risk | 181.00 | 181.00 | 171.00 | -10.00 |
| 2025-09-30 | survival | Meridian 16 | 7 | survival\_pct | 91.40 | 91.38 | 75.65 | -15.73 |
| 2025-09-30 | survival | Meridian 16 | 7 | lower\_pct | 87.70 | 87.65 | 48.18 | -39.47 |
| 2025-09-30 | survival | Meridian 16 | 7 | upper\_pct | 94.00 | 94.02 | 89.89 | -4.14 |
| 2025-09-30 | survival | Meridian 16 | 8 | malfunctions | 31.00 | 31.00 | 31.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 8 | at\_risk | 80.00 | 80.00 | 80.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 8 | survival\_pct | 89.60 | 89.60 | 74.13 | -15.47 |
| 2025-09-30 | survival | Meridian 16 | 8 | lower\_pct | 85.30 | 85.27 | 47.89 | -37.39 |
| 2025-09-30 | survival | Meridian 16 | 8 | upper\_pct | 92.70 | 92.71 | 88.54 | -4.17 |
| 2025-09-30 | survival | Meridian 16 | 9 | malfunctions | 34.00 | 34.00 | 34.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 9 | at\_risk | 20.00 | 20.00 | 20.00 | 0.00 |
| 2025-09-30 | survival | Meridian 16 | 9 | survival\_pct | 81.70 | 81.66 | 67.56 | -14.10 |
| 2025-09-30 | survival | Meridian 16 | 9 | lower\_pct | 69.10 | 69.06 | 43.70 | -25.36 |
| 2025-09-30 | survival | Meridian 16 | 9 | upper\_pct | 89.50 | 89.50 | 83.04 | -6.46 |
| 2025-09-30 | survival | Meridian 32R | 1 | malfunctions | 2.00 | 2.00 | 2.00 | 0.00 |
| 2025-09-30 | survival | Meridian 32R | 1 | at\_risk | 568.00 | 568.00 | 357.00 | -211.00 |
| 2025-09-30 | survival | Meridian 32R | 1 | survival\_pct | 99.70 | 99.66 | 99.44 | -0.22 |
| 2025-09-30 | survival | Meridian 32R | 1 | lower\_pct | 98.60 | 98.64 | 97.77 | -0.87 |
| 2025-09-30 | survival | Meridian 32R | 1 | upper\_pct | 99.90 | 99.91 | 99.86 | -0.06 |
| 2025-09-30 | survival | Meridian 32R | 2 | malfunctions | 4.00 | 4.00 | 4.00 | 0.00 |
| 2025-09-30 | survival | Meridian 32R | 2 | at\_risk | 518.00 | 518.00 | 399.00 | -119.00 |
| 2025-09-30 | survival | Meridian 32R | 2 | survival\_pct | 99.30 | 99.28 | 98.93 | -0.35 |
| 2025-09-30 | survival | Meridian 32R | 2 | lower\_pct | 98.10 | 98.08 | 97.16 | -0.92 |
| 2025-09-30 | survival | Meridian 32R | 2 | upper\_pct | 99.70 | 99.73 | 99.60 | -0.13 |
| 2025-09-30 | survival | Meridian 32R | 3 | malfunctions | 5.00 | 5.00 | 5.00 | 0.00 |
| 2025-09-30 | survival | Meridian 32R | 3 | at\_risk | 418.00 | 418.00 | 392.00 | -26.00 |
| 2025-09-30 | survival | Meridian 32R | 3 | survival\_pct | 99.10 | 99.08 | 98.68 | -0.39 |
| 2025-09-30 | survival | Meridian 32R | 3 | lower\_pct | 97.80 | 97.80 | 96.86 | -0.93 |

… (635 more rows in the original file)

## results/removal\_by\_year.csv

[Open the file](output/results/removal_by_year.csv) · CSV table, 23 KB

| cut\_off | model | year | reason | pct | note |
|---|---|---|---|---|---|
| 2026-03-31 | Meridian 16 | 1 | Malfunction | 12.50 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 1 | Normal battery depletion | 0.00 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 1 | Infection / pocket | 0.00 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 1 | Inadequate pain relief | 0.00 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 1 | Other | 6.13 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 1 | Patient died | 13.98 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Malfunction | 12.50 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Normal battery depletion | 0.00 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Infection / pocket | 2.10 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Inadequate pain relief | 3.04 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Other | 6.13 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 2 | Patient died | 18.63 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Malfunction | 14.27 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Normal battery depletion | 0.00 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Infection / pocket | 2.51 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Inadequate pain relief | 4.16 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Other | 7.21 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 3 | Patient died | 20.07 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Malfunction | 15.12 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Normal battery depletion | 0.29 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Infection / pocket | 2.84 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Inadequate pain relief | 6.57 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Other | 8.26 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 4 | Patient died | 21.30 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Malfunction | 17.03 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Normal battery depletion | 1.42 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Infection / pocket | 3.03 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Inadequate pain relief | 8.75 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Other | 8.46 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 5 | Patient died | 22.85 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Malfunction | 18.08 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Normal battery depletion | 3.16 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Infection / pocket | 3.17 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Inadequate pain relief | 10.54 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Other | 9.21 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 6 | Patient died | 24.03 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Malfunction | 18.48 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Normal battery depletion | 8.41 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Infection / pocket | 3.17 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Inadequate pain relief | 11.35 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Other | 9.75 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 7 | Patient died | 24.43 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Malfunction | 19.01 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Normal battery depletion | 17.05 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Infection / pocket | 3.31 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Inadequate pain relief | 12.04 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Other | 9.89 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 8 | Patient died | 24.70 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Malfunction | 19.71 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Normal battery depletion | 25.84 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Infection / pocket | 3.31 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Inadequate pain relief | 12.21 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Other | 9.89 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 16 | 9 | Patient died | 24.70 | Unstable: 4 early removals or deaths, with as few as 8 at risk, shift every figure for this model. |
| 2026-03-31 | Meridian 32R | 1 | Malfunction | 0.54 |   |
| 2026-03-31 | Meridian 32R | 1 | Normal battery depletion | 0.00 |   |
| 2026-03-31 | Meridian 32R | 1 | Infection / pocket | 1.11 |   |
| 2026-03-31 | Meridian 32R | 1 | Inadequate pain relief | 2.22 |   |
| 2026-03-31 | Meridian 32R | 1 | Other | 0.82 |   |

… (199 more rows in the original file)

## results/run\_log.txt

[Open the file](output/results/run_log.txt) · text, 2 KB

```
ppr_curves.py 3.0
python 3.13.18, numpy 2.5.3, pandas 3.0.5, matplotlib 3.11.2
extract keyed through 2026-04-20

input files (SHA-256)
  417427a29fd7917a477bbb6399bcb3efed2c2425b82bfe68e55857edffae94df  registry_patients.csv
  b87acdc4e180ffc45119961e2cb978b01c6a556da0ffc9132472020a53c45d41  registry_devices.csv
  2b7c8c870a772040a7122a4969b43a2ab4a361bbd25d29f984dfaa18576000e9  registry_events.csv
  198804896f7708b7f55c4a21ef8212612e409cb847c3d6c0662a3d64a78889d1  registry_visits.csv
  948266c73da5ff42fb939fcc1d57439afb24c5c62e92ab838049db5d5e615b75  cec_decisions.csv
  01abe6e192e38073faa51d44d8f59021bf794d81a09a14d568b4f4b31d4004f5  rpa_log.xlsx
  51a4fc050286122639d1b22dccb0630b05d905a90e843c24634c77bcf0e8a62a  data_dictionary.xlsx

cut-off 2026-03-31, data as of 2026-04-20
  1,750 patients, 5,355 devices implanted by the cut-off
  5,191 devices in the survival estimates; 164 left out because they had malfunctioned, come out or been last seen by the day the patient enrolled
  1,788 devices enter after implant
  events by source of category: CEC 1,183, RPA 244, site 34
  CHECK: 4 patient(s) enrolled before the registry opened on 2019-07-08: TR-105-001, TR-148-001, TR-161-001, TR-197-001. Used as keyed.
  CHECK: 3 device(s) whose patient left as 'System explanted' but with no removal keyed: SLC332732H, S8229969L, S8384172L. Treated as in service to the exit date.
  CHECK: 8 malfunction(s) counted on the site's reason alone, no RPA finding or CEC decision yet: Arc-8S 4, Meridian 16 2, Solace 1, Plano-16 1.

cut-off 2025-09-30, data as of 2025-10-17
  1,697 patients, 5,170 devices implanted by the cut-off
  5,006 devices in the survival estimates; 164 left out because they had malfunctioned, come out or been last seen by the day the patient enrolled
  1,788 devices enter after implant
  events by source of category: CEC 1,074, RPA 222, site 31
  CHECK: 4 patient(s) enrolled before the registry opened on 2019-07-08: TR-105-001, TR-148-001, TR-161-001, TR-197-001. Used as keyed.
  CHECK: 3 device(s) whose patient left as 'System explanted' but with no removal keyed: SLC205608H, S8695585L, S8727015L. Treated as in service to the exit date.
  CHECK: 6 malfunction(s) counted on the site's reason alone, no RPA finding or CEC decision yet: Arc-8 3, Meridian 32R 1, Meridian 16 1, Arc-8S 1.
```

## results/survival\_by\_year.csv

[Open the file](output/results/survival_by_year.csv) · CSV table, 7 KB

| cut\_off | component | model | year | devices | malfunctions | at\_risk | survival\_pct | lower\_pct | upper\_pct | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-31 | IPG | Meridian 16 | 1 | 423 | 1 | 21 | 87.50 | 38.70 | 98.14 | Unstable: rests on 1 early malfunction among only 8 at risk. |
| 2026-03-31 | IPG | Meridian 16 | 2 | 423 | 1 | 76 | 87.50 | 38.70 | 98.14 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 100.0% still are. |
| 2026-03-31 | IPG | Meridian 16 | 3 | 423 | 4 | 155 | 84.70 | 44.18 | 96.68 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 96.8% still are (90.3 to 99.0). |
| 2026-03-31 | IPG | Meridian 16 | 4 | 423 | 7 | 200 | 83.26 | 45.87 | 95.78 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 95.1% still are (89.1 to 97.9). |
| 2026-03-31 | IPG | Meridian 16 | 5 | 423 | 17 | 232 | 79.52 | 48.00 | 93.09 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 90.9% still are (85.0 to 94.5). |
| 2026-03-31 | IPG | Meridian 16 | 6 | 423 | 24 | 227 | 77.23 | 48.29 | 91.24 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 88.3% still are (82.4 to 92.3). |
| 2026-03-31 | IPG | Meridian 16 | 7 | 423 | 27 | 184 | 76.14 | 48.24 | 90.31 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 87.0% still are (81.0 to 91.2). |
| 2026-03-31 | IPG | Meridian 16 | 8 | 423 | 31 | 94 | 74.32 | 47.95 | 88.71 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 84.9% still are (78.8 to 89.4). |
| 2026-03-31 | IPG | Meridian 16 | 9 | 423 | 35 | 22 | 68.43 | 45.05 | 83.49 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 78.2% still are (68.7 to 85.1). |
| 2026-03-31 | IPG | Meridian 32R | 1 | 604 | 2 | 357 | 99.44 | 97.77 | 99.86 |   |
| 2026-03-31 | IPG | Meridian 32R | 2 | 604 | 4 | 399 | 98.93 | 97.16 | 99.60 |   |
| 2026-03-31 | IPG | Meridian 32R | 3 | 604 | 6 | 429 | 98.45 | 96.58 | 99.30 |   |
| 2026-03-31 | IPG | Meridian 32R | 4 | 604 | 12 | 311 | 96.82 | 94.46 | 98.19 |   |
| 2026-03-31 | IPG | Meridian 32R | 5 | 604 | 12 | 224 | 96.82 | 94.46 | 98.19 |   |
| 2026-03-31 | IPG | Meridian 32R | 6 | 604 | 14 | 164 | 95.73 | 92.69 | 97.52 |   |
| 2026-03-31 | IPG | Meridian 32R | 7 | 604 | 17 | 88 | 93.60 | 89.37 | 96.19 |   |
| 2026-03-31 | IPG | Meridian 32R | 8 | 604 | 20 | 32 | 89.13 | 81.52 | 93.72 |   |
| 2026-03-31 | IPG | Solace | 1 | 887 | 8 | 609 | 99.02 | 98.03 | 99.51 |   |
| 2026-03-31 | IPG | Solace | 2 | 887 | 11 | 397 | 98.42 | 97.11 | 99.14 |   |
| 2026-03-31 | IPG | Solace | 3 | 887 | 11 | 221 | 98.42 | 97.11 | 99.14 |   |
| 2026-03-31 | IPG | Solace | 4 | 887 | 17 | 89 | 94.61 | 90.22 | 97.06 |   |
| 2026-03-31 | IPG | Solace Mini | 1 | 131 | 0 | 36 | 100.00 |   |   | No malfunctions, so the method gives no limits. With 36 followed this long, survival as low as 90% cannot be ruled out. |
| 2026-03-31 | LEAD | Arc-8 | 1 | 1335 | 13 | 390 | 96.41 | 93.90 | 97.90 |   |
| 2026-03-31 | LEAD | Arc-8 | 2 | 1335 | 32 | 545 | 92.55 | 89.60 | 94.69 |   |
| 2026-03-31 | LEAD | Arc-8 | 3 | 1335 | 49 | 727 | 90.11 | 87.04 | 92.49 |   |
| 2026-03-31 | LEAD | Arc-8 | 4 | 1335 | 69 | 731 | 87.69 | 84.54 | 90.24 |   |
| 2026-03-31 | LEAD | Arc-8 | 5 | 1335 | 91 | 675 | 85.01 | 81.77 | 87.71 |   |
| 2026-03-31 | LEAD | Arc-8 | 6 | 1335 | 104 | 589 | 83.32 | 80.03 | 86.12 |   |
| 2026-03-31 | LEAD | Arc-8 | 7 | 1335 | 113 | 465 | 81.89 | 78.51 | 84.78 |   |
| 2026-03-31 | LEAD | Arc-8 | 8 | 1335 | 119 | 284 | 80.51 | 76.99 | 83.54 |   |
| 2026-03-31 | LEAD | Arc-8 | 9 | 1335 | 123 | 145 | 79.00 | 75.21 | 82.28 |   |
| 2026-03-31 | LEAD | Arc-8 | 10 | 1335 | 126 | 71 | 76.87 | 72.35 | 80.76 |   |
| 2026-03-31 | LEAD | Arc-8S | 1 | 1408 | 18 | 983 | 98.49 | 97.61 | 99.05 |   |
| 2026-03-31 | LEAD | Arc-8S | 2 | 1408 | 28 | 633 | 97.22 | 95.95 | 98.09 |   |
| 2026-03-31 | LEAD | Arc-8S | 3 | 1408 | 34 | 393 | 96.00 | 94.30 | 97.20 |   |
| 2026-03-31 | LEAD | Arc-8S | 4 | 1408 | 45 | 135 | 91.60 | 88.09 | 94.10 |   |
| 2026-03-31 | LEAD | Plano-16 | 1 | 403 | 6 | 184 | 97.09 | 93.63 | 98.69 |   |
| 2026-03-31 | LEAD | Plano-16 | 2 | 403 | 7 | 175 | 96.55 | 92.89 | 98.35 |   |
| 2026-03-31 | LEAD | Plano-16 | 3 | 403 | 8 | 173 | 96.00 | 92.14 | 97.99 |   |
| 2026-03-31 | LEAD | Plano-16 | 4 | 403 | 11 | 133 | 94.14 | 89.60 | 96.73 |   |
| 2026-03-31 | LEAD | Plano-16 | 5 | 403 | 14 | 99 | 91.73 | 86.23 | 95.09 |   |
| 2026-03-31 | LEAD | Plano-16 | 6 | 403 | 15 | 86 | 90.77 | 84.89 | 94.44 |   |
| 2026-03-31 | LEAD | Plano-16 | 7 | 403 | 15 | 71 | 90.77 | 84.89 | 94.44 |   |
| 2026-03-31 | LEAD | Plano-16 | 8 | 403 | 15 | 47 | 90.77 | 84.89 | 94.44 |   |
| 2026-03-31 | LEAD | Plano-16 | 9 | 403 | 15 | 25 | 90.77 | 84.89 | 94.44 |   |
| 2025-09-30 | IPG | Meridian 16 | 1 | 423 | 1 | 21 | 87.50 | 38.70 | 98.14 | Unstable: rests on 1 early malfunction among only 8 at risk. |
| 2025-09-30 | IPG | Meridian 16 | 2 | 423 | 1 | 76 | 87.50 | 38.70 | 98.14 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 100.0% still are. |
| 2025-09-30 | IPG | Meridian 16 | 3 | 423 | 4 | 155 | 84.70 | 44.18 | 96.68 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 96.8% still are (90.3 to 99.0). |
| 2025-09-30 | IPG | Meridian 16 | 4 | 423 | 7 | 200 | 83.26 | 45.87 | 95.78 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 95.1% still are (89.1 to 97.9). |
| 2025-09-30 | IPG | Meridian 16 | 5 | 423 | 17 | 232 | 79.52 | 48.00 | 93.09 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 90.9% still are (85.0 to 94.5). |
| 2025-09-30 | IPG | Meridian 16 | 6 | 423 | 24 | 226 | 77.23 | 48.29 | 91.24 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 88.3% still are (82.4 to 92.3). |
| 2025-09-30 | IPG | Meridian 16 | 7 | 423 | 28 | 171 | 75.65 | 48.18 | 89.89 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 86.5% still are (80.4 to 90.7). |
| 2025-09-30 | IPG | Meridian 16 | 8 | 423 | 31 | 80 | 74.13 | 47.89 | 88.54 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 84.7% still are (78.5 to 89.3). |
| 2025-09-30 | IPG | Meridian 16 | 9 | 423 | 34 | 20 | 67.56 | 43.70 | 83.04 | Unstable: rests on 1 early malfunction among only 8 at risk. Of those working at year 1, 77.2% still are (65.1 to 85.6). |
| 2025-09-30 | IPG | Meridian 32R | 1 | 604 | 2 | 357 | 99.44 | 97.77 | 99.86 |   |
| 2025-09-30 | IPG | Meridian 32R | 2 | 604 | 4 | 399 | 98.93 | 97.16 | 99.60 |   |
| 2025-09-30 | IPG | Meridian 32R | 3 | 604 | 5 | 392 | 98.68 | 96.86 | 99.45 |   |
| 2025-09-30 | IPG | Meridian 32R | 4 | 604 | 11 | 289 | 96.88 | 94.42 | 98.26 |   |
| 2025-09-30 | IPG | Meridian 32R | 5 | 604 | 11 | 201 | 96.88 | 94.42 | 98.26 |   |

… (30 more rows in the original file)

## results/weibull\_fits.csv

[Open the file](output/results/weibull_fits.csv) · CSV table, 2 KB

| cut\_off | model | devices | malfunctions | day0\_malfunctions | watched\_from\_implant | malfunctions\_in\_fit | shape | shape\_lower | shape\_upper | char\_life\_years | char\_life\_lower | char\_life\_upper | free\_at\_10y\_pct | free\_at\_10y\_lower | free\_at\_10y\_upper |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-31 | Meridian 16 | 423 | 36 | 0 | 8 | 36 | 1.06 | 0.53 | 2.10 | 32.08 | 15.51 | 66.36 | 74.67 | 65.79 | 81.57 |
| 2026-03-31 | Meridian 32R | 604 | 20 | 0 | 354 | 20 | 1.69 | 1.12 | 2.55 | 33.48 | 15.88 | 70.58 | 87.77 | 79.70 | 92.77 |
| 2026-03-31 | Solace | 887 | 18 | 5 | 887 | 13 | 1.82 | 1.18 | 2.81 | 23.27 | 9.28 | 58.36 | 80.21 | 53.58 | 92.51 |
| 2026-03-31 | Solace Mini | 131 | 0 | 0 | 131 | 0 |   |   |   |   |   |   |   |   |   |
| 2025-09-30 | Meridian 16 | 423 | 34 | 0 | 8 | 34 | 0.95 | 0.45 | 1.99 | 36.83 | 15.90 | 85.33 | 74.72 | 65.01 | 82.10 |
| 2025-09-30 | Meridian 32R | 604 | 19 | 0 | 354 | 19 | 1.86 | 1.23 | 2.81 | 27.62 | 13.95 | 54.68 | 85.93 | 75.74 | 92.05 |
| 2025-09-30 | Solace | 830 | 16 | 5 | 830 | 11 | 1.70 | 1.06 | 2.73 | 25.30 | 8.43 | 75.92 | 80.93 | 51.10 | 93.55 |
| 2025-09-30 | Solace Mini | 109 | 0 | 0 | 109 | 0 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)
