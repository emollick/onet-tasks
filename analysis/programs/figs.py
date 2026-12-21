"""The figures of the paper: each is written as PDF (for the PDF) and PNG (for the editable version). usage: figs.py <results dir or -> [names]"""
import sys, pathlib, json, textwrap, numpy as np, matplotlib as mpl
mpl.use('Agg'); import matplotlib.pyplot as plt; from matplotlib import font_manager as fm; from matplotlib.patches import FancyBboxPatch, FancyArrowPatch; import matplotlib.patheffects
H = pathlib.Path(__file__).resolve().parent.parent; import os; F = pathlib.Path(os.environ.get('FIGDIR') or H / 'figures'); F.mkdir(exist_ok=True); LF = pathlib.Path('/usr/share/texlive/texmf-dist/fonts/opentype/public/libertinus-fonts')
for x in LF.glob('LibertinusSans-*.otf'): fm.fontManager.addfont(str(x))
SHOW = json.loads((H / 'draft/numbers.json').read_text()).get('show_place', True)      # False hides what the judges answered to the question how many of 100 professionals would hand in something better (since 2026-12-13, plan/additions.md)
INK, SUB, GRID, AXIS = '#191919', '#5f6670', '#e6e8eb', '#b9bfc7'
LEFT = '#0b2f63'  # work by the AI that leaves something for a person to do
BOTH = '#8ec9ff'  # passes in the everyday and in the demanding version
AI, AI2, OLD1, OLD2, PEOPLE, GREY = '#257de0', '#0f4a96', '#84b9f3', '#519ced', '#f47230', '#9aa1ab'      # everyday work by the AI, demanding work by the AI, Opus 4.5, Opus 4.7, professionals
mpl.rcParams.update({'font.family': 'Libertinus Sans', 'font.size': 9, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': AXIS, 'axes.linewidth': .7, 'xtick.color': SUB, 'ytick.color': INK, 'xtick.labelsize': 8.5, 'ytick.labelsize': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': False, 'grid.color': GRID, 'grid.linewidth': .7, 'pdf.fonttype': 3, 'savefig.facecolor': 'white', 'figure.facecolor': 'white', 'legend.frameon': False, 'legend.fontsize': 8.5})


def save(fig, name): fig.savefig(F / f'{name}.pdf', bbox_inches='tight', pad_inches=.02); fig.savefig(F / f'{name}.png', dpi=220, bbox_inches='tight', pad_inches=.06); plt.close(fig); print('wrote', name)


def pipeline(R=None):
    two = bool(R and (R / 'nexttests.json').exists())      # every task has an everyday and a demanding version
    W, Hh = 6.3, 3.62; fig = plt.figure(figsize=(W, Hh)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-.02, W + .02); ax.set_ylim(0, Hh); ax.axis('off')
    def box(x, y, w, h, head, text=(), edge=AXIS, fill='white', hs=9.2, ts=7.9, lw=.9):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=.06', fc=fill, ec=edge, lw=lw)); n = len(text); lh = .132; top = y + h / 2 + (n * lh) / 2
        ax.text(x + w / 2, top, head, ha='center', va='center', fontsize=hs, fontweight='bold'); [ax.text(x + w / 2, top - (k + 1) * lh - .015, l, ha='center', va='center', fontsize=ts, color=SUB) for k, l in enumerate(text)]
    def arrow(a, b): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=7.5, lw=.9, color=SUB, shrinkA=1.5, shrinkB=1.5))
    def label(y, t): ax.text(0, y, t, fontsize=8.6, color=SUB, va='center')
    h = .58; yA, yP, yW = 2.86, 2.02, 1.34; mid = lambda y: y + h / 2; x1, w1, x2, w2, x3, w3, x4, w4 = 0, 1.3, 1.6, 1.3, 3.2, 1.34, 4.86, 1.44
    label(yA + h + .1, 'Our assignments'); label(yP + h + .1, 'The benchmark')
    box(x1, yA, w1, h, 'O*NET task', ['one line of text,', '5,327 of them']); box(x2, yA, w2, h, 'Author agent', ['writes the request', 'and makes the files']) if not two else box(x2, yA - .03, w2, h + .06, 'Author agents', ['write two requests with', 'files, one everyday and', 'one demanding']); box(x3, yA, w3, h, 'Worker agent', ['hands in', 'finished files'], edge=AI, lw=1.5) if not two else box(x3, yA - .03, w3, h + .06, 'Worker agents', ['one for each request,', 'hand in files and', 'a message'], edge=AI, lw=1.5)
    arrow((x1 + w1, mid(yA)), (x2, mid(yA))); arrow((x2 + w2, mid(yA)), (x3, mid(yA))); arrow((x3 + w3, mid(yA)), (x4, mid(yA)))
    box(x1, yW, x2 + w2, yP + h - yW, 'GDPval task', ['a request by a professional, with files,', '98 of them']); box(x3, yP, w3, h, 'The professional', ['the work they', 'handed in'], edge=PEOPLE, lw=1.5); box(x3, yW, w3, h, 'Worker agents', ['the same model and', 'two older ones'], edge=AI, lw=1.5)
    for y in (yP, yW): arrow((x2 + w2, mid(y)), (x3, mid(y))); arrow((x3 + w3, mid(y)), (x4, mid(y)))
    box(x4, yW, w4, yA + h - yW, 'Finished work', ['no one who grades it', 'is told who did it'], fill='#f6f7f8')
    if SHOW:
        y3, h3, w = .06, .78, 1.45; X = [W - w, W - w - 1.617, W - w - 3.234, 0]; label(y3 + h3 + .1, 'The grading, the same for all work')
        box(X[0], y3, w, h3, 'Find: two inspectors', ['each works out the', 'answers, tests the work', 'and reports mistakes'], hs=8.7, ts=7.6); box(X[1], y3, w, h3, 'Check: one checker', ['keeps the mistakes that', 'are real and says which', 'ones matter'], hs=8.7, ts=7.6)
        box(X[2], y3, w, h3, 'Place: three judges', ['how many of 100', 'professionals would hand', 'in something better?'], hs=8.7, ts=7.6); box(X[3], y3, w, h3, 'Time: six agents', ['three give the hours from', 'scratch, three say what', 'is left to do'], hs=8.7, ts=7.6)
        arrow((X[0] + w / 2, yW), (X[0] + w / 2, y3 + h3)); arrow((X[0], y3 + h3 / 2), (X[1] + w, y3 + h3 / 2)); arrow((X[1], y3 + h3 / 2), (X[2] + w, y3 + h3 / 2)); arrow((X[2], y3 + h3 / 2), (X[3] + w, y3 + h3 / 2))
    else:
        y3, h3, w = .06, .78, 1.75; X = [W - w, (W - w) / 2, 0]; label(y3 + h3 + .1, 'The grading, the same for all work')
        box(X[0], y3, w, h3, 'Find: two inspectors', ['each works out the answers,', 'tests the work and', 'reports mistakes'], hs=8.7, ts=7.6); box(X[1], y3, w, h3, 'Check: one checker', ['keeps the mistakes that are', 'real and says which of', 'them matter'], hs=8.7, ts=7.6); box(X[2], y3, w, h3, 'Time: six agents', ['three give the hours from', 'scratch, three say what', 'is left to do'], hs=8.7, ts=7.6)
        arrow((X[0] + w / 2, yW), (X[0] + w / 2, y3 + h3)); arrow((X[0], y3 + h3 / 2), (X[1] + w, y3 + h3 / 2)); arrow((X[1], y3 + h3 / 2), (X[2] + w, y3 + h3 / 2))
    save(fig, 'pipeline')


# ---- figures of the results. They read results.json (analyse.py) and results2.json (analyse2.py) in the results folder
ML = 'claude-opus-5-6'      # the label of the new model in the data files; it never appears in a figure
KIND = dict(record='Records and forms', calc='Calculation and analysis', code='Programs and data systems', plan='Plans and schedules', write='Writing', judge='Reviews and decisions', draw='Things to be seen or heard')
def load(R): return json.loads((R / 'results.json').read_text()), json.loads((R / 'results2.json').read_text())
def name(): import tables; return tables.model_names(json.loads((H / 'draft/numbers.json').read_text()).get('model_name'))
def clean(ax, x=True): ax.spines['left'].set_visible(False); ax.tick_params(length=0); ax.grid(axis='x' if x else 'y'); ax.set_axisbelow(True)
def dot(ax, x, y, c, ci=None, s=46, z=3, marker='o'):
    if ci: ax.plot(ci, [y, y], color=c, lw=1.6, solid_capstyle='round', zorder=z - 1, alpha=.55)
    ax.scatter([x], [y], s=s, color=c, edgecolor='white', linewidth=1.1, zorder=z, marker=marker)
