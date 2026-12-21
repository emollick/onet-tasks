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
last["pace"] = [odo.pace(v, 365, since=ds.toordinal()) if (C.EXTRACT - ds).days >= 90 else np.nan for v, ds in zip(last.vin, dstart)]
last["pace"] = last.pace.fillna(last.duty.map(duty_pace))
wo = pd.read_csv(C.WO_FILE, parse_dates=["opened"]).rename(columns={"unit_no": "unit"})
cs = P.attach_vin(wo[wo.part_no == "PMK-C"], u, "opened")
cs["mult"] = [round(odo(v, d) / C.C_INTERVAL) for v, d in zip(cs.vin, cs.opened)]
lastc = cs.groupby("vin").mult.max().reindex(last.vin).fillna(0).values
now = last.truck_mi_end.values.astype(float)
last["next_c"] = np.maximum(lastc + 1, np.floor((now - 5000) / C.C_INTERVAL) + 1) * C.C_INTERVAL
to_start = (C.PROGRAM_START - C.EXTRACT).days
last["odo_start"] = now + last.pace * to_start
late = last.next_c <= last.odo_start                       # C falls in March, before the program opens
last["march_c"] = np.where(late, last.next_c, np.nan)
last.loc[late, "next_c"] += C.C_INTERVAL

Hn, Hr, phi = P.curves(th)
lagd = np.load(C.WORK / "vendor_lag.npy")
vend_share = log["road_coded_BD"] / log["road_total"]
ages = np.arange(0, 125)
unposted = np.array([(lagd > k).mean() for k in ages])      # chance a job opened k days ago is not in the ledger


def wear(j, extra=0.0):
    r = by.iloc[j]
    return sum(r[d] * phi[d] for d in P.DUTIES) / 1e5 + extra


ren = P.renewals(np.exp(th[0]), np.exp(th[1])); lo = np.arange(len(ren)) * P.H_STEP
unknown = {}
for j in np.where(last.install_known == 0)[0]:
    W0 = sum(last.loc[j, f"pre_mi_{d}"] * phi[d] for d in P.DUTIES) / 1e5
    W1 = W0 + wear(j)
    ag = np.r_[W1, np.maximum(W1 - lo - P.H_STEP / 2, 0)]
    p = np.r_[1, np.clip((W0 - lo) / P.H_STEP, 0, 1) * ren] * np.exp(-Hn(ag))
    unknown[j] = (p / p.sum(), ag)
last["unposted_p"] = 0.0
for j, r in last.iterrows():
    H = Hr if r.supply == "REMAN" else Hn
    back = min(124, (C.EXTRACT - r.install_date).days)
    st = unknown[j] if j in unknown else (np.array([1.0]), np.array([wear(j)]))
    step = r.pace * phi[r.duty] / 1e5
    k = np.arange(back)
    h = sum(pp * (H(np.maximum(z - k * step, 0)) - H(np.maximum(z - (k + 1) * step, 0))) for pp, z in zip(*st) if pp > 1e-6)
    last.loc[j, "unposted_p"] = float((h * share[r.duty] * vend_share * unposted[:back]).sum())
print("expected road jobs not yet in ledger", last.unposted_p.sum())

# --- dollar value of a planned change at each C service in the year, against leaving the pump alone this year
cplan = costs["c_service"]["total"]
DXs = P.DX


