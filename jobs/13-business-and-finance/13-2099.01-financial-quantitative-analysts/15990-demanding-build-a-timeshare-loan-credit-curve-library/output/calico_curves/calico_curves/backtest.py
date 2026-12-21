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
