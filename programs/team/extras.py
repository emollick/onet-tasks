"""Makes the three small stages that the paper asked for (2026-12-12, 16:26Z). They come after the two large ones. usage: extras.py [--base /mnt/shared/factory] [--machines m2,m3,...]
  gdpval   the new model's 93 pieces for GDPval's requests, two rounds: the only place where professionals' work stands under the same graders. The requests' own files have no license, so they are loaded from where they are published and are in no archive of ours
  second   the second attempts at 150 everyday tasks (paper/repeats/again), one round: does the factory make results steadier? Most of them were graded without the AI's message, so they are graded anew here
  look     one more look by the AI itself, without reviewers, on 400 demanding tasks drawn at random: do reviewers add something to that?"""
import argparse, json, os, pathlib, random, shutil, subprocess, sys, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--machines', default=''); ap.add_argument('--only', default='gdpval,second,look'); ap.add_argument('--ids', default='', help='only these pieces, for a test'); B = ap.parse_args(); sys.argv = ['orders.py', '--dry', '--base', B.base] + (['--machines', B.machines] if B.machines else [])
from orders import F, S, load, put, shares, ms, order, no, state
DO = B.only.split(','); IDS = [int(x) for x in B.ids.split(',')] if B.ids else None


def stage(n, L, settings):
    d = S / n; d.mkdir(parents=True, exist_ok=True); L = [i for i in L if IDS is None or i in IDS]; old = load(d / 'plan.json') if (d / 'plan.json').exists() else {}; R = shares(len(L), ms)
    put(d / 'settings.json', settings); put(d / 'order.json', L); put(d / 'plan.json', {m: {**old.get(m, {'conc': 0}), 'ranges': R[m]} for m in ms}); print(n, len(L), 'pieces', settings)


if 'gdpval' in DO:
    G = {r['id']: r for r in load(F / 'code/gdpval.json')}; D = load(F / 'code/onet.json'); code = {o['title']: c for c, o in D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'; out = S / 'gdpval/in'; out.mkdir(parents=True, exist_ok=True); L = []; NAMES = ('i1', 'i2', 'c', 'j1', 'j2', 'j3', 't1', 't2', 't3')
    for q in sorted((F / 'gdp/r').glob('*/real/sub.tar.zst')):
        i = int(q.parts[-3]); g = G.get(i) or G[str(i)]; grades = next((x for x in (F / 'regrade/gdp' / str(i) / 'real', F / 'paper/gdp_note' / str(i) / 'real') if all((x / f'{n}.json').exists() for n in NAMES)), None); run = load(q.parent / 'run.json')
        if IDS and i not in IDS: continue
        if not grades or set(run['models']) != {'claude-opus-5-6'}: print('left out', i, grades, run['models']); continue
        L.append(i)
        if (out / f'{i}.tar.zst').exists(): continue
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t) / str(i); (d / 'a/assignment/inputs').mkdir(parents=True); (d / 'a/key').mkdir(); (d / 'a/hours').mkdir(); (d / 'real/g3').mkdir(parents=True); (d / 'site').mkdir()
            (d / 'a/assignment/brief.md').write_text(g['prompt']); (d / 'a/fetch.json').write_text(json.dumps(g['ref'])); k = load(q.parents[1] / 'a/key/guide.json'); k['answers'] = k['answers'] if isinstance(k['answers'], list) else [k['answers']]; (d / 'a/key/card.json').write_text(json.dumps(k, ensure_ascii=False))   # the checker gets the answers as gdp_again.py gave them
            for n, v in enumerate(load(F / 'time/hours' / f'{i}.json')['votes'][:3]): (d / f'a/hours/{n + 1}.json').write_text(json.dumps(v, ensure_ascii=False))
            for n in NAMES: shutil.copy(grades / f'{n}.json', d / 'real/g3' / f'{n}.json')
            (d / 'real/g3/clean').write_text('graded with the message that came back with the files (message.md)'); shutil.copy(q.parent / 'run.json', d / 'real/run.json'); subprocess.run(['tar', '-I', 'zstd -d', '-xf', q, '-C', d / 'real'], check=True); assert (d / 'real/sub/note.md').exists(), i
            (d / 'site/rec.json').write_text(json.dumps(dict(id=i, models=run['models'], msg=1))); (d / 'a/ok').write_text(''); (d / 'real/ok').write_text(''); part = out / f'.{i}.part'; subprocess.run(['tar', '-I', 'zstd -6', '-cf', part, '-C', t, str(i)], check=True); os.replace(part, out / f'{i}.tar.zst')
    put(S / 'gdpval/tasks.json', [dict(id=i, occ=code[(G.get(i) or G[str(i)])['occ']], text=(G.get(i) or G[str(i)])['prompt'][:200]) for i in L])
    stage('gdpval', L, {'level': 'everyday', 'versions': ['F1', 'F2'], 'from': [str(out.relative_to(F))], 'middle': 1, 'trace': True, 'site': False, 'fix': 'gdp', 'tasks': 'tasks.json'})
if 'second' in DO:
    there = {int(x.split('.')[0]) for x in os.listdir(F / 'paper/repeats/again/t') if x[0] != '.'}; L = [i for i in load(F / 'paper/repeats/repeat_order.json') if i in there]; print('second attempts there:', len(there)); stage('second', L, {'level': 'everyday', 'versions': ['F1'], 'from': ['paper/repeats/again/t'], 'fresh': True, 'trace': True, 'site': False})
if 'look' in DO:
    test = set(load(F / 'loop/demanding/order.json')[:100]); out = {int(x) for x in no['h']} | {int(x) for x in state.HOLD.get('h', [])} | test; L = IDS or random.Random('another look, 400 demanding tasks').sample(sorted(i for i in order if i not in out), 400); stage('look', L, {'level': 'demanding', 'versions': ['A'], 'from': ['run3/t'], 'trace': True, 'site': False})
