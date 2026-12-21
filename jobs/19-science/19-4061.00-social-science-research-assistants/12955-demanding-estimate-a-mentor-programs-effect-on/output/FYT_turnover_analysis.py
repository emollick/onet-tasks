#!/usr/bin/env python3
"""
First Year Together (FYT) turnover analysis, ticket AR-2026-0387
================================================================
Rebuilds every number in the memo and the results workbook from the source files.

Run:   python FYT_turnover_analysis.py --inputs inputs --out output
       (about 20 minutes on one core; add --quick to skip the leave-one-community-out
        intervals and use 200 lottery re-draws while testing)
Needs: Python 3.10+, pandas, numpy, scipy, statsmodels, openpyxl
       LibreOffice on the path is optional: it stores calculated values in the workbook.

Reads: HRIS_direct_care_extract_2026-10-19.csv, FYT_enrollment_log.csv,
       pulse_90day_responses.csv, FYT_community_tracker.xlsx
       (The lottery order below is typed in from FYT_start_order_memo_2023-05-19.pdf.)
Writes: FYT_turnover_results.xlsx (add --json FILE to also save the main results as JSON)

DESIGN IN BRIEF
  Unit          one job spell (a rehire is a new hire), hired 1 Jan 2023 or later
  Outcome       V or I separation within 365 days of hire; N codes are censored
  Clock         days since hire; follow-up ends 30 Sep 2026
  Exposure      1 from the date the community was DRAWN to start FYT, for hires still inside
                their first 120 days on that date; everybody counts, joined or not
  Model         Cox, with community and calendar-quarter effects + characteristics AT HIRE
  Range         the lottery is re-drawn 4,000 times and the test inverted (95%)
"""
import argparse, json, shutil, subprocess, tempfile, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from scipy.linalg import qr
from statsmodels.duration.hazard_regression import PHReg
warnings.filterwarnings("ignore")

ap = argparse.ArgumentParser()
ap.add_argument("--inputs", default="inputs"); ap.add_argument("--out", default="output")
ap.add_argument("--json"); ap.add_argument("--quick", action="store_true")
A = ap.parse_args(); INP, OUT = Path(A.inputs), Path(A.out); OUT.mkdir(exist_ok=True)
NDRAW = 200 if A.quick else 4000
D = pd.Timestamp
LIVE, END = D("2023-01-01"), D("2026-09-30")      # HRIS go-live; status-as-of date
YEAR, WINDOW = 365, 120                            # first year; last day someone may sign up

# ------------------------------------------------------------------ 1. load
h = pd.read_csv(INP/"HRIS_direct_care_extract_2026-10-19.csv", dtype={"emp_id": str}, parse_dates=["hire_date", "sep_date"])
log = pd.read_csv(INP/"FYT_enrollment_log.csv", dtype={"emp_id": str}, parse_dates=["enroll_date", "graduation_date"])
pulse = pd.read_csv(INP/"pulse_90day_responses.csv", dtype={"emp_id": str}, parse_dates=["survey_sent"])
trk = pd.read_excel(INP/"FYT_community_tracker.xlsx", header=3).set_index("Code")
actual = pd.to_datetime(trk["FYT start date"])
DRAW = {"2023-07-01": ["H22", "H02", "H08", "H16"], "2024-01-01": ["H07", "H12", "H04", "H19"],
        "2024-07-01": ["H01", "H11", "H23", "H17"], "2025-01-01": ["H09", "H06", "H14", "H20"],
        "2025-07-01": ["H24", "H03", "H13", "H18"], "2026-01-01": ["H21", "H10", "H15", "H05"]}
drawn = pd.Series({s: D(d) for d, l in DRAW.items() for s in l})
assert len(drawn) == 24 and set(drawn.index) == set(h.hire_site)

h["sid"] = np.arange(len(h))
h["days"] = (h.sep_date - h.hire_date).dt.days                       # tenure at last day employed
h["turnover"] = h.sep_code.fillna("").str[0].isin(["V", "I"])        # company definition
h["yr"] = h.hire_date.dt.year
h["exp"] = h.prior_care_exp.map({"Y": "Yes", "N": "No"}).fillna("Not on file")
# log and pulse carry emp_id only, and 200 people have two spells: match on dates too
m = h[["sid", "emp_id", "hire_date", "sep_date"]].merge(log, on="emp_id")
m = m[(m.enroll_date >= m.hire_date) & (m.sep_date.isna() | (m.enroll_date <= m.sep_date))]
assert len(m) == len(log) and m.sid.is_unique
h = h.merge(m[["sid", "enroll_date", "enrollment_status", "graduation_date"]], on="sid", how="left")
h["joined"] = h.enroll_date.notna(); h["grad"] = h.enrollment_status.eq("Graduated")
h["d90"] = h.hire_date + pd.Timedelta(days=90)
h = h.merge(pulse[["emp_id", "survey_sent", "pulse_score"]], left_on=["emp_id", "d90"], right_on=["emp_id", "survey_sent"], how="left")
assert h.pulse_score.notna().sum() == len(pulse) and len(h) == 8222
new = h[h.hire_date >= LIVE].copy()

# ------------------------------------------------------------------ 2. tools
QSTART = pd.date_range("2023-01-01", "2026-10-01", freq="QS")
def episodes(d, start, lo=0, hi=YEAR, end=END, window=WINDOW):
    """One row per spell x calendar quarter x exposure status, on the tenure clock."""
    enter = np.maximum((LIVE - d.hire_date).dt.days.values, lo)                  # delayed entry
    last = (d.sep_date.fillna(END) - d.hire_date).dt.days.values
    adm = (end - d.hire_date).dt.days.values
    ex = np.minimum(np.minimum(last, hi), adm).astype(float)
    ev = d.turnover.values & (last < hi) & (last <= adm) & (last >= lo)
    ex = np.where(ex == 0, .5, ex); ex = np.where(ev & (ex == lo) & (lo > 0), lo + .5, ex)
    sday = (d.hire_site.map(start) - d.hire_date).dt.days.values.astype(float)   # tenure at start
    s0 = np.where(sday <= window, sday, 1e9)
    rows = []
    for j in range(len(QSTART) - 1):
        a = np.maximum(enter, (QSTART[j] - d.hire_date).dt.days.values)
        b = np.minimum(ex, (QSTART[j + 1] - d.hire_date).dt.days.values)
        for on in (0, 1):
            x0 = np.maximum(a, s0) if on else a; x1 = b if on else np.minimum(b, s0)
            k = x1 > x0
            rows.append(pd.DataFrame({"sid": d.sid.values[k], "t0": x0[k], "t1": x1[k], "ev": (ev & (x1 == ex))[k].astype(int), "q": j, "fyt": on}))
    r = pd.concat(rows)
    keep = ["sid", "hire_site", "hire_date", "job_title_hire", "shift_hire", "std_hours_hire", "std_hours", "hire_rate", "base_rate", "age_at_hire", "exp", "pulse_score", "enroll_date"]
    return r.merge(d[keep], on="sid").reset_index(drop=True)

def dum(s, ref, p): return pd.get_dummies(s, prefix=p, prefix_sep=": ", dtype=float).drop(columns=f"{p}: {ref}", errors="ignore")
def design(r, treat=None, cov=True, pay="hire_rate", hours="std_hours_hire"):
    X = [(pd.DataFrame({"FYT": r.fyt}) if treat is None else treat).astype(float)]
    if cov:
        X += [pd.DataFrame({"Age (per 10 years)": (r.age_at_hire-35)/10, "Age squared": ((r.age_at_hire-35)/10)**2, "Pay (per $1/hour)": r[pay]-20}),
              dum(r.exp, "No", "Care experience"), dum(r.job_title_hire, "Nursing assistant", "Job"), dum(r.shift_hire, "Day", "Shift"), dum(r[hours], 40, "Weekly hours")]
    X += [dum(r.hire_site, "H01", "Community"), dum(r.q.map(lambda j: f"{QSTART[j].year} Q{QSTART[j].quarter}"), "2023 Q1", "Quarter")]
    X = pd.concat(X, axis=1); return X.loc[:, X.std() > 0]
def full_rank(X):
    """Drop constant columns and redundant dummies (e.g. when the reference community is left out)."""
    X = X.loc[:, X.std() > 0]; C = np.corrcoef(X.values, rowvar=False)
    if X.shape[1] > 1 and np.linalg.eigvalsh(C)[0] < 1e-8:
        _, Rr, piv = qr(C, pivoting=True); X = X.iloc[:, np.sort(piv[np.abs(np.diag(Rr)) > 1e-8])]
    return X
