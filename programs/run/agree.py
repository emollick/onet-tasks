import json,glob,collections
D=json.load(open('/tmp/scratch/work/onet.json'))
T={t['id']:t for t in D['tasks']}
A={};B={}
for c,X in (('A',A),('B',B)):
    for f in glob.glob(f'/home/study/onetmap/sort/{c}/*.json'):
        for x in json.load(open(f)): X[x['id']]=x
print(len(A),len(B))
K=['computer','part','not']
M=collections.Counter((A[i]['class'],B[i]['class']) for i in T if i in A and i in B)
n=sum(M.values())
print('      B:',K)
for a in K: print(f'A {a:9}',[M[(a,b)] for b in K])
po=sum(M[(k,k)] for k in K)/n
pa={k:sum(M[(k,b)] for b in K)/n for k in K}; pb={k:sum(M[(a,k)] for a in K)/n for k in K}
pe=sum(pa[k]*pb[k] for k in K)
print('agree',round(po,3),'kappa3',round((po-pe)/(1-pe),3)); print('A',{k:round(v,3) for k,v in pa.items()},'B',{k:round(v,3) for k,v in pb.items()})
# binary computer vs rest
po2=(M[('computer','computer')]+sum(M[(a,b)] for a in K[1:] for b in K[1:]))/n; pe2=pa['computer']*pb['computer']+(1-pa['computer'])*(1-pb['computer'])
print('binary agree',round(po2,3),'kappa',round((po2-pe2)/(1-pe2),3))
import random
random.seed(3)
dis=[i for i in T if A[i]['class']!=B[i]['class']]
for i in random.sample(dis,24): print(A[i]['class'][:4],B[i]['class'][:4],A[i]['missing'],B[i]['missing'],'|',D['occ'][T[i]['occ']]['title'][:40],'|',T[i]['text'][:170])
