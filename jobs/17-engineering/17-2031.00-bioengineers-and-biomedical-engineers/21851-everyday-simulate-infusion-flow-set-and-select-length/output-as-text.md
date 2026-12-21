# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-26D\_flow\_model.py

[Open the file](output/FS-26D_flow_model.py) · Python code, 51 KB

```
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

… (the rest is in the original file)
```

## FS-26D\_flow\_model\_results.xlsx

[Open the file](output/FS-26D_flow_model_results.xlsx) · Excel workbook, 43 KB

**Sheet: Answer**

| Release the 24 in cut length |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 24 in is the only candidate that meets both requirements. 16 and 20 in run too fast. 28 and 32 in run too slow. |   |   |   |   |   |   |   |
|   | Peak flow (mL/h) |   | 50 mL time (min) |   | Infusions that meet |   |   |
| Cut length | Median | 99th pct | Median | 95th pct | DI-07 ≤ 64 mL/h (need 99%) | DI-08 ≤ 90 min (need 95%) | Result |
| 16 | 62.1889 | 80.0676 | 51.2315 | 61.7519 | 60.1155 | 100 | Too fast |
| 20 | 53.0036 | 68.4904 | 60.1067 | 72.6765 | 95.4965 | 99.9795 | Too fast |
| 24 | 46.1811 | 59.8833 | 68.9831 | 83.5987 | 99.8495 | 98.8845 | Meets both |
| 28 | 40.913 | 53.2023 | 77.856 | 94.5368 | 99.9995 | 89.0225 | Too slow |
| 32 | 36.725 | 47.8572 | 86.7322 | 105.487 | 100 | 62.204 | Too slow |
| Springs or tubing? Tubing. But 24 in passes without spending on either. |   |   |   |   |   |   |   |
| At 24 in |   | Share of peak flow spread |   | Peak flow, 99th pct (mL/h) |   | 50 mL time, 95th pct (min) |   |
| As is |   |   |   | 59.8833 |   | 83.5987 |   |
| If every spring were identical |   | 4.3267 |   | 59.5381 |   | 83.1866 |   |
| If every tube ID were identical |   | 34.3554 |   | 57.0436 |   | 80.5318 |   |
| Bench check: pass. Mean error -0.6% (limit ±5%), worst of 12 runs 3.2% (limit ±10%). |   |   |   |   |   |   |   |
| Watch the tubing lots. Incoming accepts lot means of 0.0190 to 0.0210 in. A lot at 0.0210 alone would meet DI-07 in only 96.8% of infusions, and one at 0.0190 would meet DI-08 in only 85%. A lot from 0.0194 to 0.0206 in meets both. All 12 accepted 2025 lots are in that range, but the lowest and … |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Fitted inputs**

