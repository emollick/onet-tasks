"""candidates for the three examples in the findings section about the team of AIs, from the records of the run on all tasks (data/rv*.json of a test copy). usage: team_examples.py <site> <h|e> still|new|right [longest text] [first] [how many]"""
import json,pathlib,sys,re
D=pathlib.Path(sys.argv[1])/'data'; k=sys.argv[2]; what=sys.argv[3]; L=int(sys.argv[4]) if len(sys.argv)>4 else 240; a=int(sys.argv[5]) if len(sys.argv)>5 else 0; n=int(sys.argv[6]) if len(sys.argv)>6 else 40
T=json.load(open(D/'team.json')); R=json.load(open(D/'results.json'))[k]; X={}
for f in T['c']: X.update(json.load(open(D/(f+'.json'))))
fact={int(p.stem) for p in pathlib.Path('/mnt/shared/factory',dict(e='everyday',h='demanding')[k],'r').glob('*.json')}
W=lambda s:set(re.findall(r'[a-z0-9]{4,}',s.lower())); out=[]
for i in sorted(T[k],key=int):
    if int(i) not in fact: continue
    t=X.get(k+i); 
    if not t or 'x' not in t: continue
    com=[p for q in t['r'] for p in q.get('p',[])]
    def near(s): w=W(s); return max([len(w&W(p[0]))/max(1,len(w)) for p in com],default=0)
    if what=='new': L_=[(q[0],near(q[0])) for q in t['x'] if q[1] and len(q)>3 and q[3]==1]
    else: L_=[(q[0],near(q[0])) for q in t.get('m',[]) if q[1]==dict(still=2,right=0)[what] and (what!='still' or q[2])]  # still there: only if the new graders name it too
    for s,c in L_:
        if len(s)<=L: out.append((i,R[i][2],s,round(c,2),R[i][8],T[k][i][3],sum('p' in q for q in t['r'])))
print(len(out))
for o in out[a:a+n]: print(o[0],'|',o[1],'| one try',o[4],'min, team',o[5],'min,',o[6],'rounds | nearest comment',o[3],'|',o[2])
