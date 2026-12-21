"""Lay every task out as one hexagon: families are islands, jobs are counties, computer tasks sit at each county's centre."""
import json, numpy as np, collections, math, sys, time
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from scipy.ndimage import gaussian_filter
from sklearn.feature_extraction.text import TfidfTransformer
def smacof(D,seeds=12,it=500,rs=0):
    n=len(D); best=None
    for sd in range(seeds):
        r=np.random.default_rng(rs*100+sd); Y=r.normal(size=(n,2))*D.mean()
        for _ in range(it):
            d=cdist(Y,Y); d[d<1e-9]=1e-9; B=-D/d; np.fill_diagonal(B,0); np.fill_diagonal(B,-B.sum(1)); Y=B@Y/n
        st=((cdist(Y,Y)-D)**2).sum()
        if best is None or st<best[0]: best=(st,Y)
    return best[1]
W='/tmp/scratch/work/'; R='/home/study/onetmap/'
rng=np.random.default_rng(11)
D=json.load(open(W+'onet.json')); F=json.load(open(R+'sort/final.json')); T={t['id']:t for t in D['tasks']}
jobs=[c for c in sorted(D['occ']) if D['occ'][c]['tasks']]; ji={c:k for k,c in enumerate(jobs)}
fam=sorted({c[:2] for c in jobs}); fi={f:k for k,f in enumerate(fam)}
size=np.array([len(D['occ'][c]['tasks']) for c in jobs]); jf=np.array([fi[c[:2]] for c in jobs]); nf=np.bincount(jf,weights=size).astype(int)
# what each job does, as a weighted bag of O*NET work activities
iwas=sorted({v['iwa'] for v in D['dwa'].values()}); ii={w:k for k,w in enumerate(iwas)}; dw=sorted(D['dwa']); di={w:k for k,w in enumerate(dw)}
X=np.zeros((len(jobs),len(iwas)+len(dw)))
for t in D['tasks']:
    for d in t['dwa']:
        X[ji[t['occ']],ii[D['dwa'][d]['iwa']]]+=1; X[ji[t['occ']],len(iwas)+di[d]]+=0.6
X=TfidfTransformer().fit_transform(X).toarray()
comp=np.array([np.mean([F[str(i)]['cls']=='computer' for i in D['occ'][c]['tasks']]) for c in jobs])
# two real axes: west = more of the job done at a computer, south = more work with people than with things
PEOPLE=("Caring for Others","Communicating with","Directly with the Public","Training and Teaching","Coaching and Developing","Resolving Conflicts","Selling or Influencing","Staffing","Guiding, Directing","Establishing and Maintaining Interpersonal","Interpreting the Meaning","Consultation and Advice","Work and Activities of Others","Building and Developing Teams","Developing and Building Teams")
THINGS=("Handling and Moving","Controlling Machines","Operating Vehicles","Repairing and Maintaining","General Physical","Inspecting Equipment","Drafting, Laying Out","Working with Computers","Monitor Processes","Monitoring Processes")
ppl=np.zeros(len(jobs)); thg=np.zeros(len(jobs)); cnt=np.zeros(len(jobs))
for t in D['tasks']:
    k=ji[t['occ']]
    for d in t['dwa']:
        g=D['dwa'][d]['gwa']; cnt[k]+=1; ppl[k]+=any(x in g for x in PEOPLE); thg[k]+=any(x in g for x in THINGS)
pt=(ppl-thg)/np.maximum(cnt,1)
desk=np.array([np.mean([{'computer':1,'part':.5,'not':0}[F[str(i)]['cls']] for i in D['occ'][c]['tasks']]) for c in jobs])
fcomp=np.array([np.average(desk[jf==k],weights=size[jf==k]) for k in range(len(fam))]); fpt=np.array([np.average(pt[jf==k],weights=size[jf==k]) for k in range(len(fam))])
def rk(v,wt):
    o=np.argsort(v); c=np.cumsum(wt[o])-wt[o]/2; r=np.empty(len(v)); r[o]=c/wt.sum()*2-1; return r
P=np.stack([-rk(fcomp,nf),-rk(fpt,nf)],1)
for k in np.argsort(P[:,0]): print(fam[k],'x',round(P[k,0],2),'y',round(P[k,1],2),'desk',round(fcomp[k],2),'people-things',round(fpt[k],2))
# hex lattice (pointy-top, unit = distance between neighbours)
w=1.9; cap=nf+3.54*np.sqrt(nf)*w+math.pi*w*w; total=int(cap.sum()*1.0)
ASP=1.62; ry=math.sqrt(total*0.866/math.pi/ASP); rx=ry*ASP
cells=[(q,r) for r in range(-int(ry/0.866)-3,int(ry/0.866)+4) for q in range(-int(rx*1.8)-3,int(rx*1.8)+4)]
cells=np.array(cells); xy=np.stack([cells[:,0]+cells[:,1]*0.5,cells[:,1]*math.sqrt(3)/2],1)
GX,GY=640,440
def field(sc,seed):
    z=gaussian_filter(np.random.default_rng(seed).normal(size=(GY,GX)),sc); return z/z.std()
A1=[field(9.0,21),field(9.0,22)]; A2=[field(3.6,23),field(3.6,24)]
def warp(p):
    iy=np.clip((p[:,1]+GY/2).round().astype(int),0,GY-1); ix=np.clip((p[:,0]+GX/2).round().astype(int),0,GX-1)
    return p+np.stack([2.6*A1[0][iy,ix]+0.9*A2[0][iy,ix],2.6*A1[1][iy,ix]+0.9*A2[1][iy,ix]],1)
