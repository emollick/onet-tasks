# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FYT\_analysis.py

[Open the file](output/FYT_analysis.py) · Python code, 72 KB

```
#!/usr/bin/env python3
"""
First Year Together (FYT) turnover analysis - ticket AR-2026-0387
=================================================================
Rebuilds every figure in FYT_results_workbook.xlsx from the source files.

Run:   python FYT_analysis.py --inputs <folder with source files> --out <folder for results>
       add --quick for 49 permutation / bootstrap draws instead of 1,999 / 999
Needs: Python 3.10+, numpy, pandas, scipy, openpyxl. Full run is roughly 20 minutes on one core.
       LibreOffice, if installed, is used only to store calculated values in the workbook.

Design in brief
  Outcome    V or I separation within 365 days of hire (N codes are censored).
  Clock      Days since hire. Nobody is "at risk" before 1/1/2023, because spells that ended
             before then are not in the extract (delayed entry).
  Exposure   FYT is scheduled to be open at the hire community, under the 5/18/2023 LOTTERY
             order, and the person was no more than 120 days in on opening day. Exposure begins on
             tenure day 15, the first day anyone can sign up. Enrollment itself is NOT the exposure.
  Model      Cox regression; community and calendar-month fixed effects; covariates all measured
             AT HIRE. Standard errors clustered on 24 communities, t(23) reference.
"""
import argparse, os, time
import numpy as np, pandas as pd
from scipy import stats
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

END = pd.Timestamp('2026-09-30')     # status date of the extract
GO = pd.Timestamp('2023-01-01')      # HRIS go-live; earlier exits are missing
EPOCH = pd.Timestamp('2020-01-01')
GI_DATE, GI_AMT = pd.Timestamp('2024-07-01'), 1.25
YEAR, SIGNUP_FROM, SIGNUP_TO = 365, 15, 120
SEED = 20260387
# Start order as drawn: memo COO-2023-041, 5/19/2023
LOTTERY = {1: ['H22', 'H02', 'H08', 'H16'], 2: ['H07', 'H12', 'H04', 'H19'], 3: ['H01', 'H11', 'H23', 'H17'],
           4: ['H09', 'H06', 'H14', 'H20'], 5: ['H24', 'H03', 'H13', 'H18'], 6: ['H21', 'H10', 'H15', 'H05']}
OFF_SCHEDULE = ['H03', 'H12']        # started in a different wave than drawn (tracker notes)
GROUP = {s: g for g, v in LOTTERY.items() for s in v}


# ------------------------------------------------------------------ load
def load(folder):
    rd = lambda f, d: pd.read_csv(os.path.join(folder, f), dtype={'emp_id': str}, parse_dates=d)
    h = rd('HRIS_direct_care_extract_2026-10-19.csv', ['hire_date', 'sep_date'])
    e = rd('FYT_enrollment_log.csv', ['enroll_date', 'graduation_date'])
    p = rd('pulse_90day_responses.csv', ['survey_sent', 'survey_completed'])
    raw = pd.read_excel(os.path.join(folder, 'FYT_community_tracker.xlsx'), header=None)
    k = raw.index[raw[0] == 'Code'][0]
    t = raw.loc[k + 1:].copy(); t.columns = raw.loc[k]
    t = t[t['Code'].astype(str).str.match(r'^H\d\d$')].set_index('Code')
    actual = pd.to_datetime(t['FYT start date'])
    h['spell'] = h.emp_id + '-' + h.job_spell.astype(str)
    n0 = len(h)
    # log and pulse carry emp_id only, so match each record to the right spell by date
    m = e.merge(h[['emp_id', 'spell', 'hire_date', 'sep_date']], on='emp_id')
    m = m[(m.enroll_date >= m.hire_date) & (m.enroll_date <= m.sep_date.fillna(END))]
    assert len(m) == len(e) and m.spell.is_unique
    h = h.merge(m[['spell', 'enroll_date', 'enrollment_status', 'graduation_date', 'sessions_attended']], on='spell', how='left')
    q = p.merge(h[['emp_id', 'spell', 'hire_date']], on='emp_id')
    q = q[(q.survey_sent - q.hire_date).dt.days == 90]
    assert len(q) == len(p) and q.spell.is_unique
    h = h.merge(q[['spell', 'pulse_score', 'intent_to_stay']], on='spell', how='left')
    assert len(h) == n0
    h['group'] = h.hire_site.map(GROUP)
    h['actual'] = h.hire_site.map(actual)
    # scheduled opening = (lower) median actual opening of the group's on-schedule communities
    sched = {}
    for g, v in LOTTERY.items():
        d = sorted(actual[s] for s in v if s not in OFF_SCHEDULE)
        sched[g] = d[(len(d) - 1) // 2]
    h['sched'] = h.group.map(sched)
    h['turn'] = h.sep_code.fillna('').str[0:1].isin(['V', 'I'])
    h['last'] = h.sep_date.fillna(END)
    h['dur'] = (h['last'] - h.hire_date).dt.days
    h['rate_c'] = h.hire_rate - GI_AMT * (h.hire_date >= GI_DATE)   # pay at hire, pre-7/2024 dollars
    h['exp3'] = h.prior_care_exp.fillna('Unknown')
    h['hire_year'] = h.hire_date.dt.year
    return h, e, p, t, actual, sched


# ------------------------------------------------------------------ Kaplan-Meier with delayed entry
def km(dur, ev, ent=None, upto=YEAR):
    """Survival past day 0..upto. ent = last day NOT observed (at risk when ent < t <= dur)."""
    dur, ev = np.asarray(dur), np.asarray(ev, bool)
    ent = np.full(len(dur), -1) if ent is None else np.asarray(ent)
    S, G = np.ones(upto + 1), np.zeros(upto + 1); s, g = 1.0, 0.0; R = np.zeros(upto + 1, int)
    for t in range(upto + 1):
        at = (ent < t) & (dur >= t); n = at.sum(); d = (at & (dur == t) & ev).sum(); R[t] = n
        if d:
            s *= 1 - d / n; g += d / (n * (n - d)) if n > d else 0
        S[t], G[t] = s, g
    return S, S * np.sqrt(G), R


def km_ci(S, se):
    """log-log interval"""
    if S <= 0 or S >= 1: return (np.nan, np.nan)
    th = 1.96 * se / (S * np.log(S)); return tuple(sorted((S ** np.exp(th), S ** np.exp(-th))))


# ------------------------------------------------------------------ person-period file
def episodes(h, cuts, tencuts, hi=YEAR):
    """Split each spell at calendar cuts and tenure cuts. Interval (a, b] in tenure days."""
    hn = (h.hire_date - EPOCH).dt.days.values
    ent = np.maximum((GO - h.hire_date).dt.days.values - 1, -1)
    out = np.minimum(h.dur.values, hi); ev = h.turn.values & (h.dur.values <= hi)
    cd = np.array(sorted({(pd.Timestamp(c) - EPOCH).days for c in cuts})); tc = np.array(tencuts)
    I, A, B, E = [], [], [], []
    for i in range(len(h)):
        a, b = ent[i], out[i]
        if b <= a: continue
        c = cd - hn[i] - 1
        pts = np.unique(np.concatenate([[a], c[(c > a) & (c < b)], tc[(tc > a) & (tc < b)], [b]]))
        n = len(pts) - 1
        I += [i] * n; A += list(pts[:-1]); B += list(pts[1:]); E += [False] * (n - 1) + [bool(ev[i])]
    d = pd.DataFrame(dict(i=I, a=A, b=B, ev=E))
    d['date'] = EPOCH + pd.to_timedelta(hn[d.i] + d.a + 1, unit='D')    # first calendar day of the piece
    keep = ['spell', 'hire_site', 'group', 'sched', 'actual', 'hire_date', 'job_title_hire', 'shift_hire', 'std_hours_hire',
            'std_hours', 'rate_c', 'base_rate', 'age_at_hire', 'exp3', 'hire_source', 'gender', 'pulse_score', 'enroll_date',
            'current_site', 'hire_year']
    d = pd.concat([d, h[keep].iloc[d.i].reset_index(drop=True)], axis=1)
    d['month'] = d.date.dt.strftime('%Y-%m')
    return d


def exposed(d, open_date, first_day=SIGNUP_FROM):
    """FYT open on this date AND person was within the 120-day window on opening day AND tenure >= first_day"""
    return ((d.date >= open_date) & ((open_date - d.hire_date).dt.days <= SIGNUP_TO) & (d.a >= first_day - 1)).astype(float)


# ------------------------------------------------------------------ Cox regression (Breslow ties), delayed entry, clustered SE
def cox(X, a, b, ev, cluster=None, start=None, strata=None, iters=30):
    X = np.asarray(X, float); mu = X.mean(0); X = X - mu; n, p = X.shape
    a, b, ev = np.asarray(a) + 2, np.asarray(b) + 2, np.asarray(ev, float)
    T = int(b.max()) + 1
    if strata is not None:
        s = pd.factorize(strata)[0]; a, b = a + s * T, b + s * T; T *= s.max() + 1
    be = np.zeros(p) if start is None else start.copy()
    d = np.bincount(b, ev, T); ok = d > 0; sx = X[ev > 0].sum(0)
    risk = lambda v: np.cumsum(np.bincount(a + 1, v, T + 1) - np.bincount(b + 1, v, T + 1))[:T]
    for _ in range(iters):
        r = np.exp(X @ be); s0 = risk(r); lam = np.zeros(T); lam[ok] = d[ok] / s0[ok]
        C = np.cumsum(lam); H = C[b] - C[a]
        m = np.zeros((T, p))
        for j in range(p): m[ok, j] = risk(r * X[:, j])[ok] / s0[ok]
        dm = m[ok] * d[ok][:, None]
        info = (X * (r * H)[:, None]).T @ X - dm.T @ m[ok] + 1e-9 * np.eye(p)
        step = np.linalg.solve(info, sx - dm.sum(0)); be = be + step
        if np.abs(step).max() < 1e-6: break
    out = dict(b=be, mu=mu, lam=lam)
    if cluster is not None:
        V = np.linalg.inv(info); L = np.cumsum(lam[:, None] * m, 0)
        res = ev[:, None] * (X - m[b]) - r[:, None] * (X * H[:, None] - (L[b] - L[a]))
        c = pd.factorize(cluster)[0]; G = c.max() + 1; U = np.zeros((G, p)); np.add.at(U, c, res)
        out['V'] = V @ (U.T @ U) @ V * G / (G - 1); out['Vn'] = V; out['G'] = G
    return out


def dum(s, ref, pre=''):
    z = pd.get_dummies(s).astype(float); z.columns = [pre + str(c) for c in z.columns]
    return z.drop(columns=[pre + str(ref)])


def covariates(d, extra=False):
    age = (d.age_at_hire - 35) / 10
    c = [dum(d.job_title_hire, 'Dietary/universal aide', 'Job: '), dum(d.shift_hire, 'Day', 'Shift: '),
         dum(d.std_hours_hire, 40, 'Weekly hours at hire: '),
         pd.DataFrame({'Age at hire (per 10 years)': age, 'Age squared': age ** 2, 'Pay at hire (per $1, general increase removed)': d.rate_c}),
         dum(d.exp3, 'N', 'Prior care experience: ')]
    if extra: c += [dum(d.hire_source, 'Online posting', 'Source: '), dum(d.gender, 'F', 'Gender: ')]
    return pd.concat(c, axis=1)


def fit(d, focus, blocks, mask=None, strata=None, cluster='hire_site'):
    """focus: dict name->column. Returns tidy rows for focus terms plus full fit."""
    X = pd.concat([pd.DataFrame(focus)] + blocks, axis=1)
    if mask is not None: X, d = X[mask], d[mask]; strata = None if strata is None else strata[mask]
    X = X.loc[:, X.std() > 0]
    o = cox(X.values, d.a.values, d.b.values, d.ev.values, d[cluster].values, strata=None if strata is None else strata.values)
    se = np.sqrt(np.diag(o['V']).clip(0)); q = stats.t.ppf(.975, o['G'] - 1)
    tab = pd.DataFrame({'term': X.columns, 'logHR': o['b'], 'se': se})
    tab['HR'], tab['lo'], tab['hi'] = np.exp(tab.logHR), np.exp(tab.logHR - q * se), np.exp(tab.logHR + q * se)
    tab['p'] = 2 * stats.t.sf(np.abs(tab.logHR / tab.se.replace(0, np.nan)), o['G'] - 1)
    o.update(tab=tab.set_index('term'), n_events=int(d.ev.sum()), n_spells=d.spell.nunique(), cols=list(X.columns), X=X, G=o['G'])
    return o


# ================================================================== analysis
def analyse(folder, n_perm, n_boot):
    R = {}; t0 = time.time(); log = lambda s: print(f'[{time.time()-t0:6.0f}s] {s}', flush=True)
    h, e, p, tracker, actual, sched = load(folder)
    R.update(h=h, tracker=tracker, actual=actual, sched=sched)
    log('loaded')

    # ---------------- data quality
    en = h[h.enroll_date.notna()]; day = (en.enroll_date - en.hire_date).dt.days
    R['qa'] = [
        ('HRIS rows (job spells)', len(h), 'Unique on employee number + spell'),
        ('Employees in HRIS extract', h.emp_id.nunique(), f'{(h.job_spell==2).sum()} people have a second spell (rehires); each spell is a separate hire'),
        ('Separations before hire date', int((h.sep_date < h.hire_date).sum()), ''),
        ('Rows with prior care experience blank', int(h.prior_care_exp.isna().sum()), 'Application not on file. Kept as its own category, not guessed'),
        ('Enrollment log rows', len(e), f'All matched to one spell by date; {e.emp_id.nunique()} people, 2 enrolled in both spells'),
        ('Enrollments outside day 15 to 120', int(((day < 15) | (day > 120)).sum()), f'Observed range day {day.min()} to {day.max()}'),
        ('Enrollments before the community opened', int((en.enroll_date < en.actual).sum()), 'Checked against tracker start dates'),
        ('Pulse responses', len(p), 'All matched to one spell; all sent on day 90'),
        ('Separations coded N3 (community sold)', int((h.sep_code == 'N3').sum()), 'All Sauk Rapids (H20) on 6/30/2025. Not turnover; follow-up stops that day'),
        ('Separations coded N1 (death)', int((h.sep_code == 'N1').sum()), 'Not turnover; follow-up stops that day'),
        ('Spells that changed community', int((h.hire_site != h.current_site).sum()), 'Analysed under the community at hire'),
        ('2022 hires in extract', int((h.hire_year == 2022).sum()), 'Only those still employed on 1/1/2023. Earlier 2022 exits are missing'),
    ]

    # ---------------- 1. profile: hires from 1/1/2023
    c = h[h.hire_year >= 2023].copy()
    o15 = np.maximum(c.hire_date + pd.Timedelta(days=SIGNUP_FROM), c.actual)     # first day sign-up was possible
    window_ok = (c.actual - c.hire_date).dt.days <= SIGNUP_TO
    c['cat'] = np.select(
        [c.enroll_date.notna(), ~window_ok | (c['last'] < c.actual), (c['last'] < o15) & (c.status == 'Active'), c['last'] < o15,
         (c.status == 'Active') & ((END - c.hire_date).dt.days <= SIGNUP_TO)],
        ['Joined', 'Not open', 'Still in window', 'Left before day 15', 'Still in window'], 'Did not join')
    R['c'] = c
    cats = ['Joined', 'Did not join', 'Left before day 15', 'Still in window', 'Not open']
    prof = {}
    for k in ['All'] + cats:
        x = c if k == 'All' else c[c.cat == k]; kn = x[x.prior_care_exp.notna()]
        left12 = x.turn & (x.dur < YEAR)
        S, se, _ = km(x.dur, x.turn)
        prof[k] = {'Hires': len(x), 'Mean age at hire': x.age_at_hire.mean(), 'Under 25': (x.age_at_hire < 25).mean(),
                   'Prior care experience (of those known)': (kn.prior_care_exp == 'Y').mean(), 'Women': (x.gender == 'F').mean(),
                   'Nursing assistant': (x.job_title_hire == 'Nursing assistant').mean(), 'Resident assistant': (x.job_title_hire == 'Resident assistant').mean(),
                   'Dietary/universal aide': (x.job_title_hire == 'Dietary/universal aide').mean(), 'Trained medication aide': (x.job_title_hire == 'Trained medication aide').mean(),
                   'Day shift': (x.shift_hire == 'Day').mean(), 'Evening shift': (x.shift_hire == 'Evening').mean(), 'Night shift': (x.shift_hire == 'Night').mean(), 'Evening or night shift': (x.shift_hire != 'Day').mean(),
                   '40 hours a week at hire': (x.std_hours_hire == 40).mean(), 'Mean weekly hours at hire': x.std_hours_hire.mean(),
                   'Mean pay at hire, pre-July-2024 dollars': x.rate_c.mean(), 'Hired by employee referral': (x.hire_source == 'Employee referral').mean(),
                   'Returned the day-90 pulse (of those employed at day 90)': x[x.dur >= 90].pulse_score.notna().mean() if (x.dur >= 90).any() else np.nan,
                   'Mean day-90 pulse score': x.pulse_score.mean(),
                   'Left by 9/30/2026 (V and I codes)': int(x.turn.sum()), '  of which voluntary': int((x.turn & x.sep_code.str.startswith('V', na=False)).sum()),
                   '  of which involuntary': int((x.turn & x.sep_code.str.startswith('I', na=False)).sum()),
                   'Ended by sale of community or death (not turnover)': int((x.sep_date.notna() & ~x.turn).sum()), 'Still employed 9/30/2026': int((x.status == 'Active').sum()),
                   'Left within 12 months of hire': int(left12.sum()), 'Still employed at 12 months (Kaplan-Meier)': S[YEAR]}
    R['profile'] = pd.DataFrame(prof)
    bins = [(0, 14, 'Days 0 to 14'), (15, 30, 'Days 15 to 30'), (31, 90, 'Days 31 to 90'), (91, 180, 'Days 91 to 180'), (181, 364, 'Days 181 to 364'), (365, 99999, '12 months or later')]
    R['timing'] = pd.DataFrame({k: {lab: int((x.turn & x.dur.between(lo, hi)).sum()) for lo, hi, lab in bins} for k, x in [('All', c)] + [(k, c[c.cat == k]) for k in cats]})
    S, se, n = km(c.dur, c.turn); R['km_all'] = {d: (S[d], se[d], n[d]) for d in (14, 30, 90, 180, 365)}
    R['reasons'] = c[c.turn].groupby('sep_code').size()
    off = c[c.cat.isin(['Joined', 'Did not join']) & ((END - c.hire_date).dt.days > SIGNUP_TO)]    # sign-up window already closed
    R['uptake'] = (len(off[off.cat == 'Joined']), len(off), off.assign(j=off.cat == 'Joined').groupby('shift_hire').j.agg(['sum', 'size']))

    # ---------------- 2. retention by hire year
    rows = []
    for y in range(2022, 2026):
        x = h[h.hire_year == y]; ent = (GO - x.hire_date).dt.days.values - 1; ent = np.maximum(ent, -1)
        S0, s0, _ = km(x.dur, x.turn); S1, s1, n1 = km(x.dur, x.turn, ent)
        hs = x[x.hire_date <= '2025-09-30']; henry = 1 - (hs.turn & (hs.dur <= 365)).mean()
        rng = np.random.default_rng(SEED + y); bt = []
        for _ in range(500 if n_boot > 100 else 50):
            j = rng.integers(0, len(x), len(x)); bt.append(km(x.dur.values[j], x.turn.values[j], ent[j])[0][YEAR])
        un = np.where((x.sched - x.hire_date).dt.days <= SIGNUP_TO, np.maximum((x.sched - x.hire_date).dt.days - 1, SIGNUP_FROM - 1), 99999)
        du = np.minimum(x.dur, un); eu = x.turn & (x.dur <= un); su, seu, nu = km(du, eu, ent)
        lo, hi = km_ci(S1[YEAR], s1[YEAR]) if y > 2022 else np.percentile(bt, [2.5, 97.5])
        rows.append(dict(year=y, n=len(x), henry=henry, survivors_only=S0[YEAR], ret=S1[YEAR], lo=lo, hi=hi, at14=n1[14], at30=n1[30], at90=n1[90], complete=int(((END - x.hire_date).dt.days >= 365).sum()),
                         unexp=su[YEAR], ulo=km_ci(su[YEAR], seu[YEAR])[0], uhi=km_ci(su[YEAR], seu[YEAR])[1], nun=int(nu[YEAR])))
    R['years'] = pd.DataFrame(rows)
    x = h[h.hire_year == 2022]; R['m2022'] = x.groupby(x.hire_date.dt.month).apply(lambda v: pd.Series({'In extract': len(v), 'Share at 12 months': (v.dur >= 365).mean()}), include_groups=False)
    log('descriptives done')

    # ---------------- 3. effect of FYT
    s = h[h.hire_date >= '2022-01-02'].reset_index(drop=True)       # anyone with first-year time on or after 1/1/2023
    months = list(pd.date_range('2023-01-01', '2026-09-01', freq='MS'))
    d = episodes(s, months + list(sched.values()) + list(actual.values), [SIGNUP_FROM - 1, 90, 180])
    d['Z'] = exposed(d, d.sched); d['A'] = exposed(d, d.actual)
    cov = covariates(d); covx = covariates(d, True); site = dum(d.hire_site, 'H01', 'Community: '); mon = dum(d.month, '2023-01', 'Month: ')
    base = [cov, site, mon]
    M = fit(d, {'FYT open (lottery schedule)': d.Z}, base); R['main'] = M
    HR = M['tab'].iloc[0]; log(f"headline HR {HR.HR:.3f} ({HR.lo:.3f}-{HR.hi:.3f}) p={HR.p:.4f}")
    checks = []
    def add(grp, label, o, k=0, note=''):
        r = o['tab'].iloc[k]; checks.append(dict(group=grp, check=label, HR=r.HR, lo=r.lo, hi=r.hi, p=r.p, events=o['n_events'], spells=o['n_spells'], note=note)); return r
    add('Headline', 'Lottery schedule, all controls', M, note='The memo estimate')
    Z = {'Z': d.Z}
    g = 'Start dates'
    add(g, 'Communities drawn and run on schedule only (drop H03 and H12)', fit(d, Z, base, ~d.hire_site.isin(OFF_SCHEDULE)), note='22 communities')
    add(g, 'Actual start dates, all 24', fit(d, {'A': d.A}, base), note='Not used: H03 was moved up because exits were high and H12 slipped because it had no ED')
    g = 'Controls'
    add(g, 'No personal controls', fit(d, Z, [site, mon]))
    add(g, 'Add gender and hire source', fit(d, Z, [covx, site, mon]))
    add(g, 'No community effects (lottery comparison across communities only)', fit(d, Z, [cov, mon]))
    add(g, 'No calendar-month control', fit(d, Z, [cov, site]), note='Wrong on purpose: credits FYT with the improvement seen everywhere')
    g = 'Sample'
    add(g, 'Hires from 1/1/2023 only', fit(d, Z, base, d.hire_date >= GO), note='Drops the 2022 hires altogether')
    add(g, 'Follow-up stops 12/31/2025', fit(d, Z, base, d.date < '2026-01-01'), note='While some communities were still waiting')
    add(g, 'Drop Sauk Rapids (H20)', fit(d, Z, base, d.hire_site != 'H20'))
    add(g, 'Drop people who changed community', fit(d, Z, base, d.hire_site == d.current_site))
    add(g, 'First spells only (no rehires)', fit(d, Z, base, d.spell.str.endswith('-1')))
    g = 'Model form'
    add(g, 'Exposure counted from day of hire', fit(d, {'Z0': exposed(d, d.sched, 0)}, base), note='Includes 2 weeks when no one can have joined')
    add(g, 'Separate baseline by job title', fit(d, Z, base, strata=d.job_title_hire))
    # stacked, not-yet-open comparison
    parts = []
    for w in range(1, 6):
        o = sched[w]; lo_, hi_ = o - pd.Timedelta(days=365), o + pd.Timedelta(days=365)
        q = d[(d.date >= lo_) & (d.date < hi_) & ((d.group == w) | ((d.group > w) & (d.Z == 0) & (d.date < d.sched)))].copy(); q['w'] = w; parts.append(q)
    q = pd.concat(parts, ignore_index=True); q['ws'] = q.w.astype(str) + q.hire_site; q['wm'] = q.w.astype(str) + q.month
    o = fit(q, {'Z': q.Z}, [covariates(q), pd.get_dummies(q.ws).astype(float), pd.get_dummies(q.wm).astype(float)], strata=q.w)
    add(g, 'Each wave against communities not yet open (stacked)', o, note='Waves 1 to 5, one year either side. Avoids comparing with already-open communities; some hires appear in more than one wave')
    # falsification
    g = 'Should show nothing'
    o = fit(d, {'a': exposed(d, d.sched, 0) * (d.a < 14), 'Z': d.Z}, base); add(g, 'Days 0 to 14, before anyone can join', o, 0)
    pre = ((d.date < d.sched) & (d.date >= d.sched - pd.Timedelta(days=182)) & (d.a >= 14)).astype(float)
    add(g, 'Six months before scheduled opening', fit(d, {'lead': pre, 'Z': d.Z}, base), 0)
    inel = ((d.date >= d.sched) & ((d.sched - d.hire_date).dt.days > SIGNUP_TO)).astype(float)
    add(g, 'First-year staff too long-serving to join (over 120 days at opening)', fit(d, {'i': inel, 'Z': d.Z}, base), 0)
    dl = episodes(h, months + list(sched.values()), [YEAR], hi=9000); dl = dl[(dl.a >= YEAR) & ((dl.sched - dl.hire_date).dt.days > SIGNUP_TO)].reset_index(drop=True)
    add(g, 'Staff past their first year who were never eligible', fit(dl, {'i': (dl.date >= dl.sched).astype(float)}, [covariates(dl), dum(dl.hire_site, 'H01'), dum(dl.month, '2023-01')]), 0)
    g = 'When it works'
    o = fit(d, {'a': d.Z * (d.b <= 90), 'b': d.Z * ((d.a >= 90) & (d.b <= 180)), 'c': d.Z * (d.a >= 180)}, base)
    for k, l in enumerate(['Days 15 to 90', 'Days 91 to 180', 'Days 181 to 365']): add(g, l, o, k, 'Mentoring sessions run about six months' if k == 2 else '')
    ts = (d.date - d.sched).dt.days
    o = fit(d, {'a': d.Z * (ts < 182), 'b': d.Z * ts.between(182, 364), 'c': d.Z * (ts >= 365)}, base)
    for k, l in enumerate(['First 6 months after opening', 'Months 7 to 12 after opening', 'Second year on']): add(g, l, o, k)
    # controls that should not be used
    g = 'Controls left out'
    P = d.pulse_score.fillna(0); has = d.pulse_score.notna() & (d.a >= 90)
    add(g, 'Pulse respondents after day 90, WITHOUT pulse score', fit(d, Z, base, has), note='Base for the next row')
    o = fit(d, {'Z': d.Z, 'Pulse': P}, base, has); add(g, 'Pulse respondents after day 90, WITH pulse score', o, 0, 'Drops everyone who left before day 90 or did not answer'); R['pulse_hr'] = o['tab'].loc['Pulse']
    nb = cov.drop(columns=[x for x in cov if x.startswith(('Pay', 'Weekly'))])
    add(g, 'Current pay and hours instead of pay and hours at hire', fit(d, {'Z': d.Z, 'bp': d.base_rate}, [nb, dum(d.std_hours, 40, 'ch '), site, mon]), note='Current pay is higher because someone stayed (step increases), so it answers the question with itself')
    R['checks'] = pd.DataFrame(checks)
    # leave one community out
    loo = []
    for x in sorted(GROUP):
        r = fit(d, Z, base, d.hire_site != x)['tab'].iloc[0]; loo.append((x, tracker.loc[x, 'Community'], r.HR, r.lo, r.hi, r.p))
    R['loo'] = loo
    # pulse: does FYT move it? linear model, community + hire month effects, clustered
    z = s[s.pulse_score.notna()].copy(); z['Z'] = ((z.sched - z.hire_date).dt.days <= 75).astype(float)  # at least 15 days of exposure before day 90
    ze = z.assign(a=0, b=0, date=z.hire_date, month=z.hire_date.dt.strftime('%Y-%m'))
    X = pd.concat([z[['Z']], covariates(ze), dum(z.hire_site, 'H01'), pd.get_dummies(ze.month).astype(float)], axis=1).values
    Q = np.linalg.pinv(X.T @ X); bb = Q @ X.T @ z.pulse_score.values; u = z.pulse_score.values - X @ bb; cl = pd.factorize(z.hire_site)[0]
    U = np.zeros((24, X.shape[1])); np.add.at(U, cl, X * u[:, None]); se = np.sqrt((Q @ U.T @ U @ Q * 24 / 23)[0, 0]); R['pulse_fx'] = (bb[0], bb[0] - 2.069 * se, bb[0] + 2.069 * se)
    emp90 = c[c.dur >= 90]; f12 = c[c.turn & (c.dur < YEAR)]
    R['pulse_desc'] = dict(resp=(int(emp90.pulse_score.notna().sum()), len(emp90)), allh=(int(c.pulse_score.notna().sum()), len(c)), pre90=(int((f12.dur < 90).sum()), len(f12)),
                           joined=emp90[emp90.cat == 'Joined'].pulse_score.mean(), non=emp90[emp90.cat == 'Did not join'].pulse_score.mean())
    log('checks done')

    # ---------------- translation to 12 months and people
    hz = h[h.hire_site != 'H20']; yr = pd.Timestamp('2025-10-01')
    x = hz[(hz.actual - hz.hire_date).dt.days <= SIGNUP_TO]
    ent = np.maximum(np.maximum((yr - x.hire_date).dt.days, (x.actual - x.hire_date).dt.days) - 1, -1)
    S, se_, n_ = km(x.dur, x.turn, ent.values)
    hires = hz[hz.hire_date >= yr]; N = len(hires)
    R['trans'] = dict(S14=S[14], S1=S[YEAR], se1=se_[YEAR], N=N, shift=hires.shift_hire.value_counts(), n14=n_[14], n365=n_[365],
                      N_prev={y: int(((hz.hire_date >= f'{y-1}-10-01') & (hz.hire_date < f'{y}-10-01')).sum()) for y in (2024, 2025)})
    conv = lambda hr, S14=S[14], S1=S[YEAR]: S14 * (S1 / S14) ** (1 / hr)
    R['trans']['byshift'] = {}
    for sh in ['Day', 'Evening', 'Night']:
        q = x.shift_hire == sh; Sq = km(x.dur[q], x.turn[q], ent.values[q])[0]; R['trans']['byshift'][sh] = (Sq[14], Sq[YEAR])
    q = x.shift_hire != 'Day'; Sq = km(x.dur[q], x.turn[q], ent.values[q])[0]; R['trans']['byshift']['Evening and night'] = (Sq[14], Sq[YEAR])
    # model-based version: predict each hire's first year with and without FYT
    tb = M['tab'].logHR; mu = pd.Series(M['mu'], index=M['cols'])
    me = {m.strftime('%Y-%m'): tb.get('Month: ' + m.strftime('%Y-%m'), 0.0) for m in months}; late = np.mean([me[k] for k in list(me)[-12:]])
    mlab = np.array([(EPOCH + pd.Timedelta(days=int(k))).strftime('%Y-%m') for k in range(0, 3600)]); mval = np.array([me.get(k, late if k > '2026-09' else me['2023-01']) for k in mlab])
    lam = M['lam'][2:2 + YEAR + 1]; lam = np.pad(lam, (0, YEAR + 1 - len(lam)))
    def predict(H, sched_col='sched', censor=False, loghr=None):
        loghr = tb.iloc[0] if loghr is None else loghr
        ce = H.assign(date=H.hire_date, a=0, b=0); fx = pd.concat([covariates(ce).reindex(columns=cov.columns, fill_value=0.0), dum(pd.concat([H.hire_site, pd.Series(sorted(GROUP))]), 'H01', 'Community: ').iloc[:len(H)].set_axis(H.index)], axis=1)
        xb = fx.values @ tb[fx.columns].values - (mu * tb).sum(); hn = (H.hire_date - EPOCH).dt.days.values; t = np.arange(YEAR + 1)
        mo = mval[(hn[:, None] + t[None, :]).clip(0, 3599)]; od = (H[sched_col] - H.hire_date).dt.days.values
        ze = (t[None, :] >= np.maximum(od, SIGNUP_FROM)[:, None]) & (od <= SIGNUP_TO)[:, None]
        haz = lam[None, :] * np.exp(xb[:, None] + mo)
        if censor: haz = haz * (t[None, :] <= np.minimum((END - H.hire_date).dt.days.values, np.where(H.turn | H.sep_date.isna(), 9999, H.dur))[:, None])
        c0 = haz.sum(1); c1 = (haz * np.where(ze, np.exp(loghr), 1)).sum(1); return np.exp(-c0), np.exp(-c1)
    h2 = hires.copy(); s0, s1 = predict(h2); R['std'] = (s0.mean(), s1.mean(), (s1 - s0).sum())
    yrs = []
    for y in (2023, 2024, 2025):
        H = h[h.hire_year == y]; s0, s1 = predict(H); yrs.append((y, s0.mean(), s1.mean()))
    R['yrs_model'] = yrs
    H = h[(h.hire_year >= 2023)]; 
    R['todate'] = [(lambda z: (z[1] - z[0]).sum())(predict(H, 'actual', True, loghr=v)) for v in (tb.iloc[0], np.log(M['tab'].hi.iloc[0]), np.log(M['tab'].lo.iloc[0]))]
    # direct check: straight comparison of 12-month retention, complete-follow-up hires
    z = h[(h.hire_date >= GO) & (h.hire_date <= '2025-09-30') & (h.hire_site != 'H20')].copy(); z = z[z.turn | (z.dur >= YEAR)]
    z['y'] = (z.dur >= YEAR).astype(float); z['Z'] = ((z.sched - z.hire_date).dt.days <= 0).astype(float); z = z[((z.sched - z.hire_date).dt.days <= 0) | ((z.sched - z.hire_date).dt.days > 120)]
    ze = z.assign(a=0, b=0, date=z.hire_date); X = pd.concat([z[['Z']], covariates(ze), dum(z.hire_site, 'H01'), pd.get_dummies(z.hire_date.dt.strftime('%Y-%m')).astype(float)], axis=1).values
    Q = np.linalg.pinv(X.T @ X); bb = Q @ X.T @ z.y.values; u = z.y.values - X @ bb; cl = pd.factorize(z.hire_site)[0]; U = np.zeros((23, X.shape[1])); np.add.at(U, cl, X * u[:, None])
    se = np.sqrt((Q @ U.T @ U @ Q * 23 / 22)[0, 0]); tq = stats.t.ppf(.975, 22); R['lpm'] = (bb[0], bb[0] - tq * se, bb[0] + tq * se, len(z))

    # ---------------- 4. shift
    EN = (d.shift_hire != 'Day').astype(float); sh = {}
    o = fit(d, {'Day': d.Z * (1 - EN), 'EN': d.Z * EN}, base); sh['Day'] = o['tab'].iloc[0]; sh['Evening and night'] = o['tab'].iloc[1]
    o = fit(d, {'Z': d.Z, 'Evening/night vs day: ratio of effects': d.Z * EN}, base); sh['ratio'] = o['tab'].iloc[1]
    o = fit(d, {'Z': d.Z, 'E': d.Z * (d.shift_hire == 'Evening'), 'N': d.Z * (d.shift_hire == 'Night')}, base); sh['Evening vs day'] = o['tab'].iloc[1]; sh['Night vs day'] = o['tab'].iloc[2]
    b = o['b'][1:3]; V = o['V'][1:3, 1:3]; F = b @ np.linalg.solve(V, b) / 2; sh['joint_p'] = stats.f.sf(F, 2, 23)
    o = fit(d, {'D': d.Z * (1 - EN), 'E': d.Z * (d.shift_hire == 'Evening'), 'N': d.Z * (d.shift_hire == 'Night')}, base); sh['Evening'] = o['tab'].iloc[1]; sh['Night'] = o['tab'].iloc[2]
    # fully separate regressions, joined only through clustering: stack with all terms interacted
    full = pd.concat(base, axis=1); fi = full.mul(EN, axis=0); fi.columns = ['EN x ' + x for x in fi]
    o = fit(d, {'Z': d.Z, 'ZEN': d.Z * EN}, [full, fi.loc[:, ~fi.columns.str.contains('Shift: Evening')]], strata=EN); sh['ratio, every control allowed to differ'] = o['tab'].iloc[1]
    for lab, m in (('EN', EN == 1), ('Day', EN == 0)):
        sh['sep sched ' + lab] = fit(d, Z, base, m)['tab'].iloc[0]; sh['sep actual ' + lab] = fit(d, {'A': d.A}, base, m)['tab'].iloc[0]
    o = fit(d, {'A': d.A, 'AEN': d.A * EN}, base); sh['ratio, actual dates'] = o['tab'].iloc[1]
    sh['shift_main'] = M['tab'].loc[['Shift: Evening', 'Shift: Night']]
    R['shift'] = sh
    log('shift done')

    # ---------------- 5. bridge to the slides
    w = h[h.hire_date.between('2023-07-01', '2025-09-30')].copy(); w['stay'] = (w.sep_date.fillna(pd.Timestamp('2099-01-01')) - w.hire_date).dt.days > 365   # the slides' rule
    gr = w[w.enrollment_status == 'Graduated']; nv = w[w.enroll_date.isna()]; ng = w[w.enrollment_status == 'Completed - not graduated']
    ht = (gr.graduation_date - gr.hire_date).dt.days; med = int(ht.median()); B = {}
    B['grad'] = (len(gr), gr.stay.mean()); B['never'] = (len(nv), nv.stay.mean()); B['nongrad'] = (len(ng), ng.stay.mean())
    B['ht'] = (int(ht.min()), med, int(ht.max())); B['never_gone_min'] = (nv.dur < ht.min()).mean(); B['never_gone_med'] = (nv.turn & (nv.dur < med)).mean()
    B['never_gone15'] = int((nv.turn & (nv.dur < 15)).sum())
    k = nv[nv.dur >= med]; B['never_at_med'] = (len(k), k.stay.mean()); k = gr[gr.dur >= med]; B['grad_at_med'] = (len(k), k.stay.mean())
    k = w[w.enroll_date.notna()]; B['enrolled'] = (len(k), k.stay.mean())
    oc = c.loc[c.spell.isin(nv.spell), 'cat']; B['never_notopen'] = int((oc == 'Not open').sum())
    # everyone who joined against everyone who did not, from sign-up day onward
    de = episodes(s.assign(), months + list(sched.values()) + list(actual.values), [14])
    cut = (de.enroll_date - de.hire_date).dt.days; mid = cut.notna() & (cut > de.a) & (cut < de.b)
    q1 = de[mid].copy(); q2 = q1.copy(); q1['b'] = cut[mid]; q1['ev'] = False; q2['a'] = cut[mid]; de = pd.concat([de[~mid], q1, q2], ignore_index=True)
    de['a'] = de.a.astype(int); de['b'] = de.b.astype(int); de['J'] = (de.enroll_date.notna() & (de.a >= (de.enroll_date - de.hire_date).dt.days)).astype(float)
    B['joiners'] = fit(de, {'J': de.J}, [covariates(de), dum(de.hire_site, 'H01'), dum(de.month, '2023-01')])['tab'].iloc[0]
    B['ngrad_all'] = int((h.enrollment_status == 'Graduated').sum())
    R['bridge'] = B
    # community table: first-year exit rate in the six months before any community opened
    lo_, hi_ = GO, pd.Timestamp('2023-06-30'); s_ = np.maximum(s.hire_date, lo_); e_ = np.minimum(np.minimum(s['last'], s.hire_date + pd.Timedelta(days=YEAR)), hi_)
    pt = (e_ - s_).dt.days.clip(lower=0).groupby(s.hire_site).sum() / 365.25; ev = (s.turn & s.sep_date.between(lo_, hi_) & (s.dur <= YEAR)).groupby(s.hire_site).sum()
    R['comm'] = pd.DataFrame({'name': tracker['Community'], 'group': pd.Series(GROUP), 'sched': pd.Series({k: sched[g] for k, g in GROUP.items()}), 'actual': actual,
                              'hires': c.groupby('hire_site').size(), 'joined': c[c.cat == 'Joined'].groupby('hire_site').size(), 'rate': 100 * ev / pt, 'ev': ev, 'pt': pt}).sort_index()
    log('bridge done')

    # ---------------- permutation test and community bootstrap of the headline
    order = np.array(sorted(GROUP)); gi = np.array([GROUP[x] for x in order]); si = np.searchsorted(order, d.hire_site.values)
    EX = np.column_stack([exposed(d, pd.Series(sched[g], index=d.index)).values for g in range(1, 7)])
    Xb = pd.concat(base, axis=1).values; a_, b_, e_ = d.a.values, d.b.values, d.ev.values; rng = np.random.default_rng(SEED); st0 = M['b'].copy(); st1 = st0.copy(); st1[0] = 0
    assert np.allclose(EX[np.arange(len(d)), gi[si] - 1], d.Z.values)
    perm = []
    for k in range(n_perm):
        gp = rng.permutation(gi); perm.append(cox(np.column_stack([EX[np.arange(len(d)), gp[si] - 1], Xb]), a_, b_, e_, start=st1)['b'][0])
        if k % 200 == 0: log(f'permutation {k}')
    perm = np.array(perm); R['perm'] = perm; R['perm_p'] = (1 + (np.abs(perm) >= abs(M['b'][0])).sum()) / (1 + n_perm)
    rows_by = [np.flatnonzero(si == k) for k in range(24)]; CV = cov.values; MO = mon.values; boot = []
    xs, xd, xt, xe = x.hire_site.values, x.dur.values, x.turn.values, ent.values
    EV = EN.values
    for k in range(n_boot):
        pick = rng.integers(0, 24, 24); ii = np.concatenate([rows_by[j] for j in pick]); lab = np.repeat(np.arange(24), [len(rows_by[j]) for j in pick])
        FE = np.zeros((len(ii), 23)); w_ = lab > 0; FE[np.flatnonzero(w_), lab[w_] - 1] = 1; z_ = d.Z.values[ii]
        ft = cox(np.column_stack([z_, CV[ii], FE, MO[ii]]), a_[ii], b_[ii], e_[ii])['b'][0]
        jj = np.concatenate([np.flatnonzero(xs == order[j]) for j in pick]); Sb = km(xd[jj], xt[jj], xe[jj])[0]
        boot.append((ft, Sb[14], Sb[YEAR]))
        if k % 200 == 0: log(f'bootstrap {k}')
    boot = np.array(boot); hb = np.exp(boot[:, 0]); gain = boot[:, 2] - boot[:, 1] * (boot[:, 2] / boot[:, 1]) ** (1 / hb)
    R['boot'] = dict(hr=np.percentile(hb, [2.5, 97.5]), gain=np.percentile(gain, [2.5, 97.5]), prevented=np.percentile(gain * N, [2.5, 97.5]), n=n_boot)
    R['n_perm'] = n_perm; log(f"permutation p={R['perm_p']:.4f}; bootstrap HR {R['boot']['hr']}")
    return R


# ================================================================== workbook
HEAD = PatternFill('solid', fgColor='1F3A4D'); BAND = PatternFill('solid', fgColor='E8EEF2'); KEY = PatternFill('solid', fgColor='FFF4CC')
THIN = Side(style='thin', color='BFC8CE')
PV = '[<0.001]"<0.001";0.000'       # p-values


def font(**k): return Font(name='Calibri', **{'size': 11, **k})


class Sheet:
    """Small helper: writes blocks, remembers where key numbers land so other sheets can link to them."""
    keys = {}

    def __init__(self, wb, title, heading, lead, widths):
        self.ws = wb.create_sheet(title); self.t = title; self.r = 1
        self.ws.sheet_view.showGridLines = False
        for i, w in enumerate(widths, 1): self.ws.column_dimensions[get_column_letter(i)].width = w
        self.w = widths
        self.ws.cell(1, 1, heading).font = font(bold=True, size=14, color='1F3A4D'); self.r = 2
        for x in ([lead] if isinstance(lead, str) else lead): self.note(x)
        self.r += 1
        self.ws.page_setup.orientation = 'landscape'; self.ws.page_setup.fitToWidth = 1; self.ws.page_setup.fitToHeight = 0; self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def note(self, text):
        n = len(self.w); self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=n)
        c = self.ws.cell(self.r, 1, text); c.font = font(); c.alignment = Alignment(wrap_text=True, vertical='top')
        self.ws.row_dimensions[self.r].height = 15 * (1 + int(len(text) * 1.08 // sum(self.w))); self.r += 1

    def sub(self, text):
        self.r += 1; self.ws.cell(self.r, 1, text).font = font(bold=True, size=12, color='1F3A4D'); self.r += 1

    def head(self, cols):
        for i, x in enumerate(cols, 1):
            c = self.ws.cell(self.r, i, x); c.font = font(bold=True, color='FFFFFF'); c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if i == 1 else 'center')
        need = max(1 + int(len(str(x)) * 1.2 // self.w[i]) for i, x in enumerate(cols)); self.ws.row_dimensions[self.r].height = 16 * need + 2; self.r += 1

    def row(self, vals, fmts=None, keys=None, bold=False, hl=False):
        tall = 1
        for i, v in enumerate(vals, 1):
            if isinstance(v, (np.floating, np.integer)): v = v.item()
            if isinstance(v, pd.Timestamp): v = v.to_pydatetime()
            if isinstance(v, float) and np.isnan(v): v = 'n/a'
            c = self.ws.cell(self.r, i, v); c.border = Border(bottom=THIN); c.font = font(bold=bold)
            isnum = not isinstance(v, str) or v.startswith('=') or v == 'n/a'
            c.alignment = Alignment(wrap_text=True, vertical='top', horizontal='right' if isnum and i > 1 else 'left', indent=1 if i > 1 and not isnum else 0)
            if hl: c.fill = KEY
            f = fmts[i - 1] if isinstance(fmts, (list, tuple)) else fmts
            if f and isnum: c.number_format = f
            if keys and i <= len(keys) and keys[i - 1]: Sheet.keys[keys[i - 1]] = (self.t, f'{get_column_letter(i)}{self.r}', f)
            if isinstance(v, str) and not v.startswith('='): tall = max(tall, 1 + int(len(v) * 1.1 // self.w[i - 1]))
        if tall > 1: self.ws.row_dimensions[self.r].height = 15 * tall
        self.r += 1


def ref(k): t, a, _ = Sheet.keys[k]; return f"'{t}'!{a}"


def write_workbook(R, path):
    wb = Workbook(); wb.properties.creator = ''; wb.remove(wb.active); Sheet.keys = {}
    P, I, H3, D1, DT = '0.0%', '#,##0', '0.000', '0.0', 'yyyy-mm-dd'
    memo = Sheet(wb, 'Memo numbers', 'Where each memo number comes from', 'The value column links to the source cell, so it changes if the source changes. The memo rounds.', [20, 62, 14, 28, 9, 44])
    T, B, sh, M = R['trans'], R['bridge'], R['shift'], R['main']

    # ---- profile
    s = Sheet(wb, 'Profile', 'Who was hired, who joined, who did not', [
        'Every direct-care hire from 1/1/2023 to 9/30/2026, one row per hire (a rehire counts again). Descriptive only: the gap between joiners and non-joiners is not the effect of FYT.',
        'Joined = in the enrollment log. Did not join = FYT was open and the person was employed on or after day 15 inside the sign-up window, and did not enroll. Left before day 15 = gone before anyone can sign up. Still in window = not enrolled yet, within 120 days of hire on 9/30/2026. Not open = FYT was not open at the community during the person\'s first 120 days.'], [50, 13, 13, 13, 13, 13, 13])
    cols = ['All', 'Joined', 'Did not join', 'Left before day 15', 'Still in window', 'Not open']; s.head([''] + ['All hires'] + cols[1:])

… (the rest is in the original file)
```