def schedule(Vopt, slots=C.SLOTS_PER_MONTH):
    """Value of every possible C-service change in the year, and the best use of the monthly slots."""
    vals, when, pmi = np.full((len(last), 4), -1e9), np.full((len(last), 4), -1), np.full((len(last), 4), np.nan)
    pf = np.zeros(len(last))
    for j, r in last.iterrows():
        d = r.duty; V = Vopt[d]; H = Hr if r.supply == "REMAN" else Hn; kind = int(r.supply == "REMAN")
        st = unknown[j] if j in unknown else (np.array([1.0]), np.array([wear(j)]))
        keep = st[0] > 1e-4; pw, w0 = st[0][keep] / st[0][keep].sum(), st[1][keep]
        w0 = w0 + r.pace * to_start * phi[d] / 1e5
        x0 = r.odo_start; xe = min(C.TRADE_MI, x0 + r.pace * 365)
        cf = share[d] * costs["road"]["total"] + (1 - share[d]) * costs["shop"]["total"]
        n = max(1, int(np.ceil((xe - x0) / DXs))); dx = (xe - x0) / n
        ws = w0[:, None] + np.arange(n + 1) * dx * phi[d] / 1e5
        Hs = H(ws); S = np.exp(-(Hs - Hs[:, [0]])); p = 1 - np.exp(-np.diff(Hs, axis=1))
        iv = lambda x: min(int(round(x / DXs)), V.shape[0] - 1)
        U = np.zeros((len(w0), n + 1))
        U[:, n] = [V[iv(xe), kind, min(int(round(z / phi[d] * 1e5 / DXs)), V.shape[2] - 1)] for z in ws[:, n]]
        for i in range(n - 1, -1, -1):
            U[:, i] = p[:, i] * (cf + V[iv(x0 + (i + 1) * dx), 0, 0]) + (1 - p[:, i]) * U[:, i + 1]
        pf[j] = (pw * (1 - S[:, n])).sum()
        for m in range(4):
            xc = r.next_c + m * C.C_INTERVAL
            if xc > xe or xc >= C.TRADE_MI: break
            i = max(0, int(round((xc - x0) / dx)))
            mo = C.PROGRAM_START + pd.Timedelta(days=max(0, (xc - x0) / r.pace))
            mi_ = (mo.year - C.PROGRAM_START.year) * 12 + mo.month - C.PROGRAM_START.month
            if mi_ > 11: break
            pmi[j, m] = r.pump_miles + max(xc, x0) - r.truck_mi_end
            when[j, m] = mi_
            # the rule: 200,000 miles on the pump; at the last C service before trade, 300,000
            need = C.RULE_MI if xc <= C.LAST_SWAP_ODO else C.LATE_RULE_MI
            if round(pmi[j, m] / 5000) * 5000 < need and j not in unknown: continue
            vals[j, m] = (1 - r.unposted_p) * (pw * S[:, i] * (U[:, i] - cplan - V[iv(xc), 0, 0])).sum()
    jj, mm = np.where((vals > 0) & (when >= 0))
    k = len(jj)
    A1 = coo_matrix((np.ones(k), (jj, np.arange(k))), shape=(len(last), k))
    A2 = coo_matrix((np.ones(k), (when[jj, mm], np.arange(k))), shape=(12, k))
    sol = milp(-vals[jj, mm], constraints=[LinearConstraint(A1.tocsr(), -np.inf, 1), LinearConstraint(A2.tocsr(), -np.inf, slots)],
               integrality=np.ones(k), bounds=Bounds(0, 1))
    return vals, when, pmi, pf, jj, mm, sol.x > .5


# does the list change if slots stay scarce after the first year? (shadow price of $300 a slot)
Vs = {d: P.optimal_values(th, d, share[d], costs, extra=300)[0] for d in P.DUTIES}
r2 = schedule(Vs); alt = set(r2[4][r2[6]])
vals, when, pmi, pf_year, jj, mm, x = schedule(Vopt)
k = len(jj)
overlap = len(alt & set(jj[x])) / x.sum()
print("list overlap with scarce slots later", overlap, "rule met", int(((vals > -1e8) & (when >= 0)).any(axis=1).sum()))
rule_met = int(((vals > -1e8) & (when >= 0)).any(axis=1).sum())
last["plan_month"], last["plan_c"], last["value"] = -1, np.nan, np.nan
for j, m in zip(jj[x], mm[x]):
    last.loc[j, ["plan_month", "plan_c", "value", "plan_pump_mi"]] = when[j, m], last.next_c[j] + m * C.C_INTERVAL, vals[j, m], pmi[j, m]
best = np.where(vals > -1e8, vals, np.nan)
last["best_value"] = np.nanmax(np.where(np.isnan(best), -1e9, best), axis=1)
last["first_c_month"] = when[:, 0]
last["pf_year"] = pf_year
print("eligible C visits", k, "trucks", len(set(jj)), "scheduled", x.sum(), np.bincount(when[jj[x], mm[x]]), "value", vals[jj[x], mm[x]].sum())
print(last[last.plan_month >= 0].groupby(["duty", "supply"]).agg(n=("vin", "size"), v=("value", "mean"), pm=("pump_miles", "mean"), mn=("pump_miles", "min")))

# ---------------------------------------------------------------- D. FY27 forecast
last["code"] = last.duty.map(code)
fleet = dict(odo=now, duty=last.code.values, days_in_duty=last.days_in_duty.values.astype(float), pace=last.pace.values,
             wear_OTR=by.OTR.values / 1e5, wear_REG=by.REG.values / 1e5, wear_LOC=by.LOC.values / 1e5,
             reman=(last.supply == "REMAN").values, unknown=unknown, next_c=last.next_c.values)
recent = g[(g.shop != "VEND") & (g.reason.isin(["UR", "PF"])) & (g.opened > C.EXTRACT - pd.DateOffset(years=2))]
reman_share = float(recent.supply.eq("REMAN").mean())
own = log["road_finished_in_our_shop"] / log["road_total"]
reserve = np.where((vals > 0) & (last.plan_month.values[:, None] < 0), vals, 0)
plan = dict(month=last.plan_month.values, at_odo=last.plan_c.fillna(-1).values, reserve_value=reserve, slots=C.SLOTS_PER_MONTH)
r50 = schedule(Vopt, 50)
m50, c50 = np.full(len(last), -1), np.full(len(last), -1.0)
for j, m in zip(r50[4][r50[6]], r50[5][r50[6]]):
    m50[j], c50[j] = r50[1][j, m], last.next_c[j] + m * C.C_INTERVAL
