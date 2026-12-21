"""Shared helpers: run one headless agent, log what it used."""
import asyncio, json, os, time, random, pathlib, signal, re, tempfile, shutil, subprocess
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
    for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','MAGICK_THREAD_LIMIT','OMP_THREAD_LIMIT'): e[k]='1'  # dozens of agents share a few cores
    e.update(extra or {})
    return e

SCRATCH='/tmp/claude-0'
HOMES=ROOT/'homes'
DISK=[d for d in ('root','var','usr','etc','opt','srv','run') if os.path.isdir('/'+d) and not os.path.islink('/'+d)]  # each agent gets its own copy of these, made as it writes
_tested=False
def own_home():
    """A folder for what one agent writes into its copies of /root, /var, /usr and so on. Named by this program's number, so a later start can remove what a stopped program left."""
    global _tested
    HOMES.mkdir(exist_ok=True)
    if not _tested:  # once for each program: if this machine cannot make all the copies, only /root is copied, as it was until 2026-12-11 07:00Z
        _tested=True
        def trial():
            with tempfile.TemporaryDirectory() as t:
                h=_home(); r=subprocess.run(boxed(t,h,['true']),capture_output=True,text=True); shutil.rmtree(h,ignore_errors=True); return r
        r=trial()
        if r.returncode and 'run' in DISK: print('no own copy of /run on this machine:',r.returncode,r.stderr.strip()[-300:],flush=True); DISK.remove('run'); r=trial()
        if r.returncode: print('own copies of the disk do not work here, only /root is copied:',r.returncode,r.stderr.strip()[-300:],flush=True); del DISK[1:]
    return _home()
def _home():
    d=pathlib.Path(tempfile.mkdtemp(prefix=f'{os.getpid()}.',dir=HOMES))
    for x in DISK: (d/f'up.{x}').mkdir(); (d/f'wk.{x}').mkdir()
    return d
for _h in (HOMES.iterdir() if HOMES.is_dir() else ()):
    if not os.path.exists('/proc/'+_h.name.split('.')[0]): shutil.rmtree(_h,ignore_errors=True)

def boxed(box,home,args):
    """Run in a private mount namespace: the agent sees its own folder as /work, its own copy of the rest of the disk, and none of the study's other files. What it installs or leaves there goes when it ends.
    Parts of the disk that are mounts of their own (/opt/claude-code, where the claude program is) do not show through a copy, so they are put back on top of it.
    Since 2026-12-11 18:00Z each agent has its own /run, /home is empty too (1 GB in memory), and nothing new can be made at the top of the disk (an agent once left 40 GB in a folder /sqld of its own).
    What agents on one machine still share is the network: a server that one of them starts can be reached by the others while it runs."""
    sh=('mkdir -p /work && M=$(awk \'$2 ~ "^/('+'|'.join(DISK)+')/" {print $2}\' /proc/mounts) && for m in $M; do s="$1/sub$m"; if [ -d "$m" ]; then mkdir -p "$s"; else mkdir -p "${s%/*}" && : > "$s"; fi && mount --bind "$m" "$s" || exit 97; done; '
        'for d in '+' '.join(DISK)+'; do mount -t overlay overlay -o "lowerdir=/$d,upperdir=$1/up.$d,workdir=$1/wk.$d" /$d || exit 97; done; '
        'for m in $M; do mount --bind "$1/sub$m" "$m" || exit 97; done; '
        'for d in postgresql lock; do if [ -d /run/$d ]; then mount -t tmpfs -o $(stat -c uid=%u,gid=%g,mode=%a /run/$d) tmpfs /run/$d || exit 97; fi; done; '
        'for d in projects rm-guard session-env sessions shell-snapshots backups; do mkdir -p /root/.claude/$d && mount -t tmpfs tmpfs /root/.claude/$d || exit 97; done; '
        'mount --bind "$0" /work && mkdir "$1/home" && mount -t tmpfs -o size=1g tmpfs "$1/home" && mkdir "$1/home/study" && if [ -d /home/claude ]; then mkdir "$1/home/claude" && mount --rbind /home/claude "$1/home/claude"; fi && mount --move "$1/home" /home && mount -t tmpfs tmpfs /mnt && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs -o size=1g tmpfs /dev/shm && '
        'mount -t tmpfs -o size=1g tmpfs /tmp && chmod 1777 /tmp /var/tmp /dev/shm && { mount -o remount,bind,ro / || true; } && cd /work && export TMPDIR=/tmp TEMP=/tmp TMP=/tmp && shift && exec "$@"')
    return ['unshare','-m','-p','-f','--mount-proc','--kill-child=SIGKILL','--propagation','private','bash','-c',sh,str(box),str(home),*args]

async def _refuse(r,w,asked):
    """Stands in for the internet: notes which address was asked for and says no."""
    try:
        h=(await asyncio.wait_for(r.readline(),20)).decode(errors='replace').split()
        if len(h)>1 and 'datadoghq' not in h[1]: asked.append(re.sub(r'^\w+://([^/@]*@)?|[/?].*$','',h[1])[:100] if '://' in h[1] else h[1].split(':')[0][:100])  # the claude program itself sends its logs to datadoghq
        w.write(b'HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\nConnection: close\r\n\r\n'); await w.drain()
    except Exception: pass
    finally: w.close()

