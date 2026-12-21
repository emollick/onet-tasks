"""How the 98 comparison tasks were chosen from GDPval's 220 public ones (run once, 2026-12-11 00:33Z; saved here for the record).
A task fits if (1) every file that came with it and every file the professional handed in is a format our tools can open, (2) the professional's deliverable is included, and (3) the request does not call for the internet, judged by the words below. Nothing else was used: nobody looked at the work first."""
import pandas as pd, re, json, random
d = pd.read_parquet('/home/study/gdp/gdpval.parquet'); OK = {'pdf', 'docx', 'xlsx', 'pptx', 'png', 'jpg', 'txt', 'md', 'yaml', 'ipynb', 'py'}
W = re.compile(r'https?://|www\.|\bonline\b|\binternet\b|\bwebsites?\b|\bresearch|google|\bsearch\b|\blook up\b|publicly available|current (market|price|rate)|latest', re.I)
rows = []
for k, r in d.iterrows():
    e = {p.rsplit('.', 1)[-1].lower() for p in list(r.deliverable_files) + list(r.reference_files)}; f = e <= OK and len(r.deliverable_files) > 0 and not W.search(r.prompt)
    rows.append(dict(id=900000 + k, task=r.task_id, occ=r.occupation, prompt=r.prompt, ref=list(r.reference_files), dl=list(r.deliverable_files), fit=bool(f)))
json.dump(rows, open('gdpval.json', 'w'), ensure_ascii=False)
# order of work: one random fitting task for each occupation first, then the others
R = random.Random(7); by = {}
for x in rows:
    if x['fit']: by.setdefault(x['occ'], []).append(x['id'])
first = [R.choice(v) for k, v in sorted(by.items())]; rest = [i for v in by.values() for i in v if i not in first]; R.shuffle(rest); json.dump(dict(first=first, rest=rest), open('/home/study/gdp/sample.json', 'w'))