def title2(ax, t):
    a = t.split('\n'); n = len(a); [ax.annotate(l, (0, 1), xycoords='axes fraction', xytext=(0, 6 + 11.2 * (n - 1 - k)), textcoords='offset points', fontsize=8.8, va='baseline', ha='left') for k, l in enumerate(a)]
def legend(fig, items, y=1., x=.5, ncol=None): h = [mpl.lines.Line2D([], [], marker='o', ls='', ms=7, mfc=c, mec='white', mew=.8, label=l) for l, c in items]; fig.legend(handles=h, loc='lower center', bbox_to_anchor=(x, y), ncol=ncol or len(h), handletextpad=.2, columnspacing=1.5, borderaxespad=0)


def measures(R):
    """the measures for O*NET work and for the GDPval yardstick"""
    _, Q = load(R); T = Q['three']; m = name(); rows = [('Everyday work', 'everyday', AI), ('Demanding work', 'hard', AI2), None, ('Professionals', 'professional', PEOPLE), ('Claude Opus 4.5', 'claude-opus-4-5', OLD1), ('Claude Opus 4.7', 'claude-opus-4-7', OLD2), (m['model_h'][0].upper() + m['model_h'][1:], ML, AI)]; rows = [r for r in rows if r is None or r[1] in T]
    P = [('Time saved,\n% of the hours', lambda t: 100 * t['saved'], lambda t: [100 * x for x in t['saved_ci']], (0, 104), '{:.0f}'), ('Pass our checks,\n% of pieces', lambda t: 100 * t['none'], lambda t: [100 * x for x in t['none_ci']], (0, 104), '{:.0f}'), ('Mistakes that matter,\nper piece', lambda t: t['n_matter'], lambda t: t['n_matter_ci'], None, '{:.1f}'), ('Of 100 professionals,\nwould do better', lambda t: t['worse'], lambda t: t['worse_ci'], (0, 104), '{:.0f}')]
    P = P if SHOW else P[:3]; fig, axs = plt.subplots(1, len(P), figsize=(6.5, 2.6), sharey=True, gridspec_kw=dict(wspace=.2 if SHOW else .14)); n = len(rows); ys = []; y = 0
    for r in rows: ys.append(y); y += .95 if r is None else 1
    top = max(ys)
    for ax, (t, f, g, lim, fmt) in zip(axs, P):
        clean(ax); mx = max(g(T[r[1]])[1] for r in rows if r); ax.set_xlim(*(lim or (0, mx * 1.2))); w = ax.get_xlim()[1]
        for r, yy in zip(rows, ys):
            if r is None: continue
            t_ = T[r[1]]; v, c = f(t_), g(t_); dot(ax, v, yy, r[2], c); right = c[1] + w * .16 < w; ax.text(c[1] + w * .035 if right else c[0] - w * .035, yy, fmt.format(v), va='center', ha='left' if right else 'right', fontsize=8.2)
        title2(ax, t); ax.set_xticks([0, 50, 100] if lim else ax.get_xticks()[:4]); ax.tick_params(axis='x', labelsize=7.8)
        if not lim: ax.set_xticks([k for k in (range(0, 12, 2) if mx > 4 else range(0, 5)) if k <= w]); ax.set_xlim(0, w)
    ax = axs[0]; ax.set_yticks([yy for r, yy in zip(rows, ys) if r]); ax.set_yticklabels([r[0] for r in rows if r]); ax.set_ylim(top + .6, -1.0); k = next(i for i, r in enumerate(rows) if r is None)
    for t, yy in (('O*NET tasks', -.68), ('GDPval tasks', ys[k] + .22)): ax.text(-.04, yy, t, transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=8.5, fontweight='bold')
    save(fig, 'measures')


def checking(R):
    """what is left of the time saved once somebody checks, by the size of the task"""
    _, Q = load(R); S = [('none', 'Repairs only', '#0b3a78', '-'), ('read', 'Read through', '#257de0', '-'), ('27%', 'Review, 27% of hours', '#6aaaf0', '-'), ('109', 'Review, 109 minutes', '#9aa1ab', '-')]; L = ['up to 2', '2 to 4', '4 to 8', '8 to 16', 'over 16']; both = [(n, t) for n, t in (('everyday', 'Everyday work'), ('hard', 'Demanding work')) if n in Q['checking']]
    fig, axs = plt.subplots(1, len(both), figsize=(6.5 if len(both) > 1 else 4.4, 2.7), sharey=True, gridspec_kw=dict(wspace=.5), squeeze=False)
    for ax, (n, t) in zip(axs[0], both):
        B = Q['checking'][n]['by_hours']; X = [l for l in L if l in B and B[l]['n'] >= 10]; clean(ax, False); ends = []
        for key, lab, c, ls in S: v = [100 * B[l][key]['only_if_it_pays'] for l in X]; ax.plot(range(len(X)), v, color=c, lw=2, ls=ls, solid_capstyle='round', zorder=3); ax.scatter(range(len(X)), v, s=34, color=c, edgecolor='white', linewidth=1, zorder=4); ends.append([v[-1], lab])
        ends.sort(key=lambda e: -e[0]); yy = [e[0] for e in ends]; gap = 7.5
        for _ in range(200):
            for i in range(1, len(yy)):
                d = gap - (yy[i - 1] - yy[i])
                if d > 0: yy[i - 1] += d / 2; yy[i] -= d / 2
        for (v, lab), y in zip(ends, yy): ax.text(len(X) - 1 + .14, y, lab, va='center', fontsize=8)
        ax.set_xticks(range(len(X))); ax.set_xticklabels([f"{l}\n{B[l]['n']:,}" for l in X], fontsize=8, linespacing=1.35); ax.set_ylim(-3, 104); ax.set_yticks(range(0, 101, 25)); ax.set_xlim(-.25, len(X) - .75); ax.set_title(t, fontsize=9, loc='left', pad=6, fontweight='bold'); ax.set_xlabel('Hours from scratch, and number of tasks', fontsize=8.3, labelpad=4); ax.tick_params(axis='y', colors=SUB)
    axs[0][0].set_ylabel('Time saved, % of the hours', fontsize=8.5); save(fig, 'checking')


def panels(R, part, order, labels, fname, minimum=8, height=None, refs=True, sizes=True):
    """dots for everyday and demanding work in one panel for each measure, one row for each group of tasks"""
    _, Q = load(R); C = Q['cuts']; has = [(n, c, l) for n, c, l in (('everyday', AI, 'Everyday work'), ('hard', AI2, 'Demanding work')) if n in C]; E = C['everyday'][part]; people = Q['three'].get('professional')
    P = [('Time saved,\n% of the hours', lambda t: 100 * t['saved'], 'saved_ci', 100, (70, 101.5), (70, 80, 90, 100)), ('Pass our checks,\n% of pieces', lambda t: 100 * t['none'], 'none_ci', 100, (0, 103), (0, 50, 100)), ('Mistakes that matter,\nper piece', lambda t: t['n_matter'], 'n_matter_ci', 1, None, None), ('Of 100 professionals,\nwould do better', lambda t: t['worse'], 'worse_ci', 1, (0, 76), (0, 25, 50, 75))]
    P = P if SHOW else P[:3]; keys = order(E); fig, axs = plt.subplots(1, len(P), figsize=(6.6, height or .9 + .2 * len(keys)), sharey=True, gridspec_kw=dict(wspace=.16 if SHOW else .12))
    for ax, (t, f, ck, k, lim, ticks) in zip(axs, P):
        clean(ax); title2(ax, t); seen = []
        if refs and people: v = f(people); ax.axvline(v, color=PEOPLE, lw=1.3, zorder=1); seen.append(v)
        for y, g in enumerate(keys):
            pts = [(n, c, C[n][part][g]) for n, c, _ in has if g in C[n][part] and C[n][part][g]['n'] >= (minimum if n == 'everyday' else 10)]
            for j, (n, c, d) in enumerate(pts): ci = [k * x for x in d[ck]] if d.get(ck) else None; o = (j - (len(pts) - 1) / 2) * .34 if len(pts) > 1 else 0; dot(ax, f(d), y + o, c, ci, s=30); seen += [f(d)] + (ci or [])
        ax.tick_params(axis='x', labelsize=7.6)
        if lim: ax.set_xlim(*lim); ax.set_xticks([x for x in ticks])
        else: hi = max(seen); ax.set_xlim(-.04 * hi, hi * 1.05); ax.set_xticks(range(0, int(hi) + 1, 2))
    axs[0].set_yticks(range(len(keys))); axs[0].set_yticklabels([labels(g) + (f"  ({E[g]['n']:,})" if sizes else '') for g in keys]); axs[0].set_ylim(len(keys) - .4, -.6)
    it = [(l, c) for _, c, l in has]; fig.canvas.draw(); h = [mpl.lines.Line2D([], [], marker='o', ls='', ms=6.5, mfc=c, mec='white', mew=.8, label=l) for l, c in it] + ([mpl.lines.Line2D([], [], color=PEOPLE, lw=1.5, label="Professionals' work on GDPval tasks")] if refs and people else []); fig.legend(handles=h, loc='lower center', bbox_to_anchor=(.5, .02 if len(keys) > 12 else -.07 if len(keys) > 5 else -.13), ncol=3, handletextpad=.4, columnspacing=1.6, borderaxespad=0); save(fig, fname)


