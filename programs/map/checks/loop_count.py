"""A second count of the factory's test on 200 tasks, of its third round and of the ten rounds on 50 tasks, from the graders' and comparers' original answers in the archives, without any code of the test or of the site.
usage: loop_count.py <site folder>      compares with the section on the team in data/findings.json and prints what differs"""
import json, multiprocessing as mp, os, pathlib, re, statistics as st, subprocess, sys, tarfile
L = pathlib.Path('/mnt/shared/loop'); WANT = re.compile(r'^((O|A|T|F\d+)/(same|points\.json|g3b?/(c|t[123]|f[123])\.json)|a/hours/[123]\.json|cmp/trace_(A|T|F\d+)\.json|first/rec\.json)$')


def read(f):
    got = {}; p = subprocess.Popen(['zstd', '-dc', f], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    with tarfile.open(fileobj=p.stdout, mode='r|') as t:
        for m in t:
            n = m.name.split('/', 1)[1] if '/' in m.name else ''
            if m.isfile() and WANT.match(n): b = t.extractfile(m).read(); got[n] = b.decode().strip() if n.endswith('same') else json.loads(b)
    p.wait(); return pathlib.Path(f).name.split('.')[0], got


def grade(G, h):
    """minutes left and mistakes that matter by the rule of the map: the middle of three judges; a confirmed mistake that matters takes 'nothing left' away, and then the middle of three estimates for mending counts"""
    c, T = G['c'], [G[f't{n}'] for n in (1, 2, 3)]; bad = sum(bool(m['matters']) for m in c['mistakes']); cost = lambda t: 0 if t['left'] == 'nothing' else 60 * h if t['left'] == 'start again' else min(60 * h, sum(x['minutes'] for x in t['todo'])); left = st.median(map(cost, T))
    if left == 0 and bad:
        F = [G.get(f'f{n}') for n in (1, 2, 3)]
        if not all(F): return None, bad
        left = st.median(min(60 * h, sum(x['minutes'] for x in f['fixes'])) for f in F)
    return left, bad


def piece(got):
    h = st.median(got[f'a/hours/{n}.json']['hours'] for n in (1, 2, 3)); V = {}
    for n in got:
        v = n.split('/')[0]
        if v in ('a', 'cmp', 'first'): continue
        V.setdefault(v, {})
        if n.endswith('/same'): V[v]['same'] = got[n]
        for g in ('g3', 'g3b'):
            if (x := re.match(rf'^{v}/{g}/(\w+)\.json$', n)): V[v].setdefault(g, {})[x[1]] = got[n]
    o = {}
    for v, x in V.items():
        if 'same' in x: o[v] = x['same']; continue
        o[v] = [grade(x[g], h) for g in ('g3', 'g3b') if g in x and 'c' in x[g] and all(f't{n}' in x[g] for n in (1, 2, 3))]
    f = lambda v: f(o[v]) if isinstance(o[v], str) else o[v]; return {v: f(v) for v in o}


def fate(got, v):
    """of the first try's mistakes that matter: how many the AI was told, and how many were gone afterwards, as the comparer saw it"""
    t = got.get(f'cmp/trace_{v}.json'); M = got['first/rec.json']['mistakes']; big = {n for n, m in enumerate(M) if (m[1] if isinstance(m, list) else m['matters'])}
    if not t: return 0, 0, list(big)
    S = dict(no=0, partly=1, yes=2); one, two = ('A', 'B') if t['A'] == 'O' else ('B', 'A'); F = {}
    for m in t['mistakes']:
        for q in (t['reports'][n - 1] for n in m['reports']):
            if q['of'] == 'first' and S[m[one]]: F[q['k']] = max(F.get(q['k'], 0), S[m[two]])
    return sum(k in F for k in big), sum(F.get(k) == 0 for k in big), [k for k in big if k not in F]  # a mistake that the comparer does not see in the first try does not count


def main(site):
    FD = json.load(open(pathlib.Path(site) / 'data/findings.json'))['team']; NAME = dict(everyday='Everyday work', demanding='Demanding work'); told = gone = 0; diff = []
    band = lambda v: 5 if v < .05 else 4 if v < 15.5 else 3 if v < 45.5 else 2 if v < 120.5 else 1
    with mp.Pool(3) as pool:
        for lv in ('everyday', 'demanding'):
            ids = [str(i) for i in json.load(open(L / lv / 'order.json'))[:100]]; got = dict(pool.imap_unordered(read, [str(L / lv / 't' / f'{i}.tar.zst') for i in ids])); P = {i: piece(g) for i, g in got.items()}; third = {}
            if lv == 'demanding': third = {i: piece(g) for i, g in pool.imap_unordered(read, [str(L / 'third' / lv / 't' / f'{i}.tar.zst') for i in ids])}
            S = next(s for s in FD['sets'] if s['k'] == NAME[lv]); print(f'\n{lv}: {len(P)} tasks')
            for r in S['rows']:
                v = r['v']; G = [(third if v == 'F3' else P)[i][v][0] for i in ids]; lost = sum(g[0] is None for g in G); n = [0] * 6
                for g in G: n[band(g[0] or 0) if g[0] is not None else 0] += 1
                t, m = st.mean(g[0] for g in G if g[0] is not None), st.mean(g[1] for g in G); ok = n == r['lv'] and abs(t - r['t']) < .006 and abs(m - r['m']) < .0006; print(f"  {v:3} none {n[5]:3}  bands {n}  {t:.3f} min  {m:.4f} mistakes", '' if ok else f"  DIFFERENT: the site has {r['lv']} {r['t']} {r['m']}", f'({lost} without minutes for a mistake)' if lost else ''); ok or diff.append((lv, v))
            for i, g in got.items(): a, b, odd = fate(g, 'T'); told += a; gone += b; odd and print('  not placed by the comparer:', i, odd)
        print(f'\ntold of {told} mistakes, {gone} gone afterwards; the site says', FD['told']); (gone, told) == tuple(FD['told']) or diff.append('told')
        for s in (FD.get('curve') or {}).get('sets', []):
            lv = next(k for k, v in NAME.items() if v == s[0]); ids = [str(i) for i in json.load(open(L / 'more' / lv / 'order.json'))[:25]]; P = {i: piece(g) for i, g in pool.imap_unordered(read, [str(L / 'more' / lv / 't' / f'{i}.tar.zst') for i in ids])}; print(f'\nten rounds, {lv}: {len(P)} tasks')
            for n, row in enumerate(s[1]):
                G = []
                for i in ids: v = 'O' if not n else max((v for v in P[i] if v[0] == 'F' and int(v[1:]) <= n), key=lambda v: int(v[1:]), default='O'); G.append(P[i][v])
                q = lambda f: st.mean(st.mean(f(g) for g in x) for x in G); a = [100 * q(lambda g: g[0] is not None and g[0] < .05), q(lambda g: g[0] or 0), q(lambda g: g[1])]; ok = all(abs(x - y) < d for x, y, d in zip(a, row, (.06, .06, .006))); print(f'  after {n:2}: {a[0]:.1f}%  {a[1]:.1f} min  {a[2]:.2f} mistakes', '' if ok else f'  DIFFERENT: the site has {row[:3]}'); ok or diff.append((lv, n))
    print('\n' + (f'{len(diff)} differ: {diff}' if diff else 'nothing differs'))


if __name__ == '__main__': main(sys.argv[1])
