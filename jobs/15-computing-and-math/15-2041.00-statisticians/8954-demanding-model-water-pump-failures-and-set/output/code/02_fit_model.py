"""Step 2. Fit the pump-life model, check it, and back-test it on three past years."""
import json, numpy as np, pandas as pd
from scipy.stats import chi2
import config as C
import pumplib as P

f = pd.read_csv(C.OUT / "pump_modeling_file.csv")
log = json.load(open(C.WORK / "log.json"))
data = P.PumpData(f)
main = P.fit(data)                        # all pumps; unknown-age pumps handled as unknown age
known = P.fit(data, legacy=False)         # only pumps whose install we can see
# old-system trucks only, for the consistency test
from scipy.optimize import minimize
leg = minimize(lambda p: -data.per_truck(np.r_[p, 0, -1.7], known=False).sum(), main["theta"][:4], method="BFGS", options=dict(gtol=1e-3))
kn4 = minimize(lambda p: -data.per_truck(np.r_[p, 0, -1.7], legacy=False, parts=("new",)).sum(), main["theta"][:4], method="BFGS", options=dict(gtol=1e-3))
al4 = minimize(lambda p: -data.per_truck(np.r_[p, 0, -1.7], parts=("new",)).sum(), main["theta"][:4], method="BFGS", options=dict(gtol=1e-3))
lr = 2 * (al4.fun - leg.fun - kn4.fun)
tests = [("Trucks from the old system vs trucks bought since July 2020 (same curve?)", lr, 4, float(chi2.sf(lr, 4)))]

# --- extra factors, proportional-hazard terms added to the new-pump curve on visible installs
K = f[(f.install_known == 1) & (f.seg_miles > 0)].copy()
th = main["theta"]
Hn, Hr, phi = P.curves(th)
K["inc"] = K.duty.map(phi) * K.seg_miles / 1e5
K["w1"] = K.groupby("pump_id").inc.cumsum(); K["w0"] = K.w1 - K.inc


def hr(sub, flag, shape):
    """Failure-rate ratio for a yes/no flag, shape and duty factors held at the main fit."""
    e = sub.w1 ** shape - sub.w0 ** shape
    g = lambda m: (sub.failed[m].sum(), e[m].sum())
    (d1, e1), (d0, e0) = g(flag), g(~flag)
    r = (d1 / e1) / (d0 / e0); se = np.sqrt(1 / d1 + 1 / d0)
    return r, r * np.exp(-1.96 * se), r * np.exp(1.96 * se), int(d1), int(d0)


N = K[K.supply == "NEW"]; Rm = K[K.supply == "REMAN"]
b, br = np.exp(th[0]), np.exp(th[4])
later = N[N.pump_no > 1]
factors = {
    "Engine E15 vs E13 (new pumps)": hr(N, N.engine == "E15", b),
    "Replacement pump vs factory-fitted pump (new pumps)": hr(N, N.pump_no > 1, b),
    "Vendor-fitted vs shop-fitted (new replacement pumps)": hr(later, later.installed_at.eq("ROAD") & later.install_part.str.startswith("V-"), b),
    "Campaign 23-118 build vs all other (new pumps)": hr(N, N.campaign_batch == 1, b),
    "Engine E15 vs E13 (reman pumps)": hr(Rm, Rm.engine == "E15", br),
    "Local vs other duties (reman pumps, beyond the wear factor)": hr(Rm, Rm.duty == "LOC", br)}

# --- like-for-like reman comparison: in-house replacements since reman was first stocked
first_reman = K[K.supply == "REMAN"].install_date.min()
R = K[(K.pump_no > 1) & (K.install_date >= first_reman)]
pump = R.groupby("pump_id").agg(supply=("supply", "first"), miles=("pump_mi_end", "max"), failed=("failed", "max"),
                                part=("install_part", "first"), duty=("duty", "first"), pump_no=("pump_no", "first"))
cmp_rows = []
for s, g in pump.groupby("supply"):
    m = R[R.supply == s].seg_miles.sum() / 1e6
    cmp_rows.append(dict(supply=s, pumps=len(g), failures=int(g.failed.sum()), miles_m=m, per_m=g.failed.sum() / m,
                         fail_first_100k=int((g.failed.eq(1) & (g.miles <= 1e5)).sum()),
                         reached_200k=int((g.miles > 2e5).sum()), max_miles=int(g.miles.max())))
# early-life rate ratio by duty, first 100k miles of pump life, replacements only
def early(g):
    mi = (np.minimum(g.pump_mi_end, 1e5) - np.minimum(g.pump_mi_start, 1e5)).sum() / 1e6
    return int((g.failed.eq(1) & (g.pump_mi_end <= 1e5)).sum()), mi
er_rows = [dict(duty=d, supply=s, failures=early(g)[0], miles_m=early(g)[1]) for (d, s), g in K[K.pump_no > 1].groupby(["duty", "supply"])]

# --- road share of failures by duty
F = f[f.failed == 1]
share = {d: (int((F[F.duty == d].removed_for == "ROAD").sum()), int((F.duty == d).sum())) for d in P.DUTIES}
rs = {s: float((F[F.supply == s].removed_for == "ROAD").mean()) for s in ("NEW", "REMAN")}

