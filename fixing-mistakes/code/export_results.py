"""Tables of the side experiment for the other threads (map, paper, repository): one row per piece and version, and one row per mistake in the comparisons with the first try. No costs and no token counts in them (the study's author, 2026-12-12).
usage: export_results.py [--out results]     writes pieces.csv, mistakes.csv, votes.csv (two versions beside each other), alone.csv (one version alone)"""
import argparse, csv, json, pathlib, sys
ap = argparse.ArgumentParser(); ap.add_argument('--out', default='results'); ap.add_argument('--loop', default='.'); ap.add_argument('--first', type=int, default=100); B = ap.parse_args(); sys.argv = sys.argv[:1] + ['--loop', B.loop, '--draws', '10']
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import analyse as X
L = pathlib.Path(B.loop); O = pathlib.Path(B.out); O.mkdir(parents=True, exist_ok=True); P = []; M = []; W = []; Z = []; VO = L / 'outside' if (L / 'outside').exists() else L.parent / 'outside'
NAME = dict(O='one try', A='another look', T='told its mistakes', F1='factory, one round', F2='factory, two rounds', F3='factory, three rounds')
for lv in ('everyday', 'demanding'):
    if not (L / lv / 'order.json').exists(): continue
    for i in json.loads((L / lv / 'order.json').read_text())[:B.first]:
        f = L / lv / 'r' / f'{i}.json'
        if not f.exists(): continue
        r = json.loads(f.read_text()); vs = [v for v in NAME if v in r['versions']]
        for v in vs:
            g, w = X.G(r, v), X.real(r, v); t = X.trace(r, v) if v != 'O' else {}; n = r['versions'][v]
            P.append(dict(level=lv, task_id=i, job=r['job'], task=r['task'], title=r['title'], version=v, version_name=NAME[v], same_files_as=w if w != v else '', why_same=n.get('why', ''), no_human_effort=int(g['free']), mistakes_that_matter=g['matter'], of_these_not_in_first_try=X.found(r, v)[1] if v != 'O' else '', harmless_slips=g['slips'], minutes_left=round(g['left'], 1), person_hours_from_scratch=g['hours'], judges_leave_nothing=int(not g['judged']), professionals_better_of_100=g['better'], grade_1_to_5=g['grade'], minutes_to_read=g['reading'], told_mistakes=len([m for m in r['first']['mistakes'] if m[2]]) if v != 'O' else '', told_and_gone=t.get('told_gone', ''), put_right=t.get('fixed', ''), new=t.get('new', ''), still_there=t.get('kept', ''), put_right_strict=t.get('strict_fixed', ''), new_strict=t.get('strict_new', ''), files=g['files'], words_in_message=g['words'], comments_from_reviewers=len(n.get('points') or []) if v[0] == 'F' else '', comments_that_must_be_met=sum(bool(p.get('must')) for p in n.get('points') or []) if v[0] == 'F' else ''))
        for v in vs[1:]:
            c = r['cmp'].get(f'trace_{v}')
            if not c: continue
            o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
            for m in c['mistakes']: M.append(dict(level=lv, task_id=i, version=v, mistake=m['what'], matters=int(m['matters']), in_first_try=m[o], in_version=m[n], first_try_was=o, version_was=n, seen_by=' + '.join(sorted({dict(first='first grading', O='fresh grading of the first try', new='grading of the version')[c['reports'][k - 1]['of']] for k in m['reports']})) or 'only by comparing', evidence=m['evidence']))
        def vote(judge, v, a, c): s = X.answer(c, v); W.append(dict(level=lv, task_id=i, judge=judge, version=v, against=a, version_was='A' if c['A'] == v else 'B', preference=['clearly the other', 'slightly the other', 'equal', 'slightly this version', 'clearly this version'][int(2 * s[0]) + 2], mistakes_that_matter_only_in_the_other=s[1], mistakes_that_matter_only_in_this_version=s[2], why=c['why']))
        for v in vs[1:]:
            if f'side_{v}' in r['cmp'] and X.real(r, v) == v: vote('our own model', v, 'O', r['cmp'][f'side_{v}'])
        for d in sorted((L / lv / 'x' / str(i)).glob('*.json')) if (L / lv / 'x' / str(i)).exists() else []: a, v = d.stem.split('_'); vote('our own model', v, a, json.loads(d.read_text()))
        for d in sorted((VO / 'votes').glob(f'*/{lv}/{i}/*.json')): v, a = (d.stem.split('_vs_') + ['O'])[:2]; vote(d.parts[-4], v, a, json.loads(d.read_text()))
        for d in sorted((VO / 'left').glob(f'*/{lv}/{i}/*.json')):
            c = json.loads(d.read_text()); h = X.G(r, 'O')['hours'] * 60; Z.append(dict(level=lv, task_id=i, judge=d.parts[-4], version=d.stem, left=c['left'], minutes=0 if c['left'] == 'nothing' else round(h) if c['left'] == 'start again' else round(min(h, sum(y['minutes'] for y in c['todo']))), what='; '.join(f"{y['what']} ({y['minutes']} min)" for y in c['todo']) if c['left'] != 'nothing' else '', why=c['why'], mistakes_that_matter_on_the_list=c['confirmed']))
for n, R in (('pieces', P), ('mistakes', M), ('votes', W), ('alone', Z)):
    if not R: continue
    with open(O / f'{n}.csv', 'w', newline='') as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
    print(n, len(R), 'rows')
