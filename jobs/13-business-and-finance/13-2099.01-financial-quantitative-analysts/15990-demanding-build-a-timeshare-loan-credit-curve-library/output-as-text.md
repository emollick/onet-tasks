# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## calico\_curves/calico\_curves/\_\_init\_\_.py

[Open the file](output/calico_curves/calico_curves/__init__.py) · Python code, 1 KB

```
"""Credit curve library for timeshare notes (QL-07). See README.md."""
from .model import CurveModel, Projection, fit
from .tape import TapeError, load_tape, outcomes, snapshot

__all__ = ["load_tape", "fit", "CurveModel", "Projection", "snapshot", "outcomes", "TapeError"]
__version__ = "1.0.0"
```

## calico\_curves/calico\_curves/\_\_main\_\_.py

[Open the file](output/calico_curves/calico_curves/__main__.py) · Python code, 1 KB

```
"""Command line: ``python -m calico_curves --inputs DIR --config FILE --out FILE``."""
import argparse
import time

from .figures import figures
from .workbook import build, load_config


def main(argv=None):
    """Fit, project and write the results workbook named in the config."""
    p = argparse.ArgumentParser(prog="calico_curves", description="Build the credit curve results workbook.")
    p.add_argument("--inputs", required=True, help="folder holding the files named in the config")
    p.add_argument("--config", required=True, help="run config, e.g. config/run_2026Q3.json")
    p.add_argument("--out", required=True, help="workbook to write")
    p.add_argument("--figures", help="optional folder for the model note charts (PNG)")
    a = p.parse_args(argv)
    t = time.time()
    r = build(load_config(a.config), a.inputs, a.out)
    if a.figures:
        figures(r, a.figures)
    print(f"done in {time.time() - t:.0f} s")
    return r


if __name__ == "__main__":
    main()
```

## calico\_curves/calico\_curves/backtest.py

[Open the file](output/calico_curves/calico_curves/backtest.py) · Python code, 3 KB

```
"""Out-of-time test: fit on what was known at a past month-end, project, compare."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import tape as tp
from .bridge import tool_paths
from .model import fit
from .simulate import interval, simulate


def backtest(tape, asof, months, *, draws=1000, seed=817, level=0.90, **fit_options):
    """Compare expected and actual numbers of gross defaults by developer.

    Takes every note on the book at ``asof`` that had not already defaulted, late notes
    included. Actual defaults on Sierra Palms and Lantern Mesa are reduced by developer
    buy-backs, so two like-for-like comparisons are made: (A) the strict definition
    against a projection with buy-backs at the share known at ``asof``; (B) defaults plus
    the buy-backs that would have defaulted against the base projection without buy-backs.

    Returns (table by developer, timing table, details dict).
    """
    m = fit(tape, asof, **fit_options)
    plain = fit(tape, asof, shifts=None)
    known = tp.snapshot(tape, asof)
    book = known[known["LIQ_CD"].isna() & ~known["PAY_HIST"].str.contains("[45]")]
    a = tp.asof_month(asof)
    later = tp.snapshot(tape, tp.month_end(a + months))
    o = tp.outcomes(later).loc[book.index]
    dev = book["DEV_CD"]
    hit = (o["OUTCOME"] == "Gross default") & (o["OUT_MONTH"] > a)
    bought = o["BUYBACK"]
    conv = m.roll["3"][0] / m.roll["3"].sum()

    with_bb = m.project(book, asof, months, buyback=True)
    none = m.project(book, asof, months)
    nostep = plain.project(book, asof, months, buyback=True)
    tool = dict(tool_paths(tape, book.assign(LIQ_CD=np.nan), asof))["tool"][:, :months].sum(1) / book["CUR_BAL"].to_numpy()
    sim = simulate(m, book, asof, months, draws=draws, seed=seed, buyback=True)

    def row(name, use):
        c = sim["counts"] if name == "Total" else sim["dev_counts"][name]
        lo, hi = interval(c[:, -1], level)
        e, act = with_bb.flows["default_count"][use].sum(), int(hit[use].sum())
        e2, a2 = none.flows["default_count"][use].sum(), hit[use].sum() + conv * bought[use].sum()
        return {"Developer": name, "Notes on book": int(use.sum()), "Expected defaults (A)": e, "90% low": lo, "90% high": hi,
                "Actual defaults": act, "Actual / expected (A)": act / e, "Bought back at 90+": int(bought[use].sum()),
                "Expected, no buy-backs (B)": e2, "Actual incl. buy-backs x conversion (B)": a2, "Actual / expected (B)": a2 / e2,
                "Expected (A) without step": nostep.flows["default_count"][use].sum(), "Current tool, same date": tool[use].sum()}

    every = np.ones(len(book), bool)
    table = pd.DataFrame([row(d, (dev == d).to_numpy()) for d in sorted(dev.unique())] + [row("Total", every)])
    when = (o["OUT_MONTH"] - a).where(hit)
    cum = with_bb.flows["default_count"].sum(0).cumsum()
    lo, hi = interval(sim["counts"], level)
    marks = [k for k in (3, 6, 9, 12, 18, 24) if k <= months]
    timing = pd.DataFrame({"Months after": marks, "Expected defaults (A)": [cum[k - 1] for k in marks],
                           "90% low": [lo[k - 1] for k in marks], "90% high": [hi[k - 1] for k in marks],
                           "Actual defaults": [int((when <= k).sum()) for k in marks]})
    return table, timing, {"model": m, "conversion": conv}
```

## calico\_curves/calico\_curves/bridge.py

[Open the file](output/calico_curves/calico_curves/bridge.py) · Python code, 6 KB

```
"""The current tool (curve_tool_v3.py), reproduced, and the bridge from it to the new figure."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import tape as tp

BANDS = [(0, 1, "No score"), (1, 650, "<650"), (650, 700, "650-699"), (700, 750, "700-749"), (750, 999, "750+")]
MAXM = 180


def _band(f):
    return np.select([(f >= lo) & (f < hi) for lo, hi, _ in BANDS], range(len(BANDS)), -1)


def _hazard(band, end, event_age, weight, start):
    """Band-level monthly event rates: events / notes at risk, MOB 1..180."""
    h = np.zeros((len(BANDS), MAXM + 1))
    for b in range(len(BANDS)):
        x = band == b
        ent = np.bincount(np.clip(start[x] + 1, 0, MAXM + 1).astype(int), minlength=MAXM + 3)[:MAXM + 2]
        lev = np.bincount(np.clip(end[x] + 1, 0, MAXM + 1).astype(int), minlength=MAXM + 3)[:MAXM + 2]
        risk = np.cumsum(ent) - np.cumsum(lev)
        e = x & (event_age >= 1) & (event_age <= MAXM)
        d = np.bincount(event_age[e].astype(int), weight[e], MAXM + 1)
        n = risk[:MAXM + 1]
        h[b] = np.divide(d, n, out=np.zeros(MAXM + 1), where=n > 0)
    return h


def tool_paths(tape, loans, asof):
    """Steps 0 to 6 of the bridge: cumulative gross default dollars by month, per note.

    Step 0 is the current tool. Each later step changes one thing and keeps the rest.
    Returns a list of (key, N x H array) for the notes on the book at ``asof``.
    """
    a = tp.asof_month(asof)
    t = tp.snapshot(tape, asof).reset_index(drop=True)
    o = tp.outcomes(t)
    m0 = tp.month_number(t["ORIG_DT"])
    removed = np.nan_to_num(tp.month_number(t["LIQ_DT"]), nan=a)
    age_end, age_buy = removed - m0, tp.month_number(t["PURCH_DT"]) - m0
    band = _band(t["FICO_ORIG"].to_numpy())
    none, one = np.full(len(t), -1.0), np.ones(len(t))
    co = (t["LIQ_CD"] == "CO").to_numpy()
    dflt = (o["OUTCOME"] == "Gross default").to_numpy()
    zero = np.zeros(len(t))

    h0 = _hazard(band, age_end, np.where(co, age_end, none), one, zero)
    end1 = np.where(dflt, o["OUT_MOB"], age_end)
    h1 = _hazard(band, end1, np.where(dflt, end1, none), one, zero)
    h2 = _hazard(band, end1, np.where(dflt, end1, none), one, age_buy)
    buy = o["BUYBACK"].to_numpy()
    tr = tp.transitions(t)
    n_def, n_cure = [((tr["FROM"] == "3") & (tr["TO"] == k)).sum() for k in ("DEF", "C")]
    w = np.where(buy, n_def / (n_def + n_cure), 1.0)
    h3 = _hazard(band, end1, np.where(dflt | buy, end1, none), w, age_buy)
    vp = (o["OUTCOME"] == "Voluntary prepayment").to_numpy()
    hp = _hazard(band, end1, np.where(vp, end1, none), one, age_buy)

    p = loans.reset_index(drop=True)
    mob = (a - tp.month_number(p["ORIG_DT"])).astype(int)
    term = p["TERM_MOS"].to_numpy()
    pb = _band(p["FICO_ORIG"].to_numpy())
    H = int((term - mob).max())
    at = mob[:, None] + np.arange(1, H + 1)[None, :]
    live = at <= np.minimum(term, MAXM)[:, None]
    look = np.minimum(at, MAXM)
    flat = p["CUR_BAL"].to_numpy()[:, None]
    now = tp.scheduled_balance(1.0, p["NOTE_RATE"].to_numpy(), term, mob)[:, None]
    then = tp.scheduled_balance(1.0, p["NOTE_RATE"].to_numpy()[:, None], term[:, None], at - 4)
    bal = np.minimum(flat * np.divide(then, now, out=np.zeros_like(then), where=now > 0), flat)

    def path(hd, hq=None, dollars=flat, wait=0):
        hd = np.where(live, hd[pb[:, None], look], 0)
        hd[:, :wait] = 0
        hq = np.where(live & (at < term[:, None]), hq[pb[:, None], look], 0) if hq is not None else 0 * hd
        s = np.cumprod(1 - hd - hq, 1)
        before = np.concatenate([np.ones((len(hd), 1)), s[:, :-1]], 1)
        return before * hd * dollars

    return [("tool", path(h0)), ("definition", path(h1)), ("late entry", path(h2)), ("buy-backs", path(h3)),
            ("competing", path(h3, hp)), ("balance", path(h3, hp, bal)), ("current", path(h3, hp, bal, 3))]


LABELS = {
    "tool": ("Current tool", "curve_tool_v3.py as run 5 August 2026, reproduced here to check the starting point."),
    "definition": ("Default counted at first 120 days past due",
                   "The tool counts charge-off codes only. The term summary counts the first month-end at 120 days, "
                   "even if the note later cures or pays off. Before Feb 2023 charge-off waited for 180 days."),
    "late entry": ("Notes counted at risk only once we own them",
                   "The tool counts a seasoned bulk note as at risk from origination, in months when a default could "
                   "not have reached our tape. That padding made early default rates too low."),
    "buy-backs": ("Developer buy-backs of 90-day notes not treated as payoffs",
                  "Sierra Palms and Lantern Mesa bought back notes at 90-119 days past due (MLPSA 5.04). The tool "
                  "treats them as good payoffs. Here they carry the 94% default rate of other 90-day notes."),
    "competing": ("Notes can prepay before they default",
                  "The tool assumes every note stays until maturity. Over a third of the pool balance is expected to pay off early."),
    "balance": ("Default dollars at the balance then owed",
                "The tool multiplies by cut-off balance. The term summary uses the balance at the last payment before default."),
    "current": ("Every pool note is current at cut-off",
                "A current note needs four missed payments to default, so there are no defaults before November 2026."),
    "drivers": ("Developer, score, down payment and term in place of five score bands",
                "Regression curves, smoothed over month on book and held flat where history runs out. No Lantern Mesa step yet."),
    "step": ("Lantern Mesa step from January 2024 carried forward",
             "Missed payments there have run 1.76 times the earlier level since January 2024 and have not come down."),
}
```

## calico\_curves/calico\_curves/evidence.py

[Open the file](output/calico_curves/calico_curves/evidence.py) · Python code, 5 KB

```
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
```

## calico\_curves/calico\_curves/figures.py

[Open the file](output/calico_curves/calico_curves/figures.py) · Python code, 3 KB

```
"""Charts for the model note."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .simulate import interval

INK, RUST, GREY = "#1F3A4D", "#B5482F", "#8FA9B8"


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)


def figures(r, folder):
    """Write triggers.png (base case against triggers) and lantern.png (missed payments and letters)."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    cfg, bal = r["cfg"], r["balance"]
    T = r["base"].total
    lo, hi = interval(r["sim"]["dollars"] / bal * 100, cfg["interval"])
    x, n = T["month"], 84
    fig, ax = plt.subplots(figsize=(6.6, 2.75), dpi=200)
    ax.fill_between(x[:n], lo[:n], hi[:n], color=GREY, alpha=.35, lw=0)
    ax.plot(x[:n], (T["gross_default"].cumsum() / bal * 100)[:n], color=INK, lw=2)
    tool = r["bridge"].iloc[0]
    k = cfg["pool_months"]
    ax.plot(k, [tool[f"Month {i}"] * 100 for i in k], color=GREY, marker="o", ms=4, lw=1, ls="--")
    for m, v in cfg["triggers"].items():
        ax.plot(int(m), v * 100, marker="D", color=RUST, ms=6)
        ax.annotate(f"{v:.2%}", (int(m), v * 100), textcoords="offset points", xytext=(-6, 6), fontsize=8, color=RUST, ha="right")
    ax.text(73, 12.4, "New base case,\n90% interval", color=INK, fontsize=8, va="bottom", ha="center")
    ax.text(45, 8.0, "Current tool", color="#5F7886", fontsize=8)
    ax.text(61.2, 19.2, "Trigger level", color=RUST, fontsize=8)
    ax.set_xlim(0, n)
    ax.set_ylim(0, 23)
    ax.set_xticks(range(0, n + 1, 12))
    ax.set_xlabel("Months after cut-off", fontsize=8)
    ax.set_ylabel("% of cut-off balance", fontsize=8)
    _style(ax)
    fig.tight_layout()
    fig.savefig(folder / "triggers.png")
    plt.close(fig)

    q = r["quarterly"]
    q = q[q.index >= "2021Q1"]
    i = np.arange(len(q))
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 3.0), dpi=200, sharex=True, gridspec_kw={"height_ratios": [2.2, 1]})
    a.plot(i, q["rate"] * 100, color=INK, marker="o", ms=3.5, lw=1.2)
    a.plot(i, q["fitted"] * 100, color=RUST, lw=1.4)
    a.plot(i, q["without step"] * 100, color=RUST, lw=1.2, ls=":")
    a.set_ylim(0, 3.4)
    a.set_ylabel("% missing a\npayment, monthly", fontsize=8)
    a.text(5.3, 2.1, "Actual", color=INK, fontsize=8)
    a.text(12.1, 2.72, "Model", color=RUST, fontsize=8)
    a.text(13.2, 0.85, "Model without the step", color=RUST, fontsize=8)
    b.bar(i, q["letters"], color=GREY, width=.7)
    b.set_ylabel("Red Butte\nletters", fontsize=8)
    b.set_xticks(i[::2])
    b.set_xticklabels([str(p) for p in q.index[::2]], fontsize=8)
    _style(a)
    _style(b)
    fig.tight_layout()
    fig.savefig(folder / "lantern.png")
    plt.close(fig)
```

