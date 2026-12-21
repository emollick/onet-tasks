"""Step 3. Expected pump cost per tractor, delivery to trade, for each change interval. Picks the interval by duty."""
import os, pickle, numpy as np, pandas as pd, config as C
from common import *

H = 2500                                     # mileage step
def step_fail(th, d, reman, n):
    a = np.arange(0, n + 2) * H; return 1 - np.exp(-np.diff(cumhaz(th, d, 0, a, reman)))

def rule_mask(age, odo, T, trade):
    """Is a pump with this many miles due at the C service at this tractor mileage?"""
    due = age >= T - C.C_TOL
    for left, least in C.LATE_MIN.items():
        if trade - odo <= left: due &= age >= least - C.C_TOL
    return due

def life_cost(th, pr, K, d, T=None, trade=None, reman_share=0.0, plan_cost="planned_C", reman_rule=False, moves=None, override=None, store=False):
    """Backward recursion over tractor miles. Tracks dollars, road breakdowns, shop repairs and planned jobs, each
    as an expected value from 'now' to trade, by pump type (0 new, 1 reman) and pump miles."""
    trade = trade or C.TRADE_MI; n = int(trade / H); ds = DUTIES if moves is not None else [d]
    Tm = T if isinstance(T, dict) else {x: T for x in ds}
    P = {x: [step_fail(th, x, r, n) for r in (False, True)] for x in ds}; age = np.arange(n + 1) * H
    unit = np.array([K["road"]["total"], K["shop_unplanned"]["total"] - K["reman_saving"] * reman_share, K[plan_cost]["total"]])
    V = {x: np.zeros((3, 2, n + 1)) for x in ds}; tabs = {}
    for s in range(n - 1, -1, -1):
        W = {}
        for x in ds:
            v = V[x]; w = np.zeros_like(v); new, rem = v[:, 0, 0], v[:, 1, 0]
            fr = pr[x] * new + (1 - pr[x]) * ((1 - reman_share) * new + reman_share * rem)
            fr = fr + np.array([pr[x], 1 - pr[x], 0])
            for ty in (0, 1):
                p = P[x][ty][:n]; w[:, ty, :n] = p * fr[:, None] + (1 - p) * v[:, ty, 1:]
            W[x] = w
        o = s * H
        if moves is not None:
            q = moves(o); W = {x: (1 - sum(q[x].values())) * W[x] + sum(pq * W[y] for y, pq in q[x].items()) for x in ds}
        if o > 0 and o % C.C_INTERVAL == 0:
            for x in ds:
                act = (override or {}).get(o, "rule")
                if Tm[x] is None or act == "skip": continue
                m = (np.ones(n + 1, bool) if act == "force" else rule_mask(age, o, Tm[x], trade) & (age <= o))
                rep = W[x][:, 0, 0] + np.array([0, 0, 1.0])
                for ty in ((0, 1) if reman_rule else (0,)): W[x][:, ty, m] = rep[:, None]
        V = W
        if store: tabs[s] = np.tensordot(unit, V[d], axes=(0, 0))
    c = V[d][:, 0, 0]; return float(c @ unit), c, tabs

GRID = [None, 100_000, 150_000, 200_000, 250_000, 300_000, 350_000, 400_000, 450_000, 500_000]

