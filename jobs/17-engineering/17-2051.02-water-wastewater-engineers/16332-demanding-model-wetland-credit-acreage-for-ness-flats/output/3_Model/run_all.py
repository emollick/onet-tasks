"""run_all.py - rebuild every number in the report from the raw files.

    python run_all.py calibrate     fit to the 2024-2025 wells and ditch flows          (~4 min)
    python run_all.py verify        solver checks and north-line backwater              (~2 min)
    python run_all.py cases         30-year runs of all layouts, acres and credits      (~12 min)
    python run_all.py gridcheck     requested layout on three grids                     (~12 min)
    python run_all.py sensitivity   one-at-a-time changes                               (~22 min)
    python run_all.py ensemble      parameter sampling for the range on the total       (~50 min)
    python run_all.py report        figures and workbook from the saved results         (~1 min)
    python run_all.py               everything, in that order

Results go to results/.  Times are for one processor core.
"""
import json, os, sys, time
import numpy as np, pandas as pd
import nf_data as D, nf_model as M, nf_calibrate as K, nf_cases as C, nf_verify as V

OUT = os.path.join(D.HERE, "results"); os.makedirs(OUT, exist_ok=True)
f = lambda n: os.path.join(OUT, n)
COARSE = dict(xcap=75.0, ycap=150.0, first=5.0, growth=1.3)     # used where only differences matter
T0 = time.time()
log = lambda *a: print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)
def dump(name, o): json.dump(o, open(f(name), "w"), indent=1, default=lambda v: np.asarray(v).tolist())
def load(name): return json.load(open(f(name)))

# ------------------------------------------------------------------ 1 calibrate
def stats(e):
    return dict(bias=e.mean(), rmse=np.sqrt((e ** 2).mean()), mae=e.abs().mean())

