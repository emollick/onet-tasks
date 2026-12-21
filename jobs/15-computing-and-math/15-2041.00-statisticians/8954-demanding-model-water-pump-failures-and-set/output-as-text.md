# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/01\_build\_modeling\_file.py

[Open the file](output/code/01_build_modeling_file.py) · Python code, 4 KB

```
"""Step 1. Build the pump-life modeling file from the data pulls."""
import json, numpy as np, pandas as pd
import config as C
import pumplib as P

u = P.load_trucks()
wo = pd.read_csv(C.WO_FILE, parse_dates=["opened", "completed", "posted"]).rename(columns={"unit_no": "unit"})
wo = P.attach_vin(wo, u, "opened")
odo = P.Odometer(u, wo)
duty = P.load_duty(u)
log = dict(wo_lines=len(wo), work_orders=int(wo.wo_no.nunique()), trucks=len(u),
           units_reused=int((u.groupby("unit").size() > 1).sum()),
           ecm_jobs=odo.ecm_jobs, odometer_resets=len(odo.resets))

# --- pump installs: a pump part number with net quantity 1 after reversals and reposts
pl = wo[wo.part_no.isin(C.NEW_PARTS | C.REMAN_PARTS)]
g = pl.groupby("wo_no").agg(vin=("vin", "first"), unit=("unit", "first"), opened=("opened", "first"),
                            posted=("posted", "first"), shop=("shop", "first"), reason=("reason", "first"),
                            keyed_odo=("odometer", "first"), part_no=("part_no", "first"),
                            qty=("qty", "sum"), assy=("assy_code", "first"),
                            desc=("line_desc", lambda s: next(x for x in s if not x.startswith("RE") or "PUMP" in x)),
                            lines=("qty", "size")).reset_index()
assert (g.qty == 1).all()
log.update(pump_part_lines=len(pl), pump_installs=len(g), wo_with_reversal=int((g.lines > 1).sum()),
           installs_coded_off_042WP=int((g.assy != "042-WP").sum()))

# --- vendor tow / diagnosis work orders with the repair done in our shop
tow = wo[(wo.shop == "VEND") & wo.line_desc.str.contains("DIAG") & wo.line_desc.str.contains("WATER PUMP")]
tow = tow[~tow.wo_no.isin(g.wo_no)].drop_duplicates("wo_no").sort_values("opened")
t = pd.merge_asof(tow[["vin", "opened", "wo_no"]].rename(columns={"opened": "tow_open", "wo_no": "tow_wo"}),
                  g.sort_values("opened")[["vin", "opened", "wo_no"]], left_on="tow_open", right_on="opened",
                  by="vin", direction="forward", tolerance=pd.Timedelta(days=C.TOW_LINK_DAYS))
assert t.wo_no.notna().all() and t.wo_no.is_unique
g = g.merge(t[["wo_no", "tow_wo", "tow_open"]], on="wo_no", how="left")
towed_text = g.desc.str.contains("TOWED|ENGINE HOT")
road = (g.reason == "BD") | g.tow_wo.notna() | ((g.reason == "UR") & towed_text)
g["mode"] = np.select([g.reason.eq("CM"), g.reason.eq("WA"), road], ["CAMPAIGN", "WHILE_APART", "ROAD"], "SHOP")
g["supply"] = np.where(g.part_no.isin(C.REMAN_PARTS), "REMAN", "NEW")
g["fail_date"] = g.tow_open.fillna(g.opened)
log.update(tow_wo_linked=int(t.wo_no.notna().sum()),
           towed_no_vendor_wo_yet=int((road & g.reason.eq("UR") & g.tow_wo.isna()).sum()),
           road_coded_BD=int(g.reason.eq("BD").sum()), road_total=int(road.sum()),
           shop_total=int(g["mode"].eq("SHOP").sum()), while_apart=int(g["mode"].eq("WHILE_APART").sum()),
           campaign=int(g["mode"].eq("CAMPAIGN").sum()))
log["road_finished_in_our_shop"] = log["road_total"] - log["road_coded_BD"]

# --- how long vendor invoices take to post, and the date through which the ledger is complete
v = wo[wo.shop == "VEND"].drop_duplicates("wo_no")
lag = (v.posted - v.opened).dt.days
cut = C.EXTRACT - pd.Timedelta(days=int(lag.max()))
CUT = (cut - pd.offsets.MonthEnd(1)).normalize() if cut != cut + pd.offsets.MonthEnd(0) else cut
log.update(lag_median=float(lag.median()), lag_p95=float(lag.quantile(.95)), lag_max=int(lag.max()), cutoff=str(CUT.date()))
np.save(C.WORK / "vendor_lag.npy", np.sort(lag.values))

# keyed odometer quality
g["truck_mi"] = [odo(v_, d) for v_, d in zip(g.vin, g.opened)]
log["keyed_odo_off_3000"] = int(((g.keyed_odo - g.truck_mi).abs() > 3000).sum())

# --- one row per pump per duty spell
build = lambda cutoff: P.build_spells(cutoff, u, g, duty, odo)
f = build(CUT)
log.update(zero_length_rows=int((f.seg_miles <= 0).sum()), zero_length_failures=int(((f.seg_miles <= 0) & (f.failed == 1)).sum()),
           rows=len(f), pumps=int(f.pump_id.nunique()), pumps_known=int(f[f.install_known == 1].pump_id.nunique()),
           failures_fit=int(f.failed.sum()), failures_known=int(f[f.install_known == 1].failed.sum()),
           road_fit=int(f.removed_for.eq("ROAD").sum()), miles_fit=float(f.seg_miles.sum()))
f.to_csv(C.OUT / "pump_modeling_file.csv", index=False, date_format="%Y-%m-%d")
build(C.EXTRACT).to_pickle(C.WORK / "spells_to_extract.pkl")
for nm, o in (("installs", g), ("trucks", u), ("duty", duty), ("odometer", odo)):
    pd.to_pickle(o, C.WORK / f"{nm}.pkl")
json.dump(log, open(C.WORK / "log.json", "w"), indent=1)
print(json.dumps(log, indent=1))
```

## code/02\_fit\_model.py

[Open the file](output/code/02_fit_model.py) · Python code, 8 KB

```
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

… (the rest is in the original file)
```

## code/03\_policy\_and\_forecast.py

[Open the file](output/code/03_policy_and_forecast.py) · Python code, 18 KB

```
"""Step 3. Mileage comparison, reman decision, first-year unit list and FY27 forecast."""
import json, numpy as np, pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
import config as C
import pumplib as P

M = json.load(open(C.WORK / "model.json")); log = json.load(open(C.WORK / "log.json"))
th, cov = np.array(M["theta"]), np.array(M["cov"])
share = {d: M["share"][d][0] / M["share"][d][1] for d in P.DUTIES}
costs = P.load_costs()
rng = np.random.default_rng(C.SEED)
code = {"OTR": 0, "REG": 1, "LOC": 2}


def draw(n):
    return rng.multivariate_normal(th, cov, n), np.column_stack(
        [rng.beta(M["share"][d][0] + .5, M["share"][d][1] - M["share"][d][0] + .5, n) for d in P.DUTIES])


TH, SH = draw(400)
u, g, duty, odo = (pd.read_pickle(C.WORK / f"{n}.pkl") for n in ("trucks", "installs", "duty", "odometer"))
cur = pd.read_pickle(C.WORK / "spells_to_extract.pkl")

# miles driven by duty in the last 12 months of complete data give the fleet weights
fm = pd.read_csv(C.OUT / "pump_modeling_file.csv")
paces = {}
s = fm[(fm.seg_miles > 0)]
days = (pd.to_datetime(s.seg_end) - pd.to_datetime(s.seg_start)).dt.days
duty_pace = {d: s.seg_miles[s.duty == d].sum() / days[s.duty == d].sum() for d in P.DUTIES}

# ---------------------------------------------------------------- A. what mileage
trans = P.transition_hazard(duty, u, C.EXTRACT)
active = u[u.status == "ACTIVE"].copy()
wt = active.duty_now.map(duty_pace).groupby(active.duty_now).sum(); wt = (wt / wt.sum()).to_dict()
grid = [None] + list(range(100_000, 600_000, 50_000))
rows = []
for trade, last in ((C.TRADE_MI, C.LAST_SWAP_ODO), (C.OLD_TRADE_MI, 400_000)):
    for d in P.DUTIES + ["FLEET"]:
        ds = P.DUTIES if d == "FLEET" else [d]
        w = [wt[x] if d == "FLEET" else 1 for x in ds]
        mix = lambda t, sh, T: sum(a * P.policy_cost(t, x, sh[x], costs, rule=T, trade=trade, last_swap=last) for a, x in zip(w, ds))
        base = mix(th, share, None)
        n = 200 if trade == C.TRADE_MI else 0
        sh_i = [dict(zip(P.DUTIES, SH[i])) for i in range(n)]
        dr = {T: np.array([mix(TH[i], sh_i[i], T)[0] for i in range(n)]) for T in grid}
        best = np.min(np.column_stack([dr[T] for T in grid]), axis=1) if n else None
        for T in grid:
            v = mix(th, share, T)
            r = dict(trade_mi=trade, duty=d, rule_mi=T, cost=v[0], road=v[1], shop=v[2], planned=v[3], cost_100k=v[0] / trade * 1e5,
                     road_per_m=v[1] / trade * 1e6, saving=base[0] - v[0])
            if n:
                df = dr[None] - dr[T]
                r.update(cost_lo=np.percentile(dr[T], 2.5), cost_hi=np.percentile(dr[T], 97.5),
                         saving_lo=np.percentile(df, 2.5), saving_hi=np.percentile(df, 97.5), p_best=float((dr[T] <= best + 1e-9).mean()))
            rows.append(r)
pol = pd.DataFrame(rows)
print(pol[pol.trade_mi == C.TRADE_MI].round(3).to_string())

# does the best mileage survive other reasonable assumptions?
import copy
thk = np.array(M["theta_known"])
def best_rule(t, sh, c, trade=C.TRADE_MI, last=C.LAST_SWAP_ODO):
    out = {}
    for d in P.DUTIES + ["FLEET"]:
        ds = P.DUTIES if d == "FLEET" else [d]; w = [wt[x] if d == "FLEET" else 1 for x in ds]
        v = {T: sum(a * P.policy_cost(t, x, sh[x], c, rule=T, trade=trade, last_swap=last)[0] for a, x in zip(w, ds)) for T in grid}
        b = min(v, key=v.get); out[d] = b
        if d == "FLEET": out["saving_at_200k"] = v[None] - v[C.RULE_MI]
    return out
def tweak(**kw):
    c = copy.deepcopy(costs)
    for k_, f_ in kw.items():
        for q_ in ("cash", "lost", "total"): c[k_][q_] *= f_
    return c
cash = copy.deepcopy(costs)
for k_ in ("c_service", "shop", "road"): cash[k_]["total"] = cash[k_]["cash"]
sens = {"Base case": best_rule(th, share, costs),
        "Only pumps whose install is on record": best_rule(thk, share, costs),
        "Cash only, out-of-service dollars left out": best_rule(th, share, cash),
        "Planned change costs 25% more": best_rule(th, share, tweak(c_service=1.25)),
        "Planned change costs 25% less": best_rule(th, share, tweak(c_service=.75)),
        "Road breakdown costs 25% more": best_rule(th, share, tweak(road=1.25)),
        "Road breakdown costs 25% less": best_rule(th, share, tweak(road=.75)),
        "Trade at 500,000 miles (the old cycle)": best_rule(th, share, costs, C.OLD_TRADE_MI, 400_000)}
print(pd.DataFrame(sens).T)

# decision table: at a C service with the truck at X, change a NEW-type pump if it has at least Y miles
Vopt, dec = {}, []
for d in P.DUTIES:
    V, adv = P.optimal_values(th, d, share[d], costs)
    Vopt[d] = V
    for x, A in adv.items():
        k = np.arange(A.shape[1]) * P.DX
        ok = k <= x
        hit = k[ok & (A[0] > 0)]
        dec.append(dict(duty=d, odometer=x, change_if_pump_mi_at_least=float(hit.min()) if len(hit) else None,
                        gain_if_200k=float(A[0][int(2e5 / P.DX)]) if x >= 2e5 else None,
                        reman_ever_worth_changing_early=bool((A[1][ok] > 0).any())))
dec = pd.DataFrame(dec)

# ---------------------------------------------------------------- B. reman or new at the next repair
rem = []
for d in P.DUTIES:
    for x in range(0, 600_000, 50_000):
        i = int(x / P.DX)
        x_lab = x
        n_, r_ = Vopt[d][i, 0, 0], Vopt[d][i, 1, 0]
        Hn, Hr, phi = P.curves(th)
        rem.append(dict(duty=d, odometer=x_lab, extra_cost_of_new=costs["reman_saving"], later_cost_new=n_, later_cost_reman=r_,
                        net_gain_from_new=r_ - n_ - costs["reman_saving"]))
rem = pd.DataFrame(rem)
surv = []
for mi in range(0, 400_001, 10_000):
    row = dict(miles=mi)
    for d in P.DUTIES:
        for nm, kk in (("new", 0), ("reman", 1)):
            if nm == "reman" and mi > 300_000: continue
            z = [1 - np.exp(-P.curves(t)[kk](mi / 1e5 * P.curves(t)[2][d])) for t in TH]
            row[f"{nm}_{d}"] = 1 - np.exp(-P.curves(th)[kk](mi / 1e5 * P.curves(th)[2][d]))
            row[f"{nm}_{d}_lo"], row[f"{nm}_{d}_hi"] = np.percentile(z, [2.5, 97.5])
    surv.append(row)
surv = pd.DataFrame(surv)
# average gain per repair over the repairs our shops really made in the last two years
rep = g[(g.shop != "VEND") & g.reason.isin(["UR", "PF"]) & (g.opened > C.EXTRACT - pd.DateOffset(years=2))].copy()
dq = {v: s_ for v, s_ in duty.groupby("vin")}
rep["duty"] = [dq[v].duty_code[dq[v].effective_date <= d].iloc[-1] for v, d in zip(rep.vin, rep.opened)]
ri = np.minimum((rep.truck_mi / P.DX).astype(int), int(C.TRADE_MI / P.DX) - 1).values
def mean_gain(t, sh):
    v_ = {d: P.optimal_values(t, d, sh[d], costs)[0] for d in P.DUTIES}
    return np.mean([v_[d][i, 1, 0] - v_[d][i, 0, 0] for d, i in zip(rep.duty, ri)]) - costs["reman_saving"]
gain_rep = [float(mean_gain(th, share))] + [float(z) for z in np.percentile([mean_gain(TH[i], dict(zip(P.DUTIES, SH[i]))) for i in range(100)], [2.5, 97.5])]
print("net gain per repair from fitting new", gain_rep)
rtf_reman = {d: P.policy_cost(th, d, share[d], costs, reman=True)[0] - P.policy_cost(th, d, share[d], costs)[0] for d in P.DUTIES}

# ---------------------------------------------------------------- C. every tractor on the road today
last = cur[cur.removed_for == "STILL_RUNNING"].copy().reset_index(drop=True)
assert set(last.vin) == set(active.vin)
a = active.set_index("vin").loc[last.vin]
last["domicile"] = a.domicile.values
last["duty"] = a.duty_now.values                        # a move dated the extract day counts
by = cur[cur.pump_id.isin(last.pump_id)].pivot_table(index="pump_id", columns="duty", values="seg_miles", aggfunc="sum", fill_value=0)
by = by.reindex(index=last.pump_id, columns=P.DUTIES, fill_value=0)
last["pump_miles"] = by.sum(axis=1).values
dstart = duty.groupby("vin").effective_date.last().loc[last.vin]
last["days_in_duty"] = (C.EXTRACT - dstart).dt.days.values

… (the rest is in the original file)
```

## code/04\_charts.py

[Open the file](output/code/04_charts.py) · Python code, 10 KB

```
"""Step 4. Charts for Maintenance Council, one PDF."""
import json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import config as C
import pumplib as P

W = C.WORK
M, R = json.load(open(W / "model.json")), json.load(open(W / "policy.json"))
surv, pol, fl = (pd.read_pickle(W / f"{n}.pkl") for n in ("surv", "policy", "fleet"))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "text.parse_math": False, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#888", "axes.labelcolor": "#333", "xtick.color": "#333", "ytick.color": "#333"})
NAVY, TEAL, ORG, RED, GREY = "#1F3A5F", "#2A9D8F", "#E08E2B", "#C0392B", "#8A8F98"
DC = {"OTR": NAVY, "REG": TEAL, "LOC": ORG}; DN = {"OTR": "Over the road", "REG": "Regional", "LOC": "Local"}
pdf = PdfPages(C.OUT / "coolant_pump_charts.pdf")


def page(title, sub, foot):
    fig = plt.figure(figsize=(13.33, 7.5))
    fig.text(.06, .925, title, fontsize=25, fontweight="bold", color="#1b1b1b", va="center")
    fig.text(.06, .868, sub, fontsize=15, color="#555", va="center")
    fig.text(.06, .03, foot, fontsize=10.5, color="#777", va="center")
    return fig


def done(fig):
    pdf.savefig(fig); plt.close(fig)


# 1 --- wear-out
fig = page("New pumps rarely fail before 200,000 miles, then they go fast",
           "Share of new pumps that have failed by each mileage, if nobody changes them first",
           "Curves are the fitted model; shading is the 95% range. Work orders July 2020 to October 2025, 1,225 new-pump failures.")
ax = fig.add_axes([.08, .13, .74, .67])
x = surv.miles / 1e3
for d in P.DUTIES:
    ax.plot(x, surv[f"new_{d}"] * 100, color=DC[d], lw=3.5); ax.fill_between(x, surv[f"new_{d}_lo"] * 100, surv[f"new_{d}_hi"] * 100, color=DC[d], alpha=.13, lw=0)
    v = surv[f"new_{d}"].iloc[-1] * 100; ax.text(404, v, f"{DN[d]}\n{v:.0f}%", color=DC[d], va="center", fontweight="bold")
ax.axvline(200, color="#333", lw=2, ls="--"); r = surv[surv.miles == 200_000].iloc[0]
ax.text(196, 66, "Change here:\n200,000 miles", ha="right", fontsize=17, fontweight="bold")
ax.text(196, 50, f"Failed by then:\nOver the road {r.new_OTR*100:.0f}%\nRegional {r.new_REG*100:.0f}%\nLocal {r.new_LOC*100:.0f}%", ha="right", va="center", color="#444")
ax.set_xlim(0, 400); ax.set_ylim(0, 90); ax.set_xlabel("Miles on the pump (thousands)"); ax.yaxis.set_major_formatter("{x:.0f}%"); ax.grid(axis="y", alpha=.25)
done(fig)

# 2 --- reman
f = pd.read_csv(C.OUT / "pump_modeling_file.csv")
Z = f[(f.install_known == 1) & (f.pump_no > 1) & (pd.to_datetime(f.install_date) >= pd.Timestamp(M["first_reman"]))]
pu = Z.groupby("pump_id").agg(s=("supply", "first"), mi=("pump_mi_end", "max"), e=("failed", "max"))
fig = page("Reman pumps fail early; new pumps don't",
           "Share of replacement pumps that have failed, by miles since they were fitted (installs since June 2022)",
           "Steps are what happened (Kaplan-Meier), 442 reman and 515 new replacement pumps; stops where fewer than 25 pumps are left. Shading is the 95% range.")
ax = fig.add_axes([.08, .13, .86, .67])
for s, c in (("REMAN", RED), ("NEW", NAVY)):
    q = pu[pu.s == s].sort_values("mi"); n = len(q); at = n - np.arange(n); S = np.cumprod(1 - q.e.values / at)
    g = np.cumsum(q.e.values / np.maximum(at * (at - q.e.values), 1)); k = at >= 25
    se = np.sqrt(g) / np.abs(np.log(np.clip(S, 1e-9, 1 - 1e-9)))
    lo, hi = S ** np.exp(1.96 * se), S ** np.exp(-1.96 * se)
    X = np.r_[0, q.mi.values[k] / 1e3]; Y = np.r_[0, (1 - S[k]) * 100]
    ax.step(X, Y, where="post", color=c, lw=3.5)
    m = np.r_[False, q.e.cumsum().values[k] > 1]
    ax.fill_between(X[m], (1 - hi[k])[m[1:]] * 100, (1 - lo[k])[m[1:]] * 100, step="post", color=c, alpha=.13, lw=0)
    at100 = np.interp(100, X, Y); print(s, "failed by 100k", at100, "last", X[-1], Y[-1], "events", q.e.sum())
    ax.plot([100], [at100], "o", color=c, ms=10)
    ax.annotate(f"{'Reman' if s=='REMAN' else 'New'}: {at100:.0f}% failed\nby 100,000 miles", (100, at100), (62, at100 + 7) if s == "REMAN" else (125, 13), color=c, fontsize=17, fontweight="bold", ha="center")
ax.set_xlim(0, 225); ax.set_ylim(0, 45); ax.set_xlabel("Miles since the pump was fitted (thousands)"); ax.yaxis.set_major_formatter("{x:.0f}%"); ax.grid(axis="y", alpha=.25)
done(fig)

# 3 --- mileage comparison
t = pol[(pol.trade_mi == C.TRADE_MI) & (pol.duty == "FLEET")].copy()
t = t[(t.rule_mi.isna()) | (t.rule_mi <= 500_000)]
t["o"] = t.rule_mi.fillna(9e9); t = t.sort_values("o")
fig = page("200,000 miles is the cheapest point to change a pump",
           "Expected pump cost per tractor, new to 600,000-mile trade, by the mileage at which we change it at a C service",
           "Fleet mix of duties. 200,000 is also the low point for each duty on its own. Costs: B. Sullivan sheet, rev. 02/20/2026, out-of-service time included.")
ax = fig.add_axes([.08, .19, .86, .61]); lab = [f"{int(m/1e3)}k" if pd.notna(m) else "Never\n(today)" for m in t.rule_mi]
cs = R["costs"]; pl = t.planned * cs["c_service"]["total"]; sh = t.shop * cs["shop"]["total"]; rd = t.road * cs["road"]["total"]
i = np.arange(len(t))
ax.bar(i, rd, color=RED, width=.68, label="Road breakdowns"); ax.bar(i, sh, bottom=rd, color=ORG, width=.68, label="Failures caught in our shops"); ax.bar(i, pl, bottom=rd + sh, color=TEAL, width=.68, label="Planned changes")
for a, c, m in zip(i, t.cost, t.rule_mi):
    ax.text(a, c + 70, f"${c:,.0f}", ha="center", fontweight="bold" if m == 200_000 else "normal", fontsize=18 if m == 200_000 else 14)
ax.set_xticks(i, lab); ax.get_xticklabels()[2].set_fontweight("bold"); ax.set_ylim(0, 6400); ax.yaxis.set_major_formatter("${x:,.0f}"); ax.set_xlabel("Change the pump at the first C service at or past this many miles on the pump")
ax.legend(frameon=False, ncol=3, loc="upper center", fontsize=14); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
done(fig)

# 4 --- FY27
fc = R["fc"]; A, B = fc["carry_on"], fc["recommended"]
fig = page(f"The plan: about {round(A['road'][0]-B['road'][0], -1):.0f} fewer pump road breakdowns in year one",
           "FY27 (April 2026 to March 2027), the 1,431 tractors we own today. Lines show the 95% range.",
           "Year one costs about the same either way: the planned changes are paid for up front, and most of the benefit comes after March 2027.")
ax = fig.add_axes([.08, .15, .34, .62]); ax2 = fig.add_axes([.53, .15, .42, .62])
for a, z, c in ((0, A, GREY), (1, B, TEAL)):
    m, lo, hi = z["road"]; ax.bar(a, m, color=c, width=.62); ax.errorbar(a, m, [[m - lo], [hi - m]], color="#222", capsize=9, lw=2)
    ax.text(a, m * .45, f"{m:.0f}", ha="center", color="white", fontsize=36, fontweight="bold"); ax.text(a + .06, hi - 3, f"{lo:.0f} to {hi:.0f}", ha="left", fontsize=13)
ax.set_xticks([0, 1], ["Carry on\nas we are", "Do the plan"]); ax.set_ylim(0, 215); ax.set_title("Pump road breakdowns", fontsize=17, loc="left"); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
for a, z in ((0, A), (1, B)):
    b0 = 0
    for q, c, nm in (("cost_road", RED, "Road"), ("cost_shop", ORG, "Shop"), ("cost_planned", TEAL, "Planned")):
        v = z[q][0] / 1e3
        if v > 0: ax2.bar(a, v, bottom=b0, color=c, width=.62); ax2.text(a, b0 + v / 2, f"{nm} ${v:,.0f}k", ha="center", va="center", color="white", fontsize=14, fontweight="bold")
        b0 += v
    ax2.text(a, b0 + 20, f"${b0:,.0f}k", ha="center", fontsize=18, fontweight="bold")
    ax2.text(a, b0 + 95, f"range ${z['cost_total'][1]/1e3:,.0f}k to ${z['cost_total'][2]/1e3:,.0f}k", ha="center", fontsize=12, color="#555")
ax2.set_xticks([0, 1], ["Carry on\nas we are", "Do the plan"]); ax2.set_ylim(0, 1300); ax2.yaxis.set_major_formatter("${x:,.0f}k"); ax2.set_title("Total pump cost, out-of-service time included", fontsize=17, loc="left"); ax2.grid(axis="y", alpha=.25); ax2.set_axisbelow(True)
done(fig)

# 5 --- shop load

… (the rest is in the original file)
```

