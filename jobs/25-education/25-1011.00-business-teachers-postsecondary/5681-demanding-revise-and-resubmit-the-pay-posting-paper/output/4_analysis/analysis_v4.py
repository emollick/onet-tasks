# analysis_v4.py
# Pay posting paper, UMJER-2026-014, revision. Replaces analysis_v3.py.
#
# HOW TO RUN
#   python analysis_v4.py DATA_FOLDER OUTPUT_FOLDER
#   DATA_FOLDER holds postings_2024_2025.csv, employers.xlsx, followup_starting_pay.csv
#   Needs numpy, pandas, scipy, matplotlib, openpyxl. Takes about two minutes.
#
# WHAT IT WRITES
#   analysis_v4_log.txt            every number in the article, supplement and response
#   analysis_v4_log_INTERNAL.txt   checks for staff only. Holds figures that the undertaking to
#                                  employers does NOT let us release. Never send it out.
#   figure1.png, figureS1.png
#
# WHAT CHANGED FROM v3
#   1. "Site estimate" pay is written by ValleyJobs, not the employer. v3 counted it as pay shown
#      and averaged it into advertised pay. Only "Listed by employer" counts now.
#   2. North Dakota postings by the 14 covered employers with sites in both states are out of the
#      comparison group: those employers began to show pay on both sides.
#   3. Six-digit occupations. Two-digit results are still printed (section 8).
#   4. Standard errors are clustered by employer, t distribution with (employers - 1) df.
#   5. Main weighting gives each employer, on each side in each year, the same total weight.
#      Posting weights are printed too, for outcomes taken from public advertisements.
#   6. Starting pay from the follow-up calls is the main pay outcome. Calls were made whether or
#      not the ad showed pay, so this outcome does not change when more ads show pay.
#
# THE UNDERTAKING (version 2)
#   cleared() is called before any number that uses the calls is printed to the open log. It stops
#   the program unless every group in every period has at least 10 employers and no employer has
#   more than 25 percent of the weight. It cannot check clause 3 (two figures that together give
#   away one employer) or clause 4 (what we say in words). Those need a person.
import sys
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA, OUT = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
LOG, INT = open(OUT + "analysis_v4_log.txt", "w"), open(OUT + "analysis_v4_log_INTERNAL.txt", "w")


def say(*a): print(*a, file=LOG)
def internal(*a): print(*a, file=INT)


# ------------------------------------------------------------------ data
post = pd.read_csv(DATA + "postings_2024_2025.csv", parse_dates=["posted_date", "closed_date"])
emp = pd.read_excel(DATA + "employers.xlsx")
fu = pd.read_csv(DATA + "followup_starting_pay.csv", parse_dates=["call_date"])
d = post.merge(emp[["employer_id", "sector", "employees_mn", "employees_nd"]], on="employer_id",
               how="left", validate="m:1").merge(fu, on="posting_id", how="left", validate="1:1")
assert len(d) == len(post) and d.sector.notna().all() and d.outcome.notna().all()

d["mn"] = (d.worksite_state == "MN").astype(int)
d["after"] = (d.posted_date >= "2025-01-01").astype(int)
d["quarter"] = d.posted_date.dt.to_period("Q").astype(str)
d["soc2"] = d.soc_code.str[:2]
d["covered"] = ((d.employees_mn >= 30) & (d.mn == 1)).astype(int)
sides = d.groupby("employer_id").mn.nunique()
d["both"] = d.employer_id.map(sides).eq(2)
d["cross"] = d.both & (d.employees_mn >= 30)          # the 14 covered employers on both sides
d["did"] = d.mn * d.after

hrs = np.where(d.pay_unit == "year", 2080, 1)
d["mid_any"] = d[["pay_low", "pay_high"]].mean(axis=1) / hrs
own = d.pay_label.eq("Listed by employer")
d["shows_any"] = d.pay_low.notna().astype(float)      # the v3 definition
d["shows"] = own.astype(float)                        # pay given by the employer
d["adv"] = d.mid_any.where(own)
d["ladv"], d["ladv_any"] = np.log(d.adv), np.log(d.mid_any)
d["start"] = d.start_pay / np.where(d.start_pay_unit == "year", 2080, 1)
d["lstart"] = np.log(d.start)
d["width"] = (d.pay_high / d.pay_low - 1).where(own)  # top of range over bottom, less 1
d["days"] = (d.closed_date - d.posted_date).dt.days

