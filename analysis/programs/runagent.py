"""Shared helpers: run one headless agent, log what it used."""
import asyncio, json, os, time, random, pathlib, signal, re, tempfile
ROOT=pathlib.Path(os.environ.get('ONET_ROOT','/home/study/onetmap'))
ROOT.mkdir(parents=True,exist_ok=True)
LEDGER=ROOT/'ledger.jsonl'

class Gate:
    """Adaptive concurrency gate. Shrinks on rate limits, grows again on success."""
    def __init__(self,n,lo=4):
        self.max=n; self.cur=float(n); self.lo=lo; self.active=0; self.cv=asyncio.Condition(); self.hold=0.0
    async def __aenter__(self):
        async with self.cv:
            while self.active>=int(self.cur) or time.time()<self.hold:
                try: await asyncio.wait_for(self.cv.wait(),timeout=2)
                except asyncio.TimeoutError: pass
            self.active+=1
    async def __aexit__(self,*a):
        async with self.cv:
            self.active-=1; self.cv.notify_all()
    async def limited(self,wait=20):
        async with self.cv:
            self.cur=max(self.lo,self.cur*0.8); self.hold=max(self.hold,time.time()+wait)
    async def ok(self):
        async with self.cv:
            self.cur=min(self.max,self.cur+0.25)

def child_env(extra=None):
    e=dict(os.environ)
    for k in ('CLAUDE_CODE_USER_EMAIL','CLAUDE_EFFORT'): e.pop(k,None)
    for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','MAGICK_THREAD_LIMIT'): e[k]='1'  # dozens of agents share a few cores
    e.update(extra or {})
    return e

SCRATCH='/tmp/scratch'
def boxed(box,args):
    """Run in a private mount namespace: the agent sees its own folder as /work and none of the study's other files."""
    sh=('mkdir -p /work && mount --bind "$0" /work && mount -t tmpfs tmpfs /home/study && mount -t tmpfs tmpfs /mnt && '
        'mount -t tmpfs -o size=1g tmpfs /tmp && cd /work && export TMPDIR=/tmp TEMP=/tmp TMP=/tmp && exec "$@"')
    return ['unshare','-m','-p','-f','--mount-proc','--kill-child=SIGKILL','--propagation','private','bash','-c',sh,str(box),*args]

async def run_agent(prompt,*,system,model='claude-opus-5-6',effort=None,tools='',schema=None,cwd=None,
                    timeout=900,box=None,tag='',meta=None,gate=None,retries=4,max_turns=None,add_args=()):
    """Returns dict(ok, result, structured, usage, secs, error)."""
    args=['claude','-p','--model',model,'--safe-mode','--strict-mcp-config','--no-session-persistence','--settings','{"switchModelsOnFlag": false}',  # when the safety filter stops an answer, the call ends and no other model goes on in its place (since 2026-12-14, as in the run's own programs)
          '--output-format','json','--tools',tools,'--system-prompt',system]
    if tools: args+=['--permission-mode','bypassPermissions'] if os.geteuid()!=0 else ['--allowedTools',tools,'--permission-mode','dontAsk']
    if effort: args+=['--effort',effort]
    if schema: args+=['--json-schema',json.dumps(schema)]
    if max_turns: args+=['--max-turns',str(max_turns)]
    args+=list(add_args)
    if box and not callable(box): args=boxed(box,args)
    last=None; attempt=-1
    while attempt<retries:
        attempt+=1; t0=time.time(); out=err=b''; rc=None
        async with (gate or _nogate):
            now=boxed(await asyncio.to_thread(box),args) if callable(box) else args  # a folder that is only built when the agent's turn comes
            t1=time.time(); fin=tempfile.TemporaryFile(); fin.write(prompt.encode()); fin.seek(0)  # from a file, so the prompt is there at once however busy this program is
            p=await asyncio.create_subprocess_exec(*now,stdin=fin,stdout=asyncio.subprocess.PIPE,
                 stderr=asyncio.subprocess.PIPE,cwd=str(cwd or ROOT),env=child_env(),start_new_session=True,limit=2**26)
            fin.close()
            try:
                out,err=await asyncio.wait_for(p.communicate(),timeout=timeout); rc=p.returncode
            except asyncio.TimeoutError:
                try: os.killpg(p.pid,signal.SIGKILL)
                except ProcessLookupError: pass
                await p.wait(); rc='timeout'
        secs=time.time()-t1
        d={}
        try:
            d=json.loads(out.decode() or '{}')
            if isinstance(d,list): d=d[-1]
        except Exception: d={'is_error':True,'result':out.decode(errors='replace')[-600:]}
        u=d.get('usage') or {}
        mu=d.get('modelUsage') or {}
        bad=rc!=0 or d.get('is_error') or (schema and d.get('structured_output') is None)
        txt=str(d.get('result') or '')+' '+err.decode(errors='replace')[-800:]
        rec=dict(t=round(time.time(),1),tag=tag,model=model,effort=effort,try_=attempt,ok=not bad,rc=rc,secs=round(secs,1),wait=round(t1-t0,1),
                 turns=d.get('num_turns'),inp=u.get('input_tokens'),cw=u.get('cache_creation_input_tokens'),cr=u.get('cache_read_input_tokens'),
                 out=u.get('output_tokens'),cost=d.get('total_cost_usd'),api_ms=d.get('duration_api_ms'),rss=d.get('process_peak_rss_mib'),
                 cpu=d.get('process_cpu_ms_turn'),models=sorted(mu.keys()),status=d.get('api_error_status'),sub=d.get('subtype'),**(meta or {}))
        if bad: rec['err']=txt[:500]
        with open(LEDGER,'a') as f: f.write(json.dumps(rec)+'\n')
        last=dict(ok=not bad,result=d.get('result'),structured=d.get('structured_output'),usage=u,secs=secs,error=txt[:800] if bad else None,raw=d,rec=rec)
        if not bad:
            if gate: await gate.ok()
            return last
        low=txt.lower()
        if 'usage limit' in low and not re.search(r'(spend|weekly|monthly) limit',low) and rc!='timeout':  # too many calls at once for the account (it says this after about 20 minutes of retries): fewer agents for a while, and this does not use up a try
            attempt-=1
            if gate: await gate.limited(45)
            await asyncio.sleep(20+40*random.random())
        elif re.search(r'(spend|weekly|usage|monthly) limit',low) and rc!='timeout':  # the account takes no calls: wait without using up a try, and test again with one call every ten minutes
            attempt-=1
            if gate and hasattr(gate,'blocked'): await gate.blocked(); await asyncio.sleep(1)
            else: await asyncio.sleep(600)
        elif rc!='timeout' and (d.get('api_error_status') in (429,529,503,500) or 'rate limit' in low or 'overloaded' in low or 'too many requests' in low or re.search(r'\b(429|529)\b', low)):
            if gate: await gate.limited(15+10*attempt)
            await asyncio.sleep(5*(2**attempt)*(0.6+random.random()*0.8))
        else: await asyncio.sleep(2+3*attempt)
    return last

class _NG:
    async def __aenter__(self): pass
    async def __aexit__(self,*a): pass
_nogate=_NG()
