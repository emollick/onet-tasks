"""Vanderkill coupled phosphorus and cost model: fit, stability, slates, sensitivity, workbook and charts.

Run from the folder that holds the twelve input files:
    python /path/to/model/run_all.py                 full run, about 15 minutes on one core
    python /path/to/model/run_all.py --reuse-fit     use the saved posterior draws, skip the MCMC
    python /path/to/model/run_all.py --quick         smaller samples, for checking that it runs
Options: --inputs DIR (default: current folder), --out DIR (default: ./vanderkill_results)
"""
import argparse, os, pickle, sys, time
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vk_data import load_all, YEARS, V, A, A1, A2
from vk_fit import fit, as_params, PN, PRIOR
from vk_model import hindcast, folds, long_run_states, run_constant, gate
from vk_slates import slate, run, Future, cost_line, load_rule, tilford_load, field_factor, ASSUME, FY, FARM_SHARE
import itertools

G30 = ("grant", 2030)
MAIN = [
    slate("A", "No programme"),
    slate("B", "Tilford in service 2030, with grant", til=G30),
    slate("C", "Tilford 2030 with grant, then alum both zones spring 2031", til=G30, alum=[(2031, "both")]),
    slate("D", "Alum both zones spring 2028", alum=[(2028, "both")]),
    slate("E", "Oxygenation from 2029 and full farm programme from 2028", oxy=True, farm="full"),
    slate("F", "Alum both zones spring 2028 and core farm programme from 2028", alum=[(2028, "both")], farm="core"),
    slate("G", "Alum Zone 1 spring 2028, then Tilford 2030 with grant", til=G30, alum=[(2028, "z1")]),
    slate("G-late", "As G, but alum Zone 1 in spring 2031 (Tilford first)", til=G30, alum=[(2031, "z1")]),
    slate("G-slip", "As G, but alum Zone 1 slips to spring 2029", til=G30, alum=[(2029, "z1")]),
    slate("G-Z2", "As G, with Zone 2 instead of Zone 1 in 2028", til=G30, alum=[(2028, "z2")]),
    slate("G+Z2", "As G, plus Zone 2 in spring 2033", til=G30, alum=[(2028, "z1"), (2033, "z2")]),
    slate("G+farm", "As G, plus core farm programme from 2028", til=G30, alum=[(2028, "z1")], farm="core"),
    slate("J", "Tilford 2030 with grant and alum both zones spring 2028", til=G30, alum=[(2028, "both")]),
    slate("H", "Alum both zones 2028, 2036, 2044 and 2052; no Tilford",
          alum=[(y, "both") for y in (2028, 2036, 2044, 2052)]),
    slate("W25", "Wait: call in alum, both zones, after a year above 25 ug/L", react=(25, 2)),
    slate("W30", "Wait: call in alum, both zones, after a year above 30 ug/L", react=(30, 2)),
]


def avg_load(y, rule, D, fut_mgd):
    """Average-year external load at the soils and plant flow of year y: the mean over recorded weather."""
    a = rule["annual"]
    trib = (a.Ltrib / a.soil).mean()
    if y <= 2025:
        return trib * D["soil"]["factor"](y) + (D["t"].loc[int(y)].Ltil.sum())
    ff = field_factor(y, None, ASSUME, D["soil"]["today"])
    return trib * (1 - FARM_SHARE + FARM_SHARE * ff) + tilford_load(y, False, ASSUME, fut_mgd)