## calico\_curves/calico\_curves/hazards.py

[Open the file](output/calico_curves/calico_curves/hazards.py) · Python code, 4 KB

```
"""Discrete-time hazard regressions and the roll-rate counts.

Each monthly hazard is a complementary log-log regression, the discrete-month form of a
proportional-hazards model: ``P(event in month) = 1 - exp(-exp(x'b))``. exp(b) is a
multiplier on the monthly rate. Fitted by Fisher scoring in numpy so that a 400,000-row
note-month table fits in laptop memory; tests check it against statsmodels.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

KNOTS = (1, 6, 12, 24, 48, 96)      # months on book; flat after the last knot


def spline_basis(mob, knots=KNOTS) -> np.ndarray:
    """Natural cubic spline in MOB (years), held flat beyond the last knot."""
    k = np.asarray(knots, float) / 12
    x = np.minimum(np.asarray(mob, float) / 12, k[-1])
    def d(j):
        return (np.clip(x - k[j], 0, None) ** 3 - np.clip(x - k[-1], 0, None) ** 3) / (k[-1] - k[j])
    last = d(len(k) - 2)
    return np.column_stack([x] + [d(j) - last for j in range(len(k) - 2)])


def cloglog(eta):
    """Monthly probability from a linear predictor."""
    return -np.expm1(-np.exp(np.minimum(eta, 3.0)))


@dataclass
class Hazard:
    """One fitted monthly hazard with obligor-clustered covariance."""
    name: str
    names: list
    coef: np.ndarray
    cov: np.ndarray
    events: int
    exposure: int
    loglik: float
    term_events: dict = field(default_factory=dict)

    @property
    def se(self):
        return np.sqrt(np.diag(self.cov))


def fit_cloglog(X: np.ndarray, y: np.ndarray, cluster=None, max_iter=50, tol=1e-9):
    """Maximum-likelihood cloglog regression.

    Returns coefficients, covariance (cluster-robust if ``cluster`` integer codes are
    given, because one household can hold several notes and each note contributes many
    months) and the log-likelihood.
    """
    y = np.asarray(y, float)
    if y.sum() == 0:
        raise ValueError("no events to fit")
    b = np.zeros(X.shape[1])
    b[0] = np.log(-np.log1p(-y.mean()))
    for _ in range(max_iter):
        m = np.exp(np.clip(X @ b, -30, 3))
        mu = np.clip(-np.expm1(-m), 1e-13, 1 - 1e-13)
        dmu = m * np.exp(-m)
        w = dmu / (mu * (1 - mu))
        H = (X * (w * dmu)[:, None]).T @ X
        score = X.T @ (w * (y - mu))
        step = np.linalg.solve(H, score)
        b = b + step
        if score @ step < tol:                 # twice the likelihood still to gain
            break
    else:
        raise RuntimeError("hazard regression did not converge")
    m = np.exp(np.clip(X @ b, -30, 3))
    mu = np.clip(-np.expm1(-m), 1e-13, 1 - 1e-13)
    dmu = m * np.exp(-m)
    w = dmu / (mu * (1 - mu))
    Hinv = np.linalg.inv((X * (w * dmu)[:, None]).T @ X)
    ll = float((y * np.log(mu) + (1 - y) * np.log1p(-mu)).sum())
    if cluster is None:
        return b, Hinv, ll
    resid = w * (y - mu)
    G = cluster.max() + 1
    U = np.column_stack([np.bincount(cluster, resid * X[:, j], minlength=G) for j in range(X.shape[1])])
    return b, Hinv @ (U.T @ U) @ Hinv * G / (G - 1), ll


def scan_statistic(obs, exp):
    """Largest likelihood-ratio statistic for one level change in a monthly count series.

    ``obs`` and ``exp`` are monthly observed and expected counts (last axis = month).
    For each split the Poisson likelihood with separate before/after levels is compared
    with one common level. Returns an array of statistics, one per split point j, where
    the "after" period starts at month j.
    """
    obs, exp = np.asarray(obs, float), np.asarray(exp, float)
    def part(o, e):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(o > 0, o * np.log(o / e), 0.0)
    o0, e0 = np.cumsum(obs, -1), np.cumsum(exp, -1)
    O, E = o0[..., -1:], e0[..., -1:]
    before_o = np.concatenate([np.zeros_like(O), o0[..., :-1]], -1)
    before_e = np.concatenate([np.zeros_like(E), e0[..., :-1]], -1)
    return 2 * (part(before_o, np.maximum(before_e, 1e-12)) + part(O - before_o, E - before_e) - part(O, E))
```

## calico\_curves/calico\_curves/model.py

[Open the file](output/calico_curves/calico_curves/model.py) · Python code, 26 KB

```
"""Estimation (``fit``) and use (``CurveModel.curve``, ``CurveModel.project``)."""
from __future__ import annotations

import warnings
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import tape as tp
from .hazards import KNOTS, Hazard, cloglog, fit_cloglog, scan_statistic, spline_basis

COVARIATES = ["DEV_CD", "FICO_ORIG", "DOWN_PCT", "TERM_MOS"]
MIN_EVENTS = 10          # a developer with fewer events in a hazard is pooled with the base


@dataclass
class Shift:
    """A lasting change in one developer's missed-payment rate from calendar month START."""
    dev: str
    start: int
    statistic: float = np.nan
    critical: float = np.nan

    @property
    def label(self):
        return f"{self.dev} step from {self.start // 12}-{self.start % 12 + 1:02d}"


def _static(df, devs, vintages=(), orig_year=None):
    """Note-level columns: developer, score, no-score flag, down payment, term."""
    fico = df["FICO_ORIG"].to_numpy(float)
    none = fico == 0
    cols = {"Intercept": np.ones(len(df))}
    for d in devs:
        cols[f"Developer {d}"] = (df["DEV_CD"] == d).to_numpy(float)
    cols["Score, per +50 points"] = np.where(none, 0.0, (fico - 700) / 50)
    cols["No US score (vs score 700)"] = none.astype(float)
    cols["Down payment, per +10 points"] = (df["DOWN_PCT"].to_numpy(float) - 10) / 10
    cols["Log term / 120"] = np.log(df["TERM_MOS"].to_numpy(float) / 120)
    for dev, y0, y1 in vintages:
        cols[f"{dev} originated {y0}-{y1}"] = ((df["DEV_CD"] == dev).to_numpy() & (orig_year >= y0)
                                               & (orig_year <= y1)).astype(float)
    return cols


def fit(tape: pd.DataFrame, asof, *, shifts="auto", vintages=(), knots=KNOTS, scan_seed=20260731,
        scan_level=0.01, min_window=3) -> "CurveModel":
    """Estimate default and prepayment behaviour from the tape as known at ``asof``.

    What is estimated
        * the monthly chance that a current note misses a payment (by MOB, score, down
          payment, term and developer), that its obligor pays it off early, and that it is
          paid off through a developer upgrade: three complementary log-log hazards;
        * what late notes do next (stay, fall further behind, cure): constant shares;
        * gross default, reached at the first month-end 120 days past due.

    Assumptions
        * Nothing is known about a note before its purchase month, so it enters the risk
          set the month after purchase (late entry).
        * A developer buy-back of a 90-day-late note is not a payoff. The note is
          censored in the 90-day status, so its default risk is that of other notes in
          that status. The buy-back share is kept separately and is off by default.
        * Refreshed scores are not used: refresh stops when a note leaves, so they are
          not comparable between survivors and removed notes.
        * No general calendar-time trend. A lasting step in one developer's
          missed-payment rate is added when the data require it.

    Parameters
    ----------
    shifts : "auto", None or list of (developer, "YYYY-MM")
        "auto" scans each developer for a lasting step (see ``find_shifts``). A list
        imposes steps; None fits without any.
    vintages : list of (developer, first year, last year)
        Adds a missed-payment adjustment for those origination years. For testing a
        vintage explanation against a step; not used in the base case.
    scan_level : chance of a false step anywhere in the scan when nothing changed.
    min_window : fewest months of data after a step before it can be called.
    """
    known = tp.snapshot(tape, asof).reset_index(drop=True)
    a = tp.asof_month(asof)
    tr = tp.transitions(known)
    out = tp.outcomes(known)
    codes = pd.factorize(known["OBLIGOR_ID"])[0]
    cur = tr[tr["FROM"] == "C"].reset_index(drop=True)
    exposure = cur.merge(known["DEV_CD"].rename("DEV"), left_on="row", right_index=True)["DEV"].value_counts()
    if not len(exposure):
        raise ValueError("no note-months to fit on")
    base = exposure.index[0]
    devs_all = sorted(d for d in exposure.index if d != base)

    frame = known.loc[cur["row"], COVARIATES].reset_index(drop=True)
    cal, mob = cur["CAL"].to_numpy(), cur["MOB"].to_numpy()
    before_term = mob < frame["TERM_MOS"].to_numpy()
    spl = spline_basis(mob, knots)
    oy = known["ORIG_DT"].dt.year.to_numpy()[cur["row"]]
    cluster = codes[cur["row"].to_numpy()]

    def run(name, y, rows, steps):
        ev = frame["DEV_CD"][rows & y].value_counts()
        devs = [d for d in devs_all if ev.get(d, 0) >= MIN_EVENTS]
        cols = _static(frame, devs, vintages if name == "Missed payment" else (), oy)
        for s in steps:
            cols[s.label] = ((frame["DEV_CD"] == s.dev).to_numpy() & (cal >= s.start)).astype(float)
        X = np.column_stack([np.column_stack(list(cols.values())), spl])[rows]
        names = list(cols) + [f"MOB spline {j + 1}" for j in range(spl.shape[1])]
        yy = y[rows].astype(float)
        b, V, ll = fit_cloglog(X, yy, cluster[rows])
        tev = {n: int(yy[X[:, j] != 0].sum()) for j, n in enumerate(names)}
        h = Hazard(name, names, b, V, int(yy.sum()), int(len(yy)), ll, tev)
        return h, X @ b

    everything = np.ones(len(cur), bool)
    miss = (cur["TO"] == "1").to_numpy()
    scan_log = []
    if shifts == "auto":
        steps = []
        while len(steps) < 2 * len(exposure):
            h, eta = run("Missed payment", miss, everything, steps)
            found, log = find_shifts(frame["DEV_CD"].to_numpy(), cal, miss, cloglog(eta), steps,
                                     a, scan_level, min_window, scan_seed)
            scan_log += log
            if found is None:
                break
            steps.append(found)
    else:
        steps = [s if isinstance(s, Shift) else Shift(s[0], _ym(s[1])) for s in (shifts or [])]
        steps = [s for s in steps if s.start <= a]
        h, eta = run("Missed payment", miss, everything, steps)
    everything_p = cloglog(eta)
    hazards, wobble = {"miss": h}, {"miss": _wobble(frame["DEV_CD"], cal, miss, everything_p)}
    for key, name, code in (("prepay", "Obligor payoff", "PRE"), ("upgrade", "Developer upgrade", "UPG")):
        y = (cur["TO"] == code).to_numpy()
        hazards[key], eta = run(name, y, before_term, [])
        wobble[key] = _wobble(frame["DEV_CD"][before_term], cal[before_term], y[before_term], cloglog(eta))

    late = tr[tr["FROM"] != "C"]
    cnt = late.groupby(["FROM", "TO"]).size()
    roll = {
        "1": np.array([cnt.get(("1", k), 0) for k in ("1", "2", "C")], float),
        "2": np.array([cnt.get(("2", k), 0) for k in ("2", "3", "C")], float),
        "3": np.array([cnt.get(("3", k), 0) for k in ("DEF", "C")], float),
    }
    l3 = late[late["FROM"] == "3"]
    dev3 = known["DEV_CD"].to_numpy()[l3["row"]]
    buy = {d: (int(((dev3 == d) & (l3["TO"] == "BUY")).sum()), int((dev3 == d).sum())) for d in exposure.index}
    events = (pd.DataFrame({"DEV_CD": known["DEV_CD"], "OUTCOME": out["OUTCOME"]})
              .groupby(["DEV_CD", "OUTCOME"]).size().unstack(fill_value=0)
              .reindex(columns=tp.OUTCOMES, fill_value=0))
    events["of which bought back 90+"] = out["BUYBACK"].groupby(known["DEV_CD"]).sum()
    return CurveModel(tp.month_end(a), base, sorted(exposure.index), hazards, roll, buy, steps,
                      tuple(knots), events, scan_log, tuple(vintages), wobble,
                      _monthly_fit(frame["DEV_CD"], cal, oy, miss, everything_p))


def _wobble(dev, cal, y, p):
    """Excess year-to-year variation of a rate (standard deviation, as a fraction).

    Method of moments on developer-year cells: squared misses beyond what Poisson
    counting noise explains, divided by squared expected counts. Zero if none.
    """

… (the rest is in the original file)
```