## FYT\_results\_workbook.xlsx

[Open the file](output/FYT_results_workbook.xlsx) · Excel workbook, 107 KB

**Sheet: Memo numbers**

| Where each memo number comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| The value column links to the source cell, so it changes if the source changes. The memo rounds. |   |   |   |   |   |
| As written in the memo | What it is | Value | Sheet | Cell | Note |
| Answers |   |   |   |   |   |
| 15% | Lower rate of leaving with FYT open | -0.1476 | Headline model | B7 | Shown as a change, so negative |
| 3% | low end of range | -0.0297 | Headline model | C7 |   |
| 25% | high end of range | -0.2511 | Headline model | D7 |   |
| four in ten | Take-up among those who could join | 0.5705 | Profile | D35 | 57% join, so 43% do not |
| 61 of 100 | Still here at 12 months with FYT | 0.6141 | 12 months and people | B8 | Observed, year to 9/30/2026 |
| about 57 | Still here at 12 months without FYT | 0.5683 | 12 months and people | B9 | Worked back from the hazard ratio |
| about 1,430 | New hires a year, 23 communities | 1433 | 12 months and people | B11 |   |
| roughly 65 | Departures prevented a year | 65.672 | 12 months and people | B12 | Rounded to the nearest 5 |
| about 10 | low end of range | 11.9665 | 12 months and people | C12 |   |
| about 120 | high end of range | 122.774 | 12 months and people | D12 |   |
| 14 points | Rise in retention, 2023 to 2025 hires | 0.1428 | Retention by hire year | B32 |   |
| about 3 | of which FYT | 0.0294 | Retention by hire year | B33 | From the model |
| Retention by hire year |   |   |   |   |   |
| 42% | 2022 hires, 12-month retention | 0.4209 | Retention by hire year | D6 | Estimate, counted from 1/1/2023 |
| 35 | low end of range | 0.3528 | Retention by hire year | E6 |   |
| 48 | high end of range | 0.4756 | Retention by hire year | F6 |   |
| 70% | 2022 on slide 3 | 0.7021 | Retention by hire year | C6 |   |
| 45% | 2023 hires, 12-month retention | 0.4479 | Retention by hire year | D7 |   |
| 42 | low end of range | 0.4228 | Retention by hire year | E7 |   |
| 47 | high end of range | 0.4727 | Retention by hire year | F7 |   |
| 45% | 2023 on slide 3 | 0.4479 | Retention by hire year | C7 |   |
| 54% | 2024 hires, 12-month retention | 0.5369 | Retention by hire year | D8 |   |
| 51 | low end of range | 0.5115 | Retention by hire year | E8 |   |
| 56 | high end of range | 0.5617 | Retention by hire year | F8 |   |
| 54% | 2024 on slide 3 | 0.5378 | Retention by hire year | C8 |   |
| 59% | 2025 hires, 12-month retention | 0.5907 | Retention by hire year | D9 |   |
| 56 | low end of range | 0.5645 | Retention by hire year | E9 |   |
| 62 | high end of range | 0.6158 | Retention by hire year | F9 |   |
| 59% | 2025 on slide 3 | 0.5896 | Retention by hire year | C9 | January to September hires |
| Who was hired, who joined, who left |   |   |   |   |   |
| 5,575 | Hires: all | 5575 | Profile | B6 |   |
| 1,790 | Hires: joined | 1790 | Profile | C6 |   |
| 1,239 | Hires: could join, did not | 1239 | Profile | D6 |   |
| 2,175 | Hires: FYT not open to them | 2175 | Profile | G6 |   |
| 35 | Average age at hire: all | 34.5957 | Profile | B7 |   |
| 35 | Average age at hire: joined | 34.9011 | Profile | C7 |   |
| 35 | Average age at hire: could join, did not | 34.7603 | Profile | D7 |   |
| 34 | Average age at hire: FYT not open to them | 34.2694 | Profile | G7 |   |
| 42% | Prior care experience: all | 0.4247 | Profile | B9 |   |
| 46% | Prior care experience: joined | 0.4594 | Profile | C9 |   |
| 39% | Prior care experience: could join, did not | 0.3881 | Profile | D9 |   |
| 42% | Prior care experience: FYT not open to them | 0.423 | Profile | G9 |   |
| 53% | Evening or night: all | 0.5291 | Profile | B18 |   |
| 53% | Evening or night: joined | 0.5307 | Profile | C18 |   |
| 53% | Evening or night: could join, did not | 0.5319 | Profile | D18 |   |
| 52% | Evening or night: FYT not open to them | 0.5209 | Profile | G18 |   |
| 42% | 40 hours a week: all | 0.416 | Profile | B19 |   |
| 43% | 40 hours a week: joined | 0.4279 | Profile | C19 |   |
| 38% | 40 hours a week: could join, did not | 0.3785 | Profile | D19 |   |
| 42% | 40 hours a week: FYT not open to them | 0.4202 | Profile | G19 |   |
| 298 | Left in days 0 to 14: all | 298 | When they left | B5 |   |
| 0 | Left in days 0 to 14: joined | 0 | When they left | C5 |   |
| 0 | Left in days 0 to 14: could join, did not | 0 | When they left | D5 |   |
| 162 | Left in days 0 to 14: FYT not open to them | 162 | When they left | G5 |   |
| 1,098 | Left in days 15 to 90: all | 1098 | When they left | B13 |   |
| 121 | Left in days 15 to 90: joined | 121 | When they left | C13 |   |

