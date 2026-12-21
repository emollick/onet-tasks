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
