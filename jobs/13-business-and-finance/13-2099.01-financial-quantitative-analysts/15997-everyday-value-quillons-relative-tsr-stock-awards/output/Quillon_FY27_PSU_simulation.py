#!/usr/bin/env python3
"""
Quillon Photonics, Inc. - FY27 relative TSR PSUs (HM-26-41873)
Grant-date fair value, ASC 718. Monte Carlo simulation per FI-12 v4.2.

Run
    python Quillon_FY27_PSU_simulation.py
    python Quillon_FY27_PSU_simulation.py --data <engagement folder>
    python Quillon_FY27_PSU_simulation.py --check Quillon_FY27_PSU_exhibits.xlsx

Reads, unaltered, from the engagement folder:
    QLLN_peer_price_history.xlsx          Close and Adj Close tabs
    treasury_par_yield_curve_2026-09.csv
    Quillon_FY27_PSU_grant_schedule.xlsx
If --data is not given, the script looks in its own folder, the current folder,
and an "inputs" folder beside or below either one.

--check  compares this run with the figures held in the exhibit workbook.
--out    writes the full result set (key, value) to a CSV file.

Award terms are in the block below with their Award Agreement references. Every
market input (term, rate, beginning averages, volatilities, correlations) is
computed here from the source files, independently of the workbook formulas.

Needs numpy, pandas, openpyxl. No files are written unless --out is given.
"""
import argparse
import csv
import sys
import time
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

# ------------------------------------------------------------------ files
PRICE_FILE = "QLLN_peer_price_history.xlsx"
CURVE_FILE = "treasury_par_yield_curve_2026-09.csv"
GRANT_FILE = "Quillon_FY27_PSU_grant_schedule.xlsx"

# ------------------------------------------------------------------ award terms
GRANT_DATE = date(2026, 9, 14)         # Award Agreement, cover table
PERIOD_START = date(2026, 7, 1)        # cover table
PERIOD_END = date(2029, 6, 30)         # cover table (a Saturday; last trading day is June 29)
AVG_DAYS = 20                          # A-2, A-3: 20 consecutive trading days
PCTL_PTS = [25.0, 55.0, 80.0]          # A-5: percentile levels
PAY_PTS = [0.50, 1.00, 2.00]           # A-5: payout percentages; below 25th = 0%
NEG_TSR_CAP = 1.00                     # A-6: cap when Company TSR < 0

SUBJECT = "QLLN"
PEERS_EXHIBIT_B = ["ATMR", "BXLN", "BWOP", "CDTS", "CIRV", "DNMT", "EKPN", "FNWL", "GWKM",
                   "HVIN", "ISOT", "KSMR", "LMCR", "MWFS", "NVPX", "PLSC", "RSMC", "VLDC"]
REMOVED = ["VLDC"]                     # A-7(a): acquired, closed August 21, 2026
NAMES = [SUBJECT] + [p for p in PEERS_EXHIBIT_B if p not in REMOVED]

# Section 4: dividend equivalents are credited as additional PSUs on the same payout
# and vesting terms, so the holder receives the total return: no yield in the payoff.
DIVIDEND_YIELD = 0.0

# ------------------------------------------------------------------ run settings
N_PATHS = 2_000_000                    # 1,000,000 antithetic pairs
SEED = 20260914
SEED_2 = 41873
DT = 1.0 / 252.0                       # step between closes in the ending window
CHUNK_PAIRS = 12_500                   # memory only; does not change the random draws


# ================================================================== inputs
def find_data(arg):
    if arg:
        places = [Path(arg)]
    else:
        here, cwd = Path(__file__).resolve().parent, Path.cwd()
        places = [here, cwd, here / "inputs", cwd / "inputs", here.parent / "inputs"]
    for p in places:
        if all((p / f).exists() for f in (PRICE_FILE, CURVE_FILE, GRANT_FILE)):
            return p
    sys.exit("Source files not found. Use --data <engagement folder>. Looked in:\n  "
             + "\n  ".join(str(p) for p in places))


