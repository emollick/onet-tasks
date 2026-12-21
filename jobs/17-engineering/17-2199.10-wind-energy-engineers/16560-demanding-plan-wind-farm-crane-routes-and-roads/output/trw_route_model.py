#!/usr/bin/env python3
"""
Truman Ridge Wind (estimate 26-118): access road and main crane route search.

WHAT IT DOES
  1. Screens the 100 candidate segments (grade, cross slope, tract, use).
  2. For each way of getting past the 138 kV line and Otter Run Branch, finds the
     lowest-cost set of access roads, entrances and crane moves TOGETHER, as one
     mixed-integer program solved to proven optimality (scipy / HiGHS).
  3. Puts the turbines in date order and runs the calendar from the start date.
  4. Plays the season 20,000 times with turbine times drawn from the Stony Rise log.

HOW TO RUN  (Python 3.10+, with numpy pandas scipy networkx openpyxl)
  python trw_route_model.py --inputs inputs
        prices from the estimate's price book, as issued
  python trw_route_model.py --inputs inputs --workbook Truman_Ridge_road_and_crane_model.xlsx
        prices from the Prices sheet of the workbook (use this after changing a price)
  add  --only A,B   to run some options only
  add  --sens       to re-search options A, B and C with prices moved up and down
  add  --proof      to search once with every legal choice open, as a check on options A and B
  add  --runs 5000  to shorten the season risk step
  Results print to the screen and go to route_results.json. Allow 10 to 20 minutes.
  With --workbook, the script also says whether the picks in the workbook are still the cheapest.

The workbook re-prices the picks by itself. Re-run this script after a large price change
to see whether the picks themselves should change.
"""
import argparse, json, datetime as dt, time
from pathlib import Path
import numpy as np, pandas as pd, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

# ---- rules, with source ------------------------------------------------------------
ROAD_GRADE, UP_GRADE, OFF_GRADE = 8.0, 6.0, 12.0   # Halden 4.2; C-61 book table 1
BENCH_SLOPE, MAX_SLOPE = 6.0, 12.0                  # price book note 3
LAYDOWN = 440                                       # C-61 book section 3, ft
WALK = 3500                                         # ft per day
BOOM_DAYS, TRUCK_DAYS = 2.0, 9.0                    # off 2, on 2; full move 9
CLOSED_TRACTS = {'TR-27'}                           # conservation easement
BOWMAN = 'TR-31'
ROAD_CORRIDOR_ONLY = 'TR-12'                        # crane only where an access road is built
CLOSED_ENTRANCES = ('E06', 'E07')                   # Dodge Branch Rd, posted bridge
START_PAD, START = 'T02', dt.datetime(2027, 5, 17, 7)
OUTAGE_ON, OUTAGE_OFF = dt.datetime(2027, 7, 22, 7), dt.datetime(2027, 7, 26, 17)
STREAM_LAST = dt.datetime(2027, 9, 14, 0)           # banks restored by end 15 Sep, less 2 days
LAST_PICK = dt.datetime(2027, 10, 30, 0)            # end of 29 Oct
LINE_STATION = {'S-198': 2700, 'S-199': 4850, 'S-200': 5250}  # scaled from C-210
SOFT = {  # Driftless 26-2217, ft of soft reach
 'S-105': (900, 1700), 'S-112': (2600, 3000), 'S-113': (3000, 4200), 'S-127': (1800, 2700), 'S-134': (1500, 1900),
 'S-136': (2500, 3300), 'S-138': (1200, 1750), 'S-145': (1000, 1400), 'S-150': (2100, 2500), 'S-158': (2000, 2800),
 'S-162': (2400, 2950), 'S-163': (400, 1300), 'S-169': (600, 900), 'S-179': (900, 1600), 'S-182': (1700, 2150),
 'S-183': (1300, 1900), 'S-193': (3600, 4250), 'S-194': (4300, 4900), 'S-195': (4500, 5200), 'S-198': (3300, 4100)}