def fit(r, X):
    live = np.sort(r.t1.values[r.ev.values == 1]); k = np.searchsorted(live, r.t1.values, "right") > np.searchsorted(live, r.t0.values, "right")
    r, X = r[k], full_rank(X[k])              # rows never at risk when someone leaves carry no information
    f = PHReg(r.t1.values, X.values, status=r.ev.values, entry=r.t0.values, ties="breslow").fit()
    return pd.Series(f.params, X.columns), pd.Series(f.bse, X.columns)

CHECKS = []
def run(label, r, X=None, keys=("FYT",), jack=True, note="", group="Check"):
    """Fit; give model-based and leave-one-community-out (jackknife, t) 95% intervals."""
    X = design(r) if X is None else X; keys = list(keys); b, s = fit(r, X); jk = None
    sites = sorted(r.hire_site.unique())
    if jack and not A.quick:
        B = pd.DataFrame([fit(r[k], X[k])[0].reindex(keys) for k in ((r.hire_site != g).values for g in sites)])
        G = len(B); jk = np.sqrt((G-1)/G*((B-b[keys])**2).sum())
    out = {}
    for k in keys:
        e = dict(group=group, label=label, term=k, n=r.sid.nunique(), events=int(r.ev.sum()), b=b[k], se=s[k], hr=np.exp(b[k]),
                 lo=np.exp(b[k]-1.96*s[k]), hi=np.exp(b[k]+1.96*s[k]), p=2*stats.norm.sf(abs(b[k]/s[k])), note=note)
        if jk is not None:
            q = stats.t.ppf(.975, G-1); e.update(jlo=np.exp(b[k]-q*jk[k]), jhi=np.exp(b[k]+q*jk[k]), jp=2*stats.t.sf(abs(b[k]/jk[k]), G-1), loo_lo=np.exp(B[k].min()), loo_hi=np.exp(B[k].max()))
        out[k] = e; CHECKS.append(e)
        print(f"{label[:62]:62s} {k[:14]:14s} {e['hr']:.3f} ({e['lo']:.3f}-{e['hi']:.3f}) jack {e.get('jlo',0):.3f}-{e.get('jhi',0):.3f} p {e['p']:.3f}/{e.get('jp',9):.3f}", flush=True)
    return out, b, s

def km(d, to=YEAR, frm=0):
    """Kaplan-Meier with delayed entry: P(still employed at `to` | employed at `frm`)."""
    ent = np.maximum((LIVE-d.hire_date).dt.days.values, 0); ex = (d.sep_date.fillna(END)-d.hire_date).dt.days.values; ev = d.turnover.values
    S, V, risk = 1., 0., {}
    for k in range(frm, to):
        n = ((ent <= k) & (ex >= k)).sum(); c = ((ent <= k) & (ex == k) & ev).sum(); risk[k] = int(n)
        if n > c: S *= 1-c/n; V += c/(n*(n-c))
    z = 1.96*np.sqrt(V)/abs(np.log(S)); return S, S**np.exp(z), S**np.exp(-z), risk

# ------------------------------------------------------------------ 3. headline
r = episodes(new, drawn)
H, bH, sH = run("HEADLINE. Lottery start dates, full controls", r, group="Headline"); H = H["FYT"]

def lottery_test(r):
    """Re-draw the six groups of four; efficient score from a piecewise-exponential model; invert for 95% range."""
    cut = [0, 14, 30, 60, 90, 120, 180, 270, 365]; P = []
    for j in range(8):
        a = np.maximum(r.t0, cut[j]); b = np.minimum(r.t1, cut[j+1]); k = b > a
        x = r[k].copy(); x["ev"] = ((r.ev == 1) & (b == r.t1))[k].astype(int); x["t0"], x["t1"], x["band"] = a[k], b[k], j; P.append(x)
    R = pd.concat(P).reset_index(drop=True)
    X = pd.concat([design(R).drop(columns="FYT"), pd.get_dummies(R.band, drop_first=True, dtype=float)], axis=1).values
    X = np.column_stack([np.ones(len(X)), X]); y = R.ev.values; off0 = np.log((R.t1-R.t0).values)
    def pois(X, off):
        b = np.zeros(X.shape[1]); b[0] = np.log(y.sum()/np.exp(off).sum())
        for _ in range(50):
            mu = np.exp(X@b+off); I = (X*mu[:, None]).T@X; s = np.linalg.solve(I, X.T@(y-mu)); b += s
            if abs(s).max() < 1e-8: break
        return b, mu, I
    S = sorted(drawn.index); si = R.hire_site.map({s: i for i, s in enumerate(S)}).values
    q0 = np.array([(d-LIVE).days for d in QSTART])[R.q.values]; hd = (R.hire_date-LIVE).dt.days.values
    z_of = lambda sd: ((q0 >= sd[si]) & (sd[si]-hd <= WINDOW)).astype(float)
    sd = np.array([(drawn[s]-LIVE).days for s in S]); z = z_of(sd); assert (z == R.fyt.values).all()
    rng = np.random.default_rng(387); perms = [rng.permutation(sd) for _ in range(NDRAW)]
    point = float(np.exp(pois(np.column_stack([X, z]), off0)[0][-1]))
    def p_at(hr):
        _, mu, I = pois(X, off0+np.log(hr)*z); Ii = np.linalg.inv(I); res = y-mu
        def st(v): xv = X.T@(mu*v); return (v@res)/((mu*v*v).sum()-xv@Ii@xv)
        o = st(z); s = np.array([st(z_of(p)) for p in perms])
        return min(1, 2*min(1+(s <= o).sum(), 1+(s >= o).sum())/(NDRAW+1)), (1+(abs(s) >= abs(o)).sum())/(NDRAW+1), s
    _, p0, s0 = p_at(1.0)
    grid = np.round(np.arange(.64, 1.041, .01), 2); pv = [p_at(g)[0] for g in grid]; ok = [i for i, p in enumerate(pv) if p > .05]
    cross = lambda i, j: grid[i]+(0.05-pv[i])/(pv[j]-pv[i])*(grid[j]-grid[i])
    return dict(point=point, p=p0, lo=float(cross(ok[0]-1, ok[0])), hi=float(cross(ok[-1], ok[-1]+1)), grid=list(map(float, grid)), pv=pv, sd=float(s0.std()))
L = lottery_test(r); HR, LO, HI = H["hr"], L["lo"], L["hi"]
print("Lottery re-draw: PWE point %.3f  p %.4f  95%% range %.3f-%.3f" % (L["point"], L["p"], LO, HI), flush=True)

# 12-month retention now, hires made under FYT since Jan 2025 in the 23 communities still owned
now = h[(h.hire_date >= "2025-01-01") & (h.hire_date >= h.hire_site.map(actual)) & (h.hire_site != "H20")]
S1, S1lo, S1hi, _ = km(now)
recent = h[(h.hire_date >= "2025-10-01") & (h.hire_site != "H20")]; NHIRE = len(recent)
without = lambda hr: S1**(1/hr)

# ------------------------------------------------------------------ 4. alternative estimates and checks
ra = episodes(new, actual); comply = ~r.hire_site.isin(["H03", "H12"])
run("Lottery dates, no individual controls", r, design(r, cov=False), note="Controls barely matter, as expected with a lottery")
asrun, b_as, s_as = run("Actual start dates (tracker), full controls", ra, note="Not protected by the lottery: H03 was moved up because exits were high")
drop2, _, _ = run("Lottery dates, leaving out H03 and H12", r[comply], note="The 22 communities that kept their drawn date")
run("Lottery dates, leaving out H03 only", r[r.hire_site != "H03"]); run("Lottery dates, leaving out H12 only", r[r.hire_site != "H12"])
run("Lottery dates, leaving out H20 (sold 6/30/2025)", r[r.hire_site != "H20"])
run("Adding 2022 hires, counted only from 1/1/2023", episodes(h[h.hire_date >= "2022-01-01"], drawn), note="Delayed entry")
run("Follow-up stopped 12/31/2025", episodes(new, drawn, end=D("2025-12-31")), note="Only months when some communities had not started")
run("First spells only (no rehires)", r[r.sid.isin(new[new.job_spell == 1].sid)])
run("No transfers", r[r.sid.isin(new[new.hire_site == new.current_site].sid)])
run("Hires in the 120 days before a start counted as not exposed", episodes(new, drawn, window=0), note="Puts exposed people in the comparison, so pulled toward 1")
run("Current pay and hours in place of pay and hours at hire", r, design(r, pay="base_rate", hours="std_hours"), note="WRONG on purpose: current pay rises with tenure")
run("Days 0 to 14 only (before anyone can sign up)", episodes(new, drawn, hi=15), note="Few departures; too imprecise to read either way")
run("Days 15 to 119", episodes(new, drawn, lo=15, hi=120)); run("Days 120 to 364", episodes(new, drawn, lo=120))
# effect by time before/since the drawn start (reference: the two quarters just before)
sq = (r.hire_site.map(drawn).dt.year-2023)*4+r.hire_site.map(drawn).dt.quarter-1; rel = r.q-sq
T = pd.DataFrame({"3+ quarters before": rel <= -3, "Quarters 1-2 after": r.fyt*rel.between(0, 1), "Quarters 3-4 after": r.fyt*rel.between(2, 3), "Year 2 after": r.fyt*rel.between(4, 7), "Year 3+ after": r.fyt*(rel >= 8)}).astype(float)
run("Effect by time from drawn start", r, design(r, T), tuple(T), note="'Before' row near 1 = no drift ahead of the start")
# people who were past day 120 when the community started could not join
def ineligible(start):
    x = episodes(h, start, lo=120, hi=10**5, window=10**6); return x[(x.hire_site.map(start)-x.hire_date).dt.days > WINDOW]
