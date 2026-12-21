"""Build milepost_locator.html from the source files.

    python build_locator.py  INPUT_FOLDER  OUTPUT_HTML  "VERSION"

VERSION is shown at the bottom of the screen, for example "1, May 2026".

INPUT_FOLDER holds the centerline, sign survey, crossing inventory, county lines and 911 list.
This folder holds what was typed from the PDFs: mile_lengths.csv (Track Chart Supplement 2025)
and stations.csv (Timetable 9). Needs Python 3 with pyproj and openpyxl.

The build stops if the sources disagree: see the CHECK lines. NAD83 (EPSG:26915) and WGS84 are
treated as the same; the difference here is about a metre.
"""
import csv, json, math, sys, bisect, datetime
from pathlib import Path
from collections import Counter
from pyproj import Transformer, Geod
import openpyxl

HERE = Path(__file__).resolve().parent
SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
VERSION = sys.argv[3] if len(sys.argv) > 3 else 'TEST COPY'
TOL_M = 0.15                       # line simplification; the requirement allows 15 ft
FT = 0.3048
G = Geod(ellps='GRS80')
TO_LL = Transformer.from_crs(26915, 4326, always_xy=True)
TO_XY = Transformer.from_crs(4326, 26915, always_xy=True)
SUBS = ['CRW', 'CHP', 'EDV']
LETTERS = 'ABCDEFGHJKLMNPRSTUVWXY'

def check(ok, text):
    print(('CHECK ok    ' if ok else 'CHECK FAILED ') + text)
    if not ok: sys.exit(1)

def rows(p): return list(csv.DictReader(open(p, encoding='utf-8-sig')))

# ---------------------------------------------------------------- main track, joined low to high
feats = json.load(open(SRC / 'track_centerline_utm15.geojson'))['features']
main = {s: [] for s in SUBS}; sidings = []
for f in feats:
    p = f['properties']; c = [tuple(q[:2]) for q in f['geometry']['coordinates']]
    if p['STATUS'] != 'IN SERVICE': print('left out:', p['TRK_ID'], p['SUBDIV'], p['STATUS']); continue
    (main[p['SUBDIV']] if p['TRACK'] == 'MAIN' else sidings).append(c)

signs = rows(SRC / 'milepost_signs_oct2025.csv')
def join(sub):
    ends = Counter(e for c in main[sub] for e in (c[0], c[-1]))
    loose = [e for e, n in ends.items() if n == 1]
    check(len(loose) == 2, f'{sub} main track joins into one line')
    up = [s for s in signs if s['SUBDIV'] == sub and s['LAT_WGS84']]
    low = min(up, key=lambda s: int(s['POST'])); x = TO_XY.transform(float(low['LON_WGS84']), float(low['LAT_WGS84']))
    cur = min(loose, key=lambda e: math.dist(e, x)); line = [cur]; left = list(main[sub])
    while left:
        c = next(c for c in left if cur in (c[0], c[-1])); left.remove(c)
        line += (c if c[0] == cur else c[::-1])[1:]; cur = line[-1]
    return line
XY = {s: join(s) for s in SUBS}
LL = {s: [TO_LL.transform(*p) for p in XY[s]] for s in SUBS}
ST = {}
for s in SUBS:
    st = [0.0]
    for a, b in zip(LL[s], LL[s][1:]): st.append(st[-1] + G.inv(*a, *b)[2] / FT)
    ST[s] = st

def at(s, st):
    i = max(0, min(len(ST[s]) - 2, bisect.bisect_right(ST[s], st) - 1))
    t = (st - ST[s][i]) / (ST[s][i + 1] - ST[s][i]); a, b = XY[s][i], XY[s][i + 1]
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))

def project(s, lon, lat):
    x, y = TO_XY.transform(lon, lat); best = (1e18, 0)
    for i, ((ax, ay), (bx, by)) in enumerate(zip(XY[s], XY[s][1:])):
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
        d = math.hypot(ax + t * dx - x, ay + t * dy - y)
        if d < best[0]: best = (d, ST[s][i] + t * (ST[s][i + 1] - ST[s][i]))
    return best[0] / FT, best[1]

def simplify(pts):
    if len(pts) < 3: return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]; L = math.hypot(bx - ax, by - ay) or 1e-9
    d, k = max((abs((bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)) / L, i) for i, p in enumerate(pts[1:-1], 1))
    return [pts[0], pts[-1]] if d <= TOL_M else simplify(pts[:k + 1])[:-1] + simplify(pts[k:])

def pack(xy):                      # millionths of a degree, first point then differences
    out = []; px = py = 0
    for p in xy:
        lon, lat = TO_LL.transform(*p); y, x = round(lat * 1e6), round(lon * 1e6)
        out += [y - py, x - px]; py, px = y, x
    return out

# ---------------------------------------------------------------- mile table laid on the track
miles = {s: [] for s in SUBS}
for r in rows(HERE / 'mile_lengths.csv'):
    miles[r['subdivision']].append((float(r['from_mp']), float(r['to_mp']), int(r['feet'])))