# --- back-test: refit on what had happened by 31 October, predict the next 12 months, compare
u, g, duty, odo = (pd.read_pickle(C.WORK / f"{n}.pkl") for n in ("trucks", "installs", "duty", "odometer"))
code = {"OTR": 0, "REG": 1, "LOC": 2}
rng = np.random.default_rng(C.SEED)
bt = []
CUT = pd.Timestamp(log["cutoff"])
for back in (3, 2, 1):
    A = CUT - pd.DateOffset(years=back); A = A + pd.offsets.MonthEnd(0)
    Z = A + pd.DateOffset(years=1)
    fa = P.build_spells(A, u, g, duty, odo)
    ra = P.fit(P.PumpData(fa))
    cur = fa[fa.removed_for == "STILL_RUNNING"].copy()
    keep = u.set_index("vin").disp_date.reindex(cur.vin)
    cur = cur[(keep.isna() | (keep > A)).values].reset_index(drop=True)
    full = fa[fa.pump_id.isin(cur.pump_id)].pivot_table(index="pump_id", columns="duty", values="seg_miles", aggfunc="sum", fill_value=0) / 1e5
    full = full.reindex(index=cur.pump_id, columns=P.DUTIES, fill_value=0)
    fl = dict(odo=cur.truck_mi_end.values.astype(float), duty=cur.duty.map(code).values, days_in_duty=np.zeros(len(cur)), pace=np.zeros(len(cur)),
              wear_OTR=full.OTR.values, wear_REG=full.REG.values, wear_LOC=full.LOC.values, reman=(cur.supply == "REMAN").values, unknown={})
    phi_a = np.array([1, np.exp(ra["theta"][3]), np.exp(ra["theta"][2])])
    m = P.renewals(np.exp(ra["theta"][0]), np.exp(ra["theta"][1])); lo = np.arange(len(m)) * P.H_STEP
    for j in np.where(cur.install_known == 0)[0]:
        W0 = cur.loc[j, ["pre_mi_OTR", "pre_mi_REG", "pre_mi_LOC"]].values.astype(float) @ phi_a / 1e5
        W1 = W0 + full.iloc[j].values @ phi_a
        ages = np.r_[W1, np.maximum(W1 - lo - P.H_STEP / 2, 0)]
        wt = np.r_[1, np.clip((W0 - lo) / P.H_STEP, 0, 1) * m] * np.exp(-np.exp(ra["theta"][1]) * ages ** np.exp(ra["theta"][0]))
        fl["unknown"][j] = (wt / wt.sum(), ages)
    wk = [A + pd.Timedelta(days=7 * i) for i in range(53)]
    L = np.array([[odo(v, d) for v in cur.vin] for d in wk])
    end = u.set_index("vin").disp_date.reindex(cur.vin).values
    alive = np.array([(pd.isna(end) | (end > np.datetime64(d))) for d in wk])
    L = np.maximum.accumulate(L, 0)
    dq = {v: s for v, s in duty.groupby("vin")}
    DU = np.array([[code[dq[v].duty_code[dq[v].effective_date <= d].iloc[-1]] for v in cur.vin] for d in wk[:-1]])
    path = dict(miles=np.diff(L, axis=0) * alive[:-1], duty=DU, live=alive[1:])
    n = 1000
    TH = rng.multivariate_normal(ra["theta"], ra["cov"], n)
    FA = fa[fa.failed == 1]
    SH = np.column_stack([rng.beta((FA[FA.duty == d].removed_for == "ROAD").sum() + .5, (FA[FA.duty == d].removed_for == "SHOP").sum() + .5, n) for d in P.DUTIES])
    ih = g[(g.shop != "VEND") & (g.reason != "CM") & (g.opened > A - pd.Timedelta(days=120)) & (g.opened <= A)]
    o = P.simulate(fl, TH, SH, rng, A, 52, A, paths=path, reman_share=ih.supply.eq("REMAN").mean())
    act = g[(g.fail_date > A) & (g.fail_date <= A + pd.Timedelta(days=364)) & g.vin.isin(cur.vin)]
    q = lambda x: (float(x.mean()), float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)))
    bt.append(dict(start=str((A + pd.Timedelta(days=1)).date()), end=str((A + pd.Timedelta(days=364)).date()), tractors=len(cur), miles_m=float(path["miles"].sum() / 1e6),
                   road_pred=q(o["road"]), road_actual=int(act["mode"].eq("ROAD").sum()),
                   shop_pred=q(o["shop"]), shop_actual=int(act["mode"].eq("SHOP").sum())))
    print(bt[-1])

# what the usual shortcut would have given: old-system pumps treated as original
sc = f[f.supply == "NEW"].copy(); nai = sc[(sc.seg_miles > 0)].copy()
off = np.where(nai.install_known == 0, nai.truck_mi_start - nai.pump_mi_start, 0)
a0, a1 = (nai.pump_mi_start + off) / 1e5, (nai.pump_mi_end + off) / 1e5
L_, R_ = (nai.duty == "LOC").values, (nai.duty == "REG").values
def nll(p):
    bb = np.exp(p[0]); x = p[1] + p[2] * L_ + p[3] * R_
    return (np.exp(x) * (a1 ** bb - a0 ** bb)).sum() - (nai.failed * (x + p[0] + (bb - 1) * np.log(a1))).sum()
nv = minimize(nll, [1, -4, .3, .2], method="BFGS")

res = dict(theta=main["theta"].tolist(), cov=main["cov"].tolist(), theta_known=known["theta"].tolist(), cov_known=known["cov"].tolist(),
           naive_beta=float(np.exp(nv.x[0])), naive_eta_otr=float(1e5 * np.exp(-nv.x[1] / np.exp(nv.x[0]))),
           tests=tests, factors=factors, reman_compare=cmp_rows, reman_early=er_rows, share=share, road_share_by_supply=rs,
           first_reman=str(first_reman), backtest=bt)
json.dump(res, open(C.WORK / "model.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in res.items() if k not in ("cov", "cov_known")}, indent=1, default=float))