def do_calibrate():
    keep, prof = D.DDF, []
    for v in (0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.08):                     # snowmelt rate: refit everything else at each value
        D.DDF = v; prof.append([v, K.calibrate(verbose=False)["cost"]]); log("snowmelt", *np.round(prof[-1], 3))
    D.DDF = keep; pd.DataFrame(prof, columns=["snowmelt_in_per_degF_day", "misfit"]).to_csv(f("snowmelt_profile.csv"), index=False)
    c = K.calibrate(verbose=False); log("fitted, cost", round(c["cost"], 1))
    F = K.forcing(); H, w = F[5], F[6]; obs = K.observed_depth(H, w)
    def series(par):
        idx, out, Q = K.run_row(par[None], F, c["q"], flows=True)
        return (pd.DataFrame(out[:, :, 0], idx, D.WELLS).reindex(H.index),
                pd.DataFrame(Q[:, :, 0] * K.LEN / 86400, idx, ["A", "B"]))
    sim, Q = series(c["par"]); e = sim - obs
    c24, c25 = K.calibrate(verbose=False, year=2024), K.calibrate(verbose=False, year=2025); log("split sample done")
    e24, e25 = series(c25["par"])[0] - obs, series(c24["par"])[0] - obs      # each year predicted by the other
    fit = pd.DataFrame({k: v for k, v in stats(e).items()})
    for y in (2024, 2025):
        fit[f"bias_{y}"], fit[f"rmse_{y}"] = e.loc[str(y)].mean(), np.sqrt((e.loc[str(y)] ** 2).mean())
    fit["r2"] = [np.corrcoef(sim[c_].values[obs[c_].notna()], obs[c_].dropna())[0, 1] ** 2 for c_ in D.WELLS]
    fit["days"] = obs.notna().sum()
    fit["rmse_2024_predicted_from_2025"] = np.sqrt((e24.loc["2024"] ** 2).mean())
    fit["rmse_2025_predicted_from_2024"] = np.sqrt((e25.loc["2025"] ** 2).mean())
    rows = []
    for y in (2024, 2025):
        a, b = f"{y}-{D.GS_START[0]:02d}-{D.GS_START[1]:02d}", f"{y}-{D.GS_END[0]:02d}-{D.GS_END[1]:02d}"
        for c_ in D.WELLS:
            o = C.year_metrics(obs.loc[a:b, c_].interpolate().values[:, None]); s = C.year_metrics(sim.loc[a:b, c_].values[:, None])
            rows.append([y, c_, o[0][0], s[0][0], o[1][0], s[1][0]])
    pd.DataFrame(rows, columns=["year", "well", "ps1_logged", "ps1_model", "tech_logged", "tech_model"]).to_csv(f("wells_duration_check.csv"), index=False)
    fit.to_csv(f("fit_by_well.csv")); sim.to_csv(f("sim_depth_wells.csv")); obs.to_csv(f("obs_depth_wells.csv"))
    fl = K.observed_flow(); fl.join(Q.reindex(fl.index), rsuffix="_model").to_csv(f("ditch_flow_check.csv"))
    # variants used in the sensitivity table
    raw = obs.copy(); raw.loc[D.T22_SLIP:, "T2-2"] += D.load_heads()[4]
    raw.loc["2025", "T1-3"] -= w.loc["T1-3", "TOC El. 2024-04-16"] - w.loc["T1-3", "TOC El. 2025-04-16"]
    cv = {"calib_2024_only": c24["par"], "calib_2025_only": c25["par"],
          "uncorrected_wells": K.calibrate(verbose=False, H=raw)["par"],
          "heads_only": K.calibrate(verbose=False, use_flow=False)["par"]}
    st = D.load_station(); rg = D.load_heads()[2]; sf = F[4]; tr = D.fit_transects()
    gs = D.check_growing_season(st)
    dump("calibration.json", dict(names=M.PNAMES, par=c["par"], u=c["u"], cov=c["cov"], q=c["q"], surface_sd=c["qsd"], surface_n=c["nq"],
         cost=c["cost"], prior={k: v[0] for k, v in K.PRIOR.items()}, prior_sd={k: v[1] for k, v in K.PRIOR.items()},
         source={k: v[2] for k, v in K.PRIOR.items()}, sd_ln=np.sqrt(np.diag(c["cov"])) * np.array([K.PRIOR[n][1] for n in M.PNAMES]),
         variants=cv, t22_slip=D.load_heads()[4], stage=dict(n=sf["n"], R0=sf["R0"], table=sf["table"].to_dict()),
         ws_lines=D.ws_lines(), transects=tr[0], transects_sd=tr[1], growing_season=[str(g.date())[5:] for g in gs],
         rain_site=float(rg.sum()), rain_station=float(st.precip_in.reindex(rg.index).sum())))
    log("calibration written"); print(fit.round(3).to_string())

def setup():
    cal = load("calibration.json"); F0 = K.forcing(); sf = F0[4]
    st, p, win, eto = K.forcing(site_rain=False)[:4]
    rise = D.rise_index(st.precip_in, sf["n"], sf["R0"])
    return cal, np.array(cal["q"]), sf, win, eto, rise, st.index

# ------------------------------------------------------------------ 2 verify
def do_verify():
    cal = load("calibration.json"); par, q = np.array(cal["par"]), np.array(cal["q"])
    r = dict(steady=V.test_steady(), transient=V.test_transient(), split=V.test_split(par, q)); log(r)
    bank = cal["ws_lines"]["Lateral_B_bank"]; B = []
    for name, crest, y in (("Recommended fill, Sta 22+00", 1272.66, 2200), ("Same fill carried to Sta 26+00", bank[0] + bank[1] * 2600, 2600),
                           ("C-101 plug B-3", 1274.48, 3600), ("C-101 plug B-4", 1276.17, 4900)):
        for Q in (.083, .5, 2.0):
            worst = max(V.backwater(crest, y, Q, n=n)[3] for n in (None, .15, .05)); B.append([name, crest, y, Q, worst])
    r["backwater"] = B; r["lateral_effect"] = V.lateral_effect(par); log(r["lateral_effect"]); dump("verify.json", r)
    for b in B: log(b)