# ---- data --------------------------------------------------------------------------
class Data:
    def __init__(self, inputs, workbook=None):
        I = Path(inputs)
        seg = pd.read_csv(I / 'TRW_candidate_segments_revC.csv').set_index('seg_id')
        prof = pd.read_csv(I / 'TRW_segment_profiles_revC.csv')
        self.tur = pd.read_excel(I / 'TRW_site_tables.xlsx', sheet_name='Turbines', header=5).set_index('Turbine')
        self.clear = self.tur['Straight clear length at pad, ft'].to_dict()
        self.rel = {k: v.to_pydatetime() + dt.timedelta(hours=7)
                    for k, v in self.tur['Foundation released for erection'].items()}
        self.pads = [t for t in self.tur.index if self.clear[t] >= LAYDOWN]
        log = pd.read_excel(I / 'Stony_Rise_main_crane_log_2025.xlsx', header=4)
        self.erect = ((log['Crane released'] - log['Crane on pad']).dt.total_seconds() / 86400).values
        self.log_month = log['Crane on pad'].dt.month.values
        self.P = self.prices(I, workbook)
        self.seg = {}
        for sid, g in prof.groupby('seg_id', sort=False):
            r = seg.loc[sid]
            st, z, cs = g.station_ft.values, g.ground_elev_ft.values, g.cross_slope_pct.values
            full = np.isclose(st[2:] - st[:-2], 100) if len(st) > 2 else np.array([], bool)
            grade = round(float(np.abs(z[2:] - z[:-2])[full].max()), 3) if full.any() else 0.0
            d = np.diff(st)
            x = r.crossing_id if isinstance(r.crossing_id, str) else ''
            xr = x.startswith('XR')
            self.seg[sid] = dict(
                u=r.from_node, v=r.to_node, L=float(r.length_ft), grade=grade, x=x, xr=xr, tracts=r.tracts.split(),
                bench=0.0 if xr else float(d[(cs[:-1] > BENCH_SLOPE) & (cs[:-1] <= MAX_SLOPE)].sum()),
                steep=float(d[cs[:-1] > MAX_SLOPE].sum()), soft=SOFT.get(sid, (0, 0))[1] - SOFT.get(sid, (0, 0))[0],
                crane_only=r.candidate_use == 'CRANE ONLY', days=r.length_ft / WALK + (0.5 if x else 0))

    @staticmethod
    def prices(I, workbook):
        P = {}
        if workbook:
            for row in pd.read_excel(workbook, sheet_name='Prices', header=None).itertuples(index=False):
                if isinstance(row[0], str) and isinstance(row[3], (int, float)) and row[3] == row[3]:
                    P[row[0].strip()] = float(row[3])
        else:
            f = I / 'Est_26-118_study_price_book.xlsx'
            for sh, hd, k, v in (('Unit rates', 3, 'Item', 'Rate, $'), ('Crossings', 4, 'Crossing', 'Lump sum, $'),
                                 ('Entrances', 4, 'Entrance', 'Lump sum, $')):
                t = pd.read_excel(f, sheet_name=sh, header=hd)
                P.update({a: float(b) for a, b in zip(t[k], t[v]) if b == b})
            P['UST'] = 86000.0    # Upland States letter, August 26, 2026
        for x in ('XT-1', 'XT-2', 'XT-3'):
            P[x] = P['UST']
        return P


# ---- route search ------------------------------------------------------------------
CUTS = set()      # connection rules learned so far, shared between options