… (88 more rows in the original file)

**Sheet: Profile**

| Who was hired, who joined, who did not |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every direct-care hire from 1/1/2023 to 9/30/2026, one row per hire (a rehire counts again). Descriptive only: the gap between joiners and non-joiners is not the effect of FYT. |   |   |   |   |   |   |
| Joined = in the enrollment log. Did not join = FYT was open and the person was employed on or after day 15 inside the sign-up window, and did not enroll. Left before day 15 = gone before anyone can sign up. Still in window = not enrolled yet, within 120 days of hire on 9/30/2026. Not open = FYT was … |   |   |   |   |   |   |
|   | All hires | Joined | Did not join | Left before day 15 | Still in window | Not open |
| Hires | 5575 | 1790 | 1239 | 136 | 235 | 2175 |
| Mean age at hire | 34.5957 | 34.9011 | 34.7603 | 33.5074 | 35.0511 | 34.2694 |
| Under 25 | 0.2115 | 0.1961 | 0.2042 | 0.2353 | 0.1915 | 0.229 |
| Prior care experience (of those known) | 0.4247 | 0.4594 | 0.3881 | 0.3485 | 0.4113 | 0.423 |
| Women | 0.7989 | 0.8045 | 0.795 | 0.7647 | 0.8043 | 0.7982 |
| Nursing assistant | 0.454 | 0.4285 | 0.4221 | 0.4559 | 0.4979 | 0.4883 |
| Resident assistant | 0.2823 | 0.3045 | 0.2978 | 0.3162 | 0.2255 | 0.2593 |
| Dietary/universal aide | 0.1507 | 0.1486 | 0.1614 | 0.125 | 0.1574 | 0.1471 |
| Trained medication aide | 0.113 | 0.1184 | 0.1186 | 0.1029 | 0.1191 | 0.1053 |
| Day shift | 0.4709 | 0.4693 | 0.4681 | 0.4265 | 0.4468 | 0.4791 |
| Evening shift | 0.3496 | 0.3592 | 0.3495 | 0.3088 | 0.3872 | 0.3402 |
| Night shift | 0.1796 | 0.1715 | 0.1824 | 0.2647 | 0.166 | 0.1807 |
| Evening or night shift | 0.5291 | 0.5307 | 0.5319 | 0.5735 | 0.5532 | 0.5209 |
| 40 hours a week at hire | 0.416 | 0.4279 | 0.3785 | 0.3824 | 0.5021 | 0.4202 |
| Mean weekly hours at hire | 31.2481 | 31.495 | 30.5408 | 30.9412 | 33.0894 | 31.268 |
| Mean pay at hire, pre-July-2024 dollars | 19.5437 | 19.833 | 19.6754 | 19.846 | 20.3649 | 19.123 |
| Hired by employee referral | 0.2257 | 0.2151 | 0.2437 | 0.1838 | 0.2468 | 0.2244 |
| Returned the day-90 pulse (of those employed at day 90) | 0.6048 | 0.6112 | 0.5946 | n/a | 0.3023 | 0.6131 |
| Mean day-90 pulse score | 3.6896 | 3.932 | 3.4091 | n/a | 3.2788 | 3.5982 |
| Left by 9/30/2026 (V and I codes) | 3030 | 564 | 735 | 136 | 0 | 1595 |
| of which voluntary | 2290 | 428 | 548 | 96 | 0 | 1218 |
| of which involuntary | 740 | 136 | 187 | 40 | 0 | 377 |
| Ended by sale of community or death (not turnover) | 50 | 17 | 9 | 0 | 0 | 24 |
| Still employed 9/30/2026 | 2495 | 1209 | 495 | 0 | 235 | 556 |
| Left within 12 months of hire | 2365 | 376 | 629 | 136 | 0 | 1224 |
| Still employed at 12 months (Kaplan-Meier) | 0.5346 | 0.742 | 0.4673 | n/a | n/a | 0.4362 |
| Take-up, among people employed at day 15 with FYT open and whose 120-day window has closed |   |   |   |   |   |   |
| Shift at hire | Joined | Could join | Share |   |   |   |
| All | 1595 | 2796 | 0.5705 |   |   |   |
| Day | 756 | 1314 | 0.5753 |   |   |   |
| Evening | 572 | 993 | 0.576 |   |   |   |
| Night | 267 | 489 | 0.546 |   |   |   |
| Why people left (hires since 1/1/2023, all exits to 9/30/2026) |   |   |   |   |   |   |
| Code | Exits |   |   |   |   |   |
| I1 Discharged, attendance | 475 |   |   |   |   |   |
| I2 Discharged, performance or conduct | 190 |   |   |   |   |   |
| I3 Discharged, background check or credential | 75 |   |   |   |   |   |
| V1 Resigned with notice | 1097 |   |   |   |   |   |
| V2 Resigned without notice or job abandonment | 889 |   |   |   |   |   |
| V3 Moving away or returning to school | 276 |   |   |   |   |   |
| V4 Retired | 28 |   |   |   |   |   |

**Sheet: When they left**

