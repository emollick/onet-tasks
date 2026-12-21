"""Site data that does not depend on results: the map cells, the jobs, the search index."""
import json, re, math, collections, pathlib
W=pathlib.Path(__file__).resolve().parent; R=pathlib.Path('/home/study/onetmap'); OUT=R/'site/data'
D=json.load(open(W/'onet.json')); F=json.load(open(R/'sort/final.json')); L=json.load(open(R/'map/layout.json')); T={t['id']:t for t in D['tasks']}
WG={}
for l in open(R/'wages.jsonl'):
    r=json.loads(l); WG[r['code']]=r
def num(s):
    return float(s.replace(',','')) if s else None
def wage(s):
    if not s: return None
    m=re.search(r'\$([\d,.]+)\+?\s*(?:or more\s*)?annual',s) or re.search(r'\$([\d,.]+)[^$]*annual',s)
    if m: return round(num(m.group(1)))
    m=re.search(r'\$([\d,.]+)\+?\s*(?:or more\s*)?hourly',s); return round(num(m.group(1))*2080) if m else None
def emp(s):
    m=re.search(r'([\d,]+)\s+employees',s or ''); return int(num(m.group(1))) if m else None
share=collections.Counter(c[:7] for c in D['occ'])
FAM={'11':('Management','Management'),'13':('Business and finance','Business and Financial Operations'),'15':('Computing and math','Computer and Mathematical'),'17':('Engineering','Architecture and Engineering'),'19':('Science','Life, Physical, and Social Science'),'21':('Community service','Community and Social Service'),'23':('Legal','Legal'),'25':('Education','Educational Instruction and Library'),'27':('Arts and media','Arts, Design, Entertainment, Sports, and Media'),'29':('Healthcare','Healthcare Practitioners and Technical'),'31':('Health support','Healthcare Support'),'33':('Protective service','Protective Service'),'35':('Food service','Food Preparation and Serving Related'),'37':('Cleaning and grounds','Building and Grounds Cleaning and Maintenance'),'39':('Personal care','Personal Care and Service'),'41':('Sales','Sales and Related'),'43':('Office support','Office and Administrative Support'),'45':('Farming','Farming, Fishing, and Forestry'),'47':('Construction','Construction and Extraction'),'49':('Repair','Installation, Maintenance, and Repair'),'51':('Production','Production'),'53':('Transport','Transportation and Material Moving')}
fams=L['fam']; jobs=[]
for c in L['jobs']:
    o=D['occ'][c]; w=WG.get(c,{}); n=collections.Counter(F[str(i)]['cls'] for i in o['tasks']); e=emp(w.get('emp'))
    jobs.append(dict(c=c,t=o['title'],f=fams.index(c[:2]),z=o['zone'],w=wage(w.get('wage')),e=e,s=share[c[:7]],n=[n['computer'],n['part'],n['not']]))
K={'computer':0,'part':1,'not':2}; MI={'none':0,'hands':1,'place':2,'people':3,'lead':4}
cells=sorted(L['cells'],key=lambda x:(x[2],K[F[str(x[3])]['cls']],x[3]))
out=dict(fam=[dict(c=f,s=FAM[f][0],l=FAM[f][1]) for f in fams],jobs=jobs,q=[c[0] for c in cells],r=[c[1] for c in cells],j=[c[2] for c in cells],id=[c[3] for c in cells],k=[K[F[str(c[3])]['cls']] for c in cells])
json.dump(out,open(OUT/'map.json','w'),separators=(',',':'))
json.dump(dict(titles=[D['occ'][c]['titles'] for c in L['jobs']],tasks={t['id']:t['text'] for t in D['tasks']},miss=[MI[F[str(c[3])]['missing']] for c in cells],prod={i:f['product'] for i,f in F.items() if f['cls']!='not'}),open(OUT/'search.json','w'),separators=(',',':'))
print('jobs',len(jobs),'no wage',sum(j['w'] is None for j in jobs),'no employment',sum(j['e'] is None for j in jobs),[ (j['t'],WG[j['c']].get('wage')) for j in jobs if j['w'] is None][:12])
tot=sum((j['e'] or 0)/max(1,sum(1 for k in jobs if k['c'][:7]==j['c'][:7])) for j in jobs); print('employment covered',round(tot/1e6,1),'M')
