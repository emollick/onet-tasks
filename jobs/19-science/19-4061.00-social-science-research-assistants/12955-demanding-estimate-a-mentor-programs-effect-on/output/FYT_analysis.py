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
    ints = {'Hires', 'Left by 9/30/2026 (V and I codes)', '  of which voluntary', '  of which involuntary', 'Ended by sale of community or death (not turnover)', 'Still employed 9/30/2026', 'Left within 12 months of hire'}
    for k, v in R['profile'].iterrows():
        f = I if k in ints else ('$0.00' if 'pay' in k else '0.00' if 'score' in k else D1 if k.startswith('Mean') else P)
        vals = [v[c] for c in cols]
        if k.startswith('Still employed at 12'): vals[3] = vals[4] = float('nan')
        s.row([k] + [int(x) if k in ints else x for x in vals], [None] + [f] * 6, [None] + [f'prof|{k}|{c}' for c in cols], bold=k == 'Hires')
    u = R['uptake']; s.sub('Take-up, among people employed at day 15 with FYT open and whose 120-day window has closed'); s.head(['Shift at hire', 'Joined', 'Could join', 'Share'])
    s.row(['All', u[0], u[1], f'=B{s.r}/C{s.r}'], [None, I, I, P], [None, None, 'could', 'uptake'])
    for k, v in u[2].iterrows(): s.row([k, v['sum'], v['size'], f'=B{s.r}/C{s.r}'], [None, I, I, P])
    s.sub('Why people left (hires since 1/1/2023, all exits to 9/30/2026)'); s.head(['Code', 'Exits'])
    nm = {'V1': 'V1 Resigned with notice', 'V2': 'V2 Resigned without notice or job abandonment', 'V3': 'V3 Moving away or returning to school', 'V4': 'V4 Retired', 'I1': 'I1 Discharged, attendance', 'I2': 'I2 Discharged, performance or conduct', 'I3': 'I3 Discharged, background check or credential'}
    for k, v in R['reasons'].items(): s.row([nm[k], v], [None, I])

    # ---- timing
    s = Sheet(wb, 'When they left', 'When people left', 'Same hires and columns as the Profile sheet. Counts of V and I separations by days since hire.', [34, 13, 13, 13, 13, 13, 13])
    s.head(['Days since hire', 'All hires'] + cols[1:]); r0 = s.r
    for k, v in R['timing'].iterrows(): s.row([k] + [int(v[c]) for c in cols], [None] + [I] * 6, [None] + [f'tim|{k}|{c}' for c in cols])
    s.row(['Total'] + [f'=SUM({get_column_letter(i)}{r0}:{get_column_letter(i)}{s.r-1})' for i in range(2, 8)], [None] + [I] * 6, [None, 'tim|tot'], bold=True)
    s.row(['Left within 12 months'] + [f'=SUM({get_column_letter(i)}{r0}:{get_column_letter(i)}{r0+4})' for i in range(2, 8)], [None] + [I] * 6, [None, 'tim|12'], bold=True)
    s.row(['Left in days 15 to 90'] + [f'=SUM({get_column_letter(i)}{r0+1}:{get_column_letter(i)}{r0+2})' for i in range(2, 8)], [None] + [I] * 6, [None] + [f'tim|15to90|{c}' for c in cols])
    s.row(['Share of those gone by day 90', f'=SUM(B{r0}:B{r0+2})/B{s.r-2}'], [None, P], [None, 'tim|90'])
    s.sub('Share of all hires still employed (Kaplan-Meier)'); s.head(['Day', 'Still employed', 'Standard error', 'Followed to this day'])
    for k, v in R['km_all'].items(): s.row([f'Day {k}', *v], [None, P, H3, I], [None, f'km|{k}'])

    # ---- retention by year
    s = Sheet(wb, 'Retention by hire year', '12-month retention by hire year', [
        'Share still employed 12 months after hire, Kaplan-Meier. V and I codes count as leaving. People whose community was sold, who died, or who had not reached 12 months by 9/30/2026 are counted up to that day.',
        'The extract has no one who left before 1/1/2023. A 2022 hire is in the file only if he or she lasted into 2023. The slides\' 70% for 2022 is therefore retention among survivors. The corrected 2022 figure counts each 2022 hire only from 1/1/2023 on (delayed entry).'], [26, 13, 13, 13, 13, 13, 15, 15, 15])
    s.head(['Hire year', 'Hires in extract', 'Slide 3 figure, rebuilt', '12-month retention', 'Low (95%)', 'High (95%)', 'Reached 12 months by 9/30/2026', 'Observed at day 14', 'Observed at day 30'])
    for _, v in R['years'].iterrows():
        y = int(v.year); s.row([str(y) + (' (estimate, thin data)' if y == 2022 else ''), int(v.n), v.henry, v.ret, v.lo, v.hi, int(v.complete), int(v.at14), int(v.at30)], [None, I, P, P, P, P, I, I, I], [None, f'y|{y}|n', f'y|{y}|henry', f'y|{y}|ret', f'y|{y}|lo', f'y|{y}|hi', f'y|{y}|comp', f'y|{y}|14'], hl=y == 2022)
    s.note('2022 range: percentile bootstrap over hires. Other years: log-log interval. The 2022 figure leans on a few dozen late-2022 hires for the first weeks, and every exit behind it happened in 2023, so it cannot show whether 2022 was better or worse than 2023. Slide 3 uses January to September hires for 2025.')
    s.sub('The tell-tale: 2022 hires by month, as they appear in the extract'); s.head(['Month hired', 'In extract', 'Still employed at 12 months'])
    for k, v in R['m2022'].iterrows(): s.row([pd.Timestamp(2022, int(k), 1).strftime('%b 2022'), int(v.iloc[0]), v.iloc[1]], [None, I, P], [None, None, f'm22|{k}'])
    s.sub('How much of the rise is FYT?'); s.head(['Hire year', 'Retention before FYT opened (observed)', 'Low (95%)', 'High (95%)', 'Followed to 12 months', 'Model: no FYT', 'Model: FYT as scheduled', 'FYT contribution'])
    ym = {a: (b, c_) for a, b, c_ in R['yrs_model']}
    for _, v in R['years'].iterrows():
        y = int(v.year)
        if y == 2022: continue
        a, b = ym[y]; s.row([str(y), v.unexp, v.ulo, v.uhi, int(v.nun), a, b, f'=G{s.r}-F{s.r}'], [None, P, P, P, I, P, P, P], [None, f'u|{y}', None, None, None, None, None, f'c|{y}'])
    s.row(['2023 to 2025, total rise', f"={ref('y|2025|ret')}-{ref('y|2023|ret')}"], [None, P], [None, 'rise'], bold=True)
    s.row(['  of which FYT', f'=H{s.r-2}-H{s.r-4}'], [None, P], [None, 'risefyt'], bold=True)
    s.note('Observed column: hires followed only while FYT was not scheduled to be open to them, so it shows the trend without the program.')

    # ---- headline
    s = Sheet(wb, 'Headline model', 'Effect of FYT on first-year turnover', [
        'Cox regression of time to leaving within 12 months of hire. FYT counts as open on the LOTTERY schedule, not on who enrolled and not on actual start dates. A person is exposed from day 15 of employment if no more than 120 days in when FYT opened.',
        'Hires at communities already open are compared with hires in the same calendar month at communities still waiting, after removing each community\'s usual level. A hazard ratio of 0.85 means leaving at a 15% lower rate. Standard errors are clustered on 24 communities, t with 23 degrees of freedom.'], [52, 14, 14, 14, 14, 14, 14])
    cH = ['', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p', 'Log hazard ratio', 'Standard error']; s.head(cH)
    tab = M['tab']; r = tab.iloc[0]; hrow = s.r
    s.row(['FYT open (lottery schedule)', f'=EXP(F{hrow})', f'=EXP(F{hrow}-{stats.t.ppf(.975, 23):.6f}*G{hrow})', f'=EXP(F{hrow}+{stats.t.ppf(.975, 23):.6f}*G{hrow})', r.p, r.logHR, r.se], [None, H3, H3, H3, PV, '0.0000', '0.0000'], [None, 'hr', 'lo', 'hi', 'p'], bold=True, hl=True)
    s.row(['Change in rate of leaving', f'=B{hrow}-1', f'=D{hrow}-1', f'=C{hrow}-1'], [None, P, P, P], [None, 'ch', 'chw', 'chb'], bold=True); s.note('In that row the low and high columns run from the smallest to the largest reduction.')
    s.sub('Size of the model'); s.row(['Hires (2022 hires join the clock on 1/1/2023)', M['n_spells']], [None, I], [None, 'nsp']); s.row(['Departures within 12 months', M['n_events']], [None, I], [None, 'nev']); s.row(['Communities', M['G']])
    s.sub('Uncertainty by other routes'); s.head(['', 'Value', 'Low', 'High'])
    s.row([f"Lottery reshuffled {R['n_perm']:,} times: share with an effect at least this large", R['perm_p']], [None, H3], [None, 'perm'])
    s.row([f"Hazard ratio, resampling whole communities ({R['boot']['n']} draws)", f'=B{hrow}', *R['boot']['hr']], [None, H3, H3, H3], [None, None, 'blo', 'bhi'])
    s.sub('Controls (all measured at hire)'); s.head(cH)
    for k, v in tab.iloc[1:].iterrows():
        if k.startswith('Community: H02'): s.sub('Community effects (reference H01)'); s.note('No ranges: clustering by community does not give usable standard errors for the community terms themselves.'); s.head(cH)
        if k.startswith('Community'): s.row([k, v.HR, '', '', '', v.logHR], [None, H3, H3, H3, H3, '0.0000']); continue
        if k.startswith('Month: 2023-02'): s.sub('Calendar month effects (reference January 2023)'); s.head(cH)
        s.row([k, v.HR, v.lo, v.hi, v.p, v.logHR, v.se], [None, H3, H3, H3, PV, '0.0000', '0.0000'])
    s.note('Reference person: dietary/universal aide, day shift, 40 hours, no prior care experience, age 35. Pay at hire has the $1.25 general increase of 7/1/2024 taken out, so it compares people, not dates.')

    # ---- translation
    s = Sheet(wb, '12 months and people', 'What the headline means at 12 months and in departures', [
        'Starts from what is observed now, with FYT running, and works back to what retention would be without it. Change a yellow cell and the rest follows.',
        'Method: retention without FYT = S14 x (S365 / S14) ^ (1 / hazard ratio). The first 14 days are left alone because no one can have joined.'], [66, 15, 15, 15])
    s.head(['', 'Estimate', 'Low effect', 'High effect']); a = s.r
    s.row(['Hazard ratio', f"={ref('hr')}", f"={ref('hi')}", f"={ref('lo')}"], [None, H3, H3, H3])
    s.row(['Still employed at day 14, FYT communities, 10/1/2025 to 9/30/2026', T['S14'], f'=B{a+1}', f'=B{a+1}'], [None, P, P, P], hl=True)
    s.row(['Still employed at 12 months with FYT, same period', T['S1'], f'=B{a+2}', f'=B{a+2}'], [None, P, P, P], [None, 's1'], hl=True)
    s.row(['Still employed at 12 months without FYT'] + [f'={c_}{a+1}*({c_}{a+2}/{c_}{a+1})^(1/{c_}{a})' for c_ in 'BCD'], [None, P, P, P], [None, 's0', 's0lo', 's0hi'])
    s.row(['Gain in 12-month retention'] + [f'={c_}{a+2}-{c_}{a+3}' for c_ in 'BCD'], [None, P, P, P], [None, 'g', 'glo', 'ghi'], bold=True)
    s.row(['New direct-care hires a year, the 23 communities now running FYT (10/1/2025 to 9/30/2026)', T['N'], f'=B{a+5}', f'=B{a+5}'], [None, I, I, I], [None, 'N'], hl=True)
    s.row(['Departures prevented a year (within 12 months of hire)'] + [f'={c_}{a+4}*{c_}{a+5}' for c_ in 'BCD'], [None, D1, D1, D1], [None, 'pv', 'pvlo', 'pvhi'], bold=True)
    s.row(['New hires per departure prevented'] + [f'=1/{c_}{a+4}' for c_ in 'BCD'], [None, D1, D1, D1], [None, 'nnt'])
    s.sub('Cost per departure prevented, if the grant is $1.2 million over three years'); s.head(['', 'Estimate', 'Low effect', 'High effect'])
    q = s.r; s.row(['Grant dollars a year', '=1200000/3', f'=B{q}', f'=B{q}'], [None, '$#,##0'] + ['$#,##0'] * 2, hl=True)
    s.row(['Grant dollars per departure prevented'] + [f'={c_}{q}/{c_}{a+6}' for c_ in 'BCD'], [None] + ['$#,##0'] * 3, [None, 'cost', 'costhi', 'costlo'])
    s.note('Grant dollars only. Uses the amount in the foundation\'s email of 11/5/2026. Company costs are not in these files.')
    s.sub('Checks on that arithmetic'); s.head(['', 'Estimate', 'Low', 'High'])
    bt = R['boot']; s.row([f"Gain in retention, resampling whole communities ({bt['n']} draws, all steps)", f'=B{a+4}', *bt['gain']], [None, P, P, P]); s.row(['Departures prevented, same', f'=B{a+6}', *bt['prevented']], [None, D1, D1, D1])
    s.row(['Gain in retention, predicted person by person from the Cox model for the same hires', R['std'][1] - R['std'][0]], [None, P]); s.row(['Departures prevented, same', R['std'][2]], [None, D1])
    s.row([f"Gain in retention, plain linear comparison of hires at open and waiting communities (n = {R['lpm'][3]:,})", *R['lpm'][:3]], [None, P, P, P], [None, 'lpm', 'lpmlo', 'lpmhi'])
    s.row(['Hires in the two earlier years, same 23 communities (to 9/30/2024, to 9/30/2025)', T['N_prev'][2024], T['N_prev'][2025]], [None, I, I])
    s.sub('Departures prevented so far, July 2023 to 9/30/2026'); s.head(['', 'Estimate', 'Low effect', 'High effect'])
    s.row(['This analysis: first-year departures prevented to date, all hires with FYT open to them', *R['todate']], [None, D1, D1, D1], [None, 'td', 'tdlo', 'tdhi']); s.row(['Slide 5: 753 graduates x 43.6 points', '=753*0.436'], [None, D1], [None, 'h328'])
    s.note('"Prevented" means the person was still employed 12 months after hire (or on 9/30/2026 if sooner) and would not have been. Some of them leave later. Sauk Rapids Commons (H20) was sold on 6/30/2025, so 23 communities run FYT, not 24.')

    # ---- shift
    s = Sheet(wb, 'Shift', 'Does FYT work better on evenings and nights?', 'The question is whether the two effects differ, so the test is on the difference. One group passing a significance test and the other missing it is not evidence that they differ.', [60, 13, 13, 13, 13])
    s.head(['FYT effect by shift at hire (one model, all controls)', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p']); F5 = [None, H3, H3, H3, PV]
    def hr(l, v, k=None, **kw): s.row([l, v.HR, v.lo, v.hi, v.p], F5, [None] + ([f'{k}', f'{k}lo', f'{k}hi', f'{k}p'] if k else [None]), **kw)
    hr('Day', sh['Day'], 'sD'); hr('Evening and night together', sh['Evening and night'], 'sEN'); hr('Evening', sh['Evening'], 'sE'); hr('Night', sh['Night'], 'sN')
    s.sub('Is the difference real?'); s.head(['Ratio of effects (1.00 = same effect)', 'Ratio', 'Low (95%)', 'High (95%)', 'p'])
    hr('Evening/night against day', sh['ratio'], 'rt', bold=True, hl=True); hr('Same, every control allowed to differ by shift', sh['ratio, every control allowed to differ'], 'rta'); hr('Same, actual start dates', sh['ratio, actual dates'])
    hr('Evening against day', sh['Evening vs day'], 'red'); hr('Night against day', sh['Night vs day'], 'rnd'); s.row(['All three shifts equal (joint test)', '', '', '', sh['joint_p']], F5, [None, None, None, None, 'jp'])
    s.note('The joint test is borderline, and the reason is evenings alone. Nights look like days. That pattern was not predicted by anyone, it rests on 24 communities, and it does not support an evening-and-night program. It is worth a look once more hires reach 12 months.')
    s.sub('Separate regression for each group, as on slide 4'); s.head(['', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p'])
    for l, k in (('Evening and night, actual start dates', 'sep actual EN'), ('Day, actual start dates', 'sep actual Day'), ('Evening and night, lottery schedule', 'sep sched EN'), ('Day, lottery schedule', 'sep sched Day')): hr(l, sh[k], k)
    s.note('Slide 4 reports 31% and 16%. The slides do not give the model, and I could not match both figures exactly. Of the versions tried, actual start dates with community and month controls came closest.')
    s.sub('What an evening-and-night-only grant would leave out'); s.head(['', 'Day', 'Evening', 'Night', 'All']); r0 = s.r
    s.row(['New hires, 10/1/2025 to 9/30/2026', *[int(T['shift'][k]) for k in ('Day', 'Evening', 'Night')], f'=SUM(B{r0}:D{r0})'], [None, I, I, I, I]); s.row(['Share of hires'] + [f'={c_}{r0}/$E{r0}' for c_ in 'BCDE'], [None, P, P, P, P], [None, 'dayshare'])
    s.row(['12-month retention with FYT'] + [T['byshift'][k][1] for k in ('Day', 'Evening', 'Night')], [None, P, P, P]); s.row(['Still employed at day 14'] + [T['byshift'][k][0] for k in ('Day', 'Evening', 'Night')], [None, P, P, P])
    s.row(['Departures prevented a year if the effect is the same on every shift'] + [f"={c_}{r0}*({c_}{r0+2}-{c_}{r0+3}*({c_}{r0+2}/{c_}{r0+3})^(1/{ref('hr')}))" for c_ in 'BCD'] + [f'=SUM(B{s.r}:D{s.r})'], [None, D1, D1, D1, D1], [None, 'dayprev'])
    s.row(['Departures prevented a year using each shift\'s own estimate'] + [f"={c_}{r0}*({c_}{r0+2}-{c_}{r0+3}*({c_}{r0+2}/{c_}{r0+3})^(1/{ref(k)}))" for c_, k in zip('BCD', ('sD', 'sE', 'sN'))] + [f'=SUM(B{s.r}:D{s.r})'], [None, D1, D1, D1, D1], [None, 'dayprev2', None, 'nightprev2'])
    s.sub('Turnover by shift, whether or not FYT is open'); s.head(['Against day shift', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p'])
    for k, v in sh['shift_main'].iterrows(): hr(k, v)
    s.note('Evening and night hires leave faster than day hires in general. That is a separate fact from whether FYT helps them more.')

    # ---- checks
    s = Sheet(wb, 'Checks', 'Checks on the headline', 'Each row reruns the headline model with one thing changed.', [26, 58, 12, 12, 12, 10, 11, 11, 62]); s.head(['Group', 'Version', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p', 'Departures', 'Hires', 'Note'])
    for k, v in R['checks'].iterrows(): s.row([v.group, v.check, v.HR, v.lo, v.hi, v.p, v.events, v.spells, v.note], [None, None, H3, H3, H3, PV, I, I, None], [None, None, f'k{k}', f'k{k}lo', f'k{k}hi', f'k{k}p'], hl=k == 0)
    s.sub('Leave one community out'); s.head(['Dropped', 'Community', 'Hazard ratio', 'Low (95%)', 'High (95%)', 'p'])
    L = s.r
    for x in R['loo']: s.row(list(x), [None, None, H3, H3, H3, PV])
    s.row(['Smallest', '', f'=MIN(C{L}:C{L+23})'], [None, None, H3], [None, None, 'lmin'], bold=True); s.row(['Largest', '', f'=MAX(C{L}:C{L+23})'], [None, None, H3], [None, None, 'lmax'], bold=True)

    # ---- pulse
    pd_, fx, ph = R['pulse_desc'], R['pulse_fx'], R['pulse_hr']
    s = Sheet(wb, 'Pulse score', 'Why the 90-day pulse score is not in the headline', 'The pulse is measured after FYT has started, only on people who are still here on day 90, and only if they answer.', [74, 14, 14, 14])
    s.head(['', 'Value', 'Low (95%)', 'High (95%)'])
    s.row(['Hires since 1/1/2023', pd_['allh'][1]], [None, I]); s.row(['With a pulse score', pd_['allh'][0]], [None, I]); s.row(['Share of hires with a score', f'=B{s.r-1}/B{s.r-2}'], [None, P], [None, 'psh'])
    s.row(['Share answering, of those employed at day 90', pd_['resp'][0] / pd_['resp'][1]], [None, P]); s.row(['First-year departures since 1/1/2023', pd_['pre90'][1]], [None, I]); s.row(['  of which before day 90, so never surveyed', pd_['pre90'][0]], [None, I]); s.row(['  share', f'=B{s.r-1}/B{s.r-2}'], [None, P], [None, 'ppre'])
    s.row(['Change in pulse score where FYT was open (1 to 5 scale)', *fx], [None, '0.00', '0.00', '0.00'], [None, 'pfx', 'pfxlo', 'pfxhi'], hl=True); s.row(['Hazard ratio per point of pulse score, after day 90', ph.HR, ph.lo, ph.hi], [None, H3, H3, H3], [None, 'phr'])
    cI = R['checks'].set_index('check'); ix = {x: i for i, x in enumerate(R['checks'].check)}; a1, a2 = ix['Pulse respondents after day 90, WITHOUT pulse score'], ix['Pulse respondents after day 90, WITH pulse score']
    s.row(['FYT hazard ratio among pulse respondents, pulse NOT controlled'] + [f"={ref(f'k{a1}{x}')}" for x in ('', 'lo', 'hi')], [None, H3, H3, H3], [None, 'pno']); s.row(['FYT hazard ratio among the same people, pulse controlled'] + [f"={ref(f'k{a2}{x}')}" for x in ('', 'lo', 'hi')], [None, H3, H3, H3], [None, 'pyes'])
    s.row(['Mean pulse, joined', pd_['joined']], [None, '0.00']); s.row(['Mean pulse, could have joined and did not', pd_['non']], [None, '0.00'])
    s.note('FYT raises the score, and a higher score goes with staying. Controlling for it takes away part of what FYT does. The score is a good early outcome to show the panel, not a control.')

    # ---- bridge
    s = Sheet(wb, 'Bridge to the slides', 'From 44 points to the headline', 'Slide 2 rebuilt, then the same people compared on equal terms. Hires from 7/1/2023 to 9/30/2025, retention counted as on the slide.', [78, 12, 14, 14])
    s.head(['', 'People', 'Still here at 12 months']); s.row(['FYT graduates (slide 2)', *B['grad']], [None, I, P], [None, 'gn', 'gr']); s.row(['Never enrolled (slide 2)', *B['never']], [None, I, P], [None, 'nn', 'nr']); s.row(['Gap', '', f'=C{s.r-2}-C{s.r-1}'], [None, I, P], [None, None, 'gap'], bold=True)
    s.sub('Reason 1. Graduates had to last about seven months to be counted'); s.head(['', 'Value'])
    s.row(['Days from hire to graduation: fastest', B['ht'][0]], [None, I], [None, 'htmin']); s.row(['Days from hire to graduation: median', B['ht'][1]], [None, I], [None, 'htmed'])
    s.row(['Never enrolled: share gone before the fastest graduation day', B['never_gone_min']], [None, P], [None, 'ngone']); s.row(['Never enrolled: people who left before day 15, when sign-up opens', B['never_gone15']], [None, I])
    s.head(['Only people who reached the median graduation day', 'People', 'Still here at 12 months']); s.row(['FYT graduates', *B['grad_at_med']], [None, I, P], [None, None, 'g218']); s.row(['Never enrolled', *B['never_at_med']], [None, I, P], [None, None, 'n218']); s.row(['Gap', '', f'=C{s.r-2}-C{s.r-1}'], [None, I, P], [None, None, 'gap218'], bold=True)
    s.row(['Finished the six months but did not graduate (under 10 sessions)', *B['nongrad']], [None, I, P], [None, None, 'ngr'])
    s.note('People who missed the graduation bar stayed at least as well as graduates. What both groups share is lasting long enough to finish.')
    s.sub('Reason 2. Joining is voluntary, and supervisors invite people they think will do well'); s.head(['', 'Hazard ratio', 'Low (95%)', 'High (95%)'])
    j = B['joiners']; s.row(['Everyone who joined, from the day they signed, against everyone who had not', j.HR, j.lo, j.hi], [None, H3, H3, H3], [None, 'jhr']); s.row(['FYT open against not yet open, everyone counted (headline)'] + [f"={ref(k)}" for k in ('hr', 'lo', 'hi')], [None, H3, H3, H3], bold=True)
    s.note('The first row mixes the program with who signs up. Only the second is protected by the lottery. It counts non-joiners too, so some of the gap between the rows is real benefit to joiners and some is selection. These data cannot split it cleanly.')
    s.sub('Reason 3. Most of the comparison group never had the choice'); s.head(['', 'People']); s.row(['Never enrolled', B['never'][0]], [None, I]); s.row(['  FYT not open at their community in their first 120 days', B['never_notopen']], [None, I]); s.row(['  Share', f'=B{s.r-1}/B{s.r-2}'], [None, P], [None, 'nnot'])
    s.note('They were mostly hired earlier, when turnover was higher everywhere.')

    # ---- communities
    s = Sheet(wb, 'Communities', 'Start dates: drawn and actual', 'Lottery order from memo COO-2023-041. Scheduled opening is the median actual start of the communities in that group that kept to the order.', [8, 26, 9, 14, 14, 16, 10, 10, 16, 14])
    s.head(['Code', 'Community', 'Group drawn', 'Scheduled opening', 'Actual opening', 'On schedule?', 'Hires since 1/1/2023', 'Joined', 'First-year exits per 100 person-years, Jan to Jun 2023', 'Exits behind that rate'])
    for k, v in R['comm'].iterrows():
        off = k in OFF_SCHEDULE; s.row([k, v['name'], int(v.group), v.sched, v.actual, {'H03': 'No: ran with group 1', 'H12': 'No: ran with group 4'}.get(k, 'Yes'), int(v.hires), int(v.joined), v.rate, int(v.ev)], [None, None, I, DT, DT, None, I, I, '0', I], [None] * 8 + [f'rate|{k}'], hl=off)
    s.row(['', 'All 24', '', '', '', '', f'=SUM(G{s.r-24}:G{s.r-1})', f'=SUM(H{s.r-24}:H{s.r-1})', 100 * R['comm'].ev.sum() / R['comm'].pt.sum(), int(R['comm'].ev.sum())], [None, None, None, None, None, None, I, I, '0', I], [None] * 8 + ['rate|all'], bold=True)

    # ---- decisions
    s = Sheet(wb, 'Decisions and data', 'Judgment calls and data checks', 'Calls made without a chance to ask.', [44, 70, 60]); s.head(['Question', 'What was done', 'Why'])
    for x in [
        ('Who counts as treated', 'Everyone hired where FYT was open, whether or not they joined', 'Joining is voluntary. Comparing communities keeps the lottery\'s fairness'),
        ('Victory Terrace (H03) and Coon Rapids (H12)', 'Kept in the group they were drawn in (5 and 2), not the one they ran in (1 and 4)', 'H03 moved up because exits were high; high rates tend to fall anyway. H12 waited because it had no ED. Both reasons are tied to turnover'),
        ('2022 hires', 'Counted only from 1/1/2023', 'Anyone who left earlier is missing from the extract'),
        ('Sauk Rapids (H20)', 'Kept. The 66 people moved to the new owner stop being followed on 6/30/2025 and are not turnover. Left out of the annual departures figure', 'Data dictionary: N codes are not turnover. The community is gone'),
        ('Pay', 'Pay at hire, with the 7/1/2024 general increase removed for later hires', 'Current pay includes step increases earned by staying'),
        ('Hours', 'Hours at hire', 'Current hours reflect who stayed'),
        ('Pulse score', 'Reported on its own sheet, left out of the headline', 'See Pulse score sheet'),
        ('Rehires', 'Each spell is a separate hire', 'The program manual lets rehires join on the same terms'),
        ('Transfers', 'Analysed under the community at hire', 'Later moves could be a result of the program'),
        ('Blank care experience', 'Own category', 'Application not on file'),
        ('Still employed at 12 months', 'Employed on day 365 after hire', ''),
        ('People who signed up after opening day but were hired before it', 'Counted as exposed from opening day if no more than 120 days in', 'Program manual, section 2'),
    ]: s.row(list(x))
    s.sub('Data checks'); s.head(['Check', 'Result', 'Note'])
    for x in R['qa']: s.row([x[0], x[1], x[2]], [None, I, None], [None, 'n3' if 'N3' in x[0] else None])
    for rr in range(s.r - len(R['qa']), s.r): s.ws.cell(rr, 2).alignment = Alignment(horizontal='left', vertical='top')

    s = Sheet(wb, 'Lottery reshuffles', 'Headline estimate under reshuffled lotteries', f"Log hazard ratio from {R['n_perm']:,} random reorderings of the 24 communities. The real lottery gave the value in B4.", [22, 16]); s.row(['Real lottery', M['b'][0]], [None, '0.0000'], bold=True); s.head(['Draw', 'Log hazard ratio'])
    for i, x in enumerate(R['perm'], 1): s.row([i, x], [None, '0.0000'])

    # ---- memo index
    cn = lambda n: f"k{ix[n]}"
    rows = MEMO_ROWS(cn)
    memo.head(['As written in the memo', 'What it is', 'Value', 'Sheet', 'Cell', 'Note'])
    for x in rows:
        if len(x) == 1: memo.sub(x[0]); continue
        said, lab, key, note = x; t, a_, f = Sheet.keys[key]
        if said == 'PERM': said = f"{100 * R['perm_p']:.1f}%"
        memo.row([said, lab, f"='{t}'!{a_}", t, a_, note], [None, None, f, None, None, None]); q = memo.r - 1
        memo.ws.cell(q, 4).hyperlink = f"#'{t}'!{a_}"; memo.ws.cell(q, 4).font = font(color='0B5CAD', underline='single'); memo.ws.cell(q, 5).alignment = Alignment(horizontal='center', vertical='top')
    memo.ws.freeze_panes = 'A5'
    wb.save(path)
    # store calculated values so viewers that do not recalculate still show numbers
    import shutil, subprocess, tempfile
    if shutil.which('soffice'):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(['soffice', '--headless', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', tmp, path], capture_output=True)
            f = os.path.join(tmp, os.path.basename(path))
            if os.path.exists(f): shutil.copy(f, path)
    print('wrote', path)


def MEMO_ROWS(cn):
    """(as written in the memo, what it is, key of the source cell, note). One-item tuples are section headings."""
    p = lambda a, b: f'prof|{a}|{b}'
    HRN = '1 minus the hazard ratio'
    out = [
        ('Answers',),
        ('15%', 'Lower rate of leaving with FYT open', 'ch', 'Shown as a change, so negative'), ('3%', '  low end of range', 'chw', ''), ('25%', '  high end of range', 'chb', ''),
        ('four in ten', 'Take-up among those who could join', 'uptake', '57% join, so 43% do not'),
        ('61 of 100', 'Still here at 12 months with FYT', 's1', 'Observed, year to 9/30/2026'), ('about 57', 'Still here at 12 months without FYT', 's0', 'Worked back from the hazard ratio'),
        ('about 1,430', 'New hires a year, 23 communities', 'N', ''), ('roughly 65', 'Departures prevented a year', 'pv', 'Rounded to the nearest 5'), ('about 10', '  low end of range', 'pvlo', ''), ('about 120', '  high end of range', 'pvhi', ''),
        ('14 points', 'Rise in retention, 2023 to 2025 hires', 'rise', ''), ('about 3', '  of which FYT', 'risefyt', 'From the model'),
        ('Retention by hire year',)]
    for y, v, lo, hi, sl in ((2022, '42%', '35', '48', '70%'), (2023, '45%', '42', '47', '45%'), (2024, '54%', '51', '56', '54%'), (2025, '59%', '56', '62', '59%')):
        out += [(v, f'{y} hires, 12-month retention', f'y|{y}|ret', 'Estimate, counted from 1/1/2023' if y == 2022 else ''), (lo, '  low end of range', f'y|{y}|lo', ''), (hi, '  high end of range', f'y|{y}|hi', ''), (sl, f'  {y} on slide 3', f'y|{y}|henry', 'January to September hires' if y == 2025 else '')]
    out.append(('Who was hired, who joined, who left',))
    who = (('All', 'all'), ('Joined', 'joined'), ('Did not join', 'could join, did not'), ('Not open', 'FYT not open to them'))
    for lab, key, vals in (('Hires', 'Hires', ('5,575', '1,790', '1,239', '2,175')), ('Average age at hire', 'Mean age at hire', ('35', '35', '35', '34')), ('Prior care experience', 'Prior care experience (of those known)', ('42%', '46%', '39%', '42%')),
                           ('Evening or night', 'Evening or night shift', ('53%', '53%', '53%', '52%')), ('40 hours a week', '40 hours a week at hire', ('42%', '43%', '38%', '42%')),
                           ('Left in days 0 to 14', 'tim|Days 0 to 14', ('298', '0', '0', '162')), ('Left in days 15 to 90', 'tim|15to90', ('1,098', '121', '385', '592')), ('Left in days 91 to 180', 'tim|Days 91 to 180', ('545', '125', '149', '271')), ('Left in day 181 to 12 months', 'tim|Days 181 to 364', ('424', '130', '95', '199')),
                           ('Left within 12 months', 'Left within 12 months of hire', ('2,365', '376', '629', '1,224')), ('Still here at 12 months', 'Still employed at 12 months (Kaplan-Meier)', ('53%', '74%', '47%', '44%'))):
        out += [(v, f'{lab}: {w[1]}', f'{key}|{w[0]}' if key.startswith('tim|') else p(key, w[0]), '') for v, w in zip(vals, who)]
    out += [
        ('136', 'Left before day 15 where FYT was open', p('Hires', 'Left before day 15'), ''), ('235', 'Still inside the sign-up window', p('Hires', 'Still in window'), ''), ('3,030', 'Left by 9/30/2026', p('Left by 9/30/2026 (V and I codes)', 'All'), ''), ('59%', 'Share of first-year leavers gone by day 90', 'tim|90', ''),
        ('Why our number is not Henry\'s',),
        ('about seven months', 'Median days from hire to graduation', 'htmed', '218 days; fastest was 189'), ('nearly half', 'Never enrolled, gone before the fastest graduation', 'ngone', ''), ('day 218', 'Typical graduation day', 'htmed', ''),
        ('88%', 'Graduates reaching 12 months, of those here on day 218', 'g218', ''), ('87%', 'Never enrolled reaching 12 months, of those here on day 218', 'n218', ''), ('63%', 'Never enrolled, FYT not open to them', 'nnot', ''), ('328', 'Slide 5 departures avoided', 'h328', ''), ('about 130', 'Departures prevented to date', 'td', ''), ('about 25', '  low end of range', 'tdlo', ''), ('230', '  high end of range', 'tdhi', ''),
        ('The shift question',)]
    for lab, k_, v in (('Day', 'sD', ('9%', '7% higher', '23%')), ('Evening and night', 'sEN', ('19%', '4%', '31%')), ('Evening only', 'sE', ('24%', '9%', '37%')), ('Night only', 'sN', ('7%', '12% higher', '23%'))):
        out += [(v[0], f'Lower rate of leaving, {lab.lower()}', k_, HRN), (v[1], '  low end of range', k_ + 'hi', HRN), (v[2], '  high end of range', k_ + 'lo', HRN)]
    out += [('p = 0.29', 'Evening and night against day, test of the difference', 'rtp', ''), ('p = 0.05', 'All three shifts equal', 'jp', ''), ('46%', 'Day share of hires', 'dayshare', ''), ('about 29', 'Day departures prevented a year, same effect on every shift', 'dayprev', ''), ('How sure I am',)]
    for lab, nm, v in (('Only the 22 communities that kept to the order', 'Communities drawn and run on schedule only (drop H03 and H12)', ('18%', '7%', '28%')), ('Each start group against communities not yet open', 'Each wave against communities not yet open (stacked)', ('14%', '3%', '24%')),
                       ('Hires from 2023 on only', 'Hires from 1/1/2023 only', ('16%', '5%', '26%')), ('Actual start dates', 'Actual start dates, all 24', ('22%', '9%', '32%'))):
        out += [(v[0], lab, cn(nm), HRN), (v[1], '  low end of range', cn(nm) + 'hi', HRN), (v[2], '  high end of range', cn(nm) + 'lo', HRN)]
    out += [('PERM', 'Share of reshuffled lotteries with an effect this large', 'perm', ''), ('12%', 'Leaving out one community, smallest effect', 'lmax', HRN), ('17%', 'Leaving out one community, largest effect', 'lmin', HRN),
            ('no clear effect', 'Before day 15', cn('Days 0 to 14, before anyone can join'), '1.00 would be no effect'), ('no clear effect', 'Six months before opening', cn('Six months before scheduled opening'), ''), ('no clear effect', 'Hired too early to join, first year', cn('First-year staff too long-serving to join (over 120 days at opening)'), ''), ('no clear effect', 'Hired too early to join, past first year', cn('Staff past their first year who were never eligible'), ''),
            ('days 15 to 180', 'Hazard ratio, days 15 to 90', cn('Days 15 to 90'), ''), ('days 15 to 180', 'Hazard ratio, days 91 to 180', cn('Days 91 to 180'), ''), ('about the same', 'Hazard ratio, days 181 to 365', cn('Days 181 to 365'), ''),
            ('Calls made',),
            ('exits running high', 'Victory Terrace, first-year exits per 100 person-years, Jan to Jun 2023', 'rate|H03', ''), ('', '  all communities', 'rate|all', ''), ('59%', 'First-year leavers gone before the pulse is sent', 'ppre', ''), ('42%', 'Hires with a pulse score', 'psh', ''), ('0.13', 'FYT effect on the pulse score', 'pfx', ''),
            ('20%', 'Lower rate of leaving, pulse respondents, pulse controlled', 'pyes', HRN), ('27%', 'Same people, pulse not controlled', 'pno', HRN), ('66', 'Sauk Rapids staff moved to the new owner', 'n3', ''),
            ('Before you reply',), ('about $6,100', 'Grant dollars per departure prevented', 'cost', ''), ('$3,300', '  at the high end of the effect', 'costlo', ''), ('$33,000', '  at the low end of the effect', 'costhi', '')]
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--inputs', default='inputs'); ap.add_argument('--out', default='output'); ap.add_argument('--quick', action='store_true')
    A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
    R = analyse(A.inputs, *((49, 49) if A.quick else (1999, 999)))
    write_workbook(R, os.path.join(A.out, 'FYT_results_workbook.xlsx'))