| When people left |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same hires and columns as the Profile sheet. Counts of V and I separations by days since hire. |   |   |   |   |   |   |
| Days since hire | All hires | Joined | Did not join | Left before day 15 | Still in window | Not open |
| Days 0 to 14 | 298 | 0 | 0 | 136 | 0 | 162 |
| Days 15 to 30 | 353 | 3 | 161 | 0 | 0 | 189 |
| Days 31 to 90 | 745 | 118 | 224 | 0 | 0 | 403 |
| Days 91 to 180 | 545 | 125 | 149 | 0 | 0 | 271 |
| Days 181 to 364 | 424 | 130 | 95 | 0 | 0 | 199 |
| 12 months or later | 665 | 188 | 106 | 0 | 0 | 371 |
| Total | 3030 | 564 | 735 | 136 | 0 | 1595 |
| Left within 12 months | 2365 | 376 | 629 | 136 | 0 | 1224 |
| Left in days 15 to 90 | 1098 | 121 | 385 | 0 | 0 | 592 |
| Share of those gone by day 90 | 0.5903 |   |   |   |   |   |
| Share of all hires still employed (Kaplan-Meier) |   |   |   |   |   |   |
| Day | Still employed | Standard error | Followed to this day |   |   |   |
| Day 14 | 0.9464 | 0.003 | 5262 |   |   |   |
| Day 30 | 0.8823 | 0.0043 | 4858 |   |   |   |
| Day 90 | 0.7426 | 0.0059 | 3861 |   |   |   |
| Day 180 | 0.6333 | 0.0067 | 3011 |   |   |   |
| Day 365 | 0.5346 | 0.0071 | 2121 |   |   |   |

**Sheet: Retention by hire year**

| 12-month retention by hire year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Share still employed 12 months after hire, Kaplan-Meier. V and I codes count as leaving. People whose community was sold, who died, or who had not reached 12 months by 9/30/2026 are counted up to that day. |   |   |   |   |   |   |   |   |
| The extract has no one who left before 1/1/2023. A 2022 hire is in the file only if he or she lasted into 2023. The slides' 70% for 2022 is therefore retention among survivors. The corrected 2022 figure counts each 2022 hire only from 1/1/2023 on (delayed entry). |   |   |   |   |   |   |   |   |
| Hire year | Hires in extract | Slide 3 figure, rebuilt | 12-month retention | Low (95%) | High (95%) | Reached 12 months by 9/30/2026 | Observed at day 14 | Observed at day 30 |
| 2022 (estimate, thin data) | 819 | 0.7021 | 0.4209 | 0.3528 | 0.4756 | 819 | 57 | 93 |
| 2023 | 1527 | 0.4479 | 0.4479 | 0.4228 | 0.4727 | 1527 | 1434 | 1316 |
| 2024 | 1521 | 0.5378 | 0.5369 | 0.5115 | 0.5617 | 1521 | 1446 | 1334 |
| 2025 | 1474 | 0.5896 | 0.5907 | 0.5645 | 0.6158 | 1094 | 1409 | 1323 |
| 2022 range: percentile bootstrap over hires. Other years: log-log interval. The 2022 figure leans on a few dozen late-2022 hires for the first weeks, and every exit behind it happened in 2023, so it cannot show whether 2022 was better or worse than 2023. Slide 3 uses January to September hires for … |   |   |   |   |   |   |   |   |
| The tell-tale: 2022 hires by month, as they appear in the extract |   |   |   |   |   |   |   |   |
| Month hired | In extract | Still employed at 12 months |   |   |   |   |   |   |
| Jan 2022 | 49 | 0.9796 |   |   |   |   |   |   |
| Feb 2022 | 49 | 0.9592 |   |   |   |   |   |   |
| Mar 2022 | 53 | 0.9057 |   |   |   |   |   |   |
| Apr 2022 | 56 | 0.8036 |   |   |   |   |   |   |
| May 2022 | 60 | 0.8167 |   |   |   |   |   |   |
| Jun 2022 | 63 | 0.7937 |   |   |   |   |   |   |
| Jul 2022 | 58 | 0.7586 |   |   |   |   |   |   |
| Aug 2022 | 79 | 0.6835 |   |   |   |   |   |   |
| Sep 2022 | 77 | 0.6623 |   |   |   |   |   |   |
| Oct 2022 | 89 | 0.5393 |   |   |   |   |   |   |
| Nov 2022 | 83 | 0.5783 |   |   |   |   |   |   |
| Dec 2022 | 103 | 0.4272 |   |   |   |   |   |   |
| How much of the rise is FYT? |   |   |   |   |   |   |   |   |
| Hire year | Retention before FYT opened (observed) | Low (95%) | High (95%) | Followed to 12 months | Model: no FYT | Model: FYT as scheduled | FYT contribution |   |
| 2023 | 0.4324 | 0.4051 | 0.4593 | 539 | 0.4342 | 0.4418 | 0.0075 |   |
| 2024 | 0.5196 | 0.4842 | 0.5538 | 374 | 0.514 | 0.5365 | 0.0226 |   |
| 2025 | 0.549 | 0.4847 | 0.6087 | 111 | 0.5581 | 0.595 | 0.037 |   |
| 2023 to 2025, total rise | 0.1428 |   |   |   |   |   |   |   |
| of which FYT | 0.0294 |   |   |   |   |   |   |   |
| Observed column: hires followed only while FYT was not scheduled to be open to them, so it shows the trend without the program. |   |   |   |   |   |   |   |   |

**Sheet: Headline model**

| Effect of FYT on first-year turnover |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cox regression of time to leaving within 12 months of hire. FYT counts as open on the LOTTERY schedule, not on who enrolled and not on actual start dates. A person is exposed from day 15 of employment if no more than 120 days in when FYT opened. |   |   |   |   |   |   |
| Hires at communities already open are compared with hires in the same calendar month at communities still waiting, after removing each community's usual level. A hazard ratio of 0.85 means leaving at a 15% lower rate. Standard errors are clustered on 24 communities, t with 23 degrees of freedom. |   |   |   |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) | p | Log hazard ratio | Standard error |
| FYT open (lottery schedule) | 0.8524 | 0.7489 | 0.9703 | 0.0179 | -0.1597 | 0.0626 |
| Change in rate of leaving | -0.1476 | -0.0297 | -0.2511 |   |   |   |
| In that row the low and high columns run from the smallest to the largest reduction. |   |   |   |   |   |   |
| Size of the model |   |   |   |   |   |   |
| Hires (2022 hires join the clock on 1/1/2023) | 6394 |   |   |   |   |   |
| Departures within 12 months | 2615 |   |   |   |   |   |
| Communities | 24 |   |   |   |   |   |
| Uncertainty by other routes |   |   |   |   |   |   |
|   | Value | Low | High |   |   |   |
| Lottery reshuffled 1,999 times: share with an effect at least this large | 0.0425 |   |   |   |   |   |
| Hazard ratio, resampling whole communities (999 draws) | 0.8524 | 0.7596 | 0.9746 |   |   |   |
| Controls (all measured at hire) |   |   |   |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) | p | Log hazard ratio | Standard error |
| Job: Nursing assistant | 1.2776 | 1.0273 | 1.5889 | 0.0293 | 0.245 | 0.1054 |
| Job: Resident assistant | 1.2467 | 1.0096 | 1.5395 | 0.0412 | 0.2205 | 0.102 |
| Job: Trained medication aide | 1.4006 | 0.9332 | 2.102 | 0.0995 | 0.3369 | 0.1963 |
| Shift: Evening | 1.2113 | 1.0865 | 1.3504 | 0.0013 | 0.1917 | 0.0526 |
| Shift: Night | 1.3604 | 1.1628 | 1.5915 | 0.0005 | 0.3077 | 0.0759 |
| Weekly hours at hire: 16 | 1.3364 | 1.1866 | 1.5052 | 0 | 0.29 | 0.0575 |
| Weekly hours at hire: 24 | 1.215 | 1.099 | 1.3431 | 0.0005 | 0.1947 | 0.0485 |
| Weekly hours at hire: 32 | 1.2317 | 1.0953 | 1.3851 | 0.0013 | 0.2084 | 0.0567 |
| Age at hire (per 10 years) | 0.8477 | 0.8093 | 0.8878 | 0 | -0.1653 | 0.0224 |
| Age squared | 0.9948 | 0.9655 | 1.025 | 0.7221 | -0.0052 | 0.0145 |
| Pay at hire (per \$1, general increase removed) | 0.9132 | 0.8072 | 1.0332 | 0.1418 | -0.0908 | 0.0597 |
| Prior care experience: Unknown | 1.0557 | 0.8566 | 1.3012 | 0.5966 | 0.0542 | 0.1011 |
| Prior care experience: Y | 0.7158 | 0.6255 | 0.8192 | 0 | -0.3343 | 0.0652 |
| Community effects (reference H01) |   |   |   |   |   |   |
| No ranges: clustering by community does not give usable standard errors for the community terms themselves. |   |   |   |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) | p | Log hazard ratio | Standard error |
| Community: H02 | 0.9033 |   |   |   | -0.1017 |   |
| Community: H03 | 0.7405 |   |   |   | -0.3005 |   |
| Community: H04 | 1.2911 |   |   |   | 0.2555 |   |
| Community: H05 | 0.6663 |   |   |   | -0.4061 |   |
| Community: H06 | 0.7448 |   |   |   | -0.2946 |   |
| Community: H07 | 0.8996 |   |   |   | -0.1059 |   |
| Community: H08 | 0.6287 |   |   |   | -0.4641 |   |
| Community: H09 | 0.9363 |   |   |   | -0.0658 |   |
| Community: H10 | 0.986 |   |   |   | -0.0141 |   |
| Community: H11 | 0.9664 |   |   |   | -0.0341 |   |
| Community: H12 | 1.0607 |   |   |   | 0.0589 |   |
| Community: H13 | 0.8807 |   |   |   | -0.1271 |   |
| Community: H14 | 0.7951 |   |   |   | -0.2293 |   |
| Community: H15 | 1.2528 |   |   |   | 0.2254 |   |
| Community: H16 | 0.7776 |   |   |   | -0.2516 |   |
| Community: H17 | 0.5873 |   |   |   | -0.5322 |   |
| Community: H18 | 0.8746 |   |   |   | -0.134 |   |
| Community: H19 | 1.0484 |   |   |   | 0.0473 |   |
| Community: H20 | 1.3893 |   |   |   | 0.3288 |   |
| Community: H21 | 0.7081 |   |   |   | -0.3452 |   |
| Community: H22 | 0.738 |   |   |   | -0.3038 |   |
| Community: H23 | 0.7074 |   |   |   | -0.3462 |   |
| Community: H24 | 0.9133 |   |   |   | -0.0907 |   |
| Calendar month effects (reference January 2023) |   |   |   |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) | p | Log hazard ratio | Standard error |
| Month: 2023-02 | 1.0833 | 0.7163 | 1.6384 | 0.6926 | 0.0801 | 0.2 |
| Month: 2023-03 | 0.9281 | 0.6332 | 1.3603 | 0.69 | -0.0747 | 0.1848 |

… (43 more rows in the original file)

**Sheet: 12 months and people**

| What the headline means at 12 months and in departures |   |   |   |
|---|---|---|---|
| Starts from what is observed now, with FYT running, and works back to what retention would be without it. Change a yellow cell and the rest follows. |   |   |   |
| Method: retention without FYT = S14 x (S365 / S14) ^ (1 / hazard ratio). The first 14 days are left alone because no one can have joined. |   |   |   |
|   | Estimate | Low effect | High effect |
| Hazard ratio | 0.8524 | 0.9703 | 0.7489 |
| Still employed at day 14, FYT communities, 10/1/2025 to 9/30/2026 | 0.9612 | 0.9612 | 0.9612 |
| Still employed at 12 months with FYT, same period | 0.6141 | 0.6141 | 0.6141 |
| Still employed at 12 months without FYT | 0.5683 | 0.6058 | 0.5284 |
| Gain in 12-month retention | 0.0458 | 0.0084 | 0.0857 |
| New direct-care hires a year, the 23 communities now running FYT (10/1/2025 to 9/30/2026) | 1433 | 1433 | 1433 |
| Departures prevented a year (within 12 months of hire) | 65.672 | 11.9665 | 122.774 |
| New hires per departure prevented | 21.8206 | 119.751 | 11.6718 |
| Cost per departure prevented, if the grant is \$1.2 million over three years |   |   |   |
|   | Estimate | Low effect | High effect |
| Grant dollars a year | 400000 | 400000 | 400000 |
| Grant dollars per departure prevented | 6090.88 | 33426.7 | 3258.02 |
| Grant dollars only. Uses the amount in the foundation's email of 11/5/2026. Company costs are not in these files. |   |   |   |
| Checks on that arithmetic |   |   |   |
|   | Estimate | Low | High |
| Gain in retention, resampling whole communities (999 draws, all steps) | 0.0458 | 0.0071 | 0.079 |
| Departures prevented, same | 65.672 | 10.2359 | 113.15 |
| Gain in retention, predicted person by person from the Cox model for the same hires | 0.0431 |   |   |
| Departures prevented, same | 61.7221 |   |   |
| Gain in retention, plain linear comparison of hires at open and waiting communities (n = 3,590) | 0.0605 | 0.0165 | 0.1044 |
| Hires in the two earlier years, same 23 communities (to 9/30/2024, to 9/30/2025) | 1514 | 1413 |   |
| Departures prevented so far, July 2023 to 9/30/2026 |   |   |   |
|   | Estimate | Low effect | High effect |
| This analysis: first-year departures prevented to date, all hires with FYT open to them | 131.742 | 25.636 | 230.759 |
| Slide 5: 753 graduates x 43.6 points | 328.308 |   |   |
| "Prevented" means the person was still employed 12 months after hire (or on 9/30/2026 if sooner) and would not have been. Some of them leave later. Sauk Rapids Commons (H20) was sold on 6/30/2025, so 23 communities run FYT, not 24. |   |   |   |

**Sheet: Shift**

| Does FYT work better on evenings and nights? |   |   |   |   |
|---|---|---|---|---|
| The question is whether the two effects differ, so the test is on the difference. One group passing a significance test and the other missing it is not evidence that they differ. |   |   |   |   |
| FYT effect by shift at hire (one model, all controls) | Hazard ratio | Low (95%) | High (95%) | p |
| Day | 0.9067 | 0.7696 | 1.0683 | 0.2292 |
| Evening and night together | 0.8124 | 0.687 | 0.9607 | 0.0174 |
| Evening | 0.7565 | 0.6285 | 0.9106 | 0.0049 |
| Night | 0.9258 | 0.7668 | 1.1178 | 0.406 |
| Is the difference real? |   |   |   |   |
| Ratio of effects (1.00 = same effect) | Ratio | Low (95%) | High (95%) | p |
| Evening/night against day | 0.8959 | 0.7255 | 1.1065 | 0.2927 |
| Same, every control allowed to differ by shift | 0.7819 | 0.5541 | 1.1035 | 0.1532 |
| Same, actual start dates | 0.9187 | 0.7319 | 1.1531 | 0.4481 |
| Evening against day | 0.8339 | 0.67 | 1.0379 | 0.0995 |
| Night against day | 1.0205 | 0.8027 | 1.2975 | 0.8625 |
| All three shifts equal (joint test) |   |   |   | 0.0472 |
| The joint test is borderline, and the reason is evenings alone. Nights look like days. That pattern was not predicted by anyone, it rests on 24 communities, and it does not support an evening-and-night program. It is worth a look once more hires reach 12 months. |   |   |   |   |
| Separate regression for each group, as on slide 4 |   |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) | p |
| Evening and night, actual start dates | 0.7315 | 0.6048 | 0.8847 | 0.0025 |
| Day, actual start dates | 0.8673 | 0.6667 | 1.1282 | 0.2742 |
| Evening and night, lottery schedule | 0.7734 | 0.6395 | 0.9355 | 0.0103 |
| Day, lottery schedule | 0.9891 | 0.7751 | 1.2623 | 0.9269 |
| Slide 4 reports 31% and 16%. The slides do not give the model, and I could not match both figures exactly. Of the versions tried, actual start dates with community and month controls came closest. |   |   |   |   |
| What an evening-and-night-only grant would leave out |   |   |   |   |
|   | Day | Evening | Night | All |
| New hires, 10/1/2025 to 9/30/2026 | 657 | 507 | 269 | 1433 |
| Share of hires | 0.4585 | 0.3538 | 0.1877 | 1 |
| 12-month retention with FYT | 0.6399 | 0.607 | 0.5607 |   |
| Still employed at day 14 | 0.9658 | 0.9616 | 0.9492 |   |
| Departures prevented a year if the effect is the same on every shift | 28.9113 | 23.5561 | 13.1383 | 65.6057 |
| Departures prevented a year using each shift's own estimate | 17.4274 | 42.3533 | 6.2343 | 66.015 |
| Turnover by shift, whether or not FYT is open |   |   |   |   |
| Against day shift | Hazard ratio | Low (95%) | High (95%) | p |
| Shift: Evening | 1.2113 | 1.0865 | 1.3504 | 0.0013 |
| Shift: Night | 1.3604 | 1.1628 | 1.5915 | 0.0005 |
| Evening and night hires leave faster than day hires in general. That is a separate fact from whether FYT helps them more. |   |   |   |   |

**Sheet: Checks**