## code/05\_workbook.py

[Open the file](output/code/05_workbook.py) · Python code, 28 KB

```
"""Step 5. The Excel workbook."""
import json, numpy as np, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
import config as C
import pumplib as P

W = C.WORK
M, R, log = (json.load(open(W / f)) for f in ("model.json", "policy.json", "log.json"))
pol, dec, rem, fl, vals, when, pmi = (pd.read_pickle(W / f"{n}.pkl") for n in ("policy", "decision", "reman", "fleet", "vals", "when", "pmi"))
g_ = pd.read_pickle(W / "installs.pkl"); cut_ = pd.Timestamp(log["cutoff"])
LAST12 = int(((g_["mode"] == "ROAD") & (g_.fail_date > cut_ - pd.DateOffset(years=1)) & (g_.fail_date <= cut_)).sum())
u_ = pd.read_pickle(W / "trucks.pkl"); TRADED12 = int(((u_.disp_reason == "TRADE") & (u_.disp_date > cut_ - pd.DateOffset(years=1)) & (u_.disp_date <= cut_)).sum())
DN = {"OTR": "Over the road", "REG": "Regional", "LOC": "Local", "FLEET": "Fleet mix"}
wb = Workbook(); wb.remove(wb.active)
HEAD = PatternFill("solid", fgColor="1F3A5F"); BAND = PatternFill("solid", fgColor="E3F1EF"); thin = Side(style="thin", color="D0D4DA")
INT, ONE, USD, PCT, TWO = "#,##0", "#,##0.0", '"$"#,##0;[Red]-"$"#,##0', "0%", "0.00"


def sheet(name, title, sub, widths):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False
    ws["A1"] = title; ws["A1"].font = Font(name='Calibri', size=15, bold=True, color="1F3A5F"); ws["A2"] = sub; ws["A2"].font = Font(name='Calibri', color="555555")
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def head(ws, r, cols, h=32):
    for i, c in enumerate(cols, 1):
        x = ws.cell(r, i, c); x.font = Font(name='Calibri', bold=True, color="FFFFFF"); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")
    ws.row_dimensions[r].height = h


def row(ws, r, v, fmt=None, bold=False, fill=None):
    for i, c in enumerate(v, 1):
        if isinstance(c, float) and np.isnan(c): c = None
        x = ws.cell(r, i, c); x.border = Border(bottom=thin)
        if fmt and i <= len(fmt) and fmt[i-1]: x.number_format = fmt[i-1]
        x.font = Font(name="Calibri", size=11)
        if bold: x.font = Font(name='Calibri', bold=True)
        if fill: x.fill = fill
        if isinstance(c, str) and not c.startswith("="): x.alignment = Alignment(wrap_text=len(c) > 24, vertical="top", horizontal="center" if i > 1 and (len(c) <= 4 or (len(c) == 17 and c.startswith("1H"))) else None)
        elif not isinstance(c, str): x.alignment = Alignment(vertical="top")


def section(ws, r, t):
    ws.cell(r, 1, t).font = Font(name='Calibri', bold=True, size=12, color="1F3A5F")


def para(ws, r, t, span, h=None):
    ws.cell(r, 1, t).alignment = Alignment(wrap_text=True, vertical="top"); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=span)
    width = sum(ws.column_dimensions[L(i)].width for i in range(1, span + 1))
    ws.row_dimensions[r].height = h or 15.5 * int(np.ceil(len(t) / (width * 1.02)))


fc, df = R["fc"], R["diff"]
# ============ FY27 forecast (first, for the dollars)
ws = sheet("FY27 forecast", "FY27 forecast: pump failures and dollars", "April 1, 2026 to March 31, 2027, the 1,431 tractors owned on March 6, 2026. Trade at 600,000 miles.", [50, 15, 13, 13, 15, 13, 13, 15, 13, 13])
head(ws, 4, ["", "Carry on as we are", "Low", "High", "Recommended plan", "Low", "High", "Difference", "Low", "High"])
A, B, D = fc["carry_on"], fc["recommended"], df["recommended"]
NA = [None] * 3
row(ws, 5, ["Road breakdowns, coolant pump"] + A["road"] + B["road"] + ["=E5-B5"] + D["road"][1:], [None] + [ONE, INT, INT] * 3, True, BAND)
row(ws, 6, ["Failures caught in our shops"] + A["shop"] + B["shop"] + ["=E6-B6"] + D["shop"][1:], [None] + [ONE, INT, INT] * 3)
row(ws, 7, ["   of which repaired with a reman pump"] + A["reman_shop"] + B["reman_shop"] + ["=E7-B7"], [None] + [ONE, INT, INT] * 3)
row(ws, 8, ["Planned changes at a C service"] + A["planned"] + B["planned"] + ["=E8-B8"], [None] + [ONE, INT, INT] * 3)
row(ws, 10, ["Road breakdown cost", "=B5*Costs!E15", A["cost_road"][1], A["cost_road"][2], "=E5*Costs!E15", B["cost_road"][1], B["cost_road"][2], "=E10-B10"], [None] + [USD] * 9)
row(ws, 11, ["Shop repair cost", "=B6*Costs!D15-B7*Costs!B19", A["cost_shop"][1], A["cost_shop"][2], "=E6*Costs!D15-E7*Costs!B19", B["cost_shop"][1], B["cost_shop"][2], "=E11-B11"], [None] + [USD] * 9)
row(ws, 12, ["Planned change cost", "=B8*Costs!B15", A["cost_planned"][1], A["cost_planned"][2], "=E8*Costs!B15", B["cost_planned"][1], B["cost_planned"][2], "=E12-B12"], [None] + [USD] * 9)
row(ws, 13, ["Total pump cost, fully loaded", "=SUM(B10:B12)", A["cost_total"][1], A["cost_total"][2], "=SUM(E10:E12)", B["cost_total"][1], B["cost_total"][2], "=E13-B13"] + D["cost_total"][1:], [None] + [USD] * 9, True, BAND)
row(ws, 14, ["   of which contribution lost while out of service", "=B5*Costs!E12+B6*Costs!D12", A["lost_margin"][1], A["lost_margin"][2], "=E5*Costs!E12+E6*Costs!D12", B["lost_margin"][1], B["lost_margin"][2], "=E14-B14"], [None] + [USD] * 9)
row(ws, 15, ["   of which cash spent", "=B13-B14", A["cash"][1], A["cash"][2], "=E13-E14", B["cash"][1], B["cash"][2], "=E15-B15"] + D["cash"][1:], [None] + [USD] * 9, True)
r = 17
for t in ("Low and High are the 2.5th and 97.5th percentiles of 3,000 simulated years. They cover chance and uncertainty in the pump-life curves. They do not cover a change in fleet size, trade policy or cost rates. Lows and highs of separate lines do not add.",
          f"Why carry-on ({A['road'][0]:.0f}) is above last year: in the 12 months to October 2025 the ledger shows {LAST12} pump road breakdowns on every tractor we ran. In that year {TRADED12} worn tractors were traded and new ones came in. In FY27 only about {A['traded'][0]:.0f} of today's tractors reach 600,000 miles, so the same trucks keep running on older pumps. Tractors bought after March 6 are not in the number.",
          f"Planned changes come to {B['planned'][0]:.0f}, not 300, because some listed tractors lose their pump before their C service. A standby truck takes the slot when one is due that month.",
          f"The {R['scheduled']} planned changes are worth about ${R['plan_value']:,.0f} net from the day of the change through to trade, about ${R['plan_value']/R['scheduled']:,.0f} each, against leaving those pumps alone this year. Most of that falls after FY27."):
    para(ws, r, t, 10); r += 1
r += 1; section(ws, r, "Other cases run the same way"); r += 1
head(ws, r, ["Case", "Road breakdowns", "Low", "High", "Planned changes", "", "", "Total cost", "Low", "High"]); r += 1
for n, t in (("carry_on", "Carry on as we are"), ("new_only", "Stop fitting reman, no planned changes"), ("recommended", "Plan: 25 a month, new pumps only"), ("slots_50", "Same plan with 50 slots a month")):
    z = fc[n]; row(ws, r, [t] + z["road"] + [z["planned"][0], None, None] + z["cost_total"], [None, ONE, INT, INT, INT, None, None, USD, USD, USD]); r += 1
r += 1; section(ws, r, "Expected road breakdowns by duty today and by home shop"); r += 1
head(ws, r, ["Group", "Tractors", "", "", "Carry on", "", "", "Plan", "", ""]); r += 1
for lab, g in [(DN[d], fl[fl.duty == d]) for d in P.DUTIES] + [({"NSH": "Nashville", "ATL": "Atlanta", "DAL": "Dallas"}[s], fl[fl.domicile == s]) for s in ("NSH", "ATL", "DAL")]:
    row(ws, r, [lab, len(g), None, None, g.road_carry_on.sum(), None, None, g.road_recommended.sum()], [None, INT, None, None, ONE, None, None, ONE]); r += 1

# ============ mileage comparison

… (the rest is in the original file)
```

## code/config.py

[Open the file](output/code/config.py) · Python code, 1 KB

```
"""Settings. REBUILT 12/12/2026: the original config.py in this folder was overwritten by mistake and could not be recovered.
Values were inferred from the scripts, the README and the saved intermediate files. They reproduce the saved pump histories and fitted
model exactly. SEED is a guess, so simulated forecasts differ from the saved ones by less than one breakdown."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
IN, OUT, WORK = ROOT / "inputs", ROOT / "output", ROOT / "build"
WORK.mkdir(exist_ok=True)
WO_FILE = IN / "wo_lines_20200701_20260306.csv.gz"
ODO_FILE = IN / "telematics_odometer_monthly.csv.gz"
DUTY_FILE = IN / "duty_assignments.csv"
UNIT_FILE = IN / "unit_master_20260306.xlsx"
COST_FILE = IN / "pump_event_cost_FY27.xlsx"
SYSTEM_START = pd.Timestamp("2020-07-01")
EXTRACT = pd.Timestamp("2026-03-06")
PROGRAM_START = pd.Timestamp("2026-04-01")
PROGRAM_END = pd.Timestamp("2027-03-31")
TRADE_MI, OLD_TRADE_MI, C_INTERVAL = 600_000, 500_000, 50_000
RULE_MI, LATE_RULE_MI, LAST_SWAP_ODO = 200_000, 300_000, 500_000
SLOTS_PER_MONTH, TOW_LINK_DAYS = 25, 7
NEW_PARTS = {"421310-WP", "421310-WPA", "421510-WP", "V-WTRPMP13", "V-WTRPMP15"}
REMAN_PARTS = {"RX-42131", "RX-42151"}
ECM_PARTS = {"045ECM-13", "045ECM-15"}
SEED = 20260309
N_SIM = 3000
```

## code/pumplib.py

[Open the file](output/code/pumplib.py) · Python code, 22 KB

```
"""Shared functions: odometer stitching, truck identity, pump-life likelihood, value functions."""
import numpy as np, pandas as pd
import config as C

DUTIES = ["OTR", "REG", "LOC"]
day = lambda d: pd.Timestamp(d).toordinal()


# ---------------------------------------------------------------- loading
def load_trucks():
    parts = [pd.read_excel(C.UNIT_FILE, sheet_name=s, header=3) for s in ("Active", "Disposed")]
    u = pd.concat(parts, ignore_index=True)
    u.columns = ["unit", "vin", "engine", "model_year", "in_service", "status", "duty_now",
                 "domicile", "disp_date", "disp_reason", "disp_odo"]
    for c in ("in_service", "disp_date"):
        u[c] = pd.to_datetime(u[c])
    assert u.vin.is_unique
    return u


def attach_vin(df, u, date_col):
    """Unit numbers are reused; the truck is whichever VIN held the number on that date."""
    m = df.merge(u[["unit", "vin", "in_service", "disp_date"]], on="unit", how="left")
    m = m[(m[date_col] >= m.in_service) & (m.disp_date.isna() | (m[date_col] <= m.disp_date))]
    assert len(m) == len(df), "some rows matched no truck, or more than one"
    return m.drop(columns=["in_service", "disp_date"])


class Odometer:
    """Life-to-date miles for each VIN on any date. Monthly ECM readings, with resets after an
    ECM change put back, and the title mileage at disposal."""
    def __init__(self, u, wo):
        t = pd.read_csv(C.ODO_FILE, parse_dates=["read_date"]).rename(columns={"unit_no": "unit"})
        t = attach_vin(t, u, "read_date").sort_values(["vin", "read_date"])
        ecm = wo[wo.part_no.isin(C.ECM_PARTS)]
        ecm = {v: s[["opened", "odometer"]].values.tolist() for v, s in ecm.groupby("vin")}
        disp = u.set_index("vin")[["disp_date", "disp_odo"]]
        self.x, self.y, self.resets, self.ecm_jobs = {}, {}, [], sum(map(len, ecm.values()))
        for v, s in t.groupby("vin"):
            d = s.read_date.map(lambda z: z.toordinal()).values.astype(float)
            o = s.odometer_mi.values.astype(float)
            off = np.zeros(len(o))
            for i in np.where(np.diff(o) < 0)[0] + 1:
                hit = [k for dt, k in ecm.get(v, []) if d[i-1] < dt.toordinal() <= d[i]]
                assert hit, f"{v}: odometer fell with no ECM change on file"
                per_day = (hit[0] - o[i-1]) / (d[i] - d[i-1])
                assert 0 <= per_day < 600, f"{v}: ECM write-up odometer looks mis-keyed"
                off[i:] += hit[0]
                self.resets.append((v, hit[0]))
            y = o + off
            if pd.notna(disp.disp_date[v]) and disp.disp_date[v].toordinal() > d[-1]:
                d = np.append(d, disp.disp_date[v].toordinal())
                y = np.append(y, max(disp.disp_odo[v], y[-1]))
            self.x[v], self.y[v] = d, y

    def __call__(self, vin, date):
        x, y = self.x[vin], self.y[vin]
        t = date if isinstance(date, (int, float)) else date.toordinal()
        if t <= x[-1]:
            return float(np.interp(t, x, y))
        return float(y[-1] + self.pace(vin) * (t - x[-1]))

    def pace(self, vin, days=180, since=None):
        x, y = self.x[vin], self.y[vin]
        lo = x[-1] - days
        if since is not None:
            lo = max(lo, since)
        k = int(np.searchsorted(x, lo))
        if len(x) < 2:
            return np.nan
        k = min(k, len(x) - 2)
        return (y[-1] - y[k]) / (x[-1] - x[k])


def load_duty(u):
    q = pd.read_csv(C.DUTY_FILE, parse_dates=["effective_date"]).rename(columns={"unit_no": "unit"})
    return attach_vin(q, u, "effective_date").sort_values(["vin", "effective_date"])


def load_costs():
    """Bryan's sheet, rebuilt from its lines so a changed rate flows through."""
    import openpyxl
    ws = openpyxl.load_workbook(C.COST_FILE).active
    shop, vend, oos, lay = (ws[f"B{r}"].value for r in (5, 6, 7, 8))
    out = {}
    for name, col, rate in (("c_service", "B", shop), ("stand_alone", "C", shop),
                            ("shop", "D", shop), ("road", "E", vend)):
        g = lambda r: ws[f"{col}{r}"].value
        lost = g(16) * oos
        layover = g(16) * lay if name == "road" else 0
        cash = g(11) + g(12) + g(13) * rate + g(15) + layover + g(19)
        out[name] = {"cash": cash, "lost": lost, "total": cash + lost}
    out["reman_saving"] = ws["D11"].value - 338     # note in A22: $338 net of core
    assert out["reman_saving"] == 274
    return out


PACE = {"OTR": 312, "REG": 240, "LOC": 148}     # fleet average miles a day, splits pre-2020 miles by duty


def build_spells(cutoff, u, g, duty, odo):
    """One row per pump per duty spell, with follow-up stopped at the cutoff date."""
    inst = {v_: s.sort_values("opened").to_dict("records") for v_, s in g.groupby("vin")}
    dmap = {v_: list(zip(s.effective_date, s.duty_code)) for v_, s in duty.groupby("vin")}
    rows = []
    for t in u.itertuples():
        end = min(x for x in (t.disp_date, cutoff) if pd.notna(x))
        if max(t.in_service, C.SYSTEM_START) >= end:
            continue
        ev = [e for e in inst.get(t.vin, []) if e["fail_date"] <= end]
        new_era = t.in_service >= C.SYSTEM_START
        pumps = [dict(date=t.in_service if new_era else C.SYSTEM_START, supply="NEW", why="DELIVERY" if new_era else "UNKNOWN",
                      wo="", part="", known=int(new_era))]
        pumps += [dict(date=min(e["opened"], end), supply=e["supply"], why=e["mode"], wo=e["wo_no"], part=e["part_no"], known=1) for e in ev]
        ds = dmap[t.vin]
        pre = dict.fromkeys(DUTIES, 0.0)
        if not new_era:
            seg = [(max(a, t.in_service), min(b, C.SYSTEM_START), d) for (a, d), b in
                   zip(ds, [x[0] for x in ds[1:]] + [C.SYSTEM_START]) if a < C.SYSTEM_START]
            w = [(b - a).days * PACE[d] for a, b, d in seg]
            for (a, b, d), x in zip(seg, w):
                pre[d] += odo(t.vin, C.SYSTEM_START) * x / sum(w)
        for k, p in enumerate(pumps):
            e = ev[k] if k < len(ev) else None
            stop = e["fail_date"] if e else end
            out = e["mode"] if e else ("DISPOSED" if pd.notna(t.disp_date) and t.disp_date <= cutoff else "STILL_RUNNING")
            m0 = odo(t.vin, p["date"])
            marks = [p["date"]] + [a for a, _ in ds if p["date"] < a < stop] + [stop]
            for j in range(len(marks) - 1):
                a, b = marks[j], marks[j+1]
                d = [x for s, x in ds if s <= a][-1]
                last = j == len(marks) - 2
                rows.append(dict(
                    pump_id=f"{t.vin}-{k+1}", vin=t.vin, unit_no=t.unit, engine=t.engine, in_service=t.in_service,
                    pump_no=k+1, supply=p["supply"], installed_at=p["why"], install_date=p["date"], install_known=p["known"],
                    install_wo=p["wo"], install_part=p["part"], duty=d, seg_start=a, seg_end=b,
                    truck_mi_start=round(odo(t.vin, a)), truck_mi_end=round(odo(t.vin, b)),
                    pump_mi_start=round(odo(t.vin, a) - m0), pump_mi_end=round(odo(t.vin, b) - m0),
                    seg_miles=round(odo(t.vin, b)) - round(odo(t.vin, a)),
                    failed=int(last and out in ("ROAD", "SHOP")), removed_for=out if last else "DUTY_CHANGE",
                    removal_wo=(e["wo_no"] if e else "") if last else "", tow_wo=(e["tow_wo"] if e and pd.notna(e["tow_wo"]) else "") if last else "",
                    campaign_batch=int(k == 0 and t.engine == "E13" and pd.Timestamp("2022-02-01") <= t.in_service <= pd.Timestamp("2022-08-31")),
                    pre_mi_OTR=round(pre["OTR"]) if k == 0 else 0, pre_mi_REG=round(pre["REG"]) if k == 0 else 0,
                    pre_mi_LOC=round(pre["LOC"]) if k == 0 else 0))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- pump life model
# Miles are turned into "wear miles": over-the-road miles count 1, Regional miles count phiR and

… (the rest is in the original file)
```

## code/README.txt

[Open the file](output/code/README.txt) · text, 2 KB

```
COOLANT PUMP STUDY: HOW TO RERUN

1. Keep this layout:   <folder>/inputs/        the data pulls and Bryan's cost sheet
                       <folder>/output/code/   these scripts
2. Open config.py. Change the file names, EXTRACT (posted-through date), PROGRAM_START and
   PROGRAM_END, and the trade mileage, slots a month or rule if they have changed.
3. From output/code run:   python run_all.py
   It takes about 8 minutes and rewrites the modeling file, the workbook and the charts.
   Intermediate files go to <folder>/build and can be deleted.

Needs Python 3.11 or later with pandas, numpy, scipy, openpyxl and matplotlib (requirements.txt).
LibreOffice is optional; it stores calculated values in the workbook.

01_build_modeling_file.py   Ties records to VINs, repairs odometers, finds pump changes, matches tows to
                            shop repairs, sets the last complete month, writes pump_modeling_file.csv
02_fit_model.py             Pump-life curves, checks on other factors, three-year back-test
03_policy_and_forecast.py   Mileage comparison, reman vs new, the unit list, the forecast simulation
04_charts.py                Council charts
05_workbook.py              Excel workbook
pumplib.py                  Shared functions
config.py                   Settings

WHEN YOU RERUN
- The script stops with an error if a record matches no truck, a pump work order does not net to one
  pump, a tow has no repair within 7 days (check late March tows), or an odometer drops with no ECM job.
- New pump part numbers must be added to NEW_PARTS or REMAN_PARTS in config.py.
- Once the program is running, planned pump changes need their own reason code. If shops book them as
  PF or UR they will be counted as failures. A new code needs one line in 01_build_modeling_file.py,
  next to CM and WA.
- A few chart and workbook headings name the 200,000-mile rule and the dates. Check them if the answer moves.
- The memo is not produced by the code.
```

## code/requirements.txt

[Open the file](output/code/requirements.txt) · text, 1 KB

```
matplotlib==3.11.2
numpy==2.5.3
openpyxl==3.1.5
pandas==3.0.5
scipy==1.18.1
```

## code/run\_all.py

[Open the file](output/code/run_all.py) · Python code, 1 KB

```
"""Runs the five steps in order. REBUILT 12/12/2026: the original run_all.py was overwritten by mistake."""
import subprocess, sys
from pathlib import Path
for s in ("01_build_modeling_file", "02_fit_model", "03_policy_and_forecast", "04_charts", "05_workbook"):
    subprocess.run([sys.executable, f"{s}.py"], cwd=Path(__file__).parent, check=True)
```

## coolant\_pump\_charts.pdf

[Open the file](output/coolant_pump_charts.pdf) · PDF, 72 KB

```
--- page 1 of 6 ---
0
50
100
150
200
250
300
350
400
Miles on the pump (thousands)
0%
10%
20%
30%
40%
50%
60%
70%
80%
90%
Over the road
56%
Regional
67%
Local
82%
Change here:
200,000 miles
Failed by then:
Over the road 7%
Regional 9%
Local 14%
New pumps rarely fail before 200,000 miles, then they go fast
Share of new pumps that have failed by each mileage, if nobody changes them first
Curves are the fitted model; shading is the 95% range. Work orders July 2020 to October 2025, 1,225 new-pump failures.

--- page 2 of 6 ---
0
25
50
75
100
125
150
175
200
225
Miles since the pump was fitted (thousands)
0%
5%
10%
15%
20%
25%
30%
35%
40%
45%
Reman: 19% failed
by 100,000 miles
New: 1% failed
by 100,000 miles
Reman pumps fail early; new pumps don't
Share of replacement pumps that have failed, by miles since they were fitted (installs since June 2022)
Steps are what happened (Kaplan-Meier), 442 reman and 515 new replacement pumps; stops where fewer than 25 pumps are left. Shading is the 95% range.

--- page 3 of 6 ---
100k
150k
200k
250k
300k
350k
400k
450k
500k
Never
(today)
Change the pump at the first C service at or past this many miles on the pump
$0
$1,000
$2,000
$3,000
$4,000
$5,000
$6,000
$5,064
$3,371
$2,861
$3,116
$3,319
$3,508
$3,833
$4,182
$4,465
$4,724
Road breakdowns
Failures caught in our shops
Planned changes
200,000 miles is the cheapest point to change a pump
Expected pump cost per tractor, new to 600,000-mile trade, by the mileage at which we change it at a C service
Fleet mix of duties. 200,000 is also the low point for each duty on its own. Costs: B. Sullivan sheet, rev. 02/20/2026, out-of-service time included.

--- page 4 of 6 ---
Carry on
as we are
Do the plan
0
25
50
75
100
125
150
175
200
168
144 to 194
116
95 to 138
Pump road breakdowns
Carry on
as we are
Do the plan
$0k
$200k
$400k
$600k
$800k
$1,000k
$1,200k
Road $870k
Shop $183k
$1,053k
range $930k to $1,185k
Road $600k
Shop $148k
Planned $286k
$1,034k
range $925k to $1,149k
Total pump cost, out-of-service time included
The plan: about 50 fewer pump road breakdowns in year one
FY27 (April 2026 to March 2027), the 1,431 tractors we own today. Lines show the 95% range.
Year one costs about the same either way: the planned changes are paid for up front, and most of the benefit comes after March 2027.

--- page 5 of 6 ---
Apr
2026
May
Jun
Jul
Aug
Sep
Oct
Nov
Dec
Jan
2027
Feb
Mar
0
5
10
15
20
25
10
16
5
12
12
12
9
11
8
18
11
6
6
6
11
7
5
8
10
10
8
6
7
9
9
3
9
6
8
5
6
4
9
1
7
10
Nashville (130)
Atlanta (93)
Dallas (77)
The first year: 25 pump jobs a month, biggest savings first
Planned pump changes at C services, by the tractor's home shop
300 tractors, each with at least 228,000 miles on the pump by then. Month is when each should reach its C service. Unit numbers are in the workbook.

--- page 6 of 6 ---
Nov 2022 to
Oct 2023
Nov 2023 to
Oct 2024
Nov 2024 to
Oct 2025
0
25
50
75
100
125
150
175
200
Pump road breakdowns
154
148
150
135
136
127
Forecast and range
Actual
Would this have called the last three years? Yes, slightly high
Each year: model fitted only on earlier data, then compared with the road breakdowns that followed
Tractors owned at the start of each year. Dots are the forecast, lines its 95% range, diamonds what happened.
```

