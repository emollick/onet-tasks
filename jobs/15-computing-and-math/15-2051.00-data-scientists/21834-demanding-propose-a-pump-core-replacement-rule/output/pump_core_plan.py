#!/usr/bin/env python3
"""
pump_core_plan.py - pump core change rule, five-year plan and shelf stock.

Reads the record files in one folder, rebuilds the history of every core, fits how
new and rebuilt cores fail against run hours, tests change rules by simulation,
and writes the Excel workbook.

    python pump_core_plan.py --inputs inputs --output output/pump_core_plan.xlsx

Needs Python 3.9+ with: pandas, numpy, scipy, openpyxl, pypdf.
Runs in about ten minutes. Add --sims 100 for a quick look.

TO RUN IT AGAIN NEXT SUMMER
  1. Put the new exports in the folder under the same file names and columns.
  2. Change the SETTINGS block below: dates, plan years (keep five), prices, limits,
     file names, and REBUILDS_BACK.
  3. Run it. It stops with a message if the core records do not chain together,
     if a meter runs backwards, or if the claims letter does not add up.
  4. Look at the "Fit and checks" sheet before you use the numbers. If the
     expected and actual counts have drifted apart, the pattern has changed.
  New bench wording: if Nathan uses new phrases for assembly faults on rebuilt
  cores, add them to ASSEMBLY_FAULT.
"""
import argparse, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import minimize

# ============================================================ SETTINGS
WORK_ORDERS = "work_orders.csv"
METER_READS = "meter_reads.csv"
OPENING     = "opening_register_2015-07-01.csv"
SITES       = "sites.csv"
BENCH       = "bench_log.xlsx"            # first sheet teardowns; sheet "On hand ..." for stock
RATES       = "rates_2026.xlsx"
CLAIMS_PDF  = "backup_claims_letter.pdf"

RECORDS_START = pd.Timestamp("2015-07-01")
DATA_END      = pd.Timestamp("2026-07-31")  # last day covered by the work orders
PLAN_YEARS    = [2027, 2028, 2029, 2030, 2031]

PRICE_NEW, PRICE_REBUILT = 1885.0, 960.0    # Walcott WQ-26418
AUTHORITY_SHARE = 10000.0                   # first $ of each backup loss from 1/1/2027
VAC_MINIMUM_HRS = 4.0                       # billed each time the truck is called

LIMIT_SPEND, LIMIT_PLANNED, LIMIT_UNPLANNED, LIMIT_UNPLANNED_FROM = 200000, 24, 35, 2029
LIMIT_STOCKOUT = 0.05
SEASON = ((4, 15), (11, 15))                # planned changes only between these dates
PLANNED_DONE_BY_WEEK = 16                   # weeks after April 15 to finish the list

HOURS_LIMIT = 1500      # change a new core that would pass this many hours by December 31
REUSE_LIMIT = 1000      # a good core pulled on a call-out goes back on the shelf below this

LEAD_WEEKS = 10                             # new cores, from receipt of order
MEETING_MONTHS = (1, 4, 7, 10)              # third Thursday; order goes out next business day
BENCH_WEEKS = 2                             # longest time a good core sits on the bench (13 days)
REBUILDS_BACK = pd.Timestamp("2026-09-25")  # cores out for rebuild are all back by (5-8 weeks)

# the ten-year rule as it is run now, for the "carry on" comparison
TEN_YEAR_PER_YEAR = 25
TEN_YEAR_DONE_THIS_YEAR = None              # None = count from the work orders

# wording on the bench log
ASSEMBLY_FAULT = r"Connector pin|splice opened|cut on assembly|in new stator|Housing joint|not seated"
AMPS_PULL_WAS_GOOD = r"Amps normal|Could not repeat"
JAM_FINDING = r"wipes|Wipes|string|Rag|toy"
SEED = 20260811
# ============================================================ end of settings

YR = 365.25


def stop(msg):
    sys.exit("STOPPED: " + msg)


# ------------------------------------------------------------ 1. read and check
def read_claims(path):
    from pypdf import PdfReader
    text = "\n".join(p.extract_text() for p in PdfReader(str(path)).pages)
    rows = re.findall(r"(\d\d-\d{4})\s+(\d\d/\d\d/\d{4})\s+(GP-\d{4})\s+([\d,]+\.\d\d)", text)
    c = pd.DataFrame(rows, columns=["wo_no", "call", "site_id", "loss"])
    c["loss"] = c.loss.str.replace(",", "").astype(float)
    t = re.search(r"(\d+) claims\s+([\d,]+\.\d\d)", text)
    if not t or int(t[1]) != len(c) or abs(float(t[2].replace(",", "")) - c.loss.sum()) > .01:
        stop("claims letter: rows read do not match the letter's own count and total")
    return c


def load(folder):
    f = Path(folder)
    d = dict(
        sites=pd.read_csv(f / SITES, parse_dates=["connected"]),
        wo=pd.read_csv(f / WORK_ORDERS, parse_dates=["date"]),
        reads=pd.read_csv(f / METER_READS, parse_dates=["read_date"]),
        opening=pd.read_csv(f / OPENING, parse_dates=["core_installed"]),
        bench=pd.read_excel(f / BENCH, sheet_name=0),
        claims=read_claims(f / CLAIMS_PDF))
    x = pd.ExcelFile(f / BENCH)
    d["onhand"] = x.parse([n for n in x.sheet_names if n.lower().startswith("on hand")][-1])
    r = pd.read_excel(f / RATES, header=None).dropna(subset=[2])
    r = {str(a).strip().lower(): v for a, v in zip(r[0], r[2])}
    g = lambda k: float(next(v for n, v in r.items() if n.startswith(k)))
    d["rate"] = dict(reg=g("labor, regular"), ot=g("labor, overtime"),
                     disp=g("dispatch"), vac=g("vacuum truck"))
    if d["wo"].date.max() > DATA_END:
        stop("work orders run past DATA_END")
    return d


# ------------------------------------------------------------ 2. run hours and core histories
def hour_curves(d):
    """Run hours at each station, stitched across panel replacements (meter restarts at 0)."""
    pts = {k: [] for k in d["sites"].site_id}
    for r in d["opening"].itertuples():
        pts[r.site_id] += [(r.core_installed, 0, r.panel_meter_at_install, 0),
                           (RECORDS_START, 0, r.panel_meter_2015_07_01, 0)]
    for r in d["reads"].itertuples():
        pts[r.site_id].append((r.read_date, 1, r.panel_meter, 0))
    for r in d["wo"].itertuples():
        if r.closing_code == "NEW":
            pts[r.site_id].append((r.date, 0, 0.0 if pd.isna(r.panel_meter) else r.panel_meter, 0))
        elif pd.notna(r.panel_meter):
            pts[r.site_id].append((r.date, 2, r.panel_meter, int(r.closing_code == "PANEL")))
        elif r.closing_code == "PANEL":
            stop(f"{r.wo_no}: panel replaced but no old meter reading")
    out = {}
    for k, v in pts.items():
        v.sort(key=lambda t: t[:3])
        off, dd, hh = 0.0, [], []
        for day, _, reading, new_panel in v:
            h = reading + off
            if hh and h < hh[-1] - 1:
                stop(f"{k}: meter runs backwards at {day.date()}")
            dd.append(day.toordinal()); hh.append(max(h, hh[-1] if hh else h))
            if new_panel:
                off += reading
        out[k] = (np.array(dd, float), np.array(hh))
    return out


def hours_at(curve, day):
    x, (dd, hh) = day.toordinal(), curve
    if x <= dd[-1]:
        return float(np.interp(x, dd, hh))
    back = max(dd[0], dd[-1] - 365)             # carry the last year's pace forward
    if dd[-1] == back:
        return float(hh[-1])
    return float(hh[-1] + (hh[-1] - np.interp(back, dd, hh)) / (dd[-1] - back) * (x - dd[-1]))


