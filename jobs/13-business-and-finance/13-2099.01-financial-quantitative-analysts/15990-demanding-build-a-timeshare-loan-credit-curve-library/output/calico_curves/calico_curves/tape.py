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
        undo = (month_number(t["LIQ_DT"]) > a) & t["LIQ_CD"].notna().to_numpy()
        t.loc[undo, "LIQ_CD"] = np.nan
        t.loc[undo, "LIQ_DT"] = pd.NaT
        t.loc[undo, "LIQ_BAL"] = np.nan
        if "RFSH_DT" in t:
            late = t["RFSH_DT"] > month_end(a)
            t.loc[late, "FICO_RFSH"] = np.nan
            t.loc[late, "RFSH_DT"] = pd.NaT
        o = t["LIQ_CD"].isna()
        w = t.loc[o]
        missed = w["PAY_HIST"].str[-1].replace("C", "0").astype(int).to_numpy()
        mob = a - month_number(w["ORIG_DT"])
        t.loc[o, "CUR_BAL"] = np.round(
            scheduled_balance(w["ORIG_BAL"], w["NOTE_RATE"], w["TERM_MOS"], mob - missed), 2)
    t.attrs["asof"] = month_end(a)
    return t


OUTCOMES = ["Gross default", "Voluntary prepayment", "Scheduled maturity", "Open"]


def outcomes(tape: pd.DataFrame) -> pd.DataFrame:
    """One outcome per note: the first of default, voluntary prepayment or maturity.

    * Gross default: first month-end at 120 or more days past due ("4" or later in
      PAY_HIST), or charge-off if earlier. Later cures, payoffs and buy-backs do not
      undo it. Amount is the balance after the last payment received before default.
    * Voluntary prepayment: payoff before the final scheduled month by the obligor
      (PIFO), or by the developer for a note that was current (an upgrade, MLPSA 5.02).
    * Scheduled maturity: payoff at MOB >= TERM_MOS.
    * Open: everything else. This includes notes a developer bought back at 90-119 days
      past due (MLPSA 5.04): none of the three outcomes had happened when they left, so
      they are flagged in ``BUYBACK`` and treated as censored at removal.

    Returns columns OUTCOME, OUT_MONTH (calendar month number), OUT_MOB, OUT_BAL, BUYBACK
    indexed like ``tape``.
    """
    hist = tape["PAY_HIST"]
    pm, om = month_number(tape["PURCH_DT"]), month_number(tape["ORIG_DT"])
    first4 = hist.str.find("4").to_numpy()
    first_x = hist.str.find("X").to_numpy()
    pos = np.where(first4 >= 0, first4, first_x)
    default = pos >= 0
    end = hist.str.len().to_numpy() - 1
    prev = hist.str[-2:-1]
    mob_end = pm + end - om
    paid = tape["LIQ_CD"].isin(["PIFO", "PIFD"]).to_numpy() & ~default
    matured = paid & (mob_end >= tape["TERM_MOS"].to_numpy())
    buyback = paid & ~matured & (tape["LIQ_CD"] == "PIFD").to_numpy() & prev.isin(["2", "3"]).to_numpy()
    prepay = paid & ~matured & ~buyback
    out = np.select([default, prepay, matured], OUTCOMES[:3], OUTCOMES[3])
    month = np.where(default, pm + pos, np.where(paid, pm + end, np.nan))
    mob = month - om
    # at the first month-end 120 days past due exactly four payments have been missed
    bal_def = scheduled_balance(tape["ORIG_BAL"], tape["NOTE_RATE"], tape["TERM_MOS"], mob - 4)
    amount = np.where(default, bal_def, np.where(paid, tape["LIQ_BAL"], np.nan))
    return pd.DataFrame({"OUTCOME": out, "OUT_MONTH": month, "OUT_MOB": mob,
                         "OUT_BAL": amount, "BUYBACK": buyback}, index=tape.index)


def transitions(tape: pd.DataFrame) -> pd.DataFrame:
    """Month-to-month status moves, one row per note-month at risk of a first outcome.

    Rows start the month after purchase (late entry: nothing is known earlier) and stop
    at the first default, payoff or the tape date. ``TO`` is C, 1, 2, 3, DEF (first 120
    days past due or charge-off), PRE (obligor payoff before term), UPG (developer payoff
    of a current note), BUY (developer buy-back of a late note) or MAT.
    """
    n = tape["PAY_HIST"].str.len().to_numpy()
    flat = np.frombuffer("".join(tape["PAY_HIST"]).encode("ascii"), dtype="S1")
    row = np.repeat(np.arange(len(tape)), n)
    start = np.repeat(np.cumsum(n) - n, n)
    k = np.arange(len(flat)) - start
    fr = np.empty(len(flat), dtype="S1")
    fr[1:] = flat[:-1]
    late = np.isin(flat, [b"4", b"5", b"X"])
    seen = np.cumsum(late) - late                      # defaults before this character, all notes
    before = seen - np.repeat(np.concatenate([[0], np.cumsum(late)])[np.cumsum(n) - n], n)
    use = (k > 0) & (before == 0)
    row, k, fr, to = row[use], k[use], fr[use], flat[use]
    cal = month_number(tape["PURCH_DT"])[row].astype(int) + k
    mob = cal - month_number(tape["ORIG_DT"])[row].astype(int)
    liq = tape["LIQ_CD"].fillna("").to_numpy().astype(str)[row]
    term = tape["TERM_MOS"].to_numpy()[row]
    paid = to == b"P"
    lab = np.array([s.decode() for s in (b"C", b"1", b"2", b"3")], dtype="U3")
    res = np.full(len(to), "DEF", dtype="U3")
    for c in lab:
        res[to == c.encode()] = c
    res[paid] = "PRE"
    res[paid & (liq == "PIFD") & (fr == b"C")] = "UPG"
    buy = paid & (liq == "PIFD") & (fr != b"C")
    res[paid & (mob >= term)] = "MAT"
    res[buy] = "BUY"
    return pd.DataFrame({"row": row, "CAL": cal, "MOB": mob, "FROM": fr.astype("U1"), "TO": res})
