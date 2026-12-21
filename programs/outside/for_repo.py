"""The demanding sample, or the everyday tasks judged again with the AI's message, as a folder that can go into the public repository: without costs, and checked for the names that must not be in it.
usage: OUTSIDE_HOME=/mnt/shared/outside/demanding for_repo.py      writes for_repo/ there
       OUTSIDE_HOME=/mnt/shared/outside/everyday_msg for_repo.py   the same for everyday work"""
import csv, json, pathlib, re, shutil, sys
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P
H = O.HOME; D = H / 'for_repo'; js = lambda f: json.loads(f.read_text()); SET = js(H / 'plans/quick.json')['units'][0]['set']; DEM = SET == 'demanding_msg'; NAMES = {'terra': 'GPT-6.1 Terra', 'ember': 'Muse Ember', 'deepseek': 'DeepSeek V4.1 Flash', 'hydrogen': 'Gemini 4 Hydrogen', 'kimi': 'Kimi K3.1 Pro'}
BAD = re.compile('|'.join([*O.CFG['never_send'], 'the-earlier-name', r'cost_usd', r'OpenRouter key']), re.I)


def cut(s, a, b=''):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)


def reports():
    """one row for each report of a mistake in the tasks that went to the neutral judge, and one for each mistake that it lists"""
    look = lambda f: js(f) if f.exists() else None; A, B = [], []
    def one(u):
        i = u['task']; p = look(H / f'pooled/{SET}/{i}/c.json'); n = look(H / f"neutral/answers/{u['referee']}/{SET}/{i}/real/referee/c.json"); R = look(H / f'neutral/reports/{SET}/{i}.json') or p; return u, R and R['reports'], n, p
    with ThreadPoolExecutor(16) as ex: L = list(ex.map(one, js(H / 'neutral/plan.json')['units']))
    L = [x for x in L if x[1] and x[2]]      # where nobody had reported anything there was nothing to rule on
    for u, R, n, p in L:
        job = P.Piece(f"{SET}/{u['task']}/real").job; x, y = ({r['n']: r for r in q['rulings']} for q in (n, p)); assert len(x) == len(y) == len(R), u['task']
        for k, r in enumerate(R, 1): A.append(dict(task=u['task'], job=job, report=k, reported_by='our inspectors' if r['by'] == 'ours' else NAMES[r['by']], said_to_matter='yes' if r['matters'] else 'no', what=r['what'], where=r['where'], evidence=r['evidence'], neutral_judge=NAMES[u['referee']], neutral_judge_confirms='yes' if x[k]['real'] else 'no', neutral_judge_why=x[k]['why'], our_checker_confirms='yes' if y[k]['real'] else 'no', our_checker_why=y[k]['why']))
        B += [dict(task=u['task'], job=job, neutral_judge=NAMES[u['referee']], matters='yes' if m['matters'] else 'no', kind=m.get('kind', ''), what=m['what']) for m in n['mistakes']]
    return A, B


def table(name, R):
    with open(D / name, 'w', newline='', encoding='utf-8') as f: w = csv.DictWriter(f, list(R[0])); w.writeheader(); w.writerows(R)
    return len(R)