## calico\_curves/calico\_curves/simulate.py

[Open the file](output/calico_curves/calico_curves/simulate.py) · Python code, 6 KB

```
"""Prediction interval for gross defaults on a closed set of notes."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import tape as tp


def simulate(model, loans, asof, horizon=None, *, draws=1000, seed=817, **scenario):
    """Simulate gross default dollars and counts by note outcome.

    Each draw (1) takes new hazard coefficients from their estimated sampling
    distribution and new roll rates from a Dirichlet, (2) gives each developer and year
    a rate shock with the excess year-to-year spread seen in history, and (3) draws each
    note's outcome. Notes of one obligor share the same random number, so they tend to
    default together. The interval is conditional on the scenario: it does not cover a
    Lantern Mesa step ending or a recession worse than 2018-2026.

    Returns a dict: ``dollars`` (draws x months, cumulative), ``counts`` (draws x months,
    cumulative), ``dev_counts`` {developer: draws x months} and ``parameter_only``
    (expected lifetime dollars in each draw before steps 2 and 3).
    """
    rng = np.random.default_rng(seed)
    d = model.prepare(loans, asof)
    left = (d["TERM_MOS"] - d["MOB0"]).to_numpy()
    H = int(horizon if horizon is not None else left.max())
    engine = DefaultEngine(model, d, tp.asof_month(asof), H, scenario)
    b4 = model._paid_balance(d, H)[4]
    roots = {k: np.linalg.cholesky(h.cov + 1e-10 * np.diag(np.diag(h.cov))) for k, h in model.hazards.items()}
    ob = pd.factorize(d["OBLIGOR_ID"] if "OBLIGOR_ID" in d else d["LOAN_ID"])[0]
    dev_code, devs = pd.factorize(d["DEV_CD"])
    year = np.arange(H) // 12
    dollars, counts = np.zeros((draws, H)), np.zeros((draws, H))
    by_dev = {v: np.zeros((draws, H)) for v in devs}
    ponly = np.full(draws, np.nan)
    for i in range(draws):
        coefs = {k: h.coef + roots[k] @ rng.standard_normal(len(h.coef)) for k, h in model.hazards.items()}
        roll = {k: rng.dirichlet(v + 0.5) for k, v in model.roll.items()}
        shock = []
        for k in ("miss", "prepay", "upgrade"):
            s = model.wobble.get(k, 0.0)
            z = rng.standard_normal((len(devs), year[-1] + 1))
            shock.append(np.exp(s * z - s * s / 2).astype(np.float32)[dev_code][:, year])
        if i % 4 == 0:                          # parameter-only spread needs fewer draws
            ponly[i] = (engine(coefs, roll) * b4).sum()
        P = engine(coefs, roll, shock)
        u = rng.random(ob.max() + 1)[ob]
        when = (np.cumsum(P, 1) < u[:, None]).sum(1)
        hit = np.flatnonzero(when < H)
        dollars[i] = np.bincount(when[hit], b4[hit, when[hit]], H)
        counts[i] = np.bincount(when[hit], minlength=H)
        for j, v in enumerate(devs):
            w = hit[dev_code[hit] == j]
            by_dev[v][i] = np.bincount(when[w], minlength=H)
    return {"dollars": dollars.cumsum(1), "counts": counts.cumsum(1),
            "dev_counts": {k: v.cumsum(1) for k, v in by_dev.items()}, "parameter_only": ponly[~np.isnan(ponly)]}


class DefaultEngine:
    """Default probabilities only, for many coefficient draws on one set of notes.

    Same recursion as ``CurveModel._forward`` (a test holds the two together), without
    the dollar bookkeeping, in single precision and skipping notes past maturity.
    """

    def __init__(self, model, d, cal0, H, scenario):
        self.m, self.H, self.N = model, H, len(d)
        sc = dict(buyback=False, shift_path=None, miss_mult=1.0, prepay_mult=1.0)
        sc.update(scenario)
        self.sc, self.parts = sc, model._design(d, d["MOB0"].to_numpy(), cal0, H, sc["shift_path"])
        self.buy = model._buy_rate(d, sc["buyback"]).astype(np.float32)
        self.term, self.status = d["TERM_MOS"].to_numpy(), d["STATUS"].to_numpy()
        left = self.term - d["MOB0"].to_numpy()
        self.order = np.argsort(-left, kind="stable")
        # months after scheduled maturity that a late note can still take to default
        self.active = np.array([(left + 12 >= j).sum() for j in range(1, H + 1)])

    def _rate(self, key, coef, mult, shock):
        h, (cols, steps, grid, at) = self.m.hazards[key], self.parts
        c = dict(zip(h.names, coef))
        eta = sum(c[n] * v for n, v in cols.items() if n in c)
        g = np.exp(grid @ np.array([c[n] for n in h.names if n.startswith("MOB")])).astype(np.float32)
        lam = np.exp(eta).astype(np.float32)[:, None] * g[at]
        for lab, on, w in steps:
            if lab in c:
                use = on > 0
                lam[use] *= np.exp(c[lab] * w).astype(np.float32)[None, :]
        r = -np.expm1(-lam) * np.float32(mult)
        return np.minimum(r if shock is None else r * shock, np.float32(0.9))

    def __call__(self, coefs, roll, shock=None):
        o, at = self.order, self.parts[3][self.order]
        s = shock or (None, None, None)
        mult = (self.sc["miss_mult"], self.sc["prepay_mult"], self.sc["prepay_mult"])
        a1, ap, au = (self._rate(k, coefs[k], mu, x)[o] for k, mu, x in zip(("miss", "prepay", "upgrade"), mult, s))
        term, st, buy = self.term[o], self.status[o], self.buy[o]
        out_rate = a1 + (ap + au) * (at < term[:, None])
        r1, r2, r3 = (np.asarray(roll[k], float) / np.sum(roll[k]) for k in "123")
        S = [(st == k).astype(float) for k in range(4)]
        P = np.zeros((self.N, self.H))
        for j, n in enumerate(self.active):
            c, s1, s2, s3 = (x[:n] for x in S)
            m, tm = at[:n, j], term[:n]
            keep3 = s3 * (1 - buy[:n])
            P[:n, j] = keep3 * r3[0]
            new = [c * np.clip(1 - out_rate[:n, j], 0, 1) + s1 * r1[2] + s2 * r2[2] + keep3 * r3[1],
                   c * a1[:n, j] + s1 * r1[0], s1 * r1[1] + s2 * r2[0], s2 * r2[1]]
            S = [x * ((m - k) < tm) for k, x in enumerate(new)]
        res = np.empty_like(P)
        res[o] = P
        return res


def interval(x, level=0.90):
    """Central ``level`` range down the draws."""
    a = (1 - level) / 2
    return np.quantile(x, [a, 1 - a], axis=0)
```

## calico\_curves/calico\_curves/tape.py

[Open the file](output/calico_curves/calico_curves/tape.py) · Python code, 12 KB

```
"""Reading, checking and rolling back the servicer loan tape.

Conventions (QL-07 section 3): month on book (MOB) is the number of calendar
months from the month of ORIG_DT; calendar months are held internally as the
integer ``12 * year + month - 1``.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd

REQUIRED = {
    "LOAN_ID": "int", "OBLIGOR_ID": "str", "DEV_CD": "str", "RESORT_CD": "str",
    "PURCH_POOL": "str", "ORIG_DT": "date", "PURCH_DT": "date", "ORIG_BAL": "num",
    "NOTE_RATE": "num", "TERM_MOS": "int", "DOWN_PCT": "num", "FICO_ORIG": "int",
    "RES_CTRY": "str", "CUR_BAL": "num", "LIQ_CD": "str", "LIQ_DT": "date",
    "LIQ_BAL": "num", "PAY_HIST": "str",
}
OPTIONAL = {"FICO_RFSH": "num", "RFSH_DT": "date"}
MAY_BE_BLANK = {"LIQ_CD", "LIQ_DT", "LIQ_BAL", "FICO_RFSH", "RFSH_DT"}
LIQ_CODES = {"PIFO", "PIFD", "CO"}
FICO_MIN, FICO_MAX = 300, 900


class TapeError(ValueError):
    """The tape (or set of notes) cannot be used; the message lists every problem found."""


def month_number(dates) -> np.ndarray:
    """Integer calendar month ``12 * year + month - 1`` (NaN where the date is blank)."""
    d = pd.to_datetime(pd.Series(dates))
    return (d.dt.year * 12 + d.dt.month - 1).to_numpy(dtype=float)


def month_end(n: int) -> pd.Timestamp:
    """Month-end date for an integer calendar month."""
    return pd.Timestamp(int(n) // 12, int(n) % 12 + 1, 1) + pd.offsets.MonthEnd(0)


def asof_month(asof) -> int:
    """Validate that ``asof`` is a month-end and return its integer calendar month."""
    ts = pd.Timestamp(asof)
    if ts.normalize() != ts.normalize() + pd.offsets.MonthEnd(0):
        raise ValueError(f"asof must be a month-end, got {ts.date()}")
    return ts.year * 12 + ts.month - 1


def scheduled_balance(orig_bal, rate_pct, term, payments):
    """Level-pay balance after ``payments`` monthly payments (clipped to 0..term)."""
    i = np.asarray(rate_pct, float) / 1200.0
    n = np.asarray(term, float)
    k = np.clip(np.asarray(payments, float), 0, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        grown = (1 + i) ** n
        bal = np.where(i == 0, 1 - k / n, (grown - (1 + i) ** k) / (grown - 1))
    return np.asarray(orig_bal, float) * bal


def load_tape(path) -> pd.DataFrame:
    """Read a servicer loan tape: one row per note, checked and typed.

    The tape's own as-of month is not given in the file name or a header, so it is
    inferred from the payment strings of the notes still on the book (purchase month
    plus string length) and stored in ``df.attrs["asof"]``.

    Raises
    ------
    TapeError
        If a column is missing, a value cannot be typed, loan numbers repeat, a code is
        not in the dictionary, or dates, codes and payment strings contradict each other.
        All problems are listed in one message. Small departures of CUR_BAL from the
        level-pay schedule only raise a warning.
    """
    raw = pd.read_csv(path, dtype=str, keep_default_na=False, na_values=[""])
    raw.columns = [c.strip() for c in raw.columns]
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        raise TapeError(f"missing column(s): {', '.join(missing)}")
    if raw.empty:
        raise TapeError("tape has no rows")

    out, problems = {}, []
    for col, kind in {**REQUIRED, **OPTIONAL}.items():
        if col not in raw.columns:
            continue
        s = raw[col].str.strip()
        blank = s.isna()
        if blank.any() and col not in MAY_BE_BLANK:
            problems.append(f"{col}: {int(blank.sum())} blank value(s)")
        if kind == "date":
            v = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
        elif kind in ("num", "int"):
            v = pd.to_numeric(s, errors="coerce").astype(float)
        else:
            v = s
        bad = v.isna() & ~blank
        if bad.any():
            problems.append(f"{col}: {int(bad.sum())} value(s) not a valid {kind}, e.g. {s[bad].iloc[0]!r}")
        if kind == "int" and not v.isna().any():
            if (v % 1 != 0).any():
                problems.append(f"{col}: non-integer values")
            else:
                v = v.astype("int64")
        out[col] = v
    t = pd.DataFrame(out)
    if problems:
        raise TapeError("; ".join(problems))
    _check(t)
    t.attrs["asof"] = month_end(tape_month(t))
    return t


def tape_month(tape: pd.DataFrame) -> int:
    """As-of month of a tape, from the notes still on the book (latest removal if none)."""
    end = month_number(tape["PURCH_DT"]) + tape["PAY_HIST"].str.len().to_numpy() - 1
    open_ = tape["LIQ_CD"].isna().to_numpy()
    return int(end[open_].max() if open_.any() else end.max())


def _check(t: pd.DataFrame) -> None:
    p = []

    def need(ok, msg):
        bad = ~np.asarray(ok, bool)
        if bad.any():
            p.append(f"{msg}: {int(bad.sum())} note(s), e.g. LOAN_ID {t['LOAN_ID'].to_numpy()[bad][0]}")

    need(~t["LOAN_ID"].duplicated(keep=False), "duplicate LOAN_ID")
    need(t["PAY_HIST"].str.fullmatch(r"[C1-5]*[C1-5PX]"), "PAY_HIST has an unknown code or a removal code before the end")
    need(t["LIQ_CD"].isna() | t["LIQ_CD"].isin(LIQ_CODES), "unknown LIQ_CD")
    need(t["LIQ_CD"].isna() == t["LIQ_DT"].isna(), "LIQ_CD and LIQ_DT not both present or both blank")
    need(t["LIQ_CD"].isna() | t["LIQ_BAL"].notna(), "removed note without LIQ_BAL")
    need(t["ORIG_DT"] <= t["PURCH_DT"], "PURCH_DT before ORIG_DT")
    need(t["LIQ_DT"].isna() | (t["LIQ_DT"] >= t["PURCH_DT"]), "LIQ_DT before PURCH_DT")
    need((t["ORIG_BAL"] > 0) & (t["TERM_MOS"] > 0) & t["NOTE_RATE"].between(0, 40), "ORIG_BAL, TERM_MOS or NOTE_RATE out of range")
    need(t["DOWN_PCT"].between(0, 100), "DOWN_PCT outside 0-100")
    need((t["FICO_ORIG"] == 0) | t["FICO_ORIG"].between(FICO_MIN, FICO_MAX), "FICO_ORIG neither 0 nor 300-900")
    last = t["PAY_HIST"].str[-1]
    expect = t["LIQ_CD"].map({"PIFO": "P", "PIFD": "P", "CO": "X"})
    need(np.where(t["LIQ_CD"].isna(), ~last.isin(["P", "X"]), last == expect), "last PAY_HIST character contradicts LIQ_CD")
    if not p:
        end = month_number(t["PURCH_DT"]) + t["PAY_HIST"].str.len().to_numpy() - 1
        removed = t["LIQ_CD"].notna().to_numpy()
        need(np.where(removed, end == np.nan_to_num(month_number(t["LIQ_DT"])), end == tape_month(t)),
             "PAY_HIST length does not run from the purchase month to the tape date or removal")
        need(np.where(removed, t["CUR_BAL"] == 0, t["CUR_BAL"] > 0), "CUR_BAL contradicts LIQ_CD")
    if p:
        raise TapeError("; ".join(p))
    open_ = t["LIQ_CD"].isna()
    o = t[open_]
    if len(o):
        missed = o["PAY_HIST"].str[-1].replace("C", "0").astype(int).to_numpy()
        mob = tape_month(t) - month_number(o["ORIG_DT"])
        sched = scheduled_balance(o["ORIG_BAL"], o["NOTE_RATE"], o["TERM_MOS"], mob - missed)
        off = np.abs(o["CUR_BAL"].to_numpy() - sched) > np.maximum(1.0, 0.01 * sched)
        if off.any():
            warnings.warn(f"{int(off.sum())} open note(s) have CUR_BAL more than 1% off the level-pay schedule")


def snapshot(tape: pd.DataFrame, asof) -> pd.DataFrame:
    """The tape as it would have read at month-end ``asof``; nothing later is kept.

    Notes bought later are dropped, payment strings are cut at ``asof``, removals after
    ``asof`` are undone, refreshed scores dated after ``asof`` are blanked and CUR_BAL is
    rebuilt from the level-pay schedule. Adds nothing that was not known at ``asof``.
    """
    a = asof_month(asof)
    have = tape_month(tape)
    if a > have:
        raise ValueError(f"asof {month_end(a).date()} is after the tape date {month_end(have).date()}")
    pm = month_number(tape["PURCH_DT"])
    t = tape.loc[pm <= a].copy()
    if a < have:
        keep = (a - month_number(t["PURCH_DT"]) + 1).astype(int)
        t["PAY_HIST"] = [h[:k] for h, k in zip(t["PAY_HIST"], keep)]

… (the rest is in the original file)
```