FAMS = {'11': 'Management', '13': 'Business and finance', '15': 'Computer and mathematical', '17': 'Architecture and engineering', '19': 'Science', '21': 'Community and social service', '23': 'Legal', '25': 'Education and library', '27': 'Arts, design and media', '29': 'Healthcare practitioners', '31': 'Healthcare support', '33': 'Protective service', '35': 'Food preparation and serving', '37': 'Building and grounds', '39': 'Personal care and service', '41': 'Sales', '43': 'Office and administrative', '45': 'Farming, fishing and forestry', '47': 'Construction and extraction', '49': 'Installation and repair', '51': 'Production', '53': 'Transportation'}
def families(R): panels(R, 'fam', lambda E: sorted((k for k in E if E[k]['n'] >= 5), key=lambda k: -E[k]['none']), lambda g: FAMS[g], 'families', minimum=5)
def kinds(R): panels(R, 'kind', lambda E: sorted(E, key=lambda k: -E[k]['none']), lambda g: KIND[g], 'kinds', height=2.75)
def sizes(R): panels(R, 'hours', lambda E: [k for k in ('up to 2', '2 to 4', '4 to 8', '8 to 16', 'over 16') if k in E and E[k]['n'] >= 8], lambda g: g[0].upper() + g[1:] + ' hours', 'sizes', height=2.)


def mistakes(R):
    """the kinds of mistakes that matter in the professionals' and the AI's work on the same tasks"""
    _, Q = load(R); M = Q['mix']; a, h = M[ML]['kinds'], M['professional']['kinds']; K = {'fact or figure': 'A fact or figure is wrong', 'reasoning or advice': 'The reasoning or advice is wrong', 'missing': 'Something is missing', 'does not work': 'Something does not work', 'layout or craft': 'Layout or craft', 'wording': 'Wording'}; ks = sorted(K, key=lambda k: -(h.get(k) or {'per_piece': 0})['per_piece']); ks = [k for k in ks if k in h or k in a]
    fig, ax = plt.subplots(figsize=(5.2, 2.3)); clean(ax)
    for y, k in enumerate(ks):
        x, z = (h.get(k) or {'per_piece': 0})['per_piece'], (a.get(k) or {'per_piece': 0})['per_piece']; ax.plot([x, z], [y, y], color=AXIS, lw=1.4, zorder=1); dot(ax, x, y, PEOPLE); dot(ax, z, y, AI); hi, lo = max(x, z), min(x, z); ax.annotate(f'{hi:.2f}', (hi, y), xytext=(7, 0), textcoords='offset points', va='center', fontsize=8.2); ax.annotate(f'{lo:.2f}', (lo, y), xytext=(-7, 0), textcoords='offset points', va='center', ha='right', fontsize=8.2)
    mx = max((d.get(k) or {'per_piece': 0})['per_piece'] for d in (a, h) for k in ks); ax.set_xlim(-.09 * mx, mx * 1.12); ax.set_yticks(range(len(ks))); ax.set_yticklabels([K[k] for k in ks]); ax.set_ylim(len(ks) - .5, -.5); ax.set_xlabel('Mistakes that matter per piece of work', fontsize=8.5); ax.xaxis.set_major_locator(mpl.ticker.MaxNLocator(5)); legend(fig, [('Professionals', PEOPLE), (name()['model_h'], AI)], y=.93, x=.55); save(fig, 'mistakes')


def variance(R):
    """where the differences in quality lie, and how the occupations would look if the job made no difference (alltasks.json), for everyday work and, once nearly every task has a demanding version, for that too (demanding/alltasks.json)"""
    rd = lambda f: json.loads(f.read_text()) if f.exists() else {}; V = rd(R / 'alltasks.json'); M = [c for c in (('time', 'Time saved'), ('nothing', 'Pass our checks'), ('mistakes', 'Mistakes that matter'), *([('better', 'Would do better')] if SHOW else [])) if c[0] in V.get('split', {})]
    if not M: print('no split of the variance yet'); return
    sys.path.insert(0, str(H / 'build')); import tables; parts = tables.Results(R).V.get('parts', {}); luck = all(c in parts for c, _ in M); W = rd(R / 'demanding/alltasks.json'); two = all(c in W.get('split', {}) for c, _ in M) and 'nothing' in W.get('spread', {})      # the right half needs occupations with at least five demanding tasks
    rows = [(t, dict(V['split'][c], **(dict(task=parts[c]['task'], luck=parts[c]['luck']) if luck else {}))) for c, t in M]; rows2 = [(t, dict({k: v for k, v in W['split'][c].items() if k != 'task'}, rest=W['split'][c]['task'])) for c, t in M] if two else []      # no demanding assignment was done twice, so there the task and the luck of one try cannot be told apart
    P = [('family', 'Job families', '#0b3a78'), ('occupation', 'Jobs in a family', '#2f86e6'), ('task', 'Tasks in a job', '#8dbdf5')] + ([('luck', 'Luck of one try', '#aeb6c0')] if luck else []) + ([('rest', 'Task and luck together', None)] if two and luck else []) + [('noise', 'Grading noise', '#dde1e5')]
    if two and not luck: rows2 = [(t, dict(v, task=v['rest'])) for t, v in rows2]
    both = lambda x, y, w, h_, ax: ax.barh(y, w, left=x, height=h_, facecolor='#8dbdf5', edgecolor='#aeb6c0', hatch='//////', linewidth=0)
    fig = plt.figure(figsize=(6.5, (4.15 if SHOW else 3.8) if two else 2.5)); G = fig.add_gridspec(2 if two else 1, 2, wspace=.2, hspace=.62 if SHOW else .68, width_ratios=[1.12, 1]); ax = fig.add_subplot(G[:, 0]); ax.spines[['left', 'bottom']].set_visible(False); ax.tick_params(length=0); ys = list(range(len(rows))) + [len(rows) + 1 + k for k in range(len(rows2))]
    for y, (t, v) in zip(ys, rows + rows2):
        x = 0
        for k, _, c in P:
            if k not in v: continue
            s_ = 100 * v[k]; w_ = max(s_ - .5, 0); both(x, y, w_, .62, ax) if c is None else ax.barh(y, w_, left=x, height=.62 if two else .58, color=c)
            if s_ >= 7: ax.text(x + s_ / 2, y, f'{s_:.0f}%', ha='center', va='center', fontsize=8.2, color='white' if c in ('#0b3a78', '#2f86e6') else INK, bbox=dict(facecolor='#c3d8ef', edgecolor='none', boxstyle='round,pad=.18') if c is None else None)
            x += s_
    ax.set_yticks(ys); ax.set_yticklabels([t for t, _ in rows + rows2]); ax.set_ylim(ys[-1] + .55, -1.05 if two else -.55); ax.set_xlim(0, 100); ax.set_xticks([]); ax.set_title('Shares of the differences between tasks', fontsize=9, loc='left', fontweight='bold', x=-.02, pad=6)
    if two: [ax.text(-.03, y, t, transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=8.5, fontweight='bold') for t, y in (('Everyday', -.78), ('Demanding', len(rows) + .22))]
    mpl.rcParams['hatch.linewidth'] = 1.6; h = [mpl.patches.Patch(facecolor=c or '#8dbdf5', edgecolor=None if c else '#aeb6c0', hatch=None if c else '//////', linewidth=0, label=l) for _, l, c in P]; ax.legend(handles=h, loc='upper left', bbox_to_anchor=(-.04, -.02), ncol=2, handlelength=1, handleheight=1, handletextpad=.5, columnspacing=1.5, borderaxespad=0)
    for n_, (Z, t) in enumerate([(V, 'Everyday work: jobs' if two else 'Jobs')] + ([(W, 'Demanding work: jobs')] if two else [])):
        bx = fig.add_subplot(G[n_, 1]); S = Z['spread']; q = S['nothing']; n = S['occupations']; m = np.arange(10) * 10 + 5; bx.bar(m, [100 * b / n for b in q['bins']], width=9.2, color=AI2 if n_ else AI, alpha=.85, zorder=2); e = [100 * b / n for b in q['bins_by_chance']]; bx.step(np.r_[0, np.arange(10) * 10 + 10], np.r_[e[0], e], where='pre', color=PEOPLE, lw=1.6, zorder=3); bx.set_xlim(0, 100); bx.set_xticks([0, 25, 50, 75, 100]); bx.xaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0)); bx.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(decimals=0)); bx.tick_params(length=0); bx.tick_params(axis='y', colors=SUB); bx.grid(True, axis='y'); bx.set_axisbelow(True); bx.spines['left'].set_visible(False)
        bx.set_title(f'{t} with {S["least"]} tasks or more ({n})', fontsize=9, loc='left', fontweight='bold', pad=6); bx.set_ylabel('Share of the jobs', fontsize=8.5); line = mpl.lines.Line2D([], [], color=PEOPLE, lw=1.6)
        if not two: bx.legend(handles=[mpl.patches.Patch(color=AI, alpha=.85), line], labels=['As they are', 'If the job made no difference'], loc='upper left', handlelength=1.3, borderaxespad=.2)
        if n_ == two: bx.set_xlabel("Share of the job's tasks that pass our checks", fontsize=8.5)
        if n_: bx.legend(handles=[(mpl.patches.Patch(color=AI, alpha=.85), mpl.patches.Patch(color=AI2, alpha=.85)), line], labels=['The jobs as they are', 'If the job made no difference'], handler_map={tuple: mpl.legend_handler.HandlerTuple(ndivide=None, pad=.15)}, loc='upper left', bbox_to_anchor=(-.02, -.37), ncol=1, handlelength=2, handleheight=1, handletextpad=.6, borderaxespad=0)
        bx.set_ylim(0, max(bx.get_ylim()[1], 1.12 * max(*e, *[100 * b / n for b in q['bins']])))
    save(fig, 'variance')