# ------------------------------------------------------------------ 3 cases
CASES = ["existing", "no_project", "plugs", "backfill", "recommended", "plugs_lower", "A_only", "fillB_1800", "fillB_2600", "piped_4000", "piped_4600"]
def do_cases():
    cal, q, sf, win, eto, rise, dates = setup()
    Lr, Le = M.layouts("repaired"), M.layouts("existing")
    lays = [Lr[n] for n in CASES] + [Le[n] for n in ("plugs", "backfill", "recommended")]
    names = CASES + [n + "_JD9today" for n in ("plugs", "backfill", "recommended")]
    par = np.repeat(np.array(cal["par"])[None], len(lays), 0)
    w = D.load_heads()[1]; xw = np.array([w.loc[c, "E"] for c in D.WELLS if c != "T2-3D"], float)
    info = {}
    def keep(m):
        j = np.clip(np.searchsorted(m.x, xw) - 1, 0, m.nx - 2); iy = int(np.argmin(abs(m.y - 2600)))
        info["fx"] = (xw - m.x[j]) / (m.x[j + 1] - m.x[j])
        yo = int(np.argmin(abs(m.y - 5290))); xa, xb = m.ix[0], m.ix[1] + 3
        return [(a, iy) for a in j] + [(a + 1, iy) for a in j] + [(xa, yo), (xb, yo)]
    pools = []
    kp = names.index("plugs")
    m, A, B, G, kd = C.run30(par, lays, q, sf, win, eto, rise, dates, keep=keep, log=lambda y: y % 10 == 0 and log("year", y),
                             hook=lambda t, m: pools.append(np.r_[m.pool[0][:, kp], m.pool[1][:, kp]]))
    nw = len(xw); fx = info["fx"][None, :, None]
    dw = kd[:, :nw] * (1 - fx) + kd[:, nw:2 * nw] * fx
    np.savez_compressed(f("cases.npz"), names=names, x=m.x, y=m.y, ex=m.ex, ey=m.ey, ps1=A.astype(np.float32), tech=B.astype(np.float32),
                        mean=G.mean(0).astype(np.float32), wells=dw.astype(np.float32), offsite=kd[:, 2 * nw:].astype(np.float32), pools=np.array(pools, np.float32))
    summarise(m, names, A, B, G, kd[:, 2 * nw:], dates)

def summarise(m, names, A, B, G, off, dates):
    mp = C.Mapper(m)
    P = [C.kth(A[..., k], C.N_PS1) for k in range(len(names))]; T = C.kth(B[..., 0], C.N_TECH)
    res, by_year = {}, {}
    for k, n in enumerate(names):
        a = C.acres(mp, C.classes(mp, P[0], T, P[k], 0, k)); res[n] = a
        ch = mp.open_channel(k)
        by_year[n] = [float(((mp.fine(A[i, ..., k], k) <= 1) & ~ch).sum() * mp.ac) for i in range(30)]
        log(f"{n:22s}", a.sum(1).round(1), "credits", round(C.credits(a), 1))
    e, t, ch = mp.fine(P[0], 0) <= 1, mp.fine(T, 0) <= 1, mp.open_channel(0)
    ex = [[float((z & (mp.near == j)).sum() * mp.ac) for j in range(3)] for z in ((~e & ~t) | ch, ~e & t & ~ch, e & ~ch)]
    rise_t = []
    z = G.mean(0); g = (dates.month * 100 + dates.day >= 512) & (dates.month * 100 + dates.day <= 930)
    for k, n in enumerate(names):
        dh = z[..., 1] - z[..., k]                      # against no project, JD-9 repaired
        if n.endswith("JD9today"): continue
        row = [n]
        for lo, hi in ((0, 2640), (2640, 5280)):
            sx = (m.x > lo) & (m.x < hi)
            for yy in (5290, 5330, 5380, 5700): row.append(float(dh[sx][:, int(np.argmin(abs(m.y - yy)))].max()))
        row += [float((off[g, 0, 1] - off[g, 0, k]).max()), float((off[g, 1, 1] - off[g, 1, k]).max()),
                float(dh[int(np.argmin(abs(m.x - 5300))), 2:].max()), float(dh[int(np.argmin(abs(m.x + 30))), 2:].max())]
        rise_t.append(row)
    pd.DataFrame(rise_t, columns=["case"] + [f"{s}_{d}ft" for s in ("county", "hayes") for d in (10, 50, 100, 420)] + ["county_max_day", "hayes_max_day", "east_line", "west_line"]).to_csv(f("offsite_rise.csv"), index=False)
    # distance from each ditch at which each test is met, on the well line
    iy = int(np.argmin(abs(m.y - 2600))); reach = {}
    def cross(F, x0, sgn):
        s = [(abs(m.x[i] - x0), F[i, iy]) for i in range(m.nx) if 6 < sgn * (m.x[i] - x0) < 1300]; s.sort()
        for (d1, f1), (d2, f2) in zip(s, s[1:]):
            if f1 > 1 >= f2: return d1 + (f1 - 1) / (f1 - f2) * (d2 - d1)
        return 0.0
    for nm, F in (("ps1", P[0]), ("tech", T)):
        reach[nm] = dict(A=np.mean([cross(F, D.XA, s) for s in (-1, 1)]), B=np.mean([cross(F, D.XB, s) for s in (-1, 1)]))
    for side, lo, hi in (("JD9_west", 400, 900), ("JD9_east", 4900, 5250)):
        i = (m.x > lo) & (m.x < hi)
        for nm, F in (("ps1", P[0]), ("tech", T)):
            v = F[i].mean(0); jj = np.where(v[1:] <= 1)[0][0] + 1
            reach[nm][side] = m.y[jj - 1] + (v[jj - 1] - 1) / (v[jj - 1] - v[jj]) * (m.y[jj] - m.y[jj - 1]) if jj > 1 else 0.0
    dump("acres.json", dict(cases={n: v.round(3) for n, v in res.items()}, existing=ex, by_year=by_year, reach=reach,
                            jd9_lowering=[float(m.jd9_lowering.min()), float(m.jd9_lowering.max())]))
    grids = {n: C.classes(mp, P[0], T, P[names.index(n)], 0, names.index(n)) for n in ("plugs", "backfill", "recommended", "piped_4600")}
    exg = np.where(ch, 4, np.where(e, 3, np.where(t, 2, 1))).astype(np.int8)
    yrs = {f"years_{n}": sum((mp.fine(A[i, ..., names.index(n)], names.index(n)) <= 1).astype(np.int8) for i in range(30)).astype(np.int8)
           for n in ("existing", "plugs", "backfill", "recommended")}
    np.savez_compressed(f("class_grids.npz"), gx=mp.gx, gy=mp.gy, existing=exg, **grids, **yrs)
    log("reach", reach)

