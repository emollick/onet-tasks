"""reads every task's texts on the site and looks for things a reader would stumble over"""
import json, re, pathlib, collections, sys
from PIL import Image
V = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/study/v'); R = json.load(open(V / 'data/results.json')); size = {}
def sheet(n):
    if n not in size: size[n] = Image.open(V / 'img' / f'{n}.webp').size
    return size[n]
found = collections.defaultdict(list)
def FX(v): return [v] if isinstance(v, str) else [z for y in v for z in FX(y)] if isinstance(v, list) else []
def hit(kind, k, i, what): found[kind].append((k + i, str(what)[:230]))
for k in 'eh':
    F = {}
    for i, x in R[k].items():
        if x[3] not in F: F[x[3]] = json.load(open(V / f'data/{k}{x[3]}.json'))
        d = F[x[3]].get(i)
        if not d: hit('no text', k, i, x[3]); continue
        t = x[2]
        if not t or len(t) > 64 or t[-1] in '.,;:…' or t != t.strip() or t[0].islower(): hit('title', k, i, t)
        for f in ('sum', 'brief', 'note'):
            if not (d.get(f) or '').strip(): hit('empty ' + f, k, i, list(d))
        if x[4]:
            r = x[4]; W, H = sheet(r[4])
            if r[0] < 0 or r[1] < 0 or r[0] + r[2] > W or r[1] + r[3] > H: hit('thumb outside its sheet', k, i, (r, W, H))
        for f in d.get('files', []):
            if not f.get('n'): hit('file without a name', k, i, f)
            if not any(f.get(a) for a in ('pages', 'text', 'sheets', 'note', 'audio')): hit('file with nothing to show', k, i, f)
            for p in f.get('pages', []):
                W, H = sheet(p[4])
                if p[0] < 0 or p[1] < 0 or p[0] + p[2] > W or p[1] + p[3] > H or p[2] < 20 or p[3] < 20: hit('page outside its sheet', k, i, (p, W, H))
        if not d.get('files'): hit('no files', k, i, d.get('note', '')[:100])
        said = dict(mistake=[m[0] for m in d.get('mistakes', [])], dropped=[z for m in d.get('dropped', []) for z in m], right=[m[1] for m in d.get('right') or [] if m[1]], why=[v[1] for v in d.get('left', [])], todo=[y[0] for v in d.get('left', []) for y in v[2]], fix=FX(d.get('fix')), vote=[v[a] for v in d.get('votes', []) for a in ('strength', 'weakness', 'why')], verdict=[d.get('verdict') or ''], tests=d.get('tests', []), comp=d.get('comp', []), sum=[d.get('sum') or ''])
        for a, L in said.items():
            for s in L:
                if not isinstance(s, str): continue
                if '�' in s or re.search(r'[\x00-\x08\x0b-\x1f\x7f]', s): hit(a + ': odd characters', k, i, repr(s))
                if re.search(r'\breports? (no\. ?)?#?\d+|\b[RFM]\d{1,2}\b(?= (is|was|and|above|below))', s) and a not in ('tests', 'comp'): hit(a + ': numbers of reports', k, i, s)
                if re.search(r'\b(answer key|the key says|per the key|rubric|grader|judge panel|the checker|checker\b.*report|submission)\b', s, re.I) and a not in ('tests', 'comp'): hit(a + ': words of the graders', k, i, s)
                if re.search(r'\b(Claude|Anthropic|the-earlier-name|language model|as an AI\b)', s, re.I): hit(a + ': names an AI', k, i, s)
                if s and a in ('mistake', 'why', 'todo', 'verdict') and s.strip()[-1] not in '.!?)”"’\'%]}': hit(a + ': no end', k, i, s)
                if len(s.strip()) < 12 and a in ('mistake', 'why', 'todo', 'verdict'): hit(a + ': very short', k, i, s)
        for a in ('brief', 'note', 'sum'):
            s = d.get(a) or ''
            if '�' in s or re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', s): hit(a + ': odd characters', k, i, repr(s[max(0, (re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f�]', s).start() - 60)):][:160]))
            if re.search(r'\b(Claude|Anthropic|the-earlier-name|language model|as an AI\b|I am an AI|I\'m an AI)', s, re.I): m = re.search(r'\b(Claude|Anthropic|the-earlier-name|language model|as an AI\b|I am an AI|I\'m an AI)', s, re.I); hit(a + ': names an AI', k, i, s[max(0, m.start() - 90):m.start() + 120])
for a, L in sorted(found.items(), key=lambda q: -len(q[1])): print(f'\n{a}: {len(L)}'); [print('   ', *z) for z in L[:7]]
json.dump(found, open('/home/study/recount/lint.json', 'w'), ensure_ascii=False)
