"""The plans for the neutral judge on both sides of GDPval's pairs (13 December 2026, for the paper): the professional's work and the AI's on the same request. Which requests, in which order, which two outside judges inspect and which neutral judge rules, was fixed by the paper before any of these answers (paper/plan/neutral_pairs.json).
usage: OUTSIDE_HOME=/mnt/shared/outside/gdp_pairs make_gdp_pairs.py      writes plans/inspect.json and neutral/plan.json. Both pieces of a request stand directly behind one another, so a run that stops leaves whole pairs
       OUTSIDE_HOME=... make_gdp_pairs.py look                                  opens every piece, spends nothing and checks: our gradings are those of the paper (paper/plan/neutral_pairs_ours.json); only the AI's work comes with a message; the questions on the two pieces differ in nothing but the files and that message; nothing private is in them"""
import concurrent.futures as cf, json, pathlib, re, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P
PLAN = O.MAIN.parent / 'paper/plan'; SETS = (('gdp_human', 'human'), ('gdp_real', 'real')); NOW = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())


def units(): x = json.loads((PLAN / 'neutral_pairs.json').read_text()); return x['units'][:x['most']]


def write():
    U = units(); a, b = O.HOME / 'plans/inspect.json', O.HOME / 'neutral/plan.json'
    if a.exists() or b.exists(): sys.exit('the plans are there already')
    cheap = sorted({j for u in U for j in u['inspected_by']}); order = 'the first 60 requests of paper/plan/neutral_pairs.json in their order; the professional\'s work and the AI\'s behind one another'; rows = [(k, u, q, s, v) for k, u in enumerate(U) for q, (s, v) in enumerate(SETS)]
    for f, x in ((a, dict(name='inspect', ask=[[s, [v], 'inspect', len(U), 'draw', cheap, cheap] for s, v in SETS], judges=cheap, seed='paper/plan/neutral_pairs.json', made=NOW, order=order, units=[dict(at=(k + .5) / len(U), ask=q, set=s, task=u['task'], variants=[v], way='inspect', judges=u['inspected_by']) for k, u, q, s, v in rows])),
                 (b, dict(name='neutral', made=NOW, referees=sorted({u['referee'] for u in U}), what='On both pieces of work on a GDPval request, the professional\'s and the AI\'s: a strong model from a third company rules on the reports of all six inspections (two of ours and two by each of two outside judges), mixed and without names. The same model for both pieces; it is told neither who did the work nor that there is a second piece.', order=order, units=[dict(set=s, task=u['task'], variants=[v], inspected_by=u['inspected_by'], referee=u['referee']) for k, u, q, s, v in rows]))):
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(x, indent=1)); print(f, len(x['units']), 'pieces')


def look():
    import steps as S; J = P.J; ours = json.loads((PLAN / 'neutral_pairs_ours.json').read_text()); bad = []; gone = lambda t: re.sub(r'submission/: .*\nviews/: .*', 'THE FILES', t)
    def piece(i, s, v): return P.Piece(f'{s}/{i}/{v}', O.CFG['never_send']).ready()
    def one(u):
        i = u['task']; o = ours[str(i)]; Q = [piece(i, s, v) for s, v in SETS]; say = []
        for p, (s, v) in zip(Q, SETS):
            w = p.ours(); n = p.name
            for k in ('i1', 'i2', 'c'):
                if w.get(k) != o[v][k]: say.append(f'{n}: our {k} is not the one of the paper')
            if str(p.theirs) != o[v]['folder']: say.append(f'{n}: our grading is in {p.theirs}')
            if len(p.answers or []) != len(w['c'].get('answers') or []): say.append(f'{n}: {len(p.answers or [])} answers worked out beforehand, but our checker had {len(w["c"].get("answers") or [])}')
            if p.private: say.append(f'{n}: something private in {p.private}')
            t = p.times()
            if len(t.get('hours') or []) != 3 or len(t.get('left') or []) != 3: say.append(f'{n}: our answers about time are incomplete')
            with tempfile.TemporaryDirectory(dir=P.ROOT) as d:
                d = pathlib.Path(d); p.build(d); L = sorted(x.name for x in d.iterdir()); M = [str(x.relative_to(d)) for x in d.rglob('*') if x.name.startswith('note.md')]
                if L != sorted(['brief.md', 'inputs', 'submission', 'views'] + ['message.md'] * p.message) or M: say.append(f'{n}: the folder holds {L} {M}')
                p.brief = (d / 'brief.md').read_text(); p.given = sorted(x.name for x in (d / 'inputs').rglob('*'))
        h, r = Q; a, b = (gone(p.words(J.inspect_prompt(p.occ, p.listing()))) for p in Q); c, d = (gone(p.words(J.check_prompt(p.occ, p.listing(), [], p.answers))) for p in Q)
        if a + P.LINE != b and a != b.replace(P.LINE, '') or c != d.replace(P.LINE, ''): say.append(f'{i}: the questions on the two pieces differ in more than the files and the message')
        if (h.brief, h.given) != (r.brief, r.given): say.append(f'{i}: the two pieces do not have the same request')
        if h.message or not r.message: say.append(f'{i}: wrong message')
        return say, i, [len(p.names()[0]) for p in Q], [p.makers for p in Q], len((r.dir / 'sub/note.md').read_text())
    with cf.ThreadPoolExecutor(4) as ex:
        for f in cf.as_completed({ex.submit(one, u): u for u in units()}):
            try: s, *x = f.result(); bad += s; print(*x, *s, flush=True)
            except Exception as e: bad.append(repr(e)[:300]); print('could not be opened:', repr(e)[:300], flush=True)
    print(len(bad), 'problems'); [print(' ', x) for x in bad]; return len(bad)


if __name__ == '__main__': sys.exit(look() if sys.argv[1:] == ['look'] else write())