# ------------------------------------------------------------------ 4 sensitivity
SHOW = ["existing", "recommended", "plugs", "backfill"]
def batch(sets, cal, q, sf, win, eto, rise, dates, **kw):
    """sets: list of (par, layout dict, xsand).  Returns Mapper inputs per set on the coarse grid."""
    par = np.array([s[0] for s in sets for _ in SHOW]); lays = [s[1][n] for s in sets for n in SHOW]
    xs = np.array([s[2] for s in sets for _ in SHOW])
    m, A, B, _, _ = C.run30(par, lays, q, sf, win, eto, rise, dates, grid=kw.pop("grid", COARSE), xsand=xs, **kw)
    return m, A, B

def score(m, A, B, i, n_ps1=C.N_PS1, n_tech=C.N_TECH, shift=0.0, shift_ex=None, base_jd9=None):
    mp = C.Mapper(m); k0 = i * len(SHOW); C.LIMIT = 1.0 + shift; out = []
    P0, T0_ = C.kth(A[..., k0], n_ps1), C.kth(B[..., k0], n_tech)
    for j in range(1, len(SHOW)):
        a = C.acres(mp, C.classes(mp, P0, T0_, C.kth(A[..., k0 + j], n_ps1), k0, k0 + j)); out.append(a.sum(1))
    C.LIMIT = 1.0
    return np.array(out)                              # (3 layouts, 4 classes)

