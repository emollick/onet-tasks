# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## rotable\_pool\_levels.py

[Open the file](output/rotable_pool_levels.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""
Rotable pool levels: least priority-weighted expected shortage within a budget.

Follows MPS-07 Rev C for demand, turn time, fill rate, shortage and weights, then
sets all levels together instead of part by part.

    minimise    sum_i  w_i * E[(X_i - S_i)+]          X_i ~ Poisson(daily demand_i * turn time_i)
    subject to  sum_i  price_i * (S_i - owned_i) <= budget
                P(X_i <= S_i - 1) >= 90%              every NO-GO part
                owned_i <= S_i <= owned_i + quoted quantity   (owned_i if the part would arrive late)
                S_i whole numbers

SOLUTION. Dynamic programme over every dollar of budget (in steps of the greatest common
divisor of the prices). It examines every feasible plan implicitly, so the answer is the
exact optimum, not a ranked list. Each result is then re-solved as an integer programme
(HiGHS, zero gap); the run stops if the two disagree.

RUN
    python rotable_pool_levels.py --inputs inputs --out results
Writes results/rotable_pool_results.xlsx (levels, buy list, scenarios, turn time stress, budget
steps, levels by budget, Poisson check, demand replay) and prints a summary.

RERUN IN THE FALL. Replace the extracts in the input folder and change SETTINGS below
(file names, window, season dates, PO date, budget, plan sheet). Set HOT_REVIEW = False for a
season that is not summer: MPS-07 4.3 applies to summer reviews only.

Needs Python 3.9+, numpy, pandas, scipy 1.9+, openpyxl.
"""
import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse, stats
from scipy.optimize import Bounds, LinearConstraint, brentq, milp

# ------------------------------------------------------------------ SETTINGS
BUDGET = 2_400_000
BUDGET_STEPS = range(1_500_000, 4_000_001, 250_000)
NOGO_FLOOR = 0.90                     # minimum fill rate, NO-GO parts
RULE_FILL = 0.95                      # MPS-07 6.2
PO_RELEASE = "2026-04-01"
SEASON_START = "2026-06-01"           # last day a purchase can arrive and still count
SEASON_DAYS = 92
WINDOW = ("2024-03", "2026-02")       # latest 24 full months
HOT_REVIEW = True                     # True for a summer level review (MPS-07 4.3)
HOT_MONTHS = (6, 7, 8)
COUNTED = ("UNS", "SCH", "CON")       # MPS-07 4.1
WEIGHT = {"NO-GO": 1.00, "GO-IF": 0.30, "GO": 0.05}   # MPS-07 3
TURN_STRESS = 1.20

F_HOURS, S_ACTUAL, S_PLAN = "fleet_flight_hours.xlsx", "Actual FH by tail", "Summer 2026 plan"
F_PARTS, S_PARTS, S_INTER = "rotable_parts_master.xlsx", "Parts", "Interchange"
F_QUOTES, S_QUOTES = "summer_2026_quotes.xlsx", "Quotes"
F_REMOVALS = "removals_2024-03_to_2026-02.csv"
F_REPAIRS = "repair_orders_2024-03_to_2026-02.csv"
F_SPARES = "spares_status_2026-02-28.csv"
HEADER = 2                            # title, blank, header row in every workbook sheet


# ------------------------------------------------------------------ MPS-07 MEASURES
def fill_rate(level, mean):
    """Probability that units in repair are at or below level minus 1."""
    return float(stats.poisson.cdf(level - 1, mean))


def shortage(level, mean):
    """Mean number of demands waiting, E[(X - level)+]."""
    return float(mean * stats.poisson.sf(level - 1, mean) - level * stats.poisson.sf(level, mean))


def least_level(target, mean):
    s = 0
    while fill_rate(s, mean) < target:
        s += 1
    return s


# ------------------------------------------------------------------ INPUTS
def load(folder):
    d = Path(folder)
    months = pd.period_range(*WINDOW, freq="M")
    parts = pd.read_excel(d / F_PARTS, sheet_name=S_PARTS, header=HEADER).dropna(subset=["ESSENTIALITY"])
    inter = pd.read_excel(d / F_PARTS, sheet_name=S_INTER, header=HEADER)
    current = dict(zip(inter["OLD PART NO"], inter["CURRENT PART NO"]))
    quotes = pd.read_excel(d / F_QUOTES, sheet_name=S_QUOTES, header=HEADER).dropna(subset=["SUPPLIER"])

    act = pd.read_excel(d / F_HOURS, sheet_name=S_ACTUAL, header=HEADER).dropna(subset=["TYPE"])
    hours = act.groupby("TYPE")[list(act.columns[2:])].sum().T
    hours.index = pd.PeriodIndex(pd.to_datetime(hours.index, format="%b-%y"), freq="M")
    hours = hours.reindex(months)
    plan = pd.read_excel(d / F_HOURS, sheet_name=S_PLAN, header=HEADER).dropna(subset=["E175 TAILS"])
    planned = {t: float(plan[f"{t} FH"].sum()) for t in hours.columns}
    if plan["DAYS"].sum() != SEASON_DAYS:
        raise SystemExit("Days in the flying plan do not add up to SEASON_DAYS.")
    hours["ALL"], planned["ALL"] = hours.sum(axis=1), sum(planned.values())

    rem = pd.read_csv(d / F_REMOVALS, parse_dates=["date_removed"])
    ro = pd.read_csv(d / F_REPAIRS, parse_dates=["date_shipped", "date_received"])
    spares = pd.read_csv(d / F_SPARES)
    for t in (rem, ro, spares):
        t["part"] = t["part_no"].replace(current)
    rem["month"] = rem["date_removed"].dt.to_period("M")

    # Checks that would otherwise pass silently into the levels
    if rem["removal_id"].duplicated().any() or ro["ro_no"].duplicated().any():
        raise SystemExit("Duplicate removal or repair order numbers.")
    if not (spares.on_shelf + spares.in_repair - spares.open_shortage == spares.spares_owned).all():
        raise SystemExit("Spares status does not add up.")
    known = set(parts["PART NO"])
    for name, t in (("removals", rem), ("repair orders", ro), ("spares", spares)):
        if set(t["part"]) - known:
            raise SystemExit(f"Parts in {name} missing from the master: {set(t['part']) - known}")
    if known - set(quotes["PART NO"]):
        raise SystemExit("Parts without a quote.")
    if pd.to_datetime(quotes["VALID TO"]).min() < pd.Timestamp(PO_RELEASE):
        raise SystemExit("A quote expires before PO release.")

    counted = rem[rem.reason.isin(COUNTED) & rem.month.isin(months)]
    closed = ro[ro.status == "CLOSED"].merge(rem[["ro_no", "date_removed"]].dropna(subset=["ro_no"]),
                                             on="ro_no", how="left", validate="1:1")
    if closed.date_removed.isna().any():
        raise SystemExit("Closed repair orders without a removal line: turn time cannot be measured.")
    closed["days"] = (closed.date_received - closed.date_removed).dt.days
    return months, parts, quotes.set_index("PART NO"), hours, planned, counted, closed, spares


def build(folder):
    """One row per part with everything MPS-07 needs; also monthly counts and unit hours."""
    months, parts, quotes, hours, planned, counted, closed, spares = load(folder)
    hot_mask = np.isin(months.month, HOT_MONTHS)
    by_part = counted.groupby(["part", "month"]).size().unstack(fill_value=0).reindex(columns=months, fill_value=0)
    days_open = (pd.Timestamp(SEASON_START) - pd.Timestamp(PO_RELEASE)).days
    rows, counts, unit_hours = [], {}, {}
    for _, p in parts.iterrows():
        k, q = p["PART NO"], quotes.loc[p["PART NO"]]
        n = by_part.loc[k].to_numpy()
        h = hours[p["EFFECTIVITY"]].to_numpy() * p["QPA"]
        counts[k], unit_hours[k] = n, h
        hot = p["HOT SEASON"] == "Y"
        use = hot_mask if (hot and HOT_REVIEW) else np.ones(len(months), bool)
        planned_uh = planned[p["EFFECTIVITY"]] * p["QPA"]
        demand = n[use].sum() / h[use].sum() * planned_uh
        turn = closed.loc[closed.part == k, "days"]
        mean = demand / SEASON_DAYS * turn.mean()
        sp = spares[spares.part == k]
        owned, lead = int(sp.spares_owned.sum()), int(q["LEAD TIME (CAL DAYS ARO)"])
        in_time, avail = lead <= days_open, int(q["QTY AVAILABLE"])
        rows.append(dict(
            part=k, description=p["DESCRIPTION"], ata=p["ATA"], essentiality=p["ESSENTIALITY"],
            weight=WEIGHT[p["ESSENTIALITY"]], hot=p["HOT SEASON"], qpa=int(p["QPA"]), effectivity=p["EFFECTIVITY"],
            removals_used=int(n[use].sum()), unit_hours_used=h[use].sum(), planned_unit_hours=planned_uh,
            demand=demand, ro_closed=len(turn), turn_days=turn.mean(), mean_in_repair=mean,
            on_shelf=int(sp.on_shelf.sum()), in_repair=int(sp.in_repair.sum()),
            open_shortage=int(sp.open_shortage.sum()), owned=owned,
            supplier=q["SUPPLIER"], quote=q["QUOTE REF"], condition=q["COND"], price=int(q["UNIT PRICE USD"]),
            lead_days=lead, available=avail, in_time=in_time,
            arrives=pd.Timestamp(PO_RELEASE) + pd.Timedelta(days=lead), valid_to=q["VALID TO"],
            max_level=owned + (avail if in_time else 0)))
    return pd.DataFrame(rows), counts, unit_hours, months


# ------------------------------------------------------------------ OPTIMISER
def options(df, floor=NOGO_FLOOR, floor_means=None, best_effort=False):
    """Feasible purchase quantities for each part as (quantities, costs, weighted shortages).
    floor_means applies the NO-GO floor at other means in repair (the hedged plan). With best_effort, a
    NO-GO part that cannot reach the floor takes everything quoted; otherwise the run stops."""
    out = []
    for i, r in enumerate(df.itertuples()):
        m = r.mean_in_repair
        qty = np.arange(r.max_level - r.owned + 1)
        if r.essentiality == "NO-GO" and floor:
            fm = m if floor_means is None else floor_means[i]
            ok = qty[[fill_rate(r.owned + k, fm) >= floor for k in qty]]
            if len(ok) == 0 and not best_effort:
                raise SystemExit(f"{r.part}: the {floor:.0%} floor cannot be met with what is quoted in time")
            qty = ok if len(ok) else qty[-1:]
        out.append((qty, qty * r.price, np.array([r.weight * shortage(r.owned + k, m) for k in qty])))
    return out


def solve_dp(opts, budgets):
    """Exact optimum for every budget in one pass. Ties go to the cheaper plan."""
    unit = math.gcd(*[int(c) for _, cost, _ in opts for c in cost if c] or [1])
    size = int(max(budgets)) // unit + 1
    best, picks = np.zeros(size), []
    for qty, cost, val in opts:
        new, pick = np.full(size, np.inf), np.zeros(size, np.int16)
        for j, (c, v) in enumerate(zip(cost // unit, val)):
            if c >= size:
                continue
            cand = best[:size - c] + v
            better = cand < new[c:] - 1e-13
            new[c:][better] = cand[better]
            pick[c:][better] = j
        best = new
        picks.append(pick)
    result = {}
    for b in budgets:
        at = int(b) // unit
        if not np.isfinite(best[at]):
            result[b] = None
            continue
        plan = []
        for (qty, cost, _), pick in zip(reversed(opts), reversed(picks)):
            j = pick[at]
            plan.append(int(qty[j]))
            at -= int(cost[j]) // unit
        result[b] = np.array(plan[::-1])
    return result


def solve_milp(opts, budget):
    """Independent check: one binary per part and quantity."""
    n = [len(o[0]) for o in opts]
    cost, val = np.concatenate([o[1] for o in opts]), np.concatenate([o[2] for o in opts])
    pick_one = sparse.csr_matrix((np.ones(sum(n)), (np.repeat(np.arange(len(n)), n), np.arange(sum(n)))))
    res = milp(val, integrality=np.ones(sum(n)), bounds=Bounds(0, 1),
               constraints=[LinearConstraint(pick_one, 1, 1), LinearConstraint(cost[None, :] / 1e3, -np.inf, budget / 1e3)],
               options=dict(mip_rel_gap=0))
    if res.status != 0:
        raise RuntimeError(res.message)
    return float(res.fun)


def ranked_list(df, opts, budget):
    """For comparison only: from the NO-GO floor, buy the next best unit per dollar; stop at the first that does not fit."""
    qty = np.array([o[0][0] for o in opts])
    price = df.price.to_numpy()
    while True:
        gain = []
        for i, (q, _, val) in enumerate(opts):
            j = int(qty[i] - q[0])
            gain.append((val[j] - val[j + 1]) / price[i] if j + 1 < len(q) else 0.0)
        i = int(np.argmax(gain))
        if gain[i] <= 0 or (qty * price).sum() + price[i] > budget:
            return qty
        qty[i] += 1


# ------------------------------------------------------------------ MEASURING A PLAN
def measure(df, levels, means=None, bought=None):
    m = df.mean_in_repair.to_numpy() if means is None else np.asarray(means)
    levels = np.asarray(levels)
    fill = np.array([fill_rate(s, x) for s, x in zip(levels, m)])
    ebo = np.array([shortage(s, x) for s, x in zip(levels, m)])
    w, ess, d = df.weight.to_numpy(), df.essentiality.to_numpy(), df.demand.to_numpy()
    qty = levels - df.owned.to_numpy() if bought is None else bought
    return dict(units=int(qty.sum()), cost=int((qty * df.price).sum()),
                weighted_shortage=float((w * ebo).sum()), shortage=float(ebo.sum()),
                shortage_nogo=float(ebo[ess == "NO-GO"].sum()), shortage_goif=float(ebo[ess == "GO-IF"].sum()),
                shortage_go=float(ebo[ess == "GO"].sum()),
                nogo_below_floor=int((fill[ess == "NO-GO"] < NOGO_FLOOR).sum()),
                lowest_nogo_fill=float(fill[ess == "NO-GO"].min()),
                pool_fill=float((d * fill).sum() / d.sum())), fill, ebo


def poisson_check(df, counts, unit_hours, months, draws=100_000, seed=2026):
    """Monthly removals against a constant rate per unit hour. Variance-to-mean ratio = chi-square / df.
    HOT SEASON parts get separate rates for June to August and the rest of the year.
    P-values: exact-conditional Monte Carlo, because monthly counts are small."""
    rng, hot = np.random.default_rng(seed), np.isin(months.month, HOT_MONTHS)
    rows = []
    for r in df.itertuples():
        n, h = counts[r.part], unit_hours[r.part]
        strata = [hot, ~hot] if r.hot == "Y" else [np.ones(len(n), bool)]
        x2, dof, sim = 0.0, 0, np.zeros(draws)
        for k in strata:
            share = h[k] / h[k].sum()
            e = n[k].sum() * share
            x2 += ((n[k] - e) ** 2 / e).sum()
            dof += k.sum() - 1
            sim += ((rng.multinomial(n[k].sum(), share, draws) - e) ** 2 / e).sum(axis=1)
        rows.append(dict(part=r.part, removals=int(n.sum()), chi2=x2, dof=int(dof), var_to_mean=x2 / dof,
                         p_value=float((1 + (sim >= x2 - 1e-9).sum()) / (draws + 1))))
    return pd.DataFrame(rows)


def clustered(level, mean, vmr):
    """Fill rate and shortage when units in repair are negative binomial with this variance-to-mean ratio."""
    nb = stats.nbinom(mean / (vmr - 1), 1 / vmr)
    k = np.arange(level + 1, 400)
    return float(nb.cdf(level - 1)), float(((k - level) * nb.pmf(k)).sum())


def replay(inputs, part):
    """Units already in repair at each counted removal, from the actual removal and receipt dates.
    A level of S would have covered the removal if this number is S - 1 or less."""
    _, _, _, _, _, counted, _, _ = load(inputs)
    ro = pd.read_csv(Path(inputs) / F_REPAIRS, parse_dates=["date_received"])[["ro_no", "date_received"]]
    t = counted[counted.part == part].merge(ro, on="ro_no", how="left").sort_values(["date_removed", "removal_id"])
    back = t.date_received.fillna(pd.Timestamp.max)
    seen = [int((back.iloc[:i] > d).sum()) for i, d in enumerate(t.date_removed)]
    return pd.DataFrame(dict(part=part, date_removed=t.date_removed, already_in_repair=seen))


def turn_limit(level, demand, floor=NOGO_FLOOR):
    """Longest mean turn time, in days, at which this level still gives the floor fill rate."""
    return brentq(lambda m: fill_rate(level, m) - floor, 1e-6, 200) * SEASON_DAYS / demand


# ------------------------------------------------------------------ RUN
def run(inputs):
    df, counts, uh, months = build(inputs)
    opts, budgets = options(df), sorted(set(BUDGET_STEPS) | {BUDGET})
    plans = solve_dp(opts, budgets)
    for b, p in plans.items():
        if p is None:
            raise SystemExit(f"No plan meets the NO-GO floor for ${b:,}")
        dp = sum(o[2][list(o[0]).index(k)] for o, k in zip(opts, p))
        if abs(dp - solve_milp(opts, b)) > 1e-7:
            raise SystemExit(f"DP and integer programme disagree at ${b:,}")
    df["buy"] = plans[BUDGET]
    df["proposed"] = df.owned + df.buy
    df["rule_level"] = [least_level(RULE_FILL, m) for m in df.mean_in_repair]     # MPS-07 6.2
    df["rule_held"] = np.maximum(df.owned, df.rule_level)                         # MPS-07 6.3
    df["line_cost"] = df.buy * df.price

    scen = {"Today": df.owned, "95% rule": df.rule_held, "Plan": df.proposed}
    stress = df.mean_in_repair.to_numpy() * TURN_STRESS
    table, stressed = {}, {}
    for name, lv in scen.items():
        table[name], f, e = measure(df, lv)
        stressed[name], f2, e2 = measure(df, lv, stress)
        tag = {"Today": "today", "95% rule": "rule", "Plan": "plan"}[name]
        df[f"fill_{tag}"], df[f"short_{tag}"], df[f"fill_{tag}_long"], df[f"short_{tag}_long"] = f, e, f2, e2
    df["turn_limit"] = [turn_limit(s, d) if e == "NO-GO" else np.nan
                        for s, d, e in zip(df.proposed, df.demand, df.essentiality)]

    # Alternative: hold the NO-GO floor even if turn times run long, within the same budget
    df["hedged"] = df.owned + solve_dp(options(df, floor_means=stress, best_effort=True), [BUDGET])[BUDGET]
    table["Hedged plan"], _, _ = measure(df, df.hedged)
    stressed["Hedged plan"], _, _ = measure(df, df.hedged, stress)

    table["Ranked list (check)"], _, _ = measure(df, df.owned + ranked_list(df, opts, BUDGET))

    check = poisson_check(df, counts, uh, months)
    worst = check.loc[check.p_value.idxmin(), "part"]
    steps = pd.DataFrame([{"budget": b, **measure(df, df.owned + plans[b])[0]} for b in budgets])
    return dict(df=df, plans=plans, scenarios=pd.DataFrame(table).T, stressed=pd.DataFrame(stressed).T,
                steps=steps, poisson=check, replay=replay(inputs, worst), counts=counts, unit_hours=uh,
                months=months, options=opts)


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("--inputs", default="inputs")
    a.add_argument("--out", default="results")
    a = a.parse_args()
    r, out = run(a.inputs), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    df = r["df"]
    buys = df[df.buy > 0].sort_values(["supplier", "part"])[
        ["supplier", "quote", "part", "description", "condition", "buy", "price", "line_cost", "lead_days", "arrives"]]
    by_budget = pd.DataFrame({b: df.owned + p for b, p in r["plans"].items()}).set_index(df.part)
    sheets = {"levels": df.set_index("part"), "buy_list": buys.set_index("supplier"), "scenarios": r["scenarios"],
              "turn_time_stress": r["stressed"], "budget_steps": r["steps"].set_index("budget"),
              "budget_levels": by_budget, "poisson_check": r["poisson"].set_index("part"),
              "replay": r["replay"].set_index("part")}
    with pd.ExcelWriter(out / "rotable_pool_results.xlsx", engine="openpyxl") as x:
        for name, t in sheets.items():
            t.to_excel(x, sheet_name=name, merge_cells=False)
            for col in x.sheets[name].columns:
                x.sheets[name].column_dimensions[col[0].column_letter].width = 16
            x.sheets[name].freeze_panes = "B2"
    print(f"Plan at ${BUDGET:,}: {df.buy.sum()} units on {(df.buy > 0).sum()} parts, ${df.line_cost.sum():,}")
    print(r["scenarios"].round(4).to_string(), "\n\nTurn times x", TURN_STRESS)
    print(r["stressed"].round(4).to_string(), "\n")
    print(r["steps"].round(4).to_string(index=False), f"\n\nWritten to {out / 'rotable_pool_results.xlsx'}")


if __name__ == "__main__":
    main()
```

## Summer\_2026\_rotables\_plan.xlsx

[Open the file](output/Summer_2026_rotables_plan.xlsx) · Excel workbook, 75 KB

**Sheet: Summary**

| Summer 2026 rotables: proposed pool levels |   |   |   |
|---|---|---|---|
| Buy 79 units across 39 parts for \$2,399,500. Priority-weighted expected shortage falls from 8.79 to 1.36, down 85%, and every NO-GO part reaches at least 91% under the MPS-07 Poisson measure. This is the lowest shortage any permitted combination can give within \$2,400,000. |   |   |   |
|   | Today | 95% rule | Plan |
| Units bought | 0 | 132 | 79 |
| Cost at quoted prices | 0 | 4678150 | 2399500 |
| Priority-weighted expected shortage | 8.7937 | 0.2641 | 1.3571 |
| Expected shortage, all parts | 18.4099 | 0.5044 | 3.73 |
| NO-GO parts below 90% fill rate (of 20) | 18 | 0 | 0 |
| Pool fill rate, weighted by demand | 0.5345 | 0.969 | 0.8755 |
| Units that cannot be in stores by June 1 | 0 | 10 | 0 |
| Conditions |   |   |   |
| Condition | Limit | Plan | Met |
| Cost within budget | 2400000 | 2399500 | Yes |
| Lowest NO-GO fill rate (Poisson) | 0.9 | 0.9123 | Yes |
| Parts with a level below today | 0 | 0 | Yes |
| Parts above the obtainable level (quantity and June 1) | 0 | 0 | Yes |
| Buy list total equals parts plan total | 2399500 | 2399500 | Yes |
| Read before approving |   |   |   |
| FADEC (FDC-7300-22). Removals come in clusters, so its estimated fill rate at the proposed level of 5 is 87%, not the 93% Poisson gives. Holding 90% takes a sixth unit. Only two are quoted, and the plan buys both. |   |   |   |
| Two parts cannot be helped by June 1: rudder PCU (RPC6410-2, 84 days) and APU FADEC (AFC-4960-5, 75 days). The rudder PCU is already at 94%. The APU FADEC stays at 49%. |   |   |   |
| Thin by design: three expensive GO-IF parts end near 50% fill: IDG 49.7%, air cycle machine 52.4%, weather radar 53.6%. Money does more elsewhere until the budget rises. |   |   |   |
| If turn times run 20% long, weighted shortage under the plan is 2.62, and eight NO-GO parts slip below 90%, the lowest to 84.8%. |   |   |   |
| Assumptions |   |   |   |
| Levels owned are those of February 28, 2026. Orders already placed but not received are not in the extracts and are not counted. |   |   |   |
| Lead time of exactly 61 days from April 1 would arrive June 1 and would count. No quoted part is at that limit. |   |   |   |
| All units arrive on the quoted date and in issue condition. Fill rate and shortage are steady-state averages over the summer. |   |   |   |
| Sheets |   |   |   |
| Parts plan | All 44 parts before and after |   |   |
| Buy list | Purchase order lines by supplier |   |   |
| Comparison | Today, the 95% rule and the plan, pool and part |   |   |
| Budgets | Best plan at each budget, with chart and levels |   |   |
| Turn time +20% | Stress test; the multiplier can be changed |   |   |
| Poisson check | Removal pattern of each part, with monthly counts |   |   |
| FADEC | Level needed with clustered removals |   |   |
| Inputs | Demand, turn time, owned spares and quotes |   |   |

**Sheet: Parts plan**

| All 44 parts: demand, turn time, levels, fill rate and shortage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Summer = June 1 to August 31, 2026 (92 days). Fill rate and expected shortage follow MPS-07 section 2, Poisson. Expected shortage is the mean number of demands waiting at any one time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue quantities are the solver's answer. Everything to the right of them recalculates if you change one, but a changed plan is no longer the proven optimum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Essentiality | Weight | Summer demand (units) | Turn time (days) | Mean units in repair | Level today | Buy (units) | Level proposed | Unit price | Cost | Fill rate today | Fill rate proposed | Expected shortage today | Expected shortage proposed |
| 782140-5 | AIR CYCLE MACHINE | GO-IF | 0.3 | 5.3886 | 44 | 2.5772 | 2 | 1 | 3 | 78400 | 78400 | 0.2718 | 0.5242 | 0.925 | 0.4492 |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | GO-IF | 0.3 | 6.4663 | 32.3333 | 2.2726 | 1 | 3 | 4 | 21350 | 64050 | 0.103 | 0.8049 | 1.3756 | 0.1211 |
| RF2208-1 | FAN, CABIN RECIRCULATION | GO-IF | 0.3 | 8.0829 | 28.3889 | 2.4942 | 2 | 3 | 5 | 9480 | 28440 | 0.2885 | 0.892 | 0.8652 | 0.0613 |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | GO-IF | 0.3 | 4.1512 | 36.8462 | 1.6626 | 2 | 1 | 3 | 34200 | 34200 | 0.505 | 0.7671 | 0.3572 | 0.1242 |
| OFV6021-4 | VALVE, CABIN OUTFLOW | NO-GO | 1 | 2.2903 | 36.0714 | 0.898 | 1 | 2 | 3 | 27600 | 55200 | 0.4074 | 0.9375 | 0.3054 | 0.0161 |
| SVO-3345-2 | SERVO, AUTOPILOT | GO-IF | 0.3 | 4.5806 | 35.2333 | 1.7543 | 2 | 2 | 4 | 18250 | 36500 | 0.4766 | 0.8985 | 0.4039 | 0.0452 |
| VHF-900-017 | TRANSCEIVER, VHF COMM | GO-IF | 0.3 | 8.5887 | 23.1695 | 2.163 | 2 | 2 | 4 | 19100 | 38200 | 0.3637 | 0.8266 | 0.6417 | 0.1009 |
| ACP2650-3 | PANEL, AUDIO CONTROL | NO-GO | 1 | 6.5847 | 26.7727 | 1.9162 | 3 | 3 | 6 | 8150 | 24450 | 0.6993 | 0.9863 | 0.1919 | 0.0047 |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | GO-IF | 0.3 | 7.0052 | 48.4074 | 3.6859 | 2 | 2 | 4 | 92500 | 185000 | 0.1175 | 0.4971 | 1.8285 | 0.6134 |
| GCU1172-6 | UNIT, GENERATOR CONTROL | GO-IF | 0.3 | 5.4395 | 33.2 | 1.963 | 2 | 2 | 4 | 26300 | 52600 | 0.4161 | 0.8637 | 0.5195 | 0.07 |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | NO-GO | 1 | 23.7098 | 18.6981 | 4.8188 | 5 | 6 | 11 | 6240 | 37440 | 0.4728 | 0.9893 | 0.7789 | 0.0063 |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | GO-IF | 0.3 | 2.7198 | 35.8333 | 1.0593 | 2 | 1 | 3 | 17400 | 17400 | 0.7139 | 0.9085 | 0.12 | 0.0284 |
| FDC-5518-2 | CONTROL UNIT, FIRE DETECTION | NO-GO | 1 | 1.2883 | 32 | 0.4481 | 2 | 0 | 2 | 16200 | 0 | 0.9251 | 0.9251 | 0.012 | 0.012 |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | NO-GO | 1 | 1.4315 | 56.1111 | 0.873 | 2 | 1 | 3 | 88700 | 88700 | 0.7823 | 0.9415 | 0.0731 | 0.0146 |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | NO-GO | 1 | 3.1492 | 40.4 | 1.3829 | 2 | 2 | 4 | 41900 | 83800 | 0.5977 | 0.9482 | 0.2315 | 0.0173 |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | NO-GO | 1 | 3.5786 | 54.6957 | 2.1276 | 3 | 2 | 5 | 63800 | 127600 | 0.6422 | 0.9351 | 0.2615 | 0.03 |
| RPC6410-2 | ACTUATOR, RUDDER PCU | NO-GO | 1 | 1.5746 | 51.6667 | 0.8843 | 3 | 0 | 3 | 66100 | 0 | 0.9397 | 0.9397 | 0.0152 | 0.0152 |
| SPC6422-9 | ACTUATOR, SPOILER PCU | GO-IF | 0.3 | 6.871 | 46 | 3.4355 | 5 | 1 | 6 | 29700 | 29700 | 0.7376 | 0.866 | 0.2317 | 0.0977 |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | NO-GO | 1 | 2.3705 | 34.7692 | 0.8959 | 2 | 1 | 3 | 37400 | 37400 | 0.774 | 0.9378 | 0.0781 | 0.0159 |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | NO-GO | 1 | 0.6374 | 41.5 | 0.2875 | 1 | 1 | 2 | 24900 | 24900 | 0.7501 | 0.9658 | 0.0376 | 0.0034 |
| FBP1940-2 | PUMP, FUEL BOOST AC | GO-IF | 0.3 | 4.2944 | 30.8966 | 1.4422 | 3 | 1 | 4 | 12650 | 12650 | 0.8232 | 0.9414 | 0.0792 | 0.0206 |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | GO-IF | 0.3 | 7.0052 | 37 | 2.8173 | 4 | 1 | 5 | 31800 | 31800 | 0.6881 | 0.845 | 0.2586 | 0.1036 |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | NO-GO | 1 | 6.871 | 38.9333 | 2.9077 | 4 | 2 | 6 | 38500 | 77000 | 0.6679 | 0.9251 | 0.2878 | 0.0434 |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | GO-IF | 0.3 | 3.2923 | 30.2727 | 1.0833 | 1 | 2 | 3 | 14300 | 28600 | 0.3385 | 0.9037 | 0.4218 | 0.0307 |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | NO-GO | 1 | 11.8549 | 31.8036 | 4.0981 | 4 | 4 | 8 | 33600 | 134400 | 0.4145 | 0.9428 | 0.838 | 0.0389 |
| BCU4470-6 | CONTROL UNIT, BRAKE | NO-GO | 1 | 3.006 | 36 | 1.1763 | 2 | 2 | 4 | 36400 | 72800 | 0.6712 | 0.9683 | 0.1559 | 0.0088 |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | GO-IF | 0.3 | 12.7399 | 22.5057 | 3.1165 | 4 | 4 | 8 | 2860 | 11440 | 0.6211 | 0.9854 | 0.362 | 0.0068 |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | NO-GO | 1 | 3.006 | 42.5 | 1.3887 | 2 | 2 | 4 | 24750 | 49500 | 0.5958 | 0.9475 | 0.2338 | 0.0176 |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | NO-GO | 1 | 3.2923 | 44.7273 | 1.6006 | 3 | 1 | 4 | 96800 | 96800 | 0.7832 | 0.9211 | 0.1103 | 0.0314 |
| ADP2015-12 | PROBE, AIR DATA SMART | NO-GO | 1 | 7.873 | 33.7885 | 2.8915 | 4 | 2 | 6 | 31200 | 62400 | 0.6715 | 0.9266 | 0.2824 | 0.0422 |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | GO-IF | 0.3 | 4.2944 | 33.5333 | 1.5653 | 1 | 1 | 2 | 58300 | 58300 | 0.209 | 0.5362 | 0.7743 | 0.3105 |
| TCS-9400-2 | PROCESSOR, TCAS | GO-IF | 0.3 | 3.2923 | 33.0435 | 1.1825 | 2 | 0 | 2 | 44600 | 0 | 0.669 | 0.669 | 0.158 | 0.158 |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | GO-IF | 0.3 | 3.4355 | 30.5417 | 1.1405 | 1 | 2 | 3 | 15700 | 31400 | 0.3197 | 0.8921 | 0.4602 | 0.0365 |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | GO-IF | 0.3 | 9.6995 | 30.0943 | 3.1728 | 3 | 3 | 6 | 16450 | 49350 | 0.3856 | 0.8977 | 0.7751 | 0.0668 |
| FAV7730-1 | VALVE, FAN AIR | GO-IF | 0.3 | 3.772 | 34.9231 | 1.4319 | 1 | 2 | 3 | 13900 | 27800 | 0.2389 | 0.8257 | 0.6707 | 0.0774 |
| ASG4905-3 | STARTER-GENERATOR, APU | GO-IF | 0.3 | 10.2383 | 34.5366 | 3.8434 | 3 | 3 | 6 | 36700 | 110100 | 0.262 | 0.8091 | 1.2306 | 0.1637 |
| AFC-4960-5 | CONTROLLER, APU FADEC | GO-IF | 0.3 | 3.8649 | 40.5 | 1.7014 | 2 | 0 | 2 | 47200 | 0 | 0.4928 | 0.4928 | 0.3766 | 0.3766 |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | NO-GO | 1 | 2.7198 | 27.1053 | 0.8013 | 2 | 1 | 3 | 22400 | 22400 | 0.8083 | 0.9524 | 0.0584 | 0.0108 |
| FDC-7300-22 | FADEC, ENGINE | NO-GO | 1 | 3.8649 | 51.7037 | 2.1721 | 3 | 2 | 5 | 118500 | 237000 | 0.6302 | 0.9305 | 0.2777 | 0.033 |
| FMU7318-4 | UNIT, FUEL METERING | NO-GO | 1 | 4.0081 | 53.56 | 2.3334 | 3 | 2 | 5 | 74200 | 148400 | 0.5872 | 0.9123 | 0.3408 | 0.0456 |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | NO-GO | 1 | 7.873 | 35.72 | 3.0568 | 4 | 3 | 7 | 27300 | 81900 | 0.6345 | 0.9635 | 0.3397 | 0.0192 |
| OVN2530-2 | OVEN, GALLEY | GO | 0.05 | 9.956 | 25.3167 | 2.7397 | 5 | 0 | 5 | 5650 | 0 | 0.8569 | 0.8569 | 0.0921 | 0.0921 |
| CFM2541-1 | COFFEE MAKER, GALLEY | GO | 0.05 | 24.3347 | 20.1369 | 5.3264 | 7 | 2 | 9 | 4180 | 8360 | 0.7131 | 0.9085 | 0.341 | 0.0799 |
| LLB3340-2 | BALLAST, LANDING LIGHT | GO | 0.05 | 6.1552 | 20.6744 | 1.3832 | 2 | 1 | 3 | 3120 | 3120 | 0.5976 | 0.8375 | 0.2316 | 0.0692 |
| Pool |   |   |   | 266.652 |   |   | 116 | 79 | 195 |   | 2399500 | 0.5345 | 0.8755 | 18.4099 | 3.73 |
| Red: NO-GO part below 90%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Buy list**

| Buy list by supplier |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For release April 1, 2026. Prices are the quoted prices, delivered PHX, with freight and receiving inspection included. All quotes are valid to April 30, 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Condition: NE new, OH overhauled, SV serviceable. |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Quote ref. | Condition | Quantity | Unit price | Line total | Quoted quantity | Lead (days) | In stores by | Days before June 1 | Quote valid to |
| Arrowhead Aero Parts |   |   |   |   |   |   |   |   |   |   |   |
| 782140-5 | AIR CYCLE MACHINE | AA-26-1180 | OH | 1 | 78400 | 78400 | 4 | 35 | 2026-05-06 | 26 | 2026-04-30 |
| ADP2015-12 | PROBE, AIR DATA SMART | AA-26-1295 | OH | 2 | 31200 | 62400 | 5 | 28 | 2026-04-29 | 33 | 2026-04-30 |
| ASG4905-3 | STARTER-GENERATOR, APU | AA-26-1282 | OH | 3 | 36700 | 110100 | 4 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| CFM2541-1 | COFFEE MAKER, GALLEY | AA-26-1283 | OH | 2 | 4180 | 8360 | 10 | 14 | 2026-04-15 | 47 | 2026-04-30 |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | AA-26-1225 | OH | 4 | 33600 | 134400 | 6 | 20 | 2026-04-21 | 41 | 2026-04-30 |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | AA-26-1238 | SV | 1 | 37400 | 37400 | 3 | 28 | 2026-04-29 | 33 | 2026-04-30 |
| SPC6422-9 | ACTUATOR, SPOILER PCU | AA-26-1224 | OH | 1 | 29700 | 29700 | 5 | 40 | 2026-05-11 | 21 | 2026-04-30 |
| SVO-3345-2 | SERVO, AUTOPILOT | AA-26-1250 | OH | 2 | 18250 | 36500 | 4 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | AA-26-1237 | OH | 1 | 17400 | 17400 | 4 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| VHF-900-017 | TRANSCEIVER, VHF COMM | AA-26-1264 | SV | 2 | 19100 | 38200 | 6 | 10 | 2026-04-11 | 51 | 2026-04-30 |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | AA-26-1211 | SV | 2 | 14300 | 28600 | 5 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | AA-26-1212 | SV | 1 | 58300 | 58300 | 3 | 25 | 2026-04-26 | 36 | 2026-04-30 |
| Subtotal, Arrowhead Aero Parts |   |   |   | 22 |   | 639760 |   |   |   |   |   |
| Canyon Aviation Supply |   |   |   |   |   |   |   |   |   |   |   |
| ACP2650-3 | PANEL, AUDIO CONTROL | CA-26-1278 | SV | 3 | 8150 | 24450 | 8 | 10 | 2026-04-11 | 51 | 2026-04-30 |
| BCU4470-6 | CONTROL UNIT, BRAKE | CA-26-1239 | OH | 2 | 36400 | 72800 | 3 | 28 | 2026-04-29 | 33 | 2026-04-30 |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | CA-26-1194 | OH | 3 | 21350 | 64050 | 6 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | CA-26-1252 | SV | 1 | 24900 | 24900 | 3 | 28 | 2026-04-29 | 33 | 2026-04-30 |
| LLB3340-2 | BALLAST, LANDING LIGHT | CA-26-1297 | NE | 1 | 3120 | 3120 | 15 | 14 | 2026-04-15 | 47 | 2026-04-30 |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | CA-26-1265 | OH | 1 | 88700 | 88700 | 2 | 50 | 2026-05-21 | 11 | 2026-04-30 |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | CA-26-1310 | SV | 1 | 22400 | 22400 | 4 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| Subtotal, Canyon Aviation Supply |   |   |   | 12 |   | 300420 |   |   |   |   |   |
| Keystone Jet Spares |   |   |   |   |   |   |   |   |   |   |   |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | KJ-26-1254 | OH | 3 | 16450 | 49350 | 6 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | KJ-26-1222 | SV | 1 | 34200 | 34200 | 3 | 28 | 2026-04-29 | 33 | 2026-04-30 |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | KJ-26-1280 | OH | 1 | 31800 | 31800 | 4 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | KJ-26-1196 | OH | 2 | 63800 | 127600 | 3 | 55 | 2026-05-26 | 6 | 2026-04-30 |
| FBP1940-2 | PUMP, FUEL BOOST AC | KJ-26-1266 | OH | 1 | 12650 | 12650 | 5 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| FDC-7300-22 | FADEC, ENGINE | KJ-26-1227 | OH | 2 | 118500 | 237000 | 2 | 40 | 2026-05-11 | 21 | 2026-04-30 |
| FMU7318-4 | UNIT, FUEL METERING | KJ-26-1241 | OH | 2 | 74200 | 148400 | 4 | 42 | 2026-05-13 | 19 | 2026-04-30 |
| GCU1172-6 | UNIT, GENERATOR CONTROL | KJ-26-1209 | OH | 2 | 26300 | 52600 | 4 | 25 | 2026-04-26 | 36 | 2026-04-30 |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | KJ-26-1195 | OH | 2 | 92500 | 185000 | 3 | 45 | 2026-05-16 | 16 | 2026-04-30 |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | KJ-26-1267 | OH | 2 | 24750 | 49500 | 3 | 35 | 2026-05-06 | 26 | 2026-04-30 |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | KJ-26-1240 | SV | 2 | 15700 | 31400 | 4 | 14 | 2026-04-15 | 47 | 2026-04-30 |
| RF2208-1 | FAN, CABIN RECIRCULATION | KJ-26-1208 | OH | 3 | 9480 | 28440 | 6 | 14 | 2026-04-15 | 47 | 2026-04-30 |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | KJ-26-1279 | OH | 2 | 41900 | 83800 | 3 | 35 | 2026-05-06 | 26 | 2026-04-30 |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | KJ-26-1253 | NE | 4 | 2860 | 11440 | 20 | 15 | 2026-04-16 | 46 | 2026-04-30 |
| Subtotal, Keystone Jet Spares |   |   |   | 29 |   | 1083180 |   |   |   |   |   |
| Sunbelt Rotables LLC |   |   |   |   |   |   |   |   |   |   |   |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | SR-26-1255 | OH | 3 | 27300 | 81900 | 5 | 25 | 2026-04-26 | 36 | 2026-04-30 |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | SR-26-1223 | NE | 6 | 6240 | 37440 | 12 | 20 | 2026-04-21 | 41 | 2026-04-30 |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | SR-26-1294 | OH | 2 | 38500 | 77000 | 5 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| FAV7730-1 | VALVE, FAN AIR | SR-26-1268 | OH | 2 | 13900 | 27800 | 5 | 21 | 2026-04-22 | 40 | 2026-04-30 |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | SR-26-1281 | SV | 1 | 96800 | 96800 | 3 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| OFV6021-4 | VALVE, CABIN OUTFLOW | SR-26-1236 | OH | 2 | 27600 | 55200 | 4 | 30 | 2026-05-01 | 31 | 2026-04-30 |
| Subtotal, Sunbelt Rotables LLC |   |   |   | 16 |   | 376140 |   |   |   |   |   |
| Total, all suppliers |   |   |   | 79 |   | 2399500 |   |   |   |   |   |

**Sheet: Comparison**

| Today's levels, the 95% rule and the plan |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The 95% rule is MPS-07 section 6.2, with owned spares kept where they exceed the level (6.3). It is priced at the quotes and ignores availability, as asked. |   |   |   |   |   |   |   |   |   |   |   |
| For reference: a ranked list that stops at the budget ends at 78 units, \$2,395,320 and 1.3617 weighted shortage. The plan's 1.3571 is lower and is the proven optimum. |   |   |   |   |   |   |   |   |   |   |   |
| Pool measure | Today | 95% rule | Plan |   |   |   |   |   |   |   |   |
| Units bought | 0 | 132 | 79 |   |   |   |   |   |   |   |   |
| Cost at quoted prices | 0 | 4678150 | 2399500 |   |   |   |   |   |   |   |   |
| Priority-weighted expected shortage | 8.7937 | 0.2641 | 1.3571 |   |   |   |   |   |   |   |   |
| Expected shortage, all parts | 18.4099 | 0.5044 | 3.73 |   |   |   |   |   |   |   |   |
| NO-GO parts | 4.9099 | 0.1785 | 0.4263 |   |   |   |   |   |   |   |   |
| GO-IF parts | 12.8352 | 0.2774 | 3.0626 |   |   |   |   |   |   |   |   |
| GO parts | 0.6647 | 0.0484 | 0.2412 |   |   |   |   |   |   |   |   |
| NO-GO parts below 90% fill rate (of 20) | 18 | 0 | 0 |   |   |   |   |   |   |   |   |
| Lowest NO-GO fill rate | 0.4074 | 0.9524 | 0.9123 |   |   |   |   |   |   |   |   |
| Pool fill rate, weighted by demand | 0.5345 | 0.969 | 0.8755 |   |   |   |   |   |   |   |   |
| Units that cannot be in stores by June 1 | 0 | 10 | 0 |   |   |   |   |   |   |   |   |
| By part |   |   |   |   |   |   |   |   |   |   |   |
| Description | Part no. | Essentiality | Level today | Level, 95% rule | Level, plan | Plan minus rule | Fill rate, 95% rule | Fill rate, plan | Cost, 95% rule | Cost, plan | Rule units not available by June 1 |
| AIR CYCLE MACHINE | 782140-5 | GO-IF | 2 | 6 | 3 | -3 | 0.9526 | 0.5242 | 313600 | 78400 | 0 |
| VALVE, PACK FLOW CONTROL | FCV4410-02 | GO-IF | 1 | 6 | 4 | -2 | 0.9715 | 0.8049 | 106750 | 64050 | 0 |
| FAN, CABIN RECIRCULATION | RF2208-1 | GO-IF | 2 | 6 | 5 | -1 | 0.9584 | 0.892 | 37920 | 28440 | 0 |
| CONTROLLER, CABIN PRESSURE | CPC-7130-11 | GO-IF | 2 | 5 | 3 | -2 | 0.9727 | 0.7671 | 102600 | 34200 | 0 |
| VALVE, CABIN OUTFLOW | OFV6021-4 | NO-GO | 1 | 4 | 3 | -1 | 0.9866 | 0.9375 | 82800 | 55200 | 0 |
| SERVO, AUTOPILOT | SVO-3345-2 | GO-IF | 2 | 5 | 4 | -1 | 0.9668 | 0.8985 | 54750 | 36500 | 0 |
| TRANSCEIVER, VHF COMM | VHF-900-017 | GO-IF | 2 | 6 | 4 | -2 | 0.9768 | 0.8266 | 76400 | 38200 | 0 |
| PANEL, AUDIO CONTROL | ACP2650-3 | NO-GO | 3 | 5 | 6 | 1 | 0.9546 | 0.9863 | 16300 | 24450 | 0 |
| GENERATOR, INTEGRATED DRIVE | IDG-40-118 | GO-IF | 2 | 8 | 4 | -4 | 0.9654 | 0.4971 | 555000 | 185000 | 3 |
| UNIT, GENERATOR CONTROL | GCU1172-6 | GO-IF | 2 | 5 | 4 | -1 | 0.9506 | 0.8637 | 78900 | 52600 | 0 |
| BATTERY, MAIN NICAD 44AH | BTY-27-44A | NO-GO | 5 | 10 | 11 | 1 | 0.9743 | 0.9893 | 31200 | 37440 | 0 |
| RECTIFIER UNIT, TRANSFORMER | TRU3390-1 | GO-IF | 2 | 4 | 3 | -1 | 0.9772 | 0.9085 | 34800 | 17400 | 0 |
| CONTROL UNIT, FIRE DETECTION | FDC-5518-2 | NO-GO | 2 | 3 | 2 | -1 | 0.9892 | 0.9251 | 16200 | 0 | 0 |
| POWER DRIVE UNIT, FLAP | PDU8804-7 | NO-GO | 2 | 4 | 3 | -1 | 0.9878 | 0.9415 | 177400 | 88700 | 0 |
| ELECTRONIC UNIT, SLAT/FLAP CONTROL | SFE-2116-3 | NO-GO | 2 | 5 | 4 | -1 | 0.9864 | 0.9482 | 125700 | 83800 | 0 |
| ACTUATOR, ELEVATOR PCU | EPC6407-5 | NO-GO | 3 | 6 | 5 | -1 | 0.9784 | 0.9351 | 191400 | 127600 | 0 |
| ACTUATOR, RUDDER PCU | RPC6410-2 | NO-GO | 3 | 4 | 3 | -1 | 0.9873 | 0.9397 | 66100 | 0 | 1 |
| ACTUATOR, SPOILER PCU | SPC6422-9 | GO-IF | 5 | 8 | 6 | -2 | 0.9757 | 0.866 | 89100 | 29700 | 0 |
| PROCESSOR, FUEL QUANTITY | FQP-175-03 | NO-GO | 2 | 4 | 3 | -1 | 0.9867 | 0.9378 | 74800 | 37400 | 0 |
| PROCESSOR, FUEL QUANTITY | FQP-170-01 | NO-GO | 1 | 2 | 2 | 0 | 0.9658 | 0.9658 | 24900 | 24900 | 0 |
| PUMP, FUEL BOOST AC | FBP1940-2 | GO-IF | 3 | 5 | 4 | -1 | 0.984 | 0.9414 | 25300 | 12650 | 0 |
| PUMP, HYDRAULIC ELECTRIC MOTOR | EMP5060-4 | GO-IF | 4 | 7 | 5 | -2 | 0.9749 | 0.845 | 95400 | 31800 | 0 |
| PUMP, HYDRAULIC ENGINE DRIVEN | EDP5044-8 | NO-GO | 4 | 7 | 6 | -1 | 0.9709 | 0.9251 | 115500 | 77000 | 0 |
| CONTROLLER, WINDSHIELD HEAT | WHC-3021-2 | GO-IF | 1 | 4 | 3 | -1 | 0.9755 | 0.9037 | 42900 | 28600 | 0 |
| DISPLAY UNIT, COCKPIT LCD | DU-1310-203 | NO-GO | 4 | 9 | 8 | -1 | 0.9756 | 0.9428 | 168000 | 134400 | 0 |
| CONTROL UNIT, BRAKE | BCU4470-6 | NO-GO | 2 | 4 | 4 | 0 | 0.9683 | 0.9683 | 72800 | 72800 | 0 |
| TRANSDUCER, WHEEL SPEED | WST0915-1 | GO-IF | 4 | 7 | 8 | 1 | 0.9603 | 0.9854 | 8580 | 11440 | 0 |
| MANIFOLD, NOSE WHEEL STEERING | NSM4408-3 | NO-GO | 2 | 5 | 4 | -1 | 0.9862 | 0.9475 | 74250 | 49500 | 0 |
| UNIT, INERTIAL REFERENCE | IRU-4200-07 | NO-GO | 3 | 5 | 4 | -1 | 0.9763 | 0.9211 | 193600 | 96800 | 0 |
| PROBE, AIR DATA SMART | ADP2015-12 | NO-GO | 4 | 7 | 6 | -1 | 0.9717 | 0.9266 | 93600 | 62400 | 0 |
| RECEIVER-TRANSMITTER, WEATHER RADAR | WXR-880-4 | GO-IF | 1 | 5 | 2 | -3 | 0.9782 | 0.5362 | 233200 | 58300 | 1 |
| PROCESSOR, TCAS | TCS-9400-2 | GO-IF | 2 | 4 | 2 | -2 | 0.9677 | 0.669 | 89200 | 0 | 0 |
| TRANSCEIVER, RADIO ALTIMETER | RAX-550-3 | GO-IF | 1 | 4 | 3 | -1 | 0.9712 | 0.8921 | 47100 | 31400 | 0 |
| VALVE, ENGINE BLEED SHUTOFF | BSV7716-2 | GO-IF | 3 | 7 | 6 | -1 | 0.957 | 0.8977 | 65800 | 49350 | 0 |
| VALVE, FAN AIR | FAV7730-1 | GO-IF | 1 | 5 | 3 | -2 | 0.9845 | 0.8257 | 55600 | 27800 | 0 |
| STARTER-GENERATOR, APU | ASG4905-3 | GO-IF | 3 | 8 | 6 | -2 | 0.9576 | 0.8091 | 183500 | 110100 | 1 |
| CONTROLLER, APU FADEC | AFC-4960-5 | GO-IF | 2 | 5 | 2 | -3 | 0.9703 | 0.4928 | 141600 | 0 | 3 |
| MODULE, DOOR PROXIMITY SENSOR | PSM-5270-1 | NO-GO | 2 | 3 | 3 | 0 | 0.9524 | 0.9524 | 22400 | 22400 | 0 |
| FADEC, ENGINE | FDC-7300-22 | NO-GO | 3 | 6 | 5 | -1 | 0.9764 | 0.9305 | 355500 | 237000 | 1 |
| UNIT, FUEL METERING | FMU7318-4 | NO-GO | 3 | 6 | 5 | -1 | 0.9682 | 0.9123 | 222600 | 148400 | 0 |
| STARTER, ENGINE AIR TURBINE | ATS8010-6 | NO-GO | 4 | 7 | 7 | 0 | 0.9635 | 0.9635 | 81900 | 81900 | 0 |
| OVEN, GALLEY | OVN2530-2 | GO | 5 | 7 | 5 | -2 | 0.978 | 0.8569 | 11300 | 0 | 0 |
| COFFEE MAKER, GALLEY | CFM2541-1 | GO | 7 | 10 | 9 | -1 | 0.9547 | 0.9085 | 12540 | 8360 | 0 |

… (2 more rows in the original file)

**Sheet: Budgets**

| Best plan at each budget, \$1.5M to \$4.0M |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is its own exact optimum under the same conditions as the proposal. The shaded row is the proposal. The levels behind every row are in the table below the chart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Budget | Spend | Unspent | Units | Weighted expected shortage | Cut against today | Shortage, all parts | Shortage, NO-GO | Shortage, GO-IF | Shortage, GO | Lowest NO-GO fill | Pool fill rate |   |   |   |
| 1500000 | 1499640 | 360 | 44 | 3.618 | 0.5886 | 11.4774 | 0.4872 | 10.3255 | 0.6647 | 0.9103 | 0.7154 |   |   |   |
| 1750000 | 1749220 | 780 | 56 | 2.5641 | 0.7084 | 7.9643 | 0.4872 | 6.8125 | 0.6647 | 0.9103 | 0.784 |   |   |   |
| 2000000 | 1999720 | 280 | 66 | 1.9965 | 0.773 | 5.8205 | 0.4765 | 5.0114 | 0.3327 | 0.9103 | 0.8279 |   |   |   |
| 2250000 | 2249020 | 980 | 72 | 1.5734 | 0.8211 | 4.4102 | 0.4765 | 3.6011 | 0.3327 | 0.9103 | 0.8509 |   |   |   |
| 2400000 | 2399500 | 500 | 79 | 1.3571 | 0.8457 | 3.73 | 0.4263 | 3.0626 | 0.2412 | 0.9123 | 0.8755 |   |   |   |
| 2500000 | 2499670 | 330 | 82 | 1.2453 | 0.8584 | 3.3574 | 0.4263 | 2.6899 | 0.2412 | 0.9123 | 0.8848 |   |   |   |
| 2750000 | 2749540 | 460 | 90 | 1.0017 | 0.8861 | 2.5778 | 0.3938 | 1.9947 | 0.1893 | 0.9123 | 0.9055 |   |   |   |
| 3000000 | 2998640 | 1360 | 97 | 0.8203 | 0.9067 | 2.0978 | 0.3403 | 1.5682 | 0.1893 | 0.9123 | 0.9209 |   |   |   |
| 3250000 | 3249800 | 200 | 108 | 0.6919 | 0.9213 | 1.7475 | 0.2856 | 1.3326 | 0.1293 | 0.9123 | 0.9334 |   |   |   |
| 3500000 | 3499660 | 340 | 118 | 0.5899 | 0.9329 | 1.4654 | 0.2447 | 1.1367 | 0.0841 | 0.9211 | 0.9467 |   |   |   |
| 3750000 | 3748710 | 1290 | 127 | 0.5088 | 0.9421 | 1.3246 | 0.177 | 1.0977 | 0.0498 | 0.9211 | 0.9542 |   |   |   |
| 4000000 | 3998750 | 1250 | 133 | 0.4484 | 0.949 | 1.2054 | 0.1418 | 1.0138 | 0.0498 | 0.9305 | 0.9585 |   |   |   |
| Level of every part at each budget |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A level can step down as the budget rises (WST0915-1 between \$2.4M and \$2.5M): the best combination changes, which a ranked list would miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Essentiality | Level today | \$1.50M | \$1.75M | \$2.00M | \$2.25M | \$2.40M proposal | \$2.50M | \$2.75M | \$3.00M | \$3.25M | \$3.50M | \$3.75M | \$4.00M |
| 782140-5 | GO-IF | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 5 |
| FCV4410-02 | GO-IF | 1 | 2 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 6 | 6 | 6 |
| RF2208-1 | GO-IF | 2 | 4 | 5 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 7 | 7 | 7 |
| CPC-7130-11 | GO-IF | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 5 |
| OFV6021-4 | NO-GO | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 |
| SVO-3345-2 | GO-IF | 2 | 2 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 |
| VHF-900-017 | GO-IF | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 6 |
| ACP2650-3 | NO-GO | 3 | 5 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 |
| IDG-40-118 | GO-IF | 2 | 2 | 2 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 5 |
| GCU1172-6 | GO-IF | 2 | 2 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 |
| BTY-27-44A | NO-GO | 5 | 10 | 10 | 11 | 11 | 11 | 11 | 12 | 12 | 12 | 12 | 12 | 13 |
| TRU3390-1 | GO-IF | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 |
| FDC-5518-2 | NO-GO | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 |
| PDU8804-7 | NO-GO | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| SFE-2116-3 | NO-GO | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 |
| EPC6407-5 | NO-GO | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 6 |
| RPC6410-2 | NO-GO | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| SPC6422-9 | GO-IF | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 |
| FQP-175-03 | NO-GO | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 |
| FQP-170-01 | NO-GO | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| FBP1940-2 | GO-IF | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |
| EMP5060-4 | GO-IF | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 6 |
| EDP5044-8 | NO-GO | 4 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 |
| WHC-3021-2 | GO-IF | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| DU-1310-203 | NO-GO | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 | 10 | 10 |
| BCU4470-6 | NO-GO | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| WST0915-1 | GO-IF | 4 | 7 | 7 | 8 | 8 | 8 | 7 | 8 | 8 | 9 | 9 | 9 | 9 |
| NSM4408-3 | NO-GO | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 |
| IRU-4200-07 | NO-GO | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 |
| ADP2015-12 | NO-GO | 4 | 6 | 6 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 | 8 |
| WXR-880-4 | GO-IF | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| TCS-9400-2 | GO-IF | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 |
| RAX-550-3 | GO-IF | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 |
| BSV7716-2 | GO-IF | 3 | 4 | 5 | 5 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 | 8 |
| FAV7730-1 | GO-IF | 1 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |
| ASG4905-3 | GO-IF | 3 | 3 | 5 | 5 | 5 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 7 |
| AFC-4960-5 | GO-IF | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| PSM-5270-1 | NO-GO | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| FDC-7300-22 | NO-GO | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| FMU7318-4 | NO-GO | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 6 |
| ATS8010-6 | NO-GO | 4 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 | 8 | 8 | 8 |
| OVN2530-2 | GO | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 6 | 6 |

… (2 more rows in the original file)

(1 chart on this sheet)

**Sheet: Turn time +20%**

| How the plan holds if turn times run long |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Turn time multiplier | 1.2 | Change this cell to test another case. Levels stay fixed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Levels held at | Units bought | Cost | Weighted shortage, expected turn times | Weighted shortage, long | NO-GO below 90%, expected | NO-GO below 90%, long | Lowest NO-GO fill, long | Pool fill, expected | Pool fill, long |   |   |   |   |   |   |
| Today | 0 | 0 | 8.7937 | 13.8113 | 18 | 19 | 0.2768 | 0.5345 | 0.4241 |   |   |   |   |   |   |
| 95% rule (not buyable by June 1) | 132 | 4678150 | 0.2641 | 0.7015 | 0 | 0 | 0.9163 | 0.969 | 0.9324 |   |   |   |   |   |   |
| Plan (proposed) | 79 | 2399500 | 1.3571 | 2.6167 | 0 | 8 | 0.8477 | 0.8755 | 0.8059 |   |   |   |   |   |   |
| Hedged plan (not recommended) | 75 | 2399680 | 1.7566 | 3.0925 | 0 | 1 | 0.8765 | 0.8394 | 0.766 |   |   |   |   |   |   |
| Hedged plan: same \$2,400,000, but every NO-GO part must still reach 90% with turn times 20% long (the FADEC cannot; both quoted units are bought). It protects the NO-GO floor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| by taking money from GO-IF parts, and has a higher weighted shortage in both cases. Its levels are fixed for the 1.20 case. Shaded rows below: NO-GO parts the plan leaves below 90% when turn times run long. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One more unit of each shaded part restores 90% for all but the FADEC, at the cost shown at the foot of the last column. The FADEC has no third unit quoted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By part |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Description | Part no. | Essentiality | Mean in repair, expected | Mean in repair, long | Level today | Level, 95% rule | Level, plan | Level, hedged plan | Plan fill, expected | Plan fill, long | Plan shortage, expected | Plan shortage, long | Turn time used (days) | Longest turn time holding 90% (days) | Cost of one more unit if below 90% |
| AIR CYCLE MACHINE | 782140-5 | GO-IF | 2.5772 | 3.0926 | 2 | 6 | 3 | 2 | 0.5242 | 0.4028 | 0.4492 | 0.7265 | 44 |   | 0 |
| VALVE, PACK FLOW CONTROL | FCV4410-02 | GO-IF | 2.2726 | 2.7271 | 1 | 6 | 4 | 4 | 0.8049 | 0.7081 | 0.1211 | 0.2314 | 32.3333 |   | 0 |
| FAN, CABIN RECIRCULATION | RF2208-1 | GO-IF | 2.4942 | 2.993 | 2 | 6 | 5 | 5 | 0.892 | 0.8164 | 0.0613 | 0.1333 | 28.3889 |   | 0 |
| CONTROLLER, CABIN PRESSURE | CPC-7130-11 | GO-IF | 1.6626 | 1.9951 | 2 | 5 | 3 | 3 | 0.7671 | 0.678 | 0.1242 | 0.2164 | 36.8462 |   | 0 |
| VALVE, CABIN OUTFLOW | OFV6021-4 | NO-GO | 0.898 | 1.0776 | 1 | 4 | 3 | 3 | 0.9375 | 0.9049 | 0.0161 | 0.0301 | 36.0714 | 44.2689 | 0 |
| SERVO, AUTOPILOT | SVO-3345-2 | GO-IF | 1.7543 | 2.1051 | 2 | 5 | 4 | 3 | 0.8985 | 0.8377 | 0.0452 | 0.0912 | 35.2333 |   | 0 |
| TRANSCEIVER, VHF COMM | VHF-900-017 | GO-IF | 2.163 | 2.5956 | 2 | 6 | 4 | 4 | 0.8266 | 0.737 | 0.1009 | 0.1949 | 23.1695 |   | 0 |
| PANEL, AUDIO CONTROL | ACP2650-3 | NO-GO | 1.9162 | 2.2994 | 3 | 5 | 6 | 6 | 0.9863 | 0.9701 | 0.0047 | 0.0128 | 26.7727 | 44.0378 | 0 |
| GENERATOR, INTEGRATED DRIVE | IDG-40-118 | GO-IF | 3.6859 | 4.4231 | 2 | 8 | 4 | 3 | 0.4971 | 0.3554 | 0.6134 | 1.038 | 48.4074 |   | 0 |
| UNIT, GENERATOR CONTROL | GCU1172-6 | GO-IF | 1.963 | 2.3555 | 2 | 5 | 4 | 3 | 0.8637 | 0.788 | 0.07 | 0.138 | 33.2 |   | 0 |
| BATTERY, MAIN NICAD 44AH | BTY-27-44A | NO-GO | 4.8188 | 5.7825 | 5 | 10 | 11 | 10 | 0.9893 | 0.9657 | 0.0063 | 0.0264 | 18.6981 | 27.2423 | 0 |
| RECTIFIER UNIT, TRANSFORMER | TRU3390-1 | GO-IF | 1.0593 | 1.2712 | 2 | 4 | 3 | 2 | 0.9085 | 0.8637 | 0.0284 | 0.0524 | 35.8333 |   | 0 |
| CONTROL UNIT, FIRE DETECTION | FDC-5518-2 | NO-GO | 0.4481 | 0.5377 | 2 | 3 | 2 | 3 | 0.9251 | 0.8981 | 0.012 | 0.0199 | 32 | 37.9775 | 16200 |
| POWER DRIVE UNIT, FLAP | PDU8804-7 | NO-GO | 0.873 | 1.0477 | 2 | 4 | 3 | 3 | 0.9415 | 0.9107 | 0.0146 | 0.0274 | 56.1111 | 70.8302 | 0 |
| ELECTRONIC UNIT, SLAT/FLAP CONTROL | SFE-2116-3 | NO-GO | 1.3829 | 1.6595 | 2 | 5 | 4 | 4 | 0.9482 | 0.9128 | 0.0173 | 0.0363 | 40.4 | 50.9714 | 0 |
| ACTUATOR, ELEVATOR PCU | EPC6407-5 | NO-GO | 2.1276 | 2.5531 | 3 | 6 | 5 | 6 | 0.9351 | 0.884 | 0.03 | 0.0679 | 54.6957 | 62.5374 | 63800 |
| ACTUATOR, RUDDER PCU | RPC6410-2 | NO-GO | 0.8843 | 1.0611 | 3 | 4 | 3 | 3 | 0.9397 | 0.9081 | 0.0152 | 0.0286 | 51.6667 | 64.3911 | 0 |
| ACTUATOR, SPOILER PCU | SPC6422-9 | GO-IF | 3.4355 | 4.1226 | 5 | 8 | 6 | 5 | 0.866 | 0.7657 | 0.0977 | 0.223 | 46 |   | 0 |
| PROCESSOR, FUEL QUANTITY | FQP-175-03 | NO-GO | 0.8959 | 1.075 | 2 | 4 | 3 | 3 | 0.9378 | 0.9054 | 0.0159 | 0.0299 | 34.7692 | 42.7721 | 0 |
| PROCESSOR, FUEL QUANTITY | FQP-170-01 | NO-GO | 0.2875 | 0.345 | 1 | 2 | 2 | 2 | 0.9658 | 0.9526 | 0.0034 | 0.0058 | 41.5 | 76.762 | 0 |
| PUMP, FUEL BOOST AC | FBP1940-2 | GO-IF | 1.4422 | 1.7306 | 3 | 5 | 4 | 3 | 0.9414 | 0.9022 | 0.0206 | 0.0429 | 30.8966 |   | 0 |
| PUMP, HYDRAULIC ELECTRIC MOTOR | EMP5060-4 | GO-IF | 2.8173 | 3.3808 | 4 | 7 | 5 | 4 | 0.845 | 0.7478 | 0.1036 | 0.2176 | 37 |   | 0 |
| PUMP, HYDRAULIC ENGINE DRIVEN | EDP5044-8 | NO-GO | 2.9077 | 3.4893 | 4 | 7 | 6 | 7 | 0.9251 | 0.859 | 0.0434 | 0.1051 | 38.9333 | 42.2029 | 38500 |
| CONTROLLER, WINDSHIELD HEAT | WHC-3021-2 | GO-IF | 1.0833 | 1.3 | 1 | 4 | 3 | 3 | 0.9037 | 0.8571 | 0.0307 | 0.0565 | 30.2727 |   | 0 |
| DISPLAY UNIT, COCKPIT LCD | DU-1310-203 | NO-GO | 4.0981 | 4.9178 | 4 | 9 | 8 | 9 | 0.9428 | 0.8751 | 0.0389 | 0.1115 | 31.8036 | 36.1338 | 33600 |
| CONTROL UNIT, BRAKE | BCU4470-6 | NO-GO | 1.1763 | 1.4115 | 2 | 4 | 4 | 4 | 0.9683 | 0.945 | 0.0088 | 0.0188 | 36 | 53.3986 | 0 |
| TRANSDUCER, WHEEL SPEED | WST0915-1 | GO-IF | 3.1165 | 3.7398 | 4 | 7 | 8 | 8 | 0.9854 | 0.9629 | 0.0068 | 0.0222 | 22.5057 |   | 0 |
| MANIFOLD, NOSE WHEEL STEERING | NSM4408-3 | NO-GO | 1.3887 | 1.6664 | 2 | 5 | 4 | 4 | 0.9475 | 0.9118 | 0.0176 | 0.0369 | 42.5 | 53.3986 | 0 |
| UNIT, INERTIAL REFERENCE | IRU-4200-07 | NO-GO | 1.6006 | 1.9207 | 3 | 5 | 4 | 5 | 0.9211 | 0.8711 | 0.0314 | 0.0644 | 44.7273 | 48.7552 | 96800 |
| PROBE, AIR DATA SMART | ADP2015-12 | NO-GO | 2.8915 | 3.4698 | 4 | 7 | 6 | 7 | 0.9266 | 0.8616 | 0.0422 | 0.1024 | 33.7885 | 36.8316 | 31200 |
| RECEIVER-TRANSMITTER, WEATHER RADAR | WXR-880-4 | GO-IF | 1.5653 | 1.8783 | 1 | 5 | 2 | 2 | 0.5362 | 0.4399 | 0.3105 | 0.4711 | 33.5333 |   | 0 |
| PROCESSOR, TCAS | TCS-9400-2 | GO-IF | 1.1825 | 1.419 | 2 | 4 | 2 | 2 | 0.669 | 0.5853 | 0.158 | 0.2462 | 33.0435 |   | 0 |
| TRANSCEIVER, RADIO ALTIMETER | RAX-550-3 | GO-IF | 1.1405 | 1.3686 | 1 | 4 | 3 | 3 | 0.8921 | 0.841 | 0.0365 | 0.0668 | 30.5417 |   | 0 |
| VALVE, ENGINE BLEED SHUTOFF | BSV7716-2 | GO-IF | 3.1728 | 3.8074 | 3 | 7 | 6 | 6 | 0.8977 | 0.8145 | 0.0668 | 0.1569 | 30.0943 |   | 0 |
| VALVE, FAN AIR | FAV7730-1 | GO-IF | 1.4319 | 1.7182 | 1 | 5 | 3 | 3 | 0.8257 | 0.7524 | 0.0774 | 0.1376 | 34.9231 |   | 0 |
| STARTER-GENERATOR, APU | ASG4905-3 | GO-IF | 3.8434 | 4.6121 | 3 | 8 | 6 | 5 | 0.8091 | 0.6837 | 0.1637 | 0.3575 | 34.5366 |   | 0 |
| CONTROLLER, APU FADEC | AFC-4960-5 | GO-IF | 1.7014 | 2.0417 | 2 | 5 | 2 | 2 | 0.4928 | 0.3948 | 0.3766 | 0.5663 | 40.5 |   | 0 |
| MODULE, DOOR PROXIMITY SENSOR | PSM-5270-1 | NO-GO | 0.8013 | 0.9616 | 2 | 3 | 3 | 3 | 0.9524 | 0.9266 | 0.0108 | 0.0204 | 27.1053 | 37.279 | 0 |
| FADEC, ENGINE | FDC-7300-22 | NO-GO | 2.1721 | 2.6065 | 3 | 6 | 5 | 5 | 0.9305 | 0.8765 | 0.033 | 0.0743 | 51.7037 | 57.905 | none quoted |
| UNIT, FUEL METERING | FMU7318-4 | NO-GO | 2.3334 | 2.8001 | 3 | 6 | 5 | 6 | 0.9123 | 0.8477 | 0.0456 | 0.101 | 53.56 | 55.837 | 74200 |
| STARTER, ENGINE AIR TURBINE | ATS8010-6 | NO-GO | 3.0568 | 3.6681 | 4 | 7 | 7 | 7 | 0.9635 | 0.921 | 0.0192 | 0.0534 | 35.72 | 45.5124 | 0 |
| OVEN, GALLEY | OVN2530-2 | GO | 2.7397 | 3.2876 | 5 | 7 | 5 | 5 | 0.8569 | 0.7648 | 0.0921 | 0.1949 | 25.3167 |   | 0 |
| COFFEE MAKER, GALLEY | CFM2541-1 | GO | 5.3264 | 6.3916 | 7 | 10 | 9 | 8 | 0.9085 | 0.8043 | 0.0799 | 0.2293 | 20.1369 |   | 0 |
| BALLAST, LANDING LIGHT | LLB3340-2 | GO | 1.3832 | 1.6599 | 2 | 5 | 3 | 3 | 0.8375 | 0.7678 | 0.0692 | 0.1236 | 20.6744 |   | 0 |
| Pool |   |   | 91.9725 | 110.367 | 116 | 248 | 195 | 191 |   |   | 3.73 | 6.908 |   |   | 354300 |

**Sheet: Poisson check**

| Do the removals support the Poisson assumption? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted removals by month, March 2024 to February 2026, tested against a constant rate per unit hour. Poisson counts have a variance-to-mean ratio of 1. Pool: 1,022.2 on 1,002 degrees of freedom, ratio 1.02. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HOT SEASON parts are tested with separate rates for June to August and for the other months. P-values come from 100,000 simulated histories per part. In 44 tests, about two p-values below 5% would turn up by chance; two did. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The FADEC is the one part whose departure survives that count of tests and has a pattern that matters. TCAS: 18 removals in the first 12 months, 5 in the last 12. That is a falling rate, not clustering; at the recent rate the two units owned give a 90.7% fill rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Essentiality | HOT SEASON | Counted removals | Chi-square | Degrees of freedom | Variance to mean | P-value and reading | Mar 24 | Apr 24 | May 24 | Jun 24 | Jul 24 | Aug 24 | Sep 24 | Oct 24 |
| 782140-5 | GO-IF | Y | 33 | 27.5093 | 22 | 1.2504 | p = 0.180, consistent | 3 | 1 | 0 | 0 | 2 | 3 | 4 | 1 |
| FCV4410-02 | GO-IF | Y | 31 | 19.22 | 22 | 0.8736 | p = 0.635, consistent | 2 | 0 | 0 | 0 | 2 | 4 | 0 | 1 |
| RF2208-1 | GO-IF | Y | 37 | 16.0774 | 22 | 0.7308 | p = 0.824, consistent | 1 | 0 | 1 | 2 | 2 | 5 | 2 | 0 |
| CPC-7130-11 | GO-IF | N | 29 | 24.1903 | 23 | 1.0518 | p = 0.382, consistent | 1 | 0 | 1 | 0 | 1 | 0 | 3 | 4 |
| OFV6021-4 | NO-GO | N | 16 | 23.4341 | 23 | 1.0189 | p = 0.402, consistent | 0 | 2 | 0 | 0 | 2 | 1 | 1 | 0 |
| SVO-3345-2 | GO-IF | N | 32 | 20.2221 | 23 | 0.8792 | p = 0.627, consistent | 1 | 1 | 1 | 0 | 1 | 4 | 0 | 0 |
| VHF-900-017 | GO-IF | N | 60 | 28.6041 | 23 | 1.2437 | p = 0.188, consistent | 2 | 3 | 1 | 1 | 2 | 6 | 3 | 1 |
| ACP2650-3 | NO-GO | N | 46 | 23.542 | 23 | 1.0236 | p = 0.424, consistent | 1 | 2 | 2 | 2 | 2 | 1 | 3 | 1 |
| IDG-40-118 | GO-IF | Y | 27 | 16.1649 | 22 | 0.7348 | p = 0.830, consistent | 2 | 1 | 1 | 2 | 4 | 1 | 0 | 2 |
| GCU1172-6 | GO-IF | N | 38 | 24.5121 | 23 | 1.0657 | p = 0.367, consistent | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 3 |
| BTY-27-44A | NO-GO | Y | 108 | 29.3611 | 22 | 1.3346 | p = 0.134, consistent | 5 | 5 | 4 | 7 | 11 | 6 | 10 | 4 |
| TRU3390-1 | GO-IF | N | 19 | 24.2204 | 23 | 1.0531 | p = 0.376, consistent | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 0 |
| FDC-5518-2 | NO-GO | N | 9 | 20.4369 | 23 | 0.8886 | p = 0.579, consistent | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| PDU8804-7 | NO-GO | N | 10 | 19.7124 | 23 | 0.8571 | p = 0.576, consistent | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| SFE-2116-3 | NO-GO | N | 22 | 17.3749 | 23 | 0.7554 | p = 0.799, consistent | 1 | 1 | 1 | 2 | 0 | 1 | 2 | 0 |
| EPC6407-5 | NO-GO | N | 25 | 21.6249 | 23 | 0.9402 | p = 0.538, consistent | 0 | 0 | 1 | 0 | 1 | 2 | 1 | 4 |
| RPC6410-2 | NO-GO | N | 11 | 22.7395 | 23 | 0.9887 | p = 0.394, consistent | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
| SPC6422-9 | GO-IF | N | 48 | 16.7159 | 23 | 0.7268 | p = 0.830, consistent | 5 | 4 | 1 | 2 | 1 | 1 | 2 | 1 |
| FQP-175-03 | NO-GO | N | 15 | 30.6304 | 23 | 1.3318 | p = 0.124, consistent | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| FQP-170-01 | NO-GO | N | 7 | 18.5457 | 23 | 0.8063 | p = 0.633, consistent | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FBP1940-2 | GO-IF | N | 30 | 29.0439 | 23 | 1.2628 | p = 0.170, consistent | 3 | 1 | 2 | 1 | 2 | 0 | 0 | 0 |
| EMP5060-4 | GO-IF | Y | 42 | 24.7012 | 22 | 1.1228 | p = 0.302, consistent | 2 | 0 | 2 | 1 | 2 | 1 | 4 | 3 |
| EDP5044-8 | NO-GO | N | 48 | 24.7068 | 23 | 1.0742 | p = 0.359, consistent | 5 | 0 | 3 | 2 | 0 | 2 | 1 | 1 |
| WHC-3021-2 | GO-IF | N | 23 | 13.0741 | 23 | 0.5684 | p = 0.968, consistent | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 2 |
| DU-1310-203 | NO-GO | Y | 57 | 32.6181 | 22 | 1.4826 | p = 0.063, consistent | 0 | 0 | 1 | 3 | 3 | 6 | 4 | 1 |
| BCU4470-6 | NO-GO | N | 21 | 20.884 | 23 | 0.908 | p = 0.591, consistent | 3 | 0 | 2 | 1 | 0 | 0 | 0 | 1 |
| WST0915-1 | GO-IF | N | 89 | 16.6796 | 23 | 0.7252 | p = 0.828, consistent | 5 | 2 | 2 | 5 | 3 | 1 | 3 | 2 |
| NSM4408-3 | NO-GO | N | 21 | 21.2794 | 23 | 0.9252 | p = 0.556, consistent | 0 | 1 | 0 | 2 | 3 | 1 | 2 | 0 |
| IRU-4200-07 | NO-GO | N | 23 | 18.6629 | 23 | 0.8114 | p = 0.731, consistent | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 2 |
| ADP2015-12 | NO-GO | N | 55 | 26.3685 | 23 | 1.1465 | p = 0.277, consistent | 4 | 5 | 4 | 2 | 1 | 0 | 2 | 6 |
| WXR-880-4 | GO-IF | N | 30 | 20.5663 | 23 | 0.8942 | p = 0.608, consistent | 2 | 0 | 0 | 3 | 0 | 2 | 1 | 2 |
| TCS-9400-2 | GO-IF | N | 23 | 37.4059 | 23 | 1.6263 | p = 0.029, falling rate | 3 | 2 | 0 | 0 | 2 | 1 | 0 | 2 |
| RAX-550-3 | GO-IF | N | 24 | 29.6864 | 23 | 1.2907 | p = 0.147, consistent | 0 | 2 | 2 | 1 | 1 | 0 | 0 | 3 |
| BSV7716-2 | GO-IF | Y | 56 | 26.7529 | 22 | 1.216 | p = 0.214, consistent | 4 | 2 | 2 | 0 | 4 | 7 | 1 | 4 |
| FAV7730-1 | GO-IF | Y | 26 | 28.4217 | 22 | 1.2919 | p = 0.147, consistent | 2 | 2 | 2 | 2 | 0 | 3 | 0 | 1 |
| ASG4905-3 | GO-IF | Y | 43 | 12.6595 | 22 | 0.5754 | p = 0.951, consistent | 0 | 1 | 1 | 2 | 2 | 4 | 2 | 1 |
| AFC-4960-5 | GO-IF | N | 27 | 15.4455 | 23 | 0.6715 | p = 0.893, consistent | 1 | 0 | 1 | 1 | 1 | 1 | 2 | 2 |
| PSM-5270-1 | NO-GO | N | 19 | 17.8102 | 23 | 0.7744 | p = 0.772, consistent | 2 | 0 | 1 | 2 | 1 | 1 | 0 | 0 |
| FDC-7300-22 | NO-GO | N | 27 | 51.2216 | 23 | 2.227 | p = 0.001, clustered | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 0 |
| FMU7318-4 | NO-GO | N | 28 | 20.9587 | 23 | 0.9112 | p = 0.581, consistent | 1 | 1 | 0 | 1 | 3 | 3 | 1 | 1 |
| ATS8010-6 | NO-GO | N | 55 | 23.9598 | 23 | 1.0417 | p = 0.401, consistent | 3 | 1 | 5 | 4 | 1 | 4 | 4 | 1 |
| OVN2530-2 | GO | N | 63 | 16.4213 | 23 | 0.714 | p = 0.843, consistent | 2 | 2 | 3 | 0 | 1 | 2 | 2 | 3 |
| CFM2541-1 | GO | N | 170 | 20.4854 | 23 | 0.8907 | p = 0.610, consistent | 8 | 10 | 9 | 8 | 6 | 6 | 8 | 5 |
| LLB3340-2 | GO | N | 43 | 27.5092 | 23 | 1.1961 | p = 0.225, consistent | 1 | 2 | 2 | 1 | 6 | 2 | 3 | 2 |
| Pool |   |   | 1666 | 1022.16 | 1002 | 1.0201 |   | 80 | 56 | 65 | 64 | 82 | 88 | 76 | 70 |

… (more columns in the original file)

**Sheet: FADEC**

| FDC-7300-22, engine FADEC: what clustering does to its level |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Removals come in clusters: the monthly variance is 2.23 times the mean. The right-hand columns keep the same mean in repair but let units in repair vary that much (negative binomial). |   |   |   |   |   |   |
| Replay: for each of the 27 counted removals, how many units were already in repair on that day, from actual removal and receipt dates. It is one history, so treat it as a cross-check. |   |   |   |   |   |   |
| Level | Fill rate, Poisson | Fill rate, clustered | Shortage, Poisson | Shortage, clustered | Replay: removals covered, of 27 | Comment |
| 3 | 0.6302 | 0.6591 | 0.2777 | 0.5523 | 15 | Owned today |
| 4 | 0.8248 | 0.784 | 0.1025 | 0.3363 | 23 |   |
| 5 | 0.9305 | 0.8661 | 0.033 | 0.2024 | 25 | Proposed. Two bought, and two is all that is quoted. Below 90% once clustering is counted. |
| 6 | 0.9764 | 0.9183 | 0.0094 | 0.1207 | 26 | First level at 90% or better with clustering. Needs one more unit from another source. |
| 7 | 0.993 | 0.9507 | 0.0024 | 0.0715 | 27 | First level at 95% or better with clustering |
| 8 | 0.9982 | 0.9706 | 0.0005 | 0.042 | 27 |   |
| The rest of the plan does not change: the solver already buys both FADECs to reach the 90% floor, and clustering only makes them worth more. |   |   |   |   |   |   |
| Counting the clustering lifts the plan's weighted expected shortage by the amount below, all of it on this part. |   |   |   |   |   |   |
| 0.1695 |   |   |   |   |   |   |
| Counted removals |   |   |   |   |   |   |
| Date removed | Already in repair |   |   |   |   |   |
| 2024-03-18 | 0 |   |   |   |   |   |
| 2024-07-02 | 0 |   |   |   |   |   |
| 2024-07-13 | 1 |   |   |   |   |   |
| 2024-07-26 | 2 |   |   |   |   |   |
| 2024-08-02 | 3 |   |   |   |   |   |
| 2024-08-14 | 3 |   |   |   |   |   |
| 2024-08-29 | 4 |   |   |   |   |   |
| 2024-11-07 | 0 |   |   |   |   |   |
| 2024-11-15 | 1 |   |   |   |   |   |
| 2024-11-27 | 2 |   |   |   |   |   |
| 2024-11-28 | 3 |   |   |   |   |   |
| 2025-03-03 | 0 |   |   |   |   |   |
| 2025-03-07 | 1 |   |   |   |   |   |
| 2025-03-08 | 2 |   |   |   |   |   |
| 2025-03-21 | 3 |   |   |   |   |   |
| 2025-04-30 | 1 |   |   |   |   |   |
| 2025-05-15 | 2 |   |   |   |   |   |
| 2025-05-26 | 3 |   |   |   |   |   |
| 2025-05-30 | 3 |   |   |   |   |   |
| 2025-08-04 | 1 |   |   |   |   |   |
| 2025-08-04 | 2 |   |   |   |   |   |
| 2025-08-10 | 3 |   |   |   |   |   |
| 2025-08-22 | 3 |   |   |   |   |   |
| 2025-08-30 | 4 |   |   |   |   |   |
| 2025-09-01 | 5 |   |   |   |   |   |
| 2025-09-04 | 6 |   |   |   |   |   |
| 2025-12-31 | 0 |   |   |   |   |   |

**Sheet: Inputs**

| How demand, turn time, levels and limits were built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate = counted removals (UNS, SCH, CON) divided by unit hours (flight hours x QPA). HOT SEASON parts use June to August 2024 and 2025 only. Old dash numbers are combined with the current one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Turn time = average days from aircraft removal to receipt at PHX, over closed repair orders. Level today = on shelf + in repair - open shortage at February 28, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Obtainable level = level today plus quoted quantity, if the lead time from April 1 is 61 days or less (in stores by June 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Essentiality | Weight | HOT SEASON | QPA | Effect-ivity | Removals used | Unit hours used | Removals per 1,000 unit hours | Planned summer unit hours | Summer demand (units) | Repair orders closed | Mean turn time (days) | On shelf | In repair |
| 782140-5 | AIR CYCLE MACHINE | GO-IF | 0.3 | Y | 2 | ALL | 10 | 161192 | 0.062 | 86860 | 5.3886 | 32 | 44 | 1 | 1 |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | GO-IF | 0.3 | Y | 2 | ALL | 12 | 161192 | 0.0744 | 86860 | 6.4663 | 30 | 32.3333 | 0 | 1 |
| RF2208-1 | FAN, CABIN RECIRCULATION | GO-IF | 0.3 | Y | 2 | ALL | 15 | 161192 | 0.0931 | 86860 | 8.0829 | 36 | 28.3889 | 1 | 1 |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | GO-IF | 0.3 | N | 1 | ALL | 29 | 303398 | 0.0956 | 43430 | 4.1512 | 26 | 36.8462 | 0 | 3 |
| OFV6021-4 | VALVE, CABIN OUTFLOW | NO-GO | 1 | N | 1 | ALL | 16 | 303398 | 0.0527 | 43430 | 2.2903 | 14 | 36.0714 | 0 | 2 |
| SVO-3345-2 | SERVO, AUTOPILOT | GO-IF | 0.3 | N | 3 | ALL | 32 | 910195 | 0.0352 | 130290 | 4.5806 | 30 | 35.2333 | 0 | 2 |
| VHF-900-017 | TRANSCEIVER, VHF COMM | GO-IF | 0.3 | N | 3 | ALL | 60 | 910195 | 0.0659 | 130290 | 8.5887 | 59 | 23.1695 | 1 | 1 |
| ACP2650-3 | PANEL, AUDIO CONTROL | NO-GO | 1 | N | 3 | ALL | 46 | 910195 | 0.0505 | 130290 | 6.5847 | 44 | 26.7727 | 1 | 2 |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | GO-IF | 0.3 | Y | 2 | ALL | 13 | 161192 | 0.0806 | 86860 | 7.0052 | 27 | 48.4074 | 2 | 0 |
| GCU1172-6 | UNIT, GENERATOR CONTROL | GO-IF | 0.3 | N | 3 | ALL | 38 | 910195 | 0.0417 | 130290 | 5.4395 | 35 | 33.2 | 0 | 3 |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | NO-GO | 1 | Y | 2 | ALL | 44 | 161192 | 0.273 | 86860 | 23.7098 | 106 | 18.6981 | 3 | 2 |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | GO-IF | 0.3 | N | 3 | ALL | 19 | 910195 | 0.0209 | 130290 | 2.7198 | 18 | 35.8333 | 1 | 1 |
| FDC-5518-2 | CONTROL UNIT, FIRE DETECTION | NO-GO | 1 | N | 1 | ALL | 9 | 303398 | 0.0297 | 43430 | 1.2883 | 8 | 32 | 1 | 1 |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | NO-GO | 1 | N | 1 | ALL | 10 | 303398 | 0.033 | 43430 | 1.4315 | 9 | 56.1111 | 1 | 1 |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | NO-GO | 1 | N | 2 | ALL | 22 | 606796 | 0.0363 | 86860 | 3.1492 | 20 | 40.4 | 0 | 2 |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | NO-GO | 1 | N | 4 | ALL | 25 | 1,213,592.80 | 0.0206 | 173720 | 3.5786 | 23 | 54.6957 | 1 | 2 |
| RPC6410-2 | ACTUATOR, RUDDER PCU | NO-GO | 1 | N | 2 | ALL | 11 | 606796 | 0.0181 | 86860 | 1.5746 | 9 | 51.6667 | 1 | 2 |
| SPC6422-9 | ACTUATOR, SPOILER PCU | GO-IF | 0.3 | N | 10 | ALL | 48 | 3033982 | 0.0158 | 434300 | 6.871 | 43 | 46 | 0 | 5 |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | NO-GO | 1 | N | 1 | E175 | 15 | 235966 | 0.0636 | 37290 | 2.3705 | 13 | 34.7692 | 0 | 2 |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | NO-GO | 1 | N | 1 | E170 | 7 | 67432.2 | 0.1038 | 6140 | 0.6374 | 6 | 41.5 | 0 | 1 |
| FBP1940-2 | PUMP, FUEL BOOST AC | GO-IF | 0.3 | N | 2 | ALL | 30 | 606796 | 0.0494 | 86860 | 4.2944 | 29 | 30.8966 | 2 | 1 |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | GO-IF | 0.3 | Y | 3 | ALL | 13 | 241789 | 0.0538 | 130290 | 7.0052 | 41 | 37 | 3 | 1 |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | NO-GO | 1 | N | 2 | ALL | 48 | 606796 | 0.0791 | 86860 | 6.871 | 45 | 38.9333 | 1 | 3 |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | GO-IF | 0.3 | N | 2 | ALL | 23 | 606796 | 0.0379 | 86860 | 3.2923 | 22 | 30.2727 | 0 | 1 |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | NO-GO | 1 | Y | 5 | ALL | 22 | 402981 | 0.0546 | 217150 | 11.8549 | 56 | 31.8036 | 3 | 1 |
| BCU4470-6 | CONTROL UNIT, BRAKE | NO-GO | 1 | N | 2 | ALL | 21 | 606796 | 0.0346 | 86860 | 3.006 | 19 | 36 | 0 | 2 |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | GO-IF | 0.3 | N | 4 | ALL | 89 | 1,213,592.80 | 0.0733 | 173720 | 12.7399 | 87 | 22.5057 | 2 | 2 |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | NO-GO | 1 | N | 1 | ALL | 21 | 303398 | 0.0692 | 43430 | 3.006 | 18 | 42.5 | 0 | 3 |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | NO-GO | 1 | N | 2 | ALL | 23 | 606796 | 0.0379 | 86860 | 3.2923 | 22 | 44.7273 | 2 | 1 |
| ADP2015-12 | PROBE, AIR DATA SMART | NO-GO | 1 | N | 4 | ALL | 55 | 1,213,592.80 | 0.0453 | 173720 | 7.873 | 52 | 33.7885 | 1 | 3 |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | GO-IF | 0.3 | N | 1 | ALL | 30 | 303398 | 0.0989 | 43430 | 4.2944 | 30 | 33.5333 | 1 | 0 |
| TCS-9400-2 | PROCESSOR, TCAS | GO-IF | 0.3 | N | 1 | ALL | 23 | 303398 | 0.0758 | 43430 | 3.2923 | 23 | 33.0435 | 2 | 0 |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | GO-IF | 0.3 | N | 2 | ALL | 24 | 606796 | 0.0396 | 86860 | 3.4355 | 24 | 30.5417 | 1 | 0 |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | GO-IF | 0.3 | Y | 2 | ALL | 18 | 161192 | 0.1117 | 86860 | 9.6995 | 53 | 30.0943 | 0 | 3 |
| FAV7730-1 | VALVE, FAN AIR | GO-IF | 0.3 | Y | 2 | ALL | 7 | 161192 | 0.0434 | 86860 | 3.772 | 26 | 34.9231 | 1 | 0 |
| ASG4905-3 | STARTER-GENERATOR, APU | GO-IF | 0.3 | Y | 1 | ALL | 19 | 80596.2 | 0.2357 | 43430 | 10.2383 | 41 | 34.5366 | 1 | 2 |
| AFC-4960-5 | CONTROLLER, APU FADEC | GO-IF | 0.3 | N | 1 | ALL | 27 | 303398 | 0.089 | 43430 | 3.8649 | 26 | 40.5 | 1 | 1 |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | NO-GO | 1 | N | 2 | ALL | 19 | 606796 | 0.0313 | 86860 | 2.7198 | 19 | 27.1053 | 2 | 0 |
| FDC-7300-22 | FADEC, ENGINE | NO-GO | 1 | N | 2 | ALL | 27 | 606796 | 0.0445 | 86860 | 3.8649 | 27 | 51.7037 | 3 | 0 |
| FMU7318-4 | UNIT, FUEL METERING | NO-GO | 1 | N | 2 | ALL | 28 | 606796 | 0.0461 | 86860 | 4.0081 | 25 | 53.56 | 0 | 3 |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | NO-GO | 1 | N | 2 | ALL | 55 | 606796 | 0.0906 | 86860 | 7.873 | 50 | 35.72 | 0 | 5 |
| OVN2530-2 | OVEN, GALLEY | GO | 0.05 | N | 2 | E175 | 63 | 471932 | 0.1335 | 74580 | 9.956 | 60 | 25.3167 | 2 | 3 |
| CFM2541-1 | COFFEE MAKER, GALLEY | GO | 0.05 | N | 2 | ALL | 170 | 606796 | 0.2802 | 86860 | 24.3347 | 168 | 20.1369 | 5 | 2 |
| LLB3340-2 | BALLAST, LANDING LIGHT | GO | 0.05 | N | 2 | ALL | 43 | 606796 | 0.0709 | 86860 | 6.1552 | 43 | 20.6744 | 2 | 0 |
| Shaded: quoted lead time too long for June 1, so no purchase counts. Planned summer flying: E175 37,290 hours, E170 6,140 hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Turn times by season: removals made in June to August took +1.3% against the same part in other months, so the all-month average required by MPS-07 also fits the summer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## Summer\_2026\_rotables\_technical\_note.docx

[Open the file](output/Summer_2026_rotables_technical_note.docx) · Word document, 124 KB

**To:** Guadalupe Harris, VP Technical Operations; Natalie White, Manager, Rotable Planning  
**From:** Operations Analytics **Date:** March 18, 2026 **For:** capital committee, March 20, 2026

#### 1. What we propose

**Buy 79 units across 39 parts for \$2,399,500, with POs released April 1.** Priority-weighted expected shortage this summer falls from 8.79 to 1.36, a cut of 85%. All 20 NO-GO parts reach a 90% fill rate on the MPS-07 measure; 18 are below it today. No permitted set of purchases within \$2,400,000 does better. One caution: engine FADEC removals cluster, and its fill rate is likely nearer 87% than the 93% the measure gives (section 3).

**Table 1. Three ways to set the levels**

|                                           | **Today** | **95% rule (MPS-07)** | **Plan**        |
|-------------------------------------------|-----------|-----------------------|-----------------|
| Units bought                              | 0         | 132                   | **79**          |
| Cost at the quotes                        | \$0       | \$4,678,150           | **\$2,399,500** |
| Weighted expected shortage                | 8.79      | 0.26                  | **1.36**        |
| NO-GO, 20 parts (weight 1.00), unweighted | 4.91      | 0.18                  | **0.43**        |
| GO-IF, 21 parts (weight 0.30), unweighted | 12.84     | 0.28                  | **3.06**        |
| GO, 3 parts (weight 0.05), unweighted     | 0.66      | 0.05                  | **0.24**        |
| NO-GO parts below 90% fill rate           | 18        | 0                     | **0**           |
| Pool fill rate, weighted by demand        | 53.5%     | 96.9%                 | **87.5%**       |

Expected shortage is the mean number of demands waiting for a spare at any one time. The 95% rule would leave less of it, but costs \$4,678,150, and 10 of its 132 units cannot be in stores by June 1 as quoted.

**Where the money goes.** NO-GO parts take 39 units and \$1,462,090; GO-IF parts 37 units and \$925,930; GO parts 3 units and \$11,480. Bringing every NO-GO part to 90% costs \$1,414,160 by itself. The rest goes wherever it removes the most weighted shortage.

**What stays thin.** Three expensive GO-IF parts end near 50% fill: integrated drive generator (50%), air cycle machine (52%) and weather radar (54%). Expect dispatch under MEL relief on these. The APU FADEC stays at 49% because its quoted lead of 75 days misses June 1. The rudder PCU (84 days) misses too, but the three owned already give 94%.

#### 2. The model and why it suits this problem

For each part, units in repair X are Poisson with mean equal to daily demand times mean turn time, both as MPS-07 defines them. With level S, fill rate is P(X ≤ S − 1) and expected shortage is E\[(X − S)⁺\]. We choose all 44 levels at once:

*minimize Σ weightᵢ × E\[(Xᵢ − Sᵢ)⁺\] subject to Σ priceᵢ × (Sᵢ − ownedᵢ) ≤ \$2,400,000*

with every NO-GO fill rate at 90% or more, no level below what we own, whole units only, and no more than the quantity quoted for arrival by June 1. A dynamic programme over the budget finds the exact optimum. A separate integer programme gives the same shortage at every budget in section 5. A ranked list that stops at the budget ends slightly worse here (78 units, 1.362 against 1.357), and nothing in it would tell us so.

**Why it fits.** All spares sit in one pool at PHX and each removal sends one unit to repair. When removals arrive at random and repairs do not queue behind each other, the number in repair is Poisson whatever the spread of turn times (Palm’s theorem), so the mean is all we need. And the parts compete for one budget. The 95% rule ignores price and priority: it buys six integrated drive generators for \$555,000. The plan buys two and spends the difference where it counts for more.

**Assumptions**

- The removal rate per unit hour is steady over the 24-month window; for HOT SEASON parts, over the two summers in it.

- Turn times do not depend on how many units are in the shop. Units removed in summer took about 1% longer than in other months, so the all-month average fits.

- Levels owned are those of February 28. Spares already on order are not in the extracts and are not counted.

- Bought units arrive on the quoted date, fit for issue. Shortage and fill rate are averages over the summer, not forecasts for a given day.

#### 3. Do the removals support the Poisson assumption?

Yes, for the pool and for all but one part that matters. Poisson monthly counts have a variance equal to their mean. We tested each part’s 24 monthly counts, adjusted for flying hours and, for HOT SEASON parts, for the summer rate. At the 5% level, 42 of 44 parts are consistent with Poisson; chance alone would fail about two.

**Table 2. Variance-to-mean ratio of monthly removals (Poisson = 1)**

|                            | **Counted removals** | **Ratio**    | **P-value**  | **Reading**  |
|----------------------------|----------------------|--------------|--------------|--------------|
| All 44 parts               | 1,666                | 1.02         | 0.32         | Poisson      |
| 42 parts that pass         | 1,616                | 0.57 to 1.48 | 0.06 or more | Poisson      |
| TCAS processor, TCS-9400-2 | 23                   | 1.63         | 0.03         | Falling rate |
| Engine FADEC, FDC-7300-22  | 27                   | 2.23         | 0.001        | Clustered    |

**TCAS processor.** Removals fell from 18 in the first twelve months to 5 in the last twelve. That is a falling rate, not clustering. The plan buys none, and at the recent rate the two owned give a 91% fill rate. Its level stands.

**Engine FADEC.** Removals cluster: 21 of 27 fell in four bursts (July–August 2024, November 2024, March 2025, and August to early September 2025). Poisson therefore overstates its cover:

**Table 3. Engine FADEC: fill rate and shortage by level**

| **Level**    | **Fill rate, Poisson** | **Fill rate, clustered** | **Shortage, Poisson** | **Shortage, clustered** |
|--------------|------------------------|--------------------------|-----------------------|-------------------------|
| **5 (plan)** | **93.0%**              | **86.6%**                | **0.033**             | **0.202**               |
| 6            | 97.6%                  | 91.8%                    | 0.009                 | 0.121                   |
| 7            | 99.3%                  | 95.1%                    | 0.002                 | 0.071                   |

The clustered figures keep the mean and let units in repair vary by the same ratio as monthly removals (negative binomial). On that basis **the plan’s level of 5 misses the 90% floor**. It takes 6 to clear 90% and 7 to clear 95%. Only two units are quoted and the plan buys both, so 5 is the most we can reach; the rest of the plan does not change. Weighted shortage would be 1.53 rather than 1.36. As a cross-check, a level of 5 would have covered 25 of the 27 removals; both misses came in the first four days of September 2025.

#### 4. If turn times run 20% long

We kept the plan’s levels and lengthened every turn time by 20%. For comparison we also solved a hedged plan: the same budget, but with the NO-GO floor required at the longer turn times.

**Table 4. Levels held fixed, turn times 20% longer on every part**

|                          | **Weighted shortage, expected** | **Weighted shortage, 20% long** | **NO-GO parts below 90%, 20% long** |
|--------------------------|---------------------------------|---------------------------------|-------------------------------------|
| Today                    | 8.79                            | 13.81                           | 19                                  |
| **Plan**                 | **1.36**                        | **2.62**                        | **8**                               |
| Hedged plan, same budget | 1.76                            | 3.09                            | 1                                   |

Weighted shortage stays 81% below what today’s levels would give, but eight NO-GO parts slip below 90%: fuel metering unit (84.8%), engine-driven pump (85.9%), air data probe (86.2%), inertial reference unit (87.1%), cockpit display (87.5%), engine FADEC (87.7%), elevator PCU (88.4%), fire detection unit (89.8%). One more of each except the FADEC would restore 90%, for \$354,300 beyond this budget.

We do not recommend hedging within the \$2,400,000. The hedged plan holds the floor for every NO-GO part but the FADEC, but takes the money from GO-IF parts and leaves more weighted shortage in both cases. Watching turn times costs less. The fuel metering unit has the least room: it drops below 90% once its average passes 55.8 days, against 53.6 now.

#### 5. What other budgets would buy

**Figure 1. Lowest weighted expected shortage at each budget**

(picture: Line chart: lowest priority-weighted expected shortage falls from 3.62 at \$1.5M to 1.36 at \$2.4M and 0.45 at \$4.0M.)

Today’s levels stand at 8.79, off the top of the chart. Returns shrink steadily. The \$900,000 from \$1.5M to \$2.4M removes 2.26; the next \$600,000, to \$3.0M, removes 0.54; the last \$1.0M, to \$4.0M, removes 0.37. If more money appears, the first \$350,000 (to \$2.75M) is worth most, taking shortage to 1.00.

#### 6. What we need from you

- **Guadalupe:** take \$2,399,500 to the committee on March 20.

- **Natalie:** release the POs on April 1 from the buy list. The elevator PCU (due May 26) and flap power drive unit (due May 21) have the least slack before June 1.

- **Natalie:** look for a sixth engine FADEC, by loan, exchange or another supplier, for June 1. At the quoted price it would cost \$118,500 beyond this budget.

- **Natalie:** confirm that no spares have been ordered, received or lost since February 28, and track summer turn times on the eight parts in section 4.