def exposure(R):
    """guesses against tries: GPT-4 exposure by occupation, and MIT's human ratings by job family"""
    import pandas as pd; A, Q = load(R); s = 'dv_rating_gamma'; o = pd.read_csv(R / 'occupations2.csv'); o = o[o.layer == 'everyday'].merge(pd.read_csv(H / 'analysis/ext/occ_external.csv')[['occ', s]], on='occ'); o = o[o[s].notna()]; many = (o.n >= 5).sum() > 100; o = o[o.n >= 5] if many else o; f = pd.DataFrame(A['families']); f = f[(f.n >= 20) & f.success.notna()]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.75), gridspec_kw=dict(wspace=.27))
    for ax in (a, b): ax.grid(True); ax.set_axisbelow(True); ax.tick_params(length=0); ax.tick_params(axis='y', colors=SUB)
    top = np.ceil(2 * np.quantile(o.n_matter, .995)) / 2 + .5; out = o.n_matter > top; assert out.sum() <= 5, 'too many jobs beyond the axis'
    a.scatter(100 * o[s], o.n_matter.clip(upper=top), s=11, color=AI, alpha=.45, edgecolor='none', clip_on=False); a.set_xlabel("Tasks of the job that GPT-4 called exposed, %", fontsize=8.5); a.set_ylabel('Mistakes that matter,\nper piece of everyday work', fontsize=8.5); a.set_title(f'Jobs with five tasks or more ({len(o)})' if many else f'Occupations ({len(o)})', fontsize=9, loc='left', fontweight='bold'); a.set_xlim(-2, 102); a.set_ylim(0, top)
    y = 100 * (1 - f.matter_share); b.scatter(f.success, y, s=40, color=AI, edgecolor='white', linewidth=1); b.set_xlabel('Text answers usable without edits, human ratings, %', fontsize=8.5); b.set_ylabel('Our work without a mistake\nthat matters, %', fontsize=8.5); b.set_title(f'Job families ({len(f)})', fontsize=9, loc='left', fontweight='bold')
    b.set_xlim(*b.get_xlim()); b.set_ylim(*b.get_ylim()); fig.canvas.draw(); taken = []; dots = b.transData.transform(np.c_[f.success, y])
    for i in (y - y.median()).abs().sort_values(ascending=False).index[:6]:      # the families furthest from the middle get their name, where it hits no dot, no other name and no axis
        if len(taken) == 5: break
        for dx, dy, ha, va in ((6, 0, 'left', 'center'), (-6, 0, 'right', 'center'), (0, 5, 'center', 'bottom'), (4, 5, 'right', 'bottom'), (-4, 5, 'left', 'bottom'), (0, -5, 'center', 'top'), (4, -5, 'right', 'top'), (-4, -5, 'left', 'top')):
            w = b.annotate(f.family[i], (f.success[i], y[i]), xytext=(dx, dy), textcoords='offset points', fontsize=7.6, color=SUB, va=va, ha=ha); e = w.get_window_extent(fig.canvas.get_renderer()); g = e.padded(3 * fig.dpi / 72)
            if b.bbox.x0 < e.x0 and e.x1 < b.bbox.x1 and b.bbox.y0 < e.y0 and e.y1 < b.bbox.y1 and not any(g.contains(*q) for q in dots) and not any(e.overlaps(q) for q in taken): taken.append(e); break
            w.remove()
    save(fig, 'exposure')


JUDGE = dict(sol='GPT-6.2 Sol', hydrogen='Gemini 4 Hydrogen', kimi='Kimi K3.1 Pro')
def judges(R):
    """the same work graded by other companies' models: professionals' and AI's work on the same requests; rings are our graders on the same pieces"""
    O = json.loads((R / 'outside.json').read_text()); m = name(); J = [j for j in JUDGE if j in O['chain']['by_judge']]; rows = [(JUDGE[j], j) for j in J] + [None, ('All three', None)]; grp = lambda way, j: (O[way]['by_judge'][j] if j else O[way])['groups']
    P = [('Mistakes that matter,\nper piece', 'chain', 'n_matter', 1, None), ('Of 100 professionals,\nwould do better', 'chain', 'better', 1, (0, 104)), ('Pass our checks,\n% of pieces', 'time', 'nothing', 100, (-3, 104))] if SHOW else [('Mistakes that matter,\nper piece', 'chain', 'n_matter', 1, None), ('Time saved,\n% of the hours', 'chain', 'saved', 100, (-3, 104)), ('Pass our checks,\n% of pieces', 'time', 'nothing', 100, (-3, 104))]
    fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.35), sharey=True, gridspec_kw=dict(wspace=.12)); ys = []; y = 0
    for r in rows: ys.append(y); y += .55 if r is None else 1
    for ax, (t, way, k, f, lim) in zip(axs, P):
        clean(ax); ax.set_xlim(*(lim or (-.4, max(grp(way, r[1])['professional'][k]['theirs'] for r in rows if r) * 1.12)))
        for r, yy in zip(rows, ys):
            if r is None: continue
            g = grp(way, r[1]); a, b = g['ai'][k], g['professional'][k]; ax.plot([f * a['theirs'], f * b['theirs']], [yy, yy], color=AXIS, lw=1.2, zorder=1); ax.plot([f * a['ours'], f * b['ours']], [yy + .3, yy + .3], color=GRID, lw=1.2, zorder=1)
            for q, c in ((a, AI), (b, PEOPLE)): dot(ax, f * q['theirs'], yy, c, s=48); ax.scatter([f * q['ours']], [yy + .3], s=26, facecolor='white', edgecolor=c, linewidth=1.3, zorder=3)
        ax.set_ylim(max(ys) + .62, -.5); ax.set_yticks([yy for r, yy in zip(rows, ys) if r], [r[0] for r in rows if r]); title2(ax, t)
    h = [mpl.lines.Line2D([], [], marker='o', ls='', ms=7, mfc=PEOPLE, mec='white', label="Professionals' work"), mpl.lines.Line2D([], [], marker='o', ls='', ms=7, mfc=AI, mec='white', label=m['model_h'][0].upper() + m['model_h'][1:] + ', same requests'), mpl.lines.Line2D([], [], marker='o', ls='', ms=5.2, mfc='white', mec=SUB, mew=1.2, label='Our graders on the same pieces')]
    fig.legend(handles=h, loc='lower center', bbox_to_anchor=(.5, 1.06), ncol=3, handletextpad=.2, columnspacing=1.5, borderaxespad=0); save(fig, 'judges')