def search(D, P=None, bowman=False, ban=(), force=(), forbid=(), walk_weight=None, north_only=False, verbose=False):
    """Lowest-cost roads + entrances + crane walk. Returns (cost, {variable: value}, gap)."""
    P = P or D.P
    S, T = list(D.seg), list(D.tur.index)
    nodes = sorted({n for q in D.seg.values() for n in (q['u'], q['v'])})
    ents = [e for e in nodes if e[0] == 'E' and e not in CLOSED_ENTRANCES]
    var, cost, ub, integer = {}, [], [], []

    def V(key, c=0.0, u=1, i=1):
        var[key] = len(cost); cost.append(c); ub.append(0 if key in forbid else u); integer.append(i)

    for e in S:
        q = D.seg[e]
        shut = bool(CLOSED_TRACTS & set(q['tracts'])) or (BOWMAN in q['tracts'] and not bowman) or e in ban
        road = int(not (shut or q['crane_only'] or q['grade'] > ROAD_GRADE))
        walkable = not shut and q['steep'] == 0
        up = int(walkable and q['grade'] <= UP_GRADE and not q['x'].startswith('XT'))
        off = int(walkable and q['grade'] <= OFF_GRADE)
        V(('road', e), P['R1'] * q['L'] + P['R2'] * q['soft'], road)
        alone = 0 if q['xr'] else P['C1'] * q['L'] + P['C3'] * q['bench'] + P['C4'] * q['soft']
        V(('path', e), alone + (P[q['x']] if q['x'] else 0), max(up, off))
        # saving where the path shares a segment with a road (C2 for C1, C5 for C4)
        V(('both', e), 0 if q['xr'] else (P['C2'] - P['C1']) * q['L'] + (P['C5'] - P['C4']) * q['soft'], road)
        for k, ok in (('up', up), ('off', off)):
            for d in (0, 1):
                V((k, e, d), P['M1'] * q['days'], ok)
        for d in (0, 1):
            V(('flow', e, d), 0, road, 0)
    for t in D.pads:
        V(('boom_off', t), P['M2'] / 2 + BOOM_DAYS * P['M1'])
        V(('boom_on', t), P['M2'] / 2 + BOOM_DAYS * P['M1'])
        V(('truck_to', t), P['M3'] + TRUCK_DAYS * P['M1'])
        V(('truck_from', t)); V(('end', t))
    for e in ents:
        V(('ent', e), P[e])

    rows, lo, hi = [], [], []

    def con(terms, l, h):
        rows.append(terms); lo.append(l); hi.append(h)

    touch = {n: [] for n in nodes}
    for e in S:
        touch[D.seg[e]['u']].append((e, 0)); touch[D.seg[e]['v']].append((e, 1))
    for e in S:
        q, pth = D.seg[e], var[('path', e)]
        for k in ('up', 'off'):
            for d in (0, 1):
                con({var[(k, e, d)]: 1, pth: -1}, -9, 0)
        con({var[('both', e)]: 1, pth: -1}, -9, 0)
        con({var[('both', e)]: 1, var[('road', e)]: -1}, -9, 0)
        con({var[('flow', e, 0)]: 1, var[('flow', e, 1)]: 1, var[('road', e)]: -1}, -9, 0)
        if ROAD_CORRIDOR_ONLY in q['tracts']:
            con({pth: 1, var[('road', e)]: -1}, -9, 0)
    for n in nodes:                       # the crane leaves every place it enters
        for k in ('up', 'off'):
            c = {}
            for e, d in touch[n]:
                c[var[(k, e, d)]] = 1; c[var[(k, e, 1 - d)]] = -1
            if n in D.pads:
                s = 1 if k == 'up' else -1
                c[var[('boom_off', n)]] = s; c[var[('boom_on', n)]] = -s
                if k == 'up':
                    c[var[('truck_from', n)]] = 1; c[var[('truck_to', n)]] = -1; c[var[('end', n)]] = 1
            r = int(n == START_PAD and k == 'up')
            con(c, r, r)
    con({var[('truck_to', t)]: 1 for t in D.pads} | {var[('truck_from', t)]: -1 for t in D.pads}, 0, 0)
    con({var[('truck_to', t)]: 1 for t in D.pads}, 0, 2)
    con({var[('end', t)]: 1 for t in D.pads}, 1, 1)
    for pre, n in (('XT', 1), ('XS', 2)):  # one outage, one permitted stream site
        ss = [e for e in S if D.seg[e]['x'].startswith(pre)]
        con({var[('path', e)]: 1 for e in ss}, 0, 1)
        con({var[(k, e, d)]: 1 for e in ss for k in ('up', 'off') for d in (0, 1)}, 0, n)
    for f in force:
        con({var[f]: 1}, 1, 1)
    for keys in CUTS:
        con({var[k]: 1 for k in keys if k in var}, 1, 999)

    crane, roads = [], []
    for e in S:
        u, v = D.seg[e]['u'], D.seg[e]['v']
        for k in ('up', 'off'):
            crane += [((u, k), (v, k), (k, e, 0)), ((v, k), (u, k), (k, e, 1))]
        roads += [(u, v, ('flow', e, 0)), (v, u, ('flow', e, 1))]
    for t in D.pads:
        crane += [((t, 'up'), (t, 'off'), ('boom_off', t)), ((t, 'off'), (t, 'up'), ('boom_on', t)),
                  ((t, 'up'), 'TRUCK', ('truck_from', t)), ('TRUCK', (t, 'up'), ('truck_to', t))]
    roads += [('PUBLIC', e, ('ent', e)) for e in ents]

    def add_cuts(x):
        """Every turbine must be reachable: by road from an entrance, by crane (boom up) from the start."""
        n = 0
        for arcs, src, targets in ((roads, 'PUBLIC', T), (crane, (START_PAD, 'up'), [(t, 'up') for t in T if t != START_PAD])):
            G = nx.DiGraph(); G.add_nodes_from(targets); G.add_node(src)
            for a, b, k in arcs:
                w = max(0.0, x[var[k]])
                if G.has_edge(a, b): G[a][b]['capacity'] += w
                else: G.add_edge(a, b, capacity=w + 1e-7)
            for t in targets:
                val, (A, B) = nx.minimum_cut(G, src, t)
                if val < 1 - 1e-4:
                    keys = frozenset(k for a, b, k in arcs if a in A and b in B)
                    if sum(x[var[k]] for k in keys) < 1 - 1e-4:
                        CUTS.add(keys); con({var[k]: 1 for k in keys}, 1, 999); n += 1
        return n

    def run(integral):
        i = [r for r, c in enumerate(rows) for _ in c]; j = [k for c in rows for k in c]; a = [w for c in rows for w in c.values()]
        A = coo_matrix((a, (i, j)), shape=(len(rows), len(cost))).tocsr()
        return milp(cost, constraints=LinearConstraint(A, lo, hi), bounds=Bounds(0, ub),
                    integrality=integer if integral else None, options=dict(mip_rel_gap=1e-7) if integral else None)

    while True:
        r = run(False)
        if r.x is None: return None
        if not add_cuts(r.x): break
    while True:
        r = run(True)
        if r.x is None: return None
        x = r.x.copy(); ii = np.array(integer, bool); x[ii] = np.round(x[ii])
        n = add_cuts(x)
        if verbose: print(f'    search ${r.fun:,.0f}, {n} connection rules added', flush=True)
        if not n: break
    return float(r.fun), {k: int(round(x[j])) for k, j in var.items() if k[0] != 'flow' and round(x[j])}, float(r.mip_gap or 0)