def load_inputs(folder):
    """Term, rate, beginning averages, volatilities and correlations from source data."""
    x = {}
    # Remaining term: actual days / 365
    days = (PERIOD_END - GRANT_DATE).days
    x["days"], x["T"] = days, days / 365.0

    # Risk-free rate: par curve on the grant date, linear to the term, then continuous
    curve = pd.read_csv(folder / CURVE_FILE)
    row = curve.loc[curve["Date"] == GRANT_DATE.strftime("%m/%d/%Y")].iloc[0]
    tenor = [float(c.split()[0]) / (12.0 if "Mo" in c else 1.0) for c in curve.columns[1:]]
    x["par"] = float(np.interp(x["T"], tenor, row.iloc[1:].astype(float))) / 100.0
    x["r"] = 2.0 * np.log(1.0 + x["par"] / 2.0)

    # Prices
    book = pd.ExcelFile(folder / PRICE_FILE)
    close = pd.read_excel(book, sheet_name="Close", index_col=0)[NAMES]
    adj = pd.read_excel(book, sheet_name="Adj Close", index_col=0)[NAMES]
    grant = pd.Timestamp(GRANT_DATE)
    x["S0"] = close.loc[grant].to_numpy(float)
    if not np.allclose(x["S0"], adj.loc[grant].to_numpy(float), atol=1e-9):
        sys.exit("Adjusted closes are not based to the grant date.")

    # Beginning Price: 20 trading days ending on the last one before the period starts
    window = adj.loc[adj.index < pd.Timestamp(PERIOD_START)].iloc[-AVG_DAYS:]
    x["beg"] = window.mean().to_numpy(float)
    x["beg_dates"] = (window.index[0].date(), window.index[-1].date())

    # Volatility and correlation: lookback equal to the remaining term
    start = GRANT_DATE - timedelta(days=days)
    look = adj.loc[(adj.index >= pd.Timestamp(start)) & (adj.index <= grant)]
    ret = np.log(look / look.shift(1)).iloc[1:]
    x["look_start"] = start
    x["nret"] = ret.count().to_numpy(int)
    x["vol"] = ret.std(ddof=1).to_numpy(float) * np.sqrt(252.0)
    x["corr"] = ret.corr(method="pearson", min_periods=252).to_numpy(float)
    return x


def load_grants(folder):
    """Target PSUs granted, from Schedule A. Lines not marked Granted are left out."""
    ws = openpyxl.load_workbook(folder / GRANT_FILE).active
    out = []
    for r in ws.iter_rows(min_row=6, values_only=True):
        if r[0] and str(r[7]).strip() == "Granted":
            out.append((r[0], r[2], r[4] == "Y", int(r[5])))
    return out


# ================================================================== payoff
def payout(rank, company_tsr):
    """A-4, A-5, A-6. Returns payout before and after the negative TSR limit."""
    n = len(NAMES)
    pctl = (n - rank) / (n - 1) * 100.0                      # not rounded
    pay = np.interp(pctl, PCTL_PTS, PAY_PTS)
    pay = np.where(pctl < PCTL_PTS[0], 0.0, pay)
    return pay, np.where(company_tsr < 0.0, np.minimum(pay, NEG_TSR_CAP), pay)


def shifted(corr, shift):
    c = corr + shift
    np.fill_diagonal(c, 1.0)
    return c


# ================================================================== simulation
def simulate(x, scenarios, seed, n_paths):
    """
    Correlated GBM, risk-neutral, total-return basis. One step from the grant date to
    the first close in the ending window, then a daily step (1/252) to each of the other
    19 closes; the last close falls at the end of the remaining term. All scenarios use
    the same random numbers.

    Antithetic variates: each set of normals z is used twice, as +z and -z. The standard
    error is taken over the averages of the pairs, which are independent of each other.
    """
    if n_paths % 2:
        sys.exit("--paths must be an even number (antithetic pairs).")
    n, T, n_pairs = len(NAMES), x["T"], n_paths // 2
    dt = np.full(AVG_DAYS, DT)
    dt[0] = T - (AVG_DAYS - 1) * DT
    t = np.cumsum(dt)
    root = np.sqrt(dt)[None, :, None]
    chol = {s["shift"]: np.linalg.cholesky(shifted(x["corr"], s["shift"])) for s in scenarios}
    acc = [dict(pv=0.0, pv2=0.0, pay=0.0, capped=np.zeros(n + 1), count=np.zeros(n + 1),
                final=np.zeros(n), neg=0, paypre=0.0) for _ in scenarios]
    rng = np.random.Generator(np.random.PCG64(seed))

    done = 0
    while done < n_pairs:
        m = min(CHUNK_PAIRS, n_pairs - done)
        z = rng.standard_normal((m, AVG_DAYS, n)) * root
        z = np.concatenate([z, -z])
        w = {key: np.cumsum(z @ L.T, axis=1) for key, L in chol.items()}
        for s, a in zip(scenarios, acc):
            vol, r = x["vol"] * s["volx"], x["r"] + s["dr"]
            drift = (r - DIVIDEND_YIELD - 0.5 * vol**2)[None, :] * t[:, None]
            price = x["S0"] * np.exp(drift[None] + vol * w[s["shift"]])
            tsr = price.mean(axis=1) / x["beg"] - 1.0
            rank = 1 + (tsr[:, 1:] > tsr[:, :1]).sum(axis=1)
            pre, pay = payout(rank, tsr[:, 0])
            disc = np.exp(-r * T)
            last = price[:, -1, :] * disc
            pv = pay * last[:, 0]
            a["pv"] += pv.sum()
            a["pv2"] += ((0.5 * (pv[:m] + pv[m:]))**2).sum()
            a["pay"] += pay.sum()
            a["paypre"] += pre.sum()
            a["final"] += last.sum(axis=0)
            a["count"] += np.bincount(rank, minlength=n + 1)
            a["capped"] += np.bincount(rank[pay < pre], minlength=n + 1)
            a["neg"] += int((tsr[:, 0] < 0).sum())
        done += m

    out = []
    for a in acc:
        fv = a["pv"] / n_paths
        out.append(dict(
            fv=fv, se=np.sqrt((a["pv2"] / n_pairs - fv**2) / (n_pairs - 1)),
            payout=a["pay"] / n_paths, payout_pre=a["paypre"] / n_paths,
            final=a["final"] / n_paths, p_rank=a["count"][1:] / n_paths,
            p_capped=a["capped"][1:] / n_paths, p_neg=a["neg"] / n_paths))
    return out