def core_stays(d, curves):
    """One row for each time a core sat in a station. Hours follow the serial number."""
    b = d["bench"].set_index("WO no.")
    cur, stays = {}, []
    for r in d["opening"].itertuples():
        cur[r.site_id] = dict(site=r.site_id, serial=r.core_serial, t_in=r.core_installed,
                              t_obs=RECORDS_START, how="OPENING")
    for r in d["wo"].sort_values(["date", "wo_no"]).itertuples():
        if isinstance(r.core_out, str):
            c = cur[r.site_id]
            if c["serial"] != r.core_out:
                stop(f"{r.wo_no}: {r.core_out} pulled from {r.site_id}, records say {c['serial']}")
            c.update(t_out=r.date, code=r.closing_code, wo=r.wo_no, after=r.after_hours,
                     finding=b.at[r.wo_no, "Finding"], goes=b.at[r.wo_no, "Goes to"])
            stays.append(c)
        if isinstance(r.core_in, str):
            cur[r.site_id] = dict(site=r.site_id, serial=r.core_in, t_in=r.date, t_obs=r.date,
                                  how=r.closing_code)
    for c in cur.values():
        c.update(t_out=DATA_END, code="IN PLACE"); stays.append(c)
    s = pd.DataFrame(stays)
    h = lambda col: np.array([hours_at(curves[a], t) for a, t in zip(s.site, s[col])])
    s["h_in"], s["h_obs"], s["h_out"] = h("t_in"), h("t_obs"), h("t_out")
    s = s.sort_values(["serial", "t_in"]).reset_index(drop=True)
    run, days = s.h_out - s.h_in, (s.t_out - s.t_in).dt.days
    s["prior"] = run.groupby(s.serial).cumsum() - run
    prior_days = days.groupby(s.serial).cumsum() - days
    s["a0"], s["a1"] = s.prior + s.h_obs - s.h_in, s.prior + run
    s["y0"], s["y1"] = (prior_days + (s.t_obs - s.t_in).dt.days) / YR, (prior_days + days) / YR
    s["rebuilt"] = s.serial.str.contains(r"-R\d")
    fnd = s.finding.fillna("")
    s["end"] = np.select(
        [s.code == "IN PLACE", s.code == "10YR", (s.code == "AMPS") & fnd.str.contains(AMPS_PULL_WAS_GOOD),
         s.code == "AMPS", s.goes == "Shelf"], ["in place", "age", "amps good", "amps bad", "good core"], "worn")
    s["assembly"] = (s.end == "worn") & s.rebuilt & fnd.str.contains(ASSEMBLY_FAULT)
    return s


def yearly_pace(curves, sites):
    """Run hours a year now: mean of the last two June-to-June years, or the last one if use changed."""
    e = pd.Timestamp(DATA_END.year, 6, 1)
    p = pd.DataFrame({k: [hours_at(c, e - pd.DateOffset(years=i)) - hours_at(c, e - pd.DateOffset(years=i + 1))
                          for i in (0, 1)] for k, c in curves.items()}, index=["last", "before"]).T
    same = (p["last"] / p.before.clip(lower=5)).between(.67, 1.5)
    return pd.Series(np.where(same, p.mean(axis=1), p["last"]), p.index).clip(lower=5).loc[sites.site_id]


# ------------------------------------------------------------ 3. how cores fail
def fit_weibull(a0, a1, e, start):
    """Weibull in hours, allowing for cores already part-worn when records began."""
    a1 = np.maximum(a1, .1)
    f = lambda p: -(np.sum(p[0] - p[1] + (np.exp(p[0]) - 1) * (np.log(a1[e]) - p[1]))
                    - np.sum((a1 / np.exp(p[1])) ** np.exp(p[0]) - (np.maximum(a0, 0) / np.exp(p[1])) ** np.exp(p[0])))
    r = minimize(f, np.log(start), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-5, fatol=1e-5))
    return np.exp(r.x), -r.fun


def fit_assembly(a0, a1, e, start=(.35, 170.)):
    """Share of rebuilt cores with an assembly fault, and the mean hours at which it shows."""
    a1 = np.maximum(a1, .1)
    def f(p):
        q, m = 1 / (1 + np.exp(-p[0])), np.exp(p[1])
        sv = lambda t: 1 - q + q * np.exp(-t / m)
        return -(np.sum(np.log(q / m) - a1[e] / m) + np.log(sv(a1[~e])).sum() - np.log(sv(a0)).sum())
    r = minimize(f, [np.log(start[0] / (1 - start[0])), np.log(start[1])], method="Nelder-Mead")
    return 1 / (1 + np.exp(-r.x[0])), np.exp(r.x[1])


def fit_all(s):
    n, r = s[~s.rebuilt], s[s.rebuilt]
    (kn, ln), _ = fit_weibull(n.a0.values, n.a1.values, n.end.isin(["worn", "amps bad"]).values, (3.5, 1750))
    (kw, lw), _ = fit_weibull(r.a0.values, r.a1.values, ((r.end == "worn") & ~r.assembly).values, (1.3, 1300))
    q, m = fit_assembly(r.a0.values, r.a1.values, r.assembly.values)
    yrs = ((s.t_out - s.t_obs).dt.days / YR).sum()
    return dict(kn=kn, ln=ln, kw=kw, lw=lw, q=q, m=m, good=(s.end == "good core").sum() / yrs)


def cum_new(p, a):
    return (a / p["ln"]) ** p["kn"]


def cum_reb(p, a):
    return (a / p["lw"]) ** p["kw"] - np.log(1 - p["q"] + p["q"] * np.exp(-a / p["m"]))


def age_test(s):
    """With hours known, does calendar age add anything? Returns age effect per year and its error."""
    n = s[~s.rebuilt]; g = (np.arange(40) + .5) / 40
    e = n.end.isin(["worn", "amps bad"]).values
    a = np.maximum(n.a0.values[:, None] + g * (n.a1 - n.a0).values[:, None], .1) / 1000
    y = n.y0.values[:, None] + g * (n.y1 - n.y0).values[:, None]
    da, a1, y1 = (n.a1 - n.a0).values / 1000, np.maximum(n.a1.values, .1) / 1000, n.y1.values
    f = lambda p: -((p[0] + (np.exp(p[0]) - 1) * np.log(a1) + p[1] + p[2] * y1)[e].sum()
                    - (np.exp(p[0] + (np.exp(p[0]) - 1) * np.log(a) + p[1] + p[2] * y).mean(1) * da).sum())
    r = minimize(f, [1.2, -2, 0], method="BFGS")
    return r.x[2], float(np.sqrt(r.hess_inv[2, 2]))


# ------------------------------------------------------------ 4. what each job costs
def job_costs(d, s):
    w, r = d["wo"].copy(), d["rate"]
    w["labor"] = w.reg_labor_hrs * r["reg"] + w.ot_labor_hrs * r["ot"]      # man-hours already
    w["vac"] = w.vac_truck_hrs.clip(lower=VAC_MINIMUM_HRS).fillna(0)
    w["claim"] = w.wo_no.map(d["claims"].set_index("wo_no").loss)
    p = w[w.closing_code == "PUMP"].copy()
    p["good"] = p.wo_no.map(s.dropna(subset=["wo"]).set_index("wo").end) == "good core"
    pl = w[w.wo_type == "PLANNED"]
    jam = w[w.closing_code == "JAM"]
    fnd = p.wo_no.map(d["bench"].set_index("WO no.").Finding)
    jp = p[p.good & fnd.str.contains(JAM_FINDING)]
    side = lambda k: dict(reg=k.reg_labor_hrs.mean(), ot=k.ot_labor_hrs.mean(), vac=k.vac.mean())
    share = p.claim.dropna().clip(upper=AUTHORITY_SHARE)
    return dict(plan=side(pl), worn=side(p[~p.good]), good=side(p[p.good]), jam=side(jam),
                calls=len(p), claims=len(share), share=share.mean(), shares=share.values,
                other_claims=int(w.claim.notna().sum() - len(share)), r=r,
                jam_day=((jam.after_hours == "N").sum(), (jp.after_hours == "N").sum()),
                jam_night=((jam.after_hours == "Y").sum(), (jp.after_hours == "Y").sum()),
                good_night=int((p[p.good].after_hours == "Y").sum()), good_all=int(p.good.sum()))


def unit(c, k, claim=True):
    r, j = c["r"], c[k]
    return (j["reg"] * r["reg"] + j["ot"] * r["ot"] + r["disp"] + j["vac"] * r["vac"]
            + (c["claims"] / c["calls"] * c["share"] if claim and k in ("worn", "good") else 0))


