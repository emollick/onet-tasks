"""
run_all.py - fit the model to AGE-0412, check it, predict Builds A, B, C and the recommended configuration.

    python run_all.py [--inputs ../../inputs] [--out results] [--refit]

Without --refit, a saved fit (results/fit.json) is used if there is one, and only the predictions are redone.
"""
import argparse
import json
import time
from dataclasses import replace
from pathlib import Path
import numpy as np

from ageing import NAMES, TRACER, Fit
from cellgas import NU0, residual_peak
from deployment import BUILDS, LAST_WAIT, Housing, simulate

CHI95 = 3.84
IX = {n: i for i, n in enumerate(NAMES)}
SHARED = ["ln pulse Torr.day", "pulse start day", "N2 He, fraction of air"]
t00 = time.time()


def say(*a):
    print(f"[{time.time() - t00:6.0f} s]", *a, flush=True)


# ------------------------------------------------------------------ fit and checks
def profile(F, p0, glass, grid):
    """Refit one glass with the neon diffusivity held at each value of grid (ln mm^2/day at 80 C)."""
    out = []
    own = [n for n in NAMES if n.startswith(glass) or (glass == "BF" and n in SHARED)
           or (glass == "AS" and n.startswith("A-"))]
    k = int(np.argmin(abs(np.array(grid) - p0[IX[f"{glass} lnD_Ne"]])))
    for seq in (range(k, len(grid)), range(k - 1, -1, -1)):
        p = p0.copy()
        for i in seq:
            F.solve(p, fixed={f"{glass} lnD_Ne": grid[i]}, free=own, max_nfev=25)
            p = F.p.copy()
            out.append(dict(lnD=float(grid[i]), cost=F.cost, p=p.tolist(), cov=F.cov.tolist()))
    return sorted(out, key=lambda r: r["lnD"])


def bound(prof, limit):
    """Parameter set at which the profile crosses min + limit on the high-diffusivity side."""
    c = np.array([r["cost"] for r in prof]); m = c.min(); k = int(c.argmin())
    for i in range(k, len(prof) - 1):
        if c[i + 1] > m + limit:
            f = (m + limit - c[i]) / (c[i + 1] - c[i])
            return (1 - f) * np.array(prof[i]["p"]) + f * np.array(prof[i + 1]["p"])
    return np.array(prof[-1]["p"])


def forecast_check(folder, t_cut=62):
    """Fit days 1..t_cut only, then predict the rest.  After t_cut: tracer vented (day 63), oven 2 to nitrogen
    (day 71.4).  The helium content of the nitrogen is not known to this fit and is set to zero."""
    G = Fit(folder, tmax=t_cut)
    G.solve(fixed={"N2 He, fraction of air": 0.0})
    full = Fit(folder)
    res = {}
    for k in full.data:
        t, f, u = full.data[k]
        m = G.gas_shift(k, G.p, t) + G.nu[k][0] + G.nu[k][1] * (t - 56.0)
        late = t > t_cut
        e = (f - m)[late] / NU0 * 1e12
        obs = (f - f[t <= t_cut][-1])[late] / NU0 * 1e12
        res[k] = dict(rms=float(np.sqrt((e ** 2).mean())), end_err=float(e[-5:].mean()), moved=float(obs[-5:].mean()),
                      max_move=float(abs(obs).max()), t=t.tolist(), model=(m / NU0 * 1e12).tolist())
    return res


