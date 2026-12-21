"""Tests behind the judgment calls: developer step or vintage, and developer buy-backs."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import tape as tp
from .model import fit


def step_or_vintage(tape, asof, dev, start, vintage):
    """Log-likelihood of the missed-payment model with a step, a vintage adjustment, both or neither."""
    y0, y1 = vintage
    rows, base = [], None
    for name, sh, vt in (("Neither", None, ()), (f"{y0}-{y1} vintage adjustment only", None, [(dev, y0, y1)]),
                         (f"Step from {start} only", [(dev, start)], ()), ("Both", [(dev, start)], [(dev, y0, y1)])):
        h = fit(tape, asof, shifts=sh, vintages=vt).hazards["miss"]
        base = h.loglik if base is None else base
        c = dict(zip(h.names, h.coef))
        lab = [n for n in h.names if "step from" in n or "originated" in n]
        rows.append({"Model": name, "Gain in fit (2 x log-likelihood)": 2 * (h.loglik - base),
                     "Estimated multiplier(s)": ", ".join(f"{np.exp(c[n]):.2f}" for n in lab) or "-"})
    return pd.DataFrame(rows)


def by_vintage(model, step):
    """Missed payments / expected at the pre-step level, before and after the step, by vintage."""
    m = model.monthly[model.monthly["DEV_CD"] == step.dev].copy()
    h = model.hazards["miss"]
    k = np.exp(h.coef[h.names.index(step.label)])
    after = m["CAL"] >= step.start
    m["expected"] = np.where(after, m["expected"] / k, m["expected"])
    m["Origination"] = pd.cut(m["VINTAGE"], [0, 2018, 2020, 2021, 2022, 2023, 2024, 9999],
                              labels=["2018 and earlier", "2019-2020", "2021", "2022", "2023", "2024", "2025-2026"]).astype(str)
    g = m.groupby(["Origination", after.map({False: "before", True: "after"})])[["missed", "expected"]].sum()
    r = (g["missed"] / g["expected"]).unstack()
    return pd.DataFrame({"Originated": r.index, "Before the step": r.get("before"), "After the step": r["after"],
                         "Missed payments after": g["missed"].unstack()["after"]}).reset_index(drop=True)


def after_event(model, step, first_month):
    """Is the step still there from ``first_month`` on? Observed against both levels."""
    f = pd.Timestamp(first_month)
    m = model.monthly[(model.monthly["DEV_CD"] == step.dev) & (model.monthly["CAL"] >= f.year * 12 + f.month - 1)]
    h = model.hazards["miss"]
    k = np.exp(h.coef[h.names.index(step.label)])
    o, e = int(m["missed"].sum()), m["expected"].sum()
    return pd.DataFrame([{"Months": f"{f:%b %Y} to {model.asof:%b %Y}", "Current note-months": int(m["current"].sum()),
                          "Missed payments, actual": o, "Expected if the step continues": e,
                          "Expected at the pre-step level": e / k,
                          "Chance of this many at the pre-step level": stats.poisson.sf(o - 1, e / k)}])


def quarterly(model, step, letters=None, sender=None):
    """Developer missed-payment rate by quarter with the level expected without the step."""
    m = model.monthly[model.monthly["DEV_CD"] == step.dev].copy()
    h = model.hazards["miss"]
    k = np.exp(h.coef[h.names.index(step.label)])
    m["pre"] = np.where(m["CAL"] >= step.start, m["expected"] / k, m["expected"])
    m["Q"] = pd.PeriodIndex([tp.month_end(c) for c in m["CAL"]], freq="Q")
    g = m.groupby("Q")[["current", "missed", "expected", "pre"]].sum()
    out = pd.DataFrame({"rate": g["missed"] / g["current"], "fitted": g["expected"] / g["current"],
                        "without step": g["pre"] / g["current"]})
    if letters is not None:
        x = letters[(letters["DEV_CD"] == step.dev) & (letters["SENDER"] == sender)]
        out["letters"] = x.groupby(pd.PeriodIndex(x["RECEIVED"], freq="Q")).size().reindex(out.index, fill_value=0)
    return out


def buyback_use(tape, asof, cap=0.20):
    """Developer buy-backs against the MLPSA 5.04 cap (share of balance at purchase)."""
    t = tp.snapshot(tape, asof)
    at_buy = tp.scheduled_balance(t["ORIG_BAL"], t["NOTE_RATE"], t["TERM_MOS"],
                                  tp.month_number(t["PURCH_DT"]) - tp.month_number(t["ORIG_DT"]))
    late = (t["LIQ_CD"] == "PIFD") & t["PAY_HIST"].str[-2:-1].isin(["2", "3", "4", "5"])
    year = (tp.asof_month(asof) - tp.month_number(t["LIQ_DT"])) < 12
    g = pd.DataFrame({"Developer": t["DEV_CD"], "Balance bought": at_buy, "Notes bought back": late.astype(int),
                      "Bought back": np.where(late, t["LIQ_BAL"], 0.0),
                      "of which last 12 months": np.where(late & year, t["LIQ_BAL"], 0.0)}).groupby("Developer").sum()
    g["Share used"] = g["Bought back"] / g["Balance bought"]
    g["Cap"] = np.where(g["Notes bought back"] > 0, cap, np.nan)
    return g.reset_index()
