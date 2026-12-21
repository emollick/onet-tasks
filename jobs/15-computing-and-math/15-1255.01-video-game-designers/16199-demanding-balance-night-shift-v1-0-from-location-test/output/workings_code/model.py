"""Night Shift at Silo 9: the model behind the v1.0 tuning numbers.

Three parts:
  1. rules    reads a tuning workbook and applies combat rules r7 (hits to kill, spawn order, lanes)
  2. crowd    turns the June play log into the people who played: their weapon, partner, aim and habit of continuing
  3. replay   puts that same crowd through any set of tuning numbers (wave_sim.c does the frame-by-frame work)
Needs Python 3 with pandas, numpy, scipy and openpyxl, and gcc or clang on the path.
"""
import os, sys, math, copy, glob, ctypes as ct, subprocess
import numpy as np, pandas as pd, openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = os.environ.get('NIGHT_SHIFT_INPUTS', os.path.join(HERE, '..', '..', 'inputs'))
HOUSE = 'FF-00113'                                   # site log: house card, free play, techs and closers
WAVES = [f'{s}-{k}' for s in range(1, 5) for k in range(1, 6)]
WI = {w: i for i, w in enumerate(WAVES)}
GUNS = ['Rivet Gun', 'Barn Broom', 'Spike Rifle', 'Arc Welder']
BUGS = ['weevil', 'moth', 'husk_beetle', 'borer', 'queen']
GROUPS = ['1', '2-4', '5-9', '10+', 'nocard']        # credit number on the card, continues counted