def pair(ax, theirs, ours, y, up):
    """a filled dot for them and a wider ring for us on one line, so that both show where they fall together"""
    ax.plot([theirs, ours], [y, y], color=AXIS, lw=1.2, zorder=1); ax.scatter([ours], [y], s=62, facecolor='white', edgecolor=AI, linewidth=1.3, zorder=2); ax.scatter([theirs], [y], s=34, color=AI, linewidth=0, zorder=3); ax.text(theirs, y - up, f'{theirs:.0f}', ha='center', va='bottom', fontsize=8.2)
def levels(R):
    """how much everyday work passes. Left: by who says which mistakes are real and who says what is left, the range across graders (the rows of the table tbl:range). Right: what judges say is left to do, by their word alone, for pieces sorted by what is on the list of mistakes that they had; this is why their word alone no longer decides"""
    sys.path.insert(0, str(H / 'build')); import tables; r = tables.Results(R)
    if 'range' not in r.E: print('no range yet'); return
    J, F_, Z, L_ = r.J, r.F, r.N['rule'], r.B['time']['everyday']; U, said = ((x.E.get('level_alike') or x.E['level'])['nothing'] for x in (r, r.said)); said = said['theirs']['est']; V = F_['judges']
    w = r.U.get('all', {}).get('everyday', {}).get('before', {}); more = [("Our graders, without\nthe AI's message", w['n'], w['none'], w['none_ci'], w['said'], ())] if tables.all_seen(r) else []      # the others never saw the message
    rows = [('Our graders', L_['n'], L_['none'], L_['none_ci'], L_['said'], ()), *more, ("Our list of mistakes,\nother companies' judges", J['n']['tasks'], U['theirs']['est'], U['theirs']['ci'], said, ()), ("Other companies' models,\nstart to finish", F_['n']['tasks'], F_['level']['nothing']['theirs']['est'], F_['level']['nothing']['theirs']['ci'], F_['level']['said']['theirs']['est'], [V[j]['nothing'] for j in ('terra', 'deepseek', 'ember')]), ("A neutral judge's list,\nour judges", r.N['n']['tasks'], Z['neutral']['est'], Z['neutral']['ci'], Z['neutral']['said'], ())]
    foot = tables.one_footing(r); alone = {}      # alone: the same from the files alone, for those whose answers are now held against the list that our checker made with the message. The models that did everything themselves have nothing else
    if foot: U2, Zm = dict(theirs=r.E['now']['nothing']), r.nmsg['rule'] if r.E['strict'] else r.N['rule_message']; was = dict(rows[k][0:1] + (rows[k][2],) for k in range(len(rows))); rows = [rows[0], ("Our list of mistakes,\nother companies' judges", J['n']['tasks'], U2['theirs']['est'], U2['theirs']['ci'], said, ()), rows[-2], ("A neutral judge's list,\nour judges", (r.nmsg or r.N)['n']['tasks'], r.E['range']['low'], r.E['range']['low_ci'], None, ())]; alone = {0: w['none'], 1: U['theirs']['est'], 2: None}; more = []      # the neutral judge's answer is carried over to all assignments, as the other judges' are; its pieces in the first asking were others, so there is no mark for them here
    hard, H_, M_, D_ = [], r.B['time'].get('hard'), r.mid, r.ndem      # demanding work, where everybody had the AI's message
    if 'range_hard' in r.E: hard = [('Our graders', H_['n'], H_['none'], H_['none_ci'], H_['said'], ()), *([("Our list of mistakes,\nother companies' judges", M_['all']['judged'], M_['all']['theirs']['est'], M_['all']['theirs']['ci'], M_['all']['more']['said']['theirs']['est'], ())] if M_ else []), ("A neutral judge's list,\nour judges", D_['n']['tasks'], D_['rule']['neutral']['est'], D_['rule']['neutral']['ci'], D_['rule']['neutral']['said'], ())]
    top_, gap = len(rows), 1.05 if hard else 0      # the rows about demanding work stand lower, under a line of their own
    fig = plt.figure(figsize=(6.5, 2.65 + .35 * len(more) + (.5 * len(hard) + .3 if hard else 0))); gs = fig.add_gridspec(2 if hard and M_ else 1, 2, wspace=.58, hspace=.62, width_ratios=[1.15, 1]); a, b = fig.add_subplot(gs[:, 0]), fig.add_subplot(gs[0, 1])
    for y, (t, n, v, c, w, one) in enumerate(rows + hard):
        col = AI if y < top_ else AI2; y = y if y < top_ else y + gap
        if w is not None: a.plot([100 * v, 100 * w], [y, y], color=AXIS, lw=1.1, zorder=1); a.scatter([100 * w], [y], s=46, facecolor='white', edgecolor=col, linewidth=1.3, zorder=2)
        if k_ := (y in alone and alone[y] is None): a.plot([100 * x for x in c], [y, y], color=col, lw=1.6, zorder=2, solid_capstyle='butt'); a.scatter([100 * v], [y], s=95, marker='|', color=col, linewidth=2, zorder=4)
        else: dot(a, 100 * v, y, col, [100 * x for x in c])
        if alone.get(y): a.scatter([100 * alone[y]], [y], s=95, marker='|', color=col, linewidth=2, zorder=4)
        a.text(100 * v, y - .2, f'{100 * v:.0f}', ha='center', va='bottom', fontsize=8.2)
        for x in one: a.scatter([100 * x], [y + .3], s=13, color=OLD1, linewidth=0, zorder=3)
    a.set_yticks([*range(top_), *(top_ + gap + k for k in range(len(hard)))], [f'{t} ({n:,})' for t, n, *_ in rows + hard]); a.set_ylim(top_ + (gap + len(hard) if hard else 0) - .5, -.62 - (.75 if hard else 0))
    for y, t in ((-1, 'Everyday work'), (top_ + .05, 'Demanding work')) if hard else (): a.annotate(t, (0, y), xycoords=('axes fraction', 'data'), xytext=(-4, 0), textcoords='offset points', ha='right', va='center', fontsize=8.2, fontweight='bold')
    title2(a, 'Pass, % of pieces,\nby who grades' if hard else 'Pass, % of everyday pieces,\nby who grades')
    K = [('no mistake', 'No mistake'), ('only slips', 'Only slips'), ('one that matters', 'One that matters'), ('two or more that matter', 'Two or more')]
    sides = [(b, J['by_list'], AI, OLD2, "Judges say that nothing is left,\n% of everyday pieces, by what is on our list" if hard and M_ else "Judges say that nothing is left,\n% of pieces, by what is on our list"), *([(fig.add_subplot(gs[1, 1]), M_['by_list'], AI2, OLD2, 'The same for demanding pieces')] if hard and M_ else [])]
    for x, L, col, oth, title in sides:
        for y, (k, t) in enumerate(K):
            if k in L: v = L[k]; x.plot([100 * v['pair'], 100 * v['ours']], [y, y], color=AXIS, lw=1.1, zorder=1); x.scatter([100 * v['ours']], [y], s=62, facecolor='white', edgecolor=col, linewidth=1.3, zorder=2); x.scatter([100 * v['pair']], [y], s=34, color=oth, marker='D', linewidth=0, zorder=3); x.text(100 * v['pair'], y - .17, f"{100 * v['pair']:.0f}", ha='center', va='bottom', fontsize=8.2)
        x.set_yticks(range(len(K)), [f"{t} ({L[k]['n'] if k in L else 0})" for k, t in K]); x.set_ylim(len(K) - .5, -.62); title2(x, title)
    for x in (a, *(s[0] for s in sides)): clean(x); x.set_xlim(-3, 104); x.set_xticks([0, 50, 100]); x.tick_params(axis='x', labelsize=7.8)
    P_ = lambda mk, fc, ec, ms, l: mpl.lines.Line2D([], [], marker=mk, ls='', ms=ms, mfc=fc, mec=ec, mew=1.2 if fc == 'white' else 0, label=l)
    tick_ = [mpl.lines.Line2D([], [], marker='|', ls='', ms=8.5, mec=AI, mew=2, label='The same, from the files alone')] if foot else []
    fig.legend(handles=[P_('o', AI, AI, 6.6, 'Pass our checks'), *tick_, P_('o', 'white', AI, 6.4, "By the judges' word alone"), P_('o', OLD1, OLD1, 3.8, 'Single models')], loc='upper left', bbox_to_anchor=(-.12, top := .88 + (.44 + .165 * (3 + len(tick_))) / fig.get_figheight()), ncol=1, handletextpad=.3, labelspacing=.25, borderaxespad=0); fig.legend(handles=[P_('D', OLD2, OLD2, 5.6, "Other companies' judges"), P_('o', 'white', AI, 7.4, 'Our judges')], loc='upper left', bbox_to_anchor=(.52, top), ncol=1, handletextpad=.3, labelspacing=.25, borderaxespad=0); save(fig, 'levels')


