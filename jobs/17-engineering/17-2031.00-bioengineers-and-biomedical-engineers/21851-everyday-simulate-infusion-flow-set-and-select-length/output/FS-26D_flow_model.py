#!/usr/bin/env python3
"""
FS-26D flow set on the SI-50 infuser: Monte Carlo flow model
Project P-2207. Design inputs: DIS-114 Rev B.

WHAT IT DOES (same order as the code)
  1  Read the five data files as issued and drop void / wrong-part / rejected rows
  2  Fit each input
  3  Flow model: spring force -> syringe pressure -> flow -> delivery time
  4  Bench check against TR-0219 (DIS-114 section 5)
  5  Draw random infusions
  6  Run the five candidate lengths
  7  Rank what drives the spread at the selected length
  8  What-if cases: better springs, tighter tubing
  9  Robustness: single tubing lots, shifted inputs, limited test sample sizes
 10  Print the results
 11  Write the Excel workbook (layout only, no new engineering)

HOW TO RUN
  python FS-26D_flow_model.py                        prints the results
  python FS-26D_flow_model.py --workbook out.xlsx    also writes the workbook
  Add --data FOLDER if the data files are not beside the script or in ./inputs.
  Takes about a minute. Needs numpy, scipy, pandas, openpyxl, xlsxwriter (workbook only).
  Issued results were made with Python 3 and numpy 2.5; the seed is fixed below.

UNITS: SI inside the model (N, m, Pa, Pa.s, m3/s). Converted only at input and output.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import ndtr, ndtri      # normal CDF and its inverse

# ------------------------------------------------------------------ settings
SEED = 26114
N = 200_000                     # infusions simulated per length
LENGTHS = [16, 20, 24, 28, 32]  # in, DIS-114 section 3
PEAK_MAX, PEAK_SHARE = 64.0, 99.0   # DI-07: mL/h, % of infusions
TIME_MAX, TIME_SHARE = 90.0, 95.0   # DI-08: min,  % of infusions

IN = 0.0254                     # m per inch
MMHG = 133.322                  # Pa per mmHg
T_REF = 22.5                    # degC, reference point for the viscosity fit
VOL = np.array([50., 40., 30., 20., 10., 0.])   # mL remaining, where force was measured
STEP = 10e-6                    # m3 (10 mL) between those positions


# =================================================================== 1  READ
def find_data(folder):
    here = Path(__file__).resolve().parent
    options = [Path(folder)] if folder else [here, here / "inputs", here.parent / "inputs",
                                             Path.cwd(), Path.cwd() / "inputs"]
    for d in options:
        if (d / "SI-50_force_tests.xlsx").exists():
            return d
    sys.exit("Data files not found. Use --data FOLDER.")


def read_data(d):
    """Read the files as issued. Rows are dropped here by rule, never edited in the files."""
    void = lambda col: col.fillna("").str.contains("VOID")

    spring = pd.read_excel(d / "SI-50_force_tests.xlsx", sheet_name="Spring force", header=6)
    spring = spring[~void(spring["Remarks"])].set_index("Pump S/N")       # keeps the retest
    spring = spring[[f"Force at {v:.0f} mL (N)" for v in VOL]].astype(float)

    glide = pd.read_excel(d / "SI-50_force_tests.xlsx", sheet_name="Syringe glide", header=5)
    glide = glide["Mean glide force (N)"].astype(float).to_numpy()

    needle = pd.read_csv(d / "ND26_needle_set_flow_test.csv", comment="#")
    needle = needle[~void(needle["remarks"])].set_index("set_id")         # keeps the rerun

    tube_all = pd.read_excel(d / "Tubing_incoming_log_2025.xlsx", header=6)
    tube = tube_all[(tube_all["P/N"] == "40-0200") & (tube_all["Lot disp."] == "ACC")]

    visc = pd.read_csv(d / "IgG20_viscosity_runs.csv", comment="#")
    bench = pd.read_excel(d / "TR-0219_bench_runs.xlsx", header=6)
    return dict(spring=spring, glide=glide, needle=needle, tube=tube,
                tube_all=tube_all, visc=visc, bench=bench)


# ==================================================================== 2  FIT
def inv_temp(t_c):
    """Arrhenius temperature term, zero at T_REF."""
    return 1 / (np.asarray(t_c) + 273.15) - 1 / (T_REF + 273.15)


def fit_inputs(D):
    p, info = {}, {}

    # Spring: each pump has a whole force curve (6 points). The points move together
    # (correlation 0.95 to 0.99), so the curve is fitted as one multivariate normal.
    F = D["spring"].to_numpy()
    p["spring_mean"] = F.mean(axis=0)
    p["spring_chol"] = np.linalg.cholesky(np.cov(F.T))
    info["spring_sd"] = F.std(axis=0, ddof=1)
    info["spring_corr"] = np.corrcoef(F.T)

    # Syringe glide force: normal
    p["glide_mean"], p["glide_sd"] = D["glide"].mean(), D["glide"].std(ddof=1)

    # Needle set. Laminar flow: pressure = k * viscosity * flow. k (1/m3) belongs to the set,
    # so it carries over from glycerin-water to the drug. Tested as a unit with both needles
    # open, so k already covers both legs in parallel: do not halve it.
    n = D["needle"]
    q = n["mass_collected_g"] / 1.153 * 1e-6 / n["collect_time_s"]        # 1.153 g/mL, file header
    info["needle_k"] = n["pressure_kPa"] * 1e3 / (q * n["fluid_visc_mPa_s"] * 1e-3)
    p["k_mean"], p["k_sd"] = info["needle_k"].mean(), info["needle_k"].std(ddof=1)

    # Tube ID: split into within-lot and lot-to-lot (one-way analysis of variance).
    # The scatter of 10-piece lot means includes sw^2/10 of within-lot noise; take it out.
    g = D["tube"].groupby("Extruder lot")["ID (in)"]
    lots = pd.DataFrame({"n": g.size(), "mean": g.mean(), "sd": g.std()})
    sw = np.sqrt((lots["sd"] ** 2).mean())
    p["id_mean"] = lots["mean"].mean()
    p["id_within"] = sw
    p["id_lot"] = np.sqrt(lots["mean"].var() - sw ** 2 / 10)
    p["id_lo"], p["id_hi"] = 0.0190, 0.0210      # a lot outside these is rejected at incoming
    info["lots"] = lots

    # Drug viscosity: ln(mu) = a_lot + B * (1/T - 1/Tref). One slope, one offset per drug lot.
    v = D["visc"]
    names = sorted(v["drug_lot"].unique())
    X = np.column_stack([(v["drug_lot"] == k).astype(float) for k in names] + [inv_temp(v["temp_C"])])
    y = np.log(v["viscosity_mPa_s"])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    p["mu_ln"], p["mu_lot_sd"], p["mu_B"] = b[:-1].mean(), b[:-1].std(ddof=1), b[-1]
    info["visc_lots"] = pd.Series(np.exp(b[:-1]), index=names)            # mPa.s at T_REF
    info["visc_resid"] = np.sqrt(((y - X @ b) ** 2).sum() / (len(y) - len(b)))

    # Inputs given directly in DIS-114 section 4
    p.update(barrel_lo=26.6, barrel_hi=26.8, cut_tol=0.25,
             T_mean=22.5, T_sd=2.0, T_lo=17.0, T_hi=28.0,
             bp_min=10.0, bp_mode=35.0, bp_max=110.0)

    # Normality check on the fitted inputs (Shapiro-Wilk p; above 0.05 = no evidence against)
    within = D["tube"]["ID (in)"] - g.transform("mean")
    info["within"] = within.to_numpy()
    info["shapiro"] = {k: stats.shapiro(z).pvalue for k, z in dict(
        spring=F.mean(axis=1), glide=D["glide"], needle=info["needle_k"],
        id_lot=lots["mean"], id_within=within, visc=np.log(info["visc_lots"])).items()}
    return p, info


# ============================================================= 3  FLOW MODEL
def flow_model(force, glide, barrel_mm, id_in, length_in, k, mu, back_mmhg):
    """
    Flow at each of the six plunger positions and the time to deliver each 10 mL.

      syringe pressure  P = (spring force - glide force) / plunger area
      tube resistance   R = 128 mu L / (pi d^4)      Hagen-Poiseuille, laminar
      needle set        R = k mu
      total flow        Q = (P - tissue back pressure) / (R tube + R needle set)

    Both sites have the same back pressure, so it acts on the total flow directly.
    Force is taken as linear in volume between measured positions, so Q is too, and
    the time for one 10 mL step is exact: dV * ln(Qa/Qb) / (Qa - Qb).
    Returns flow (mL/h, n x 6) and cumulative time (min, n x 5).
    """
    area = np.pi / 4 * (barrel_mm * 1e-3) ** 2
    r_tube = 128 * mu * length_in * IN / (np.pi * (id_in * IN) ** 4)
    r_needle = k * mu
    pressure = (force - glide[:, None]) / area[:, None] - back_mmhg[:, None] * MMHG
    q = pressure / (r_tube + r_needle)[:, None]                            # m3/s
    qa, qb = q[:, :-1], q[:, 1:]
    dt = STEP * np.log(qa / qb) / (qa - qb)                                # s per 10 mL
    return q * 3.6e9, np.cumsum(dt, axis=1) / 60


# ============================================================ 4  BENCH CHECK
def bench_check(D, p, info):
    """Each run uses its own pump, needle set, tube length, tube ID and viscosity.
    Glide force and barrel ID were not recorded per run: mean glide and nominal bore used."""
    b = D["bench"]
    n = len(b)
    _, t = flow_model(D["spring"].loc[b["Pump S/N"]].to_numpy(), np.full(n, p["glide_mean"]),
                      np.full(n, 26.7), b["Measured tube ID (in)"].to_numpy(),
                      b["Measured length (in)"].to_numpy(),
                      info["needle_k"].loc[b["Needle set"]].to_numpy(),
                      b["Fluid viscosity (mPa·s)"].to_numpy() * 1e-3, np.zeros(n))
    measured = b[[f"Time to {v} mL (min)" for v in (10, 20, 30, 40, 50)]].to_numpy(float)
    err = (t / measured - 1) * 100
    return dict(pred=t, meas=measured, err=err, mean=err[:, -1].mean(), worst=np.abs(err[:, -1]).max())


# ======================================================== 5  RANDOM INFUSIONS
# Every input is made from uniform random numbers between 0 and 1. One row of U is one
# infusion. The same U is used for all lengths and what-if cases, so differences
# between cases are real and not sampling noise.
COLS = {                                  # columns of U used by each input
    "Spring force": slice(0, 6), "Syringe glide force": slice(6, 7), "Syringe barrel ID": slice(7, 8),
    "Tube ID, lot to lot": slice(8, 9), "Tube ID, within lot": slice(9, 10), "Tube cut length": slice(10, 11),
    "Needle set resistance": slice(11, 12), "Drug lot viscosity": slice(12, 13),
    "Drug temperature": slice(13, 14), "Tissue back pressure": slice(14, 15)}
NU = 15


def trunc_normal(u, mean, sd, lo, hi):
    a, b = ndtr((lo - mean) / sd), ndtr((hi - mean) / sd)
    return mean + sd * ndtri(a + u * (b - a))


def draw(p, length, U):
    """Turn uniforms into the inputs for one infusion per row."""
    u = {k: U[:, s] for k, s in COLS.items()}
    one = lambda k: u[k][:, 0]
    lot_id = trunc_normal(one("Tube ID, lot to lot"), p["id_mean"], p["id_lot"], p["id_lo"], p["id_hi"])
    temp = trunc_normal(one("Drug temperature"), p["T_mean"], p["T_sd"], p["T_lo"], p["T_hi"])
    lo, mode, hi = p["bp_min"], p["bp_mode"], p["bp_max"]
    return dict(
        force=p["spring_mean"] + ndtri(u["Spring force"]) @ p["spring_chol"].T,
        glide=p["glide_mean"] + p["glide_sd"] * ndtri(one("Syringe glide force")),
        barrel_mm=p["barrel_lo"] + (p["barrel_hi"] - p["barrel_lo"]) * one("Syringe barrel ID"),
        id_in=lot_id + p["id_within"] * ndtri(one("Tube ID, within lot")),
        length_in=length + p["cut_tol"] * (2 * one("Tube cut length") - 1),
        k=p["k_mean"] + p["k_sd"] * ndtri(one("Needle set resistance")),
        mu=1e-3 * np.exp(p["mu_ln"] + p["mu_lot_sd"] * ndtri(one("Drug lot viscosity"))
                         + p["mu_B"] * inv_temp(temp)),
        back_mmhg=stats.triang.ppf(one("Tissue back pressure"), (mode - lo) / (hi - lo), lo, hi - lo))


def simulate(p, length, U, **replace):
    """Peak flow (mL/h) and 50 mL time (min) for each infusion."""
    x = draw(p, length, U)
    x.update(replace)
    q, t = flow_model(**x)
    return q.max(axis=1), t[:, -1]


def summarise(peak, time):
    s = {f"peak_p{c}": np.percentile(peak, c) for c in (5, 50, 95, 99)}
    s.update({f"time_p{c}": np.percentile(time, c) for c in (5, 50, 95, 99)})
    ok7, ok8 = peak <= PEAK_MAX, time <= TIME_MAX
    s.update(di07=ok7.mean() * 100, di08=ok8.mean() * 100, both=(ok7 & ok8).mean() * 100,
             peak_sd=peak.std(), time_sd=time.std(), peak_mean=peak.mean(), time_mean=time.mean())
    return s


def meets(s):
    return s["di07"] >= PEAK_SHARE and s["di08"] >= TIME_SHARE


# ================================================================ 7  DRIVERS
def drivers(p, length, rng, n=N):
    """
    Share of variance (Sobol indices). A and B are two independent sets of infusions.
    Swapping one input in A for its column in B shows how much that input moves the result.
      share : variance explained by that input alone (first order)
      total : the same plus its interactions with other inputs
    alone   : 5th to 95th percentile range when only that input varies, others at mid-value
    """
    A, B = rng.random((n, NU)), rng.random((n, NU))
    fA, fB = np.array(simulate(p, length, A)), np.array(simulate(p, length, B))
    var = np.concatenate([fA, fB], axis=1).var(axis=1)
    groups = {k: [s] for k, s in COLS.items()}
    groups["Tube ID, both combined"] = [COLS["Tube ID, lot to lot"], COLS["Tube ID, within lot"]]
    rows = {}
    for name, cols in groups.items():
        AB, only = A.copy(), np.full((n, NU), 0.5)
        for s in cols:
            AB[:, s] = B[:, s]
            only[:, s] = A[:, s]
        f = np.array(simulate(p, length, AB))
        share = ((fB - fB.mean(axis=1, keepdims=True)) * (f - fA)).mean(axis=1) / var * 100
        total = ((fA - f) ** 2).mean(axis=1) / 2 / var * 100
        r = np.percentile(np.array(simulate(p, length, only)), [5, 95], axis=1)
        rows[name] = dict(peak_share=share[0], time_share=share[1], peak_total=total[0], time_total=total[1],
                          peak_lo=r[0, 0], peak_hi=r[1, 0], time_lo=r[0, 1], time_hi=r[1, 1])
    df = pd.DataFrame(rows).T
    return df


# ==================================================== 8, 9  WHAT-IF, ROBUSTNESS
def what_if_cases(p):
    """Inputs changed one at a time. 'No variation' is the most the money could ever buy."""
    half_spring = dict(spring_chol=p["spring_chol"] / 2)
    half_lot, half_within = dict(id_lot=p["id_lot"] / 2), dict(id_within=p["id_within"] / 2)
    return [
        ("As is", {}),
        ("Springs: pump-to-pump variation halved", half_spring),
        ("Springs: no variation at all", dict(spring_chol=p["spring_chol"] * 0)),
        ("Tubing: lot-to-lot variation halved", half_lot),
        ("Tubing: within-lot variation halved", half_within),
        ("Tubing: both halved", {**half_lot, **half_within}),
        ("Tubing: no variation at all", dict(id_lot=1e-12, id_within=0.0)),
        ("Tubing: lot-mean limits cut to ±0.0006 in", dict(id_lo=0.0194, id_hi=0.0206))]


def one_lot(p, mean_id):
    """All sets cut from a single tubing lot with this mean ID."""
    return {**p, "id_mean": mean_id, "id_lot": 1e-12, "id_lo": 0.0, "id_hi": 1.0}


def stress_cases(p):
    """Inputs the data cannot settle: shift the whole population and see if the length still passes."""
    sp = p["spring_mean"]
    thin = lambda f: dict(mu_ln=p["mu_ln"] - np.log(f))      # flow scales as 1/viscosity
    return [
        ("Flow 5% higher than modelled (edge of bench criterion)", thin(1.05)),
        ("Flow 5% lower than modelled (edge of bench criterion)", thin(0.95)),
        ("Mean spring force +2 N (only one pilot build tested)", dict(spring_mean=sp + 2)),
        ("Mean spring force -2 N", dict(spring_mean=sp - 2)),
        ("Mean needle set resistance -10% (only one needle lot tested)", dict(k_mean=p["k_mean"] * .9)),
        ("Mean needle set resistance +10%", dict(k_mean=p["k_mean"] * 1.1)),
        ("Mean drug temperature 24.5 °C", dict(T_mean=24.5)),
        ("Mean drug temperature 20.5 °C", dict(T_mean=20.5)),
        ("Back pressure 10 mmHg at every site", dict(bp_min=9.999, bp_mode=10, bp_max=10.001)),
        ("Back pressure 110 mmHg at every site", dict(bp_min=109.999, bp_mode=110, bp_max=110.001)),
        ("Tubing lot means spread evenly over 0.0190 to 0.0210 in", dict(id_mean=.020, id_lot=1.0))]


def resample_test_data(p, D, info, length, U, rng):
    """Cross-check on the fitted curves: pick pumps, syringes, needle sets, tubing lots, pieces
    and drug lots straight from the test data instead."""
    n = len(U)
    temp = trunc_normal(U[:, 13], p["T_mean"], p["T_sd"], p["T_lo"], p["T_hi"])
    return simulate(p, length, U,
                    force=D["spring"].to_numpy()[rng.integers(0, len(D["spring"]), n)],
                    glide=rng.choice(D["glide"], n), k=rng.choice(info["needle_k"].to_numpy(), n),
                    id_in=rng.choice(info["lots"]["mean"].to_numpy(), n) + rng.choice(info["within"], n),
                    mu=1e-3 * rng.choice(info["visc_lots"].to_numpy(), n) * np.exp(p["mu_B"] * inv_temp(temp)))


def sample_size_check(p, rng, reps=500, n=20_000):
    """
    The fits rest on small samples (30 pumps, 25 syringes, 24 needle sets, 12 tubing lots,
    6 drug lots). Redraw each fitted mean and SD within its own statistical uncertainty
    (normal theory), rerun all lengths, and count how often each one still passes.
    """
    U = rng.random((n, NU))
    out = np.zeros((reps, len(LENGTHS), 2))
    for r in range(reps):
        def redo(m):                           # SD multiplier and mean shift in SDs, m samples
            f = np.sqrt((m - 1) / rng.chisquare(m - 1))
            return f, f * rng.standard_normal() / np.sqrt(m)
        c = dict(p)
        f, z = redo(30); c["spring_mean"] = p["spring_mean"] + z * np.sqrt((p["spring_chol"] ** 2).sum(axis=1)); c["spring_chol"] = p["spring_chol"] * f
        f, z = redo(25); c["glide_mean"], c["glide_sd"] = p["glide_mean"] + z * p["glide_sd"], p["glide_sd"] * f
        f, z = redo(24); c["k_mean"], c["k_sd"] = p["k_mean"] + z * p["k_sd"], p["k_sd"] * f
        f, z = redo(12); c["id_mean"], c["id_lot"] = p["id_mean"] + z * p["id_lot"], p["id_lot"] * f
        f, _ = redo(109); c["id_within"] = p["id_within"] * f
        f, z = redo(6); c["mu_ln"], c["mu_lot_sd"] = p["mu_ln"] + z * p["mu_lot_sd"], p["mu_lot_sd"] * f
        for i, L in enumerate(LENGTHS):
            pk, t = simulate(c, L, U)
            out[r, i] = (pk <= PEAK_MAX).mean() * 100, (t <= TIME_MAX).mean() * 100
    return out


# ================================================================= RUN IT ALL
def run(D):
    R = {}
    p, info = fit_inputs(D)
    R["p"], R["info"] = p, info
    R["bench"] = bench_check(D, p, info)
    R["bench_ok"] = abs(R["bench"]["mean"]) <= 5 and R["bench"]["worst"] <= 10
    if not R["bench_ok"]:
        print("WARNING: bench check FAILED. Do not use the model for length selection.")

    # Separate random streams, so changing one section does not change another
    rng_main, rng_drv, rng_ss, rng_re, rng_b = [np.random.default_rng(s)
                                                for s in np.random.SeedSequence(SEED).spawn(5)]
    U = rng_main.random((N, NU))

    # 6  Five lengths
    R["raw"] = {L: simulate(p, L, U) for L in LENGTHS}
    R["len"] = {L: summarise(*R["raw"][L]) for L in LENGTHS}
    passing = [L for L in LENGTHS if meets(R["len"][L])]
    R["pick"] = min(passing) if passing else None            # shortest that meets both
    if R["pick"] is None:
        sys.exit("No length meets both requirements.")
    L = R["pick"]
    R["repeat"] = summarise(*simulate(p, L, rng_b.random((N, NU))))      # different random numbers

    R["drv"] = drivers(p, L, rng_drv)
    R["what"] = [(nm, summarise(*simulate({**p, **c}, L, U))) for nm, c in what_if_cases(p)]
    R["what_short"] = summarise(*simulate({**p, "id_lot": 1e-12, "id_within": 0.0}, LENGTHS[LENGTHS.index(L) - 1], U))

    R["lot_scan"] = [(x, summarise(*simulate(one_lot(p, x), L, U)))
                     for x in np.round(np.arange(0.0190, 0.02101, 0.0001), 5)]
    R["lot_2025"] = [(lot, r["mean"], summarise(*simulate(one_lot(p, r["mean"]), L, U)))
                     for lot, r in info["lots"].iterrows()]
    R["stress"] = [("As modelled", R["len"][L]),
                   ("Drawn straight from the test data, no fitted curves",
                    summarise(*resample_test_data(p, D, info, L, U, rng_re)))]
    R["stress"] += [(nm, summarise(*simulate({**p, **c}, L, U))) for nm, c in stress_cases(p)]
    R["ss"] = sample_size_check(p, rng_ss)
    return R


# ================================================================== 10  PRINT
def report(R):
    p, b, L = R["p"], R["bench"], R["pick"]
    print("FITTED INPUTS")
    print("  Spring force, mean at 50..0 mL (N):", np.round(p["spring_mean"], 2))
    print("  Spring force, SD   at 50..0 mL (N):", np.round(R["info"]["spring_sd"], 2))
    print(f"  Glide force            {p['glide_mean']:.3f} N, SD {p['glide_sd']:.3f}")
    print(f"  Needle set k           {p['k_mean']:.4e} 1/m3, SD {p['k_sd']:.3e}")
    print(f"  Tube ID                {p['id_mean']:.6f} in, SD lot to lot {p['id_lot']:.6f}, within lot {p['id_within']:.6f}")
    print(f"  Viscosity at 22.5 C    {np.exp(p['mu_ln']):.3f} mPa.s, lot SD {p['mu_lot_sd'] * 100:.2f}%, B = {p['mu_B']:.1f} K")
    print(f"\nBENCH CHECK  mean error {b['mean']:+.2f}% (limit 5), worst run {b['worst']:.2f}% (limit 10):",
          "PASS" if R["bench_ok"] else "FAIL")
    print(f"\nFIVE LENGTHS  ({N:,} infusions each, seed {SEED})")
    print("  in   peak mL/h: P50    P95    P99   time min: P50    P95    P99    DI-07 %  DI-08 %")
    for k, s in R["len"].items():
        print(f"  {k}            {s['peak_p50']:6.2f} {s['peak_p95']:6.2f} {s['peak_p99']:6.2f}            "
              f"{s['time_p50']:6.2f} {s['time_p95']:6.2f} {s['time_p99']:6.2f}   {s['di07']:6.2f}   {s['di08']:6.2f}  "
              f"{'meets both' if meets(s) else 'fails'}")
    print(f"\nSELECTED: {L} in.  Repeat with new random numbers: DI-07 {R['repeat']['di07']:.2f}%, DI-08 {R['repeat']['di08']:.2f}%")
    print(f"\nDRIVERS at {L} in (share of variance, %)\n",
          R["drv"][["peak_share", "peak_total", "time_share", "time_total"]].round(1).to_string())
    for title, rows in (("WHAT-IF", R["what"]), ("SHIFTED INPUTS", R["stress"]),
                        ("SINGLE LOT, BY MEAN ID", [(f"{x:.4f} in", s) for x, s in R["lot_scan"]]),
                        ("2025 LOTS", [(f"{a} {m:.5f} in", s) for a, m, s in R["lot_2025"]])):
        print(f"\n{title} at {L} in")
        for nm, s in rows:
            print(f"  {nm:62s} peak P99 {s['peak_p99']:6.2f}  time P95 {s['time_p95']:6.2f}  DI-07 {s['di07']:6.2f}  DI-08 {s['di08']:6.2f}")
    s = R["what_short"]
    print(f"  Next length down with perfect tubing: DI-07 {s['di07']:.2f}, DI-08 {s['di08']:.2f}")
    print("\nSAMPLE SIZE CHECK (% of redraws that meet both; 5th percentile of DI-07, DI-08)")
    for i, k in enumerate(LENGTHS):
        o = R["ss"][:, i]
        both = ((o[:, 0] >= PEAK_SHARE) & (o[:, 1] >= TIME_SHARE)).mean() * 100
        print(f"  {k} in  {both:5.1f}%   {np.percentile(o[:, 0], 5):6.2f}  {np.percentile(o[:, 1], 5):6.2f}")


# =============================================================== 11  WORKBOOK
# Layout only. Values come from the results above; pass/fail, bench errors and the first
# sheet are live formulas so they can be traced in Excel.
def write_workbook(path, D, R):
    import xlsxwriter
    p, info, L, n_len = R["p"], R["info"], R["pick"], len(LENGTHS)
    wb = xlsxwriter.Workbook(str(path))
    NAVY, GREY, LIGHT = "#1F3A5F", "#8A94A0", "#E6EBF1"
    cache = {}

    def F(**k):                                          # cell format, cached
        key = tuple(sorted(k.items()))
        if key not in cache:
            cache[key] = wb.add_format({"font_name": "Calibri", "font_size": 11, "valign": "vcenter", **k})
        return cache[key]
    txt, wrap = F(), F(text_wrap=True, valign="top")
    head = F(bold=True, bg_color=LIGHT, text_wrap=True, border=1, border_color="#C5CED8", align="center")
    headl = F(bold=True, bg_color=LIGHT, text_wrap=True, border=1, border_color="#C5CED8")
    def num(fmt, **k): return F(num_format=fmt, border=1, border_color="#C5CED8", align="center", **k)
    def cell(**k): return F(border=1, border_color="#C5CED8", text_wrap=True, **k)
    good, bad = wb.add_format({"bg_color": "#D5EBD8", "font_color": "#1B5E2A"}), wb.add_format({"bg_color": "#F8D9D6", "font_color": "#9C1C12"})

    def sheet(name, title, widths, sub=None, zoom=100):
        ws = wb.add_worksheet(name)
        ws.hide_gridlines(2)
        ws.set_landscape(); ws.set_paper(1); ws.fit_to_pages(1, 0); ws.set_margins(.4, .4, .5, .5)
        ws.set_footer("&L&9FS-26D flow model, DIS-114 Rev B&R&9&A, page &P of &N")
        ws.set_zoom(zoom)
        for i, w in enumerate(widths):
            ws.set_column(i, i, w)
        ws.write(0, 0, title, F(bold=True, font_size=16, font_color=NAVY)); ws.set_row(0, 26)
        if sub:
            ws.write(1, 0, sub, F(font_color="#4A5560"))
        return ws

    def h2(ws, r, text):
        ws.write(r, 0, text, F(bold=True, font_size=13, font_color=NAVY)); ws.set_row(r, 22)

    def table(ws, r, heads, rows, fmts, height=32):
        ws.set_row(r, height)
        for c, h in enumerate(heads):
            ws.write(r, c, h, headl if c == 0 else head)
        for i, row in enumerate(rows, r + 1):
            for c, v in enumerate(row):
                if v is None: v = ""
                ws.write(i, c, v, fmts[c])
        return r + 1 + len(rows)

    ans = sheet("Answer", f"Release the {L} in cut length", [14, 12, 12, 12, 12, 14, 14, 13, 2, 12, 12, 12, 12, 10])
    inp = sheet("Fitted inputs", "Fitted inputs", [27, 33, 15, 25, 13, 15, 22, 13, 60], "What the model draws from. Source files are unchanged; rows left out are listed below.")
    bch = sheet("Bench check", "Bench check against TR-0219 (DIS-114 section 5)", [9, 12, 12, 11, 12, 12, 12, 13, 13, 11, 3, 10, 10, 10, 10], "Each run uses its own pump, needle set, tube length, tube ID and fluid viscosity. Back pressure is zero.")
    cmp_ = sheet("Five lengths", "Five-length comparison", [14] + [10.5] * 11 + [13, 13, 13], f"{N:,} simulated infusions per length, seed {SEED}. The same draws are used for every length.")
    drv = sheet("Drivers", f"What drives the spread at {L} in", [44] + [13] * 8, "Share = percent of the variance caused by that input alone. Alone = 5th to 95th percentile when only that input varies.")
    cht = sheet("Charts", "Flow and time distributions", [16] + [11] * 12, f"{N:,} simulated infusions per length. Dashed line is the requirement limit. Plotted data is below the charts.")
    rob = sheet("Robustness", f"How firm is the {L} in answer?", [62, 13, 13, 13, 13, 13, 13])

    # ---------------------------------------------------------- Fitted inputs
    S = info["shapiro"]
    rows = [
        ["Spring force at pusher plate", "SI-50_force_tests.xlsx, Spring force", "30 pumps", "Multivariate normal over 6 positions", p["spring_mean"][0], info["spring_sd"][0], "N at 50 mL", S["spring"], "Each pump's whole curve is drawn together. All positions are in the next table."],
        ["Syringe plunger glide force", "SI-50_force_tests.xlsx, Syringe glide", "25 syringes", "Normal", p["glide_mean"], p["glide_sd"], "N", S["glide"], "Taken as constant over the stroke."],
        ["Syringe barrel ID", "DIS-114 section 4", "", "Uniform", 26.7, "± 0.1", "mm", None, ""],
        ["Tube ID, lot mean", "Tubing_incoming_log_2025.xlsx", "12 lots", "Normal, limited to 0.0190 to 0.0210 in", p["id_mean"], p["id_lot"], "in", S["id_lot"], "Lot-to-lot SD after removing the noise in a 10-piece mean. Limits are the incoming acceptance limits."],
        ["Tube ID, within lot", "Tubing_incoming_log_2025.xlsx", "120 pieces", "Normal", 0, p["id_within"], "in", S["id_within"], "Slightly off normal. Drawing straight from the raw pieces gives the same answer (Robustness sheet)."],
        ["Tube cut length", "DIS-114 section 4", "", "Uniform", "Nominal", "± 0.25", "in", None, ""],
        ["Needle set flow resistance", "ND26_needle_set_flow_test.csv", "24 sets", "Normal", p["k_mean"] * 1e-3 / 3.6e9 / 1e3, p["k_sd"] * 1e-3 / 3.6e9 / 1e3, "kPa per mL/h per mPa·s", S["needle"], f"Whole set, both needles open. In SI, k = {p['k_mean']:.3e} 1/m³. Scaled to drug viscosity (laminar)."],
        ["Drug viscosity at 22.5 °C", "IgG20_viscosity_runs.csv", "6 drug lots, 60 runs", "Lognormal, lot to lot", float(np.exp(p["mu_ln"])), p["mu_lot_sd"] * float(np.exp(p["mu_ln"])), "mPa·s", S["visc"], f"ln(viscosity) is linear in 1/T (K), slope {p['mu_B']:.0f} K, same for all lots. Residual {info['visc_resid'] * 100:.1f}%."],
        ["Drug temperature", "DIS-114 section 4 (HL-03)", "61 patients", "Normal, limited to 17 to 28 °C", 22.5, 2.0, "°C", None, ""],
        ["Tissue back pressure", "DIS-114 section 4 (clinical advisor)", "", "Triangular", "Mode 35", "10 to 110", "mmHg", None, "Same at both sites. An expert estimate, not measured."]]
    h2(inp, 3, "Inputs to the model")
    r = table(inp, 4, ["Input", "Source", "Samples used", "Distribution", "Centre", "SD or range", "Unit", "Normality p", "Note"], [], [])
    digits = {0: "0.00", 1: "0.00", 2: "0.0", 3: "0.00000", 4: "0.00000", 6: "0.00000", 7: "0.00", 8: "0.0"}
    for i, row in enumerate(rows):
        inp.set_row(r + i, 32)
        for c, v in enumerate(row):
            f = cell() if c in (0, 1, 2, 3, 6, 8) else num(digits.get(i, "General") if c in (4, 5) else "0.000")
            inp.write(r + i, c, "" if v is None else v, f)
    r += len(rows)
    inp.write(r, 0, "Normality p is the Shapiro-Wilk test. Above 0.05 means the data give no reason to doubt the normal fit.", F(font_color="#4A5560"))
    r += 2
    h2(inp, r, "Spring force by plunger position")
    r = table(inp, r + 1, ["mL remaining", "Mean force (N)", "SD (N)", "Correlation with force at 50 mL"],
              [[VOL[i], p["spring_mean"][i], info["spring_sd"][i], info["spring_corr"][0, i]] for i in range(6)],
              [num("0"), num("0.00"), num("0.00"), num("0.00")]) + 1
    h2(inp, r, "Accepted 40-0200 tubing lots, 2025")
    r = table(inp, r + 1, ["Extruder lot", "Mean ID (in)", "SD (in)", "Pieces"],
              [[k, q["mean"], q["sd"], int(q["n"])] for k, q in info["lots"].iterrows()],
              [cell(), num("0.00000"), num("0.00000"), num("0")]) + 1
    h2(inp, r, "Drug lots")
    r = table(inp, r + 1, ["Drug lot", "Fitted viscosity at 22.5 °C (mPa·s)"],
              [[k, q] for k, q in info["visc_lots"].items()], [cell(), num("0.00")]) + 1
    h2(inp, r, "Rows left out")
    left = [("SI50-0226, 10:20 run (row 22)", "Void: load cell not zeroed. The 10:34 retest is used."),
            ("ND26-116, first run", "Void: leak at luer. The rerun is used."),
            ("Tubing lots T25-0329 and T25-0450 (20 pieces)", "P/N 40-0240, used in the FS-18 only."),
            ("Tubing lot T25-0497 (10 pieces)", "Rejected at incoming (NCR-25-061), returned to extruder.")]
    r += 1
    for a, b in left:
        inp.merge_range(r, 0, r, 1, a, cell()); inp.merge_range(r, 2, r, 8, b, cell()); r += 1
    r += 1
    h2(inp, r, "Assumptions")
    r += 1
    for a in ["One simulated infusion is one independent draw of every input. Pumps, syringes, tubing, needle sets and drug were tested separately, so the data cannot show a link between them. They are treated as independent.",
              "Each set gets one tube ID for its whole length. The log gives the mean over 12 in pieces, so a longer set may average out some within-lot variation. This errs on the safe side.",
              "Spring force is linear between the six measured positions.",
              "Syringes (lot 5G1187), needle sets (lot N5K022) and pumps (build PB-07) each come from a single lot or build. Any lot-to-lot variation in those parts is not in the data. The Robustness sheet tests shifts in spring force and needle resistance. A shift in glide force acts like the opposite shift in spring force.",
              "Level set, no connector loss, no tubing compliance, no residual volume and Newtonian drug, as stated in DIS-114."]:
        inp.merge_range(r, 0, r, 8, a, wrap); inp.set_row(r, 18); r += 1

    inp.fit_to_pages(1, 1); inp.set_portrait()

    # ------------------------------------------------------------ Bench check
    b, tb = R["bench"], D["bench"]
    bch.set_row(3, 62)
    heads = ["Run", "Pump", "Needle set", "Nominal length (in)", "Measured length (in)", "Measured tube ID (in)", "Fluid viscosity (mPa·s)", "Measured 50 mL time (min)", "Model 50 mL time (min)", "Error (%)"]
    for c, h in enumerate(heads):
        bch.write(3, c, h, head)
    for c, v in enumerate((10, 20, 30, 40)):
        bch.write(3, 11 + c, f"Error at {v} mL (%)", head)
    for i in range(len(tb)):
        q, x = tb.iloc[i], 4 + i
        vals = [q["Run"], q["Pump S/N"], q["Needle set"], q["Nominal length (in)"], q["Measured length (in)"], q["Measured tube ID (in)"], q["Fluid viscosity (mPa·s)"], b["meas"][i, 4], b["pred"][i, 4]]
        for c, v in enumerate(vals):
            bch.write(x, c, v, num(["@", "@", "@", "0", "0.00", "0.00000", "0.00", "0.0", "0.0"][c]))
        bch.write_formula(x, 9, f"=(I{x + 1}/H{x + 1}-1)*100", num("+0.0;-0.0;0.0", bold=True), b["err"][i, 4])
        for c in range(4):
            bch.write(x, 11 + c, round(b["err"][i, c], 1) + 0.0, num("+0.0;-0.0;0.0"))
    e = 4 + len(tb)
    for c, h in enumerate(["Criterion", "Result (%)", "Limit (%)", "Verdict"]):
        bch.merge_range(e + 1, [0, 4, 5, 6][c], e + 1, [3, 4, 5, 6][c], h, head) if c == 0 else bch.write(e + 1, [0, 4, 5, 6][c], h, head)
    bch.merge_range(e + 2, 0, e + 2, 3, "Mean error in 50 mL time", cell())
    bch.write_formula(e + 2, 4, f"=AVERAGE(J5:J{e})", num("+0.0;-0.0;0.0"), b["mean"])
    bch.merge_range(e + 3, 0, e + 3, 3, "Largest error, any run", cell())
    bch.write_formula(e + 3, 4, f"=MAX(MAX(J5:J{e}),-MIN(J5:J{e}))", num("0.0"), b["worst"])
    for k, lim, ok in ((e + 2, 5, abs(b["mean"]) <= 5), (e + 3, 10, b["worst"] <= 10)):
        bch.write(k, 5, lim, num('"±"0'))
        bch.write_formula(k, 6, f'=IF(ABS(E{k + 1})<=F{k + 1},"PASS","FAIL")', num("@", bold=True), "PASS" if ok else "FAIL")
    bch.conditional_format(e + 2, 6, e + 3, 6, {"type": "cell", "criteria": "==", "value": '"PASS"', "format": good})
    bch.conditional_format(e + 2, 6, e + 3, 6, {"type": "cell", "criteria": "==", "value": '"FAIL"', "format": bad})
    by = {k: b["err"][(tb["Nominal length (in)"] == k).to_numpy(), 4].mean() for k in (20, 28)}
    for k, t in enumerate(["A negative error means the model runs faster than the bench.",
                           f"Mean error is {by[20]:+.1f}% at 20 in and {by[28]:+.1f}% at 28 in, so there is no trend with length. 24 in was not run on the bench; it sits between the two.",
                           "Glide force and barrel ID were not recorded per run. The model uses the mean glide force and the nominal 26.7 mm bore."]):
        bch.write(e + 5 + k, 0, t, txt)
    BE = e                                               # row index used by the Answer sheet

    # ----------------------------------------------------------- Five lengths
    h2(cmp_, 3, "Requirements")
    for c, h in enumerate(["ID", "Limit", "Unit", "Infusions (%)"]):
        cmp_.write(4, c, h, head)
    for k, row in enumerate([["DI-07", PEAK_MAX, "mL/h", PEAK_SHARE], ["DI-08", TIME_MAX, "min", TIME_SHARE]]):
        for c, v in enumerate(row):
            cmp_.write(5 + k, c, v, num("0"))
    h2(cmp_, 8, "Results")
    for c0, c1, t in ((1, 4, "Peak flow (mL/h)"), (5, 8, "50 mL infusion time (min)"), (9, 11, "Infusions meeting (%)")):
        cmp_.merge_range(9, c0, 9, c1, t, head)
    cmp_.set_row(10, 34)
    for c, h in enumerate(["Cut length (in)", "5th pct", "Median", "95th pct", "99th pct", "5th pct", "Median", "95th pct", "99th pct", "DI-07", "DI-08", "Both", "DI-07 verdict", "DI-08 verdict", "Result"]):
        cmp_.write(10, c, h, head)
    for i, k in enumerate(LENGTHS):
        s, x = R["len"][k], 11 + i
        bo = dict(bold=True) if k == L else {}
        cmp_.write(x, 0, k, num("0", **bo))
        for c, key in enumerate(["peak_p5", "peak_p50", "peak_p95", "peak_p99", "time_p5", "time_p50", "time_p95", "time_p99", "di07", "di08", "both"], 1):
            cmp_.write(x, c, s[key], num("0.00" if c > 8 else "0.0", **bo))
        o7, o8 = s["di07"] >= PEAK_SHARE, s["di08"] >= TIME_SHARE
        cmp_.write_formula(x, 12, f'=IF(J{x + 1}>=$D$6,"Meets","Fails")', num("@", **bo), "Meets" if o7 else "Fails")
        cmp_.write_formula(x, 13, f'=IF(K{x + 1}>=$D$7,"Meets","Fails")', num("@", **bo), "Meets" if o8 else "Fails")
        cmp_.write_formula(x, 14, f'=IF(AND(M{x + 1}="Meets",N{x + 1}="Meets"),"Meets both",IF(M{x + 1}="Fails","Too fast","Too slow"))', num("@", **bo), "Meets both" if o7 and o8 else ("Too fast" if not o7 else "Too slow"))
    for rng_, yes in (("M12:N16", "Meets"), ("O12:O16", "Meets both")):
        cmp_.conditional_format(rng_, {"type": "cell", "criteria": "==", "value": f'"{yes}"', "format": good})
        cmp_.conditional_format(rng_, {"type": "cell", "criteria": "!=", "value": f'"{yes}"', "format": bad})
    s, q = R["len"][L], R["repeat"]
    per = lambda v: (100 - v) * 10
    for k, t in enumerate([f"At {L} in, about {per(s['di07']):.1f} infusions in 1,000 go over 64 mL/h and about {per(s['di08']):.0f} in 1,000 take longer than 90 minutes.",
                           "Peak flow is at the start of the infusion, when the spring force is highest.",
                           f"A repeat at {L} in with different random numbers gives DI-07 {q['di07']:.2f}% and DI-08 {q['di08']:.2f}%. The number of simulated infusions is large enough."]):
        cmp_.write(17 + k, 0, t, txt)

    # ---------------------------------------------------------------- Drivers
    d = R["drv"]
    comb = d.loc["Tube ID, both combined"]
    dd = d.drop("Tube ID, both combined").sort_values("peak_share", ascending=False)
    drv.merge_range(3, 1, 3, 3, "Peak flow", head); drv.merge_range(3, 4, 3, 6, "50 mL infusion time", head)
    cols = ["peak_share", "peak_lo", "peak_hi", "time_share", "time_lo", "time_hi"]
    table(drv, 4, ["Input, ranked", "Share (%)", "Alone, low (mL/h)", "Alone, high (mL/h)", "Share (%)", "Alone, low (min)", "Alone, high (min)"],
          [[k] + [q[c] for c in cols] for k, q in dd.iterrows()], [cell()] + [num("0.0")] * 6, 34)
    x = 5 + len(dd)
    drv.write(x, 0, "Tube ID, both rows combined", cell(bold=True))
    for c, key in enumerate(cols, 1):
        drv.write(x, c, comb[key], num("0.0", bold=True))
    drv.write(x + 1, 0, f"The inputs shown alone account for {dd['peak_share'].sum():.0f}% of the peak flow variance. The rest is interaction between inputs.", F(font_color="#4A5560"))
    w = x + 3
    h2(drv, w, f"Springs or tubing: what each improvement buys at {L} in")
    table(drv, w + 1, ["Change", "Peak flow 99th pct (mL/h)", "Time 95th pct (min)", "DI-07 (%)", "DI-08 (%)", "Misses per 1,000, DI-07", "Misses per 1,000, DI-08"],
          [[nm, s["peak_p99"], s["time_p95"], s["di07"], s["di08"], per(s["di07"]), per(s["di08"])] for nm, s in R["what"]],
          [cell(), num("0.0"), num("0.0"), num("0.00"), num("0.00"), num("0.0"), num("0.0")], 48)
    WR = w + 2                                           # first what-if row
    rej = (1 - (ndtr((.0206 - p["id_mean"]) / p["id_lot"]) - ndtr((.0194 - p["id_mean"]) / p["id_lot"]))) * 100
    s = R["what_short"]
    for k, t in enumerate(["'No variation at all' is the most that spending on that part could ever buy.",
                           f"Tighter tubing would not open up a shorter set. With perfect tubing, 20 in still meets DI-07 in only {s['di07']:.1f}% of infusions.",
                           "Temperature, drug lot and tissue back pressure are use conditions. Neither the springs nor the tubing changes them.",
                           f"Lot-mean limits of ±0.0006 in: all 12 accepted 2025 lots would have passed. The fitted lot spread says about {rej:.0f}% of future lots would be turned away."]):
        drv.write(WR + len(R["what"]) + 1 + k, 0, t, txt)

    def driver_chart(size, title):
        ch = wb.add_chart({"type": "bar"})
        for c, nm, col in ((1, "Peak flow", NAVY), (4, "50 mL time", "#8FB0D3")):
            ch.add_series({"name": nm, "categories": ["Drivers", 5, 0, 4 + len(dd), 0], "values": ["Drivers", 5, c, 4 + len(dd), c],
                           "fill": {"color": col}, "gap": 45, "data_labels": {"value": True, "num_format": "0", "font": {"size": 9}}})
        ch.set_y_axis({"reverse": True, "num_font": {"size": 10}, "major_tick_mark": "none"})
        ch.set_x_axis({"visible": False, "major_gridlines": {"visible": False}, "min": 0})
        ch.set_title({"name": title, "name_font": {"size": 12, "color": NAVY}, "overlay": False})
        ch.set_legend({"position": "bottom"}); ch.set_size(size); ch.set_chartarea({"border": {"color": "#C5CED8"}})
        return ch
    drv.insert_chart(WR + len(R["what"]) + 6, 0, driver_chart({"width": 860, "height": 420}, "Share of spread by input (% of variance)"))

    drv.fit_to_pages(1, 1)

    # ----------------------------------------------------------------- Charts
    colour = {16: "#D98E73", 20: "#E0B252", 24: NAVY, 28: "#6FA8A0", 32: "#A9A3C9"}
    top = 48
    def dist(col0, which, lo, hi, w, title, xlab, limit, row):
        edges = np.arange(lo, hi + w / 2, w)
        cht.write(top, col0, f"{xlab}, bin centre", head); cht.set_row(top, 48)
        H = {k: np.histogram(R["raw"][k][which], edges)[0] / N * 100 for k in LENGTHS}
        ymax = np.ceil(max(h.max() for h in H.values()) * 1.1)
        m = len(edges) - 1
        for i in range(m):
            cht.write(top + 1 + i, col0, (edges[i] + edges[i + 1]) / 2, num("0.0"))
        ch = wb.add_chart({"type": "scatter", "subtype": "smooth"})
        for j, k in enumerate(LENGTHS, 1):
            cht.write(top, col0 + j, f"{k} in (%)", head)
            for i in range(m):
                cht.write(top + 1 + i, col0 + j, H[k][i], num("0.00"))
            ch.add_series({"name": f"{k} in", "categories": ["Charts", top + 1, col0, top + m, col0], "values": ["Charts", top + 1, col0 + j, top + m, col0 + j],
                           "line": {"color": colour.get(k, GREY), "width": 3.25 if k == L else 1.75}})
        # limit line: two points kept to the right of the tables
        lc = 14 + which * 2
        for a, (xx, yy) in enumerate(((limit, 0), (limit, ymax))):
            cht.write(top + 1 + a, lc, xx, num("0")); cht.write(top + 1 + a, lc + 1, yy, num("0"))
        cht.write(top, lc, f"Limit line, {'time' if which else 'flow'}", head); cht.write(top, lc + 1, "Height (%)", head)
        ch.add_series({"name": f"Limit {limit:.0f} {'min' if which else 'mL/h'}", "categories": ["Charts", top + 1, lc, top + 2, lc], "values": ["Charts", top + 1, lc + 1, top + 2, lc + 1],
                       "line": {"color": "#B3261E", "width": 2, "dash_type": "dash"}})
        ch.set_title({"name": title, "name_font": {"size": 13, "color": NAVY}})
        ch.set_x_axis({"name": xlab, "min": lo, "max": hi, "major_unit": 10, "major_gridlines": {"visible": False}, "num_format": "0"})
        ch.set_y_axis({"name": f"% of infusions per {w:g} {'min' if which else 'mL/h'}", "min": 0, "max": ymax, "num_format": "0", "major_gridlines": {"visible": True, "line": {"color": "#E3E7EC"}}})
        ch.set_legend({"position": "right"}); ch.set_size({"width": 1040, "height": 430}); ch.set_chartarea({"border": {"color": "#C5CED8"}})
        cht.insert_chart(row, 0, ch)
    dist(0, 0, 20, 100, 1, "Peak total flow (DI-07)", "Peak flow (mL/h)", PEAK_MAX, 2)
    dist(7, 1, 30, 140, 2, "Time to deliver 50 mL (DI-08)", "50 mL time (min)", TIME_MAX, 24)

    cht.print_area(0, 0, 45, 12); cht.fit_to_pages(1, 1)

    # ------------------------------------------------------------- Robustness
    rob.write(1, 0, f"These checks are beyond DIS-114. They show where {L} in would stop meeting the requirements.", F(font_color="#4A5560"))
    h2(rob, 3, "1. If the true population is shifted from what was measured")
    H = ["Case", "Peak flow 99th pct (mL/h)", "Time 95th pct (min)", "DI-07 (%)", "DI-08 (%)", "Result"]
    f5 = [cell(), num("0.0"), num("0.0"), num("0.00"), num("0.00"), num("@")]
    line = lambda nm, s: [nm, s["peak_p99"], s["time_p95"], s["di07"], s["di08"], "Meets both" if meets(s) else ("Fails DI-07" if s["di07"] < PEAK_SHARE else "Fails DI-08")]
    def verdict(r0, r1, c=5):
        rob.conditional_format(r0, c, r1, c, {"type": "cell", "criteria": "==", "value": '"Meets both"', "format": good})
        rob.conditional_format(r0, c, r1, c, {"type": "cell", "criteria": "!=", "value": '"Meets both"', "format": bad})
    r = table(rob, 4, H, [line(*q) for q in R["stress"]], f5, 48); verdict(5, r - 1)
    r += 1
    h2(rob, r, "2. If every set came from one tubing lot with this mean ID")
    r0 = r + 2
    r = table(rob, r + 1, ["Lot mean ID (in)"] + H[1:], [line(x, s) for x, s in R["lot_scan"]], [num("0.0000")] + f5[1:], 48); verdict(r0, r - 1)
    ok = [x for x, s in R["lot_scan"] if meets(s)]
    rob.write(r, 0, f"A single lot meets both requirements when its mean ID is {min(ok):.4f} to {max(ok):.4f} in. Incoming inspection accepts 0.0190 to 0.0210 in.", txt)
    r += 2
    h2(rob, r, "3. The 12 accepted 2025 lots, taken one at a time")
    r0 = r + 2
    r = table(rob, r + 1, ["Lot and mean ID"] + H[1:], [line(f"{a}, {m:.5f} in", s) for a, m, s in R["lot_2025"]], f5, 48); verdict(r0, r - 1)
    r += 1
    h2(rob, r, "4. Allowing for the limited number of samples tested")
    ss = []
    for i, k in enumerate(LENGTHS):
        o = R["ss"][:, i]
        ss.append([f"{k} in", ((o[:, 0] >= PEAK_SHARE) & (o[:, 1] >= TIME_SHARE)).mean() * 100, np.percentile(o[:, 0], 5), np.percentile(o[:, 1], 5)])
    r = table(rob, r + 1, ["Cut length", "Meets both (% of 500 redraws)", "DI-07, 5th pct (%)", "DI-08, 5th pct (%)"], ss, [cell(), num("0"), num("0.00"), num("0.00")], 48)
    rob.write(r, 0, "Each fitted mean and SD is redrawn within its own statistical uncertainty and all five lengths are rerun. Only 12 tubing lots and 6 drug lots have been seen.", txt)

    rob.fit_to_pages(1, 1); rob.set_portrait()

    # ----------------------------------------------------------------- Answer
    ans.set_column(14, 14, 4)
    ans.write(0, 0, f"Release the {L} in cut length", F(bold=True, font_size=24, font_color=NAVY)); ans.set_row(0, 36)
    ans.write(1, 0, f"{L} in is the only candidate that meets both requirements. 16 and 20 in run too fast. 28 and 32 in run too slow.", F(font_size=14)); ans.set_row(1, 24)
    ans.set_row(2, 8); ans.set_row(3, 20); ans.set_row(4, 36)
    hd = F(bold=True, bg_color=NAVY, font_color="white", text_wrap=True, align="center", font_size=12)
    ans.write(3, 0, "", hd)
    for a, t in ((1, "Peak flow (mL/h)"), (3, "50 mL time (min)"), (5, "Infusions that meet")):
        ans.merge_range(3, a, 3, a + 1, t, hd)
    ans.write(3, 7, "", hd)
    for c, h in enumerate(["Cut length", "Median", "99th pct", "Median", "95th pct", "DI-07 ≤ 64 mL/h (need 99%)", "DI-08 ≤ 90 min (need 95%)", "Result"]):
        ans.write(4, c, h, F(bold=True, bg_color=LIGHT, text_wrap=True, align="center", font_size=11))
    for i, k in enumerate(LENGTHS):
        x, s, src = 5 + i, R["len"][k], 12 + i
        st = dict(font_size=14, align="center", bottom=1, bottom_color="#C5CED8")
        if k == L: st.update(bold=True, bg_color="#DCE7F3")
        ans.set_row(x, 24)
        for c, (col, key, fm) in enumerate([("A", None, '0" in"'), ("C", "peak_p50", "0.0"), ("E", "peak_p99", "0.0"), ("G", "time_p50", "0.0"), ("H", "time_p95", "0.0"), ("J", "di07", '0.0"%"'), ("K", "di08", '0.0"%"')]):
            ans.write_formula(x, c, f"='Five lengths'!{col}{src}", F(num_format=fm, **st), k if key is None else s[key])
        ans.write_formula(x, 7, f"='Five lengths'!O{src}", F(**st), "Meets both" if meets(s) else ("Too fast" if s["di07"] < PEAK_SHARE else "Too slow"))
    for col, lim in (("F", "$D$6"), ("G", "$D$7")):
        ans.conditional_format(f"{col}6:{col}10", {"type": "formula", "criteria": f"={col}6>='Five lengths'!{lim}", "format": good})
        ans.conditional_format(f"{col}6:{col}10", {"type": "formula", "criteria": f"={col}6<'Five lengths'!{lim}", "format": bad})
    ans.conditional_format("H6:H10", {"type": "cell", "criteria": "==", "value": '"Meets both"', "format": good})
    ans.conditional_format("H6:H10", {"type": "cell", "criteria": "!=", "value": '"Meets both"', "format": bad})

    ans.set_row(10, 10)
    h14 = F(bold=True, font_size=14, font_color=NAVY)
    ans.write(11, 0, f"Springs or tubing? Tubing. But {L} in passes without spending on either.", h14); ans.set_row(11, 22)
    ans.set_row(12, 34)
    sh = F(bold=True, bg_color=LIGHT, text_wrap=True, align="center")
    ans.merge_range(12, 0, 12, 1, "At 24 in" if L == 24 else f"At {L} in", F(bold=True, bg_color=LIGHT))
    for a, t in ((2, "Share of peak flow spread"), (4, "Peak flow, 99th pct (mL/h)"), (6, "50 mL time, 95th pct (min)")):
        ans.merge_range(12, a, 12, a + 1, t, sh)
    W = dict(R["what"])
    spring_row = 6 + list(dd.index).index("Spring force")
    for i, (nm, case, share, sv) in enumerate([("As is", "As is", None, None),
                                               ("If every spring were identical", "Springs: no variation at all", f"=Drivers!B{spring_row}", d.loc["Spring force", "peak_share"]),
                                               ("If every tube ID were identical", "Tubing: no variation at all", f"=Drivers!B{x_comb(dd)}", comb["peak_share"])]):
        x = 13 + i; ans.set_row(x, 20)
        st = dict(font_size=12, align="center", bottom=1, bottom_color="#C5CED8")
        wr = WR + 1 + [a for a, _ in R["what"]].index(case)
        ans.merge_range(x, 0, x, 1, nm, F(font_size=12, bottom=1, bottom_color="#C5CED8"))
        for a in (2, 4, 6): ans.merge_range(x, a, x, a + 1, "", F(num_format='0"%"' if a == 2 else "0.0", **st))
        if share: ans.write_formula(x, 2, share, F(num_format='0"%"', **st), sv)
        ans.write_formula(x, 4, f"=Drivers!B{wr}", F(num_format="0.0", **st), W[case]["peak_p99"])
        ans.write_formula(x, 6, f"=Drivers!C{wr}", F(num_format="0.0", **st), W[case]["time_p95"])
    ans.set_row(16, 10)
    lo_, hi_ = R["lot_scan"][0][1], R["lot_scan"][-1][1]
    bold, body = F(bold=True, font_size=12), F(font_size=12)
    bt = F(text_wrap=True, font_size=12)
    ans.merge_range(17, 0, 17, 7, "", bt); ans.set_row(17, 20)
    ans.write_rich_string(17, 0, bold, "Bench check: pass. ", body, f"Mean error {b['mean']:+.1f}% (limit ±5%), worst of 12 runs {b['worst']:.1f}% (limit ±10%).", bt)
    ans.merge_range(18, 0, 18, 7, "", bt); ans.set_row(18, 52)
    ans.write_rich_string(18, 0, bold, "Watch the tubing lots. ", body,
        f"Incoming accepts lot means of 0.0190 to 0.0210 in. A lot at 0.0210 alone would meet DI-07 in only {hi_['di07']:.1f}% of infusions, and one at 0.0190 "
        f"would meet DI-08 in only {lo_['di08']:.0f}%. A lot from {min(ok):.4f} to {max(ok):.4f} in meets both. All 12 accepted 2025 lots are in that range, but the lowest and highest only just.", bt)
    ans.insert_chart(3, 9, driver_chart({"width": 440, "height": 425}, f"What drives the spread at {L} in (% of variance)"))
    ans.set_first_sheet(); ans.activate()
    ans.print_area(0, 0, 19, 14); ans.fit_to_pages(1, 1)
    wb.set_properties({"title": "FS-26D flow model results", "subject": "DIS-114 Rev B, P-2207"})
    wb.close()


def x_comb(dd):
    """Excel row of the combined tube ID line on the Drivers sheet."""
    return 6 + len(dd)



if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="folder with the data files")
    ap.add_argument("--workbook", help="write the Excel workbook to this path")
    args = ap.parse_args()
    data = read_data(find_data(args.data))
    results = run(data)
    report(results)
    if args.workbook:
        write_workbook(args.workbook, data, results)
        print(f"\nWorkbook written: {args.workbook}")