# ---------------------------------------------------------------- 1. rules
def load_tuning(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    def rows(s):
        it = list(wb[s].iter_rows(values_only=True))
        return [dict(zip(it[0], r)) for r in it[1:] if r[0] is not None]
    return dict(W={r['name']: r for r in rows('Weapons')}, E=rows('Enemies'), V=rows('Waves'),
                X={r['key']: r['value'] for r in rows('Economy')},
                O={r['setting']: r['attack_window_multiplier'] for r in rows('OperatorSettings')})

def change(C, cells):
    """cells: (sheet letter, row key, field, value). W weapon, E enemy, V wave spacing, X economy."""
    C = copy.deepcopy(C)
    for s, k, f, v in cells:
        if s == 'W': C['W'][k][f] = v
        elif s == 'E': next(e for e in C['E'] if e['name'] == k)[f] = v
        elif s == 'V': next(e for e in C['V'] if e['wave'] == k)['spawn_spacing_frames'] = v
        elif s == 'X': C['X'][k] = v
    return C

def spawn_order(n):
    """r7 s4: Queen first, then whichever type has the largest share of its count still to come; ties to the lower row."""
    out, left = [4]*n[4], list(n[:4])
    while sum(left):
        b = max((i for i in range(4) if left[i]), key=lambda i: (left[i]/n[i], i)); out.append(b); left[b] -= 1
    return out

def lanes(C, w, players):
    n = [C['V'][w][b] for b in BUGS]
    if players == 1: return [spawn_order(n)]
    m = [math.floor(x*C['X']['coop_enemy_count_scalar']+1e-9) for x in n[:4]]+[n[4]]
    o = [b for b in spawn_order(m) if b != 4]
    return [[4]*n[4]+o[0::2], [4]*n[4]+o[1::2]]

def hits_to_kill(C, gun, bug, players=1):
    g, e = C['W'][gun], C['E'][bug]; hp = e['hp']
    if players == 2: hp = math.floor(hp*C['X']['coop_enemy_hp_scalar']+1e-9)
    if bug == 4 and players == 2: hp = hp/2
    return math.ceil(hp/(max(1, g['damage']-e['armor'])*g['pellets'])-1e-9)

# ---------------------------------------------------------------- C engine
class Cfg(ct.Structure):
    _fields_ = [(k, ct.c_int*4) for k in ('dmg', 'pel', 'itv', 'mag', 'rel')]+[(k, ct.c_int*5) for k in ('hp', 'arm', 'win')] \
        + [('nb', (ct.c_int*3)*20), ('lane', ((ct.c_byte*96)*3)*20), ('spc', ct.c_int*20), ('trav', ct.c_double*20), ('starth', ct.c_int),
           ('maxh', ct.c_int), ('thr', ct.c_double)]+[(k, ct.c_int) for k in ('ssh', 'ssmax', 'crateh', 'cratew', 'mercy')] \
        + [('hpsc', ct.c_double)]+[(k, ct.c_int) for k in ('trans', 'acqdist', 'gapvar', 'target')]+[('acqsd', ct.c_double)]
def _lib():
    so, src = os.path.join(HERE, 'wave_sim.so'), os.path.join(HERE, 'wave_sim.c')
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        for cc in ('gcc', 'clang', 'cc'):
            try: subprocess.run([cc, '-O2', '-shared', '-fPIC', '-o', so, src, '-lm'], check=True); break
            except FileNotFoundError: continue
    return ct.CDLL(so)
LIB = _lib()
FITTED = dict(gapvar=3, target=0, acqdist=0, acqsd=1/3)
def build(C, setting=3, **kw):
    m, c = {**FITTED, **kw}, Cfg()
    for i, g in enumerate(GUNS):
        r = C['W'][g]; c.dmg[i], c.pel[i], c.itv[i], c.mag[i], c.rel[i] = (r[k] for k in ('damage', 'pellets', 'interval_frames', 'magazine', 'reload_frames'))
    for i, e in enumerate(C['E']): c.hp[i], c.arm[i], c.win[i] = e['hp'], e['armor'], int(round(e['attack_window_frames']*C['O'][setting]))
    for w in range(20):
        for j, l in enumerate(lanes(C, w, 1)+lanes(C, w, 2)):
            c.nb[w][j] = len(l)
            for k, b in enumerate(l): c.lane[w][j][k] = b
        c.spc[w], c.trav[w] = C['V'][w]['spawn_spacing_frames'], C['V'][w]['travel_s']
    X = C['X']
    c.starth, c.maxh, c.thr, c.ssh, c.ssmax = (X[k] for k in ('start_hearts', 'max_hearts', 'sharpshooter_threshold', 'sharpshooter_hearts', 'sharpshooter_max_per_stage'))
    c.crateh, c.cratew, c.mercy, c.hpsc, c.trans = (X[k] for k in ('heart_crate_hearts', 'heart_crate_wave', 'mercy_frames', 'coop_enemy_hp_scalar', 'wave_transition'))
    c.acqdist, c.gapvar, c.target, c.acqsd = m['acqdist'], m['gapvar'], m['target'], m['acqsd']
    return c
_i = lambda x: np.ascontiguousarray(x, dtype=np.int32); _d = lambda x: np.ascontiguousarray(x, dtype=np.float64)
_p = lambda a: a.ctypes.data_as(ct.c_void_p)
def seed(s): LIB.seed(ct.c_uint64(s))
def play_waves(c, w, players, seat, hearts, g, p, a, reps):
    n = len(w); A = [_i(w), _i(players), _i(seat), _i(hearts), _i(g), _d(p), _d(a)]; o = [np.zeros(n) for _ in range(3)]
    LIB.onewave(ct.byref(c), n, *[_p(x) for x in A], reps, *[_p(x) for x in o]); return o      # hearts lost, died, seconds to clear
def play_solo(C, p, a, g, n=4000, setting=3):
    """n solo credits for one fixed player"""
    G, Pr, A, o = np.full((n, 2), g), np.c_[np.full(n, p), np.zeros(n)], np.c_[np.full(n, a), np.full(n, -1.)], np.zeros((n, 2, 6)); c = build(C, setting)
    z = [_i(np.zeros(n)), _i(G), _d(Pr), _d(A)]; LIB.credits(ct.byref(c), n, *[_p(x) for x in z], _p(o)); return o[:, 0]

# ---------------------------------------------------------------- 2. crowd
def load_logs():
    c = pd.read_csv(os.path.join(INPUTS, 'location_test_credits.csv')); w = pd.read_csv(os.path.join(INPUTS, 'location_test_waves.csv'))
    c['t'] = pd.to_datetime(c.start_local); c['d'] = c.t.dt.normalize(); c = c.sort_values('credit_id')
    c['house'] = c.card_id == HOUSE
    c['nth'] = np.where(c.card_id.notna(), c.groupby('card_id').cumcount()+1, np.nan)
    c['week'] = ((c.d-pd.Timestamp('2026-06-01')).dt.days//7)+1
    c['fresh'] = c.start_wave == '1-1'
    c['grp'] = np.select([c.house, c.card_id.isna(), c.nth == 1, c.nth < 5, c.nth < 10], ['house', 'nocard', '1', '2-4', '5-9'], '10+')
    c['setting'] = np.where((c.site == 'TT') & (c.d >= '2026-06-17'), 5, 3)
    c['base'] = (c.build == 0.92) & (c.setting == 3) & ~c.house                       # the rows the targets are read on
    return c, w

C92 = load_tuning(os.path.join(INPUTS, 'night_shift_tuning_v0.92.xlsx'))
C91 = change(C92, [('W', 'Barn Broom', 'damage', 8)])
RADIUS = np.array([C92['W'][g]['hit_radius_px'] for g in GUNS])
def to_gun(p_rivet, g):
    """aim carries from gun to gun: the odds of being on target go with the reticle radius"""
    o = p_rivet/(1-p_rivet)*(RADIUS/30)[g]; return o/(1+o)
def to_rivet(p, g): o = p/(1-p)/(RADIUS/30)[g]; return o/(1+o)
ACQ = [35.0, -2.1]                                    # frames at 47% Rivet aim, and how fast it falls as aim improves
def acquire(p_rivet): return np.clip(ACQ[0]*np.exp(ACQ[1]*(p_rivet-.47)), 12, 80)
GRID = np.linspace(.08, .92, 169); LOGIT = np.log(GRID/(1-GRID))
def _loglik(z):
    pw = np.array([to_gun(GRID, i) for i in range(4)])[z.weapon.map(GUNS.index).values]
    return z.hits.values[:, None]*np.log(pw)+(z.shots-z.hits).values[:, None]*np.log(1-pw)
def fit_aim(x):
    """spread of Rivet-equivalent aim in each group of players (bell curve on the log-odds), by maximum likelihood"""
    from scipy.optimize import minimize
    out = {}
    for k, z in x.groupby('grp'):
        L = _loglik(z)
        def f(th):
            q = np.exp(-.5*((LOGIT-th[0])/np.exp(th[1]))**2)/(GRID*(1-GRID)); q /= q.sum(); m = L.max(1, keepdims=True)
            return -np.log((np.exp(L-m)*q).sum(1)).sum()
        r = minimize(f, [-.3, -1.2], method='Nelder-Mead'); out[k] = (r.x[0], math.exp(r.x[1]))
    return out
def continue_chance(rows, continued):
    d = rows.assign(cont=rows.credit_id.isin(continued), b=np.digitize(rows.length_s, [60, 120, 180]))
    t, m = d.groupby(['grp', 'b']).cont.agg(['sum', 'size']), d.groupby('b').cont.mean()
    return {(k, b): (t['sum'].get((k, b), 0)+20*m[b])/(t['size'].get((k, b), 0)+20) for k in d.grp.unique() for b in range(4)}
KEEP, WOBBLE, LEARN = .5, .28, {'1': .14, '2-4': .06, 'nocard': .08}   # aim on a continue: half carries over, plus learning (fitted to 1,482 June continues)

class Crowd:
    def __init__(s, c, mask, aim=None, cont=None):
        x = c[mask & c.fresh].copy(); s.x = x; s.aim = aim or fit_aim(x); s.cont = cont or continue_chance(c[mask], c.continue_of.dropna())
        L = _loglik(x); m = x.grp.map(lambda k: s.aim[k][0]).values[:, None]; sd = x.grp.map(lambda k: s.aim[k][1]).values[:, None]
        L = L-.5*((LOGIT-m)/sd)**2-np.log(GRID*(1-GRID)); L -= L.max(1, keepdims=True); W = np.exp(L); s.cum = (W/W.sum(1, keepdims=True)).cumsum(1)
        x['row'] = range(len(x)); pv = x.pivot_table(index=['site', 'start_local'], columns='seat', values='row', aggfunc='first').reindex(columns=['P1', 'P2']).values
        two = x.players_at_start.values == 2; rows = []
        for r1, r2 in pv:
            r = [int(v) for v in (r1, r2) if v == v]
            rows += [tuple(r)] if len(r) == 2 and two[r[0]] else [(v, -1) for v in r]
        s.pairs = np.array(rows); s.g = x.weapon.map(GUNS.index).values; s.grp = x.grp.values
        s.mu = np.array([s.aim[k][0] for k in s.grp]); s.learn = np.array([LEARN.get(k, 0) for k in s.grp]); s.cp = np.array([[s.cont[k, b] for b in range(4)] for k in s.grp])
    def replay(s, C, setting=3, reps=10, sd=1, gun=None, pairs=None, cont=True, **kw):
        """the same June starts on tuning C. gun: give everybody this gun. pairs: 'solo', 'random' (same sort of partner) or as logged"""
        rng = np.random.default_rng(sd); seed(sd); cc = build(C, setting, **kw); out = []
        for r in range(reps):
            u = rng.random((len(s.cum), 1)); p = GRID[(s.cum < u).sum(1).clip(max=len(GRID)-1)]+rng.uniform(-.0025, .0025, len(s.cum))
            g = s.g if gun is None else np.full(len(s.g), gun); pa = s.pairs
            if pairs == 'solo': pa = np.c_[np.arange(len(g)), np.full(len(g), -1)]
            if pairs == 'random':
                pa = []
                for k in GROUPS: i = rng.permutation(np.where(s.grp == k)[0]); pa.append(i[:len(i)//2*2].reshape(-1, 2))
                pa = np.vstack(pa)
            q = s.mu+KEEP*(np.log(p/(1-p))-s.mu)+s.learn+rng.normal(0, WOBBLE, len(p)); p2 = 1/(1+np.exp(-q)); on = pa >= 0
            f = lambda v, e: np.where(on, v[pa], e)
            A = [_i(f(g, 0)), _d(f(to_gun(p, g), 0)), _d(f(acquire(p), -1)), _d(f(to_gun(p2, g), 0)), _d(f(acquire(p2), -1)), _d(np.where(on[:, :, None], s.cp[pa], 0) if cont else np.zeros(pa.shape+(4,)))]
            mx = len(pa)*16; o = np.zeros((mx, 11)); n = LIB.sessions(ct.byref(cc), len(pa), *[_p(z) for z in A], _p(o), mx)
            o = pd.DataFrame(o[:n], columns=['start', 'seat', 'seq', 'players', 'sw', 'length_s', 'lw', 'shots', 'hits', 'lost', 'gain'])
            o['row'] = pa[o.start.astype(int), o.seat.astype(int)]; o['grp'] = s.grp[o.row]; o['g'] = g[o.row]; o['rep'] = r; out.append(o)
        return pd.concat(out, ignore_index=True)

def read_targets(length, grp, fresh):
    """T1 to T4 exactly as targets rev 3 defines them"""
    n, r = length[fresh & (grp == '1')], length[fresh & (grp == '10+')]
    return dict(T1=n.median(), T2=100*(n < 60).mean(), T3=length.mean(), T4=r.quantile(.9) if len(r) else float('nan'))
def targets(o): return read_targets(o.length_s, o.grp, o.seq == 0)
def like_for_like(B, C, reps=8, sd=8, setting=3):
    """T5: the whole June crowd handed each gun in turn, half solo and half paired. T6: each gun, paired against solo."""
    S = [B.replay(C, setting, reps, sd, gun=i, pairs='solo', cont=False) for i in range(4)]; P = [B.replay(C, setting, reps, sd, gun=i, pairs='random', cont=False) for i in range(4)]
    out = {}
    for k in ['all']+GROUPS:
        m = [[(z.length_s if k == 'all' else z.length_s[z.grp == k]).mean() for z in q] for q in (S, P)]; mix = [(a+b)/2 for a, b in zip(*m)]
        out[k] = dict(T5={GUNS[i]: mix[i]/mix[0] for i in range(1, 4)}, T6={GUNS[i]: m[1][i]/m[0][i] for i in range(4)})
    return out

# ---------------------------------------------------------------- plain-Python copy of one lane, written separately to check the C
def lane_py(C, w, players, side, hearts, gun, p, a, rng, setting=3):
    bugs = lanes(C, w, players)[side]; W = C['W'][gun]; sp = C['V'][w]['spawn_spacing_frames']; k = C['O'][setting]
    need = [hits_to_kill(C, gun, b, players) for b in bugs]; win = [int(round(C['E'][b]['attack_window_frames']*k)) for b in bugs]
    strikes = []; t = 0.; mag = W['magazine']; free = 0.
    for i, b in enumerate(bugs):                       # oldest first, so the lane is a queue
        shot = max(max(t, i*sp)+a*rng.uniform(2/3, 4/3), free)
        while True:
            mag -= 1; empty = mag == 0; gap = W['reload_frames'] if empty else W['interval_frames']
            if empty: mag = W['magazine']
            if rng.random() < p:
                need[i] -= 1
                if need[i] == 0: break
            shot += gap
        s = i*sp+win[i]
        while s <= shot: strikes.append(s); s += 2*win[i]
        free = shot+gap; t = free if empty else shot
    last, lost = -1e9, 0
    for s in sorted(strikes):
        if s-last >= C['X']['mercy_frames']:
            last = s; lost += 1
            if lost == hearts: return lost, True
    return lost, False