def horizon(R):
    """how long a task can be before half of the pieces come back with a mistake that matters (horizon.py): fitted curves with the shares seen, and the length at which half are without one, by kind of work"""
    if not (R / 'horizon.json').exists(): print('no horizon.json yet'); return
    Z = json.loads((R / 'horizon.json').read_text())['half']; q = R / 'demanding/horizon.json'; dem = json.loads(q.read_text())['half'].get('everyday') if q.exists() else None; fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.75), gridspec_kw=dict(wspace=.82, width_ratios=[1.3, 1])); G = Z['gdpval']; tick = lambda v, _: f'{v:g}'
    for v, c, ls, band in ((G['professional'], PEOPLE, '-', 0), (G['o45'], OLD1, '-', 0), (G['o47'], OLD2, '-', 0), (G['new'], AI, '--', 1), *([(dem, AI2, '-', 1)] if dem else []), (Z['everyday'], AI, '-', 1)):
        k = v['curve']; on = np.array(k['hours']) >= (v['hours_low'] if v is dem else 0); hr = np.array(k['hours'])[on]; y = lambda n: 100 * np.array(k[n])[on]; a.plot(hr, y('share'), color=c, lw=1.7, ls=ls, zorder=3); band and a.fill_between(hr, y('low'), y('high'), color=c, alpha=.13, lw=0, zorder=1);      # the few demanding assignments of less than 11 hours do not follow the curve (2026-12-14, 18:29)
        band and [a.scatter([s['hours']], [100 * s['share']], s=(6 + .42 * s['n'] if v is Z['everyday'] else 6 + .42 * s['n'] * 5323 / v['n'] if v is dem else 6 + 1.2 * s['n']) * (.2 if dem and v is not G['new'] else 1) + (5 if dem and v is not G['new'] else 0), color='white' if ls == '--' else c, edgecolor=c, linewidth=1, zorder=4) for s in k['seen']]
    a.axhline(50, color=SUB, lw=.7, ls=(0, (1, 2)), zorder=2); a.set_xscale('log'); a.set_xlim(.45, 62); a.set_xticks([.5, 1, 2, 4, 8, 16, 32]); a.xaxis.set_major_formatter(mpl.ticker.FuncFormatter(tick)); a.xaxis.set_minor_locator(mpl.ticker.NullLocator()); a.set_ylim(-3, 104); a.set_yticks([0, 50, 100]); clean(a, False); a.set_xlabel('Hours that a professional would need', fontsize=8.5); title2(a, 'Pieces without a mistake that matters, %')
    for v, x, y, ha in ((G['new'], .7, 43, 'right'), (Z['everyday'], 1.35, 57, 'left')) if dem else ((G['new'], 3.75 / G['new']['half']['est'], 57, 'left'), (Z['everyday'], 16 / Z['everyday']['half']['est'], 57, 'left')): e = v['half']['est']; a.scatter([e], [50], s=16, marker='D', color=INK if dem else AI2, zorder=6, linewidth=0); a.text(e * x, y, f'{e:.0f} hours', fontsize=8.2, color=INK, va='center', ha=ha, zorder=7)
    K = Z['one_slope']['kinds']; ks = sorted(K, key=lambda k: -K[k]['half']['est']); rows = [(f"{KIND[k].replace('Things to be seen', f'Things to be{chr(10)}seen')} ({K[k]['n']:,})", K[k]['half']) for k in ks]      # the longest label would run into the left panel
    for i, (t, v) in enumerate(rows): dot(b, v['est'], i, AI, v['ci'], s=40); v['beyond'] and b.scatter([v['est']], [i], s=26, color='white', edgecolor=AI, linewidth=1.3, zorder=5); b.annotate(f"{v['est']:.0f}", (v['ci'][1], i), xytext=(5, 0), textcoords='offset points', va='center', fontsize=8.2)
    b.set_xscale('log'); b.set_xlim(5.5, 58); b.set_xticks([8, 16, 32]); b.xaxis.set_major_formatter(mpl.ticker.FuncFormatter(tick)); b.xaxis.set_minor_locator(mpl.ticker.NullLocator()); b.set_yticks(range(len(rows)), [t for t, _ in rows]); b.set_ylim(len(rows) - .45, -.6); clean(b); b.set_xlabel('Hours that a professional would need', fontsize=8.5); title2(b, 'Length at which half are without one,\nour everyday assignments, hours'); m = name(); L = lambda c, ls, l: mpl.lines.Line2D([], [], color=c, lw=1.9, ls=ls, label=l); fig.legend(handles=[L(AI, '-', m['model_h'] + ', our everyday assignments'), *([L(AI2, '-', m['model_h'] + ', our demanding assignments')] if dem else []), L(AI, '--', m['model_h'] + ", GDPval's requests"), L(PEOPLE, '-', "Professionals, GDPval's requests"), L(OLD2, '-', "Claude Opus 4.7, GDPval's requests"), L(OLD1, '-', "Claude Opus 4.5, GDPval's requests")], loc='lower center', bbox_to_anchor=(.5, 1.03), ncol=2, handlelength=2.1, handletextpad=.6, columnspacing=1.8, labelspacing=.35, borderaxespad=0); save(fig, 'horizon')


def used(R): sys.path.insert(0, str(H / 'analysis')); import sample; return set(int(i) for i in sample.Data(R).E.id)  # the everyday tasks the paper counts: the first pass, or all once all are finished
def needs_nobody(R):
    """for both layers {task: does the work pass}, by the measure that the folder uses (sample.strict)"""
    sys.path.insert(0, str(H / 'analysis')); import sample; d = sample.Data(R, prefix=False); return [{int(i): v == 1 for i, v in zip(e.id, e.none) if v == v} if len(e) else {} for e in (d.E, d.Q)]
def map(R):
    """every O*NET task statement as one hexagon, in the places the project's map gives them (data/map/map.json); results where a task was tried"""
    import csv; from matplotlib.collections import PolyCollection; m = json.loads((H / 'data/map/map.json').read_text()); q, r, j, k, ids = (np.array(m[x]) for x in ('q', 'r', 'j', 'k', 'id')); x, y = q + r * .5, r * np.sqrt(3) / 2; none, hard = needs_nobody(R); use = used(R); two = len(set(hard) & use) >= .9 * len(use)
    if two: code = np.array([4 if a == 1 else 5 if a == 2 else 3 if i not in use or i not in none or i not in hard else 0 if none[i] and hard[i] else 1 if none[i] or hard[i] else 2 for i, a in zip(ids, k)]); C_ = [BOTH, AI, LEFT, '#dfe9f5', '#d0d4da', '#eef0f2']; L = ['Passes in both versions', 'Passes in one of them', 'Passes in neither', 'One result is missing', 'Partly at a computer', 'No computer work']
    else: code = np.array([3 if a == 1 else 4 if a == 2 else 2 if i not in use or i not in none else 0 if none[i] else 1 for i, a in zip(ids, k)]); C_ = [AI, LEFT, '#cfe1f8', '#d0d4da', '#eef0f2']; L = ['At a computer, passes our checks', 'At a computer, does not pass', 'At a computer, not tried yet' if (code == 2).sum() > 50 else 'At a computer, no result', 'Partly at a computer', 'No computer work']
    sx, sy = x.max() - x.min() + 2, y.max() - y.min() + 2; W = 6.5; fig = plt.figure(figsize=(W, W * sy / sx)); ax = fig.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(x.min() - 1, x.max() + 1); ax.set_ylim(y.max() + 1, y.min() - 1); ax.set_aspect('equal'); a = np.pi / 6 + np.arange(6) * np.pi / 3; h = np.stack([np.cos(a), np.sin(a)], 1) / np.sqrt(3)
    for c in range(len(C_))[::-1]: w = code == c; ax.add_collection(PolyCollection(np.stack([x[w], y[w]], 1)[:, None, :] + h[None] * .97, facecolor=C_[c], edgecolor='none', rasterized=True))
    fam = np.array([m['jobs'][n]['f'] for n in j])
    for f, g in enumerate(m['fam']):
        w = fam == f; t = textwrap.fill(FAMS[g['c']], 16 if w.sum() > 600 else 12); ax.text(np.median(x[w]), np.median(y[w]), t, ha='center', va='center', fontsize=6.6, fontweight='bold', linespacing=.95, path_effects=[mpl.patheffects.withStroke(linewidth=1.8, foreground='white', alpha=.9)])
    s = [c for c in range(len(C_)) if (code == c).any()]; legend(fig, [(f'{L[c]} ({(code == c).sum():,})', C_[c]) for c in s], ncol=3 if len(s) > 4 else 2, y=1.0); save(fig, 'map')


