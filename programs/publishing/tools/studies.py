"""Find assignments with studies laid out like published ones, so that they can get a note and a stamp in notes.json. usage: studies.py   (reads the pages *-as-text.md of the repository)"""
import pathlib,re,collections
R=pathlib.Path('/home/study/onet-tasks'); out=collections.defaultdict(list)
for side in ('inputs','output'):
    for p in [*R.glob(f'jobs/*/*/*/{side}-as-text.md'), *R.glob(f'repeats/new-assignment/*/{side}-as-text.md')]:
        t=p.read_text(errors='replace')
        for part in re.split(r'\n## ',t)[1:]:
            name=part.split('\n',1)[0].replace('\\',''); low=part.lower()
            s=dict(abstract=bool(re.search(r'(?m)^[^a-z\n]{0,12}abstract\b',low)), received=bool(re.search(r'received:? .{0,40}(accepted|revised)',low)), doi=bool(re.search(r'10\.\d{4,5}/',low)), vol=bool(re.search(r'\bvol(ume|\.)? ?\d+[,. (]+(no|issue|number|\d)|\b\d{1,3} ?\(\d{1,2}\)[,:] ?\d+|\b\d{1,2} ?\((19|20)\d\d\) ?\d+',low)), refs=bool(re.search(r'(?m)^[^a-z\n]{0,12}(references|literature cited|works cited)\b',low)), stats=bool(re.search(r'95 ?% ?ci|\bp ?[<=≤] ?0?\.\d|confidence interval|standard deviation|n ?= ?\d{2,}',low)), secs=len(re.findall(r'(?m)^[^a-z\n]{0,14}(introduction|background|methods?|materials and methods|results|discussion|conclusions?)\W*$',low))>=3, layout=bool(re.search(r'original (research|article)|research (paper|article)|systematic review|brief report|case report|short communication',low)))
            n=sum(s.values())
            if n>=3 and (s['abstract'] or s['received'] or (s['doi'] and s['secs']) or (s['layout'] and s['secs'])): out[p.parent.name].append((side,n,name[:80],'+'.join(k for k,v in s.items() if v)))
for k in sorted(out,key=lambda k:-max(x[1] for x in out[k])):
    print(k)
    for x in out[k]: print('    ',*x)
print(len(out))