## calico\_curves/calico\_curves/workbook.py

[Open the file](output/calico_curves/calico_curves/workbook.py) · Python code, 26 KB

```
"""Builds the results workbook (sheets T1 to T6) from the files named in a run config."""
from __future__ import annotations

import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.styles import Font as _Font
from openpyxl.utils import get_column_letter

from . import __version__, bridge, evidence
from . import tape as tp
from .backtest import backtest
from .model import fit
from .simulate import interval, simulate

PCT, USD, INT, NUM = "0.00%", "#,##0", "#,##0", "0.00"


def Font(**k):
    """Calibri at 10 points unless told otherwise."""
    return _Font(**{"name": "Calibri", "size": 10, **k})


HEAD = PatternFill("solid", fgColor="1F3A4D")
TOTAL = Border(top=Side(style="thin", color="1F3A4D"))


class Sheet:
    """Small writer: titled tables stacked down one sheet."""

    def __init__(self, wb, title, heading, widths):
        self.ws = wb.create_sheet(title)
        self.ws.sheet_view.showGridLines = False
        self.row = 1
        self.width = len(widths)
        for i, w in enumerate(widths):
            self.ws.column_dimensions[get_column_letter(i + 1)].width = w
        self.text(heading, Font(bold=True, size=14, color="1F3A4D"))
        self.ws.page_setup.orientation = "landscape"
        self.ws.page_setup.fitToWidth, self.ws.page_setup.fitToHeight = 1, 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def text(self, s, font=None):
        c = self.ws.cell(self.row, 1, s)
        c.font = font or Font(size=10, color="444444")
        c.alignment = Alignment(wrap_text=True, vertical="top")
        self.ws.merge_cells(start_row=self.row, start_column=1, end_row=self.row, end_column=self.width)
        chars = sum(self.ws.column_dimensions[get_column_letter(i + 1)].width for i in range(self.width))
        big = 20 if font is not None and font.size and font.size > 12 else 14
        self.ws.row_dimensions[self.row].height = big * (1 + int(len(str(s)) / (chars * 1.02)))
        self.row += 1

    def table(self, df, formats=None, title=None, total=False, gap=1):
        """Write a DataFrame; returns (first data row, last data row)."""
        formats = formats or {}
        self.row += gap
        if title:
            self.text(title, Font(bold=True, size=11, color="1F3A4D"))
        lines = 1
        words = [df.iloc[:, j].map(lambda v: isinstance(v, str)).any() for j in range(len(df.columns))]
        for j, name in enumerate(df.columns, 1):
            c = self.ws.cell(self.row, j, str(name))
            c.font, c.fill = Font(bold=True, color="FFFFFF"), HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 1 or words[j - 1] else "right", indent=int(j > 1 and words[j - 1]))
            lines = max(lines, 1 + int(len(str(name)) / (self.ws.column_dimensions[get_column_letter(j)].width * 0.95)))
        self.ws.row_dimensions[self.row].height = 15 * lines
        self.row += 1
        first = self.row
        for rec in df.itertuples(index=False):
            high = 1
            for j, (name, v) in enumerate(zip(df.columns, rec), 1):
                if v is None or (isinstance(v, (float, np.floating)) and np.isnan(v)):
                    v = None
                elif isinstance(v, np.generic):
                    v = v.item()
                elif isinstance(v, pd.Timestamp):
                    v = v.to_pydatetime()
                c = self.ws.cell(self.row, j, v)
                c.font = Font()
                f = formats.get(name)
                if isinstance(v, str):
                    c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left", indent=int(j > 1))
                    high = max(high, 1 + int(len(v) / (self.ws.column_dimensions[get_column_letter(j)].width * 1.0)))
                else:
                    c.alignment = Alignment(vertical="top", horizontal="left" if j == 1 else None)
                    if f:
                        c.number_format = f
            if high > 1:
                self.ws.row_dimensions[self.row].height = 14.5 * high
            self.row += 1
        if total:
            for j in range(1, len(df.columns) + 1):
                c = self.ws.cell(self.row - 1, j)
                c.font, c.border = Font(bold=True), TOTAL
        return first, self.row - 1


def load_config(path):
    """Read a run config (JSON)."""
    return json.loads(Path(path).read_text())


def read_inputs(cfg, folder):
    """Tape, pool rows (tape fields for the notes in the pool file) and the pool file itself.

    Stops if a pool note is missing from the tape or differs from it in balance, rate or
    developer, or breaks the term summary's eligibility tests that the tape can check.
    """
    folder = Path(folder)
    tape = tp.load_tape(folder / cfg["tape"])
    pool = pd.read_csv(folder / cfg["pool"])
    j = pool.merge(tape, on="LOAN_ID", how="left", suffixes=("_POOL", ""))
    bad = (j["DEV_CD"].isna() | ((j["CUTOFF_BAL"] - j["CUR_BAL"]).abs() > 0.005) | (j["DEV_CD_POOL"] != j["DEV_CD"])
           | ((j["NOTE_RATE_POOL"] - j["NOTE_RATE"]).abs() > 1e-9))
    if bad.any() or pool["LOAN_ID"].duplicated().any():
        raise tp.TapeError(f"pool file and tape disagree on {int(bad.sum())} note(s)")
    if j["PAY_HIST"].str[-1].ne("C").any() or j["PAY_HIST"].str.contains("[45]").any():
        raise tp.TapeError("pool holds a note that is late or has already defaulted")
    return tape, tape[tape["LOAN_ID"].isin(pool["LOAN_ID"])], pool


def build(cfg, folder, out, log=print):
    """Run everything and write the workbook. Returns the pieces for charts and checks."""
    folder = Path(folder)
    asof = cfg["asof"]
    tape, notes, _ = read_inputs(cfg, folder)
    log("fitting")
    model = fit(tape, asof)
    base = model.project(notes, asof)
    bal = base.total.attrs["opening_balance"]
    wb = Workbook()
    wb.remove(wb.active)
    r = {"model": model, "base": base, "balance": bal, "cfg": cfg}

    _t1(wb, tape, cfg)
    _t2(wb, model, cfg)
    log("simulating the pool")
    sim = simulate(model, notes, asof, draws=cfg["draws"], seed=cfg["seed"])
    r["sim"] = sim
    log("scenarios")
    _t3(wb, r, tape, notes, cfg)
    log("backtest")
    _t4(wb, r, tape, cfg)
    _t5(wb, r, tape, notes, cfg, folder)
    letters = pd.read_excel(folder / cfg["letters"])
    _t6(wb, r, tape, cfg, letters)
    wb.save(out)
    log(f"wrote {out}")
    return r


# ---------------------------------------------------------------------------------- T1
def _t1(wb, tape, cfg):
    o = tp.outcomes(tape)
    t = pd.crosstab(tape["DEV_CD"], o["OUTCOME"]).reindex(columns=tp.OUTCOMES, fill_value=0)
    t["All notes"] = t.sum(1)
    t["Open: on the book"] = (o["OUTCOME"].eq("Open") & ~o["BUYBACK"]).groupby(tape["DEV_CD"]).sum()
    t["Open: bought back at 90+ days"] = o["BUYBACK"].groupby(tape["DEV_CD"]).sum()
    t.loc["Total"] = t.sum()
    s = Sheet(wb, "T1 Events", f"T1. Notes by developer and outcome, tape of {cfg['asof']}", [26, 15, 15, 15, 15, 15, 17, 19])
    s.text("One outcome per note, the first to happen. Gross default is the first month-end at 120 days past due, or charge-off if earlier; later cures and payoffs do not undo it.")
    s.table(t.reset_index(names="Developer"), {c: INT for c in t}, total=True)
    code = tape["LIQ_CD"].fillna("On the book")
    x = pd.crosstab(code, o["OUTCOME"]).reindex(columns=tp.OUTCOMES, fill_value=0)
    x = x.rename(index={"CO": "CO  charged off", "PIFD": "PIFD  paid by developer", "PIFO": "PIFO  paid by obligor"})
    x["All notes"] = x.sum(1)
    x.loc["Total"] = x.sum()
    s.table(x.reset_index(names="Tape removal code"), {c: INT for c in x}, "How the tape's removal codes map to outcomes", total=True)
    s.row += 1

… (the rest is in the original file)
```

## calico\_curves/config/run\_2026Q3.json

[Open the file](output/calico_curves/config/run_2026Q3.json) · JSON data, 3 KB

```
{
  "asof": "2026-07-31",
  "tape": "loan_tape_20260731.csv",
  "pool": "pool_2026B_cutoff.csv",
  "pool_name": "2026-B",
  "tool_results": "curves_current_tool.xlsx",
  "letters": "exit_letter_log.xlsx",
  "curve_mobs": [12, 24, 36, 60, 84, 120],
  "pool_months": [12, 24, 36, 60],
  "reference_notes": [
    {"Ref": "R1", "DEV_CD": "MCV", "FICO_ORIG": 725, "DOWN_PCT": 10, "TERM_MOS": 120},
    {"Ref": "R2", "DEV_CD": "MCV", "FICO_ORIG": 640, "DOWN_PCT": 10, "TERM_MOS": 120},
    {"Ref": "R3", "DEV_CD": "SPR", "FICO_ORIG": 700, "DOWN_PCT": 15, "TERM_MOS": 120},
    {"Ref": "R4", "DEV_CD": "LMV", "FICO_ORIG": 690, "DOWN_PCT": 10, "TERM_MOS": 120},
    {"Ref": "R5", "DEV_CD": "MCV", "FICO_ORIG": 0, "DOWN_PCT": 20, "TERM_MOS": 84}
  ],
  "triggers": {"12": 0.075, "24": 0.13, "36": 0.16, "60": 0.195},
  "trigger_after": 0.22,
  "backtest": {"asof": "2024-07-31", "months": 24},
  "draws": 1000,
  "seed": 817,
  "interval": 0.90,
  "step_test": {
    "dev": "LMV", "vintage": [2021, 2023], "first_month_after": "2026-05-01",
    "sender": "Red Butte Exit Advocates LLC"
  },
  "scenarios": [
    {"name": "Lantern Mesa step ends at cut-off", "note": "The view that the settlement finished it.",
     "project": {"shift_path": {"LMV": ["end", 0]}}},
    {"name": "Lantern Mesa step fades to zero over 24 months", "note": "Owners return to paying gradually.",
     "project": {"shift_path": {"LMV": ["fade", 24]}}},
    {"name": "Lantern Mesa 2021-2023 vintage adjustment, no step", "note": "The vintage view. Fits no better than no adjustment (T6).",
     "fit": {"shifts": null, "vintages": [["LMV", 2021, 2023]]}},
    {"name": "Further Lantern Mesa rise since Sep 2025 also carried forward", "note": "Second step, LR 11.9, below the 14.2 needed to enter the base case.",
     "fit": {"shifts": [["LMV", "2024-01"], ["LMV", "2025-09"]]}},
    {"name": "Sierra Palms at its level since Dec 2022", "note": "Best-fitting Sierra Palms step, not significant. The backtest ran low there.",
     "fit": {"shifts": [["LMV", "2024-01"], ["SPR", "2022-12"]]}},
    {"name": "Missed payments 25% higher, all developers", "note": "Stress. 2020, the worst year on the tape, ran 13% above the model.",
     "project": {"miss_mult": 1.25}},
    {"name": "Voluntary prepayment 25% slower", "note": "More balance stays exposed to default.",
     "project": {"prepay_mult": 0.75}},
    {"name": "Developers keep buying back 90-day notes at the historical share", "note": "Not in the base case: an option under MLPSA 5.04, not a guaranty.",
     "project": {"buyback": true}}
  ]
}
```

## calico\_curves/pyproject.toml

[Open the file](output/calico_curves/pyproject.toml) · TOML file, 1 KB

