"""
Harmon Mills District - daily yield model (Engineering Standard ES-12, Issue 4, Sections 2 to 4)

What it does
  Runs a daily water balance of Stillwell Reservoir, and of Kessler Quarry where it is in the
  scenario, over the full Tannery Brook gage record (1 Oct 1954 to 30 Sep 2025, 25,933 days).
  Yield is found by bisection: the largest annual average raw-water demand met on every day with
  no day below the drought reserve (15 percent of usable storage) in either store.

How to run
  python Harmon_Mills_yield_model.py --inputs <folder with the source files> [--csv results.csv]
  Needs numpy, pandas, openpyxl (and scipy for the one upper-bound check, --bound).
  Reads: Tannery_Brook_daily_flow_WY1955-2025.csv, Stillwell_Reservoir_capacity_survey_2023.xlsx
  Under one minute on an ordinary computer.

Units: mgd and million gallons (MG) as raw water unless a name ends in _fin (finished water).
       Finished water x 1.04 = raw water. 1 cfs = 0.6463 mgd.

Order of calculation each day
  1 demand = annual average x monthly factor
  2 purchased water and Hudson water come off the demand first (converted to raw)
  3 valley wells, or brook water piped straight to the plant, come off next
  4 quarry draw, by the sharing rule below
  5 Stillwell supplies the rest, up to the limit on its taking
  6 each store: end = start + inflow + water brought in - evaporation - release - taking; spill above full
Hudson rule (Alternative C)
  One 1.2 mgd unit while Stillwell is over 90 percent of usable storage, all three otherwise.
Sharing rule (two stores)
  Each day draw so that Stillwell and the quarry end the day the same percent full (percent of the
  storage above reserve), within the limits of the quarry pumps. While Stillwell is full, take
  nothing from the quarry except brook water it has no room to store.
"""
import argparse, bisect, os
import numpy as np, pandas as pd, openpyxl

CFS = 0.6463                                   # mgd per cfs (ES-12 s.3)
USE = 1.04                                     # raw per finished (Demand forecast, Basis)
DA_RES, DA_GAGE, DA_INTAKE = 14.8, 19.2, 18.1  # square miles
RESERVE = 0.15                                 # drought reserve (ES-12 s.2)
MGIN = 43560*7.48052/12/1e6                    # MG per acre-inch
#            Jan   Feb   Mar   Apr   May   Jun   Jul   Aug   Sep   Oct   Nov   Dec
PATTERN = [0,.90,  .89,  .90,  .94, 1.04, 1.16, 1.22, 1.18, 1.05,  .95,  .89,  .88]
EVAP_IN = [0, 0,   0,    0,    .4,  1.4,  2.6,  3.4,  2.9,  1.5,   .5,   0,    0]
PASSBY  = [0,13,  13,   26,   26,   18,   11,   8,    7,    7,     9,   14,   14]     # DEC letter 18 Feb 2026
APP_B   = [0, 6.5, 6.5,  9,    9,    7,    5,    4,    4,    4,     5,   6.5,  6.5]   # WWA 11,406 Appendix B
COND8 = 2.0                                                                          # WWA 11,406 Condition 8
Q_EL  = [540,550,560,570,580,590,600,610,620,630,640,645]                             # Kessler Sheet R-3;
Q_AC  = [21.0,21.8,22.7,23.5,24.4,25.2,26.0,26.9,27.7,28.6,29.4,29.8]                  # El. 645 extended by hand,
Q_MG  = [0,70,142,218,296,376,460,546,635,727,821,869.2]                               # used in S11 and S12 only

def lin(x, X, Y):
    "straight-line interpolation, held at the ends"
    j = bisect.bisect_right(X, x)
    if j <= 0: return Y[0]
    if j >= len(X): return Y[-1]
    return Y[j-1] + (Y[j]-Y[j-1])*(x-X[j-1])/(X[j]-X[j-1])

