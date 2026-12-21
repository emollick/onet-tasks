"""Step 1 of 3. Read the census export, the lab export and the precautions log
and turn them into the arrays the model needs. Nothing here is modelled."""
import numpy as np, pandas as pd, glob, os

WINGS = ['Bluff', 'River']
SRC = {'Lakebluff Extended Acute (LTACH)': 0,
       'St. Casimir Medical Center': 1, 'Harwood Regional Hospital': 1,
       'Other hospital / home': 2}
SRC_NAMES = ['Lakebluff', 'Acute hospitals (St. Casimir, Harwood)', 'Other hospital / home']
BUNDLE = pd.Timestamp('2026-06-08')

def _one(folder, pattern):
    f = sorted(glob.glob(os.path.join(folder, pattern)))
    if not f:
        raise SystemExit(f'No file matching {pattern} in {folder}')
    return f[-1]

def load(folder, end=None):
    """Return a dict with the cleaned tables. `end` truncates the data (used for the back-test)."""
    a = pd.read_csv(_one(folder, 'ADT_export_MBC_*.csv'), dtype=str, keep_default_na=False)
    a.columns = ['stay', 'rid', 'wing', 'bed', 'orig', 'adm', 'type', 'src', 'dis', 'to']
    for c in ['orig', 'adm', 'dis']:
        a[c] = pd.to_datetime(a[c], format='%m/%d/%Y', errors='coerce')
    a['rid'] = a.rid.astype(int)
    l = pd.read_csv(_one(folder, 'Harborline_LIS_Cauris_PCR_*.csv'), dtype=str, keep_default_na=False)
    l.columns = ['acc', 'cid', 'col', 'rec', 'rep', 'spec', 'reason', 'res', 'ct', 'com']
    l['rid'] = l.cid.str.extract(r'(\d+)$')[0].astype(int)       # MBC-011845 -> 11845
    for c in ['col', 'rep']:
        l[c] = pd.to_datetime(l[c])
    n_raw = len(l)
    l = l.sort_values('col').drop_duplicates('acc', keep='last')  # corrected reports replace originals
    n_inv = int((l.res == 'Invalid').sum())
    l = l[l.res != 'Invalid'].copy()
    l['d'] = l.col.dt.normalize(); l['pos'] = (l.res == 'Detected')
    p = pd.read_excel(_one(folder, 'MBC_Cauris_tracker*.xlsx'), sheet_name='Precautions log', skiprows=2)
    p.columns = ['rid', 'wing', 'up', 'down', 'why']
    start = pd.Timestamp('2025-10-01')
    last = pd.Timestamp(_one(folder, 'ADT_export_MBC_*.csv')[-12:-4])   # export date in the file name
    if end is not None:
        last = pd.Timestamp(end)
        a = a[a.adm <= last].copy(); a.loc[a.dis > last, ['dis']] = pd.NaT
        l = l[l.d <= last].copy(); p = p[p.up <= last].copy()
    return dict(tracker=_one(folder, 'MBC_Cauris_tracker*.xlsx'), a=a, l=l, p=p, start=start, last=last, n_raw=n_raw, n_dup=n_raw-len(l)-n_inv, n_inv=n_inv)

def build(D):
    a, l, p, start, last = D['a'], D['l'], D['p'], D['start'], D['last']
    T = (last - start).days + 1
    ix = lambda d: (d - start).days
    R = []
    prec_rows = {r: g for r, g in p.groupby('rid')}
    sw_rows = {r: g for r, g in l.groupby('rid')}
    for rid, g in a.sort_values('adm').groupby('rid'):
        pres = np.zeros(T, bool); gaps = []; pe = None
        for s in g.itertuples():
            i0 = max(ix(s.adm), 0); i1 = T if pd.isna(s.dis) else min(ix(s.dis), T)
            pres[i0:i1] = True
            if pe is not None:
                gaps.append((pe, i0))             # out from day pe, back on day i0
            pe = i1
        f = g.iloc[0]
        if f.adm < start or f.type != 'New':      # in the building (or out on bed-hold) when the data start
            entry_type = 3 + WINGS.index(f.wing)
        else:
            entry_type = SRC[f.src]
        prec = np.zeros(T, bool)
        for q in (prec_rows[rid].itertuples() if rid in prec_rows else []):
            prec[max(ix(q.up), 0): (T if pd.isna(q.down) else max(ix(q.down), 0))] = True
        sw = sw_rows.get(rid)
        R.append(dict(rid=rid, w=WINGS.index(f.wing), entry=max(ix(f.adm), 0), etype=entry_type,
                      pres=pres, prec=prec & pres, gaps=gaps,
                      sd=np.array([] if sw is None else [ix(x) for x in sw.d], int),
                      sp=np.array([] if sw is None else sw.pos.values, bool)))
    return dict(R=R, T=T, tb=ix(BUNDLE), start=start, last=last)
