# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fit\_noise\_model.py

[Open the file](output/fit_noise_model.py) · Python code, 4 KB

```
#!/usr/bin/env python3
"""
fit_noise_model.py - rebuild noise_model.json from a pair of scan files.

    python fit_noise_model.py YARD.dat LINE2.dat [--rounds 2]

You do not need this to run match_logs.py. Use it if a curtain is changed, if the debarker is
re-tipped in a way that changes how much comes off, or before trusting another species.
It does not use the stapled tags: it learns only from pairs the matcher itself is far from
doubting (score over 28 and a lead over 12), so the tags stay an honest check.
"""
import argparse, json, os
import numpy as np
import match_logs as M

EDGES = np.array([0, .002, .004, .006, .01, .015, .02, .03, .04, .06, .08, .12, .16, .2, .26])


def grow(v, D2):
    """Fit variance = a + b D^2 by likelihood."""
    best = None
    for f in np.linspace(.02, .98, 25):
        va = f + (1 - f) * D2 / D2.mean(); k = (v / va).mean(); s = (np.log(va * k) + v / va / k).sum()
        if best is None or s < best[0]:
            best = (s, f * k, (1 - f) * k / D2.mean())
    return best[1:]


def grow_cross(v, D2):
    w = 1 / np.sqrt(D2); X = np.c_[np.ones(len(v)), D2]
    a, b = np.linalg.lstsq(X * w[:, None], v * w, rcond=None)[0]
    if a < 0: a, b = 0, v.sum() / D2.sum()
    if b < 0: a, b = v.mean(), 0
    return max(a, 1e-7), max(b, 1e-10)


def collect(yard, pieces, sh, pairs):
    f, D, cols, ratios = [], [], {k: [] for k in ('P', 'W', 'o', 'oe')}, []
    for p, r in pairs:
        y = yard[int(r[0])]; off = r[2]; frac = 0. if int(round(off)) % 2 == 0 else 1.
        pm, po, K = sh.resample(p, frac, int(r[1])); j = int(round((off + frac) / 2))
        W, Q = y['m'][j:j + K].copy(), y['ov'][j:j + K]
        if len(W) < K: continue
        # put missing bark back where the matcher saw a patch, then compare
        if r[5] > 0:
            e = pm / r[4] - W; e -= np.median(e); hole = e > .022 * W.mean()
            for i in np.where(hole)[0]: W[i] += e[i]
        C = sh.windows(K)[3].astype(float)
        a, b = C @ pm, C @ (W * r[4] / .937); c, d = C @ po, C @ Q
        k = (c @ d) / (d @ d + .3)
        f.append(np.arange(1, K) / (4. * K)); D.append(np.full(K - 1, pm.mean()))
        for n, v in (('P', a), ('W', b), ('o', c), ('oe', c - k * d)): cols[n].append(v[1:])
        ratios.append(r[4])
    return np.concatenate(f), np.concatenate(D), {k: np.concatenate(v) for k, v in cols.items()}, np.array(ratios)


def fit(yard, pieces, mod, log=print):
    sh = M.Shapes(yard, mod); pairs = []
    for p in pieces:
        R = sh.candidates(p)
        if len(R):
            o = R[R[:, 0] != R[0, 0]]
            if R[0, 3] > 28 and R[0, 3] - (o[0, 3] if len(o) else -50) > 12: pairs.append((p, R[0]))
    f, D, c, ra = collect(yard, pieces, sh, pairs); D2 = D ** 2; b = np.digitize(f, EDGES) - 1; new = {}
    def table(v, fn=grow):
        t = dict(lf=[], a=[], b=[])
        for i in range(len(EDGES) - 1):
            q = b == i
            if q.sum() < 15: continue
            x, y = fn(v[q], D2[q]); t['lf'].append(float(np.log(f[q]).mean())); t['a'].append(float(x)); t['b'].append(float(y))
        return t
    new['p'], new['w'], new['pw'] = table(c['P'] ** 2), table(c['W'] ** 2), table(c['P'] * c['W'], grow_cross)
    new['on'], new['oe'] = table(c['o'] ** 2), table(c['oe'] ** 2)
    val = lambda t: np.exp(np.interp(np.log(f), t['lf'], np.log(t['a']))) + np.exp(np.interp(np.log(f), t['lf'], np.log(t['b']))) * D2
    g = np.minimum(val(new['pw']) / val(new['w']), .95)
    new['e'] = table((c['P'] - g * c['W']) ** 2)
    w, m, s = np.array([.3, .7]), np.array([.918, .941]), np.array([.006, .006])
    for _ in range(100):                               # two bark-thickness groups
        z = w * np.exp(-.5 * ((ra[:, None] - m) / s) ** 2) / s; z /= z.sum(1, keepdims=True)
        w = z.mean(0); m = (z * ra[:, None]).sum(0) / z.sum(0); s = np.sqrt((z * (ra[:, None] - m) ** 2).sum(0) / z.sum(0))
    new['ratio'] = [[.97 * w[i], m[i], 1.1 * s[i]] for i in (0, 1)] + [[.03, .935, .02]]
    log(f'{len(pairs)} sure pairs; bark ratio groups', np.round(m, 4), np.round(w, 2))
    return new


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('yard'); ap.add_argument('line2'); ap.add_argument('--rounds', type=int, default=2)
    a = ap.parse_args(); path = os.path.join(M.HERE, 'noise_model.json')
    Y, P, mod = M.read_scans(a.yard, 'LOG'), M.read_scans(a.line2, 'PC'), json.load(open(path))
    for _ in range(a.rounds): mod = fit(Y, P, mod)
    json.dump(mod, open(path, 'w'), indent=1); print('wrote', path)
```

## match\_logs.py

