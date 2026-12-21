# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/check\_workbook.py

[Open the file](output/code/check_workbook.py) · Python code, 4 KB

```
"""
Test every crew and safety rule against the Schedule sheet of the finished workbook.
Shares no code with the program that drew the schedule.

    python check_workbook.py ../Kettleson_2026_creel_workbook.xlsx
"""
import openpyxl,datetime as dt,sys,collections
def audit(path):
    ws=openpyxl.load_workbook(path,data_only=False)['Schedule']
    hdr=None;R=[]
    for r in ws.iter_rows(values_only=True):
        if r[0]=='Shift': hdr=r;continue
        if hdr and r[0] and str(r[0]).startswith('K26-'): R.append(dict(zip(hdr,r)))
    def T(x): 
        h,m=map(int,x.split(':'));return h*60+m
    SUN=dict(zip([dt.date(2026,5,9)+dt.timedelta(7*k) for k in range(21)],"20:40 20:49 20:57 21:04 21:10 21:14 21:17 21:18 21:17 21:14 21:09 21:02 20:54 20:44 20:33 20:21 20:08 19:55 19:41 19:27 19:13".split()))
    out=[];A=lambda n,ok,d='':out.append((n,'OK' if ok else 'FAIL',d))
    D=[r['Date'].date() if isinstance(r['Date'],dt.datetime) else r['Date'] for r in R]
    A('One shift a day at most',len(set(D))==len(D),f'{len(D)} shifts on {len(set(D))} days')
    A('Dates inside May 9 to September 27',min(D)>=dt.date(2026,5,9) and max(D)<=dt.date(2026,9,27),f'{min(D):%b %-d} to {max(D):%b %-d}')
    hrs=sum(8*(2 if r['Second person'] else 1) for r in R);A('Paid hours, 8 per person per shift',hrs<=880,f'{hrs} of 880');A('Hours column agrees',hrs==sum(r['Paid hours'] for r in R))
    w=[T(r['Off water'])-T(r['On water']) for r in R];A('On the water 7.0 hours or less',max(w)<=420,f'longest {max(w)/60:.1f} h')
    A('On water 06:00 or later, off by 24:00',min(T(r['On water']) for r in R)>=360 and max(T(r['Off water']) for r in R)<=1440)
    bad=[]
    alone=[]
    for r,d in zip(R,D):
        s=SUN[max(k for k in SUN if k<=d)];s='19:11' if d==dt.date(2026,9,27) else s
        if r['Sunset']!=s:bad.append(d)
        if T(r['Off water'])>T(s) and not r['Second person']:bad.append(d)
        if not r['Second person']: alone.append(T(s)-T(r['Off water']))
    A('Two aboard on every shift that runs past sunset (F-12, App. B)',not bad,f'closest lead-alone finish {min(alone)} min before sunset')
    gaps=[((D[k+1]-D[k]).days*1440+T(R[k+1]['On water'])-30-T(R[k]['Off water'])-30)/60 for k in range(len(R)-1)]
    A('At least 9 h between paid end and next paid start',min(gaps)>=9,f'shortest {min(gaps):.1f} h')
    mon=lambda d:d-dt.timedelta(d.weekday());W=collections.defaultdict(set)
    for d in D:W[mon(d)].add(d.weekday())
    weeks=[dt.date(2026,5,11)+dt.timedelta(7*k) for k in range(20)]
    A('Lead: five shifts a week at most',max(len(W[x]) for x in weeks)<=5,f'most {max(len(W[x]) for x in weeks)}')
    A('Lead: two days off in a row every Monday-Sunday week',all(any(k not in W[x] and k+1 not in W[x] for k in range(6)) for x in weeks))
    om=[d for r,d in zip(R,D) if r['Second person']=='Omar Alvarez'];c=collections.Counter(mon(d) for d in om)
    A('Omar: June 1 to August 28, two a week at most',min(om)>=dt.date(2026,6,1) and max(om)<=dt.date(2026,8,28) and max(c.values())<=2,f'{len(om)} evenings')
    em=[d for r,d in zip(R,D) if r['Second person']=='Emeka Payne'];A('Emeka: six evenings at most, outside Omar\'s dates',len(em)<=6 and all(not dt.date(2026,6,1)<=d<=dt.date(2026,8,28) for d in em),', '.join(f'{d:%b %-d}' for d in em))
    A('Both opener days worked',{dt.date(2026,5,9),dt.date(2026,5,10)}<=set(D))
    bad=[]
    for r in R:
        for k in (1,2):
            s=T(r[f'Count {k} start']);e=s+(75 if s>=19*60 and r['Second person'] and k==2 else 65)
            if s<T(r['On water']) or e>T(r['Off water']):bad.append(r['Shift'])
        if T(r['Count 2 start'])<T(r['Count 1 start'])+65:bad.append(r['Shift'])
    A('Both counts fit inside the shift and do not overlap',not bad,'65 min by day, 75 allowed after dark')
    ff=[r for r,d in zip(R,D) if d==dt.date(2026,7,4)];A('Off the water before the July 4 north basin closure (21:00)',all(T(r['Off water'])<=1260 for r in ff))
    return out
if __name__=='__main__':
    for x in audit(sys.argv[1]): print(*x, sep=' | ')
```

## code/kl\_estimate.py

[Open the file](output/code/kl_estimate.py) · Python code, 8 KB

```
"""
Kettleson Lake creel survey: estimators.

2026 method, for month m and watch k (watch = part of the day, 1 to 5):

    boat-hours   B = sum  C[m,k] * rho[k]
    walleye      H = sum  C[m,k] * rho[k] * R[m,k]

    C    angling boat-hours of landing boats, from the three cameras (known, all days)
    rho  boats counted on the lake per camera boat out at the same time
         = sum w*y / sum w*c over counts
    R    walleye kept per boat-hour: mean over boats of fish kept in the last hour / that
         hour (or the whole trip if shorter), boats with at least half an hour in;
         shifts weighted by w * camera boats in the watch
    w    1 / selection probability

rho is fitted by watch over the season; R by month and part of day (06-17, 17-20, 20-24; the
last break is 19:00 from Aug 29). League nights and the Classic have their own cells.
The variance is linearised and summed by shift: the shift is the sampling unit.
"""
import numpy as np
import kl_schedule as ks

NDAY = ks.NDAY
MIN_HOURS = 0.5
CL = ks.IDX[ks.CLASSIC]
# columns
C_SID, C_D, C_K, C_W, C_Y, C_C = range(6)
I_SID, I_D, I_K, I_W, I_KEPT, I_HRS, I_PARTY, I_CB, I_LAST = range(9)


def rho_cell(d, k, league=None, classic=CL):
    league = ks.ISLEAGUE if league is None else league
    d, k = np.asarray(d, int), np.asarray(k, int)
    return np.where((d == classic) & (k <= 3), 50, k + 100 * (league[d] & (k >= 4)))


def rate_cell(d, k, month=None, league=None, classic=CL):
    month = ks.MONTH if month is None else month
    b = rho_cell(d, k, league, classic)
    part = np.where(np.asarray(k, int) <= 3, 1, k)          # 1 = daytime to 17:00, 4, 5
    return np.where(b >= 100, 1000 + b, np.where(b >= 50, 1050, 10 * month[np.asarray(d, int)] + part))


def lever(a, sid):
    """
    sqrt(1 - h), where h is the shift's share of its cell's weight. Dividing a residual by it
    makes up for the cell mean having been fitted to the same few shifts.
    """
    _, j = np.unique(sid, return_inverse=True)
    return np.sqrt(np.maximum(1 - np.bincount(j, a)[j] / a.sum(), 0.2))


def estimate(C, cn, iv, month=None, league=None, classic=CL, domain=None, minh=MIN_HOURS):
    """
    C: days x 5 camera boat-hours. cn: counts. iv: interviews.
    domain: days x 5 share of C to add up (default: everything).
    Returns {name: (estimate, se)} for B, A (angler-hours), H and H_<month>.
    """
    month = ks.MONTH if month is None else month
    D, K = np.meshgrid(np.arange(len(C)), np.arange(1, 6), indexing="ij")
    rc = rho_cell(D, K, league, classic)
    tc = rate_cell(D, K, month, league, classic)
    Cd = C if domain is None else C * domain
    crc = rho_cell(cn[:, C_D], cn[:, C_K], league, classic)
    sids = np.unique(np.r_[cn[:, C_SID], iv[:, I_SID]]).astype(int)
    pos = {s: i for i, s in enumerate(sids)}
    months = np.unique(month)
    nt = 1 + len(months)
    MM = np.stack([np.ones_like(D, bool)] + [month[D] == m for m in months])      # targets

    # boats on the lake per camera boat
    rho, ures = {}, {}
    allr = (cn[:, C_W] * cn[:, C_Y]).sum() / (cn[:, C_W] * cn[:, C_C]).sum()
    for x in np.unique(rc):
        g = crc == x
        wc = cn[g, C_W] * cn[g, C_C]
        if wc.sum() <= 0:
            rho[x], ures[x] = allr, (np.empty(0, int), np.empty(0))
            continue
        rho[x] = (cn[g, C_W] * cn[g, C_Y]).sum() / wc.sum()
        e = cn[g, C_W] * (cn[g, C_Y] - rho[x] * cn[g, C_C]) / wc.sum() / lever(wc, cn[g, C_SID])
        ures[x] = (np.array([pos[int(s)] for s in cn[g, C_SID]]), e)

    def total(val, ok):
        """Sum of C * rho * mean(val) with its variance, for every target."""
        est, U = np.zeros(nt), np.zeros((nt, len(sids)))
        if val is None:
            cells = {x: {0: 1.0} for x in rho}
            Rbar = None
        else:
            v, r = iv[ok], val[ok]
            # one record per shift and watch: mean over boats
            key = v[:, I_SID].astype(int) * 10 + v[:, I_K].astype(int)
            uk, inv = np.unique(key, return_inverse=True)
            m = np.bincount(inv)
            rb = np.bincount(inv, r) / m
            first = np.zeros(len(uk), int)
            first[inv[::-1]] = np.arange(len(v))[::-1]
            q = v[first]
            a = q[:, I_W] * np.maximum(q[:, I_CB], 1e-6)
            kk = q[:, I_K].astype(int)
            cell = rate_cell(q[:, I_D], q[:, I_K], month, league, classic)
            sp = np.array([pos[int(s)] for s in q[:, I_SID]])
        for x in rho:
            mx = rc == x
            if val is None:
                cm = (MM * (Cd * mx)).sum((1, 2))
                est += rho[x] * cm
                np.add.at(U.T, ures[x][0], np.outer(ures[x][1], cm))
                continue
            CR = np.zeros(nt)
            for y in np.unique(tc[mx]):
                cm = (MM * (Cd * (mx & (tc == y)))).sum((1, 2))
                h = cell == y
                watch = int(K[mx & (tc == y)][0])
                hk = kk <= 3 if watch <= 3 else kk == watch
                if not hk.any():                         # watch never worked (2025 evenings)
                    if cm.any():
                        raise ValueError(f"no interviews in watch {watch}")
                    continue
                big = (a[hk] * rb[hk]).sum() / a[hk].sum()
                if len(np.unique(sp[h])) >= 2:
                    R = (a[h] * rb[h]).sum() / a[h].sum()
                    e = a[h] * (rb[h] - R) / a[h].sum() / lever(a[h], sp[h])
                    np.add.at(U.T, sp[h], np.outer(e, cm * rho[x]))
                elif h.any():                            # lone shift: spread about the watch mean
                    R = (a[h] * rb[h]).sum() / a[h].sum()
                    np.add.at(U.T, sp[h], np.outer(a[h] / a[h].sum() * (rb[h] - big), cm * rho[x]))
                else:                                    # nobody there: season mean of the watch
                    R = big
                    e = a[hk] * (rb[hk] - big) / a[hk].sum() / lever(a[hk], sp[hk])
                    np.add.at(U.T, sp[hk], np.outer(e, cm * rho[x]))
                est += rho[x] * R * cm
                CR += R * cm
            np.add.at(U.T, ures[x][0], np.outer(ures[x][1], CR))
        return est, np.sqrt((U**2).sum(1)), U

    out = {}
    e, s, U = total(None, None)
    out["B"] = (e[0], s[0])
    for j, m in enumerate(months):
        out[f"B_{m}"] = (e[j + 1], s[j + 1])
    e, s, U = total(iv[:, I_PARTY], np.ones(len(iv), bool))
    out["A"] = (e[0], s[0])
    # S: kept so far / hours so far (the 2025 question). H: kept in the last hour / that hour,
    # which needs no assumption about when in the trip the fish come. H is the 2026 estimate.
    ok = iv[:, I_HRS] >= minh
    e, s, U = total(iv[:, I_KEPT] / iv[:, I_HRS], ok)
    res = {"S": (e, s)}
    if iv.shape[1] > I_LAST:
        e2, s2, U2 = total(iv[:, I_LAST] / np.minimum(iv[:, I_HRS], 1.0), ok)
        res["H"] = (e2, s2)
        if e[0] > 0 and e2[0] > 0:                       # are the two telling the same story?
            out["check"] = (e2[0] / e[0], e2[0] / e[0] * np.sqrt(((U2[0] / e2[0] - U[0] / e[0]) ** 2).sum()))
    for name, (e, s) in res.items():
        out[name] = (e[0], s[0])
        for j, m in enumerate(months):
            out[f"{name}_{m}"] = (e[j + 1], s[j + 1])
    out["rho"] = rho
    return out


def report_2025(y, y_we, kept, hrs, party, n_wd=97, n_we=45):
    """
    The published 2025 method (report TIF-25-18, section 2): mean count x 14 h x days
    by day type; total kept / total angler-hours; counts and interviews treated
    as independent observations.
    """
    B = vB = 0.0
    for sel, N in ((~y_we, n_wd), (y_we, n_we)):
        v = y[sel]
        B += v.mean() * 14 * N
        vB += (14 * N) ** 2 * v.var(ddof=1) / len(v)
    p = party.mean()
    ah = hrs * party
    r = kept.sum() / ah.sum()
    n = len(kept)
    vr = n / (n - 1) * ((kept - r * ah) ** 2).sum() / ah.sum() ** 2
    H = B * p * r
    rse = np.sqrt(vB / B**2 + vr / r**2)
    return dict(B=(B, np.sqrt(vB)), A=(B * p, np.sqrt(vB) * p), H=(H, H * rse), rate=(r, np.sqrt(vr)))
```

## code/kl\_run.py

[Open the file](output/code/kl_run.py) · Python code, 8 KB

```
"""
Kettleson Lake 2026 creel survey: draw the schedule and run the test.

    python kl_run.py schedule ../../inputs results     about 5 seconds
    python kl_run.py test     ../../inputs results     about 15 minutes
    python kl_run.py restate  ../../inputs results     2025 survey, re-estimated

First argument after the command: folder with the 2025 files. Second: where results go.
Needs Python 3.10+, numpy, pandas. Seeds are set below.
"""
import json
import os
import sys
import numpy as np
import pandas as pd
import kl_schedule as ks
import kl_simulate as si
import kl_estimate as es
import kl_test as kt

SEED_SCHEDULE = 20260509        # set before the draw; the first draw is the schedule
SEED_TEST = 2026
N_BASE, N_OTHER = 2000, 500
POINTS, WAYS = "ABCDEF", ("clockwise", "counter-clockwise")

# What the stress runs change. Base values are in kl_simulate.BASE.
SCENARIOS = {
    "Evening catch rate half what the trial found": dict(rate_eve=0.40),
    "Evening catch rate half as high again": dict(rate_eve=1.20),
    # the fall in catch rate with hours fished seen in 2025 is put inside the trip, not between
    # parties; rates rescaled so that the 2025 survey would still have read about 5,900
    "Fish come early in the trip": dict(front=0.63, rate_len=0.0, harvest=0.64),
    "One in ten earlier fish reported as last hour": dict(recall=0.10),
    "Days and parties far more variable": dict(day_cv=0.60, dock_cv=0.40, rate_day_cv=0.50, rate_shape=0.60),
    "More dock boats in July and August (+40%)": dict(dock_month={7: 1.4, 8: 1.4}),
    "One shift in eight lost": dict(p_lost=0.125),
    "A landing camera dark for 30 days": dict(cam_out_days=30),
}
LEVELS = {6000: 0.545, 7000: 0.636, 8000: 0.727, 9000: 0.818, 10000: 0.909, 11000: 1.0}


def clock(h):
    m = int(round(h * 60))
    return f"{m // 60:02d}:{m % 60:02d}"


def schedule(seed=SEED_SCHEDULE):
    D = ks.Design()
    rng = np.random.default_rng(seed)
    s = D.draw(rng)
    rows = []
    for n, d in enumerate(sorted(s), 1):
        t, day = s[d], ks.DATES[d]
        W = ks.watches(d, t)
        second = "" if t != "V" else ("Omar Alvarez" if ks.OMAR[0] <= day <= ks.OMAR[1] else "Emeka Payne")
        r = dict(shift=f"K26-{n:03d}", date=day, day=day.strftime("%a"), type=t,
                 on=clock(W[0][0]), off=clock(W[1][1]) if W[1][1] < 24 else "24:00",
                 sunrise=clock(ks.sunrise(day)), sunset=ks.sunset(day), lead="Olga Gilbert", second=second)
        for j, (lo, hi, k) in enumerate(W, 1):
            length = 75 if k == 5 else 65
            slots = int(((hi - lo) * 60 - length) // 5) + 1        # every 5 minutes, circuit ends inside the watch
            r[f"count{j}"] = clock(lo + 5 * int(rng.integers(slots)) / 60)
            r[f"point{j}"] = POINTS[rng.integers(6)]
            r[f"way{j}"] = WAYS[rng.integers(2)]
        r["prob"] = D.prob[d, ks.TYPES.index(t)]
        for j, (lo, hi, k) in enumerate(W, 1):
            r[f"weight{j}"] = ks.watch_weight(D.prob, d, t, k)
        r["hours"] = 16 if t == "V" else 8
        r["week"] = int(ks.WEEK[d])
        rows.append(r)
    P = pd.DataFrame(D.prob, columns=["E", "L", "V"])
    P.insert(0, "date", ks.DATES)
    return pd.DataFrame(rows), P, D


def fixed_days_off():
    """Emeka's request: Olga off every Tuesday and Wednesday. Same hours, league evenings moved."""
    a = [dict(b, v_wd=b["v_wd"] + b["v_lg"], v_lg=0) for b in ks.ALLOC]
    return ks.Design(a, off=(1, 2))


def fewer_evenings():
    """Omar one evening a week, the hours moved to lead-alone shifts."""
    a = [dict(b) for b in ks.ALLOC]
    a[1].update(omar=1, v_we=2, v_wd=1, v_lg=1, e_we=3, l_we=3, e_wd=5, l_wd=5)
    a[2].update(omar=1, v_we=2, v_wd=2, v_lg=1, e_we=4, l_we=4, e_wd=6, l_wd=6)
    a[3].update(omar=1, v_we=1, v_wd=2, v_lg=1, e_we=3, l_we=3, e_wd=5, l_wd=5)
    return ks.Design(a, cap=[2] + [5] * 20)


def test(inp, out):
    H = si.History(inp)
    D = ks.Design()
    base = kt.run(H, D, N_BASE, SEED_TEST, landing=True)
    base.round(3).to_csv(f"{out}/test_base_all_seasons.csv", index=False)
    kt.table_new(base).to_csv(f"{out}/test_base_2026_method.csv", index=False)
    kt.table_old(base).to_csv(f"{out}/test_base_2025_method.csv", index=False)
    print(kt.table_new(base).round(1).to_string(), "\n", kt.table_old(base).round(1).to_string(), flush=True)
    rows = []

    def add(name, r, old=True):
        a = kt.table_new(r).set_index("item")
        q = dict(scenario=name, seasons=len(r), true=r.true_harvest.mean())
        so = kt.score(r.new_S, r.new_se_S, r.true_harvest)
        q.update(sofar_bias=so["bias"], sofar_rse=so["rse"], sofar_cover=so["cover"], check=r.new_check.mean())
        # reporting rule: last hour above whole trip by more than two standard errors = recall at fault
        bad = r.new_check - 1 > 2 * r.new_se_check
        ru = kt.score(r.new_H.where(~bad, r.new_S), r.new_se_H.where(~bad, r.new_se_S), r.true_harvest)
        q.update(rule_used=bad.mean(), rule_bias=ru["bias"], rule_rse=ru["rse"], rule_cover=ru["cover"])
        for lab, it in [("effort", "Boat-hours, season"), ("harvest", "Walleye harvest, season")] + \
                [(m, f"Walleye harvest, {m}") for m in ("May", "June", "July", "August", "September")]:
            q[lab + "_bias"], q[lab + "_rse"], q[lab + "_cover"] = a.loc[it, ["bias", "rse", "cover"]]
        if old:
            o = kt.table_old(r).iloc[2]
            q["old_mean"], q["old_bias"], q["old_claimed"], q["old_cover"] = o.est, o.bias, o.claimed, o.cover
            q["change_2026"], q["change_2025"] = (r.frame_H.mean() / r.true_harvest_old.mean(), r.old_frame_H.mean() / r.true_harvest_old.mean())
        rows.append(q)
        pd.DataFrame(rows).to_csv(f"{out}/test_scenarios.csv", index=False)
        print(name, {k: round(v, 1) for k, v in q.items() if k != "scenario"}, flush=True)

    add("Base", base)
    for name, par in SCENARIOS.items():
        add(name, kt.run(H, D, N_OTHER, SEED_TEST + 1, par))
    off, half = fixed_days_off(), fewer_evenings()
    for name, design, par in [
            ("Design with Olga off every Tue and Wed", off, {}),
            ("Design with half the summer evenings", half, {}),
            ("League boats catch twice as fast: this design", D, dict(league_rate=2.0)),
            ("League boats catch twice as fast: Olga off Tue and Wed", off, dict(league_rate=2.0)),
            ("League boats catch half as fast: this design", D, dict(league_rate=0.5)),
            ("League boats catch half as fast: Olga off Tue and Wed", off, dict(league_rate=0.5))]:
        add(name, kt.run(H, design, N_OTHER, SEED_TEST + 1, par, old=False), False)
    lv = []
    for level, f in LEVELS.items():
        r = kt.run(H, D, N_OTHER, SEED_TEST + 2, dict(harvest=f))
        z = np.exp(kt.Z_SEASON * np.sqrt(np.log1p((r.new_se_H / r.new_H) ** 2)))
        lv.append(dict(level=level, true=r.true_harvest.mean(), over=(r.new_H > 8000).mean(),
                       clear_over=(r.new_H / z > 8000).mean(), clear_under=(r.new_H * z < 8000).mean(),
                       old_mean=r.old_H.mean(), old_over=(r.old_H > 8000).mean()))
        print(lv[-1], flush=True)
        pd.DataFrame(lv).to_csv(f"{out}/test_8000_level.csv", index=False)


def restate(inp, out):
    rows = []
    for name, kw in (("Thu-Mon, 06:00-20:00 (days the 2025 clerk could work)", {}),
                     ("All days, 06:00-20:00 (Tue and Wed filled from cameras)", dict(all_days=True))):
        e, C = kt.restate_2025(inp, **kw)
        for k in ("B", "S", "S_5", "S_6", "S_7", "S_8", "S_9"):
            rows.append(dict(frame=name, item=k, estimate=e[k][0], rse=100 * e[k][1] / e[k][0]))
    for mh in (0, 0.25):
        e, _ = kt.restate_2025(inp, minh=mh)
        rows.append(dict(frame=f"Thu-Mon, 06:00-20:00, boats with {mh} h or more", item="S", estimate=e["S"][0], rse=100 * e["S"][1] / e["S"][0]))
    t = pd.DataFrame(rows)
    t.to_csv(f"{out}/restated_2025.csv", index=False)
    print(t.round(1).to_string())
    print("camera boat-hours by watch", C.sum(0).round(), "total", C.sum().round())


if __name__ == "__main__":
    what, inp, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    if what == "schedule":
        s, P, D = schedule()
        s.to_csv(f"{out}/schedule.csv", index=False)
        P.to_csv(f"{out}/selection_probabilities.csv", index=False)
        json.dump(dict(legal_seasons=D.nseason, seed=SEED_SCHEDULE), open(f"{out}/schedule_info.json", "w"))
        print(s.to_string(), "\nlegal seasons: %.2g" % D.nseason, "hours", s.hours.sum())
    elif what == "test":
        test(inp, out)
    elif what == "restate":
        restate(inp, out)
```