# ---- order of work and calendar ----------------------------------------------------
def legs_of(D, sol):
    """Turn the chosen moves into every possible order; keep the one that finishes first on average dates."""
    arcs = {}
    for k in sol:
        if k[0] in ('up', 'off'):
            q = D.seg[k[1]]; a, b = (q['u'], q['v']) if k[2] == 0 else (q['v'], q['u'])
            arcs.setdefault((a, k[0]), []).append((('walk', k[1]), (b, k[0])))
        elif k[0] == 'boom_off': arcs.setdefault((k[1], 'up'), []).append((('boom_off', k[1]), (k[1], 'off')))
        elif k[0] == 'boom_on': arcs.setdefault((k[1], 'off'), []).append((('boom_on', k[1]), (k[1], 'up')))
        elif k[0] == 'truck_from':
            for m in sol:
                if m[0] == 'truck_to': arcs.setdefault((k[1], 'up'), []).append((('truck', k[1], m[1]), (m[1], 'up')))
    trucks = sum(1 for k in sol if k[0] == 'truck_to')
    total = sum(1 for k in sol if k[0] in ('up', 'off', 'boom_off', 'boom_on')) + trucks
    endpad = next(k[1] for k in sol if k[0] == 'end')
    best, count = [None, None], [0]

    def go(node, used, tused, acts, done):
        if count[0] > 40000: return
        if len(acts) - len(done) == total:
            if node[0] == endpad:
                count[0] += 1
                s = calendar(D, acts, np.full(29, D.erect.mean()), outage=True)
                score = (s['last_pick'], s['finish'], s['standby'])
                if best[0] is None or score < best[0]: best[:] = [score, list(acts)]
            return
        for act, nxt in arcs.get(node, []):
            key = (act, node)
            if key in used: continue
            if act[0] == 'truck' and (act[1] in tused or act[2] in tused): continue
            new = [act]; nd = done
            if nxt[1] == 'up' and nxt[0][0] == 'T' and nxt[0] not in done:
                new.append(('erect', nxt[0])); nd = done | {nxt[0]}
            go(nxt, used | {key}, tused | ({act[1], act[2]} if act[0] == 'truck' else set()), acts + new, nd)

    go((START_PAD, 'up'), frozenset(), frozenset(), [('erect', START_PAD)], frozenset([START_PAD]))
    return best[1]