def run_fits(folder):
    F = Fit(folder).solve()
    say(f"baseline fit: chi2 {F.chi2:.0f} for {F.dof} degrees of freedom")
    s2 = F.s2
    out = dict(p=F.p.tolist(), cov=F.cov.tolist(), cost=F.cost, chi2=F.chi2, dof=F.dof, n=F.n, s2=s2,
               chi_cell={k: F.chi[k] / len(F.data[k][0]) for k in F.chi},
               nu={k: [float(v[0]), float(v[1])] for k, v in F.nu.items()})
    base = F.p.copy()
    prof = {}
    for g, grid in (("BF", [-14, -12, -11, -10.5, -10, -9.75, -9.5, -9.25, -9]),
                    ("AS", [-14, -12, -11, -10.5, -10, -9.5, -9, -8.5, -8, -7.5, -7])):
        prof[g] = profile(F, base, g, grid)
        say(f"neon diffusivity profile {g}:", [(r['lnD'], round(r['cost'] - out['cost'], 1)) for r in prof[g]])
    out["profile"] = prof
    F.solve(np.array(out["p"]), max_nfev=3)
    out["misfit_Hz"] = {k: float(np.sqrt(np.mean((F.norm_resid(k) * F.data[k][2]) ** 2))) for k in F.data}
    out["forecast"] = forecast_check(folder)
    say("forecast check done")
    alt = {}
    for name, kw in {"B-07 and B-08 left out": dict(exclude=("B-07", "B-08")),
                     "day 36 (flag R) left out": dict(flags="SR"),
                     "no channel drift allowed": dict(drift=False),
                     "data to day 102 only": dict(tmax=102),
                     "gas spreading sideways in the glass (3-D)": dict(geometry="3d")}.items():
        G = Fit(folder, **kw)
        fixed = {"N2 He, fraction of air": 0.0} if "B-07" in name else {}
        # neon diffusivities are held at the baseline so that the comparison is like for like
        fixed.update({"BF lnD_Ne": base[IX["BF lnD_Ne"]], "AS lnD_Ne": base[IX["AS lnD_Ne"]]})
        G.solve(base, fixed=fixed, max_nfev=40)
        misfit = {k: float(np.sqrt(np.mean((G.norm_resid(k) * G.data[k][2]) ** 2))) for k in G.data}    # Hz
        p = G.p
        if G.geometry == "3d":
            # The 3-D form cannot follow the tracer cells and would bend the neon terms to try.  Keep its helium
            # terms, and take neon from the other fifteen cells, so that its prediction is a fair one.
            H = Fit(folder, geometry="3d", exclude=TRACER)
            hold = {n: G.p[IX[n]] for n in NAMES if n.startswith("A-") or (n.startswith("AS") and n.endswith("He"))}
            hold.update(fixed)
            start = G.p.copy()
            for n in ("AS lnQ_Ne", "AS E_Q_Ne", "AS E_D_Ne"):
                start[IX[n]] = base[IX[n]]
            p = H.solve(start, fixed=hold, max_nfev=25).p
        alt[name] = dict(misfit_Hz=misfit, p=p.tolist(), chi2=G.chi2, dof=G.dof, geometry=G.geometry,
                         chi_cell={k: G.chi[k] / len(G.data[k][0]) for k in G.chi})
        say(f"alternative '{name}': chi2 {G.chi2:.0f}/{G.dof}")
    out["alternatives"] = alt
    return out


# ------------------------------------------------------------------ predictions
def draws(fit, glass, n, seed=1):
    """Parameter sets consistent with the data: neon diffusivity from its profile, the rest from the
    covariance at that point."""
    rng = np.random.default_rng(seed)
    pr = fit["profile"][glass]
    c = np.array([r["cost"] for r in pr]); x = np.array([r["lnD"] for r in pr])
    w = np.exp(-(c - c.min()) / 2 / fit["s2"]) * np.gradient(x)
    out = []
    for i in rng.choice(len(pr), n, p=w / w.sum()):
        out.append(rng.multivariate_normal(pr[i]["p"], np.array(pr[i]["cov"]), method="svd"))
    return out