## code/kl\_schedule.py

[Open the file](output/code/kl_schedule.py) · Python code, 11 KB

```
"""
Kettleson Lake 2026 creel survey: draw of the season schedule.

The number of shifts of each kind is fixed in advance (ALLOC, LATE). Every way of putting
them on the calendar that breaks no crew rule is counted, week by week, and one is drawn
with all legal seasons equally likely. The same counts give the exact probability that a
date is worked with a given shift type. Nothing is simulated here.

Rules built in (F-12 Rev 4 and the crew notes): one shift a day for Olga, at most five a week
(four here, five in one week), two days off in a row Monday-Sunday, nine hours between
paid shifts, two aboard after sunset, Omar two evenings a week from June 1 to Aug 28, Emeka
six evenings outside those dates and no more than one a week, both opener days worked.

Shift types   E  on the water 06:00-13:00 (from sunrise once that is later), lead alone
              L  13:00-20:00 to Aug 28, 13:00-19:00 from Aug 29, lead alone
              V  17:00-24:00, lead and a second person
"""
import datetime as dt
import numpy as np

START = dt.date(2026, 5, 9)
NDAY = 142
DATES = [START + dt.timedelta(days=k) for k in range(NDAY)]
IDX = {d: k for k, d in enumerate(DATES)}
HOLIDAYS = {dt.date(2026, 5, 25), dt.date(2026, 7, 3), dt.date(2026, 9, 7)}
LEAGUE = [dt.date(2026, 6, 3) + dt.timedelta(days=7 * k) for k in range(13)]
CLASSIC = dt.date(2026, 6, 13)
FIREWORKS = dt.date(2026, 7, 4)          # north basin shut 21:00-23:00: no V
LATE_SEASON = dt.date(2026, 8, 29)       # evening block starts 19:00 from here
OMAR = (dt.date(2026, 6, 1), dt.date(2026, 8, 28))

DOW = np.array([d.weekday() for d in DATES])
WE = np.array([d.weekday() >= 5 or d in HOLIDAYS for d in DATES])
ISLEAGUE = np.array([d in LEAGUE for d in DATES])
MONTH = np.array([d.month for d in DATES])
# week 0 = opener weekend; week 1 = May 11-17; ... week 20 = Sep 21-27
WEEK = np.array([0 if k < 2 else 1 + (k - 2) // 7 for k in range(NDAY)])
TYPES = "ELV"

# Sunset by week (F-12 Rev 4, Appendix B); index = weeks since Sat May 9
SUNSET = ["20:40", "20:49", "20:57", "21:04", "21:10", "21:14", "21:17", "21:18",
          "21:17", "21:14", "21:09", "21:02", "20:54", "20:44", "20:33", "20:21",
          "20:08", "19:55", "19:41", "19:27", "19:13"]


def sunset(d):
    return "19:11" if d == dt.date(2026, 9, 27) else SUNSET[(d - START).days // 7]


def sunrise(d, lat=46.38, lon=-95.45):
    """
    Sunrise, hours CDT, rounded up to 5 minutes (NOAA short formula). F-12 has no sunrise
    table; lat and lon are the values that return its sunset table to within a minute.
    """
    g = 2 * np.pi / 365 * (d.timetuple().tm_yday - 0.5)
    eq = 229.18 * (0.000075 + 0.001868 * np.cos(g) - 0.032077 * np.sin(g)
                   - 0.014615 * np.cos(2 * g) - 0.040849 * np.sin(2 * g))
    de = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g) - 0.006758 * np.cos(2 * g)
          + 0.000907 * np.sin(2 * g) - 0.002697 * np.cos(3 * g) + 0.00148 * np.sin(3 * g))
    la = np.radians(lat)
    ha = np.degrees(np.arccos(np.cos(np.radians(90.833)) / (np.cos(la) * np.cos(de)) - np.tan(la) * np.tan(de)))
    return float(np.ceil((720 - 4 * lon - eq - 300 - 4 * ha) / 5) * 5 / 60)


# ---------------------------------------------------------------- allocation
# Shifts fixed in advance, by block of whole weeks (Monday-Sunday).
#   v_we, v_wd, v_lg  evenings on weekend/holiday, ordinary weekday, league night
#   e_*, l_*          early and late shifts, weekend/holiday (we) or weekday (wd)
#   omar              evenings he works in every week of the block
KEYS = ("v_we", "v_wd", "v_lg", "e_we", "l_we", "e_wd", "l_wd")
ALLOC = [
    dict(name="May 9-31", weeks=(0, 1, 2, 3), omar=0,
         v_we=2, v_wd=1, v_lg=0, e_we=3, l_we=2, e_wd=2, l_wd=3),
    dict(name="Jun 1-28", weeks=(4, 5, 6, 7), omar=2,
         v_we=3, v_wd=3, v_lg=2, e_we=2, l_we=2, e_wd=2, l_wd=2),
    dict(name="Jun 29-Aug 2", weeks=(8, 9, 10, 11, 12), omar=2,
         v_we=4, v_wd=4, v_lg=2, e_we=2, l_we=3, e_wd=3, l_wd=2),
    dict(name="Aug 3-30", weeks=(13, 14, 15, 16), omar=2,
         v_we=3, v_wd=3, v_lg=2, e_we=2, l_we=2, e_wd=2, l_wd=2),
    dict(name="Aug 31-Sep 27", weeks=(17, 18, 19, 20), omar=0,
         v_we=0, v_wd=0, v_lg=0, e_we=3, l_we=2, e_wd=2, l_wd=3),
]
LATE = dict(we=1, wd=2)       # Emeka's evenings from all nights Aug 29-Sep 27
CAP = [2] + [4] * 15 + [5] + [4] * 4     # Olga's shifts a week (crew rule: 5 at most)


def week_patterns(w, omar, cap, off=()):
    """
    Every legal way to work week w, grouped by what it uses up.
    Returns {(counts, late_we, late_wd, starts_E, ends_V): array of patterns};
    a pattern is one code per day: 0 off, 1 E, 2 L, 3 V.
    """
    days = np.where(WEEK == w)[0]
    n = len(days)
    g = np.array(np.meshgrid(*[range(4)] * n, indexing="ij"), dtype=np.int8).reshape(n, -1).T
    on = g > 0
    ok = on.sum(1) <= cap
    if w == 0:
        ok &= on.all(1)                                             # opener: both days
    else:
        ok &= (~on[:, :-1] & ~on[:, 1:]).any(1)                     # two days off in a row
        for k in off:
            ok &= ~on[:, k]                                         # fixed days off (test only)
    ok &= ~((g[:, :-1] == 3) & (g[:, 1:] == 1)).any(1)              # nine hours' rest
    for k, d in enumerate(days):
        if DATES[d] == CLASSIC:
            ok &= g[:, k] == 1                                      # Classic: early, certain
        if DATES[d] == FIREWORKS:
            ok &= g[:, k] != 3
    we, lg = WE[days], ISLEAGUE[days]
    late = np.array([DATES[d] >= LATE_SEASON for d in days])
    v = g == 3
    ok &= (v & ~late).sum(1) == omar if omar else (v.sum(1) <= 1)   # Omar two, Emeka one
    ok &= (v & late).sum(1) <= 1
    g, v = g[ok], v[ok]
    e, l = g == 1, g == 2
    early = ~late
    cnt = np.stack([(v & early & we).sum(1), (v & early & ~we & ~lg).sum(1), (v & early & lg).sum(1),
                    (e & we).sum(1), (l & we).sum(1), (e & ~we).sum(1), (l & ~we).sum(1),
                    (v & late & we).sum(1), (v & late & ~we).sum(1), e[:, 0], v[:, -1]], 1).astype(int)
    out = {}
    for key, pat in zip(map(tuple, cnt), g):
        out.setdefault((key[:7], key[7], key[8], key[9], key[10]), []).append(pat)
    return {k: np.array(p) for k, p in out.items()}


class Design:
    """
    All legal seasons for one allocation, counted exactly week by week, so that
    draw() picks every legal season with the same chance and the selection
    probabilities are exact (forward and backward counts, no simulation).
    """

    def __init__(self, alloc=None, late=None, cap=None, off=()):
        self.alloc, self.late, cap = alloc or ALLOC, late or LATE, cap or CAP
        block = {w: b for b in self.alloc for w in b["weeks"]}
        last = {b["weeks"][-1] for b in self.alloc}
        first = {b["weeks"][0] for b in self.alloc}
        zero = (0,) * 7
        self.pat = [week_patterns(w, block[w]["omar"], cap[w], off) for w in range(21)]
        self.fwd = [{(zero, 0, 0, 0): 1.0}]               # state: used in block, late we, wd, V last night
        self.steps = []
        for w in range(21):
            goal = tuple(block[w][k] for k in KEYS)
            new, steps = {}, []
            for s, n in self.fwd[-1].items():
                for g, p in self.pat[w].items():
                    if s[3] and g[3]:
                        continue                          # Sunday evening, Monday early
                    u = tuple(a + b for a, b in zip(s[0], g[0]))
                    if any(a > b for a, b in zip(u, goal)):
                        continue
                    a, b = s[1] + g[1], s[2] + g[2]
                    if a > self.late["we"] or b > self.late["wd"]:
                        continue
                    if w in last:
                        if u != goal:
                            continue
                        u = zero
                    t = (u, a, b, g[4])
                    new[t] = new.get(t, 0.0) + n * len(p)
                    steps.append((s, g, t))
            self.fwd.append(new)
            self.steps.append(steps)
        self.bwd = [None] * 22
        self.bwd[21] = {t: float(t[1] == self.late["we"] and t[2] == self.late["wd"]) for t in self.fwd[21]}
        for w in range(20, -1, -1):
            b = {}
            for s, g, t in self.steps[w]:
                b[s] = b.get(s, 0.0) + len(self.pat[w][g]) * self.bwd[w + 1].get(t, 0.0)
            self.bwd[w] = b
        self.nseason = self.bwd[0][(zero, 0, 0, 0)]
        self.into = []
        for w in range(21):
            d = {}
            for s, g, t in self.steps[w]:
                q = len(self.pat[w][g]) * self.bwd[w + 1].get(t, 0.0)
                if q > 0:
                    d.setdefault(s, []).append((q, g, t))
            self.into.append({s: (np.cumsum([x[0] for x in v]), v) for s, v in d.items()})
        self.prob = np.zeros((NDAY, 3))
        for w in range(21):
            days = np.where(WEEK == w)[0]
            for s, g, t in self.steps[w]:
                q = self.fwd[w][s] * self.bwd[w + 1].get(t, 0.0)
                if q > 0:
                    for k in (1, 2, 3):
                        self.prob[days, k - 1] += q * (self.pat[w][g] == k).sum(0)
        self.prob /= self.nseason

    def draw(self, rng):
        """One season: dict day index -> 'E', 'L' or 'V'."""
        s, out = ((0,) * 7, 0, 0, 0), {}
        for w in range(21):
            c, v = self.into[w][s]
            _, g, s = v[int(np.searchsorted(c, rng.random() * c[-1], side="right"))]
            p = self.pat[w][g]
            p = p[rng.integers(len(p))]
            for d, k in zip(np.where(WEEK == w)[0], p):
                if k:
                    out[int(d)] = TYPES[k - 1]
        return out


# -------------------------------------------------------- shifts and watches
# The fishing day is read in five watches. Each shift covers two of them, with one
# count in each. The evening watch starts 20:00, or 19:00 from Aug 29.
LATE_DAY = np.array([d >= LATE_SEASON for d in DATES])
EVE = np.where(LATE_DAY, 19.0, 20.0)
DAWN = np.array([max(6.0, sunrise(d)) for d in DATES])       # alone only in daylight (F-12, section 2)


def watches(d, t):
    """[(from, to, watch number), ...] for shift type t on day d."""
    b = EVE[d]
    return {"E": [(DAWN[d], 9.5, 1), (9.5, 13, 2)],
            "L": [(13, 17, 3), (17, b, 4)],
            "V": [(17, b, 4), (b, 24, 5)]}[t]


def watch_weight(prob, d, t, k):
    """1 / chance that watch k of day d is worked (watch 4 is in both L and V)."""
    p = {1: prob[d, 0], 2: prob[d, 0], 3: prob[d, 1], 4: prob[d, 1] + prob[d, 2], 5: prob[d, 2]}[k]
    return 1 / p


def hours(s):
    t = list(s.values())
    return 8 * (t.count("E") + t.count("L")) + 16 * t.count("V")
```

## code/kl\_simulate.py

[Open the file](output/code/kl_simulate.py) · Python code, 11 KB

```
"""
Kettleson Lake creel survey: simulated seasons with known totals.

Every angling trip is generated: launch point, first line in, last line out,
party size, target, walleye kept and when. All settings are fitted to, or read from,
the 2025 landing camera log, counts, interviews and evening trial.
A "season" uses the 2026 calendar.
"""
import datetime as dt
import numpy as np
import pandas as pd
import kl_schedule as ks

NDAY = ks.NDAY
PUB, DOCK = 0, 1
PINES, COUNTY, SOUTH = 0, 1, 2

# Settings. "truncation" 21.2 h / 25.8 h: no 2025 camera trip that began before 17:00 ended
# after about 21:12, and none ended after 01:50.
BASE = dict(
    trip_mean=(4.09, 4.00, 3.26), trip_shape=(2.40, 2.74, 5.65), trip_end=(21.2, 21.2, 25.8),
    day_cv=0.45,            # day-to-day spread in launches beyond day type and month
    dock_day=0.70,          # dock and resort trips per landing trip, start before 17:00
    dock_eve=1.40,          # the same, start 17:00 or later
    dock_eve_longer=1.35,   # dock evening trips last longer
    dock_month={},          # e.g. {7: 1.4}: more dock boats in July
    dock_cv=0.20,           # day-to-day spread of those two ratios
    p_wae_day=0.65, p_wae_eve=0.90,
    rate_day=0.31,          # walleye kept per boat-hour, party targeting walleye
    rate_eve=0.80,          # the same for trips that start 17:00 or later
    rate_month={5: 1.35, 6: 0.90, 7: 0.95, 8: 1.05, 9: 1.05},
    rate_dock=1.10,
    rate_len=-0.50,         # longer trips have lower rates: rate ~ length**rate_len
    rate_party=0.45,
    rate_shape=0.95,        # gamma shape of party-to-party spread
    rate_day_cv=0.25,       # day-to-day spread of the catch rate
    front=1.0,              # catch accrues as (time/length)**front; <1 = early in trip
    recall=0.0,             # chance an earlier fish is reported as "last hour"
    p_lost=0.04,            # shifts lost to weather or breakdown
    cam_out_days=5,         # one landing camera dark this long, once
    effort=1.0, harvest=1.0, league=1.0,
    league_rate=1.0)        # league boats' catch rate against other evening boats


class History:
    """What the simulator takes from the 2025 files."""

    def __init__(self, folder):
        r = pd.read_csv(f"{folder}/ramp_camera_events_2025.csv", parse_dates=["timestamp"])
        r = r[(r.boat_type == "A") & (r.direction == "IN")].copy()
        r["date"] = r.timestamp.dt.normalize()
        r["h"] = (r.timestamp - r.date).dt.total_seconds() / 3600
        r["m"] = r.date.dt.month
        r["w"] = r.date.dt.dayofweek
        hol = pd.to_datetime(["2025-05-26", "2025-07-04", "2025-09-01"])
        r["we"] = (r.w >= 5) | r.date.isin(hol)
        pines = r.ramp == "Pines Landing"
        lg = pines & (r.w == 2) & r.m.between(6, 8) & (r.h > 16.5)
        cl = pines & (r.date == "2025-06-14") & (r.h < 10)
        self.league = r[lg].groupby("date").size().values          # boats per night
        self.league_start = r[lg].h.values
        self.classic = int(cl.sum())
        self.classic_start = r[cl].h.values
        o = r[~lg & ~cl]
        code = {"Pines Landing": PINES, "County Ramp": COUNTY, "South Access": SOUTH}
        self.pool, self.mean = {}, {}
        opener = pd.to_datetime(["2025-05-10", "2025-05-11"])
        cal = pd.DataFrame({"date": pd.date_range("2025-05-10", periods=142)})
        cal["m"], cal["w"] = cal.date.dt.month, cal.date.dt.dayofweek
        cal["we"] = (cal.w >= 5) | cal.date.isin(hol)
        for m in range(5, 10):
            for we in (False, True):
                g = o[(o.m == m) & (o.we == we) & ~o.date.isin(opener)]
                nd = ((cal.m == m) & (cal.we == we) & ~cal.date.isin(opener)).sum()
                self.pool[m, we] = (g.h.values, g.ramp.map(code).values)
                self.mean[m, we] = len(g) / nd
        for k, d in enumerate(opener):
            g = o[o.date == d]
            self.pool["open", k] = (g.h.values, g.ramp.map(code).values)
            self.mean["open", k] = len(g)


class Season:
    """Trip arrays, sorted by day."""
    pass


def make_season(hist, rng, par=None):
    p = dict(BASE)
    p.update(par or {})
    cv = p["day_cv"]
    day, start, ramp, kind, grp = [], [], [], [], []
    for d in range(NDAY):
        m, we = int(ks.MONTH[d]), bool(ks.WE[d])
        key = ("open", d) if d < 2 else (m, we)
        s0, r0 = hist.pool[key]
        c = 0.10 if d < 2 else cv
        mu = p["effort"] * hist.mean[key] * rng.gamma(1 / c**2, c**2)
        n = rng.poisson(mu)
        k = rng.integers(len(s0), size=n)
        s = s0[k] + rng.normal(0, 0.15, n)
        day.append(np.full(n, d)); start.append(s); ramp.append(r0[k])
        kind.append(np.zeros(n, int)); grp.append(np.zeros(n, int))
        # dock and resort boats
        f = rng.gamma(1 / p["dock_cv"]**2, p["dock_cv"]**2) * p["dock_month"].get(m, 1.0)
        for pool, kap in ((s0[s0 < 17], p["dock_day"]), (s0[s0 >= 17], p["dock_eve"])):
            share = len(pool) / len(s0)
            nd = rng.poisson(mu * share * kap * f)
            if nd and len(pool):
                s = pool[rng.integers(len(pool), size=nd)] + rng.normal(0, 0.15, nd)
                day.append(np.full(nd, d)); start.append(s); ramp.append(np.full(nd, -1))
                kind.append(np.ones(nd, int)); grp.append(np.zeros(nd, int))
        if ks.ISLEAGUE[d] and p["league"] > 0:
            n = min(34, rng.poisson(p["league"] * hist.league[rng.integers(len(hist.league))]))
            s = hist.league_start[rng.integers(len(hist.league_start), size=n)]
            day.append(np.full(n, d)); start.append(np.maximum(s, 17.6)); ramp.append(np.full(n, PINES))
            kind.append(np.zeros(n, int)); grp.append(np.ones(n, int))
        if ks.DATES[d] == ks.CLASSIC:
            n = min(120, rng.poisson(hist.classic))
            s = hist.classic_start[rng.integers(len(hist.classic_start), size=n)]
            day.append(np.full(n, d)); start.append(s); ramp.append(np.full(n, PINES))
            kind.append(np.zeros(n, int)); grp.append(np.full(n, 2))
    S = Season()
    S.day, S.start = np.concatenate(day), np.concatenate(start)
    S.ramp, S.kind, S.grp = np.concatenate(ramp), np.concatenate(kind), np.concatenate(grp)
    n = len(S.day)
    S.start = np.maximum(S.start, 4.5)
    per = np.where(S.start < 11, 0, np.where(S.start < 17, 1, 2))
    mean, shp, cut = (np.array(p[k])[per] for k in ("trip_mean", "trip_shape", "trip_end"))
    L = rng.gamma(shp, mean / shp)
    L = np.where((S.kind == DOCK) & (per == 2), L * p["dock_eve_longer"], L)
    end = np.minimum(S.start + L, cut)
    lg = S.grp == 1
    end[lg] = np.maximum(rng.normal(21.6, 0.4, lg.sum()), S.start[lg] + 1)
    cl = S.grp == 2
    end[cl] = rng.normal(14.8, 0.35, cl.sum())
    S.end = np.maximum(end, S.start + 0.15)
    L = S.end - S.start
    S.pos = rng.random(n)                         # place on the circuit, 0-1
    S.party = rng.choice([1, 2, 3, 4], n, p=[.26, .46, .21, .07])
    S.party[cl] = 2
    eve = per == 2
    wae = rng.random(n) < np.where(eve, p["p_wae_eve"], p["p_wae_day"])
    wae |= lg
    wae[cl] = rng.random(cl.sum()) < 0.8
    S.wae = wae
    # parties not after walleye are off the water within 30 minutes of sunset
    sun = np.array([int(x[:2]) + int(x[3:]) / 60 for x in map(ks.sunset, ks.DATES)])[S.day]
    off = ~wae & (S.end > sun + 0.5)
    S.end[off] = np.maximum(S.start[off] + 0.3, sun[off] + 0.5)
    L = S.end - S.start
    rm = np.array([p["rate_month"][int(m)] for m in ks.MONTH])[S.day]
    dayeff = rng.gamma(1 / p["rate_day_cv"]**2, p["rate_day_cv"]**2, NDAY)[S.day]
    R = np.where(eve, p["rate_eve"], p["rate_day"]) * rm * dayeff * p["harvest"]
    R = R * np.where(S.kind == DOCK, p["rate_dock"], 1.0) * np.where(lg, p["league_rate"], 1.0)
    R = R * (L / 3.5) ** p["rate_len"] * (S.party / 2) ** p["rate_party"]
    R = R * rng.gamma(p["rate_shape"], 1 / p["rate_shape"], n) * wae
    S.raw = rng.poisson(R * L)                    # before the daily limit
    S.limit = 6 * S.party
    S.kept = np.minimum(S.raw, S.limit)
    S.front = p["front"]
    S.first = np.searchsorted(S.day, np.arange(NDAY + 1))      # trips are built day by day
    S.par = p
    return S


def overlap(S, lo, hi, sel=None, w=None):
    """Boat-hours by day inside clock window lo-hi (hours)."""
    h = np.clip(np.minimum(S.end, hi) - np.maximum(S.start, lo), 0, None)
    if w is not None:
        h = h * w
    if sel is not None:
        h = h * sel
    return np.bincount(S.day, h, NDAY)


def truth(S):
    """Season and monthly totals, and the 2025 frame (Thu-Mon, 06:00-20:00)."""
    h = S.end - S.start
    T = {}
    T["boat_hours"] = h.sum()
    T["angler_hours"] = (h * S.party).sum()
    T["harvest"] = S.kept.sum()
    m = ks.MONTH[S.day]
    for k in range(5, 10):
        T[f"harvest_{k}"] = S.kept[m == k].sum()
        T[f"boat_hours_{k}"] = h[m == k].sum()
    inday = np.clip(np.minimum(S.end, 20) - np.maximum(S.start, 6), 0, None) / h
    f = ~np.isin(ks.DOW[S.day], (1, 2))
    T["harvest_old"] = (S.kept * inday)[f].sum()
    T["boat_hours_old"] = (h * inday)[f].sum()
    T["harvest_daytime_all"] = (S.kept * inday).sum()
    T["landings_share"] = S.kept[S.kind == PUB].sum() / S.kept.sum()
    T["pines_share"] = S.kept[S.ramp == PINES].sum() / S.kept.sum()
    return T


# ------------------------------------------------------------------ field work
def work(S, d, watches, rng, counts=None, circuit=(65 / 60, 72 / 60), dark=20.0):
    """
    Work one shift on day d. watches = [(lo, hi, label), ...], contiguous hours.
    One circuit starts at random in each watch (or at the times in counts),
    interviews fill the rest. Returns {label: dict(count, t0, t1, r=[...])}.
    Interview = (kept so far, hours so far, party size, kept in the last hour, clock time).
    """
    a, b = S.first[d], S.first[d + 1]
    st, en, pos = S.start[a:b], S.end[a:b], S.pos[a:b]
    out, circ = {}, []
    for k, (lo, hi, lab) in enumerate(watches):
        for c0 in (counts[k] if counts is not None else [None]):
            ln = circuit[1] if lo >= dark else circuit[0]
            if c0 is None:
                c0 = np.round(rng.uniform(lo, hi - ln) * 12) / 12
                c0 = min(max(c0, lo), hi - ln)
            x0, sgn = rng.integers(6) / 6, rng.choice([-1, 1])
            when = c0 + ln * ((sgn * (pos - x0)) % 1.0)       # boat passes each place once
            y = int(((st <= when) & (en > when)).sum())
            circ.append((c0, c0 + ln, y, lab))
            out.setdefault(lab, dict(c=[], r=[]))["c"].append((y, c0, c0 + ln))
    lo, hi = watches[0][0], watches[-1][1]
    t = lo + rng.uniform(0.1, 0.35)
    seen = set()
    blocks = sorted(circ)
    while t < hi - 0.02:
        hit = [c for c in blocks if c[0] - 0.12 < t < c[1]]
        if hit:
            t = hit[0][1] + rng.uniform(0.1, 0.35)
            continue
        on = np.where((st < t - 0.03) & (en > t))[0]
        on = [k for k in on if k not in seen]
        if not on:
            t += 0.25
            continue
        k = on[rng.integers(len(on))]
        seen.add(k)
        el = t - st[k]
        frac = (el / (en[k] - st[k])) ** S.front
        kept = min(rng.binomial(S.raw[a + k], frac), S.limit[a + k])
        # of those, kept in the last hour before the interview
        f0 = (max(el - 1, 0) / (en[k] - st[k])) ** S.front
        last = rng.binomial(kept, 1 - f0 / frac)
        last += rng.binomial(kept - last, S.par["recall"])
        hrs = np.round(el * 4) / 4 if el >= 0.5 else max(0.05, np.round(el * 20) / 20)
        lab = [w[2] for w in watches if w[0] <= t < w[1]][0]
        out.setdefault(lab, dict(c=[], r=[]))["r"].append((kept, hrs, int(S.party[a + k]), last, t))
        t += rng.uniform(25, 30) / 60
    return out
```

