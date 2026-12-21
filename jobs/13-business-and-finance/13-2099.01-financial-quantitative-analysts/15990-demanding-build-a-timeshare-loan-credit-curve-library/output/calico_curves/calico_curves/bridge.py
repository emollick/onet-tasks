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