| Checks on the headline |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each row reruns the headline model with one thing changed. |   |   |   |   |   |   |   |   |
| Group | Version | Hazard ratio | Low (95%) | High (95%) | p | Departures | Hires | Note |
| Headline | Lottery schedule, all controls | 0.8524 | 0.7489 | 0.9703 | 0.0179 | 2615 | 6394 | The memo estimate |
| Start dates | Communities drawn and run on schedule only (drop H03 and H12) | 0.8179 | 0.721 | 0.9278 | 0.0033 | 2346 | 5755 | 22 communities |
| Start dates | Actual start dates, all 24 | 0.7835 | 0.6767 | 0.9072 | 0.0022 | 2615 | 6394 | Not used: H03 was moved up because exits were high and H12 slipped because it had no ED |
| Controls | No personal controls | 0.86 | 0.7534 | 0.9817 | 0.0273 | 2615 | 6394 |   |
| Controls | Add gender and hire source | 0.8529 | 0.7499 | 0.97 | 0.0176 | 2615 | 6394 |   |
| Controls | No community effects (lottery comparison across communities only) | 0.8373 | 0.7078 | 0.9905 | 0.0392 | 2615 | 6394 |   |
| Controls | No calendar-month control | 0.7562 | 0.6675 | 0.8566 | 0.0001 | 2615 | 6394 | Wrong on purpose: credits FYT with the improvement seen everywhere |
| Sample | Hires from 1/1/2023 only | 0.8366 | 0.7357 | 0.9512 | 0.0086 | 2371 | 5575 | Drops the 2022 hires altogether |
| Sample | Follow-up stops 12/31/2025 | 0.8418 | 0.7371 | 0.9614 | 0.0134 | 2204 | 5341 | While some communities were still waiting |
| Sample | Drop Sauk Rapids (H20) | 0.8577 | 0.7493 | 0.9818 | 0.0278 | 2522 | 6238 |   |
| Sample | Drop people who changed community | 0.8539 | 0.7549 | 0.9658 | 0.0142 | 2579 | 6183 |   |
| Sample | First spells only (no rehires) | 0.8563 | 0.7535 | 0.9732 | 0.0197 | 2549 | 6194 |   |
| Model form | Exposure counted from day of hire | 0.8661 | 0.7673 | 0.9777 | 0.0221 | 2615 | 6394 | Includes 2 weeks when no one can have joined |
| Model form | Separate baseline by job title | 0.8541 | 0.7495 | 0.9733 | 0.0201 | 2615 | 6394 |   |
| Model form | Each wave against communities not yet open (stacked) | 0.859 | 0.7584 | 0.9729 | 0.0189 | 4465 | 4720 | Waves 1 to 5, one year either side. Avoids comparing with already-open communities; some hires appear in more than one wave |
| Should show nothing | Days 0 to 14, before anyone can join | 0.9913 | 0.8082 | 1.216 | 0.9306 | 2615 | 6394 |   |
| Should show nothing | Six months before scheduled opening | 0.9597 | 0.8468 | 1.0876 | 0.503 | 2615 | 6394 |   |
| Should show nothing | First-year staff too long-serving to join (over 120 days at opening) | 1.1055 | 0.8562 | 1.4272 | 0.4252 | 2615 | 6394 |   |
| Should show nothing | Staff past their first year who were never eligible | 1.1368 | 0.9305 | 1.3889 | 0.1984 | 2023 | 3425 |   |
| When it works | Days 15 to 90 | 0.8503 | 0.7405 | 0.9764 | 0.0235 | 2615 | 6394 |   |
| When it works | Days 91 to 180 | 0.7667 | 0.6156 | 0.9548 | 0.0198 | 2615 | 6394 |   |
| When it works | Days 181 to 365 | 0.9744 | 0.8032 | 1.1822 | 0.7842 | 2615 | 6394 | Mentoring sessions run about six months |
| When it works | First 6 months after opening | 0.7822 | 0.6814 | 0.8979 | 0.0012 | 2615 | 6394 |   |
| When it works | Months 7 to 12 after opening | 0.9496 | 0.796 | 1.1328 | 0.5501 | 2615 | 6394 |   |
| When it works | Second year on | 0.8429 | 0.7042 | 1.0089 | 0.0614 | 2615 | 6394 |   |
| Controls left out | Pulse respondents after day 90, WITHOUT pulse score | 0.7328 | 0.5269 | 1.0191 | 0.0634 | 584 | 2335 | Base for the next row |
| Controls left out | Pulse respondents after day 90, WITH pulse score | 0.7953 | 0.5638 | 1.1219 | 0.1818 | 584 | 2335 | Drops everyone who left before day 90 or did not answer |
| Controls left out | Current pay and hours instead of pay and hours at hire | 0.9319 | 0.8243 | 1.0535 | 0.2462 | 2615 | 6394 | Current pay is higher because someone stayed (step increases), so it answers the question with itself |
| Leave one community out |   |   |   |   |   |   |   |   |
| Dropped | Community | Hazard ratio | Low (95%) | High (95%) | p |   |   |   |
| H01 | Nokomis Shores | 0.8635 | 0.7548 | 0.9878 | 0.0339 |   |   |   |
| H02 | Minnehaha Commons | 0.8533 | 0.7442 | 0.9785 | 0.0251 |   |   |   |
| H03 | Victory Terrace | 0.832 | 0.7341 | 0.9429 | 0.0059 |   |   |   |
| H04 | Como Gardens | 0.8475 | 0.7411 | 0.9693 | 0.018 |   |   |   |
| H05 | Phalen Ridge | 0.88 | 0.7805 | 0.9923 | 0.038 |   |   |   |
| H06 | Summit Hill House | 0.8475 | 0.7417 | 0.9683 | 0.0173 |   |   |   |
| H07 | Bassett Creek Village | 0.8572 | 0.7495 | 0.9805 | 0.0265 |   |   |   |
| H08 | Wood Lake Residence | 0.8633 | 0.7555 | 0.9865 | 0.0323 |   |   |   |
| H09 | Nine Mile Place | 0.8474 | 0.7382 | 0.9727 | 0.0208 |   |   |   |
| H10 | Southtown Memory Care | 0.8534 | 0.7456 | 0.9767 | 0.0234 |   |   |   |
| H11 | Rice Creek Commons | 0.8573 | 0.7499 | 0.9801 | 0.0261 |   |   |   |
| H12 | Coon Rapids Riverside | 0.838 | 0.7356 | 0.9547 | 0.0101 |   |   |   |
| H13 | Elm Creek Terrace | 0.8747 | 0.7701 | 0.9936 | 0.0404 |   |   |   |
| H14 | Medicine Lake Manor | 0.8517 | 0.7446 | 0.9742 | 0.0214 |   |   |   |
| H15 | Kaposia Heights | 0.8462 | 0.7375 | 0.971 | 0.0196 |   |   |   |
| H16 | Black Dog Village | 0.8551 | 0.7453 | 0.981 | 0.0274 |   |   |   |
| H17 | Dakota Prairie Home | 0.8489 | 0.7438 | 0.9687 | 0.0173 |   |   |   |
| H18 | St. Croix Bluffs | 0.8488 | 0.7421 | 0.9708 | 0.019 |   |   |   |
| H19 | Cannon Valley Home | 0.8342 | 0.7352 | 0.9465 | 0.007 |   |   |   |
| H20 | Sauk Rapids Commons | 0.8577 | 0.7493 | 0.9818 | 0.0278 |   |   |   |
| H21 | Kandi Lakes Home | 0.854 | 0.7463 | 0.9772 | 0.0238 |   |   |   |
| H22 | Zumbro Terrace | 0.8575 | 0.7489 | 0.9818 | 0.0279 |   |   |   |
| H23 | Willow River Place | 0.8312 | 0.7349 | 0.9402 | 0.0051 |   |   |   |
| H24 | Chippewa Crossing | 0.8607 | 0.7519 | 0.9854 | 0.0313 |   |   |   |
| Smallest |   | 0.8312 |   |   |   |   |   |   |
| Largest |   | 0.88 |   |   |   |   |   |   |

**Sheet: Pulse score**

| Why the 90-day pulse score is not in the headline |   |   |   |
|---|---|---|---|
| The pulse is measured after FYT has started, only on people who are still here on day 90, and only if they answer. |   |   |   |
|   | Value | Low (95%) | High (95%) |
| Hires since 1/1/2023 | 5575 |   |   |
| With a pulse score | 2335 |   |   |
| Share of hires with a score | 0.4188 |   |   |
| Share answering, of those employed at day 90 | 0.6048 |   |   |
| First-year departures since 1/1/2023 | 2365 |   |   |
| of which before day 90, so never surveyed | 1387 |   |   |
| share | 0.5865 |   |   |
| Change in pulse score where FYT was open (1 to 5 scale) | 0.1326 | 0.054 | 0.2113 |
| Hazard ratio per point of pulse score, after day 90 | 0.6494 | 0.5709 | 0.7386 |
| FYT hazard ratio among pulse respondents, pulse NOT controlled | 0.7328 | 0.5269 | 1.0191 |
| FYT hazard ratio among the same people, pulse controlled | 0.7953 | 0.5638 | 1.1219 |
| Mean pulse, joined | 3.932 |   |   |
| Mean pulse, could have joined and did not | 3.4091 |   |   |
| FYT raises the score, and a higher score goes with staying. Controlling for it takes away part of what FYT does. The score is a good early outcome to show the panel, not a control. |   |   |   |

**Sheet: Bridge to the slides**

| From 44 points to the headline |   |   |   |
|---|---|---|---|
| Slide 2 rebuilt, then the same people compared on equal terms. Hires from 7/1/2023 to 9/30/2025, retention counted as on the slide. |   |   |   |
|   | People | Still here at 12 months |   |
| FYT graduates (slide 2) | 551 | 0.8784 |   |
| Never enrolled (slide 2) | 2418 | 0.4421 |   |
| Gap |   | 0.4363 |   |
| Reason 1. Graduates had to last about seven months to be counted |   |   |   |
|   | Value |   |   |
| Days from hire to graduation: fastest | 189 |   |   |
| Days from hire to graduation: median | 218 |   |   |
| Never enrolled: share gone before the fastest graduation day | 0.4748 |   |   |
| Never enrolled: people who left before day 15, when sign-up opens | 193 |   |   |
| Only people who reached the median graduation day | People | Still here at 12 months |   |
| FYT graduates | 550 | 0.88 |   |
| Never enrolled | 1231 | 0.8684 |   |
| Gap |   | 0.0116 |   |
| Finished the six months but did not graduate (under 10 sessions) | 218 | 0.9312 |   |
| People who missed the graduation bar stayed at least as well as graduates. What both groups share is lasting long enough to finish. |   |   |   |
| Reason 2. Joining is voluntary, and supervisors invite people they think will do well |   |   |   |
|   | Hazard ratio | Low (95%) | High (95%) |
| Everyone who joined, from the day they signed, against everyone who had not | 0.5428 | 0.4759 | 0.619 |
| FYT open against not yet open, everyone counted (headline) | 0.8524 | 0.7489 | 0.9703 |
| The first row mixes the program with who signs up. Only the second is protected by the lottery. It counts non-joiners too, so some of the gap between the rows is real benefit to joiners and some is selection. These data cannot split it cleanly. |   |   |   |
| Reason 3. Most of the comparison group never had the choice |   |   |   |
|   | People |   |   |
| Never enrolled | 2418 |   |   |
| FYT not open at their community in their first 120 days | 1532 |   |   |
| Share | 0.6336 |   |   |
| They were mostly hired earlier, when turnover was higher everywhere. |   |   |   |

**Sheet: Communities**

| Start dates: drawn and actual |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lottery order from memo COO-2023-041. Scheduled opening is the median actual start of the communities in that group that kept to the order. |   |   |   |   |   |   |   |   |   |
| Code | Community | Group drawn | Scheduled opening | Actual opening | On schedule? | Hires since 1/1/2023 | Joined | First-year exits per 100 person-years, Jan to Jun 2023 | Exits behind that rate |
| H01 | Nokomis Shores | 3 | 2024-07-11 | 2024-07-11 | Yes | 358 | 127 | 124.905 | 26 |
| H02 | Minnehaha Commons | 1 | 2023-07-10 | 2023-07-14 | Yes | 224 | 124 | 77.9994 | 11 |
| H03 | Victory Terrace | 5 | 2025-07-10 | 2023-07-10 | No: ran with group 1 | 289 | 139 | 159.672 | 32 |
| H04 | Como Gardens | 2 | 2024-01-15 | 2024-01-15 | Yes | 190 | 70 | 133.38 | 19 |
| H05 | Phalen Ridge | 6 | 2026-01-09 | 2026-01-15 | Yes | 322 | 47 | 61.1489 | 16 |
| H06 | Summit Hill House | 4 | 2025-01-08 | 2025-01-08 | Yes | 149 | 40 | 83.8604 | 11 |
| H07 | Bassett Creek Village | 2 | 2024-01-15 | 2024-01-15 | Yes | 225 | 101 | 95.8941 | 18 |
| H08 | Wood Lake Residence | 1 | 2023-07-10 | 2023-07-14 | Yes | 275 | 132 | 78.7776 | 17 |
| H09 | Nine Mile Place | 4 | 2025-01-08 | 2025-01-10 | Yes | 316 | 95 | 113.403 | 25 |
| H10 | Southtown Memory Care | 6 | 2026-01-09 | 2026-01-09 | Yes | 152 | 22 | 133.164 | 14 |
| H11 | Rice Creek Commons | 3 | 2024-07-11 | 2024-07-15 | Yes | 218 | 70 | 150.732 | 22 |
| H12 | Coon Rapids Riverside | 2 | 2024-01-15 | 2025-01-13 | No: ran with group 4 | 257 | 71 | 148.309 | 29 |
| H13 | Elm Creek Terrace | 5 | 2025-07-10 | 2025-07-10 | Yes | 243 | 55 | 68.4447 | 14 |
| H14 | Medicine Lake Manor | 4 | 2025-01-08 | 2025-01-08 | Yes | 252 | 72 | 134.569 | 26 |
| H15 | Kaposia Heights | 6 | 2026-01-09 | 2026-01-02 | Yes | 221 | 35 | 108.855 | 13 |
| H16 | Black Dog Village | 1 | 2023-07-10 | 2023-07-07 | Yes | 228 | 115 | 93.0065 | 14 |
| H17 | Dakota Prairie Home | 3 | 2024-07-11 | 2024-07-08 | Yes | 152 | 58 | 61.6846 | 8 |
| H18 | St. Croix Bluffs | 5 | 2025-07-10 | 2025-07-15 | Yes | 210 | 42 | 118.132 | 16 |
| H19 | Cannon Valley Home | 2 | 2024-01-15 | 2024-01-10 | Yes | 181 | 73 | 96.4908 | 15 |
| H20 | Sauk Rapids Commons | 4 | 2025-01-08 | 2025-01-03 | Yes | 140 | 19 | 270.034 | 23 |
| H21 | Kandi Lakes Home | 6 | 2026-01-09 | 2026-01-09 | Yes | 251 | 38 | 58.2536 | 9 |
| H22 | Zumbro Terrace | 1 | 2023-07-10 | 2023-07-10 | Yes | 264 | 131 | 62.8838 | 12 |
| H23 | Willow River Place | 3 | 2024-07-11 | 2024-07-11 | Yes | 215 | 65 | 64.3707 | 12 |
| H24 | Chippewa Crossing | 5 | 2025-07-10 | 2025-07-09 | Yes | 243 | 49 | 111.769 | 19 |
|   | All 24 |   |   |   |   | 5575 | 1790 | 104.449 | 421 |

**Sheet: Decisions and data**

| Judgment calls and data checks |   |   |
|---|---|---|
| Calls made without a chance to ask. |   |   |
| Question | What was done | Why |
| Who counts as treated | Everyone hired where FYT was open, whether or not they joined | Joining is voluntary. Comparing communities keeps the lottery's fairness |
| Victory Terrace (H03) and Coon Rapids (H12) | Kept in the group they were drawn in (5 and 2), not the one they ran in (1 and 4) | H03 moved up because exits were high; high rates tend to fall anyway. H12 waited because it had no ED. Both reasons are tied to turnover |
| 2022 hires | Counted only from 1/1/2023 | Anyone who left earlier is missing from the extract |
| Sauk Rapids (H20) | Kept. The 66 people moved to the new owner stop being followed on 6/30/2025 and are not turnover. Left out of the annual departures figure | Data dictionary: N codes are not turnover. The community is gone |
| Pay | Pay at hire, with the 7/1/2024 general increase removed for later hires | Current pay includes step increases earned by staying |
| Hours | Hours at hire | Current hours reflect who stayed |
| Pulse score | Reported on its own sheet, left out of the headline | See Pulse score sheet |
| Rehires | Each spell is a separate hire | The program manual lets rehires join on the same terms |
| Transfers | Analysed under the community at hire | Later moves could be a result of the program |
| Blank care experience | Own category | Application not on file |
| Still employed at 12 months | Employed on day 365 after hire |   |
| People who signed up after opening day but were hired before it | Counted as exposed from opening day if no more than 120 days in | Program manual, section 2 |
| Data checks |   |   |
| Check | Result | Note |
| HRIS rows (job spells) | 8222 | Unique on employee number + spell |
| Employees in HRIS extract | 8022 | 200 people have a second spell (rehires); each spell is a separate hire |
| Separations before hire date | 0 |   |
| Rows with prior care experience blank | 187 | Application not on file. Kept as its own category, not guessed |
| Enrollment log rows | 1790 | All matched to one spell by date; 1788 people, 2 enrolled in both spells |
| Enrollments outside day 15 to 120 | 0 | Observed range day 15 to 120 |
| Enrollments before the community opened | 0 | Checked against tracker start dates |
| Pulse responses | 2335 | All matched to one spell; all sent on day 90 |
| Separations coded N3 (community sold) | 66 | All Sauk Rapids (H20) on 6/30/2025. Not turnover; follow-up stops that day |
| Separations coded N1 (death) | 7 | Not turnover; follow-up stops that day |
| Spells that changed community | 307 | Analysed under the community at hire |
| 2022 hires in extract | 819 | Only those still employed on 1/1/2023. Earlier 2022 exits are missing |

… (1 more sheets in the original file: Lottery reshuffles)

## FYT\_turnover\_analysis.py

[Open the file](output/FYT_turnover_analysis.py) · Python code, 58 KB

```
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

… (the rest is in the original file)
```

## FYT\_turnover\_memo.docx

[Open the file](output/FYT_turnover_memo.docx) · Word document, 41 KB

**To:** Judy Contreras, Director of Applied Research **Re:** AR-2026-0387, Ostby renewal **HR data as of:** 9/30/2026

#### Answers to the panel's four questions

1.  **How much does FYT change turnover?** Opening FYT at a community lowers the rate at which new direct-care hires leave in their first year by about 15% (95% range: 3% to 25%). That counts everyone hired there, including the four in ten who could join and do not.

2.  **What does that mean in people?** With FYT running, 61 of every 100 new hires are still here at twelve months. Without it we would expect about 57. At about 1,430 hires a year, that is roughly 65 fewer departures a year (range: about 10 to 120). This covers the 23 communities now running FYT; Sauk Rapids Commons was sold in June 2025.

3.  **Is the trend by hire year right?** Only from 2023 on. Twelve-month retention rose from 45% for 2023 hires to 59% for 2025 hires, and FYT accounts for about 3 of those 14 points. The 2022 bar on the slide is wrong. Our HR file starts January 1, 2023, so it leaves out everyone hired in 2022 who quit before then. Corrected, 2022 comes to about 42%, not 70%, and is too uncertain to call a trend.

4.  **Should the second grant go only to evening and night hires?** No. The data do not show that FYT works better for evening and night hires than for day hires. Keep it open to every shift.

#### Twelve-month retention by hire year

| **Hire year**                       | **2022**         | **2023**       | **2024**       | **2025**         |
|-------------------------------------|------------------|----------------|----------------|------------------|
| Still here at 12 months (95% range) | 42% (35 to 48)\* | 45% (42 to 47) | 54% (51 to 56) | 59% (56 to 62)   |
| Slide 3                             | 70%              | 45%            | 54%            | 59% (Jan to Sep) |

\*Estimate. It counts each person only from January 1, 2023. It rests on few people in the early weeks and on exits that all happened in 2023, so it cannot stand in for a year before the program.

#### Who was hired, who joined, who left

| **Hires since January 1, 2023** | **All** | **Joined** | **Could join, did not** | **FYT not open to them** |
|---------------------------------|---------|------------|-------------------------|--------------------------|
| Hires                           | 5,575   | 1,790      | 1,239                   | 2,175                    |
| Average age at hire             | 35      | 35         | 35                      | 34                       |
| Prior care experience           | 42%     | 46%        | 39%                     | 42%                      |
| Evening or night shift          | 53%     | 53%        | 53%                     | 52%                      |
| 40 hours a week at hire         | 42%     | 43%        | 38%                     | 42%                      |
| Left in days 0 to 14            | 298     | 0          | 0                       | 162                      |
| Left in days 15 to 90           | 1,098   | 121        | 385                     | 592                      |
| Left in days 91 to 180          | 545     | 125        | 149                     | 271                      |
| Left in day 181 to 12 months    | 424     | 130        | 95                      | 199                      |
| Left within 12 months, total    | 2,365   | 376        | 629                     | 1,224                    |
| Still here at 12 months         | 53%     | 74%        | 47%                     | 44%                      |

“All” also includes 136 people who left before sign-up opens on day 15 and 235 still inside the sign-up window. Of all 5,575, 3,030 had left by September 30. Of the 2,365 who left within a year, 59% were gone by day 90. Joiners match non-joiners on age and shift but more had care experience. Please do not quote 74% against 47% as the effect of FYT; people chose whether to join.

#### Why our number is not Henry's: words you can use