def calendar(D, acts, erect, outage=True, rows=False, truck_days=TRUCK_DAYS):
    """Run the clock. Waits for foundation releases and, if the plan uses it, for the outage."""
    t, i, standby, out = START, 0, 0.0, []
    info = {'line_clear': None, 'stream_clear': None}
    day = lambda x: dt.timedelta(days=float(x))
    for a in acts:
        wait = 0.0
        if a[0] == 'erect':
            if t < D.rel[a[1]]: wait = (D.rel[a[1]] - t).total_seconds() / 86400
            dur = erect[i]; i += 1
        elif a[0] == 'walk':
            q = D.seg[a[1]]; dur = q['days']
            if q['x'].startswith('XT'):
                info['ready_line'] = t
                if outage and t < OUTAGE_ON: wait = (OUTAGE_ON - t).total_seconds() / 86400
                far = LINE_STATION[a[1]] if not a_reversed(D, acts, a) else q['L'] - LINE_STATION[a[1]]
                info['line_clear'] = t + day(wait + 0.5 + far / WALK)
            if q['x'].startswith('XS'): info['stream_clear'] = t + day(dur)
        elif a[0] == 'truck': dur = truck_days
        else: dur = BOOM_DAYS
        standby += wait
        s = t + day(wait); t = s + day(dur)
        if a[0] == 'erect': last = t
        if rows: out.append(dict(act=a[0], what=a[1:], wait=wait, start=s.isoformat(), finish=t.isoformat(), days=float(dur)))
    return dict(finish=t, last_pick=last, standby=standby, rows=out, **info)


def a_reversed(D, acts, a):
    prev = [b for b in acts[:acts.index(a)] if b[0] in ('erect', 'boom_off')][-1][1]
    return prev == D.seg[a[1]]['v']


# ---- options -----------------------------------------------------------------------
LONG = ['S-193', 'S-194', 'S-195', 'S-198', 'S-199', 'S-200']
keep = lambda *k: [e for e in LONG if e not in k]
TO = lambda t: ('truck_to', t)
OPTIONS = {
 'A': ('Truck past the line T14 to T27, stream at XS-1 boom off, finish in the west', dict(ban=keep('S-193'), force=[('truck_from', 'T14'), TO('T27')])),
 'B': ('UST outage, walk under at XT-2 boom off, stream at XS-1 boom off', dict(ban=keep('S-193', 'S-199'), force=[('path', 'S-199')])),
 'C': ('Option A, but stream at XS-2 over Bowman, boom up (before any payment)', dict(bowman=True, ban=keep('S-194'), force=[('truck_from', 'T14'), TO('T27'), ('path', 'S-194')])),
 'D': ('Truck past the line T14 to T15, south side west to east', dict(ban=keep('S-193'), force=[('truck_from', 'T14'), TO('T15')])),
 'E': ('Truck past the line and truck past the stream', dict(ban=LONG, force=[('truck_from', 'T14'), TO('T27'), TO('T23')])),
 'F': ('UST outage at XT-2, truck past the stream', dict(ban=keep('S-199'), force=[('path', 'S-199'), TO('T23')])),
 'G': ('UST outage at XT-1', dict(ban=keep('S-193', 'S-198'), force=[('path', 'S-198')])),
 'H': ('UST outage at XT-3', dict(ban=keep('S-193', 'S-200'), force=[('path', 'S-200')])),
 'I': ('UST outage at XT-2, stream at XS-2 over Bowman, boom up (before any payment)', dict(bowman=True, ban=keep('S-194', 'S-199'), force=[('path', 'S-194'), ('path', 'S-199')])),
 'J': ('Option A, but stream at XS-3 over Bowman, boom off (before any payment)', dict(bowman=True, ban=keep('S-195'), force=[('path', 'S-195'), ('truck_from', 'T14'), TO('T27')])),
 'K': ('Option A, but road loop through J07 so the boom stays on in the southwest', dict(ban=keep('S-193'), force=[('truck_from', 'T14'), TO('T27')], forbid=[('off', 'S-151', 0), ('off', 'S-151', 1)])),
}


