"""Take the paper's plan, log, programs and results into the repository's folder analysis/.
usage: analysis.py <folder that the paper's thread prepares> <repository>     (before pages.py, which links the folder from the front page)
The files are copied as they are, except that the results lose what the runs cost. Their README gets links, and the license of one data source is added. It stops if a file holds a name, a path of our machines, a link to a session, an address or a key."""
import json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
S, R = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(); O = R / 'analysis'
STOP = re.compile('|'.join([N.SECRET.split('-')[0], r'\b' + N.SECRET.split('-')[1] + r'\b', r'\bethan\b', 'the-account', r'/mnt/', r'/home/(?:user|claude)', r'/root/', r'/tmp/claude', r'session_0', r'\bcse_0', r'cmsg_', r'chan_0', r'claude\.ai/', r'\bsk-[a-z0-9]{6}', r'Bearer [A-Za-z0-9]{12}', r'[\w.+-]+@(?!example)[\w-]+\.(?:com|org|net|edu|ai)']).encode(), re.I)
ALLOW = [rb"(?i)Ethan's progress note is not marked", rb"(?i)Ethan's assessment, class and driving"]   # an invented client of demanding task 18484, whose own page in jobs/ carries the name as well
F = sorted(p for p in S.rglob('*') if p.is_file())
bad = []
for p in F:
    b = p.read_bytes(); ok = [m.span() for a in ALLOW for m in re.finditer(a, b)]
    for m in list(STOP.finditer(b))[:3]:
        if any(a <= m.start() and m.end() <= z for a, z in ok): continue
        bad.append((str(p.relative_to(S)), m.group(0).decode(errors='replace'), b[max(0, m.start() - 60):m.end() + 40].decode(errors='replace').replace('\n', ' ')))
if not (S / 'README.md').exists(): raise SystemExit('analysis: no README.md in ' + str(S))
if bad: print(*bad, sep='\n'); raise SystemExit(f'analysis: {len(bad)} things that must not be published, nothing copied')
if O.exists(): shutil.rmtree(O)
for p in F: q = O / p.relative_to(S); q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q)
for n, part, out in (('results.json', 'exploratory', ('cost', 'out_tokens')), ('outside.json', 'counts', ('cost', 'cost_total'))):   # what the runs cost and how many tokens they took stays out for now (asked for on December 12)
    q = O / 'results' / n; x = json.loads(q.read_text()); had = [k for k in out if x.get(part, {}).pop(k, None) is not None]; q.write_text(json.dumps(x, ensure_ascii=False, indent=1) + ('\n' if q.read_text().endswith('\n') else '')); print(f'analysis: {n}: left out {had}')
MONEY = re.compile(r'"([a-z_]*(?:cost|usd|price|token)[a-z_]*)"\s*:', re.I); left = sorted({(str(q.relative_to(O)), m.group(1)) for q in (O / 'results').rglob('*.json') for m in MONEY.finditer(q.read_text())}); print('analysis: fields about money or tokens that are still there:', left)
t = (S / 'README.md').read_text(); at = {'jobs/': '../jobs/README.md', 'data/': '../data/README.md', 'prompts/': '../prompts/README.md', 'repeats/': '../repeats/README.md', 'grader-tests/': '../grader-tests/README.md'}; names = {}
for p in F: names.setdefault(p.name, []).append(str(p.relative_to(S)))


def link(m):
    """`programs/` or `load.py` in backticks becomes a link if there is exactly one such thing"""
    x = m.group(1); u = at.get(x) or (x if (S / x).exists() else names[x][0] if len(names.get(x, [])) == 1 else None); return f'[`{x}`]({u})' if u else m.group(0)


t = re.sub(r'(?<!\[)`([\w./-]+)`', link, t)
t = re.sub(r'\A(# .+\n)', r'\1\n[Front page](../README.md)\n', t); L = O / 'comparison_data'
if L.is_dir(): shutil.copyfile(pathlib.Path(__file__).with_name('mit_gpts.txt'), L / 'LICENSE-GPTs-are-GPTs.txt'); t = t.replace('(MIT license)', '([MIT license](comparison_data/LICENSE-GPTs-are-GPTs.txt))')
if '2026-12-12, 05:35' not in (S / 'plan/additions.md').read_text():   # results made before the second half of the rule was decided; once the log has that entry, they are newer and this paragraph goes away by itself
    x = '[Front page](../README.md)\n'; assert t.count(x) == 1; t = t.replace(x, x + '\nThe results in this folder are those of December 11, 2026. Since December 12 an assignment counts as needing no human effort only if no mistake that matters was confirmed either (see [the tables](../data/README.md)). The results here do not ask for that yet, so their shares are higher than those on the front page. They will be replaced with the next version of the paper.\n')
(O / 'README.md').write_text(t); print(f'analysis: {len(F)} files, {sum(p.stat().st_size for p in F) / 1e6:.1f} MB')