## code/kl\_test.py

[Open the file](output/code/kl_test.py) · Python code, 10 KB

```
"""
Kettleson Lake creel survey: put designs and estimators through simulated seasons.

run_one()     one simulated season; every method works the same season
restate_2025  the real 2025 survey, re-estimated with the 2026 formulas
"""
import numpy as np
import pandas as pd
import kl_schedule as ks
import kl_simulate as si
import kl_estimate as es

NDAY = ks.NDAY
OLD_DAYS = ~np.isin(ks.DOW, (1, 2))            # Thursday-Monday


def camera(S, rng):
    """
    What the three cameras deliver: a weight per trip. One camera is dark for a spell;
    those days are filled from the other two, scaled by the season share.
    """
    w = (S.kind == si.PUB).astype(float)
    n = int(S.par["cam_out_days"])
    if n:
        r, d0 = rng.integers(3), rng.integers(NDAY - n)
        out = (S.day >= d0) & (S.day < d0 + n)
        h = (S.end - S.start) * w * (S.grp == 0) * ~out
        f = h.sum() / h[S.ramp != r].sum()
        w = np.where(out & (S.kind == si.PUB), np.where(S.ramp == r, 0.0, np.where(S.grp == 0, f, 1.0)), w)
    return w


def cam_mean(S, cw, d, a, b):
    """Mean number of camera boats out on day d between clock hours a and b."""
    i, j = S.first[d], S.first[d + 1]
    h = np.clip(np.minimum(S.end[i:j], b) - np.maximum(S.start[i:j], a), 0, None)
    return (h * cw[i:j]).sum() / (b - a)


def cam_totals(S, cw):
    """Camera boat-hours, day x watch. Watch 1 takes in anything before 06:00, watch 5 after 24:00."""
    e = ks.EVE[S.day]
    return np.stack([si.overlap(S, 0, 9.5, w=cw), si.overlap(S, 9.5, 13, w=cw), si.overlap(S, 13, 17, w=cw),
                     si.overlap(S, 17, e, w=cw), si.overlap(S, e, 30, w=cw)], 1)


def old_frame(S, cw, C):
    """Share of each day x watch inside the 2025 frame (Thursday-Monday, 06:00-20:00)."""
    dom = np.zeros_like(C)
    dom[:, 1:4] = 1
    dom[:, 0] = si.overlap(S, 6, 9.5, w=cw) / np.maximum(C[:, 0], 1e-9)
    late = ks.LATE_DAY
    dom[late, 4] = (si.overlap(S, 19, 20, w=cw) / np.maximum(C[:, 4], 1e-9))[late]
    return dom * OLD_DAYS[:, None]


def field(S, cw, sched, prob, rng, p_lost):
    """Work a 2026 schedule; return count and interview tables."""
    cn, iv = [], []
    for sid, d in enumerate(sorted(sched)):
        if rng.random() < p_lost:
            continue
        t = sched[d]
        W = ks.watches(d, t)
        got = si.work(S, d, W, rng)
        for lo, hi, k in W:
            v = got.get(k)
            if v is None:
                continue
            w = ks.watch_weight(prob, d, t, k)
            cb = cam_mean(S, cw, d, lo, hi)
            for y, a, b in v["c"]:
                cn.append((sid, d, k, w, y, cam_mean(S, cw, d, a, b)))
            for kept, hrs, party, last, _ in v["r"]:
                iv.append((sid, d, k, w, kept, hrs, party, cb, last))
    return np.array(cn, float), np.array(iv, float)


def field_2025(S, cw, rng, p_lost, full=False):
    """Work a season the 2025 way: Thursday-Monday, coin toss, fixed count times."""
    cn, iv = [], []
    for sid, d in enumerate(np.where(OLD_DAYS)[0]):
        early = rng.random() < 0.5
        if rng.random() < p_lost:
            continue
        W = [(6, 9.5, 1), (9.5, 13, 2)] if early else [(13, 16.5, 3), (16.5, 20, 4)]
        got = si.work(S, d, [(W[0][0], W[1][1], 0)], rng, counts=[[9, 11.5] if early else [14.5, 17]])[0]
        for (y, a, b), (lo, hi, k) in zip(got["c"], W):
            cn.append((sid, d, k, 1.0, y, cam_mean(S, cw, d, a, b)))
        for kept, hrs, party, last, t in got["r"]:
            lo, hi, k = W[0] if t < W[0][1] else W[1]
            iv.append((sid, d, k, 1.0, kept, hrs, party, cam_mean(S, cw, d, lo, hi), last))
    return np.array(cn, float), np.array(iv, float)


def landing_clerk(S, rng, nshift=110, minutes=6):
    """
    Mr. Ostby's clerk: every shift at Pines Landing, finished trips, all fish counted.
    Best case: no shift lost, cameras used to carry the rate to all three landings.
    """
    blocks = [(0, 11), (11, 17.5), (17.5, 30)]
    tot, ret = np.zeros(3), np.zeros(3)
    for _ in range(nshift):
        d, b = rng.integers(NDAY), rng.integers(3)
        g = np.arange(S.first[d], S.first[d + 1])
        g = g[(S.ramp[g] == si.PINES) & (S.end[g] >= blocks[b][0]) & (S.end[g] < blocks[b][1])]
        g = rng.permutation(g)[: int(420 / minutes)]
        tot[b] += S.kept[g].sum()
        ret[b] += len(g)
    pub = S.kind == si.PUB
    est3 = est1 = 0.0
    for b, (lo, hi) in enumerate(blocks):
        n = pub & (S.end >= lo) & (S.end < hi)
        est3 += tot[b] / max(ret[b], 1) * n.sum()
        est1 += tot[b] / max(ret[b], 1) * (n & (S.ramp == si.PINES)).sum()
    return est3, est1


def run_one(hist, design, seed, par=None, old=True, landing=False):
    rng = np.random.default_rng(seed)
    S = si.make_season(hist, rng, par)
    T = si.truth(S)
    cw = camera(S, rng)
    C = cam_totals(S, cw)
    pl = S.par["p_lost"]
    r = {"true_" + k: v for k, v in T.items()}
    cn, iv = field(S, cw, design.draw(rng), design.prob, rng, pl)
    r["n_iv"], r["n_iv_used"] = len(iv), (iv[:, es.I_HRS] >= es.MIN_HOURS).sum()
    e = es.estimate(C, cn, iv)
    for k, v in e.items():
        if k != "rho":
            r["new_" + k], r["new_se_" + k] = v
    dom = old_frame(S, cw, C)
    e = es.estimate(C, cn, iv, domain=dom)         # boats Thu-Mon from cameras, rates from all days
    r["frame_H"], r["frame_se"] = e["S"]           # 2025 question in both years
    if old:
        cn, iv = field_2025(S, cw, rng, pl)
        d = cn[:, 1].astype(int)
        q = es.report_2025(cn[:, 4], ks.WE[d], iv[:, 4], iv[:, 5], iv[:, 6])
        for k in "BAH":
            r["old_" + k], r["old_se_" + k] = q[k]
        Co = np.stack([si.overlap(S, a, b, w=cw) for a, b in ((6, 9.5), (9.5, 13), (13, 16.5), (16.5, 20))]
                      + [np.zeros(NDAY)], 1) * OLD_DAYS[:, None]
        e = es.estimate(Co, cn, iv)
        r["old_frame_H"], r["old_frame_se"] = e["S"]
    if landing:
        r["landing3_H"], r["landing1_H"] = landing_clerk(S, rng)
    return r


def run(hist, design, n, seed, par=None, **kw):
    return pd.DataFrame([run_one(hist, design, [seed, k], par, **kw) for k in range(n)])


# ------------------------------------------------------------------- summary
Z_SEASON, Z_MONTH = 1.96, 2.36      # months rest on few shifts: t with 7 degrees of freedom


def score(est, se, true, z95=Z_SEASON):
    """
    Bias, real spread (rse), spread the survey would print (claimed) and cover of the 95%
    interval est*exp(+-z*s), s^2 = log(1 + rse^2). Percent.
    """
    m = true.mean()
    e = est - true
    z = np.sqrt(np.log1p((se / est) ** 2))
    lo, hi = est * np.exp(-z95 * z), est * np.exp(z95 * z)
    return dict(true=m, est=est.mean(), bias=100 * e.mean() / m, rse=100 * e.std(ddof=1) / m,
                rmse=100 * np.sqrt((e**2).mean()) / m, claimed=100 * np.sqrt((se**2).mean()) / est.mean(),
                cover=100 * ((true >= lo) & (true <= hi)).mean())


ROWS = [("Boat-hours, season", "B", "boat_hours"), ("Angler-hours, season", "A", "angler_hours"),
        ("Walleye harvest, season", "H", "harvest")] + [
        (f"Walleye harvest, {n}", f"H_{m}", f"harvest_{m}") for m, n in
        ((5, "May"), (6, "June"), (7, "July"), (8, "August"), (9, "September"))]


def table_new(r):
    return pd.DataFrame([dict(item=n, **score(r["new_" + a], r["new_se_" + a], r["true_" + b],
                                              Z_MONTH if "_" in a else Z_SEASON)) for n, a, b in ROWS])


def table_old(r):
    t = [dict(item=n, **score(r["old_" + a], r["old_se_" + a], r["true_" + b])) for n, a, b in ROWS[:3]]
    t.append(dict(item="Walleye harvest, against Thu-Mon 06:00-20:00 only",
                  **score(r["old_H"], r["old_se_H"], r["true_harvest_old"])))
    return pd.DataFrame(t)


# ------------------------------------------------------------ 2025, real data
def load_2025(folder):
    c = pd.read_csv(f"{folder}/kettleson_2025_counts.csv")
    i = pd.read_csv(f"{folder}/kettleson_2025_interviews.csv")
    r = pd.read_csv(f"{folder}/ramp_camera_events_2025.csv", parse_dates=["timestamp"])
    t0 = pd.Timestamp("2025-05-10")
    r = r[r.boat_type == "A"]
    out, n = {}, 143 * 1440
    for cam, g in r.groupby("ramp"):
        x = np.zeros(n)
        k = ((g.timestamp - t0).dt.total_seconds() // 60).astype(int).values
        np.add.at(x, k, np.where(g.direction == "IN", 1, -1))
        out[cam] = np.cumsum(x)
    pub = sum(out.values())
    # South Access camera dark July 14-18: scale the other two
    a, b = [int((pd.Timestamp(x) - t0).total_seconds() // 60) for x in ("2025-07-14 04:00", "2025-07-19 04:00")]
    rest = np.r_[0:a, b:n]
    cl = np.zeros(n, bool); cl[35 * 1440:36 * 1440] = True
    use = rest[~cl[rest]]
    f = pub[use].sum() / (pub - out["South Access"])[use].sum()
    pub[a:b] *= f
    return c, i, pub


def restate_2025(folder, minh=es.MIN_HOURS, all_days=False):
    """2025 walleye harvest, Thursday-Monday 06:00-20:00, with the 2026 formulas."""
    c, i, pub = load_2025(folder)
    t0 = pd.Timestamp("2025-05-10")
    days = pd.date_range(t0, periods=142)
    dow, month = days.dayofweek.values, days.month.values
    league = (dow == 2) & (days >= "2025-06-04") & (days <= "2025-08-27")
    m = lambda d, a, b: pub[int(d * 1440 + a * 60):int(d * 1440 + b * 60)]
    W = {1: (6, 9.5), 2: (9.5, 13), 3: (13, 16.5), 4: (16.5, 20), 5: (20, 26)}
    C = np.array([[m(d, *W[k]).sum() / 60 for k in range(1, 6)] for d in range(142)])
    hr = lambda s: s.str[:2].astype(int) + s.str[3:].astype(int) / 60
    c = c[c.remarks.isna()].copy()
    c["d"] = (pd.to_datetime(c.date) - t0).dt.days
    c["h"] = hr(c.count_start)
    sid = {s: k for k, s in enumerate(sorted(c.shift_id.unique()))}
    cn, iv = [], []
    for q in c.itertuples():
        k = {"09:00": 1, "11:30": 2, "14:30": 3, "17:00": 4}[q.count_start]
        cn.append((sid[q.shift_id], q.d, k, 1.0, q.angling_boats, m(q.d, q.h, q.h + 65 / 60).mean()))
    i = i.copy()
    i["d"] = (pd.to_datetime(i.date) - t0).dt.days
    i["h"] = hr(i.interview_time)
    for q in i.itertuples():
        k = min(k for k in (1, 2, 3, 4) if q.h < W[k][1] + (k == 4))
        iv.append((sid[q.shift_id], q.d, k, 1.0, q.walleye_kept, q.hours_fished, q.party_size, m(q.d, *W[k]).mean()))
    dom = np.ones_like(C); dom[:, 4] = 0
    if not all_days:
        dom *= ~np.isin(dow, (1, 2))[:, None]
    e = es.estimate(C, np.array(cn, float), np.array(iv, float), month=month, league=league,
                    classic=35, domain=dom, minh=minh)
    return e, C
```

## code/README.txt

[Open the file](output/code/README.txt) · text, 1 KB

```
Kettleson Lake 2026 creel survey: code
Python 3.10 or later, numpy, pandas. (openpyxl for check_workbook.py.)

  python kl_run.py schedule <folder with the 2025 files> results    a few seconds
  python kl_run.py restate  <folder with the 2025 files> results    a few seconds
  python kl_run.py test     <folder with the 2025 files> results    about 15 minutes
  python check_workbook.py  ../Kettleson_2026_creel_workbook.xlsx   crew and safety rules

kl_schedule.py   calendar, crew rules, allocation, exact draw and probabilities
kl_simulate.py   simulated seasons with known totals, and the field work on them
kl_estimate.py   2026 estimators and standard errors; the published 2025 method
kl_test.py       runs each method on each season and scores it; 2025 re-estimated
kl_run.py        seeds, stress cases, command line
results/         output of the three commands, as used in the plan and workbook

Seeds: schedule 20260509 (first draw kept), test 2026. Both are in kl_run.py.
The published 2025 method in kl_estimate.report_2025 returns the published 2025 figures
(30,831 boat-hours; 5,994 walleye; 9.9%) when given the 2025 files.
```

## code/results/restated\_2025.csv

[Open the file](output/code/results/restated_2025.csv) · CSV table, 2 KB

| frame | item | estimate | rse |
|---|---|---|---|
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | B | 21579.68639126418 | 1.5472977265484678 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S | 4942.304075253354 | 13.473638167928073 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S\_5 | 1438.2106166778613 | 36.34849897928377 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S\_6 | 971.1182642527535 | 17.053418100568205 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S\_7 | 868.0719320928044 | 19.688978292122144 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S\_8 | 1183.2994332787946 | 26.35555857652895 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | S\_9 | 481.60382895114054 | 23.080749897072177 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | B | 27501.00527871108 | 1.4834538419033467 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S | 6232.037792813666 | 13.00149346298974 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S\_5 | 1671.7025274131406 | 36.42429491836425 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S\_6 | 1192.991826566014 | 16.92545938139422 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S\_7 | 1178.875260615009 | 18.47682215222355 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S\_8 | 1495.1316484133365 | 25.349000064386278 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | S\_9 | 693.3365298061649 | 23.073684352743456 |
| Thu-Mon, 06:00-20:00, boats with 0 h or more | S | 6196.119614536547 | 13.031249125977704 |
| Thu-Mon, 06:00-20:00, boats with 0.25 h or more | S | 5312.027593456929 | 11.054495442308049 |

## code/results/schedule.csv

[Open the file](output/code/results/schedule.csv) · CSV table, 13 KB

