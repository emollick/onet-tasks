"""every agent call of the run in which another model than ours answered, from the logs copied to the shared folder"""
import json,glob,collections,sys
from concurrent.futures import ThreadPoolExecutor as T
def rd(f):
    r=[]
    for l in open(f,errors='replace'):
        if '"models"' not in l: continue
        try: d=json.loads(l)
        except Exception: continue
        r.append(d)
    return f,r
F=sorted(glob.glob('/mnt/shared/logs/run2/*/ledger.jsonl'))+sorted(glob.glob('/mnt/shared/logs/run3/*/ledger.jsonl'))
n=0;bad=[];c=collections.Counter()
with T(8) as p:
    for f,r in p.map(rd,F):
        n+=len(r); m='/'.join(f.split('/')[-3:-1])
        for d in r:
            ms=d.get('models') or []
            c[tuple(ms)]+=1
            if ms and ms!=['claude-opus-5-6']: bad.append((m,d['t'],d.get('tag'),d.get('stage'),d.get('task'),d.get('ok'),ms,d.get('turns'),d.get('out')))
print(len(F),'logs',n,'calls'); print(c)
for b in sorted(bad,key=lambda b:b[1]): print(*b)
# which of these calls belong to a task whose record is in the map's folders now, and are not dealt with yet
import os
DONE={('run3','21765'),('run2','17717'),('run3','21168'),('run2','7375'),('run2','7376'),('run3','7375'),('run3','7376'),('run3','16812'),('run3','23904'),('run3','17713')}  # 7375 everyday: the one estimate was made again (time/redo). 7376: only the spoiled copy
for b in sorted(bad,key=lambda b:b[1]):
    run=b[0].split('/')[0]; i=str(b[4] or '').split('.')[0]; lev=run
    if b[5] and i and (run,i) not in DONE and os.path.exists(f'/mnt/shared/{run}/s/{i}.tar'): print('LOOK: in the map although another model answered',b[2],'in',run,'for task',i)
