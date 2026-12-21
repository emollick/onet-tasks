import json,glob,collections,re
W='/tmp/scratch/work/'
D=json.load(open(W+'onet.json')); R='/home/study/onetmap/'
def load(c): return {x['id']:x for f in glob.glob(R+f'sort/{c}/*.json') for x in json.load(open(f))}
A,B,C=load('A'),load('B'),load('C')
fin={}
for t in D['tasks']:
    i=t['id']; a,b=A[i],B[i]
    x=a if a['class']==b['class'] else C.get(i)
    if x is None: print('missing',i); continue
    fin[i]=dict(cls=x['class'],missing=x['missing'] if x['class']!='computer' else 'none',product=x['product'] or a['product'] or b['product'],agreed=a['class']==b['class'])
json.dump(fin,open(R+'sort/final.json','w'))
cnt=collections.Counter(v['cls'] for v in fin.values()); print('final',cnt,{k:round(v/len(fin),3) for k,v in cnt.items()})
cc=collections.Counter(C[i]['class'] for i in C); print('settled as',cc)
by=collections.defaultdict(collections.Counter)
for t in D['tasks']: by[t['occ']][fin[t['id']]['cls']]+=1
z=[c for c in by if by[c]['computer']==0]; zz=[c for c in by if by[c]['computer']+by[c]['part']==0]
print('jobs',len(by),'with >=1 computer task',len(by)-len(z),'; with neither computer nor part',len(zz),[D['occ'][c]['title'] for c in zz][:20])
full=[c for c in by if by[c]['computer']==sum(by[c].values())]; print('100% computer jobs',len(full),[D['occ'][c]['title'] for c in full][:30])
fam=collections.defaultdict(collections.Counter)
for c in by: fam[c[:2]]+=by[c]
for f in sorted(fam): s=sum(fam[f].values()); print(f,{k:f"{fam[f][k]/s:.0%}" for k in ('computer','part','not')},s)
