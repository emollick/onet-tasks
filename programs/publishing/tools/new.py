"""What nobody has looked at yet: new findings of the reading agents and new hits of scan.py. usage: new.py <flags.jsonl> <scan.jsonl> [--ok]    --ok: everything shown has been looked at; remember it."""
import collections, json, pathlib, re, sys
W = pathlib.Path(__file__).resolve().parent.parent; F, S = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); ok = '--ok' in sys.argv
def lines(p): return [json.loads(l) for l in p.open()] if p.exists() else []
fk = lambda x: (x['id'], x['level'], x['kind'], x['file'], x['quote']); sk = lambda x: (x['k'], re.sub(r'^.*?/(jobs|repeats|grader-tests|data|prompts)/', r'\1/', x['f']), x.get('where', ''), x['hit'])
QUIET = {'study', 'ai', 'license', 'model?'}   # words that are common in honest text; looked at by count only
seen = {fk(x) for x in lines(W / 'flags_seen.jsonl')}; known = {tuple(x) for x in lines(W / 'scan_seen.jsonl')}
f = [x for x in lines(F) if fk(x) not in seen]; s = [x for x in lines(S) if sk(x) not in known]; q = collections.Counter(x['k'] for x in s if x['k'] in QUIET); work = [x for x in s if x['k'] == 'path' and re.search(r'/work/(output|inputs|input)\b', x['hit']) and not re.search(r'/home/|/root/|/mnt/|/sessions/|onetmap|onetcode', x['hit'])]   # covering notes that name the agent's own folder: known, harmless, left as they are
named = [x for x in s if x['k'] == 'path' and re.search(r'/mnt/shared\b|/home/study\b|/tmp/scratch\b', x['hit']) and not re.search(r'/home/(?:user|claude)\b|/mnt/(?!shared\b)|/sessions/', x['hit'])]   # the names that our own folders have in the published programs
ids = {id(x) for x in work + named}; s = [x for x in s if x['k'] not in QUIET and id(x) not in ids]
print(f'NEW FINDINGS OF THE READERS: {len(f)}', dict(collections.Counter((x['severity'], x['kind']) for x in f)))
for x in f:
    if x['severity'] != 'minor' or x['kind'] not in ('official',): print(f"  {x['severity']:5} {x['kind']:12} {x['level'][0]}{x['id']} {x['file']}: {x['quote'][:140]!r} | {x['why'][:260]}")
print(f'NEW HITS OF THE SEARCH: {len(s)}', dict(collections.Counter(x['k'] for x in s)), 'common words:', dict(q), 'notes that name /work/output:', len(work), 'our folders under their new names:', len(named))
by = collections.defaultdict(list)
for x in s: by[x['k'], sk(x)[1].split('/')[3] if sk(x)[1].count('/') > 3 else sk(x)[1]].append(x)
for (k, d), L in sorted(by.items(), key=lambda a: (a[0][0] in ('path', 'mail', 'ssn'), a[0])): print(f"  {k:7} {d[:70]} ({len(L)}) {L[0].get('where', '')[-50:]}: {re.sub(chr(92) + 's+', ' ', L[0]['hit'])[:170]!r}")
if ok:
    (W / 'flags_seen.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in lines(F))); (W / 'scan_seen.jsonl').write_text(''.join(json.dumps(sk(x), ensure_ascii=False) + '\n' for x in lines(S))); print('remembered')