v3 = d[(d.covered == 1) | (d.mn == 0)].copy()         # sample as submitted
main = v3[(v3.mn == 1) | ~v3.cross].copy()            # sample in the revision
cross = v3[v3.cross].copy()
cross["emp_q"] = cross.employer_id + cross.quarter
cross["emp_y"] = cross.employer_id + cross.after.astype(str)
small = d[((d.mn == 1) & (d.covered == 0)) | ((d.mn == 0) & ~d.cross)].copy()
within = d[d.mn == 1].copy()
within["did"] = within.covered * within.after
nd = d[d.mn == 0].copy()
nd["did"] = nd.cross * nd.after
BIG = v3[v3.mn == 1].employer_id.value_counts().index[0]   # most covered postings

# ------------------------------------------------------------------ tools
FE = ["employer_id", "soc_code", "quarter"]


def even(x, y, side="mn"):
    """each employer x side x year has total weight 1, over records with the outcome"""
    return 1 / x.groupby(["employer_id", side, "after"])[y].transform("size")


def fit(y, x, xs=("did",), fe=FE, w="even", side="mn", keep=False):
    """weighted least squares, effects absorbed, errors clustered by employer"""
    xs = list(xs)
    x = x[x[[y] + xs].notna().all(axis=1)]
    W = even(x, y, side).values if w == "even" else np.ones(len(x))
    r = np.sqrt(W)[:, None]
    Z = np.hstack([pd.get_dummies(x[c].astype(str), drop_first=i > 0).values.astype(float)
                   for i, c in enumerate(fe)]) * r
    M = np.column_stack([x[xs].values.astype(float), x[y].values.astype(float)]) * r
    R = M - Z @ np.linalg.lstsq(Z, M, rcond=None)[0]
    X, Y = R[:, :-1], R[:, -1]
    A = np.linalg.pinv(X.T @ X)
    b = A @ X.T @ Y
    u = Y - X @ b
    c = x.employer_id.astype("category").cat.codes.values
    G = c.max() + 1
    S = np.zeros((G, X.shape[1]))
    np.add.at(S, c, X * u[:, None])
    k = Z.shape[1] + len(xs)
    V = A @ (S.T @ S) @ A * G / (G - 1) * (len(x) - 1) / (len(x) - k)
    se = np.sqrt(np.diag(V))
    tc = stats.t.ppf(.975, G - 1)
    out = dict(b=b, se=se, lo=b - tc * se, hi=b + tc * se, p=2 * stats.t.sf(abs(b / se), G - 1),
               n=len(x), G=G, V=V)
    if keep:
        out.update(Z=Z, X=X, Yr=R[:, -1], c=c, k=k)
    return out


def cleared(x, by, w="even", side="mn", what=""):
    """clause 2 of the undertaking. Stops the program if a figure may not be released."""
    ok, n, top = check(x, by, w, side)
    internal(f"  {'pass' if ok else 'FAIL'}  fewest employers in a group {n:3d}   largest share {top:.3f}   {what}")
    if not ok:
        raise SystemExit("Not releasable under the undertaking: " + what)


def check(x, by, w="even", side="mn"):
    x = x[x.lstart.notna()]
    x = x.assign(w=even(x, "lstart", side) if w == "even" else 1.0)
    g = x.groupby(by + ["employer_id"]).w.sum()
    g = g.groupby(level=list(range(len(by)))) if by else g.groupby(lambda i: 0)
    n, top = g.size().min(), (g.max() / g.sum()).max()
    return bool(n >= 10 and top <= .25), int(n), top


def pct(v): return 100 * (np.exp(v) - 1)


def pstr(p): return "p < .001" if p < .001 else f"p = {p:.3f}"


def line(label, r, kind, base=None, i=0, to=say):
    b, lo, hi = r["b"][i], r["lo"][i], r["hi"][i]
    f = (lambda v: 100 * v) if kind == "points" else pct if kind == "pay" else (lambda v: v)
    t = f"{label:<58}{f(b):7.1f}  [{f(lo):6.1f}, {f(hi):6.1f}]  {pstr(r['p'][i]):<10} " \
        f"b={b:.4f} se={r['se'][i]:.4f}  postings {r['n']}  employers {r['G']}"
    to(t)
    if base:
        h = [base * pct(v) / 100 for v in (b, lo, hi)]
        to(f"{'':<12}on ${base:.2f}: ${h[0]:.2f} an hour [{h[1]:.2f}, {h[2]:.2f}];  "
           f"${2080*h[0]:,.0f} a year [{2080*h[1]:,.0f}, {2080*h[2]:,.0f}]")
    return r