def do_sensitivity():
    cal, q, sf, win, eto, rise, dates = setup(); p0 = np.array(cal["par"]); Lr, Le = M.layouts("repaired"), M.layouts("existing")
    def ch(**kw):
        p = p0.copy()
        for n, fac in kw.items(): p[M.PNAMES.index(n)] *= fac
        return p
    kall = dict(Kfib=1, Khem=1, Ksap=1, Ksand=1)
    deeper = M.layouts(0.5); deeper["existing"] = Lr["existing"]; today = Le
    basefix = {**Lr, "existing": Lr["no_project"]}
    S = [("Base case, coarse grid", p0, Lr, D.XSAND),
         ("All conductivities +30 %", ch(**{k: 1.3 for k in kall}), Lr, D.XSAND), ("All conductivities -30 %", ch(**{k: .7 for k in kall}), Lr, D.XSAND),
         ("Sand conductivity +30 %", ch(Ksand=1.3), Lr, D.XSAND), ("Sand conductivity -30 %", ch(Ksand=.7), Lr, D.XSAND),
         ("Drainable porosity, all layers, +15 %", ch(Sfib=1.15, Shem=1.15, Ssap=1.15, Ssand=1.15), Lr, D.XSAND),
         ("Drainable porosity, all layers, -15 %", ch(Sfib=.85, Shem=.85, Ssap=.85, Ssand=.85), Lr, D.XSAND),
         ("Evapotranspiration factor +5 %", ch(kc=1.05), Lr, D.XSAND), ("Evapotranspiration factor -5 %", ch(kc=.95), Lr, D.XSAND),
         ("Clay / sand line at E 2420", p0, Lr, 2420.0), ("Clay / sand line at E 2860", p0, Lr, 2860.0),
         ("JD-9 not repaired", p0, today, D.XSAND), ("JD-9 repaired 0.5 ft deeper than 1919 grade", p0, deeper, D.XSAND),
         ("Existing conditions also taken with JD-9 repaired", p0, basefix, D.XSAND),
         ("Fitted to 2024 only", np.array(cal["variants"]["calib_2024_only"]), Lr, D.XSAND), ("Fitted to 2025 only", np.array(cal["variants"]["calib_2025_only"]), Lr, D.XSAND),
         ("Logger and casing corrections not made", np.array(cal["variants"]["uncorrected_wells"]), Lr, D.XSAND),
         ("Fitted to wells without ditch flows", np.array(cal["variants"]["heads_only"]), Lr, D.XSAND)]
    rows = []
    for s in range(0, len(S), 6):
        part = S[s:s + 6]; m, A, B = batch([(x[1], x[2], x[3]) for x in part], cal, q, sf, win, eto, rise, dates)
        for i, x in enumerate(part):
            rows.append((x[0], score(m, A, B, i)))
            if s == 0 and i == 0:
                for nm, kw in (("Peat surface 0.1 ft higher than modeled (water deeper)", dict(shift=-.1)), ("Peat surface 0.1 ft lower than modeled (water shallower)", dict(shift=.1)),
                               ("PS-1 needs 20 of 30 years", dict(n_ps1=20)), ("PS-1 needs 22 of 30 years", dict(n_ps1=22)),
                               ("Technical standard 16 of 30 years (more than half)", dict(n_tech=16))):
                    rows.append((nm, score(m, A, B, 0, **kw)))
        log("sensitivity", s + len(part), "of", len(S))
    d0 = D.DDF
    for v, nm in ((0.06, "Snowmelt 0.06 in per deg F-day"), (0.03, "Snowmelt 0.03 in per deg F-day")):
        D.DDF = v; F = K.forcing(site_rain=False)
        m, A, B = batch([(p0, Lr, D.XSAND)], cal, q, sf, F[2], F[3], rise, dates); rows.append((nm, score(m, A, B, 0)))
    D.DDF = d0
    for ds in (0.2, -0.2):
        s2 = dict(sf); s2["table"] = sf["table"].copy(); s2["table"]["base_ws"] += ds
        m, A, B = batch([(p0, Lr, D.XSAND)], cal, q, s2, win, eto, rise, dates); rows.append((f"Ditch levels 0.2 ft {'higher' if ds > 0 else 'lower'}", score(m, A, B, 0)))
    m, A, B = batch([(p0, Lr, D.XSAND)], cal, q, sf, win, eto, rise, dates, nsub=2); rows.append(("Half-day time step", score(m, A, B, 0)))
    tab = []
    for nm, a in rows:
        r = [nm]
        for j in range(3): r += [a[j, 0], a[j, 1], a[j, 2], a[j, 3], a[j, 0] + .5 * a[j, 1]]
        tab.append(r)
    cols = ["change"] + [f"{n}_{c}" for n in SHOW[1:] for c in ("class1", "class2", "class3", "class4", "credits")]
    df = pd.DataFrame(tab, columns=cols); df.to_csv(f("sensitivity.csv"), index=False)
    print(df[["change", "recommended_class1", "recommended_class2", "recommended_credits", "plugs_credits", "backfill_credits"]].round(1).to_string())