inel, _, _ = run("Longer-serving staff who could not join, lottery dates", ineligible(drawn), note="Expected about 1. Point estimate is above 1; the leave-one-out range includes 1. See memo", group="Staff outside FYT")
inelA, _, _ = run("Longer-serving staff who could not join, actual dates", ineligible(actual), group="Staff outside FYT")
allst, _, _ = run("All direct-care staff, any tenure, after the start", episodes(h, drawn, hi=10**5, window=10**6), note="Total direct-care turnover", group="Staff outside FYT")
# share of the lottery's assignment that actually happened (person-time, net of community and quarter)
X1 = design(r).drop(columns="FYT"); both = np.zeros(len(r)); sA = r.hire_site.map(actual); q0 = r.q.map(lambda j: QSTART[j])
both = ((q0 >= sA.dt.to_period("Q").dt.start_time) & ((sA.dt.to_period("Q").dt.start_time-r.hire_date).dt.days <= WINDOW)).astype(float)
w = np.sqrt((r.t1-r.t0).values); Z = np.column_stack([r.fyt, np.ones(len(r)), X1.values])*w[:, None]
first = float(np.linalg.lstsq(Z, both.values*w, rcond=None)[0][0]); IVHR = float(np.exp(np.log(HR)/first))
# linear model on 12-month retention in points, hires with full follow-up
c = h[(h.hire_date >= LIVE) & (h.hire_date <= "2025-09-30") & ~(h.sep_code.isin(["N1", "N3"]) & (h.days < YEAR))].copy()
gap = (c.hire_site.map(drawn)-c.hire_date).dt.days; c = c[(gap <= 0) | (gap > WINDOW)]; c["fyt"] = (c.hire_site.map(drawn) <= c.hire_date).astype(int)
c["q"] = (c.yr-2023)*4+c.hire_date.dt.quarter-1; Xl = design(c); Xl.insert(0, "c", 1.); yl = 1.*~(c.days < YEAR)
def ols(k): return np.linalg.lstsq(Xl[k].values, yl[k].values, rcond=None)[0][1]
lp = ols(np.ones(len(c), bool)); lj = np.array([ols((c.hire_site != s).values) for s in sorted(c.hire_site.unique())]); lse = np.sqrt(23/24*((lj-lp)**2).sum())
LPM = dict(b=lp, lo=lp-stats.t.ppf(.975, 23)*lse, hi=lp+stats.t.ppf(.975, 23)*lse, n=len(c))
print("First stage %.3f, scaled HR %.3f; LPM %.3f (%.3f to %.3f)" % (first, IVHR, LPM["b"], LPM["lo"], LPM["hi"]))

# ------------------------------------------------------------------ 5. shift
SH = {}
for nm, rr in (("lottery", r), ("actual", ra)):
    en = (rr.shift_hire != "Day").astype(float)
    o, bS, sS = run(f"Shift test, one model, {nm} dates", rr, design(rr, pd.DataFrame({"FYT, day hires": rr.fyt, "Ratio, eve/night to day": rr.fyt*en})), ("FYT, day hires", "Ratio, eve/night to day"), group="Shift")
    if nm == "lottery": bSh, sSh = bS, sS
    o2, _, _ = run(f"Shift effects, one model, {nm} dates", rr, design(rr, pd.DataFrame({"FYT, day hires": rr.fyt*(1-en), "FYT, evening/night hires": rr.fyt*en})), ("FYT, evening/night hires",), group="Shift")
    s1, _, _ = run(f"Separate model, evening/night only, {nm} dates", rr[en == 1], group="Shift"); s2, _, _ = run(f"Separate model, day only, {nm} dates", rr[en == 0], group="Shift")
    Xb = design(rr); I = Xb.mul(en, axis=0); I = I.drop(columns=["FYT"]+[k for k in I if k.startswith("Shift")]); I.columns = ["EN x "+k for k in I]
    Xf = pd.concat([Xb, pd.DataFrame({"Ratio, eve/night to day": rr.fyt*en}), I], axis=1)
    s3, _, _ = run(f"Gap between the two separate models, {nm} dates", rr, Xf, ("Ratio, eve/night to day",), group="Shift")
    o4, _, _ = run(f"Evening and night apart, {nm} dates", rr, design(rr, pd.DataFrame({"FYT, day hires": rr.fyt, "Ratio, evening to day": rr.fyt*(rr.shift_hire == "Evening"), "Ratio, night to day": rr.fyt*(rr.shift_hire == "Night")})), ("Ratio, evening to day", "Ratio, night to day"), group="Shift")
    SH[nm] = dict(day=o["FYT, day hires"], ratio=o["Ratio, eve/night to day"], en=o2["FYT, evening/night hires"], sen=s1["FYT"], sday=s2["FYT"], sgap=s3["Ratio, eve/night to day"], ev=o4["Ratio, evening to day"], nt=o4["Ratio, night to day"])

# ------------------------------------------------------------------ 6. pulse
resp = r[r.pulse_score.notna()]; Xp = design(resp); run("Pulse: respondents only, without the score", resp, Xp, group="Pulse"); pA = CHECKS[-1]
Xp = Xp.copy(); Xp["Pulse score (per point)"] = resp.pulse_score; pB, bP, sP = run("Pulse: same respondents, with the score", resp, Xp, ("FYT", "Pulse score (per point)"), group="Pulse")
at90 = new[(new.d90 <= END) & ~(new.days < 90)]; PUL = dict(sent=len(at90), got=int(at90.pulse_score.notna().sum()), dep=int((new.turnover & (new.days < YEAR)).sum()), dep90=int((new.turnover & (new.days < 90)).sum()))
pl = new[new.pulse_score.notna()].copy(); pl["fyt"] = (pl.d90 >= pl.hire_site.map(drawn)).astype(int); pl["q"] = (pl.yr-2023)*4+pl.hire_date.dt.quarter-1; Xq = design(pl); Xq.insert(0, "c", 1.)
def o1(k): return np.linalg.lstsq(Xq[k].values, pl.pulse_score[k].values, rcond=None)[0][1]
PUL["lift"] = o1(np.ones(len(pl), bool)); pj = np.array([o1((pl.hire_site != s).values) for s in sorted(pl.hire_site.unique())]); pse = np.sqrt(23/24*((pj-PUL["lift"])**2).sum()); PUL["lift_lo"], PUL["lift_hi"] = PUL["lift"]-2.069*pse, PUL["lift"]+2.069*pse

# ------------------------------------------------------------------ 7. descriptive profile
st = new.hire_site.map(actual); sday = (st-new.hire_date).dt.days
first_ok = np.maximum(15, sday); lastd = (new.sep_date.fillna(END)-new.hire_date).dt.days
can = (sday <= WINDOW) & (lastd >= first_ok) & ~((new.hire_site == "H20") & (new.hire_date+pd.to_timedelta(first_ok, unit="D") > D("2025-06-30")))
new["grp"] = np.select([new.joined, sday > WINDOW, ~can, can & new.sep_date.isna() & (lastd < WINDOW)],
                       ["Joined", "FYT not open to them", "Left before they could sign up", "Still inside sign-up window"], "Could have joined, did not")
new.loc[(new.grp == "Left before they could sign up") & new.sep_date.isna(), "grp"] = "Still inside sign-up window"
GR = ["Joined", "Could have joined, did not", "Left before they could sign up", "Still inside sign-up window", "FYT not open to them"]
COLS = [("All hires", new.index == new.index)]+[(g, new.grp == g) for g in GR]
PROF = []
for lab, col, ordr in (("Job", "job_title_hire", None), ("Shift", "shift_hire", ["Day", "Evening", "Night"]), ("Weekly hours", "std_hours_hire", [16, 24, 32, 40]), ("Prior care experience", "exp", ["Yes", "No", "Not on file"]), ("Gender", "gender", ["F", "M", "X"]), ("Hire source", "hire_source", None)):
    for v in ordr or list(new[col].value_counts().index): PROF.append((lab, str(v), [(new[k][col] == v).mean() for _, k in COLS], "0.0%"))
