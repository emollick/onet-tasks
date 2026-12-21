"""
Replication script for WRI-TR-2026-19
Gift Cards at Mobile Blood Drives: Effects on Collections, Displacement and Cost
K. Crabtree, A. Delgado and E. Rose, December 2026

Starts from the data files as supplied and produces every number, table and
figure in the report. Follows the analysis plan WRI-PAP-2026-003; steps that
the plan did not include are marked "NOT IN PLAN".

Input files (all in one folder, unchanged)
    hosts.csv, drives.csv, nearby_sessions.csv, codebook_fieldlog_costs.xlsx

Run
    python WRI-TR-2026-19_replication.py --data inputs --out results

Output (in the --out folder)
    table_1.csv ... table_5.csv, table_A1.csv ... table_A3.csv
    figure_1.png, figure_2.png
    numbers_in_text.csv   every other number quoted in the report, with a label

Needs Python 3.10+, numpy, pandas, scipy, statsmodels, openpyxl, matplotlib.
Takes well under a minute. The bootstrap seed is fixed, so results repeat exactly.

Host and drive codes are never written to the output: the data use agreement
(DUA 25-118) does not allow results for a single host.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import patsy
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="inputs", help="folder with the four input files")
ap.add_argument("--out", default="results", help="folder for tables, figures, numbers")
args = ap.parse_args()
DATA, OUT = Path(args.data), Path(args.out)
OUT.mkdir(parents=True, exist_ok=True)

SEED = 20260930        # bootstrap seed
DRAWS = 1000           # bootstrap draws, set in the plan
ARMS = ["C", "G10", "G20"]
NUM = []               # numbers quoted in the text: (key, value, description)


def note(key, value, text):
    """Store a number that the report quotes outside the tables."""
    NUM.append((key, float(value), text))


# ---------------------------------------------------------------------------
# 1. Load the files and check that they hang together
# ---------------------------------------------------------------------------
hosts = pd.read_csv(DATA / "hosts.csv")
drives = pd.read_csv(DATA / "drives.csv", parse_dates=["drive_date"])
nearby = pd.read_csv(DATA / "nearby_sessions.csv", parse_dates=["session_date"])
book = DATA / "codebook_fieldlog_costs.xlsx"
log = pd.read_excel(book, sheet_name="Field log", header=2)
cost_sheet = pd.read_excel(book, sheet_name="Costs", header=2).set_index("Item")["Amount"]

FACE = {"G10": cost_sheet["$10 e-gift card, face value"],
        "G20": cost_sheet["$20 e-gift card, face value"]}
FEE = cost_sheet["Fulfillment fee"]
PROMO = cost_sheet["Promotion"]
VARCOST = cost_sheet["Variable cost of a unit collected by Cypress"]
PRICE = cost_sheet["Unit bought from another blood center"]

held = drives[drives.status == "HELD"]
assert hosts.host_id.is_unique and len(hosts) == 240
assert drives.drive_id.is_unique
assert (hosts.groupby(["stratum", "arm"]).size().unstack().nunique(axis=1) == 1).all()
assert (drives.merge(hosts, on="host_id").eval("arm_x == arm_y")).all()
assert (held.units == held.presented - held.deferred - held.qns).all()
assert nearby.drive_id.isin(held.drive_id).all()
assert not nearby.duplicated(["drive_id", "site_id", "session_date"]).any()

# ---------------------------------------------------------------------------
# 2. Analysis file: one row per held drive, in the arm the host was assigned
# ---------------------------------------------------------------------------
df = held.merge(hosts.drop(columns="arm"), on="host_id", validate="m:1")
df["g10"] = (df.arm == "G10").astype(float)
df["g20"] = (df.arm == "G20").astype(float)
df["month"] = df.drive_date.dt.month
df["deferral_pct"] = 100 * df.deferred / df.presented      # percentage points
df["log_base_units"] = np.log(df.base_units)

# Nearby units (outcome) and the 2025 average units of the same sessions
# (control). Both limits are inclusive; zero if there was no such session.
# The plan's definition is 5 miles and 7 days; the others are robustness checks.
ZONES = {"5mi7d": (5, 7), "3mi7d": (3, 7), "10mi7d": (10, 7), "5mi14d": (5, 14)}
for z, (miles, days) in ZONES.items():
    inside = nearby[(nearby.distance_mi <= miles) & (nearby.day_offset.abs() <= days)]
    g = inside.groupby("drive_id")
    df[f"near_{z}"] = df.drive_id.map(g.units_collected.sum()).fillna(0)
    df[f"xnear_{z}"] = df.drive_id.map(g.site_avg_units_2025.sum()).fillna(0)
    df[f"knear_{z}"] = df.drive_id.map(g.size()).fillna(0)

# Program cost at each held drive. Card spending at control drives is not
# counted (plan, section 5). A drive where no cards were put out costs nothing.
df["program_cost"] = np.where(
    df.arm == "C", 0.0,
    df.cards_issued * (df.arm.map(FACE).fillna(0) + FEE) + PROMO * (df.card_offered > 0))

# Drives where cards were not delivered as assigned. The log has one NO CARDS
# entry that covers "this or later drives for this host", so later drives of
# that host are added.
problem = set(log.loc[log.Code.isin(["CARDS SHORT", "CARDS IN ERROR"]), "Drive"])
for _, row in log[log.Code == "NO CARDS"].iterrows():
    later = held[(held.host_id == row.Host) & (held.drive_date >= row.Date)]
    assert (later.card_offered == 0).all()
    problem |= set(later.drive_id)
df["as_assigned"] = ~df.drive_id.isin(problem)


# ---------------------------------------------------------------------------
# 3. Estimation and formatting helpers
# ---------------------------------------------------------------------------
def fit(y, x=None, data=df, poisson=False):
    """The plan's equation: arms, baseline x, strata, months; SEs clustered by host.

    OLS uses the usual small-sample cluster correction and t(hosts - 1).
    """
    f = f"{y} ~ g10 + g20 + {x + ' + ' if x else ''}C(stratum) + C(month)"
    cluster = {"groups": pd.factorize(data.host_id)[0]}
    if poisson:
        m = smf.glm(f, data, family=sm.families.Poisson()).fit(
            cov_type="cluster", cov_kwds=cluster)
    else:
        m = smf.ols(f, data).fit(cov_type="cluster", cov_kwds=cluster, use_t=True)
    res = {"n": int(m.nobs), "hosts": data.host_id.nunique()}
    for name, test in [("g10", "g10 = 0"), ("g20", "g20 = 0"), ("step", "g20 - g10 = 0")]:
        t = m.t_test(test)
        lo, hi = np.ravel(t.conf_int())
        res[name] = dict(b=float(np.ravel(t.effect)[0]), se=float(np.ravel(t.sd)[0]),
                         p=float(np.ravel(t.pvalue)[0]), lo=float(lo), hi=float(hi))
    return res


def num(v, d=2):
    s = f"{v:,.{d}f}"
    return s.replace("-", "−") if float(s.replace(",", "")) != 0 else s.lstrip("-")


def pv(p):
    return "p < 0.001" if p < 0.0005 else f"p = {p:.3f}"


def usd(v):
    return ("−" if round(v) < 0 else "") + f"${abs(round(v)):,}"


def ci(lo, hi, d=2):
    return f"[{num(lo, d)}, {num(hi, d)}]"


def usd_ci(lo, hi):
    return f"[{usd(lo)}, {usd(hi)}]"


def save(name, rows, columns):
    t = pd.DataFrame(rows, columns=columns)
    t.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8-sig")
    print(f"\n{name}\n{t.to_string(index=False)}")


LABEL = {"g10": "$10 card", "g20": "$20 card", "step": "$20 minus $10"}

# ---------------------------------------------------------------------------
# 4. Table 1: sample flow and balance
# ---------------------------------------------------------------------------
by = lambda s: [int(s.get(a, 0)) for a in ARMS]
n_h = hosts.groupby("arm").size()
h_held = df.groupby("arm").host_id.nunique()
rows = [["Hosts randomized", *map(str, by(n_h)), ""],
        ["Hosts that held no drive", *map(str, by(n_h - h_held)), ""],
        ["Hosts analyzed", *map(str, by(h_held)), ""],
        ["Drives scheduled", *map(str, by(drives.groupby("arm").size())), ""],
        ["Drives cancelled", *map(str, by(drives[drives.status == "CANC"].groupby("arm").size())), ""],
        ["Drives held and analyzed", *map(str, by(df.groupby("arm").size())), ""],
        ["Drives with cards not as assigned", *map(str, by(df[~df.as_assigned].groupby("arm").size())), ""]]


def balance(var, data, cluster, label, d=1):
    """Arm means (SD) and a joint test of equal arms with strata controls."""
    kw = (dict(cov_type="cluster", cov_kwds={"groups": pd.factorize(data.host_id)[0]}, use_t=True)
          if cluster else dict(cov_type="HC1", use_t=True))
    d2 = data.assign(a10=(data.arm == "G10") * 1.0, a20=(data.arm == "G20") * 1.0)
    p = float(smf.ols(f"{var} ~ a10 + a20 + C(stratum)", d2).fit(**kw).f_test("a10 = 0, a20 = 0").pvalue)
    g = data.groupby("arm")[var]
    return [label, *[f"{num(g.mean()[a], d)} ({num(g.std()[a], d)})" for a in ARMS], f"{p:.2f}"]


rows += [balance("base_drives", hosts, False, "Drives held in 2025"),
         balance("base_units", hosts, False, "Units per drive, 2025"),
         balance("base_presented", hosts, False, "Donors presenting per drive, 2025"),
         balance("knear_5mi7d", df, True, "Nearby sessions per study drive"),
         balance("xnear_5mi7d", df, True, "Their 2025 average units, summed")]
save("table_1", rows, ["", "Control", "$10 card", "$20 card", "p (equal arms)"])

canc = drives[drives.status == "CANC"]
nohold = set(hosts.host_id) - set(df.host_id)
note("drives_scheduled", len(drives), "Study drives scheduled")
note("drives_held", len(df), "Study drives held")
note("hosts_analyzed", df.host_id.nunique(), "Hosts with at least one held drive")
note("drives_cancelled", len(canc), "Study drives cancelled")
note("cancelled_withdrawn_hosts", canc.host_id.isin(nohold).sum(), "Cancelled drives of the hosts that held none")
note("hosts_no_drive", len(nohold), "Hosts that held no drive")
note("drives_not_as_assigned", (~df.as_assigned).sum(), "Held drives with cards not as assigned")
note("drives_cards_short", (log.Code == "CARDS SHORT").sum(), "Drives where the crew ran out of cards")
short = df[df.drive_id.isin(log.loc[log.Code == "CARDS SHORT", "Drive"])]
for k, arm_ in (("g10", "G10"), ("g20", "G20")):
    sh = short[short.arm == arm_]
    note(f"owed_per_drive_{k}", (sh.presented - sh.cards_issued).sum() * (FACE[arm_] + FEE) / (df.arm == arm_).sum(),
         f"Cost per drive of the cards not given at those drives, {arm_}")
note("drives_card_arms", (df.arm != "C").sum(), "Held drives in the two card arms")
note("price", PRICE, "Price of a unit bought in")
note("varcost", VARCOST, "Variable cost of collecting a unit")
note("near_ratio_10mi", df.loc[df.arm == "C", "near_10mi7d"].mean() / df.loc[df.arm == "C", "near_5mi7d"].mean(),
     "Control mean of nearby units at 10 miles relative to 5 miles")
note("cards_owed", (short.presented - short.cards_issued).sum(), "Presenting donors without a card at those drives")
note("drives_no_nearby", (df.knear_5mi7d == 0).sum(), "Held drives with no session within 5 miles and 7 days")
gap = df.sort_values("drive_date").groupby("host_id").drive_date.diff().dt.days
note("min_gap_days", gap.min(), "Shortest gap between held drives of one host, days")
note("median_base_units", hosts.base_units.median(), "Median 2025 units per drive, 240 hosts")

# ---------------------------------------------------------------------------
# 5. Table 2: effects at the drive
# ---------------------------------------------------------------------------
units = fit("units", "base_units")
OUTCOMES = {"Units collected (primary)": ("units", units),
            "Donors presenting": ("presented", fit("presented", "base_presented")),
            "Deferral rate (pct. points)": ("deferral_pct", fit("deferral_pct", "base_units")),
            "First-time donors": ("first_time", fit("first_time", "base_units"))}

# Holm adjustment for the two primary tests
p_lo, p_hi = sorted([units["g10"]["p"], units["g20"]["p"]])
holm_lo = min(1, 2 * p_lo)
holm = {p_lo: holm_lo, p_hi: max(holm_lo, p_hi)}

rows = []
for k in ["g10", "g20", "step"]:
    r = [o[1][k] for o in OUTCOMES.values()]
    rows += [[LABEL[k], *[num(x["b"]) for x in r]],
             ["", *[f"({num(x['se'])})" for x in r]],
             ["", *[ci(x["lo"], x["hi"]) for x in r]],
             ["", *[pv(x["p"]) for x in r]]]
    if k != "step":
        rows += [["", "Holm " + pv(holm[units[k]["p"]]), "", "", ""]]
rows += [["Control mean", *[num(df.loc[df.arm == "C", v].mean()) for v, _ in OUTCOMES.values()]],
         ["Drives", *[str(m["n"]) for _, m in OUTCOMES.values()]],
         ["Hosts (clusters)", *[str(m["hosts"]) for _, m in OUTCOMES.values()]]]
save("table_2", rows, ["", *OUTCOMES])

for v, m in OUTCOMES.values():
    cm = df.loc[df.arm == "C", v].mean()
    note(f"{v}_control", cm, f"Control mean, {v}")
    for k in ["g10", "g20", "step"]:
        for s in ["b", "se", "p", "lo", "hi"]:
            note(f"{v}_{k}_{s}", m[k][s], f"{v}: {LABEL[k]}, {s}")
        note(f"{v}_{k}_pct", 100 * m[k]["b"] / cm, f"{v}: {LABEL[k]} as % of control mean")
note("holm_g10", holm[units["g10"]["p"]], "Holm p, $10")
note("holm_g20", holm[units["g20"]["p"]], "Holm p, $20")
note("power_mde_realized", (stats.norm.ppf(.975) + stats.norm.ppf(.8)) * units["g10"]["se"],
     "Detectable difference implied by the realized SE, 80% power")
for k in ("g10", "g20"):
    note(f"first_time_share_{k}", 100 * OUTCOMES["First-time donors"][1][k]["b"] / OUTCOMES["Donors presenting"][1][k]["b"],
         f"Extra first-time donors as % of extra donors presenting, {LABEL[k]}")

# ---------------------------------------------------------------------------
# 6. Nearby units, and the bootstrap for net effects and cost ratios
#    Hosts (with all their drives) are resampled with replacement within arm;
#    both regressions and the program cost are recomputed in every draw.
# ---------------------------------------------------------------------------
near = {z: fit(f"near_{z}", f"xnear_{z}") for z in ZONES}
host_no, host_codes = pd.factorize(df.host_id)
host_arm = df.drop_duplicates("host_id").set_index("host_id").arm.loc[host_codes].to_numpy()
n_host = len(host_codes)


def host_crossproducts(y, x):
    """X'X and X'y by host. Drawing a host k times is the same as weight k."""
    X = patsy.dmatrix(f"g10 + g20 + {x} + C(stratum) + C(month)", df)
    pos = [X.design_info.column_names.index(c) for c in ("g10", "g20")]
    X = np.asarray(X)
    xx, xy = np.zeros((n_host, X.shape[1], X.shape[1])), np.zeros((n_host, X.shape[1]))
    np.add.at(xx, host_no, X[:, :, None] * X[:, None, :])
    np.add.at(xy, host_no, X * df[y].to_numpy()[:, None])
    return xx, xy, pos


CP = {"units": host_crossproducts("units", "base_units"),
      **{z: host_crossproducts(f"near_{z}", f"xnear_{z}") for z in ZONES}}
cost_by_host = np.bincount(host_no, df.program_cost)
drives_by_host = np.bincount(host_no).astype(float)


def estimates(w):
    """Effects on units and nearby units and cost per drive, for host weights w."""
    out = {}
    for k, (xx, xy, pos) in CP.items():
        out[k] = np.linalg.solve(np.tensordot(w, xx, 1), w @ xy)[pos]
    out["cost"] = np.array([(w * cost_by_host)[host_arm == a].sum() /
                            (w * drives_by_host)[host_arm == a].sum() for a in ("G10", "G20")])
    return {k: np.append(v, v[1] - v[0]) for k, v in out.items()}      # $10, $20, step


point = estimates(np.ones(n_host))
assert np.allclose(point["units"][:2], [units["g10"]["b"], units["g20"]["b"]])
assert np.allclose(point["5mi7d"][:2], [near["5mi7d"][k]["b"] for k in ("g10", "g20")])

rng = np.random.default_rng(SEED)
draws = []
for _ in range(DRAWS):
    w = np.zeros(n_host)
    for a in ARMS:
        idx = np.flatnonzero(host_arm == a)
        w += np.bincount(rng.choice(idx, len(idx)), minlength=n_host)
    draws.append(estimates(w))
boot = {k: np.array([d[k] for d in draws]) for k in point}              # draws x 3
pct = lambda v: np.percentile(v, [2.5, 97.5])
KEYS = ["g10", "g20", "step"]

# ---- Table 3
net_pt = point["units"] + point["5mi7d"]
net_bt = boot["units"] + boot["5mi7d"]
rows = []
for j, k in enumerate(KEYS):
    u, v = units[k], near["5mi7d"][k]
    rows += [[LABEL[k], num(u["b"]), num(v["b"]), num(net_pt[j])],
             ["", f"({num(u['se'])})", f"({num(v['se'])})", f"({num(net_bt[:, j].std(ddof=1))})"],
             ["", ci(u["lo"], u["hi"]), ci(v["lo"], v["hi"]), ci(*pct(net_bt[:, j]))],
             ["", pv(u["p"]), pv(v["p"]), ""]]
    for s in ["b", "se", "p", "lo", "hi"]:
        note(f"near_{k}_{s}", v[s], f"Nearby units: {LABEL[k]}, {s}")
    note(f"net_{k}", net_pt[j], f"Net effect: {LABEL[k]}")
    note(f"net_{k}_lo", pct(net_bt[:, j])[0], f"Net effect: {LABEL[k]}, lower limit")
    note(f"net_{k}_hi", pct(net_bt[:, j])[1], f"Net effect: {LABEL[k]}, upper limit")
    note(f"displaced_{k}", -100 * v["b"] / u["b"], f"Nearby loss as % of the gain at the drive: {LABEL[k]}")
note("power_mde_net", (stats.norm.ppf(.975) + stats.norm.ppf(.8)) * net_bt[:, 0].std(ddof=1),
     "Detectable net effect implied by the bootstrap SE, 80% power")
rows += [["Control mean", num(df.loc[df.arm == "C", "units"].mean()),
          num(df.loc[df.arm == "C", "near_5mi7d"].mean()), ""],
         ["Drives", *[str(len(df))] * 3], ["Hosts (clusters)", *[str(n_host)] * 3]]
save("table_3", rows, ["", "Units at the drive", "Nearby units", "Net effect"])

# ---- Cost ratios
ratio = {"gross": point["cost"] / point["units"], "net": point["cost"] / net_pt}
ratio_bt = {"gross": boot["cost"] / boot["units"], "net": boot["cost"] / net_bt}
den_bt = {"gross": boot["units"], "net": net_bt}
# An interval is called uninformative when 2.5% or more of the draws have a
# denominator at or below zero: a tail of the interval is then made of ratios
# whose sign has flipped.
informative = {b: [(den_bt[b][:, j] <= 0).mean() < 0.025 for j in range(3)] for b in ratio}

# NOT IN PLAN: all-in cost = incentive cost per additional unit + variable cost
# of collecting a unit. On the net measure Cypress pays VARCOST for each extra
# unit at the drive and saves it on each unit not drawn nearby, so the cost per
# net unit is (cost + VARCOST * net) / net = cost / net + VARCOST.
allin = {b: ratio[b] + VARCOST for b in ratio}

# NOT IN PLAN: the same comparison without a ratio. Cost per drive of the net
# units less the cost of buying the same number at PRICE. Negative = cheaper.
gap_pt = point["cost"] + (VARCOST - PRICE) * net_pt
gap_bt = boot["cost"] + (VARCOST - PRICE) * net_bt

# ---- Table 5
cards = df.groupby("arm").cards_issued.mean()
cards3 = [cards.G10, cards.G20, cards.G20 - cards.G10]
percard = [FACE["G10"] + FEE, FACE["G20"] + FEE]
promo = [PROMO * (df[df.arm == a].card_offered > 0).mean() for a in ("G10", "G20")]


def ratio_cells(b, j, add=0):
    """Point estimate and interval as they appear in Table 5."""
    if not (den_pt := point["units"] if b == "gross" else net_pt)[j] > 0:
        return "No net gain", "–"
    r = usd(ratio[b][j] + add)
    return (r, usd_ci(*(pct(ratio_bt[b][:, j]) + add)) if informative[b][j] else "Uninformative")


rows = [["Cards issued per drive", *[num(c, 1) for c in cards3]],
        ["Cost per card (face value plus fee)", *[f"${c:.2f}" for c in percard], f"${percard[1] - percard[0]:.2f}"],
        ["Promotion per drive", *[f"${c:.2f}" for c in promo], f"${promo[1] - promo[0]:.2f}"],
        ["Program cost per drive", *[usd(c) for c in point["cost"]]]]
for b, lab in [("gross", "Gross"), ("net", "Net")]:
    e = point["units"] if b == "gross" else net_pt
    rows += [[f"{lab} additional units per drive", *[num(v) for v in e]]]
    c = [ratio_cells(b, j) for j in range(3)]
    rows += [[f"Incentive cost per additional unit, {lab.lower()}", *[x[0] for x in c]], ["", *[x[1] for x in c]]]
rows += [["Variable cost of collecting a unit", *[usd(VARCOST)] * 3]]
for b in ("gross", "net"):
    c = [ratio_cells(b, j, VARCOST) for j in range(3)]
    rows += [[f"All-in cost per additional unit, {b}", *[x[0] for x in c]], ["", *[x[1] for x in c]]]
rows += [["Price of a unit bought in", *[usd(PRICE)] * 3],
         ["Net units: all-in cost less purchase cost, per drive", *[usd(v) for v in gap_pt]],
         ["", *[usd_ci(*pct(gap_bt[:, j])) for j in range(3)]]]
save("table_5", rows, ["", "$10 card", "$20 card", "Step from $10 to $20"])

for j, k in enumerate(KEYS):
    note(f"cost_{k}", point["cost"][j], f"Program cost per drive: {LABEL[k]}")
    note(f"gap_{k}", gap_pt[j], f"All-in less purchase cost per drive, net units: {LABEL[k]}")
    note(f"gap_{k}_lo", pct(gap_bt[:, j])[0], "  lower limit")
    note(f"gap_{k}_hi", pct(gap_bt[:, j])[1], "  upper limit")
    for b in ratio:
        lo, hi = pct(ratio_bt[b][:, j])
        note(f"ratio_{b}_{k}", ratio[b][j], f"Incentive cost per additional unit, {b}: {LABEL[k]}")
        note(f"ratio_{b}_{k}_lo", lo, "  lower limit")
        note(f"ratio_{b}_{k}_hi", hi, "  upper limit")
        note(f"allin_{b}_{k}", allin[b][j], f"All-in cost per additional unit, {b}: {LABEL[k]}")
        note(f"allin_{b}_{k}_lo", lo + VARCOST, "  lower limit")
        note(f"allin_{b}_{k}_hi", hi + VARCOST, "  upper limit")

# Who gets the cards (used in section 6 of the report)
pres = OUTCOMES["Donors presenting"][1]
for j, (k, a) in enumerate([("g10", "G10"), ("g20", "G20")]):
    mean_p = df.loc[df.arm == a, "presented"].mean()
    note(f"cards_{k}", cards[a], f"Cards issued per drive, {LABEL[k]}")
    note(f"cards_total_{k}", df.loc[df.arm == a, "cards_issued"].sum(), f"Cards issued in all, {LABEL[k]}")
    note(f"presented_mean_{k}", mean_p, f"Donors presenting per drive, {LABEL[k]}")
    note(f"others_{k}", mean_p - pres[k]["b"], f"Of those, would have come without the card, {LABEL[k]}")
    note(f"one_in_{k}", mean_p / pres[k]["b"], f"One presenting donor in ... is additional, {LABEL[k]}")
    note(f"cards_per_unit_gross_{k}", cards[a] / units[k]["b"], f"Cards per additional unit at the drive, {LABEL[k]}")
    note(f"cards_per_unit_net_{k}", cards[a] / net_pt[j], f"Cards per net additional unit, {LABEL[k]}")
note("step_same_cards", cards.G10 * (FACE["G20"] - FACE["G10"]), "Step: extra $10 on the cards already issued at $10")
note("step_more_cards", (cards.G20 - cards.G10) * percard[1], "Step: extra cards at $20.95")

# ---------------------------------------------------------------------------
# 7. Table 4: subgroup (exploratory) and robustness checks for units
# ---------------------------------------------------------------------------
med = hosts.base_units.median()
above, below = df[df.base_units > med], df[df.base_units < med]
spec = [("Main estimate", units),
        ("Hosts above the 2025 median", fit("units", "base_units", above)),
        ("Hosts below the 2025 median", fit("units", "base_units", below)),
        ("No baseline control", fit("units")),
        ("Cards delivered as assigned only", fit("units", "base_units", df[df.as_assigned])),
        ("Poisson (log points)", fit("units", "log_base_units", poisson=True))]
rows = []
for lab, m in spec:
    d = 3 if "Poisson" in lab else 2
    rows += [[lab, *[num(m[k]["b"], d) for k in KEYS], str(m["n"]), str(m["hosts"])],
             ["", *[f"({num(m[k]['se'], d)})" for k in KEYS], "", ""],
             ["", *[pv(m[k]["p"]) for k in KEYS], "", ""]]
save("table_4", rows, ["", "$10 card", "$20 card", "$20 minus $10", "Drives", "Hosts"])
for tag, m in [("above", spec[1][1]), ("below", spec[2][1]), ("nobase", spec[3][1]), ("asassigned", spec[4][1])]:
    for k in KEYS:
        note(f"{tag}_{k}", m[k]["b"], f"Units, {tag}: {LABEL[k]}")
        note(f"{tag}_{k}_se", m[k]["se"], "  standard error")
        note(f"{tag}_{k}_p", m[k]["p"], "  p-value")
for k in ("g10", "g20"):
    note(f"poisson_pct_{k}", 100 * (np.exp(spec[5][1][k]["b"]) - 1), f"Poisson, % change, {LABEL[k]}")
    diff = spec[1][1][k]["b"] - spec[2][1][k]["b"]             # the two groups share no hosts
    se = np.hypot(spec[1][1][k]["se"], spec[2][1][k]["se"])
    note(f"subgroup_gap_{k}", diff, f"Above minus below median, {LABEL[k]}")
    note(f"subgroup_gap_{k}_se", se, "  standard error")
    note(f"subgroup_gap_{k}_p", 2 * stats.norm.sf(abs(diff / se)), "  p-value")
for tag, g in [("above", above), ("below", below)]:
    note(f"{tag}_control", g[g.arm == "C"].units.mean(), f"Control mean units, {tag} median")

# ---------------------------------------------------------------------------
# 8. Appendix tables
# ---------------------------------------------------------------------------
# A2. Other radii and windows. The nearby effects are in the plan; carrying
# them through to net effects and costs is NOT IN PLAN.
ZLAB = {"5mi7d": "5 miles, 7 days (plan)", "3mi7d": "3 miles, 7 days",
        "10mi7d": "10 miles, 7 days", "5mi14d": "5 miles, 14 days"}
rows = []
for z in ZONES:
    npt, nbt = point["units"] + point[z], boot["units"] + boot[z]
    r = [near[z][k] for k in ("g10", "g20")]
    a = point["cost"] / npt + VARCOST
    rows += [[ZLAB[z], *[num(x["b"]) for x in r], *[num(v) for v in npt[:2]], *[usd(v) for v in a[:2]]],
             ["", *[f"({num(x['se'])})" for x in r], *[ci(*pct(nbt[:, j])) for j in (0, 1)], "", ""],
             ["", *[pv(x["p"]) for x in r], "", "", "", ""]]
    for j, k in enumerate(KEYS):
        note(f"net_{z}_{k}", npt[j], f"Net effect at {ZLAB[z]}: {LABEL[k]}")
        note(f"net_{z}_{k}_lo", pct(nbt[:, j])[0], "  lower limit")
        note(f"net_{z}_{k}_hi", pct(nbt[:, j])[1], "  upper limit")
        note(f"near_{z}_{k}", near[z][k]["b"], f"Nearby units at {ZLAB[z]}: {LABEL[k]}")
        note(f"near_{z}_{k}_p", near[z][k]["p"], "  p-value")
        note(f"allin_{z}_{k}", a[j], f"All-in cost per net unit at {ZLAB[z]}: {LABEL[k]}")
        gz = boot["cost"][:, j] + (VARCOST - PRICE) * nbt[:, j]
        note(f"gap_{z}_{k}", point["cost"][j] + (VARCOST - PRICE) * npt[j],
             f"All-in less purchase cost per drive at {ZLAB[z]}: {LABEL[k]}")
        note(f"gap_{z}_{k}_lo", pct(gz)[0], "  lower limit")
        note(f"gap_{z}_{k}_hi", pct(gz)[1], "  upper limit")
save("table_A2", rows, ["", "Nearby units, $10", "Nearby units, $20", "Net effect, $10", "Net effect, $20",
                        "All-in net cost, $10", "All-in net cost, $20"])

# A1. How the cost ratios behave in the bootstrap. The last column is NOT IN
# PLAN: it ranks draws with no gain as unlimited cost, not as negative cost.
rows = []
for b in ("gross", "net"):
    for j, k in enumerate(KEYS):
        den, rat = den_bt[b][:, j], ratio_bt[b][:, j]
        lo, hi = np.quantile(np.where(den > 0, rat, np.inf), [.025, .975], method="inverted_cdf")
        step_lab = {"g10": "$10 card", "g20": "$20 card", "step": "step from $10 to $20"}[k]
        rows += [[f"{b.capitalize()}, {step_lab}", usd(ratio[b][j]) if ratio[b][j] > 0 else "No net gain",
                  usd_ci(*pct(rat)), f"{100 * (den <= 0).mean():.1f}%",
                  f"{usd(lo) if np.isfinite(lo) else 'No limit'} to {usd(hi) if np.isfinite(hi) else 'no limit'}"]]
        note(f"share_nonpos_{b}_{k}", 100 * (den <= 0).mean(), f"% of draws with no gain, {b}, {LABEL[k]}")
        note(f"reranked_{b}_{k}_lo", lo if np.isfinite(lo) else np.nan, "Lower limit, no-gain draws as unlimited cost")
save("table_A1", rows, ["Incentive cost per additional unit", "Estimate", "Percentile interval",
                        "Draws with no gain", "Interval, no gain = unlimited cost"])

# A3. NOT IN PLAN: did staffing and bookings differ by arm?
rows = []
for lab, v in [("Donor beds staffed", "beds"), ("Appointments booked", "appts"), ("Scheduled hours", "hours_open")]:
    m = fit(v, "base_units")
    rows += [[lab, num(df[df.arm == "C"][v].mean()), *[num(m[k]["b"]) for k in KEYS]],
             ["", "", *[f"({num(m[k]['se'])})" for k in KEYS]],
             ["", "", *[pv(m[k]["p"]) for k in KEYS]]]
    for k in KEYS:
        note(f"{v}_{k}", m[k]["b"], f"{lab}: {LABEL[k]}")
        note(f"{v}_{k}_p", m[k]["p"], "  p-value")
    note(f"{v}_control", df[df.arm == "C"][v].mean(), f"{lab}: control mean")
    if v == "beds":
        for j, k in enumerate(("g10", "g20")):
            note(f"bed100_{k}", 100 * m[k]["b"] / net_pt[j], f"$ per net unit added if an extra bed costs $100, {LABEL[k]}")
        note("bed_breakeven_g10", (PRICE - allin["net"][0]) * net_pt[0] / m["g10"]["b"],
             "Cost of an extra bed at which the $10 all-in net cost equals the purchase price")
save("table_A3", rows, ["", "Control mean", "$10 card", "$20 card", "$20 minus $10"])

# NOT IN PLAN: sessions near more than one study drive, and a re-randomization
# test for nearby units that allows for it. Arms are reshuffled across hosts
# within strata (2,000 times) and the plan's regression is refitted.
inside = nearby[(nearby.distance_mi <= 5) & (nearby.day_offset.abs() <= 7)].merge(df[["drive_id", "arm"]], on="drive_id")
g = inside.groupby(["site_id", "session_date"])
note("sessions_near", g.ngroups, "Distinct sessions within 5 miles and 7 days of a study drive")
note("sessions_shared", 100 * (g.size() > 1).mean(), "% of them near more than one study drive")
note("sessions_shared_arms", 100 * (g.arm.nunique() > 1).mean(), "% of them near drives from different arms")
W = np.asarray(patsy.dmatrix("xnear_5mi7d + C(stratum) + C(month)", df))
resid = lambda v: v - W @ np.linalg.lstsq(W, v, rcond=None)[0]
y_res = resid(df.near_5mi7d.to_numpy())
pos = pd.Series(range(len(hosts)), index=hosts.host_id).loc[df.host_id].to_numpy()
cells = [np.flatnonzero(hosts.stratum == s) for s in hosts.stratum.unique()]
rng2 = np.random.default_rng(SEED + 1)


def arm_effects(arm):
    D = resid(np.column_stack([arm[pos] == "G10", arm[pos] == "G20"]).astype(float))
    b = np.linalg.lstsq(D, y_res, rcond=None)[0]
    return np.append(b, b[1] - b[0])


actual = hosts.arm.to_numpy()
obs = arm_effects(actual)
assert np.allclose(obs, point["5mi7d"])
sim = []
for _ in range(2000):
    shuffled = actual.copy()
    for c in cells:
        shuffled[c] = rng2.permutation(actual[c])
    sim.append(arm_effects(shuffled))
for j, k in enumerate(KEYS):
    p = (1 + (np.abs(np.array(sim)[:, j]) >= abs(obs[j])).sum()) / 2001
    note(f"ri_near_{k}_p", p, f"Nearby units, re-randomization p-value: {LABEL[k]}")

# ---------------------------------------------------------------------------
# 9. Figures
# ---------------------------------------------------------------------------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})
BLUE, ORANGE, GREY = "#1F4E79", "#C55A11", "#7F7F7F"

# Figure 1: gain at the drive, change nearby, net effect
fig, ax = plt.subplots(figsize=(6.5, 3.3))
for j, (col, lab, dx) in enumerate([(BLUE, "$10 card", -.13), (ORANGE, "$20 card", .13)]):
    k = KEYS[j]
    est = [(units[k]["b"], units[k]["lo"], units[k]["hi"]),
           (near["5mi7d"][k]["b"], near["5mi7d"][k]["lo"], near["5mi7d"][k]["hi"]),
           (net_pt[j], *pct(net_bt[:, j]))]
    for i, (b, lo, hi) in enumerate(est):
        ax.errorbar(i + dx, b, yerr=[[b - lo], [hi - b]], fmt="o" if j == 0 else "s", color=col,
                    capsize=3, ms=6, lw=1.6, label=lab.replace("$", r"\$") if i == 0 else None)
        ax.annotate(num(b, 1), (i + dx, b), xytext=(7, -3), textcoords="offset points", color=col)
ax.axhline(0, color="black", lw=.8)
ax.set_xticks(range(3), ["Units at the drive", "Units at nearby sessions", "Net effect"])
ax.set_xlim(-.5, 2.5)
ax.set_ylabel("Units per drive, relative to control")
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig(OUT / "figure_1.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# Figure 2: what makes up the cost of a net additional unit
fig, ax = plt.subplots(figsize=(6.5, 3.6))
lay = [("#C9C9C9", "Collecting the unit"),
       (BLUE, "Cards and promotion, per unit gained at the drive"),
       (ORANGE, "Added once units lost nearby are counted")]
ax.axvline(PRICE, ymax=.9, color="black", ls="--", lw=1.2, zorder=0)
ax.text(PRICE, 1.62, f"Unit bought in: \\${PRICE:.0f}", ha="center", va="bottom", fontsize=8.5)
for j, yb in enumerate([1, 0]):
    vals = [VARCOST, ratio["gross"][j], ratio["net"][j] - ratio["gross"][j]]
    left = 0
    for (col, lab), v in zip(lay, vals):
        ax.barh(yb, v, left=left, color=col, height=.42, label=lab if j == 0 else None)
        wide = v > 60
        ax.text(left + v / 2, yb if wide else yb + .23, f"\\${v:.0f}", ha="center",
                va="center" if wide else "bottom", fontsize=8.5,
                color="white" if wide and col != "#C9C9C9" else "black")
        left += v
    ax.text(max(left, PRICE) + 12, yb, f"Total \\${left:.0f}", va="center", fontweight="bold")
    if informative["net"][j]:
        lo, hi = pct(ratio_bt["net"][:, j]) + VARCOST
        ax.plot([lo, hi], [yb - .34] * 2, color="black", lw=1.2, marker="|", ms=7)
        ax.text(hi, yb - .30, f"95% interval of the total, \\${lo:.0f} to \\${hi:.0f}",
                ha="right", va="bottom", fontsize=8)
    else:
        ax.text(left + 152, yb, "(95% interval uninformative)", va="center", fontsize=8)
ax.set_yticks([1, 0], [r"\$10 card", r"\$20 card"])
ax.set_ylim(-.4, 1.75)
ax.set_xlim(0, 1000)
ax.set_xlabel("Dollars per net additional unit")
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, -.2), ncol=1, fontsize=8)
fig.tight_layout()
fig.savefig(OUT / "figure_2.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------------------
# 10. Numbers quoted in the text
# ---------------------------------------------------------------------------
t = pd.DataFrame(NUM, columns=["key", "value", "description"])
t.to_csv(OUT / "numbers_in_text.csv", index=False)
print("\nnumbers_in_text\n" + t.to_string(index=False))
