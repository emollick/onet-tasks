"""Three judges decide how much each confirmed fault matters and how long it would take to put right.
usage: panel.py <records dir> [--variants real,realb,weak,doctored] [--conc n] [--only id,id] [--files <shared run> ]
Reads <records>/<id>/g_<variant>.json (the referee's confirmed faults and the inspectors' reports behind them), writes p_<variant>.json (the votes).
The judges see neither the inspectors' nor the referee's view of how serious a fault is. --files: one judge gets the whole folder as well, to test whether that changes its mind."""
import asyncio, json, sys, pathlib, argparse, os, statistics as st, subprocess, tempfile, shutil
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W))
JUDGES = ('claude-opus-5-5', 'claude-sonnet-5-5', 'claude-opus-5-6'); SEV = ['fatal', 'serious', 'minor', 'trivial']
BANDS = [(30, 5), (60, 4), (120, 3), (240, 2)]
def band(minutes, fatal=False):
    return 1 if fatal else next((b for m, b in BANDS if minutes < m), 1)
def tidy(m): return int(round(m / 5) * 5) if m < 60 else int(round(m / 15) * 15) if m < 240 else int(round(m / 30) * 30)
def portion(x):
    """a share in words: about a third"""
    return next(n for v, n in ((.15, 'a tenth'), (.22, 'a fifth'), (.29, 'a quarter'), (.42, 'a third'), (.58, 'half'), (.71, 'two thirds'), (.9, 'four fifths'), (9, 'all')) if x <= v)
def final(p):
    """The panel's decision: for each fault the middle vote on seriousness and on minutes; the time to put right everything serious; the band."""
    V = [p['votes'][m] for m in JUDGES if m in p['votes']]; n = len(V[0]['faults']); sev = []; mins = []
    for k in range(n):
        s = sorted(SEV.index(v['faults'][k]['severity']) for v in V); sev.append(s[len(s) // 2]); mins.append(st.median(v['faults'][k]['minutes'] for v in V))
    total = st.median(v['total'] for v in V); must = [m for s, m in zip(sev, mins) if s < 2]; add = sum(must); t = min(total, add) if must else 0
    return dict(sev=sev, mins=[round(m) for m in mins], total=total, add=add, t=tidy(t), band=band(tidy(t), 0 in sev), serious=len(must), verdict=V[0]['verdict'])

def attach(d, r, v='real'):
    """Add the panel's decision to a task's record; None if the three votes are not in yet."""
    f = pathlib.Path(d) / f'p_{v}.json'
    if not f.exists(): return None
    p = json.loads(f.read_text())
    if len(p['votes']) < len(JUDGES) or len(p['votes'][JUDGES[0]]['faults']) != len(r['fw']): return None
    z = final(p); r.update(sev=z['sev'], min=[tidy(m) if m else 0 for m in z['mins']], fix=z['t'], band=z['band'], must=z['serious'], core=int(0 in z['sev']), verdict=z['verdict'], votes=[tidy(p['votes'][m]['total']) for m in JUDGES]); return r


SYSTEM = """You decide what it would take to make a finished piece of professional work fit to use. You have run teams in many trades and have signed off thousands of pieces of work by other people. You know that no work is perfect and that deadlines are real. You also know what it costs when work goes out that misleads someone, breaks a rule or has to be taken back."""
SCHEMA = {"type": "object", "properties": {
    "faults": {"type": "array", "description": "One for each of F1 to the last, in order", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "why": {"type": "string", "description": "Under 25 words"}, "severity": {"type": "string", "enum": SEV}, "minutes": {"type": "integer"}}, "required": ["n", "why", "severity", "minutes"], "additionalProperties": False}},
    "total": {"type": "integer"}, "verdict": {"type": "string"}}, "required": ["faults", "total", "verdict"], "additionalProperties": False}