## coolant\_pump\_workbook.xlsx

[Open the file](output/coolant_pump_workbook.xlsx) · Excel workbook, 86 KB

**Sheet: FY27 forecast**

| FY27 forecast: pump failures and dollars |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| April 1, 2026 to March 31, 2027, the 1,431 tractors owned on March 6, 2026. Trade at 600,000 miles. |   |   |   |   |   |   |   |   |   |
|   | Carry on as we are | Low | High | Recommended plan | Low | High | Difference | Low | High |
| Road breakdowns, coolant pump | 168.427 | 144 | 194 | 116.034 | 95 | 138 | -52.3933 | -66 | -40 |
| Failures caught in our shops | 122.627 | 100 | 147 | 86.048 | 67 | 106 | -36.5793 | -48 | -25 |
| of which repaired with a reman pump | 101.096 | 80 | 123 | 0 | 0 | 0 | -101.096 |   |   |
| Planned changes at a C service | 0 | 0 | 0 | 291.051 | 283 | 298.025 | 291.051 |   |   |
| Road breakdown cost | 870416 | 744178 | 1,002,572.60 | 599652 | 490950 | 713170 | -270764 |   |   |
| Shop repair cost | 183072 | 149138 | 218962 | 147899 | 115160 | 182193 | -35172.3 |   |   |
| Planned change cost | 0 | 0 | 0 | 286277 | 278359 | 293137 | 286277 |   |   |
| Total pump cost, fully loaded | 1,053,487.26 | 929901 | 1,184,886.85 | 1,033,828.85 | 924746 | 1,149,183.88 | -19658.4 | -89894.8 | 45549.3 |
| of which contribution lost while out of service | 306999 | 271126 | 344684 | 212233 | 181582 | 245312 | -94766 |   |   |
| of which cash spent | 746488 | 658216 | 840447 | 821596 | 743289 | 903841 | 75107.6 | 24945.4 | 121982 |
| Low and High are the 2.5th and 97.5th percentiles of 3,000 simulated years. They cover chance and uncertainty in the pump-life curves. They do not cover a change in fleet size, trade policy or cost rates. Lows and highs of separate lines do not add. |   |   |   |   |   |   |   |   |   |
| Why carry-on (168) is above last year: in the 12 months to October 2025 the ledger shows 129 pump road breakdowns on every tractor we ran. In that year 258 worn tractors were traded and new ones came in. In FY27 only about 13 of today's tractors reach 600,000 miles, so the same trucks keep running … |   |   |   |   |   |   |   |   |   |
| Planned changes come to 291, not 300, because some listed tractors lose their pump before their C service. A standby truck takes the slot when one is due that month. |   |   |   |   |   |   |   |   |   |
| The 300 planned changes are worth about \$266,549 net from the day of the change through to trade, about \$888 each, against leaving those pumps alone this year. Most of that falls after FY27. |   |   |   |   |   |   |   |   |   |
| Other cases run the same way |   |   |   |   |   |   |   |   |   |
| Case | Road breakdowns | Low | High | Planned changes |   |   | Total cost | Low | High |
| Carry on as we are | 168.427 | 144 | 194 | 0 |   |   | 1,053,487.26 | 929901 | 1,184,886.85 |
| Stop fitting reman, no planned changes | 162.44 | 139 | 187 | 0 |   |   | 1,042,760.73 | 921191 | 1,170,877.57 |
| Plan: 25 a month, new pumps only | 116.034 | 95 | 138 | 291.051 |   |   | 1,033,828.85 | 924746 | 1,149,183.88 |
| Same plan with 50 slots a month | 89.603 | 71 | 109 | 580.975 |   |   | 1,149,799.78 | 1,054,817.20 | 1,250,405.34 |
| Expected road breakdowns by duty today and by home shop |   |   |   |   |   |   |   |   |   |
| Group | Tractors |   |   | Carry on |   |   | Plan |   |   |
| Over the road | 550 |   |   | 70.9603 |   |   | 49.1127 |   |   |
| Regional | 454 |   |   | 64.996 |   |   | 41.5093 |   |   |
| Local | 427 |   |   | 32.471 |   |   | 25.412 |   |   |
| Nashville | 674 |   |   | 77.278 |   |   | 54.3303 |   |   |
| Atlanta | 402 |   |   | 48.1133 |   |   | 32.5097 |   |   |
| Dallas | 355 |   |   | 43.036 |   |   | 29.194 |   |   |

**Sheet: Unit list year 1**

| Who goes first: 300 planned pump changes, April 2026 to March 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 a month, done while the truck is in for its C service. Work down the list. Fit a new pump. If the pump was changed since March 6, skip the truck and use the Standby sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Month | Unit | Home shop | Duty | Engine | Odometer 3/6/26 | C service due at | About when | Pump miles 3/6/26 | Pump miles at C | Chance it fails in FY27 if left | Saving from the change | VIN | Note |
| 1 | 2026-04-01 | 5265 | NSH | OTR | E15 | 390735 | 400000 | 2026-04-06 | 390619 | 399884 | 0.659 | 2143.65 | 1H9CBR2A2NN584286 |   |
| 2 | 2026-04-01 | 4990 | ATL | REG | E15 | 490439 | 500000 | 2026-04-14 | 490374 | 499935 | 0.795 | 2037.16 | 1H9CBFUPZMN574740 | Check for an unposted road invoice |
| 3 | 2026-04-01 | 4964 | DAL | REG | E15 | 486840 | 500000 | 2026-04-25 | 486803 | 499963 | 0.8224 | 1892.37 | 1H9CBE11RMN573889 | Check for an unposted road invoice |
| 4 | 2026-04-01 | 4963 | DAL | REG | E15 | 390857 | 400000 | 2026-04-15 | 390705 | 399848 | 0.6351 | 1778.01 | 1H9CB3187MN573852 |   |
| 5 | 2026-04-01 | 5440 | ATL | OTR | E13 | 341339 | 350000 | 2026-04-03 | 341237 | 349898 | 0.5723 | 1730.65 | 1H9ABXTCHPN590169 |   |
| 6 | 2026-04-01 | 5148 | ATL | LOC | E13 | 493566 | 500000 | 2026-04-11 | 493551 | 499985 | 0.7349 | 1723.72 | 1H9ABTVJNMN580290 |   |
| 7 | 2026-04-01 | 3539 | NSH | OTR | E15 | 335374 | 350000 | 2026-04-16 | 335282 | 349908 | 0.6357 | 1682.75 | 1H9CB27G8PN593351 |   |
| 8 | 2026-04-01 | 5326 | DAL | REG | E15 | 392489 | 400000 | 2026-04-03 | 392373 | 399884 | 0.6622 | 1662.76 | 1H9CBMK46NN586543 |   |
| 9 | 2026-04-01 | 5439 | DAL | REG | E15 | 389275 | 400000 | 2026-04-13 | 389180 | 399905 | 0.6815 | 1598.38 | 1H9CBPXJ7PN590132 |   |
| 10 | 2026-04-01 | 5300 | DAL | OTR | E15 | 385250 | 400000 | 2026-04-25 | 385102 | 399852 | 0.6369 | 1571.33 | 1H9CBKNVRNN585729 |   |
| 11 | 2026-04-01 | 4966 | NSH | LOC | E15 | 394861 | 400000 | 2026-04-06 | 394814 | 399953 | 0.5875 | 1512.66 | 1H9CBE8Y9MN573963 |   |
| 12 | 2026-04-01 | 4773 | NSH | LOC | E13 | 445550 | 450000 | 2026-04-03 | 338576 | 343026 | 0.478 | 1474.8 | 1H9ABYX17LN567784 |   |
| 13 | 2026-04-01 | 5364 | NSH | REG | E15 | 340383 | 350000 | 2026-04-18 | 340256 | 349873 | 0.469 | 1151.97 | 1H9CBS5EDNN587838 |   |
| 14 | 2026-04-01 | 5470 | NSH | REG | E13 | 336419 | 350000 | 2026-04-27 | 336347 | 349928 | 0.5441 | 1135.88 | 1H9ABRS39PN591205 |   |
| 15 | 2026-04-01 | 5401 | NSH | REG | E13 | 342419 | 350000 | 2026-04-10 | 342386 | 349967 | 0.4479 | 1125.32 | 1H9ABNEU5NN588948 |   |
| 16 | 2026-04-01 | 5535 | NSH | OTR | E15 | 291710 | 300000 | 2026-04-03 | 291679 | 299969 | 0.4299 | 1115.26 | 1H9CB63JFPN593462 |   |
| 17 | 2026-04-01 | 5467 | DAL | REG | E13 | 339284 | 350000 | 2026-04-19 | 339185 | 349901 | 0.4902 | 1092.18 | 1H9AB6C25PN591131 |   |
| 18 | 2026-04-01 | 5597 | DAL | OTR | E13 | 283980 | 300000 | 2026-04-25 | 283858 | 299878 | 0.4541 | 1085.89 | 1H9ABYYWAPN595571 |   |
| 19 | 2026-04-01 | 5560 | NSH | OTR | E15 | 284611 | 300000 | 2026-04-23 | 284527 | 299916 | 0.4543 | 1084.03 | 1H9CBSB3YPN594350 |   |
| 20 | 2026-04-01 | 5653 | ATL | OTR | E13 | 281852 | 300000 | 2026-04-29 | 281815 | 299963 | 0.4749 | 1064.32 | 1H9ABX359PN597495 |   |
| 21 | 2026-04-01 | 3955 | DAL | LOC | E15 | 394678 | 400000 | 2026-04-13 | 275488 | 280810 | 0.5719 | 1013.98 | 1H9CBY83WJN541699 | Pump age not on record; miles are since July 2020 at least |
| 22 | 2026-04-01 | 5473 | ATL | REG | E15 | 289843 | 300000 | 2026-04-12 | 289776 | 299933 | 0.4954 | 785.934 | 1H9CBHKVUPN591353 |   |
| 23 | 2026-04-01 | 5456 | NSH | REG | E13 | 290778 | 300000 | 2026-04-10 | 290763 | 299985 | 0.481 | 778.908 | 1H9ABN5G7PN590798 |   |
| 24 | 2026-04-01 | 5280 | DAL | REG | E13 | 288456 | 300000 | 2026-04-24 | 288438 | 299982 | 0.4206 | 759.17 | 1H9ABRZHWNN584915 |   |
| 25 | 2026-04-01 | 5697 | ATL | OTR | E13 | 240815 | 250000 | 2026-04-04 | 240702 | 249887 | 0.3503 | 691.192 | 1H9AB8R4HRN599049 |   |
| 26 | 2026-05-01 | 5492 | DAL | OTR | E15 | 378257 | 400000 | 2026-05-07 | 378233 | 399976 | 0.7123 | 2013.96 | 1H9CBA2VDPN591945 |   |
| 27 | 2026-05-01 | 5446 | NSH | OTR | E13 | 376693 | 400000 | 2026-05-17 | 376600 | 399907 | 0.6735 | 1985.33 | 1H9AB8020PN590354 |   |
| 28 | 2026-05-01 | 5511 | NSH | OTR | E13 | 377475 | 400000 | 2026-05-12 | 377330 | 399855 | 0.6954 | 1981.3 | 1H9ABSCVEPN592648 |   |
| 29 | 2026-05-01 | 5466 | NSH | OTR | E15 | 375715 | 400000 | 2026-05-11 | 375582 | 399867 | 0.7382 | 1963.63 | 1H9CB8XL4PN591094 |   |
| 30 | 2026-05-01 | 5515 | NSH | OTR | E15 | 374939 | 400000 | 2026-05-07 | 374894 | 399955 | 0.7799 | 1952.72 | 1H9CB2EMTPN592796 | Check for an unposted road invoice |
| 31 | 2026-05-01 | 5013 | ATL | REG | E13 | 432877 | 450000 | 2026-05-11 | 432781 | 449904 | 0.7815 | 1865.67 | 1H9AB0U4JMN575517 | Check for an unposted road invoice |
| 32 | 2026-05-01 | 4945 | NSH | REG | E15 | 434580 | 450000 | 2026-05-21 | 434443 | 449863 | 0.6221 | 1854.04 | 1H9CBWTE4MN573223 |   |
| 33 | 2026-05-01 | 5004 | ATL | REG | E15 | 431751 | 450000 | 2026-05-25 | 431641 | 449890 | 0.6907 | 1813.46 | 1H9CBK2NHMN575184 | Check for an unposted road invoice |
| 34 | 2026-05-01 | 3127 | NSH | REG | E13 | 431800 | 450000 | 2026-05-31 | 431779 | 449979 | 0.6382 | 1782.96 | 1H9AB1FWDMN576368 |   |
| 35 | 2026-05-01 | 5591 | DAL | OTR | E15 | 329869 | 350000 | 2026-05-01 | 329772 | 349903 | 0.6266 | 1654.45 | 1H9CBT7XBPN595349 |   |
| 36 | 2026-05-01 | 5502 | NSH | OTR | E13 | 330405 | 350000 | 2026-05-06 | 330303 | 349898 | 0.5633 | 1626.15 | 1H9ABX98JPN592241 |   |
| 37 | 2026-05-01 | 5582 | ATL | OTR | E13 | 321969 | 350000 | 2026-05-23 | 321864 | 349895 | 0.6064 | 1581.93 | 1H9AB5U6UPN595053 |   |
| 38 | 2026-05-01 | 5527 | ATL | OTR | E13 | 321135 | 350000 | 2026-05-25 | 321043 | 349908 | 0.6118 | 1573.98 | 1H9ABJTEXPN593203 |   |
| 39 | 2026-05-01 | 4323 | ATL | LOC | E13 | 391094 | 400000 | 2026-05-01 | 331988 | 340894 | 0.6363 | 1530.33 | 1H9ABWZMEKN553687 | Pump age not on record; miles are since July 2020 at least |
| 40 | 2026-05-01 | 5408 | NSH | OTR | E15 | 379506 | 400000 | 2026-05-12 | 379415 | 399909 | 0.648 | 1518.13 | 1H9CBKCXANN589170 |   |
| 41 | 2026-05-01 | 5490 | NSH | REG | E13 | 379553 | 400000 | 2026-05-13 | 379497 | 399944 | 0.6943 | 1477.1 | 1H9ABAK00PN591908 |   |
| 42 | 2026-05-01 | 5379 | ATL | OTR | E13 | 374640 | 400000 | 2026-05-31 | 374627 | 399987 | 0.6209 | 1456.46 | 1H9ABAG2LNN588319 |   |
| 43 | 2026-05-01 | 4047 | NSH | LOC | E15 | 440166 | 450000 | 2026-05-13 | 312014 | 321848 | 0.6709 | 1248.42 | 1H9CBMBP6JN544918 | Pump age not on record; miles are since July 2020 at least |
| 44 | 2026-05-01 | 5183 | NSH | REG | E15 | 331704 | 350000 | 2026-05-21 | 331691 | 349987 | 0.5353 | 1210.51 | 1H9CB9SA6NN581659 |   |
| 45 | 2026-05-01 | 4946 | NSH | LOC | E13 | 488191 | 500000 | 2026-05-26 | 488084 | 499893 | 0.6315 | 1178.9 | 1H9ABMMYKMN573260 |   |
| 46 | 2026-05-01 | 5486 | NSH | OTR | E15 | 332049 | 350000 | 2026-05-07 | 331923 | 349874 | 0.5205 | 1114.34 | 1H9CBVYDBPN591760 |   |
| 47 | 2026-05-01 | 5140 | NSH | REG | E13 | 481275 | 500000 | 2026-05-21 | 329188 | 347913 | 0.4797 | 1048.17 | 1H9ABRVPPMN580031 |   |
| 48 | 2026-05-01 | 5313 | DAL | OTR | E13 | 427883 | 450000 | 2026-05-17 | 271962 | 294079 | 0.4126 | 1044.89 | 1H9ABCY0JNN586136 |   |
| 49 | 2026-05-01 | 5119 | NSH | LOC | E15 | 437839 | 450000 | 2026-05-31 | 437767 | 449928 | 0.5327 | 1002.58 | 1H9CBAK6VMN579291 |   |
| 50 | 2026-05-01 | 4944 | NSH | LOC | E15 | 436730 | 450000 | 2026-05-27 | 436698 | 449968 | 0.6156 | 971.736 | 1H9CBY5RGMN573186 |   |
| 51 | 2026-06-01 | 4824 | ATL | REG | E15 | 478847 | 500000 | 2026-06-24 | 466491 | 487644 | 0.691 | 1694.31 | 1H9CBK04LLN569338 | Pump age not on record; miles are since July 2020 at least; Check for an unposted road invoice |
| 52 | 2026-06-01 | 3214 | DAL | REG | E13 | 473041 | 500000 | 2026-06-27 | 472990 | 499949 | 0.7659 | 1636.57 | 1H9ABGTKDMN575887 | Check for an unposted road invoice |
| 53 | 2026-06-01 | 5212 | DAL | REG | E15 | 422892 | 450000 | 2026-06-28 | 422817 | 449925 | 0.6644 | 1604.01 | 1H9CB4NBCNN582510 |   |
| 54 | 2026-06-01 | 5178 | DAL | REG | E15 | 472900 | 500000 | 2026-06-27 | 472810 | 499910 | 0.7509 | 1603.69 | 1H9CB6MSWNN581400 | Check for an unposted road invoice |
| 55 | 2026-06-01 | 3866 | ATL | REG | E15 | 422111 | 450000 | 2026-06-30 | 421976 | 449865 | 0.6622 | 1602.99 | 1H9CB69Y2NN584471 |   |
| 56 | 2026-06-01 | 5019 | DAL | REG | E15 | 379067 | 400000 | 2026-06-03 | 378938 | 399871 | 0.6315 | 1583.15 | 1H9CB0WF6MN575665 |   |
| 57 | 2026-06-01 | 5675 | ATL | OTR | E15 | 306695 | 350000 | 2026-06-29 | 306664 | 349969 | 0.5999 | 1517.98 | 1H9CBEVYYPN598198 |   |

… (243 more rows in the original file)

**Sheet: Mileage comparison**

| At what mileage should we change a pump? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Expected cost per tractor, new to a 600,000-mile trade. Rule: change at the first C service with 200,000 or more miles on the pump, any duty. At the 550,000 C, only if it has 300,000 or more. |   |   |   |   |   |   |   |   |   |   |
| Fleet mix (50% over-the-road, 32% regional, 18% local miles) |   |   |   |   |   |   |   |   |   |   |
| Duty | Change at (pump miles) | Road breakdowns | Shop failures | Planned changes | Cost per tractor | Low | High | Saving vs run to failure | Low | High |
| Fleet mix | Run to failure | 0.7502 | 0.4931 | 0 | 4724.39 | 4581.67 | 4893.06 | 0 | 0 | 0 |
| Fleet mix | 100000 | 0.0292 | 0.0207 | 4.9586 | 5063.56 | 5029.1 | 5108.49 | -339.163 | -474.206 | -198.966 |
| Fleet mix | 150000 | 0.0812 | 0.0576 | 2.8997 | 3370.79 | 3296.99 | 3463.61 | 1353.6 | 1231.75 | 1485.5 |
| Fleet mix | 200000 | 0.1657 | 0.1174 | 1.8327 | 2860.89 | 2741.82 | 3014.56 | 1863.5 | 1757.94 | 1987.09 |
| Fleet mix | 250000 | 0.2389 | 0.1685 | 1.6187 | 3116.25 | 2989.25 | 3269.02 | 1608.14 | 1511.04 | 1717.23 |
| Fleet mix | 300000 | 0.4084 | 0.2842 | 0.7325 | 3319.29 | 3159.17 | 3522.82 | 1405.1 | 1322.72 | 1502.35 |
| Fleet mix | 350000 | 0.469 | 0.3259 | 0.5328 | 3507.93 | 3343.39 | 3731.01 | 1216.46 | 1139.13 | 1311.08 |
| Fleet mix | 400000 | 0.5483 | 0.3767 | 0.358 | 3833.26 | 3662.69 | 4043.63 | 891.135 | 829.043 | 957.788 |
| Fleet mix | 450000 | 0.627 | 0.4244 | 0.2159 | 4182.13 | 4012.88 | 4377.04 | 542.267 | 498.382 | 581.142 |
| Fleet mix | 500000 | 0.6893 | 0.4602 | 0.1139 | 4465.14 | 4297.35 | 4642.45 | 259.25 | 232.94 | 286.603 |
| Over the road, held in that duty for life |   |   |   |   |   |   |   |   |   |   |
| Duty | Change at (pump miles) | Road breakdowns | Shop failures | Planned changes | Cost per tractor | Low | High | Saving vs run to failure | Low | High |
| Over the road | Run to failure | 0.7696 | 0.3746 | 0 | 4620.95 | 4355.17 | 4824.4 | 0 | 0 | 0 |
| Over the road | 100000 | 0.0255 | 0.0124 | 4.9685 | 5039.99 | 5009.94 | 5078.59 | -419.043 | -657.786 | -226.612 |
| Over the road | 150000 | 0.0709 | 0.0345 | 2.9235 | 3301.11 | 3237.31 | 3379.55 | 1319.84 | 1111.54 | 1509.5 |
| Over the road | 200000 | 0.1452 | 0.0707 | 1.8715 | 2712.78 | 2607.06 | 2840.32 | 1908.17 | 1733.81 | 2093.35 |
| Over the road | 250000 | 0.211 | 0.1027 | 1.7021 | 2941.14 | 2810.56 | 3074.1 | 1679.81 | 1527.25 | 1836.07 |
| Over the road | 300000 | 0.3703 | 0.1803 | 0.7889 | 2999.41 | 2788.99 | 3200.31 | 1621.54 | 1499.76 | 1740.77 |
| Over the road | 350000 | 0.426 | 0.2074 | 0.6115 | 3159.24 | 2929.64 | 3377.96 | 1461.71 | 1344.23 | 1571.88 |
| Over the road | 400000 | 0.5098 | 0.2482 | 0.4414 | 3495.25 | 3246.72 | 3726.26 | 1125.7 | 1013.74 | 1210.95 |
| Over the road | 450000 | 0.6015 | 0.2928 | 0.2879 | 3895.01 | 3637.19 | 4142.18 | 725.939 | 633.584 | 796.338 |
| Over the road | 500000 | 0.6813 | 0.3316 | 0.1646 | 4252.74 | 3989.76 | 4488.64 | 368.206 | 307.82 | 413.317 |
| Regional, held in that duty for life |   |   |   |   |   |   |   |   |   |   |
| Duty | Change at (pump miles) | Road breakdowns | Shop failures | Planned changes | Cost per tractor | Low | High | Saving vs run to failure | Low | High |

… (the rest is in the original file)

## memo\_coolant\_pumps.docx

[Open the file](output/memo_coolant_pumps.docx) · Word document, 39 KB

**Memorandum**

**To:** Crystal Stallworth, Maintenance

**From:** Fleet Analytics

**Copy:** Timothy Hollis, Andrew Goldberg, Logan Lockhart

**Date:** March 16, 2026