def load(folder):
    g = pd.read_csv(os.path.join(folder,'Tannery_Brook_daily_flow_WY1955-2025.csv'), comment='#', parse_dates=['date'])
    assert g.discharge_cfs.notna().all() and (g.date.diff().dropna().dt.days == 1).all(), 'gap in gage record'
    wb = openpyxl.load_workbook(os.path.join(folder,'Stillwell_Reservoir_capacity_survey_2023.xlsx'), data_only=True)
    n = [r[:3] for r in wb['Rating 2023'].iter_rows(min_row=5, values_only=True) if isinstance(r[0], (int,float))]
    o = [r[:2] for r in wb['Rating 1931'].iter_rows(min_row=4, values_only=True) if isinstance(r[0], (int,float))]
    el, ac, mg = map(list, zip(*n)); oel, omg = map(list, zip(*o))
    return dict(g=g, q=g.discharge_cfs.tolist(), m=g.date.dt.month.tolist(), dim=g.date.dt.days_in_month.tolist(),
                r2023=(el, ac, mg), r1931=(oel, [lin(e, el, ac) for e in oel], omg))

BASE = dict(
    rating='r2023', crest=612, low=588,        # capacity table, normal pool, lowest plant intake
    release='C8',                              # 'C8' = 2.0 cfs always; 'AB' = Appendix B
    still_max=8.32,                            # largest day's taking from Stillwell: plant 8.0 x 1.04 (permit limit is 8.5)
    brook=None,                                # None, 'reservoir', 'plant' (direct, no storage) or 'quarry'
    brook_max=8.0, quarry_low=560, quarry_top=640, quarry_max=4.16, quarry_loss=0.0,
    firm_fin=0.0, inter_fin=0.0, trigger=6.0,  # WRJWA purchase, finished mgd; trigger cfs
    hudson_fin=0.0, hudson_min_fin=None, hudson_on=1.0,
    wells=0.0, wells_stream=1.0,               # valley wells raw mgd; share of pumping lost by Cobble Kill
    evap=True, start=None, end=None)