xy0=xy; xyw=warp(xy)
def sup(p,n=2.5): return (abs(p[:,0]/rx)**n+abs(p[:,1]/ry)**n)**(1/n)
s=sup(xyw); order=np.argsort(s)[:total]; cells=cells[order]; xy=xy[order]; xyw=xyw[order]
S=P*np.array([rx,ry])*0.78; S0=S.copy()
def power_assign(S,cap,it=400):
    wt=np.zeros(len(S)); d=cdist(xyw,S,'sqeuclidean'); best=None
    for k in range(it):
        lab=(d-wt).argmin(1); n=np.bincount(lab,minlength=len(S)); err=(cap-n)
        wt+=err/np.maximum(cap,60)*(60*(1-k/it)+6)
    return lab
for k in range(60):
    lab=power_assign(S,cap,120)
    C=np.array([xyw[lab==j].mean(0) if (lab==j).any() else S[j] for j in range(len(S))]); S=S+(C-S)*0.6+(S0-S)*0.12*(1-k/60)
lab=power_assign(S,cap,1500); n=np.bincount(lab,minlength=len(fam)); print('family cells short:',[(fam[k],int(n[k]-nf[k])) for k in range(len(fam)) if n[k]<nf[k]])
# coastline: drop the cells nearest each family's edge, with smooth noise so coasts look natural
key={(q,r):k for k,(q,r) in enumerate(map(tuple,cells))}; NB=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
from scipy.spatial import cKDTree
noise=gaussian_filter(rng.normal(size=(400,600)),3.2); noise/=noise.std(); noise2=gaussian_filter(rng.normal(size=(400,600)),1.3); noise2/=noise2.std()
land=np.full(len(cells),-1)
outer=cKDTree(np.concatenate([xy[:0],]) if False else np.array([(q+r*0.5,r*math.sqrt(3)/2) for q in range(int(cells[:,0].min())-2,int(cells[:,0].max())+3) for r in range(int(cells[:,1].min())-2,int(cells[:,1].max())+3) if (q,r) not in key]))
for f in range(len(fam)):
    me=np.where(lab==f)[0]; oth=np.where(lab!=f)[0]
    d1=cKDTree(xy[oth]).query(xy[me])[0]; d2=outer.query(xy[me])[0]; d=np.minimum(d1,d2)
    ix=((xy[me][:,1]+200).astype(int)%400,(xy[me][:,0]*1+300).astype(int)%600)
    sc=d+0.75*noise[ix]+0.35*noise2[ix]
    keep=me[np.argsort(-sc)[:nf[f]]]; land[keep]=f
# jobs inside each island
owner=np.full(len(cells),-1); slot=np.full(len(cells),-1)
for f in range(len(fam)):
    me=np.where(land==f)[0]; js=np.where(jf==f)[0]; p=xy[me]; c0=p.mean(0)
    ax=np.stack([-desk[js],-pt[js]],1); ax=(ax-ax.mean(0))/(ax.std(0)+1e-9)
    if len(js)>3:
        dj=1-X[js]@X[js].T; dj=np.clip((dj+dj.T)/2,0,None); np.fill_diagonal(dj,0); Q=smacof(dj,6,300,2); Q=(Q-Q.mean(0))/Q.std()
        U,_,Vt=np.linalg.svd(Q.T@ax); Q=Q@(U@Vt); Q=0.45*Q/Q.std(0)+0.55*ax
    else: Q=ax+rng.normal(size=(len(js),2))*0.1
    # spread ranks evenly over the island
    Q=(Q-Q.mean(0))/(Q.std(0)+1e-9); U,Sg,V=np.linalg.svd(p-c0,full_matrices=False); st=p.std(0); S=c0+Q*st*0.9
    rep=np.repeat(np.arange(len(js)),size[js])
    for k in range(26):
        cost=cdist(p,S[rep],'sqeuclidean'); a,b=linear_sum_assignment(cost); own=rep[b]
        C=np.array([p[own==j].mean(0) for j in range(len(js))]); 
        if np.abs(C-S).max()<0.02: break
        S=C
    for j in range(len(js)):
        mine=me[own==j]; q=xy[mine]; c=q.mean(0); o=mine[np.argsort(((q-c)**2).sum(1)+1e-3*np.arctan2(q[:,1]-c[1],q[:,0]-c[0]))]
        ts=D['occ'][jobs[js[j]]]['tasks']; rank={'computer':0,'part':1,'not':2}
        ts=sorted(ts,key=lambda i:(rank[F[str(i)]['cls']],-(T[i]['im'] or 0)))
        for cell,t in zip(o,ts): owner[cell]=js[j]; slot[cell]=t
on=owner>=0; print('placed',on.sum(),'of',len(T))
# are jobs in one piece?
broken=0
for j in range(len(jobs)):
    cs={tuple(c) for c in cells[owner==j]}; st=[next(iter(cs))]; seen=set(st)
    while st:
        q,r=st.pop()
        for a,b in NB:
            if (q+a,r+b) in cs and (q+a,r+b) not in seen: seen.add((q+a,r+b)); st.append((q+a,r+b))
    broken+=len(seen)!=len(cs)
print('jobs not in one piece:',broken)
out=dict(jobs=jobs,fam=fam,cells=[[int(cells[k][0]),int(cells[k][1]),int(owner[k]),int(slot[k])] for k in np.where(on)[0]])
json.dump(out,open(R+'map/layout.json','w')); print('extent x',xy[on][:,0].min(),xy[on][:,0].max(),'y',xy[on][:,1].min(),xy[on][:,1].max())