[Open the file](output/match_logs.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
match_logs.py - put a yard log number on each Line 2 piece, from shape alone.

    python match_logs.py YARD.dat LINE2.dat --tickets load_tickets.xlsx -o matches.csv

Needs Python 3.9+ with numpy, scipy and openpyxl (pip install numpy scipy openpyxl), and
noise_model.json sitting beside this file. A week of pilot data takes 2 to 5 minutes.

Other switches
  --only-tickets 118345,118350   search only the loads you know are on the deck being fed.
                                 USE THIS when the yard holds more than a few hundred logs.
  --min-conf 0.90                name a piece only at this confidence or better
  --tags tag_trial_sheet.xlsx    also score the names against a stapled-tag sheet
  --selftest                     match each piece ONLY against logs scanned after it was sawn.
                                 Every name that comes out is false; counts false alarms.
  --diag guesses.csv             best guess and evidence for every piece, named or not

How it works, in order
  1. Read both files; bridge the zero (no-read) stations.
  2. Put each piece on true inches. A bucked piece can only be 12-4, 16-5 or 20-5 long, so
     the encoder count says how much the wheel slipped on that piece.
  3. Slide every piece, both ways round, along every yard log that was scanned before the
     piece was sawn. Compare the size, the bumps and hollows after allowing for bark, and
     the out-of-round. Patches of missing bark in the yard scan are forgiven, at a price.
  4. Score = log-likelihood ratio: "this piece came from this spot on this log" against
     "this piece is some log we have never seen".
  5. Settle all pieces together: two pieces cannot come out of the same stretch of log, and
     pieces should sit where the bucking card says cuts fall.
  6. Report a name only at --min-conf or better. Otherwise leave it blank.

start_in in the output is the edge of the piece nearest station 0 of the yard scan, whichever
way round the piece went through. reversed = Y means the two scans ran in opposite directions.
"""
import argparse, csv, datetime as dt, json, os, sys
import numpy as np
from scipy.fft import dct

# ---- Mill facts (L. Fernandez's sheet, rev. Aug 14 2026) ------------------------------------
PIECE_LEN = (148.0, 197.0, 245.0)      # 12 ft 4 in, 16 ft 5 in, 20 ft 5 in
KERF = 0.375
YARD_STEP = 2.0                        # inches per yard station

# ---- Matcher settings ------------------------------------------------------------------------
RATIO_RANGE = (0.880, 0.985)           # debarked / bark-on diameter that is worth a look
OVAL_FMAX = 0.04                       # use out-of-round only below this many cycles per inch
GOUGE_WIDTHS = (10, 16, 24, 34)        # inches; patch of bark missing in the yard scan
GOUGE_DEPTH = 0.035                    # typical depth as a share of diameter
GOUGE_COST = 6.0                       # log-odds charged for every patch we forgive
MAX_GOUGES = 4
TEMPER = 0.75                          # shape evidence is scaled back: the noise model is not perfect
P_IN_FILE = 0.75                       # prior share of pieces whose log is in the yard file
KEEP = 60                              # spots per piece carried into the close look
MIN_CONF = 0.90                        # name a piece at or above this
MIN_LEAD, LEAD_CAP = 3.0, 0.85         # a rival log this close on score caps the confidence here
CEILING = ((12.0, 0.97), (999., 0.995))  # most we ever claim, by piece diameter: from the pilot false-alarm tests

HERE = os.path.dirname(os.path.abspath(__file__))


# ============================================================================ reading the files
def read_scans(path, word):
    """Return a list of dicts: id, tkt (yard only), t, a, b (two axes, inches), m (mean diameter)."""
    out, cur, want = [], None, YARD_STEP if word == 'LOG' else 1.0
    with open(path) as fh:
        for ln, line in enumerate(fh, 1):
            t = line.split()
            if line.startswith(';') and 'STA=' in line:
                sta = float(line.split('STA=')[1].split('IN')[0])
                if sta != want:
                    sys.exit(f'{path}: station spacing is {sta} in, this program expects {want}')
            if not t or line.startswith(';'):
                continue
            if t[0] == word:
                i = t.index('TKT') if 'TKT' in t else None
                k = 2 if i is None else 4
                cur = dict(id=int(t[1]), tkt=int(t[3]) if i else None, n=int(t[-1].split('=')[1]),
                           t=dt.datetime.fromisoformat(t[k] + ' ' + t[k + 1]))
                out.append(cur)
            elif t[0] in ('DX', 'DY') and cur is not None:
                v = np.array(t[1:], float) / 100.0
                if len(v) != cur['n']:
                    sys.exit(f"{path} line {ln}: {len(v)} readings, header says {cur['n']}")
                bad = v <= 0
                if bad.all():
                    sys.exit(f"{path} line {ln}: no readings at all")
                ix = np.arange(len(v))
                v[bad] = np.interp(ix[bad], ix[~bad], v[~bad])
                cur['a' if t[0] == 'DX' else 'b'] = v
            else:
                sys.exit(f"{path} line {ln}: do not understand {line[:40]!r} (expected {word} blocks)")
    for r in out:
        # root-mean-square of two square axes does not change when an oval log rolls
        r['m'] = np.sqrt((r['a'] ** 2 + r['b'] ** 2) / 2)
        r['ov'] = r['a'] - r['b']
    return out


def nominal(n):
    """Bucked length (inches) for a piece that gave n encoder counts; the wheel only under-counts."""
    c = [q for q in PIECE_LEN if 0.985 < q / n < 1.12]
    return c[0] if c else float(n)


# ============================================================================ shape comparison
class Shapes:
    """Every stretch of every yard log, as frequency (DCT) coefficients, cached by length."""

    def __init__(self, yard, model):
        self.Y, self.mod, self.cache = yard, model, {}
        self.ids = np.array([y['id'] for y in yard])
        self.ts = np.array([y['t'] for y in yard])

    def windows(self, K):
        if K not in self.cache:
            C = dct(np.eye(K), norm='ortho', axis=0).astype('f4')
            S, A, I = [], [], []
            for yi, y in enumerate(self.Y):
                if len(y['m']) < K:
                    continue
                sw = np.lib.stride_tricks.sliding_window_view
                S.append(sw(y['m'], K) @ C.T); A.append(sw(y['ov'], K) @ C.T)
                I.append(np.c_[np.full(len(S[-1]), yi), np.arange(len(S[-1]))])
            g = np.arange(K) * YARD_STEP
            B = []
            for w in GOUGE_WIDTHS:
                for c in np.arange(0, g[-1] + 1, 4.0):
                    u = np.abs(g - c) / (w / 2.0)
                    B.append(np.where(u < 1, np.cos(np.pi * np.minimum(u, 1) / 2) ** .7, 0))
            self.cache[K] = (np.vstack(S), np.vstack(A), np.vstack(I), C, (np.array(B) @ C.T).astype('f4'))
        return self.cache[K]

    def curve(self, name, K, D):
        """Variance of each DCT coefficient for a piece of diameter D."""
        f = np.log(np.arange(1, K) / (4.0 * K)); q = self.mod[name]
        return np.exp(np.interp(f, q['lf'], np.log(q['a']))) + np.exp(np.interp(f, q['lf'], np.log(q['b']))) * D * D

    def gain(self, K, D):
        return np.minimum(self.curve('pw', K, D) / self.curve('w', K, D), .95)

    def resample(self, p, frac, flip):
        s = nominal(p['n']) / p['n']
        m, o = (p['m'][::-1], p['ov'][::-1]) if flip else (p['m'], p['ov'])
        xs = np.arange(len(m)) * s
        K = int((xs[-1] - frac) // YARD_STEP) + 1
        g = frac + YARD_STEP * np.arange(K)
        f = lambda v: .5 * np.interp(g, xs, v) + .25 * np.interp(g - 1, xs, v) + .25 * np.interp(g + 1, xs, v)
        return f(m), f(o), K

    def ratio_lp(self, r):
        return np.log(sum(w * np.exp(-.5 * ((r - m) / s) ** 2) / (s * 2.5066) for w, m, s in self.mod['ratio']) + 1e-3)

    def candidates(self, p, causal=True, keep=KEEP):
        """Best spots for one piece. Rows: yard index, flip, offset, score, ratio, gouges, shape, oval."""
        rows = []
        for flip in (0, 1):
            for frac in (0., 1.):
                pm, po, K = self.resample(p, frac, flip)
                S, A, I, C, B = self.windows(K)
                P, O, D = C @ pm, C @ po, pm.mean()
                rat = P[0] / S[:, 0]
                ok = (rat > RATIO_RANGE[0]) & (rat < RATIO_RANGE[1])
                if causal == 'future':                 # self-test: only logs it cannot be
                    ok &= self.ts[I[:, 0]] > p['t']
                elif causal:
                    ok &= self.ts[I[:, 0]] < p['t']
                sel = np.where(ok)[0]
                if not len(sel):
                    continue
                rat = rat[sel].astype(float)
                g, vp = self.gain(K, D), self.curve('p', K, D)
                ve = np.minimum(self.curve('e', K, D), vp)
                h = (1 / np.sqrt(ve)).astype('f4')
                E = (P[1:] - S[sel][:, 1:] * (rat[:, None] / .937).astype('f4') * g.astype('f4')) * h
                null = -.5 * (P[1:] ** 2 / vp).sum() - .5 * np.log(vp).sum()
                base = -.5 * np.log(ve).sum() - null
                ll = base - .5 * (E * E).sum(1)
                V = B[:, 1:] * (g.astype('f4') * .937) * h            # gouge shapes seen through the filter
                vv = (V * V).sum(1) + 1 / (GOUGE_DEPTH * D) ** 2
                lc = -.5 * np.log(vv * (GOUGE_DEPTH * D) ** 2) + np.log(2) - GOUGE_COST
                amp = E @ V.T
                gain1 = np.where(amp > 0, .5 * amp ** 2 / vv + lc, -9).max(1)
                # out-of-round: same oval seen after an unknown roll, so free multiplier on the profile
                kk = np.arange(K) / (4. * K) < OVAL_FMAX
                z = lambda nm: (lambda c: np.r_[c[:1], c][kk])(self.curve(nm, K, D))
                va, vn = z('oe'), z('on'); vn = np.maximum(vn, va); w = 1 / va; o = O[kk]; Q = A[sel][:, kk]
                num, den = Q @ (w * o), (Q * Q) @ w + 1
                oval = .5 * num ** 2 / den - .5 * np.log(den) - .5 * ((o * o) * (w - 1 / vn)).sum() - .5 * np.log(va / vn).sum()
                tot = ll + np.maximum(gain1, 0) + oval + self.ratio_lp(rat)
                top = np.argsort(-tot)[:keep]
                for j in top:
                    e, l, n_g, r = E[j].copy(), ll[j], 0, rat[j]
                    for _ in range(MAX_GOUGES):
                        am = V @ e
                        q = np.where(am > 0, .5 * am ** 2 / vv + lc, -9); b = int(q.argmax())
                        if q[b] <= 0:
                            break
                        x = am[b] / vv[b]; e -= x * V[b]; l += q[b]; n_g += 1
                        r = r - x * B[b, 0] * .937 / S[sel[j], 0]      # ratio with the bark put back
                    rows.append((I[sel[j], 0], flip, YARD_STEP * I[sel[j], 1] - frac,
                                 l + oval[j] + self.ratio_lp(r), r, n_g, l, oval[j]))
        if not rows:
            return np.zeros((0, 8))
        R = np.array(rows, float)
        return R[np.argsort(-R[:, 3])]


# ============================================================================ bucking patterns
_pat = {}
def patterns(L):
    """All ways the card lets a log of length L be bucked: list of (weight, [(start, length), ...])."""
    if L in _pat:
        return _pat[L]
    import itertools
    def fills(space):
        best, out = 0, []
        for k in range(1, 5):
            for c in itertools.product(PIECE_LEN, repeat=k):
                if sum(c) + KERF * (k - 1) <= space + 3 and sum(c) >= best:
                    out = [c] if sum(c) > best else out + [c]; best = sum(c)
        return out
    res = []
    for w, trims in ((.85, [(a, 0) for a in (0, 2, 4)]),
                     (.075, [(a, 0) for a in range(6, 54, 4)]), (.075, [(1, b) for b in range(6, 54, 4)])):
        for a, b in trims:
            f = fills(L - a - b)
            for c in f:
                x, sl = float(a), []
                for q in c:
                    sl.append((x, q)); x += q + KERF
                res.append((w / len(trims) / len(f), sl))
    _pat[L] = res
    return res


def slot_fit(L, off, nom):
    """For each pattern: density (per inch) of a piece this long starting here."""
    out = np.full(len(patterns(L)), 1e-4)
    for i, (_, sl) in enumerate(patterns(L)):
        for x, q in sl:
            if q == nom:
                out[i] += np.exp(-.5 * ((off - x) / 1.5) ** 2) / (1.5 * 2.5066)
    return out


# ============================================================================ settling all pieces together
def settle(pieces, cands, yard, mod, sweeps=1500, burn=300, seed=1, use_card=True):
    """Gibbs sampling of who-came-from-where. Returns list of {yard index: prob}, and best spot."""
    rng = np.random.default_rng(seed)
    modes = mod['ratio'][:2]
    n_slots = 2.0 * len(yard)
    pri0 = np.log(P_IN_FILE / (1 - P_IN_FILE) / n_slots / 2)
    C = []
    for p, R in zip(pieces, cands):
        nom, c, seen = nominal(p['n']), [], set()
        for r in R:
            key = (r[0], r[1], r[2])
            if r[3] < R[0, 3] - 25 or len(c) >= 40 or key in seen:
                continue
            seen.add(key); yi = int(r[0]); L = YARD_STEP * (yard[yi]['n'] - 1)
            fit = slot_fit(L, r[2], nom) if use_card else np.full(1, 2.0 / L)
            rm = np.array([w * np.exp(-.5 * ((r[4] - m) / s) ** 2) / s for w, m, s in modes]) + 1e-3
            c.append(dict(y=yi, flip=int(r[1]), off=r[2], end=r[2] + nom, s=TEMPER * r[3], fit=fit, rm=rm, row=r))
        C.append(c)
    wpat = {yi: (np.array([w for w, _ in patterns(YARD_STEP * (y['n'] - 1))]) if use_card else np.ones(1)) for yi, y in enumerate(yard)}
    on = [dict() for _ in yard]                        # log -> {piece: candidate}
    cur = [None] * len(pieces)
    pw = np.array([m[0] for m in modes]); pw = pw / pw.sum()
    tally = [dict() for _ in pieces]; spot = [dict() for _ in pieces]
    for c in C:
        for x in c:
            x['rl'] = x['rm'] / pw
    for it in range(sweeps):
        for p in rng.permutation(len(pieces)):
            c = C[p]
            if not c:
                continue
            if cur[p] is not None:
                del on[cur[p]['y']][p]; cur[p] = None
            lp = np.empty(len(c) + 1); lp[-1] = 0.0
            for i, x in enumerate(c):
                o = on[x['y']]
                if not o:
                    f, g = wpat[x['y']] @ x['fit'], 1.0
                else:
                    if any(x['off'] < z['end'] - 4 and z['off'] < x['end'] - 4 for z in o.values()):
                        lp[i] = -np.inf; continue
                    w, m = wpat[x['y']].copy(), pw.copy()
                    for z in o.values():
                        w *= z['fit']; m = m * z['rl']
                    f = (w @ x['fit']) / w.sum()
                    g = (m @ x['rl']) / m.sum() / (pw @ x['rl'])
                lp[i] = pri0 + x['s'] + np.log(f) + np.log(g)
            q = np.exp(lp - lp.max()); k = rng.choice(len(q), p=q / q.sum())
            if k < len(c):
                cur[p] = c[k]; on[c[k]['y']][p] = c[k]
            if it >= burn:                              # count probabilities, not draws: smoother
                q /= q.sum()
                for i, x in enumerate(c):
                    tally[p][x['y']] = tally[p].get(x['y'], 0) + q[i]
                    spot[p][i] = spot[p].get(i, 0) + q[i]
    out = []
    for p in range(len(pieces)):
        pr = {y: v / (sweeps - burn) for y, v in tally[p].items()}
        if not pr:
            out.append(None); continue
        y = max(pr, key=pr.get)
        i = max((i for i in spot[p] if C[p][i]['y'] == y), key=spot[p].get)
        x = C[p][i]; rival = max((z['s'] for z in C[p] if z['y'] != y), default=-99)
        row, lead = x['row'], (x['s'] - rival) / TEMPER
        conf = pr[y] * next(c for d, c in CEILING if pieces[p]['m'].mean() < d)
        if lead < MIN_LEAD:
            conf = min(conf, LEAD_CAP)
        out.append(dict(y=y, flip=x['flip'], off=max(0.0, x['off']), prob=pr[y], conf=conf, score=row[3],
                        ratio=row[4], patches=int(row[5]), lead=lead))
    return out


def run(yard, pieces, mod, causal=True, use_card=True, progress=True, **kw):
    sh = Shapes(yard, mod); cands = []
    for i, p in enumerate(pieces):
        cands.append(sh.candidates(p, causal))
        if progress and i % 50 == 0:
            print(f'\r  comparing piece {i + 1} of {len(pieces)}', end='', file=sys.stderr, flush=True)
    if progress:
        print('\n  settling', file=sys.stderr)
    return settle(pieces, cands, yard, mod, use_card=use_card, **kw), cands


def read_tickets(path):
    """ticket -> (sale code, logs on load), from the first sheet of the load ticket workbook."""
    import openpyxl
    head, out = None, {}
    for r in openpyxl.load_workbook(path, data_only=True).worksheets[0].iter_rows(values_only=True):
        if head is None:
            if 'Ticket' in r and 'Sale code' in r:
                head = [r.index(c) if c in r else None for c in ('Ticket', 'Sale code', 'Logs on load')]
        elif r[head[0]] is not None:
            out[int(r[head[0]])] = (r[head[1]], r[head[2]] if head[2] is not None else None)
    return out


def check_inputs(yard, pieces, tickets):
    """Say out loud the two things that went wrong in the pilot and would go wrong again."""
    say = lambda *a: print(*a, file=sys.stderr)
    seen = {}
    for y in yard:
        seen[y['tkt']] = seen.get(y['tkt'], 0) + 1
    short = {k: n - seen.get(k, 0) for k, (_, n) in tickets.items() if n and n > seen.get(k, 0)}
    if short:
        say(f'  WARNING: {sum(short.values())} logs on tickets have no yard scan and cannot be named:',
            ', '.join(f'{k} ({v})' for k, v in short.items()))
    days = {}
    for p in pieces:
        days.setdefault(p['t'].date(), []).append(100 * (1 - p['n'] / nominal(p['n'])))
    for d, v in days.items():
        say(f'  {d}: infeed wheel slip {np.median(v):4.1f}%' + ('   <- look at the encoder wheel' if np.median(v) > 1 else ''))


def check_tags(path, yard, pieces, res, min_conf):
    """Compare names with a two-sheet tag workbook (Tag, Yard log no. / Piece no., Date, Tag read)."""
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True)
    num = lambda ws: [r for r in ws.iter_rows(values_only=True) if isinstance(r[0], int)]
    log_of = {r[0]: r[1] for r in num(wb.worksheets[0])}
    name = {p['id']: yard[r['y']]['id'] for p, r in zip(pieces, res) if r and r['conf'] >= min_conf}
    rows = [(r[0], r[2], log_of.get(r[2])) for r in num(wb.worksheets[1])]
    agree = [r for r in rows if name.get(r[0]) == r[2]]
    diff = [r for r in rows if r[0] in name and name[r[0]] != r[2]]
    print(f'\nTag sheet as written: {len(rows)} reads, {len(agree)} agree, {len(diff)} disagree, '
          f'{len(rows) - len(agree) - len(diff)} left blank')
    for pc, tag, lg in diff:
        why = ''
        if sorted(str(name[pc])) == sorted(str(lg)): why = '<- same digits, different order: check the tag sheet'
        elif name.get(pc - 1) == lg: why = f'<- piece {pc - 1} (one earlier) is named {lg}: check the piece number'
        print(f'  piece {pc} tag {tag}: sheet says {lg}, scan says {name[pc]}  {why}')


def main():
    ap = argparse.ArgumentParser(description='Name Line 2 pieces from the yard scan. See the top of this file.')
    ap.add_argument('yard'); ap.add_argument('line2'); ap.add_argument('-o', '--out', default='matches.csv')
    ap.add_argument('--tickets'); ap.add_argument('--only-tickets'); ap.add_argument('--tags'); ap.add_argument('--diag')
    ap.add_argument('--model', default=os.path.join(HERE, 'noise_model.json'))
    ap.add_argument('--min-conf', type=float, default=MIN_CONF); ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    yard, pieces = read_scans(a.yard, 'LOG'), read_scans(a.line2, 'PC')
    with open(a.model) as fh:
        mod = json.load(fh)
    tickets = read_tickets(a.tickets) if a.tickets else {}
    sale = lambda k: tickets.get(k, ('',))[0]
    print(f'{len(yard)} logs, {len(pieces)} pieces', file=sys.stderr)
    check_inputs(yard, pieces, tickets)
    if a.only_tickets:
        keep = {int(x) for x in a.only_tickets.split(',')}; yard = [y for y in yard if y['tkt'] in keep]
        print(f'  searching {len(yard)} logs on {len(keep)} tickets', file=sys.stderr)
        if not yard:
            sys.exit('no yard scans carry those ticket numbers')
    res, _ = run(yard, pieces, mod, causal='future' if a.selftest else True)
    if a.selftest:
        for lo, hi, nm in ((0, 12, 'under 12 in'), (12, 999, '12 in and up')):
            q = [r for p, r in zip(pieces, res) if lo <= p['m'].mean() < hi and any(y['t'] > p['t'] for y in yard)]
            print(f"{nm}: {sum(bool(r) and r['conf'] >= a.min_conf for r in q)} of {len(q)} pieces falsely named")
        return
    named = 0
    with open(a.out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['piece', 'yard_log', 'load_ticket', 'sale_code', 'start_in', 'reversed', 'confidence'])
        for p, r in zip(pieces, res):
            conf = f"{r['conf'] if r else 0:.3f}"
            if r and r['conf'] >= a.min_conf:
                y = yard[r['y']]; named += 1
                w.writerow([p['id'], y['id'], y['tkt'], sale(y['tkt']), f"{r['off']:.0f}", 'NY'[r['flip']], conf])
            else:
                w.writerow([p['id'], '', '', '', '', '', conf])
    if a.diag:
        with open(a.diag, 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerow('piece time mean_diam_in bucked_len_in wheel_slip_pct best_log ticket sale start_in reversed '
                       'confidence score lead_over_rival bark_ratio bark_patches'.split())
            for p, r in zip(pieces, res):
                nom = nominal(p['n'])
                q = [p['id'], p['t'], f"{p['m'].mean():.1f}", f"{nom:.0f}", f"{100 * (1 - p['n'] / nom):.1f}"]
                if r:
                    y = yard[r['y']]
                    q += [y['id'], y['tkt'], sale(y['tkt']), f"{r['off']:.0f}", 'NY'[r['flip']], f"{r['conf']:.3f}",
                          f"{r['score']:.1f}", f"{min(r['lead'], 99):.1f}", f"{r['ratio']:.3f}", r['patches']]
                w.writerow(q)
    print(f'{named} of {len(pieces)} pieces named -> {a.out}', file=sys.stderr)
    if a.tags:
        check_tags(a.tags, yard, pieces, res, a.min_conf)


if __name__ == '__main__':
    main()
```

## matches.csv

[Open the file](output/matches.csv) · CSV table, 17 KB

| piece | yard\_log | load\_ticket | sale\_code | start\_in | reversed | confidence |
|---|---|---|---|---|---|---|
| 88213 |   |   |   |   |   | 0.044 |
| 88214 | 41308 | 118363 | GCK-3 | 4 | Y | 0.995 |
| 88215 | 41241 | 118345 | HBT-2 | 249 | N | 0.970 |
| 88216 | 41291 | 118357 | WBR-6 | 4 | N | 0.995 |
| 88217 | 41271 | 118351 | MAR-9 | 2 | N | 0.995 |
| 88218 |   |   |   |   |   | 0.648 |
| 88219 |   |   |   |   |   | 0.001 |
| 88220 |   |   |   |   |   | 0.850 |
| 88221 | 41269 | 118351 | MAR-9 | 0 | N | 0.995 |
| 88222 | 41289 | 118357 | WBR-6 | 194 | N | 0.995 |
| 88223 |   |   |   |   |   | 0.000 |
| 88224 |   |   |   |   |   | 0.850 |
| 88225 |   |   |   |   |   | 0.000 |
| 88226 | 41360 | 118365 | LPT-1 | 1 | N | 0.970 |
| 88227 |   |   |   |   |   | 0.018 |
| 88228 | 41275 | 118356 | WBR-6 | 47 | Y | 0.995 |
| 88229 |   |   |   |   |   | 0.000 |
| 88230 | 41315 | 118365 | LPT-1 | 1 | N | 0.995 |
| 88231 | 41288 | 118357 | WBR-6 | 2 | N | 0.995 |
| 88232 | 41354 | 118365 | LPT-1 | 246 | Y | 0.949 |
| 88233 |   |   |   |   |   | 0.002 |
| 88234 | 41256 | 118350 | MAR-9 | 198 | N | 0.995 |
| 88235 |   |   |   |   |   | 0.014 |
| 88236 | 41313 | 118365 | LPT-1 | 2 | Y | 0.937 |
| 88237 | 41251 | 118345 | HBT-2 | 150 | Y | 0.966 |
| 88238 | 41364 | 118365 | LPT-1 | 244 | N | 0.970 |
| 88239 |   |   |   |   |   | 0.074 |
| 88240 | 41355 | 118365 | LPT-1 | 0 | N | 0.970 |
| 88241 | 41318 | 118365 | LPT-1 | 247 | Y | 0.970 |
| 88242 |   |   |   |   |   | 0.850 |
| 88243 | 41276 | 118356 | WBR-6 | 152 | N | 0.995 |
| 88244 |   |   |   |   |   | 0.482 |
| 88245 | 41306 | 118363 | GCK-3 | 0 | N | 0.995 |
| 88246 | 41305 | 118363 | GCK-3 | 1 | Y | 0.995 |
| 88247 | 41250 | 118345 | HBT-2 | 1 | N | 0.970 |
| 88248 |   |   |   |   |   | 0.000 |
| 88249 | 41250 | 118345 | HBT-2 | 247 | N | 0.970 |
| 88250 |   |   |   |   |   | 0.128 |
| 88251 | 41219 | 118345 | HBT-2 | 153 | Y | 0.963 |
| 88252 |   |   |   |   |   | 0.846 |
| 88253 | 41300 | 118362 | GCK-3 | 0 | N | 0.995 |
| 88254 |   |   |   |   |   | 0.669 |
| 88255 |   |   |   |   |   | 0.088 |
| 88256 | 41316 | 118365 | LPT-1 | 244 | N | 0.970 |
| 88257 | 41311 | 118363 | GCK-3 | 3 | N | 0.970 |
| 88258 |   |   |   |   |   | 0.001 |
| 88259 |   |   |   |   |   | 0.000 |
| 88260 | 41319 | 118365 | LPT-1 | 245 | N | 0.970 |
| 88261 | 41329 | 118365 | LPT-1 | 307 | N | 0.922 |
| 88262 | 41280 | 118356 | WBR-6 | 0 | N | 0.995 |
| 88263 |   |   |   |   |   | 0.004 |
| 88264 | 41331 | 118365 | LPT-1 | 47 | N | 0.970 |
| 88265 | 41281 | 118356 | WBR-6 | 196 | Y | 0.992 |
| 88266 |   |   |   |   |   | 0.105 |
| 88267 | 41208 | 118345 | HBT-2 | 0 | Y | 0.958 |
| 88268 |   |   |   |   |   | 0.367 |
| 88269 | 41243 | 118345 | HBT-2 | 1 | Y | 0.936 |
| 88270 |   |   |   |   |   | 0.019 |
| 88271 |   |   |   |   |   | 0.000 |

… (583 more rows in the original file)

## noise\_model.json

[Open the file](output/noise_model.json) · JSON data, 6 KB

```
{
 "p": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   39.84825982470153,
   0.047462057907680814,
   0.03840315497639522,
   0.01831032012028521,
   0.012096529198695985,
   0.007321460225193043,
   0.004557101746189941,
   0.001635357357948217,
   0.0005497821896086153,
   0.00011649230308651187,
   0.0003322148365744332,
   0.0002415139246923204,
   0.0001806908777505609
  ],
  "b": [
   0.046525122648585084,
   0.006365469760589029,
   0.00519617857633215,
   0.002465166935457739,
   0.0016180825511858492,
   0.0009831830873781716,
   0.0006119633551922147,
   0.00021960860903423736,
   7.382906332058613e-05,
   1.563156015569692e-05,
   9.098523359787155e-07,
   4.221575755068494e-08,
   1.010884326231961e-08
  ]
 },
 "w": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   46.15465652603384,
   0.06716462948387618,
   0.04771460360243683,
   0.022136004120259553,
   0.014394493460226164,
   0.009240013439732351,
   0.005978631362731139,
   0.0022358263953300094,
   0.0007867932731148852,
   0.0010149619658095506,
   0.0018037566897486014,
   0.0017298886036976816,
   0.0020564479164970895
  ],
  "b": [
   0.06477470687824562,
   0.009007919942965473,
   0.006456073756688929,
   0.002980228913636827,
   0.0019254679022856914,
   0.0012408214566039413,
   0.0008028574984645199,
   0.00030024429971470723,
   0.0001056567700426282,
   2.5015045215376162e-05,
   2.544865456840028e-06,
   1.0398861766056898e-06,
   1.150490269558075e-07
  ]
 },
 "pw": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   41.18959480162321,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1e-07,
   1.341434152021661e-05,
   1e-07,
   2.030175166863573e-05
  ],
  "b": [
   0.05891965366710735,
   0.007886249704774195,
   0.0059507831431192225,
   0.003075751119671114,
   0.0018978744904792277,
   0.0011954816096571312,
   0.0007054355130896992,
   0.00025978817714342417,
   8.321575014305695e-05,
   1.6433886663551113e-05,
   1.1689413668619067e-06,
   5.055611182915302e-08,
   1e-10
  ]
 },
 "on": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   0.05553859321165017,
   0.01645799926946629,
   0.005640405359907167,
   0.017497777263232227,
   0.002216510289228315,
   0.00353079534857296,
   0.0027976906904109144,
   0.0018732532830588416,
   0.001538554665161075,
   0.0013356722391034475,
   0.0010718314822885573,
   0.0008157776996933978,
   0.0006657234025534331
  ],
  "b": [
   0.007413886044947175,
   0.0022072978140425335,
   0.0007631808769616289,
   0.00013683448831663407,
   9.479603473389648e-05,
   4.4081311280041294e-05,
   1.250974342615501e-05,
   1.8037599613489392e-06,
   8.605130545884638e-08,
   7.464708178997564e-08,
   5.990765493746548e-08,
   4.559159267420763e-08,
   1.164872885233562e-07
  ]
 },
 "oe": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   0.053114596516097595,
   0.01177945107561847,
   0.002057338061803789,
   0.01231890128138183,
   0.006475296883917151,
   0.00901212159961615,
   0.006604234703266301,
   0.006659827022217548,
   0.0062447371847527515,
   0.005806716326493628,
   0.005533334085332676,
   0.005501923571639895,
   0.005177440385577414
  ],
  "b": [
   0.007090305013543133,
   0.001579824873250027,
   0.00027837025285001773,
   3.973399382646843e-05,
   2.441081080467572e-05,
   1.0585000175416298e-05,
   9.323910419111522e-06,
   6.412762994105164e-06,
   4.8270617597605236e-06,
   4.485054275720306e-06,
   5.324519367244156e-06,
   6.457237833835345e-06,
   6.082745372631331e-06
  ]
 },
 "e": {
  "lf": [
   -6.0679587870310385,
   -5.482863822391168,
   -4.953343120591041,
   -4.418938455957177,
   -4.0608556395944255,
   -3.7206616406166897,
   -3.3674115029482845,
   -3.004439389653483,
   -2.6580047594435783,
   -2.3054154409462937,
   -1.967302172401492,
   -1.7154267555890184,
   -1.4959630652600358
  ],
  "a": [
   0.28421193228388847,
   0.006017223032005349,
   0.002664127559896441,
   0.006549002006432789,
   0.004497589875151207,
   0.002357813889749205,
   0.0025061865801125002,
   0.000908957146762037,
   0.0019290400005895045,
   0.0009618931772432548,
   0.0003448537449901409,
   0.00024104885465330185,
   0.00018048699327153785
  ],
  "b": [
   0.00180665007770196,
   0.0008070120205797349,
   0.00036047253304731877,
   0.0001619466429414836,
   0.00011050099193238084,
   0.00010123407917114241,
   6.181537688263998e-05,
   3.9026591606121834e-05,
   1.0262350976940224e-05,
   3.092229985178045e-06,
   5.788669362686178e-07,
   4.213446499566433e-08,
   1.009743684121124e-08
  ]
 },
 "ratio": [
  [
   0.2458479957330917,
   0.9186375497412976,
   0.005231430765689577
  ],
  [
   0.7241520042669084,
   0.9406980588452252,
   0.004729876493179193
  ],
  [
   0.03,
   0.935,
   0.02
  ]
 ]
}
```

## writeup.docx

[Open the file](output/writeup.docx) · Word document, 274 KB

For Marvin Crabtree and Diana Roberts, Long Tom Lumber Co. \| From Calapooya Scanning & Controls \| Sept. 2026

#### The short answers

- **Sawlogs: it works.** Of the pieces 12 inches and up that came off the pilot decks, we named 214 of 240 (89%). Every one we could check against a staple was right, 108 for 108.

- **Thinnings: it mostly doesn’t.** Under 12 inches we named 112 of 334 (34%). We expect about 3 in 100 of those names are wrong, and it could be as many as 10. No thin log was stapled, so nobody can check them.

- **Hadley Butte addendum:** we can give Diana a written statement, but it has to say section 4 is **not met**. October settles on gross scale. The wording is in the Hadley section, along with a way to meet section 4 without the scanner: run the Hadley wood by itself.

- **This winter:** turn it on for the Doug-fir sawlogs on decks 1 and 2, about 5,300 of the 22,000 logs, and search only the loads you are feeding. Leave it off for the rest. Keep buying staples, just fewer.

#### How it works

Both curtains measure how thick the log is every inch or two. Plot that and you get a profile: taper, butt swell, knot whorls, hollows. The program takes each Line 2 piece and slides it, both ways round, along every yard log that crossed before the piece was sawn, looking for the stretch that has the same bumps in the same places.

(picture)

*Figure 1. Black is the yard scan with bark on; color is the debarked piece. The gap between them is bark. Top: one sawlog and its two pieces. Bottom: one thin piece fits two different logs about equally well, so we left it blank.*

Four things had to be handled along the way:

- **Bark.** Debarked pieces run 92 to 94% of the yard diameter. Where a slab of bark was already missing in the yard, the program sees a dent that isn’t in the wood and forgives it, at a cost to the score.

- **The slipping encoder wheel.** Until Vernon changed it on August 20, the infeed was losing count: about 3% on the 18th, 5% on the 19th and 6½% on the 20th, up to 8% on the worst piece. Your bucked lengths are fixed (12-4, 16-5, 20-5), so the program uses them to put every piece back on true inches.

- **The bucking card.** Two pieces can’t come from the same stretch of log, and cuts fall where the card says they should. That settles close calls.

- **Leaving blanks.** A piece gets a name only at 0.90 confidence or better, with a clear lead over the runner-up log. Otherwise the log, ticket and sale are blank.

#### How often is it right?

The staples only cover sawlogs, so we also ran tests where any name the program gives **must** be wrong, and counted how often it bit.

| **Check**                                                                    | **12 in and up**                | **Under 12 in**                  |
|------------------------------------------------------------------------------|---------------------------------|----------------------------------|
| Pieces off the pilot decks that got a name                                   | 214 of 240 (89%)                | 112 of 334 (34%)                 |
| Stapled pieces: named, and right                                             | 108 of 113 named, all 108 right | none stapled                     |
| Deck 9 wood fed on Aug 19 and 24, not in the yard file: falsely named        | 0 of 43                         | 0 of 25                          |
| Piece tried only against logs scanned after it was sawn: falsely named       | 0 of 172                        | 2 of 253                         |
| Piece’s own log taken out of the file: falsely named                         | 0 of 214                        | 2 of 112                         |
| Pieces before 88568, when Line 2 was on Monday’s logs: named to a later load | 0 of 103                        | 1 of 87 (piece 88452)            |
| **Our estimate: names that are right**                                       | **99 in 100 or better**         | **about 97 in 100; could be 90** |

(picture)

*Figure 2. Share of pilot-deck pieces named, by size. Some blanks were never possible: 68 of your 523 pilot logs have no yard scan.*

**What 108 for 108 proves.** With no misses in 108, we can say with 95% confidence that fewer than about 3 in 100 sawlog names are wrong. We believe it is better than that, but proving 1 in 100 takes 299 in a row.

**We had to correct the tag sheet, and you should know how.** As written, it agrees with the program on 100 pieces and disagrees on 9. We think all 9 are slips of the pen, plus a tenth on a piece we left blank:

- **Three yard numbers have two digits swapped** (six reads). Tag 108 should be log 41268, not 41286. Tag 127 should be 41301, not 41310. Tag 158 should be 41527, not 41572. Each is out of order on Charles’s list, and 41572 didn’t cross the curtain until the day after tag 158 was stapled.

- **Four Line 2 reads are one piece late.** 88222 should be 88221, 88592 should be 88591, 88686 should be 88685 and 88781 should be 88780. In three of the four the piece as written is far too small to have come from that log.

Please have Charles and Brian look those over. The program never reads the tags. But we checked it against them while we were building it, and we saw its answers before we corrected the sheet. So 108 for 108 may flatter it a little. It is good enough for the yard and not good enough for a contract. A fresh batch of staples is the real exam.

#### Where it falls down

- **Small, smooth logs.** The bumps on a thin log are less than half the size of those on a sawlog, close to what bark and scanner noise can hide. With 200 look-alikes in the pile, the program often can’t choose. This is in the wood, so software tuning won’t fix it.

- **Logs that never got scanned.** When the yard PC locked up on August 19, loads 118398, 118399 and 118401 went to the decks unscanned: 17 Marcola logs and 51 Low Pass. Their pieces can only be blank or wrong.

- **Badly peeled logs.** Most of the five stapled pieces we left blank come from logs with patches of bark gone. Longer storage means more lost bark. The pilot’s longest wait was 7 days, so winter storage is untested.

- **A bigger pile.** More logs means more look-alikes. See the winter section.

- **Things we took on trust.** The load ticket is whatever was keyed in at the yard curtain; the log counts match your tickets on every load that was scanned. The staples don’t show where along the log a piece came from or which way round it went, so those columns rest on the fit. Adjoining pieces do line up with the saw cuts, to within 2 or 3 inches.

#### Hadley Butte: what we can sign

Diana, we can’t tell the Moores that section 4 is met. It fails on all three counts, and one of them can’t be fixed by more testing. Here is the statement we can stand behind:

[TABLE]

**What that means for October.** Section 6 takes over: gross scale, no recovery share, and you tell Margaret Moore in writing that 4(a), (b) and (c) were not met. Whether to sign the addendum anyway is for you and your attorney. Just don’t sign counting on the scanner to satisfy it.

**A way to get there.** Section 4 also allows segregated runs. Deck Hadley alone, feed it to Line 2 alone, clear the saw, the bins and the debarker before and after, and write down the first and last piece numbers. That should put nearly every piece on the right sale. You still need the 4(b) proof: mark the cut ends at the bucking saw, read them at the infeed, and get 299 or more with none wrong. At about two pieces a log that is three full loads; plan on four. Agree on the test with the Moores first.

**One thing in the draft to raise with your attorney.** As we read it, section 5 drops unidentified pieces out of the recovered value, but section 2 still divides by gross scale and nothing takes their scale out. Even at 80% identified, that would short the Moores.

#### This winter: what we’d do in your shoes

Not the whole yard. The pilot searched 455 logs. At 22,000 there are nearly 50 times as many chances for a look-alike. We projected that from the pilot scores. It is an estimate, not a test:

| **Searching**                                 | **Names that would be wrong**                            |
|-----------------------------------------------|----------------------------------------------------------|
| Sawlogs, about 500 at a time                  | under 1 in 100                                           |
| Sawlogs, all 5,300 on decks 1 and 2 at once   | about 4 in 100                                           |
| Thinnings, all 9,100 on decks 3 and 4 at once | about 1 in 5, with about half as many named as in August |

| **Deck**             | **Winter logs** | **Our call**                                                                                               |
|----------------------|-----------------|------------------------------------------------------------------------------------------------------------|
| 1, 2 Doug-fir sawlog | 5,300           | **Turn it on**, with the rules below. Expect about 3 in 4 named at 12 to 14 inches and 9 in 10 above that. |
| 3, 4 Doug-fir thin   | 9,100           | **No.** Keep stapling, or run a sale by itself when money rides on it.                                     |
| 5, 6 Hemlock         | 4,600           | **Not yet.** The pilot was all Doug-fir. Staple a trial first.                                             |
| 7 Pole / long        | 400             | **Not yet.** None in the pilot.                                                                            |
| 8 Cedar and odds     | 600             | **No.** Untested.                                                                                          |
| 9 Carryover          | 2,000           | **No.** It isn’t in the yard file we were given. Run it past the curtain first.                            |

Rules for decks 1 and 2:

- **Search only what you’re feeding.** Write down which tickets go on which part of the deck and give the program that list. Keep it under about 500 logs.

- **No scan, no deck.** If the yard PC is down, hold the load or set it aside and scan it later.

- **Keep stapling one sawlog per load, both ends.** In August, 78 logs gave 113 readable pieces, so about 210 logs gets you 300. Don’t settle money on the names until those come back clean. Then cut to one load in five. Have the piece number read off the scan record, not called off the screen.

- **Watch the infeed wheel.** The program prints each day’s slip. Over 1%, send Vernon to look at it.

- **Check again after a month.** Use the staples to see whether logs that have sat and lost bark are still named, and named right.

- **Line 1 is blind.** It feeds off the same decks with no infeed curtain, so logs that go there just disappear from the record.

#### Running the program (for Brandon)

Keep match_logs.py and noise_model.json in one folder. Python 3.9 or later with numpy, scipy and openpyxl. A week of scans takes a few minutes.

python match_logs.py YARD.dat LINE2.dat --tickets load_tickets.xlsx -o matches.csv

Add --only-tickets 118345,118350 to limit the search, --tags tag_trial_sheet.xlsx to score against staples, or --selftest to count false alarms. fit_noise_model.py is needed only if a curtain or the species changes. In matches.csv, start_in is the edge of the piece nearest yard station 0, whichever way round it went. On a blank line, confidence is for the best guess we declined to make.
