"""Take a second opinion that another thread prepares (judges from other companies) into the repository.
usage: opinion.py <folder that the other thread prepares> <repository> [folder in the repository]
The files are copied as they are; their README gets a link back to the front page, and names of files in backticks become links.
It stops if a file holds the model's internal name, a name of ours, a path of our machines, a link to a session, an address or a key,
or if a table column or a field of a JSON file is about what the runs cost or how many tokens they took (the author of the study, December 12: none of that is published yet).
Words like "cost" or "price" inside the tasks' own content are fine: they belong to the work that was graded."""
import csv, io, json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
S, R = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(); O = R / (sys.argv[3] if len(sys.argv) > 3 else 'second-opinion-demanding')
STOP = re.compile('|'.join([N.SECRET.split('-')[0], r'\b' + N.SECRET.split('-')[1] + r'\b', r'\bethan\b', 'the-account', r'/mnt/', r'/home/(?:user|claude)', r'/root/', r'/tmp/claude',
                            r'session_0', r'\bcse_0', r'cmsg_', r'chan_0', r'claude\.ai/', r'\bsk-[a-z0-9]{6}', r'Bearer [A-Za-z0-9]{12}', r'[\w.+-]+@(?!example)[\w-]+\.(?:com|org|net|edu|ai)']).encode(), re.I)
ALLOW = [rb'(?i)Ethan (?:to|should) confirm',   # an invented technician in the assignment of task 8391, whose own files are in jobs/ as well
         rb'(?i)(?:Rosemary and Ethan|section Ethan cared about|points Ethan asked for|asks Ethan to price|Ethan (?:hasn\'t|Lindqvist|Whitfield|Garza))',   # invented people of the assignments 6166, 7540 and 12022, who stand in jobs/ too
         rb'[\w.+-]+@(?:arthurkillfuels|raisinriver-express|harborpine-trucking|thumbastcarriers)\.com',   # invented firms in the freight assignments
         rb'/root/(?:hub-backup\.sh|incident|restore-)']   # paths in the invented recovery plan of one assignment, not ours
MONEY = re.compile(r'(?i)[a-z_]*(?:cost|usd|price|token)[a-z_]*')
F = sorted(p for p in S.rglob('*') if p.is_file())
if not (S / 'README.md').exists(): raise SystemExit('opinion: no README.md in ' + str(S))
bad = []
for p in F:
    b = p.read_bytes(); ok = [m.span() for a in ALLOW for m in re.finditer(a, b)]
    for m in list(STOP.finditer(b))[:3]:
        if any(a <= m.start() and m.end() <= z for a, z in ok): continue
        bad.append((str(p.relative_to(S)), m.group(0).decode(errors='replace'), b[max(0, m.start() - 60):m.end() + 40].decode(errors='replace').replace('\n', ' ')))
for p in F:   # columns of the tables and fields of the JSON files
    if p.suffix == '.csv':
        head = next(csv.reader(io.StringIO(p.read_text().split('\n', 1)[0])), [])
        bad += [(str(p.relative_to(S)), 'column ' + h, 'about money or tokens') for h in head if MONEY.fullmatch(h.strip())]
    if p.suffix == '.json':
        def keys(x):
            if isinstance(x, dict):
                for k, v in x.items(): yield k; yield from keys(v)
            elif isinstance(x, list):
                for v in x: yield from keys(v)
        bad += [(str(p.relative_to(S)), 'field ' + k, 'about money or tokens') for k in sorted(set(keys(json.loads(p.read_text())))) if MONEY.search(k)]
if bad: print(*bad, sep='\n'); raise SystemExit(f'opinion: {len(bad)} things that must not be published, nothing copied')
if O.exists(): shutil.rmtree(O)
for p in F: q = O / p.relative_to(S); q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q)
names = {}
for p in F: names.setdefault(p.name, []).append(str(p.relative_to(S)))
t = (S / 'README.md').read_text()
t = re.sub(r'(?<!\[)`([\w./-]+)`', lambda m: f'[`{m.group(1)}`]({names[m.group(1)][0]})' if len(names.get(m.group(1), [])) == 1 else m.group(0), t)
up = '../' * len(O.relative_to(R).parts)   # the front page, however deep the folder lies
t = re.sub(r'\A(# .+\n)', lambda m: m.group(1) + f'\n[Front page]({up}README.md)\n', t)
(O / 'README.md').write_text(t); print(f'opinion: {O.name}: {len(F)} files, {sum(p.stat().st_size for p in F) / 1e6:.1f} MB')