| shift | date | day | type | on | off | sunrise | sunset | lead | second | count1 | point1 | way1 | count2 | point2 | way2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K26-001 | 2026-05-09 | Sat | E | 06:00 | 13:00 | 06:00 | 20:40 | Olga Gilbert |   | 06:30 | D | counter-clockwise | 11:25 | C | counter-clockwise |
| K26-002 | 2026-05-10 | Sun | E | 06:00 | 13:00 | 06:00 | 20:40 | Olga Gilbert |   | 06:40 | C | counter-clockwise | 10:30 | F | counter-clockwise |
| K26-003 | 2026-05-14 | Thu | E | 06:00 | 13:00 | 05:50 | 20:40 | Olga Gilbert |   | 06:30 | A | clockwise | 11:05 | E | counter-clockwise |
| K26-004 | 2026-05-15 | Fri | E | 06:00 | 13:00 | 05:50 | 20:40 | Olga Gilbert |   | 06:40 | F | counter-clockwise | 11:50 | E | counter-clockwise |
| K26-005 | 2026-05-16 | Sat | V | 17:00 | 24:00 | 05:50 | 20:49 | Olga Gilbert | Emeka Payne | 18:55 | F | clockwise | 20:25 | E | clockwise |
| K26-006 | 2026-05-18 | Mon | V | 17:00 | 24:00 | 05:50 | 20:49 | Olga Gilbert | Emeka Payne | 17:00 | B | counter-clockwise | 22:45 | C | counter-clockwise |
| K26-007 | 2026-05-22 | Fri | L | 13:00 | 20:00 | 05:45 | 20:49 | Olga Gilbert |   | 14:35 | F | counter-clockwise | 17:40 | F | clockwise |
| K26-008 | 2026-05-23 | Sat | L | 13:00 | 20:00 | 05:45 | 20:57 | Olga Gilbert |   | 13:55 | A | counter-clockwise | 18:20 | E | clockwise |
| K26-009 | 2026-05-24 | Sun | E | 06:00 | 13:00 | 05:40 | 20:57 | Olga Gilbert |   | 06:30 | E | clockwise | 11:00 | E | counter-clockwise |
| K26-010 | 2026-05-25 | Mon | V | 17:00 | 24:00 | 05:40 | 20:57 | Olga Gilbert | Emeka Payne | 17:45 | A | counter-clockwise | 20:45 | B | counter-clockwise |
| K26-011 | 2026-05-27 | Wed | L | 13:00 | 20:00 | 05:40 | 20:57 | Olga Gilbert |   | 15:05 | A | clockwise | 17:25 | A | counter-clockwise |
| K26-012 | 2026-05-28 | Thu | L | 13:00 | 20:00 | 05:40 | 20:57 | Olga Gilbert |   | 14:40 | D | counter-clockwise | 18:10 | A | counter-clockwise |
| K26-013 | 2026-05-31 | Sun | L | 13:00 | 20:00 | 05:35 | 21:04 | Olga Gilbert |   | 15:15 | C | clockwise | 17:00 | F | counter-clockwise |
| K26-014 | 2026-06-02 | Tue | V | 17:00 | 24:00 | 05:35 | 21:04 | Olga Gilbert | Omar Alvarez | 18:10 | F | clockwise | 21:25 | B | clockwise |
| K26-015 | 2026-06-03 | Wed | V | 17:00 | 24:00 | 05:35 | 21:04 | Olga Gilbert | Omar Alvarez | 18:00 | B | counter-clockwise | 22:35 | A | counter-clockwise |
| K26-016 | 2026-06-06 | Sat | L | 13:00 | 20:00 | 05:35 | 21:10 | Olga Gilbert |   | 14:10 | C | clockwise | 17:15 | D | counter-clockwise |
| K26-017 | 2026-06-07 | Sun | E | 06:00 | 13:00 | 05:35 | 21:10 | Olga Gilbert |   | 07:40 | D | clockwise | 10:15 | A | counter-clockwise |
| K26-018 | 2026-06-08 | Mon | E | 06:00 | 13:00 | 05:30 | 21:10 | Olga Gilbert |   | 06:30 | B | clockwise | 11:15 | F | counter-clockwise |
| K26-019 | 2026-06-10 | Wed | V | 17:00 | 24:00 | 05:30 | 21:10 | Olga Gilbert | Omar Alvarez | 18:00 | A | clockwise | 22:10 | C | counter-clockwise |
| K26-020 | 2026-06-13 | Sat | E | 06:00 | 13:00 | 05:30 | 21:14 | Olga Gilbert |   | 08:20 | C | counter-clockwise | 11:35 | C | clockwise |
| K26-021 | 2026-06-14 | Sun | V | 17:00 | 24:00 | 05:30 | 21:14 | Olga Gilbert | Omar Alvarez | 17:25 | C | counter-clockwise | 20:40 | E | clockwise |
| K26-022 | 2026-06-15 | Mon | L | 13:00 | 20:00 | 05:30 | 21:14 | Olga Gilbert |   | 15:35 | B | clockwise | 18:50 | C | counter-clockwise |
| K26-023 | 2026-06-17 | Wed | E | 06:00 | 13:00 | 05:30 | 21:14 | Olga Gilbert |   | 07:20 | A | clockwise | 10:10 | A | clockwise |
| K26-024 | 2026-06-20 | Sat | V | 17:00 | 24:00 | 05:30 | 21:17 | Olga Gilbert | Omar Alvarez | 18:30 | F | clockwise | 22:30 | A | clockwise |
| K26-025 | 2026-06-21 | Sun | V | 17:00 | 24:00 | 05:30 | 21:17 | Olga Gilbert | Omar Alvarez | 17:10 | D | counter-clockwise | 20:50 | F | counter-clockwise |
| K26-026 | 2026-06-22 | Mon | V | 17:00 | 24:00 | 05:30 | 21:17 | Olga Gilbert | Omar Alvarez | 17:45 | D | counter-clockwise | 22:40 | A | counter-clockwise |
| K26-027 | 2026-06-25 | Thu | L | 13:00 | 20:00 | 05:35 | 21:17 | Olga Gilbert |   | 14:50 | B | counter-clockwise | 17:25 | D | counter-clockwise |
| K26-028 | 2026-06-26 | Fri | V | 17:00 | 24:00 | 05:35 | 21:17 | Olga Gilbert | Omar Alvarez | 18:25 | F | clockwise | 22:30 | D | counter-clockwise |
| K26-029 | 2026-06-27 | Sat | L | 13:00 | 20:00 | 05:35 | 21:18 | Olga Gilbert |   | 13:45 | B | counter-clockwise | 18:35 | D | counter-clockwise |
| K26-030 | 2026-06-29 | Mon | V | 17:00 | 24:00 | 05:35 | 21:18 | Olga Gilbert | Omar Alvarez | 17:05 | A | counter-clockwise | 20:00 | E | counter-clockwise |
| K26-031 | 2026-07-01 | Wed | V | 17:00 | 24:00 | 05:35 | 21:18 | Olga Gilbert | Omar Alvarez | 17:45 | F | clockwise | 22:05 | F | counter-clockwise |
| K26-032 | 2026-07-04 | Sat | L | 13:00 | 20:00 | 05:35 | 21:17 | Olga Gilbert |   | 14:10 | B | counter-clockwise | 17:25 | C | counter-clockwise |
| K26-033 | 2026-07-05 | Sun | E | 06:00 | 13:00 | 05:40 | 21:17 | Olga Gilbert |   | 08:05 | C | counter-clockwise | 11:40 | D | clockwise |
| K26-034 | 2026-07-06 | Mon | E | 06:00 | 13:00 | 05:40 | 21:17 | Olga Gilbert |   | 08:05 | A | clockwise | 10:25 | F | counter-clockwise |
| K26-035 | 2026-07-08 | Wed | V | 17:00 | 24:00 | 05:40 | 21:17 | Olga Gilbert | Omar Alvarez | 18:40 | C | counter-clockwise | 20:05 | F | counter-clockwise |
| K26-036 | 2026-07-11 | Sat | V | 17:00 | 24:00 | 05:45 | 21:14 | Olga Gilbert | Omar Alvarez | 17:10 | F | clockwise | 20:30 | F | counter-clockwise |
| K26-037 | 2026-07-12 | Sun | L | 13:00 | 20:00 | 05:45 | 21:14 | Olga Gilbert |   | 15:55 | A | counter-clockwise | 17:35 | B | clockwise |
| K26-038 | 2026-07-15 | Wed | E | 06:00 | 13:00 | 05:45 | 21:14 | Olga Gilbert |   | 06:20 | B | counter-clockwise | 10:35 | A | counter-clockwise |
| K26-039 | 2026-07-16 | Thu | V | 17:00 | 24:00 | 05:45 | 21:14 | Olga Gilbert | Omar Alvarez | 17:40 | C | clockwise | 20:00 | B | counter-clockwise |
| K26-040 | 2026-07-17 | Fri | V | 17:00 | 24:00 | 05:50 | 21:14 | Olga Gilbert | Omar Alvarez | 17:40 | F | clockwise | 21:20 | E | clockwise |
| K26-041 | 2026-07-19 | Sun | E | 06:00 | 13:00 | 05:50 | 21:09 | Olga Gilbert |   | 07:25 | A | clockwise | 11:15 | E | counter-clockwise |
| K26-042 | 2026-07-20 | Mon | E | 06:00 | 13:00 | 05:50 | 21:09 | Olga Gilbert |   | 06:50 | C | clockwise | 10:50 | C | counter-clockwise |
| K26-043 | 2026-07-21 | Tue | L | 13:00 | 20:00 | 05:50 | 21:09 | Olga Gilbert |   | 13:00 | C | counter-clockwise | 17:30 | C | clockwise |
| K26-044 | 2026-07-25 | Sat | V | 17:00 | 24:00 | 05:55 | 21:02 | Olga Gilbert | Omar Alvarez | 18:50 | D | clockwise | 22:00 | D | clockwise |
| K26-045 | 2026-07-26 | Sun | V | 17:00 | 24:00 | 06:00 | 21:02 | Olga Gilbert | Omar Alvarez | 18:40 | B | clockwise | 22:05 | D | counter-clockwise |
| K26-046 | 2026-07-27 | Mon | V | 17:00 | 24:00 | 06:00 | 21:02 | Olga Gilbert | Omar Alvarez | 17:20 | D | counter-clockwise | 21:10 | C | clockwise |
| K26-047 | 2026-07-29 | Wed | L | 13:00 | 20:00 | 06:00 | 21:02 | Olga Gilbert |   | 13:25 | D | counter-clockwise | 17:50 | B | counter-clockwise |
| K26-048 | 2026-08-01 | Sat | L | 13:00 | 20:00 | 06:05 | 20:54 | Olga Gilbert |   | 14:10 | F | clockwise | 17:35 | A | clockwise |
| K26-049 | 2026-08-02 | Sun | V | 17:00 | 24:00 | 06:05 | 20:54 | Olga Gilbert | Omar Alvarez | 17:10 | D | clockwise | 21:30 | E | counter-clockwise |
| K26-050 | 2026-08-03 | Mon | L | 13:00 | 20:00 | 06:10 | 20:54 | Olga Gilbert |   | 13:20 | B | clockwise | 18:20 | A | counter-clockwise |
| K26-051 | 2026-08-07 | Fri | V | 17:00 | 24:00 | 06:15 | 20:54 | Olga Gilbert | Omar Alvarez | 17:35 | C | counter-clockwise | 20:00 | D | clockwise |
| K26-052 | 2026-08-08 | Sat | V | 17:00 | 24:00 | 06:15 | 20:44 | Olga Gilbert | Omar Alvarez | 18:10 | B | counter-clockwise | 22:45 | C | counter-clockwise |
| K26-053 | 2026-08-09 | Sun | L | 13:00 | 20:00 | 06:15 | 20:44 | Olga Gilbert |   | 14:35 | E | clockwise | 18:05 | A | counter-clockwise |
| K26-054 | 2026-08-10 | Mon | E | 06:15 | 13:00 | 06:15 | 20:44 | Olga Gilbert |   | 06:35 | F | counter-clockwise | 11:00 | B | counter-clockwise |
| K26-055 | 2026-08-14 | Fri | E | 06:20 | 13:00 | 06:20 | 20:44 | Olga Gilbert |   | 07:40 | F | counter-clockwise | 11:10 | D | counter-clockwise |
| K26-056 | 2026-08-15 | Sat | V | 17:00 | 24:00 | 06:25 | 20:33 | Olga Gilbert | Omar Alvarez | 17:45 | B | counter-clockwise | 21:55 | C | clockwise |
| K26-057 | 2026-08-16 | Sun | V | 17:00 | 24:00 | 06:25 | 20:33 | Olga Gilbert | Omar Alvarez | 18:00 | D | clockwise | 20:35 | B | counter-clockwise |
| K26-058 | 2026-08-17 | Mon | V | 17:00 | 24:00 | 06:25 | 20:33 | Olga Gilbert | Omar Alvarez | 17:55 | C | counter-clockwise | 21:20 | A | counter-clockwise |
| K26-059 | 2026-08-19 | Wed | V | 17:00 | 24:00 | 06:30 | 20:33 | Olga Gilbert | Omar Alvarez | 18:55 | F | clockwise | 22:05 | C | clockwise |

… (19 more rows and more columns in the original file)

## code/results/schedule\_info.json

[Open the file](output/code/results/schedule_info.json) · JSON data, 1 KB

```
{"legal_seasons": 1.097938953746533e+40, "seed": 20260509}
```

## code/results/selection\_probabilities.csv

[Open the file](output/code/results/selection_probabilities.csv) · CSV table, 10 KB

| date | E | L | V |
|---|---|---|---|
| 2026-05-09 | 0.5240995435168733 | 0.273961338066329 | 0.20193911841679782 |
| 2026-05-10 | 0.22220248849084903 | 0.31032971567346934 | 0.4674677958356816 |
| 2026-05-11 | 0.09723150106504505 | 0.2609101959896724 | 0.1001995916840621 |
| 2026-05-12 | 0.1318508213258997 | 0.18912462431437496 | 0.0716278929180064 |
| 2026-05-13 | 0.1618991783954229 | 0.2215586710086871 | 0.08446301602795295 |
| 2026-05-14 | 0.1424253789285156 | 0.2005942698912902 | 0.07589760605039256 |
| 2026-05-15 | 0.16379121447368836 | 0.22617647598152027 | 0.05521852514912634 |
| 2026-05-16 | 0.3526311947124584 | 0.19747973925500273 | 0.14098954542389702 |
| 2026-05-17 | 0.3125616089302279 | 0.2167729439431423 | 0.24731337857734345 |
| 2026-05-18 | 0.14226466394864407 | 0.24531648705638542 | 0.10404683612731173 |
| 2026-05-19 | 0.1291993282426345 | 0.18998633204951293 | 0.07567203959914401 |
| 2026-05-20 | 0.15711178643960352 | 0.21675066626766396 | 0.08820979811912255 |
| 2026-05-21 | 0.1390173676410487 | 0.19920831020144583 | 0.08009197218509831 |
| 2026-05-22 | 0.1604390910243712 | 0.22358129828668558 | 0.06020369659022504 |
| 2026-05-23 | 0.3458262790401387 | 0.19264082742810124 | 0.14790114204547186 |
| 2026-05-24 | 0.3232790831905238 | 0.2326554091372229 | 0.1968647376218902 |
| 2026-05-25 | 0.2739972235039396 | 0.18621818574449978 | 0.22977389067407422 |
| 2026-05-26 | 0.11891190596197414 | 0.21727107772986523 | 0.054934293944831875 |
| 2026-05-27 | 0.14670602822553314 | 0.19564490027729667 | 0.0575526719094544 |
| 2026-05-28 | 0.14705769226055146 | 0.1974941408871948 | 0.052721773482114605 |
| 2026-05-29 | 0.1620940420670756 | 0.2163825500584185 | 0.03916028621315982 |
| 2026-05-30 | 0.3383225654130854 | 0.18294129378245913 | 0.13908342674337335 |
| 2026-05-31 | 0.3070800132019081 | 0.20700054696977624 | 0.22866696466147218 |
| 2026-06-01 | 0.15474100961778006 | 0.13148938793760404 | 0.21172785037450387 |
| 2026-06-02 | 0.11344131394540347 | 0.10751815189366531 | 0.1715520020809934 |
| 2026-06-03 | 0.10729942634352585 | 0.08298711288284921 | 0.4337333071697183 |
| 2026-06-04 | 0.08885911228177987 | 0.11991690407242232 | 0.18314036209339002 |
| 2026-06-05 | 0.1344513442372422 | 0.11043903084920917 | 0.1679011742187457 |
| 2026-06-06 | 0.1541160490730143 | 0.274900582013307 | 0.3584803185242898 |
| 2026-06-07 | 0.11072508228411351 | 0.30911549256808374 | 0.47346498553835903 |
| 2026-06-08 | 0.069849457463184 | 0.07404129854903174 | 0.29913541897841384 |
| 2026-06-09 | 0.06359709346712052 | 0.062264660808653026 | 0.2350748420261011 |
| 2026-06-10 | 0.04586327769493223 | 0.03911378583263731 | 0.6793988438742684 |
| 2026-06-11 | 0.022931638847466115 | 0.047981449627088335 | 0.21917578844948593 |
| 2026-06-12 | 0.11450319521351637 | 0.0933856815124129 | 0.0 |
| 2026-06-13 | 0.9999999999999996 | 0.0 | 0.0 |
| 2026-06-14 | 0.18188754455286546 | 0.18458091643109195 | 0.5672151066717308 |
| 2026-06-15 | 0.09106904614393001 | 0.13698841090250227 | 0.23439361998875363 |
| 2026-06-16 | 0.11186868171307839 | 0.10819397440031193 | 0.16796168027060798 |
| 2026-06-17 | 0.10797083453575534 | 0.08358426741482608 | 0.44469625321922307 |
| 2026-06-18 | 0.08834590523340119 | 0.12218924513344684 | 0.18619520278372628 |
| 2026-06-19 | 0.1354196559636563 | 0.11275359842782261 | 0.17155120057224188 |
| 2026-06-20 | 0.1568861459313597 | 0.2864183857893025 | 0.35496936014056035 |
| 2026-06-21 | 0.12335881177539434 | 0.3349530366352116 | 0.44023268302488644 |
| 2026-06-22 | 0.11621685019257397 | 0.1365240996190321 | 0.22615564744909125 |
| 2026-06-23 | 0.11028838710902789 | 0.10954217287144678 | 0.16932944069280692 |
| 2026-06-24 | 0.10474218160129206 | 0.08436793396508821 | 0.4421715957367898 |
| 2026-06-25 | 0.08655470973838002 | 0.12298770385739498 | 0.18566876487657633 |
| 2026-06-26 | 0.13198687865695374 | 0.11373112944255447 | 0.17103700514456266 |
| 2026-06-27 | 0.15562757539106128 | 0.2827226892052403 | 0.35705496119146823 |
| 2026-06-28 | 0.11739879099219158 | 0.32730889735776264 | 0.44858258490870484 |
| 2026-06-29 | 0.09876536119330502 | 0.0820847337214366 | 0.2959724076935279 |
| 2026-06-30 | 0.06713817311679009 | 0.060517466622383366 | 0.22051183323292034 |
| 2026-07-01 | 0.09278918112926406 | 0.05152353956452717 | 0.41455907340241666 |
| 2026-07-02 | 0.09178604225294072 | 0.08916606717658226 | 0.27335597566046094 |
| 2026-07-03 | 0.11020161625266975 | 0.18433024341444224 | 0.34876763064601835 |
| 2026-07-04 | 0.2503713406850891 | 0.4144371505740255 | 0.0 |
| 2026-07-05 | 0.23386805225259782 | 0.17302103204394545 | 0.4468330793646551 |
| 2026-07-06 | 0.12720363931624476 | 0.10357820203989244 | 0.2508345443593772 |

… (83 more rows in the original file)

## code/results/test\_8000\_level.csv

[Open the file](output/code/results/test_8000_level.csv) · CSV table, 1 KB

| level | true | over | clear\_over | clear\_under | old\_mean | old\_over |
|---|---|---|---|---|---|---|
| 6000 | 6202.856 | 0.02 | 0.0 | 0.494 | 3177.337691748029 | 0.0 |
| 7000 | 7211.164 | 0.178 | 0.004 | 0.174 | 3697.9742067178495 | 0.0 |
| 8000 | 8201.73 | 0.516 | 0.05 | 0.034 | 4174.807277768733 | 0.0 |
| 9000 | 9168.462 | 0.802 | 0.17 | 0.01 | 4771.568776876499 | 0.0 |
| 10000 | 10122.192 | 0.944 | 0.416 | 0.0 | 5275.788246479314 | 0.0 |
| 11000 | 11055.22 | 0.988 | 0.672 | 0.0 | 5805.586564063957 | 0.0 |

## code/results/test\_base\_2025\_method.csv

[Open the file](output/code/results/test_base_2025_method.csv) · CSV table, 1 KB

| item | true | est | bias | rse | rmse | claimed | cover |
|---|---|---|---|---|---|---|---|
| Boat-hours, season | 34294.956781961024 | 29552.617136893085 | -13.828096286047472 | 3.7328126533885735 | 14.322819912864409 | 5.49463053709085 | 22.85 |
| Angler-hours, season | 71598.87578899991 | 61763.12755757755 | -13.737294228484908 | 3.8712964400400516 | 14.272094989123639 | 5.495341919477197 | 24.349999999999998 |
| Walleye harvest, season | 11033.237 | 5799.161039082066 | -47.43916912976613 | 5.472343367425264 | 47.753600245244264 | 10.065056988527875 | 0.0 |
| Walleye harvest, against Thu-Mon 06:00-20:00 only | 4960.574732877383 | 5799.161039082066 | 16.90502313465321 | 10.342508513676254 | 19.816503369602025 | 10.065056988527875 | 67.85 |

## code/results/test\_base\_2026\_method.csv

[Open the file](output/code/results/test_base_2026_method.csv) · CSV table, 1 KB

| item | true | est | bias | rse | rmse | claimed | cover |
|---|---|---|---|---|---|---|---|
| Boat-hours, season | 34294.956781961024 | 34249.440289972124 | -0.13272065708753056 | 2.9052975347807957 | 2.907601788680546 | 3.1608110110701233 | 95.75 |
| Angler-hours, season | 71598.87578899991 | 71500.29514056617 | -0.13768463170323758 | 3.491264715625367 | 3.4931063407403804 | 3.6961439070628415 | 95.6 |
| Walleye harvest, season | 11033.237 | 11048.762867252091 | 0.14071905871405624 | 13.079034097379791 | 13.076521104921154 | 12.92805949889279 | 93.10000000000001 |
| Walleye harvest, May | 2213.388 | 2275.759134166062 | 2.817903330372346 | 31.74843409230986 | 31.86533641685601 | 28.86921535518703 | 93.10000000000001 |
| Walleye harvest, June | 2135.592 | 2141.362439134605 | 0.27020325673656864 | 27.222804146763643 | 27.217338864778753 | 25.648696583176214 | 94.69999999999999 |
| Walleye harvest, July | 2513.9525 | 2467.001394494864 | -1.8676210272523264 | 24.03340387187234 | 24.099869454400142 | 23.989603098727606 | 94.85 |
| Walleye harvest, August | 2706.46 | 2624.9875169700795 | -3.0102969572770477 | 23.324216651810556 | 23.511889771993616 | 23.40694958137389 | 95.05 |
| Walleye harvest, September | 1463.8445 | 1539.6523824864794 | 5.1786841079417565 | 36.911814716484855 | 37.26418647604057 | 34.598951774298506 | 92.9 |

## code/results/test\_base\_all\_seasons.csv

[Open the file](output/code/results/test_base_all_seasons.csv) · CSV table, 1.1 MB