```
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "calico-curves"
version = "1.0.0"
description = "Credit curve library for timeshare notes (QL-07)"
requires-python = ">=3.11"
dependencies = ["numpy", "pandas", "scipy", "statsmodels", "openpyxl", "matplotlib", "pytest"]

[tool.setuptools]
packages = ["calico_curves"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

## calico\_curves/README.md

[Open the file](output/calico_curves/README.md) · text, 3 KB

# calico_curves

Default and prepayment curves for timeshare notes, estimated from our own tape (QL-07).
Python 3.11 or later with numpy, pandas, scipy, statsmodels, openpyxl, matplotlib and pytest.

## Build the results workbook

From this folder:

    python -m calico_curves --inputs <folder with the July files> --config config/run_2026Q3.json --out curves_2026Q3.xlsx

About 90 seconds on one core, no network. Add `--figures <folder>` for the two charts in the model note.
Dates, file names, reference notes, trigger levels, scenarios and the simulation seed are in the config file.
For another pool or quarter, copy the config and change them.

## Run the tests

    python -m pytest                                  # 27 tests on simulated tapes with known answers
    CALICO_INPUTS=<folder> python -m pytest           # adds 6 checks on the July 2026 files

The simulated tapes have late purchase, buy-backs, the old 180-day charge-off policy and a step at one developer.
The tests check that the fit recovers the rates used to make them, and that projections match hand arithmetic and a
brute-force walk of 60,000 notes.

## The four calls

```python
import pandas as pd
import calico_curves as cc

tape  = cc.load_tape("loan_tape_20260731.csv")      # raises cc.TapeError, listing every problem
model = cc.fit(tape, "2026-07-31")                  # model.params, model.events, model.shifts

# Pricing: a new note, cumulative probability by month on book
model.curve(pd.DataFrame([dict(DEV_CD="MCV", FICO_ORIG=725, DOWN_PCT=10, TERM_MOS=120)]), horizon=120)

# Capital Markets: a closed pool. Pass tape rows, so that payment status is known
pool = pd.read_csv("pool_2026B_cutoff.csv")
p = model.project(tape[tape.LOAN_ID.isin(pool.LOAN_ID)], "2026-07-31")      # horizon defaults to last maturity
p.total          # one row per month
p.by_note        # one row per note and month
p.lifetime("DEV_CD")

# Finance: everything on the book
b = model.project(tape, "2026-07-31")
b.total.attrs["already_defaulted_balance"]   # notes past 120 days earlier and still on the book
```

Things to know before using the numbers:

* `project` gives no credit for developer buy-backs. `buyback=True` applies each developer's historical share.
* A note that defaulted before `asof` and is still on the book has no further gross default. Its balance is reported
  separately in `total.attrs`. A reserve has to add it.
* `fit` looks for a lasting step in each developer's missed-payment rate. Read `model.shifts` and `model.scan_log`
  after every quarterly fit. `shifts=None` turns it off, `shifts=[("LMV", "2024-01")]` fixes it.
* Other scenario options: `shift_path={"LMV": ("end", 0)}` or `("fade", 24)`, `miss_mult=1.25`, `prepay_mult=0.75`.
* An unknown developer code raises an error. To price a new developer, choose a fitted one as the stand-in.
* `fit(tape, asof)` with an earlier `asof` rolls the tape back first. Nothing later is used.

## Layout

| File | Content |
|---|---|
| `tape.py` | load and check, roll back to a date, one outcome per note, monthly status moves |
| `hazards.py` | monthly hazard regression, age spline, step statistic |
| `model.py` | `fit`, `CurveModel.curve`, `CurveModel.project` |
| `simulate.py` | prediction interval |
| `bridge.py` | the current tool reproduced, and the bridge from it |
| `backtest.py`, `evidence.py` | out-of-time test, step-or-vintage tests, buy-back use |
| `workbook.py`, `figures.py`, `__main__.py` | workbook, charts, command line |

## calico\_curves/tests/conftest.py

[Open the file](output/calico_curves/tests/conftest.py) · Python code, 6 KB

```
"""A tape simulator with known answers, and optional access to the real files.

The simulator does not use the library: it walks each note month by month with rates
written down here, applies the purchase rules, and writes the result as a servicer tape.
"""
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

ASOF = 2026 * 12 + 2          # March 2026, so nothing depends on the July tape's date
TRUTH = {"base": -4.1, "AAA": 0.0, "BBB": 0.25, "score50": -0.30, "noscore": 0.35, "step": 0.60,
         "prepay": -4.4, "upgrade": -5.9, "roll1": (0.12, 0.50, 0.38), "roll2": (0.05, 0.80, 0.15),
         "cure3": 0.06, "buyback": {"BBB": 0.45}}


def cll(x):
    return 1 - np.exp(-np.exp(x))


def ymd(n, day):
    return f"{n // 12}-{n % 12 + 1:02d}-{day:02d}"