def head(t): say("\n" + "=" * 8 + " " + t)


def wavg(x, v, y, w="even"):
    x = x[x[y].notna()]
    return np.average(x[v], weights=even(x, y) if w == "even" else None)


internal("INTERNAL. Staff and faculty only. Figures marked NOT FOR RELEASE may not be shown or described")
internal("to anyone else, in print or in a talk. That includes the journal and its reviewers.\n")
internal("Checks on every call-based figure that goes into the open log (10 employers, 25 percent):")

say("Effects: 'points' = percentage points; pay effects = percent, 100*(exp(b)-1). 95% intervals.")
say("Unless marked, each employer x side x year has equal total weight; errors clustered by employer.")

# ------------------------------------------------------------------ 0 submitted numbers, and the path
head("0. FROM THE SUBMITTED ESTIMATES TO THE REVISED ONES")
F2 = ["employer_id", "soc2", "quarter"]
X2 = ("did", "mn")
say("Step 0 repeats the submitted models (point estimates must be 0.312 and 0.072).")
for lab, x, ys, fe, w in [
        ("0 as submitted", v3, ("shows_any", "ladv_any"), F2, "post"),
        ("1 site estimates no longer count as pay shown", v3, ("shows", "ladv"), F2, "post"),
        ("2 ND postings of the 14 cross-border employers out", main, ("shows", "ladv"), F2, "post"),
        ("3 six-digit occupations", main, ("shows", "ladv"), FE, "post"),
        ("4 employers weighted equally", main, ("shows", "ladv"), FE, "even")]:
    xs = X2 if x is v3 else ("did",)
    a = line(lab + ": pay shown", fit(ys[0], x, xs, fe, w), "points")
    b_ = line(lab + ": advertised pay", fit(ys[1], x, xs, fe, w), "pay")
    if lab[0] == "0":
        assert round(a["b"][0], 3) == .312 and round(b_["b"][0], 3) == .072
cleared(main, ["mn", "after"], what="main starting pay estimate")
line("5 starting pay of everyone hired, not advertised pay", fit("lstart", main), "pay")
say("Site estimates: all", int((d.pay_label == "Site estimate").sum()), " in submitted sample",
    int((v3.pay_label == "Site estimate").sum()))

# ------------------------------------------------------------------ 1 sample
head("1. SAMPLE (Table 1)")
say(f"File: {len(d)} postings, {d.employer_id.nunique()} employers. Main sample: {len(main)} postings, "
    f"{main.employer_id.nunique()} employers. Starting pay known: {main.start.notna().sum()}")
cleared(main, ["mn", "after"], what="mean starting pay by side and year")
for (m_, a_), x in main.groupby(["mn", "after"]):
    say(f"{'MN covered' if m_ else 'ND comparison'} {2024+a_}: postings {len(x)}, employers {x.employer_id.nunique()}, "
        f"shows pay {x.shows.mean():.3f} (even {wavg(x,'shows','shows'):.3f}), advertised ${x.adv.mean():.2f} "
        f"(even {wavg(x,'adv','adv'):.2f}), starting pay even ${wavg(x,'start','start'):.2f} n={x.start.notna().sum()}, "
        f"full time {x.full_time.mean():.3f}")
for lab, x in [("Small MN employers", d[(d.mn == 1) & (d.covered == 0)]), ("ND postings of the 14", nd[nd.cross])]:
    say(lab, len(x), "postings", x.employer_id.nunique(), "employers; shows pay 2024/2025",
        x.groupby("after").shows.mean().round(3).tolist())
say("ND postings of the 14 in 2025", f"{nd[nd.cross & (nd.after == 1)].shows.mean():.3f}", " their MN postings",
    f"{cross[(cross.mn == 1) & (cross.after == 1)].shows.mean():.3f}")
say("Covered MN postings from April 2025 on that show pay",
    f"{main[(main.mn == 1) & (main.posted_date >= '2025-04-01')].shows.mean():.3f}")
say("Employers with sites on both sides", int((sides == 2).sum()), "of which covered", cross.employer_id.nunique())
g24 = main[(main.mn == 1) & (main.after == 0)]
BASE_S, BASE_A, BASE_AP = wavg(g24, "start", "start"), wavg(g24, "adv", "adv"), g24.adv.mean()