| true\_boat\_hours | true\_angler\_hours | true\_harvest | true\_harvest\_5 | true\_boat\_hours\_5 | true\_harvest\_6 | true\_boat\_hours\_6 | true\_harvest\_7 | true\_boat\_hours\_7 | true\_harvest\_8 | true\_boat\_hours\_8 | true\_harvest\_9 | true\_boat\_hours\_9 | true\_harvest\_old | true\_boat\_hours\_old | true\_harvest\_daytime\_all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 34143.176 | 71307.024 | 10390 | 2180 | 6702.407 | 1944 | 7786.405 | 2318 | 7884.877 | 2263 | 6897.759 | 1685 | 4871.728 | 4921.962 | 22474.208 | 6292.732 |
| 34353.228 | 71677.347 | 11053 | 2494 | 7199.491 | 2339 | 8257.468 | 2083 | 6334.918 | 2506 | 7705.248 | 1631 | 4856.103 | 5244.599 | 22768.016 | 6570.962 |
| 34298.704 | 71275.636 | 11062 | 2263 | 6641.006 | 2003 | 7480.301 | 2808 | 8732.239 | 2670 | 6942.701 | 1318 | 4502.457 | 4869.145 | 21809.97 | 6333.961 |
| 34559.591 | 72449.737 | 10764 | 1792 | 5880.74 | 2196 | 8257.323 | 2252 | 7170.739 | 2825 | 8206.166 | 1699 | 5044.623 | 4649.301 | 21988.993 | 6128.886 |
| 35540.661 | 73732.62 | 10769 | 2104 | 6593.304 | 2416 | 8216.048 | 2175 | 7898.534 | 2290 | 7070.562 | 1784 | 5762.214 | 4912.848 | 23323.067 | 6274.67 |
| 34457.562 | 71711.858 | 11086 | 2236 | 6451.258 | 1991 | 8316.155 | 2730 | 8069.583 | 2538 | 6832.921 | 1591 | 4787.645 | 4825.017 | 21894.014 | 6484.901 |
| 33453.052 | 69393.116 | 10929 | 2291 | 6713.414 | 2022 | 6734.789 | 2124 | 7288.244 | 2864 | 7753.056 | 1628 | 4963.55 | 4576.704 | 20535.686 | 6489.775 |
| 34641.911 | 71584.907 | 11197 | 1972 | 6488.987 | 2334 | 8080.819 | 2610 | 8225.265 | 2992 | 7738.279 | 1289 | 4108.56 | 4864.379 | 22286.632 | 6563.556 |
| 32861.079 | 68681.203 | 10606 | 1858 | 6061.105 | 1887 | 6929.259 | 2624 | 8330.741 | 2806 | 6940.617 | 1431 | 4599.358 | 4727.335 | 21164.749 | 6195.517 |
| 33112.114 | 69090.924 | 11369 | 2176 | 6000.563 | 2373 | 8432.367 | 2789 | 7383.144 | 2537 | 6620.88 | 1494 | 4675.16 | 4977.393 | 20402.742 | 6730.727 |
| 34504.335 | 71982.048 | 11293 | 2192 | 6740.803 | 2132 | 8013.579 | 2598 | 7992.926 | 2715 | 7067.002 | 1656 | 4690.026 | 4947.773 | 21663.81 | 6463.267 |
| 34417.673 | 71214.167 | 11331 | 2361 | 6745.14 | 2249 | 7845.671 | 2631 | 7753.627 | 2504 | 6956.933 | 1586 | 5116.303 | 5138.491 | 21496.126 | 6862.784 |
| 36028.171 | 75617.114 | 11871 | 2211 | 6248.202 | 2468 | 9064.924 | 2606 | 7718.056 | 2823 | 7737.866 | 1763 | 5259.123 | 5468.006 | 23038.62 | 7016.162 |
| 33767.512 | 70956.62 | 10707 | 1806 | 5412.065 | 2334 | 8468.632 | 2572 | 7495.096 | 2549 | 7981.623 | 1446 | 4410.096 | 4814.512 | 21752.736 | 6334.649 |
| 34120.26 | 71340.365 | 10509 | 1966 | 5996.43 | 2472 | 9104.828 | 2265 | 7845.628 | 2305 | 6597.154 | 1501 | 4576.22 | 4678.765 | 21962.014 | 6192.088 |
| 34729.174 | 72083.432 | 11360 | 2279 | 6811.737 | 2002 | 7760.775 | 2758 | 7964.616 | 2685 | 7035.407 | 1636 | 5156.638 | 5239.778 | 21891.767 | 6842.132 |
| 32779.15 | 68800.584 | 9933 | 1950 | 6529.292 | 1970 | 7327.818 | 2557 | 8600.628 | 2043 | 5950.52 | 1413 | 4370.891 | 4570.345 | 21167.078 | 5954.039 |
| 34993.541 | 73003.119 | 11663 | 2196 | 6390.318 | 2528 | 9250.603 | 2744 | 8278.692 | 2718 | 6714.066 | 1477 | 4359.861 | 5117.934 | 22209.214 | 6704.565 |
| 34937.259 | 73180.992 | 10987 | 2050 | 6677.984 | 2232 | 7711.056 | 2473 | 8454.49 | 2876 | 7014.81 | 1356 | 5078.919 | 4907.383 | 22679.346 | 6519.652 |
| 33749.293 | 70612.807 | 10872 | 2468 | 6155.601 | 2199 | 8709.141 | 2525 | 8227.687 | 2412 | 6346.537 | 1268 | 4310.327 | 5110.085 | 22323.948 | 6533.713 |
| 36715.596 | 76687.62 | 11953 | 2308 | 6814.796 | 2193 | 7735.854 | 3445 | 10224.558 | 2774 | 7564.633 | 1233 | 4375.755 | 5433.758 | 23229.455 | 7210.982 |
| 32057.323 | 66663.941 | 10759 | 2058 | 5665.687 | 2125 | 7421.941 | 2362 | 7079.762 | 2472 | 6823.368 | 1742 | 5066.566 | 4859.773 | 20651.689 | 6349.464 |
| 33408.397 | 69669.073 | 10953 | 2081 | 7014.817 | 2281 | 7623.462 | 2421 | 7191.212 | 2894 | 7790.336 | 1276 | 3788.57 | 4773.645 | 21353.208 | 6389.928 |
| 33449.098 | 70204.744 | 10460 | 2060 | 5972.375 | 1773 | 6589.191 | 2689 | 9001.45 | 2520 | 6774.931 | 1418 | 5111.152 | 4694.241 | 20992.241 | 6233.765 |
| 34010.443 | 71200.729 | 10130 | 2258 | 7381.135 | 2041 | 7857.681 | 2187 | 7726.751 | 2491 | 6797.246 | 1153 | 4247.629 | 4489.465 | 21881.984 | 6020.954 |
| 35528.711 | 74391.763 | 11473 | 2355 | 7314.751 | 2164 | 8007.402 | 2821 | 8548.369 | 2795 | 7339.652 | 1338 | 4318.537 | 5141.902 | 22373.038 | 6831.78 |
| 35737.493 | 74542.505 | 11778 | 2683 | 8359.466 | 2358 | 7921.555 | 2316 | 7369.418 | 2973 | 7177.99 | 1448 | 4909.063 | 5625.417 | 24330.267 | 7041.074 |
| 33741.589 | 70090.06 | 10777 | 2025 | 5890.651 | 2196 | 7885.257 | 2440 | 7630.188 | 2451 | 7610.57 | 1665 | 4724.921 | 4935.676 | 21954.336 | 6347.673 |
| 35337.908 | 74034.653 | 11034 | 1987 | 6775.81 | 1926 | 7633.577 | 2795 | 8917.255 | 2793 | 7694.409 | 1533 | 4316.857 | 4828.203 | 22668.11 | 6450.233 |
| 36464.005 | 76145.184 | 12237 | 2670 | 6992.456 | 2575 | 9536.858 | 2731 | 8941.736 | 2584 | 6325.226 | 1677 | 4667.73 | 5901.154 | 23959.851 | 7547.28 |
| 33970.939 | 70899.56 | 11005 | 1941 | 5940.677 | 2149 | 7779.051 | 2523 | 8532.398 | 2905 | 7104.276 | 1487 | 4614.536 | 4872.963 | 21915.57 | 6521.902 |
| 32657.377 | 68182.191 | 10750 | 2130 | 5962.961 | 1882 | 7230.427 | 2396 | 7378.463 | 2870 | 7409.194 | 1472 | 4676.332 | 4805.838 | 20677.093 | 6408.248 |
| 35728.675 | 74801.583 | 11712 | 2463 | 6574.97 | 2313 | 8569.855 | 2785 | 8874.044 | 2524 | 6878.258 | 1627 | 4831.548 | 5189.267 | 22491.567 | 6888.066 |
| 34342.683 | 72088.797 | 10765 | 1924 | 5801.499 | 2086 | 7897.357 | 2735 | 8783.173 | 2402 | 7289.593 | 1618 | 4571.061 | 4977.203 | 22224.845 | 6579.509 |
| 33758.557 | 70749.932 | 11212 | 2047 | 5944.721 | 2034 | 8202.244 | 3123 | 8776.585 | 2714 | 6842.844 | 1294 | 3992.162 | 4858.142 | 21306.973 | 6756.578 |
| 34324.195 | 71947.635 | 10739 | 2103 | 6134.959 | 1873 | 7351.274 | 2850 | 8981.193 | 2700 | 7580.239 | 1213 | 4276.529 | 4884.545 | 21855.46 | 6409.201 |
| 32279.656 | 67556.089 | 10146 | 1867 | 6110.489 | 1878 | 7423.19 | 2786 | 8619.363 | 2490 | 6321.841 | 1125 | 3804.773 | 4504.978 | 20525.579 | 6049.871 |
| 33884.945 | 70654.229 | 10405 | 1812 | 5352.388 | 2081 | 7727.958 | 2265 | 7228.431 | 2954 | 8703.096 | 1293 | 4873.072 | 4653.919 | 22210.062 | 6025.204 |
| 32889.857 | 68423.414 | 10068 | 2156 | 6233.604 | 1914 | 7284.649 | 2273 | 7951.744 | 2479 | 7035.397 | 1246 | 4384.465 | 4474.368 | 20821.017 | 5994.205 |
| 34779.747 | 72231.516 | 11499 | 2094 | 6941.862 | 2745 | 8326.767 | 2524 | 7124.446 | 2601 | 7821.412 | 1535 | 4565.259 | 5285.953 | 22604.795 | 6724.374 |
| 33748.782 | 70193.387 | 11237 | 2451 | 6885.563 | 2054 | 7305.127 | 2405 | 7804.021 | 2789 | 7073.295 | 1538 | 4680.777 | 5054.756 | 21464.965 | 6751.836 |
| 34971.472 | 72538.824 | 11575 | 2453 | 6689.382 | 2308 | 8051.251 | 2724 | 9097.525 | 2568 | 6593.916 | 1522 | 4539.399 | 5344.283 | 22572.232 | 6930.201 |
| 34384.243 | 71844.462 | 11338 | 2263 | 6365.418 | 2065 | 7274.227 | 2579 | 8468.173 | 3067 | 7963.912 | 1364 | 4312.514 | 5033.551 | 21306.664 | 6624.381 |
| 32666.534 | 67868.448 | 10806 | 2049 | 5531.5 | 2013 | 6996.324 | 2424 | 7704.248 | 3005 | 8257.755 | 1315 | 4176.708 | 4750.713 | 20635.758 | 6332.212 |
| 33615.166 | 69842.507 | 10881 | 2017 | 5950.794 | 2426 | 8491.011 | 2283 | 7605.312 | 2814 | 7210.321 | 1341 | 4357.727 | 4879.25 | 21411.771 | 6372.209 |
| 34984.529 | 73077.307 | 11371 | 2609 | 7750.821 | 2378 | 8633.022 | 2429 | 7574.408 | 2701 | 6859.051 | 1254 | 4167.227 | 4997.659 | 22445.224 | 6589.834 |
| 35379.418 | 73217.29 | 11445 | 2514 | 7375.005 | 2250 | 8676.281 | 2366 | 7447.078 | 2867 | 7799.836 | 1448 | 4081.217 | 5356.929 | 23548.07 | 6960.424 |
| 36921.241 | 76612.647 | 11061 | 2016 | 6570.307 | 2084 | 8602.949 | 2721 | 8901.641 | 2697 | 7698.273 | 1543 | 5148.07 | 5139.206 | 24450.014 | 6558.843 |
| 34478.972 | 72298.852 | 10509 | 1877 | 6248.784 | 2152 | 8278.895 | 2343 | 7890.388 | 2572 | 6991.057 | 1565 | 5069.848 | 4723.212 | 23128.479 | 6210.949 |
| 33550.166 | 70058.649 | 10693 | 2261 | 6718.582 | 1851 | 7465.753 | 2577 | 8244.36 | 2421 | 6570.279 | 1583 | 4551.194 | 4802.473 | 21381.373 | 6407.752 |
| 34460.169 | 72337.882 | 10826 | 2318 | 7141.44 | 2133 | 7971.543 | 2184 | 7224.993 | 2635 | 7122.988 | 1556 | 4999.205 | 4996.65 | 22148.691 | 6557.292 |
| 32744.719 | 68207.135 | 10723 | 2199 | 6540.498 | 2023 | 7597.865 | 2199 | 6700.883 | 2774 | 7395.032 | 1528 | 4510.441 | 4815.137 | 20938.489 | 6314.594 |
| 33699.221 | 70660.575 | 10877 | 1995 | 6615.86 | 2215 | 8049.698 | 2434 | 7461.716 | 2884 | 7271.626 | 1349 | 4300.322 | 4851.976 | 21849.712 | 6407.997 |
| 32564.182 | 68130.073 | 10414 | 1794 | 5783.327 | 2020 | 7423.458 | 2423 | 7751.342 | 2601 | 7072.473 | 1576 | 4533.582 | 4654.768 | 20337.261 | 6171.769 |
| 36376.781 | 75312.441 | 11398 | 2159 | 6597.584 | 1940 | 7909.301 | 2830 | 8955.49 | 3243 | 8938.95 | 1226 | 3975.456 | 4951.709 | 22832.867 | 6745.689 |
| 33597.011 | 69985.342 | 11185 | 1960 | 6106.948 | 2156 | 7723.707 | 2370 | 7243.041 | 3140 | 7628.054 | 1559 | 4895.261 | 4705.795 | 21365.218 | 6374.067 |
| 33769.376 | 70454.966 | 10889 | 2380 | 6902.969 | 2042 | 8101.543 | 2204 | 7351.519 | 2670 | 6802.159 | 1593 | 4611.187 | 4957.103 | 21959.52 | 6276.558 |
| 35674.258 | 74945.605 | 11858 | 2506 | 7052.564 | 2469 | 8144.137 | 2629 | 8143.364 | 2585 | 7027.421 | 1669 | 5306.772 | 5523.821 | 23563.233 | 6998.607 |
| 35117.813 | 73402.204 | 10864 | 2001 | 5513.522 | 2091 | 7790.586 | 2661 | 10163.275 | 2431 | 6978.569 | 1680 | 4671.862 | 4801.709 | 22308.838 | 6426.329 |

… (1,941 more rows and more columns in the original file)

## code/results/test\_scenarios.csv

[Open the file](output/code/results/test_scenarios.csv) · CSV table, 9 KB

| scenario | seasons | true | sofar\_bias | sofar\_rse | sofar\_cover | check | rule\_used | rule\_bias | rule\_rse | rule\_cover | effort\_bias | effort\_rse | effort\_cover | harvest\_bias | harvest\_rse |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Base | 2000 | 11033.237 | 0.2507105417190887 | 11.770914330686168 | 93.45 | 0.999095460952949 | 0.026 | -0.1895748268864937 | 12.913504081414635 | 93.2 | -0.13272065708753056 | 2.9052975347807957 | 95.75 | 0.14071905871405624 | 13.079034097379791 |
| Evening catch rate half what the trial found | 500 | 8243.354 | -1.1859068495829883 | 13.080480139269978 | 92.60000000000001 | 0.9995370960466736 | 0.022 | -1.5264037426711543 | 14.5095719207067 | 93.8 | -0.16919272534537388 | 2.974852448802295 | 96.0 | -1.2163531978947733 | 14.744159602030782 |
| Evening catch rate half as high again | 500 | 13286.976 | 2.5162696032258483 | 11.58619546269532 | 94.0 | 0.999051532331764 | 0.038 | 2.0214035990875376 | 12.44385115968104 | 94.8 | -0.207850361563862 | 2.9870679760782815 | 94.39999999999999 | 2.4295065105156133 | 12.681906886443379 |
| Fish come early in the trip | 500 | 7761.62 | 36.68160024693119 | 16.381781113935375 | 25.2 | 0.7761657159583812 | 0.0 | 6.206824638464416 | 15.689139051673376 | 92.0 | -0.08751449173791183 | 2.9212507704988924 | 95.39999999999999 | 6.206824638464416 | 15.689139051673376 |
| One in ten earlier fish reported as last hour | 500 | 11001.242 | 0.45937676155106405 | 12.073597985115173 | 93.0 | 1.1353256680194528 | 0.634 | 3.3162842329742186 | 12.852291942051421 | 91.60000000000001 | -0.12464273148362401 | 2.810607187624645 | 96.0 | 13.971810683292327 | 14.292306843495991 |
| Days and parties far more variable | 500 | 10462.71 | 3.106696984996346 | 15.819879243113318 | 92.4 | 0.9991165363437066 | 0.036 | 2.512924419234026 | 16.71476747311593 | 91.60000000000001 | -0.2779846158515388 | 3.261872912301373 | 96.39999999999999 | 2.988666695753075 | 16.882416382716602 |
| More dock boats in July and August (+40%) | 500 | 12092.98 | 0.34589701528949907 | 12.754091142636929 | 94.6 | 0.9968687052026216 | 0.024 | -0.2019787563842466 | 14.100428741626901 | 92.60000000000001 | -0.360885453620529 | 3.120416974066395 | 96.6 | 0.10211037235705846 | 14.335648375717989 |
| One shift in eight lost | 500 | 11001.242 | 0.5611797557076119 | 13.218049139938016 | 90.2 | 0.9961184791771948 | 0.018 | -0.04423621136753405 | 14.588074073510562 | 90.60000000000001 | 0.07722580656721306 | 3.0011307879058946 | 95.39999999999999 | 0.21225582508935714 | 14.763070288286281 |
| A landing camera dark for 30 days | 500 | 11001.242 | 1.1267018482919444 | 11.755131217977898 | 93.8 | 0.9973299842931237 | 0.024 | 0.5583973430662879 | 12.950893032998065 | 95.0 | -0.015420353635595307 | 2.929155076778348 | 97.6 | 0.8471941753801245 | 13.211984283526466 |
| Design with Olga off every Tue and Wed | 500 | 11001.242 | 0.671419349954059 | 11.687904953634899 | 93.60000000000001 | 0.9999908177199129 | 0.032 | 0.19803162282665543 | 13.074552118701995 | 93.60000000000001 | 1.7203385858712152 | 2.7639993698315415 | 93.0 | 0.6544571553975459 | 13.348131699932708 |
| Design with half the summer evenings | 500 | 11001.242 | 1.5265000529820671 | 12.410097919402878 | 94.6 | 1.0002773671674225 | 0.028 | 1.2033832835109184 | 13.749746911852963 | 94.6 | 0.3443168965302935 | 3.167765081112844 | 95.6 | 1.5658765975694546 | 14.062200147190582 |
| League boats catch twice as fast: this design | 500 | 11622.99 | -0.5875926499150983 | 12.0267193362795 | 93.8 | 0.9966619099823029 | 0.042 | -1.3930557790125226 | 13.18975643373061 | 93.4 | -0.38365260024725756 | 3.079960037633333 | 94.0 | -0.9117411251029135 | 13.416100323796602 |
| League boats catch twice as fast: Olga off Tue and Wed | 500 | 11622.99 | -4.197560918205872 | 11.768032170900879 | 88.6 | 0.9999173209094888 | 0.044 | -4.722721400788786 | 12.969593046427157 | 90.0 | 1.6897970991252627 | 3.0180410964946582 | 90.8 | -4.184235453705777 | 13.317189179020076 |
| League boats catch half as fast: this design | 500 | 10608.824 | 1.4627368034558057 | 12.003365240146394 | 92.60000000000001 | 0.9998310322308273 | 0.03 | 1.0507557851420415 | 13.235270677510513 | 93.4 | -0.025022859570224824 | 2.874783135871074 | 96.2 | 1.463016056860009 | 13.36995363872521 |
| League boats catch half as fast: Olga off Tue and Wed | 500 | 10608.824 | 5.342035683943605 | 12.176560686642821 | 93.2 | 0.9989729720481362 | 0.046 | 4.643767025518522 | 13.202994287698495 | 93.4 | 1.5040734404647695 | 2.9643567633591372 | 91.60000000000001 | 5.2444215445166895 | 13.635565390558364 |

… (more columns in the original file)

## Kettleson\_2026\_creel\_workbook.xlsx

[Open the file](output/Kettleson_2026_creel_workbook.xlsx) · Excel workbook, 686 KB

**Sheet: Read me**

| Kettleson Lake 2026 creel survey: schedule, hours, precision and test |   |
|---|---|
| Sheet | What is in it |
| Schedule | One row per shift: 78 shifts. This is the sheet to print for the truck (columns A to R, two pages, landscape). |
| Hours by week | Paid hours charged each week against the 880. Adds up from the Schedule sheet. |
| Days off | The lead's two days off in a row, every week of the season. |
| Rule check | Every crew and safety rule tested against the Schedule sheet. |
| Precision | What each item in section 3 of the scope asks for and what to expect. |
| Test summary | The 2026 method and the 2025 method on the same 2,000 simulated seasons. |
| Stress tests | What happens when the simulated lake differs from the base case, and two other designs. |
| 8,000 line | How often the survey would put harvest above 8,000, for known true harvests. |
| 2025 restated | The 2025 data worked with the 2026 formulas, for the comparison between years. |
| Probabilities | The chance every date had of being worked as an early, late or evening shift. |
| Test seasons | The 2,000 seasons behind the Test summary. |
| All times are Central Daylight Time, 24-hour clock. 24:00 is midnight at the end of that date. |   |
| Relative standard error (RSE) is the standard error divided by the estimate. |   |
| The schedule is the first draw with seed 20260509. Code in the code folder reproduces it and the test. |   |
| Crew names and dates rest on Emeka Payne's email of March 9. His own six evenings are drawn, not yet confirmed with him. |   |
| Sunrise is calculated (F-12 has a sunset table only) and rounded up to five minutes. Please confirm before printing. |   |

**Sheet: Schedule**

