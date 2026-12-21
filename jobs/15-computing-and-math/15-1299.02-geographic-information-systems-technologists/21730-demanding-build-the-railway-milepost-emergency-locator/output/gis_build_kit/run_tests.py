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
