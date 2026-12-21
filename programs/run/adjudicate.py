"""Stage 0b: a third coder settles the statements the first two coded differently."""
import asyncio, json, sys, glob, random, time
from common import *
src=open('classify.py').read(); ns={}
exec(src[src.index('SYSTEM='):src.index('SCHEMA=')],ns)
D=json.load(open('onet.json')); T={t['id']:t for t in D['tasks']}
def load(c): return {x['id']:x for f in glob.glob(str(ROOT/'sort'/c/'*.json')) for x in json.load(open(f))}
A,B=load('A'),load('B'); OUT=ROOT/'sort'/'C'; OUT.mkdir(exist_ok=True)
dis={}
for t in D['tasks']:
    if A[t['id']]['class']!=B[t['id']]['class']: dis.setdefault(t['occ'],[]).append(t)
SCHEMA={"type":"object","properties":{"tasks":{"type":"array","items":{"type":"object","properties":{
 "n":{"type":"integer"},"reason":{"type":"string","description":"One sentence applying the codebook"},"class":{"type":"string","enum":["computer","part","not"]},
 "missing":{"type":"string","enum":["none","hands","place","people","lead"]},"product":{"type":"string"}},
 "required":["n","reason","class","missing","product"],"additionalProperties":False}}},"required":["tasks"],"additionalProperties":False}
async def one(code,g):
    f=OUT/(code+'.json')
    if f.exists(): return True
    ts=dis[code]; o=D['occ'][code]; rnd=random.Random(code)
    lines=[]
    for i,t in enumerate(ts):
        c=[A[t['id']]['class'],B[t['id']]['class']]; rnd.shuffle(c); lines.append(f"{i+1}. {t['text']}\n   (one coder said {c[0]}, the other said {c[1]})")
    p=ns['CODEBOOK']+f"\n\n# The job\n{o['title']}: {o['desc']}\n\n# Contested statements\nTwo coders disagreed on these. Settle each one by the codebook. You may choose any class.\n"+"\n".join(lines)
    for k in range(3):
        r=await run_agent(p,system=ns['SYSTEM'],effort='high',schema=SCHEMA,tag='sortC:'+code,gate=g,timeout=400,meta={'stage':'sortC'})
        if r and r['ok']:
            got={x['n']:x for x in r['structured']['tasks']}
            if set(got)==set(range(1,len(ts)+1)):
                f.write_text(json.dumps([{**{k:v for k,v in got[i+1].items() if k!='n'},'id':t['id']} for i,t in enumerate(ts)])); return True
    return False
async def main():
    g=Gate(70); t0=time.time(); rs=await asyncio.gather(*[one(c,g) for c in dis]); print('done',sum(rs),'of',len(rs),'jobs;',sum(map(len,dis.values())),'statements in',round(time.time()-t0),'s')
asyncio.run(main())