**Re:** Coolant pumps: scheduled changes, reman, and the FY27 forecast

**Yes, change pumps on a schedule.** Do it at the first C service where the pump has 200,000 miles or more, on every tractor, whatever its duty. Fit new pumps, and stop fitting reman. With 25 jobs a month, that should take about 50 pump breakdowns off the road in FY27, for about the same total cost as carrying on.

##### Why 200,000 miles, and why one number

New pumps wear out. By 200,000 miles, 7% have failed over the road, 9% in regional and 14% in local. By 400,000 miles it is 56%, 67% and 82%. A planned change in the C bay costs \$984. A road breakdown costs \$5,168.

Over a tractor’s life to trade, the 200,000-mile rule costs about \$2,860 in pumps, against \$4,720 if we run them to failure. Road breakdowns drop from 75 to 17 per 100 tractors. Local miles are about 24% harder on a pump than over-the-road miles, but 200,000 is still the cheapest C service for all three duties.

Andrew’s 600,000-mile trade point matters here. At the old 500,000 the best number was 250,000. One exception: at the 550,000-mile C service, change the pump only if it has 300,000 or more on it, because the tractor is about to be traded.

##### Reman: stop

Since June 2022, 19% of reman pumps have failed within 100,000 miles, against 1% of new replacement pumps. The gap holds in every duty. Reman saves \$274 at the counter, but once the schedule is running it costs about \$430 more per repair by trade (range \$170 to \$650). Two details for the shops:

- Use up leftover reman stock on tractors past 550,000 miles, where it makes little difference.

- Leave the 217 reman pumps already on trucks until they fail. Their risk does not climb with miles, at least up to 200,000. Few have run longer than that.

##### FY27 forecast, for the 1,431 tractors we own today

|                              | **Carry on as we are**                     | **Recommended plan**                       |
|------------------------------|--------------------------------------------|--------------------------------------------|
| **Pump road breakdowns**     | **168 (144 to 194)**                       | **116 (95 to 138)**                        |
| Failures caught in our shops | 123 (100 to 147)                           | 86 (67 to 106)                             |
| Planned changes              | 0                                          | 291 (283 to 298)                           |
| Road breakdown dollars       | \$870,000 (\$744,000 to \$1,003,000)       | \$600,000 (\$491,000 to \$713,000)         |
| **Total pump cost**          | **\$1,053,000 (\$930,000 to \$1,185,000)** | **\$1,034,000 (\$925,000 to \$1,149,000)** |
| Cash part of the total       | \$746,000 (\$658,000 to \$840,000)         | \$822,000 (\$743,000 to \$904,000)         |

Ranges are 95%. Totals include \$780 a day for trucks out of service; cash leaves that out.

**Year one does not save cash. It costs about \$75,000 more,** because we pay for the changes up front. The 300 changes are worth about \$267,000 net by the time those tractors are traded, and most of that comes after March 2027.

Carrying on looks worse than last year’s 129 breakdowns because almost none of today’s tractors will reach 600,000 miles in FY27. Last year 258 worn ones were traded out. This year they stay, on older pumps.

##### Who goes first

The workbook lists 300 tractors by unit number, 25 a month, each timed to its own C service and ranked by dollars saved. All have at least 228,000 miles on the pump by then. There are 150 standby trucks for when a slot opens.

**Twenty-five a month is not enough to keep to the rule.** 854 tractors meet it at a C service this year, and the steady need is about 31 a month. With 50 a month, FY27 road breakdowns would be about 90, for about \$116,000 more than the 25-a-month plan in that year.

##### What I need from you

- **Your go-ahead on the rule and on new pumps only,** so the shops can start April 1. Another 82 tractors that meet the rule have a C service due in March. They are on their own sheet if Logan can start early.

- **Can Logan find more than 25 slots?** The case for it is above.

- **A new reason code from Michelle for a planned pump change.** If shops book these as PF or UR, next quarter’s rerun will count them as failures.

##### How far to trust this

I ran the same method on each of the last three years using only earlier data. Actual breakdowns landed inside the range every time, and the forecasts ran 7% high overall. Counts here include 205 breakdowns since 2020 that were towed in and finished by us; they are coded UR, so a count of vendor work orders misses them. About 14 recent road jobs have not been invoiced yet, and about 8 of those are likely on the list, so have the shop check the pump before changing it. On cash alone, 200,000 still wins for the fleet, though over-the-road tractors on their own would go to 300,000.

## pump\_modeling\_file.csv

[Open the file](output/pump_modeling_file.csv) · CSV table, 921 KB

| pump\_id | vin | unit\_no | engine | in\_service | pump\_no | supply | installed\_at | install\_date | install\_known | install\_wo | install\_part | duty | seg\_start | seg\_end | truck\_mi\_start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1H9ABEK7NPN593536-1 | 1H9ABEK7NPN593536 | 3105 | E13 | 2023-08-18 | 1 | NEW | DELIVERY | 2023-08-18 | 1 |   |   | REG | 2023-08-18 | 2025-10-31 | 35 |
| 1H9AB4FB7MN571854-1 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021-05-12 | 1 | NEW | DELIVERY | 2021-05-12 | 1 |   |   | OTR | 2021-05-12 | 2024-03-12 | 153 |
| 1H9AB4FB7MN571854-2 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021-05-12 | 2 | NEW | ROAD | 2024-03-12 | 1 | R1276189 | V-WTRPMP13 | OTR | 2024-03-12 | 2024-07-18 | 305963 |
| 1H9AB4FB7MN571854-2 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021-05-12 | 2 | NEW | ROAD | 2024-03-12 | 1 | R1276189 | V-WTRPMP13 | REG | 2024-07-18 | 2025-10-31 | 346154 |
| 1H9CBKF1DMN574888-1 | 1H9CBKF1DMN574888 | 3125 | E15 | 2021-07-19 | 1 | NEW | DELIVERY | 2021-07-19 | 1 |   |   | REG | 2021-07-19 | 2025-06-25 | 103 |
| 1H9CBKF1DMN574888-2 | 1H9CBKF1DMN574888 | 3125 | E15 | 2021-07-19 | 2 | REMAN | ROAD | 2025-06-26 | 1 | W1302118 | RX-42151 | REG | 2025-06-26 | 2025-10-31 | 330078 |
| 1H9AB1FWDMN576368-1 | 1H9AB1FWDMN576368 | 3127 | E13 | 2021-08-20 | 1 | NEW | DELIVERY | 2021-08-20 | 1 |   |   | OTR | 2021-08-20 | 2024-08-10 | 21 |
| 1H9AB1FWDMN576368-1 | 1H9AB1FWDMN576368 | 3127 | E13 | 2021-08-20 | 1 | NEW | DELIVERY | 2021-08-20 | 1 |   |   | REG | 2024-08-10 | 2025-10-31 | 306970 |
| 1H9CBEYR8NN583953-1 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022-06-21 | 1 | NEW | DELIVERY | 2022-06-21 | 1 |   |   | OTR | 2022-06-21 | 2024-02-26 | 61 |
| 1H9CBEYR8NN583953-1 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022-06-21 | 1 | NEW | DELIVERY | 2022-06-21 | 1 |   |   | LOC | 2024-02-26 | 2025-10-31 | 210694 |
| 1H9CBWCLLMN575924-1 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021-08-16 | 1 | NEW | DELIVERY | 2021-08-16 | 1 |   |   | OTR | 2021-08-16 | 2024-01-17 | 121 |
| 1H9CBWCLLMN575924-1 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021-08-16 | 1 | NEW | DELIVERY | 2021-08-16 | 1 |   |   | REG | 2024-01-17 | 2024-04-22 | 299690 |
| 1H9CBWCLLMN575924-2 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021-08-16 | 2 | NEW | ROAD | 2024-04-22 | 1 | R1278382 | V-WTRPMP15 | REG | 2024-04-22 | 2024-12-16 | 322285 |
| 1H9CBWCLLMN575924-2 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021-08-16 | 2 | NEW | ROAD | 2024-04-22 | 1 | R1278382 | V-WTRPMP15 | LOC | 2024-12-16 | 2025-10-31 | 378113 |
| 1H9ABTRAFMN578588-1 | 1H9ABTRAFMN578588 | 3138 | E13 | 2021-10-05 | 1 | NEW | DELIVERY | 2021-10-05 | 1 |   |   | LOC | 2021-10-05 | 2025-10-31 | 69 |
| 1H9ABUDBYNN582991-1 | 1H9ABUDBYNN582991 | 3141 | E13 | 2022-05-14 | 1 | NEW | DELIVERY | 2022-05-14 | 1 |   |   | OTR | 2022-05-14 | 2023-10-07 | 105 |
| 1H9ABUDBYNN582991-2 | 1H9ABUDBYNN582991 | 3141 | E13 | 2022-05-14 | 2 | NEW | CAMPAIGN | 2023-10-07 | 1 | W1267464 | 421310-WPA | OTR | 2023-10-07 | 2025-10-31 | 151478 |
| 1H9ABV8H4NN585359-1 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022-06-30 | 1 | NEW | DELIVERY | 2022-06-30 | 1 |   |   | OTR | 2022-06-30 | 2023-12-16 | 32 |
| 1H9ABV8H4NN585359-2 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022-06-30 | 2 | NEW | CAMPAIGN | 2023-12-16 | 1 | W1271463 | 421310-WPA | OTR | 2023-12-16 | 2024-11-05 | 155629 |
| 1H9ABV8H4NN585359-2 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022-06-30 | 2 | NEW | CAMPAIGN | 2023-12-16 | 1 | W1271463 | 421310-WPA | REG | 2024-11-05 | 2025-10-31 | 249418 |
| 1H9AB3W4ZRN601158-1 | 1H9AB3W4ZRN601158 | 3155 | E13 | 2024-04-27 | 1 | NEW | DELIVERY | 2024-04-27 | 1 |   |   | OTR | 2024-04-27 | 2025-10-31 | 90 |
| 1H9CBNN0MMN574481-1 | 1H9CBNN0MMN574481 | 3156 | E15 | 2021-07-15 | 1 | NEW | DELIVERY | 2021-07-15 | 1 |   |   | OTR | 2021-07-15 | 2025-06-20 | 101 |
| 1H9CBNN0MMN574481-1 | 1H9CBNN0MMN574481 | 3156 | E15 | 2021-07-15 | 1 | NEW | DELIVERY | 2021-07-15 | 1 |   |   | REG | 2025-06-20 | 2025-10-31 | 433421 |
| 1H9CBUJX5NN587542-1 | 1H9CBUJX5NN587542 | 3158 | E15 | 2022-09-06 | 1 | NEW | DELIVERY | 2022-09-06 | 1 |   |   | OTR | 2022-09-06 | 2024-10-03 | 94 |
| 1H9CBUJX5NN587542-1 | 1H9CBUJX5NN587542 | 3158 | E15 | 2022-09-06 | 1 | NEW | DELIVERY | 2022-09-06 | 1 |   |   | REG | 2024-10-03 | 2025-10-31 | 244953 |
| 1H9AB7PAMPN597828-1 | 1H9AB7PAMPN597828 | 3191 | E13 | 2023-11-18 | 1 | NEW | DELIVERY | 2023-11-18 | 1 |   |   | OTR | 2023-11-18 | 2025-10-31 | 101 |
| 1H9CB0TWNPN596718-1 | 1H9CB0TWNPN596718 | 3194 | E15 | 2023-10-04 | 1 | NEW | DELIVERY | 2023-10-04 | 1 |   |   | OTR | 2023-10-04 | 2025-10-31 | 28 |
| 1H9ABRE7RNN584952-1 | 1H9ABRE7RNN584952 | 3200 | E13 | 2022-06-28 | 1 | NEW | DELIVERY | 2022-06-28 | 1 |   |   | LOC | 2022-06-28 | 2023-12-16 | 101 |
| 1H9ABRE7RNN584952-2 | 1H9ABRE7RNN584952 | 3200 | E13 | 2022-06-28 | 2 | NEW | CAMPAIGN | 2023-12-16 | 1 | W1271461 | 421310-WPA | LOC | 2023-12-16 | 2025-10-31 | 85918 |
| 1H9CBJJN9SN617327-1 | 1H9CBJJN9SN617327 | 3204 | E15 | 2025-10-29 | 1 | NEW | DELIVERY | 2025-10-29 | 1 |   |   | LOC | 2025-10-29 | 2025-10-31 | 17 |
| 1H9AB6CLKMN578329-1 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021-10-03 | 1 | NEW | DELIVERY | 2021-10-03 | 1 |   |   | OTR | 2021-10-03 | 2025-02-14 | 134 |
| 1H9AB6CLKMN578329-2 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021-10-03 | 2 | NEW | SHOP | 2025-02-14 | 1 | W1294964 | 421310-WPA | OTR | 2025-02-14 | 2025-10-31 | 360755 |
| 1H9ABGTKDMN575887-1 | 1H9ABGTKDMN575887 | 3214 | E13 | 2021-08-15 | 1 | NEW | DELIVERY | 2021-08-15 | 1 |   |   | OTR | 2021-08-15 | 2024-10-14 | 51 |
| 1H9ABGTKDMN575887-1 | 1H9ABGTKDMN575887 | 3214 | E13 | 2021-08-15 | 1 | NEW | DELIVERY | 2021-08-15 | 1 |   |   | REG | 2024-10-14 | 2025-10-31 | 352810 |
| 1H9AB2N5TMN571780-1 | 1H9AB2N5TMN571780 | 3224 | E13 | 2021-05-10 | 1 | NEW | DELIVERY | 2021-05-10 | 1 |   |   | OTR | 2021-05-10 | 2021-12-25 | 155 |
| 1H9AB2N5TMN571780-2 | 1H9AB2N5TMN571780 | 3224 | E13 | 2021-05-10 | 2 | NEW | WHILE\_APART | 2021-12-25 | 1 | W1232903 | 421310-WPA | OTR | 2021-12-25 | 2023-07-13 | 71892 |
| 1H9AB2N5TMN571780-2 | 1H9AB2N5TMN571780 | 3224 | E13 | 2021-05-10 | 2 | NEW | WHILE\_APART | 2021-12-25 | 1 | W1232903 | 421310-WPA | REG | 2023-07-13 | 2024-09-02 | 261061 |
| 1H9AB2N5TMN571780-2 | 1H9AB2N5TMN571780 | 3224 | E13 | 2021-05-10 | 2 | NEW | WHILE\_APART | 2021-12-25 | 1 | W1232903 | 421310-WPA | LOC | 2024-09-02 | 2025-10-31 | 371560 |
| 1H9ABDE0RPN595608-1 | 1H9ABDE0RPN595608 | 3231 | E13 | 2023-09-22 | 1 | NEW | DELIVERY | 2023-09-22 | 1 |   |   | REG | 2023-09-22 | 2025-10-11 | 67 |
| 1H9ABDE0RPN595608-1 | 1H9ABDE0RPN595608 | 3231 | E13 | 2023-09-22 | 1 | NEW | DELIVERY | 2023-09-22 | 1 |   |   | LOC | 2025-10-11 | 2025-10-31 | 178036 |
| 1H9CBUSD0MN574851-1 | 1H9CBUSD0MN574851 | 3242 | E15 | 2021-07-19 | 1 | NEW | DELIVERY | 2021-07-19 | 1 |   |   | OTR | 2021-07-19 | 2025-10-05 | 45 |
| 1H9CBUSD0MN574851-1 | 1H9CBUSD0MN574851 | 3242 | E15 | 2021-07-19 | 1 | NEW | DELIVERY | 2021-07-19 | 1 |   |   | REG | 2025-10-05 | 2025-10-31 | 462883 |
| 1H9CB29Z2NN582584-1 | 1H9CB29Z2NN582584 | 3250 | E15 | 2022-05-08 | 1 | NEW | DELIVERY | 2022-05-08 | 1 |   |   | OTR | 2022-05-08 | 2024-09-12 | 70 |
| 1H9CB29Z2NN582584-2 | 1H9CB29Z2NN582584 | 3250 | E15 | 2022-05-08 | 2 | NEW | ROAD | 2024-09-12 | 1 | R1286416 | V-WTRPMP15 | OTR | 2024-09-12 | 2024-12-28 | 284482 |
| 1H9CB29Z2NN582584-2 | 1H9CB29Z2NN582584 | 3250 | E15 | 2022-05-08 | 2 | NEW | ROAD | 2024-09-12 | 1 | R1286416 | V-WTRPMP15 | REG | 2024-12-28 | 2025-10-31 | 318004 |
| 1H9ABC45MRN603452-1 | 1H9ABC45MRN603452 | 3252 | E13 | 2024-05-30 | 1 | NEW | DELIVERY | 2024-05-30 | 1 |   |   | OTR | 2024-05-30 | 2025-10-31 | 52 |
| 1H9CB1KYWPN590058-1 | 1H9CB1KYWPN590058 | 3253 | E15 | 2023-01-26 | 1 | NEW | DELIVERY | 2023-01-26 | 1 |   |   | OTR | 2023-01-26 | 2025-10-31 | 93 |
| 1H9CBWZ4VMN573445-1 | 1H9CBWZ4VMN573445 | 3256 | E15 | 2021-06-12 | 1 | NEW | DELIVERY | 2021-06-12 | 1 |   |   | OTR | 2021-06-12 | 2023-05-15 | 152 |

… (the rest is in the original file)

## pump\_modeling\_file\_columns.txt

[Open the file](output/pump_modeling_file_columns.txt) · text, 3 KB

```
COLUMNS IN pump_modeling_file.csv

One row per pump per duty. A pump that stayed on a tractor through a change of duty has one row for each
duty, in date order, with the same pump_id. 5,410 rows, 4,199 pumps, 2,752 tractors. Covers July 1, 2020 to
October 31, 2025. It stops there because vendor work orders take up to 121 days to post; later months look
better than they were. Miles are life-to-date miles from telematics with ECM resets repaired, not the
odometer typed on the work order.

pump_id            VIN plus the pump's number on that tractor, e.g. ...-2 is the second pump seen
vin, unit_no       The tractor. Unit numbers are reused; always join on VIN
engine             E13 or E15
in_service         Date the tractor went into service
pump_no            1 = first pump seen on the tractor
supply             NEW (factory, shop OEM, vendor, campaign) or REMAN (exchange)
installed_at       Why this pump went on: DELIVERY, ROAD (after a road breakdown), SHOP (after a failure caught
                   in our shop), CAMPAIGN (23-118), WHILE_APART, or UNKNOWN (already on the tractor on July 1, 2020)
install_date       Date fitted. For UNKNOWN pumps, July 1, 2020, which is only when we start seeing them
install_known      1 = install seen. 0 = UNKNOWN pump, true age not on record
install_wo         Work order that fitted it; blank for DELIVERY and UNKNOWN
install_part       Part number fitted
duty               OTR, REG or LOC during this row
seg_start, seg_end Dates this row covers
truck_mi_start     Tractor miles at seg_start
truck_mi_end       Tractor miles at seg_end
pump_mi_start      Miles on the pump at seg_start. If install_known = 0, miles since July 1, 2020, not pump age
pump_mi_end        Miles on the pump at seg_end. Same caution
seg_miles          Miles run in this row. Two rows are 0 (pump failed, or duty changed, the same day) and are not fitted
failed             1 = the pump failed at seg_end
removed_for        How the row ended: ROAD or SHOP = failed. CAMPAIGN or WHILE_APART = good pump taken off.
                   DISPOSED = tractor sold or totaled. STILL_RUNNING = on the tractor on October 31, 2025.
                   DUTY_CHANGE = same pump continues in the next row
removal_wo         Work order that replaced it
tow_wo             Vendor tow or diagnosis work order matched to a repair finished in our shop
campaign_batch     1 = factory pump on an E13 placed in service February to August 2022
pre_mi_OTR/REG/LOC UNKNOWN pumps only: tractor miles before July 1, 2020, split by duty from the duty file

Road means the tractor broke down on the road, whoever finished the repair: reason BD, or UR with a matching
vendor tow or diagnosis in the 7 days before, or UR with "towed" or "engine hot" in the line text.
```

## pump\_study/code/common.py

[Open the file](output/pump_study/code/common.py) · Python code, 13 KB

```
"""Data loading, odometer repair, pump histories, and the life model."""
import os
import numpy as np, pandas as pd
from scipy.optimize import minimize
import config as C

DUTIES = ["OTR", "REG", "LOC"]
ts = pd.Timestamp
day = lambda d: float(np.datetime64(d, "D").astype(float))


# ------------------------------------------------------------------ load
def load(inp, asof=None):
    """Read the pulls. asof trims everything to what was visible on that date (for back-tests)."""
    asof = ts(asof or C.EXTRACT)
    w = pd.read_csv(os.path.join(inp, C.F_WO), dtype={"part_no": str})
    for c in ["opened", "completed", "posted"]:
        w[c] = pd.to_datetime(w[c], format="%m/%d/%Y")
    m = pd.concat(pd.read_excel(os.path.join(inp, C.F_MASTER), sheet_name=None, header=3).values())
    m.columns = ["unit_no", "vin", "engine", "model_year", "in_service", "status", "duty_now", "domicile",
                 "disp_date", "disp_reason", "disp_odo"]
    m["disp_date"] = pd.to_datetime(m.disp_date); m["disp_odo"] = m.disp_odo.astype(float)
    t = pd.read_csv(os.path.join(inp, C.F_TEL), parse_dates=["read_date"])
    d = pd.read_csv(os.path.join(inp, C.F_DUTY), parse_dates=["effective_date"])
    assert m.vin.is_unique
    w = w[w.posted <= asof]; t = t[t.read_date <= asof]; d = d[d.effective_date <= asof]
    m = m[m.in_service <= asof].copy()
    late = m.disp_date > asof
    m.loc[late, "disp_date"] = pd.NaT; m.loc[late, "disp_odo"] = np.nan; m.loc[late, "disp_reason"] = None

    # unit numbers are reused: attach the VIN in service on the date of each record
    key = m[["unit_no", "vin", "engine", "in_service", "disp_date"]].sort_values("in_service")
    def attach(df, col):
        x = pd.merge_asof(df.sort_values(col), key, left_on=col, right_on="in_service", by="unit_no")
        assert x.vin.notna().all(), "record with no tractor"
        assert not (x[col] > x.disp_date).any(), "record after disposal"
        return x
    w = attach(w, "opened").sort_values(["wo_no", "line_no"]); t = attach(t, "read_date"); d = attach(d, "effective_date")
    return dict(wo=w, master=m.reset_index(drop=True), tel=t.sort_values(["vin", "read_date"]).reset_index(drop=True),
                duty=d.sort_values(["vin", "effective_date"]).reset_index(drop=True), asof=asof)


# ------------------------------------------------------------------ odometer repair
class Odo:
    """Life-to-date miles by tractor and date. Adds back the miles lost when an engine control module was swapped."""
    def __init__(self, D):
        t = D["tel"].copy(); t["ltd"] = t.odometer_mi.astype(float)
        ecm = D["wo"][D["wo"].line_desc == "REPLACE ECM"][["vin", "opened", "odometer", "wo_no"]]
        self.resets = {}; self.ecm_wo = len(ecm)
        idx = t.groupby("vin").indices
        for e in ecm.sort_values("opened").itertuples():
            i = idx[e.vin]; g = t.iloc[i]
            a = g[g.read_date <= e.opened]; b = g[g.read_date > e.opened]
            if len(a) and len(b) and b.odometer_mi.iloc[0] < a.odometer_mi.iloc[-1]:
                t.loc[b.index, "ltd"] += e.odometer          # write-up reading on the swap order
                self.resets[e.vin] = (e.opened, float(e.odometer))
        assert (t.groupby("vin").ltd.diff().dropna() >= 0).all(), "odometer still runs backwards"
        self.tel = t; self.curve = {}
        mm = D["master"].set_index("vin")
        dd, do = mm.disp_date.to_dict(), mm.disp_odo.to_dict()
        for v, g in t.groupby("vin"):
            x = g.read_date.values.astype("datetime64[D]").astype(float); y = g.ltd.values
            if pd.notna(dd[v]) and day(dd[v]) > x[-1]:
                x = np.append(x, day(dd[v])); y = np.append(y, max(do[v], y[-1]))
            self.curve[v] = (x, y)
    def at(self, v, date):
        x, y = self.curve[v]; d = day(date)
        return float(np.interp(d, x, y)) if d <= x[-1] else float(y[-1] + self.rate(v) * (d - x[-1]))
    def rate(self, v, days=365, since=None, default=200.0):
        """Average miles a day over the last year (or since the last duty change, if at least 60 days ago)."""
        x, y = self.curve[v]; lo = max(x[-1] - days, x[0])
        if since is not None and x[-1] - day(since) >= 60: lo = max(lo, day(since))
        return float((y[-1] - np.interp(lo, x, y)) / (x[-1] - lo)) if x[-1] - lo >= 25 else default


# ------------------------------------------------------------------ pump events
def pump_events(D, odo):
    """One row per coolant pump actually changed. Found by part number, whatever assembly code the line carries."""
    w = D["wo"]; pl = w[w.part_no.isin(C.NEW_OEM + C.REMAN)]
    g = pl.groupby("wo_no").agg(qty=("qty", "sum"), part_no=("part_no", "last"), vin=("vin", "first"), unit_no=("unit_no", "first"),
                                opened=("opened", "first"), posted=("posted", "first"), shop=("shop", "first"),
                                wo_odometer=("odometer", "first"), reason=("reason", "first"), line_desc=("line_desc", "first"))
    g = g[g.qty > 0].reset_index()                      # reversal and repost net to one
    assert (g.qty == 1).all()
    g["pump_type"] = np.where(g.part_no.isin(C.REMAN), "REMAN", "NEW")
    # vendor towed or diagnosed only, our shop did the repair: match to the next pump change on that tractor within 10 days
    dg = w[(w.shop == "VEND") & w.line_desc.str.contains("DIAG OVERHEAT, WATER PUMP|COOLANT LEAK AT WATER PUMP")
           & ~w.wo_no.isin(g.wo_no)].drop_duplicates("wo_no")
    g["tow_wo"] = ""; unl = 0
    gi = {v: x for v, x in g.sort_values("opened").groupby("vin")}
    for r in dg.itertuples():
        c = gi.get(r.vin); c = c[(c.opened >= r.opened) & (c.opened <= r.opened + pd.Timedelta(days=10))] if c is not None else []
        if len(c): g.loc[c.index[0], "tow_wo"] = r.wo_no
        else: unl += 1
    D["tow_unmatched"] = unl; D["tow_total"] = len(dg)
    hook = g.line_desc.str.contains("TOWED|ENGINE HOT") & (g.reason == "UR")   # hook wording; tow invoice may still be in AP
    g["road"] = (g.reason == "BD") | (g.tow_wo != "") | hook
    g["fail"] = g.reason.isin(["BD", "UR", "PF"])       # CM and WA pumps were good: not failures
    g["tractor_mi"] = [odo.at(v, d) for v, d in zip(g.vin, g.opened)]
    return g.sort_values(["vin", "opened"]).reset_index(drop=True)


def build_segments(D, odo, ev, cut):
    """Start/stop file: one row per pump per duty period, split at the fitting cut-off date."""
    go = ts(C.SYSTEM_GO); asof = D["asof"]; cut = ts(cut)
    evg = {v: x for v, x in ev.groupby("vin")}; dug = {v: x for v, x in D["duty"].groupby("vin")}
    rows = []
    for r in D["master"].itertuples():
        born = r.in_service >= go; st = max(r.in_service, go)
        end = r.disp_date if pd.notna(r.disp_date) else asof
        o_open = odo.at(r.vin, st)
        camp = r.engine == C.CAMPAIGN["engine"] and ts(C.CAMPAIGN["start"]) <= r.in_service <= ts(C.CAMPAIGN["end"])
        hist = "FULL" if born else ("ASSUMED_ORIGINAL" if o_open <= C.MAX_OPEN_MI else "UNKNOWN")
        cur = dict(no=0, typ="ORIGINAL", part="", inst=r.in_service, wo="", why="DELIVERED", mi0=0.0, a=st, hist=hist)
        sp = []
        for e in (evg[r.vin].itertuples() if r.vin in evg else []):
            sp.append((cur, e.opened, e.reason, e.road, e.fail, e.wo_no))
            cur = dict(no=cur["no"] + 1, typ=e.pump_type, part=e.part_no, inst=e.opened, wo=e.wo_no, why=e.reason, mi0=e.tractor_mi, a=e.opened, hist="FULL")
        sp.append((cur, end, "TRADE" if r.disp_reason == "TRADE" else "TOTAL_LOSS" if pd.notna(r.disp_date) else "IN_SERVICE", False, False, ""))
        du = dug[r.vin]; eff = list(du.effective_date); code = list(du.duty_code)
        for s, b, why, road, fail, wo in sp:
            pts = sorted({s["a"], b} | {x for x in eff + [cut] if s["a"] < x < b})
            if len(pts) == 1: pts = pts * 2
            for x0, x1 in zip(pts[:-1], pts[1:]):
                last = x1 == b

… (the rest is in the original file)
```

