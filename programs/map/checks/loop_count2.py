"""Second part of the second count of the factory's test: the votes of judges from other companies (first try against the last version), what GPT-6.1 Terra said about each version alone, and in the ten rounds how many of the mistakes were already in the first try. From the raw answers, without any code of the test or of the site.
usage: loop_count2.py <site folder> [rounds: only the ten rounds]"""
import json, multiprocessing as mp, pathlib, re, statistics as st, sys
sys.path.insert(0, '/home/study/recount'); from loop_count import L, read, grade
J = lambda p: json.loads(p.read_text()); NAME = dict(everyday='Everyday work', demanding='Demanding work'); OUT = L / 'outside'
def real(got, v):
    while f'{v}/same' in got: v = got[f'{v}/same']
    return v
def won(j, new):
    """-> 1 the new version, 0 the old one, .5 neither"""
    p = j['prefer'].split()[0]; return .5 if p not in 'AB' else float(j[p] == new)


def main(site):
    FD = json.load(open(pathlib.Path(site) / 'data/findings.json')); T = FD['team']; notes = ' '.join(FD['note']['team']) if 'note' in FD and 'team' in FD['note'] else ''; print('the notes on the page:', notes[:1200], '\n'); bad = []
    def says(what, text): ok = text in notes; print(('SAME      ' if ok else 'DIFFERENT '), what, '|', text); ok or bad.append(what)
    with mp.Pool(3) as pool:
        V = []; alone = {}
        for lv in NAME if 'rounds' not in sys.argv else ():
            ids = [str(i) for i in J(L / lv / 'order.json')[:100]]; got = dict(pool.imap_unordered(read, [str(L / lv / 't' / f'{i}.tar.zst') for i in ids])); n = [0, 0]
            for i in ids:
                v = real(got[i], 'F2')
                if v == 'O': continue
                for d in (OUT / 'votes').iterdir():
                    f = d / lv / i / f'{v}.json'
                    if f.exists(): V.append(won(J(f), v))
                # one version alone: nothing left, and no confirmed mistake that matters
            R = []
            for i in ids:
                a, b = (OUT / 'left/terra' / lv / i / f"{real(got[i], x)}.json" for x in ('O', 'F2'))
                if not a.exists() or not b.exists(): continue
                q = []
                for f, x in ((a, 'O'), (b, 'F2')): w = real(got[i], x); c = got[i][f'{w}/g3/c.json']; q.append(J(f)['left'] == 'nothing' and not any(m['matters'] for m in c['mistakes']))
                R.append(q)
            alone[lv] = [100 * st.mean(x[k] for x in R) for k in (0, 1)]; print(lv, 'one version alone, on', len(R), 'tasks:', [round(x, 2) for x in alone[lv]])
        if alone:
            print(f'{sum(v == 1 for v in V)} of {len(V)} answers prefer the work after two rounds'); says('votes', f'in {sum(v == 1 for v in V)} of {len(V)} answers'); e, h = alone['everyday'], alone['demanding']; says('alone', f'from {e[0]:.0f}% to {e[1]:.0f}% on everyday work, and from {h[0]:.0f}% to {h[1]:.0f}% on demanding work')
        # the ten rounds
        last = []
        for s in (T.get('curve') or {}).get('sets', []):
            lv = next(k for k, v in NAME.items() if v == s[0]); ids = [str(i) for i in J(L / 'more' / lv / 'order.json')[:25]]; got = dict(pool.imap_unordered(read, [str(L / 'more' / lv / 't' / f'{i}.tar.zst') for i in ids])); start = dict(everyday='F2', demanding='F3')[lv]
            for i in ids:
                a, b = real(got[i], start), real(got[i], 'F10')
                if a == b: continue
                for d in (OUT / 'votes').iterdir():
                    f = d / lv / i / (f'{b}_vs_{a}.json' if a != 'O' else f'{b}.json')
                    if f.exists(): last.append(won(J(f), b))
            S = [[0.0, 0.0] for _ in range(11)]
            for i in ids:
                H = [J(p) for a in (1, 2) if (p := L / 'more' / lv / 'h' / f'{i}.{a}.json').exists()]
                for k in range(11):
                    v = real(got[i], f'F{k}' if k else 'O'); G = [got[i][f'{v}/{g}/c.json'] for g in ('g3', 'g3b') if f'{v}/{g}/c.json' in got[i]]; n = st.mean(sum(bool(m['matters']) for m in c['mistakes']) for c in G); w = []
                    for h in H:
                        first = next(x for x, y in h['letters'].items() if y == 'O')
                        for m in h['mistakes']:
                            if m['matters']: w += [dict(no=1, partly=.5, yes=0)[m['found_in'][first]] for r in m['reports'] if h['reports'][r - 1]['v'] == v and h['reports'][r - 1]['grading'] in ('g3', 'g3b')]
                    new = n * st.mean(w) if w else 0; S[k][0] += (n - new) / len(ids); S[k][1] += new / len(ids)
            for k, (row, (old, new)) in enumerate(zip(s[1], S)):
                ok = abs(row[3] - old) < .0051 and abs(row[4] - new) < .0051; ok or bad.append((lv, k)); print(f"  {lv} after {k:2}: {old:.2f} of the first try, {new:.2f} from a revision", '' if ok else f'  DIFFERENT: the site has {row[3:]}')
        print(f'{sum(v == 1 for v in last)} of {len(last)} answers prefer the work after ten rounds'); says('ten rounds', f'in all {len(last)} answers' if all(v == 1 for v in last) else f'in {sum(v == 1 for v in last)} of {len(last)} answers')
    print('\n' + (f'{len(bad)} differ: {bad}' if bad else 'nothing differs'))


if __name__ == '__main__': main(sys.argv[1])
