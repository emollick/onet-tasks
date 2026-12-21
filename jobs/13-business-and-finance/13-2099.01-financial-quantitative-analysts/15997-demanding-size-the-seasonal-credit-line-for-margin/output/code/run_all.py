"""
Runs everything and writes results.json plus the path sample used by the workbook.
    python run_all.py <inputs folder> <output folder> [paths]
Takes about 25 minutes at 100,000 paths on one core. Fixed seeds, so a rerun gives the same numbers.
"""
import sys, json, numpy as np, pandas as pd
from dataclasses import replace
import price_model as pm, liquidity as lq
from liquidity import Policy

INP, OUT = sys.argv[1], sys.argv[2]
NP = int(sys.argv[3]) if len(sys.argv) > 3 else 100000
CH = 20000
hist = pm.history(INP); mv, voltab = pm.market_vols(INP); fut, opts = pm.load_market(INP)
d = pm.days(); book = lq.Book(INP, d); T = book.term
q = opts[opts.contract == "KEN27"].sort_values("m"); tt = q["T"].iloc[0]; CURVE = ((q.m / np.sqrt(tt)).values, q.iv.values)


def call(K, budget):
    s = pd.read_csv(INP + "settlements_20261016.csv")
    p = s[(s.contract == "KEN27") & (s.type == "CALL") & (s.strike_cents == K)].settle_cents.iloc[0] / 100
    return (K / 100, int(budget / (5 * p)), p, CURVE)


C8 = call(800, 398)                                          # leaves a little of the $400,000 for commissions
BASE = Policy("Renewal only, $130M")
BANK = Policy("A to $155M + B + C", commitment=155000, optB=True, optC=10000)
REC = replace(BANK, name="Recommended", presale=2500, wheat_cap=8000, stop_at=25000, calls=C8)
STRUCT = {
    "Renewal only, $130M": BASE,
    "Kevin: Option A to $165M": Policy(commitment=165000),
    "B only": Policy(optB=True),
    "C only": Policy(optC=10000),
    "A to $165M + B": Policy(commitment=165000, optB=True),
    "A to $155M + C": Policy(commitment=155000, optC=10000),
    "B + C": Policy(optB=True, optC=10000),
    "A to $155M + B + C (all the bank offers)": BANK,
    "Own steps only (no bank change)": Policy(presale=2500, wheat_cap=8000, stop_at=25000, calls=C8),
    "All bank + 2.5M presale": replace(BANK, presale=2500),
    "All bank + presale + 8.0M limit": replace(BANK, presale=2500, wheat_cap=8000),
    "All bank + presale + limit + stop": replace(BANK, presale=2500, wheat_cap=8000, stop_at=25000),
    "Recommended": REC,
    "Recommended, plan volume 11.0M": replace(REC, wheat_cap=11000),
    "Recommended without A": replace(REC, commitment=130000),
    "Recommended, A to $145M": replace(REC, commitment=145000),
    "Recommended without B": replace(REC, optB=False),
    "Recommended without C (A to $165M)": replace(REC, optC=0., commitment=165000),
    "Recommended without presale": replace(REC, presale=0.),
    "Recommended without limit or stop": replace(REC, wheat_cap=11000, stop_at=0.),
    "No calls, no stop, limit 6.0M": replace(BANK, presale=2500, wheat_cap=6000),
    "Cheaper: no calls, limit 6.0M and stop": replace(REC, calls=(), wheat_cap=6000),
}