def whole(R):
    """all 18,838 statements: how much is computer work, and how much of that passes our checks (whole.py)"""
    if not (R / 'whole.json').exists(): print('no whole.json yet'); return
    import csv; W = json.loads((R / 'whole.json').read_text()); F_ = list(csv.DictReader(open(R / 'whole_families.csv'))); fl = lambda r, k: float(r.get(k) or 0); split = 'part_computer' in W['all']['statements']; two = 'done_both' in W['all']['statements']; P = ([('Passes in both versions', BOTH), ('Passes in one of them', AI), ('Passes in neither', LEFT)] if two else [('At a computer, passes our checks', AI), ('At a computer, does not pass', LEFT)]) + ([('Partly at a computer: the part that is', '#b3bac3'), ('Partly at a computer: the rest', '#d9dde2')] if split else [('Partly at a computer, not tried', '#d3d7dc')]) + [('No computer work', '#f0f2f4')]
    part = lambda r: [100 * x for x in (*((fl(r, 'done_both'), fl(r, 'done_one'), fl(r, 'left_in_both')) if two else (fl(r, 'done'), fl(r, 'left'))), *((fl(r, 'part_computer'), fl(r, 'part') - fl(r, 'part_computer')) if split else (fl(r, 'part'),)), fl(r, 'not'))]; rows = [('All tasks', part(W['all']['statements'])), None] + [(r['name'], part(r)) for r in sorted(F_, key=lambda r: -fl(r, 'computer'))]
    fig, ax = plt.subplots(figsize=(6.4, 4.75)); ax.spines[['left', 'bottom']].set_visible(False); ax.tick_params(length=0); y = 0; ys, lb = [], []
    for r in rows:
        if r is None: y += .55; continue
        x = 0; big = r[0] == 'All tasks'
        for k, (s_, (_, c)) in enumerate(zip(r[1], P)):
            ax.barh(y, max(s_ - .3, 0), left=x, height=.8 if big else .7, color=c)
            if s_ >= (4 if big else 5.5): ax.text(x + s_ / 2, y, f'{s_:.0f}' + ('%' if big else ''), ha='center', va='center', fontsize=8.6 if big else 7.6, color='white' if c in (AI, LEFT) else INK, fontweight='bold' if big else 'normal')
            x += s_
        ys.append(y); lb.append(r[0]); y += 1
    ax.set_yticks(ys); ax.set_yticklabels(lb); ax.get_yticklabels()[0].set_fontweight('bold'); ax.set_ylim(y - .45, -.6); ax.set_xlim(0, 100); ax.set_xticks([]); h = [mpl.patches.Patch(color=c, label=l) for l, c in P]; fig.legend(handles=h, loc='lower center', bbox_to_anchor=(.42, .885), ncol=2 if not split else 3, handlelength=1, handleheight=1, handletextpad=.5, columnspacing=1.5, borderaxespad=0, labelspacing=.35); save(fig, 'whole')


def repair(R):
    """the first try and the same work gone over again in four ways, demanding work in five (repair.json): how much passes, how many mistakes that matter are left, and how many were put right and made"""
    p = R / 'repair.json'; D = json.loads(p.read_text()) if p.exists() else {}; G = [(k, t, c) for k, t, c in (('everyday', 'Everyday work', AI), ('demanding', 'Demanding work', AI2)) if k in D]
    if not G: print('no repairs yet'); return
    if D.get('third', {}).get('pieces', 0) >= 90: D['demanding'] = D['third']
    V = [('O', 'One try'), ('A', 'Another look'), ('T', 'Told the mistakes'), ('F1', 'Two reviewers, once'), ('F2', 'Two reviewers, twice'), ('F3', 'Two reviewers, three times')]; fig, axs = plt.subplots(1, 3, figsize=(6.5, .62 + 1.28 / 6 * sum(len(D[k]['level']) + 1 for k, _, _ in G)), sharey=True, gridspec_kw=dict(wspace=.14)); ticks, y = [], 0.
    for k, t, c in G:
        axs[0].annotate(t, (0, y), xycoords=('axes fraction', 'data'), xytext=(-4, 0), textcoords='offset points', ha='right', va='center', fontsize=8.5, fontweight='bold'); y += .95; L, M = D[k]['level'], D[k]['mended']
        for v, n in V:
            if v not in L: continue
            ticks.append((y, n)); q = L[v]; dot(axs[0], 100 * q['free']['est'], y, c, [100 * x for x in q['free']['ci']]); axs[0].text(100 * q['free']['est'], y - .24, f"{100 * q['free']['est']:.0f}", ha='center', va='bottom', fontsize=7.8); dot(axs[1], q['matter']['est'], y, c, q['matter']['ci']); axs[1].text(q['matter']['est'], y - .24, f"{q['matter']['est']:.1f}", ha='center', va='bottom', fontsize=7.8)
            if v in M: a, b = M[v]['mended']['est'], M[v]['new']['est']; axs[2].plot([a, b], [y, y], color=AXIS, lw=1.1, zorder=1); axs[2].scatter([b], [y], s=62, facecolor='white', edgecolor=c, linewidth=1.3, zorder=2); axs[2].scatter([a], [y], s=34, color=c, linewidth=0, zorder=3)
            y += 1
        y += .35
    for ax, t in zip(axs, ('Pass our checks,\n% of pieces', 'Mistakes that matter,\nper piece', 'Mistakes corrected and new,\nper piece')): clean(ax); title2(ax, t); ax.tick_params(axis='x', labelsize=7.8)
    axs[0].set_xlim(-4, 104); axs[0].set_xticks([0, 50, 100]); [ax.set_xlim(left=-.04 * ax.get_xlim()[1]) for ax in axs[1:]]; axs[0].set_yticks([a for a, _ in ticks], [b for _, b in ticks]); axs[0].set_ylim(y - .7, -.55); P_ = lambda fc, l: mpl.lines.Line2D([], [], marker='o', ls='', ms=6.2 if fc != 'white' else 7.4, mfc=fc, mec=AI, mew=1.2 if fc == 'white' else 0, label=l)
    axs[2].legend(handles=[P_(AI, 'Corrected'), P_('white', 'New')], loc='lower center', bbox_to_anchor=(.5, -.16 / len(G) - .16), ncol=2, handletextpad=.1, columnspacing=1., borderaxespad=0, frameon=False, fontsize=8); save(fig, 'repair')