def long_run(p, c):
    """Cost per 1,000 run hours if one core type were used for good, by hours limit."""
    a = np.arange(0, 6001, 5.)
    sn, sr = np.exp(-cum_new(p, a)), np.exp(-cum_reb(p, a))
    area = lambda sv: np.concatenate([[0], np.cumsum((sv[1:] + sv[:-1]) / 2 * 5)])
    an, ar = area(sn), area(sr)
    cf, cp = unit(c, "worn"), unit(c, "plan")
    with np.errstate(divide="ignore"):
        g = ((cf + PRICE_NEW) * (1 - sn) + (cp + PRICE_NEW) * sn) / an * 1000
        gr = ((cf + PRICE_REBUILT) * (1 - sr) + (cp + PRICE_REBUILT) * sr) / ar * 1000
    i = int(np.argmin(g[1:])) + 1
    left = lambda sv, ar_, h: (ar_[-1] - ar_[int(h / 5)]) / sv[int(h / 5)]
    return dict(a=a, g=g, gr=gr, best=a[i], g_best=g[i], g_fail=g[-1], r_fail=gr[-1],
                r_best=gr[1:].min(), life_new=an[-1], life_reb=ar[-1], r_free=cf / ar[-1] * 1000,
                left_new=lambda h: left(sn, an, h), left_reb=lambda h: left(sr, ar, h),
                fail_new=lambda h: 1 - sn[int(h / 5)], fail_reb=lambda h: 1 - sr[int(h / 5)])


# ------------------------------------------------------------ 5. simulate the fleet
def simulate(state, boot, c, nsim, rule="hours", limit=HOURS_LIMIT, cap=LIMIT_PLANNED, per_week=None,
             plan_rebuilt=0., call_rebuilt=0., reuse=REUSE_LIMIT, amps_catch=0., good_factor=1.,
             include_rebuilt=False, seed=SEED):
    """Week by week from DATA_END to the end of the plan. Every run uses a different
    bootstrap fit, so the ranges include doubt about the failure rates as well as luck.
    Returns yearly counts [planned, worn, good, new cores charged, rebuilt charged, amps, $, claims $]
    and weekly shelf draws and returns."""
    rng = np.random.default_rng(seed)
    weeks = pd.date_range(DATA_END + pd.Timedelta(days=1), f"{PLAN_YEARS[-1]}-12-31", freq="7D")
    y0 = weeks[0].year; ny = PLAN_YEARS[-1] - y0 + 1
    wk_in = np.array([(d - pd.Timestamp(d.year, *SEASON[0])).days / 7 for d in weeks])
    season_len = (pd.Timestamp(2027, *SEASON[1]) - pd.Timestamp(2027, *SEASON[0])).days / 7
    n, pace = len(state["hours"]), state["pace"]; step = pace * 7 / YR
    yr_end = np.array([(pd.Timestamp(d.year, 12, 31) - d).days / YR for d in weeks])
    cnt = np.zeros((nsim, ny, 8)); draw = np.zeros((nsim, len(weeks)), np.int16); back = draw.copy()
    u_plan, u_worn, u_good = unit(c, "plan"), unit(c, "worn", False), unit(c, "good", False)
    per_week = per_week or max(1.5, cap / PLANNED_DONE_BY_WEEK)
    for q in range(nsim):
        p = boot[q % len(boot)]
        a, r, yrs = state["hours"].copy(), state["rebuilt"].copy(), state["in_place"].copy()
        shelf = [(0., x, 1) for x in rng.permutation([0] * state["shelf_new"] + [1] * state["shelf_reb"])]
        shelf += [(0., 1, 1)] * state["out_reb"]
        p_claim = rng.beta(c["claims"] + .5, c["calls"] - c["claims"] + .5)
        done, u = 0, rng.random((len(weeks), n))
        for i, d in enumerate(weeks):
            y = d.year - y0
            if i == 0: done = state["ten_done"]
            elif d.year != weeks[i - 1].year: done = 0
            b = a + step
            dh = np.where(r, cum_reb(p, b) - cum_reb(p, a), cum_new(p, b) - cum_new(p, a))
            pf = 1 - np.exp(-dh); a = b; yrs = yrs + 7 / YR
            worn = u[i] < pf; good = ~worn & (u[i] < pf + p["good"] * good_factor * 7 / YR)
            for j in np.flatnonzero(worn | good):
                if worn[j] and amps_catch and y and not r[j] and rng.random() < amps_catch:
                    a[j], r[j], yrs[j] = 0, 0, 0
                    cnt[q, y, 5] += 1; cnt[q, y, 3] += 1; cnt[q, y, 6] += u_plan; continue
                h, rb, paid = shelf.pop(0) if shelf else (0., int(rng.random() < call_rebuilt), 1)
                draw[q, i] += 1
                cnt[q, y, 1 if worn[j] else 2] += 1
                cnt[q, y, 4 if rb else 3] += paid
                cnt[q, y, 6] += u_worn if worn[j] else u_good
                if rng.random() < p_claim: cnt[q, y, 7] += c["shares"][rng.integers(len(c["shares"]))]
                if good[j] and (r[j] or a[j] < reuse):
                    shelf.append((a[j], int(r[j]), 0)); back[q, i] += 1
                a[j], r[j], yrs[j] = h, rb, 0
            while len(shelf) < 13: shelf.append((0., int(rng.random() < call_rebuilt), 1))
            if not 0 <= wk_in[i] <= season_len or cap == 0: continue
            if rule == "ten":
                target = min(cap, int(cap * (wk_in[i] + 1) / season_len) + 1)
                score = np.where(yrs >= 10, yrs, -1.)
            elif y == 0: continue                       # new rule starts with the first plan year
            else:
                target = min(cap, int(per_week * (wk_in[i] + 1)))
                score = a + pace * yr_end[i]            # hours it would reach by December 31
                score = np.where((score >= limit) & (r == 0), score, -1.)
                if include_rebuilt:                     # rank everything by chance of failing in a year
                    f = np.where(r, cum_reb(p, a + pace) - cum_reb(p, a), cum_new(p, a + pace) - cum_new(p, a))
                    score = np.where(f > .1, f, -1.)
            while done < target:
                j = int(np.argmax(score))
                if score[j] < 0: break
                rb = int(rng.random() < plan_rebuilt)
                a[j], r[j], yrs[j], score[j] = 0, rb, 0, -1
                done += 1; cnt[q, y, 0] += 1; cnt[q, y, 4 if rb else 3] += 1; cnt[q, y, 6] += u_plan
    cnt[:, :, 6] += cnt[:, :, 3] * PRICE_NEW + cnt[:, :, 4] * PRICE_REBUILT + cnt[:, :, 7]
    return dict(cnt=cnt, draw=draw, back=back, weeks=weeks, years=list(range(y0, PLAN_YEARS[-1] + 1)))


# ------------------------------------------------------------ 6. shelf
def order_dates():
    out = []
    for y in range(DATA_END.year, PLAN_YEARS[-1] + 2):
        for m in MEETING_MONTHS:
            first = pd.Timestamp(y, m, 1)
            mt = first + pd.Timedelta(days=(3 - first.dayofweek) % 7 + 14)
            if mt > DATA_END: out.append((mt, mt + pd.offsets.BDay(1), mt + pd.offsets.BDay(1) + pd.Timedelta(weeks=LEAD_WEEKS)))
    return out


def peak_need(sim, start, stop_, returns=True):
    """Most cores out of the shelf at once, net of good ones back from the bench, start to stop_."""
    w = sim["weeks"]; k = (w >= start - pd.Timedelta(days=3)) & (w < stop_ - pd.Timedelta(days=3))
    net = sim["draw"][:, k].astype(int)
    if returns:
        net = net - np.pad(sim["back"][:, k], ((0, 0), (BENCH_WEEKS, 0)))[:, :net.shape[1]]
    return np.maximum(np.cumsum(net, axis=1).max(axis=1), 0)


def shelf_table(sim):
    o, rows = order_dates(), []
    for (mt, po, dl), (_, _, dl2) in zip(o, o[1:]):
        if dl2 > sim["weeks"][-1]: break
        x = peak_need(sim, po, dl2); z = peak_need(sim, dl, dl2)
        s95 = int(np.ceil(np.quantile(x, 1 - LIMIT_STOCKOUT, method="higher")))
        rows.append(dict(meeting=mt, order=po, delivery=dl, covers_to=dl2, mean=x.mean(), level=s95,
                         after=int(np.quantile(z, 1 - LIMIT_STOCKOUT, method="higher")),
                         with6=(z > 6).mean(), no_returns=int(np.quantile(peak_need(sim, po, dl2, False), .95, method="higher"))))
    return pd.DataFrame(rows)