- “A graduate has, by definition, already stayed about seven months. Nearly half of the never-enrolled group was gone before the fastest graduate finished.”

- “Look only at people who lasted to day 218, the typical graduation day. From there, 88% of graduates reach twelve months, and so do 87% of people who never enrolled.”

- “That does not mean FYT fails. It helps in the first six months, before graduation, where a count of graduates cannot see it. So we compared communities that had FYT with communities still waiting their turn.”

Two more reasons: supervisors invite people they think will benefit, and 63% of those who never enrolled were hired where FYT was not yet open to them. The slide's 328 departures avoided carries the same problem. Our figure to date is about 130 (range: about 25 to 230).

#### The shift question

| **Shift at hire**          | **Lower rate of leaving with FYT** | **95% range**           |
|----------------------------|------------------------------------|-------------------------|
| Day                        | 9%                                 | 7% higher to 23% lower  |
| Evening and night together | 19%                                | 4% to 31% lower         |
| Evening                    | 24%                                | 9% to 37% lower         |
| Night                      | 7%                                 | 12% higher to 23% lower |

Slide 4 tests each group separately. One passes the significance test and the other misses, but that does not show the two differ. Tested directly, the gap could easily be chance (p = 0.29). We cannot rule out a gap either. Evenings look strongest, but nights look like days, so even this pattern does not support an evening-and-night program. The three-way split is borderline (p = 0.05) and no one predicted it: watch it, do not fund on it. Day hires are 46% of the total. If FYT helps every shift equally, leaving them out gives up about 29 of the 65 departures prevented.

#### How sure I am

The May 2023 start order was drawn by lot, which makes waiting communities a fair comparison. I compared hires in the same calendar month, adjusting for community, age, experience, job, shift, hours and pay.

| **Version**                                            | **Lower rate of leaving** | **95% range** |
|--------------------------------------------------------|---------------------------|---------------|
| **Headline: lottery order, all 24 communities**        | 15%                       | 3% to 25%     |
| Only the 22 communities that kept to the lottery order | 18%                       | 7% to 28%     |
| Each start group against communities not yet open      | 14%                       | 3% to 24%     |
| Hires from 2023 on only                                | 16%                       | 5% to 26%     |
| Actual start dates (not recommended, see below)        | 22%                       | 9% to 32%     |

- **It holds up.** If FYT did nothing, a reshuffled lottery would produce an effect this large only about 4% of the time (1,999 reshuffles). Leaving out any one community gives 12% to 17%. There is no clear effect where there should be none: before day 15, before opening, or among staff hired too early to join.

- **It is modest, and the low end is close to zero.** The effect shows up in days 15 to 180, while mentoring runs. After that the rate of leaving is about the same with or without FYT.

#### Calls I made

- **Two communities broke the lottery order; I kept both where they were drawn.** Victory Terrace was moved up two years because exits were running high. Coon Rapids slipped a year because it had no Executive Director. Using actual start dates gives 22%, but those dates were partly set by turnover itself. I would tell Ngozi before she finds it.

- **I left the pulse score out of the headline.** It is sent on day 90, when 59% of first-year leavers are already gone, and we have it for 42% of hires. FYT also raises it, by 0.13 points on a 5-point scale, so controlling for it hides part of what FYT does. That gain is worth showing the panel. With pulse in, the estimate among people who answered is 20% lower; for the same people without it, 27%.

- **I used pay and hours at hire, not current.** Current pay is higher because people stayed. The 66 Sauk Rapids staff who moved to the new owner are not counted as turnover.

#### Before you reply to Vernon

Ask Malia whether 2022 separations can be pulled from the system before HRIS. That is the only way to get a true 2022 figure. Expect a cost question too: if the grant is \$1.2 million over three years, it comes to about \$6,100 per departure prevented (range: \$3,300 to \$33,000), grant dollars only.

## FYT\_turnover\_results.xlsx

[Open the file](output/FYT_turnover_results.xlsx) · Excel workbook, 60 KB

**Sheet: Read me**

| First Year Together and turnover: results workbook |   |
|---|---|
| Ticket AR-2026-0387. Supports the two-page memo to Judy Contreras. HRIS status as of 9/30/2026. Built by FYT\_turnover\_analysis.py. |   |
| Sheet | What is in it |
| Memo numbers | Every number in the memo, linked to its source cell |
| Profile | Request 1: who was hired, who joined, who did not |
| Exits | Request 1: how many left, when and why |
| Retention by hire year | Request 2: 2022 to 2025, with the 2022 problem |
| Headline | Request 3: the estimate, its range, 12 months, departures prevented per year |
| Shift | Request 4: the evening/night question |
| Henry's slides | His figures rebuilt and reconciled with ours |
| Checks | Alternative versions, staff outside FYT, pulse score |
| Models | All coefficients, four main models |
| Lottery | Drawn and actual start by community, turnover before the program |
| Lottery range | How the headline range was made |
| Decisions | Judgment calls and reasons |
| Terms |   |
| Hazard ratio | Rate of leaving with FYT divided by the rate without, at the same point in the first year. 0.83 = 17 percent lower. It is not the same as 17 percent fewer leavers by month 12 |
| 95% range | Values the data do not rule out at the usual 5 percent level |
| Drawn / lottery dates | Start dates from the May 18, 2023 drawing |
| Leave-one-out | Range from refitting 24 times, each time without one community |

**Sheet: Memo numbers**

| Where each number in the memo comes from |   |   |   |   |
|---|---|---|---|---|
| Values are live links to the sheet and cell shown. Hazard ratios: 1 minus the ratio is the percent reduction quoted in the memo. |   |   |   |   |
| Part of memo | Number | Value | Sheet | Cell |
| Headline | Rate of leaving, change (17 percent lower) | -0.1698 | Headline | B9 |
| Headline | Range, small end | -0.0354 | Headline | D9 |
| Headline | Range, large end | -0.277 | Headline | C9 |
| Headline | Still here at 12 months with FYT (60 of 100) | 0.6004 | Headline | B17 |
| Headline | Still here at 12 months without FYT (54 of 100) | 0.541 | Headline | B18 |
| Headline | More staying per 100 (6) | 5.9478 | Headline | B21 |
| Headline | low end of range | 1.1134 | Headline | C21 |
| Headline | high end of range | 10.6565 | Headline | D21 |
| Headline | Direct-care hires a year (about 1,430) | 1433 | Headline | B22 |
| Headline | First-year departures prevented a year (about 85) | 85.2318 | Headline | B23 |
| Headline | low end of range | 15.9546 | Headline | C23 |
| Headline | high end of range | 152.708 | Headline | D23 |
| Headline | Hires in the model | 5575 | Headline | B11 |
| Headline | First-year departures in the model | 2365 | Headline | B12 |
| Headline | Gain per joiner if joiners got all of it, points | 10.8578 | Headline | B28 |
| Headline | Share of new hires who join once FYT is running | 0.5478 | Headline | B27 |
| Headline | Actual start dates instead of drawn (24 percent lower = 0.76) | 0.7584 | Checks | E7 |
| Headline | Leaving out both communities (20 percent lower = 0.80) | 0.798 | Checks | E8 |
| Retention | 2022, corrected estimate | 0.4217 | Retention by hire year | D7 |
| Retention | 2022, low | 0.3649 | Retention by hire year | F7 |
| Retention | 2022, high | 0.4773 | Retention by hire year | G7 |
| Retention | 2022, as on Henry's slide | 0.7021 | Retention by hire year | E7 |
| Retention | 2023 | 0.4486 | Retention by hire year | D8 |
| Retention | 2023, low | 0.4235 | Retention by hire year | F8 |
| Retention | 2023, high | 0.4734 | Retention by hire year | G8 |
| Retention | 2023, as on Henry's slide | 0.4479 | Retention by hire year | E8 |
| Retention | 2024 | 0.5396 | Retention by hire year | D9 |
| Retention | 2024, low | 0.5142 | Retention by hire year | F9 |
| Retention | 2024, high | 0.5643 | Retention by hire year | G9 |
| Retention | 2024, as on Henry's slide | 0.5378 | Retention by hire year | E9 |
| Retention | 2025 | 0.5916 | Retention by hire year | D10 |
| Retention | 2025, low | 0.5655 | Retention by hire year | F10 |
| Retention | 2025, high | 0.6168 | Retention by hire year | G10 |
| Retention | 2025, as on Henry's slide | 0.5896 | Retention by hire year | E10 |
| Retention | Hires in extract, 2022 | 819 | Retention by hire year | B7 |
| Retention | Hires, 2023 | 1527 | Retention by hire year | B8 |
| Retention | Hires, 2024 | 1521 | Retention by hire year | B9 |
| Retention | Hires, 2025 | 1474 | Retention by hire year | B10 |
| Retention | Hired Jan-Jun 2023, pre-program baseline | 0.419 | Retention by hire year | D14 |
| Retention | Rise 2023 to 2025, points (14) | 14.3044 | Retention by hire year | D20 |
| Retention | of which FYT, points (about 4) | 3.8718 | Retention by hire year | D21 |
| Retention | Seven communities without FYT, 2023 hires | 0.4673 | Retention by hire year | D18 |
| Retention | Seven communities without FYT, 2024 hires | 0.5102 | Retention by hire year | D19 |
| Shift | Day hires, one model (12 percent lower = 0.88) | 0.8801 | Shift | E6 |
| Shift | Evening/night hires, one model (20 percent lower) | 0.7946 | Shift | E8 |
| Shift | Gap test, ratio | 0.9028 | Shift | E7 |
| Shift | Gap test, low | 0.7344 | Shift | F7 |
| Shift | Gap test, high | 1.1098 | Shift | G7 |
| Shift | Gap test, p | 0.3162 | Shift | H7 |
| Shift | Day hires, separate model (2 percent lower = 0.98) | 0.9777 | Shift | E10 |
| Shift | Evening/night hires, separate model (25 percent lower = 0.75) | 0.7512 | Shift | E9 |
| Shift | Gap between separate models, p | 0.1012 | Shift | H11 |
| Shift | Henry, evening/night | -0.31 | Henry's slides | B19 |
| Shift | Henry, day | -0.16 | Henry's slides | B20 |
| Shift | Share of current hires on days (46 percent) | 0.4585 | Shift | B25 |
| Profile | Hires since January 2023 | 5575 | Profile | C6 |
| Profile | Joined | 1790 | Profile | D6 |

… (51 more rows in the original file)

**Sheet: Profile**

| Who was hired, who joined, who did not |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Direct-care job spells starting 1/1/2023 to 9/30/2026 (a rehire counts as a new hire). Characteristics are at hire. 'Could have joined' = still employed on or after day 15 while FYT was running at the community, before day 120. |   |   |   |   |   |   |   |
| Joiners chose to join and some were invited by supervisors, so differences in leaving between these columns are NOT the effect of FYT. |   |   |   |   |   |   |   |
| Characteristic | Category | All hires | Joined | Could have joined, did not | Left before they could sign up | Still inside sign-up window | FYT not open to them |
| Hires | Number | 5575 | 1790 | 1239 | 239 | 235 | 2072 |
| Hires | Share of all hires | 1 | 0.3211 | 0.2222 | 0.0429 | 0.0422 | 0.3717 |
| Job | Nursing assistant | 0.454 | 0.4285 | 0.4221 | 0.4728 | 0.4979 | 0.4879 |
| Job | Resident assistant | 0.2823 | 0.3045 | 0.2978 | 0.3013 | 0.2255 | 0.2582 |
| Job | Dietary/universal aide | 0.1507 | 0.1486 | 0.1614 | 0.1381 | 0.1574 | 0.1467 |
| Job | Trained medication aide | 0.113 | 0.1184 | 0.1186 | 0.0879 | 0.1191 | 0.1071 |
| Shift | Day | 0.4709 | 0.4693 | 0.4681 | 0.4268 | 0.4468 | 0.4817 |
| Shift | Evening | 0.3496 | 0.3592 | 0.3495 | 0.3138 | 0.3872 | 0.3412 |
| Shift | Night | 0.1796 | 0.1715 | 0.1824 | 0.2594 | 0.166 | 0.1771 |
| Weekly hours | 16 | 0.1439 | 0.1341 | 0.1493 | 0.205 | 0.0894 | 0.1482 |
| Weekly hours | 24 | 0.2222 | 0.2229 | 0.2623 | 0.1423 | 0.1872 | 0.2109 |
| Weekly hours | 32 | 0.2179 | 0.2151 | 0.2098 | 0.2971 | 0.2213 | 0.2157 |
| Weekly hours | 40 | 0.416 | 0.4279 | 0.3785 | 0.3556 | 0.5021 | 0.4252 |
| Prior care experience | Yes | 0.4151 | 0.4492 | 0.3777 | 0.3138 | 0.4043 | 0.4208 |
| Prior care experience | No | 0.5623 | 0.5285 | 0.5956 | 0.6653 | 0.5787 | 0.5579 |
| Prior care experience | Not on file | 0.0226 | 0.0223 | 0.0266 | 0.0209 | 0.017 | 0.0212 |
| Gender | F | 0.7989 | 0.8045 | 0.795 | 0.8117 | 0.8043 | 0.7944 |
| Gender | M | 0.1919 | 0.1872 | 0.1953 | 0.1799 | 0.1957 | 0.195 |
| Gender | X | 0.0091 | 0.0084 | 0.0097 | 0.0084 | 0 | 0.0106 |
| Hire source | Online posting | 0.5135 | 0.519 | 0.5133 | 0.5105 | 0.4681 | 0.5145 |
| Hire source | Employee referral | 0.2257 | 0.2151 | 0.2437 | 0.2259 | 0.2468 | 0.2215 |
| Hire source | Walk-in | 0.1227 | 0.1291 | 0.1203 | 0.1255 | 0.1149 | 0.1192 |
| Hire source | Job fair | 0.0804 | 0.0782 | 0.0743 | 0.0711 | 0.1064 | 0.084 |
| Hire source | School partnership | 0.0578 | 0.0587 | 0.0484 | 0.0669 | 0.0638 | 0.0608 |
| Age at hire | Under 25 | 0.2115 | 0.1961 | 0.2042 | 0.251 | 0.1915 | 0.2268 |
| Age at hire | 25-34 | 0.3745 | 0.386 | 0.3632 | 0.3808 | 0.3532 | 0.3731 |
| Age at hire | 35-44 | 0.2269 | 0.2318 | 0.2429 | 0.1841 | 0.2809 | 0.2119 |
| Age at hire | 45-54 | 0.1101 | 0.105 | 0.1146 | 0.0879 | 0.0979 | 0.1158 |
| Age at hire | 55+ | 0.077 | 0.081 | 0.0751 | 0.0962 | 0.0766 | 0.0724 |
| Age at hire | Mean, years | 34.5957 | 34.9011 | 34.7603 | 33.9874 | 35.0511 | 34.2519 |
| Pay at hire | Mean, \$/hour | 20.2885 | 20.8672 | 20.6449 | 20.4523 | 21.6149 | 19.4062 |
| Weekly hours | Mean | 31.2481 | 31.495 | 30.5408 | 30.4268 | 33.0894 | 31.3436 |
| Log status of the people who joined |   |   |   |   |   |   |   |
| Status |   | People |   |   |   |   |   |
| Graduated |   | 753 |   |   |   |   |   |
| In progress |   | 342 |   |   |   |   |   |
| Completed - not graduated |   | 278 |   |   |   |   |   |
| Left employment |   | 268 |   |   |   |   |   |
| Withdrew |   | 149 |   |   |   |   |   |
| Share joining, sign-up window closed | (joined / joined + could have) | 0.5708 |   |   |   |   |   |

**Sheet: Exits**

| How many left in the first year, when and why |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hires from 1/1/2023 to 9/30/2025, so everyone has a full year of follow-up. Counts are V and I separations with fewer than 365 days of tenure. The 2026 sign-up group is not in this table. |   |   |   |   |   |   |
| Left during |   | All | Joined | Could have joined, did not | Left before they could sign up | FYT not open to them |
| Hires |   | 4142 | 1050 | 846 | 174 | 2072 |
| Days 0-14 |   | 240 | 0 | 0 | 108 | 132 |
| Days 15-29 |   | 275 | 1 | 98 | 33 | 143 |
| Days 30-89 |   | 621 | 70 | 145 | 28 | 378 |
| Days 90-179 |   | 469 | 80 | 115 | 5 | 269 |
| Days 180-364 |   | 384 | 106 | 79 | 0 | 199 |
| Left within 12 months | V and I codes | 1989 | 257 | 437 | 174 | 1121 |
| Share who left within 12 months |   | 0.4802 | 0.2448 | 0.5165 | 1 | 0.541 |
| Share of those leavers gone by day 90 |   | 0.5711 | 0.2763 | 0.5561 | 0.9713 | 0.5825 |
| Reasons, separations in the first year |   |   |   |   |   |   |
| Reason | Code | All | Joined | Could have joined, did not | Left before they could sign up | FYT not open to them |
| Resigned with notice | V1 | 736 | 86 | 170 | 58 | 422 |
| Resigned without notice / abandonment | V2 | 591 | 84 | 129 | 38 | 340 |
| Resigned, moving or school | V3 | 167 | 24 | 41 | 13 | 89 |
| Retired | V4 | 0 | 0 | 0 | 0 | 0 |
| Discharged, attendance | I1 | 311 | 36 | 63 | 42 | 170 |
| Discharged, performance or conduct | I2 | 134 | 17 | 24 | 19 | 74 |
| Discharged, background check or credential | I3 | 50 | 10 | 10 | 4 | 26 |
| Death (not turnover) | N1 | 1 | 0 | 0 | 0 | 1 |
| Community sold (not turnover) | N3 | 31 | 17 | 9 | 0 | 5 |

**Sheet: Retention by hire year**

| 12-month retention by hire year |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kaplan-Meier share still employed 365 days after hire; V and I codes are departures; deaths and the Sauk Rapids sale are censored on the day they happened. |   |   |   |   |   |   |   |   |   |   |
| 2022: the HRIS holds only people still employed on 1/1/2023, so 2022 hires who quit in 2022 are missing. The corrected figure counts each person only from 1/1/2023. It rests on few people in the first weeks (see 'observed' columns), so it is an estimate, not a count. Nobody hired in 2022 is … |   |   |   |   |   |   |   |   |   |   |
| 2025: hires from October to December have not reached 12 months; they count for the days observed so far. |   |   |   |   |   |   |   |   |   |   |
| Hire year | Hires in extract | With 12 months possible | 12-month retention | As on Henry's slide 3 | 95% low | 95% high | Observed at day 14 | Observed at day 30 | Retention to 12 mo. among those here at day 90 | Hired after own community had started |
| 2022 | 819 | 819 | 0.4217 | 0.7021 | 0.3649 | 0.4773 | 57 | 93 | 0.597 | 0 |
| 2023 | 1527 | 1527 | 0.4486 | 0.4479 | 0.4235 | 0.4734 | 1434 | 1316 | 0.658 | 0.1231 |
| 2024 | 1521 | 1521 | 0.5396 | 0.5378 | 0.5142 | 0.5643 | 1446 | 1334 | 0.7394 | 0.405 |
| 2025 | 1474 | 1094 | 0.5916 | 0.5896 | 0.5655 | 0.6168 | 1409 | 1323 | 0.7545 | 0.7741 |
| A pre-program baseline that is fully observed |   |   |   |   |   |   |   |   |   |   |
| Hired | Hires |   | 12-month retention |   | 95% low | 95% high |   |   |   |   |
| Jan-Jun 2023 | 704 |   | 0.419 |   | 0.3824 | 0.4552 |   |   |   |   |
| How much of the rise is FYT? Communities whose new hires could not join until 7/2025 or 1/2026 (groups 5 and 6, without Victory Terrace) |   |   |   |   |   |   |   |   |   |   |
| Hire year | Hires |   | 12-month retention |   | 95% low | 95% high |   |   |   |   |
| 2023 | 443 |   | 0.4673 |   | 0.4202 | 0.5129 |   |   |   |   |
| 2024 | 441 |   | 0.5102 |   | 0.4626 | 0.5557 |   |   |   |   |
| Rise 2023 to 2025, points |   |   | 14.3044 |   |   |   |   |   |   |   |
| Of which FYT, points (approx.) |   |   | 3.8718 |   |   |   |   |   |   |   |
| Approximation: growth in the share of hires covered from day one x the headline gain in points. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Headline**