# ------------------------------------------------------------------ 2 main results
head("2. MAIN RESULTS (Table 2)")
line("Posting shows pay, employers equal", fit("shows", main), "points")
line("Posting shows pay, postings equal", fit("shows", main, w="post"), "points")
line("Advertised pay, employers equal", fit("ladv", main), "pay", BASE_A)
line("Advertised pay, postings equal", fit("ladv", main, w="post"), "pay", BASE_AP)
shown, hidden = main[main.shows == 1], main[main.shows == 0]
cleared(shown, ["mn", "after"], what="starting pay, only jobs whose ad showed pay")
cleared(hidden, ["mn", "after"], what="(complement of the last one, not printed)")
gs = g24[g24.shows == 1]
line("Starting pay, only jobs whose ad showed pay", fit("lstart", shown), "pay", wavg(gs, "start", "start"))
R = line("Starting pay, all jobs filled", fit("lstart", main), "pay", BASE_S)
say(f"Smallest true effect the design would find with 80 percent power: {pct((stats.t.ppf(.975,R['G']-1)+.8416)*R['se'][0]):.1f} percent")

head("2b. WHY ADVERTISED PAY ROSE: hidden pay was higher pay. Starting pay in 2024, ads without pay against ads with")
y24 = main[main.after == 0].copy()
y24["hid"] = 1 - y24.shows
cleared(y24, ["mn", "shows"], what="2024 starting pay, hidden v shown, by side")
h = line("Both sides", fit("lstart", y24, ("hid",)), "pay")
hm = line("Minnesota covered", fit("lstart", y24[y24.mn == 1], ("hid",)), "pay")
line("North Dakota comparison", fit("lstart", y24[y24.mn == 0], ("hid",)), "pay")
e = fit("shows", main)["b"][0] / wavg(main[(main.mn == 1) & (main.after == 1)], "shows", "shows")
say(f"Share of 2025 covered ads with pay that show it because of the law: {e:.3f}. Times the gap: "
    f"{100*e*h['b'][0]:.1f} log points (both sides), {100*e*hm['b'][0]:.1f} (Minnesota gap)")
p_ = main[main.adv.notna() & main.start.notna()]
cleared(p_, [], w="post", what="pairs of advertised and starting pay, pooled")
say(f"Pairs {len(p_)}, correlation {np.corrcoef(p_.adv, p_.start)[0,1]:.3f}, mean gap {100*(p_.adv/p_.start-1).mean():.1f} percent")

# ------------------------------------------------------------------ 3 quarters
head("3. QUARTER BY QUARTER (Figure 1), against 2024Q3")
QS = sorted(main.quarter.unique())
REF = "2024Q3"
EV = {}


def quarters(y, x, w="even", kind="pay", lab=""):
    x = x.copy()
    cols = []
    for q in QS:
        if q != REF:
            x["D" + q] = ((x.mn == 1) & (x.quarter == q)).astype(float)
            cols.append("D" + q)
    r = fit(y, x, cols, w=w)
    say(lab)
    for i, c in enumerate(cols):
        line("   " + c[1:], r, kind, i=i)
    for k, t in [([0, 1], "Q1-Q2 2024"), ([0, 1, 2], "Q1, Q2, Q4 2024")]:
        W = r["b"][k] @ np.linalg.inv(r["V"][np.ix_(k, k)]) @ r["b"][k] / len(k)
        say(f"   joint test {t}: F = {W:.2f}, {pstr(stats.f.sf(W, len(k), r['G']-1))}")
    return r


EV["shows"] = quarters("shows", main, kind="points", lab="Posting shows pay")
quarters("shows", main, w="post", kind="points", lab="Posting shows pay, postings equal")
cleared(main, ["mn", "quarter"], what="starting pay by side and quarter")
EV["lstart"] = quarters("lstart", main, lab="Starting pay")
quarters("ladv", main, lab="Advertised pay")
nq4 = main[main.quarter != "2024Q4"]
cleared(nq4, ["mn", "after"], what="starting pay, without 2024Q4")
line("Without 2024Q4: pay shown", fit("shows", nq4), "points")
line("Without 2024Q4: starting pay", fit("lstart", nq4), "pay")