# ------------------------------------------------------------ 7. which station in which year
def station_plan(fleet, p):
    """Walk forward assuming each core lasts until its turn. Slots freed by earlier failures
    go to the next station in line, which is why a ranked reserve list is also given."""
    h = fleet.hours.copy(); newish = ~fleet.rebuilt.copy(); at = DATA_END
    plan, reserve = [], []
    for y in PLAN_YEARS:
        end = pd.Timestamp(y, 12, 31)
        proj = h + fleet.pace * (end - at).days / YR
        due = proj[newish & (proj >= HOURS_LIMIT)].sort_values(ascending=False)
        mid = pd.Timestamp(y, *SEASON[0]) + pd.Timedelta(weeks=PLANNED_DONE_BY_WEEK / 2)
        for i, (k, v) in enumerate(due.items()):
            row = dict(year=y, rank=i + 1, site=k, by_dec=v, at_change=v - fleet.pace[k] * (end - mid).days / YR)
            (plan if i < LIMIT_PLANNED else reserve).append(row)
        h = proj
        for k in due.index[:LIMIT_PLANNED]: h[k] = fleet.pace[k] * (end - mid).days / YR
        at = end
    return pd.DataFrame(plan), pd.DataFrame(reserve)


# ------------------------------------------------------------ run
def analyse(folder, sims):
    d = load(folder)
    curves = hour_curves(d); s = core_stays(d, curves)
    pace = yearly_pace(curves, d["sites"])
    p = fit_all(s); c = job_costs(d, s); lr = long_run(p, c)
    inp = s[s.end == "in place"].set_index("site").loc[d["sites"].site_id]
    fleet = d["sites"].set_index("site_id").assign(
        pace=pace, serial=inp.serial, hours=inp.a1, rebuilt=inp.rebuilt, installed=inp.t_in,
        in_place=(DATA_END - inp.t_in).dt.days / YR,
        good_pulls=s[s.end == "good core"].groupby("site").size()).fillna({"good_pulls": 0})
    a, b = fleet.hours, fleet.hours + fleet.pace
    fleet["p12"] = 1 - np.exp(-np.where(fleet.rebuilt, cum_reb(p, b) - cum_reb(p, a), cum_new(p, b) - cum_new(p, a)))
    # bootstrap by station
    rng = np.random.default_rng(SEED); groups = dict(tuple(s.groupby("site"))); ids = list(groups)
    boot = [fit_all(pd.concat([groups[k] for k in rng.choice(ids, len(ids))], ignore_index=True)) for _ in range(150)]
    oh = d["onhand"]; on_shelf = oh.Where.eq("Shelf"); reb = oh["Core serial"].str.contains(r"-R\d")
    ten = d["wo"][(d["wo"].closing_code == "10YR") & (d["wo"].date.dt.year == DATA_END.year)].shape[0]
    state = dict(hours=fleet.hours.values, rebuilt=fleet.rebuilt.values.astype(int), pace=fleet.pace.values,
                 in_place=fleet.in_place.values, shelf_new=int((on_shelf & ~reb).sum()), shelf_reb=int((on_shelf & reb).sum()),
                 out_reb=int((~on_shelf).sum()), ten_done=ten if TEN_YEAR_DONE_THIS_YEAR is None else TEN_YEAR_DONE_THIS_YEAR)
    # mix of cores used lately (first-time installs, last 2.5 years)
    f = s[(s.t_in >= DATA_END - pd.DateOffset(months=31)) & (s.prior == 0)]
    mix_plan, mix_call = f[f.how == "10YR"].rebuilt.mean(), f[f.how == "PUMP"].rebuilt.mean()
    am = s[s.code == "AMPS"]; ay = range(am.t_out.dt.year.min(), am.t_out.dt.year.max() + 1)
    nw = s[(~s.rebuilt) & s.t_out.dt.year.isin(ay)]
    catch = (nw.end == "amps bad").sum() / nw.end.isin(["amps bad", "worn"]).sum()
    jd, jn = c["jam_day"], c["jam_night"]
    day_clear = jd[0] / sum(jd); night_clear = jn[0] / sum(jn)
    saved = jn[1] - sum(jn) * (1 - day_clear)              # night jam swaps avoided at the daytime rate
    good_factor = 1 - saved / c["good_all"]
    run = lambda **k: simulate(state, boot, c, sims, **k)
    say = lambda t: print("  ...", t, flush=True)
    R = {}; P = LIMIT_PLANNED
    say("recommended plan"); R["plan"] = run()
    say("carry on"); R["carry"] = run(rule="ten", cap=TEN_YEAR_PER_YEAR, plan_rebuilt=mix_plan, call_rebuilt=mix_call, reuse=1e9)
    say("ten-year rule with new cores"); R["ten_new"] = run(rule="ten", cap=P)
    say("no planned changes"); R["none"] = run(cap=0)
    say("no planned changes, rebuilt on call-outs"); R["none_reb"] = run(cap=0, call_rebuilt=1., reuse=1e9)
    say("hours rule, rebuilt cores"); R["plan_reb"] = run(plan_rebuilt=1., call_rebuilt=1.)
    say("hours rule including rebuilt cores in the ground"); R["incl_reb"] = run(include_rebuilt=True)
    for t in (1250, 1750, 2000): say(f"limit {t}"); R[f"h{t}"] = run(limit=t)
    for k in (40, 60, 80, 100): say(f"{k} planned a year"); R[f"cap{k}"] = run(cap=k, include_rebuilt=True)
    say("night practice"); R["night"] = run(good_factor=good_factor)
    say("amps"); R["amps"] = run(amps_catch=catch)
    say("night practice and amps"); R["both"] = run(amps_catch=catch, good_factor=good_factor)
    plan, reserve = station_plan(fleet, p)
    return dict(d=d, s=s, p=p, c=c, lr=lr, fleet=fleet, boot=boot, state=state, R=R, plan=plan, reserve=reserve,
                shelf=shelf_table(R["plan"]), mix=(mix_plan, mix_call), catch=catch, good_factor=good_factor,
                clear=(day_clear, night_clear), age=age_test(s), sims=sims)


def stock_now(sim, state):
    """Chance the shelf runs out before cores ordered at the next meeting arrive."""
    nxt = order_dates()[0]; w = sim["weeks"]; k = w < nxt[2]
    net = sim["draw"][:, k].astype(int) - np.pad(sim["back"][:, k], ((0, 0), (BENCH_WEEKS, 0)))[:, :k.sum()]
    have = state["shelf_new"] + state["shelf_reb"] + np.where(w[k] >= REBUILDS_BACK, state["out_reb"], 0)
    left_2026 = max(0, TEN_YEAR_PER_YEAR - state["ten_done"])
    wk = np.arange(k.sum()) + 1; season_wks = (pd.Timestamp(DATA_END.year, *SEASON[1]) - DATA_END).days / 7
    ten = np.minimum(left_2026, left_2026 * wk / season_wks)
    cum = np.cumsum(net, axis=1)
    i = (w < nxt[1]).sum()
    return dict(out=(cum > have).any(1).mean(), out_ten=((cum + ten) > have).any(1).mean(), left_2026=left_2026,
                mean_need=cum.max(1).mean(), next=nxt, at_order=float((have[i - 1] - cum[:, i - 1]).mean()))