data = {'subs': {}}
start = {}                         # (sub, whole milepost) -> stations
for s in SUBS:
    total = sum(m[2] for m in miles[s]); check(abs(total - ST[s][-1]) < 10, f'{s} mile lengths add to {total:,} ft, centerline measures {ST[s][-1]:,.0f} ft')
    k = ST[s][-1] / total; cum = 0; out = []
    for a, b, f in miles[s]:
        s0, s1 = cum * k, (cum + f) * k
        mid = [p for p, q in zip(XY[s], ST[s]) if s0 + .01 < q < s1 - .01]
        out.append([a, b, f, pack(simplify([at(s, s0)] + mid + [at(s, s1)]))])
        if a == int(a): start.setdefault((s, int(a)), []).append(cum)
        cum += f
    data['subs'][s] = {'miles': out}

# ---------------------------------------------------------------- signs
data['signs'] = []
for r in signs:
    s, n = r['SUBDIV'], int(r['POST'])
    if not r['LAT_WGS84']: data['signs'].append([s, n, None]); print('sign down:', s, n); continue
    off, st = project(s, float(r['LON_WGS84']), float(r['LAT_WGS84']))
    check(off < 60, f'{s} sign {n} is {off:.0f} ft from the track') if off >= 60 else None
    gap = min((st - x for x in start[(s, n)]), key=abs)
    data['signs'].append([s, n, round(st, 1), round(gap)])
    if abs(gap) > 50: print(f'sign away from its milepost: {s} {n}, {gap:+.0f} ft')

# ---------------------------------------------------------------- counties
polys = [(f['properties']['COUNTY'], f['geometry']['coordinates'][0]) for f in json.load(open(SRC / 'counties_corridor.geojson'))['features']]
def county(lon, lat):
    hit = []
    for n, ring in polys:
        c = False
        for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
            if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1: c = not c
        if c: hit.append(n)
    return hit[0] if len(hit) == 1 else None
for s in SUBS:
    runs = []; last = None
    for i, p in enumerate(LL[s]):
        n = county(*p); check(n is not None, f'{s} vertex {i} falls in exactly one county') if n is None else None
        if n != last:
            lo, hi = (ST[s][i - 1], ST[s][i]) if i else (0, 0)
            while hi - lo > .5:
                m = (lo + hi) / 2
                if county(*TO_LL.transform(*at(s, m))) == last: lo = m
                else: hi = m
            runs.append([round(hi), n]); last = n
    data['subs'][s]['county'] = runs
def thin(ring):                    # drop points that lie on a straight edge
    out = [ring[0]]
    for a, b, c in zip(ring, ring[1:], ring[2:]):
        if abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) > 1e-9: out.append(b)
    return [[round(y, 5), round(x, 5)] for x, y in out + [ring[-1]]]
data['counties'] = [[n, thin(r)] for n, r in polys]

# ---------------------------------------------------------------- crossings
data['xings'] = []
for r in rows(SRC / 'crossing_inventory.csv'):
    no, s = r['DOT_NO'], r['SUBDIV']
    good = LETTERS[sum(int(d) * (i + 1) for i, d in enumerate(no[:6])) % 22] == no[6]
    off, st = project(s, float(r['LON']), float(r['LAT'])); n = county(float(r['LON']), float(r['LAT']))
    if not (good and off < 60 and n == r['COUNTY']): check(False, f'crossing {no}: check letter {good}, {off:.0f} ft from track, county {n} / {r["COUNTY"]}')
    data['xings'].append([no, s, r['MILEPOST'], r['ROAD'], r['COUNTY'], float(r['LAT']), float(r['LON']), 1 if r['PUB_PVT'] == 'PUBLIC' else 0, round(st)])
check(len({x[0] for x in data['xings']}) == len(data['xings']), f"{len(data['xings'])} crossings, all numbers good, on the track and in the county listed")

# ---------------------------------------------------------------- stations, sidings, 911 list
data['stations'] = [[r['subdivision'], float(r['milepost']), r['station']] for r in rows(HERE / 'stations.csv')]
data['sidings'] = [pack(simplify(c)) for c in sidings]
ws = openpyxl.load_workbook(SRC / '911_centers.xlsx').active
centers = {r[0]: {'center': r[1], 'phone': r[2], 'backup': r[3], 'tested': f'{r[4]:%Y-%m-%d}', 'note': r[5] or ''} for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}
check(set(centers) == {n for n, _ in polys}, 'a 911 center for every county')

page = (HERE / 'locator_template.html').read_text(encoding='utf-8')
page = page.replace('/*TRACK_DATA*/', json.dumps(data, separators=(',', ':')))
page = page.replace('/*CENTERS*/', '{\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in centers.items()) + '\n}')
page = page.replace('/*VERSION*/', VERSION)
OUT.write_text(page, encoding='utf-8', newline='\n')
check(OUT.stat().st_size <= 350 * 1024, f'{OUT.name} is {OUT.stat().st_size / 1024:.0f} KB (limit 350)')