| Kettleson Lake 2026: season schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paid time starts 30 minutes before "On water" and ends 30 minutes after "Off water". Start counts at the listed time, point and direction. Interview the rest of the shift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A lost shift keeps its number and is not moved. Early shifts start at sunrise from August 10 because the lead is alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift | Date | Day | Type | On water | Off water | Sunset | Lead | Second person | Count 1 start | Point | Direction | Count 2 start | Point | Direction | Paid hours |
| K26-001 | 2026-05-09 | Sat | Early | 06:00 | 13:00 | 20:40 | Olga Gilbert |   | 06:30 | D | counter-cl. | 11:25 | C | counter-cl. | 8 |
| K26-002 | 2026-05-10 | Sun | Early | 06:00 | 13:00 | 20:40 | Olga Gilbert |   | 06:40 | C | counter-cl. | 10:30 | F | counter-cl. | 8 |
| K26-003 | 2026-05-14 | Thu | Early | 06:00 | 13:00 | 20:40 | Olga Gilbert |   | 06:30 | A | clockwise | 11:05 | E | counter-cl. | 8 |
| K26-004 | 2026-05-15 | Fri | Early | 06:00 | 13:00 | 20:40 | Olga Gilbert |   | 06:40 | F | counter-cl. | 11:50 | E | counter-cl. | 8 |
| K26-005 | 2026-05-16 | Sat | Evening | 17:00 | 24:00 | 20:49 | Olga Gilbert | Emeka Payne | 18:55 | F | clockwise | 20:25 | E | clockwise | 16 |
| K26-006 | 2026-05-18 | Mon | Evening | 17:00 | 24:00 | 20:49 | Olga Gilbert | Emeka Payne | 17:00 | B | counter-cl. | 22:45 | C | counter-cl. | 16 |
| K26-007 | 2026-05-22 | Fri | Late | 13:00 | 20:00 | 20:49 | Olga Gilbert |   | 14:35 | F | counter-cl. | 17:40 | F | clockwise | 8 |
| K26-008 | 2026-05-23 | Sat | Late | 13:00 | 20:00 | 20:57 | Olga Gilbert |   | 13:55 | A | counter-cl. | 18:20 | E | clockwise | 8 |
| K26-009 | 2026-05-24 | Sun | Early | 06:00 | 13:00 | 20:57 | Olga Gilbert |   | 06:30 | E | clockwise | 11:00 | E | counter-cl. | 8 |
| K26-010 | 2026-05-25 | Mon | Evening | 17:00 | 24:00 | 20:57 | Olga Gilbert | Emeka Payne | 17:45 | A | counter-cl. | 20:45 | B | counter-cl. | 16 |
| K26-011 | 2026-05-27 | Wed | Late | 13:00 | 20:00 | 20:57 | Olga Gilbert |   | 15:05 | A | clockwise | 17:25 | A | counter-cl. | 8 |
| K26-012 | 2026-05-28 | Thu | Late | 13:00 | 20:00 | 20:57 | Olga Gilbert |   | 14:40 | D | counter-cl. | 18:10 | A | counter-cl. | 8 |
| K26-013 | 2026-05-31 | Sun | Late | 13:00 | 20:00 | 21:04 | Olga Gilbert |   | 15:15 | C | clockwise | 17:00 | F | counter-cl. | 8 |
| K26-014 | 2026-06-02 | Tue | Evening | 17:00 | 24:00 | 21:04 | Olga Gilbert | Omar Alvarez | 18:10 | F | clockwise | 21:25 | B | clockwise | 16 |
| K26-015 | 2026-06-03 | Wed | Evening | 17:00 | 24:00 | 21:04 | Olga Gilbert | Omar Alvarez | 18:00 | B | counter-cl. | 22:35 | A | counter-cl. | 16 |
| K26-016 | 2026-06-06 | Sat | Late | 13:00 | 20:00 | 21:10 | Olga Gilbert |   | 14:10 | C | clockwise | 17:15 | D | counter-cl. | 8 |
| K26-017 | 2026-06-07 | Sun | Early | 06:00 | 13:00 | 21:10 | Olga Gilbert |   | 07:40 | D | clockwise | 10:15 | A | counter-cl. | 8 |
| K26-018 | 2026-06-08 | Mon | Early | 06:00 | 13:00 | 21:10 | Olga Gilbert |   | 06:30 | B | clockwise | 11:15 | F | counter-cl. | 8 |
| K26-019 | 2026-06-10 | Wed | Evening | 17:00 | 24:00 | 21:10 | Olga Gilbert | Omar Alvarez | 18:00 | A | clockwise | 22:10 | C | counter-cl. | 16 |
| K26-020 | 2026-06-13 | Sat | Early | 06:00 | 13:00 | 21:14 | Olga Gilbert |   | 08:20 | C | counter-cl. | 11:35 | C | clockwise | 8 |
| K26-021 | 2026-06-14 | Sun | Evening | 17:00 | 24:00 | 21:14 | Olga Gilbert | Omar Alvarez | 17:25 | C | counter-cl. | 20:40 | E | clockwise | 16 |
| K26-022 | 2026-06-15 | Mon | Late | 13:00 | 20:00 | 21:14 | Olga Gilbert |   | 15:35 | B | clockwise | 18:50 | C | counter-cl. | 8 |
| K26-023 | 2026-06-17 | Wed | Early | 06:00 | 13:00 | 21:14 | Olga Gilbert |   | 07:20 | A | clockwise | 10:10 | A | clockwise | 8 |
| K26-024 | 2026-06-20 | Sat | Evening | 17:00 | 24:00 | 21:17 | Olga Gilbert | Omar Alvarez | 18:30 | F | clockwise | 22:30 | A | clockwise | 16 |
| K26-025 | 2026-06-21 | Sun | Evening | 17:00 | 24:00 | 21:17 | Olga Gilbert | Omar Alvarez | 17:10 | D | counter-cl. | 20:50 | F | counter-cl. | 16 |
| K26-026 | 2026-06-22 | Mon | Evening | 17:00 | 24:00 | 21:17 | Olga Gilbert | Omar Alvarez | 17:45 | D | counter-cl. | 22:40 | A | counter-cl. | 16 |
| K26-027 | 2026-06-25 | Thu | Late | 13:00 | 20:00 | 21:17 | Olga Gilbert |   | 14:50 | B | counter-cl. | 17:25 | D | counter-cl. | 8 |
| K26-028 | 2026-06-26 | Fri | Evening | 17:00 | 24:00 | 21:17 | Olga Gilbert | Omar Alvarez | 18:25 | F | clockwise | 22:30 | D | counter-cl. | 16 |
| K26-029 | 2026-06-27 | Sat | Late | 13:00 | 20:00 | 21:18 | Olga Gilbert |   | 13:45 | B | counter-cl. | 18:35 | D | counter-cl. | 8 |
| K26-030 | 2026-06-29 | Mon | Evening | 17:00 | 24:00 | 21:18 | Olga Gilbert | Omar Alvarez | 17:05 | A | counter-cl. | 20:00 | E | counter-cl. | 16 |
| K26-031 | 2026-07-01 | Wed | Evening | 17:00 | 24:00 | 21:18 | Olga Gilbert | Omar Alvarez | 17:45 | F | clockwise | 22:05 | F | counter-cl. | 16 |
| K26-032 | 2026-07-04 | Sat | Late | 13:00 | 20:00 | 21:17 | Olga Gilbert |   | 14:10 | B | counter-cl. | 17:25 | C | counter-cl. | 8 |
| K26-033 | 2026-07-05 | Sun | Early | 06:00 | 13:00 | 21:17 | Olga Gilbert |   | 08:05 | C | counter-cl. | 11:40 | D | clockwise | 8 |
| K26-034 | 2026-07-06 | Mon | Early | 06:00 | 13:00 | 21:17 | Olga Gilbert |   | 08:05 | A | clockwise | 10:25 | F | counter-cl. | 8 |
| K26-035 | 2026-07-08 | Wed | Evening | 17:00 | 24:00 | 21:17 | Olga Gilbert | Omar Alvarez | 18:40 | C | counter-cl. | 20:05 | F | counter-cl. | 16 |
| K26-036 | 2026-07-11 | Sat | Evening | 17:00 | 24:00 | 21:14 | Olga Gilbert | Omar Alvarez | 17:10 | F | clockwise | 20:30 | F | counter-cl. | 16 |
| K26-037 | 2026-07-12 | Sun | Late | 13:00 | 20:00 | 21:14 | Olga Gilbert |   | 15:55 | A | counter-cl. | 17:35 | B | clockwise | 8 |
| K26-038 | 2026-07-15 | Wed | Early | 06:00 | 13:00 | 21:14 | Olga Gilbert |   | 06:20 | B | counter-cl. | 10:35 | A | counter-cl. | 8 |
| K26-039 | 2026-07-16 | Thu | Evening | 17:00 | 24:00 | 21:14 | Olga Gilbert | Omar Alvarez | 17:40 | C | clockwise | 20:00 | B | counter-cl. | 16 |
| K26-040 | 2026-07-17 | Fri | Evening | 17:00 | 24:00 | 21:14 | Olga Gilbert | Omar Alvarez | 17:40 | F | clockwise | 21:20 | E | clockwise | 16 |
| K26-041 | 2026-07-19 | Sun | Early | 06:00 | 13:00 | 21:09 | Olga Gilbert |   | 07:25 | A | clockwise | 11:15 | E | counter-cl. | 8 |
| K26-042 | 2026-07-20 | Mon | Early | 06:00 | 13:00 | 21:09 | Olga Gilbert |   | 06:50 | C | clockwise | 10:50 | C | counter-cl. | 8 |
| K26-043 | 2026-07-21 | Tue | Late | 13:00 | 20:00 | 21:09 | Olga Gilbert |   | 13:00 | C | counter-cl. | 17:30 | C | clockwise | 8 |
| K26-044 | 2026-07-25 | Sat | Evening | 17:00 | 24:00 | 21:02 | Olga Gilbert | Omar Alvarez | 18:50 | D | clockwise | 22:00 | D | clockwise | 16 |
| K26-045 | 2026-07-26 | Sun | Evening | 17:00 | 24:00 | 21:02 | Olga Gilbert | Omar Alvarez | 18:40 | B | clockwise | 22:05 | D | counter-cl. | 16 |
| K26-046 | 2026-07-27 | Mon | Evening | 17:00 | 24:00 | 21:02 | Olga Gilbert | Omar Alvarez | 17:20 | D | counter-cl. | 21:10 | C | clockwise | 16 |
| K26-047 | 2026-07-29 | Wed | Late | 13:00 | 20:00 | 21:02 | Olga Gilbert |   | 13:25 | D | counter-cl. | 17:50 | B | counter-cl. | 8 |
| K26-048 | 2026-08-01 | Sat | Late | 13:00 | 20:00 | 20:54 | Olga Gilbert |   | 14:10 | F | clockwise | 17:35 | A | clockwise | 8 |
| K26-049 | 2026-08-02 | Sun | Evening | 17:00 | 24:00 | 20:54 | Olga Gilbert | Omar Alvarez | 17:10 | D | clockwise | 21:30 | E | counter-cl. | 16 |
| K26-050 | 2026-08-03 | Mon | Late | 13:00 | 20:00 | 20:54 | Olga Gilbert |   | 13:20 | B | clockwise | 18:20 | A | counter-cl. | 8 |
| K26-051 | 2026-08-07 | Fri | Evening | 17:00 | 24:00 | 20:54 | Olga Gilbert | Omar Alvarez | 17:35 | C | counter-cl. | 20:00 | D | clockwise | 16 |
| K26-052 | 2026-08-08 | Sat | Evening | 17:00 | 24:00 | 20:44 | Olga Gilbert | Omar Alvarez | 18:10 | B | counter-cl. | 22:45 | C | counter-cl. | 16 |
| K26-053 | 2026-08-09 | Sun | Late | 13:00 | 20:00 | 20:44 | Olga Gilbert |   | 14:35 | E | clockwise | 18:05 | A | counter-cl. | 8 |
| K26-054 | 2026-08-10 | Mon | Early | 06:15 | 13:00 | 20:44 | Olga Gilbert |   | 06:35 | F | counter-cl. | 11:00 | B | counter-cl. | 8 |
| K26-055 | 2026-08-14 | Fri | Early | 06:20 | 13:00 | 20:44 | Olga Gilbert |   | 07:40 | F | counter-cl. | 11:10 | D | counter-cl. | 8 |
| K26-056 | 2026-08-15 | Sat | Evening | 17:00 | 24:00 | 20:33 | Olga Gilbert | Omar Alvarez | 17:45 | B | counter-cl. | 21:55 | C | clockwise | 16 |

… (25 more rows and more columns in the original file)

**Sheet: Hours by week**

| Paid hours against the 880 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.0 paid hours per person per shift (F-12, section 1). All figures add up from the Schedule sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Week (Mon-Sun) | From | To | Shifts | Lead-alone shifts | Two-person shifts | Olga Gilbert, hours | Omar Alvarez, hours | Emeka Payne, hours | Hours this week | Hours to date | Left of 880 |
| Opener weekend | 2026-05-09 | 2026-05-10 | 2 | 2 | 0 | 16 | 0 | 0 | 16 | 16 | 864 |
| Week 1 | 2026-05-11 | 2026-05-17 | 3 | 2 | 1 | 24 | 0 | 8 | 32 | 48 | 832 |
| Week 2 | 2026-05-18 | 2026-05-24 | 4 | 3 | 1 | 32 | 0 | 8 | 40 | 88 | 792 |
| Week 3 | 2026-05-25 | 2026-05-31 | 4 | 3 | 1 | 32 | 0 | 8 | 40 | 128 | 752 |
| Week 4 | 2026-06-01 | 2026-06-07 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 176 | 704 |
| Week 5 | 2026-06-08 | 2026-06-14 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 224 | 656 |
| Week 6 | 2026-06-15 | 2026-06-21 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 272 | 608 |
| Week 7 | 2026-06-22 | 2026-06-28 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 320 | 560 |
| Week 8 | 2026-06-29 | 2026-07-05 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 368 | 512 |
| Week 9 | 2026-07-06 | 2026-07-12 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 416 | 464 |
| Week 10 | 2026-07-13 | 2026-07-19 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 464 | 416 |
| Week 11 | 2026-07-20 | 2026-07-26 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 512 | 368 |
| Week 12 | 2026-07-27 | 2026-08-02 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 560 | 320 |
| Week 13 | 2026-08-03 | 2026-08-09 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 608 | 272 |
| Week 14 | 2026-08-10 | 2026-08-16 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 656 | 224 |
| Week 15 | 2026-08-17 | 2026-08-23 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 704 | 176 |
| Week 16 | 2026-08-24 | 2026-08-30 | 4 | 2 | 2 | 32 | 16 | 0 | 48 | 752 | 128 |
| Week 17 | 2026-08-31 | 2026-09-06 | 2 | 2 | 0 | 16 | 0 | 0 | 16 | 768 | 112 |
| Week 18 | 2026-09-07 | 2026-09-13 | 4 | 3 | 1 | 32 | 0 | 8 | 40 | 808 | 72 |
| Week 19 | 2026-09-14 | 2026-09-20 | 4 | 3 | 1 | 32 | 0 | 8 | 40 | 848 | 32 |
| Week 20 | 2026-09-21 | 2026-09-27 | 3 | 2 | 1 | 24 | 0 | 8 | 32 | 880 | 0 |
| Season |   |   | 78 | 46 | 32 | 624 | 208 | 48 | 880 |   | 0 |
| All 880 hours are committed. A shift lost to weather is still charged, as F-12 charges a shift whatever the time on the water, so there is nothing to make it up with. |   |   |   |   |   |   |   |   |   |   |   |
| The lead averages about four shifts a week, not five: each evening shift takes a second person's eight hours out of the same 880. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Days off**

| Lead: days off, week by week |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Two days off in a row every Monday-Sunday week, fixed now for the whole season. "Off" = no Kettleson shift. |   |   |   |   |   |   |   |   |   |
| Week of (Mon) | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Two in a row | Days off |
| 2026-05-11 | off | off | off | Early | Early | Evening | off | Mon-Tue | 4 |
| 2026-05-18 | Evening | off | off | off | Late | Late | Early | Tue-Wed | 3 |
| 2026-05-25 | Evening | off | Late | Late | off | off | Late | Fri-Sat | 3 |
| 2026-06-01 | off | Evening | Evening | off | off | Late | Early | Thu-Fri | 3 |
| 2026-06-08 | Early | off | Evening | off | off | Early | Evening | Thu-Fri | 3 |
| 2026-06-15 | Late | off | Early | off | off | Evening | Evening | Thu-Fri | 3 |
| 2026-06-22 | Evening | off | off | Late | Evening | Late | off | Tue-Wed | 3 |
| 2026-06-29 | Evening | off | Evening | off | off | Late | Early | Thu-Fri | 3 |
| 2026-07-06 | Early | off | Evening | off | off | Evening | Late | Thu-Fri | 3 |
| 2026-07-13 | off | off | Early | Evening | Evening | off | Early | Mon-Tue | 3 |
| 2026-07-20 | Early | Late | off | off | off | Evening | Evening | Wed-Thu | 3 |
| 2026-07-27 | Evening | off | Late | off | off | Late | Evening | Thu-Fri | 3 |
| 2026-08-03 | Late | off | off | off | Evening | Evening | Late | Tue-Wed | 3 |
| 2026-08-10 | Early | off | off | off | Early | Evening | Evening | Tue-Wed | 3 |
| 2026-08-17 | Evening | off | Evening | off | off | Early | Early | Thu-Fri | 3 |
| 2026-08-24 | Evening | Late | Evening | off | off | off | Late | Thu-Fri | 3 |
| 2026-08-31 | off | off | Early | off | off | off | Early | Mon-Tue | 5 |
| 2026-09-07 | Late | off | Late | Evening | off | off | Early | Fri-Sat | 3 |
| 2026-09-14 | off | off | Late | Evening | Late | off | Late | Mon-Tue | 3 |
| 2026-09-21 | Early | off | off | off | off | Early | Evening | Tue-Wed | 4 |

**Sheet: Rule check**

| Crew and safety rules, tested against the Schedule sheet |   |   |
|---|---|---|
| From F-12 Rev 4, the crew email of March 9 and the events calendar. Tested by check\_workbook.py in the code folder, which reads only this workbook. |   |   |
| Rule | Result | Detail |
| One shift a day at most | OK | 78 shifts on 78 days |
| Dates inside May 9 to September 27 | OK | May 9 to Sep 27 |
| Paid hours, 8 per person per shift | OK | 880 of 880 |
| Hours column agrees | OK |   |
| On the water 7.0 hours or less | OK | longest 7.0 h |
| On water 06:00 or later, off by 24:00 | OK |   |
| Two aboard on every shift that runs past sunset (F-12, App. B) | OK | closest lead-alone finish 21 min before sunset |
| At least 9 h between paid end and next paid start | OK | shortest 9.0 h |
| Lead: five shifts a week at most | OK | most 4 |
| Lead: two days off in a row every Monday-Sunday week | OK |   |
| Omar: June 1 to August 28, two a week at most | OK | 26 evenings |
| Emeka: six evenings at most, outside Omar's dates | OK | May 16, May 18, May 25, Sep 10, Sep 17, Sep 27 |
| Both opener days worked | OK |   |
| Both counts fit inside the shift and do not overlap | OK | 65 min by day, 75 allowed after dark |
| Off the water before the July 4 north basin closure (21:00) | OK |   |

**Sheet: Precision**

| Expected precision against section 3 of the scope |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Expected RSE = spread of the estimate about the true value over 2,000 simulated seasons with a known total (base case). |   |   |   |   |   |   |   |   |   |
| Item | Scope asks | Expected RSE | Within the scope? | Typical RSE the report will print | Seasons where the printed RSE is within the scope | Expected RSE across eight stress cases | Bias in the base case | 95% intervals that held the truth | What the District gets |
| Season fishing effort, boat-hours | 10% or less | 0.0291 | Yes | 0.0306 | 1 | 3 to 3% | -0.0013 | 0.9575 | Season figure and interval. |
| Season fishing effort, angler-hours | 10% or less | 0.0349 | Yes | 0.0361 | 1 | not run | -0.0014 | 0.956 | Season figure and interval. |
| Season walleye harvest | 15% or less | 0.1308 | Yes, narrowly | 0.1243 | 0.8845 | 13 to 17% | 0.0014 | 0.931 | Season figure and interval. It would miss 15% if days and parties vary far more than in 2025, or if fish come early in trips. |
| Walleye harvest, May | 25% or less | 0.3175 | No | 0.2558 | 0.471 | 30 to 38% | 0.0282 | 0.931 | A May figure with its interval, marked as weak: three evenings carry all of the evening catch. |
| Walleye harvest, June | 25% or less | 0.2722 | No, narrowly | 0.233 | 0.6045 | 24 to 33% | 0.0027 | 0.947 | A June figure with its interval. On the line: about four chances in ten that it prints above 25%. |
| Walleye harvest, July | 25% or less | 0.2403 | Yes, barely | 0.2165 | 0.71 | 22 to 30% | -0.0187 | 0.9485 | A July figure with its interval. Near the line: about three chances in ten that it prints above 25%. |
| Walleye harvest, August | 25% or less | 0.2332 | Yes, barely | 0.2098 | 0.7305 | 21 to 31% | -0.0301 | 0.9505 | An August figure with its interval. Near the line: about three chances in ten that it prints above 25%. |
| Walleye harvest, September | 25% or less | 0.3691 | No | 0.292 | 0.3515 | 36 to 47% | 0.0518 | 0.929 | A September figure with its interval, marked as weak: three evenings carry all of the evening catch. |
| Change in walleye harvest from 2025 | Confidence interval | 0.197 | Yes, but wide |   |   |   |   |   | 2026 divided by 2025 for the part both years cover (Thursday to Monday, 06:00 to 20:00). The interval runs from the ratio divided by 1.47 to the ratio times 1.47. Only a fall of about 32% or a rise of about 47% will show clearly. |
| Also delivered each month, at no field cost: boat-hours on the whole lake, by month. Expected RSE May 4%, June 4%, July 4%, August 4%, September 5%. |   |   |   |   |   |   |   |   |   |
| "Within the scope?" is read from the expected RSE. Intervals are the estimate times or divided by exp(1.96 s) for the season and exp(2.36 s) for a month, where s is the square root of ln(1 + RSE squared). |   |   |   |   |   |   |   |   |   |

**Sheet: Test summary**