def chunks(kind, n=NP, **kw):
    for i in range(-(-n // CH)):
        yield pm.simulate_replay(mv, hist, CH, 1000 + i, **kw)[1] if kind == "replay" else pm.simulate(kw["par"], kw["corr"], CH, 1000 + i)[1]


def prob(pols, kind="replay", n=NP, **kw):
    acc = {k: [0, 0, []] for k in pols}; N = 0
    for R in chunks(kind, n, **kw):
        N += CH
        for k, p in pols.items():
            for j, tm in enumerate((True, False)):
                m = lq.evaluate(book, R, replace(p, timing=tm)); acc[k][j] += int((m < p.minexc).sum())
                if tm: acc[k][2].append(m)
    return {k: dict(p=v[0] / N, p_settled=v[1] / N, worst1pct=float(np.percentile(np.concatenate(v[2]), 1)), n=N) for k, v in acc.items()}


res = {}
if __name__ == "__main__":
    def save(): json.dump(res, open(OUT + "/results.json", "w"), indent=1, default=float)
    res["structures"] = prob(STRUCT); save(); print("structures done", flush=True)
    for k, v in res["structures"].items(): print(f"{k:45s} {100*v['p']:6.2f} {100*v['p_settled']:6.2f}", flush=True)
    # detail for four structures: where and when
    det = {}
    for nm in ("Renewal only, $130M", "Kevin: Option A to $165M", "Recommended"):
        acc = dict(first={}, com=0, base=0, N=0, day=np.zeros(T.sum()), cut=[], peak=[], wh=[], pre=0, cdraw=[], pct=[], under=0)
        for i, R in enumerate(chunks("replay", 40000)):
            z = lq.evaluate(book, R, STRUCT[nm], True); ea = z["ea"][T]; br = ea < 5000; h = br.any(0); fi = br.argmax(0)[h]; J = np.flatnonzero(h)
            for m in pd.Series(d[T][fi]).dt.strftime("%Y-%m"): acc["first"][m] = acc["first"].get(m, 0) + 1
            s = (z["ea_c"][T] < z["ea_b"][T])[fi, J]; acc["com"] += int(s.sum()); acc["base"] += int((~s).sum()); acc["N"] += CH
            acc["day"] += br.sum(1); acc["cut"].append(z["cut"].mean()); acc["peak"].append(z["loan"][T].max(0)); acc["wh"].append(R["W"][T][fi, J])
            acc["pre"] += int((z["ea"][1:31] < 5000).any(0).sum()); acc["under"] += int((z["ea"][:168] < 25000).any(0).sum()); acc["cdraw"].append(np.mean(z["C"]) if STRUCT[nm].optC else 0.)
            if i == 0: acc["pct"] = np.percentile(z["ea"], [1, 5, 50, 95], axis=1).tolist()
        N = acc["N"]; wh = np.concatenate(acc["wh"]); pk = np.concatenate(acc["peak"])
        det[nm] = dict(first={k: v / N for k, v in sorted(acc["first"].items())}, commit=acc["com"] / N, base=acc["base"] / N,
                       worst_day=float(acc["day"].max() / N), worst_day_date=str(d[T][acc["day"].argmax()].date()), avg_turned_away=float(np.mean(acc["cut"])),
                       peak_loan=np.percentile(pk, [50, 90, 99]).tolist(), wheat_at_breach=np.percentile(wh, [10, 50, 90]).tolist(), pre_dec=acc["pre"] / N, under25_by_mid_june=acc["under"] / N,
                       c_draw=float(np.mean(acc["cdraw"])), ea_pct=acc["pct"])
    det["dates"] = [str(x.date()) for x in d]; res["detail"] = det; save(); print("detail done", flush=True)
    # sensitivities
    S = {"Renewal only, $130M": BASE, "Kevin: Option A to $165M": STRUCT["Kevin: Option A to $165M"], "Recommended": REC}
    n = min(NP, 40000); sens = {}
    sens["Central case"] = {k: res["structures"][k] for k in S}
    sens["Price moves 10% bigger"] = prob(S, n=n, volmult=1.1)
    sens["Price moves 10% smaller"] = prob(S, n=n, volmult=.9)
    sens["Price moves the size of the last three years"] = prob(S, n=n, history_only=True)
    c1 = np.array([[1, .85, .7], [.85, 1, .8], [.7, .8, 1.]])
    sens["Grains move together more (0.85 / 0.70 / 0.80)"] = prob(S, n=n, corr=c1)
    par, fit = pm.calibrate(INP, verbose=False); fit.to_csv(OUT + "/smile_fit.csv", index=False)
    res["smile_par"] = {g: {k: np.asarray(v).tolist() for k, v in x.items()} for g, x in par.items()}
    sens["Extreme moves as dear as the option market prices them"] = prob(S, "sv", n=n, par=par, corr=hist.corr().values)
    sens["Margin rates never change"] = prob({k: replace(p, margin_moves=False) for k, p in S.items()}, n=n)
    sens["Hedge account dropped from the Borrowing Base under C"] = prob({"Recommended": replace(REC, c_in_base=False)}, n=n)
    sens["Stop rule not followed"] = prob({"Recommended": replace(REC, stop_at=0.)}, n=n)
    sens["Presale only half filled (1.25M)"] = prob({"Recommended": replace(REC, presale=1250)}, n=n)
    res["sens"] = sens; save(); print("sens done", flush=True)
    for k, v in sens.items(): print(k, {a: round(100 * b["p"], 2) for a, b in v.items()}, flush=True)
    res["vols"] = voltab.assign(expiry=voltab.expiry.astype(str)).to_dict("list"); res["period_vols"] = {g: {k: np.asarray(v).tolist() for k, v in x.items()} for g, x in mv.items()}
    res["corr"] = hist.corr().values.tolist(); res["hist_vol"] = (hist.std() * 252 ** .5).tolist(); res["kurt"] = hist.kurt().tolist()
    res["calls"] = dict(strike=C8[0], contracts=C8[1], premium=C8[2]); save()
