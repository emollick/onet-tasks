"""
Reproduces every model number quoted in the memorandum of 20 May 2026.
Run:  python memo_numbers.py    (about 45 minutes; writes memo_numbers.json)
"""
import json
import numpy as np
import calibrate as C
import dryer_model as dm
from dryer_model import Case, simulate, simulate_many
from optimise import optimise, Limits
from trials import load

BEST = dm.load_calibration()
REC_AIR, REC_EXH = [59, 78, 82, 99, 99], [2750, 1950, 1200, 1000, 1000]
DRAFT_AIR, DRAFT_EXH = [45, 60, 80, 95, 95], [1900, 1600, 1500, 1450, 1400]
WET, NOM = dict(dry_gsm=26.2, solids=.31), dict(dry_gsm=25.0, solids=.32)
OUT = {}


def brief(o):
    c = o["case"]
    return dict(speed=c.speed, air=c.air_C, exh=c.exh_acfm, residual=o["residual_mg"],
                blister=o["blister"], blister_z=o["blister_by_zone"], lfl=o["lfl_pct"],
                web_max=o["web_max_C"], web_exit=o["web_exit_C"], scfm=o["exh_scfm_total"],
                scfm_z=o["exh_scfm"], mek=o["mek_exit_gsm"])


def put(k, v):
    OUT[k] = v
    with open("memo_numbers.json", "w") as f:
        json.dump(OUT, f, indent=1, default=float)
    print(k, "done", flush=True)


def validation():
    tr = load()
    free = [t for t in tr if not t["blister"]]

    def stats(cal):
        o = simulate_many([t["case"] for t in tr], cal)
        r = {t["run"]: a["residual_mg"] / t["res"] for a, t in zip(o, tr)}
        ln = np.log([r[t["run"]] for t in free])
        ir = np.concatenate([np.r_[np.array(a["portA"]) - t["irA"], np.array(a["portB"]) - t["irB"]]
                             for a, t in zip(o, tr)])
        lf = np.concatenate([np.array(a["lfl_pct"][:3]) - t["lfl"] for a, t in zip(o, tr)])
        return dict(ratio=r, res_rms_pct=100 * np.sqrt(np.mean(ln ** 2)),
                    ir_rms=np.sqrt(np.mean(ir ** 2)), ir_max=abs(ir).max(),
                    lfl_rms=np.sqrt(np.mean(lf ** 2)), lfl_max=abs(lf).max(), cal=cal,
                    blister={t["run"]: a["blister"] for a, t in zip(o, tr)},
                    residual={t["run"]: [a["residual_mg"], t["res"], t["res_max"]] for a, t in zip(o, tr)})
    put("fit", stats(BEST))
    put("as_supplied", stats(dict(BEST, f_h=1.0, f_k=1.0, lnD60=0.0, EcR=0.0)))
    light = [t for t in tr if t["case"].dry_gsm < 17]
    x, *_ = C.fit(light)
    put("fitted_to_light_coats_only", stats(C.cal_of(x)))
    T = C.SORPTION[:, 0] + 273.15
    y = -C.sorption_resid(dict(lnD60=0.0, EcR=0.0))
    b = np.linalg.lstsq(np.c_[np.ones(15), -(1 / T - 1 / 333.15)], y, rcond=None)[0]
    put("sorption_trend_only", stats(dict(BEST, lnD60=float(b[0]), EcR=float(b[1]))))


def pf2240():
    mk = lambda kw, v, t, q, **k: Case(speed=v, air_C=t, exh_acfm=q, **kw, **k)
    put("draft36_nominal", brief(simulate(mk(NOM, 36, DRAFT_AIR, DRAFT_EXH))))
    put("draft36_wet", brief(simulate(mk(WET, 36, DRAFT_AIR, DRAFT_EXH))))
    for v in (24, 25, 36):
        for n, kw in (("nominal", NOM), ("wet", WET), ("thin_dry", dict(dry_gsm=23.8, solids=.33)),
                      ("heavy_dry", dict(dry_gsm=26.2, solids=.33)), ("thin_wet", dict(dry_gsm=23.8, solids=.31))):
            put(f"rec{v}_{n}", brief(simulate(mk(kw, v, REC_AIR, REC_EXH))))
    # CAR-26-014: fans of Zones 4 and 5 at 150% and at the 136% that 125 hp can drive
    for f in (150.0, 100 * 2.5 ** (1 / 3)):
        fan = [100, 100, 100, f, f]
        put(f"car{f:.0f}_draft36", brief(simulate(mk(NOM, 36, DRAFT_AIR, DRAFT_EXH, fan_pct=fan))))
        put(f"car{f:.0f}_rec24_wet", brief(simulate(mk(WET, 24, REC_AIR, REC_EXH, fan_pct=fan))))