## pump\_study/code/config.py

[Open the file](output/pump_study/code/config.py) · Python code, 2 KB

```
"""Settings for the coolant pump study. Change these, then run run_all.py."""

# ---- input file names (inside the --inputs folder) ----
F_WO     = "wo_lines_20200701_20260306.csv.gz"
F_TEL    = "telematics_odometer_monthly.csv.gz"
F_DUTY   = "duty_assignments.csv"
F_MASTER = "unit_master_20260306.xlsx"
F_COST   = "pump_event_cost_FY27.xlsx"

# ---- dates ----
EXTRACT   = "2026-03-06"   # last posting date in the work order pull
SYSTEM_GO = "2020-07-01"   # first day of the current maintenance system
FY_START  = "2026-04-01"   # budget year being forecast (12 months)
MAX_LAG   = 121            # longest open-to-post time seen on a vendor pump work order, days.
                           # Anything opened later than EXTRACT - MAX_LAG is not used to fit.

# ---- fleet rules ----
TRADE_MI   = 600_000       # FIN-2025-41
TRADE_SD   = 12_000        # spread of actual trades around the trade point
C_INTERVAL = 50_000        # C service interval, odometer miles
SLOTS_PER_MONTH = 25       # extra pump jobs the three shops can take together

# ---- the recommended rule (pump miles at a C service), new pumps ----
RULE = {"OTR": 300_000, "REG": 200_000, "LOC": 200_000}
LATE_MIN = {100_000: 250_000, 50_000: 300_000}   # {miles left to trade: least pump miles}. With 100,000 or fewer miles to go
                                                # change only pumps at 250,000+; with 50,000 or fewer, only 300,000+
C_TOL = 5_000              # C services land a little early or late; treat a pump this close as due

# ---- pump part numbers ----
NEW_OEM = ["421310-WP", "421310-WPA", "421510-WP", "V-WTRPMP13", "V-WTRPMP15"]
REMAN   = ["RX-42131", "RX-42151"]

# ---- campaign 23-118 population ----
CAMPAIGN = dict(engine="E13", start="2022-02-01", end="2022-08-31")

# Tractors older than the system are used only if they had this many miles or fewer on 07/01/2020
# (pump then taken as the factory original).
MAX_OPEN_MI = 50_000

N_BOOT = 400               # tractor-level bootstrap refits
N_SIM  = 4000              # fleet simulations per scenario
SEED   = 20260309
```

## pump\_study/code/README.md

[Open the file](output/pump_study/code/README.md) · text, 2 KB

# Coolant pump study: rerun notes

    pip install -r requirements.txt
    python run_all.py --inputs ../../../inputs --output ..

Takes a few minutes. It writes `pump_modeling_file.csv`, `pump_analysis.xlsx` and `pump_charts.pdf`. The memo is not generated. LibreOffice is optional; if present it stores calculated values in the workbook.

## Next quarter
1. Put the new pulls in the inputs folder.
2. In `config.py`, change the file names and `EXTRACT`. Change `FY_START` when the budget year changes.
3. Run. It stops with a message if a vendor invoice took longer than `MAX_LAG` to post, if a record has no tractor, or if an odometer still runs backwards.

Planned pump changes will start to show up in the next pull. Before rerunning, decide how the shops will code them. They must not be counted as failures: add the new code next to CM and WA (any reason other than BD, UR or PF is treated as "pump was still good"). Do not let the shops use PF for a scheduled change.

The forecast starts from the extract date, so a mid-year rerun needs `FY_START` at or after `EXTRACT`.

## Files
| File | Does |
|---|---|
| `config.py` | Dates, rule, trade point, slots, part numbers |
| `common.py` | Loading, VIN matching, odometer repair, pump histories, life model, costs |
| `step1_model_file.py` | Modeling file |
| `step2_fit.py` | Pump life, reman comparison, checks |
| `step3_interval.py` | Cost by change interval, what-ifs, shop load |
| `step4_forecast.py` | FY forecast, unit list, back-tests |
| `step5_charts.py`, `step6_workbook.py` | Charts, workbook |

`RULE` in `config.py` is a choice, not an output. If step 3 shows a cheaper interval that fits the slots, change it there and rerun. Some chart titles and a few workbook notes are fixed text: reread them after a rerun.

## pump\_study/code/requirements.txt

[Open the file](output/pump_study/code/requirements.txt) · text, 1 KB

```
matplotlib==3.11.2
numpy==2.5.3
openpyxl==3.1.5
pandas==3.0.5
scipy==1.18.1
```

## pump\_study/code/run\_all.py

[Open the file](output/pump_study/code/run_all.py) · Python code, 1 KB

```
"""Rebuild the pump study from the data pulls.   python run_all.py --inputs ../../../inputs --output .."""
import argparse, os, tempfile, sys
sys.dont_write_bytecode = True
import step1_model_file, step2_fit, step3_interval, step4_forecast, step5_charts, step6_workbook

p = argparse.ArgumentParser(); p.add_argument("--inputs", required=True); p.add_argument("--output", required=True)
p.add_argument("--work", help="folder for intermediate files (default: a temporary folder)"); a = p.parse_args()
work = a.work or tempfile.mkdtemp(); os.makedirs(a.output, exist_ok=True)
step1_model_file.run(a.inputs, a.output, work); step2_fit.run(a.output, work); step3_interval.run(a.inputs, a.output, work)
step4_forecast.run(a.inputs, a.output, work); step5_charts.run(a.output, work); step6_workbook.run(a.output, work)
```

## pump\_study/code/step1\_model\_file.py

[Open the file](output/pump_study/code/step1_model_file.py) · Python code, 1 KB

```
"""Step 1. Build the modeling file (one row per pump per duty period) from the pulls."""
import pandas as pd, config as C, pickle, os
from common import *

def run(inp, out, work):
    D = load(inp); odo = Odo(D); ev = pump_events(D, odo)
    cut = D["asof"] - pd.Timedelta(days=C.MAX_LAG)
    lag = (ev[ev.shop == "VEND"].posted - ev[ev.shop == "VEND"].opened).dt.days
    assert lag.max() <= C.MAX_LAG, "vendor lag is longer than MAX_LAG; raise it"
    S = build_segments(D, odo, ev, cut)
    assert S.failed.sum() == ev.fail.sum()
    X = S.copy()
    for c in ["install_tractor_mi", "tractor_mi_start", "tractor_mi_end", "pump_mi_start", "pump_mi_end"]: X[c] = X[c].round(0).astype(int)
    unk = X.history == "UNKNOWN"
    X["pump_mi_start"] = X.pump_mi_start.astype("Int64").mask(unk); X["pump_mi_end"] = X.pump_mi_end.astype("Int64").mask(unk)
    X["install_tractor_mi"] = X.install_tractor_mi.astype("Int64").mask(unk); X["install_date"] = X.install_date.mask(unk)
    X.to_csv(os.path.join(out, "pump_modeling_file.csv"), index=False, date_format="%Y-%m-%d")
    with open(os.path.join(work, "s1.pkl"), "wb") as f: pickle.dump((D, odo, ev, S, cut), f)
    u = S[S.use_in_fit == 1]
    print(f"step 1: {len(ev)} pumps changed; {len(S)} rows, {S.pump_id.nunique()} pumps; fit rows {len(u)}, pumps {u.pump_id.nunique()}, failures {u.failed.sum()}; "
          f"tow orders matched {D['tow_total']-D['tow_unmatched']}/{D['tow_total']}; odometers repaired {len(odo.resets)}; cut-off {cut.date()}")
```

## pump\_study/code/step2\_fit.py

[Open the file](output/pump_study/code/step2_fit.py) · Python code, 10 KB

```
"""Step 2. Fit pump life by duty and pump type, with tractor-level bootstrap, checks and the reman comparison."""
import os, pickle, numpy as np, pandas as pd, config as C
from common import *
from scipy.stats import chi2

def mi(x): return x / 1e6
def band_table(F, by, edges):
    r = []
    for k, g in F.groupby(by):
        for lo, hi in zip(edges[:-1], edges[1:]):
            ex = (g.pump_mi_end.clip(lo, hi) - g.pump_mi_start.clip(lo, hi)).sum()
            q = g[(g.failed == 1) & (g.pump_mi_end > lo) & (g.pump_mi_end <= hi)]
            r.append((k, lo, hi, mi(ex), len(q), int(q.road_breakdown.sum())))
    return pd.DataFrame(r, columns=["group", "from_mi", "to_mi", "million_mi", "failures", "road"])

def nelson(g, weights=None):
    """Nelson-Aalen with late entry; returns miles, cumulative hazard, variance, number at risk."""
    t = np.sort(g.pump_mi_end[g.failed == 1].values); a = np.sort(g.pump_mi_start.values); b = np.sort(g.pump_mi_end.values)
    n = np.searchsorted(a, t, "left") - np.searchsorted(b, t, "left"); ok = n > 0
    return t[ok], np.cumsum(1 / n[ok]), np.cumsum(1 / n[ok] ** 2), n[ok]

def tractor_weights(F, rng):
    v = F.vin.unique(); return dict(zip(v, np.bincount(rng.integers(0, len(v), len(v)), minlength=len(v)).astype(float)))

def prior_check(D, odo, S, th, pr, cut, rng, nsim=150):
    """Tractors left out of the fit (pump history before 07/2020 unknown): simulate each from mile 0 and compare
    failures inside the observed window with what the work orders show."""
    S = S[S.seg_start_date < cut]; x = S[S.vin.isin(S[S.history == "UNKNOWN"].vin)].copy()
    firstd = D["duty"].groupby("vin"); h = 5000; n = 112; path = {}
    g = x.groupby("vin"); vins = list(g.groups); lo = g.tractor_mi_start.min().loc[vins].values; hi = g.tractor_mi_end.max().loc[vins].values
    open_d = g.seg_start_date.min()
    M = D["master"].set_index("vin"); duty = np.zeros((len(vins), n), int); rem = np.zeros((len(vins), n))
    for i, v in enumerate(vins):
        du = firstd.get_group(v); isd = M.in_service[v]; od = open_d[v]
        def milesat(d): return odo.at(v, d) if d >= od else lo[i] * max((d - isd).days, 0) / max((od - isd).days, 1)
        e = [milesat(d) for d in du.effective_date]; s = np.arange(n) * h
        j = np.clip(np.searchsorted(e, s, "right") - 1, 0, None); duty[i] = [DUTIES.index(du.duty_code.iloc[q]) for q in j]
        rem[i] = s >= (milesat(ts("2022-06-15")))
    prv = np.array([pr[d] for d in DUTIES]); age = np.zeros((nsim, len(vins))); ty = np.zeros_like(age, int); out = np.zeros((nsim, n)); outv = np.zeros(nsim)
    kn, kr = np.exp(th[4]), np.exp(th[5]); road = np.zeros(nsim)
    for s in range(n):
        e = th[duty[:, s]] + ty * th[3]; k = np.where(ty == 1, kr, kn)
        p = 1 - np.exp(-np.exp(e) * (((age + h) / 1e5) ** k - (age / 1e5) ** k)); fl = rng.random(p.shape) < p
        inw = np.clip((np.minimum(hi, (s + 1) * h) - np.maximum(lo, s * h)) / h, 0, 1)
        rd = rng.random(p.shape) < prv[duty[:, s]]
        out[:, s] = (fl * inw).sum(1); road += (fl * inw * rd).sum(1)
        new_t = ((~rd) & (rng.random(p.shape) < .85) & (rem[:, s] > 0)).astype(int)
        ty = np.where(fl, new_t, ty); age = np.where(fl, h / 2, age + h)
    obs = x[x.failed == 1]; e = np.arange(0, 600001, 100000)
    tab = [(e[i], e[i + 1], int(((obs.tractor_mi_end > e[i]) & (obs.tractor_mi_end <= e[i + 1])).sum()), out[:, (np.arange(n) * h >= e[i]) & (np.arange(n) * h < e[i + 1])].sum(1).mean()) for i in range(6)]
    return dict(n=len(vins), observed=len(obs), first_obs=int((obs.history == "UNKNOWN").sum()), predicted=out.sum(1).mean(), lo=np.quantile(out.sum(1), .025), hi=np.quantile(out.sum(1), .975),
                road_obs=int(obs.road_breakdown.sum()), road_pred=road.mean(), bands=pd.DataFrame(tab, columns=["from_mi", "to_mi", "observed", "predicted"]))

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); rng = np.random.default_rng(C.SEED)
    F = S[S.use_in_fit == 1].reset_index(drop=True)
    th, ll = fit(F); se = hess_se(F, th); pr = road_share(S, cut)
    # bootstrap whole tractors
    boots, bpr, codes = [], [], F.vin.values
    allv = S.vin.unique()
    for _ in range(C.N_BOOT):
        w = dict(zip(allv, np.bincount(rng.integers(0, len(allv), len(allv)), minlength=len(allv)).astype(float)))
        boots.append(fit(F, pd.Series(codes).map(w).values, th0=th)[0]); bpr.append([road_share(S, cut, w)[d] for d in DUTIES])
    B = np.array(boots); BP = np.array(bpr); q = lambda x: np.quantile(x, [.025, .975], axis=0)

    # ---- model checks: does anything else matter? ----
    chk = []
    def lr(name, Z, ll0=ll, FF=F, extra=None):
        t2, l2 = fit(FF, Z=Z); s2 = hess_se(FF, t2, Z); j = 6
        chk.append((name, float(np.exp(t2[j])), float(np.exp(t2[j] - 1.96 * s2[j])), float(np.exp(t2[j] + 1.96 * s2[j])), float(chi2.sf(2 * (l2 - ll0), Z.shape[1]))))
    col = lambda c: np.asarray(c, float)[:, None]
    nw = F.pump_type != "REMAN"
    lr("Replacement new pump vs factory original", col((F.pump_type == "NEW")))
    lr("E15 engine vs E13", col(F.engine == "E15"))
    lr("Part 421310-WPA vs 421310-WP (E13, replacement)", col((F.part_no == "421310-WPA")))
    lr("New pump fitted by vendor vs by our shops", col(F.part_no.str.startswith("V-")))
    lr("Reman: E15 vs E13", col((F.pump_type == "REMAN") & (F.engine == "E15")))
    lr("Tractor miles when reman fitted, per 100,000", col((F.pump_type == "REMAN") * (F.install_tractor_mi - 3e5) / 1e5))
    F2 = S[(S.use_in_fit == 1) | ((S.exclusion == "campaign 23-118 original pump") & (S.seg_start_date < cut))].reset_index(drop=True)
    l0 = fit(F2)[1]; lr("Campaign 23-118 original pumps vs other originals", col((F2.exclusion != "")), l0, F2)
    # separate wear-out shape by duty
    from scipy.optimize import minimize
    G = F[nw].reset_index(drop=True); aa, bb, f, X, _ = arrays(G)
    def n3(p):
        e = X @ p[:3]; k = np.exp(X @ p[3:]); return -(f * (e + np.log(k) + (k - 1) * np.log(bb)) - np.exp(e) * (bb ** k - aa ** k)).sum()
    r3 = minimize(n3, np.r_[th[:3], [th[4]] * 3], method="BFGS"); g1 = fit(G)[1]
    chk.append(("Separate wear-out shape by duty (p-value only)", np.nan, np.nan, np.nan, float(chi2.sf(2 * (-r3.fun - g1), 2))))

    # ---- sensitivity of the life estimates to who is in the fit ----
    alt = []
    def life(t, d, reman=False, q_=.5): return 1e5 * (-np.log(1 - q_) / np.exp(t[DUTIES.index(d)] + (t[3] if reman else 0))) ** (1 / np.exp(t[5 if reman else 4]))
    base = S[(S.seg_start_date < cut) & (S.exclusion != "campaign 23-118 original pump")]
    sets = {"Main fit": F, "Only tractors delivered after 07/01/2020 and known installs": F[F.history == "FULL"].reset_index(drop=True),
            "WRONG: treat every older tractor's pump as original": base.assign(failed=base.failed).reset_index(drop=True)}
    for n_, G_ in sets.items():
        t_ = fit(G_)[0]; alt.append((n_, G_.pump_id.nunique(), int(G_.failed.sum()), np.exp(t_[4]), *[life(t_, d) for d in DUTIES]))
    print("step 2: prior check"); pc = prior_check(D, odo, S, th, pr, cut, rng)

    # ---- reman vs new: replacement pumps only, fitted since reman arrived ----
    R = F[(F.pump_no > 0) & (F.install_date >= "2022-06-01")]
    ng = []
    for nme, g in [("Reman, fitted by our shops", R[R.pump_type == "REMAN"]), ("New OEM, fitted by vendors", R[(R.pump_type == "NEW") & R.part_no.str.startswith("V-")]),
                   ("New OEM, fitted by our shops", R[(R.pump_type == "NEW") & ~R.part_no.str.startswith("V-")]), ("New OEM, all", R[R.pump_type == "NEW"])]:
        row = [nme, g.pump_id.nunique(), mi((g.pump_mi_end - g.pump_mi_start).sum()), int(g.failed.sum()), int(g.road_breakdown.sum())]
        t, H, V, n = nelson(g)
        for m in (50000, 100000, 150000):
            i = np.searchsorted(t, m, "right") - 1; h_, v_ = (H[i], V[i]) if i >= 0 else (0, 0)

… (the rest is in the original file)
```

## pump\_study/code/step3\_interval.py

[Open the file](output/pump_study/code/step3_interval.py) · Python code, 9 KB

```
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

… (the rest is in the original file)
```

## pump\_study/code/step4\_forecast.py

[Open the file](output/pump_study/code/step4_forecast.py) · Python code, 17 KB