new["band_age"] = pd.cut(new.age_at_hire, [0, 24, 34, 44, 54, 99], labels=["Under 25", "25-34", "35-44", "45-54", "55+"])
for v in new.band_age.cat.categories: PROF.append(("Age at hire", v, [(new[k].band_age == v).mean() for _, k in COLS], "0.0%"))
PROF += [("Age at hire", "Mean, years", [new[k].age_at_hire.mean() for _, k in COLS], "0.0"), ("Pay at hire", "Mean, $/hour", [new[k].hire_rate.mean() for _, k in COLS], "$0.00"), ("Weekly hours", "Mean", [new[k].std_hours_hire.mean() for _, k in COLS], "0.0")]
fullc = new[new.hire_date <= "2025-09-30"]
BANDS = [("Days 0-14", 0, 15), ("Days 15-29", 15, 30), ("Days 30-89", 30, 90), ("Days 90-179", 90, 180), ("Days 180-364", 180, 365)]
CF = [("All", fullc.index == fullc.index)]+[(g, fullc.grp == g) for g in GR if g != "Still inside sign-up window"]
EXITS = [(b, [int((fullc[k].turnover & (fullc[k].days >= a) & (fullc[k].days < z)).sum()) for _, k in CF]) for b, a, z in BANDS]
codes = {"V1": "Resigned with notice", "V2": "Resigned without notice / abandonment", "V3": "Resigned, moving or school", "V4": "Retired", "I1": "Discharged, attendance", "I2": "Discharged, performance or conduct", "I3": "Discharged, background check or credential", "N1": "Death (not turnover)", "N3": "Community sold (not turnover)"}
REASON = [(c_, n_, [int(((fullc[k].sep_code == c_) & (fullc[k].days < YEAR)).sum()) for _, k in CF]) for c_, n_ in codes.items()]

# ------------------------------------------------------------------ 8. retention by hire year
RET = []
for y in (2022, 2023, 2024, 2025):
    x = h[h.yr == y]; f = x[x.hire_date <= "2025-09-30"]; S, a, b, risk = km(x)
    fo = (x.hire_date <= END-pd.Timedelta(days=YEAR))
    RET.append(dict(y=y, n=len(x), full=int(fo.sum()), left=int((x.turnover & (x.days < YEAR)).sum()), henry=float((~(f.turnover & (f.days <= YEAR))).mean()), S=S, lo=a, hi=b, r14=risk[14], r30=risk[30],
                    c90=km(x, YEAR, 90)[0], covered=float((x.hire_date >= x.hire_site.map(actual)).mean())))
late = [s for s in drawn.index if drawn[s] >= D("2025-07-01") and s != "H03"]
LATE = {y: km(h[h.hire_site.isin(late) & (h.yr == y)])[:3]+(int((h.hire_site.isin(late) & (h.yr == y)).sum()),) for y in (2023, 2024)}

# ------------------------------------------------------------------ 9. Henry's slides rebuilt, then taken apart
w0 = h[(h.hire_date >= "2023-07-01") & (h.hire_date <= "2025-09-30")]; stay = lambda d: float((~(d.days <= YEAR)).mean())
gr, nv = w0[w0.grad], w0[~w0.joined]; gday = (gr.graduation_date-gr.hire_date).dt.days; gmed, gmin = int(gday.median()), int(gday.min())
nv7 = nv[~(nv.days < gmed)]; opened = w0[w0.hire_site.map(actual) <= w0.hire_date]; oj, on = opened[opened.joined], opened[~opened.joined]
HEN = dict(grad=stay(gr), n_grad=len(gr), never=stay(nv), n_never=len(nv), joined=stay(w0[w0.joined]), n_joined=int(w0.joined.sum()), gmin=gmin, gmed=gmed, nv7=stay(nv7), n_nv7=len(nv7), n_nvgone=int((nv.days < gmed).sum()), n_nvgmin=int((nv.days < gmin).sum()),
           closed=int((nv.hire_site.map(actual) > nv.hire_date+pd.Timedelta(days=WINDOW)).sum()), n_oj=len(oj), oj=stay(oj), n_on=len(on), on=stay(on), n_tot=int(h.grad.sum()), n_enr=len(log))
# joining as a switch that turns on at sign-up, among hires made after the community opened
po = new[new.hire_date >= new.hire_site.map(actual)]; big = pd.Series(D("2099-01-01"), drawn.index); e0 = episodes(po, big); sg = (e0.enroll_date-e0.hire_date).dt.days.fillna(1e9)
A0 = e0.copy(); A0["t1"] = np.minimum(e0.t1, sg); A0["ev"] = np.where(sg < e0.t1, 0, e0.ev); A0["fyt"] = 0; B0 = e0.copy(); B0["t0"] = np.maximum(e0.t0, sg); B0["fyt"] = 1
ej = pd.concat([A0, B0]); ej = ej[ej.t1 > ej.t0].reset_index(drop=True); jo, _, _ = run("Joiners against non-joiners, clock starts at sign-up", ej, jack=False, note="Self-selected: people choose to join, supervisors invite", group="Henry"); jo = jo["FYT"]
take = float(new.grp.eq("Joined").sum()/new.grp.isin(GR[:2]).sum())
covd = po[(po.hire_date <= "2026-05-31")]; take_all = float(covd.joined.mean())

# ------------------------------------------------------------------ 10. lottery table
pre = episodes(h, drawn); pre = pre[pre.q < 2]; pre["pd"] = pre.t1-pre.t0; g = pre.groupby("hire_site")[["ev", "pd"]].sum(); base = g.ev/g.pd*365.25
y3 = episodes(h, drawn); y3 = y3[y3.q.between(2, 4)]; y3["pd"] = y3.t1-y3.t0; g3 = y3.groupby("hire_site")[["ev", "pd"]].sum(); after = g3.ev/g3.pd*365.25
def F(v, lab): return stats.f_oneway(*[v[lab == d] for d in lab.unique()]).statistic
rng = np.random.default_rng(1); f0 = F(base, drawn.reindex(base.index)); BAL = float(np.mean([F(base, pd.Series(rng.permutation(drawn.reindex(base.index)), base.index)) >= f0 for _ in range(2000)]))

dS = S1-without(HR); rng_pts = (S1-without(HI), S1-without(LO))
KEY = dict(HR=HR, LO=LO, HI=HI, lot=L, head=H, S1=S1, S0=without(HR), S0_hi=without(HI), S0_lo=without(LO), pts=dS, pts_lo=rng_pts[0], pts_hi=rng_pts[1], hires=NHIRE, prev=dS*NHIRE, prev_lo=rng_pts[0]*NHIRE, prev_hi=rng_pts[1]*NHIRE,
           asrun=asrun["FYT"], drop2=drop2["FYT"], first=first, IVHR=IVHR, LPM=LPM, SH=SH, pulse=PUL, pA=pA, pB=pB, RET=RET, LATE=LATE, HEN=HEN, jo=jo, take=take, take_all=take_all, per_joiner=dS/take_all, inel=inel["FYT"], inelA=inelA["FYT"], allst=allst["FYT"],
           grp=new.grp.value_counts().to_dict(), n_new=len(new), dayshare=float((recent.shift_hire == "Day").mean()), EXITS=EXITS, n_full=len(fullc), bal=BAL, base={k: float(base[k]) for k in ("H03", "H12")}, after={k: float(after[k]) for k in ("H03", "H12")}, checks=CHECKS)

H1 = km(h[(h.hire_date >= "2023-01-01") & (h.hire_date <= "2023-06-30")]); KEY["H1"] = H1[:3]; KEY["n_H1"] = int(h.hire_date.between("2023-01-01", "2023-06-30").sum())
shut = new[new.hire_date <= "2026-06-02"]; KEY["take_closed"] = float(shut.grp.eq("Joined").sum()/shut.grp.isin(GR[:2]).sum())   # sign-up window closed
KEY["left"] = {g_: km(fullc[fullc.grp == g_])[0] for g_ in GR if (fullc.grp == g_).any()}