def run(D, Y, trace=False, **kw):
    "One pass of the record at annual average raw demand Y (mgd)."
    s = dict(BASE); s.update(kw)
    el, ac, mg = D[s['rating']]; Q, M, DIM = D['q'], D['m'], D['dim']
    dates = D['g'].date
    i0 = 0 if s['start'] is None else int((dates == s['start']).idxmax())
    i1 = len(Q) if s['end'] is None else int((dates == s['end']).idxmax())+1
    cap, dead = lin(s['crest'], el, mg), lin(s['low'], el, mg)
    res = dead + RESERVE*(cap-dead); a = cap-res
    qcap, qdead = lin(s['quarry_top'], Q_EL, Q_MG), lin(s['quarry_low'], Q_EL, Q_MG)
    qres = qdead + RESERVE*(qcap-qdead); b = qcap-qres
    quarry = s['brook'] == 'quarry'
    S, K = cap, (qcap if quarry else 0.0)
    ok = True; minS = minK = 1e9; iS = i0; why = ''
    last30 = []; tot30 = 0.0; suspended = False; good = 0; rows = []
    for t in range(i0, i1):
        q, m, dm = Q[t], M[t], DIM[t]
        inflow = q*DA_RES/DA_GAGE*CFS
        demand = Y*PATTERN[m]
        release = COND8*CFS if s['release'] == 'C8' else min(APP_B[m]*CFS, inflow)
        ev = EVAP_IN[m]/dm*MGIN if s['evap'] else 0.0
        avail = min(s['brook_max'], max(0.0, q*DA_INTAKE/DA_GAGE-PASSBY[m])*CFS) if s['brook'] else 0.0
        need = demand
        buy = min(need, s['firm_fin']*USE + (0 if suspended else s['inter_fin']*USE)); need -= buy
        if s['hudson_fin']:
            h = s['hudson_fin']
            if s['hudson_min_fin'] is not None and S > dead + s['hudson_on']*(cap-dead):
                h = min(h, max(s['hudson_min_fin'], (need-s['still_max'])/USE))     # one unit, more if Stillwell is at its limit
            h = min(need, h*USE); need -= h
        else: h = 0.0
        if s['wells']:
            w = min(need, s['wells']); need -= w; release += w*s['wells_stream']
        toRes = direct = X = T = 0.0
        if s['brook'] == 'reservoir': toRes = T = avail
        elif s['brook'] == 'plant': direct = T = min(avail, need); need -= direct
        elif quarry:
            qe = ev*lin(K, Q_MG, Q_AC) + s['quarry_loss']
            X = 0.0 if S >= cap else ((K-qres)*a - (S-res)*b + need*b)/(a+b)          # equal percent full
            over = K + avail - qe - qcap
            if over > 0: X = max(X, min(avail, over))                                  # use brook water that cannot be stored
            X = min(max(X, need-s['still_max']), s['quarry_max'], need, max(0.0, K-qres)+avail)
            X = max(X, 0.0)
            T = min(avail, max(0.0, qcap-K+X+qe))
            K = K + T - X - qe; need -= X
            if K < minK: minK = K
            if K < qres-1e-6: ok = False; why = why or 'quarry below reserve'
        if need > s['still_max']+1e-9: ok = False; why = why or 'limit on Stillwell taking'
        S1 = S + inflow + toRes - ev*lin(S, mg, ac) - release - need
        spill = max(0.0, S1-cap); S = min(S1, cap)
        if S < minS: minS, iS = S, t
        if S < res-1e-6: ok = False; why = why or 'Stillwell below reserve'
        # WRJWA rule: 30-day mean at TB-2, after our own diversion upstream of the gage
        gage = q - T/CFS; last30.append(gage); tot30 += gage
        was = suspended
        if len(last30) > 30: tot30 -= last30[-31]
        if len(last30) >= 30:
            mean30 = tot30/30
            if not suspended: suspended, good = mean30 < s['trigger'], 0
            else:
                good = good+1 if mean30 >= s['trigger'] else 0
                if good >= 30: suspended = False
        if trace: rows.append((dates[t], q, demand, buy, h, need, X, T, inflow, release, spill, S, K, was))
        elif not ok: break
    out = dict(ok=ok, why=why, minS=minS, minK=minK if quarry else None, date=dates[iS], cap=cap, dead=dead, res=res, qcap=qcap, qres=qres)
    if trace: out['daily'] = pd.DataFrame(rows, columns='date gage demand purchase hudson stillwell quarry brook inflow release spill S K suspended'.split())
    return out

def yield_(D, **kw):
    lo, hi = 0.5, 16.0
    while hi-lo > 0.0005:
        mid = (lo+hi)/2
        if run(D, mid, **kw)['ok']: lo = mid
        else: hi = mid
    r = run(D, lo, **kw)
    return lo, r['date'], run(D, lo+0.02, **kw)['why']