def prompt(occ, rec, g, folder=False):
    import inspect_prompts as Q
    up = [(k + 1, x) for k, x in enumerate(g['alleged']) if x['ruling'] in ('fatal', 'serious', 'minor')]
    return f"""# The job
{occ['title']}. {occ['desc']}

# The request
{rec['brief']}

# What was handed in
{rec['deliv']}
Files: {', '.join(f['n'] for f in rec['files'])}
{'The current directory holds brief.md, inputs/ (what came with the request) and submission/ (what was handed in). Open what you need to see how much each fault matters.' if folder else ''}
# What is wrong with it
A referee checked each of these against the files and confirmed it.
""" + '\n'.join(f"F{k + 1}. {f['what']}" for k, f in enumerate(g['faults'])) + """

# The inspection reports behind that list
Only the points that were upheld, with what the referee found when checking.
""" + '\n'.join(f"- Where: {x['where']}\n  What: {x['what']}\n  Evidence: {x['evidence']}\n  Effect: {x['effect']}\n  Found: {x['why']}" for _, x in up) + f"""

# What to decide
1. For each of F1 to F{len(g['faults'])}, how serious it is. Judge each on its own, by what it would mean for the person who made this request and for the people who rely on the work.
{Q.SEVERITY}
- trivial: not worth anyone's time.
2. For each, the minutes that someone who knows this job would need to put it right, with the files open and the fault pointed out to them. Count every place that has to change because of it.
3. total: the minutes that person would need, in one sitting, to put right everything you called serious or fatal. Count shared work once. Give 0 if nothing is.
4. verdict: one plain sentence, under 30 words, that tells a reader from outside the trade what the work gets right and what has to be put right before it can be used. If nothing has to be, say so. Do not use the words serious, minor, fatal or fault."""


async def main():
    ap = argparse.ArgumentParser(); ap.add_argument('rec'); ap.add_argument('--variants', default='real'); ap.add_argument('--conc', type=int, default=14); ap.add_argument('--only', default=''); ap.add_argument('--files', default=''); ap.add_argument('--models', default=','.join(JUDGES)); A = ap.parse_args()
    os.environ.setdefault('ONET_ROOT', '/home/study/panel'); import common
    D = json.load(open(W / 'onet.json')); T = {t['id']: t for t in D['tasks']}; R = pathlib.Path(A.rec); sem = asyncio.Semaphore(A.conc); jobs = []; bad = []
    for d in sorted(R.iterdir()):
        if not (d / 'rec.json').exists() or (A.only and d.name not in A.only.split(',')): continue
        rec = json.loads((d / 'rec.json').read_text())
        for v in A.variants.split(','):
            f = d / f'g_{v}.json'; o = d / (f'p_{v}.json' if not A.files else f'pf_{v}.json')
            if not f.exists(): continue
            g = json.loads(f.read_text()); p = json.loads(o.read_text()) if o.exists() else dict(votes={})
            if p.get('n') != len(g['faults']) or p.get('key') != hash_(g): p = dict(votes={}, n=len(g['faults']), key=hash_(g))
            if not g['faults']: p['votes'] = {m: dict(faults=[], total=0, verdict='Nothing has to be put right before it can be used.') for m in JUDGES}; o.write_text(json.dumps(p)); continue
            jobs += [(d, v, rec, g, p, o, m) for m in A.models.split(',') if m not in p['votes']]
    async def one(d, v, rec, g, p, o, m):
        occ = D['occ'][T[int(d.name)]['occ']]; box = None
        if A.files:
            box = pathlib.Path(tempfile.mkdtemp(dir='/home/study/panel')); i = d.name; subprocess.run(['tar', '-I', 'zstd -d', '-xf', f'{A.files}/t/{i}.tar.zst', '-C', str(box)]); w = box / 'w'; w.mkdir(); shutil.move(box / i / 'a/assignment/brief.md', w / 'brief.md'); shutil.move(box / i / 'a/assignment/inputs', w / 'inputs'); shutil.move(box / i / v / 'sub', w / 'submission'); shutil.rmtree(box / i)
        async with sem:
            for k in range(3):
                r = await common.run_agent(prompt(occ, rec, g, bool(box)), system=SYSTEM, model=m, effort='high', tools='Bash,Read,Glob,Grep' if box else '', box=box / 'w' if box else None, schema=SCHEMA, timeout=1500, tag=f'panel:{m}:{v}:{d.name}', meta={'stage': 'panel' + ('f' if box else ''), 'task': int(d.name), 'variant': v}, retries=3)
                s = r and r['ok'] and r['structured']
                if s and [x['n'] for x in s['faults']] == list(range(1, len(g['faults']) + 1)): p['votes'][m] = s; o.write_text(json.dumps(p, ensure_ascii=False)); break
            else: bad.append((d.name, v, m))
        if box: shutil.rmtree(box, ignore_errors=True)
    pathlib.Path('/home/study/panel').mkdir(exist_ok=True); await asyncio.gather(*(one(*j) for j in jobs)); print(len(jobs), 'votes asked for,', len(bad), 'missing', bad[:6], flush=True)


def hash_(g):
    import hashlib; return hashlib.sha1(json.dumps([f['what'] for f in g['faults']]).encode()).hexdigest()[:10]


if __name__ == '__main__': asyncio.run(main())