# ------------------------------------------------------------------ grid check
def do_gridcheck():
    cal, q, sf, win, eto, rise, dates = setup(); Lr = M.layouts("repaired"); p = np.array(cal["par"]); rows = []
    for nm, g in (("Coarse grid (sensitivity, ensemble)", COARSE), ("Reported grid", {}), ("Cells about half the reported size", dict(xcap=20.0, ycap=24.0, first=3.0, growth=1.06))):
        m, A, B, _, _ = C.run30(np.array([p, p]), [Lr["existing"], Lr["recommended"]], q, sf, win, eto, rise, dates, grid=g)
        mp = C.Mapper(m); a = C.acres(mp, C.classes(mp, C.kth(A[..., 0], C.N_PS1), C.kth(B[..., 0], C.N_TECH), C.kth(A[..., 1], C.N_PS1), 0, 1))
        rows.append([nm, m.nx, m.ny, *a.sum(1), float(C.credits(a))]); log("grid", rows[-1])
    pd.DataFrame(rows, columns=["grid", "columns", "rows", "class1", "class2", "class3", "class4", "credits"]).to_csv(f("grid_check.csv"), index=False)

# ------------------------------------------------------------------ 5 ensemble
N_ENS, SEED = 60, 22
SPREAD = dict(K_ln=0.20, S_ln=0.08, surface_ft=0.06, melt_ln=0.25)   # section-wide uncertainty one transect per soil cannot resolve
def do_ensemble():
    cal, q, sf, win, eto, rise, dates = setup(); rng = np.random.default_rng(SEED); Lr = M.layouts("repaired")
    U = rng.multivariate_normal(np.array(cal["u"]), np.array(cal["cov"]), N_ENS); par = K.to_par(U)
    kf, sf_ = np.exp(rng.normal(0, SPREAD["K_ln"], N_ENS)), np.exp(rng.normal(0, SPREAD["S_ln"], N_ENS))
    par[:, :4] *= kf[:, None]; par[:, 4:8] *= sf_[:, None]
    shift, xs = rng.normal(0, SPREAD["surface_ft"], N_ENS), D.XSAND + rng.uniform(-220, 220, N_ENS)
    ddf0, melt = D.DDF, np.exp(rng.normal(0, SPREAD["melt_ln"], (N_ENS + 5) // 6))      # one snowmelt rate per group of six runs
    rows = []
    for s in range(0, N_ENS, 6):
        i1 = min(s + 6, N_ENS)
        D.DDF = ddf0 * melt[s // 6]; win, eto = K.forcing(site_rain=False)[2:4]
        m, A, B = batch([(par[i], Lr, xs[i]) for i in range(s, i1)], cal, q, sf, win, eto, rise, dates)
        for i in range(s, i1):
            a = score(m, A, B, i - s, shift=shift[i])
            rows.append([i + 1, *par[i], kf[i], sf_[i], shift[i], xs[i], D.DDF] + [v for j in range(3) for v in (*a[j], a[j, 0] + .5 * a[j, 1])])
        log("ensemble", i1, "of", N_ENS)
        cols = ["run"] + M.PNAMES + ["K_factor", "S_factor", "surface_shift_ft", "sand_line_E", "snowmelt_in_per_degF_day"] + [f"{n}_{c}" for n in SHOW[1:] for c in ("class1", "class2", "class3", "class4", "credits")]
        pd.DataFrame(rows, columns=cols).to_csv(f("ensemble.csv"), index=False)
    df = pd.DataFrame(rows, columns=cols); print(df[[c for c in cols if "_c" in c]].quantile([.05, .1, .5, .9, .95]).round(1).T)

def do_report():
    import nf_output; nf_output.main()

if __name__ == "__main__":
    todo = sys.argv[1:] or ["calibrate", "verify", "cases", "gridcheck", "sensitivity", "ensemble", "report"]
    for t in todo: globals()["do_" + t]()