# ------------------------------------------------------------------ 4 comparisons
head("4. WHO IS COMPARED WITH WHOM (Table 3)")
out14 = main[~main.cross]
cleared(out14, ["mn", "after"], what="starting pay, 14 cross-border employers dropped")
cleared(cross, ["mn", "after"], what="starting pay, 14 cross-border employers only")
cleared(small, ["mn", "after"], what="starting pay, small Minnesota employers v North Dakota")
cleared(within, ["covered", "after"], side="covered", what="starting pay, covered v small within Minnesota")
nd["side14"] = nd.cross.astype(int)
cleared(nd, ["side14", "after"], side="side14", what="starting pay, ND jobs of the 14 v other ND")
for lab, x, kw in [
        ("Main", main, {}),
        ("Reviewer 1: the 14 dropped", out14, {}),
        ("Reviewer 2: the 14 only, employer x quarter effects", cross,
         dict(xs=("did", "mn"), fe=["emp_q", "soc_code"])),
        ("Small Minnesota v North Dakota", small, {}),
        ("Within Minnesota: covered v small", within, dict(side="covered")),
        ("ND jobs of the 14 v other ND jobs", nd, dict(side="side14"))]:
    line(lab + ": pay shown", fit("shows", x, **kw), "points")
    line("   postings equal", fit("shows", x, w="post", **{k: v for k, v in kw.items()}), "points")
    line(lab + ": advertised pay", fit("ladv", x, **kw), "pay")
    line("   postings equal", fit("ladv", x, w="post", **kw), "pay")
    if lab.startswith("Reviewer 2"):
        # employer x quarter effects compare the sides inside each quarter, and some quarters have
        # fewer than 10 employers. Employer x year effects compare inside each year, which passes.
        ok = check(cross, ["mn", "quarter"])
        internal(f"  {'pass' if ok[0] else 'FAIL'}  fewest employers in a group {ok[1]:3d}   largest share {ok[2]:.3f}   "
                 "starting pay, the 14, inside each quarter (not printed)")
        lab = "Reviewer 2: the 14 only, employer x YEAR effects"
        kw = dict(xs=("did", "mn"), fe=["emp_y", "quarter", "soc_code"])
    line(lab + ": starting pay", fit("lstart", x, **kw), "pay")
say("Small employers with site estimates wrongly counted as pay shown:")
line("   v3 definition, employers equal", fit("shows_any", small), "points")

# ------------------------------------------------------------------ 5 largest employer, public ads only
head("5. LARGEST EMPLOYER IN AND OUT. ADVERTISED PAY ONLY (public). Starting pay: undertaking, clause 3")
for lab, x in [("all employers", main), ("without the largest", main[main.employer_id != BIG])]:
    line("Advertised pay, postings equal, " + lab, fit("ladv", x, w="post"), "pay")
    line("Advertised pay, employers equal, " + lab, fit("ladv", x), "pay")
    line("Pay shown, postings equal, " + lab, fit("shows", x, w="post"), "points")
    line("Pay shown, employers equal, " + lab, fit("shows", x), "points")

# ------------------------------------------------------------------ 6 sectors
head("6. SECTORS")
say("Covered Minnesota employers by sector, from ads:", main[main.mn == 1].groupby("sector").employer_id.nunique().to_dict())
for s_, x in main.groupby("sector"):
    n = x[x.mn == 1].employer_id.nunique()
    if n < 4:
        say(f"{s_}: {n} covered employers, no estimate printed")
        continue
    line(f"{s_} ({n} covered): pay shown", fit("shows", x), "points")
    line(f"{s_} ({n} covered): advertised pay", fit("ladv", x), "pay")
    ok = check(x, ["mn", "after"])
    internal(f"  {'pass' if ok[0] else 'FAIL'}  fewest employers in a group {ok[1]:3d}   largest share {ok[2]:.3f}   starting pay in {s_} (not printed)")
goods = ["Manufacturing", "Construction and trades", "Transportation and warehousing"]
main["goods"] = main.sector.isin(goods)
cleared(main, ["goods", "mn", "after"], what="starting pay, two broad groups of sectors")
for g_, x in main.groupby("goods"):
    lab = "Manufacturing, construction, transportation" if g_ else "All other sectors (services, retail, public)"
    say(lab, "covered employers", x[x.mn == 1].employer_id.nunique())
    line("   pay shown", fit("shows", x), "points")
    line("   advertised pay", fit("ladv", x), "pay")
    line("   starting pay", fit("lstart", x), "pay")

