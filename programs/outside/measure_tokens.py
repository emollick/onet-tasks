"""Average tokens of one judging step, for the cost estimate. Writes tokens.json beside this file.
usage: measure_tokens.py <votes folder of one judge>
quick: that judge's steps through this program. thorough: the project's own graders (claude-opus-5-6), from the usage logs of its machines."""
import collections, json, pathlib, re, sys
V = pathlib.Path(sys.argv[1]); L = pathlib.Path('/mnt/shared/logs'); Q, T = (collections.defaultdict(lambda: collections.defaultdict(list)) for _ in 'ab')
for f in V.rglob('*.json'):
    m = json.loads(f.read_text()).get('made') if f.name[0] != '.' else None
    if m: Q[f.relative_to(V).parts[0]][f.name[0]].append(dict(new=m['p'] - m['c'], cached=m['c'], out=m['o'], turns=m['turns']))
for f in [*L.glob('run2/*/ledger.jsonl'), *L.glob('run1-vm-*.jsonl')]:
    for l in f.open():
        try: x = json.loads(l)
        except ValueError: continue
        k = x.get('tag', '').split(':'); s = 'everyday' if 'run2' in f.parts else 'gdp'
        if x.get('ok') and x.get('model') == 'claude-opus-5-6' and re.fullmatch(r'i[12]?|c|ref|j[123]', k[0]): T[s][dict(r='c').get(k[0][0], k[0][0])].append(dict(new=x['cw'] + x['inp'], cached=x['cr'], out=x['out'], turns=x['turns']))
mean = lambda R: dict({a: round(sum(x[a] for x in R) / len(R)) for a in ('new', 'cached', 'out', 'turns')}, n=len(R))
q, t = ({s: {k: mean(R) for k, R in d.items()} for s, d in S.items()} for S in (Q, T))
t['gdp']['j'] = t['gdp'].get('j') or t['everyday']['j']      # the last step has no usage log of its own for GDPval
t['gdp']['v'] = dict({a: round(q['gdp']['v'][a] * t['gdp']['i'][a] / q['gdp']['i'][a]) for a in ('new', 'cached', 'out')}, n=0)      # not logged; scaled like an inspection
out = dict(quick=q, thorough=t); (pathlib.Path(__file__).parent / 'tokens.json').write_text(json.dumps(out, indent=1)); print(json.dumps(out))