def last_day(n):
    return (pd.Timestamp(n // 12, n % 12 + 1, 1) + pd.offsets.MonthEnd(0)).strftime("%Y-%m-%d")


def balance(p, r, n, k):
    i = r / 1200
    return p * ((1 + i) ** n - (1 + i) ** min(max(k, 0), n)) / ((1 + i) ** n - 1)


def rate(dev, fico, cal, step_from):
    x = TRUTH["base"] + TRUTH[dev] + (TRUTH["noscore"] if fico == 0 else TRUTH["score50"] * (fico - 700) / 50)
    return cll(x + (TRUTH["step"] if step_from and dev == "BBB" and cal >= step_from else 0))


def simulate_note(rng, dev, fico, term, orig, buy_at, old_policy_until, step_from, end=ASOF):
    """Status string from purchase, removal code and month; None if it could not be bought."""
    st, hist, cal = 0, "", orig
    hit120 = False
    while cal < end:
        cal += 1
        mob = cal - orig
        code = None
        if st == 0:
            u, a = rng.random(), rate(dev, fico, cal, step_from)
            live = mob < term
            if u < a:
                st = 1
            elif not live:
                code = "PIFO"
            elif u < a + cll(TRUTH["prepay"]):
                code = "PIFO"
            elif u < a + cll(TRUTH["prepay"]) + cll(TRUTH["upgrade"]):
                code = "PIFD"
        elif st in (1, 2):
            stay, worse, _ = TRUTH[f"roll{st}"]
            u = rng.random()
            st = st if u < stay else (st + 1 if u < stay + worse else 0)
        else:
            if st == 3 and rng.random() < TRUTH["buyback"].get(dev, 0):
                code = "PIFD"
            elif rng.random() < TRUTH["cure3"]:
                st = 0
            elif cal > old_policy_until or st == 5:
                code = "CO"
            else:
                st += 1
        if cal < buy_at:
            if code:
                return None
            continue
        if cal == buy_at and (st or code):
            return None                              # only current notes are bought
        hist += ("X" if code == "CO" else "P" if code else "C12345"[st])
        if code:
            return hist, code, cal, st
    return (hist, None, None, st) if hist else None


def make_tape(n=6000, seed=1, step_from=None, bulk_dev="BBB", end=ASOF):
    rng = np.random.default_rng(seed)
    rows = []
    while len(rows) < n:
        dev = "AAA" if rng.random() < .5 else "BBB"
        fico = 0 if rng.random() < .08 else int(np.clip(rng.normal(700, 50), 575, 850))
        term = int(rng.choice([84, 120, 180]))
        orig = int(rng.integers(2018 * 12, end - 2))
        lag = int(rng.integers(7, 50)) if dev == bulk_dev and rng.random() < .6 else int(rng.integers(1, 4))
        if orig + lag > end:
            continue
        amt, note = int(rng.integers(8000, 40000)), float(rng.choice([14.99, 15.49, 16.24]))
        s = simulate_note(rng, dev, fico, term, orig, orig + lag, 2023 * 12, step_from, end)
        if s is None:
            continue
        hist, code, when, st = s
        mob = (when or end) - orig
        paid = mob - 1 - "C12345".index(hist[-2]) if code else mob - st      # payments made so far
        bal = round(balance(amt, note, term, paid), 2)
        rows.append([100000 + len(rows), f"OB{rng.integers(1, 10 * n)}", dev, "R1", f"{dev}-F{orig}", ymd(orig, 10), ymd(orig + lag, 20),
                     amt, note, term, 10.0 + 5 * int(rng.integers(0, 4)), fico, "", "", "US" if fico else "CA",
                     0.0 if code else bal, code or "", (last_day(when) if code == "CO" else ymd(when, 5)) if code else "", bal if code else "", hist])
    cols = ["LOAN_ID", "OBLIGOR_ID", "DEV_CD", "RESORT_CD", "PURCH_POOL", "ORIG_DT", "PURCH_DT", "ORIG_BAL", "NOTE_RATE", "TERM_MOS",
            "DOWN_PCT", "FICO_ORIG", "FICO_RFSH", "RFSH_DT", "RES_CTRY", "CUR_BAL", "LIQ_CD", "LIQ_DT", "LIQ_BAL", "PAY_HIST"]
    return pd.DataFrame(rows, columns=cols)


@pytest.fixture(scope="session")
def sim_path(tmp_path_factory):
    p = tmp_path_factory.mktemp("tape") / "sim.csv"
    make_tape(step_from=2024 * 12 + 6).to_csv(p, index=False)
    return p


@pytest.fixture(scope="session")
def sim(sim_path):
    import calico_curves as cc
    return cc.load_tape(sim_path)


@pytest.fixture(scope="session")
def sim_model(sim):
    import calico_curves as cc
    return cc.fit(sim, "2026-03-31")


@pytest.fixture(scope="session")
def real():
    """The July 2026 files, if CALICO_INPUTS points at them."""
    folder = os.environ.get("CALICO_INPUTS")
    if not folder:
        pytest.skip("set CALICO_INPUTS to the folder with the July 2026 files to run this test")
    from calico_curves.workbook import load_config, read_inputs
    cfg = load_config(Path(__file__).resolve().parents[1] / "config" / "run_2026Q3.json")
    tape, notes, pool = read_inputs(cfg, folder)
    return {"cfg": cfg, "tape": tape, "notes": notes, "pool": pool, "folder": Path(folder)}
```

## calico\_curves/tests/test\_july\_2026.py

[Open the file](output/calico_curves/tests/test_july_2026.py) · Python code, 3 KB

```
"""Checks on the July 2026 files. Skipped unless CALICO_INPUTS is set."""
import numpy as np
import pandas as pd
import pytest

import calico_curves as cc
from calico_curves import bridge
from calico_curves.backtest import backtest


@pytest.fixture(scope="module")
def fitted(real):
    m = cc.fit(real["tape"], real["cfg"]["asof"])
    return m, m.project(real["notes"], real["cfg"]["asof"])


def test_every_note_has_one_outcome(real):
    o = cc.outcomes(real["tape"])
    n = o["OUTCOME"].value_counts()
    assert n.sum() == 14960
    t = real["tape"]
    ever = t["PAY_HIST"].str.contains("[45X]")                     # independent count from the strings
    assert n["Gross default"] == ever.sum() == 1616
    assert n["Open"] == 8775 and n["Scheduled maturity"] == 380 and n["Voluntary prepayment"] == 4189


def test_pool_ties_to_the_term_summary(real):
    p, n = real["pool"], real["notes"]
    assert len(n) == 3052 and p["CUTOFF_BAL"].sum() == pytest.approx(56819312.08, abs=.005)
    s = n.groupby("DEV_CD")["CUR_BAL"].sum()
    assert s["LMV"] == pytest.approx(19988233.24, abs=.005) and s["SPR"] == pytest.approx(21625739.28, abs=.005)


def test_current_tool_is_reproduced(real):
    path = dict(bridge.tool_paths(real["tape"], real["notes"], real["cfg"]["asof"]))["tool"]
    assert path.sum() == pytest.approx(11451275.643769, abs=1)
    filed = pd.read_excel(real["folder"] / real["cfg"]["tool_results"], sheet_name="Pool 2026-B").set_index("DEV_CD").iloc[:, 1]
    got = pd.Series(path.sum(1)).groupby(real["notes"]["DEV_CD"].to_numpy()).sum()
    np.testing.assert_allclose(got, filed[got.index].astype(float), atol=1)


def test_pool_projection_basics(fitted):
    m, p = fitted
    assert (p.total["gross_default"][:3] == 0).all() and p.total["gross_default"][3] > 0
    assert [s.label for s in m.shifts] == ["LMV step from 2024-01"]
    assert p.total["gross_default"].sum() / p.total.attrs["opening_balance"] == pytest.approx(0.1780, abs=5e-4)


def test_backtest_total_is_inside_its_interval(real):
    t, _, d = backtest(real["tape"], "2024-07-31", 24, draws=200)
    r = t.set_index("Developer").loc["Total"]
    assert r["90% low"] <= r["Actual defaults"] <= r["90% high"]
    assert [s.dev for s in d["model"].shifts] == ["LMV"]


def test_whole_book_projects(real, fitted):
    T = fitted[0].project(real["tape"], real["cfg"]["asof"]).total
    book = real["tape"].loc[real["tape"]["LIQ_CD"].isna(), "CUR_BAL"].sum()
    assert T.attrs["opening_balance"] + T.attrs["already_defaulted_balance"] == pytest.approx(book)
    assert T.attrs["already_defaulted"] == 65
```

## calico\_curves/tests/test\_model.py

[Open the file](output/calico_curves/tests/test_model.py) · Python code, 10 KB

```
"""Estimates recover known values; projections match hand arithmetic and brute force."""
import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm

import calico_curves as cc
from calico_curves import tape as tp
from calico_curves.hazards import fit_cloglog
from calico_curves.simulate import DefaultEngine, simulate
from conftest import ASOF, TRUTH, cll, make_tape, rate


def test_cloglog_matches_statsmodels():
    rng = np.random.default_rng(3)
    X = np.column_stack([np.ones(5000), rng.normal(size=5000), rng.integers(0, 2, 5000)])
    y = (rng.random(5000) < cll(X @ [-2.5, .4, -.3])).astype(float)
    g = rng.integers(0, 900, 5000)
    fam = sm.families.Binomial(sm.families.links.CLogLog())
    a = sm.GLM(y, X, family=fam).fit(tol=1e-12)
    b, V, ll = fit_cloglog(X, y)
    np.testing.assert_allclose(b, a.params, atol=1e-6)
    assert ll == pytest.approx(a.llf, abs=1e-6)
    np.testing.assert_allclose(np.sqrt(np.diag(V)), a.bse, rtol=1e-4)
    Vc = fit_cloglog(X, y, g)[1]
    c = sm.GLM(y, X, family=fam).fit(cov_type="cluster", cov_kwds={"groups": g})
    np.testing.assert_allclose(np.sqrt(np.diag(Vc)), c.bse, rtol=0.02)


def test_recovers_the_rates_the_tape_was_made_with(sim_model):
    h = sim_model.hazards["miss"]
    est, se = dict(zip(h.names, h.coef)), dict(zip(h.names, h.se))
    sign = 1 if sim_model.base_dev == "AAA" else -1
    dev = next(n for n in h.names if n.startswith("Developer"))
    for name, true in ((dev, sign * TRUTH["BBB"]), ("Score, per +50 points", TRUTH["score50"]), ("No US score (vs score 700)", TRUTH["noscore"]),
                       ("Down payment, per +10 points", 0), ("Log term / 120", 0), ("BBB step from 2024-07", TRUTH["step"])):
        assert abs(est[name] - true) < 3 * se[name], name
    for k, t in (("1", TRUTH["roll1"]), ("2", TRUTH["roll2"]), ("3", (1 - TRUTH["cure3"], TRUTH["cure3"]))):
        v = sim_model.roll[k]
        np.testing.assert_allclose(v / v.sum(), t, atol=3.5 * np.sqrt(.25 / v.sum()))
    x, n = sim_model.buybacks["BBB"]
    assert x / n == pytest.approx(TRUTH["buyback"]["BBB"], abs=3 * np.sqrt(.25 / n)) and sim_model.buybacks["AAA"][0] == 0


def test_step_is_found_when_present_and_not_when_absent(sim_model, tmp_path):
    assert [s.dev for s in sim_model.shifts] == ["BBB"]
    assert abs(sim_model.shifts[0].start - (2024 * 12 + 6)) <= 3
    p = tmp_path / "flat.csv"
    make_tape(n=3000, seed=5).to_csv(p, index=False)
    assert cc.fit(cc.load_tape(p), "2026-03-31").shifts == []


def set_flat(model, miss, prepay=0.0, upgrade=0.0):
    """Copy of a model with constant monthly rates, for hand arithmetic."""
    import copy
    m = copy.deepcopy(model)
    m.shifts = []
    for k, p in (("miss", miss), ("prepay", prepay), ("upgrade", upgrade)):
        h = m.hazards[k]
        h.coef = np.zeros_like(h.coef)
        h.coef[0] = np.log(-np.log1p(-p)) if p else -40
    m.roll = {"1": np.array([0., 1, 0]), "2": np.array([0., 1, 0]), "3": np.array([1., 0])}
    return m


def one_note(status="C", mob=10, **k):
    end = pd.Timestamp("2026-03-31")
    orig = (end - pd.DateOffset(months=mob)).replace(day=10)
    st = "C12345".index(status[-1])
    bal = float(tp.scheduled_balance(20000, 14.99, 120, mob - st))
    d = dict(LOAN_ID=1, OBLIGOR_ID="A", DEV_CD="AAA", ORIG_DT=orig, PURCH_DT=end - pd.offsets.MonthEnd(len(status) - 1), ORIG_BAL=20000,
             NOTE_RATE=14.99, TERM_MOS=120, DOWN_PCT=10.0, FICO_ORIG=700, CUR_BAL=bal, LIQ_CD=None, LIQ_DT=pd.NaT, LIQ_BAL=np.nan, PAY_HIST=status)
    d.update(k)
    return pd.DataFrame([d])


def test_default_timing_and_dollars_by_hand(sim_model):
    """2% miss, all roll to default: month 4 is 2%, month 5 is 2% x 98%, at the last paid balance."""
    T = set_flat(sim_model, .02).project(one_note(mob=10), "2026-03-31", 12).total
    np.testing.assert_allclose(T["default_count"][:6], [0, 0, 0, .02, .02 * .98, .02 * .98 ** 2], atol=1e-12)
    b = lambda k: float(tp.scheduled_balance(20000, 14.99, 120, k))
    assert T["gross_default"][3] == pytest.approx(.02 * b(10))         # missed months 11-14, last paid 10
    assert T["gross_default"][4] == pytest.approx(.02 * .98 * b(11))


def test_prepayment_dollars_by_hand(sim_model):
    T = set_flat(sim_model, 0, prepay=.01, upgrade=.005).project(one_note(mob=10), "2026-03-31", 2).total
    b = lambda k: float(tp.scheduled_balance(20000, 14.99, 120, k))
    np.testing.assert_allclose(T["voluntary_prepayment"], [.015 * b(10), .985 * .015 * b(11)])
    assert T["scheduled_principal"][0] == pytest.approx(.985 * (b(10) - b(11)))


def test_starting_status_matters(sim_model):
    m = set_flat(sim_model, .02)
    for s, month in (("CC1", 3), ("C12", 2), ("123", 1)):
        c = m.project(one_note("C" + s), "2026-03-31", 6).total["default_count"].to_numpy()
        assert np.flatnonzero(c)[0] + 1 == month and c[month - 1] == pytest.approx(1)
    done = m.project(one_note("C1234C"), "2026-03-31", 6).total
    assert done["default_count"].sum() == 0 and done.attrs["already_defaulted"] == 1 and done.attrs["already_defaulted_balance"] > 0


def test_all_money_is_accounted_for(sim, sim_model):
    for k in ({}, {"buyback": True}, {"shift_path": {"BBB": ("fade", 12)}}):
        p = sim_model.project(sim, "2026-03-31", **k)
        T = p.total
        out = T[["gross_default", "voluntary_prepayment", "scheduled_principal", "developer_buyback"]].sum(axis=1).cumsum()
        np.testing.assert_allclose(T.attrs["opening_balance"] - out, T["ending_balance"], atol=0.01)
    n = p.by_note.groupby("month")["gross_default"].sum().to_numpy()
    np.testing.assert_allclose(n, T["gross_default"], rtol=1e-9)


def test_recursion_matches_brute_force(sim_model):
    """Walk 60,000 copies of one note through the fitted rates and compare shares."""
    d = one_note(mob=100)
    prep = sim_model.prepare(d, "2026-03-31")
    parts = sim_model._design(prep, prep["MOB0"].to_numpy(), ASOF, 24, None)
    r = [sim_model._rates(h, h.coef, parts)[0] for h in (sim_model.hazards[k] for k in ("miss", "prepay", "upgrade"))]
    rng = np.random.default_rng(9)
    n = 60000
    st, res = np.zeros(n, int), np.zeros((3, 24))
    for j in range(24):
        mob, u, new = 101 + j, rng.random(n), st.copy()
        c = st == 0
        live = mob < 120
        new[c & (u < r[0][j])] = 1
        hi = r[0][j] + (r[1][j] + r[2][j]) * live
        gone = c & (u >= r[0][j]) & (u < hi)
        mat = c & (u >= hi) & (not live)
        new[gone], new[mat] = -2, -3
        for s in (1, 2):
            q = np.cumsum(sim_model.roll[str(s)] / sim_model.roll[str(s)].sum())
            x = st == s
            new[x & (u >= q[0]) & (u < q[1])] = s + 1
            new[x & (u >= q[1])] = 0
        q = sim_model.roll["3"][0] / sim_model.roll["3"].sum()
        new[(st == 3) & (u < q)] = -1
        new[(st == 3) & (u >= q)] = 0
        for s in (0, 1, 2, 3):
            new[(new == s) & (mob - s >= 120)] = -3
        st = new
        res[:, j] = [(st == -1).mean(), (st == -2).mean(), (st == -3).mean()]
    p = sim_model.project(d, "2026-03-31", 24)
    P = sim_model._probabilities(prep, prep["MOB0"].to_numpy(), ASOF, np.zeros(1, int), 24, {})[0]
    se = 4 * np.sqrt(.25 / n)
    assert abs(p.total["default_count"].sum() - res[0, -1]) < se
    assert abs((P["pre"] + P["upg"]).sum() - res[1, -1]) < se
    assert abs(P["mat"].sum() - res[2, -1]) < se


def true_default_share(dev, fico, term, horizon, n, rng):
    """Default share of new notes walked with the simulator's own rates."""
    st = np.zeros(n, int)
    miss, pre = rate(dev, fico, ASOF + 1, 2024 * 12 + 6), cll(TRUTH["prepay"]) + cll(TRUTH["upgrade"])
    for mob in range(1, horizon + 1):
        u, new = rng.random(n), st.copy()
        new[(st == 0) & (u < miss)] = 1
        if mob < term:
            new[(st == 0) & (u >= miss) & (u < miss + pre)] = -2
        else:
            new[(st == 0) & (u >= miss)] = -2
        for s in (1, 2):
            a, b, _ = TRUTH[f"roll{s}"]

… (the rest is in the original file)
```

## calico\_curves/tests/test\_tape.py

[Open the file](output/calico_curves/tests/test_tape.py) · Python code, 6 KB

```
"""Outcome rules checked on notes worked out by hand, and tapes that must be refused."""
import numpy as np
import pandas as pd
import pytest

import calico_curves as cc
from calico_curves import tape as tp

COLS = ["LOAN_ID", "OBLIGOR_ID", "DEV_CD", "RESORT_CD", "PURCH_POOL", "ORIG_DT", "PURCH_DT", "ORIG_BAL", "NOTE_RATE", "TERM_MOS", "DOWN_PCT",
        "FICO_ORIG", "FICO_RFSH", "RFSH_DT", "RES_CTRY", "CUR_BAL", "LIQ_CD", "LIQ_DT", "LIQ_BAL", "PAY_HIST"]


def note(i, orig, buy, hist, code="", when="", bal=0.0, cur=0.0, term=120):
    return [i, f"OB{i}", "SPR", "R", "SPR-B2401", orig, buy, 20000, 14.99, term, 15.0, 700, "", "", "US", cur, code, when, bal, hist]


def sched(k, term=120):
    i = .1499 / 12
    return round(20000 * ((1 + i) ** term - (1 + i) ** k) / ((1 + i) ** term - 1), 2)


@pytest.fixture()
def hand(tmp_path):
    rows = [
        note(1, "2025-01-10", "2025-03-20", "CC1234CC", cur=sched(9)),                                        # default Aug 25 (MOB 7), then cured
        note(2, "2025-01-10", "2025-03-20", "CC123X", "CO", "2025-08-31", sched(3)),                         # charge-off at 120 days
        note(3, "2025-01-10", "2025-03-20", "CC123P", "PIFD", "2025-08-04", sched(3)),                       # developer buy-back at 90+
        note(4, "2025-01-10", "2025-03-20", "CCCP", "PIFD", "2025-06-04", sched(4)),                         # upgrade
        note(5, "2025-01-10", "2025-03-20", "CC1CP", "PIFO", "2025-07-04", sched(5)),                        # obligor prepayment
        note(6, "2015-07-10", "2025-03-20", "CCCCP", "PIFO", "2025-07-04", sched(119)),                      # final payment, MOB 120
        note(7, "2015-07-10", "2025-03-20", "CCCP", "PIFO", "2025-06-04", sched(118)),                       # one month early, MOB 119
        note(8, "2025-01-10", "2025-03-20", "CC12345P", "PIFO", "2025-10-04", sched(3)),                     # paid off after default
        note(9, "2025-01-10", "2025-03-20", "CCCCCC1C", cur=sched(9)),                                        # open
    ]
    d = pd.DataFrame(rows, columns=COLS)
    d.loc[[0, 8], "PAY_HIST"] = ["CC1234C", "CCCCC1C"]                  # both open at Sep 2025
    d.loc[[0, 8], "CUR_BAL"] = sched(8)
    d.loc[7, ["PAY_HIST", "LIQ_DT"]] = ["CC1234P", "2025-09-04"]
    p = tmp_path / "t.csv"
    d.to_csv(p, index=False)
    return p


def test_outcome_of_each_hand_note(hand):
    t = cc.load_tape(hand)
    assert t.attrs["asof"] == pd.Timestamp("2025-09-30")
    o = cc.outcomes(t)
    D, V, M, O = tp.OUTCOMES
    assert o["OUTCOME"].tolist() == [D, D, O, V, V, M, V, D, O]
    assert o["BUYBACK"].tolist() == [False, False, True] + [False] * 6
    assert o["OUT_MOB"].iloc[:2].tolist() == [7, 7]                     # Aug 2025 is seven months after Jan 2025
    # Gross Default Amount: four payments missed (May-Aug), last payment was the third
    np.testing.assert_allclose(o["OUT_BAL"].iloc[:2], sched(3), atol=0.01)


def test_risk_set_starts_after_purchase_and_stops_at_default(hand):
    t = cc.load_tape(hand)
    x = tp.transitions(t)
    assert x[x["row"] == 0][["MOB", "FROM", "TO"]].values.tolist() == [[3, "C", "C"], [4, "C", "1"], [5, "1", "2"], [6, "2", "3"], [7, "3", "DEF"]]
    assert x[x["row"] == 2]["TO"].iloc[-1] == "BUY"
    assert x[x["row"] == 5]["TO"].iloc[-1] == "MAT"
    assert x[x["row"] == 7]["TO"].tolist().count("DEF") == 1 and "PRE" not in set(x[x["row"] == 7]["TO"])


def test_level_pay_balance():
    assert tp.scheduled_balance(20000, 14.99, 120, 0) == pytest.approx(20000)
    assert tp.scheduled_balance(20000, 14.99, 120, 120) == pytest.approx(0, abs=1e-6)
    i = .1499 / 12
    pay = 20000 * i / (1 - (1 + i) ** -120)
    assert tp.scheduled_balance(20000, 14.99, 120, 1) == pytest.approx(20000 * (1 + i) - pay)


@pytest.mark.parametrize("change, message", [
    (lambda d: d.drop(columns="PAY_HIST"), "missing column"),
    (lambda d: pd.concat([d, d.iloc[:1]]), "duplicate LOAN_ID"),
    (lambda d: d.assign(PAY_HIST=d["PAY_HIST"].str.replace("1", "Z")), "PAY_HIST"),
    (lambda d: d.assign(PAY_HIST=d["PAY_HIST"].str[1:]), "PAY_HIST length"),
    (lambda d: d.assign(LIQ_CD=d["LIQ_CD"].replace("CO", "ZZ")), "unknown LIQ_CD"),
    (lambda d: d.assign(LIQ_CD=d["LIQ_CD"].replace("CO", "PIFO")), "contradicts LIQ_CD"),
    (lambda d: d.assign(FICO_ORIG=45), "FICO_ORIG"),
    (lambda d: d.assign(ORIG_DT="07/31/2026"), "not a valid date"),
    (lambda d: d.iloc[:0], "no rows"),
])
def test_unusable_tapes_are_refused(hand, tmp_path, change, message):
    p = tmp_path / "bad.csv"
    change(pd.read_csv(hand, keep_default_na=False)).to_csv(p, index=False)
    with pytest.raises(cc.TapeError, match=message):
        cc.load_tape(p)


def test_snapshot_and_fit_see_nothing_later(sim):
    """Scrambling everything after the as-of date must not change the fit."""
    asof, a = "2024-09-30", 2024 * 12 + 8
    t = sim.copy()
    rng = np.random.default_rng(0)
    for i in t.index[(tp.month_number(t["PURCH_DT"]) <= a)]:
        k = int(a - tp.month_number([t.at[i, "PURCH_DT"]])[0]) + 1
        if len(t.at[i, "PAY_HIST"]) > k and pd.isna(t.at[i, "LIQ_CD"]):
            t.at[i, "PAY_HIST"] = t.at[i, "PAY_HIST"][:k] + "".join(rng.choice(list("C123"), len(t.at[i, "PAY_HIST"]) - k))
    m1, m2 = cc.fit(sim, asof), cc.fit(t, asof)
    pd.testing.assert_frame_equal(m1.params, m2.params)
    s = cc.snapshot(sim, asof)
    assert (s["LIQ_DT"].dropna() <= pd.Timestamp(asof)).all() and (s["PURCH_DT"] <= pd.Timestamp(asof)).all()
    tp._check(s)


def test_asof_must_be_month_end_and_on_the_tape(sim):
    with pytest.raises(ValueError, match="month-end"):
        cc.fit(sim, "2026-03-15")
    with pytest.raises(ValueError, match="after the tape date"):
        cc.fit(sim, "2027-03-31")
```

## curves\_2026Q3.xlsx

[Open the file](output/curves_2026Q3.xlsx) · Excel workbook, 50 KB

**Sheet: T1 Events**

| T1. Notes by developer and outcome, tape of 2026-07-31 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One outcome per note, the first to happen. Gross default is the first month-end at 120 days past due, or charge-off if earlier; later cures and payoffs do not undo it. |   |   |   |   |   |   |   |
| Developer | Gross default | Voluntary prepayment | Scheduled maturity | Open | All notes | Open: on the book | Open: bought back at 90+ days |
| CCR | 140 | 320 | 0 | 734 | 1194 | 734 | 0 |
| LMV | 471 | 1307 | 42 | 2921 | 4741 | 2483 | 438 |
| MCV | 745 | 1502 | 169 | 1872 | 4288 | 1872 | 0 |
| SPR | 260 | 1060 | 169 | 3248 | 4737 | 3024 | 224 |
| Total | 1616 | 4189 | 380 | 8775 | 14960 | 8113 | 662 |
| How the tape's removal codes map to outcomes |   |   |   |   |   |   |   |
| Tape removal code | Gross default | Voluntary prepayment | Scheduled maturity | Open | All notes |   |   |
| CO  charged off | 1416 | 0 | 0 | 0 | 1416 |   |   |
| On the book | 65 | 0 | 0 | 8113 | 8178 |   |   |
| PIFD  paid by developer | 73 | 945 | 1 | 662 | 1681 |   |   |
| PIFO  paid by obligor | 62 | 3244 | 379 | 0 | 3685 |   |   |
| Total | 1616 | 4189 | 380 | 8775 | 14960 |   |   |
| Bought back at 90+ days: the developer used its option under MLPSA 5.04 on a note 90-119 days past due. The note had not defaulted, prepaid by the obligor's choice or matured, so under QL-07 section 3 it is Open. The model treats it as censored at removal, not as a payoff. |   |   |   |   |   |   |   |
| A developer payoff of a current note is an upgrade (MLPSA 5.02) and counts as voluntary prepayment. |   |   |   |   |   |   |   |
| One Lantern Mesa note (205174) was bought back 90 days late in the month after its final scheduled month. Under the QL-07 convention a payoff at or after that month is scheduled maturity. |   |   |   |   |   |   |   |

**Sheet: T2 Reference notes**

| T2. Reference notes originated 2026-07-31: cumulative probability by note count |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Gross default |   |   |   |   |   |   |   |   |   |   |
| Ref | DEV\_CD | FICO\_ORIG | DOWN\_PCT | TERM\_MOS | MOB 12 | MOB 24 | MOB 36 | MOB 60 | MOB 84 | MOB 120 |
| R1 | MCV | 725 | 10 | 120 | 0.0542 | 0.1149 | 0.1473 | 0.1792 | 0.1974 | 0.2167 |
| R2 | MCV | 640 | 10 | 120 | 0.0914 | 0.1918 | 0.2446 | 0.2964 | 0.3263 | 0.3584 |
| R3 | SPR | 700 | 15 | 120 | 0.0699 | 0.1465 | 0.1865 | 0.2249 | 0.2466 | 0.2694 |
| R4 | LMV | 690 | 10 | 120 | 0.1262 | 0.2544 | 0.3168 | 0.3735 | 0.4037 | 0.4335 |
| R5 | MCV | 0 | 20 | 84 | 0.0685 | 0.145 | 0.1856 | 0.2256 | 0.2487 | 0.2511 |
| Voluntary prepayment (obligor payoffs and developer upgrades) |   |   |   |   |   |   |   |   |   |   |
| Ref | DEV\_CD | FICO\_ORIG | DOWN\_PCT | TERM\_MOS | MOB 12 | MOB 24 | MOB 36 | MOB 60 | MOB 84 | MOB 120 |
| R1 | MCV | 725 | 10 | 120 | 0.1711 | 0.2678 | 0.3438 | 0.4416 | 0.5107 | 0.5878 |
| R2 | MCV | 640 | 10 | 120 | 0.1322 | 0.2069 | 0.265 | 0.3376 | 0.3886 | 0.4468 |
| R3 | SPR | 700 | 15 | 120 | 0.1667 | 0.263 | 0.3373 | 0.426 | 0.4863 | 0.5538 |
| R4 | LMV | 690 | 10 | 120 | 0.1542 | 0.2359 | 0.2953 | 0.3617 | 0.404 | 0.4487 |
| R5 | MCV | 0 | 20 | 84 | 0.152 | 0.2399 | 0.309 | 0.3951 | 0.4532 | 0.4532 |
| Gross default if the developer step ended at origination (not the base case) |   |   |   |   |   |   |   |   |   |   |
| Ref | DEV\_CD | FICO\_ORIG | DOWN\_PCT | TERM\_MOS | MOB 12 | MOB 24 | MOB 36 | MOB 60 | MOB 84 | MOB 120 |
| R4 | LMV | 690 | 10 | 120 | 0.0752 | 0.1574 | 0.2002 | 0.2412 | 0.2646 | 0.2891 |
| Conditional on nothing but the characteristics shown. Default and prepayment compete: a note that prepays cannot default later. No credit for developer buy-backs. |   |   |   |   |   |   |   |   |   |   |
| R3: Sierra Palms has only sold us seasoned portfolios (7 months old or more), so its first months rest on the age pattern of the flow developers. |   |   |   |   |   |   |   |   |   |   |
| R5 is priced as an unscored note. Country of residence adds nothing once the no-score flag is in (tested). At 84 months the note matures, so MOB 120 equals MOB 84 plus a few late defaults. |   |   |   |   |   |   |   |   |   |   |

**Sheet: T3 Pool 2026-B**

| T3. Pool 2026-B: monthly projection from cut-off 2026-07-31 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 3,052 notes, \$56,819,312.08. Month 1 is August 2026. Base case: Lantern Mesa step carried forward, no credit for developer buy-backs, no credit for recoveries. |   |   |   |   |   |   |   |   |   |
| Base case |   |   |   |   |   |   |   |   |   |
| % of cut-off balance | Month 12 | Month 24 | Month 36 | Month 60 | Lifetime |   |   |   |   |
| Cumulative gross default | 0.0562 | 0.1018 | 0.1288 | 0.1585 | 0.178 |   |   |   |   |
| 90% interval, low | 0.0482 | 0.0913 | 0.1163 | 0.1451 | 0.1644 |   |   |   |   |
| 90% interval, high | 0.0651 | 0.1138 | 0.1419 | 0.1723 | 0.192 |   |   |   |   |
| Cumulative voluntary prepayment | 0.1163 | 0.1934 | 0.2462 | 0.31 | 0.3519 |   |   |   |   |
| Cumulative scheduled principal | 0.069 | 0.1361 | 0.2018 | 0.324 | 0.4701 |   |   |   |   |
| Interval: 1,000 simulations (seed 817) covering estimation error, year-to-year variation seen since 2018 and chance across notes. It is conditional on the base case and does not cover the Lantern Mesa step ending, a deeper recession or buy-back behaviour. |   |   |   |   |   |   |   |   |   |
| Against the term summary triggers |   |   |   |   |   |   |   |   |   |
| Trigger date | Trigger level | Base case | Headroom | Interval high | Simulated chance above | Defaults could rise by | Above this level before the next date? |   |   |
| July 2027 (month 12) | 0.075 | 0.0562 | 0.0188 | 0.0651 | 0 | 0.3334 | Dec 2027 |   |   |
| July 2028 (month 24) | 0.13 | 0.1018 | 0.0282 | 0.1138 | 0 | 0.2766 | No |   |   |
| July 2029 (month 36) | 0.16 | 0.1288 | 0.0312 | 0.1419 | 0 | 0.2419 | No |   |   |
| July 2031 (month 60) | 0.195 | 0.1585 | 0.0365 | 0.1723 | 0 | 0.2306 | No |   |   |
| Thereafter, tested at maturity | 0.22 | 0.178 | 0.042 | 0.192 | 0 | 0.2359 | No |   |   |
| Tested on the dates listed. The draft does not say what level applies between dates. The last column shows the month the base case would pass each level if that level held until the next date. |   |   |   |   |   |   |   |   |   |
| Lifetime by developer, base case |   |   |   |   |   |   |   |   |   |
| Developer | Notes | Cut-off balance | Gross default \$ | Gross default % | Voluntary prepayment % | Share of pool defaults |   |   |   |
| CCR | 439 | 8,549,564.66 | 1,214,540.16 | 0.1421 | 0.3834 | 0.1201 |   |   |   |
| LMV | 1073 | 19,988,233.24 | 4,858,331.84 | 0.2431 | 0.3331 | 0.4803 |   |   |   |
| MCV | 353 | 6,655,774.90 | 968525 | 0.1455 | 0.3625 | 0.0958 |   |   |   |
| SPR | 1187 | 21,625,739.28 | 3,072,961.59 | 0.1421 | 0.3534 | 0.3038 |   |   |   |
| Total | 3052 | 56,819,312.08 | 10,114,358.99 | 0.178 | 0.3519 | 1 |   |   |   |
| Alternative scenarios |   |   |   |   |   |   |   |   |   |
| Cumulative gross default, % of cut-off balance | Month 12 | Month 24 | Month 36 | Month 60 | Lifetime | Lifetime prepay | Inside all triggers |   |   |
| Base case | 0.0562 | 0.1018 | 0.1288 | 0.1585 | 0.178 | 0.3519 | Yes |   |   |
| Lantern Mesa step ends at cut-off | 0.0447 | 0.0817 | 0.1042 | 0.1293 | 0.1466 | 0.363 | Yes |   |   |
| Lantern Mesa step fades to zero over 24 months | 0.0536 | 0.0932 | 0.1153 | 0.14 | 0.157 | 0.3586 | Yes |   |   |
| Lantern Mesa 2021-2023 vintage adjustment, no step | 0.0506 | 0.0925 | 0.1177 | 0.146 | 0.1653 | 0.3567 | Yes |   |   |
| Further Lantern Mesa rise since Sep 2025 also carried forward | 0.059 | 0.1064 | 0.1344 | 0.165 | 0.1849 | 0.3494 | Yes |   |   |
| Sierra Palms at its level since Dec 2022 | 0.057 | 0.1033 | 0.1309 | 0.1611 | 0.1808 | 0.351 | Yes |   |   |
| Missed payments 25% higher, all developers | 0.0694 | 0.1245 | 0.1567 | 0.1913 | 0.2132 | 0.3395 | Yes |   |   |
| Voluntary prepayment 25% slower | 0.0568 | 0.1042 | 0.133 | 0.1658 | 0.189 | 0.284 | Yes |   |   |
| Developers keep buying back 90-day notes at the historical share | 0.036 | 0.0651 | 0.0823 | 0.1012 | 0.1137 | 0.3509 | Yes |   |   |
| Lantern Mesa step ends at cut-off: The view that the settlement finished it. |   |   |   |   |   |   |   |   |   |
| Lantern Mesa step fades to zero over 24 months: Owners return to paying gradually. |   |   |   |   |   |   |   |   |   |
| Lantern Mesa 2021-2023 vintage adjustment, no step: The vintage view. Fits no better than no adjustment (T6). |   |   |   |   |   |   |   |   |   |
| Further Lantern Mesa rise since Sep 2025 also carried forward: Second step, LR 11.9, below the 14.2 needed to enter the base case. |   |   |   |   |   |   |   |   |   |
| Sierra Palms at its level since Dec 2022: Best-fitting Sierra Palms step, not significant. The backtest ran low there. |   |   |   |   |   |   |   |   |   |
| Missed payments 25% higher, all developers: Stress. 2020, the worst year on the tape, ran 13% above the model. |   |   |   |   |   |   |   |   |   |
| Voluntary prepayment 25% slower: More balance stays exposed to default. |   |   |   |   |   |   |   |   |   |
| Developers keep buying back 90-day notes at the historical share: Not in the base case: an option under MLPSA 5.04, not a guaranty. |   |   |   |   |   |   |   |   |   |
| Monthly projection, dollars |   |   |   |   |   |   |   |   |   |
| Month end | Month | Gross default | Voluntary prepayment | Scheduled principal | Ending balance | Cum. default % | Interval low | Interval high | Trigger |
| 2026-08-31 | 1 | 0 | 680789 | 331438 | 55,807,085.62 | 0 | 0 | 0 |   |
| 2026-09-30 | 2 | 0 | 647427 | 331450 | 54,828,208.48 | 0 | 0 | 0 |   |
| 2026-10-31 | 3 | 0 | 620636 | 330819 | 53,876,753.37 | 0 | 0 | 0 |   |
| 2026-11-30 | 4 | 370999 | 596721 | 329800 | 52,579,232.81 | 0.0065 | 0.0041 | 0.0093 |   |
| 2026-12-31 | 5 | 411514 | 574472 | 328437 | 51,264,810.19 | 0.0138 | 0.0102 | 0.0179 |   |
| 2027-01-31 | 6 | 398577 | 553407 | 327109 | 49,985,717.74 | 0.0208 | 0.0162 | 0.0259 |   |
| 2027-02-28 | 7 | 379953 | 533440 | 325871 | 48,746,454.24 | 0.0275 | 0.0222 | 0.033 |   |
| 2027-03-31 | 8 | 361424 | 514529 | 324726 | 47,545,774.97 | 0.0338 | 0.0279 | 0.04 |   |
| 2027-04-30 | 9 | 343484 | 496623 | 323671 | 46,381,998.10 | 0.0399 | 0.0333 | 0.0471 |   |
| 2027-05-31 | 10 | 326233 | 479647 | 322701 | 45,253,417.02 | 0.0456 | 0.0384 | 0.0533 |   |
| 2027-06-30 | 11 | 309748 | 463515 | 321812 | 44,158,341.89 | 0.0511 | 0.0432 | 0.0595 |   |
| 2027-07-31 | 12 | 294078 | 448133 | 321001 | 43,095,129.15 | 0.0562 | 0.0482 | 0.0651 | 0.075 |
| 2027-08-31 | 13 | 279245 | 433426 | 320264 | 42,062,193.79 | 0.0612 | 0.0525 | 0.0704 |   |
| 2027-09-30 | 14 | 265247 | 419332 | 319598 | 41,058,017.92 | 0.0658 | 0.0572 | 0.0755 |   |

… (166 more rows in the original file)

(1 chart on this sheet)

**Sheet: T4 Backtest**

| T4. Backtest: fit as of 2024-07-31, 24 months projected |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every note on the book that day that had not already defaulted, late notes included. The fit sees only what was known then. Number of notes. |   |   |   |   |   |   |   |   |   |   |   |   |
| Developer | Notes on book | Expected defaults (A) | 90% low | 90% high | Actual defaults | Actual / expected (A) | Bought back at 90+ | Expected, no buy-backs (B) | Actual incl. buy-backs x conversion (B) | Actual / expected (B) | Expected (A) without step | Current tool, same date |
| CCR | 521 | 62.018 | 49 | 77 | 66 | 1.0642 | 0 | 62.018 | 66 | 1.0642 | 62.1752 | 32.9556 |
| LMV | 1437 | 139.369 | 118 | 161 | 143 | 1.0261 | 122 | 248.859 | 257.981 | 1.0367 | 106.728 | 76.3778 |
| MCV | 1702 | 163.878 | 144 | 187 | 155 | 0.9458 | 0 | 163.878 | 155 | 0.9458 | 164.337 | 85.1932 |
| SPR | 1221 | 56.4757 | 45 | 69 | 78 | 1.3811 | 52 | 107.433 | 127.008 | 1.1822 | 56.5388 | 50.5373 |
| Total | 4881 | 421.74 | 384 | 462 | 442 | 1.048 | 174 | 582.188 | 605.99 | 1.0409 | 389.779 | 245.064 |
| A is the comparison QL-07 asks for. Developer buy-backs kept some 90-day notes from reaching default, so the expected number also lets developers buy back at the share known on that date. |   |   |   |   |   |   |   |   |   |   |   |   |
| B tests the base-case assumption of no buy-backs: actual defaults plus bought-back notes times 0.942, the share of other 90-day notes that went on to default. |   |   |   |   |   |   |   |   |   |   |   |   |
| Without step: the same fit with no developer step. Current tool: curve\_tool\_v3.py run on the tape as of that date, its 24-month default probability summed over the same notes. |   |   |   |   |   |   |   |   |   |   |   |   |
| Steps found using data to 2024-07-31 only: LMV step from 2024-01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Timing: cumulative gross defaults, all developers (basis A) |   |   |   |   |   |   |   |   |   |   |   |   |
| Months after | Expected defaults (A) | 90% low | 90% high | Actual defaults |   |   |   |   |   |   |   |   |
| 3 | 76.2324 | 67 | 86 | 82 |   |   |   |   |   |   |   |   |
| 6 | 143.828 | 127 | 162 | 157 |   |   |   |   |   |   |   |   |
| 9 | 205.731 | 184 | 230 | 219 |   |   |   |   |   |   |   |   |
| 12 | 260.51 | 235 | 288 | 281 |   |   |   |   |   |   |   |   |
| 18 | 351.014 | 318 | 385 | 372 |   |   |   |   |   |   |   |   |
| 24 | 421.74 | 384 | 462 | 442 |   |   |   |   |   |   |   |   |

**Sheet: T5 Bridge**

| T5. Lifetime gross default on 2026-B: current tool to new figure |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line changes one thing and keeps the changes above it. A different order would give different line sizes but the same total. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause | Lifetime default after this step | Change | Dollars after this step | Why | CCR | LMV | MCV | SPR | Month 12 | Month 24 | Month 36 | Month 60 |
| Current tool | 0.2015 |   | 11,451,275.64 | curve\_tool\_v3.py as run 5 August 2026, reproduced here to check the starting point. | 0.2075 | 0.2075 | 0.2138 | 0.1899 | 0.0337 | 0.061 | 0.083 | 0.1206 |
| Default counted at first 120 days past due | 0.2178 | 0.0162 | 12,373,753.95 | The tool counts charge-off codes only. The term summary counts the first month-end at 120 days, even if the note later cures or pays off. Before Feb 2023 charge-off waited for 180 days. | 0.2252 | 0.2239 | 0.2314 | 0.205 | 0.0381 | 0.0694 | 0.0949 | 0.1385 |
| Notes counted at risk only once we own them | 0.2307 | 0.0129 | 13,107,166.14 | The tool counts a seasoned bulk note as at risk from origination, in months when a default could not have reached our tape. That padding made early default rates too low. | 0.2444 | 0.2379 | 0.249 | 0.2129 | 0.0491 | 0.0838 | 0.1101 | 0.1532 |
| Developer buy-backs of 90-day notes not treated as payoffs | 0.3009 | 0.0702 | 17,095,515.56 | Sierra Palms and Lantern Mesa bought back notes at 90-119 days past due (MLPSA 5.04). The tool treats them as good payoffs. Here they carry the 94% default rate of other 90-day notes. | 0.3212 | 0.3091 | 0.3195 | 0.2795 | 0.0694 | 0.1195 | 0.157 | 0.2153 |
| Notes can prepay before they default | 0.2147 | -0.0862 | 12,199,169.77 | The tool assumes every note stays until maturity. Over a third of the pool balance is expected to pay off early. | 0.2317 | 0.2192 | 0.2232 | 0.2012 | 0.0656 | 0.1075 | 0.1357 | 0.1739 |
| Default dollars at the balance then owed | 0.1714 | -0.0433 | 9,738,819.58 | The tool multiplies by cut-off balance. The term summary uses the balance at the last payment before default. | 0.1888 | 0.1754 | 0.1795 | 0.1584 | 0.0646 | 0.1029 | 0.1261 | 0.1516 |

… (the rest is in the original file)

## model\_note\_QL-07.docx

[Open the file](output/model_note_QL-07.docx) · Word document, 187 KB

**Credit curve library (QL-07) and the 2026-B base case**

Model note. Data as of 31 July 2026. Calico Basin Acceptance Corp. Tables T1 to T6 are in curves_2026Q3.xlsx.

#### 1. Result

We expect **17.80%** of the 2026-B cut-off balance (\$10.1 million of \$56.8 million) to become gross defaults over the life of the pool, with a 90% interval of 16.44% to 19.20%. The base case is inside every trigger in the term summary. The smallest cushion is at month 60 and after: defaults would have to run about 23% above the base case to reach the trigger. Expected voluntary prepayment is 35.19%.

| **Cumulative, % of cut-off balance** | **Month 12** | **Month 24**  | **Month 36**   | **Month 60**   | **Lifetime**   |
|--------------------------------------|--------------|---------------|----------------|----------------|----------------|
| Gross default, base case             | 5.62%        | 10.18%        | 12.88%         | 15.85%         | 17.80%         |
| 90% interval                         | 4.82 to 6.51 | 9.13 to 11.38 | 11.63 to 14.19 | 14.51 to 17.23 | 16.44 to 19.20 |
| Trigger level                        | 7.50%        | 13.00%        | 16.00%         | 19.50%         | 22.00%         |
| Current tool                         | 3.37%        | 6.10%         | 8.30%          | 12.06%         | 20.15%         |
| Voluntary prepayment, base case      | 11.63%       | 19.34%        | 24.62%         | 31.00%         | 35.19%         |

(picture)

There are no defaults before November 2026. Every pool note was current at cut-off, and it takes four missed payments to reach 120 days. Defaults then peak at once, at about \$0.4 million a month over the winter, because the pool is at the age when missed payments are most common.

**One gap in the draft term summary.** The trigger table gives levels on four dates and does not say what applies between them. We tested on those dates. If the 7.50% level held from July 2027 until July 2028, the base case would pass it in December 2027. The wording should be settled before the base case is used to size the subordinate class.

#### 2. Why the lifetime figure moved from 20.15%

The lifetime figure is 2.35 points lower, but the new view is not milder. The current tool had large errors in both directions that mostly cancelled over the full life. They did not cancel early: the tool shows 8.30% by month 36 and we expect 12.88%.

| **Cause**                                                            | **Points** | **After**  | **Reason**                                                                                                                          |
|----------------------------------------------------------------------|------------|------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Current tool                                                         |            | 20.15%     |                                                                                                                                     |
| Default counted at first 120 days past due                           | +1.62      | 21.78%     | The tool counts charge-off codes only. Notes that reached 120 days and later cured or paid off are defaults under the term summary. |
| Notes counted at risk only once we own them                          | +1.29      | 23.07%     | The tool counts bulk notes as at risk from origination, when a default could not have reached our tape.                             |
| Developer buy-backs of 90-day notes not treated as payoffs           | +7.02      | 30.09%     | See section 4.                                                                                                                      |
| Notes can prepay before they default                                 | -8.62      | 21.47%     | The tool assumes every note stays until maturity.                                                                                   |
| Default dollars at the balance then owed                             | -4.33      | 17.14%     | The tool uses the cut-off balance, even for a default in year six.                                                                  |
| Every pool note is current at cut-off                                | -1.52      | 15.62%     | No default is possible in the first three months.                                                                                   |
| Developer, score, down payment and term in place of five score bands | +0.93      | 16.54%     | Also smooths the curves and fills the thin late months.                                                                             |
| Lantern Mesa step from January 2024 carried forward                  | +1.26      | 17.80%     | The line above spreads it over all years. See section 5.                                                                            |
| **New base case**                                                    | **-2.35**  | **17.80%** |                                                                                                                                     |

Each line changes one thing and keeps the changes above it, so line sizes depend on the order. The total does not.

#### 3. Method

The model follows each note month by month through the statuses on the servicer tape: current, 30, 60 and 90 days late, then gross default, payoff or maturity.

- **Current notes** can miss a payment, be paid off by the obligor, or be paid off through a developer upgrade. Each has a monthly rate estimated by regression on months since origination, bureau score, a flag for no US score, down payment, original term and developer. The fit uses 5,356 missed payments, 3,244 obligor payoffs and 945 upgrades in 365,000 note-months.

- **Late notes** move at constant monthly shares. Of notes 30 days late, 50% go to 60 days. Of those, 80% go to 90 days. Of notes at 90 days that are not bought back, 94% default. We found no reliable pattern in these shares by score, age or developer.

- **Dollars** follow each note’s payment schedule. Default dollars are the balance after the last payment received, as the term summary defines it. Recoveries are not credited.

Standard errors allow for households with more than one note. The interval comes from 1,000 simulations (seed 817) that cover estimation error, the year-to-year variation seen since 2018 and chance.

#### 4. Main judgments

**Default is the first 120 days past due.** Charge-off moved from 180 to 120 days in February 2023, so charge-off dates are not comparable across that month. The payment history is. On this basis the tape has 1,616 defaults against 1,416 charge-off codes.

**Developer buy-backs are not payoffs.** Sierra Palms and Lantern Mesa may buy back notes 90 or more days late (purchase agreement, section 5.04). They have taken about 46% of the notes that reached 90 days. The tape codes these as paid in full, the same as upgrades. By the QL-07 rules they are neither defaults nor prepayments, so T1 shows 662 of them as open. The model removes them from the count at 90 days late and assumes they would have defaulted as often as other 90-day notes. The base case gives no credit for future buy-backs, because the agreement calls this an option and not a guaranty. If buy-backs continue at the past share inside 2026-B, lifetime gross default is **11.37%**. If a quarter of the bought-back notes would have cured, rather than 6%, the base case would be about 1.3 points lower. The option is capped at 20% of the balance we bought from each developer. Lantern Mesa has used 9.34% and Sierra Palms 4.74%.

**Nothing is known before purchase.** A note enters the count in the month after we bought it. Notes that failed while a developer held them never reached us, and the estimates describe notes that pass our purchase rules.


… (the rest is in the original file)