| Fitted inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What the model draws from. Source files are unchanged; rows left out are listed below. |   |   |   |   |   |   |   |   |
| Inputs to the model |   |   |   |   |   |   |   |   |
| Input | Source | Samples used | Distribution | Centre | SD or range | Unit | Normality p | Note |
| Spring force at pusher plate | SI-50\_force\_tests.xlsx, Spring force | 30 pumps | Multivariate normal over 6 positions | 56.6367 | 1.1699 | N at 50 mL | 0.7294 | Each pump's whole curve is drawn together. All positions are in the next table. |
| Syringe plunger glide force | SI-50\_force\_tests.xlsx, Syringe glide | 25 syringes | Normal | 4.1004 | 0.6993 | N | 0.3336 | Taken as constant over the stroke. |
| Syringe barrel ID | DIS-114 section 4 |   | Uniform | 26.7 | ± 0.1 | mm |   |   |
| Tube ID, lot mean | Tubing\_incoming\_log\_2025.xlsx | 12 lots | Normal, limited to 0.0190 to 0.0210 in | 0.02 | 0.0004 | in | 0.2162 | Lot-to-lot SD after removing the noise in a 10-piece mean. Limits are the incoming acceptance limits. |
| Tube ID, within lot | Tubing\_incoming\_log\_2025.xlsx | 120 pieces | Normal | 0 | 0.0002 | in | 0.0092 | Slightly off normal. Drawing straight from the raw pieces gives the same answer (Robustness sheet). |
| Tube cut length | DIS-114 section 4 |   | Uniform | Nominal | ± 0.25 | in |   |   |
| Needle set flow resistance | ND26\_needle\_set\_flow\_test.csv | 24 sets | Normal | 0.0305 | 0.0017 | kPa per mL/h per mPa·s | 0.4017 | Whole set, both needles open. In SI, k = 1.099e+14 1/m³. Scaled to drug viscosity (laminar). |
| Drug viscosity at 22.5 °C | IgG20\_viscosity\_runs.csv | 6 drug lots, 60 runs | Lognormal, lot to lot | 14.0058 | 0.5436 | mPa·s | 0.9408 | ln(viscosity) is linear in 1/T (K), slope 3161 K, same for all lots. Residual 0.7%. |
| Drug temperature | DIS-114 section 4 (HL-03) | 61 patients | Normal, limited to 17 to 28 °C | 22.5 | 2 | °C |   |   |
| Tissue back pressure | DIS-114 section 4 (clinical advisor) |   | Triangular | Mode 35 | 10 to 110 | mmHg |   | Same at both sites. An expert estimate, not measured. |
| Normality p is the Shapiro-Wilk test. Above 0.05 means the data give no reason to doubt the normal fit. |   |   |   |   |   |   |   |   |
| Spring force by plunger position |   |   |   |   |   |   |   |   |
| mL remaining | Mean force (N) | SD (N) | Correlation with force at 50 mL |   |   |   |   |   |
| 50 | 56.6367 | 1.1699 | 1 |   |   |   |   |   |
| 40 | 55.7167 | 1.1853 | 0.9883 |   |   |   |   |   |
| 30 | 54.5667 | 1.1198 | 0.9822 |   |   |   |   |   |
| 20 | 53.3967 | 1.1385 | 0.9831 |   |   |   |   |   |
| 10 | 52.1067 | 1.1626 | 0.9708 |   |   |   |   |   |
| 0 | 50.5033 | 1.1333 | 0.9505 |   |   |   |   |   |
| Accepted 40-0200 tubing lots, 2025 |   |   |   |   |   |   |   |   |
| Extruder lot | Mean ID (in) | SD (in) | Pieces |   |   |   |   |   |
| T25-0318 | 0.0206 | 0.0002 | 10 |   |   |   |   |   |
| T25-0341 | 0.0202 | 0.0002 | 10 |   |   |   |   |   |
| T25-0367 | 0.0195 | 0.0002 | 10 |   |   |   |   |   |
| T25-0402 | 0.0198 | 0.0002 | 10 |   |   |   |   |   |
| T25-0419 | 0.02 | 0.0002 | 10 |   |   |   |   |   |
| T25-0455 | 0.0198 | 0.0002 | 10 |   |   |   |   |   |
| T25-0478 | 0.0199 | 0.0002 | 10 |   |   |   |   |   |
| T25-0510 | 0.0194 | 0.0002 | 10 |   |   |   |   |   |
| T25-0533 | 0.0206 | 0.0002 | 10 |   |   |   |   |   |
| T25-0561 | 0.0206 | 0.0002 | 10 |   |   |   |   |   |
| T25-0588 | 0.02 | 0.0002 | 10 |   |   |   |   |   |
| T25-0604 | 0.0197 | 0.0002 | 10 |   |   |   |   |   |
| Drug lots |   |   |   |   |   |   |   |   |
| Drug lot | Fitted viscosity at 22.5 °C (mPa·s) |   |   |   |   |   |   |   |
| IG5-1140 | 13.9939 |   |   |   |   |   |   |   |
| IG5-1162 | 13.2562 |   |   |   |   |   |   |   |
| IG5-1188 | 13.9395 |   |   |   |   |   |   |   |
| IG5-1203 | 13.7362 |   |   |   |   |   |   |   |
| IG5-1219 | 14.8908 |   |   |   |   |   |   |   |
| IG5-1236 | 14.2709 |   |   |   |   |   |   |   |
| Rows left out |   |   |   |   |   |   |   |   |
| SI50-0226, 10:20 run (row 22) |   | Void: load cell not zeroed. The 10:34 retest is used. |   |   |   |   |   |   |
| ND26-116, first run |   | Void: leak at luer. The rerun is used. |   |   |   |   |   |   |
| Tubing lots T25-0329 and T25-0450 (20 pieces) |   | P/N 40-0240, used in the FS-18 only. |   |   |   |   |   |   |
| Tubing lot T25-0497 (10 pieces) |   | Rejected at incoming (NCR-25-061), returned to extruder. |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |   |
| One simulated infusion is one independent draw of every input. Pumps, syringes, tubing, needle sets and drug were tested separately, so the data cannot show a link between them. They are treated as independent. |   |   |   |   |   |   |   |   |
| Each set gets one tube ID for its whole length. The log gives the mean over 12 in pieces, so a longer set may average out some within-lot variation. This errs on the safe side. |   |   |   |   |   |   |   |   |
| Spring force is linear between the six measured positions. |   |   |   |   |   |   |   |   |
| Syringes (lot 5G1187), needle sets (lot N5K022) and pumps (build PB-07) each come from a single lot or build. Any lot-to-lot variation in those parts is not in the data. The Robustness sheet tests shifts in spring force and needle resistance. A shift in glide force acts like the opposite shift in … |   |   |   |   |   |   |   |   |
| Level set, no connector loss, no tubing compliance, no residual volume and Newtonian drug, as stated in DIS-114. |   |   |   |   |   |   |   |   |