def offline(port):
    """Settings for an agent that is told there is no internet (the authors and workers): every address but the model's own leads to _refuse. Before 2026-12-11 07:15Z nothing enforced what they were told."""
    m=re.search(r':(\d+)/?$',os.environ.get('HTTPS_PROXY','')); new=f'http://127.0.0.1:{port}'; e={k:new for k in ('HTTPS_PROXY','https_proxy','HTTP_PROXY','http_proxy')}
    keep=lambda x: not re.search('[a-z]',x) or x=='localhost' or x.endswith(('anthropic.com','.internal','.local'))
    for k,v in os.environ.items():
        if re.search(r'no_?proxy$',k,re.I): e[k]=','.join([x for x in v.split(',') if keep(x)]+['0.0.0.0',os.uname().nodename])
        elif m and m[1] in v and (re.search('proxy',k,re.I) or k=='JAVA_TOOL_OPTIONS'): e[k]=v.replace(m[1],str(port))
    return e

def installed(home):
    """software that the agent put on its copy of the disk"""
    return sorted({f.name.rsplit('.',1)[0][:60] for g in ('up.usr/local/lib/python3*/*-packages/*.dist-info','up.usr/lib/python3*/*-packages/*.dist-info','up.root/.local/lib/python3*/site-packages/*.dist-info','up.var/lib/dpkg/info/*.list') for f in home.glob(g)})[:40]

# Since Dec 14, 02:30Z. If the safety filter stops an answer, claude -p goes on with another model unless this is set. Such an answer never counted (only_ours in factory.py) but it was made. Now the call ends with a refusal, and that is one go like any other call that failed
ONE_MODEL='{"switchModelsOnFlag": false}'
def flagged(d,rc,low): return rc!='timeout' and (d.get('stop_reason')=='refusal' or 'safeguards flagged' in low)

async def run_agent(prompt,*,system,model='claude-opus-5-6',effort=None,tools='',schema=None,cwd=None,
                    timeout=900,box=None,tag='',meta=None,gate=None,retries=4,max_turns=None,add_args=(),net=True):
    """Returns dict(ok, result, structured, usage, secs, error). net=False: the agent is told that there is no internet, and finds none."""
    args=['claude','-p','--model',model,'--safe-mode','--strict-mcp-config','--no-session-persistence','--settings',ONE_MODEL,
          '--output-format','json','--tools',tools,'--system-prompt',system]
    if tools: args+=['--permission-mode','bypassPermissions'] if os.geteuid()!=0 else ['--allowedTools',tools,'--permission-mode','dontAsk']
    if effort: args+=['--effort',effort]
    if schema: args+=['--json-schema',json.dumps(schema)]
    if max_turns: args+=['--max-turns',str(max_turns)]
    args+=list(add_args)
    last=None; attempt=-1
    while attempt<retries:
        attempt+=1; t0=time.time(); out=err=b''; rc=None; asked=[]; inst=[]; srv=None; env=child_env()
        async with (gate or _nogate):
            home=own_home() if box else None
            now=boxed(await asyncio.to_thread(box) if callable(box) else box,home,args) if box else args  # a folder that is only built when the agent's turn comes
            if not net:
                try: srv=await asyncio.start_server(lambda r,w,a=asked: _refuse(r,w,a),'127.0.0.1',0); port=srv.sockets[0].getsockname()[1]
                except OSError: port=9  # nobody answers there
                env=child_env(offline(port))
                for k in ('CCR_AGENT_PROXY_ENABLED','CCR_UPSTREAM_PROXY_ENABLED'): env.pop(k,None)  # or the claude program opens a way out of its own
            t1=time.time(); fin=tempfile.TemporaryFile(); fin.write(prompt.encode()); fin.seek(0)  # from a file, so the prompt is there at once however busy this program is
            p=await asyncio.create_subprocess_exec(*now,stdin=fin,stdout=asyncio.subprocess.PIPE,
                 stderr=asyncio.subprocess.PIPE,cwd=str(cwd or ROOT),env=env,start_new_session=True,limit=2**26)
            fin.close()
            try:
                out,err=await asyncio.wait_for(p.communicate(),timeout=timeout); rc=p.returncode
            except asyncio.TimeoutError:
                try: os.killpg(p.pid,signal.SIGKILL)
                except ProcessLookupError: pass
                await p.wait(); rc='timeout'
            finally:
                if srv: srv.close()
                if home: inst=await asyncio.to_thread(installed,home); await asyncio.to_thread(shutil.rmtree,home,True)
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
        if asked: rec['asked']=sorted(set(asked))[:20]
        if inst: rec['installed']=inst
        with open(LEDGER,'a') as f: f.write(json.dumps(rec)+'\n')
        last=dict(ok=not bad,result=d.get('result'),structured=d.get('structured_output'),usage=u,secs=secs,error=txt[:800] if bad else None,raw=d,rec=rec)
        if not bad:
            if gate: await gate.ok()
            return last
        low=txt.lower()
        if flagged(d,rc,low): return last  # not asked again in here: whoever called decides, as with an answer that another model took part in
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
