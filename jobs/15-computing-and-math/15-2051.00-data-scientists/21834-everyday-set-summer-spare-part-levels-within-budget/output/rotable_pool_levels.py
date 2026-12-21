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