| Headline estimate and what it means |   |   |   |   |
|---|---|---|---|---|
| Effect of a community opening FYT on the rate at which new direct-care hires leave in their first year. Everybody hired counts, joined or not. Change a blue cell and the rest follows. |   |   |   |   |
| Estimate | Best | 95% low | 95% high | How the range was made |
| Hazard ratio (rate of leaving, with FYT / without) | 0.8302 | 0.723 | 0.9646 | Range: lottery re-drawn 4,000 times, test inverted. Used for the headline; slightly the widest of the three |
| same model, leave-one-community-out range | 0.8302 | 0.7424 | 0.9284 | Jackknife over 24 communities, t with 23 df |
| same model, ordinary model-based range | 0.8302 | 0.7199 | 0.9574 | Cox information matrix |
| Change in the rate of leaving | -0.1698 | -0.277 | -0.0354 | Negative = fewer leave |
| p-value, lottery re-draw | 0.011 |   |   | Share of re-drawn lotteries with an effect at least this large |
| Hires in model | 5575 |   |   | Hired 1/1/2023 to 9/30/2026 |
| First-year departures in model | 2365 |   |   |   |
| At 12 months, and per year |   |   |   |   |
|   | Best | Smallest effect | Largest effect | Working |
| Hazard ratio | 0.8302 | 0.9646 | 0.723 | From above |
| 12-month retention with FYT | 0.6004 | 0.6004 | 0.6004 | Kaplan-Meier, 2,167 hires since 1/1/2025 made after their community started, 23 communities still owned (95% 57.4% to 62.5%) |
| 12-month retention without FYT (estimated) | 0.541 | 0.5893 | 0.4939 | Retention with FYT to the power 1 / hazard ratio |
| 12-month departures per 100 hires, with FYT | 39.9557 | 39.9557 | 39.9557 |   |
| 12-month departures per 100 hires, without FYT | 45.9035 | 41.069 | 50.6122 |   |
| Gain at 12 months, people per 100 hires | 5.9478 | 1.1134 | 10.6565 | Percentage points |
| Direct-care hires per year | 1433 | 1433 | 1433 | 10/1/2025 to 9/30/2026, 23 communities, rehires included |
| First-year departures prevented per year | 85.2318 | 15.9546 | 152.708 | One year's hires, all 23 communities running. The range carries the uncertainty in the effect only |
| If all of the gain went to people who joined |   |   |   |   |
|   | Value |   |   | Working |
| Share of new hires who join once FYT is running | 0.5478 |   |   | Hired after the community started and by 5/31/2026 |
| Gain per joiner, points | 10.8578 |   |   | Upper reading: assumes non-joiners gain nothing |
| Cross-checks |   |   |   |   |
|   | Estimate | 95% low | 95% high | Notes |
| Straight-line model of 12-month retention, points | 5.4274 | 1.0667 | 9.788 | 3,673 hires with a full year possible; hires in the 120 days before a start left out; range leaves out one community at a time |
| Share of the lottery's assignment that happened | 0.8712 |   |   | H03 started two years early, H12 one year late |
| Hazard ratio scaled up for those two | 0.8077 |   |   | exp(ln(HR) / share above) |

**Sheet: Shift**

| Does FYT work only for evening and night hires? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The question is whether the two effects DIFFER, so the test is the ratio row, not whether each group is 'significant' alone. Ratio below 1 = larger effect for evening/night hires. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Answer: not shown. The ratio's range includes 1 in every version of the evening/night against day test. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Term | Hires or staff | Departures | Hazard ratio | 95% low (leave-one-out) | 95% high (leave-one-out) | p (leave-one-out) | 95% low (model) | 95% high (model) | p (model) | Lowest with one community out | Highest with one community out | Note |
| Shift test, one model, lottery dates | FYT, day hires | 5575 | 2365 | 0.8801 | 0.7596 | 1.0197 | 0.086 | 0.7425 | 1.0433 | 0.1412 | 0.8567 | 0.9001 |   |
| Shift test, one model, lottery dates | Ratio, eve/night to day | 5575 | 2365 | 0.9028 | 0.7344 | 1.1098 | 0.3162 | 0.7673 | 1.0623 | 0.218 | 0.8737 | 0.95 |   |
| Shift effects, one model, lottery dates | FYT, evening/night hires | 5575 | 2365 | 0.7946 | 0.6816 | 0.9263 | 0.005 | 0.6779 | 0.9313 | 0.0045 | 0.7713 | 0.8175 |   |
| Separate model, evening/night only, lottery dates | FYT | 2950 | 1300 | 0.7512 | 0.6295 | 0.8964 | 0.0028 | 0.6202 | 0.9098 | 0.0034 | 0.7277 | 0.7799 |   |
| Separate model, day only, lottery dates | FYT | 2625 | 1065 | 0.9777 | 0.8027 | 1.1907 | 0.8147 | 0.7885 | 1.2122 | 0.8369 | 0.9492 | 1.0131 |   |
| Gap between the two separate models, lottery dates | Ratio, eve/night to day | 5575 | 2365 | 0.794 | 0.6004 | 1.05 | 0.1012 | 0.5975 | 1.0551 | 0.1117 | 0.7474 | 0.8336 |   |
| Evening and night apart, lottery dates | Ratio, evening to day | 5575 | 2365 | 0.8163 | 0.6456 | 1.032 | 0.0865 | 0.6802 | 0.9795 | 0.0291 | 0.7908 | 0.8654 |   |
| Evening and night apart, lottery dates | Ratio, night to day | 5575 | 2365 | 1.0806 | 0.8533 | 1.3685 | 0.5038 | 0.8684 | 1.3447 | 0.487 | 1.0234 | 1.1245 |   |
| Shift test, one model, actual dates | FYT, day hires | 5575 | 2365 | 0.7957 | 0.6303 | 1.0045 | 0.0542 | 0.6718 | 0.9425 | 0.0081 | 0.7698 | 0.8594 |   |
| Shift test, one model, actual dates | Ratio, eve/night to day | 5575 | 2365 | 0.9191 | 0.748 | 1.1295 | 0.406 | 0.7812 | 1.0815 | 0.3095 | 0.8893 | 0.9631 |   |
| Shift effects, one model, actual dates | FYT, evening/night hires | 5575 | 2365 | 0.7314 | 0.6277 | 0.8521 | 0.0003 | 0.6244 | 0.8566 | 0.0001 | 0.7074 | 0.7642 |   |
| Separate model, evening/night only, actual dates | FYT | 2950 | 1300 | 0.7069 | 0.5748 | 0.8693 | 0.0021 | 0.584 | 0.8556 | 0.0004 | 0.6806 | 0.7453 |   |
| Separate model, day only, actual dates | FYT | 2625 | 1065 | 0.8472 | 0.6588 | 1.0895 | 0.1859 | 0.6844 | 1.0488 | 0.128 | 0.8153 | 0.907 |   |
| Gap between the two separate models, actual dates | Ratio, eve/night to day | 5575 | 2365 | 0.8552 | 0.6341 | 1.1533 | 0.2904 | 0.644 | 1.1355 | 0.2794 | 0.809 | 0.9017 |   |
| Evening and night apart, actual dates | Ratio, evening to day | 5575 | 2365 | 0.8368 | 0.6574 | 1.0651 | 0.1402 | 0.6975 | 1.0038 | 0.055 | 0.8028 | 0.8833 |   |
| Evening and night apart, actual dates | Ratio, night to day | 5575 | 2365 | 1.0877 | 0.8647 | 1.3683 | 0.4562 | 0.8741 | 1.3536 | 0.451 | 1.0302 | 1.1284 |   |
| Shift mix of current hires (10/1/2025 to 9/30/2026, 23 communities) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift at hire | Share | Hires |   |   |   |   |   |   |   |   |   |   |   |
| Day | 0.4585 | 657 |   |   |   |   |   |   |   |   |   |   |   |
| Evening | 0.3538 | 507 |   |   |   |   |   |   |   |   |   |   |   |
| Night | 0.1877 | 269 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Henry's slides**

| Henry's numbers rebuilt, and why ours differ |   |   |   |
|---|---|---|---|
| Hires 7/1/2023 to 9/30/2025, still employed more than 365 days after hire (his rule). His slides reproduce exactly; the difference is who is compared with whom. |   |   |   |
| Comparison | People | Reached 12 months | What it shows |
| FYT graduates (slide 2) | 551 | 0.8784 | Matches slide 2: 88% |
| Never enrolled (slide 2) | 2418 | 0.4421 | Matches slide 2: 44% |
| Gap on slide 2, points |   | 43.6302 | His 43.6 points |
| Everyone who joined, finished or not | 1020 | 0.7373 | Adding back joiners who dropped out, left, or attended under 10 sessions |
| Never enrolled AND still here when a typical mentee graduates (day 218) | 1231 | 0.8684 | Almost the same as graduates: lasting seven months is what the 88% measures |
| Earliest day after hire on which anyone graduated | 189 |   | Nobody who left before this can be a graduate |
| Typical (median) graduation day | 218 |   |   |
| Never enrolled, left before the earliest graduation day | 1148 | 0.4748 | Share of the never-enrolled bar |
| Never enrolled because FYT was not open to them within 120 days of hire | 1460 | 0.6038 | Share of the never-enrolled bar; mostly earlier hires, when retention was lower everywhere |
| Community already running: joined | 857 | 0.7316 | Same communities, same period, joiners still self-selected and still had to last 15+ days |
| Community already running: did not join | 764 | 0.4031 |   |
| Slide 4 and slide 5 |   |   |   |
| Claim | Henry | Ours | Note |
| Evening/night effect, separate model, actual dates | -0.31 | -0.2931 | Ours uses his set-up with full controls; close to his. See Shift for the test he did not run |
| Day effect, separate model, actual dates | -0.16 | -0.1528 |   |
| Departures avoided | 328 | 85.2318 | His: 753 graduates x 43.6 points, to date. Ours: per year, all 23 communities |
| Joiners against non-joiners with a fair clock (still self-selected) |   |   |   |
|   | Hires | Hazard ratio | Note |
| FYT counted only from the day each person signed up, full controls | 2994 | 0.5159 | 95% 0.45 to 0.60. Far larger than the lottery result: people who choose to join were more likely to stay anyway |

**Sheet: Checks**

| Every version of the estimate we ran |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hazard ratios from Cox models with community and quarter effects and characteristics at hire, unless the label says otherwise. Below 1 = fewer leave. The Days 0 to 14 row and the two Longer-serving rows are tests where no direct effect is expected. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Term | Hires or staff | Departures | Hazard ratio | 95% low (leave-one-out) | 95% high (leave-one-out) | p (leave-one-out) | 95% low (model) | 95% high (model) | p (model) | Lowest with one community out | Highest with one community out | Note |
| HEADLINE. Lottery start dates, full controls | FYT | 5575 | 2365 | 0.8302 | 0.7424 | 0.9284 | 0.0022 | 0.7199 | 0.9574 | 0.0105 | 0.8093 | 0.8503 |   |
| Lottery dates, no individual controls | FYT | 5575 | 2365 | 0.8389 | 0.7464 | 0.943 | 0.005 | 0.7275 | 0.9675 | 0.0158 | 0.818 | 0.86 | Controls barely matter, as expected with a lottery |
| Actual start dates (tracker), full controls | FYT | 5575 | 2365 | 0.7584 | 0.6445 | 0.8924 | 0.0019 | 0.6582 | 0.8739 | 0.0001 | 0.7336 | 0.8038 | Not protected by the lottery: H03 was moved up because exits were high |
| Lottery dates, leaving out H03 and H12 | FYT | 5029 | 2131 | 0.798 | 0.7201 | 0.8843 | 0.0002 | 0.6869 | 0.927 | 0.0032 | 0.7747 | 0.8161 | The 22 communities that kept their drawn date |
| Lottery dates, leaving out H03 only | FYT | 5286 | 2251 | 0.8136 | 0.7302 | 0.9066 | 0.0007 | 0.7033 | 0.9413 | 0.0055 | 0.7912 | 0.8328 |   |
| Lottery dates, leaving out H12 only | FYT | 5318 | 2245 | 0.8138 | 0.7318 | 0.905 | 0.0006 | 0.7029 | 0.9423 | 0.0059 | 0.7921 | 0.8327 |   |
| Lottery dates, leaving out H20 (sold 6/30/2025) | FYT | 5435 | 2279 | 0.8355 | 0.743 | 0.9395 | 0.0044 | 0.7227 | 0.9659 | 0.0151 | 0.8137 | 0.8572 |   |
| Adding 2022 hires, counted only from 1/1/2023 | FYT | 6392 | 2606 | 0.8592 | 0.7635 | 0.9669 | 0.014 | 0.7487 | 0.9859 | 0.0306 | 0.8375 | 0.8796 | Delayed entry |
| Follow-up stopped 12/31/2025 | FYT | 4522 | 1955 | 0.7908 | 0.7144 | 0.8752 | 0.0001 | 0.6758 | 0.9253 | 0.0034 | 0.7659 | 0.8048 | Only months when some communities had not started |
| First spells only (no rehires) | FYT | 5375 | 2299 | 0.8356 | 0.7499 | 0.9311 | 0.0023 | 0.7232 | 0.9655 | 0.0149 | 0.8137 | 0.8578 |   |
| No transfers | FYT | 5408 | 2337 | 0.833 | 0.7511 | 0.9238 | 0.0013 | 0.7214 | 0.9618 | 0.0127 | 0.8153 | 0.8534 |   |
| Hires in the 120 days before a start counted as not exposed | FYT | 5575 | 2365 | 0.9009 | 0.7987 | 1.0161 | 0.0858 | 0.7823 | 1.0374 | 0.1471 | 0.8789 | 0.9242 | Puts exposed people in the comparison, so pulled toward 1 |
| Current pay and hours in place of pay and hours at hire | FYT | 5575 | 2365 | 1.0032 | 0.8542 | 1.1783 | 0.9671 | 0.8701 | 1.1567 | 0.9644 | 0.9643 | 1.0417 | WRONG on purpose: current pay rises with tenure |
| Days 0 to 14 only (before anyone can sign up) | FYT | 5575 | 298 | 0.8238 | 0.5576 | 1.217 | 0.3148 | 0.547 | 1.2408 | 0.3536 | 0.7501 | 0.8776 | Few departures; too imprecise to read either way |
| Days 15 to 119 | FYT | 5237 | 1307 | 0.8403 | 0.7011 | 1.0071 | 0.0589 | 0.6921 | 1.0202 | 0.0788 | 0.8071 | 0.8772 |   |
| Days 120 to 364 | FYT | 3539 | 760 | 0.8054 | 0.6526 | 0.994 | 0.0443 | 0.6276 | 1.0337 | 0.0892 | 0.7716 | 0.8391 |   |
| Effect by time from drawn start | 3+ quarters before | 5575 | 2365 | 1.0599 | 0.8866 | 1.2671 | 0.5067 | 0.8866 | 1.2671 | 0.5228 | 1.0381 | 1.126 | 'Before' row near 1 = no drift ahead of the start |
| Effect by time from drawn start | Quarters 1-2 after | 5575 | 2365 | 0.7771 | 0.6836 | 0.8835 | 0.0005 | 0.6568 | 0.9195 | 0.0033 | 0.7595 | 0.7977 | 'Before' row near 1 = no drift ahead of the start |
| Effect by time from drawn start | Quarters 3-4 after | 5575 | 2365 | 0.8711 | 0.7266 | 1.0443 | 0.1292 | 0.722 | 1.051 | 0.1496 | 0.8361 | 0.9035 | 'Before' row near 1 = no drift ahead of the start |
| Effect by time from drawn start | Year 2 after | 5575 | 2365 | 0.7634 | 0.6128 | 0.9511 | 0.0183 | 0.6009 | 0.9699 | 0.0271 | 0.7361 | 0.8015 | 'Before' row near 1 = no drift ahead of the start |
| Effect by time from drawn start | Year 3+ after | 5575 | 2365 | 0.696 | 0.4816 | 1.0059 | 0.0535 | 0.4802 | 1.0088 | 0.0556 | 0.645 | 0.7354 | 'Before' row near 1 = no drift ahead of the start |
| Longer-serving staff who could not join, lottery dates | FYT | 3958 | 2564 | 1.1759 | 0.9499 | 1.4557 | 0.13 | 1.0266 | 1.3469 | 0.0194 | 1.1361 | 1.2392 | Expected about 1. Point estimate is above 1; the leave-one-out range includes 1. See memo |
| Longer-serving staff who could not join, actual dates | FYT | 3892 | 2520 | 1.0336 | 0.8217 | 1.3002 | 0.7682 | 0.9021 | 1.1843 | 0.6338 | 0.9911 | 1.091 |   |
| All direct-care staff, any tenure, after the start | FYT | 8220 | 4883 | 1.0039 | 0.8568 | 1.1762 | 0.9601 | 0.908 | 1.11 | 0.9397 | 0.9689 | 1.0426 | Total direct-care turnover |
| Pulse: respondents only, without the score | FYT | 2335 | 579 | 0.7295 | 0.5271 | 1.0096 | 0.0566 | 0.5476 | 0.9718 | 0.0311 | 0.6768 | 0.7768 |   |
| Pulse: same respondents, with the score | FYT | 2335 | 579 | 0.7894 | 0.564 | 1.1048 | 0.1591 | 0.5917 | 1.0531 | 0.1077 | 0.7327 | 0.8373 |   |
| Pulse: same respondents, with the score | Pulse score (per point) | 2335 | 579 | 0.6474 | 0.5657 | 0.7409 | 0 | 0.5698 | 0.7357 | 0 | 0.6228 | 0.6683 |   |
| Why the pulse score is not in the headline model |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Count |   |   |   |   |   |   |   |   |   |   |   |
| Hires in the headline model |   | 5575 |   |   |   |   |   |   |   |   |   |   |   |
| Reached day 90 by 9/30/2026 (sent the survey) |   | 3861 |   |   |   |   |   |   |   |   |   |   |   |
| Answered |   | 2335 |   |   |   |   |   |   |   |   |   |   |   |
| First-year departures in the headline model |   | 2365 |   |   |   |   |   |   |   |   |   |   |   |
| of which before day 90, so before any survey |   | 1387 |   |   |   |   |   |   |   |   |   |   |   |
| Change in pulse score when FYT opens (95% 0.01 to 0.18) |   | 0.0961 |   |   |   |   |   |   |   |   |   |   |   |
| The survey comes after most people sign up and FYT moves the score, so holding it constant removes part of what FYT does, and drops everyone who left before day 90 or did not answer. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Models**

