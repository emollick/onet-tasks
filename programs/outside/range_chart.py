"""The picture of the range for "no human effort needed": everyday requests and their demanding versions, by three kinds of graders. Reads ranges.json (demanding) and two_judges.csv with our lists (everyday).
usage: OUTSIDE_HOME=/mnt/shared/outside/demanding range_chart.py      writes range.png there (or into the folder RANGES_OUT)
       OUTSIDE_HOME=/mnt/shared/outside/everyday_msg range_chart.py   the same picture with the everyday figures of the second time, when every judge had the AI's message"""
import json, os, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
H = pathlib.Path(os.environ['OUTSIDE_HOME']); OUT = pathlib.Path(os.environ.get('RANGES_OUT') or H); o = json.loads((OUT / 'ranges.json').read_text())
if 'with_message' in o: E, N = o['first_round'], o['with_message']['ruled']; o = json.loads((pathlib.Path(os.environ.get('PROJECT_FILES', '/mnt/shared')) / 'outside/demanding/ranges.json').read_text())
else: E, N = o['everyday_all'], o['everyday']['ruled']
D, W = o['demanding']['ruled'], o['first_round']
INK, SOFT, GRID, BAR = '#191919', '#666666', '#e4e4e4', '#257de0'
cell = lambda x: (x['mean'], x['exact'] if x.get('yes') is not None and (x['yes'] < 5 or x['n'] - x['yes'] < 5) else x['interval'], x['n'])
G = [('Everyday requests', [('Our own graders', cell(E['ours'])), ('Two judges from other companies', cell(E['outside'])), ("Our own, with a neutral judge's list of mistakes", cell(N['neutral']['rule']))]),
     ('Demanding versions', [('Our own graders', cell(W['ours'])), ('Two judges from other companies', cell(W['outside'])), ("Our own, with a neutral judge's list of mistakes", cell(D['neutral']['rule']))])]
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Inter', 'Liberation Sans', 'Arial', 'DejaVu Sans'], 'font.size': 11}); fig, ax = plt.subplots(figsize=(9.2, 4.5), dpi=200); fig.patch.set_facecolor('white'); y = 0; T = []
for g, L in G:
    ax.text(-52, y, g, fontsize=12, fontweight='bold', color=INK, va='center'); y += 1
    for n, (m, (a, b), k) in L:
        if m > .05: ax.add_patch(FancyBboxPatch((0, y - .21), m, .42, boxstyle='round,pad=0,rounding_size=0.55', mutation_aspect=.16, lw=0, fc=BAR)); ax.add_patch(Rectangle((0, y - .21), min(m, .9), .42, lw=0, fc=BAR))
        ax.plot([a, b], [y, y], color=INK, lw=1.2, solid_capstyle='butt', zorder=4); ax.plot([a, a], [y - .09, y + .09], color=INK, lw=1.2, zorder=4); ax.plot([b, b], [y - .09, y + .09], color=INK, lw=1.2, zorder=4)
        ax.text(-52, y, n, color=INK, va='center'); v = f'{m:.0f}%'; ax.text(b + 1.6, y, v, color=INK, va='center', fontweight='bold', bbox=dict(fc='white', ec='none', pad=1.5)); ax.text(b + 3.6 + 1.3 * len(v), y, f'{k} tasks', color=SOFT, va='center', fontsize=9.5, bbox=dict(fc='white', ec='none', pad=1.5)); y += 1
    y += .35
ax.set_xlim(-52, 84); ax.set_ylim(y - .55, -.75); ax.set_xticks([0, 20, 40, 60]); ax.set_xticklabels(['0%', '20%', '40%', '60%'], color=SOFT, fontsize=9.5); ax.set_yticks([]); ax.tick_params(length=0)
for x in (0, 20, 40, 60): ax.plot([x, x], [-.2, y - .55], color=GRID if x else '#b5b5b5', lw=.8, zorder=0)
for s in ax.spines.values(): s.set_visible(False)
fig.text(.015, .965, 'Share of tasks that need no human effort, by who grades', fontsize=14, fontweight='bold', color=INK, va='top'); fig.text(.015, .022, 'No human effort: nothing is left to do, and no mistake that matters was confirmed. Black lines: 95% intervals. All graders are AI models.', fontsize=9.5, color=SOFT)
fig.subplots_adjust(left=.015, right=.995, top=.9, bottom=.125); fig.savefig(OUT / 'range.png', facecolor='white'); print(OUT / 'range.png')