def rounds(R):
    """ten rounds of review on the same pieces (rounds.json): mistakes that matter, work that passes, changes that the reviewers asked for, and the length of the message, round by round"""
    p = R / 'rounds.json'; D = json.loads(p.read_text()) if p.exists() else {}; G = [(k, t, c, d) for k, t, c, d in (('everyday', 'Everyday work', AI, -.11), ('demanding', 'Demanding work', AI2, .11)) if 'by' in D.get(k, {})]
    if not G: print('no rounds yet'); return
    N = D['rounds']; P = [('matter', 'Mistakes that matter, per piece', 1., '{:.1f}', 0), ('free', 'Pass our checks, % of pieces', 100., '{:.0f}', 0), ('must', 'Changes the reviewers asked for, per piece', 1., '{:.1f}', 1), ('words', 'Words in the message to the client', 1., '{:,.0f}', 0)]
    fig, axs = plt.subplots(2, 2, figsize=(6.5, 4.15), gridspec_kw=dict(wspace=.16, hspace=.42))
    for ax, (c, t, s, f, j0) in zip(axs.flat, P):
        ends = []
        for k, _, col, dx in G:
            q = D[k]; J = list(range(j0, N + 1)); y = [s * q['by'][str(j)][c]['est'] for j in J]; ci = [[s * z for z in q['by'][str(j)][c]['ci']] for j in J]; x = [j + dx for j in J]
            [ax.plot([a, a], b, color=col, lw=1.3, alpha=.28, solid_capstyle='round', zorder=1) for a, b in zip(x, ci)]; ax.plot(x, y, color=col, lw=1.7, zorder=3, solid_joinstyle='round'); ax.scatter(x, y, s=24, color=col, edgecolor='white', linewidth=.9, zorder=4)
            if c in ('matter', 'free'): s0 = q['start']; ax.plot([s0 + dx, N + dx], [y[s0 - j0]] * 2, color=col, lw=.9, ls=(0, (2, 2)), alpha=.75, zorder=2); ax.scatter([s0 + dx], [y[s0 - j0]], s=58, facecolor='none', edgecolor=col, linewidth=1.1, zorder=5)
            ends.append((y[0], y[-1]))
        clean(ax, False); title2(ax, t); ax.set_xlim(j0 - .55, N + .9); ax.set_xticks(range(j0, N + 1)); ax.tick_params(axis='x', labelsize=7.8); ax.tick_params(axis='y', labelsize=7.8, labelcolor=SUB); lo, hi = ax.get_ylim(); ax.set_ylim(0, hi if c != 'free' else 100); ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}' if abs(v - round(v)) < 1e-9 else f'{v:.1f}'))
        gap = .075 * ax.get_ylim()[1]; a, b = (e[1] for e in ends) if len(ends) == 2 else (ends[0][1],) * 2; m = (a + b) / 2; near = abs(a - b) < gap
        for (k, _, col, dx), e, up in zip(G, ends, (1 if a >= b else -1, 1 if b > a else -1)): ax.annotate(f.format(e[1]), (N + dx, m + up * gap / 2 if near else e[1]), xytext=(6, 0), textcoords='offset points', va='center', ha='left', fontsize=7.8)
    for ax in axs[1]: ax.set_xlabel('Round', fontsize=8.5, labelpad=2)
    legend(fig, [(t, c) for _, t, c, _ in G], y=-.035); save(fig, 'rounds')


def factory(R):
    """every assignment after one try and after the reviewers (factory.json), by the kind of work and by its length"""
    p = R / 'factory.json'; D = json.loads(p.read_text()) if p.exists() else {}; G = [(k, t, c) for k, t, c in (('everyday', 'Everyday work, one round', AI), ('demanding', 'Demanding work, two rounds', AI2)) if k in D.get('level', {})]
    if not G: print('no reviewers yet'); return
    C_ = D['cuts']; first = lambda v: v['O']['free']['est']; K = sorted({k for lv, _, _ in G for k in C_[lv]['kind']}, key=lambda k: -first(C_[G[0][0]]['kind'].get(k) or C_[G[-1][0]]['kind'][k])); U = [h for h in ('up to 4', '4 to 8', '8 to 16', '16 to 24', '24 to 40', 'over 40') if any(h in C_[lv]['hours'] for lv, _, _ in G)]
    rows, ticks, heads, y = [], [], [], 0.
    for head, part, L, lab in (('All of it', None, ['all'], lambda k: 'All assignments'), ('Kind of work', 'kind', K, lambda k: KIND[k]), ('Hours from scratch', 'hours', U, lambda k: k[0].upper() + k[1:])):
        if part: heads.append((y, head)); y += .9
        for k in L: rows.append((y, part, k)); ticks.append((y, lab(k))); y += 1
        y += .45
    fig, axs = plt.subplots(1, len(G), figsize=(6.5, .55 + .235 * y), sharey=True, gridspec_kw=dict(wspace=.08)); axs = np.atleast_1d(axs)
    for ax, (lv, t, c) in zip(axs, G):
        for y0, part, k in rows:
            v = D['level'][lv] if part is None else C_[lv][part].get(k)
            if not v: continue
            a, b = 100 * v['O']['free']['est'], 100 * v['R']['free']['est']; lo, hi = min(a, b), max(a, b); ax.plot([a, b], [y0, y0], color=c, lw=2.2, alpha=.35, zorder=1, solid_capstyle='butt'); ax.scatter([a], [y0], s=40, facecolor='white', edgecolor=c, linewidth=1.4, zorder=3); ax.scatter([b], [y0], s=46, color=c, edgecolor='white', linewidth=1.1, zorder=4)
            ax.text(lo - 3.2, y0, f'{lo:.0f}', ha='right', va='center', fontsize=7.8, color=SUB if lo == a else INK); ax.text(hi + 3.2, y0, f'{hi:.0f}', ha='left', va='center', fontsize=7.8, color=INK if hi == b else SUB)
        clean(ax); title2(ax, t); ax.set_xlim(-9, 109); ax.set_xticks([0, 25, 50, 75, 100]); ax.tick_params(axis='x', labelsize=7.8)
    for y0, h in heads: axs[0].annotate(h, (0, y0), xycoords=('axes fraction', 'data'), xytext=(-4, 0), textcoords='offset points', ha='right', va='center', fontsize=8.5, fontweight='bold')
    axs[0].set_yticks([a for a, _ in ticks], [b for _, b in ticks]); axs[0].set_ylim(y - .75, -.7); P_ = lambda fc, l: mpl.lines.Line2D([], [], marker='o', ls='', ms=6.4, mfc=fc, mec=AI, mew=1.3 if fc == 'white' else 0, label=l)
    fig.legend(handles=[P_('white', 'One try'), P_(AI, 'After the reviewers')], loc='lower center', bbox_to_anchor=(.5, -.015), ncol=2, handletextpad=.2, columnspacing=1.6, borderaxespad=0); save(fig, 'factory')


def real(R):
    """by how much the mistakes that matter became fewer after the reviewers: by the list of our graders, and by three ways that also reckon with the ones that nobody had listed (factory.json, factory_match.json, factory_fate.json)"""
    import tables; r = tables.Results(R); G = [(k, t, c) for k, t, c in (('everyday', 'Everyday work, one round', AI), ('demanding', 'Demanding work, two rounds', AI2)) if 'ways' in r.fate.get(k, {}) and k in r.fac.get('level', {})]
    if not G: print('no counts of the mistakes that nobody listed yet'); return
    rows = [(0, 'The list of our graders', lambda k: r.fac['level'][k]['gone']), None, (1, 'From the overlap of two inspectors', lambda k: r.facm[k]['use']['matter']['R-O']['gone_total']), (1, 'Group by group: corrected, still there, new', lambda k: r.fate[k]['use']['matter']['fall']), (1, 'Eleven versions searched, our graders', lambda k: r.fate[k]['followed']['graders']['fall']), (1, 'The same with the reviewers\u2019 comments', lambda k: r.fate[k]['followed']['both']['fall'])]
    fig, axs = plt.subplots(1, len(G), figsize=(6.5, 1.95), sharey=True, gridspec_kw=dict(wspace=.1)); axs = np.atleast_1d(axs); ys, lab, y = [], [], 0.
    for q in rows:
        if q is None: heads = y + .12; y += 1.05; continue
        ys.append(y); lab.append(q[1]); y += 1
    for ax, (k, t, c) in zip(axs, G):
        for y0, q in zip(ys, [x for x in rows if x]):
            e = q[2](k); lo, hi = (100 * x for x in e['ci']); col = c if q[0] else GREY; dot(ax, 100 * e['est'], y0, col, [lo, hi]); ax.text(hi + 2, y0, f"{100 * e['est']:.0f}%", ha='left', va='center', fontsize=8)
        clean(ax); title2(ax, t); ax.set_xlim(min(0, 5 * np.floor(20 * min(q[2](k)['ci'][0] for q in rows if q for k, *_ in G))) - 1, 74); ax.set_xticks([0, 20, 40, 60]); ax.tick_params(axis='x', labelsize=7.8); ax.set_xlabel('Fewer mistakes that matter, %', fontsize=8.3, color=SUB, labelpad=2)
    axs[0].set_yticks(ys, lab); axs[0].set_ylim(y - .5, -.6); axs[0].annotate('With unlisted mistakes', (0, heads), xycoords=('axes fraction', 'data'), xytext=(-4, 0), textcoords='offset points', ha='right', va='center', fontsize=8.5, fontweight='bold'); save(fig, 'real')


if __name__ == '__main__':
    sys.path.insert(0, str(H / 'build')); R = None if sys.argv[1] == '-' else pathlib.Path(sys.argv[1]); names = sys.argv[2:] or ['pipeline']
    for n in (['pipeline', 'map', 'measures', 'checking', 'families', 'kinds', 'sizes', 'mistakes', 'variance', 'exposure', 'judges', 'levels', 'horizon', 'whole', 'repair', 'rounds', 'factory', 'real'] if names == ['all'] else names): globals()[n](R)