def speeds():
    B = Limits()
    L = lambda **k: Limits(**{**B.__dict__, **k})
    W = Case(speed=24, air_C=[57, 76, 82, 97, 98], exh_acfm=[2700, 1900, 1300, 1000, 1000], **WET)
    N = W.but(**NOM)
    lit = dict(residual_mg=250, blister=1.0, web_C=100, air_max_C=[60.0] + [130.0] * 4,
               lfl_pct=[40, 40, 40, 25, 25])

    def go(k, c, l):
        r = None                      # two starts; keep the better
        for s in (c, c.but(speed=c.speed - 2, air_C=[a - 3 for a in c.air_C]),
                  c.but(speed=c.speed + 2, air_C=[a + 3 for a in c.air_C])):
            a, o = optimise(s, l)
            if a and (r is None or a.speed > r["case"].speed):
                r = o
        put("opt_" + k, brief(r) if r else None)
        print("    ", round(r["case"].speed, 2) if r else None)
        return r
    go("wet_design", W, B)
    go("nominal_design", N, B)
    go("wet_literal", W, L(**lit))
    go("nominal_literal", N, L(**lit))
    # which limits set the speed: relax one at a time (wet corner, design limits)
    go("relax_residual_x1.2", W, L(residual_mg=270))
    go("relax_blister_1.0", W, L(blister=1.0))
    go("relax_web_104", W, L(web_C=104))
    go("relax_zone1_64", W, L(air_max_C=[64.0] + [130.0] * 4))
    go("relax_exhaust_11500", W.but(exh_acfm=[3200, 2400, 1600, 1300, 1300]), L(exh_total_scfm=11500))
    go("relax_lfl_45", W, L(lfl_pct=[45, 45, 45, 30, 30]))
    go("car_150", W.but(fan_pct=[100, 100, 100, 150, 150]), B)
    go("car_136", W.but(fan_pct=[100, 100, 100, 135.7, 135.7]), B)
    for E in (5500, 6000, 7000):
        go(f"curve_5z_wet_{E}", W.but(speed=min(24, E / 260), exh_acfm=[q * min(1, E / 6300) for q in W.exh_acfm]), L(exh_total_scfm=E))
    for g, x in ((25.5, .315), (25.25, .3175)):      # tighter in-house control
        go(f"tight_{g}_5z", W.but(dry_gsm=g, solids=x), B)
    go("5z_nominal_11500", N.but(exh_acfm=[3200, 2400, 1600, 1300, 1300]), L(exh_total_scfm=11500))


# start points for six zones: air C, exhaust acfm. With little exhaust the best recipe has a cool
# front that spreads the solvent over more zones; with enough exhaust it has a hot front.
SIX = [([58, 32, 45, 60, 96, 99], [2841, 1110, 950, 950, 950, 950]),
       ([32, 46, 44, 58, 96, 99], [2255, 1509, 950, 950, 950, 950]),
       ([59, 79, 65, 77, 99, 99], [3091, 2189, 1148, 950, 950, 950]),
       ([59, 79, 79, 87, 99, 99], [3150, 2220, 1450, 1090, 950, 1040]),
       ([55, 75, 76, 84, 95, 95], [2730, 1880, 1365, 950, 950, 950])]