def checks(s, boot_fit):
    """Actual against expected worn-out cores each year, by type."""
    rows = []
    for y in range(RECORDS_START.year, DATA_END.year + 1):
        a, b = pd.Timestamp(y, 1, 1), pd.Timestamp(y + 1, 1, 1); row = dict(year=y)
        for nm, g, fn in (("new", s[~s.rebuilt], cum_new), ("rebuilt", s[s.rebuilt], cum_reb)):
            t0, t1 = g.t_obs.clip(lower=a), g.t_out.clip(upper=b); k = t1 > t0
            g, t0, t1 = g[k], t0[k], t1[k]; span = (g.t_out - g.t_obs).dt.days.clip(lower=1)
            at = lambda t: g.a0 + (g.a1 - g.a0) * (t - g.t_obs).dt.days / span
            row["exp_" + nm] = float((fn(boot_fit, at(t1)) - fn(boot_fit, at(t0))).sum())
            inn = g.t_out.dt.year == y
            row["act_" + nm] = int((inn & g.end.isin(["worn", "amps bad"])).sum())
        k = s.t_out.dt.year == y
        t0, t1 = s.t_obs.clip(lower=a), s.t_out.clip(upper=b)
        row["exp_good"] = boot_fit["good"] * ((t1 - t0).dt.days.clip(lower=0) / YR).sum()
        row["act_good"] = int((k & (s.end == "good core")).sum()); row["amps"] = int((k & (s.code == "AMPS")).sum())
        row["ten"] = int((k & (s.code == "10YR")).sum())
        rows.append(row)
    return pd.DataFrame(rows)


def holdout(s, cut):
    """Fit on records before `cut` only, then count what came after."""
    q = s[s.t_obs < cut].copy(); late = q.t_out >= cut
    fr = ((cut - q.t_obs).dt.days / (q.t_out - q.t_obs).dt.days.clip(lower=1))[late]
    for x, y in (("a0", "a1"), ("y0", "y1")): q.loc[late, y] = q[x] + (q[y] - q[x]) * fr
    q.loc[late, "end"] = "in place"; q.loc[late, "assembly"] = False; q.loc[late, "t_out"] = cut
    c = checks(s, fit_all(q)); return c[c.year >= cut.year].sum()


def hazard_rows(s):
    """Worn-out cores per 1,000 run hours, by hours on the core and by type; and by age at like hours."""
    bins, out = [0, 100, 250, 500, 750, 1000, 1250, 1500, 1750, 2000, 3000], []
    for lo, hi in zip(bins, bins[1:]):
        row = [lo, hi]
        for g in (s[~s.rebuilt], s[s.rebuilt]):
            e = (g.a1.clip(upper=hi) - g.a0.clip(lower=lo)).clip(lower=0).sum()
            f = int((g.end.isin(["worn", "amps bad"]) & (g.a1 > lo) & (g.a1 <= hi)).sum())
            row += [e, f]
        out.append(row)
    ages, n = [], s[~s.rebuilt]; g = (np.arange(60) + .5) / 60
    a = n.a0.values[:, None] + g * (n.a1 - n.a0).values[:, None]; y = n.y0.values[:, None] + g * (n.y1 - n.y0).values[:, None]
    bad = n.end.isin(["worn", "amps bad"])
    for lo, hi in ((500, 1000), (1000, 1500), (1500, 3000)):
        for p, q in ((0, 5), (5, 10), (10, 25)):
            e = (((a > lo) & (a <= hi) & (y > p) & (y <= q)).mean(1) * (n.a1 - n.a0)).sum()
            f = int((bad & (n.a1 > lo) & (n.a1 <= hi) & (n.y1 > p) & (n.y1 <= q)).sum()); ages.append([lo, hi, p, q, e, f])
    return out, ages


def yearly(sim, c):
    """Mean counts to one decimal, and the cost built from them the way the workbook does it."""
    m = sim["cnt"].mean(0).round(1); rows = []
    for i, y in enumerate(sim["years"]):
        if y not in PLAN_YEARS: continue
        pl, w, g, nc, rc, am = m[i, :6]
        tot = (pl + am) * unit(c, "plan") + w * unit(c, "worn") + g * unit(c, "good") + nc * PRICE_NEW + rc * PRICE_REBUILT
        x = sim["cnt"][:, i]; u = x[:, 1] + x[:, 2]
        rows.append(dict(year=y, planned=pl, amps=am, worn=w, good=g, unplanned=round(w + g, 1), new=nc, reb=rc, cost=tot,
                         u_lo=np.quantile(u, .05), u_hi=np.quantile(u, .95), c_lo=np.quantile(x[:, 6], .05), c_hi=np.quantile(x[:, 6], .95),
                         p_spend=(x[:, 6] <= LIMIT_SPEND).mean(), p_unpl=(u <= LIMIT_UNPLANNED).mean()))
    return pd.DataFrame(rows).set_index("year")


# ------------------------------------------------------------ 8. workbook
OPTIONS = [("plan", f"RECOMMENDED: {HOURS_LIMIT:,}-hour rule, new cores everywhere, up to 24 a year"),
           ("carry", "Carry on: ten-year rule, rebuilt and new cores as used since 2024"),
           ("ten_new", "Ten-year rule, but with new cores"),
           ("none", "No planned changes; new core when one fails"),
           ("none_reb", "No planned changes; rebuilt core when one fails"),
           ("plan_reb", f"{HOURS_LIMIT:,}-hour rule with rebuilt cores"),
           ("h1250", "Hours rule at 1,250"), ("h1750", "Hours rule at 1,750"), ("h2000", "Hours rule at 2,000"),
           ("incl_reb", "24 a year by highest risk, rebuilt cores in the ground included"),
           ("cap40", "As above, 40 planned a year"), ("cap60", "As above, 60 planned a year"),
           ("cap80", "As above, up to 80 planned a year"), ("cap100", "As above, up to 100 planned a year"),
           ("night", "Recommended plan, plus clearing night jams as often as day jams"),
           ("amps", "Recommended plan, plus the yearly amps check"),
           ("both", "Recommended plan, plus both")]


