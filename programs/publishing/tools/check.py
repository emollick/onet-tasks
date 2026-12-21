"""Check the repository before it is uploaded: links, sizes, names. usage: check.py <repository>"""
import collections, json, os, pathlib, re, sys, urllib.parse
R = pathlib.Path(sys.argv[1]).resolve(); bad = collections.defaultdict(list); n = collections.Counter(); size = 0; W = collections.Counter(); ext = collections.Counter()
FILES = [pathlib.Path(d) / f for d, ds, fs in os.walk(R) if '/.git' not in d + '/' and '/.building' not in d for f in fs]; HAVE = {str(p) for p in FILES} | {str(q) for p in FILES for q in p.parents if str(q).startswith(str(R))}
for p in FILES:
    rel = str(p.relative_to(R)); b = p.stat().st_size; size += b; n['files'] += 1; W[str(p.parent)] += 1; ext[p.suffix.lower()] += b
    if len(rel) > 225: bad['path longer than 225'].append((len(rel), rel))
    if b > 50e6: bad['over 50 MB'].append((b, rel))
    elif b > 20e6: bad['over 20 MB (allowed)'].append((b, rel))
    if b == 0: bad['empty file'].append(rel)
    if p.suffix == '.md' and ('/inputs/' not in rel and '/output/' not in rel and '/hurried/' not in rel and '/sabotaged/' not in rel):
        if b > 500_000: bad['Markdown over 500 KB'].append((b, rel))
        t = p.read_text(errors='replace'); n['pages'] += 1
        if p.name in ('request.md', 'covering-note.md'): continue
        t2 = re.sub(r'(?ms)^(`{3,}|~{3,}).*?^\1`*\s*$', '', re.sub(r'(?m)^> ?.*$', '', t)); t2 = re.sub(r'`[^`\n]*`', '', t2)
        if p.name in ('inputs-as-text.md', 'output-as-text.md'): L = re.findall(r'^\[Open the file\]\(([^)\s]+)\)', t2, re.M) + re.findall(r'^\[Back to the assignment\]\(([^)\s]+)\)', t2, re.M)
        else: L = re.findall(r'\]\(([^)\s]+)\)', t2) + re.findall(r'(?:href|src)="([^"]+)"', t2)
        for u in L:
            if re.match(r'(https?:|mailto:|#)', u): continue
            n['links'] += 1; q = os.path.normpath(p.parent / urllib.parse.unquote(u.split('#')[0]))
            if q not in HAVE: bad['broken link'].append((rel, u))
for d, k in W.items():
    if k > 900: bad['folder with over 900 files'].append((k, d))
kids = collections.Counter(os.path.dirname(x) for x in HAVE)
for d, k in kids.items():
    if k > 950: bad['folder with over 950 entries'].append((k, d))
print(dict(n), f'{size / 1e6:,.0f} MB'); print('by type', [(e, f'{b / 1e6:.0f} MB') for e, b in ext.most_common(14)])
for k, v in bad.items(): print('-', k, len(v)); [print('    ', x) for x in sorted(v, key=str)[:6]]