def move_rates(S):
    """Chance per mileage step that a tractor is moved to another duty, by duty and 50,000-mile band (from the duty file)."""
    s = S.drop_duplicates(["vin", "tractor_mi_start", "duty"]).sort_values(["vin", "seg_start_date"]); nxt = s.groupby("vin").duty.shift(-1)
    R = {}
    for x in DUTIES:
        g = s[s.duty == x]; nx = nxt[g.index]
        for b in range(12):
            lo, hi = b * 5e4, (b + 1) * 5e4; ex = (g.tractor_mi_end.clip(lo, hi) - g.tractor_mi_start.clip(lo, hi)).sum()
            R[x, b] = {y: float(((nx == y) & (g.tractor_mi_end > lo) & (g.tractor_mi_end <= hi)).sum()) / ex * H if ex > 2e5 else 0.0 for y in DUTIES if y != x}
        for b in range(12):
            if b >= 10: R[x, b] = R[x, 9]
    return lambda o: {x: R[x, min(int(o // 50000), 11)] for x in DUTIES}

def run(inp, out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R = pickle.load(open(os.path.join(work, "s2.pkl"), "rb"))
    K = costs(inp); th, pr = R["th"], R["pr"]; rng = np.random.default_rng(C.SEED + 1)
    # share of in-house pump repairs that got a reman, last 12 months
    ih = ev[(ev.shop != "VEND") & ev.reason.isin(["PF", "UR", "WA"]) & (ev.opened > D["asof"] - pd.Timedelta(days=365))]; rs = float((ih.pump_type == "REMAN").mean())
    rows, draws = [], {}
    nb = min(len(R["B"]), 300)
    for d in DUTIES:
        for T in GRID:
            for label, share in ([("as we are: no schedule, reman in the shops", rs), ("no schedule, new pumps only", 0.0)] if T is None else [("schedule, new pumps only", 0.0)]):
                tot, c, _ = life_cost(th, pr, K, d, T, reman_share=share)
                b = np.array([life_cost(R["B"][i], dict(zip(DUTIES, R["BP"][i])), K, d, T, reman_share=share)[0] for i in range(nb)])
                draws[d, T, share > 0] = b
                rows.append(dict(duty=d, interval=T, policy=label, road=c[0], shop=c[1], planned=c[2], reman_share=share, cost=tot, lo=np.quantile(b, .025), hi=np.quantile(b, .975)))
    tab = pd.DataFrame(rows)
    best = {}
    for d in DUTIES:
        A = np.array([draws[d, T, False] for T in GRID]); w = np.bincount(A.argmin(0), minlength=len(GRID)) / A.shape[1]; best[d] = dict(zip([str(g) for g in GRID], w))
    diff = {}
    for d in DUTIES:
        x = draws[d, 300_000, False] - draws[d, 200_000, False]; diff[d] = (x.mean(), *np.quantile(x, [.025, .975]))
    sav = {d: np.quantile(draws[d, None, True] - draws[d, C.RULE[d], False], [.025, .975]) for d in DUTIES}
    # long-run shop load and yearly cost: fleet miles a year / trade miles = tractor lives a year. Tractors start in the duty mix of
    # recent deliveries and move between duties at the historical rate.
    act = D["master"][D["master"].disp_date.isna()]; last = D["duty"].groupby("vin").tail(1).set_index("vin").effective_date
    ann = {d: sum(odo.rate(v, since=last[v]) for v in act.vin[act.duty_now == d]) * 365 for d in DUTIES}; lives = sum(ann.values()) / C.TRADE_MI
    mv = move_rates(S[S.seg_start_date < cut]); first = D["duty"].groupby("vin").head(1); mix = first[first.effective_date >= "2022-07-01"].duty_code.value_counts(normalize=True).to_dict()
    load_ = []
    for nme, r, share in [("As we are: no schedule, reman in the shops", None, rs), ("No schedule, new pumps only", None, 0.0)] + [(f"{T:,} for every duty", T, 0.0) for T in (150_000, 200_000, 250_000, 300_000, 350_000)] + [("Recommended: OTR 300,000, REG and LOC 200,000", C.RULE, 0.0)]:
        x = {d: life_cost(th, pr, K, d, r, reman_share=share, moves=mv) for d in DUTIES}; e = lambda f: lives * sum(mix.get(d, 0) * f(x[d]) for d in DUTIES)
        bc = [lives * sum(mix.get(d, 0) * life_cost(R["B"][i], dict(zip(DUTIES, R["BP"][i])), K, d, r, reman_share=share, moves=mv)[0] for d in DUTIES) for i in range(60)]
        load_.append((nme, e(lambda z: z[1][0]), e(lambda z: z[1][1]), e(lambda z: z[1][2]), e(lambda z: z[1][2]) / 12, e(lambda z: z[0]), *np.quantile(bc, [.025, .975])))
    load_ = pd.DataFrame(load_, columns=["policy", "road_year", "shop_year", "planned_year", "planned_month", "cost_year", "lo", "hi"])
    # sensitivity: cheapest interval and cost of the recommended one
    import copy
    sens = []
    def case(nme, K2=K, th2=th, trade=None, moves=None, T_rule=None):
        row = [nme]
        for d in DUTIES:
            cs = {T: life_cost(th2, pr, K2, d, T, trade=trade, moves=moves)[0] for T in GRID if T is None or T < (trade or C.TRADE_MI)}
            b = min(cs, key=cs.get); row += [b, cs[b], life_cost(th2, pr, K2, d, C.RULE if moves is not None else C.RULE[d], trade=trade, moves=moves)[0], cs[None]]
        sens.append(row)
    case("Base case")
    for nme, fac in [("Road breakdown costs 25% less", .75), ("Road breakdown costs 25% more", 1.25)]:
        K2 = copy.deepcopy(K); K2["road"]["total"] *= fac; case(nme, K2)
    K2 = copy.deepcopy(K)
    for c in ("planned_C", "shop_unplanned", "road"): K2[c]["total"] = K2[c]["cash"]
    case("Cash only: leave out the $780 a day for tractor out of service", K2)
    K2 = copy.deepcopy(K); K2["planned_C"]["total"] = K["planned_alone"]["total"]; case("Planned job needs its own visit (not during a C)", K2)
    case("Old trade point, 500,000 miles", trade=500_000)
    case("Tractor moves between duties at the historical rate", moves=mv)
    # reman: planned reman, and break-even miles for the $274 saving
    be = {}
    for d in DUTIES:
        m = np.arange(2500, 200001, 2500); fc = pr[d] * K["road"]["total"] + (1 - pr[d]) * K["shop_unplanned"]["total"]
        x = (np.exp(-cumhaz(th, d, 0, m)) - np.exp(-cumhaz(th, d, 0, m, True))) * fc; be[d] = float(np.interp(274, x, m))
    i = DUTIES
    exc = {d: {m: [float(np.exp(-cumhaz(th, d, 0, m)) - np.exp(-cumhaz(th, d, 0, m, True))) * (pr[d] * K["road"]["total"] + (1 - pr[d]) * K["shop_unplanned"]["total"]), float(1 - np.exp(-cumhaz(th, d, 0, m))), float(1 - np.exp(-cumhaz(th, d, 0, m, True)))] for m in (50_000, 100_000, 150_000)} for d in DUTIES}
    cs = []
    for s, c in zip(["OTR", "REG", "LOC"], "abc"): cs += [f"{s}_best", f"{s}_best_cost", f"{s}_rule_cost", f"{s}_none_cost"]
    res = dict(K=K, reman_share=rs, table=tab, best=best, diff=diff, savings=sav, load=load_, annual_mi=ann, lives=lives, mix=mix, sens=pd.DataFrame(sens, columns=["case"] + cs), breakeven=be, excess=exc)
    pickle.dump(res, open(os.path.join(work, "s3.pkl"), "wb"))
    print("step 3: reman share", round(rs, 3)); print(tab.round(3).to_string()); print(best); print("300k minus 200k", diff); print("savings CI", sav); print(load_.round(1).to_string()); print('lives', lives, mix); print(res["sens"].round(0).to_string()); print(be); print(exc); print({k: v["total"] for k, v in K.items() if k != "reman_saving"}, {k: v["cash"] for k, v in K.items() if k != "reman_saving"}); print({o: mv(o) for o in (100000, 300000, 450000)})