| Both methods on the same 2,000 simulated seasons |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Simulated seasons use the 2026 calendar and are built from the 2025 camera log, counts, interviews and evening trial. The true totals are known. |   |   |   |   |   |   |
| Means, bias and spread are worked from the Test seasons sheet. |   |   |   |   |   |   |
| 2026 method | True total, mean | Estimate, mean | Bias | Real spread (RSE) | Spread the method prints (RSE) | 95% intervals that held the truth |
| Boat-hours, season | 34295 | 34249.4 | -0.0013 | 0.0291 | 0.0316 | 0.9575 |
| Angler-hours, season | 71598.9 | 71500.3 | -0.0014 | 0.0349 | 0.037 | 0.956 |
| Walleye harvest, season | 11033.2 | 11048.8 | 0.0014 | 0.1308 | 0.1293 | 0.931 |
| Walleye harvest, May | 2213.39 | 2275.75 | 0.0282 | 0.3175 | 0.2887 | 0.931 |
| Walleye harvest, June | 2135.59 | 2141.37 | 0.0027 | 0.2722 | 0.2565 | 0.947 |
| Walleye harvest, July | 2513.95 | 2467 | -0.0187 | 0.2403 | 0.2399 | 0.9485 |
| Walleye harvest, August | 2706.46 | 2624.98 | -0.0301 | 0.2332 | 0.2341 | 0.9505 |
| Walleye harvest, September | 1463.84 | 1539.68 | 0.0518 | 0.3691 | 0.346 | 0.929 |
| 2025 method (report TIF-25-18) | True total, mean | Estimate, mean | Bias | Real spread (RSE) | Spread the method prints (RSE) | 95% intervals that held the truth |
| Boat-hours, season | 34295 | 29552.6 | -0.1383 | 0.0433 | 0.0549 | 0.2285 |
| Angler-hours, season | 71598.9 | 61763.1 | -0.1374 | 0.0449 | 0.055 | 0.2435 |
| Walleye harvest, season | 11033.2 | 5799.16 | -0.4744 | 0.1041 | 0.1006 | 0 |
| Harvest, against Thursday-Monday 06:00-20:00 only | 4960.57 | 5799.16 | 0.1691 | 0.0885 | 0.1006 | 0.6785 |
| Bias and real spread are percent of the mean true total for the 2026 method. Real spread of the 2025 method is percent of its own mean estimate, to set it beside the margin it printed. |   |   |   |   |   |   |
| The 2025 method prints about the right margin for what it repeats. What it misses is the evening catch, which it never saw: it reads 5,799 where the truth averages 11,033. |   |   |   |   |   |   |
| The simulated 2025 survey reads within 4% of the 5,994 published, a check that the simulated lake behaves like the 2025 one. |   |   |   |   |   |   |
| A clerk at Pines Landing, 110 shifts, best case | Estimate as share of the true harvest |   |   |   |   |   |
| Rate from finished trips at Pines, carried to all three landings by camera | 0.5323 |   |   |   |   |   |
| The same, Pines Landing only | 0.2946 |   |   |   |   |   |
| Best case: no shift lost, every fish counted, and the clerk also covers evenings. Dock and resort boats never pass a landing. |   |   |   |   |   |   |

**Sheet: Stress tests**

| When the lake is not like the base case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Harvest results for the season. Base: 2,000 seasons; the rest 500 each, on one common set of seasons. Figures in percent of the mean true harvest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | True harvest, mean | 2026 method: bias | 2026 method: RSE | 2026 method: intervals that held the truth | Boat-hours: RSE | June RSE | July RSE | August RSE | May RSE | Sept RSE | Whole-trip question: bias | Whole-trip question: intervals that held | With the rule: bias | With the rule: intervals that held | 2025 method: mean estimate |
| Base | 11033.2 | 0.0014 | 0.1308 | 0.931 | 0.0291 | 0.2722 | 0.2403 | 0.2332 | 0.3175 | 0.3691 | 0.0025 | 0.9345 | -0.0019 | 0.932 | 5799.16 |
| Evening catch rate half what the trial found | 8243.35 | -0.0122 | 0.1474 | 0.934 | 0.0297 | 0.3287 | 0.288 | 0.3022 | 0.3148 | 0.3615 | -0.0119 | 0.926 | -0.0153 | 0.938 | 5403.49 |
| Evening catch rate half as high again | 13287 | 0.0243 | 0.1268 | 0.946 | 0.0299 | 0.2447 | 0.2315 | 0.21 | 0.3038 | 0.4216 | 0.0252 | 0.94 | 0.0202 | 0.948 | 6174.26 |
| Fish come early in the trip | 7761.62 | 0.0621 | 0.1569 | 0.92 | 0.0292 | 0.3092 | 0.2893 | 0.2963 | 0.3526 | 0.4455 | 0.3668 | 0.252 | 0.0621 | 0.92 | 5956.93 |
| One in ten earlier fish reported as last hour | 11001.2 | 0.1397 | 0.1429 | 0.786 | 0.0281 | 0.2998 | 0.2464 | 0.2786 | 0.3101 | 0.4138 | 0.0046 | 0.93 | 0.0332 | 0.916 | 5781.02 |
| Days and parties far more variable | 10462.7 | 0.0299 | 0.1688 | 0.914 | 0.0326 | 0.3293 | 0.3005 | 0.3139 | 0.3777 | 0.4736 | 0.0311 | 0.924 | 0.0251 | 0.916 | 5736.06 |
| More dock boats in July and August (+40%) | 12093 | 0.001 | 0.1434 | 0.92 | 0.0312 | 0.2983 | 0.2232 | 0.221 | 0.363 | 0.4157 | 0.0035 | 0.946 | -0.002 | 0.926 | 6159.31 |
| One shift in eight lost | 11001.2 | 0.0021 | 0.1476 | 0.904 | 0.03 | 0.272 | 0.2564 | 0.2404 | 0.3106 | 0.4245 | 0.0056 | 0.902 | -0.0004 | 0.906 | 5806.86 |
| A landing camera dark for 30 days | 11001.2 | 0.0085 | 0.1321 | 0.946 | 0.0293 | 0.2593 | 0.2439 | 0.2402 | 0.3028 | 0.4123 | 0.0113 | 0.938 | 0.0056 | 0.95 | 5758.69 |
| Design with Olga off every Tue and Wed | 11001.2 | 0.0065 | 0.1335 | 0.934 | 0.0276 | 0.2476 | 0.2531 | 0.234 | 0.3011 | 0.3893 | 0.0067 | 0.936 | 0.002 | 0.936 | not run |
| Design with half the summer evenings | 11001.2 | 0.0157 | 0.1406 | 0.942 | 0.0317 | 0.2678 | 0.2626 | 0.2502 | 0.2998 | 0.4325 | 0.0153 | 0.946 | 0.012 | 0.946 | not run |
| League boats catch twice as fast: this design | 11623 | -0.0091 | 0.1342 | 0.934 | 0.0308 | 0.2491 | 0.2266 | 0.2372 | 0.296 | 0.4349 | -0.0059 | 0.938 | -0.0139 | 0.934 | not run |
| League boats catch twice as fast: Olga off Tue and Wed | 11623 | -0.0418 | 0.1332 | 0.904 | 0.0302 | 0.2401 | 0.2238 | 0.2215 | 0.3197 | 0.4177 | -0.042 | 0.886 | -0.0472 | 0.9 | not run |
| League boats catch half as fast: this design | 10608.8 | 0.0146 | 0.1337 | 0.93 | 0.0287 | 0.2789 | 0.2416 | 0.2499 | 0.2885 | 0.3555 | 0.0146 | 0.926 | 0.0105 | 0.934 | not run |
| League boats catch half as fast: Olga off Tue and Wed | 10608.8 | 0.0524 | 0.1364 | 0.92 | 0.0296 | 0.2619 | 0.2662 | 0.2432 | 0.2965 | 0.3929 | 0.0534 | 0.932 | 0.0464 | 0.934 | not run |
| "Whole-trip question" is the same estimator fed with fish kept so far / hours so far, the only question asked in 2025. "2026 method" uses fish kept in the last hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fish come early in the trip: puts all of the 2025 fall in catch rate with hours fished inside the trip. The 2025 data cannot tell this from the base case, which puts it between parties. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Olga off every Tue and Wed: the 2026 method and hours, with league evenings moved to other weekdays. League nights are then read off other evenings. See the four league rows for what that costs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule: if the last-hour figure is above the whole-trip figure by more than two standard errors, recall is taken to be at fault and the whole-trip figure is reported. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Half the summer evenings: Omar one evening a week instead of two, hours moved to lead-alone shifts. Also 880 hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 8,000 line**

| What the survey would say about 8,000 walleye |   |   |   |   |   |
|---|---|---|---|---|---|
| 500 simulated seasons at each level. |   |   |   |   |   |
| True season harvest, mean | Estimate is above 8,000 | Whole interval above 8,000 | Whole interval below 8,000 | 2025 method: mean estimate | 2025 method: estimate above 8,000 |
| 6202.86 | 0.02 | 0 | 0.494 | 3177.34 | 0 |
| 7211.16 | 0.178 | 0.004 | 0.174 | 3697.97 | 0 |
| 8201.73 | 0.516 | 0.05 | 0.034 | 4174.81 | 0 |
| 9168.46 | 0.802 | 0.17 | 0.01 | 4771.57 | 0 |
| 10122.2 | 0.944 | 0.416 | 0 | 5275.79 | 0 |
| 11055.2 | 0.988 | 0.672 | 0 | 5805.59 | 0 |
| With a true harvest near 8,000 the estimate falls either side of the line about equally often. The survey cannot settle a close call. |   |   |   |   |   |

**Sheet: 2025 restated**

| The 2025 data worked with the 2026 formulas |   |   |   |
|---|---|---|---|
| Whole-trip question (the only one asked in 2025), camera ratio, shift as the sampling unit. South Access camera gap, July 14-18, filled from the other two cameras. |   |   |   |
| Part of the season | Item | Estimate | RSE |
| As published (TIF-25-18): Thu-Mon counts spread over all 142 days | Walleye harvest | 5994 | 0.099 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Boat-hours | 21579.7 | 0.0155 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest | 4942.3 | 0.1347 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest, May | 1438.21 | 0.3635 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest, June | 971.118 | 0.1705 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest, July | 868.072 | 0.1969 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest, August | 1183.3 | 0.2636 |
| Thu-Mon, 06:00-20:00 (days the 2025 clerk could work) | Walleye harvest, September | 481.604 | 0.2308 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Boat-hours | 27501 | 0.0148 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest | 6232.04 | 0.13 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest, May | 1671.7 | 0.3642 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest, June | 1192.99 | 0.1693 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest, July | 1178.88 | 0.1848 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest, August | 1495.13 | 0.2535 |
| All days, 06:00-20:00 (Tue and Wed filled from cameras) | Walleye harvest, September | 693.337 | 0.2307 |
| Thu-Mon, 06:00-20:00, boats with 0 h or more | Walleye harvest | 6196.12 | 0.1303 |
| Thu-Mon, 06:00-20:00, boats with 0.25 h or more | Walleye harvest | 5312.03 | 0.1105 |
| The comparison with 2026 uses the Thursday-Monday, 06:00-20:00 figure on boats with half an hour or more in. |   |   |   |
| Boats with under half an hour in have erratic rates. The last two rows show how far they move the result. |   |   |   |
| Rough figure for all of 2025 |   | Value |   |
| Walleye kept 06:00-20:00, all seven days (above) | walleye | 6232.04 |   |
| Camera boat-hours after 20:00 | boat-hours | 2760 |   |
| Boats on the lake per camera boat, 2025 evening trial | 351 boats / 161.8 camera boats | 2.17 |   |
| Walleye kept per boat-hour, 2025 evening trial | mean of 35 boats | 0.668 |   |
| Walleye kept after 20:00 | product of the three | 4000.81 |   |
| All of 2025, rough | sum | 10232.9 |   |
| Read it as 7,000 to 13,000. The trial was ten calm, hand-picked nights, and its sampling error alone is about a third of the evening figure. |   |   |   |
| If fish come early in the trip (see Stress tests), whole-trip rates read high and the 2025 total would be nearer 7,500. |   |   |   |

**Sheet: Probabilities**

| Chance each date had of being worked, by shift type |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exact: counted over every legal season. Zero means a rule forbids it: no early, late or evening alternative on the Classic, no evening the night before it, none on July 4. |   |   |   |   |   |   |   |
| Date | Day | Day group | Early | Late | Evening | Any shift | Drawn |
| 2026-05-09 | Sat | Weekend/holiday | 0.5241 | 0.274 | 0.2019 | 1 | Early |
| 2026-05-10 | Sun | Weekend/holiday | 0.2222 | 0.3103 | 0.4675 | 1 | Early |
| 2026-05-11 | Mon | Weekday | 0.0972 | 0.2609 | 0.1002 | 0.4583 |   |
| 2026-05-12 | Tue | Weekday | 0.1319 | 0.1891 | 0.0716 | 0.3926 |   |
| 2026-05-13 | Wed | Weekday | 0.1619 | 0.2216 | 0.0845 | 0.4679 |   |
| 2026-05-14 | Thu | Weekday | 0.1424 | 0.2006 | 0.0759 | 0.4189 | Early |
| 2026-05-15 | Fri | Weekday | 0.1638 | 0.2262 | 0.0552 | 0.4452 | Early |
| 2026-05-16 | Sat | Weekend/holiday | 0.3526 | 0.1975 | 0.141 | 0.6911 | Evening |
| 2026-05-17 | Sun | Weekend/holiday | 0.3126 | 0.2168 | 0.2473 | 0.7766 |   |
| 2026-05-18 | Mon | Weekday | 0.1423 | 0.2453 | 0.104 | 0.4916 | Evening |
| 2026-05-19 | Tue | Weekday | 0.1292 | 0.19 | 0.0757 | 0.3949 |   |
| 2026-05-20 | Wed | Weekday | 0.1571 | 0.2168 | 0.0882 | 0.4621 |   |
| 2026-05-21 | Thu | Weekday | 0.139 | 0.1992 | 0.0801 | 0.4183 |   |
| 2026-05-22 | Fri | Weekday | 0.1604 | 0.2236 | 0.0602 | 0.4442 | Late |
| 2026-05-23 | Sat | Weekend/holiday | 0.3458 | 0.1926 | 0.1479 | 0.6864 | Late |
| 2026-05-24 | Sun | Weekend/holiday | 0.3233 | 0.2327 | 0.1969 | 0.7528 | Early |
| 2026-05-25 | Mon | Weekend/holiday | 0.274 | 0.1862 | 0.2298 | 0.69 | Evening |
| 2026-05-26 | Tue | Weekday | 0.1189 | 0.2173 | 0.0549 | 0.3911 |   |
| 2026-05-27 | Wed | Weekday | 0.1467 | 0.1956 | 0.0576 | 0.3999 | Late |
| 2026-05-28 | Thu | Weekday | 0.1471 | 0.1975 | 0.0527 | 0.3973 | Late |
| 2026-05-29 | Fri | Weekday | 0.1621 | 0.2164 | 0.0392 | 0.4176 |   |
| 2026-05-30 | Sat | Weekend/holiday | 0.3383 | 0.1829 | 0.1391 | 0.6603 |   |
| 2026-05-31 | Sun | Weekend/holiday | 0.3071 | 0.207 | 0.2287 | 0.7427 | Late |
| 2026-06-01 | Mon | Weekday | 0.1547 | 0.1315 | 0.2117 | 0.498 |   |
| 2026-06-02 | Tue | Weekday | 0.1134 | 0.1075 | 0.1716 | 0.3925 | Evening |
| 2026-06-03 | Wed | League Wednesday | 0.1073 | 0.083 | 0.4337 | 0.624 | Evening |
| 2026-06-04 | Thu | Weekday | 0.0889 | 0.1199 | 0.1831 | 0.3919 |   |
| 2026-06-05 | Fri | Weekday | 0.1345 | 0.1104 | 0.1679 | 0.4128 |   |
| 2026-06-06 | Sat | Weekend/holiday | 0.1541 | 0.2749 | 0.3585 | 0.7875 | Late |
| 2026-06-07 | Sun | Weekend/holiday | 0.1107 | 0.3091 | 0.4735 | 0.8933 | Early |
| 2026-06-08 | Mon | Weekday | 0.0698 | 0.074 | 0.2991 | 0.443 | Early |
| 2026-06-09 | Tue | Weekday | 0.0636 | 0.0623 | 0.2351 | 0.3609 |   |
| 2026-06-10 | Wed | League Wednesday | 0.0459 | 0.0391 | 0.6794 | 0.7644 | Evening |
| 2026-06-11 | Thu | Weekday | 0.0229 | 0.048 | 0.2192 | 0.2901 |   |
| 2026-06-12 | Fri | Weekday | 0.1145 | 0.0934 | 0 | 0.2079 |   |
| 2026-06-13 | Sat | Weekend/holiday | 1 | 0 | 0 | 1 | Early |
| 2026-06-14 | Sun | Weekend/holiday | 0.1819 | 0.1846 | 0.5672 | 0.9337 | Evening |
| 2026-06-15 | Mon | Weekday | 0.0911 | 0.137 | 0.2344 | 0.4625 | Late |
| 2026-06-16 | Tue | Weekday | 0.1119 | 0.1082 | 0.168 | 0.388 |   |
| 2026-06-17 | Wed | League Wednesday | 0.108 | 0.0836 | 0.4447 | 0.6363 | Early |
| 2026-06-18 | Thu | Weekday | 0.0883 | 0.1222 | 0.1862 | 0.3967 |   |
| 2026-06-19 | Fri | Weekday | 0.1354 | 0.1128 | 0.1716 | 0.4197 |   |
| 2026-06-20 | Sat | Weekend/holiday | 0.1569 | 0.2864 | 0.355 | 0.7983 | Evening |
| 2026-06-21 | Sun | Weekend/holiday | 0.1234 | 0.335 | 0.4402 | 0.8985 | Evening |
| 2026-06-22 | Mon | Weekday | 0.1162 | 0.1365 | 0.2262 | 0.4789 | Evening |
| 2026-06-23 | Tue | Weekday | 0.1103 | 0.1095 | 0.1693 | 0.3892 |   |
| 2026-06-24 | Wed | League Wednesday | 0.1047 | 0.0844 | 0.4422 | 0.6313 |   |
| 2026-06-25 | Thu | Weekday | 0.0866 | 0.123 | 0.1857 | 0.3952 | Late |
| 2026-06-26 | Fri | Weekday | 0.132 | 0.1137 | 0.171 | 0.4168 | Evening |
| 2026-06-27 | Sat | Weekend/holiday | 0.1556 | 0.2827 | 0.3571 | 0.7954 | Late |
| 2026-06-28 | Sun | Weekend/holiday | 0.1174 | 0.3273 | 0.4486 | 0.8933 |   |
| 2026-06-29 | Mon | Weekday | 0.0988 | 0.0821 | 0.296 | 0.4768 | Evening |
| 2026-06-30 | Tue | Weekday | 0.0671 | 0.0605 | 0.2205 | 0.3482 |   |
| 2026-07-01 | Wed | League Wednesday | 0.0928 | 0.0515 | 0.4146 | 0.5589 | Evening |
| 2026-07-02 | Thu | Weekday | 0.0918 | 0.0892 | 0.2734 | 0.4543 |   |
| 2026-07-03 | Fri | Weekend/holiday | 0.1102 | 0.1843 | 0.3488 | 0.6433 |   |
| 2026-07-04 | Sat | Weekend/holiday | 0.2504 | 0.4144 | 0 | 0.6648 | Late |

… (86 more rows in the original file)

**Sheet: Test seasons**