def q(x, *qs):
    return [float(np.nanquantile(x, k)) for k in qs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", default="."); ap.add_argument("--out", default="vanderkill_results")
    ap.add_argument("--reuse-fit", action="store_true"); ap.add_argument("--quick", action="store_true")
    o = ap.parse_args(); t0 = time.time()
    os.makedirs(o.out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    say = lambda s: print(f"[{time.time()-t0:5.0f}s] {s}", flush=True)
    D = load_all(o.inputs); say("inputs read")
    R = {"D": D}

    # ---- 1 fit ----
    cache = os.path.join(here, "posterior_draws.csv")
    if o.reuse_fit and os.path.exists(cache):
        c = pd.read_csv(cache); F = dict(draws=c.values, drift=None, acc=None)
        say("posterior draws read from " + cache)
    else:
        kw = dict(steps=300, settle=80, burn=150) if o.quick else {}
        F = fit(D, **kw); say("fitted to 1989-2025")
        if not o.quick:
            pd.DataFrame(F["draws"], columns=PN + ["ln_sigma"]).to_csv(cache, index=False, float_format="%.6g")
    dr = F["draws"]; med = np.median(dr, 0)
    p1 = {k: float(med[i]) for i, k in enumerate(PN)}
    sub = dr[np.random.default_rng(5).choice(len(dr), 2000)]; ps = as_params(sub)
    mod, Mj, P_end, M_end = hindcast(p1, D["t"])
    mods, Mjs, Pe, Me = hindcast(ps, D["t"])
    ob = D["tp_month"]; ix = np.array([(y - 1989) * 12 + m - 1 for y, m in ob.index])
    fm = pd.DataFrame({"observed": ob.values, "model": mod[ix]}, index=ob.index).reset_index()
    fa = fm.groupby("year")[["observed", "model"]].mean()
    fa["model_all_months"] = mod.reshape(-1, 12).mean(1)
    e = np.log(fa.observed / fa.model); annual_sd = float(e.std())
    R.update(post=dr, p1=p1, fm=fm, fa=fa, Mj=Mj, Mjq=np.quantile(Mjs, [.05, .95], axis=1), P_end=float(P_end),
             M_end=float(M_end), Mendq=q(Me, .05, .95), annual_sd=annual_sd, drift=F["drift"], acc=F["acc"])
    R["stats"] = dict(rmse=float(np.sqrt(((fa.observed - fa.model) ** 2).mean())),
                      r2=float(1 - ((fa.observed - fa.model) ** 2).sum() / ((fa.observed - fa.observed.mean()) ** 2).sum()),
                      month_sd=float(np.log(fm.observed / fm.model).std()),
                      expected_annual_sd=float((np.log(fm.observed / fm.model).std() / np.sqrt(fm.groupby("year").size())).mean()))
    say(f"annual RMSE {R['stats']['rmse']:.2f} ug/L, R2 {R['stats']['r2']:.3f}")
    # hold-outs: fit on the early record only, then run on the recorded loads of the later years
    R["hold"] = {}
    for last in (2011, 2015):
        hp = os.path.join(here, f"posterior_draws_to{last}.csv")
        if o.reuse_fit and os.path.exists(hp):
            hd = pd.read_csv(hp).values
        else:
            hd = fit(D, last=last, seed=4, **(dict(steps=300, settle=80, burn=150) if o.quick else dict(steps=700, settle=250, burn=400)))["draws"]
            if not o.quick:
                pd.DataFrame(hd[::4], columns=PN + ["ln_sigma"]).to_csv(hp, index=False, float_format="%.6g")
        hs = as_params(hd[np.random.default_rng(6).choice(len(hd), 1500)])
        hm, hM, _, _ = hindcast(hs, D["t"])
        yy = range(last + 1, 2026)
        ha = np.array([hm[ix[ob.index.get_level_values(0) == y]].mean(0) for y in yy])
        tb = pd.DataFrame({"observed": fa.observed.loc[last + 1:], "median": np.median(ha, 1), "p5": np.quantile(ha, .05, 1), "p95": np.quantile(ha, .95, 1)})
        R["hold"][last] = dict(table=tb, rmse=float(np.sqrt(((tb.observed - tb["median"]) ** 2).mean())), M2024=q(hM[2024 - 1989], .05, .5, .95),
                               m=q(hs["m"], .05, .5, .95), q=q(hs["q"], .05, .5, .95), s=q(hs["s"], .05, .5, .95))
        say(f"fit to {last}, then {last+1}-2025: RMSE {R['hold'][last]['rmse']:.2f} ug/L, m {R['hold'][last]['m']}, q {R['hold'][last]['q']}")

    # ---- 2 loads, costs ----
    rule = load_rule(D["t"], D["soil"]); cost = cost_line(D["costs"])
    R.update(rule=rule, cost=cost)
    N = 2000 if o.quick else 40000
    fut = Future(D, F, rule, cost, n=N, annual_sd=annual_sd)
    Qbar = float(rule["annual"].Q.mean()); R["Qbar"] = Qbar

    # ---- 3 critical load, then and now ----
    rows = []
    for i, y in enumerate(YEARS):
        f1 = folds(Mj[i], p1, Qbar)
        pj = [folds(Mjs[i, j], {k: v[j] for k, v in ps.items()}, Qbar)[0] for j in range(400)]
        rows.append((y, float(Mj[i]), f1[0], *q(pj, .05, .95), f1[1], f1[2], avg_load(y, rule, D, fut),
                     D["t"].loc[y].Ltrib.sum() + D["t"].loc[y].Ltil.sum(), D["t"].loc[y].Q.sum(), np.mean(np.isnan(pj))))
    cols = ["year", "M_july", "critical", "crit_p5", "crit_p95", "P_at_tip", "return_load", "average_year_load", "recorded_load", "flow", "share_no_fold"]
    crit = pd.DataFrame(rows, columns=cols).set_index("year")
    now = folds(float(M_end), p1, Qbar)
    nq = np.array([folds(Me[j], {k: v[j] for k, v in ps.items()}, Qbar) for j in range(1000)])
    ave = avg_load(2025, rule, D, fut)
    R["crit"] = crit
    R["now"] = dict(tip=now[0], P_tip=now[1], ret=now[2], P_ret=now[3], tipq=q(nq[:, 0], .05, .95), retq=q(nq[:, 2], .05, .95),
                    avg=ave, avg_trib=ave - D["t"].loc[2025].Ltil.sum(), tilford=D["t"].loc[2025].Ltil.sum(), P=float(P_end), M=float(M_end),
                    p_over=float(np.mean(nq[:, 0] < ave)))
    R["crit_curve"] = {str(y): dict(M=m) for y, m in ((1989, p1["M0"]), (2025, float(M_end)))}
    say(f"critical load now {now[0]:.0f} kg/yr, 1989 {crit.critical.iloc[0]:.0f}; average-year load {ave:.0f}")
    # whole-system steady states
    lr = []
    for L in range(800, 3001, 50):
        for P, M, st in long_run_states(float(L), p1, Qbar):
            lr.append((L, P, M, "stable" if st else "unstable (cycles)"))
    R["longrun"] = pd.DataFrame(lr, columns=["load", "P", "M", "state"])
    multi = []
    for j in range(200):
        pj = {k: v[j] for k, v in ps.items()}
        g_ = np.linspace(3, 120, 4000); k = pj["r"] * gate(g_, pj["m"], pj["q"])
        Mss = pj["phi"] * pj["s"] * g_ * V / A / 1000 / (pj["b"] + k)
        Lss = (pj["s"] + Qbar / V) * g_ * V - 1000 * k * Mss * A
        multi.append((np.any(np.diff(Lss) < 0), np.interp(35, g_, Lss)))
    R["multi_share"] = float(np.mean([m[0] for m in multi])); R["L35"] = q([m[1] for m in multi], .05, .5, .95)

    # tip and recover: the flows and loads of 2012 repeated in a given year, average years otherwise
    an = rule["annual"]; T = D["t"]
    tr12 = an.Ltrib[2012] / an.soil[2012]
    def replay(pset, P0, M0, ywet, years, grow):
        Ls, Qs = [], []
        for y in range(2026, 2026 + years):
            yy = y if grow else 2025
            L = avg_load(yy, rule, D, fut); Qy = Qbar
            if y == ywet:
                L = L - (an.Ltrib / an.soil).mean() * soilf(yy) + tr12 * soilf(yy); Qy = an.Q[2012]
            Ls.append(L); Qs.append(Qy)
        return run_constant(pset, np.array(Ls), np.array(Qs), P0, M0, years)
    soilf = lambda y: (1 - FARM_SHARE) + FARM_SHARE * field_factor(y, None, ASSUME, D["soil"]["today"])
    tip = {}
    for nm, yw, gr in (("no wet year", 0, False), ("2012 repeated in 2026, loads held at today's", 2026, False),
                       ("2012 repeated in 2030, loads held at today's", 2030, False), ("average years, soils and Village still growing", 0, True)):
        a_, m_ = replay(p1, float(P_end), float(M_end), yw, 41, gr)
        b_, _ = replay({k: v[:500] for k, v in ps.items()}, Pe[:500], Me[:500], yw, 41, gr)
        ab = (b_ > 35)
        tip[nm] = dict(P=a_, M=m_, lo=np.quantile(b_, .05, 1), hi=np.quantile(b_, .95, 1), n_over=int((a_ > 35).sum()),
                       share2=float(np.mean((ab[1:] & ab[:-1]).any(0))), n_q=q(ab.sum(0)[ab.sum(0) > 0] if ab.any() else [0], .05, .5, .95),
                       first=(int(2026 + np.argmax(a_ > 35)) if (a_ > 35).any() else None))
    R["tip"] = tip
    # two readings of an average year, as works-free paths with soils and Village flow still growing
    typ = lambda y: np.exp(rule["coef"][0] + rule["coef"][1] * np.log(Qbar)) * soilf(y) + tilford_load(y, False, ASSUME, fut)
    yy = range(2026, 2067); pth = {}
    for nm, f_ in (("mean of 37 years' loads", lambda y: avg_load(y, rule, D, fut)), ("load in a year of average flow", typ)):
        a_, m_ = run_constant(p1, np.array([f_(y) for y in yy]), np.full(len(yy), Qbar), float(P_end), float(M_end), len(yy))
        b_, _ = run_constant({k: v[:500] for k, v in ps.items()}, np.array([f_(y) for y in yy]), np.full(len(yy), Qbar), Pe[:500], Me[:500], len(yy))
        fy = np.where((b_ > 35).any(0), 2026 + (b_ > 35).argmax(0), 2100)
        tl = [folds(float(m_[i]), p1, Qbar)[0] for i in range(len(yy))]
        past = [y for i, y in enumerate(yy) if f_(y) > tl[i]]
        pth[nm] = dict(load2025=float(f_(2025)), load2066=float(f_(2066)), first=(int(2026 + (a_ > 35).argmax()) if (a_ > 35).any() else None),
                       first_q=q(fy, .05, .5, .95), past=past[0] if past else None)
        say(f"average-year path, {nm}: {pth[nm]}")
    R["path"] = pth
    dec = an.loc[2016:2025]; tot_ = D["t"].groupby("y")[["Ltrib", "Ltil"]].sum().sum(axis=1)
    R["decade"] = dict(flow=float(dec.Q.mean()), load=float(tot_.loc[2016:2025].mean()), flow_all=Qbar)
    # the same storm year against the sediment of earlier dates
    rows = []
    for lab, y in (("1990", 1990), ("2002", 2002), ("2012", 2012), ("2026", 2026)):
        i = y - 1989 - 1
        M0 = float(Mj[i]) if y < 2026 else float(M_end)
        a_, _ = run_constant(p1, np.array([ave - R["now"]["avg_trib"] + tr12, ave, ave]),
                             np.array([an.Q[2012], Qbar, Qbar]), float(P_end), M0, 3)
        rows.append((lab, M0, *a_))
    R["storm_vs_M"] = pd.DataFrame(rows, columns=["sediment of", "M", "P year 1", "P year 2", "P year 3"])
    # smallest single wet year that gives two years above 35 from today's state, then average years
    def two_over(Qw):
        Lw = np.exp(rule["coef"][0] + rule["coef"][1] * np.log(Qw)) + R["now"]["tilford"]
        a_, _ = run_constant(p1, np.array([Lw] + [ave] * 5), np.array([Qw] + [Qbar] * 5), float(P_end), float(M_end), 6)
        return ((a_[1:] > 35) & (a_[:-1] > 35)).any(), Lw
    lo, hi = 30.0, 150.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if two_over(mid)[0] else (mid, hi)
    from scipy.stats import norm, t as tdist
    z = (np.log(hi) - rule["mu"]) / rule["sdq"] / np.sqrt(1 + 1 / rule["n"])
    R["pulse"] = dict(Q=hi, L=float(two_over(hi)[1]), prob=float(tdist.sf(z, rule["n"] - 1)))
    say(f"one-year push {R['pulse']['L']:.0f} kg at {hi:.0f} million m3, chance {R['pulse']['prob']:.3f} a year")

    # ---- 4 slates ----
    res, trace = {}, {}
    for s in MAIN:
        r = run(s, fut, trace=True)
        trace[s["name"]] = dict(order=r["order"], pv=r["pv"], Pq=np.quantile(r["P"], [.05, .5, .95], axis=1),
                                Mm=r["M"].mean(1), Lm=r["L"].mean(1), over=(r["P"] > 35).mean(1))
        if s["name"] == "A":                                        # how long do excursions last with nothing done?
            X = r["P"] > 35; spells, dep = [], []
            for j in range(min(4000, N)):
                i = np.where(X[1:, j] & X[:-1, j])[0]
                if len(i) and i[0] < 20:
                    k = i[0]; run_ = 0
                    while k + run_ < len(FY) and X[k + run_, j]: run_ += 1
                    spells.append(run_); dep.append(k + run_ >= len(FY))
            R["spell"] = dict(q=q(spells, .1, .5, .9), n=len(spells), never=float(np.mean(dep)), mean=float(np.mean(spells)))
        for k in ("order", "P", "M", "L", "pv", "cap", "C"): r.pop(k)
        res[s["name"]] = r
        say(f"{s['name']:7s} P2035 {r['p2035']:.3f}  P2066 {r['p2066']:.3f}  EPV {r['epv']:.1f}  capital 2028-32 {r['cap2832']:.2f}")
    R["res"], R["trace"] = res, trace
    g = trace["G"]["pv"]
    R["paired"] = {k: (float((v["pv"] - g).mean()), float((v["pv"] - g).std() / np.sqrt(N))) for k, v in trace.items()}
    R["cum"] = pd.DataFrame({k: [(v["order"] <= y).mean() for y in range(2027, 2067)] for k, v in trace.items()}, index=range(2027, 2067))

    # ---- 5 sensitivity ----
    nS = 1000 if o.quick else 5000
    base = Future(D, F, rule, cost, n=nS, annual_sd=annual_sd, seed=77)
    sens_s = [s for s in MAIN if s["name"] in ("A", "B", "C", "D", "E", "F", "G", "G-late", "G+Z2", "G+farm", "J", "H")]
    late = lambda s: dict(s, til=("grant", 2032)) if s["til"] else s
    fullp = {"til_grant": ASSUME["til_full"]}
    wx = lambda **k: Future(D, F, rule, cost, n=nS, annual_sd=annual_sd, seed=77, **k)
    cases = [("Base case", base, {}, None),
             ("DAF 30% cheaper", base, {"daf_capital": 58 * .7}, None), ("DAF 40% dearer", base, {"daf_capital": 58 * 1.4}, None),
             ("Real discount rate 3%", base, {"real": .03}, None), ("Real discount rate 7.3% (nominal rate on 2026 dollars)", base, {"real": .073}, None),
             ("Alum binds 70%", base, {"bound_lo": .7, "bound_hi": .7}, None), ("Alum binds 90%", base, {"bound_lo": .9, "bound_hi": .9}, None),
             ("Alum binds 50%", base, {"bound_lo": .5, "bound_hi": .5}, None),
             ("Unbuffered alum permitted ($27/kg)", base, {"product": "base"}, None),
             ("Tilford grant lost, Company pays 14.0", base, fullp, None),
             ("Tilford two years late (2032)", base, {}, late),
             ("Tilford effluent stays at 0.30 mg/L", base, {"til_new_mgl": .30}, None),
             ("Soils stop gaining phosphorus", base, {"surplus_now": 0.0}, None),
             ("Farm buffers cut 40%, not 22%", base, {"buffer_cut": .40}, None),
             ("Flows 10% lower on average", wx(dmu=np.log(.9)), {}, None), ("Flows 10% higher on average", wx(dmu=np.log(1.1)), {}, None),
             ("Flow spread 20% narrower", wx(sdscale=.8), {}, None), ("Flow spread 20% wider", wx(sdscale=1.2), {}, None),
             ("Recorded years redrawn, none wetter than 2012", wx(boot=True), {}, None)]
    S = {}
    for nm, fu, ov, tf in cases:
        S[nm] = {}
        for s in sens_s:
            r = run(tf(s) if tf else s, fu, ov)
            S[nm][s["name"]] = (r["epv"], r["p2035"], r["p2066"], r["cap2832"])
        fit_ = [k for k, v in S[nm].items() if v[3] <= 14.0]
        say(f"{nm}: cheapest within 14.0 = {min(fit_, key=lambda k: S[nm][k][0])}")
    R["sens"] = S
    # split on how close to the edge the fitted draws put us
    cr = np.array([folds(fut.M0[j], {k: v[j] for k, v in fut.p.items()}, Qbar)[0] for j in range(min(N, 6000))])
    lo_, hi_ = np.quantile(cr, [1 / 3, 2 / 3]); n6 = len(cr)
    R["tercile"] = {k: [(float(v["pv"][:n6][m].mean()), float((v["order"][:n6][m] <= 2035).mean())) for m in (cr < lo_, (cr >= lo_) & (cr <= hi_), cr > hi_)]
                    for k, v in trace.items()}
    R["tercile_edges"] = (float(lo_), float(hi_))
    # break-even points (expected cost is linear in each price)
    be = {}
    def daf(r): return r["parts"]["daf_capital"]
    for k in ("A", "B", "D", "F", "H"):
        dX = daf(res[k]) - daf(res["G"]); d0 = res[k]["epv"] - res["G"]["epv"]
        be[f"DAF capital ($M) below which {k} is cheaper than G"] = 58 * (1 - d0 / dX)
    alum_kg = res["G"]["parts"]["alum"]; df28 = (1 + ((1.073 / 1.0235) - 1)) ** -2
    share = (alum_kg - ASSUME["alum_mob"] * df28 * 0.99) / alum_kg
    be["Alum price ($/kg Al) above which B is cheaper than G"] = 44 * (1 + (res["B"]["epv"] - res["G"]["epv"]) / (alum_kg * share))
    tilpv = res["G"]["parts"]["tilford"] / 1.0
    om = ASSUME["til_om"] * sum((1.073 / 1.0235) ** -(y - 2026.) for y in range(2030, 2067))
    be["Tilford contribution ($M) above which H is cheaper than G"] = 7.7 * (1 + (res["H"]["epv"] - res["G"]["epv"]) / (tilpv - om))
    R["breakeven"] = be
    for k, v in be.items(): say(f"{k}: {v:.1f}")

    # ---- 6 screening of combinations ----
    nC = 500 if o.quick else 4000
    fs = Future(D, F, rule, cost, n=nC, annual_sd=annual_sd, seed=99)
    tils = {"none": None, "2030, grant": G30, "2031, no grant": ("full", 2031), "2036, no grant": ("full", 2036)}
    als = {"none": ()}
    for y in (2028, 2029, 2030, 2031):
        for z, zn in (("z1", "Zone 1"), ("z2", "Zone 2"), ("both", "both")):
            als[f"{zn} {y}"] = [(y, z)]
    als.update({"Zone 1 2028, Zone 2 2029": [(2028, "z1"), (2029, "z2")], "Zone 1 2028, Zone 2 2033": [(2028, "z1"), (2033, "z2")],
                "Zone 1 2028, both 2033": [(2028, "z1"), (2033, "both")], "Zone 1 2028, both 2038": [(2028, "z1"), (2038, "both")],
                "both 2028, both 2033": [(2028, "both"), (2033, "both")], "both 2028, both 2036": [(2028, "both"), (2036, "both")],
                "both 2028, 2036, 2044, 2052": [(y, "both") for y in (2028, 2036, 2044, 2052)],
                "both every 6 years from 2028": [(y, "both") for y in range(2028, 2059, 6)]})
    rows = []
    for (tn, t_), (an_, a_), ox, fmn in itertools.product(tils.items(), als.items(), (False, True), (None, "core", "full")):
        r = run(slate("x", til=t_, alum=a_, oxy=ox, farm=fmn), fs)
        rows.append((tn, an_, "from 2029" if ox else "none", fmn or "none", r["epv"], r["p2035"], r["p2066"], r["cap2832"], r["cap3337"]))
    R["screen"] = pd.DataFrame(rows, columns=["Tilford", "Alum", "Oxygenation", "Farm programme", "epv", "p2035", "p2066", "cap2832", "cap3337"]).sort_values("epv")
    ok = R["screen"][(R["screen"].cap2832 <= 14) & (R["screen"].cap3337 <= 16)]
    say(f"{len(rows)} combinations screened, {len(ok)} inside both limits. Cheapest:"); print(ok.head(6).to_string(index=False))

    # ---- 7 alum chemistry ----
    vz1 = A1 * 14 + 3.53 + 1.64; vzb = A * 10 + 7.47 + 3.53 + 1.64
    share1 = D["cores"].share1.mean(); Mp = res["G"]
    kg1 = (Mp["parts"]["alum"] / (df28 * (1 - (trace["G"]["order"] <= 2027).mean())) - .35) * 1e6 / 44
    kgb = (res["D"]["parts"]["alum"] / (df28 * (1 - (trace["D"]["order"] <= 2027).mean())) - .35) * 1e6 / 44
    R["chem"] = dict(alk=D["prof"]["alk"], alk5=D["prof"]["alk_low"], kg1=kg1, kgb=kgb, vz1=vz1, vzb=vzb, conc1=kg1 / 1000 / vz1, concb=kgb / 1000 / vzb,
                     conc1_all=kg1 / 1000 / V, use=150.1 / 26.98)
    R["N"], R["nS"], R["nC"] = N, nS, nC
    with open(os.path.join(o.out, "results.pkl"), "wb") as fh: pickle.dump(R, fh)
    import vk_report
    vk_report.charts(R, o.out); vk_report.workbook(R, os.path.join(o.out, "Vanderkill_results.xlsx"))
    say("workbook and charts written to " + os.path.abspath(o.out))


if __name__ == "__main__":
    main()
