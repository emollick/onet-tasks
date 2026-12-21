"""Assignments that were given to the agents but have no result: what is said about them, and a page for those whose assignment can be shown. Their files are in <working folder>/failed, laid out like the finished ones, and what is said is in no_result.json."""
import json, pathlib, shutil
import build as B, names as N
from build import T, D, FAM, inline, cell, quote, put, up, mins
NONE = {k: {a: b.format(CAP=N.CAP, THE=N.THE) if isinstance(b, str) else b for a, b in v.items()} for k, v in json.loads((B.HERE / 'no_result.json').read_text()).items()}


def of(i): return [(l, NONE[f'{l}{i}']) for l in 'eh' if f'{l}{i}' in NONE]
def task(W, k): return B.Task(W / 'failed', k[0], int(k[1:]))
def folders(W): return {k: str(task(W, k).folder) for k, v in NONE.items() if v.get('page')}


def line(W, i, l, x, where=''):
    """one line for a job's page"""
    return f'- {inline(T[i]["text"])} (O*NET task {i}, {N.LEVEL[l]}): **{x["label"]}.** {x["why"]}' + (f' [The assignment and what happened]({where}{B.url(task(W, f"{l}{i}").folder.name)}/)' if x.get('page') else '')


def build(W, R, k):
    t = task(W, k); x = NONE[k]; src = t.d / 'a/assignment/inputs'; out = R / t.folder; marks = B.marked(t); pr = t.prompts(); n = sum(a for a, _, _ in x['tries'])
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); B.copy_files(t.inputs, src, out, 'inputs', marks)
    L = [f'# {inline(t.title)}', f'[All jobs]({up(3)}README.md) › [{FAM[t.fam]}]({up(2)}README.md) › [{t.occ["title"]}]({up(1)}README.md) › {t.level} assignment for O*NET task {t.i}', f'> **O*NET task:** {inline(t.t["text"])}',
         f'> [!IMPORTANT]\n> **Everything in this folder is simulated.** An AI invented the employer, the people and the records, and no person has checked them.',
         f'| What was asked | {cell(t.card["summary"])} |\n|:---|:---|\n| Employer (invented) | {cell(t.card["employer"])} |\n| To hand over | {cell(t.card["deliverable"])} |\n| Result | **{x["label"]}.** {cell(x["why"])} |',
         '## What happened', '| Try | Minutes | It ended because of | What is known of it |\n|---:|---:|:---|:---|\n' + '\n'.join(f'| {j} | {a} | {cell(b)} | {cell(c)} |' for j, (a, b, c) in enumerate(x['tries'], 1)), x['left'], 'There was nothing to grade.',
         '## The request', quote(t.brief), 'Files that came with it ([all of them as text](inputs-as-text.md)):\n\n' + B.file_lines(t, t.inputs, src, 'inputs', marks),
         '## The author\'s own answers', B.details('Answers the author worked out beforehand', 'The AI that wrote the assignment worked these out before the work was begun. They can be wrong.\n\n' + '\n'.join(f'{j}. {inline(a)}' for j, a in enumerate(t.card['answers'], 1))),
         '## More', '- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that tried to do it.\n- [record.json](record.json): everything above as data.\n- [request.md](request.md): the request as it was written.']
    put(out / 'request.md', t.brief, True); put(out / 'README.md', '\n\n'.join(L) + '\n'); put(out / 'inputs-as-text.md', B.text_page('The files that came with the request, as text', 'README.md', t.inputs, src, 'inputs'))
    put(out / 'prompts.md', B.prompts_page(t, pr).replace('Two agents made what is in this folder, and each of them saw', 'Two agents worked on this assignment, and each of them saw'))
    put(out / 'record.json', json.dumps(dict(onet_task_id=t.i, level=t.level, job=dict(code=t.t['occ'], title=t.occ['title'], family=FAM[t.fam]), onet_task=t.t['text'], simulated=True, assignment={**{a: t.card[a] for a in ('title', 'summary', 'employer', 'deliverable')}, 'author_estimate_hours': t.card['expert_hours'], 'answers': t.card['answers']},
        result=None, why_no_result=x['why'], tries=[dict(minutes=a, ended_because_of=b, known=c) for a, b, c in x['tries']], minutes_in_all=n, prompts=pr, files_as_used=B.listed(t.inputs, src, 'inputs', marks)), ensure_ascii=False, indent=1) + '\n')