def write_workbook(z, path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter as L
    from openpyxl.formatting.rule import FormulaRule
    wb = Workbook(); F = "Calibri"
    head, hfill = Font(name=F, bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F4E5F")
    bold, title = Font(name=F, bold=True), Font(name=F, bold=True, size=14)
    inp, note = Font(name=F, color="0000FF"), Font(name=F, italic=True, color="555555")
    light, warn = PatternFill("solid", fgColor="E8F0F2"), PatternFill("solid", fgColor="FBE3D6")
    wrap = Alignment(wrap_text=True, vertical="top"); line = Border(bottom=Side(style="thin", color="BBBBBB"))
    def sheet(name, ttl, sub, widths, first=False):
        ws = wb.active if first else wb.create_sheet(); ws.title = name
        ws["A1"] = ttl; ws["A1"].font = title; ws["A2"] = sub; ws["A2"].font = note
        for i, w in enumerate(widths): ws.column_dimensions[L(i + 1)].width = w
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        return ws
    def header(ws, r, names, h=32):
        for i, n in enumerate(names):
            x = ws.cell(r, i + 1, n); x.font, x.fill = head, hfill
            x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
        ws.row_dimensions[r].height = h
    def row(ws, r, vals, fmt=None, font=None, fill=None):
        for i, v in enumerate(vals):
            if isinstance(v, np.generic): v = v.item()
            x = ws.cell(r, i + 1, v); x.border = line
            if fmt and i < len(fmt) and fmt[i]: x.number_format = fmt[i]
            if font: x.font = font
            if fill: x.fill = fill
    fleet, c, p, lr, plan = z["fleet"], z["c"], z["p"], z["lr"], z["plan"]
    Y = {k: yearly(v, c) for k, v in z["R"].items()}; A, B = Y["plan"], Y["carry"]
    yrs = {k: list(g.year) for k, g in plan.groupby("site")}
    res = z["reserve"].groupby("site").year.apply(list).to_dict() if len(z["reserve"]) else {}
    asof = f"{DATA_END:%B} {DATA_END.day}, {DATA_END.year}"

    # --- Stations
    ws = sheet("Stations", "Stations: the core in the ground now and the year to change it",
               f"Run hours as of {asof}. Hours follow the core: they include time at earlier stations and before a panel was replaced.",
               [10, 24, 7, 12, 10, 16, 9, 8, 12, 8, 10, 10, 10, 13] + [7] * 5 + [80, 10], True)
    cols = ["Station", "Address", "Phase", "Use on file", "Run hours a year now", "Core serial", "New or rebuilt", "Times rebuilt",
            "Installed here", "Years here", "Run hours on this core", "of which at earlier stations", "Chance it fails in next 12 months",
            "Change in"] + [str(y) for y in PLAN_YEARS] + ["Why", "Good cores pulled here since 2015"]
    header(ws, 4, cols, 62); ws["A3"] = "Planned changes listed"; ws["A3"].font = bold
    r0 = 5; n = len(fleet); stay_h = z["s"][z["s"].end == "in place"].set_index("site")
    for i, (k, f) in enumerate(fleet.iterrows()):
        ch = [y for y in PLAN_YEARS if y in yrs.get(k, [])]; end_h = f.hours + f.pace * (pd.Timestamp(PLAN_YEARS[-1], 12, 31) - DATA_END).days / YR
        if f.rebuilt: why = "Rebuilt core: leave until it fails, then put in new"
        elif ch:
            yr = next(y for y in range(DATA_END.year, 2200) if f.hours + f.pace * (pd.Timestamp(y, 12, 31) - DATA_END).days / YR >= HOURS_LIMIT)
            why = ("Already past" if f.hours >= HOURS_LIMIT else "Passes") + f" {HOURS_LIMIT:,} hours" + ("" if f.hours >= HOURS_LIMIT else f" in {yr}")
            if ch[0] > max(yr, PLAN_YEARS[0]): why += f"; its turn comes in {ch[0]}"
        elif k in res: why = "Due, but past the crew limit: next in line"
        else: why = f"At about {end_h:,.0f} hours by the end of {PLAN_YEARS[-1]}: leave"
        if f.use_at_connection == "Seasonal" and f.pace > 90: why += ". Filed as seasonal, runs like year-round"
        row(ws, r0 + i, [k, f.address, f.phase, f.use_at_connection, round(f.pace), f.serial, "Rebuilt" if f.rebuilt else "New",
            int(f.serial.split("-R")[1]) if f.rebuilt else 0, f.installed.to_pydatetime(), round(f.in_place, 1), round(f.hours), round(stay_h.prior[k]),
            f.p12, ", ".join(map(str, ch)) or "None"] + [1 if y in ch else None for y in PLAN_YEARS] + [why, int(f.good_pulls)],
            [None, None, None, None, "#,##0", None, None, None, "yyyy-mm-dd", "0.0", "#,##0", "#,##0", "0%"])
        for q in range(15, 20): ws.cell(r0 + i, q).alignment = Alignment(horizontal="center")
        if ch:
            for q in (1, 14): ws.cell(r0 + i, q).fill = light
    for q in range(15, 20): ws.cell(3, q, f"=SUM({L(q)}{r0}:{L(q)}{r0+n-1})").font = bold; ws.cell(3, q).alignment = Alignment(horizontal="center")
    ws.freeze_panes = "C5"; ws.auto_filter.ref = f"A4:{L(len(cols))}{r0+n-1}"; ws.print_title_rows = "4:4"

    # --- Costs (built first so the year table can point at it)
    wc = sheet("Costs", "What one job costs, in 2026 dollars", "Blue figures are from the rate sheet, the Walcott quote, the resolution and the claims letter, or are averages of the work orders. Black figures are formulas.",
               [44, 16, 18, 20, 18, 50])
    r = c["r"]; header(wc, 4, ["Rates", "Value", "Unit"])
    items = [("Labor, regular", r["reg"], "man-hour"), ("Labor, overtime", r["ot"], "man-hour"), ("Dispatch", r["disp"], "job"), ("Vacuum truck", r["vac"], "hour, 4-hour minimum"),
             ("New core", PRICE_NEW, "each"), ("Rebuilt core", PRICE_REBUILT, "each"), ("Backup claims per unplanned core change", c["claims"] / c["calls"], f"{c['claims']} of {c['calls']} since 2015"),
             (f"Authority's share of one claim, first ${AUTHORITY_SHARE:,.0f}", c["share"], "average"), ("Spending limit", LIMIT_SPEND, "a year"), ("Planned-change limit", LIMIT_PLANNED, "a year"), ("Unplanned-change limit", LIMIT_UNPLANNED, f"a year from {LIMIT_UNPLANNED_FROM}")]
    for i, (a, b, u) in enumerate(items):
        row(wc, 5 + i, [a, b, u], [None, "0.0%" if i == 6 else "#,##0" if i > 8 else "$#,##0.00"]); wc.cell(5 + i, 2).font = inp
    header(wc, 18, ["Average job", "Planned change", "Call-out, worn core", "Call-out, good core pulled", "Jam cleared, core left in"])
    ks = ("plan", "worn", "good", "jam")
    for i, (a, key) in enumerate((("Regular man-hours", "reg"), ("Overtime man-hours", "ot"), ("Vacuum truck hours billed", "vac"))):
        row(wc, 19 + i, [a] + [round(c[k][key], 3) for k in ks], [None] + ["0.00"] * 4)
        for q in range(2, 6): wc.cell(19 + i, q).font = inp
    row(wc, 22, ["Labor"] + [f"={q}19*$B$5+{q}20*$B$6" for q in "BCDE"], [None] + ["$#,##0"] * 4)
    row(wc, 23, ["Dispatch"] + ["=$B$7"] * 4, [None] + ["$#,##0"] * 4)
    row(wc, 24, ["Vacuum truck"] + [f"={q}21*$B$8" for q in "BCDE"], [None] + ["$#,##0"] * 4)
    row(wc, 25, ["Authority's share of claims", 0, "=$B$11*$B$12", "=$B$11*$B$12", 0], [None] + ["$#,##0"] * 4)
    row(wc, 26, ["Job, without the core"] + [f"=SUM({q}22:{q}25)" for q in "BCDE"], [None] + ["$#,##0"] * 4, bold, light)
    row(wc, 27, ["Job with a new core", "=B26+$B$9", "=C26+$B$9", None, None], [None] + ["$#,##0"] * 4, bold)
    for i, t in enumerate(["Labor hours in the work orders are already man-hours, so they are not multiplied by crew size.",
            f"A good core pulled on a call-out goes back to the shelf. It was charged when first installed and is not charged again. If it has {REUSE_LIMIT:,} hours or more it is retired, and the next call-out uses a new one.",
            f"If every core put in were charged in full, reused ones included, the recommended plan would show about ${z['R']['plan']['back'].sum(1).mean() / (len(PLAN_YEARS) + .42) * PRICE_NEW:,.0f} more a year.",
            f"{c['other_claims']} of the {c['other_claims'] + c['claims']} claims were on calls that did not change a core. The resolution counts only claims from core changes, so they are left out.",
            f"Claims are charged at the first ${AUTHORITY_SHARE:,.0f} of each past loss, the share that starts January 1, 2027."]):
        wc.cell(29 + i, 1, t).font = note

    # --- Year by year
    wy = sheet("Year by year", "Year-by-year plan and cost, 2026 dollars", "Counts are averages of the simulated years. Dollars are formulas from the counts and the Costs sheet.", [52] + [13] * 5 + [14])
    def block(r, name, t, rng):
        wy.cell(r, 1, name).font = Font(name=F, bold=True, size=12); header(wy, r + 1, ["", *PLAN_YEARS, "Five years"], 20); r += 2; s0 = r
        lines = [("Planned changes", "planned"), ("Unplanned changes: core worn out or failed", "worn"), ("Unplanned changes: good core pulled", "good")]
        for lab, key in lines:
            row(wy, r, [lab] + [float(v) for v in t[key]] + [f"=SUM(B{r}:F{r})"], [None] + ["0.0"] * 6); r += 1
        row(wy, r, ["Unplanned changes, total"] + [f"={q}{s0+1}+{q}{s0+2}" for q in "BCDEFG"], [None] + ["0.0"] * 6, bold, light); r += 1
        row(wy, r, ["   19 chances in 20 of being no more than"] + [int(v) for v in t.u_hi], None, note); r += 1
        row(wy, r, ["New cores charged"] + [float(v) for v in t.new] + [f"=SUM(B{r}:F{r})"], [None] + ["0.0"] * 6); r += 1
        row(wy, r, ["Rebuilt cores charged"] + [float(v) for v in t.reb] + [f"=SUM(B{r}:F{r})"], [None] + ["0.0"] * 6); r += 1
        m = [None] + ["$#,##0"] * 6; d0 = r
        for lab, fx in (("Cores", "={q}%d*Costs!$B$9+{q}%d*Costs!$B$10" % (s0 + 5, s0 + 6)),
                        ("Planned changes: labor and dispatch", "={q}%d*Costs!$B$26" % s0),
                        ("Unplanned changes: labor and dispatch", "={q}%d*(Costs!$C$22+Costs!$C$23)+{q}%d*(Costs!$D$22+Costs!$D$23)" % (s0 + 1, s0 + 2)),
                        ("Vacuum truck", "={q}%d*Costs!$C$24+{q}%d*Costs!$D$24" % (s0 + 1, s0 + 2)),
                        ("Authority's share of backup claims", "={q}%d*Costs!$C$25" % (s0 + 3))):
            row(wy, r, [lab] + [fx.format(q=q) for q in "BCDEF"] + [f"=SUM(B{r}:F{r})"], m); r += 1
        row(wy, r, ["Total cost"] + [f"=SUM({q}{d0}:{q}{r-1})" for q in "BCDEFG"], m, bold, light); tot = r; r += 1
        row(wy, r, ["   19 chances in 20 of being no more than"] + [round(v, -3) for v in t.c_hi], m, note); r += 1
        row(wy, r, ["Over (+) or under (-) the spending limit"] + [f"={q}{tot}-Costs!$B$13" for q in "BCDEF"], [None] + ["+$#,##0;-$#,##0"] * 5); r += 1
        row(wy, r, ["Over (+) or under (-) the unplanned limit"] + [(f"={q}{s0+3}-Costs!$B$15" if y >= LIMIT_UNPLANNED_FROM else "no limit") for q, y in zip("BCDEF", PLAN_YEARS)], [None] + ["+0.0;-0.0"] * 5); r += 1
        for q in range(2, 7): wy.cell(r - 1, q).alignment = Alignment(horizontal="right")
        return r + 1, tot, s0
    r1, t1, s1 = block(4, f"Recommended plan: {HOURS_LIMIT:,}-hour rule, new cores", A, None)
    r2, t2, s2 = block(r1, "Carrying on: ten-year rule, rebuilt and new cores as now", B, None)
    wy.cell(r2, 1, "Difference: recommended less carrying on").font = Font(name=F, bold=True, size=12); header(wy, r2 + 1, ["", *PLAN_YEARS, "Five years"], 20)
    row(wy, r2 + 2, ["Cost"] + [f"={q}{t1}-{q}{t2}" for q in "BCDEFG"], [None] + ["+$#,##0;-$#,##0"] * 6, bold)
    row(wy, r2 + 3, ["Unplanned changes"] + [f"={q}{s1+3}-{q}{s2+3}" for q in "BCDEFG"], [None] + ["+0.0;-0.0"] * 6, bold)
    wy.cell(r2 + 5, 1, "Planned counts after 2027 are lower than the station list because some listed cores will fail first and be changed on a call-out.").font = note
    wy.freeze_panes = "B4"; wy.page_setup.fitToHeight = 1

    # --- Planned list
    wl = sheet("Planned list", "Planned changes in order, by year", "Work down the list from April 15; highest hours first. Re-rank each January from the latest readings.", [8, 8, 11, 26, 14, 18, 20, 24])
    header(wl, 4, ["Year", "Order", "Station", "Address", "Run hours a year", "Hours on the core now in the ground", "Hours by December 31 if not changed", "First or repeat"], 48)
    allp = pd.concat([plan.assign(st=""), z["reserve"].assign(st="next in line")]) if len(z["reserve"]) else plan.assign(st="")
    allp = allp[allp["rank"] <= LIMIT_PLANNED + 10].sort_values(["year", "rank"]); seen = {}
    for i, f in enumerate(allp.itertuples()):
        kind = f.st or ("First" if f.site not in seen else f"Repeat, changed {seen[f.site]}")
        if not f.st: seen[f.site] = f.year
        row(wl, 5 + i, [f.year, f.rank, f.site, fleet.address[f.site], round(fleet.pace[f.site]), round(fleet.hours[f.site]), round(f.by_dec), kind], [None] * 4 + ["#,##0"] * 3, note if f.st else None, light if f.year % 2 and not f.st else None)
    wl.freeze_panes = "A5"; wl.auto_filter.ref = f"A4:H{4+len(allp)}"; wl.print_title_rows = "4:4"

    # --- Limits
    wm = sheet("Limits", "Can the limits in Resolution 2026-11 be met?", "Chance of meeting each limit in each year under the recommended plan, and what it would take.", [50] + [14] * 5 + [46])
    header(wm, 4, ["", *PLAN_YEARS, "Answer"])
    pc = [None] + ["0%"] * 5
    def yesno(v, lim, frm):
        over = [str(y) for y in PLAN_YEARS if y >= frm and v[y] > lim]
        return "Yes, on average" if not over else "No: expected to be over in " + ", ".join(over)
    row(wm, 5, [f"1. Spending ${LIMIT_SPEND:,}: expected cost"] + [f"='Year by year'!{q}{t1}" for q in "BCDEF"] + [yesno(A.cost, LIMIT_SPEND, PLAN_YEARS[0])], [None] + ["$#,##0"] * 5)
    row(wm, 6, ["    chance of staying within it"] + [float(v) for v in A.p_spend], pc)
    row(wm, 7, ["    expected cost with no planned changes at all"] + [float(v) for v in Y["none"].cost], [None] + ["$#,##0"] * 5)
    row(wm, 8, [f"2. Crew, {LIMIT_PLANNED} planned a year: planned changes"] + [f"='Year by year'!{q}{s1}" for q in "BCDEF"] + ["Yes"], [None] + ["0.0"] * 5)
    row(wm, 9, [f"3. Unplanned, {LIMIT_UNPLANNED} from {LIMIT_UNPLANNED_FROM}: expected"] + [f"='Year by year'!{q}{s1+3}" for q in "BCDEF"] + [yesno(A.unplanned, LIMIT_UNPLANNED, LIMIT_UNPLANNED_FROM)], [None] + ["0.0"] * 5)
    row(wm, 10, ["    chance of staying within it"] + [(float(v) if y >= LIMIT_UNPLANNED_FROM else "no limit") for y, v in A.p_unpl.items()], pc)
    for i, (k, lab) in enumerate((("cap40", "    expected with 40 planned a year"), ("cap60", "    expected with 60 planned a year"), ("cap80", "    expected with up to 80 planned a year"), ("night", "    expected, 24 planned, night jams cleared"), ("both", "    expected, 24 planned, night jams and amps check"))):
        row(wm, 11 + i, [lab] + [float(v) for v in Y[k].unplanned], [None] + ["0.0"] * 5)
    row(wm, 16, ["4. Shelf, 1 chance in 20 of running out", None, None, None, None, None, "Yes, with the stock on the Shelf sheet"])
    for rr in (5, 8, 9, 16):
        for q in range(1, 8): wm.cell(rr, q).font = bold; wm.cell(rr, q).fill = light

    # --- Options
    wo = sheet("Options", "Options compared, same fleet and same prices", f"Averages of {z['sims']:,} simulated runs each. Unplanned includes good cores pulled on call-outs.", [66] + [10] * 5 + [11] * 5 + [13])
    header(wo, 4, ["Option"] + [f"Unplanned {y}" for y in PLAN_YEARS] + [f"Cost {y}, $000" for y in PLAN_YEARS] + ["Five-year cost, $000"], 48)
    for i, (k, lab) in enumerate(OPTIONS):
        t = Y[k]; row(wo, 5 + i, [lab] + [float(v) for v in t.unplanned] + [float(v) / 1000 for v in t.cost] + [f"=SUM(G{5+i}:K{5+i})"], [None] + ["0"] * 5 + ["#,##0"] * 6, bold if k == "plan" else None, light if k == "plan" else None)
        wo.cell(5 + i, 1).alignment = wrap
    q0 = 6 + len(OPTIONS)
    for i, t in enumerate([f"Night jams: in daytime {z['clear'][0]:.0%} of jammed pumps are cleared without changing the core; after hours {z['clear'][1]:.0%}. The option assumes the daytime share at night too, which removes {1-z['good_factor']:.0%} of good-core swaps. It leaves out the cost of the jam job itself (Costs sheet, column E).",
            f"Amps check: in 2019-2023 it caught {z['catch']:.0%} of the new cores that wore out before they failed, and never flagged a rebuilt one. The cost of a second man on the round is not in these figures.",
            f"Carrying on: {z['mix'][0]:.0%} of planned changes and {z['mix'][1]:.0%} of first-use call-out cores are rebuilt, as in the last two and a half years. Fewer than 25 stations reach ten years in place in some years."]):
        wo.cell(q0 + i, 1, t).font = note

    # --- Shelf
    wsf = sheet("Shelf", "How many cores to hold for call-outs", "Planned-change cores are not in these figures. Order them at the January meeting; they arrive about April 1.", [15, 14, 14, 16, 16, 20, 20, 18, 22])
    header(wsf, 4, ["Board meeting", "Order placed", "Delivered", "Must last until", "Average needed, order date to then", "ORDER UP TO: shelf plus on order, after ordering", "Should be on the shelf right after delivery", "Chance of running out if only 6 on the shelf after delivery", "Order up to, if no pulled core could be reused"], 78)
    for i, f in enumerate(z["shelf"].itertuples()):
        row(wsf, 5 + i, [f.meeting.to_pydatetime(), f.order.to_pydatetime(), f.delivery.to_pydatetime(), f.covers_to.to_pydatetime(), round(f.mean, 1), f.level, f.after, f.with6, f.no_returns], ["yyyy-mm-dd"] * 4 + ["0.0", "0", "0", "0%", "0"])
        wsf.cell(5 + i, 6).font = bold; wsf.cell(5 + i, 6).fill = light
    q0 = 6 + len(z["shelf"]); st, sn = z["state"], z["stock"]
    for i, t in enumerate([f"Order quantity = order-up-to number, less cores on the shelf, less call-out cores already on order. Walcott's minimum is 4.",
            f"On {asof} the shelf had {st['shelf_new']} new and {st['shelf_reb']} rebuilt cores, with {st['out_reb']} more out for rebuild: {st['shelf_new']+st['shelf_reb']+st['out_reb']} in all.",
            f"With no more cores sent for rebuild, the chance those run out before an order approved {sn['next'][0]:%B %d, %Y} arrives on {sn['next'][2]:%B %d}: {sn['out']:.0%}. If the remaining {sn['left_2026']} ten-year changes are also made from that shelf this fall: {sn['out_ten']:.0%}.",
            "Good cores come back from the bench within 13 days; two weeks is allowed here."]): wsf.cell(q0 + i, 1, t).font = note

    # --- Fit and checks
    wf = sheet("Fit and checks", "How cores fail, and how well the fit matches the record", "Look at this sheet first when the script is run again.", [34] + [13] * 9)
    header(wf, 4, ["Run hours on the core", "New: hours run", "New: worn out", "New: per 1,000 h", "Rebuilt: hours run", "Rebuilt: failed", "Rebuilt: per 1,000 h"], 34); hz, ages = z["hazard"]; rr = 5
    for lo, hi, e1, f1, e2, f2 in hz:
        row(wf, rr, [f"{lo:,} to {hi:,}", round(e1), f1, f"=C{rr}/B{rr}*1000", round(e2), f2, f"=IF(E{rr}<500,\"too few\",F{rr}/E{rr}*1000)"], [None, "#,##0", "0", "0.00", "#,##0", "0", "0.00"]); wf.cell(rr, 7).alignment = Alignment(horizontal="right"); rr += 1
    rr += 1; header(wf, rr, ["New cores: same hours, different age", "Age, years", "Hours run", "Worn out", "Per 1,000 h"], 34); rr += 1
    for lo, hi, a, b, e, f in ages: row(wf, rr, [f"{lo:,} to {hi:,} hours", f"{a} to {b}", round(e), f, f"=D{rr}/C{rr}*1000"], [None, None, "#,##0", "0", "0.00"]); rr += 1
    ae = z["age"]; wf.cell(rr, 1, f"Effect of one more year of age once hours are known: {np.exp(ae[0])-1:+.1%} (95% range {np.exp(ae[0]-1.96*ae[1])-1:+.1%} to {np.exp(ae[0]+1.96*ae[1])-1:+.1%}).").font = note; rr += 2
    header(wf, rr, ["Fitted value", "Best", "90% low", "90% high"], 20); rr += 1
    for k, lab, fm in (("ln", "New: scale, hours", "#,##0"), ("kn", "New: shape (above 1 = wears out)", "0.00"), ("q", "Rebuilt: share with an assembly fault", "0%"), ("m", "Rebuilt: mean hours until that fault shows", "#,##0"), ("lw", "Rebuilt: wear scale, hours", "#,##0"), ("kw", "Rebuilt: wear shape", "0.00"), ("good", "Good core pulled, per station-year", "0.000")):
        row(wf, rr, [lab, p[k], *np.quantile([b[k] for b in z["boot"]], [.05, .95])], [None, fm, fm, fm]); rr += 1
    rr += 1; header(wf, rr, ["Cost per 1,000 run hours", "New", "Rebuilt"], 20); rr += 1
    row(wf, rr, ["Run until it fails", lr["g_fail"], lr["r_fail"]], [None, "$#,##0", "$#,##0"]); rr += 1
    row(wf, rr, ["Run until it fails, if rebuilt cores were free", None, lr["r_free"]], [None, "$#,##0", "$#,##0"]); rr += 1
    for h in (750, 1000, 1250, 1500, 1750, 2000): row(wf, rr, [f"Changed at {h:,} hours", lr["g"][h // 5], lr["gr"][h // 5]], [None, "$#,##0", "$#,##0"], bold if h == HOURS_LIMIT else None); rr += 1
    row(wf, rr, ["Average hours reached, run to failure", lr["life_new"], lr["life_reb"]], [None, "#,##0", "#,##0"]); rr += 2
    header(wf, rr, ["Year", "New: worn out", "New: fitted", "Rebuilt: failed", "Rebuilt: fitted", "Good core pulled", "Good: fitted", "Pulled on amps", "Ten-year changes"], 34); rr += 1
    for f in z["checks"].itertuples(): row(wf, rr, [f"{f.year}" + (" (part)" if f.year in (RECORDS_START.year, DATA_END.year) else ""), f.act_new, f.exp_new, f.act_rebuilt, f.exp_rebuilt, f.act_good, f.exp_good, f.amps, f.ten], [None, "0", "0.0", "0", "0.0", "0", "0.0", "0", "0"]); rr += 1
    h = z["holdout"]; wf.cell(rr, 1, f"Test: fitted only on records before January 2024, then compared with January 2024 to {asof}. Worn or failed: expected {h.exp_new+h.exp_rebuilt:.0f}, actual {h.act_new+h.act_rebuilt:.0f}. Good cores pulled: expected {h.exp_good:.0f}, actual {h.act_good:.0f}.").font = note
    wf.cell(rr + 1, 1, "Worn out includes cores pulled on amps that the bench found failing. Without the amps check those would have failed in service.").font = note
    order = ["Stations", "Year by year", "Planned list", "Limits", "Options", "Shelf", "Costs", "Fit and checks"]
    wb._sheets = [wb[o] for o in order]
    for w_ in wb:
        for rw in w_.iter_rows():
            for x in rw:
                if isinstance(x.value, str) and not x.value.startswith("=") and x.row > 4 and x.column > 1 and not x.alignment.horizontal:
                    x.alignment = Alignment(horizontal="left", indent=1, vertical=x.alignment.vertical, wrap_text=x.alignment.wrap_text)
                if x.font.name != F: x.font = Font(name=F, bold=x.font.bold, italic=x.font.italic, color=x.font.color, size=x.font.size)
    wb.save(path)
    if shutil.which("soffice"):         # store calculated values so previews show numbers
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", t, str(path)], capture_output=True)
            q = Path(t) / Path(path).name
            if q.exists(): shutil.copy(q, path)
    return Y


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Pump core rule, five-year plan and shelf stock")
    ap.add_argument("--inputs", default="inputs"); ap.add_argument("--output", default="output/pump_core_plan.xlsx")
    ap.add_argument("--sims", type=int, default=1000)
    a = ap.parse_args(); Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    z = analyse(a.inputs, a.sims)
    z.update(hazard=hazard_rows(z["s"]), checks=checks(z["s"], z["p"]), holdout=holdout(z["s"], pd.Timestamp("2024-01-01")),
             stock=stock_now(z["R"]["carry"], z["state"]))
    Y = write_workbook(z, a.output)
    show = ["planned", "unplanned", "u_hi", "cost", "c_hi"]
    for k, lab in OPTIONS[:2]: print("\n" + lab); print(Y[k][show].round(1).to_string())
    print("\nWrote", a.output)
