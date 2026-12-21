"""When every judge makes its own list of mistakes, do the lists name the same faults? For each task of the plan, the lists of two outside judges and of our own checkers are laid side by side without names, and our own model pairs up the entries (through the claude program, so this costs nothing at OpenRouter).
usage: OUR_MODEL=<model of our own judges> overlap.py [--plan onejob_scratch] [--conc 8] [--pooled]      writes overlap.jsonl (one line per task) and overlap.json (the shares) in /mnt/shared/outside
--pooled: instead of our checkers' own list, take the list that our checker made when it knew the reports of all inspections (pooled.py); writes overlap_pooled.jsonl and .json"""
import argparse, collections, concurrent.futures as cf, hashlib, json, os, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pieces as P, report as R
SYS = 'You compare lists of faults that three reviewers found in the same piece of office work. Two entries are the same fault if they point at the same error, gap or weak spot in the work, even if the wording, the detail or the seriousness differ. Entries about the same file or topic that point at different faults are not the same. Answer with one JSON object and nothing else.'
ASK = """The request that the work answers, shortened:
{brief}

List A:
{A}

List B:
{B}

List C:
{C}

For every entry of every list, say which entry of each other list is the same fault. Give its number, or 0 if there is none.
{{"A": [{{"n": 1, "B": 0, "C": 0}}, ...], "B": [{{"n": 1, "A": 0, "C": 0}}, ...], "C": [{{"n": 1, "A": 0, "B": 0}}, ...]}}"""
num = lambda L: '\n'.join(f'{k}. {x}' for k, x in enumerate(L, 1)) or '(empty)'


def call(prompt, effort):
    env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_USER_EMAIL', 'CLAUDE_EFFORT')}; model = os.environ.get('OUR_MODEL') or sys.exit('set OUR_MODEL to the model of our own judges')
    for k in range(3):
        r = subprocess.run(['claude', '-p', '--model', model, '--safe-mode', '--strict-mcp-config', '--no-session-persistence', '--output-format', 'json', '--tools', '', '--effort', effort, '--system-prompt', SYS], input=prompt, capture_output=True, text=True, env=env, cwd='/tmp', timeout=1500)
        try: return json.loads(re.search(r'\{.*\}', json.loads(r.stdout)['result'], re.S).group(0))
        except (ValueError, KeyError, AttributeError): pass
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--plan', default='onejob_scratch'); ap.add_argument('--conc', type=int, default=8); ap.add_argument('--effort', default='medium'); ap.add_argument('--pooled', action='store_true'); a = ap.parse_args(); name = 'overlap_pooled' if a.pooled else 'overlap'
    U = [u for u in json.loads((R.HOME / 'plans' / f'{a.plan}.json').read_text())['units'] if u['way'] == 'chain']; out = R.HOME / f'{name}.jsonl'; old = {x['piece']: x for x in map(json.loads, out.open())} if out.exists() else {}
    def lists(u):
        n = f"{u['set']}/{u['task']}/{u['variants'][0]}"; L = {j: R.look(R.HOME / 'votes' / j / n / 'chain/c.json') for j in u['judges'][:2]}; c = R.look(R.HOME / 'pooled' / n.rsplit('/', 1)[0] / 'c.json') if a.pooled else P.Piece(n).ours().get('c')
        return (n, {**{j: x['mistakes'] for j, x in L.items()}, 'ours': c['mistakes']}) if all(L.values()) and c else None
    W = [x for x in R.many(lists, U) if x]; print(len(W), 'tasks;', sum(n in old for n, _ in W), 'compared before', flush=True)
    def one(x):
        n, L = x
        if n in old: return old[n]
        who = sorted(L, key=lambda j: hashlib.sha256(f'{n} {j}'.encode()).hexdigest()); let = dict(zip('ABC', who))      # chance decides which list stands where
        if sum(bool(v) for v in L.values()) > 1:
            q = call(ASK.format(brief=(P.Piece(n).base / 'a/assignment/brief.md').read_text()[:1500], **{k: num([m['what'] for m in L[j]]) for k, j in let.items()}), a.effort)
            if not q or any(len(q.get(k, [])) != len(L[j]) for k, j in let.items()): print('no usable answer for', n, flush=True); return None
        else: q = {k: [{z: 0 for z in 'ABC' if z != k} for _ in L[j]] for k, j in let.items()}
        E = {}
        for k, j in let.items():
            E[j] = [dict(what=m['what'], matters=bool(m['matters']), same={let[z]: int(r.get(z) or 0) if 0 <= int(r.get(z) or 0) <= len(L[let[z]]) else 0 for z in 'ABC' if z != k}) for m, r in zip(L[j], q[k])]
        for j in E:      # a pair counts if either side names it
            for k, e in enumerate(E[j], 1):
                for z, v in e['same'].items():
                    if v and not E[z][v - 1]['same'][j]: E[z][v - 1]['same'][j] = k
        y = dict(piece=n, lists=E)
        with out.open('a') as f: f.write(json.dumps(y, ensure_ascii=False) + '\n')
        return y
    with cf.ThreadPoolExecutor(a.conc) as ex: Y = [y for y in ex.map(one, W) if y]
    # of the faults that one side says matter: does the other side have them, and does it say that they matter?
    S = collections.defaultdict(lambda: collections.Counter())
    for y in Y:
        E = y['lists']; O = [j for j in E if j != 'ours']
        for j in E:
            for e in E[j]:
                if not e['matters']: continue
                for z in ([*(w for w in O if w != j), 'ours'] if j != 'ours' else O):
                    v = e['same'][z]; s = 'also matters there' if v and E[z][v - 1]['matters'] else 'a slip there' if v else 'not found there'
                    for key in {(j if j == 'ours' else 'outside judges', 'ours' if z == 'ours' else 'outside judges'), (j, 'ours' if z == 'ours' else 'outside judges'), ('ours', z) if j == 'ours' else (j, z)}: S[key][s] += 1
                if j == 'ours': S['ours', 'at least one of the two'][('also matters there' if any(e['same'][z] and E[z][e['same'][z] - 1]['matters'] for z in O) else 'a slip there' if any(e['same'][z] for z in O) else 'not found there')] += 1
                else: S['outside judges' , 'anybody else']['found' if any(e['same'].values()) else 'not found there'] += 1
    o = dict(tasks=len(Y), shares={f'{a_} -> {b}': dict(mistakes=sum(c.values()), **{k: round(100 * v / sum(c.values()), 1) for k, v in c.items()}) for (a_, b), c in sorted(S.items())}); (R.HOME / f'{name}.json').write_text(json.dumps(o, indent=1)); print(json.dumps(o, indent=1))


if __name__ == '__main__': main()