BIG = 99.0   # used where the point is to see what the water will support, with plant and permit limits set aside
Q_ = dict(brook='quarry', still_max=8.5)
H_ = dict(hudson_fin=3.6, hudson_min_fin=1.2, hudson_on=.90)
SCEN = [
 # key, description, settings
 ('R1','Check: 1998 report basis (1931 table, Oct 1970 to Sep 1996, 2.0 cfs)', dict(rating='r1931', start='1970-10-01', end='1996-09-30')),
 ('R2','1931 table, full record', dict(rating='r1931')),
 ('R3','2023 survey, Oct 1970 to Sep 1996', dict(start='1970-10-01', end='1996-09-30')),
 ('E0','Existing works, ES-12 basis (2023 survey, full record, 2.0 cfs)', {}),
 ('E1','Existing works, Appendix B releases', dict(release='AB')),
 ('E2','Existing works, upper and middle intakes only (El. 598)', dict(low=598)),
 ('E3','Existing works with a new intake at the low-level outlet (El. 582)', dict(low=582)),
 ('D1','Dam raised 1 ft to El. 613, Appendix B', dict(crest=613, release='AB', still_max=BIG)),
 ('D2','Dam raised 2 ft to El. 614, Appendix B', dict(crest=614, release='AB', still_max=BIG)),
 ('D4','Dam raised 4 ft to El. 616, Appendix B', dict(crest=616, release='AB', still_max=BIG)),
 ('D5','Dam raised 4 ft, if Appendix B did not apply (not permitted)', dict(crest=616, still_max=BIG)),
 ('T1','Tannery Brook 8 mgd into Stillwell, Appendix B', dict(brook='reservoir', release='AB', still_max=BIG)),
 ('T2','Dam +4 ft, brook into Stillwell and full WRJWA purchase, Appendix B', dict(crest=616, brook='reservoir', release='AB', still_max=BIG, firm_fin=.75, inter_fin=1.5)),
 ('T3','Tannery Brook 8 mgd direct to plant, no storage', dict(brook='plant')),
 ('T4','Tannery Brook direct to plant with full WRJWA purchase', dict(brook='plant', firm_fin=.75, inter_fin=1.5)),
 ('W1','Valley wells 1.80 mgd, all pumping made up by release', dict(wells=1.80)),
 ('W2','Valley wells 1.80 mgd, 80 percent made up by release (April tests)', dict(wells=1.80, wells_stream=.80)),
 ('P1','WRJWA firm 0.75 mgd', dict(firm_fin=.75)),
 ('P2','WRJWA firm 0.75 and interruptible 1.50 mgd', dict(firm_fin=.75, inter_fin=1.5)),
 ('P3','WRJWA 2.25 mgd if all of it were firm', dict(firm_fin=2.25)),
 ('Q1','Quarry and brook, no purchase (Alternatives A and B after a lapse of the contract)', dict(Q_)),
 ('A','Alternative A: quarry and brook to Harmon Mills plant, firm purchase', dict(Q_, firm_fin=.75)),
 ('B','Alternative B: quarry and brook to second plant, firm purchase', dict(Q_, still_max=8.32, firm_fin=.75)),
 ('C','Alternative C: Hudson 3.6 mgd, no purchase; one unit while Stillwell is over 90 percent of usable', dict(H_)),
 ('C2','Alternative C while the firm purchase runs', dict(H_, firm_fin=.75)),
 ('C3','Hudson 2.7 mgd with firm purchase, same rule', dict(H_, hudson_fin=2.7, hudson_min_fin=.9, firm_fin=.75)),
 ('C4','Alternative C, all units every day', dict(hudson_fin=3.6)),
 ('S1','A with interruptible purchase also taken', dict(Q_, firm_fin=.75, inter_fin=1.5)),
 ('S2','A, firm purchase cut by one half throughout', dict(Q_, firm_fin=.375)),
 ('S3','A, quarry loses 0.10 mgd', dict(Q_, firm_fin=.75, quarry_loss=.10)),
 ('S4','A, quarry loses 0.25 mgd', dict(Q_, firm_fin=.75, quarry_loss=.25)),
 ('S5','A, lowest quarry intake at El. 570', dict(Q_, firm_fin=.75, quarry_low=570)),
 ('S6','A, brook intake 6 mgd', dict(Q_, firm_fin=.75, brook_max=6)),
 ('S7','A, if Appendix B were applied to Stillwell', dict(Q_, firm_fin=.75, release='AB')),
 ('S8','A, Stillwell drawn only to El. 598', dict(Q_, firm_fin=.75, low=598)),
 ('S9','Q1 with brook intake 12 mgd (needs habitat study)', dict(Q_, brook_max=12)),
 ('S10','Q1 with lowest quarry intake at El. 550', dict(Q_, quarry_low=550)),
 ('S11','Q1 with quarry pool held at El. 645', dict(Q_, quarry_top=645)),
 ('S12','Q1 with brook intake 12 mgd and quarry pool at El. 645', dict(Q_, brook_max=12, quarry_top=645)),
]