# ------------------------------------------------------------------ 7 width, days open
head("7. WIDTH OF RANGES, DAYS OPEN, AND WHAT HAPPENS WHEN THEY ARE CONTROLS")
rg = main[main.width.notna()]
t = rg.groupby(["mn", "after"]).width
say("Top of range over bottom, percent more. Median, 90th percentile, share of ranges with top 50 percent or more above bottom")
say((100 * pd.DataFrame(dict(median=t.median(), p90=t.quantile(.9), wide=t.apply(lambda v: (v >= .5).mean())))).round(1).to_string())
line("Effect on width (percentage points)", fit("width", rg), "points")
sg = main[main.shows == 1].assign(single=lambda x: x.pay_high.isna() * 1.0)
line("Effect on giving a single rate", fit("single", sg), "points")
line("Effect on days open", fit("days", main), "raw")
c = main[main.shows == 1].assign(width0=lambda x: x.width.fillna(0))
c = c[c.days.notna()]
for w in ("even", "post"):
    line(f"Advertised pay, same postings, no controls, {w}", fit("ladv", c, w=w), "pay")
    line(f"Advertised pay, width and days as controls, {w}", fit("ladv", c, ("did", "width0", "days"), w=w), "pay")
dd = main[main.days.notna()]
cleared(dd, ["mn", "after"], what="starting pay, posting with closing date")
line("Starting pay, days open as control", fit("lstart", dd, ("did", "days")), "pay")

# ------------------------------------------------------------------ 8 other checks
head("8. OTHER CHECKS")
ft, pt = main[main.full_time == 1], main[main.full_time == 0]
cleared(ft, ["mn", "after"], what="starting pay, full time")
cleared(pt, ["mn", "after"], what="(complement: part time, not printed)")
for lab, x, fe in [("Two-digit occupations", main, F2), ("Full time only", ft, FE)]:
    line(lab + ": pay shown", fit("shows", x, fe=fe), "points")
    line(lab + ": advertised pay", fit("ladv", x, fe=fe), "pay")
    line(lab + ": starting pay", fit("lstart", x, fe=fe), "pay")
NOOCC = ["employer_id", "quarter"]
line("No occupation effects: starting pay", fit("lstart", main, fe=NOOCC), "pay")
occ = d[d.lstart.notna()].groupby("soc_code").lstart.mean()     # usual pay of each occupation, whole file
main["occpay"] = main.soc_code.map(occ)
line("Effect on the usual pay of the occupations advertised", fit("occpay", main, fe=NOOCC), "pay")
line("   postings equal", fit("occpay", main, fe=NOOCC, w="post"), "pay")
se_ = d[(d.pay_label == "Site estimate") & d.start.notna()]
cleared(se_, [], w="post", what="site estimates against starting pay, pooled")
say(f"Site estimates against what the hire was paid: {len(se_)} pairs, {se_.employer_id.nunique()} employers, "
    f"mean gap {100*(se_.mid_any/se_.start-1).mean():.1f} percent")
main["known"] = main.start.notna().astype(float)
line("Effect on our learning the starting pay", fit("known", main), "points")
say("Share with starting pay known by side and year", main.groupby(["mn", "after"]).known.mean().round(3).to_dict())
say("Outcome of calls, main sample:", main.outcome.value_counts(normalize=True).round(3).to_dict())
lowad = main[main.shows == 1].assign(low=lambda x: x.pay_low < 11.13)
say("Covered MN ads whose low end is under the 2025 minimum wage of $11.13, 2024:",
    int(lowad[(lowad.mn == 1) & (lowad.after == 0)].low.sum()), "of", int(((lowad.mn == 1) & (lowad.after == 0)).sum()))


def wild(y, x, B=9999, **kw):
    """wild cluster bootstrap p value, null imposed, Rademacher weights by employer"""
    rng = np.random.default_rng(20260401)
    r = fit(y, x, keep=True, **kw)
    X, u, c, G = r["X"][:, 0], r["Yr"], r["c"], r["G"]
    Q = np.linalg.svd(r["Z"], full_matrices=False)
    Q = Q[0][:, Q[1] > 1e-9 * Q[1][0]]
    sxx = X @ X
    t0 = abs(r["b"][0] / r["se"][0])
    adj = np.sqrt(G / (G - 1) * (r["n"] - 1) / (r["n"] - r["k"]))
    hit = 0
    for _ in range(B):
        us = u * rng.choice([-1., 1.], G)[c]
        us = us - Q @ (Q.T @ us)
        b = X @ us / sxx
        s = np.bincount(c, X * (us - X * b), G)
        hit += abs(b) / (np.sqrt(s @ s) / sxx * adj) >= t0 - 1e-12
    return (hit + 1) / (B + 1)


