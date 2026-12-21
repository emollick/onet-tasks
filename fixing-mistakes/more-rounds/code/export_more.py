"""Tables of "even more rounds" (plan/more_rounds.md) for the other threads: no costs and no token counts in them (the study's author, 2026-12-12).
usage: export_more.py [--out results/more]     writes pieces.csv, comments.csv, mistakes.csv, votes.csv, alone.csv"""
import argparse, csv, json, pathlib, statistics as st
ap = argparse.ArgumentParser(); ap.add_argument('--out', default='results/more'); ap.add_argument('--loop', default='.'); B = ap.parse_args()
L = pathlib.Path(B.loop); M = L / 'more'; O = pathlib.Path(B.out); O.mkdir(parents=True, exist_ok=True); V = ['O'] + [f'F{k}' for k in range(1, 11)]; P, C, H, W, Z = [], [], [], [], []
load = lambda f: json.loads(f.read_text()) if f.exists() else None
SAID = {'A clearly': 2, 'A slightly': 1, 'equal': 0, 'B slightly': -1, 'B clearly': -2}
for lv in ('everyday', 'demanding'):
    for i in json.loads((M / lv / 'order.json').read_text()):
        r = load(M / lv / 'r' / f'{i}.json')
        if not r: continue
        com = (load(M / lv / 'comments' / f'{i}.json') or {}).get('rounds', {}); head = dict(level=lv, task_id=i)
        for k, v in enumerate(V):
            n = r['versions'][v]; s = n['same']; g = r['versions'][s]; gs = [g] + ([g['again']] if 'again' in g else []); m = lambda f: round(st.fmean(f(x) for x in gs), 2); c = com.get(v); pts = [p for y in (n.get('round') or {}).values() for p in y['points']] if n.get('round') else []
            P.append(dict(**head, job=r['job'], task=r['task'], title=r['title'], round=k, same_files_as_round=V.index(s) if s != v else '', gradings=len(gs), no_human_effort=m(lambda x: int(x['free'])), mistakes_that_matter=m(lambda x: x['matter']), harmless_slips=m(lambda x: x['slips']), minutes_left=m(lambda x: x['left']), person_hours_from_scratch=g['hours'], judges_leave_nothing=m(lambda x: int(not x['judged'])), professionals_better_of_100=m(lambda x: x['better']), grade_1_to_5=m(lambda x: x['grade']), minutes_to_read=m(lambda x: x['reading']), files=g['files'], words_in_message=g['words'], comments_from_the_reviewers_of_this_round=len(pts) if k else '', comments_that_must_be_met=sum(p['must'] for p in pts) if k else '', of_these_right=sum(x['real'] for x in c['rulings']) if c else '', different_mistakes_that_matter_among_them=sum(x['matters'] for x in c['mistakes']) if c else ''))
        for v, c in com.items():
            for p, u in zip(c['comments'], c['rulings']): C.append(dict(**head, round=V.index(v), version_looked_at=V.index(c['version']), reviewer=dict(right='is it right?', use='can the client use it?').get(p['by'], p['by']), where=p['where'], comment=p['what'], evidence=p['evidence'], fix=p['fix'], right=int(u['real']), why=u['why']))
        for a in (1, 2):
            h = load(M / lv / 'h' / f'{i}.{a}.json'); q = load(M / lv / 'serious' / f'{i}.{a}.json')
            if not h: continue
            inv = {x: y for y, x in h['letters'].items()}
            for n, m in enumerate(h['mistakes']):
                by = []
                for x in m['reports']:
                    x = h['reports'][x - 1]; by.append(f"reviewers of round {V.index(x['round'])}" if x['grading'] == 'reviewers' else f"graders of round {V.index(x['v'])}" + (' (second grading)' if x['grading'] == 'g3b' else ''))
                H.append(dict(**head, agent=a, mistake=m['what'], matters=int(m['matters']), harm=((q or {}).get('harm', {}).get(str(n)) or {}).get('harm', ''), found_by='; '.join(sorted(set(by), key=lambda t: (int(t.split('round ')[1].split()[0]), t))), **{f'in_round_{k}': m['found_in'][inv[h['same'][v]]] for k, v in enumerate(V)}, evidence=m['evidence'], letters=' '.join(f'{x}={V.index(y)}' for x, y in sorted(h['letters'].items()))))
        x, y = r['versions']['F10']['same'], r['versions'][{'everyday': 'F2', 'demanding': 'F3'}[lv]]['same']
        for j in sorted(d.name for d in (L / 'outside/votes').iterdir()) if x != y else ():
            c = load(L / 'outside/votes' / j / lv / str(i) / f"{x if y == 'O' else f'{x}_vs_{y}'}.json")
            if not c: continue
            s = SAID[c['prefer']] * (1 if c['A'] == x else -1); last, first = ('A', 'B') if c['A'] == x else ('B', 'A'); d = [q for q in c['differences'] if q['matters']]
            W.append(dict(**head, judge=j, earlier_round=2 if lv == 'everyday' else 3, last_round_was=last, preference=['clearly the earlier', 'slightly the earlier', 'equal', 'slightly the last', 'clearly the last'][s + 2], mistakes_that_matter_only_in_the_earlier=sum(q['mistake_in'] == first for q in d), mistakes_that_matter_only_in_the_last=sum(q['mistake_in'] == last for q in d), why=c['why']))
        for k in (0, 2, 3, 5, 10):
            s = r['versions'][V[k]]['same']; c = load(L / 'outside/left/terra' / lv / str(i) / f'{s}.json')
            if c: t = r['versions']['O']['hours'] * 60; Z.append(dict(**head, judge='terra', round=k, left=c['left'], minutes=0 if c['left'] == 'nothing' else round(t) if c['left'] == 'start again' else round(min(t, sum(y['minutes'] for y in c['todo']))), what='; '.join(f"{y['what']} ({y['minutes']} min)" for y in c['todo']) if c['left'] != 'nothing' else '', why=c['why']))
for n, R in (('pieces', P), ('comments', C), ('mistakes', H), ('votes', W), ('alone', Z)):
    if not R: continue
    with open(O / f'{n}.csv', 'w', newline='') as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
    print(n, len(R), 'rows')