# ---- season risk -------------------------------------------------------------------
def risk(D, plans, n=20000, seed=26118, pool=None, sunk_path=True):
    """Same drawn seasons for every option. Money: plan cost + standby at M1 + cost of any forced change."""
    P = D.P; g = np.random.default_rng(seed); pool = D.erect if pool is None else pool
    draws = g.choice(pool, size=(n, 29)); out = {}
    full = P['M3'] + TRUCK_DAYS * P['M1']
    for name, (c, acts) in plans.items():
        uses_line = any(a[0] == 'walk' and D.seg[a[1]]['x'].startswith('XT') for a in acts)
        alt, stream_fix = None, 0.0
        xs = [i for i, a in enumerate(acts) if a[0] == 'walk' and D.seg[a[1]]['x'].startswith('XS')]
        if xs:          # fallback: truck past the stream instead of walking it
            b = [a[0] for a in acts[:xs[0]] if a[0] in ('boom_off', 'boom_on')]
            off = bool(b) and b[-1] == 'boom_off'
            stream_fix = full - D.seg[acts[xs[0]][1]]['days'] * P['M1'] - off * (P['M2'] + 4 * P['M1'])
        if uses_line:   # fallback: same order, but trucked from the pad where the boom would come off
            k = next(i for i, a in enumerate(acts) if a[0] == 'walk' and D.seg[a[1]]['x'].startswith('XT'))
            alt = acts[:k - 1] + [('truck', acts[k - 1][1], acts[k + 1][1])] + acts[k + 2:]
            s = D.seg[acts[k][1]]
            line_fix = full - P['M2'] - 4 * P['M1'] - s['days'] * P['M1']
            if not sunk_path: line_fix -= P['C1'] * s['L'] + P['C3'] * s['bench'] + P['C4'] * s['soft']
        made = st = late = 0; money, fin, sb = [], [], []
        for e in draws:
            r = calendar(D, acts, e); m = c
            if uses_line:
                if r['line_clear'] <= OUTAGE_OFF: made += 1; sb.append(r['standby'])
                else: r = calendar(D, alt, e); m += line_fix
            if r['stream_clear'] and r['stream_clear'] > STREAM_LAST:
                st += 1; m += stream_fix
            m += r['standby'] * P['M1']; money.append(m); fin.append(r['last_pick']); late += r['last_pick'] > LAST_PICK
        f = pd.Series(fin)
        out[name] = dict(p_outage=made / n if uses_line else None, standby_if_made=float(np.mean(sb)) if sb else None,
                         p_stream_missed=st / n, p_after_oct29=late / n, expected=float(np.mean(money)),
                         p10=float(np.quantile(money, .1)), p90=float(np.quantile(money, .9)),
                         last_pick_p50=f.quantile(.5).isoformat(), last_pick_p80=f.quantile(.8).isoformat(),
                         line_fix=line_fix if uses_line else None, stream_fix=stream_fix)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--inputs', default='inputs'); ap.add_argument('--workbook'); ap.add_argument('--only')
    ap.add_argument('--sens', action='store_true'); ap.add_argument('--proof', action='store_true')
    ap.add_argument('--runs', type=int, default=20000)
    ap.add_argument('--out', default='route_results.json'); ap.add_argument('-v', action='store_true')
    a = ap.parse_args(); D = Data(a.inputs, a.workbook)
    print(f'Mean time on pad, Stony Rise: {D.erect.mean():.3f} days ({len(D.erect)} turbines)')
    res, plans = {}, {}
    for k in (a.only.split(',') if a.only else OPTIONS):
        name, kw = OPTIONS[k]; t0 = time.time(); r = search(D, verbose=a.v, **kw)
        if r is None: print(k, name, ': no feasible plan'); continue
        c, sol, gap = r; acts = legs_of(D, sol); cal = calendar(D, acts, np.full(29, D.erect.mean()), rows=True)
        plans[k] = (c, acts)
        pick = lambda t: sorted(x[1] for x in sol if x[0] == t)
        res[k] = dict(name=name, cost=c, gap=gap, roads=pick('road'), entrances=pick('ent'), paths=pick('path'),
                      up=[x[1] for x in sol if x[0] == 'up'], off=[x[1] for x in sol if x[0] == 'off'],
                      pairs=len(pick('boom_off')), trucks=len(pick('truck_to')), boom_off=pick('boom_off'), boom_on=pick('boom_on'),
                      order=[x[1] for x in acts if x[0] == 'erect'], acts=acts, calendar=cal['rows'], standby=cal['standby'],
                      finish=cal['finish'].isoformat(), last_pick=cal['last_pick'].isoformat(), line_clear=str(cal['line_clear']), stream_clear=str(cal['stream_clear']))
        print(f'\n{k}. {name}\n   ${c:,.0f}   last pick {cal["last_pick"]:%b %d}, crane done {cal["finish"]:%b %d}   line clear {cal["line_clear"]}   stream clear {cal["stream_clear"]}   ({time.time()-t0:.0f} s)')
        print('   order ', ' '.join(res[k]['order'])); print('   roads ', ' '.join(res[k]['roads'])); print('   enter ', ' '.join(res[k]['entrances']))
        print('   paths ', ' '.join(res[k]['paths']), flush=True)
    if a.workbook:
        pk = pd.read_excel(a.workbook, sheet_name='Picks', header=4).set_index('Segment')
        for k in plans:
            old = {u: {s for s in D.seg if pk.loc[s, f'{k} {u}'] == 1} for u in ('road', 'path')}
            diff = sorted((old['road'] ^ set(res[k]['roads'])) | (old['path'] ^ set(res[k]['paths'])))
            print(f'   Option {k}: workbook picks are', 'still the cheapest' if not diff else 'no longer the cheapest; look at ' + ' '.join(diff))
    if a.proof:
        for lab, kw in (('Every legal choice open', {}), ('Every legal choice open except the 138 kV line', dict(ban=keep('S-193', 'S-194', 'S-195')))):
            r = search(D, **kw); x = [k for k in r[1] if k[0] in ('truck_from', 'truck_to', 'end') or (k[0] == 'path' and k[1] in LONG)]
            res.setdefault('proof', {})[lab] = dict(cost=r[0], picks=[list(i) for i in x]); print(f'\n{lab}: ${r[0]:,.0f}', x, flush=True)
    print('\nSeason risk,', a.runs, 'seasons')
    R = {'all': risk(D, plans, a.runs)}
    for k, v in R['all'].items(): print(k, v, flush=True)
    res['risk'] = R
    if 'A' in plans:
        g = np.random.default_rng(26118); arr = {}
        for e in g.choice(D.erect, size=(5000, 29)):
            for r in calendar(D, plans['A'][1], e, rows=True)['rows']:
                if r['act'] == 'erect': arr.setdefault(r['what'][0], []).append(pd.Timestamp(r['start']))
        res['arrival_A'] = {k: [pd.Series(v).quantile(q).isoformat() for q in (.1, .5, .9)] for k, v in arr.items()}
    if a.sens:
        sub = {k: plans[k] for k in ('A', 'B', 'C') if k in plans}; m = D.log_month
        R['may_oct'] = risk(D, sub, 5000, pool=D.erect[(m >= 5) & (m <= 10)])
        R['manual_2.5'] = risk(D, sub, 5000, pool=D.erect * 2.5 / D.erect.mean())
        R['hold_S199'] = risk(D, sub, a.runs, sunk_path=False)
        for k in ('may_oct', 'manual_2.5', 'hold_S199'): print(k, R[k], flush=True)
        res['sens'] = []
        for lab, ch in (('Crane day M1 -20%', {'M1': .8}), ('Crane day M1 +20%', {'M1': 1.2}), ('Road R1 -15%', {'R1': .85}), ('Road R1 +15%', {'R1': 1.15}),
                        ('Crane path C1 and C2 -25%', {'C1': .75, 'C2': .75}), ('Crane path C1 and C2 +25%', {'C1': 1.25, 'C2': 1.25}),
                        ('Full move M3 -20%', {'M3': .8}), ('Full move M3 +20%', {'M3': 1.2})):
            P = dict(D.P); [P.__setitem__(q, P[q] * w) for q, w in ch.items()]
            row = dict(change=lab)
            for k in ('A', 'B', 'C'):
                c, sol, _ = search(D, P, **OPTIONS[k][1])
                rd = {x[1] for x in sol if x[0] == 'road'}; pt = {x[1] for x in sol if x[0] == 'path'}
                row[k] = c; row[k + '_changed'] = sorted((rd ^ set(res[k]['roads'])) | (pt ^ set(res[k]['paths']))) if k in res else None
            res['sens'].append(row); print(row, flush=True)
    Path(a.out).write_text(json.dumps(res, indent=1, default=str)); print('\nWrote', a.out)


if __name__ == '__main__':
    main()