def main():
    shutil.rmtree(D, ignore_errors=True); D.mkdir()
    for n in (('checked.md', 'range.png', 'ranges.json', 'first_round.csv', 'demanding.csv', 'everyday_same_tasks.csv') if DEM else ('checked.md', 'range.png', 'ranges.json', 'changes.json', 'all_tasks.csv', 'with_message.csv', 'files_alone.csv')): shutil.copyfile(H / n, D / n)
    s = (H / ('demanding.md' if DEM else 'everyday.md')).read_text(); s = re.sub(r'\nThe paid judges cost \$\d+\.\n', '', s, count=1); (D / 'results.md').write_text(s); s = (H / 'plan.md').read_text(); said = 'Later changes are added at the end with their time.'
    if DEM:
        a = s.index('## Money'); b = s.index('## What changed afterwards'); s = s[:a] + s[b:]; s = re.sub(r'- 07:13 UTC\. [^\n]*\n', '', s, count=1)      # only what is about the budget goes
        s = cut(s, said, said + ' This copy leaves out the section on the budget and one later note about it, and names the owner of the project by role. Everything else is as it was written.')
    (D / 'plan.md').write_text(s)
    A, B = reports(); n = {f: table(f, R) for f, R in (('reports.csv', A), ('neutral_mistakes.csv', B))}
    V = list(csv.DictReader(open(H / 'votes.csv', encoding='utf-8'))); drop = {'cost_usd', 'seconds', 'served_by', 'question', 'run', 'piece', 'work_names_an_ai', 'note_visible', 'shown_as', 'prefers', 'strength_of_preference', 'accepts_work', 'accepts_professional', 'knows_the_work', 'set'}; n['votes.csv'] = table('votes.csv', [{k: v for k, v in r.items() if k not in drop} for r in V])
    text = f"""# Demanding tasks, judged by AI models from other companies

The work in this repository was graded by copies of the model that did it. This folder holds a second opinion on the demanding tasks, made on 12 December 2026 with judges from other companies. Start with [results.md](results.md).

- [results.md](results.md): what came out, with [a picture](range.png) of the range for "no human effort needed", from strict to lenient graders.
- [plan.md](plan.md): the plan, written before the first answer of an outside judge, and what changed afterwards.
- [checked.md](checked.md): 25 of the neutral judge's mistakes beside what the files say.
- `first_round.csv`: one row for each of the first 835 demanding tasks in the run's order, one for nearly every job. Two outside judges were asked about 199 of them. Elsewhere a mistake that matters was confirmed, so a person has to do something whatever a judge says.
- `demanding.csv` and `everyday_same_tasks.csv`: one row for each of the 99 tasks drawn at random, in their demanding and in their everyday version, with what each kind of grader says.
- `reports.csv`: every report of a mistake in the {len({r['task'] for r in A})} tasks that went to a neutral judge ({len(A):,} reports by our inspectors and by two outside judges), with the neutral judge's ruling and our own checker's.
- `neutral_mistakes.csv`: the mistakes that the neutral judge lists for these tasks ({len(B):,}).
- `votes.csv`: every answer about these tasks, one row each, by the outside judges and by our own.
- `ranges.json`: all numbers of results.md with their intervals.

All graders are AI models. Nobody has checked their answers by hand, except for the 25 mistakes in checked.md, and that reader runs on the same model as our own graders.
"""
    if not DEM: text = f"""# Everyday tasks, judged by AI models from other companies with the AI's message at hand

The work in this repository was graded by copies of the model that did it. On 11 December 2026 judges from other companies gave a second opinion on 837 everyday tasks, one for nearly every job, from the files alone. Since then our graders also see the message that came back with the files, and they graded all everyday work again. So the outside judges were asked again on 12 and 13 December 2026, now with the message. This folder holds these second answers beside the first ones. Start with [results.md](results.md).

- [results.md](results.md): what came out, with [a picture](range.png) of the range for "no human effort needed", from strict to lenient graders.
- [plan.md](plan.md): the plan, written before the first of these answers, and what changed afterwards.
- [checked.md](checked.md): the mistakes by which the neutral judge fails tasks that our own graders pass, beside what the files say.
- `all_tasks.csv`: one row for each of the {len(list(csv.DictReader(open(D / 'all_tasks.csv', encoding='utf-8'))))} everyday tasks. Two outside judges were asked about those in which no mistake that matters was confirmed, and about all tasks of the small sample. Elsewhere a mistake that matters was confirmed, so a person has to do something whatever a judge says.
- `with_message.csv` and `files_alone.csv`: one row for each of the 99 tasks drawn at random, with what each kind of grader says with the message, and what it had said from the files alone.
- `reports.csv`: every report of a mistake in the {len({r['task'] for r in A})} tasks that went to a neutral judge ({len(A):,} reports by our inspectors and by two outside judges), with the neutral judge's ruling and our own checker's.
- `neutral_mistakes.csv`: the mistakes that the neutral judge lists for these tasks ({len(B):,}).
- `votes.csv`: every answer about these tasks, one row each, by the outside judges and by our own.
- `ranges.json` and `changes.json`: all numbers of results.md with their intervals.

All graders are AI models. Nobody has checked their answers by hand, except for the mistakes in checked.md, and that reader runs on the same model as our own graders.
"""
    (D / 'README.md').write_text(text)
    bad = {f.name: sorted({m.group(0) for m in BAD.finditer(f.read_text(encoding='utf-8'))}) for f in D.iterdir() if f.suffix != '.png'}; bad = {k: v for k, v in bad.items() if v}; assert not bad, bad
    print('written:', D, n)


if __name__ == '__main__': main()
