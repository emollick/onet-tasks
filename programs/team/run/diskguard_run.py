"""Keep one agent from filling this machine's disk for all the others. Looks every 3 seconds. When less than 3 GB are free, it first deletes working folders that nobody works in any more (an agent that ran out of time leaves its folder until it is asked again),
and if there are none, it stops the one agent that holds the most, if that is over 5 GB. An agent holds its private copy of the disk (homes/) and its working folder (tasks/.../w or box_...), and both are counted. Both are deleted at once, because the program builds them afresh when it asks the agent again.
Only agents started by this machine's own programs are ever stopped. log: /home/study/diskguard.log
Why: at 17:40 to 17:50Z on 2026-12-11 an inspector on m2 (task 16110) ran docker in its box to test SQL scripts on two real Oracle versions, and its copy of the disk grew to 50 GB in 12 minutes. 7.5 GB were left for the other 16 agents.
Since 2026-12-13 00:30Z (the factory's copy) the working folder counts too: in the night before, an attempt on m13 (demanding 14656) put 58 GB of test databases there, and this program did not see them.
usage: setsid nohup python3 diskguard.py > /dev/null 2>&1 < /dev/null &     (start it again after a restart of the machine)"""
import os, pathlib, shutil, signal, subprocess, sys, time
H=pathlib.Path('/home/study'); RUNS=('run2','run3','rep_new','rep_again','regrade_all'); LOG=open(H/'diskguard.log','a',buffering=1); LOW=3e9; BIG=5e9; OLD=900
def say(*a): print(time.strftime('%m-%d %T',time.gmtime()),*a,file=LOG,flush=True)
def cmd(p):
    try: return open(f'/proc/{p}/cmdline','rb').read().decode(errors='replace').split('\0')
    except OSError: return []
def agents():
    """{home folder: (process number, box)} for the agents of the four programs"""
    out={}
    for r in RUNS:
        try: top=int((H/r/'pid').read_text())
        except (OSError,ValueError): continue
        if not any('run2.py' in x or 'repeat.py' in x or 'regrade.py' in x for x in cmd(top)): continue
        for p in subprocess.run(['pgrep','-P',str(top),'-x','unshare'],capture_output=True,text=True).stdout.split():
            c=cmd(p); h=[x for x in c if x.startswith(f'{H}/{r}/homes/')]; b=[x for x in c if x.startswith(f'{H}/{r}/tasks/')]
            if h: out[h[0]]=(int(p),b[0] if b else '?')
    return out
def size(d):
    x=subprocess.run(['du','-sxB1',d],capture_output=True,text=True).stdout.split() if os.path.isdir(d) else []; return int(x[0]) if x else 0
def held(A): return sorted(((size(h)+size(b),h) for h,(p,b) in A.items()),reverse=True)
def empty():
    """the first folder over 1 GB in which no agent works and nothing has changed for a quarter of an hour"""
    for r in RUNS:
        for q in ('*/*/w','*/*/box_*','*/box_*'):
            for d in (H/r/'tasks').glob(q):
                if not d.is_dir() or size(d)<1e9 or str(d) in {b for p,b in agents().values()}: continue
                x=subprocess.run(['du','-sxB1','--time','--time-style=+%s',d],capture_output=True,text=True).stdout.split()
                if len(x)>2 and time.time()-int(x[1])>OLD: return r,d,int(x[0])
def aside(r,d):
    """takes a folder out of its piece. The new place belongs to this program, and the run's programs delete such folders when they start and this one is gone"""
    t=H/r/'homes'/f'{os.getpid()}.full{time.time_ns()}'
    try: os.rename(d,t); return t
    except OSError as x: say('not moved:',d,repr(x)[:120]); return None
def gone(t): return t is None or shutil.rmtree(t,ignore_errors=True) or not t.exists()
say('started'); low=None
while True:
    f=shutil.disk_usage(H).free
    if f<12e9 and (low is None or time.time()-low>600): low=time.time(); A=agents(); say(f'{f/1e9:.1f} GB free; largest:',[(f'{g/1e9:.1f} GB',A[h][1].replace(str(H),'')) for g,h in held(A)[:3]])
    if f<LOW:
        e=empty(); t=aside(*e[:2]) if e else None
        if t: gone(t); say(f'deleted {e[1]}, where nobody worked any more: {e[2]/1e9:.1f} GB. {f/1e9:.1f} GB were free, now {shutil.disk_usage(H).free/1e9:.1f} GB'); time.sleep(3); continue
        A=agents(); s=held(A)
        if s and s[0][0]>BIG:
            g,h=s[0]; p,b=A[h]; parts=f'{size(h)/1e9:.1f} GB in its copy of the disk, {size(b)/1e9:.1f} GB in its working folder'
            if any('unshare' in x for x in cmd(p)[:1]) and h in cmd(p):
                t=aside(os.path.relpath(h,H).split('/homes/')[0],b) if os.path.isdir(b) else None   # before the agent is stopped, so that this can never take the folder of the next one
                os.kill(p,signal.SIGKILL); say(f'STOPPED agent {p} of {b}: it held {g/1e9:.1f} GB ({parts}), and only {f/1e9:.1f} GB were free')
                for _ in range(40):
                    time.sleep(3)
                    if gone(t) and not os.path.exists(h): break
                say(f'{shutil.disk_usage(H).free/1e9:.1f} GB free now')
        else: say(f'only {f/1e9:.1f} GB free, but no agent of ours holds much:',[(f'{g/1e9:.1f} GB',A[h][1].replace(str(H),'')) for g,h in s[:2]]); time.sleep(60)
    time.sleep(3)
