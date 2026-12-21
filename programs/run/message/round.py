"""One round of the second pass for finished tasks that are new: read their records, ask, told, falls, and give out what has to be graded again.
usage: round.py everyday|demanding|new|again [conc]      state in /home/study/msg, plan in /mnt/shared/regrade/<level>/plan.json"""
import concurrent.futures as cf, json, os, pathlib, pickle, subprocess, sys, tarfile, time
K=sys.argv[1]; FROM=pathlib.Path('/mnt/shared')/dict(everyday='run2',demanding='run3',new='paper/repeats/new',again='paper/repeats/again')[K]; M=pathlib.Path('/home/study/msg'); W='/tmp/scratch/work'; S=pathlib.Path('/mnt/shared/regrade')/K; S.mkdir(parents=True,exist_ok=True)
C=M/f'recs_{K}.pkl'; L=pickle.load(open(C,'rb')) if C.exists() else [] if K in ('new','again') else pickle.load(open('/home/study/an/note/'+('recs.pkl' if K=='everyday' else 'recs3.pkl'),'rb')); have={r['id'] for r in L}
def rd(f):
    for k in range(4):
        try:
            with tarfile.open(FROM/'s'/f) as t:
                m=next(m for m in t.getmembers() if m.name.endswith('rec.json')); return {'id':int(f.split('.')[0]),'./rec.json':t.extractfile(m).read().decode()}
        except Exception: time.sleep(1)
G=M/f'msg_{K}.json'; G1=set(json.loads(G.read_text())) if G.exists() else set()  # graded with the AI's message from the start (run2.py with MSG): nothing to sort, and not read again
new=[f for f in os.listdir(FROM/'s') if f.endswith('.tar') and f[0]!='.' and int(f.split('.')[0]) not in have|G1]
with cf.ThreadPoolExecutor(10) as p: add=[r for r in p.map(rd,new) if r]
G1|={r['id'] for r in add if json.loads(r['./rec.json']).get('msg')}; G.write_text(json.dumps(sorted(G1))); L+=[r for r in add if r['id'] not in G1]; tmp=C.with_suffix('.tmp'); pickle.dump(L,open(tmp,'wb')); os.replace(tmp,C); print(time.strftime('%T'),K,len(L),'records,',len(add),'new',flush=True)
rows=lambda n:[json.loads(l) for l in open(M/f'{n}_{K}.jsonl')] if (M/f'{n}_{K}.jsonl').exists() else []
run=lambda step,ids=():subprocess.run([sys.executable,f'{W}/message.py',step,str(C),str(M/f'{step}_{K}.jsonl'),*map(str,ids)],env=dict(os.environ,ONET_ROOT=str(M)),check=True)
if K=='again':  # the same requests as the first time, so the same answers
    old={r['id']:r for r in map(json.loads,open(M/'ask_everyday.jsonl'))}; (M/'ask_again.jsonl').write_text(''.join(json.dumps(old[r['id']],ensure_ascii=False)+'\n' for r in L if r['id'] in old))
run('ask'); asked={r['id']:r['message'] for r in rows('ask')}
no=[r['id'] for r in L if asked.get(r['id'])=='no']; done={r['id'] for r in rows('told')}
if set(no)-done: run('told',sorted(set(no)-done))
run('falls'); why={i:m for i,m in asked.items() if m!='no'}
# complaints that fall once the note is read: not graded again, because nobody looks for the opposite (mistakes in notes). The task's page says so beside the complaint
F={r['id']:[x for x in r['falls'] if x['now']=='falls'] for r in rows('falls')}; F={i:x for i,x in F.items() if x and i not in why}; json.dump(F,open(S/'falls.json','w'),ensure_ascii=False); print('complaints that fall:',sum(map(len,F.values())),'in',len(F),'tasks, of them not only slips:',sum(any(y['kind']!='slip' for y in x) for x in F.values()))
O=json.load(open('/home/study/onetcode/order.json' if K in ('everyday','demanding') else '/mnt/shared/paper/repeats/repeat_order.json')); pos={i:k for k,i in enumerate(O)}; key={'yes':0,'maybe':1}; P=S/'plan.json'
c=int(sys.argv[2]) if len(sys.argv)>2 else json.load(open(P))['m1']['conc'] if P.exists() else 0
todo=dict(why)
if (M/f'all_{K}').exists(): todo.update({r['id']:'no' for r in L if r['id'] not in why}); key['no']=2  # since 2026-12-12 01:10Z (the author of the study's choice) everything is graded again with the message, not only what asks for something in the reply
FIRST=set(json.loads((S/'first.json').read_text())) if (S/'first.json').exists() else set()  # tasks that somebody waits for
t=S/'plan.tmp'; t.write_text(json.dumps({'m1':{'ranges':[[pos[i],pos[i]+1] for i in sorted(todo,key=lambda i:(i not in FIRST,key[todo[i]],pos[i]))],'conc':c,'authors':True}})); os.replace(t,P); json.dump(why,open(S/'why.json','w'))
import collections; print(time.strftime('%T'),K,'to grade again:',len(why),dict(collections.Counter(why.values())),'done',len(list((S/'t').glob('*.zst'))) if (S/'t').exists() else 0,flush=True)

import shutil
for n in ('ask','told','falls'):  # what the three readers said, for everyone who wants to follow the rule (the GitHub thread publishes it)
    f=M/f'{n}_{K}.jsonl'
    if f.exists(): shutil.copyfile(f,S/f.name)