| The 2,000 simulated seasons behind the Test summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Error = estimate minus truth. "SE" is the standard error the method would have printed for that season. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Season | Boat-hours: true | Boat-hours: 2026 estimate | Boat-hours: SE | Boat-hours: error | Angler-hours: true | Angler-hours: 2026 estimate | Angler-hours: SE | Angler-hours: error | Harvest: true | Harvest: 2026 estimate | Harvest: SE | Harvest: error | May: true | May: 2026 estimate | May: SE |
| 1 | 34143 | 33393 | 991 | -750 | 71307 | 71172 | 2653 | -135 | 10390 | 12497 | 1574 | 2107 | 2180 | 3583 | 1047 |
| 2 | 34353 | 34770 | 1193 | 417 | 71677 | 74092 | 2584 | 2415 | 11053 | 9780 | 1345 | -1273 | 2494 | 1865 | 372 |
| 3 | 34299 | 35295 | 1257 | 996 | 71276 | 71391 | 2936 | 115 | 11062 | 12485 | 1962 | 1423 | 2263 | 2253 | 643 |
| 4 | 34560 | 32997 | 925 | -1563 | 72450 | 70028 | 2659 | -2422 | 10764 | 7602 | 1408 | -3162 | 1792 | 1214 | 255 |
| 5 | 35541 | 34136 | 840 | -1405 | 73733 | 73524 | 2077 | -209 | 10769 | 10139 | 1210 | -630 | 2104 | 2461 | 578 |
| 6 | 34458 | 35120 | 1259 | 662 | 71712 | 71068 | 2791 | -644 | 11086 | 10717 | 1389 | -369 | 2236 | 2724 | 715 |
| 7 | 33453 | 33336 | 999 | -117 | 69393 | 70412 | 2375 | 1019 | 10929 | 12362 | 2258 | 1433 | 2291 | 3290 | 1911 |
| 8 | 34642 | 35104 | 1129 | 462 | 71585 | 73034 | 2783 | 1449 | 11197 | 12098 | 1520 | 901 | 1972 | 1692 | 548 |
| 9 | 32861 | 30291 | 837 | -2570 | 68681 | 63384 | 2498 | -5297 | 10606 | 10559 | 978 | -47 | 1858 | 1603 | 452 |
| 10 | 33112 | 31836 | 915 | -1276 | 69091 | 65552 | 2087 | -3539 | 11369 | 12400 | 1836 | 1031 | 2176 | 3584 | 1333 |
| 11 | 34504 | 34138 | 1223 | -366 | 71982 | 72079 | 2875 | 97 | 11293 | 10724 | 1328 | -569 | 2192 | 1802 | 436 |
| 12 | 34418 | 33443 | 982 | -975 | 71214 | 69329 | 2398 | -1885 | 11331 | 11484 | 1127 | 153 | 2361 | 2647 | 396 |
| 13 | 36028 | 35428 | 1265 | -600 | 75617 | 73363 | 2562 | -2254 | 11871 | 10034 | 1408 | -1837 | 2211 | 1336 | 316 |
| 14 | 33768 | 33113 | 877 | -655 | 70957 | 68642 | 2288 | -2315 | 10707 | 9696 | 1267 | -1011 | 1806 | 1215 | 345 |
| 15 | 34120 | 34668 | 1016 | 548 | 71340 | 70924 | 2717 | -416 | 10509 | 11886 | 1584 | 1377 | 1966 | 1815 | 472 |
| 16 | 34729 | 34594 | 1031 | -135 | 72083 | 71893 | 2245 | -190 | 11360 | 12622 | 1644 | 1262 | 2279 | 1844 | 607 |
| 17 | 32779 | 32105 | 1079 | -674 | 68801 | 68344 | 2962 | -457 | 9933 | 11341 | 1623 | 1408 | 1950 | 1577 | 546 |
| 18 | 34994 | 35389 | 1074 | 395 | 73003 | 75507 | 2598 | 2504 | 11663 | 9736 | 1536 | -1927 | 2196 | 1398 | 426 |
| 19 | 34937 | 35172 | 1320 | 235 | 73181 | 74864 | 2805 | 1683 | 10987 | 11741 | 1429 | 754 | 2050 | 3264 | 798 |
| 20 | 33749 | 33145 | 1075 | -604 | 70613 | 68260 | 3084 | -2353 | 10872 | 12113 | 1383 | 1241 | 2468 | 2974 | 657 |
| 21 | 36716 | 35545 | 921 | -1171 | 76688 | 73327 | 2274 | -3361 | 11953 | 12404 | 1432 | 451 | 2308 | 2839 | 731 |
| 22 | 32057 | 32602 | 1112 | 545 | 66664 | 69510 | 2535 | 2846 | 10759 | 10474 | 1487 | -285 | 2058 | 1617 | 286 |
| 23 | 33408 | 34640 | 960 | 1232 | 69669 | 69427 | 2390 | -242 | 10953 | 11098 | 1192 | 145 | 2081 | 1980 | 495 |
| 24 | 33449 | 33650 | 1004 | 201 | 70205 | 71927 | 2519 | 1722 | 10460 | 9715 | 1081 | -745 | 2060 | 2234 | 716 |
| 25 | 34010 | 35325 | 1249 | 1315 | 71201 | 73577 | 2808 | 2376 | 10130 | 12967 | 1866 | 2837 | 2258 | 2885 | 377 |
| 26 | 35529 | 34217 | 1209 | -1312 | 74392 | 72446 | 2497 | -1946 | 11473 | 10640 | 1559 | -833 | 2355 | 1804 | 467 |
| 27 | 35737 | 35590 | 1266 | -147 | 74543 | 71798 | 3074 | -2745 | 11778 | 13090 | 1676 | 1312 | 2683 | 2432 | 828 |
| 28 | 33742 | 35379 | 1048 | 1637 | 70090 | 71688 | 2380 | 1598 | 10777 | 9840 | 1006 | -937 | 2025 | 2186 | 509 |
| 29 | 35338 | 36516 | 1262 | 1178 | 74035 | 77515 | 2783 | 3480 | 11034 | 10903 | 1403 | -131 | 1987 | 982 | 353 |
| 30 | 36464 | 34941 | 878 | -1523 | 76145 | 71670 | 2021 | -4475 | 12237 | 12267 | 1259 | 30 | 2670 | 4075 | 827 |
| 31 | 33971 | 33308 | 806 | -663 | 70900 | 70899 | 2191 | -1 | 11005 | 11374 | 1208 | 369 | 1941 | 1804 | 417 |
| 32 | 32657 | 33071 | 932 | 414 | 68182 | 70517 | 2715 | 2335 | 10750 | 11724 | 1365 | 974 | 2130 | 1800 | 899 |
| 33 | 35729 | 36549 | 1041 | 820 | 74802 | 74765 | 2652 | -37 | 11712 | 10914 | 1639 | -798 | 2463 | 2334 | 991 |
| 34 | 34343 | 34979 | 1046 | 636 | 72089 | 72491 | 2554 | 402 | 10765 | 11063 | 1382 | 298 | 1924 | 2182 | 505 |
| 35 | 33759 | 35096 | 1243 | 1337 | 70750 | 74553 | 3222 | 3803 | 11212 | 13484 | 1617 | 2272 | 2047 | 1412 | 289 |

… (the rest is in the original file)

## Kettleson\_2026\_sampling\_plan.docx

[Open the file](output/Kettleson_2026_sampling_plan.docx) · Word document, 375 KB

Agreement KLID-2026-03. For the District Board and the state area fisheries office. Tamarack Inland Fisheries, March 20, 2026.

**What we will do.** From May 9 to September 27 a two-person crew or a lone clerk will work 78 shifts on the lake, between 06:00 and midnight, on every day of the week. On each shift they count the boats fishing, twice, and talk to anglers the rest of the time. The District’s three landing cameras record every launch and fill in the days and hours between shifts. The 880 paid hours are all used.

**The 2026 harvest will very likely come out above 5,994 even if fishing is no heavier than last year.** The 2025 clerk worked Thursday to Monday and was off the lake by 20:00. That missed the evenings, when walleye fishing is best, and Wednesdays, when the league fishes. Reading last year’s counts, cameras and ten trial evenings together, our best estimate for the whole of 2025 is about 10,000 walleye. It is rough: anything from 7,000 to 13,000 is possible. Last year’s 10% margin was for the hours the clerk worked, not for the hours missed.

**The Board should decide before May 9 what its 8,000 figure is to be compared with.** The resolution says “season harvest”, and the 2026 figure will be exactly that. But 8,000 was set beside a 2025 figure that left out the evenings. If the true 2026 harvest is close to 8,000, the survey will land on either side of the line about equally often. We suggest settling the point with the state office now, before there is a number to argue over.

**What the District asked for and what it will get**

| **Asked for**          | **Precision asked** | **Precision to expect**                                | **What you will get**                                                                                                                     |
|------------------------|---------------------|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Season fishing effort  | 10%                 | About 3%, boat-hours and angler-hours                  | **Met.**                                                                                                                                  |
| Season walleye harvest | 15%                 | 13%                                                    | **Met, narrowly.** A true 10,000 would usually be read as 7,700 to 12,900.                                                                |
| Harvest by month       | 25% each            | July 24%, August 23%, June 27%, May 32%, September 37% | **July and August just met. June just missed. May and September not met.** All five will be printed with their margins.                   |
| Change since 2025      | An interval         | Ratio, times or divided by 1.5                         | **A like-for-like comparison** of the hours both surveys cover. Only a fall of about a third or a rise of about a half will show clearly. |

Precision is the standard error as a percent of the estimate. Smaller is better.

**The Board’s three questions**

- **Why not a clerk at Pines Landing?** Three parties in ten launched there last year. Four in ten came from private docks and the resort and never pass a landing. They took 41% of the walleye our clerk saw. A landing clerk, even with the cameras’ help, would miss close to half the harvest. The cameras do the part of this idea that works. We also ask the District for the league and Classic weigh-in sheets.

- **Can we have each month?** Yes, with the margins above. August is not obviously the peak: the 2025 cameras logged fewer boat-hours a day in August (127) than in May, June or July (141 to 168).

- **Is harvest up or down on 2025?** 5,994 cannot sit beside the 2026 total. We will compare Thursday to Monday, 06:00 to 20:00, in both years. Worked that way, 2025 is 4,940 (standard error 13%). It is lower than 5,994 mainly because 5,994 also stood in for Tuesdays and Wednesdays.

#### 1. Season, hours and shifts

**What is covered.** Every boat angler on the lake, May 9 to September 27 (142 days), as section 2 of the scope sets out. Shifts run from 06:00, or sunrise if later, to midnight. Cameras run all day, and their boat-hours before the first shift (under 1%) and after midnight (under 1%) are included in the totals at the rate of the nearest watch.

(picture)

**Figure 1.** Landing boats fishing, average by time of day, June 4 to August 27, 2025, without the Classic. Source: landing cameras. A third of the season’s landing boat-hours fell outside the hours the 2025 clerk could work. Boats from docks are not shown; after dark they outnumber landing boats.

**Table 1. Shift types**

| **Shift** | **On the water**                     | **Watches covered**                      | **Crew**        | **Number** | **Paid hours** |
|-----------|--------------------------------------|------------------------------------------|-----------------|------------|----------------|
| Early     | 06:00 (or sunrise) to 13:00          | 1: to 09:30. 2: 09:30 to 13:00           | Lead alone      | 23         | 184            |
| Late      | 13:00 to 20:00; to 19:00 from Aug 29 | 3: 13:00 to 17:00. 4: 17:00 to 20:00\*   | Lead alone      | 23         | 184            |
| Evening   | 17:00 to 24:00                       | 4: 17:00 to 20:00\*. 5: 20:00\* to 24:00 | Lead and second | 32         | 512            |
| Season    |                                      |                                          |                 | 78         | 880            |

\* 19:00 from August 29, so that a lead working alone is in before sunset.

**Why so many evenings.** An evening shift costs two people. It is worth it: about 40% of the simulated harvest is taken after 20:00, and catch rates there were more than twice the daytime rate in the 2025 trial. Crew availability caps evenings at 32: two a week from June 1 to August 28, and six in all outside those dates. Halving the summer evenings and moving the hours to daytime shifts gave a season standard error of 14% against 13%.

**Table 2. Shifts fixed in advance, by period and day group (early / late / evening)**

| **Period**                | **Weekend and holiday** | **Weekday**      | **League Wednesday evening** |
|---------------------------|-------------------------|------------------|------------------------------|
| May 9 to 31               | 3 / 2 / 2               | 2 / 3 / 1        | none yet                     |
| June 1 to 28              | 2 / 2 / 3               | 2 / 2 / 3        | 2 of 4                       |
| June 29 to August 2       | 2 / 3 / 4               | 3 / 2 / 4        | 2 of 5                       |
| August 3 to 30            | 2 / 2 / 3               | 2 / 2 / 3        | 2 of 4                       |
| August 31 to September 27 | 3 / 2 / see note        | 2 / 3 / see note | season over                  |

Note: three evenings are drawn from the 30 nights of August 29 to September 27, one on a weekend or holiday and two on weekdays. Holidays are May 25, July 3 and September 7. June 19 is an ordinary Friday.

**How dates are drawn.** Crew rules limit which schedules are possible: one shift a day and at most five a week for the lead, two days off in a row each week, nine hours between paid shifts, two aboard after sunset. The program counts every schedule that fits Table 2 and these rules, and draws one with all equally likely (seed 20260509, first draw kept). The same count gives the **exact** probability π that a given date is worked with a given shift type. These are in the workbook for all 142 dates.

**Fixed dates.** Both opener days are worked; the shift type is drawn. The Classic (June 13) always gets an early shift, so nothing else can fall on that day. Evenings on June 12 (rest before the Classic) and July 4 (north basin closed 21:00 to 23:00) cannot be drawn either. Cameras carry the estimate across those nights at the rate of the rest of the month.

#### 2. On the water

**Counts.** One full circuit in each watch, two per shift. Start time (random, in five-minute steps, so that the circuit finishes inside the watch), start point A to F and direction are drawn in advance and printed in the schedule. Every boat with lines in is counted once. In 2025 the start times were fixed.

**Interviews.** The rest of the shift, about nine boats. After a circuit the crew carries on from where it ended, in the scheduled direction, and stops at the next boat with lines in, then the next. They do not pick boats. Section 4 of procedure F-12 applies, with **one added question: how many of the fish you have kept came in the last hour?** The clerk asks with the fish in view. Section 3 explains why it matters.

**Cameras.** Boats out from a landing at any minute = launches so far that day less retrievals so far. In 2025 launches and retrievals matched at every landing, every day. On the 2025 counts, boats on the lake ran at 1.6 to 1.8 per camera boat in all four daytime count slots, and the two moved together (correlation 0.96). That is why cameras can carry counts to days with no shift.

**Lost shifts.** Wind, lightning or breakdown: the shift is logged, charged and not moved. The test loses 4% of shifts at random, as happened in 2025. Estimates use the shifts that were worked, with the same weights.

#### 3. From shifts to season totals

In words: camera boat-hours, times boats on the lake per camera boat, times walleye kept per boat-hour. Let k be the watch (1 to 5), m the month, p the part of day (to 17:00, 17:00 to 20:00, after 20:00) and j the shift.

(picture) (1)

y is the boats counted on the circuit and c the mean number of camera boats out during the same minutes. π is the probability that the watch was worked that day; for watch 4 it is the late and evening probabilities added. ρ is fitted over the season for each watch.

(picture) (2)

h is walleye kept in the last hour, t the hours fished so far, and the mean runs over the n boats interviewed in that watch with at least half an hour in. c̄ is the mean camera boats out over the whole watch.

(picture: B = sum C rho; A = sum C rho P; H = sum C rho R, over months m and watches k) (3)

C is camera boat-hours, known for every day. B is boat-hours, A angler-hours (P is party size, averaged like R) and H walleye kept. A month is the same sum for that m, so **the months add to the season**. League nights (watches 4 and 5) and the Classic (watches 1 to 3) have their own ρ and R, fitted over the season, because nearly all those boats come from a landing.

**Why a mean of boat rates, and why the last hour.** Boats are met on the water in proportion to how long they stay, so the plain mean of their rates is the right one; total fish over total hours, used in 2025, leans to the longest trips. In 2025 boats under an hour into a trip had kept fish at about three times the rate of boats over four hours in. If that is because short-trip parties are better anglers, rates based on the whole trip so far are sound. If fish come early in a trip, such rates read too high, by over a third in the test. The 2025 data cannot say which. A last-hour rate is nearly safe either way.

**Standard error.** The shift is the sampling unit, because boats met on one shift share a day. Each shift gets one number, u, the sum of its effects on the total through counts and through interviews:

![u j = sum over k of \[ G w (y - rho c) / (sqrt(1-a) sum w c) + D w c-bar (r-bar - R) / (sqrt(1-b) sum w c-bar) \]; v(H) = sum over j of u j squared](media/image5.png) (4)

with G for watch k the sum over months of C times R, D for month m and part p the sum of C times ρ over the watches in p, and a, b the shift’s share of the weight in its denominator. That share corrects for few shifts per cell. A cell with one shift takes its spread from the season mean of that part of the day. Replace r by party size for A; drop the second term for B. No finite-population correction is taken. The 95% interval is Ĥ times or divided by exp(1.96 s), with s² = ln(1 + v/Ĥ²); for a month 2.36 replaces 1.96, because a month rests on few shifts (t, 7 degrees of freedom).

**Change since 2025.** Restrict C to Thursday to Monday, 06:00 to 20:00, use whole-trip rates (all 2025 has) in both years, and report the ratio of the two with interval exp(±1.96 √(RSE²₂₆ + RSE²₂₅)). If fish do come early in trips, both years are overstated alike and the ratio holds.

#### 4. The test

We built a season trip by trip on the 2026 calendar: launches, trip lengths and day-to-day swings from the camera log; dock boats from the counts; party size, target and catch from the interviews; evenings from the ten-night trial. The daily limit of six per angler was read from the trial, where two parties of two had 11 and 12. Each simulated season was then worked by both methods. As a check, the 2025 method averages 5,799 on these seasons; the real one gave 5,994.

(picture)

**Figure 2.** Season harvest by the two methods on the same 2,000 seasons. The 2025 method is tight and in the wrong place.

**Table 3. Both methods, 2,000 seasons with known totals**

|                         | **Mean truth** | **Mean estimate** | **Bias** | **Real RSE** | **Printed RSE** | **Intervals that held the truth** |
|-------------------------|----------------|-------------------|----------|--------------|-----------------|-----------------------------------|
| 2026 method: boat-hours | 34,295         | 34,249            | 0%       | 2.9%         | 3.2%            | 96%                               |
| 2026 method: walleye    | 11,033         | 11,049            | 0%       | 13.1%        | 12.9%           | 93%                               |
| 2025 method: boat-hours | 34,295         | 29,553            | −14%     | 4.3%         | 5.5%            | 23%                               |
| 2025 method: walleye    | 11,033         | 5,799             | −47%     | 10.4%        | 10.1%           | 0%                                |

The 2025 margin of 10% was about right for a repeat of the same survey. It says nothing about the evenings the survey never saw, so a small standard error was no sign that the hours were plenty. Months in the 2026 method: bias between −3% and +5%, and 93% to 95% of intervals held the truth.

**Table 4. When the lake is not like the base case (500 seasons each, season harvest)**

| **Case**                                         | **True harvest** | **2026 bias** | **2026 RSE** | **Intervals that held** |
|--------------------------------------------------|------------------|---------------|--------------|-------------------------|
| Evening catch rate half the trial’s              | 8,243            | −1%           | 15%          | 93%                     |
| Evening catch rate 1.5 times the trial’s         | 13,287           | +2%           | 13%          | 95%                     |
| Fish come early in the trip (2025 data refitted) | 7,762            | +6%           | 16%          | 92%                     |
| One earlier fish in ten misreported as last-hour | 11,001           | +14%          | 14%          | 79%                     |
| Days and parties far more variable               | 10,463           | +3%           | 17%          | 91%                     |
| 40% more dock boats in July and August           | 12,093           | 0%            | 14%          | 92%                     |
| One shift in eight lost                          | 11,001           | 0%            | 15%          | 90%                     |
| One camera dark for 30 days                      | 11,001           | +1%           | 13%          | 95%                     |

Season harvest would miss the 15% in two of these cases: fish that come early, and days and parties far more variable than in 2025.

If dock boats made up a larger share in midsummer, the season figure would hold but July and August would read about 10% low. We will look at ρ by month as counts come in and fit it by month if it moves.

**Why not a lead off every Tuesday and Wednesday, as in 2025?** Those days hold 23% of the landing boat-hours and all of the league. The cameras would still count the boats, but their catch would be a guess. If the league catches like other evening crowds, nothing is lost. If it catches at twice the rate, that design reads −4% against −1% here; at half the rate, +5% against +1%. The error is modest, but the survey could not show it was there.

**Table 5. Against the 8,000 line (500 seasons at each level)**

| **True harvest, about**        | **6,200** | **7,200** | **8,200** | **9,200** | **10,100** |
|--------------------------------|-----------|-----------|-----------|-----------|------------|
| Estimate falls above 8,000     | 2%        | 18%       | 52%       | 80%       | 94%        |
| Whole 95% interval above 8,000 | 0%        | 0%        | 5%        | 17%       | 42%        |
| Whole 95% interval below 8,000 | 49%       | 17%       | 3%        | 1%        | 0%         |

#### 5. What could go wrong

- **Evening catch is the largest unknown.** The trial was 35 interviews on ten calm, hand-picked nights. The 2026 evenings are drawn at random, so the trial sets the expected precision and nothing else. May and September rest on three evenings each. The 10,000 for 2025 on page 1 is 6,230 for 06:00 to 20:00 on all seven days, plus about 4,000 for the evenings: 2,760 camera boat-hours, times 2.2 boats on the lake per camera boat, times 0.67 walleye per boat-hour. The last two are from the trial.

- **Memory.** The last-hour question can be answered wrongly; one misplaced fish in ten adds about 14%. We report the whole-trip figure beside it. Last-hour lower means fish come early and the last hour stands. Last-hour higher by more than two standard errors means recall is at fault, and the whole-trip figure is used. In the test that rule cuts the 14% to 3%.

- **Parties that leave once they have enough fish** are missed at their best moment, on either question. The league and Classic weigh-in sheets give one outside check.

- **A camera failure** must be reported to us within days, not at month end. The other two cameras cover a gap of weeks. They cannot replace all three.

## Reply\_to\_Theresa\_Burke.docx

[Open the file](output/Reply_to_Theresa_Burke.docx) · Word document, 38 KB

**To:** Theresa Burke **From:** Arjun Russell **Date:** March 20, 2026

**Subject:** Kettleson Lake 2026 creel survey: design, schedule and test

Theresa, the design is done and tested, and Emeka can hire around the schedule. **Please call Walter about the 8,000 trigger before the plan goes to him.** The same fishing as last year would probably read near 10,000 this year, because we will now be there in the evenings. That figure is rough (7,000 to 13,000).

##### What I decided

- **78 shifts on all seven days, 06:00 to midnight:** 23 early and 23 late with Olga alone, 32 evenings with two aboard. All 880 hours are committed, with no reserve. A lost shift stays lost.

- **Boat numbers:** the landing cameras fill in between our counts. **Catch:** interviews as now, plus one new question: fish kept in the last hour. Without it the harvest could read over a third too high.

##### What it will and won’t deliver

Over 2,000 simulated seasons the new method was right on average. Michael’s 2025 method came out 47% low on the same seasons, most of it evening catch it never saw.

- **Will:** season effort (standard error about 3%, scope asks 10%) and season walleye harvest (13%, scope asks 15%). If days vary far more than in 2025, or fish come early in trips, harvest slips to 16% or 17%.

- **Won’t, reliably:** 25% for every month. I expect July 24%, August 23%, June 27%, May 32%, September 37%.

- **Won’t:** settle a small change from 2025, or a true harvest close to 8,000.

- **Least certain:** the evening catch. All we know of it is 35 interviews on ten hand-picked nights. This year’s evenings are drawn at random.

##### Tell Walter

- **8,000:** the Board set it beside a 2025 figure with no evenings in it. They should decide, with Marilyn Vega, what it applies to before May 9.

- **Clerk at Pines: no.** Only 28% of parties launched there, and 43% came from docks and the resort. It would miss about half the harvest. He keeps the cameras. Please ask him for the league and Classic weigh-in sheets, and for word of any camera fault within days.

- **Monthly figures: yes, with margins.** May and September will be weak. The 2025 cameras do not show August as the busiest month.

- **Against 2025:** 5,994 cannot sit beside the new total. He gets a like-for-like figure, Thursday to Monday, 06:00 to 20:00 (2025: 4,940). Only a fall of a third or a rise of a half will show clearly.

- **Last year’s hours were not plenty.** The 10% covered only the hours we worked.

##### Tell Emeka

- **Olga’s Tuesdays and Wednesdays off: no.** Those days hold 23% of the landing boat-hours and the league. In the test the cost was an error of up to 5%, not large, but one the survey could never show us, for a second year. She gets two days off in a row every week, with every date known now (workbook, Days off).

- **Olga gets 78 shifts, about four a week, not five:** 624 hours. If she was promised full time, the rest must come from another job. She works at least one day of every weekend.

- **Omar:** two evenings every week, June 1 to August 28, ten of the 26 at weekends.

- **Emeka himself:** 17:00 to midnight on May 16, 18 and 25, and September 10, 17 and 27. If he can’t make one, he should tell me and not swap it.

- **F-12:** the last-hour question must go on the tablet form. From August 10 early shifts start at sunrise, since Olga is alone. I calculated those times; he should check them.

##### I need from you

Emeka’s yes on his six dates and the new question, before the schedule goes to the District on April 3. The plan is due there March 27.