```
"""Step 4. Pump state of every tractor today, FY forecast under each scenario, the unit list, and back-tests."""
import os, pickle, numpy as np, pandas as pd, config as C
from common import *
from step3_interval import life_cost, rule_mask, move_rates, H
from scipy.optimize import linear_sum_assignment


def unseen_road_jobs(U, th, pr, ev, odo, asof):
    """Chance each tractor has had a road pump change whose vendor invoice has not posted yet."""
    v = ev[ev.reason == "BD"]; lag = np.sort((v.posted - v.opened).dt.days.values); vs = len(v) / max(ev.road.sum(), 1)
    days = np.arange(3, C.MAX_LAG, 7); out = np.zeros(len(U))
    for j in days:
        late = 1 - np.searchsorted(lag, j, "right") / len(lag)
        b = U.pump_mi.values - U.mi_day.values * (j - 3.5); a = np.maximum(b - 7 * U.mi_day.values, 0); b = np.maximum(b, 0)
        for d in DUTIES:
            for r in (False, True):
                m = (U.duty == d).values & ((U.pump_type == "REMAN").values == r)
                out[m] += (cumhaz(th, d, a[m], b[m], r) * pr[d] * vs * late)
    return np.clip(out, 0, .5)


def old_pump_posterior(D, odo, U, th):
    """Tractors older than the system with no pump change on file: probability for each possible install mileage."""
    P = {}; h = 5000
    for r in U[U.history == "UNKNOWN"].itertuples():
        du = D["duty"][D["duty"].vin == r.vin]; go = ts(C.SYSTEM_GO); o0 = odo.at(r.vin, go); now = r.odo
        mi = lambda d: odo.at(r.vin, d) if d >= go else o0 * max((d - r.in_service).days, 0) / max((go - r.in_service).days, 1)
        e = [mi(d) for d in du.effective_date]; n = int(now // h) + 1; n0 = int(o0 // h); s = np.arange(n) * h
        dix = [DUTIES.index(du.duty_code.iloc[max(np.searchsorted(e, q, "right") - 1, 0)]) for q in s]; k = np.exp(th[4])
        w = np.zeros(n + 1); w[0] = 1.0                           # w[j] = chance current pump went in at bin j
        for i in range(n):
            j = np.arange(i + 1); t0 = (i - j) * h / 1e5
            p = 1 - np.exp(-np.exp(th[dix[i]]) * ((t0 + h / 1e5) ** k - t0 ** k)); lost = (w[: i + 1] * p).sum(); w[: i + 1] *= 1 - p
            if i < n0: w[i + 1] += lost                           # replaced before the records start; afterwards we would have seen it
        w = w[:n] / w[:n].sum(); P[r.vin] = (np.maximum(now - s, 0), w)
    return P


def fleet_state(D, odo, S, ev, th, pr):
    """One row per active tractor: miles, pump miles, type, duty, miles a day, next C service."""
    asof = D["asof"]; M = D["master"]; act = M[M.disp_date.isna()].set_index("vin")
    cur = S.sort_values(["vin", "seg_end_date", "pump_no"]).groupby("vin").tail(1).set_index("vin").loc[act.index]
    last = D["duty"].groupby("vin").tail(1).set_index("vin").loc[act.index]
    U = act[["unit_no", "engine", "model_year", "in_service"]].copy(); U["duty"] = last.duty_code; U["domicile"] = last.domicile
    U["odo"] = [odo.at(v, asof) for v in U.index]
    raw = np.array([odo.rate(v, since=last.effective_date[v], default=np.nan) for v in U.index]); span = np.array([min(365, (asof - max(last.effective_date[v], U.in_service[v])).days) for v in U.index])
    U["raw"] = raw; mean = U.groupby("duty").raw.transform("mean"); U["mi_day"] = np.where(np.isnan(raw), mean, (raw * span + mean * 60) / (span + 60)); U = U.drop(columns="raw")
    U["pump_type"] = cur.pump_type; U["pump_no"] = cur.pump_no; U["history"] = cur.history; U["install_date"] = cur.install_date; U["install_wo"] = cur.install_wo
    U["install_odo"] = cur.install_tractor_mi; U["pump_mi"] = U.odo - cur.install_tractor_mi
    U["since"] = [odo.at(v, ts(C.SYSTEM_GO)) if h == "UNKNOWN" else np.nan for v, h in zip(U.index, U.history)]
    U["dash_low_by"] = [odo.resets[v][1] if v in odo.resets else 0 for v in U.index]
    c = D["wo"][D["wo"].line_desc == "PM-C SERVICE"].groupby("vin").opened.max()
    lastc = np.array([round(odo.at(v, c[v]) / C.C_INTERVAL) * C.C_INTERVAL if v in c.index else 0 for v in U.index])
    U["next_c"] = np.maximum(lastc + C.C_INTERVAL, (U.odo // C.C_INTERVAL) * C.C_INTERVAL)
    U.loc[U.next_c < U.odo - 5000, "next_c"] += C.C_INTERVAL
    U = U.reset_index(); U["p_unseen"] = unseen_road_jobs(U, th, pr, ev, odo, asof)
    return U


def simulate(U, post, B, BP, rng_seed, start, months, trade, reman_share, plan=None, cap=None, wa_rate=0.0, loss_rate=0.0, nsim=None, moves=None, fixed=None):
    """Month-by-month simulation of the fleet from the extract date. plan = one entry per month: (row numbers in priority order, C mileage). Each month the first `cap` tractors on
    the list that still have their old pump get the job, so a reserve steps in when a listed pump has already failed."""
    nsim = nsim or C.N_SIM; n = len(U); chunk = 250; nm = len(months)
    road = np.zeros((nsim, nm)); shop = np.zeros((nsim, nm)); shopr = np.zeros((nsim, nm)); done = np.zeros((nsim, nm)); unit_road = np.zeros(n); exits = np.zeros(nsim)
    dix0 = U.duty.map({d: i for i, d in enumerate(DUTIES)}).values; dm = np.array([U.mi_day[U.duty == d].mean() for d in DUTIES])
    cap = cap or C.SLOTS_PER_MONTH; unk = [i for i, v in enumerate(U.vin) if v in post]
    for s0 in range(0, nsim, chunk):
        rng = np.random.default_rng([rng_seed, s0]); k = min(chunk, nsim - s0)
        ix = rng.integers(0, len(B), k); T = B[ix] if fixed is None else np.tile(fixed[0], (k, 1)); Pq = BP[ix] if fixed is None else np.tile(fixed[1], (k, 1))
        kn, kr = np.exp(T[:, 4])[:, None], np.exp(T[:, 5])[:, None]
        od = np.tile(U.odo.values, (k, 1)); age = np.tile(U.pump_mi.values, (k, 1)); ty = np.tile((U.pump_type == "REMAN").values, (k, 1)); dx = np.tile(dix0, (k, 1))
        for i in unk: a, w = post[U.vin[i]]; age[:, i] = rng.choice(a, k, p=w)
        un = rng.random((k, n)) < U.p_unseen.values; age = np.where(un, np.minimum(rng.random((k, n)) * 60, U.mi_day.values * 60 * rng.random((k, n))) , age); ty &= ~un
        fresh = un.copy()
        tp = np.maximum(trade + C.TRADE_SD * rng.standard_normal((k, n)), od + rng.random((k, n)) * 8000); alive = np.ones((k, n), bool); rows = np.arange(k)[:, None]
        for m, (d0, d1) in enumerate([(start, months[0][0])] + months):
            days = (d1 - d0).days; mm = m - 1
            if days <= 0: continue
            mult = 1.0 if moves is None else dm[dx] / dm[dix0]
            mi_ = U.mi_day.values * days * mult; mi_ = np.broadcast_to(mi_, (k, n))
            isp = np.zeros(n, bool); pc = np.zeros(n)
            if plan is not None and mm >= 0: isp[plan[mm][0]] = True; pc[plan[mm][0]] = plan[mm][1]
            frac = np.where(isp, np.clip((pc - od) / np.maximum(mi_, 1), 0, 1), 1.0)
            for sub in (0, 1):
                if sub == 1 and not isp.any(): break
                cols = slice(None) if sub == 0 else np.where(isp)[0]
                st = (mi_ * frac if sub == 0 else mi_ * (1 - frac))[:, cols]; a0 = age[:, cols]; t_ = ty[:, cols]; dd = dx[:, cols]
                kk = np.where(t_, kr, kn); e = T[rows, dd] + t_ * T[:, 3][:, None]
                haz = np.exp(e) * (((a0 + st) / 1e5) ** kk - (a0 / 1e5) ** kk); u1, u2, u3, u4 = (rng.random(a0.shape) for _ in range(4))
                live = alive[:, cols] & (od[:, cols] + st * .5 < tp[:, cols])
                f = live & (u1 < 1 - np.exp(-haz)); rd = f & (u2 < Pq[rows, dd]); sh = f & ~rd
                wa = live & ~f & (u4 < wa_rate * st); newr = (sh | wa) & (u3 < reman_share)
                if mm >= 0:
                    road[s0:s0 + k, mm] += rd.sum(1); shop[s0:s0 + k, mm] += sh.sum(1); shopr[s0:s0 + k, mm] += (sh & newr).sum(1)
                    unit_road[cols] += rd.sum(0)
                ch = f | wa; age[:, cols] = np.where(ch, st * u3, a0 + st); ty[:, cols] = np.where(ch, newr, t_); fresh[:, cols] |= ch; od[:, cols] = od[:, cols] + st
                if sub == 0 and isp.any():
                    c = plan[mm][0]; do = alive[:, c] & (od[:, c] < tp[:, c]) & ~fresh[:, c]; do &= np.cumsum(do, 1) <= cap

… (the rest is in the original file)
```

## pump\_study/code/step5\_charts.py

[Open the file](output/pump_study/code/step5_charts.py) · Python code, 14 KB

```
"""Step 5. Charts for the screen, one PDF, 16:9."""
import os, pickle, numpy as np, pandas as pd, config as C
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import FuncFormatter
from common import *

COL = {"OTR": "#1f5fa8", "REG": "#d9822b", "LOC": "#2a8c6e"}; INK = "#22313f"; GREY = "#8a949e"; RED = "#c0392b"; LIGHT = "#e6eaee"
NAMES_ = {"OTR": "OTR (over the road)", "REG": "REG (regional)", "LOC": "LOC (local, dedicated)"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42})
K_ = FuncFormatter(lambda v, _: f"{v/1000:,.0f}k"); PC = FuncFormatter(lambda v, _: f"{v:.0%}"); USD = FuncFormatter(lambda v, _: f"\\${v:,.0f}")

def page(title, sub, rect=(.085, .14, .86, .62)):
    f = plt.figure(figsize=(16, 9)); f.text(.045, .925, title, fontsize=27, weight="bold", va="center"); f.text(.045, .86, sub, fontsize=17, color="#52606d", va="center")
    return f, (f.add_axes(rect) if rect else None)
def foot(f, t): f.text(.045, .03, t.replace("$", "\\$"), fontsize=12.5, color="#6b7782", va="center")

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R, R3, R4 = (pickle.load(open(os.path.join(work, f"s{i}.pkl"), "rb")) for i in (2, 3, 4))
    th, B, K, U, X, sc = R["th"], R["B"], R3["K"], R4["U"], R4["X"], R4["sc"]; fy0 = ts(C.FY_START); fy = f"FY{(fy0.year + 1) % 100}"
    with PdfPages(os.path.join(out, "pump_charts.pdf")) as pdf:
        # 1 the rule
        f, a = page("Change coolant pumps during C services, by pump miles", "Planned changes over a tractor's life when nothing fails early. New OEM pumps only.", (.2, .2, .74, .56))
        for y, d in zip((2, 1, 0), DUTIES):
            a.barh(y, 600, height=.34, color=LIGHT); T = C.RULE[d] / 1000; p = T
            while p < 600 and 600 - p >= 100 - 1: 
                a.barh(y, 10, left=p - 5, height=.62, color=COL[d]); a.text(p, y + .43, f"{p:,.0f}k", ha="center", fontsize=19, weight="bold", color=COL[d]); p += T
            a.text(-12, y, f"{d}\nevery {T:,.0f}k", ha="right", va="center", fontsize=20, weight="bold", color=COL[d])
        a.axvline(600, color=INK, lw=3); a.text(600, 2.97, "trade", ha="center", va="bottom", fontsize=17, weight="bold"); a.set_xlim(0, 615); a.set_ylim(-.5, 2.95); a.set_yticks([]); a.spines["left"].set_visible(False)
        a.set_xlabel("Tractor miles (thousands)"); a.set_xticks(range(0, 601, 50))
        f.text(.045, .078, "Count miles from the day the pump went in.  Near trade, change fewer: at the 500k C only pumps at 250k or more, at the 550k C only 300k or more.", fontsize=14)
        foot(f, "A reman pump already on a tractor stays until it fails, then a new OEM pump goes in."); pdf.savefig(f); plt.close(f)

        # 2 history
        e = ev[ev.fail].copy(); ends = [cut - pd.DateOffset(years=i) for i in range(4, -1, -1)]
        h = [((e.opened > b - pd.DateOffset(years=1)) & (e.opened <= b)) for b in ends]; rd = [int(e[m].road.sum()) for m in h]; sh = [int((~e[m].road).sum()) for m in h]
        f, a = page(f"More than half of failed pumps die on the road, {min(rd)} to {max(rd)} a year", f"Failed coolant pumps, 12 months ending {cut:%B} {cut.day} of each year")
        x = np.arange(5); a.bar(x, rd, color=RED, width=.6); a.bar(x, sh, bottom=rd, color="#b9c2cb", width=.6); a.set_xticks(x, [f"{b.year}" for b in ends]); a.set_ylabel("Pumps")
        for i in x: a.text(i, rd[i] / 2, rd[i], ha="center", va="center", color="white", weight="bold", fontsize=23); a.text(i, rd[i] + sh[i] / 2, sh[i], ha="center", va="center", fontsize=20)
        a.text(4.4, rd[4] / 2, "On the road", color=RED, weight="bold", va="center"); a.text(4.4, rd[4] + sh[4] / 2, "Caught in\nour shops", color="#52606d", weight="bold", va="center"); a.set_xlim(-.5, 5.3)
        foot(f, f"Road includes units towed to a terminal and finished there. Stops at {cut:%m/%d/%Y}: later vendor invoices are still arriving."); pdf.savefig(f); plt.close(f)

        # 3 life by duty
        f, a = page("New pumps wear out, and local duty wears them out soonest", "Share of new OEM pumps that have failed, by pump miles"); g = np.arange(0, 500001, 5000)
        for d in DUTIES:
            t, Hh, V, n = R["NA"][d]; k = n >= 15; a.step(np.r_[0, t[k]], np.r_[0, 1 - np.exp(-Hh[k])], where="post", color=COL[d], lw=1.6, alpha=.75)
            y = 1 - np.exp(-cumhaz(th, d, 0, g)); bs = np.array([1 - np.exp(-cumhaz(b, d, 0, g)) for b in B]); a.fill_between(g, *np.quantile(bs, [.025, .975], axis=0), color=COL[d], alpha=.14, lw=0); a.plot(g, y, color=COL[d], lw=4)
            a.text(505000, y[-1] + {"OTR": -.02, "REG": 0, "LOC": .02}[d], d, color=COL[d], weight="bold", va="center", fontsize=21)
        for d in DUTIES: i = 60; y = 1 - np.exp(-cumhaz(th, d, 0, 3e5)); a.plot(3e5, y, "o", ms=11, color=COL[d]); a.text(3.06e5, y - .012, f"{y:.0%}", ha="left", va="top", color=COL[d], weight="bold", fontsize=19, bbox=dict(fc="white", ec="none", alpha=.8, pad=1))
        a.axvline(3e5, color=GREY, ls=":", lw=1.5); a.xaxis.set_major_formatter(K_); a.yaxis.set_major_formatter(PC); a.set_xlim(0, 535000); a.set_ylim(0, 1); a.set_xlabel("Miles on the pump"); a.set_ylabel("Failed by this mileage")
        foot(f, "Thin line: what happened. Thick line: fitted curve. Shaded: 95% range. Failures caught in the shop count as failures; campaign and while-apart changes do not."); pdf.savefig(f); plt.close(f)

        # 4 reman
        rm = R["reman"].set_index("group"); r_, n_ = rm.loc["Reman, fitted by our shops"], rm.loc["New OEM, all"]
        f, a = page(f"By 100k miles {r_.p_100k:.0%} of reman pumps have failed, and {n_.p_100k:.0%} of new ones", "Replacement pumps fitted since June 2022: share failed by pump miles")
        for k, c, lab in (("REMAN", RED, "Reman"), ("NEW", INK, "New OEM")):
            t, Hh, V, n = R["NAr"][k]; m = (n >= 20) & (t <= 2e5); lo, hi = Hh[m] - 1.96 * V[m] ** .5, Hh[m] + 1.96 * V[m] ** .5; xs = np.r_[0, t[m]]
            a.fill_between(xs, np.r_[0, 1 - np.exp(-np.maximum(lo, 0))], np.r_[0, 1 - np.exp(-hi)], step="post", color=c, alpha=.14, lw=0); a.step(xs, np.r_[0, 1 - np.exp(-Hh[m])], where="post", color=c, lw=4)
            last = min(xs[-1], 2e5); a.text(last + 2500, 1 - np.exp(-Hh[m][min(np.searchsorted(t[m], last, "right") - 1, m.sum() - 1)]), lab, color=c, weight="bold", fontsize=22, va="center")
        a.set_xlim(0, 222000); a.set_xticks(range(0, 200001, 50000)); a.set_ylim(0, .42); a.xaxis.set_major_formatter(K_); a.yaxis.set_major_formatter(PC); a.set_xlabel("Miles on the pump"); a.set_ylabel("Failed by this mileage")
        for m in (50, 100, 150): a.axvline(m * 1000, color=GREY, ls=":", lw=1.2)
        be = R3["breakeven"]; foot(f, f"{int(r_.pumps)} reman and {int(n_.pumps)} new pumps. Reman saves $274 at the parts counter; extra failures use that up after about {be['LOC']/1000:.0f}k to {be['OTR']/1000:.0f}k miles, depending on duty."); pdf.savefig(f); plt.close(f)

        # 5 cost by interval
        tb = R3["table"]; f, a = page("A schedule cuts pump cost per tractor by 35% to 40%", "Expected pump cost for one tractor, delivery to the 600,000-mile trade", (.085, .165, .86, .6))
        xs = [100, 150, 200, 250, 300, 350, 400, 450, 500]
        for d in DUTIES:
            q = tb[(tb.duty == d) & (tb.policy == "schedule, new pumps only")].set_index("interval").cost; y = [q[x_ * 1000.0] for x_ in xs]; b = tb[(tb.duty == d) & tb.policy.str.startswith("as we are")].cost.iloc[0]
            a.plot(xs, y, "-o", color=COL[d], lw=3.5, ms=8); T = C.RULE[d] / 1000; a.plot(T, q[T * 1000.0], "o", ms=24, mfc="none", mec=COL[d], mew=4); a.plot(560, b, "D", ms=13, color=COL[d])

… (the rest is in the original file)
```

## pump\_study/code/step6\_workbook.py

[Open the file](output/pump_study/code/step6_workbook.py) · Python code, 29 KB

```
"""Step 6. The Excel workbook."""
import os, pickle, shutil, subprocess, tempfile, textwrap, numpy as np, pandas as pd, config as C
from openpyxl import Workbook
from openpyxl.styles import Font as Font_, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L_
from common import *

Font = lambda **k: Font_(**{"name": "Calibri", "size": 11, **k})
HEAD = PatternFill("solid", fgColor="22313F"); INP = Font(name="Calibri", size=11, color="1F4FBF"); BAND = PatternFill("solid", fgColor="E8F0F8"); thin = Side(style="thin", color="C5CDD5")

class Sheet:
    def __init__(s, wb, name, title, note=None, widths=()):
        s.ws = wb.create_sheet(name); s.ws.sheet_view.showGridLines = False; s.ws["A1"] = title; s.ws["A1"].font = Font(size=15, bold=True); s.r = 2
        for n in ([note] if isinstance(note, str) else note or []): s.ws.cell(s.r, 1, n).font = Font(color="52606D"); s.r += 1
        s.r += 1
        for i, w in enumerate(widths): s.ws.column_dimensions[L_(i + 1)].width = w
    def head(s, t): s.ws.cell(s.r, 1, t).font = Font(size=12, bold=True); s.r += 1
    def text(s, t):
        for q in textwrap.wrap(t, 150): s.ws.cell(s.r, 1, q).font = Font(); s.r += 1
    def table(s, cols, rows, fmt=None, bold=(), inputs=()):
        for j, c in enumerate(cols):
            x = s.ws.cell(s.r, j + 1, c); x.font = Font(bold=True, color="FFFFFF"); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 0 else "center")
        s.ws.row_dimensions[s.r].height = 15 * max(1 + len(str(c)) // max(int((s.ws.column_dimensions[L_(j + 1)].width or 10)) - 1, 1) for j, c in enumerate(cols)) + 4
        s.r += 1; first = s.r
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if isinstance(v, (np.integer,)): v = int(v)
                if isinstance(v, (float, np.floating)) and np.isnan(v): v = None
                elif isinstance(v, np.floating): v = float(v)
                if isinstance(v, pd.Timestamp): v = v.normalize().to_pydatetime()
                x = s.ws.cell(s.r, j + 1, v); f = fmt[j] if fmt else None
                if f: x.number_format = f
                x.border = Border(bottom=thin)
                if not j: x.alignment = Alignment(horizontal="left")
                if j: x.alignment = Alignment(horizontal="left" if isinstance(v, str) and not v.startswith("=") and len(v) > 14 else "center")
                if i in bold: x.font = Font(bold=True); x.fill = BAND
                if j in inputs: x.font = INP
            s.r += 1
        s.r += 1; return first
    def freeze(s, cell, flt=None):
        s.ws.freeze_panes = cell
        if flt: s.ws.auto_filter.ref = flt

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R, R3, R4 = (pickle.load(open(os.path.join(work, f"s{i}.pkl"), "rb")) for i in (2, 3, 4))
    th, B, K, U, X, sc, bt = R["th"], R["B"], R3["K"], R4["U"], R4["X"], R4["sc"], R4["bt"]; fy0 = ts(C.FY_START); fy = f"FY{(fy0.year+1)%100}"; q = lambda x, p=(.025, .975): [float(v) for v in np.quantile(x, p)]
    wb = Workbook(); wb.remove(wb.active); usd, n0, n1, pc, dt, n2 = "$#,##0", "#,##0", "#,##0.0", "0%", "mm/dd/yyyy", "0.00"
    s0 = Sheet(wb, "Summary", "Coolant pumps: change schedule, reman, FY27 forecast", None, (62, 18, 18, 18, 18, 18))

    # ---------- costs (built first so other sheets can point at it) ----------
    c = Sheet(wb, "Costs", "Cost per pump event, FY27 rates", "From pump_event_cost_FY27.xlsx, rev. 02/20/2026. Blue cells are inputs: change one and the dollar columns in this workbook follow.", (44, 20, 20, 24, 20))
    ki = ["planned_C", "planned_alone", "shop_unplanned", "road"]; f0 = c.r + 1
    items = [("Pump, new OEM, net of core", "pump"), ("Gaskets and coolant", "gasket"), ("Labor hours", "labor_hr"), ("Labor rate, $/hr", "rate"), ("Tow or service call", "tow"), ("Days out of service", "days"), ("Out of service, $/day", "oos"), ("Driver layover, $/day", "layover"), ("Late load or repower", "late")]
    c.table(["Line", "Planned, during a C service", "Planned, stand-alone visit", "Unplanned, caught in our shop", "Road breakdown"], [[a] + [K[k][b] for k in ki] for a, b in items], [None] + ["#,##0.0#"] * 4, inputs=(1, 2, 3, 4)); c.r -= 1
    for lab, fm in (("Total per event", "={0}%d+{0}%d+{0}%d*{0}%d+{0}%d+{0}%d*({0}%d+{0}%d)+{0}%d" % (f0, f0+1, f0+2, f0+3, f0+4, f0+5, f0+6, f0+7, f0+8)), ("Of which cash (no out-of-service charge)", "={0}%d-{0}%d*{0}%d" % (f0+9, f0+5, f0+6))):
        c.ws.cell(c.r, 1, lab).font = Font(bold=True)
        for j in range(4): x = c.ws.cell(c.r, j + 2, fm.format(L_(j + 2))); x.number_format = "$#,##0.00"; x.font = Font(bold=True); x.alignment = Alignment(horizontal="center")
        c.r += 1
    c.r += 1; c.ws.cell(c.r, 1, "Reman saving per in-house job"); x = c.ws.cell(c.r, 2, K["reman_saving"]); x.number_format = usd; x.font = INP; x.alignment = Alignment(horizontal="center")
    CP_, CS_, CR_ = f"Costs!$B${f0+10}", f"Costs!$D${f0+10}", f"Costs!$E${f0+10}"; PC, PS, PR_, RM = f"Costs!$B${f0+9}", f"Costs!$D${f0+9}", f"Costs!$E${f0+9}", f"Costs!$B${c.r}"; c.r += 2
    c.text("Road breakdown covers both a vendor repair and a tow to our terminal, per the Finance note.")

    # ---------- unit list ----------
    names = {"E13": "421310-WPA", "E15": "421510-WP"}; M = X.merge(U, left_on="i", right_index=True); camp = set(S[(S.exclusion == "campaign 23-118 original pump")].vin)
    def note(r):
        t = []
        if r.vin in camp and r.pump_no == 0: t.append("Missed campaign 23-118")
        if r.dash_low_by: t.append(f"ECM swapped: dash should show about {max(r.c_mi - r.dash_low_by, 0):,.0f} at this C")
        if r.history == "UNKNOWN": t.append("Pump history before 07/2020 unknown; check its age first")
        if r.history == "ASSUMED_ORIGINAL": t.append("Taken as the factory pump")
        return ". ".join(t)
    Lx = M[M.scheduled].sort_values(["month", "saving"], ascending=[True, False]).reset_index(drop=True); Rv = M[M.due & ~M.i.isin(Lx.i) & (M.saving > 0)].sort_values(["month", "saving"], ascending=[True, False]).reset_index(drop=True)
    cols = ["No.", "Month", "Unit no.", "Home shop", "Duty", "Engine", "Do it at this C (tractor miles)", "Expected date", "Miles on pump then", "Pump installed", "Tractor miles 03/06/26", "Chance of a pump road breakdown in FY27 if left", "Saving over the tractor's remaining life", "Part to fit (new OEM)", "Note", "VIN"]
    W = (6, 10, 9, 9, 8, 8, 16, 13, 13, 13, 13, 18, 16, 15, 64, 22); fm = ["0", "mmm yyyy", "0", None, None, None, n0, dt, n0, dt, n0, pc, usd, None, None, None]
    def rows(G, num=True): return [[i + 1, fy0 + pd.DateOffset(months=int(r.month)), r.unit_no, r.domicile, r.duty, r.engine, r.c_mi, r.visit, round(r.pump_at_visit, -2), None if r.history == "UNKNOWN" else r.install_date, round(r.odo, -2), r.p_road_fy, r.saving, names[r.engine], note(r), r.vin] for i, r in enumerate(G.itertuples())]
    u = Sheet(wb, "Unit list", f"First-year unit list: {len(Lx)} tractors, {C.SLOTS_PER_MONTH} a month", ["In order: month, then dollars saved. Each job rides on the C service shown. Miles are life-to-date; where the ECM was swapped the dash reads low (see Note).",
              f"Before pulling a unit, check Accounts Payable for an open pump invoice: about {U.p_unseen.sum():.0f} tractors fleet-wide have had a road pump change that has not posted yet."], W)
    h = u.r; u.table(cols, rows(Lx), fm); u.freeze(f"D{h+1}", f"A{h}:P{h+len(Lx)}")
    v = Sheet(wb, "Reserves", f"Reserve list: {len(Rv)} more tractor visits due in FY27 but outside the {12*C.SLOTS_PER_MONTH} slots", ["When a listed unit has already failed, been traded or does not show, take the next reserve for that month.", "A tractor with two C services in the year appears at each one that is due."], W)
    h = v.r; v.table(cols, rows(Rv), fm); v.freeze(f"D{h+1}", f"A{h}:P{h+len(Rv)}")

    # ---------- forecast ----------

… (the rest is in the original file)
```