def six_zone():
    """Highest speed with a sixth zone, and the least exhaust that allows 36 m/min."""
    def go(k, kw, v, E, ft=40.0, lfl=None, min_at=None):
        lim = Limits(exh_total_scfm=E)
        if lfl:
            lim.lfl_pct = lfl
        r = None
        for T, q in (SIX[:3] if E < 7500 else SIX[2:]):
            c = Case(speed=v, air_C=[float(a) for a in T], exh_acfm=[float(a) for a in q],
                     zone_ft=dm.ZONE_FT + [ft], h_mfr=dm.H_MFR + [16.2], **kw)
            a, o = optimise(c, lim, min_exhaust_at=min_at)
            better = lambda o, r: (o["exh_scfm_total"] < r["exh_scfm_total"] if min_at
                                   else o["case"].speed > r["case"].speed)
            if a and (r is None or better(o, r)):
                r = o
        a, o = optimise(r["case"], lim, min_exhaust_at=min_at)      # restart from the best
        if a and better(o, r):
            r = o
        put("opt_" + k, brief(r) if r else None)
        print("    ", round(r["case"].speed, 2) if r else None, round(r["exh_scfm_total"]) if r else None)
    for E, v in ((6000, 24), (6500, 27), (7000, 29), (7500, 31), (8000, 32), (9000, 32)):
        go(f"6z40_wet_{E}", WET, v, E)
        go(f"6z40_nominal_{E}", NOM, v + 3, E)
    for n, kw, v in (("wet", WET, 28), ("nominal", NOM, 31)):
        go(f"6z30_{n}_8000", kw, v + 2, 8000, ft=30.0)
        go(f"6z40_{n}_6500_analysers_z4z5", kw, v, 6500, lfl=[39.5] * 5 + [25.0])
    go("6z40_25.4_8500", dict(dry_gsm=25.4, solids=.316), 35, 8500)
    go("6z55_wet_9500", WET, 34, 9500, ft=55.0)
    go("6z40_nominal_min_exhaust_at_36", NOM, 36, 12000, min_at=36.0)

def tolerance():
    """Effect of set-point errors on the recommended recipe, wet corner, 24 m/min."""
    base = Case(speed=24, air_C=REC_AIR, exh_acfm=REC_EXH, **WET)
    t = {}
    up = lambda a, i, d: [v + d * (k in i) for k, v in enumerate(a)]
    for n, c in dict(base=base, z3_plus3=base.but(air_C=up(REC_AIR, [2], 3)),
                     z2_plus3=base.but(air_C=up(REC_AIR, [1], 3)),
                     z45_minus3=base.but(air_C=up(REC_AIR, [3, 4], -3)),
                     exhaust_minus5pct=base.but(exh_acfm=[q * .95 for q in REC_EXH]),
                     fans_90pct=base.but(fan_pct=[90.0] * 5)).items():
        t[n] = brief(simulate(c))
    put("tolerance", t)


def confidence(n=200, seed=1):
    """Monte Carlo on the calibrated constants, trial scatter, set points and lane spread."""
    cj = json.load(open("calibration.json"))
    rng = np.random.default_rng(seed)
    x = rng.multivariate_normal([cj["best"][k] for k in cj["names"]], np.array(cj["cov"]), n)
    x[:, 2] = np.clip(x[:, 2], 0.4, 2.0)
    cals = [C.cal_of(a) for a in x]
    dT, dq, dv = rng.normal(0, .5, (n, 5)), rng.normal(0, .02, (n, 5)), rng.normal(0, .005, n)
    err, lane = np.exp(rng.normal(0.02, .06, n)), rng.normal(1.035, .017, n)
    thr = rng.uniform(.913, 1.048, n)
    tab = {}
    for nme, kw in (("nominal", NOM), ("wet", WET)):
        for v in (22, 23, 24, 25, 26, 27, 28, 30, 32):
            cs = [Case(speed=v * (1 + dv[i]), air_C=list(np.array(REC_AIR) + dT[i]),
                       exh_acfm=list(np.array(REC_EXH) * (1 + dq[i])), **kw) for i in range(n)]
            o = simulate_many(cs, cals, nodes=16, steps=20)
            r = np.array([a["residual_mg"] for a in o]) * err * lane
            b = np.array([a["blister"] for a in o])
            l = np.array([a["lfl_pct"][:3] for a in o])
            tab[f"{nme}_{v}"] = dict(p05=np.percentile(r, 5), p50=np.median(r), p95=np.percentile(r, 95),
                                     p_residual=np.mean(r <= 250), p_blister_free=np.mean(b < thr),
                                     p_both=np.mean((r <= 250) & (b < thr)), b05=np.percentile(b, 5),
                                     b95=np.percentile(b, 95), lfl_p95=np.percentile(l, 95, axis=0).tolist())
    put("confidence", tab)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        OUT.update(json.load(open("memo_numbers.json")))
    for f in (sys.argv[1:] or ["validation", "pf2240", "tolerance", "confidence", "speeds", "six_zone"]):
        globals()[f]()