say("Wild cluster bootstrap p values, 9,999 draws:")
for y, l in [("shows", "pay shown"), ("ladv", "advertised pay"), ("lstart", "starting pay")]:
    say(f"   main, {l}: {pstr(wild(y, main))}")
for y, l in [("shows", "pay shown"), ("lstart", "starting pay")]:
    say(f"   within Minnesota, {l}: {pstr(wild(y, within, side='covered'))}")

# ------------------------------------------------------------------ internal
internal("\nNOT FOR RELEASE. Starting pay with every posting counted equally:")
ok = check(main, ["mn", "after"], w="post")
internal(f"  clause 2: {'pass' if ok[0] else 'FAIL'}, largest share of a group {ok[2]:.3f} (limit .25)")
for lab, x in [("all employers", main), ("without the employer with most covered postings", main[main.employer_id != BIG])]:
    line("  postings equal, " + lab, fit("lstart", x, w="post"), "pay", to=internal)
    line("  employers equal, " + lab, fit("lstart", x), "pay", to=internal)
internal("Releasing either pair would break clause 3. The second line of each pair is here only so that staff can see")
internal("that the equal-weight result in the paper does not hang on one employer.")

# ------------------------------------------------------------------ figures
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman", "DejaVu Serif"], "font.size": 10})
labs = [q[4:] + "\n" + (q[:4] if q[4:] == "Q1" else "") for q in QS]
fig, ax = plt.subplots(1, 2, figsize=(6.5, 2.9))
for a, (y, ttl, yl, f) in zip(ax, [("shows", "A. Posting shows pay", "Percentage points", lambda v: 100 * v),
                                  ("lstart", "B. Starting pay", "Percent", pct)]):
    r = EV[y]
    z = QS.index(REF)
    b, lo, hi = (np.insert(f(r[k]), z, 0) for k in ("b", "lo", "hi"))
    xs = np.arange(8)
    a.axhline(0, color="0.5", lw=.8)
    a.axvline(3.5, color="0.4", lw=1, ls="--")
    k = xs != z
    a.errorbar(xs[k], b[k], yerr=[(b - lo)[k], (hi - b)[k]], fmt="o", ms=4.5, color="#1f3b57", capsize=3, lw=1.2)
    a.plot(z, 0, "o", ms=5, mfc="white", mec="#1f3b57")
    a.set_xticks(xs, labs)
    a.set_title(ttl, fontsize=10.5, loc="left")
    a.set_ylabel(yl)
    for s_ in ("top", "right"):
        a.spines[s_].set_visible(False)
ax[1].set_ylim(-16, 16)
fig.tight_layout(w_pad=2)
fig.savefig(OUT + "figure1.png", dpi=300)

head("FIGURE S1. Share of postings showing pay by quarter, employer-supplied pay only")
d["group"] = np.select([d.covered == 1, d.mn == 1, d.cross], ["MN covered", "MN small", "ND, the 14"], "ND comparison")
sh = d.pivot_table(index="quarter", columns="group", values="shows")
say((100 * sh).round(1).to_string())
fig, a = plt.subplots(figsize=(6.5, 3.2))
sty = {"MN covered": ("#1f3b57", "-", "o", "Minnesota, 30 or more employees (covered)"),
       "ND, the 14": ("#b5532a", "-", "s", "North Dakota, employers also covered in Minnesota"),
       "MN small": ("#1f3b57", ":", "^", "Minnesota, fewer than 30 employees"),
       "ND comparison": ("0.45", "--", "D", "North Dakota, all other employers")}
for c_, (col, ls, mk, lb) in sty.items():
    a.plot(range(8), 100 * sh[c_], color=col, ls=ls, marker=mk, ms=4.5, label=lb)
a.axvline(3.5, color="0.4", lw=1, ls="--")
a.set_xticks(range(8), labs)
a.set_ylim(0, 100)
a.set_ylabel("Percent of postings")
for s_ in ("top", "right"):
    a.spines[s_].set_visible(False)
a.legend(frameon=False, fontsize=8.5, loc="lower right")
fig.tight_layout()
fig.savefig(OUT + "figureS1.png", dpi=300)
LOG.close()
INT.close()
