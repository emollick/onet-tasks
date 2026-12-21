# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## gis\_build\_kit/browser\_run.mjs

[Open the file](output/gis_build_kit/browser_run.mjs) · MJS file, 3 KB

```
// Opens the locator in Edge or Chrome, types each line into the box, presses Enter, and prints what came back.
//   node browser_run.mjs  LOCATOR_HTML  LINES_JSON  [BROWSER_PATH]     (Node 22 or later)
import {spawn} from 'node:child_process';import {readFileSync,mkdtempSync} from 'node:fs';import {tmpdir} from 'node:os';import {join,resolve} from 'node:path';import {pathToFileURL} from 'node:url';
const [,,html,lines,exe='google-chrome']=process.argv,list=JSON.parse(readFileSync(lines));
const b=spawn(exe,['--headless=new','--no-sandbox','--remote-debugging-port=0','--user-data-dir='+mkdtempSync(join(tmpdir(),'loc')),'--window-size=1920,1080','about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise(r=>{let s='';b.stderr.on('data',d=>{s+=d;const m=s.match(/ws:\/\/127\.0\.0\.1:(\d+)/);if(m)r(m[1]);});});
const tab=(await (await fetch(`http://127.0.0.1:${ws}/json`)).json()).find(t=>t.type==='page');
const s=new WebSocket(tab.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let id=0;const wait=new Map(),errs=[];
s.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)wait.get(m.id)(m);else if(m.method==='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.exception?.description);};
const send=(method,params={})=>new Promise(r=>{wait.set(++id,m=>{if(m.error)throw Error(JSON.stringify(m.error));r(m.result);});s.send(JSON.stringify({id,method,params}));});
const ev=async x=>{const r=await send('Runtime.evaluate',{expression:x,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description);return r.result.value;};
await send('Runtime.enable');await send('Page.enable');await send('Page.navigate',{url:pathToFileURL(resolve(html)).href});
for(let i=0;i<100&&!await ev('document.readyState==="complete"&&typeof locate==="function"&&!!window.mapState');i++)await new Promise(r=>setTimeout(r,50));
const key=async(k,c)=>{for(const type of['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:k,code:k,windowsVirtualKeyCode:c,...(k==='Enter'&&type==='keyDown'?{text:'\r'}:{})});};
const out=[];
for(const t of list){await key('Escape',27);await send('Input.insertText',{text:t});await key('Enter',13);
  out.push(await ev('({typed:document.getElementById("q").value,...JSON.parse(JSON.stringify(window.lastResult)),screen:document.getElementById("out").innerText})'));}
const notes=await ev('SIGN');const posts={};for(const g of notes)if(g.st!==null)(posts[g.sub+g.n]??=[]).push(g.st);
process.stdout.write(JSON.stringify({results:out,posts,errors:errs}),()=>{s.close();b.kill();process.exit(0);});
```

## gis\_build\_kit/build\_locator.py

[Open the file](output/gis_build_kit/build_locator.py) · Python code, 9 KB

```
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
```

## gis\_build\_kit/locator\_template.html

[Open the file](output/gis_build_kit/locator_template.html) · web page, 39 KB

```
Milepost Locator 

     Find  

    +  −  Back to place  Whole railway
```

## gis\_build\_kit/mile\_lengths.csv

[Open the file](output/gis_build_kit/mile_lengths.csv) · CSV table, 6 KB

| subdivision | from\_mp | to\_mp | feet | remarks |
|---|---|---|---|---|
| CRW | 5.30 | 6.00 | 3696 | Begin sub. 5.30 |
| CRW | 6.00 | 7.00 | 5336 | Yard limit 6.4 |
| CRW | 7.00 | 8.00 | 5290 |   |
| CRW | 8.00 | 9.00 | 5212 |   |
| CRW | 9.00 | 10.00 | 5282 | Br 9.3, 62 ft DPG |
| CRW | 10.00 | 11.00 | 5208 |   |
| CRW | 11.00 | 12.00 | 5231 |   |
| CRW | 12.00 | 13.00 | 5249 |   |
| CRW | 13.00 | 14.00 | 5283 | Siding Plymouth Creek |
| CRW | 14.00 | 15.00 | 5396 |   |
| CRW | 15.00 | 16.00 | 5344 |   |
| CRW | 16.00 | 17.00 | 5222 |   |
| CRW | 17.00 | 18.00 | 5134 |   |
| CRW | 18.00 | 19.00 | 5250 |   |
| CRW | 19.00 | 20.00 | 5286 | Curve 2 deg 10 |
| CRW | 20.00 | 21.00 | 5274 |   |
| CRW | 21.00 | 22.00 | 5310 |   |
| CRW | 22.00 | 23.00 | 5285 | Siding Orchard Lake |
| CRW | 23.00 | 24.00 | 5220 |   |
| CRW | 24.00 | 25.00 | 5339 |   |
| CRW | 25.00 | 26.00 | 5250 |   |
| CRW | 26.00 | 27.00 | 5238 |   |
| CRW | 27.00 | 28.00 | 5204 |   |
| CRW | 28.00 | 29.00 | 5216 | Crow River br 28.6, 3 spans |
| CRW | 29.00 | 30.00 | 5274 |   |
| CRW | 30.00 | 31.00 | 5332 |   |
| CRW | 31.00 | 32.00 | 5315 | Siding Albion |
| CRW | 32.00 | 33.00 | 5158 |   |
| CRW | 33.00 | 34.00 | 5256 |   |
| CRW | 34.00 | 35.00 | 5244 |   |
| CRW | 35.00 | 36.00 | 5263 |   |
| CRW | 36.00 | 37.00 | 5251 |   |
| CRW | 37.00 | 38.00 | 5168 | Detector 37.5 |
| CRW | 38.00 | 39.00 | 5246 |   |
| CRW | 39.00 | 40.00 | 5262 |   |
| CRW | 40.00 | 41.00 | 5388 |   |
| CRW | 41.00 | 42.00 | 5237 |   |
| CRW | 42.00 | 43.00 | 5225 |   |
| CRW | 43.00 | 44.00 | 5257 |   |
| CRW | 44.00 | 45.00 | 5188 | Siding Stockholm |
| CRW | 45.00 | 46.00 | 5199 |   |
| CRW | 46.00 | 47.00 | 5227 |   |
| CRW | 47.00 | 48.00 | 5316 |   |
| CRW | 48.00 | 49.00 | 5390 |   |
| CRW | 49.00 | 50.00 | 5386 | Culvert 6x8 box |
| CRW | 50.00 | 51.00 | 5211 |   |
| CRW | 51.00 | 52.00 | 5155 |   |
| CRW | 52.00 | 53.00 | 5331 |   |
| CRW | 53.00 | 54.00 | 5145 |   |
| CRW | 54.00 | 55.00 | 5279 |   |
| CRW | 55.00 | 56.00 | 5276 |   |
| CRW | 56.00 | 57.00 | 5232 |   |
| CRW | 57.00 | 58.00 | 5307 |   |
| CRW | 58.00 | 59.00 | 5332 | Jct. switch 58.52 |
| CRW | 59.00 | 60.00 | 5274 |   |
| CRW | 60.00 | 61.00 | 5291 |   |
| CRW | 61.00 | 62.00 | 5226 |   |
| CRW | 62.00 | 63.00 | 5175 | Begin 1998 line change 62.7 |
| CRW | 63.00 | 64.00 | 5295 |   |

… (168 more rows in the original file)

## gis\_build\_kit/README.txt

[Open the file](output/gis_build_kit/README.txt) · text, 1 KB

```
MILEPOST LOCATOR: REBUILDING IT (for GIS)

Dispatchers do not need this folder. They need only milepost_locator.html.

When a source changes
1. Put the new file in the inputs folder under its existing name. If the Track Chart Supplement changes,
   edit mile_lengths.csv here. If the timetable stations change, edit stations.csv here.
   Remarks like the 156 sign and posts that are down come from the sign survey, not from typing.
2. python build_locator.py INPUT_FOLDER milepost_locator.html "2, MONTH YEAR"
   The last part is the version shown at the bottom of the screen. Change it every time.
   It stops with CHECK FAILED if the mile lengths do not match the centerline, a crossing number is bad,
   a crossing is off the track or in the wrong county, or a county has no 911 center.
3. python run_tests.py INPUT_FOLDER milepost_locator.html OUTPUT_FOLDER BROWSER_PATH
   Types every test call and hi-rail stop into the page in a real browser and writes both CSV files.
   Compare test_results.csv with the last one. Only rows touched by the change should differ.
4. Replace the file on the shared drive and on every tablet.

Needs: Python 3 with pyproj and openpyxl. Step 3 also needs Node 22 or later, and Edge or Chrome.

Rules set in locator_template.html: both counties are given within 300 feet of a county line
(NEAR_LINE_FT); the line is mentioned within a quarter mile (MENTION_LINE_FT).

run_tests.py labels the nine April 21 stops and the 156 sign stop by name. Change those lines for new checks.
```

## gis\_build\_kit/run\_tests.py

[Open the file](output/gis_build_kit/run_tests.py) · Python code, 4 KB

```
"""Run the test calls and the hi-rail stops through the finished locator in a real browser.

    python run_tests.py  INPUT_FOLDER  LOCATOR_HTML  OUTPUT_FOLDER  [BROWSER_PATH]

Writes test_results.csv and hirail_comparison.csv. Needs Node 22+, and Edge or Chrome.
"""
import csv, json, subprocess, sys, tempfile
from pathlib import Path
from pyproj import Geod
import openpyxl
SRC, HTML, OUT = (Path(p) for p in sys.argv[1:4]); EXE = sys.argv[4:]
G = Geod(ellps='WGS84'); feet = lambda a, b: G.inv(a[1], a[0], b[1], b[0])[2] / .3048

calls = list(csv.DictReader(open(SRC / 'test_calls.csv', encoding='utf-8-sig')))
ws = openpyxl.load_workbook(SRC / 'hirail_checks_apr2026.xlsx').active
stops = [r for r in ws.iter_rows(min_row=5, values_only=True) if r[0]]
lines = [c['as_typed'] for c in calls]
for r in stops:                    # the milepost reported, then the post the counter was set at
    ft = round((r[5] - r[6]) * 5280)
    lines += [f'{r[4]} {r[5]:g}', f'{r[4]} post {r[6]}']
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(lines, f)
run = json.loads(subprocess.run(['node', str(Path(__file__).with_name('browser_run.mjs')), str(HTML), f.name, *EXE], capture_output=True, text=True, check=True).stdout)
assert not run['errors'], run['errors']
res = run['results']; assert [r['typed'] for r in res] == lines

with open(OUT / 'test_results.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow('call_id as_typed status place_no subdivision milepost crossing_no lat lon usng county center_1 center_2 message'.split())
    for c, r in zip(calls, res):
        assert r['message'] in r['screen'] or not r['message']
        if not r['places']: w.writerow([c['call_id'], c['as_typed'], r['status']] + [''] * 10 + [r['message']])
        for i, p in enumerate(r['places'], 1):
            cs = [x['center'] for x in p['centers']] + ['']
            w.writerow([c['call_id'], c['as_typed'], r['status'], i, p['sub'], p['milepost'], p['crossing'], p['lat'], p['lon'], p['usng'],
                        ' / '.join(p['counties']), cs[0], cs[1], ' '.join([r['message'], *p['notes']]).strip()])

# ---- hi-rail: distance from each stop to the place given for the milepost reported
from importlib import util
tail = res[len(calls):]; rows = []
for k, r in enumerate(stops):
    a, post = tail[2 * k], tail[2 * k + 1]; gps = (r[7], r[8])
    d = [(feet(gps, (float(p['lat']), float(p['lon']))), i, p) for i, p in enumerate(a['places'], 1)]
    best = min(d, key=lambda x: x[0]); other = [round(x[0]) for x in d if x is not best]
    rows.append((r, a, best, other, post))
# the same stops measured the way the counter measured them: 5,280 ft to the mile from the post it was set at
from bisect import bisect_right
sys.argv = ['', str(SRC), str(Path(tempfile.gettempdir()) / 'unused.html')]
import io, contextlib
spec = util.spec_from_file_location('build', Path(__file__).with_name('build_locator.py')); B = util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(B)
fails = 0
with open(OUT / 'hirail_comparison.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow('check date unit operator subdivision reported_mp counter_set_at_post stop_lat stop_lon locator_status place_used locator_lat locator_lon distance_ft within_100_ft within_300_ft other_place_distance_ft distance_from_post_ft explanation operator_remarks'.split())
    for r, a, (d, i, p), other, post in rows:
        s = r[4]; run_ft = (r[5] - r[6]) * 5280
        c = min(feet(gps, tuple(reversed(B.TO_LL.transform(*B.at(s, st + run_ft))))) for gps in [(r[7], r[8])] for st in run['posts'][f'{s}{r[6]}'])
        why = ''
        if s == 'CHP' and r[6] == 140: why = f'Counter set at post 140 and not reset for {r[5] - 140:.1f} miles.'
        if s == 'CHP' and r[5] == 156: why = 'Stopped at the 156 sign, which stands 640 ft west of milepost 156.'
        if other: why = 'Milepost used twice on this subdivision; compared with the nearer of the two places.'
        w.writerow([r[0], f'{r[1]:%Y-%m-%d}', r[2], r[3], s, f'{r[5]:g}', r[6], f'{r[7]:.6f}', f'{r[8]:.6f}', a['status'], i, p['lat'], p['lon'], round(d),
                    'yes' if d <= 100 else 'NO', 'yes' if d <= 300 else 'NO', other[0] if other else '', round(c), why, r[9] or ''])
ds = [x[2][0] for x in rows]
print(f'{len(calls)} calls. {len(ds)} stops: {sum(d <= 100 for d in ds)} within 100 ft ({sum(d <= 100 for d in ds) / len(ds):.1%}), {sum(d > 300 for d in ds)} beyond 300 ft, worst {max(ds):.0f} ft')
```

## gis\_build\_kit/stations.csv

[Open the file](output/gis_build_kit/stations.csv) · CSV table, 1 KB

| subdivision | milepost | station |
|---|---|---|
| CRW | 5.3 | Shingle Creek |
| CRW | 13.7 | Plymouth Creek |
| CRW | 22.4 | Orchard Lake |
| CRW | 31.9 | Albion |
| CRW | 44.6 | Stockholm |
| CRW | 58.52 | Collinwood Jct. |
| CRW | 68.1 | Manannah |
| CRW | 82.5 | Irving |
| CRW | 96.3 | Dovre |
| CHP | 108.9 | Kildare |
| CHP | 125.6 | Hoff |
| CHP | 138.3 | Darnen |
| CHP | 152.7 | Rendsville |
| CHP | 163.4 | Macsville |
| CHP | 174.2 | Logan |
| CHP | 187.6 | Champion |
| CHP | 200.46 | Breckenridge Jct. |
| EDV | 9.8 | Forest City |
| EDV | 19.3 | Eden Lake |
| EDV | 27.62 | Paynesville Pit |

## handover\_note.docx

[Open the file](output/handover_note.docx) · Word document, 39 KB

**To:** Kathryn Rodriguez, Chief Dispatcher **From:** Carmen Choi **Copy:** Delia Zhou **Date:** May 22, 2026

Kathryn, the locator is built, and it handles all 78 of your test calls the way your requirements ask. **It did not pass the hi-rail test as you wrote it:** 42 of 51 stops (82 percent) came within 100 feet, and you asked for 95 percent. Seven were more than 300 feet off, the worst 646. All nine misses trace to how the milepost was called in, not to where the locator put it. I recommend going live June 1, with those nine stops run again first. That is your decision.

#### How the testing came out

**Your test calls.** One place was found for 57, two places to choose from for 8, no such place for 9, a misheard crossing number for 2, and another railroad’s crossing for 2. I checked each place against the track chart, the sign survey or the crossing list.

**The April hi-rail stops.**

| **Stops**                     | **How many** | **Within 100 ft** | **Over 300 ft** | **Worst** |
|-------------------------------|--------------|-------------------|-----------------|-----------|
| All, as called in             | 51           | 42                | 7               | 646 ft    |
| Chippewa 141 to 149, April 21 | 9            | 1                 | 6               | 624 ft    |
| At the Chippewa 156 sign      | 1            | 0                 | 1               | 646 ft    |
| All the others                | 41           | 41                | 0               | 82 ft     |

On April 21 the crew set their counter at post 140 and ran to 149.42 without setting it again. A counter allows 5,280 feet to every mile, but those miles run about 5,350, so each reading was further out than the last. Measured the way the counter measured, from post 140, all nine land within 15 feet. The other miss was a crew stopped at the 156 sign, which is not at milepost 156. Ask the locator for “post 156” and it is 7 feet off.

#### What your dispatchers need to know

- **A crossing number is the surest thing to ask for.** The letter catches most mishearing.

- **Ask which post a counter was last set at.** If it was miles back, the place on the screen can be off by hundreds of feet.

- **Type “post” only when the crew is standing at the sign.** The Chippewa 156 sign is 640 feet west of milepost 156.

- **Crow River 70.80 to 72.35 exists twice,** about 1.6 miles apart at Mud Lake. The screen shows both. Ask which crossing they passed last and which way they were going. Both places are in Meeker County.

- **Chippewa has nothing between 121.40 and 123.15.** The numbers jump. Ask again.

- **Chippewa mile 163 is 9,306 feet long.** A crew counting from post 163 could be up to three-quarters of a mile from where the decimal falls. Ask for feet from the post and type CHP 163 + the feet.

- **Two 911 centers means the county line is close.** Call the first one, and keep the second number ready. Five of your test calls do this.

- **Three posts are down:** Chippewa 134, Eden Valley 17 and 18. Nobody can be standing at them.

- **It only knows main track,** not yards, trains or road access. For our 32 private crossings, ask how to get in.

#### What you need to decide

1.  **Go live June 1 without a passing hi-rail test?** I recommend yes, if the nine stops (Chippewa 142.05 to 149.42, and 156) are run again by May 29, setting the counter at every post and calling the 156 sign as “post 156.” If they do not come within 100 feet, stay on the binder until we know why.

2.  **Make it a rule to set the counter at every post?** I recommend asking L. Peters in Rules for it. The locator cannot fix a bad reading.

3.  **Who looks after the 911 numbers?** I recommend your office. They were last test-called March 2 to 11. Please have all ten called again before June 1.

4.  **Ask Track to put back the three posts?** I recommend yes, and marking the doubled 71 and 72 signs on the Crow River “east” and “west.”

**One check is still open.** I tested in Chrome at your desk and tablet screen sizes, not in Edge on a dispatch computer or on a real tablet. Please ask Nancy to open it on one of each before June 1.

#### What I decided while you were out

- **County lines.** You get both centers when the line is within 300 feet, or within the rounding of the milepost. For example, 28.6 could be anything from 28.55 to 28.65. Within a quarter mile, the message just mentions the line.

- **Dovre.** MP 96.3 is one place, where the two subdivisions meet. The results file lists it under Crow River.

- **The two April stops at Mud Lake** (71.25 and 71.6) gave two places each. I measured to the nearer one.

- **One extra answer, TYPE IT AGAIN.** It comes up when the entry cannot be read, such as a misspelled subdivision. It does not guess.

- **Small extras.** The screen also shows back-up 911 lines, the notes from the 911 list and the nearest crossings. You can type POST 156 + 500 for feet counted from a sign.

#### Keeping it current

Nobody edits the locator by hand. Tell GIS what changed. We rebuild it, run your 78 calls again, and replace the copy on the shared drive and every tablet. These are my proposed arrangements:

| **What changes**                        | **Who tells GIS**          | **When**                                            |
|-----------------------------------------|----------------------------|-----------------------------------------------------|
| A 911 number or center                  | Your office                | The same day. Test-call all ten every three months. |
| A post goes down, goes back up or moves | Track                      | When it happens, and after each fall sign survey    |
| Crossings, track chart or timetable     | Engineering Records, Rules | Before the new issue takes effect                   |

The version and the dates of the last 911 test calls are at the bottom of the screen. This is version 1, May 2026. If a machine shows a different version from the rest, its copy is wrong.

## hirail\_comparison.csv

[Open the file](output/hirail_comparison.csv) · CSV table, 7 KB

| check | date | unit | operator | subdivision | reported\_mp | counter\_set\_at\_post | stop\_lat | stop\_lon | locator\_status | place\_used | locator\_lat | locator\_lon | distance\_ft | within\_100\_ft | within\_300\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FC-01 | 2026-04-14 | HR-207 | G. Dunn | EDV | 2.08 | 2 | 45.149786 | -94.361506 | FOUND | 1 | 45.14980 | -94.36152 | 6 | yes | yes |
| FC-02 | 2026-04-14 | HR-207 | G. Dunn | EDV | 6.31 | 6 | 45.209090 | -94.379585 | FOUND | 1 | 45.20910 | -94.37963 | 12 | yes | yes |
| FC-03 | 2026-04-14 | HR-207 | G. Dunn | EDV | 9.8 | 9 | 45.258003 | -94.397747 | FOUND | 1 | 45.25814 | -94.39778 | 51 | yes | yes |
| FC-04 | 2026-04-14 | HR-207 | G. Dunn | EDV | 13.15 | 13 | 45.302839 | -94.421763 | FOUND | 1 | 45.30284 | -94.42174 | 6 | yes | yes |
| FC-05 | 2026-04-14 | HR-207 | G. Dunn | EDV | 16.22 | 16 | 45.344310 | -94.440665 | FOUND | 1 | 45.34431 | -94.44069 | 6 | yes | yes |
| FC-06 | 2026-04-14 | HR-207 | G. Dunn | EDV | 21.44 | 21 | 45.417298 | -94.466574 | FOUND | 1 | 45.41736 | -94.46663 | 27 | yes | yes |
| FC-07 | 2026-04-14 | HR-207 | G. Dunn | EDV | 25.1 | 25 | 45.465493 | -94.499090 | FOUND | 1 | 45.46549 | -94.49909 | 1 | yes | yes |
| FC-08 | 2026-04-15 | HR-207 | G. Dunn | CRW | 7.12 | 7 | 45.024024 | -93.336924 | FOUND | 1 | 45.02403 | -93.33695 | 7 | yes | yes |
| FC-09 | 2026-04-15 | HR-207 | G. Dunn | CRW | 14.25 | 14 | 45.043885 | -93.477731 | FOUND | 1 | 45.04387 | -93.47786 | 34 | yes | yes |
| FC-10 | 2026-04-15 | HR-207 | G. Dunn | CRW | 22.4 | 22 | 45.036082 | -93.642360 | FOUND | 1 | 45.03610 | -93.64237 | 7 | yes | yes |
| FC-11 | 2026-04-15 | HR-207 | G. Dunn | CRW | 28.1 | 28 | 45.052526 | -93.755852 | FOUND | 1 | 45.05252 | -93.75582 | 9 | yes | yes |
| FC-12 | 2026-04-15 | HR-207 | G. Dunn | CRW | 33.21 | 33 | 45.069828 | -93.856769 | FOUND | 1 | 45.06984 | -93.85675 | 7 | yes | yes |
| FC-13 | 2026-04-15 | HR-207 | G. Dunn | CRW | 41.36 | 41 | 45.096326 | -94.017029 | FOUND | 1 | 45.09631 | -94.01693 | 26 | yes | yes |
| FC-14 | 2026-04-15 | HR-207 | G. Dunn | CRW | 47.08 | 47 | 45.089375 | -94.132055 | FOUND | 1 | 45.08938 | -94.13208 | 7 | yes | yes |
| FC-15 | 2026-04-15 | HR-207 | G. Dunn | CRW | 55.2 | 55 | 45.109622 | -94.293887 | FOUND | 1 | 45.10964 | -94.29388 | 7 | yes | yes |
| FC-16 | 2026-04-15 | HR-207 | G. Dunn | CRW | 60.15 | 60 | 45.130343 | -94.389977 | FOUND | 1 | 45.13033 | -94.39000 | 8 | yes | yes |
| FC-17 | 2026-04-15 | HR-207 | G. Dunn | CRW | 66.3 | 66 | 45.189604 | -94.473944 | FOUND | 1 | 45.18958 | -94.47388 | 19 | yes | yes |
| FC-18 | 2026-04-15 | HR-207 | G. Dunn | CRW | 71.25 | 71 | 45.195882 | -94.568846 | CHOOSE | 1 | 45.19585 | -94.56893 | 25 | yes | yes |
| FC-19 | 2026-04-15 | HR-207 | G. Dunn | CRW | 71.6 | 71 | 45.191839 | -94.606304 | CHOOSE | 2 | 45.19186 | -94.60662 | 82 | yes | yes |
| FC-20 | 2026-04-15 | HR-207 | G. Dunn | CRW | 74.33 | 74 | 45.198030 | -94.662141 | FOUND | 1 | 45.19805 | -94.66222 | 22 | yes | yes |
| FC-21 | 2026-04-15 | HR-207 | G. Dunn | CRW | 81.17 | 81 | 45.215077 | -94.799869 | FOUND | 1 | 45.21506 | -94.79979 | 21 | yes | yes |
| FC-22 | 2026-04-15 | HR-207 | G. Dunn | CRW | 88.05 | 88 | 45.243559 | -94.934130 | FOUND | 1 | 45.24355 | -94.93408 | 13 | yes | yes |
| FC-23 | 2026-04-15 | HR-207 | G. Dunn | CRW | 93.41 | 93 | 45.268791 | -95.037946 | FOUND | 1 | 45.26880 | -95.03797 | 7 | yes | yes |
| FC-24 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 98.2 | 98 | 45.293061 | -95.129963 | FOUND | 1 | 45.29307 | -95.12996 | 3 | yes | yes |
| FC-25 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 103.11 | 103 | 45.315700 | -95.224417 | FOUND | 1 | 45.31569 | -95.22440 | 6 | yes | yes |
| FC-26 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 107.36 | 107 | 45.329865 | -95.308019 | FOUND | 1 | 45.32983 | -95.30793 | 26 | yes | yes |
| FC-27 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 112.05 | 112 | 45.359192 | -95.394666 | FOUND | 1 | 45.35919 | -95.39466 | 2 | yes | yes |
| FC-28 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 118.22 | 118 | 45.403078 | -95.503880 | FOUND | 1 | 45.40307 | -95.50384 | 11 | yes | yes |
| FC-29 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 121.2 | 121 | 45.433307 | -95.547060 | FOUND | 1 | 45.43329 | -95.54706 | 6 | yes | yes |
| FC-30 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 123.6 | 124 | 45.438836 | -95.557865 | FOUND | 1 | 45.43882 | -95.55788 | 7 | yes | yes |
| FC-31 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 127.14 | 127 | 45.468474 | -95.617979 | FOUND | 1 | 45.46850 | -95.61805 | 21 | yes | yes |
| FC-32 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 131.3 | 131 | 45.497869 | -95.694337 | FOUND | 1 | 45.49789 | -95.69438 | 13 | yes | yes |
| FC-33 | 2026-04-16 | HR-214 | J. Reynolds | CHP | 137.18 | 137 | 45.540349 | -95.798844 | FOUND | 1 | 45.54038 | -95.79891 | 20 | yes | yes |
| FC-34 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 141.12 | 140 | 45.568966 | -95.870120 | FOUND | 1 | 45.56905 | -95.87033 | 62 | yes | yes |
| FC-35 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 142.05 | 140 | 45.575223 | -95.887054 | FOUND | 1 | 45.57540 | -95.88753 | 138 | NO | yes |
| FC-36 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 143.3 | 140 | 45.586744 | -95.906045 | FOUND | 1 | 45.58726 | -95.90651 | 223 | NO | yes |
| FC-37 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 144.41 | 140 | 45.600346 | -95.918257 | FOUND | 1 | 45.60105 | -95.91888 | 302 | NO | NO |
| FC-38 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 145.24 | 140 | 45.610191 | -95.927973 | FOUND | 1 | 45.61079 | -95.92906 | 354 | NO | NO |
| FC-39 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 146.5 | 140 | 45.620572 | -95.949353 | FOUND | 1 | 45.62122 | -95.95077 | 433 | NO | NO |
| FC-40 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 147.36 | 140 | 45.627580 | -95.964059 | FOUND | 1 | 45.62835 | -95.96562 | 488 | NO | NO |
| FC-41 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 148.6 | 140 | 45.640665 | -95.981055 | FOUND | 1 | 45.64199 | -95.98231 | 580 | NO | NO |
| FC-42 | 2026-04-21 | HR-214 | J. Reynolds | CHP | 149.42 | 140 | 45.650459 | -95.990662 | FOUND | 1 | 45.65188 | -95.99202 | 624 | NO | NO |
| FC-43 | 2026-04-22 | HR-207 | G. Dunn | CHP | 151.1 | 151 | 45.672249 | -96.010951 | FOUND | 1 | 45.67223 | -96.01090 | 15 | yes | yes |
| FC-44 | 2026-04-22 | HR-207 | G. Dunn | CHP | 154.28 | 154 | 45.712187 | -96.043139 | FOUND | 1 | 45.71213 | -96.04310 | 23 | yes | yes |
| FC-45 | 2026-04-22 | HR-207 | G. Dunn | CHP | 156 | 156 | 45.735598 | -96.060745 | FOUND | 1 | 45.73404 | -96.05954 | 646 | NO | NO |
| FC-46 | 2026-04-22 | HR-207 | G. Dunn | CHP | 161.15 | 161 | 45.801212 | -96.105389 | FOUND | 1 | 45.80124 | -96.10542 | 13 | yes | yes |
| FC-47 | 2026-04-22 | HR-207 | G. Dunn | CHP | 169.33 | 169 | 45.920307 | -96.178379 | FOUND | 1 | 45.92034 | -96.17840 | 13 | yes | yes |
| FC-48 | 2026-04-22 | HR-207 | G. Dunn | CHP | 176.08 | 176 | 46.009434 | -96.234772 | FOUND | 1 | 46.00943 | -96.23477 | 2 | yes | yes |
| FC-49 | 2026-04-22 | HR-207 | G. Dunn | CHP | 183.4 | 183 | 46.088776 | -96.335651 | FOUND | 1 | 46.08875 | -96.33560 | 16 | yes | yes |
| FC-50 | 2026-04-22 | HR-207 | G. Dunn | CHP | 189.12 | 189 | 46.150347 | -96.414995 | FOUND | 1 | 46.15034 | -96.41498 | 5 | yes | yes |
| FC-51 | 2026-04-22 | HR-207 | G. Dunn | CHP | 196.27 | 196 | 46.220323 | -96.524671 | FOUND | 1 | 46.22032 | -96.52469 | 5 | yes | yes |

… (more columns in the original file)

## milepost\_locator.html

[Open the file](output/milepost_locator.html) · web page, 79 KB

```
Milepost Locator 

     Find  

    +  −  Back to place  Whole railway
```

## test\_results.csv

[Open the file](output/test_results.csv) · CSV table, 20 KB

| call\_id | as\_typed | status | place\_no | subdivision | milepost | crossing\_no | lat | lon | usng | county | center\_1 | center\_2 | message |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | 22.6 | CHOOSE | 1 | CRW | 22.6 |   | 45.03683 | -93.64633 | 15T VK 4909 8724 | Hennepin | Hennepin County Emergency Communications |   | The Crow River and Eden Valley both have a milepost 22.6. Ask which subdivision they are on. |
| T01 | 22.6 | CHOOSE | 2 | EDV | 22.6 |   | 45.43260 | -94.47686 | 15T UL 8448 3206 | Stearns | Stearns County Sheriff Dispatch |   | The Crow River and Eden Valley both have a milepost 22.6. Ask which subdivision they are on. |
| T02 | chippewa 118.5 | FOUND | 1 | CHP | 118.5 |   | 45.40608 | -95.50761 | 15T UL 0376 3112 | Swift | Swift County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T03 | CHP 145.5 | FOUND | 1 | CHP | 145.5 |   | 45.61294 | -95.93353 | 15T TL 7127 5523 | Stevens | Stevens County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T04 | CHP 155.8 | FOUND | 1 | CHP | 155.8 |   | 45.73151 | -96.05754 | 14T QR 2893 6842 | Stevens | Stevens County Sheriff Dispatch |   | The 156 sign stands 640 feet west of milepost 156. Ask if they are going by that sign. If they are at it, type CHP POST 156. |
| T05 | CHP at post 134 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | The 134 post on the Chippewa is down, so nobody can be standing at it. Ask which sign they can read, or for a crossing number. |
| T06 | chip 142 plus 5300 | FOUND | 1 | CHP | 142 + 5300 |   | 45.58344 | -95.90308 | 15T TL 7352 5186 | Stevens | Stevens County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T07 | MP 121.3 chip | FOUND | 1 | CHP | 121.3 |   | 45.43414 | -95.54872 | 15T UL 0064 3433 | Pope | Pope County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T08 | 158 + 600 chippewa | FOUND | 1 | CHP | 158 + 600 |   | 45.76094 | -96.08053 | 14T QR 2703 7163 | Grant | Grant County Sheriff Dispatch |   | The Stevens County line is about 510 feet east. |
| T09 | CRW 101.2 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | There is no milepost 101.2 on the Crow River. Crow River mileposts run from 5.30 to 96.30. Ask for it again, or for a crossing number. |
| T10 | post 156 CHP | FOUND | 1 | CHP | 156 |   | 45.73558 | -96.06075 | 14T QR 2867 6887 | Stevens | Stevens County Sheriff Dispatch |   | The 156 sign stands 640 feet west of milepost 156. This is the place at the sign, not the milepost. |
| T11 | xing 391771F | FOUND | 1 | CHP | 180.60 | 391771F | 46.05937 | -96.29640 | 14T QS 0911 0419 | Wilkin | Wilkin County Sheriff Dispatch |   | Check the road with the caller: CSAH 23. |
| T12 | 53.3 crow river | FOUND | 1 | CRW | 53.3 |   | 45.10883 | -94.25545 | 15T VK 0123 9580 | Meeker / Wright | Meeker County Sheriff Dispatch | Wright County Sheriff Dispatch | This is close to the line between Meeker and Wright counties and could be in either. Call Meeker first, and have the Wright number ready. |
| T13 | CRW 72.8 | FOUND | 1 | CRW | 72.8 |   | 45.19395 | -94.63092 | 15T UL 7189 0578 | Meeker | Meeker County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T14 | 067-352T crossing | NOT\_OURS |   |   |   |   |   |   |   |   |   |   | 067352T is a good US crossing number, but it is not a crossing on our railway. Ask which railroad and phone number are on the blue sign. That railroad needs the call. |
| T15 | MP 122.7 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | Chippewa mileposts jump from 121.40 straight to 123.15, so there is no 122.7. If it came off a counter, the counter was not reset at the jump. Ask for it again, or for a crossing number. |
| T16 | MP 71.2 | CHOOSE | 1 | CRW | 71.2 |   | 45.19619 | -94.56801 | 15T UL 7683 0594 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 1 is the eastern one: County Road 114 (391297K) is 0.6 mi east; pit haul road (391299Y) … |
| T16 | MP 71.2 | CHOOSE | 2 | CRW | 71.2 |   | 45.19114 | -94.59826 | 15T UL 7445 0542 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 2 is the western one: pit haul road (391299Y) is 1.0 mi east; 170th St SW (391302E) is … |
| T17 | CRW 40.25 | FOUND | 1 | CRW | 40.25 |   | 45.09651 | -93.99436 | 15T VK 2176 9415 | Wright | Wright County Sheriff Dispatch |   | Hundredths usually come off a counter. Ask which post it was last set at. If that was miles back, the place can be off by hundreds of feet. |
| T18 | milepost 150.2 | FOUND | 1 | CHP | 150.2 |   | 45.66126 | -96.00112 | 14T QR 3362 6078 | Stevens | Stevens County Sheriff Dispatch |   | No subdivision was given. Only the Chippewa has a milepost 150.2. Make sure that is where they are. |
| T19 | CRW MP 59.9 | FOUND | 1 | CRW | 59.9 |   | 45.12875 | -94.38540 | 15T UK 9105 9818 | Meeker | Meeker County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T20 | eden valley 15.0 | FOUND | 1 | EDV | 15.0 |   | 45.32719 | -94.43665 | 15T UL 8741 2030 | Meeker | Meeker County Sheriff Dispatch |   | The Stearns County line is about 1,160 feet north. |
| T21 | MP 14.6 | CHOOSE | 1 | CRW | 14.6 |   | 45.04357 | -93.48516 | 15T VK 6179 8790 | Hennepin | Hennepin County Emergency Communications |   | The Crow River and Eden Valley both have a milepost 14.6. Ask which subdivision they are on. |
| T21 | MP 14.6 | CHOOSE | 2 | EDV | 14.6 |   | 45.32193 | -94.43342 | 15T UL 8765 1971 | Meeker | Meeker County Sheriff Dispatch |   | The Crow River and Eden Valley both have a milepost 14.6. Ask which subdivision they are on. |
| T22 | CRW 12.4 | FOUND | 1 | CRW | 12.4 |   | 45.04350 | -93.44027 | 15T VK 6532 8787 | Hennepin | Hennepin County Emergency Communications |   | One place fits. Say it back to the caller. |
| T23 | 148.7 chip | FOUND | 1 | CHP | 148.7 |   | 45.64320 | -95.98350 | 15T TL 6750 5873 | Stevens | Stevens County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T24 | post 188 Chippewa | FOUND | 1 | CHP | 188 |   | 46.13797 | -96.39944 | 14T QS 0086 1266 | Wilkin | Wilkin County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T25 | MP 71.5 CRW | CHOOSE | 1 | CRW | 71.5 |   | 45.19416 | -94.57357 | 15T UL 7639 0572 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 1 is the eastern one: County Road 114 (391297K) is 0.9 mi east; pit haul road (391299Y) … |
| T25 | MP 71.5 CRW | CHOOSE | 2 | CRW | 71.5 |   | 45.19168 | -94.60453 | 15T UL 7396 0549 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 2 is the western one: pit haul road (391299Y) is 1.3 mi east; 170th St SW (391302E) is … |
| T26 | MP 15.2 Eden Valley | FOUND | 1 | EDV | 15.2 |   | 45.32984 | -94.43827 | 15T UL 8729 2059 | Meeker / Stearns | Meeker County Sheriff Dispatch | Stearns County Sheriff Dispatch | This is close to the line between Meeker and Stearns counties and could be in either. Call Meeker first, and have the Stearns number ready. |
| T27 | xing 391302E | FOUND | 1 | CRW | 71.90 | 391302E | 45.19241 | -94.61296 | 15T UL 7330 0559 | Meeker | Meeker County Sheriff Dispatch |   | Check the road with the caller: 170th St SW. Mileposts 70.80 to 72.35 are used twice here. The crossing number settles it: this is the western one. |
| T28 | CHP 156 + 500 | FOUND | 1 | CHP | 156 + 500 |   | 45.73524 | -96.06049 | 14T QR 2869 6883 | Stevens | Stevens County Sheriff Dispatch |   | This is counted from milepost 156. The 156 sign stands 640 feet west of it. If they counted from the sign, type CHP POST 156 + 500. |
| T29 | EDV 17 plus 4,900 | FOUND | 1 | EDV | 17 + 4900 |   | 45.36895 | -94.44253 | 15T UL 8703 2494 | Stearns | Stearns County Sheriff Dispatch |   | The 17 post is down. Ask what they measured from. |
| T30 | MP 96.3 | FOUND | 1 | CRW | 96.3 |   | 45.28174 | -95.09418 | 15T UL 3575 1638 | Kandiyohi | Kandiyohi County Sheriff Dispatch |   | This is Dovre, where the Crow River ends and the Chippewa begins. Both names mean this same place. |
| T31 | 133.9 CHP | FOUND | 1 | CHP | 133.9 |   | 45.51408 | -95.74199 | 15T TL 8583 4371 | Pope | Pope County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T32 | DOT 068-953F | FOUND | 1 | EDV | 25.76 | 068953F | 45.47435 | -94.50379 | 15T UL 8246 3674 | Stearns | Stearns County Sheriff Dispatch |   | This is a private crossing, so 911 may not know it by name. Ask how to reach it from the public road. |
| T33 | 201.3 CHP | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | There is no milepost 201.3 on the Chippewa. Chippewa mileposts run from 96.30 to 200.46. Ask for it again, or for a crossing number. |
| T34 | chip 158.3 | FOUND | 1 | CHP | 158.3 |   | 45.76343 | -96.08195 | 14T QR 2690 7190 | Grant | Grant County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T35 | post 17 | FOUND | 1 | CRW | 17 |   | 45.03973 | -93.53403 | 15T VK 5793 8750 | Hennepin | Hennepin County Emergency Communications |   | No subdivision was given. Only the Crow River has a 17 post standing. Make sure that is where they are. The Eden Valley 17 post is down. |
| T36 | post 123 chip | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | Chippewa mileposts jump from 121.40 straight to 123.15, so there is no 123 post. Ask for it again, or for a crossing number. |
| T37 | CHP 122.4 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | Chippewa mileposts jump from 121.40 straight to 123.15, so there is no 122.4. If it came off a counter, the counter was not reset at the jump. Ask for it again, or for a crossing number. |
| T38 | CHP 99.3 | FOUND | 1 | CHP | 99.3 |   | 45.30002 | -95.15029 | 15T UL 3141 1852 | Kandiyohi | Kandiyohi County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T39 | CHP 199.1 | FOUND | 1 | CHP | 199.1 |   | 46.25170 | -96.56356 | 14T PS 8779 2489 | Wilkin | Wilkin County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T40 | 3.4 | FOUND | 1 | EDV | 3.4 |   | 45.16859 | -94.36618 | 15T UL 9264 0258 | Meeker | Meeker County Sheriff Dispatch |   | No subdivision was given. Only the Eden Valley has a milepost 3.4. Make sure that is where they are. |
| T41 | post 71 crow river | CHOOSE | 1 | CRW | 71 |   | 45.19755 | -94.56427 | 15T UL 7713 0608 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 1 is the eastern one: County Road 114 (391297K) is 0.4 mi east; pit haul road (391299Y) … |
| T41 | post 71 crow river | CHOOSE | 2 | CRW | 71 |   | 45.19078 | -94.59408 | 15T UL 7477 0537 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 2 is the western one: pit haul road (391299Y) is 0.8 mi east; 170th St SW (391302E) is … |
| T42 | Crow River 70.9 | CHOOSE | 1 | CRW | 70.9 |   | 45.19821 | -94.56244 | 15T UL 7728 0615 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 1 is the eastern one: County Road 114 (391297K) is 0.3 mi east; pit haul road (391299Y) … |
| T42 | Crow River 70.9 | CHOOSE | 2 | CRW | 70.9 |   | 45.19061 | -94.59205 | 15T UL 7493 0535 | Meeker | Meeker County Sheriff Dispatch |   | Two places, 1.6 mi apart: the Crow River uses mileposts 70.80 to 72.35 twice. Ask which crossing they passed last, and which way they were going. Both are in Meeker County, so the 911 center is the same. Place 2 is the western one: pit haul road (391299Y) is 0.7 mi east; 170th St SW (391302E) is … |
| T43 | MP 156.0 Chippewa | FOUND | 1 | CHP | 156.0 |   | 45.73404 | -96.05954 | 14T QR 2877 6870 | Stevens | Stevens County Sheriff Dispatch |   | The 156 sign stands 640 feet west of milepost 156. Ask if they are going by that sign. If they are at it, type CHP POST 156. |
| T44 | xing 391273W | FOUND | 1 | CRW | 55.06 | 391273W | 45.10960 | -94.29098 | 15T UK 9844 9593 | Meeker | Meeker County Sheriff Dispatch |   | Check the road with the caller: CSAH 11. |
| T45 | 163.9 Chippewa | FOUND | 1 | CHP | 163.9 |   | 45.84680 | -96.13409 | 14T QR 2252 8102 | Grant | Grant County Sheriff Dispatch |   | Mile 163 is 9,306 feet long, about 1.8 ordinary miles. Ask how far they are from the 163 post. If they can give it in feet, type CHP 163 + the feet. |
| T46 | EDV 17.5 | FOUND | 1 | EDV | 17.5 |   | 45.36256 | -94.44128 | 15T UL 8712 2423 | Stearns | Stearns County Sheriff Dispatch |   | The 17 post is down, so ask which sign they last saw. |
| T47 | CHP 121 + 3000 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | Mile 121 on the Chippewa is cut short at 121.40, only 2,112 feet past the 121 post. The mileposts then jump to 123.15. Ask for it again, or for a crossing number. |
| T48 | CHP 158.0 | FOUND | 1 | CHP | 158.0 |   | 45.75944 | -96.07956 | 14T QR 2711 7146 | Stevens / Grant | Stevens County Sheriff Dispatch | Grant County Sheriff Dispatch | This is close to the line between Stevens and Grant counties and could be in either. Call Stevens first, and have the Grant number ready. |
| T49 | CHP 163.5 | FOUND | 1 | CHP | 163.5 |   | 45.83722 | -96.12906 | 14T QR 2295 7997 | Grant | Grant County Sheriff Dispatch |   | Mile 163 is 9,306 feet long, about 1.8 ordinary miles. Ask how far they are from the 163 post. If they can give it in feet, type CHP 163 + the feet. |
| T50 | CRW 40 + 2000 | FOUND | 1 | CRW | 40 + 2000 |   | 45.09712 | -93.99673 | 15T VK 2157 9422 | Wright | Wright County Sheriff Dispatch |   | One place fits. Say it back to the caller. |
| T51 | xing 391826X | BAD\_NUMBER |   |   |   |   |   |   |   |   |   |   | 391826X cannot be a US crossing number: the letter does not go with those digits, so something was misheard. Ask for all six digits and the letter again, off the blue sign. |
| T52 | CHP 163 + 7,000 | FOUND | 1 | CHP | 163 + 7000 |   | 45.84326 | -96.13223 | 14T QR 2268 8063 | Grant | Grant County Sheriff Dispatch |   | Mile 163 is 9,306 feet long, so this distance is good. |
| T53 | EDV 27.9 | NO\_SUCH\_PLACE |   |   |   |   |   |   |   |   |   |   | There is no milepost 27.9 on the Eden Valley. Eden Valley mileposts run from 0 to 27.62. Ask for it again, or for a crossing number. |

… (27 more rows in the original file)