# ------------------------------------------------------------------ 11. workbook
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
wb = Workbook(); REF = {}
HEAD, BAND = PatternFill("solid", fgColor="1F5C57"), PatternFill("solid", fgColor="E3EEEC")
thin = Border(bottom=Side(style="thin", color="C9D3D1"))
class Sheet:
    def __init__(s, name, title, note, widths):
        s.w = wb.create_sheet(name); s.n = name; s.r = 1; s.w.sheet_view.showGridLines = False
        s.w["A1"] = title; s.w["A1"].font = Font(name="Calibri", bold=True, size=14, color="1F5C57"); s.r = 2; s.width = len(widths)
        for i, x in enumerate(widths): s.w.column_dimensions[CL(i+1)].width = x
        for t in ([note] if isinstance(note, str) else note): s.text(t)
        s.r += 1
        s.w.page_setup.orientation = "landscape"; s.w.page_setup.fitToWidth = 1; s.w.page_setup.fitToHeight = 0; s.w.sheet_properties.pageSetUpPr.fitToPage = True
    def text(s, t):
        s.w.merge_cells(start_row=s.r, start_column=1, end_row=s.r, end_column=s.width); c = s.w.cell(s.r, 1, t); c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(name="Calibri", color="444444")
        tot = sum(s.w.column_dimensions[CL(i+1)].width for i in range(s.width)); s.w.row_dimensions[s.r].height = 15.5*(1+int(len(t)*1.08//tot)); s.r += 1
    def sub(s, t): s.r += 1; c = s.w.cell(s.r, 1, t); c.font = Font(name="Calibri", bold=True, size=12, color="1F5C57"); s.r += 1
    def header(s, v, freeze=False):
        for i, x in enumerate(v):
            c = s.w.cell(s.r, i+1, x); c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
        s.w.row_dimensions[s.r].height = 47 if max(len(str(x)) for x in v) > 24 else 32
        s.r += 1
        if freeze: s.w.freeze_panes = s.w.cell(s.r, 2)
    def row(s, v, f=None, keys=None, bold=False):
        """f: number format (one, or a list); keys: names used by the 'Memo numbers' sheet."""
        need = 1
        for i, x in enumerate(v):
            if isinstance(x, np.generic): x = x.item()
            if isinstance(x, float) and not np.isfinite(x): x = None
            c = s.w.cell(s.r, i+1, x); c.border = thin; txt = isinstance(x, str) and not x.startswith("=")
            c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left" if txt or i == 0 else "right", indent=1 if txt and i else 0); c.font = Font(name="Calibri", bold=bold); c.fill = BAND if bold else PatternFill()
            ff = (f[i] if i < len(f) else None) if isinstance(f, (list, tuple)) else f
            if ff and not txt: c.number_format = ff
            if keys and i < len(keys) and keys[i]: REF[keys[i]] = (s.n, f"{CL(i+1)}{s.r}", ff)
            if txt: need = max(need, 1+int(len(x)*1.1//s.w.column_dimensions[CL(i+1)].width))
        if need > 1: s.w.row_dimensions[s.r].height = 15.5*need
        s.r += 1
wb.remove(wb.active); P1, P0, N0, R2, PV = "0.0%", "0%", "#,##0", "0.00", "0.000"
wb.create_sheet("Read me"); wb.create_sheet("Memo numbers")

# -- profile
s = Sheet("Profile", "Who was hired, who joined, who did not", ["Direct-care job spells starting 1/1/2023 to 9/30/2026 (a rehire counts as a new hire). Characteristics are at hire. 'Could have joined' = still employed on or after day 15 while FYT was running at the community, before day 120.",
     "Joiners chose to join and some were invited by supervisors, so differences in leaving between these columns are NOT the effect of FYT."], [24, 27]+[15]*6)
s.header(["Characteristic", "Category"]+[k for k, _ in COLS], True)
s.row(["Hires", "Number"]+[int(np.sum(k)) for _, k in COLS], N0, [None, None, "n_new", "g_join", "g_not", "g_early", "g_open", "g_closed"], True)
s.row(["Hires", "Share of all hires"]+[float(np.mean(k)) for _, k in COLS], P1)
for lab, v, x, f in PROF: s.row([lab, v]+x, f.replace("0.0%", P1), [None, None, None, "p_exp_j", "p_exp_n"] if (lab, v) == ("Prior care experience", "Yes") else [None, None, None, "p_40_j", "p_40_n"] if (lab, v) == ("Weekly hours", "40") else None)
s.sub("Log status of the people who joined"); s.header(["Status", "", "People"])
for k, v in new[new.joined].enrollment_status.value_counts().items(): s.row([k, "", v], N0)
s.row(["Share joining, sign-up window closed", "(joined / joined + could have)", KEY["take_closed"]], P1, [None, None, "take"])

# -- exits
s = Sheet("Exits", "How many left in the first year, when and why", "Hires from 1/1/2023 to 9/30/2025, so everyone has a full year of follow-up. Counts are V and I separations with fewer than 365 days of tenure. The 2026 sign-up group is not in this table.", [38, 30]+[16]*4)
s.header(["Left during", ""]+[k for k, _ in CF], True); a0 = s.r+1
s.row(["Hires", ""]+[int(np.sum(k)) for _, k in CF], N0, [None, None, "x_n", "x_nj", "x_nn", "x_ne", "x_nc"], True)
for b_, v in EXITS: s.row([b_, ""]+v, N0)
cl = [CL(i) for i in range(3, 8)]
s.row(["Left within 12 months", "V and I codes"]+[f"=SUM({c_}{a0}:{c_}{a0+4})" for c_ in cl[:len(CF)]], N0, [None, None, "x_l", "x_lj", "x_ln", "x_le", "x_lc"], True)
s.row(["Share who left within 12 months", ""]+[f"={c_}{a0+5}/{c_}{a0-1}" for c_ in cl[:len(CF)]], P1, [None, None, "x_p", "x_pj", "x_pn", "x_pe", "x_pc"])
s.row(["Share of those leavers gone by day 90", ""]+[f"=SUM({c_}{a0}:{c_}{a0+2})/{c_}{a0+5}" for c_ in cl[:len(CF)]], P1, [None, None, "x_90", "x_90j", "x_90n", "x_90e", "x_90c"])
s.sub("Reasons, separations in the first year"); s.header(["Reason", "Code"]+[k for k, _ in CF])
for c_, n_, v in REASON: s.row([n_, c_]+v, N0)

# -- retention
s = Sheet("Retention by hire year", "12-month retention by hire year", ["Kaplan-Meier share still employed 365 days after hire; V and I codes are departures; deaths and the Sauk Rapids sale are censored on the day they happened.",
     "2022: the HRIS holds only people still employed on 1/1/2023, so 2022 hires who quit in 2022 are missing. The corrected figure counts each person only from 1/1/2023. It rests on few people in the first weeks (see 'observed' columns), so it is an estimate, not a count. Nobody hired in 2022 is observed on their first day.",
     "2025: hires from October to December have not reached 12 months; they count for the days observed so far."], [32, 12, 15, 15, 15, 12, 12, 15, 15, 18, 18])
s.header(["Hire year", "Hires in extract", "With 12 months possible", "12-month retention", "As on Henry's slide 3", "95% low", "95% high", "Observed at day 14", "Observed at day 30", "Retention to 12 mo. among those here at day 90", "Hired after own community had started"], True)
for x in RET: s.row([x["y"], x["n"], x["full"], x["S"], x["henry"], x["lo"], x["hi"], x["r14"], x["r30"], x["c90"], x["covered"]], ["0", N0, N0, P1, P1, P1, P1, N0, N0, P1, P1], [None, f"rn{x['y']}", None, f"r{x['y']}", f"h{x['y']}", f"rl{x['y']}", f"ru{x['y']}", f"r14_{x['y']}", None, f"c{x['y']}", f"cov{x['y']}"])
s.sub("A pre-program baseline that is fully observed"); s.header(["Hired", "Hires", "", "12-month retention", "", "95% low", "95% high"])
s.row(["Jan-Jun 2023", KEY["n_H1"], None, H1[0], None, H1[1], H1[2]], [None, N0, None, P1, None, P1, P1], [None, "nH1", None, "H1"])
s.sub("How much of the rise is FYT? Communities whose new hires could not join until 7/2025 or 1/2026 (groups 5 and 6, without Victory Terrace)"); s.header(["Hire year", "Hires", "", "12-month retention", "", "95% low", "95% high"])
for y in LATE: s.row([y, LATE[y][3], None, LATE[y][0], None, LATE[y][1], LATE[y][2]], ["0", N0, None, P1, None, P1, P1], [None, None, None, f"late{y}"])
s.row(["Rise 2023 to 2025, points", None, None, f"=100*({REF['r2025'][1]}-{REF['r2023'][1]})"], "0.0", [None, None, None, "rise"])
s.row(["Of which FYT, points (approx.)", None, None, f"=({REF['cov2025'][1]}-{REF['cov2023'][1]})*'Headline'!B21"], "0.0", [None, None, None, "fytrise"]); fr = s.r-1
s.text("Approximation: growth in the share of hires covered from day one x the headline gain in points.")

# -- headline (cell addresses are used above, so keep the order)
s = Sheet("Headline", "Headline estimate and what it means", ["Effect of a community opening FYT on the rate at which new direct-care hires leave in their first year. Everybody hired counts, joined or not. Change a blue cell and the rest follows."], [58, 14, 14, 14, 62])
s.r = 5; s.header(["Estimate", "Best", "95% low", "95% high", "How the range was made"])
s.row(["Hazard ratio (rate of leaving, with FYT / without)", HR, LO, HI, "Range: lottery re-drawn 4,000 times, test inverted. Used for the headline; slightly the widest of the three"], "0.000", [None, "HR", "LO", "HI"], True)
s.row(["  same model, leave-one-community-out range", HR, H.get("jlo"), H.get("jhi"), "Jackknife over 24 communities, t with 23 df"], "0.000", [None, None, "JLO", "JHI"])
s.row(["  same model, ordinary model-based range", HR, H["lo"], H["hi"], "Cox information matrix"], "0.000", [None, None, "MLO", "MHI"])
s.row(["Change in the rate of leaving", "=B6-1", "=C6-1", "=D6-1", "Negative = fewer leave"], P0, [None, "chg", "chg_lo", "chg_hi"])
s.row(["p-value, lottery re-draw", L["p"], None, None, "Share of re-drawn lotteries with an effect at least this large"], PV, [None, "p_lot"])
s.row(["Hires in model", H["n"], None, None, "Hired 1/1/2023 to 9/30/2026"], N0, [None, "m_n"]); s.row(["First-year departures in model", H["events"]], N0, [None, "m_ev"])
s.sub("At 12 months, and per year"); s.header(["", "Best", "Smallest effect", "Largest effect", "Working"])
assert s.r == 16, s.r
s.row(["Hazard ratio", "=B6", "=D6", "=C6", "From above"], "0.000")
s.row(["12-month retention with FYT", S1, "=B17", "=B17", f"Kaplan-Meier, {len(now):,} hires since 1/1/2025 made after their community started, 23 communities still owned (95% {S1lo:.1%} to {S1hi:.1%})"], P1, [None, "S1"])
s.row(["12-month retention without FYT (estimated)", "=B17^(1/B16)", "=C17^(1/C16)", "=D17^(1/D16)", "Retention with FYT to the power 1 / hazard ratio"], P1, [None, "S0", "S0hi", "S0lo"])
s.row(["12-month departures per 100 hires, with FYT", "=100*(1-B17)", "=100*(1-C17)", "=100*(1-D17)"], "0.0", [None, "d1"]); s.row(["12-month departures per 100 hires, without FYT", "=100*(1-B18)", "=100*(1-C18)", "=100*(1-D18)"], "0.0", [None, "d0"])
s.row(["Gain at 12 months, people per 100 hires", "=100*(B17-B18)", "=100*(C17-C18)", "=100*(D17-D18)", "Percentage points"], "0.0", [None, "pts", "pts_lo", "pts_hi"], True)
s.row(["Direct-care hires per year", NHIRE, "=B22", "=B22", "10/1/2025 to 9/30/2026, 23 communities, rehires included"], N0, [None, "hires"])
s.row(["First-year departures prevented per year", "=B21/100*B22", "=C21/100*C22", "=D21/100*D22", "One year's hires, all 23 communities running. The range carries the uncertainty in the effect only"], N0, [None, "prev", "prev_lo", "prev_hi"], True)
for a in ("B6", "C6", "D6", "B17", "B22"): s.w[a].font = Font(name="Calibri", color="0000FF", bold=a[1:] == "6")
s.sub("If all of the gain went to people who joined"); s.header(["", "Value", "", "", "Working"])
s.row(["Share of new hires who join once FYT is running", take_all, None, None, "Hired after the community started and by 5/31/2026"], P1, [None, "takeall"])
s.row(["Gain per joiner, points", f"=B21/B{s.r-1}", None, None, "Upper reading: assumes non-joiners gain nothing"], "0.0", [None, "perj"])
s.sub("Cross-checks"); s.header(["", "Estimate", "95% low", "95% high", "Notes"])
s.row(["Straight-line model of 12-month retention, points", 100*LPM["b"], 100*LPM["lo"], 100*LPM["hi"], f"{LPM['n']:,} hires with a full year possible; hires in the 120 days before a start left out; range leaves out one community at a time"], "0.0", [None, "lpm"])
s.row(["Share of the lottery's assignment that happened", first, None, None, "H03 started two years early, H12 one year late"], P0); s.row(["Hazard ratio scaled up for those two", IVHR, None, None, "exp(ln(HR) / share above)"], "0.000", [None, "iv"])

# -- shared table of estimates
def est(s, rows, keyed={}):
    for e in rows:
        k = keyed.get((e["label"], e["term"]), "")
        s.row([e["label"], e["term"], e["n"], e["events"], e["hr"], e.get("jlo"), e.get("jhi"), e.get("jp"), e["lo"], e["hi"], e["p"], e.get("loo_lo"), e.get("loo_hi"), e["note"]], [None, None, N0, N0]+[PV]*9+[None], [None, None, None, None, k, k+"_lo", k+"_hi", k+"_p", None, None, k+"_mp"] if k else None, e["group"] == "Headline")
EH = ["Model", "Term", "Hires or staff", "Departures", "Hazard ratio", "95% low (leave-one-out)", "95% high (leave-one-out)", "p (leave-one-out)", "95% low (model)", "95% high (model)", "p (model)", "Lowest with one community out", "Highest with one community out", "Note"]
EW = [54, 30, 11, 11, 10]+[12]*8+[58]

s = Sheet("Shift", "Does FYT work only for evening and night hires?", ["The question is whether the two effects DIFFER, so the test is the ratio row, not whether each group is 'significant' alone. Ratio below 1 = larger effect for evening/night hires.",
     "Answer: not shown. The ratio's range includes 1 in every version of the evening/night against day test."], EW)
s.header(EH, True); kk = {}
for nm in ("lottery", "actual"):
    for lab, t, k in ((f"Shift test, one model, {nm} dates", "FYT, day hires", "day"), (f"Shift test, one model, {nm} dates", "Ratio, eve/night to day", "ratio"), (f"Shift effects, one model, {nm} dates", "FYT, evening/night hires", "en"), (f"Separate model, evening/night only, {nm} dates", "FYT", "sen"), (f"Separate model, day only, {nm} dates", "FYT", "sday"), (f"Gap between the two separate models, {nm} dates", "Ratio, eve/night to day", "sgap"), (f"Evening and night apart, {nm} dates", "Ratio, evening to day", "evr"), (f"Evening and night apart, {nm} dates", "Ratio, night to day", "ntr")): kk[(lab, t)] = f"{k}_{nm}"
est(s, [e for e in CHECKS if e["group"] == "Shift"], kk)
s.sub("Shift mix of current hires (10/1/2025 to 9/30/2026, 23 communities)"); s.header(["Shift at hire", "Share", "Hires"])
for v in ("Day", "Evening", "Night"): s.row([v, float((recent.shift_hire == v).mean()), int((recent.shift_hire == v).sum())], [None, P1, N0], [None, "dayshare"] if v == "Day" else None)

# -- Henry
s = Sheet("Henry's slides", "Henry's numbers rebuilt, and why ours differ", "Hires 7/1/2023 to 9/30/2025, still employed more than 365 days after hire (his rule). Slides 2 and 3 reproduce exactly and slide 4 to within two points; the difference is who is compared with whom.", [84, 14, 16, 60])
s.header(["Comparison", "People", "Reached 12 months", "What it shows"], True); q_ = [None, N0, P1, None]
s.row(["FYT graduates (slide 2)", HEN["n_grad"], HEN["grad"], "Matches slide 2: 88%"], q_, [None, "hg_n", "hg"]); s.row(["Never enrolled (slide 2)", HEN["n_never"], HEN["never"], "Matches slide 2: 44%"], q_, [None, "hn_n", "hn"])
s.row(["Gap on slide 2, points", None, f"=100*({REF['hg'][1]}-{REF['hn'][1]})", "His 43.6 points"], [None, None, "0.0"], [None, None, "gap"])
s.row(["Everyone who joined, finished or not", HEN["n_joined"], HEN["joined"], "Adding back joiners who dropped out, left, or attended under 10 sessions"], q_, [None, None, "hj"])
s.row(["Never enrolled AND still here when a typical mentee graduates (day %d)" % gmed, HEN["n_nv7"], HEN["nv7"], "Almost the same as graduates: lasting seven months is what the 88% measures"], q_, [None, "nv7_n", "nv7"], True)
s.row(["Earliest day after hire on which anyone graduated", gmin, None, "Nobody who left before this can be a graduate"], q_, [None, "gmin"]); s.row(["Typical (median) graduation day", gmed], q_, [None, "gmed"])
s.row(["Never enrolled, left before the earliest graduation day", HEN["n_nvgmin"], HEN["n_nvgmin"]/HEN["n_never"], "Share of the never-enrolled bar"], q_, [None, "ngone", "pgone"])
s.row(["Never enrolled because FYT was not open to them within 120 days of hire", HEN["closed"], HEN["closed"]/HEN["n_never"], "Share of the never-enrolled bar; mostly earlier hires, when retention was lower everywhere"], q_, [None, "nclosed", "pclosed"])
s.row(["Community already running: joined", HEN["n_oj"], HEN["oj"], "Same communities, same period, joiners still self-selected and still had to last 15+ days"], q_); s.row(["Community already running: did not join", HEN["n_on"], HEN["on"]], q_)
s.sub("Slide 4 and slide 5"); s.header(["Claim", "Henry", "Ours", "Note"])
s.row(["Evening/night effect, separate model, actual dates", -.31, SH["actual"]["sen"]["hr"]-1, "Ours uses his set-up with full controls; close to his. See Shift for the test he did not run"], P0, [None, "h_en", "our_en"]); s.row(["Day effect, separate model, actual dates", -.16, SH["actual"]["sday"]["hr"]-1], P0, [None, "h_day", "our_day"])
s.row(["Departures avoided", 328, "='Headline'!B23", "His: 753 graduates x 43.6 points, to date. Ours: per year, all 23 communities"], N0, [None, "h328"])
s.sub("Joiners against non-joiners with a fair clock (still self-selected)"); s.header(["", "Hires", "Hazard ratio", "Note"])
s.row(["FYT counted only from the day each person signed up, full controls", jo["n"], jo["hr"], f"95% {jo['lo']:.2f} to {jo['hi']:.2f}. Far larger than the lottery result: people who choose to join were more likely to stay anyway"], [None, N0, PV, None], [None, None, "jo"])

# -- checks
s = Sheet("Checks", "Every version of the estimate we ran", "Hazard ratios from Cox models with community and quarter effects and characteristics at hire, unless the label says otherwise. Below 1 = fewer leave. The Days 0 to 14 row and the two Longer-serving rows are tests where no direct effect is expected.", EW)
s.header(EH, True); C_ = {("Actual start dates (tracker), full controls", "FYT"): "asrun", ("Lottery dates, leaving out H03 and H12", "FYT"): "drop2", ("Current pay and hours in place of pay and hours at hire", "FYT"): "badpay", ("Effect by time from drawn start", "3+ quarters before"): "pretrend", ("Longer-serving staff who could not join, lottery dates", "FYT"): "inel", ("Longer-serving staff who could not join, actual dates", "FYT"): "inelA", ("All direct-care staff, any tenure, after the start", "FYT"): "allst",
     ("Pulse: respondents only, without the score", "FYT"): "pA", ("Pulse: same respondents, with the score", "FYT"): "pB", ("Pulse: same respondents, with the score", "Pulse score (per point)"): "pS"}
est(s, [e for e in CHECKS if e["group"] in ("Headline", "Check", "Staff outside FYT", "Pulse")], C_)
s.sub("Why the pulse score is not in the headline model"); s.header(["", "", "Count"])
for a, v, k in (("Hires in the headline model", H["n"], None), ("Reached day 90 by 9/30/2026 (sent the survey)", PUL["sent"], "psent"), ("Answered", PUL["got"], "pgot"), ("First-year departures in the headline model", PUL["dep"], "pdep"), ("  of which before day 90, so before any survey", PUL["dep90"], "pdep90")): s.row([a, None, v], N0, [None, None, k])
s.row([f"Change in pulse score when FYT opens (95% {PUL['lift_lo']:.2f} to {PUL['lift_hi']:.2f})", None, PUL["lift"]], R2, [None, None, "lift"])
s.text("The survey comes after most people sign up and FYT moves the score, so holding it constant removes part of what FYT does, and drops everyone who left before day 90 or did not answer.")

# -- models
s = Sheet("Models", "Full coefficients", "Cox models. Hazard ratio with model-based 95% range. Reference: H01, 2023 Q1, day shift, 40 hours, nursing assistant, no care experience, age 35. (1) headline; (2) actual dates; (3) shift test; (4) pulse respondents with score (its reference quarter is the one not listed).", [40]+[11]*12)
ms = [("(1)", bH, sH), ("(2)", b_as, s_as), ("(3)", bSh, sSh), ("(4)", bP, sP)]
s.header(["Term"]+[f"{n} {x}" for n, _, _ in ms for x in ("HR", "low", "high")], True)
terms = []; [terms.append(t) for _, b, _ in ms for t in b.index if t not in terms]
terms.sort(key=lambda t: (0 if "FYT" in t or t.startswith("Ratio") or t.startswith("Pulse") else 2 if t.startswith("Community") else 3 if t.startswith("Quarter") else 1))
for t in terms: s.row([t]+[v for _, b, e in ms for v in ((np.exp(b[t]), np.exp(b[t]-1.96*e[t]), np.exp(b[t]+1.96*e[t])) if t in b.index else (None,)*3)], PV)

# -- lottery
s = Sheet("Lottery", "The start-order lottery and what happened", ["Drawn order: COO memo 2023-041, May 19, 2023. Actual start: community tracker. Turnover = first-year V and I departures per person-year among staff in their first year.",
     f"Re-drawing the lottery gives start groups this different before the program {BAL:.0%} of the time, so the differences between starting groups are within what chance produces."], [9, 26, 18, 15, 15, 17, 10, 19, 19, 52])
s.header(["Code", "Community", "Care type", "Drawn start", "Actual start", "Followed the draw?", "Beds", "First-year turnover Jan-Jun 2023", "First-year turnover Jul 2023-Mar 2024", "Note"], True)
for c_ in drawn.sort_values(kind="stable").index:
    off = c_ in ("H03", "H12"); s.row([c_, trk.Community[c_], trk["Care type"][c_], drawn[c_].to_pydatetime(), actual[c_].to_pydatetime(), "NO" if off else "Yes", trk["Licensed beds"][c_], base[c_], after[c_], trk.Notes[c_] if isinstance(trk.Notes[c_], str) else None], [None, None, None, "mmm yyyy", "m/d/yyyy", None, N0, R2, R2, None], [None]*7+[f"b_{c_}", f"a_{c_}"], off)
s.text("Victory Terrace (H03) was moved up because exits were running high; they then fell. Coon Rapids (H12) also started high and fell by about a quarter over the same months, without FYT. That is why the headline uses drawn dates.")
s = Sheet("Lottery range", "How the headline range was made", "For each possible true hazard ratio, the share of 4,000 re-drawn lotteries that would look at least as far off as ours (two-sided). Values with p above 0.05 are inside the 95%% range. Uses a piecewise-exponential model, which gives %.3f against the Cox %.3f." % (L["point"], HR), [26, 16, 20])
s.header(["True hazard ratio", "p-value", "Inside 95% range?"], True)
for g_, p_ in zip(L["grid"], L["pv"]): s.row([g_, p_, "Yes" if p_ > .05 else "No"], [R2, PV, None])

# -- decisions
s = Sheet("Decisions", "Calls made, and why", "Made without checking back, as asked. Each can be reversed in the code.", [34, 62, 70])
s.header(["Question", "What was done", "Why, and what difference it makes"], True)
for x in (("Who counts as having FYT?", "Every hire in a community from its DRAWN start, if still within 120 days of hire, joined or not", "Joining is a choice; the lottery is not. This is the only comparison nobody's judgment touched"),
    ("Two communities broke the draw", "Kept at their drawn dates (H03 July 2025, H12 January 2024)", f"Actual dates give {asrun['FYT']['hr']:.2f}, leaving both out {drop2['FYT']['hr']:.2f}, against {HR:.2f}. Actual dates credit FYT with H03's fall from a peak"),
    ("Pay and hours", "At hire, not current", "Current pay includes step increases earned by staying. Using it wipes out the effect by construction (Checks)"),
    ("General increase, 7/1/2024", "Handled by the calendar-quarter effects", "It reached every community on the same day"),
    ("Pulse score", "Run separately, not in the headline", "Measured after FYT begins, only for people still here at day 90 who answered"),
    ("What is turnover?", "V and I codes within 365 days; N1 and N3 censored", "Company definition. 66 Sauk Rapids (H20) staff moved to the new owner; they did not quit"),
    ("Sauk Rapids, sold 6/30/2025", "In the model until the sale; out of the per-year figures", "The second grant covers 23 communities, not 24"),
    ("Rehires", "A second spell is a new hire (200 people in the file)", "The manual lets rehires join. First spells only: see Checks"),
    ("Enrollment and pulse files", "Matched to the right spell by date as well as employee number", "Employee number alone double-counts rehires"),
    ("Blank care experience", "Own category", "187 rows in the file, application not on file"),
    ("Transfers", "Community at hire", "The lottery assigned the community where the person was hired"),
    ("2022 hires", "Not in the headline; corrected estimate for the retention table", "2022 hires who left before 1/1/2023 are not in the HRIS. Adding the rest to the model: see Checks"),
    ("Range for the headline", "Lottery re-draw, slightly the widest of three", "It rests only on the drawing of slips. With 24 communities the leave-one-out range can be too narrow")): s.row(list(x))

# -- memo numbers: every figure quoted in the memo, linked to its cell
MEMO = [l.rstrip("\n").split("|") for l in """Headline|Rate of leaving, change (17 percent lower)|chg
Headline|Range, small end|chg_hi
Headline|Range, large end|chg_lo
Headline|Still here at 12 months with FYT (60 of 100)|S1
Headline|Still here at 12 months without FYT (54 of 100)|S0
Headline|More staying per 100 (6)|pts
Headline|  low end of range|pts_lo
Headline|  high end of range|pts_hi
Headline|Departures by month 12 per 100 hires, with FYT (40)|d1
Headline|Departures by month 12 per 100 hires, without FYT (46)|d0
Headline|Direct-care hires a year (about 1,430)|hires
Headline|First-year departures prevented a year (about 85)|prev
Headline|  low end of range|prev_lo
Headline|  high end of range|prev_hi
Headline|Hires in the model|m_n
Headline|First-year departures in the model|m_ev
Headline|Gain per joiner if joiners got all of it, points|perj
Headline|Share of new hires who join once FYT is running|takeall
Headline|Actual start dates instead of drawn (24 percent lower = 0.76)|asrun
Headline|Leaving out both communities (20 percent lower = 0.80)|drop2
Headline|Coon Rapids first-year turnover, Jan-Jun 2023|b_H12
Headline|Coon Rapids first-year turnover, Jul 2023-Mar 2024 (28 percent lower)|a_H12
Retention|2022, corrected estimate|r2022
Retention|2022, low|rl2022
Retention|2022, high|ru2022
Retention|2022, as on Henry's slide|h2022
Retention|2023|r2023
Retention|2023, low|rl2023
Retention|2023, high|ru2023
Retention|2023, as on Henry's slide|h2023
Retention|2024|r2024
Retention|2024, low|rl2024
Retention|2024, high|ru2024
Retention|2024, as on Henry's slide|h2024
Retention|2025|r2025
Retention|2025, low|rl2025
Retention|2025, high|ru2025
Retention|2025, as on Henry's slide|h2025
Retention|Hires in extract, 2022|rn2022
Retention|Hires, 2023|rn2023
Retention|Hires, 2024|rn2024
Retention|Hires, 2025|rn2025
Retention|Hired Jan-Jun 2023, pre-program baseline|H1
Retention|Rise 2023 to 2025, points (14)|rise
Retention|  of which FYT, points (about 4)|fytrise
Retention|Seven communities without FYT, 2023 hires|late2023
Retention|Seven communities without FYT, 2024 hires|late2024
Shift|Day hires, one model (12 percent lower = 0.88)|day_lottery
Shift|Evening/night hires, one model (21 percent lower = 0.79)|en_lottery
Shift|Gap test, ratio|ratio_lottery
Shift|Gap test, low|ratio_lottery_lo
Shift|Gap test, high|ratio_lottery_hi
Shift|Gap test, p|ratio_lottery_p
Shift|Day hires, separate model (2 percent lower = 0.98)|sday_lottery
Shift|Evening/night hires, separate model (25 percent lower = 0.75)|sen_lottery
Shift|Gap between separate models, p|sgap_lottery_p
Shift|Henry, evening/night|h_en
Shift|Henry, day|h_day
Shift|Evening hires against day hires, ratio|evr_lottery
Shift|Night hires against day hires, ratio|ntr_lottery
Shift|Share of current hires on days (46 percent)|dayshare
Profile|Hires since January 2023|n_new
Profile|Joined|g_join
Profile|Could have joined, did not|g_not
Profile|Left before they could sign up|g_early
Profile|Still inside sign-up window|g_open
Profile|FYT not open to them|g_closed
Profile|Share joining, window closed|take
Profile|Care experience, joiners|p_exp_j
Profile|Care experience, non-joiners|p_exp_n
Profile|40 hours a week, joiners|p_40_j
Profile|40 hours a week, non-joiners|p_40_n
Profile|Hired through Sep 2025, all|x_n
Profile|  joined|x_nj
Profile|  could have, did not|x_nn
Profile|  left before they could sign up|x_ne
Profile|  FYT not open|x_nc
Profile|Left within 12 months, all|x_l
Profile|  joined|x_lj
Profile|  could have, did not|x_ln
Profile|  left before they could sign up|x_le
Profile|  FYT not open|x_lc
Profile|Share who left, all|x_p
Profile|  joined|x_pj
Profile|  could have, did not|x_pn
Profile|  left before they could sign up|x_pe
Profile|  FYT not open|x_pc
Profile|Leavers gone by day 90, all|x_90
Profile|  joined|x_90j
Profile|  could have, did not|x_90n
Profile|  left before they could sign up|x_90e
Profile|  FYT not open|x_90c
Henry|Graduates at 12 months (88 percent)|hg
Henry|Never enrolled at 12 months (44 percent)|hn
Henry|Gap (44 points)|gap
Henry|Never enrolled, gone before the earliest graduation|pgone
Henry|Earliest graduation, days after hire|gmin
Henry|Typical graduation, days after hire|gmed
Henry|Never enrolled, still here then, reached 12 months (87 percent)|nv7
Henry|Never enrolled because FYT was not open (60 percent)|pclosed
Henry|Departures avoided on slide 5|h328
Pulse|Hires who answered|pgot
Pulse|First-year departures before day 90|pdep90
Pulse|First-year departures|pdep
Pulse|Effect among respondents, without the score (27 percent lower = 0.73)|pA
Pulse|Effect among respondents, with the score (21 percent lower = 0.79)|pB
Checks|With current pay and hours (effect vanishes)|badpay
Checks|Longer-serving staff, drawn dates (18 percent higher)|inel
Checks|  low|inel_lo
Checks|  high|inel_hi
Checks|Longer-serving staff, actual dates (3 percent higher)|inelA
Checks|Total direct-care turnover (no change)|allst
Checks|  low|allst_lo
Checks|  high|allst_hi""".splitlines()]
ws = wb["Memo numbers"]; wb.remove(ws); s = Sheet("Memo numbers", "Where each number in the memo comes from", "Values are live links to the sheet and cell shown. Hazard ratios: 1 minus the ratio is the percent reduction quoted in the memo.", [14, 70, 14, 26, 10]); wb.move_sheet("Memo numbers", -(len(wb.sheetnames)-2))
s.header(["Part of memo", "Number", "Value", "Sheet", "Cell"], True)
for a, b_, k in MEMO: sh, ce, ff = REF[k]; s.row([a, b_, f"='{sh.replace(chr(39), chr(39)*2)}'!{ce}", sh, ce], [None, None, ff, None, None])
wb.remove(wb["Read me"]); s = Sheet("Read me", "First Year Together and turnover: results workbook", ["Ticket AR-2026-0387. Supports the two-page memo to Judy Contreras. HRIS status as of 9/30/2026. Built by FYT_turnover_analysis.py."], [26, 100]); wb.move_sheet("Read me", -(len(wb.sheetnames)-1))
s.header(["Sheet", "What is in it"])
for a, b_ in (("Memo numbers", "Every number in the memo, linked to its source cell"), ("Profile", "Request 1: who was hired, who joined, who did not"), ("Exits", "Request 1: how many left, when and why"), ("Retention by hire year", "Request 2: 2022 to 2025, with the 2022 problem"), ("Headline", "Request 3: the estimate, its range, 12 months, departures prevented per year"), ("Shift", "Request 4: the evening/night question"), ("Henry's slides", "His figures rebuilt and reconciled with ours"), ("Checks", "Alternative versions, staff outside FYT, pulse score"), ("Models", "All coefficients, four main models"), ("Lottery", "Drawn and actual start by community, turnover before the program"), ("Lottery range", "How the headline range was made"), ("Decisions", "Judgment calls and reasons")): s.row([a, b_])
s.sub("Terms"); 
for a, b_ in (("Hazard ratio", "Rate of leaving with FYT divided by the rate without, at the same point in the first year. 0.83 = 17 percent lower. It is not the same as 17 percent fewer leavers by month 12"), ("95% range", "Values the data do not rule out at the usual 5 percent level"), ("Drawn / lottery dates", "Start dates from the May 18, 2023 drawing"), ("Leave-one-out", "Range from refitting 24 times, each time without one community")): s.row([a, b_])
f = OUT/"FYT_turnover_results.xlsx"; wb.save(f)
if shutil.which("soffice"):      # store calculated values so previewers show them
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", t, str(f)], capture_output=True)
        if (Path(t)/f.name).exists(): shutil.copy(Path(t)/f.name, f)
KEY["checks"] = CHECKS
if A.json: Path(A.json).write_text(json.dumps(KEY, default=lambda o: o.item() if hasattr(o, "item") else str(o), indent=1))
print("done")