SCENARIOS = [
    dict(key="base", label="Base case", volx=1.0, shift=0.0, dr=0.0),
    dict(key="vol_up", label="Volatilities x 1.10", volx=1.1, shift=0.0, dr=0.0),
    dict(key="vol_dn", label="Volatilities x 0.90", volx=0.9, shift=0.0, dr=0.0),
    dict(key="corr_up", label="Correlations + 0.10", volx=1.0, shift=0.10, dr=0.0),
    dict(key="corr_dn", label="Correlations - 0.10", volx=1.0, shift=-0.10, dr=0.0),
    dict(key="rate_up", label="Risk-free rate + 50 bp", volx=1.0, shift=0.0, dr=0.005),
    dict(key="rate_dn", label="Risk-free rate - 50 bp", volx=1.0, shift=0.0, dr=-0.005),
]


# ================================================================== reporting
def cents(v):
    return Decimal(repr(float(v))).quantize(Decimal("0.01"), ROUND_HALF_UP)


def result_set(x, runs, second, n_paths):
    """Flat key -> value table. These are the figures pasted into the workbook."""
    res = {"run.paths": n_paths, "run.seed": SEED, "run.seed2": SEED_2}
    for s, o in zip(SCENARIOS, runs):
        res[f"fv.{s['key']}"] = o["fv"]
        res[f"se.{s['key']}"] = o["se"]
        res[f"payout.{s['key']}"] = o["payout"]
    res["fv.seed2"], res["se.seed2"] = second["fv"], second["se"]
    b = runs[0]
    res["payout_before_limit.base"] = b["payout_pre"]
    res["prob_negative_tsr.base"] = b["p_neg"]
    for i in range(len(NAMES)):
        res[f"prob_rank.{i + 1:02d}"] = b["p_rank"][i]
    for i in range(len(NAMES)):
        res[f"prob_rank_limited.{i + 1:02d}"] = b["p_capped"][i]
    for i, nm in enumerate(NAMES):
        res[f"disc_final.{nm}"] = b["final"][i]
    for s in (0.0, 0.10, -0.10):
        res[f"min_eigenvalue.{s:+.2f}"] = np.linalg.eigvalsh(shifted(x["corr"], s))[0]
    res["in.term"], res["in.par_yield"], res["in.rate"] = x["T"], x["par"], x["r"]
    for key in ("S0", "beg", "vol"):
        for i, nm in enumerate(NAMES):
            res[f"in.{key}.{nm}"] = x[key][i]
    for i in range(len(NAMES)):
        for j in range(i):
            res[f"in.corr.{NAMES[i]}.{NAMES[j]}"] = x["corr"][i, j]
    return {k: (int(v) if isinstance(v, (int, np.integer)) else float(v)) for k, v in res.items()}


