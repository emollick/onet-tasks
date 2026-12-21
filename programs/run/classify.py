"""Stage 0: sort every O*NET task. usage: classify.py <coder A|B> <concurrency> [limit]"""
import asyncio, json, sys, random, time, hashlib
from common import *
SRC=sys.argv[1]; CODER=sys.argv[2]; CONC=int(sys.argv[3]); LIMIT=int(sys.argv[4]) if len(sys.argv)>4 else None
D=json.load(open(SRC)); OUT=ROOT/'sort'/CODER; OUT.mkdir(parents=True,exist_ok=True)
MODEL={'A':'claude-opus-5-6','B':'claude-opus-5-5'}[CODER]
tasks={}
for t in D['tasks']: tasks.setdefault(t['occ'],[]).append(t)
SYSTEM="""You are a careful research coder. You sort task statements from the U.S. O*NET occupational database by one question: could this task be done with a keyboard and mouse? You apply the codebook literally and consistently, one statement at a time."""
CODEBOOK="""# Codebook

Sort each task statement into exactly one class.

**computer** - A capable person could do the whole task, through to its finished result, sitting alone at a computer, provided the information they need reaches them as files. What comes out is digital: a document, spreadsheet, message, record, piece of code, drawing or design file, plan, schedule, analysis, or a decision written up. It does not matter whether today's workers do it partly on paper, or usually talk it over with someone.

**part** - A substantial piece of the task could be done that way, but the task as written also needs something that cannot: handling things, being somewhere in person, examining something in the real world, operating physical equipment, live conversation or performance, or personally directing people.

**not** - The heart of the task is physical, in person, live or supervisory. Any computer work in it is incidental.

## Rules
1. Judge only the words of the statement, in the light of what the job is. Do not bring in the job's other tasks.
2. Where a statement lists several activities, judge its main thrust. If more than an incidental share of it cannot be done at a computer, use part. If nearly all of it cannot, use not.
3. Writing to people (letters, emails, reports, proposals, instructions, lesson plans, scripts) is computer. Conferring, consulting, interviewing, counseling, teaching, presenting, selling and negotiating are live. If much of the value could be delivered in writing, use part. If being live is the point, use not.
4. Supervising, hiring, training or directing people is not. Setting or reviewing a plan, budget, policy, schedule or document is computer. Statements that mix the two are part.
5. Reviewing, analyzing, checking or interpreting documents, data, images, recordings, plans or specifications is computer, as long as the material could arrive as a file.
6. Work in software (CAD, GIS, accounting systems, image, audio or video editing, programming, databases) is computer. Running machinery, vehicles, instruments or a live plant through a control panel acts on the physical world, so it is part at most.
7. Recording what one has just observed, measured or inspected in person needs the observing, so it is part or not. Keeping, compiling or entering records from information already gathered is computer.
8. Researching or keeping up with information through reading is computer.
9. If you are torn between two classes, choose the one further from computer.

For part and not, also give the main thing a computer cannot supply:
- **hands**: physical or manual work, handling materials, running equipment
- **place**: being there to look, inspect, measure, monitor or attend
- **people**: live interaction with clients, patients, students, audiences or colleagues
- **lead**: supervising, directing, hiring or training staff

For computer and part, name in 2 to 6 words the digital work product that would come out of the computer work, such as "monthly variance report", "revised wiring diagram", "reply to a customer complaint"."""
SCHEMA={"type":"object","properties":{"tasks":{"type":"array","items":{"type":"object","properties":{
 "n":{"type":"integer"},"class":{"type":"string","enum":["computer","part","not"]},
 "missing":{"type":"string","enum":["none","hands","place","people","lead"]},
 "product":{"type":"string","description":"2 to 6 words, or empty for not"}},
 "required":["n","class","missing","product"],"additionalProperties":False}}},"required":["tasks"],"additionalProperties":False}
async def one(code,gate):
    f=OUT/(code+'.json')
    if f.exists(): return True
    ts=list(tasks[code]); random.Random(CODER+code).shuffle(ts)
    o=D['occ'][code]
    p=CODEBOOK+f"\n\n# The job\n{o['title']}: {o['desc']}\n\n# Task statements\n"+"\n".join(f"{i+1}. {t['text']}" for i,t in enumerate(ts))+f"\n\nSort all {len(ts)} statements. Return one entry per statement, with its number."
    for k in range(3):
        r=await run_agent(p,system=SYSTEM,model=MODEL,effort='medium',schema=SCHEMA,tag=f'sort{CODER}:{code}',gate=gate,timeout=400,meta={'stage':'sort'+CODER})
        if r and r['ok']:
            got={x['n']:x for x in r['structured']['tasks']}
            if set(got)==set(range(1,len(ts)+1)):
                f.write_text(json.dumps([{**{k:v for k,v in got[i+1].items() if k!='n'},'id':t['id']} for i,t in enumerate(ts)])); return True
    return False
async def main():
    codes=sorted(tasks); random.Random(7).shuffle(codes)
    if LIMIT: codes=codes[:LIMIT]
    g=Gate(CONC); t0=time.time()
    rs=await asyncio.gather(*[one(c,g) for c in codes])
    print(CODER,'done',sum(rs),'of',len(rs),'in',round(time.time()-t0),'s; gate',round(g.cur,1))
asyncio.run(main())