| Full coefficients |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cox models. Hazard ratio with model-based 95% range. Reference: H01, 2023 Q1, day shift, 40 hours, nursing assistant, no care experience, age 35. (1) headline; (2) actual dates; (3) shift test; (4) pulse respondents with score. |   |   |   |   |   |   |   |   |   |   |   |   |
| Term | (1) HR | (1) low | (1) high | (2) HR | (2) low | (2) high | (3) HR | (3) low | (3) high | (4) HR | (4) low | (4) high |
| FYT | 0.8302 | 0.7199 | 0.9574 | 0.7584 | 0.6582 | 0.8739 |   |   |   | 0.7894 | 0.5917 | 1.0531 |
| FYT, day hires |   |   |   |   |   |   | 0.8801 | 0.7425 | 1.0433 |   |   |   |
| Ratio, eve/night to day |   |   |   |   |   |   | 0.9028 | 0.7673 | 1.0623 |   |   |   |
| Pulse score (per point) |   |   |   |   |   |   |   |   |   | 0.6474 | 0.5698 | 0.7357 |
| Age (per 10 years) | 0.8567 | 0.8211 | 0.8938 | 0.8568 | 0.8212 | 0.894 | 0.8567 | 0.8211 | 0.8938 | 0.8736 | 0.8006 | 0.9531 |
| Age squared | 0.9877 | 0.9629 | 1.013 | 0.9878 | 0.963 | 1.0131 | 0.9879 | 0.9631 | 1.0132 | 0.964 | 0.9153 | 1.0153 |
| Pay (per \$1/hour) | 0.9761 | 0.889 | 1.0717 | 0.9782 | 0.8909 | 1.074 | 0.9768 | 0.8897 | 1.0724 | 1.1203 | 0.9267 | 1.3542 |
| Care experience: Not on file | 1.0239 | 0.7861 | 1.3337 | 1.0275 | 0.7889 | 1.3382 | 1.0242 | 0.7864 | 1.334 | 0.6349 | 0.3521 | 1.1447 |
| Care experience: Yes | 0.6699 | 0.5938 | 0.7556 | 0.6674 | 0.5917 | 0.7529 | 0.6696 | 0.5936 | 0.7554 | 0.6534 | 0.5104 | 0.8365 |
| Job: Dietary/universal aide | 0.8258 | 0.6881 | 0.9909 | 0.8331 | 0.6943 | 0.9997 | 0.8284 | 0.6903 | 0.9941 | 0.9201 | 0.6382 | 1.3266 |
| Job: Resident assistant | 1.0001 | 0.8253 | 1.2118 | 1.0065 | 0.8306 | 1.2195 | 1.0012 | 0.8262 | 1.2131 | 1.046 | 0.6976 | 1.5684 |
| Job: Trained medication aide | 0.9589 | 0.7597 | 1.2104 | 0.9614 | 0.7616 | 1.2136 | 0.9576 | 0.7587 | 1.2087 | 0.6887 | 0.4291 | 1.1053 |
| Shift: Evening | 1.1524 | 1.0269 | 1.2932 | 1.152 | 1.0266 | 1.2927 | 1.2096 | 1.0529 | 1.3897 | 1.0175 | 0.8051 | 1.286 |
| Shift: Night | 1.2716 | 1.0866 | 1.4881 | 1.2686 | 1.0841 | 1.4846 | 1.3339 | 1.1201 | 1.5886 | 0.9372 | 0.6753 | 1.3006 |
| Weekly hours: 16 | 1.3861 | 1.2298 | 1.5624 | 1.3824 | 1.2265 | 1.5582 | 1.3866 | 1.2302 | 1.5629 | 1.3045 | 1.0255 | 1.6595 |
| Weekly hours: 24 | 1.1933 | 1.071 | 1.3295 | 1.1942 | 1.0719 | 1.3306 | 1.1931 | 1.0708 | 1.3293 | 1.141 | 0.9157 | 1.4217 |
| Weekly hours: 32 | 1.2603 | 1.1329 | 1.4021 | 1.2596 | 1.1323 | 1.4013 | 1.2591 | 1.1318 | 1.4007 | 1.2927 | 1.039 | 1.6085 |
| Community: H02 | 0.906 | 0.674 | 1.218 | 0.9271 | 0.6901 | 1.2453 | 0.9055 | 0.6736 | 1.2173 | 1.061 | 0.6076 | 1.8526 |
| Community: H03 | 0.7069 | 0.5539 | 0.9021 | 0.827 | 0.6474 | 1.0565 | 0.706 | 0.5532 | 0.901 | 0.738 | 0.474 | 1.1492 |
| Community: H04 | 1.2834 | 0.9606 | 1.7147 | 1.2857 | 0.9626 | 1.7172 | 1.2772 | 0.9559 | 1.7066 | 0.8836 | 0.4742 | 1.6465 |
| Community: H05 | 0.6591 | 0.5161 | 0.8418 | 0.6346 | 0.4969 | 0.8104 | 0.6598 | 0.5166 | 0.8427 | 0.6301 | 0.3996 | 0.9936 |
| Community: H06 | 0.7648 | 0.5465 | 1.0702 | 0.7474 | 0.5339 | 1.0461 | 0.7654 | 0.547 | 1.0711 | 0.5787 | 0.308 | 1.0876 |
| Community: H07 | 0.977 | 0.7316 | 1.3046 | 0.9847 | 0.7376 | 1.3144 | 0.9744 | 0.7297 | 1.3013 | 0.5713 | 0.3015 | 1.0827 |
| Community: H08 | 0.6258 | 0.4789 | 0.8177 | 0.6437 | 0.4927 | 0.841 | 0.6243 | 0.4778 | 0.8158 | 0.3081 | 0.1654 | 0.5739 |
| Community: H09 | 0.9496 | 0.7574 | 1.1905 | 0.9364 | 0.7469 | 1.1738 | 0.9497 | 0.7575 | 1.1906 | 0.966 | 0.6366 | 1.4659 |
| Community: H10 | 0.9988 | 0.7227 | 1.3805 | 0.9586 | 0.6933 | 1.3254 | 0.9976 | 0.7218 | 1.3788 | 0.6479 | 0.3059 | 1.3723 |
| Community: H11 | 0.9078 | 0.6766 | 1.2179 | 0.9007 | 0.6714 | 1.2084 | 0.9064 | 0.6756 | 1.2161 | 0.7431 | 0.4226 | 1.3067 |
| Community: H12 | 1.0748 | 0.8482 | 1.3621 | 1.0051 | 0.7928 | 1.2742 | 1.0721 | 0.846 | 1.3586 | 0.9597 | 0.5966 | 1.5436 |
| Community: H13 | 0.9211 | 0.6929 | 1.2244 | 0.893 | 0.6715 | 1.1877 | 0.9196 | 0.6917 | 1.2226 | 0.6751 | 0.3743 | 1.2175 |
| Community: H14 | 0.7626 | 0.5936 | 0.9798 | 0.7512 | 0.5847 | 0.9652 | 0.7634 | 0.5941 | 0.9808 | 0.5397 | 0.3286 | 0.8866 |
| Community: H15 | 1.2464 | 0.9731 | 1.5963 | 1.1995 | 0.9368 | 1.5359 | 1.2473 | 0.9739 | 1.5976 | 0.9911 | 0.5958 | 1.6484 |
| Community: H16 | 0.7811 | 0.5762 | 1.0589 | 0.8007 | 0.591 | 1.0849 | 0.777 | 0.5731 | 1.0534 | 0.5488 | 0.2938 | 1.0253 |
| Community: H17 | 0.5904 | 0.4175 | 0.8348 | 0.5859 | 0.4143 | 0.8285 | 0.5891 | 0.4167 | 0.833 | 0.4415 | 0.2183 | 0.8929 |
| Community: H18 | 0.8715 | 0.6709 | 1.1322 | 0.8482 | 0.6528 | 1.102 | 0.8711 | 0.6705 | 1.1317 | 0.5828 | 0.3349 | 1.0141 |
| Community: H19 | 1.1601 | 0.8903 | 1.5118 | 1.176 | 0.9025 | 1.5325 | 1.1593 | 0.8897 | 1.5108 | 1.1257 | 0.6652 | 1.905 |
| Community: H20 | 1.3525 | 1.0013 | 1.827 | 1.3193 | 0.9765 | 1.7825 | 1.3545 | 1.0028 | 1.8296 | 0.5414 | 0.247 | 1.1866 |
| Community: H21 | 0.6541 | 0.5015 | 0.853 | 0.6304 | 0.4835 | 0.822 | 0.6544 | 0.5018 | 0.8535 | 0.4918 | 0.2929 | 0.8258 |
| Community: H22 | 0.8038 | 0.6227 | 1.0376 | 0.8264 | 0.6403 | 1.0665 | 0.7997 | 0.6195 | 1.0325 | 0.7055 | 0.4226 | 1.1775 |
| Community: H23 | 0.7149 | 0.5291 | 0.9659 | 0.7089 | 0.5247 | 0.9578 | 0.7133 | 0.5279 | 0.9639 | 0.6559 | 0.3689 | 1.1664 |
| Community: H24 | 0.9275 | 0.7276 | 1.1822 | 0.9072 | 0.7118 | 1.1562 | 0.9257 | 0.7262 | 1.18 | 0.807 | 0.5028 | 1.2952 |
| Quarter: 2023 Q2 | 1.2812 | 0.9404 | 1.7455 | 1.282 | 0.941 | 1.7466 | 1.282 | 0.941 | 1.7465 | 2.2443 | 0.9965 | 5.055 |
| Quarter: 2023 Q3 | 1.1395 | 0.8381 | 1.5495 | 1.1589 | 0.8522 | 1.5761 | 1.1406 | 0.8388 | 1.551 | 1.6057 | 0.7621 | 3.3831 |
| Quarter: 2023 Q4 | 1.2364 | 0.9152 | 1.6701 | 1.2666 | 0.9373 | 1.7115 | 1.2375 | 0.9161 | 1.6716 | 1.6252 | 0.8185 | 3.2268 |
| Quarter: 2024 Q1 | 1.0764 | 0.7875 | 1.4714 | 1.1021 | 0.8066 | 1.5059 | 1.0758 | 0.787 | 1.4705 | 1.8092 | 0.9549 | 3.4278 |
| Quarter: 2024 Q2 | 1.1684 | 0.8545 | 1.5974 | 1.201 | 0.8787 | 1.6414 | 1.1674 | 0.8538 | 1.5961 | 1.2325 | 0.6554 | 2.3178 |
| Quarter: 2024 Q3 | 0.8972 | 0.6398 | 1.2581 | 0.9268 | 0.6618 | 1.2981 | 0.8953 | 0.6385 | 1.2555 | 1.0045 | 0.5413 | 1.8639 |
| Quarter: 2024 Q4 | 0.9412 | 0.6588 | 1.3447 | 0.9759 | 0.6839 | 1.3926 | 0.9391 | 0.6572 | 1.3417 | 1.0542 | 0.6176 | 1.7992 |
| Quarter: 2025 Q1 | 0.9314 | 0.6369 | 1.3621 | 0.9824 | 0.6724 | 1.4353 | 0.9292 | 0.6353 | 1.3589 | 0.9784 | 0.6127 | 1.5623 |
| Quarter: 2025 Q2 | 0.8825 | 0.5953 | 1.3084 | 0.9403 | 0.6343 | 1.394 | 0.8792 | 0.593 | 1.3035 | 1.0799 | 0.7011 | 1.6634 |
| Quarter: 2025 Q3 | 0.9427 | 0.6279 | 1.4153 | 1.0039 | 0.67 | 1.5043 | 0.9404 | 0.6263 | 1.4119 | 0.8859 | 0.5713 | 1.3738 |
| Quarter: 2025 Q4 | 0.8861 | 0.5856 | 1.341 | 0.9494 | 0.6283 | 1.4344 | 0.8844 | 0.5844 | 1.3385 | 0.841 | 0.5474 | 1.2922 |
| Quarter: 2026 Q1 | 0.8398 | 0.5448 | 1.2945 | 0.9055 | 0.5889 | 1.3924 | 0.8371 | 0.543 | 1.2903 | 0.7697 | 0.5008 | 1.1831 |
| Quarter: 2026 Q2 | 0.7458 | 0.4788 | 1.1617 | 0.81 | 0.521 | 1.2593 | 0.743 | 0.477 | 1.1574 | 0.6544 | 0.4194 | 1.0211 |
| Quarter: 2026 Q3 | 0.8975 | 0.5763 | 1.3977 | 0.9774 | 0.6287 | 1.5193 | 0.8948 | 0.5746 | 1.3936 |   |   |   |

**Sheet: Lottery**

| The start-order lottery and what happened |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Drawn order: COO memo 2023-041, May 19, 2023. Actual start: community tracker. Turnover = first-year V and I departures per person-year among staff in their first year. |   |   |   |   |   |   |   |   |   |
| Re-drawing the lottery gives start groups this different before the program 32% of the time, so the starting groups were as alike as chance allows. |   |   |   |   |   |   |   |   |   |
| Code | Community | Care type | Drawn start | Actual start | Followed the draw? | Beds | First-year turnover Jan-Jun 2023 | First-year turnover Jul 2023-Mar 2024 | Note |
| H22 | Zumbro Terrace | Skilled nursing | 2023-07-01 | 2023-07-10 | Yes | 116 | 0.6249 | 0.8133 | Lost 3 mentors summer 2025, replaced by Oct |
| H02 | Minnehaha Commons | Assisted living | 2023-07-01 | 2023-07-14 | Yes | 96 | 0.7758 | 0.9994 |   |
| H08 | Wood Lake Residence | Skilled nursing | 2023-07-01 | 2023-07-14 | Yes | 110 | 0.7836 | 0.5112 |   |
| H16 | Black Dog Village | Assisted living | 2023-07-01 | 2023-07-07 | Yes | 100 | 0.8585 | 0.4766 |   |
| H07 | Bassett Creek Village | Assisted living | 2024-01-01 | 2024-01-15 | Yes | 104 | 0.9542 | 0.967 |   |
| H12 | Coon Rapids Riverside | Skilled nursing | 2024-01-01 | 2025-01-13 | NO | 120 | 1.4254 | 1.0204 | ED vacancy Nov 2023 to Oct 2024, nobody to release mentors. Could not start Jan 2024, went with the Jan 2025 communities. |
| H04 | Como Gardens | Assisted living | 2024-01-01 | 2024-01-15 | Yes | 88 | 1.3269 | 1.285 |   |
| H19 | Cannon Valley Home | Skilled nursing | 2024-01-01 | 2024-01-10 | Yes | 76 | 0.9603 | 1.3104 |   |
| H01 | Nokomis Shores | Skilled nursing | 2024-07-01 | 2024-07-11 | Yes | 142 | 1.2905 | 1.3805 |   |
| H11 | Rice Creek Commons | Assisted living | 2024-07-01 | 2024-07-15 | Yes | 92 | 1.4986 | 0.9824 |   |
| H23 | Willow River Place | Assisted living | 2024-07-01 | 2024-07-11 | Yes | 80 | 0.6401 | 0.6885 |   |
| H17 | Dakota Prairie Home | Memory care | 2024-07-01 | 2024-07-08 | Yes | 58 | 0.6128 | 0.7397 |   |
| H09 | Nine Mile Place | Skilled nursing | 2025-01-01 | 2025-01-10 | Yes | 128 | 1.1279 | 0.9108 | Mentor room flooded 2/2025, met in chapel |
| H06 | Summit Hill House | Memory care | 2025-01-01 | 2025-01-08 | Yes | 54 | 0.8341 | 0.7373 |   |
| H14 | Medicine Lake Manor | Skilled nursing | 2025-01-01 | 2025-01-08 | Yes | 98 | 1.2863 | 0.9407 |   |
| H20 | Sauk Rapids Commons | Assisted living | 2025-01-01 | 2025-01-03 | Yes | 84 | 2.6848 | 1.5115 | Community sold to Granite Ridge Care, closing 6/30/2025. FYT ended at closing. |
| H24 | Chippewa Crossing | Skilled nursing | 2025-07-01 | 2025-07-09 | Yes | 102 | 1.1692 | 1.0747 | Coordinator shared with H23 |
| H03 | Victory Terrace | Skilled nursing | 2025-07-01 | 2023-07-10 | NO | 118 | 1.5891 | 0.49 | Moved up at ED request, spring 2023. Exits running very high and they needed help right away. |
| H13 | Elm Creek Terrace | Assisted living | 2025-07-01 | 2025-07-10 | Yes | 110 | 0.6808 | 0.8973 |   |
| H18 | St. Croix Bluffs | Skilled nursing | 2025-07-01 | 2025-07-15 | Yes | 86 | 1.1759 | 1.1747 |   |
| H21 | Kandi Lakes Home | Skilled nursing | 2026-01-01 | 2026-01-09 | Yes | 92 | 0.5783 | 1.0929 |   |
| H10 | Southtown Memory Care | Memory care | 2026-01-01 | 2026-01-09 | Yes | 60 | 1.3254 | 0.825 |   |
| H15 | Kaposia Heights | Skilled nursing | 2026-01-01 | 2026-01-02 | Yes | 90 | 1.0823 | 1.6626 |   |
| H05 | Phalen Ridge | Skilled nursing | 2026-01-01 | 2026-01-15 | Yes | 134 | 0.6078 | 0.7496 | Two mentor cohorts, AM and PM |
| Victory Terrace (H03) was moved up because exits were running high; they then fell. Coon Rapids (H12) also started high and fell by about a quarter over the same months, without FYT. That is why the headline uses drawn dates. |   |   |   |   |   |   |   |   |   |

**Sheet: Lottery range**

| How the headline range was made |   |   |
|---|---|---|
| For each possible true hazard ratio, the share of 4,000 re-drawn lotteries that would look at least as far off as ours (two-sided). Values with p above 0.05 are inside the 95% range. Uses a piecewise-exponential model, which gives 0.827 against the Cox 0.830. |   |   |
| True hazard ratio | p-value | Inside 95% range? |
| 0.64 | 0.001 | No |
| 0.65 | 0.0015 | No |
| 0.66 | 0.002 | No |
| 0.67 | 0.0025 | No |
| 0.68 | 0.006 | No |
| 0.69 | 0.0095 | No |
| 0.7 | 0.0175 | No |
| 0.71 | 0.03 | No |
| 0.72 | 0.043 | No |
| 0.73 | 0.066 | Yes |
| 0.74 | 0.104 | Yes |
| 0.75 | 0.1455 | Yes |
| 0.76 | 0.2139 | Yes |
| 0.77 | 0.2859 | Yes |
| 0.78 | 0.3719 | Yes |
| 0.79 | 0.4764 | Yes |
| 0.8 | 0.5889 | Yes |
| 0.81 | 0.7118 | Yes |
| 0.82 | 0.8348 | Yes |
| 0.83 | 0.9673 | Yes |
| 0.84 | 0.9118 | Yes |
| 0.85 | 0.7758 | Yes |
| 0.86 | 0.6538 | Yes |
| 0.87 | 0.5449 | Yes |
| 0.88 | 0.4414 | Yes |
| 0.89 | 0.3479 | Yes |
| 0.9 | 0.2934 | Yes |
| 0.91 | 0.2369 | Yes |
| 0.92 | 0.1795 | Yes |
| 0.93 | 0.1385 | Yes |
| 0.94 | 0.1025 | Yes |
| 0.95 | 0.0785 | Yes |
| 0.96 | 0.056 | Yes |
| 0.97 | 0.043 | No |
| 0.98 | 0.03 | No |
| 0.99 | 0.023 | No |
| 1 | 0.016 | No |
| 1.01 | 0.0115 | No |
| 1.02 | 0.007 | No |
| 1.03 | 0.0055 | No |
| 1.04 | 0.004 | No |

… (1 more sheets in the original file: Decisions)