## pump\_study/pump\_analysis.xlsx

[Open the file](output/pump_study/pump_analysis.xlsx) · Excel workbook, 243 KB

**Sheet: Summary**

| Coolant pumps: change schedule, reman, FY27 forecast |   |   |   |   |
|---|---|---|---|---|
| The answer |   |   |   |   |
| Question | Answer |   |   |   |
| Change pumps on a schedule at C services? | Yes |   |   |   |
| OTR: at how many pump miles | 300000 |   |   |   |
| REG: at how many pump miles | 200000 |   |   |   |
| LOC: at how many pump miles | 200000 |   |   |   |
| At the 500,000 C: only if the pump has at least | 250000 |   |   |   |
| At the 550,000 C: only if the pump has at least | 300000 |   |   |   |
| Keep fitting reman? | No |   |   |   |
| FY27, tractors owned today |   |   |   |   |
| As we are | Expected | Low | High |   |
| Pump road breakdowns | 167.132 | 141 | 193.025 |   |
| Road breakdown cost | 863721 | 728674 | 997534 |   |
| All pump costs | 1,039,324.23 | 903869 | 1,180,115.96 |   |
| of which cash (no out-of-service charge) | 736329 | 640144 | 836669 |   |
| With the plan | Expected | Low | High | Change |
| Pump road breakdowns | 114.089 | 93 | 136 | -53.0433 |
| Road breakdown cost | 589599 | 480615 | 702834 | -274122 |
| All pump costs | 1,025,664.68 | 914917 | 1,140,575.66 | -13659.5 |
| of which cash (no out-of-service charge) | 818197 | 738851 | 900180 | 81867.8 |
| Low and high are 95% ranges. |   |   |   |   |
| Long run, cost a year |   |   |   |   |
|   | Dollars a year |   |   |   |
| As we are | 994159 |   |   |   |
| Recommended rule | 639462 |   |   |   |
| Sheets |   |   |   |   |
| Unit list | 300 tractors by month, who goes first |   |   |   |
| Reserves | Who steps in |   |   |   |
| FY27 forecast | Counts, ranges, dollars, by month |   |   |   |
| Mileage comparison | Cost by interval and duty, shop load, what-ifs |   |   |   |
| Model results | Pump life by duty |   |   |   |
| Reman vs new | Failure and cost |   |   |   |
| Checks | Back-tests and other factors |   |   |   |
| Costs | Cost inputs |   |   |   |
| All tractors | Pump on every tractor today |   |   |   |
| Method and assumptions | How it was built |   |   |   |

**Sheet: Unit list**

| First-year unit list: 300 tractors, 25 a month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In order: month, then dollars saved. Each job rides on the C service shown. Miles are life-to-date; where the ECM was swapped the dash reads low (see Note). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before pulling a unit, check Accounts Payable for an open pump invoice: about 14 tractors fleet-wide have had a road pump change that has not posted yet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Month | Unit no. | Home shop | Duty | Engine | Do it at this C (tractor miles) | Expected date | Miles on pump then | Pump installed | Tractor miles 03/06/26 | Chance of a pump road breakdown in FY27 if left | Saving over the tractor's remaining life | Part to fit (new OEM) | Note | VIN |
| 1 | 2026-04-01 | 5265 | NSH | OTR | E15 | 400000 | 2026-04-05 | 400000 | 2022-06-23 | 390900 | 0.3765 | 2218.85 | 421510-WP |   | 1H9CBR2A2NN584286 |
| 2 | 2026-04-01 | 4990 | ATL | REG | E15 | 500000 | 2026-04-14 | 500000 | 2021-07-18 | 490400 | 0.4078 | 2072.15 | 421510-WP |   | 1H9CBFUPZMN574740 |
| 3 | 2026-04-01 | 4964 | DAL | REG | E15 | 500000 | 2026-04-27 | 500000 | 2021-06-16 | 486700 | 0.4185 | 1988.29 | 421510-WP |   | 1H9CBE11RMN573889 |
| 4 | 2026-04-01 | 5148 | ATL | LOC | E13 | 500000 | 2026-04-12 | 500000 | 2021-12-03 | 493600 | 0.3063 | 1903.78 | 421310-WPA |   | 1H9ABTVJNMN580290 |
| 5 | 2026-04-01 | 5326 | DAL | REG | E15 | 400000 | 2026-04-03 | 400000 | 2022-07-17 | 392500 | 0.3693 | 1661.53 | 421510-WP |   | 1H9CBMK46NN586543 |
| 6 | 2026-04-01 | 4963 | DAL | REG | E15 | 400000 | 2026-04-14 | 400000 | 2021-06-15 | 391100 | 0.3225 | 1632.49 | 421510-WP |   | 1H9CB3187MN573852 |
| 7 | 2026-04-01 | 5439 | DAL | REG | E15 | 400000 | 2026-04-12 | 400000 | 2023-01-27 | 389600 | 0.3892 | 1627.61 | 421510-WP |   | 1H9CBPXJ7PN590132 |
| 8 | 2026-04-01 | 5364 | NSH | REG | E15 | 350000 | 2026-04-18 | 350000 | 2022-09-09 | 340300 | 0.274 | 1616 | 421510-WP |   | 1H9CBS5EDNN587838 |
| 9 | 2026-04-01 | 5440 | ATL | OTR | E13 | 350000 | 2026-04-02 | 350000 | 2023-01-27 | 341400 | 0.321 | 1604.53 | 421310-WPA |   | 1H9ABXTCHPN590169 |
| 10 | 2026-04-01 | 5300 | DAL | OTR | E15 | 400000 | 2026-04-25 | 400000 | 2022-07-09 | 385200 | 0.3573 | 1572.81 | 421510-WP |   | 1H9CBKNVRNN585729 |
| 11 | 2026-04-01 | 3539 | NSH | OTR | E15 | 350000 | 2026-04-16 | 350000 | 2023-08-17 | 335400 | 0.359 | 1572.06 | 421510-WP |   | 1H9CB27G8PN593351 |
| 12 | 2026-04-01 | 4966 | NSH | LOC | E15 | 400000 | 2026-04-06 | 400000 | 2021-06-17 | 394900 | 0.2357 | 1543.27 | 421510-WP |   | 1H9CBE8Y9MN573963 |
| 13 | 2026-04-01 | 5401 | NSH | REG | E13 | 350000 | 2026-04-08 | 350000 | 2022-10-21 | 342600 | 0.274 | 1530.04 | 421310-WPA |   | 1H9ABNEU5NN588948 |
| 14 | 2026-04-01 | 5463 | ATL | LOC | E15 | 400000 | 2026-04-26 | 400000 | 2023-02-22 | 387800 | 0.2935 | 1445.39 | 421510-WP |   | 1H9CBKHNXPN590983 |
| 15 | 2026-04-01 | 4773 | NSH | LOC | E13 | 450000 | 2026-04-03 | 343000 | 2021-06-02 | 445500 | 0.1935 | 1433.24 | 421310-WPA |   | 1H9ABYX17LN567784 |
| 16 | 2026-04-01 | 5470 | NSH | REG | E13 | 350000 | 2026-04-27 | 350000 | 2023-02-24 | 336400 | 0.3167 | 1389.67 | 421310-WPA |   | 1H9ABRS39PN591205 |
| 17 | 2026-04-01 | 5546 | NSH | OTR | E13 | 300000 | 2026-04-21 | 300000 | 2023-08-22 | 285200 | 0.2782 | 1345.22 | 421310-WPA |   | 1H9ABUHNFPN593832 |
| 18 | 2026-04-01 | 3955 | DAL | LOC | E15 | 400000 | 2026-04-13 | 395600 |   | 394600 | 0.217 | 1204.9 | 421510-WP | Pump history before 07/2020 unknown; check its age first | 1H9CBY83WJN541699 |
| 19 | 2026-04-01 | 5467 | DAL | REG | E13 | 350000 | 2026-04-14 | 350000 | 2023-02-24 | 339200 | 0.33 | 1139.05 | 421310-WPA |   | 1H9AB6C25PN591131 |
| 20 | 2026-04-01 | 4981 | NSH | LOC | E13 | 350000 | 2026-04-28 | 350000 | 2021-07-15 | 342700 | 0.1655 | 1120.77 | 421310-WPA |   | 1H9ABUB5TMN574407 |
| 21 | 2026-04-01 | 5560 | NSH | OTR | E15 | 300000 | 2026-04-24 | 300000 | 2023-08-30 | 284500 | 0.2612 | 1037.54 | 421510-WP |   | 1H9CBSB3YPN594350 |
| 22 | 2026-04-01 | 5535 | NSH | OTR | E15 | 300000 | 2026-04-03 | 300000 | 2023-08-18 | 291500 | 0.2432 | 983.447 | 421510-WP |   | 1H9CB63JFPN593462 |
| 23 | 2026-04-01 | 4340 | ATL | LOC | E13 | 350000 | 2026-04-30 | 349900 |   | 342200 | 0.1825 | 932.308 | 421310-WPA | Pump history before 07/2020 unknown; check its age first | 1H9ABC93FKN554205 |
| 24 | 2026-04-01 | 5295 | NSH | LOC | E15 | 350000 | 2026-04-14 | 350000 | 2022-07-01 | 344600 | 0.184 | 885.266 | 421510-WP |   | 1H9CBSMTBNN585544 |
| 25 | 2026-04-01 | 5689 | DAL | LOC | E15 | 250000 | 2026-04-14 | 250000 | 2024-03-02 | 244200 | 0.103 | 844.265 | 421510-WP |   | 1H9CB03BZRN598679 |
| 26 | 2026-05-01 | 5511 | NSH | OTR | E13 | 400000 | 2026-05-12 | 400000 | 2023-04-04 | 377500 | 0.3907 | 2057.82 | 421310-WPA |   | 1H9ABSCVEPN592648 |
| 27 | 2026-05-01 | 5515 | NSH | OTR | E15 | 400000 | 2026-05-09 | 400000 | 2023-08-12 | 375100 | 0.4208 | 1952.84 | 421510-WP |   | 1H9CB2EMTPN592796 |
| 28 | 2026-05-01 | 5466 | NSH | OTR | E15 | 400000 | 2026-05-12 | 400000 | 2023-02-24 | 375800 | 0.4178 | 1948.51 | 421510-WP |   | 1H9CB8XL4PN591094 |
| 29 | 2026-05-01 | 5492 | DAL | OTR | E15 | 400000 | 2026-05-09 | 400000 | 2023-03-30 | 378200 | 0.4032 | 1948 | 421510-WP |   | 1H9CBA2VDPN591945 |
| 30 | 2026-05-01 | 5446 | NSH | OTR | E13 | 400000 | 2026-05-17 | 400000 | 2023-01-28 | 376700 | 0.3708 | 1932.53 | 421310-WPA |   | 1H9AB8020PN590354 |
| 31 | 2026-05-01 | 4945 | NSH | REG | E15 | 450000 | 2026-05-19 | 450000 | 2021-06-11 | 434600 | 0.3483 | 1862.38 | 421510-WP |   | 1H9CBWTE4MN573223 |
| 32 | 2026-05-01 | 5013 | ATL | REG | E13 | 450000 | 2026-05-11 | 450000 | 2021-08-11 | 432900 | 0.3887 | 1849.22 | 421310-WPA |   | 1H9AB0U4JMN575517 |
| 33 | 2026-05-01 | 5004 | ATL | REG | E15 | 450000 | 2026-05-24 | 450000 | 2021-07-20 | 431700 | 0.3613 | 1845.7 | 421510-WP |   | 1H9CBK2NHMN575184 |
| 34 | 2026-05-01 | 5502 | NSH | OTR | E13 | 350000 | 2026-05-06 | 350000 | 2023-04-01 | 330400 | 0.3182 | 1837.64 | 421310-WPA |   | 1H9ABX98JPN592241 |
| 35 | 2026-05-01 | 3127 | NSH | REG | E13 | 450000 | 2026-05-30 | 450000 | 2021-08-20 | 431600 | 0.3425 | 1807.79 | 421310-WPA |   | 1H9AB1FWDMN576368 |
| 36 | 2026-05-01 | 5582 | ATL | OTR | E13 | 350000 | 2026-05-25 | 350000 | 2023-09-05 | 321900 | 0.338 | 1749.3 | 421310-WPA |   | 1H9AB5U6UPN595053 |
| 37 | 2026-05-01 | 3525 | ATL | OTR | E15 | 400000 | 2026-05-29 | 400000 | 2022-06-29 | 375900 | 0.3372 | 1626.94 | 421510-WP |   | 1H9CBHKS8NN585248 |
| 38 | 2026-05-01 | 4944 | NSH | LOC | E15 | 450000 | 2026-05-24 | 450000 | 2021-06-10 | 437200 | 0.2682 | 1615.02 | 421510-WP |   | 1H9CBY5RGMN573186 |
| 39 | 2026-05-01 | 5527 | ATL | OTR | E13 | 350000 | 2026-05-26 | 350000 | 2023-08-16 | 321100 | 0.3543 | 1560.32 | 421310-WPA |   | 1H9ABJTEXPN593203 |
| 40 | 2026-05-01 | 5591 | DAL | OTR | E15 | 350000 | 2026-05-02 | 350000 | 2023-09-17 | 329800 | 0.3573 | 1529.53 | 421510-WP |   | 1H9CBT7XBPN595349 |
| 41 | 2026-05-01 | 4323 | ATL | LOC | E13 | 400000 | 2026-05-01 | 399900 |   | 391200 | 0.2415 | 1513.58 | 421310-WPA | Pump history before 07/2020 unknown; check its age first | 1H9ABWZMEKN553687 |
| 42 | 2026-05-01 | 5490 | NSH | REG | E13 | 400000 | 2026-05-16 | 400000 | 2023-03-30 | 379600 | 0.3603 | 1512.84 | 421310-WPA | ECM swapped: dash should show about 79,942 at this C | 1H9ABAK00PN591908 |
| 43 | 2026-05-01 | 5359 | DAL | REG | E15 | 400000 | 2026-05-31 | 400000 | 2022-09-07 | 378600 | 0.3307 | 1496.73 | 421510-WP |   | 1H9CB1SSDNN587653 |
| 44 | 2026-05-01 | 3413 | NSH | LOC | E13 | 400000 | 2026-05-16 | 400000 | 2021-12-03 | 387700 | 0.2582 | 1422.42 | 421310-WPA | ECM swapped: dash should show about 322,329 at this C | 1H9ABWFDXMN580179 |
| 45 | 2026-05-01 | 5408 | NSH | OTR | E15 | 400000 | 2026-05-12 | 400000 | 2022-10-22 | 379500 | 0.3625 | 1407.59 | 421510-WP |   | 1H9CBKCXANN589170 |
| 46 | 2026-05-01 | 5379 | ATL | OTR | E13 | 400000 | 2026-05-30 | 400000 | 2022-10-16 | 374600 | 0.3503 | 1365.79 | 421310-WPA |   | 1H9ABAG2LNN588319 |
| 47 | 2026-05-01 | 4946 | NSH | LOC | E13 | 500000 | 2026-05-22 | 500000 | 2021-06-11 | 488500 | 0.276 | 1300.6 | 421310-WPA |   | 1H9ABMMYKMN573260 |
| 48 | 2026-05-01 | 4047 | NSH | LOC | E15 | 450000 | 2026-05-13 | 441000 |   | 440100 | 0.2445 | 1098.17 | 421510-WP | Pump history before 07/2020 unknown; check its age first | 1H9CBMBP6JN544918 |
| 49 | 2026-05-01 | 5438 | NSH | REG | E15 | 350000 | 2026-05-19 | 350000 | 2023-01-26 | 329900 | 0.3245 | 1089.84 | 421510-WP |   | 1H9CBHJ64PN590095 |
| 50 | 2026-05-01 | 5140 | NSH | REG | E13 | 500000 | 2026-05-20 | 347900 | 2023-04-02 | 481400 | 0.2868 | 1064.6 | 421310-WPA |   | 1H9ABRVPPMN580031 |
| 51 | 2026-06-01 | 3866 | ATL | REG | E15 | 450000 | 2026-06-26 | 450000 | 2022-06-25 | 422200 | 0.3735 | 1795.37 | 421510-WP |   | 1H9CB69Y2NN584471 |
| 52 | 2026-06-01 | 4824 | ATL | REG | E15 | 500000 | 2026-06-20 | 500000 | 2020-05-16 | 478900 | 0.372 | 1749.89 | 421510-WP | Taken as the factory pump | 1H9CBK04LLN569338 |
| 53 | 2026-06-01 | 5424 | NSH | OTR | E13 | 400000 | 2026-06-16 | 400000 | 2023-01-20 | 368100 | 0.363 | 1702.52 | 421310-WPA |   | 1H9AB9PANPN589577 |
| 54 | 2026-06-01 | 5178 | DAL | REG | E15 | 500000 | 2026-06-15 | 500000 | 2022-04-06 | 473000 | 0.4195 | 1668.76 | 421510-WP |   | 1H9CB6MSWNN581400 |
| 55 | 2026-06-01 | 5212 | DAL | REG | E15 | 450000 | 2026-06-26 | 450000 | 2022-05-07 | 423000 | 0.3857 | 1665.92 | 421510-WP |   | 1H9CB4NBCNN582510 |
| 56 | 2026-06-01 | 3214 | DAL | REG | E13 | 500000 | 2026-06-26 | 500000 | 2021-08-15 | 473100 | 0.4103 | 1649.57 | 421310-WPA |   | 1H9ABGTKDMN575887 |

… (244 more rows in the original file)

**Sheet: Reserves**

| Reserve list: 446 more tractor visits due in FY27 but outside the 300 slots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| When a listed unit has already failed, been traded or does not show, take the next reserve for that month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A tractor with two C services in the year appears at each one that is due. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Month | Unit no. | Home shop | Duty | Engine | Do it at this C (tractor miles) | Expected date | Miles on pump then | Pump installed | Tractor miles 03/06/26 | Chance of a pump road breakdown in FY27 if left | Saving over the tractor's remaining life | Part to fit (new OEM) | Note | VIN |
| 1 | 2026-04-01 | 5286 | NSH | REG | E13 | 400000 | 2026-04-18 | 264200 | 2023-10-06 | 389900 | 0.1883 | 803.814 | 421310-WPA |   | 1H9AB442RNN585174 |
| 2 | 2026-04-01 | 3365 | DAL | LOC | E13 | 250000 | 2026-04-30 | 250000 | 2023-08-29 | 241300 | 0.109 | 768.476 | 421310-WPA |   | 1H9ABRF0MPN594165 |
| 3 | 2026-04-01 | 5625 | ATL | REG | E15 | 300000 | 2026-04-19 | 300000 | 2023-10-01 | 288300 | 0.2642 | 694.916 | 421510-WP |   | 1H9CB5H7APN596533 |
| 4 | 2026-04-01 | 5426 | DAL | LOC | E13 | 250000 | 2026-04-19 | 250000 | 2023-01-22 | 243100 | 0.1065 | 646.039 | 421310-WPA |   | 1H9AB1BZNPN589651 |
| 5 | 2026-04-01 | 5618 | ATL | REG | E15 | 300000 | 2026-04-10 | 300000 | 2023-09-29 | 290900 | 0.252 | 638.642 | 421510-WP |   | 1H9CB2H9PPN596274 |
| 6 | 2026-04-01 | 5539 | NSH | LOC | E13 | 300000 | 2026-04-01 | 300000 | 2023-08-19 | 295900 | 0.1497 | 631.825 | 421310-WPA |   | 1H9AB78H2PN593610 |
| 7 | 2026-04-01 | 5456 | NSH | REG | E13 | 300000 | 2026-04-10 | 300000 | 2023-02-19 | 290800 | 0.266 | 602.132 | 421310-WPA |   | 1H9ABN5G7PN590798 |
| 8 | 2026-04-01 | 5201 | DAL | LOC | E13 | 400000 | 2026-04-06 | 230000 | 2023-11-30 | 395000 | 0.1082 | 596.345 | 421310-WPA |   | 1H9ABA6FJNN582214 |
| 9 | 2026-04-01 | 5473 | ATL | REG | E15 | 300000 | 2026-04-13 | 300000 | 2023-03-24 | 289800 | 0.2675 | 587.443 | 421510-WP |   | 1H9CBHKVUPN591353 |
| 10 | 2026-04-01 | 5280 | DAL | REG | E13 | 300000 | 2026-04-24 | 300000 | 2022-06-28 | 288400 | 0.223 | 586.474 | 421310-WPA | Missed campaign 23-118 | 1H9ABRZHWNN584915 |
| 11 | 2026-04-01 | 5602 | NSH | REG | E15 | 300000 | 2026-04-28 | 300000 | 2023-09-24 | 285000 | 0.2557 | 585.595 | 421510-WP |   | 1H9CBJKZUPN595756 |
| 12 | 2026-04-01 | 5841 | ATL | REG | E13 | 250000 | 2026-04-09 | 250000 | 2024-06-01 | 240400 | 0.2062 | 493.962 | 421310-WPA |   | 1H9ABKWW5RN603896 |
| 13 | 2026-04-01 | 5646 | NSH | LOC | E15 | 200000 | 2026-04-18 | 200000 | 2023-11-14 | 193200 | 0.0705 | 477.558 | 421510-WP |   | 1H9CBVRUXPN597273 |
| 14 | 2026-04-01 | 5353 | NSH | LOC | E15 | 200000 | 2026-04-23 | 200000 | 2022-09-05 | 192800 | 0.0688 | 469.844 | 421510-WP |   | 1H9CB15J4NN587394 |
| 15 | 2026-04-01 | 5735 | NSH | REG | E15 | 200000 | 2026-04-04 | 200000 | 2024-04-22 | 191600 | 0.1422 | 455.074 | 421510-WP |   | 1H9CBC6L0RN600270 |
| 16 | 2026-04-01 | 5383 | ATL | REG | E15 | 400000 | 2026-04-21 | 207500 | 2024-06-02 | 388100 | 0.1293 | 437.256 | 421510-WP |   | 1H9CBY9MLNN588430 |
| 17 | 2026-04-01 | 5226 | NSH | LOC | E13 | 400000 | 2026-04-06 | 203000 | 2023-10-31 | 394700 | 0.0798 | 428.131 | 421310-WPA |   | 1H9AB86UJNN583028 |
| 18 | 2026-04-01 | 5607 | NSH | REG | E13 | 250000 | 2026-04-24 | 250000 | 2023-09-27 | 237700 | 0.1995 | 418.284 | 421310-WPA |   | 1H9ABX6BJPN595904 |
| 19 | 2026-04-01 | 5603 | DAL | REG | E13 | 250000 | 2026-04-14 | 250000 | 2023-09-24 | 239400 | 0.2003 | 416.086 | 421310-WPA |   | 1H9AB96EZPN595793 |
| 20 | 2026-04-01 | 5302 | DAL | REG | E13 | 350000 | 2026-04-29 | 229800 | 2023-10-30 | 336100 | 0.1645 | 354.05 | 421310-WPA |   | 1H9ABELB2NN585766 |
| 21 | 2026-04-01 | 5699 | NSH | REG | E15 | 200000 | 2026-04-01 | 200000 | 2024-03-07 | 192900 | 0.14 | 326.448 | 421510-WP |   | 1H9CBJ664RN599123 |

… (the rest is in the original file)

## pump\_study/pump\_charts.pdf

[Open the file](output/pump_study/pump_charts.pdf) · PDF, 87 KB