def predictions(fit):
    p = np.array(fit["p"])
    R = {}
    tab = []
    for b, B in BUILDS.items():
        for purges in range(4):
            for wait in (1.0, LAST_WAIT[b]):
                for T in (395, 455):
                    for soaks in (1, 3):
                        o = simulate(replace(B, wait=wait, deploy=T, housing=Housing(purges=purges, soaks=soaks)), p)
                        tab.append(dict(build=b, extra_purges=purges, wait=wait, deploy=T, soaks=soaks,
                                        peak=o["peak"], he=o["peak_He"], ne=o["peak_Ne"]))
    R["matrix"] = tab
    # parameter uncertainty (95 %)
    R["band"] = {}
    for b, pu in (("A", 0), ("B", 0), ("C", 0), ("C", 2)):
        for T in (395, 455):
            v = [simulate(replace(BUILDS[b], deploy=T, housing=Housing(purges=pu)), q)["peak"]
                 for q in draws(fit, BUILDS[b].glass, 300)]
            R["band"][f"{b}{pu}_{T}"] = np.percentile(v, [2.5, 50, 97.5]).tolist()
    say("uncertainty bands done")
    # can the housing procedure rescue the borosilicate cell?
    R["no_helium_test"] = {}
    for b in "ABC":
        o = simulate(replace(BUILDS[b], housing=Housing(tracer_he=0.0)), p)
        o2 = simulate(replace(BUILDS[b], deploy=455, housing=Housing(tracer_he=0.0)), p)
        R["no_helium_test"][b] = dict(peak=o["peak"], he=o["peak_He"], ne=o["peak_Ne"], peak_455=o2["peak"])
    # ---- bounding unit for C with two extra cycles.  Tolerances: spread of the 18 AGE-0412 cells.
    hi = bound(fit["profile"]["AS"], CHI95 * fit["s2"])
    lo = np.array(fit["profile"]["AS"][0]["p"])
    R["AS lnD_Ne upper"] = float(hi[IX["AS lnD_Ne"]])
    R["BF lnD_Ne upper"] = float(bound(fit["profile"]["BF"], CHI95 * fit["s2"])[IX["BF lnD_Ne"]])
    thin = dict(L=0.291, depth=0.985)
    sigQ = np.sqrt(np.array(fit["profile"]["AS"][-3]["cov"])[IX["AS lnQ_Ne"], IX["AS lnQ_Ne"]])
    hiQ = hi.copy(); hiQ[IX["AS lnQ_Ne"]] += 2 * sigQ
    loQ = lo.copy(); loQ[IX["AS lnQ_Ne"]] -= 2 * sigQ
    C2 = replace(BUILDS["C"], housing=Housing(purges=2))
    neon = lambda T: replace(C2, deploy=T, fill=77.0, housing=Housing(purges=2, p_evac=40.0, soaks=3), **thin)
    neon1 = lambda T: replace(C2, deploy=T, fill=77.0, housing=Housing(purges=2, soaks=3), **thin)
    helium = lambda T: replace(C2, deploy=T, fill=73.0, wait=15.0,
                               housing=Housing(purges=2, p_evac=60.0, he_extra=0.004), **thin)
    R["bound_steps"] = []
    for label, q, f in (("Best estimate", p, lambda T: replace(C2, deploy=T)),
                        ("Neon diffusivity at its 95 % limit", hi, lambda T: replace(C2, deploy=T)),
                        ("  and neon uptake +2 sigma", hiQ, lambda T: replace(C2, deploy=T)),
                        ("  and 0.291 mm windows, 0.985 mm frame, 77 Torr fill", hiQ,
                         lambda T: replace(C2, deploy=T, fill=77.0, **thin)),
                        ("  and two reworks, so three helium soaks", hiQ, neon1),
                        ("  and evacuation to 40 mbar (least helium left): neon-led bound", hiQ, neon),
                        ("Helium-led bound: evacuation to 60 mbar, 4 mTorr from parts, least neon", loQ, helium)):
        R["bound_steps"].append([label] + [simulate(f(T), q)["peak"] for T in (395, 455)])
    R["bound"] = {str(T): max(s[1 if T == 395 else 2] for s in R["bound_steps"]) for T in (395, 455)}
    R["hiQ"], R["loQ"] = hiQ.tolist(), loQ.tolist()
    # the same bound if gas did spread sideways in the glass (a form the tracer cells reject)
    q3 = np.array(fit["alternatives"]["gas spreading sideways in the glass (3-D)"]["p"])
    for n in NAMES:
        if n.startswith("AS") and n.endswith("Ne"):
            q3[IX[n]] += hiQ[IX[n]] - p[IX[n]]
    R["bound_3d"] = {str(T): simulate(neon(T), q3, geometry="3d")["peak"] for T in (395, 455)}
    for T in range(455, 1000, 5):                                 # how long before 0.50 ms is reached
        if simulate(neon(T), hiQ)["peak"] > 0.5:
            break
    R["bound_days_to_0.5"] = T - 5
    # helium in the final fill at which C reaches 0.50 ms (best estimate), and sensitivities of C+2
    x = np.linspace(0, 0.12, 61)
    for T in (395, 455):
        v = [simulate(replace(C2, deploy=T, housing=Housing(purges=3, he_extra=e)), p)["peak"] for e in x]
        R[f"he_limit_{T}"] = float(np.interp(0.5, v[int(np.argmin(v)):], x[int(np.argmin(v)):]))
    S = {}
    for name, b in {"as recommended": C2,
                    "two reworks (three helium soaks)": replace(C2, housing=Housing(purges=2, soaks=3)),
                    "last unit sealed (15 days wait)": replace(C2, wait=15.0),
                    "no burn-in at all": replace(C2, burn=((0.01, 80.0),)),
                    "only 10 days housed before sync": replace(C2, housed=10.0),
                    "evacuation reaches 60 mbar, not 50": replace(C2, housing=Housing(purges=2, p_evac=60.)),
                    "4 mTorr of helium released by housing parts": replace(C2, housing=Housing(purges=2, he_extra=.004)),
                    "one extra cycle missed": replace(C2, housing=Housing(purges=1)),
                    "three extra cycles": replace(C2, housing=Housing(purges=3)),
                    "Rev B cell (0.50 mm windows)": replace(C2, L=.5, depth=1.4)}.items():
        S[name] = [simulate(replace(b, deploy=T), p)["peak"] for T in (395, 455)]
    R["sensitivity"] = S
    R["alternatives"] = {}
    for name, a in {"baseline": dict(p=fit["p"], geometry="1d"), **fit["alternatives"]}.items():
        R["alternatives"][name] = {
            f"{b}{pu}_{T}": simulate(replace(BUILDS[b], deploy=T, housing=Housing(purges=pu)), np.array(a["p"]),
                                     geometry=a["geometry"])["peak"]
            for b, pu in (("A", 0), ("B", 0), ("C", 0), ("C", 2), ("A", 2)) for T in (395, 455)}
    # daily series
    ser = {}
    for key, b, q in (("A", BUILDS["A"], p), ("B", BUILDS["B"], p), ("C", BUILDS["C"], p), ("C2", C2, p),
                      ("C2_neon_bound", neon(395), hiQ), ("C2_helium_bound", helium(395), loQ)):
        ser[key] = {}
        for T in (395, 455):
            o = simulate(replace(b, deploy=T), q)
            ser[key][str(T)] = {k: np.asarray(o[k]).tolist() for k in ("t", "y_He", "y_Ne", "y", "x_ms", "r_ms")}
    R["series"] = ser
    # what the memo's straight line gives
    t = np.arange(0, 396.0)
    R["memo_line"] = float(abs(residual_peak(t, -0.20e-12 * t)[1]).max())
    R["housing_He_mTorr"] = [1e3 * Housing().he_after_refill(k) for k in range(1, 5)]
    return R


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", default=str(here.parents[1] / "inputs"))
    ap.add_argument("--out", default=str(here / "results"))
    ap.add_argument("--refit", action="store_true")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    f = out / "fit.json"
    if a.refit or not f.exists():
        fit = run_fits(a.inputs)
        f.write_text(json.dumps(fit))
    else:
        fit = json.loads(f.read_text()); say("using saved fit", f)
    R = predictions(fit)
    (out / "predictions.json").write_text(json.dumps(R))
    say("predictions done")
    import outputs
    outputs.figures(a.inputs, fit, R, out)
    outputs.workbook(a.inputs, fit, R, out / "OBN-4_cell_gas_predictions.xlsx")
    say("figures and workbook written to", out)


if __name__ == "__main__":
    main()
