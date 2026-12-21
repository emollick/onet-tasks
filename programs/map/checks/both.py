import sys, json, csv, statistics as st, collections; sys.argv=['x','none']; sys.path.insert(0,'/home/study/recount'); import recount
R={k:recount.rows(k) for k in 'eh'}; json.dump(R,open('/home/study/recount/rows.json','w'))
S=json.load(open('/home/study/v/data/results.json')); E={i:R['e'][i] for i in S['e']}; H={i:R['h'][i] for i in S['h']}
fam={x['onet_task_id']:x['job_family'] for x in csv.DictReader(open('/home/study/v/data/tasks.csv',encoding='utf-8-sig'))}
B=[i for i in H if i in E]; s=lambda D,f:sum(f(D[i]) for i in B)
print(len(B),'both;',*(f"{n}: hours {s(D,lambda r:r['hours']):.0f} left {s(D,lambda r:r['left'])/60:.0f} read {s(D,lambda r:r['reading'])/60:.0f} free {100*s(D,lambda r:r['left']==0)/len(B):.1f}% left/task {s(D,lambda r:r['left'])/len(B):.1f} saved/task {s(D,lambda r:max(0,r['hours']-r['left']/60))/len(B):.1f} mid hours {st.median(D[i]['hours'] for i in B)}" for n,D in (('everyday',E),('demanding',H))),sep='\n ')
F=collections.defaultdict(list)
for i in B: F[fam[i]].append(i)
sv=lambda r:max(0,r['hours']-r['left']/60)
for f,L in sorted(F.items(),key=lambda q:-st.mean(sv(H[i]) for i in q[1])): print(f'  {f:24} {st.mean(sv(E[i]) for i in L):5.1f} {st.mean(sv(H[i]) for i in L):5.1f}  n {len(L)}')
band=lambda m:0 if m==0 else 1 if m<=15 else 2 if m<=45 else 3 if m<=120 else 4; T=[[0]*5 for _ in range(5)]
for i in B: T[band(E[i]['left'])][band(H[i]['left'])]+=1
print(*T,sep='\n'); a=[i for i in B if E[i]['left']==0]; b=[i for i in B if E[i]['left']>0]; print('both free',round(100*sum(H[i]['left']==0 for i in a)/len(a),1),'only demanding free',round(100*sum(H[i]['left']==0 for i in b)/len(b),1))
G=collections.defaultdict(list)
for i,r in E.items(): G[fam[i]].append(r['left'])
print({f:(round(st.mean(v),1),len(v)) for f,v in sorted(G.items(),key=lambda q:st.mean(q[1]))})
for n,D in (('e',E),('h',H)): c=collections.Counter(band(r['left']) for r in D.values()); print(n,[round(100*c[k]/len(D),1) for k in range(5)])