```
--- page 1 of 8 ---
0
50
100
150
200
250
300
350
400
450
500
550
600
Tractor miles (thousands)
300k
OTR
every 300k
200k
400k
REG
every 200k
200k
400k
LOC
every 200k
trade
Change coolant pumps during C services, by pump miles
Planned changes over a tractor's life when nothing fails early. New OEM pumps only.
Count miles from the day the pump went in.  Near trade, change fewer: at the 500k C only pumps at 250k or more, at the 550k C only 300k or more.
A reman pump already on a tractor stays until it fails, then a new OEM pump goes in.

--- page 2 of 8 ---
2021
2022
2023
2024
2025
0
50
100
150
200
250
Pumps
139
109
142
93
149
106
135
114
130
93
On the road
Caught in
our shops
More than half of failed pumps die on the road, 130 to 149 a year
Failed coolant pumps, 12 months ending November 5 of each year
Road includes units towed to a terminal and finished there. Stops at 11/05/2025: later vendor invoices are still arriving.

--- page 3 of 8 ---
0k
100k
200k
300k
400k
500k
Miles on the pump
0%
20%
40%
60%
80%
100%
Failed by this mileage
OTR
REG
LOC
24%
30%
43%
New pumps wear out, and local duty wears them out soonest
Share of new OEM pumps that have failed, by pump miles
Thin line: what happened. Thick line: fitted curve. Shaded: 95% range. Failures caught in the shop count as failures; campaign and while-apart changes do not.

--- page 4 of 8 ---
0k
50k
100k
150k
200k
Miles on the pump
0%
5%
10%
15%
20%
25%
30%
35%
40%
Failed by this mileage
Reman
New OEM
By 100k miles 18% of reman pumps have failed, and 1% of new ones
Replacement pumps fitted since June 2022: share failed by pump miles
445 reman and 516 new pumps. Reman saves $274 at the parts counter; extra failures use that up after about 35k to 57k miles, depending on duty.

--- page 5 of 8 ---
100k
150k
200k
250k
300k
350k
400k
450k
500k
No schedule
(as we are)
Change the pump when it reaches
$2,000
$2,500
$3,000
$3,500
$4,000
$4,500
$5,000
Cost per tractor
OTR  $4,453
OTR $2,839
REG  $4,748
REG $2,865
LOC  $4,759
LOC $3,075
A schedule cuts pump cost per tractor by 35% to 40%
Expected pump cost for one tractor, delivery to the 600,000-mile trade
Circled: recommended. Downtime is included at $780 a day. Vertical axis starts at $2,000.

--- page 6 of 8 ---
0
5
10
15
20
25
30
35
Planned pump jobs a month
200k for everybody
OTR 300k,
REG and LOC 200k
300k for everybody
No schedule
32 a month
$609k
22 a month
$639k
14 a month
$687k
0
$994k
shop limit 25
Cost a year
OTR at 300k keeps the work inside 25 jobs a month
Planned pump jobs a month in the long run, and what pumps cost the fleet per year
Long run, once the backlog is cleared. Cost includes breakdowns, shop repairs, planned jobs and downtime.

--- page 7 of 8 ---
As we are
With the plan
0
25
50
75
100
125
150
175
200
225
Road breakdowns
167
141 to 193
114
93 to 136
As we are
With the plan
$0k
$200k
$400k
$600k
$800k
$1,000k
$1,200k
Road
$864k
Road
$590k
Shop repair
$176k
Shop repair
$141k
Planned
$295k
$1,039k
$1,026k
All pump costs
FY27: 167 road breakdowns as we are, 114 with the plan
Tractors owned today, April 2026 through March 2027
Black bars: 95% range. Year one pays for 300 planned jobs, so total dollars barely move; breakdowns do.

--- page 8 of 8 ---
Apr
May
Jun
Jul
Aug
Sep
Oct
Nov Dec
Jan
Feb
Mar
0
5
10
15
20
25
Jobs
12
15
5
13
14
7
10
11
12
13
9
12
5
7
12
6
6
12
8
6
4
9
5
6
8
3
8
6
5
6
7
8
9
3
11
7
NSH
ATL
DAL
Who goes first: 25 tractors a month, starting in April
Planned pump jobs by shop and month; each is done at the tractor's own C service
April, in order
1
5265 OTR  NSH
2
4990 REG  ATL
3
4964 REG  DAL
4
5148 LOC  ATL
5
5326 REG  DAL
6
4963 REG  DAL
7
5439 REG  DAL
8
5364 REG  NSH
9
5440 OTR  ATL
10 5300 OTR  DAL
11 3539 OTR  NSH
12 4966 LOC  NSH
13 5401 REG  NSH
14 5463 LOC  ATL
15 4773 LOC  NSH
16 5470 REG  NSH
17 5546 OTR  NSH
18 3955 LOC  DAL
19 5467 REG  DAL
20 4981 LOC  NSH
21 5560 OTR  NSH
22 5535 OTR  NSH
23 4340 LOC  ATL
24 5295 LOC  NSH
25 5689 LOC  DAL
The other 275 units and the reserve list are in the workbook. Dates come from each tractor's recent miles, so some will move.
```

## pump\_study/pump\_memo.docx

[Open the file](output/pump_study/pump_memo.docx) · Word document, 38 KB

**To:** Crystal Stallworth  
**cc:** Timothy Hollis, Andrew Goldberg, Logan Lockhart  
**From:** Fleet Analytics  
**Date:** March 16, 2026

Yes, change pumps during C services. New pumps wear out with miles, and a planned change costs \$984 against \$5,168 for a road breakdown. Change them at 300,000 pump miles on OTR tractors and 200,000 on REG and LOC. Tell the shops to stop fitting reman.

For FY27 that takes pump road breakdowns from about 167 to about 114 on the tractors we own today. Total pump cost barely moves in the first year. In the long run it falls by about \$355,000 a year.

#### At how many miles, and on which tractors

| **Duty** | **Change at (pump miles)** | **New pumps failed by 200,000** | **New pumps failed by 300,000** | **Pump cost per tractor, no schedule** | **Pump cost per tractor, this rule** |
|----------|----------------------------|---------------------------------|---------------------------------|----------------------------------------|--------------------------------------|
| OTR      | 300,000                    | 7%                              | 24%                             | \$4,453                                | \$2,839                              |
| REG      | 200,000                    | 9%                              | 30%                             | \$4,748                                | \$2,865                              |
| LOC      | 200,000                    | 13%                             | 43%                             | \$4,759                                | \$3,075                              |

On cost alone, 200,000 is the cheapest number for all three duties. But that would need about 32 planned jobs a month, and Logan has 25. Moving OTR to 300,000 brings it to about 22. OTR gives up the least by waiting, about \$160 per tractor. If the shops can find 33 jobs a month, use 200,000 for everybody and save roughly another \$31,000 a year.

Near the 600,000-mile trade, change fewer. At the 500,000 C, change only pumps with 250,000 miles or more. At the 550,000 C, only 300,000 or more. Count miles from the day the pump went in, not from the dash.

The job has to ride on a C service. As a separate visit it costs \$1,778, and most of the saving on REG and LOC disappears.

#### Reman or new

Stop fitting reman. By 100,000 miles, 18% of reman pumps had failed, against 1% of new replacement pumps. Reman saves \$274 on the part, and the extra failures use that up within about 35,000 to 57,000 miles. The gap is in the pump and not the shop: new pumps fitted by our own shops last as well as the vendors’. Leave the 217 reman pumps now on the road alone until they fail, then fit new.

#### FY27, for the budget

| **April 2026 to March 2027**      | **As we are**                          | **With the plan**                      |
|-----------------------------------|----------------------------------------|----------------------------------------|
| Pump road breakdowns              | 167 (141 to 193)                       | 114 (93 to 136)                        |
| Cost of those breakdowns          | \$864,000 (\$729,000 to \$998,000)     | \$590,000 (\$481,000 to \$703,000)     |
| All pump costs, with planned jobs | \$1,039,000 (\$904,000 to \$1,180,000) | \$1,026,000 (\$915,000 to \$1,141,000) |
| Of which cash                     | \$736,000 (\$640,000 to \$837,000)     | \$818,000 (\$739,000 to \$900,000)     |

Ranges are 95%. Andrew should note the last line. The totals include \$780 a day for a tractor out of service. Leave that out and the plan costs about \$82,000 more cash in FY27, because we pay for 300 planned jobs up front. Once the backlog is cleared, cash cost is about \$171,000 a year lower too.

The 167 is above the 130 we had in the 12 months to November 5, 2025. Running tractors to 600,000 miles adds about 20 of the difference. The rest comes from the ages of the pumps now in the fleet, and it may be somewhat high: when I tested the method on the last two years, it ran 10% to 15% over. New tractors bought during the year are not counted.

#### Who goes first

The workbook lists 300 tractors by unit number, 25 a month, each at its own C service, ordered by the money saved. April starts with 5265, 4990, 4964, 5148 and 5326. The fleet has 631 tractors due under the rule in FY27, so there is also a reserve list of 320 to pull from when a listed unit fails first or does not show. If Logan can free up more slots this year, doing all of them would cut road breakdowns to about 85 for nearly the same total cost.

#### Before April 1

- Check Accounts Payable before pulling a unit. About 14 tractors have probably had a road pump change since November that has not posted.

- Units 5257 and 5280 are in the campaign 23-118 group but show no campaign pump change. Both are on the reserve list. I would do them at their next C regardless.

- Ask Michelle for a separate reason code for scheduled pump changes. If they are coded PF they will look like failures next quarter.

#### What I am less sure of

We have almost no pumps past 500,000 miles, because tractors used to be traded there. Costs for the last 100,000 miles rest on the fitted curve. Reman evidence is thin past 200,000 miles. Both will firm up over the next few quarters.

## pump\_study/pump\_modeling\_file.csv

[Open the file](output/pump_study/pump_modeling_file.csv) · CSV table, 1.2 MB

| pump\_id | vin | unit\_no | engine | model\_year | in\_service\_date | pump\_no | pump\_type | part\_no | install\_date | install\_wo | install\_reason | install\_tractor\_mi | history | duty | seg\_start\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 593536-0 | 1H9ABEK7NPN593536 | 3105 | E13 | 2023 | 2023-08-18 | 0 | ORIGINAL |   | 2023-08-18 |   | DELIVERED | 0 | FULL | REG | 2023-08-18 |
| 593536-0 | 1H9ABEK7NPN593536 | 3105 | E13 | 2023 | 2023-08-18 | 0 | ORIGINAL |   | 2023-08-18 |   | DELIVERED | 0 | FULL | REG | 2025-11-05 |
| 571854-0 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021 | 2021-05-12 | 0 | ORIGINAL |   | 2021-05-12 |   | DELIVERED | 0 | FULL | OTR | 2021-05-12 |
| 571854-1 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021 | 2021-05-12 | 1 | NEW | V-WTRPMP13 | 2024-03-12 | R1276189 | BD | 305963 | FULL | OTR | 2024-03-12 |
| 571854-1 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021 | 2021-05-12 | 1 | NEW | V-WTRPMP13 | 2024-03-12 | R1276189 | BD | 305963 | FULL | REG | 2024-07-18 |
| 571854-1 | 1H9AB4FB7MN571854 | 3112 | E13 | 2021 | 2021-05-12 | 1 | NEW | V-WTRPMP13 | 2024-03-12 | R1276189 | BD | 305963 | FULL | REG | 2025-11-05 |
| 574888-0 | 1H9CBKF1DMN574888 | 3125 | E15 | 2021 | 2021-07-19 | 0 | ORIGINAL |   | 2021-07-19 |   | DELIVERED | 0 | FULL | REG | 2021-07-19 |
| 574888-1 | 1H9CBKF1DMN574888 | 3125 | E15 | 2021 | 2021-07-19 | 1 | REMAN | RX-42151 | 2025-06-26 | W1302118 | UR | 330078 | FULL | REG | 2025-06-26 |
| 574888-1 | 1H9CBKF1DMN574888 | 3125 | E15 | 2021 | 2021-07-19 | 1 | REMAN | RX-42151 | 2025-06-26 | W1302118 | UR | 330078 | FULL | REG | 2025-11-05 |
| 576368-0 | 1H9AB1FWDMN576368 | 3127 | E13 | 2021 | 2021-08-20 | 0 | ORIGINAL |   | 2021-08-20 |   | DELIVERED | 0 | FULL | OTR | 2021-08-20 |
| 576368-0 | 1H9AB1FWDMN576368 | 3127 | E13 | 2021 | 2021-08-20 | 0 | ORIGINAL |   | 2021-08-20 |   | DELIVERED | 0 | FULL | REG | 2024-08-10 |
| 576368-0 | 1H9AB1FWDMN576368 | 3127 | E13 | 2021 | 2021-08-20 | 0 | ORIGINAL |   | 2021-08-20 |   | DELIVERED | 0 | FULL | REG | 2025-11-05 |
| 583953-0 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022 | 2022-06-21 | 0 | ORIGINAL |   | 2022-06-21 |   | DELIVERED | 0 | FULL | OTR | 2022-06-21 |
| 583953-0 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022 | 2022-06-21 | 0 | ORIGINAL |   | 2022-06-21 |   | DELIVERED | 0 | FULL | LOC | 2024-02-26 |
| 583953-0 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022 | 2022-06-21 | 0 | ORIGINAL |   | 2022-06-21 |   | DELIVERED | 0 | FULL | LOC | 2025-11-05 |
| 583953-1 | 1H9CBEYR8NN583953 | 3129 | E15 | 2022 | 2022-06-21 | 1 | REMAN | RX-42151 | 2025-12-23 | W1311946 | PF | 324011 | FULL | LOC | 2025-12-23 |
| 575924-0 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021 | 2021-08-16 | 0 | ORIGINAL |   | 2021-08-16 |   | DELIVERED | 0 | FULL | OTR | 2021-08-16 |
| 575924-0 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021 | 2021-08-16 | 0 | ORIGINAL |   | 2021-08-16 |   | DELIVERED | 0 | FULL | REG | 2024-01-17 |
| 575924-1 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021 | 2021-08-16 | 1 | NEW | V-WTRPMP15 | 2024-04-22 | R1278382 | BD | 322285 | FULL | REG | 2024-04-22 |
| 575924-1 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021 | 2021-08-16 | 1 | NEW | V-WTRPMP15 | 2024-04-22 | R1278382 | BD | 322285 | FULL | LOC | 2024-12-16 |
| 575924-1 | 1H9CBWCLLMN575924 | 3131 | E15 | 2021 | 2021-08-16 | 1 | NEW | V-WTRPMP15 | 2024-04-22 | R1278382 | BD | 322285 | FULL | LOC | 2025-11-05 |
| 578588-0 | 1H9ABTRAFMN578588 | 3138 | E13 | 2021 | 2021-10-05 | 0 | ORIGINAL |   | 2021-10-05 |   | DELIVERED | 0 | FULL | LOC | 2021-10-05 |
| 578588-0 | 1H9ABTRAFMN578588 | 3138 | E13 | 2021 | 2021-10-05 | 0 | ORIGINAL |   | 2021-10-05 |   | DELIVERED | 0 | FULL | LOC | 2025-11-05 |
| 582991-0 | 1H9ABUDBYNN582991 | 3141 | E13 | 2022 | 2022-05-14 | 0 | ORIGINAL |   | 2022-05-14 |   | DELIVERED | 0 | FULL | OTR | 2022-05-14 |
| 582991-1 | 1H9ABUDBYNN582991 | 3141 | E13 | 2022 | 2022-05-14 | 1 | NEW | 421310-WPA | 2023-10-07 | W1267464 | CM | 151478 | FULL | OTR | 2023-10-07 |
| 582991-1 | 1H9ABUDBYNN582991 | 3141 | E13 | 2022 | 2022-05-14 | 1 | NEW | 421310-WPA | 2023-10-07 | W1267464 | CM | 151478 | FULL | OTR | 2025-11-05 |
| 585359-0 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022 | 2022-06-30 | 0 | ORIGINAL |   | 2022-06-30 |   | DELIVERED | 0 | FULL | OTR | 2022-06-30 |
| 585359-1 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022 | 2022-06-30 | 1 | NEW | 421310-WPA | 2023-12-16 | W1271463 | CM | 155629 | FULL | OTR | 2023-12-16 |
| 585359-1 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022 | 2022-06-30 | 1 | NEW | 421310-WPA | 2023-12-16 | W1271463 | CM | 155629 | FULL | REG | 2024-11-05 |
| 585359-1 | 1H9ABV8H4NN585359 | 3144 | E13 | 2022 | 2022-06-30 | 1 | NEW | 421310-WPA | 2023-12-16 | W1271463 | CM | 155629 | FULL | REG | 2025-11-05 |
| 601158-0 | 1H9AB3W4ZRN601158 | 3155 | E13 | 2024 | 2024-04-27 | 0 | ORIGINAL |   | 2024-04-27 |   | DELIVERED | 0 | FULL | OTR | 2024-04-27 |
| 601158-0 | 1H9AB3W4ZRN601158 | 3155 | E13 | 2024 | 2024-04-27 | 0 | ORIGINAL |   | 2024-04-27 |   | DELIVERED | 0 | FULL | OTR | 2025-11-05 |
| 574481-0 | 1H9CBNN0MMN574481 | 3156 | E15 | 2021 | 2021-07-15 | 0 | ORIGINAL |   | 2021-07-15 |   | DELIVERED | 0 | FULL | OTR | 2021-07-15 |
| 574481-0 | 1H9CBNN0MMN574481 | 3156 | E15 | 2021 | 2021-07-15 | 0 | ORIGINAL |   | 2021-07-15 |   | DELIVERED | 0 | FULL | REG | 2025-06-20 |
| 574481-0 | 1H9CBNN0MMN574481 | 3156 | E15 | 2021 | 2021-07-15 | 0 | ORIGINAL |   | 2021-07-15 |   | DELIVERED | 0 | FULL | REG | 2025-11-05 |
| 587542-0 | 1H9CBUJX5NN587542 | 3158 | E15 | 2022 | 2022-09-06 | 0 | ORIGINAL |   | 2022-09-06 |   | DELIVERED | 0 | FULL | OTR | 2022-09-06 |
| 587542-0 | 1H9CBUJX5NN587542 | 3158 | E15 | 2022 | 2022-09-06 | 0 | ORIGINAL |   | 2022-09-06 |   | DELIVERED | 0 | FULL | REG | 2024-10-03 |
| 587542-0 | 1H9CBUJX5NN587542 | 3158 | E15 | 2022 | 2022-09-06 | 0 | ORIGINAL |   | 2022-09-06 |   | DELIVERED | 0 | FULL | REG | 2025-11-05 |
| 597828-0 | 1H9AB7PAMPN597828 | 3191 | E13 | 2023 | 2023-11-18 | 0 | ORIGINAL |   | 2023-11-18 |   | DELIVERED | 0 | FULL | OTR | 2023-11-18 |
| 597828-0 | 1H9AB7PAMPN597828 | 3191 | E13 | 2023 | 2023-11-18 | 0 | ORIGINAL |   | 2023-11-18 |   | DELIVERED | 0 | FULL | OTR | 2025-11-05 |
| 596718-0 | 1H9CB0TWNPN596718 | 3194 | E15 | 2023 | 2023-10-04 | 0 | ORIGINAL |   | 2023-10-04 |   | DELIVERED | 0 | FULL | OTR | 2023-10-04 |
| 596718-0 | 1H9CB0TWNPN596718 | 3194 | E15 | 2023 | 2023-10-04 | 0 | ORIGINAL |   | 2023-10-04 |   | DELIVERED | 0 | FULL | OTR | 2025-11-05 |
| 584952-0 | 1H9ABRE7RNN584952 | 3200 | E13 | 2022 | 2022-06-28 | 0 | ORIGINAL |   | 2022-06-28 |   | DELIVERED | 0 | FULL | LOC | 2022-06-28 |
| 584952-1 | 1H9ABRE7RNN584952 | 3200 | E13 | 2022 | 2022-06-28 | 1 | NEW | 421310-WPA | 2023-12-16 | W1271461 | CM | 85918 | FULL | LOC | 2023-12-16 |
| 584952-1 | 1H9ABRE7RNN584952 | 3200 | E13 | 2022 | 2022-06-28 | 1 | NEW | 421310-WPA | 2023-12-16 | W1271461 | CM | 85918 | FULL | LOC | 2025-11-05 |
| 617327-0 | 1H9CBJJN9SN617327 | 3204 | E15 | 2025 | 2025-10-29 | 0 | ORIGINAL |   | 2025-10-29 |   | DELIVERED | 0 | FULL | LOC | 2025-10-29 |
| 617327-0 | 1H9CBJJN9SN617327 | 3204 | E15 | 2025 | 2025-10-29 | 0 | ORIGINAL |   | 2025-10-29 |   | DELIVERED | 0 | FULL | LOC | 2025-11-05 |
| 578329-0 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021 | 2021-10-03 | 0 | ORIGINAL |   | 2021-10-03 |   | DELIVERED | 0 | FULL | OTR | 2021-10-03 |
| 578329-1 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021 | 2021-10-03 | 1 | NEW | 421310-WPA | 2025-02-14 | W1294964 | PF | 360755 | FULL | OTR | 2025-02-14 |
| 578329-1 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021 | 2021-10-03 | 1 | NEW | 421310-WPA | 2025-02-14 | W1294964 | PF | 360755 | FULL | REG | 2025-11-02 |
| 578329-1 | 1H9AB6CLKMN578329 | 3211 | E13 | 2021 | 2021-10-03 | 1 | NEW | 421310-WPA | 2025-02-14 | W1294964 | PF | 360755 | FULL | REG | 2025-11-05 |
| 575887-0 | 1H9ABGTKDMN575887 | 3214 | E13 | 2021 | 2021-08-15 | 0 | ORIGINAL |   | 2021-08-15 |   | DELIVERED | 0 | FULL | OTR | 2021-08-15 |

… (the rest is in the original file)

## pump\_study/pump\_modeling\_file\_columns.docx

[Open the file](output/pump_study/pump_modeling_file_columns.docx) · Word document, 37 KB

pump_modeling_file.csv has one row per pump per duty period. A pump that stayed on a tractor through a move from OTR to REG has two rows. A row also ends at November 5, 2025, the cut-off for fitting, because vendor work orders opened after that may not have posted yet.

To repeat the fit, keep rows where use_in_fit = 1. Each row says: this pump ran from pump_mi_start to pump_mi_end in this duty, and at the end it either failed or did not. Miles are life-to-date, with the miles lost in engine control module swaps added back. They will not match keyed work order odometers.

| **Column**                                        | **Meaning**                                                                                                                                                                                                                                                                              |
|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| pump_id                                           | Last six of the VIN plus the pump number on that tractor. 0 is the pump it was delivered with.                                                                                                                                                                                           |
| vin, unit_no, engine, model_year, in_service_date | From the unit master. Use the VIN to identify a tractor; unit numbers get reused.                                                                                                                                                                                                        |
| pump_no                                           | 0 = delivered pump, 1 = first replacement on file, and so on.                                                                                                                                                                                                                            |
| pump_type                                         | ORIGINAL, NEW (new OEM replacement) or REMAN.                                                                                                                                                                                                                                            |
| part_no                                           | Part number of the replacement pump. Blank for the original. V- numbers were supplied by a vendor.                                                                                                                                                                                       |
| install_date, install_wo, install_reason          | When it went in, on which work order, and the reason code of that order. DELIVERED for originals.                                                                                                                                                                                        |
| install_tractor_mi                                | Tractor miles when it went in.                                                                                                                                                                                                                                                           |
| history                                           | FULL: we know when the pump went in. ASSUMED_ORIGINAL: the tractor had 50,000 miles or fewer when records start on 07/01/2020, so its pump is taken as the original. UNKNOWN: more miles than that and no pump change yet on file. Pump miles, install date and install miles are blank. |
| duty                                              | Duty during this row: OTR, REG or LOC.                                                                                                                                                                                                                                                   |
| seg_start_date, seg_end_date                      | Dates the row covers.                                                                                                                                                                                                                                                                    |
| tractor_mi_start, tractor_mi_end                  | Tractor miles on those dates.                                                                                                                                                                                                                                                            |
| pump_mi_start, pump_mi_end                        | Miles on the pump on those dates.                                                                                                                                                                                                                                                        |
| failed                                            | 1 if the pump failed at the end of the row (reason BD, UR or PF). Otherwise 0.                                                                                                                                                                                                           |
| end_reason                                        | Why the row ended. BD, UR, PF, CM or WA: pump changed. TRADE or TOTAL_LOSS: tractor left. IN_SERVICE: still running at the extract. CONTINUES: same pump carries on in the next row.                                                                                                     |
| road_breakdown                                    | 1 if the failure happened on the road, including units towed in and repaired by us.                                                                                                                                                                                                      |
| end_wo                                            | Work order that took the pump out.                                                                                                                                                                                                                                                       |
| odometer_repaired                                 | 1 if the tractor had an engine control module swap that reset its odometer.                                                                                                                                                                                                              |
| use_in_fit                                        | 1 if the row was used to fit pump life.                                                                                                                                                                                                                                                  |
| exclusion                                         | Why not, when it was not: unknown history, original pump in the campaign 23-118 group, or after the cut-off.                                                                                                                                                                             |