plan50 = dict(month=m50, at_odo=c50, reserve_value=np.where((r50[0] > 0) & (m50[:, None] < 0), r50[0], 0), slots=50)
print("50 slots: scheduled", int(r50[6].sum()), "value", r50[0][r50[4][r50[6]], r50[5][r50[6]]].sum())
dp = np.array([duty_pace[d] for d in P.DUTIES])
STEP = 5                                                # days; 73 steps make the 365-day year
start = C.EXTRACT + pd.Timedelta(days=(C.PROGRAM_START - C.EXTRACT).days % STEP)
steps = ((C.PROGRAM_END - start).days + 1) // STEP
assert (start + pd.Timedelta(days=STEP * steps)) == C.PROGRAM_END + pd.Timedelta(days=1)
scen = {"carry_on": (None, reman_share), "new_only": (None, 0.0), "recommended": (plan, 0.0), "slots_50": (plan50, 0.0)}
sims = {n: [] for n in scen}
B = 250
for i in range(C.N_SIM // B):
    t, s = draw(B)
    for nm, (pl, rs_) in scen.items():
        sims[nm].append(P.simulate(fleet, t, s, np.random.default_rng([C.SEED, i]), start, steps, C.PROGRAM_START, step=STEP,
                                   trans=trans, duty_pace=dp, reman_share=rs_, own_shop_road=own, plan=pl, lag=last.unposted_p.values))
fc, raw = {}, {}
for nm, L in sims.items():
    z = {q: np.concatenate([o[q] for o in L]) for q in ("road", "shop", "reman_shop", "planned", "traded", "miles", "road_over_500k")}
    rm = np.concatenate([o["road_m"] for o in L])
    z["cost_road"] = z["road"] * costs["road"]["total"]
    z["cost_shop"] = z["shop"] * costs["shop"]["total"] - z["reman_shop"] * costs["reman_saving"]
    z["cost_planned"] = z["planned"] * costs["c_service"]["total"]
    z["cost_total"] = z["cost_road"] + z["cost_shop"] + z["cost_planned"]
    z["lost_margin"] = z["road"] * costs["road"]["lost"] + z["shop"] * costs["shop"]["lost"]
    z["cash"] = z["cost_total"] - z["lost_margin"]
    raw[nm] = z
    fc[nm] = {q: [float(v.mean()), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for q, v in z.items()}
    fc[nm]["road_month"] = rm.mean(0).tolist()
    last[f"road_{nm}"] = np.sum([o["unit_road"] for o in L], axis=0) / C.N_SIM
    last[f"shop_{nm}"] = np.sum([o["unit_shop"] for o in L], axis=0) / C.N_SIM
diff = {nm: {q: [float((raw[nm][q] - raw["carry_on"][q]).mean())] + [float(v) for v in np.percentile(raw[nm][q] - raw["carry_on"][q], [2.5, 97.5])]
             for q in ("road", "shop", "cost_total", "cash")} for nm in ("new_only", "recommended", "slots_50")}
print(json.dumps(dict(fc=fc, diff=diff), indent=0))
q = {h: int((recent.supply == h).sum()) for h in ("NEW", "REMAN")}
json.dump(dict(costs=costs, weights=wt, duty_pace=duty_pace, share=share, reman_share=reman_share, own_shop_road=own, vend_share=vend_share,
               unposted=float(last.unposted_p.sum()), fc=fc, diff=diff, rtf_reman=rtf_reman, recent=q, eligible_trucks=len(set(jj)), eligible_visits=int(k),
               scheduled=int(x.sum()), overlap=overlap, rule_met=rule_met, gain_rep=gain_rep, n_rep=len(rep), list_unposted=float(last.unposted_p[last.plan_month >= 0].sum()), n50=int(r50[6].sum()), sens=sens, plan_value=float(vals[jj[x], mm[x]].sum()), n_unknown=len(unknown), trans={a: (b.tolist() if hasattr(b, "tolist") else b) for a, b in trans.items()}),
          open(C.WORK / "policy.json", "w"), indent=1)
for nm, o in (("policy", pol), ("decision", dec), ("reman", rem), ("surv", surv), ("fleet", last), ("vals", pd.DataFrame(vals)), ("when", pd.DataFrame(when)), ("pmi", pd.DataFrame(pmi))):
    o.to_pickle(C.WORK / f"{nm}.pkl")