**Sheet: Bench check**

| Bench check against TR-0219 (DIS-114 section 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each run uses its own pump, needle set, tube length, tube ID and fluid viscosity. Back pressure is zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Pump | Needle set | Nominal length (in) | Measured length (in) | Measured tube ID (in) | Fluid viscosity (mPa·s) | Measured 50 mL time (min) | Model 50 mL time (min) | Error (%) | Error at 10 mL (%) | Error at 20 mL (%) | Error at 30 mL (%) | Error at 40 mL (%) |
| BV-01 | SI50-0213 | ND26-121 | 20 | 19.96 | 0.0199 | 14 | 55.1 | 55.7916 | 1.2552 | 0.5 | 1 | 1.1 | 1.3 |
| BV-02 | SI50-0227 | ND26-108 | 28 | 28.08 | 0.0201 | 13.79 | 70.5 | 69.5664 | -1.3242 | -1.5 | -1.3 | -1.5 | -1.4 |
| BV-03 | SI50-0222 | ND26-120 | 20 | 20.2 | 0.0203 | 13.84 | 52.4 | 52.0997 | -0.573 | -0.9 | -0.3 | -0.5 | -0.4 |
| BV-04 | SI50-0238 | ND26-124 | 28 | 28.07 | 0.0205 | 14 | 67.3 | 66.0675 | -1.8313 | -2.1 | -1.9 | -1.7 | -1.4 |
| BV-05 | SI50-0221 | ND26-106 | 20 | 19.9 | 0.0198 | 14.15 | 58.8 | 57.8513 | -1.6134 | -1.4 | -1.8 | -1.7 | -1.8 |
| BV-06 | SI50-0216 | ND26-101 | 28 | 28.18 | 0.0199 | 14.26 | 76.4 | 76.9473 | 0.7163 | 0.6 | 1 | 0.5 | 0.9 |
| BV-07 | SI50-0236 | ND26-103 | 20 | 20.06 | 0.0203 | 14.15 | 55.6 | 54.9649 | -1.1422 | -1.4 | -1.1 | -1.2 | -1.1 |
| BV-08 | SI50-0235 | ND26-113 | 28 | 27.96 | 0.02 | 14 | 71.8 | 70.2619 | -2.1422 | -2.4 | -2 | -2.2 | -2 |
| BV-09 | SI50-0217 | ND26-102 | 20 | 20.2 | 0.0198 | 14.1 | 59.3 | 57.4138 | -3.1808 | -2.8 | -3.1 | -3.1 | -3.1 |
| BV-10 | SI50-0229 | ND26-104 | 28 | 27.81 | 0.0199 | 14.26 | 71.4 | 71.8009 | 0.5614 | 0 | 0.4 | 0.5 | 0.7 |
| BV-11 | SI50-0237 | ND26-118 | 20 | 20.01 | 0.0202 | 14.47 | 54.7 | 55.038 | 0.6178 | 0.1 | 0.6 | 0.6 | 0.6 |
| BV-12 | SI50-0241 | ND26-107 | 28 | 28.04 | 0.0201 | 14.52 | 75.7 | 76.5314 | 1.0983 | 1.5 | 1.2 | 1.3 | 1.2 |
| Criterion |   |   |   | Result (%) | Limit (%) | Verdict |   |   |   |   |   |   |   |
| Mean error in 50 mL time |   |   |   | -0.6299 | 5 | PASS |   |   |   |   |   |   |   |
| Largest error, any run |   |   |   | 3.1808 | 10 | PASS |   |   |   |   |   |   |   |
| A negative error means the model runs faster than the bench. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean error is -0.8% at 20 in and -0.5% at 28 in, so there is no trend with length. 24 in was not run on the bench; it sits between the two. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Glide force and barrel ID were not recorded per run. The model uses the mean glide force and the nominal 26.7 mm bore. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Five lengths**

| Five-length comparison |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 200,000 simulated infusions per length, seed 26114. The same draws are used for every length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Limit | Unit | Infusions (%) |   |   |   |   |   |   |   |   |   |   |   |
| DI-07 | 64 | mL/h | 99 |   |   |   |   |   |   |   |   |   |   |   |
| DI-08 | 90 | min | 95 |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Peak flow (mL/h) |   |   |   | 50 mL infusion time (min) |   |   |   | Infusions meeting (%) |   |   |   |   |   |
| Cut length (in) | 5th pct | Median | 95th pct | 99th pct | 5th pct | Median | 95th pct | 99th pct | DI-07 | DI-08 | Both | DI-07 verdict | DI-08 verdict | Result |
| 16 | 51.6785 | 62.1889 | 74.4646 | 80.0676 | 42.7186 | 51.2315 | 61.7519 | 66.6643 | 60.1155 | 100 | 60.1155 | Fails | Meets | Too fast |
| 20 | 43.9159 | 53.0036 | 63.6619 | 68.4904 | 49.9789 | 60.1067 | 72.6765 | 78.5347 | 95.4965 | 99.9795 | 95.476 | Fails | Meets | Too fast |
| 24 | 38.1705 | 46.1811 | 55.5888 | 59.8833 | 57.2306 | 68.9831 | 83.5987 | 90.4588 | 99.8495 | 98.8845 | 98.734 | Meets | Meets | Meets both |
| 28 | 33.7509 | 40.913 | 49.3347 | 53.2023 | 64.4823 | 77.856 | 94.5368 | 102.369 | 99.9995 | 89.0225 | 89.022 | Meets | Fails | Too slow |
| 32 | 30.2472 | 36.725 | 44.3543 | 47.8572 | 71.7135 | 86.7322 | 105.487 | 114.276 | 100 | 62.204 | 62.204 | Meets | Fails | Too slow |
| At 24 in, about 1.5 infusions in 1,000 go over 64 mL/h and about 11 in 1,000 take longer than 90 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak flow is at the start of the infusion, when the spring force is highest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A repeat at 24 in with different random numbers gives DI-07 99.85% and DI-08 98.85%. The number of simulated infusions is large enough. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drivers**

| What drives the spread at 24 in |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Share = percent of the variance caused by that input alone. Alone = 5th to 95th percentile when only that input varies. |   |   |   |   |   |   |
|   | Peak flow |   |   | 50 mL infusion time |   |   |
| Input, ranked | Share (%) | Alone, low (mL/h) | Alone, high (mL/h) | Share (%) | Alone, low (min) | Alone, high (min) |
| Drug temperature | 37.6622 | 41.2874 | 52.2137 | 36.802 | 60.9896 | 77.1299 |
| Tube ID, lot to lot | 25.6548 | 42.0497 | 51.085 | 25.2327 | 62.3371 | 75.7316 |
| Drug lot viscosity | 11.427 | 43.6055 | 49.5496 | 11.0974 | 64.2688 | 73.0296 |
| Tube ID, within lot | 8.6961 | 43.9165 | 49.1212 | 8.583 | 64.8293 | 72.5125 |
| Tissue back pressure | 7.9964 | 43.5192 | 48.4407 | 9.0592 | 65.5733 | 73.491 |
| Spring force | 4.3267 | 44.6573 | 48.3159 | 4.549 | 65.8109 | 71.4223 |
| Syringe glide force | 1.5489 | 45.3922 | 47.5777 | 1.7313 | 66.8358 | 70.262 |
| Needle set resistance | 1.1891 | 45.5477 | 47.4624 | 1.1604 | 67.0951 | 69.9156 |
| Syringe barrel ID | 0.1733 | 46.1511 | 46.8251 | 0.1696 | 68.0062 | 69.0036 |
| Tube cut length | 0.1645 | 46.1522 | 46.8256 | 0.1607 | 68.0076 | 68.9998 |
| Tube ID, both rows combined | 34.3554 | 41.4111 | 51.7789 | 33.8839 | 61.5018 | 76.8995 |
| The inputs shown alone account for 99% of the peak flow variance. The rest is interaction between inputs. |   |   |   |   |   |   |
| Springs or tubing: what each improvement buys at 24 in |   |   |   |   |   |   |
| Change | Peak flow 99th pct (mL/h) | Time 95th pct (min) | DI-07 (%) | DI-08 (%) | Misses per 1,000, DI-07 | Misses per 1,000, DI-08 |
| As is | 59.8833 | 83.5987 | 99.8495 | 98.8845 | 1.505 | 11.155 |
| Springs: pump-to-pump variation halved | 59.6531 | 83.2808 | 99.868 | 99.0185 | 1.32 | 9.815 |
| Springs: no variation at all | 59.5381 | 83.1866 | 99.8715 | 99.054 | 1.285 | 9.46 |
| Tubing: lot-to-lot variation halved | 58.4631 | 81.9744 | 99.947 | 99.4615 | 0.53 | 5.385 |
| Tubing: within-lot variation halved | 59.3515 | 83.0125 | 99.89 | 99.112 | 1.1 | 8.88 |
| Tubing: both halved | 57.8778 | 81.3563 | 99.9695 | 99.6125 | 0.305 | 3.875 |
| Tubing: no variation at all | 57.0436 | 80.5318 | 99.9925 | 99.7865 | 0.075 | 2.135 |
| Tubing: lot-mean limits cut to ±0.0006 in | 59.1236 | 82.7677 | 99.915 | 99.222 | 0.85 | 7.78 |
| 'No variation at all' is the most that spending on that part could ever buy. |   |   |   |   |   |   |
| Tighter tubing would not open up a shorter set. With perfect tubing, 20 in still meets DI-07 in only 98.0% of infusions. |   |   |   |   |   |   |
| Temperature, drug lot and tissue back pressure are use conditions. Neither the springs nor the tubing changes them. |   |   |   |   |   |   |
| Lot-mean limits of ±0.0006 in: all 12 accepted 2025 lots would have passed. The fitted lot spread says about 13% of future lots would be turned away. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Charts**

| Flow and time distributions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 200,000 simulated infusions per length. Dashed line is the requirement limit. Plotted data is below the charts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak flow (mL/h), bin centre | 16 in (%) | 20 in (%) | 24 in (%) | 28 in (%) | 32 in (%) | 50 mL time (min), bin centre | 16 in (%) | 20 in (%) | 24 in (%) | 28 in (%) | 32 in (%) | Limit line, flow | Height (%) | Limit line, time | Height (%) |
| 20.5 | 0 | 0 | 0 | 0 | 0 | 31 | 0 | 0 | 0 | 0 | 0 | 64 | 0 | 90 | 0 |
| 21.5 | 0 | 0 | 0 | 0 | 0 | 33 | 0.0055 | 0 | 0 | 0 | 0 | 64 | 11 | 90 | 16 |
| 22.5 | 0 | 0 | 0 | 0 | 0.001 | 35 | 0.053 | 0 | 0 | 0 | 0 |   |   |   |   |
| 23.5 | 0 | 0 | 0 | 0 | 0.0115 | 37 | 0.2265 | 0 | 0 | 0 | 0 |   |   |   |   |
| 24.5 | 0 | 0 | 0 | 0 | 0.046 | 39 | 0.912 | 0.0065 | 0 | 0 | 0 |   |   |   |   |
| 25.5 | 0 | 0 | 0 | 0.0025 | 0.1075 | 41 | 2.391 | 0.053 | 0 | 0 | 0 |   |   |   |   |
| 26.5 | 0 | 0 | 0 | 0.013 | 0.262 | 43 | 4.972 | 0.162 | 0 | 0 | 0 |   |   |   |   |
| 27.5 | 0 | 0 | 0 | 0.0455 | 0.618 | 45 | 8.3025 | 0.5725 | 0.0105 | 0 | 0 |   |   |   |   |
| 28.5 | 0 | 0 | 0.0005 | 0.0985 | 1.1645 | 47 | 11.287 | 1.4095 | 0.05 | 0 | 0 |   |   |   |   |
| 29.5 | 0 | 0 | 0.0065 | 0.213 | 2.098 | 49 | 13.3985 | 2.834 | 0.1245 | 0.0015 | 0 |   |   |   |   |
| 30.5 | 0 | 0 | 0.018 | 0.4895 | 3.227 | 51 | 13.739 | 4.9495 | 0.4095 | 0.013 | 0 |   |   |   |   |
| 31.5 | 0 | 0 | 0.0525 | 0.87 | 4.6165 | 53 | 12.56 | 7.332 | 0.9105 | 0.0425 | 0 |   |   |   |   |
| 32.5 | 0 | 0 | 0.107 | 1.5475 | 6.1345 | 55 | 10.463 | 9.474 | 1.7795 | 0.103 | 0.0025 |   |   |   |   |
| 33.5 | 0 | 0.0025 | 0.199 | 2.4115 | 7.4355 | 57 | 8.0485 | 11.0205 | 3.111 | 0.3015 | 0.0145 |   |   |   |   |
| 34.5 | 0 | 0.009 | 0.4245 | 3.4185 | 8.4375 | 59 | 5.417 | 11.592 | 4.738 | 0.6375 | 0.0395 |   |   |   |   |
| 35.5 | 0 | 0.023 | 0.7315 | 4.556 | 9.0925 | 61 | 3.58 | 11.255 | 6.5645 | 1.195 | 0.0845 |   |   |   |   |
| 36.5 | 0 | 0.0475 | 1.1885 | 5.898 | 9.2635 | 63 | 2.2275 | 10.025 | 8.1585 | 2.077 | 0.233 |   |   |   |   |
| 37.5 | 0 | 0.097 | 1.8935 | 6.9025 | 8.8805 | 65 | 1.16 | 8.374 | 9.3355 | 3.193 | 0.4735 |   |   |   |   |
| 38.5 | 0 | 0.1665 | 2.616 | 7.645 | 8.1725 | 67 | 0.6585 | 6.744 | 9.9425 | 4.511 | 0.86 |   |   |   |   |
| 39.5 | 0.0015 | 0.312 | 3.5015 | 8.2085 | 7.1595 | 69 | 0.3115 | 4.898 | 9.826 | 5.934 | 1.4465 |   |   |   |   |
| 40.5 | 0.0065 | 0.5575 | 4.463 | 8.4035 | 6.038 | 71 | 0.1515 | 3.395 | 9.357 | 7.135 | 2.2175 |   |   |   |   |
| 41.5 | 0.015 | 0.8165 | 5.499 | 8.102 | 4.8665 | 73 | 0.0755 | 2.3755 | 8.243 | 8.1095 | 3.245 |   |   |   |   |
| 42.5 | 0.028 | 1.2775 | 6.2475 | 7.72 | 3.779 | 75 | 0.0365 | 1.4875 | 7.018 | 8.6365 | 4.2975 |   |   |   |   |
| 43.5 | 0.0525 | 1.865 | 6.8695 | 6.938 | 2.799 | 77 | 0.016 | 0.8635 | 5.7925 | 8.725 | 5.3555 |   |   |   |   |
| 44.5 | 0.096 | 2.4595 | 7.295 | 5.9005 | 1.9525 | 79 | 0.006 | 0.5455 | 4.4045 | 8.495 | 6.3475 |   |   |   |   |
| 45.5 | 0.1555 | 3.1065 | 7.541 | 5.1555 | 1.3955 | 81 | 0.001 | 0.2935 | 3.2645 | 7.8235 | 7.1345 |   |   |   |   |
| 46.5 | 0.2605 | 3.894 | 7.377 | 4.109 | 0.9155 | 83 | 0.0005 | 0.1545 | 2.3655 | 7.0195 | 7.5885 |   |   |   |   |
| 47.5 | 0.436 | 4.757 | 7.092 | 3.2315 | 0.5955 | 85 | 0 | 0.088 | 1.6915 | 6.023 | 7.811 |   |   |   |   |
| 48.5 | 0.6045 | 5.251 | 6.591 | 2.4495 | 0.391 | 87 | 0 | 0.048 | 1.079 | 5.0595 | 7.6825 |   |   |   |   |
| 49.5 | 0.892 | 5.891 | 5.8455 | 1.7725 | 0.2365 | 89 | 0 | 0.027 | 0.7085 | 3.987 | 7.3705 |   |   |   |   |
| 50.5 | 1.2985 | 6.252 | 5.1125 | 1.2995 | 0.1315 | 91 | 0 | 0.0115 | 0.4605 | 3.1125 | 6.7335 |   |   |   |   |
| 51.5 | 1.742 | 6.56 | 4.428 | 0.893 | 0.0775 | 93 | 0 | 0.0065 | 0.2735 | 2.3025 | 6.0255 |   |   |   |   |
| 52.5 | 2.189 | 6.633 | 3.6285 | 0.612 | 0.0395 | 95 | 0 | 0.002 | 0.1535 | 1.779 | 5.306 |   |   |   |   |
| 53.5 | 2.646 | 6.4995 | 2.926 | 0.4075 | 0.025 | 97 | 0 | 0.0005 | 0.095 | 1.284 | 4.4735 |   |   |   |   |
| 54.5 | 3.284 | 6.2765 | 2.2655 | 0.276 | 0.0145 | 99 | 0 | 0 | 0.0585 | 0.847 | 3.663 |   |   |   |   |
| 55.5 | 3.8725 | 5.8695 | 1.727 | 0.167 | 0.01 | 101 | 0 | 0 | 0.0315 | 0.5695 | 2.9425 |   |   |   |   |
| 56.5 | 4.423 | 5.3415 | 1.2915 | 0.1035 | 0.0035 | 103 | 0 | 0 | 0.025 | 0.3995 | 2.268 |   |   |   |   |
| 57.5 | 4.759 | 4.661 | 0.955 | 0.052 | 0.0015 | 105 | 0 | 0 | 0.009 | 0.2605 | 1.789 |   |   |   |   |
| 58.5 | 5.2815 | 4.266 | 0.68 | 0.039 | 0 | 107 | 0 | 0 | 0.0055 | 0.1545 | 1.36 |   |   |   |   |
| 59.5 | 5.4245 | 3.618 | 0.4655 | 0.0205 | 0 | 109 | 0 | 0 | 0.003 | 0.1005 | 0.9975 |   |   |   |   |
| 60.5 | 5.683 | 2.982 | 0.335 | 0.013 | 0 | 111 | 0 | 0 | 0 | 0.0655 | 0.707 |   |   |   |   |
| 61.5 | 5.7755 | 2.4785 | 0.2335 | 0.009 | 0 | 113 | 0 | 0 | 0.0005 | 0.041 | 0.4695 |   |   |   |   |
| 62.5 | 5.6385 | 1.9615 | 0.148 | 0.004 | 0 | 115 | 0 | 0 | 0 | 0.0265 | 0.3665 |   |   |   |   |
| 63.5 | 5.5505 | 1.5645 | 0.094 | 0.002 | 0 | 117 | 0 | 0 | 0 | 0.0175 | 0.237 |   |   |   |   |
| 64.5 | 5.2805 | 1.1925 | 0.058 | 0.0005 | 0 | 119 | 0 | 0 | 0 | 0.008 | 0.154 |   |   |   |   |
| 65.5 | 4.935 | 0.918 | 0.027 | 0 | 0 | 121 | 0 | 0 | 0 | 0.006 | 0.099 |   |   |   |   |
| 66.5 | 4.4695 | 0.699 | 0.029 | 0 | 0 | 123 | 0 | 0 | 0 | 0.0025 | 0.0705 |   |   |   |   |
| 67.5 | 4.0365 | 0.4915 | 0.014 | 0 | 0 | 125 | 0 | 0 | 0 | 0.0005 | 0.0465 |   |   |   |   |
| 68.5 | 3.6525 | 0.367 | 0.0105 | 0 | 0 | 127 | 0 | 0 | 0 | 0.0005 | 0.0315 |   |   |   |   |
| 69.5 | 3.281 | 0.263 | 0.007 | 0 | 0 | 129 | 0 | 0 | 0 | 0 | 0.026 |   |   |   |   |
| 70.5 | 2.713 | 0.2005 | 0.003 | 0 | 0 | 131 | 0 | 0 | 0 | 0 | 0.013 |   |   |   |   |
| 71.5 | 2.313 | 0.1265 | 0.0015 | 0 | 0 | 133 | 0 | 0 | 0 | 0 | 0.0075 |   |   |   |   |
| 72.5 | 1.957 | 0.083 | 0.0005 | 0 | 0 | 135 | 0 | 0 | 0 | 0 | 0.006 |   |   |   |   |
| 73.5 | 1.61 | 0.058 | 0 | 0 | 0 | 137 | 0 | 0 | 0 | 0 | 0.0015 |   |   |   |   |
| 74.5 | 1.2855 | 0.0295 | 0 | 0 | 0 | 139 | 0 | 0 | 0 | 0 | 0.0015 |   |   |   |   |
| 75.5 | 1.035 | 0.025 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |
| 76.5 | 0.784 | 0.0205 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |

… (23 more rows in the original file)

(2 charts on this sheet)

**Sheet: Robustness**

| How firm is the 24 in answer? |   |   |   |   |   |
|---|---|---|---|---|---|
| These checks are beyond DIS-114. They show where 24 in would stop meeting the requirements. |   |   |   |   |   |
| 1. If the true population is shifted from what was measured |   |   |   |   |   |
| Case | Peak flow 99th pct (mL/h) | Time 95th pct (min) | DI-07 (%) | DI-08 (%) | Result |
| As modelled | 59.8833 | 83.5987 | 99.8495 | 98.8845 | Meets both |
| Drawn straight from the test data, no fitted curves | 59.8231 | 83.2313 | 99.8765 | 99.089 | Meets both |
| Flow 5% higher than modelled (edge of bench criterion) | 62.8775 | 79.6179 | 99.361 | 99.6635 | Meets both |
| Flow 5% lower than modelled (edge of bench criterion) | 56.8891 | 87.9987 | 99.97 | 96.727 | Meets both |
| Mean spring force +2 N (only one pilot build tested) | 62.2683 | 79.994 | 99.521 | 99.6345 | Meets both |
| Mean spring force -2 N | 57.513 | 87.5615 | 99.9545 | 97.039 | Meets both |
| Mean needle set resistance -10% (only one needle lot tested) | 61.4237 | 81.8209 | 99.6755 | 99.3215 | Meets both |
| Mean needle set resistance +10% | 58.4317 | 85.3831 | 99.9265 | 98.2555 | Meets both |
| Mean drug temperature 24.5 °C | 63.0926 | 78.0459 | 99.338 | 99.783 | Meets both |
| Mean drug temperature 20.5 °C | 56.0654 | 88.808 | 99.979 | 96.121 | Meets both |
| Back pressure 10 mmHg at every site | 62.9993 | 77.4133 | 99.3615 | 99.8845 | Meets both |
| Back pressure 110 mmHg at every site | 54.0526 | 91.5821 | 99.9975 | 93.1525 | Fails DI-08 |
| Tubing lot means spread evenly over 0.0190 to 0.0210 in | 61.759 | 86.268 | 99.586 | 97.6655 | Meets both |
| 2. If every set came from one tubing lot with this mean ID |   |   |   |   |   |
| Lot mean ID (in) | Peak flow 99th pct (mL/h) | Time 95th pct (min) | DI-07 (%) | DI-08 (%) | Result |
| 0.019 | 49.3031 | 95.794 | 100 | 84.816 | Fails DI-08 |
| 0.0191 | 50.1247 | 94.1695 | 100 | 88.404 | Fails DI-08 |
| 0.0192 | 50.9585 | 92.5945 | 100 | 91.346 | Fails DI-08 |
| 0.0193 | 51.8006 | 91.0546 | 100 | 93.705 | Fails DI-08 |
| 0.0194 | 52.6515 | 89.5554 | 100 | 95.4665 | Meets both |
| 0.0195 | 53.4942 | 88.0922 | 99.9995 | 96.804 | Meets both |
| 0.0196 | 54.3505 | 86.6714 | 99.999 | 97.8295 | Meets both |
| 0.0197 | 55.2116 | 85.2806 | 99.9975 | 98.5465 | Meets both |
| 0.0198 | 56.0679 | 83.9278 | 99.994 | 99.053 | Meets both |
| 0.0199 | 56.9429 | 82.6094 | 99.988 | 99.3945 | Meets both |
| 0.02 | 57.8204 | 81.3246 | 99.9795 | 99.615 | Meets both |
| 0.0201 | 58.7032 | 80.0717 | 99.9525 | 99.7645 | Meets both |
| 0.0202 | 59.5969 | 78.8487 | 99.915 | 99.857 | Meets both |
| 0.0203 | 60.4914 | 77.6665 | 99.8505 | 99.918 | Meets both |
| 0.0204 | 61.3814 | 76.5095 | 99.7405 | 99.957 | Meets both |
| 0.0205 | 62.2846 | 75.3782 | 99.555 | 99.976 | Meets both |
| 0.0206 | 63.1886 | 74.2691 | 99.304 | 99.9875 | Meets both |
| 0.0207 | 64.0988 | 73.1933 | 98.949 | 99.993 | Fails DI-07 |
| 0.0208 | 65.0202 | 72.1363 | 98.421 | 99.996 | Fails DI-07 |
| 0.0209 | 65.9446 | 71.1106 | 97.735 | 99.998 | Fails DI-07 |
| 0.021 | 66.8646 | 70.1019 | 96.771 | 99.999 | Fails DI-07 |
| A single lot meets both requirements when its mean ID is 0.0194 to 0.0206 in. Incoming inspection accepts 0.0190 to 0.0210 in. |   |   |   |   |   |
| 3. The 12 accepted 2025 lots, taken one at a time |   |   |   |   |   |
| Lot and mean ID | Peak flow 99th pct (mL/h) | Time 95th pct (min) | DI-07 (%) | DI-08 (%) | Result |
| T25-0318, 0.02059 in | 63.0982 | 74.3797 | 99.3305 | 99.987 | Meets both |
| T25-0341, 0.02015 in | 59.1877 | 79.4087 | 99.932 | 99.822 | Meets both |
| T25-0367, 0.01953 in | 53.716 | 87.7176 | 99.9995 | 97.088 | Meets both |
| T25-0402, 0.01977 in | 55.8298 | 84.302 | 99.9955 | 98.9215 | Meets both |
| T25-0419, 0.02001 in | 57.8833 | 81.236 | 99.9785 | 99.626 | Meets both |
| T25-0455, 0.01979 in | 55.9665 | 84.0878 | 99.9955 | 98.9985 | Meets both |
| T25-0478, 0.01990 in | 56.9069 | 82.6616 | 99.9885 | 99.385 | Meets both |
| T25-0510, 0.01945 in | 53.0378 | 88.8733 | 99.9995 | 96.1445 | Meets both |
| T25-0533, 0.02055 in | 62.757 | 74.8003 | 99.4365 | 99.984 | Meets both |
| T25-0561, 0.02059 in | 63.0982 | 74.3797 | 99.3305 | 99.987 | Meets both |
| T25-0588, 0.01999 in | 57.7041 | 81.4893 | 99.9795 | 99.5865 | Meets both |
| T25-0604, 0.01969 in | 55.1528 | 85.3773 | 99.9975 | 98.502 | Meets both |
| 4. Allowing for the limited number of samples tested |   |   |   |   |   |
| Cut length | Meets both (% of 500 redraws) | DI-07, 5th pct (%) | DI-08, 5th pct (%) |   |   |
| 16 in | 0 | 44.1183 | 100 |   |   |
| 20 in | 0 | 88.7973 | 99.8548 |   |   |
| 24 in | 93 | 98.9688 | 96.7925 |   |   |

… (3 more rows in the original file)
