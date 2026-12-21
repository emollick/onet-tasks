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