def fill_study(D):
    "Days to fill the empty quarry from 1 November with no draw, for each year of record."
    g = D['g']; qres = 142+RESERVE*(821-142); out = []
    for y in range(1954, 2024):
        i = int((g.date == f'{y}-11-01').idxmax()); K = 0.0; tr = tf = None; kj = None
        for t in range(i, min(i+1200, len(g))):
            q, m = D['q'][t], D['m'][t]
            K += min(8.0, max(0, q*DA_INTAKE/DA_GAGE-PASSBY[m])*CFS) - EVAP_IN[m]/D['dim'][t]*MGIN*lin(K, Q_MG, Q_AC)
            K = min(max(K, 0.0), 821.0)
            if tr is None and K >= qres: tr = t-i
            if kj is None and g.date[t].month == 6 and g.date[t].day == 1: kj = K
            if tf is None and K >= 821: tf = t-i
            if tf is not None and kj is not None: break
        out.append((y, tr, tf, kj))
    return pd.DataFrame(out, columns=['start_1_Nov','days_to_reserve','days_to_full','MG_on_1_June'])

def bound(D):
    "Highest yield of Q1 that any sharing rule could reach, with perfect foresight (linear program, Dec 1963 to Mar 1966)."
    from scipy.optimize import linprog; from scipy.sparse import lil_matrix
    d = D['g'].date; i0 = int((d == '1963-12-25').idxmax()); n = int((d == '1966-03-01').idxmax())-i0
    cap, dead = 1409.9, 233.4; res = dead+RESERVE*(cap-dead); qres = 142+RESERVE*679
    A = lil_matrix((2*n, 1+5*n)); G = lil_matrix((n, 1+5*n)); rhs = np.zeros(2*n); lim = []
    for j in range(n):
        q, m, dm = D['q'][i0+j], D['m'][i0+j], D['dim'][i0+j]; e = EVAP_IN[m]/dm*MGIN
        A[j,1+j] = 1; A[j,0] = PATTERN[m]; A[j,1+2*n+j] = -1; A[j,1+4*n+j] = 1
        A[n+j,1+n+j] = 1; A[n+j,1+2*n+j] = 1; A[n+j,1+3*n+j] = -1
        if j: A[j,j] = -1; A[n+j,n+j] = -1
        rhs[j] = q*DA_RES/DA_GAGE*CFS - e*150 - COND8*CFS + (0 if j else cap); rhs[n+j] = -e*26 + (0 if j else 821)
        G[j,0] = PATTERN[m]; G[j,1+2*n+j] = -1
        lim.append((0, min(8.0, max(0, q*DA_INTAKE/DA_GAGE-PASSBY[m])*CFS)))
    c = np.zeros(1+5*n); c[0] = -1
    r = linprog(c, A_ub=G.tocsr(), b_ub=np.full(n, 8.5), A_eq=A.tocsr(), b_eq=rhs,
                bounds=[(0,20)]+[(res,cap)]*n+[(qres,821)]*n+[(0,4.16)]*n+lim+[(0,None)]*n, method='highs')
    return r.x[0]

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--inputs', default='inputs'); ap.add_argument('--csv'); ap.add_argument('--bound', action='store_true')
    o = ap.parse_args(); D = load(o.inputs); rec = []
    print('yield mgd raw | finished | lowest storage | what fails just above the yield')
    for k, name, kw in SCEN:
        y, when, why = yield_(D, **kw)
        rec.append(dict(key=k, scenario=name, yield_raw_mgd=round(y,3), yield_finished_mgd=round(y/USE,3), lowest_day=when.date(), fails=why))
        print(f'{k:4s}{y:6.2f} {y/USE:6.2f}  {when.date()}  {why:26s} {name}', flush=True)
    if o.csv: pd.DataFrame(rec).to_csv(o.csv, index=False)
    f = fill_study(D); print(f.describe(percentiles=[.1,.5,.9]).round(0))
    if o.bound: print('Upper bound on Q1 for any sharing rule:', round(bound(D),2))
