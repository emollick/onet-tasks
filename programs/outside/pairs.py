"""What the neutral judge makes of both works on the same GDPval request, the professional's and the AI's: a count from the raw answers, made apart from the paper's own.
usage: OUTSIDE_HOME=/mnt/shared/outside/gdp_pairs pairs.py [first N requests]      writes pairs.json and pairs.csv (one row for each piece) there and prints the main numbers
A request counts when both of its pieces are ruled on. Lists of mistakes: ours = our normal one (two inspectors, one checker), pooled = our checker on the reports of all six inspections, neutral = the neutral judge on the same reports. Where nobody had reported anything, every list is empty and our judges' normal answer stands.
turned_down = reports of the outside judges that were said to matter and that the neutral judge, or our checker, does not uphold.
content = the neutral list without the mistakes that are only about how a file prints or looks (marked by hand in looks.json).
rule: no human effort needed = at least two of our three judges, with that list in hand, leave nothing to do, and no mistake that matters is on it. Intervals: requests drawn again 10,000 times."""
import collections, csv, json, os, pathlib, random, statistics as st, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import pieces as P
H = pathlib.Path(os.environ['OUTSIDE_HOME']); look = lambda f: json.loads(f.read_text()) if f.exists() else None; big = lambda x: sum(bool(m['matters']) for m in x['mistakes']); SIDES = ('human', 'real'); LOOKS = collections.Counter((s, i) for s, i, *_ in (look(H / 'looks.json') or {'marks': []})['marks'])


def piece(u):
    v = u['variants'][0]; n = f"{u['set']}/{u['task']}/{v}"; d = lambda k: H / k / u['set'] / str(u['task']); p = P.Piece(n); o = p.ours(); t = p.times(); hours = st.median(x['hours'] for x in t['hours']); r = look(H / 'neutral/reports' / u['set'] / f"{u['task']}.json"); c = look(H / 'neutral/answers' / u['referee'] / n / 'referee/c.json')
    if not r or r['reports'] and not c: return None
    L = r['reports']; q = look(d('pooled') / 'c.json'); say = lambda V: dict(nothing=int(sum(x['left'] == 'nothing' for x in V) >= 2), minutes=st.median(P.T.minutes(x, hours) for x in V)) if all(V) else dict(nothing=None, minutes=None); three = lambda f, k: [look(f / f'{k}{i}.json') for i in (1, 2, 3)]
    N, Q, O = say(three(d('neutral/left'), 't')) if L else say(t['left']), say(three(d('pooled'), 't')) if L else say(t['left']), say(t['left']); neutral, pooled, ours = big(c) if L else 0, (big(q) if q else None) if L else 0, big(o['c']); rule = lambda a, b: None if b is None or a['nothing'] is None else int(a['nothing'] and not b)
    g = [x['real'] for x in sorted(c['rulings'], key=lambda x: x['n'])] if L else []; assert len(g) == len(L), n; share = lambda f: [int(a) for a, m in zip(g, L) if f(m)]
    z = [x['real'] for x in sorted(q['rulings'], key=lambda x: x['n'])] if L and q else []; assert len(z) in (0, len(L)), n; down = lambda G: sum(not a for a, m in zip(G, L) if m['by'] != 'ours' and m['matters'])
    return dict(task=u['task'], side=v, occupation=p.occ['title'], judges='+'.join(u['inspected_by']), neutral_judge=u['referee'], hours=hours, ours=ours, pooled=pooled, neutral=neutral, content=neutral - LOOKS[v, u['task']], neutral_slips=len(c['mistakes']) - neutral if L else 0, ours_slips=len(o['c']['mistakes']) - ours, reports=len(L), reports_ours=sum(m['by'] == 'ours' for m in L), rule_ours=rule(O, ours), rule_pooled=rule(Q, pooled), rule_neutral=rule(N, neutral), turned_down_neutral=down(g), turned_down_ours=down(z) if z or not L else None, nothing_ours=O['nothing'], nothing_neutral=N['nothing'],
                _up={k: share(f) for k, f in dict(ours=lambda m: m['by'] == 'ours' and m['matters'], outside=lambda m: m['by'] != 'ours' and m['matters'], ours_slip=lambda m: m['by'] == 'ours' and not m['matters'], outside_slip=lambda m: m['by'] != 'ours' and not m['matters']).items()})


def main():
    U = json.loads((H / 'neutral/plan.json').read_text())['units']; most = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6; T = list(dict.fromkeys(u['task'] for u in U))[:most]; R = {(x['task'], x['side']): x for u in U if u['task'] in T for x in [piece(u)] if x}; T = [t for t in T if all((t, s) in R for s in SIDES)]; N = len(T)
    if not N: sys.exit('no request has both pieces ruled on yet')
    rnd = random.Random(7); D = [[rnd.randrange(N) for _ in range(N)] for _ in range(10000)]
    def mean(k, s): V = [R[t, s][k] for t in T]; return None if any(v is None for v in V) else V
    def line(k):
        a, b = mean(k, 'human'), mean(k, 'real')
        if a is None or b is None: return None
        d = [x - y for x, y in zip(a, b)]; e = sorted(sum(d[i] for i in L) / N for L in D); return dict(professionals=round(st.mean(a), 3), ai=round(st.mean(b), 3), difference=round(st.mean(d), 3), interval=[round(e[249], 3), round(e[9749], 3)], more=sum(x > 0 for x in d), fewer=sum(x < 0 for x in d), same=sum(x == 0 for x in d))
    for x in R.values(): x['clean_neutral'] = int(x['neutral'] == 0); x['clean_ours'] = int(x['ours'] == 0)
    o = dict(requests=N, planned=len({u['task'] for u in U}), measures={k: line(k) for k in ('neutral', 'content', 'ours', 'pooled', 'clean_neutral', 'clean_ours', 'rule_neutral', 'rule_ours', 'rule_pooled', 'nothing_neutral', 'nothing_ours', 'reports', 'neutral_slips', 'turned_down_neutral', 'turned_down_ours')}, upheld={s: {k: (lambda V: dict(reports=len(V), upheld=round(100 * st.mean(V), 1)) if V else None)([y for t in T for y in R[t, s]['_up'][k]]) for k in ('ours', 'outside', 'ours_slip', 'outside_slip')} for s in SIDES}, by_neutral_judge={j: {s: round(st.mean(R[t, s]['neutral'] for t in T if R[t, s]['neutral_judge'] == j), 2) for s in SIDES} | dict(requests=sum(R[t, 'real']['neutral_judge'] == j for t in T)) for j in sorted({x['neutral_judge'] for x in R.values()}) if any(R[t, 'real']['neutral_judge'] == j for t in T)})
    (H / 'pairs.json').write_text(json.dumps(o, indent=1)); K = [k for k in next(iter(R.values())) if k[0] != '_']
    with (H / 'pairs.csv').open('w', newline='') as f: w = csv.DictWriter(f, K, extrasaction='ignore'); w.writeheader(); [w.writerow(R[t, s]) for t in T for s in SIDES]
    print(N, 'requests of', o['planned']); [print(f'{k:16}', json.dumps(v)) for k, v in o['measures'].items()]; print(json.dumps(o['upheld'], indent=1)); print(json.dumps(o['by_neutral_judge']))


if __name__ == '__main__': main()