def report(x, runs, second, grants, n_paths):
    b = runs[0]
    print(f"\nInputs\n  Remaining term      {x['days']} days / 365 = {x['T']:.6f} years")
    print(f"  Par yield           {x['par']:.6%}  ->  continuous {x['r']:.6%}")
    print(f"  Beginning window    {x['beg_dates'][0]} to {x['beg_dates'][1]} ({AVG_DAYS} closes)")
    print(f"  Lookback starts     {x['look_start']}")
    print(f"\n  {'':6}{'Close':>10}{'Beg avg':>12}{'TSR to date':>13}{'Vol':>9}{'Corr':>8}{'Returns':>9}"
          f"{'Disc. mean':>12}{'Diff':>9}")
    for i, nm in enumerate(NAMES):
        print(f"  {nm:6}{x['S0'][i]:10.2f}{x['beg'][i]:12.4f}{x['S0'][i] / x['beg'][i] - 1:13.2%}"
              f"{x['vol'][i]:9.2%}{x['corr'][0, i]:8.3f}{x['nret'][i]:9d}{b['final'][i]:12.4f}"
              f"{b['final'][i] / x['S0'][i] - 1:9.3%}")
    print(f"\nPayout distribution ({n_paths:,} paths, seed {SEED})")
    print(f"  {'Rank':>4}{'Percentile':>12}{'Payout':>10}{'Probability':>13}{'of which limited':>18}")
    n = len(NAMES)
    for k in range(1, n + 1):
        pre, _ = payout(np.array([k]), np.array([1.0]))
        print(f"  {k:4d}{(n - k) / (n - 1) * 100:12.2f}{pre[0]:10.2%}{b['p_rank'][k - 1]:13.3%}"
              f"{b['p_capped'][k - 1]:18.3%}")
    print(f"  Average payout {b['payout']:.3%}")

    print("\nFair value per target unit")
    for s, o in zip(SCENARIOS, runs):
        print(f"  {s['label']:24}{o['fv']:10.4f}{o['fv'] / b['fv'] - 1:9.2%}   s.e. {o['se']:.4f}")
    print(f"  {'Second seed ' + str(SEED_2):24}{second['fv']:10.4f}{second['fv'] / b['fv'] - 1:9.2%}"
          f"   s.e. {second['se']:.4f}")

    print("\nChecks")
    worst = np.abs(b["final"] / x["S0"] - 1).max()
    tests = [("Standard error / fair value", b["se"] / b["fv"], 0.005),
             ("Largest discounted-mean difference", worst, 0.01),
             ("Second seed difference", abs(second["fv"] / b["fv"] - 1), 0.01)]
    for name, v, tol in tests:
        print(f"  {name:38}{v:8.3%}  tolerance {tol:.2%}  {'Pass' if v <= tol else 'FAIL'}")
    eig = np.linalg.eigvalsh(x["corr"])[0]
    print(f"  {'Smallest correlation eigenvalue':38}{eig:8.4f}  must be > 0      {'Pass' if eig > 0 else 'FAIL'}")

    unit = cents(b["fv"])
    off = sum(g[3] for g in grants if g[2])
    oth = sum(g[3] for g in grants if not g[2])
    print(f"\nConclusion\n  Fair value per target unit  ${unit}  ({float(unit) / x['S0'][0]:.2%} of ${x['S0'][0]:.2f})")
    for name, u in (("Section 16 officers", off), ("All other grantees", oth), ("Total", off + oth)):
        print(f"  {name:22}{u:>10,} target units   ${unit * u:>16,.2f}")
    return unit, off, oth


def check_workbook(path, res, unit, off, oth):
    """Compare this run with the pasted figures and with Exhibit 1."""
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb["S7 Simulation output"]
    held = {r[0]: r[2] for r in ws.iter_rows(values_only=True) if r[0] in res}
    bad = [k for k in res if k not in held
           or abs(held[k] - res[k]) > 1e-8 * max(1.0, abs(res[k]))]

    def named(name):
        sheet, cell = next(iter(wb.defined_names[name].destinations))
        return wb[sheet][cell.replace("$", "")].value

    want = {"FV_Unit": unit, "Agg_Officers": unit * off, "Agg_Others": unit * oth,
            "Agg_Total": unit * (off + oth)}
    bad += [k for k, v in want.items() if abs(float(v) - named(k)) > 0.005]
    print(f"\nWorkbook check: {len(res)} pasted figures and {len(want)} Exhibit 1 figures compared.")
    print("  All agree." if not bad else f"  {len(bad)} DO NOT AGREE: " + ", ".join(bad[:12]))
    return not bad


def main():
    ap = argparse.ArgumentParser(description="Quillon FY27 PSU grant-date fair value")
    ap.add_argument("--data", help="folder holding the source files")
    ap.add_argument("--check", help="exhibit workbook to compare with this run")
    ap.add_argument("--out", help="write the result set to this CSV file")
    ap.add_argument("--paths", type=int, default=N_PATHS, help="paths (exhibits use the default)")
    a = ap.parse_args()

    start = time.time()
    folder = find_data(a.data)
    print(f"Source folder: {folder}\nPython {sys.version.split()[0]}, numpy {np.__version__}, "
          f"pandas {pd.__version__}")
    x, grants = load_inputs(folder), load_grants(folder)
    runs = simulate(x, SCENARIOS, SEED, a.paths)
    second = simulate(x, SCENARIOS[:1], SEED_2, a.paths)[0]
    unit, off, oth = report(x, runs, second, grants, a.paths)
    res = result_set(x, runs, second, a.paths)
    if a.out:
        with open(a.out, "w", newline="") as f:
            csv.writer(f).writerows([("key", "value")] + [(k, repr(v)) for k, v in res.items()])
        print(f"\nResult set written to {a.out}")
    ok = check_workbook(a.check, res, unit, off, oth) if a.check else True
    print(f"\nRun time {time.time() - start:.0f} seconds")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
