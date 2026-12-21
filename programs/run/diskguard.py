"""Keep one agent from filling this machine's disk for all the others. Looks every 3 seconds. When less than 3 GB are free, it stops the one agent whose private copy of the disk is the largest,
if that copy is over 5 GB. Only agents started by this machine's own programs are ever stopped; the program then removes the copy and asks the agent again. log: /home/study/diskguard.log
Why: at 17:40 to 17:50Z on 2026-12-11 an inspector on m2 (task 16110) ran docker in its box to test SQL scripts on two real Oracle versions, and its copy of the disk grew to 50 GB in 12 minutes. 7.5 GB were left for the other 16 agents.
usage: setsid nohup python3 diskguard.py > /dev/null 2>&1 < /dev/null &     (start it again after a restart of the machine)"""
import os, pathlib, shutil, signal, subprocess, sys, time
H=pathlib.Path('/home/study'); RUNS=('run2','run3','rep_new','rep_again','regrade_all'); LOG=open(H/'diskguard.log','a',buffering=1); LOW=3e9; BIG=5e9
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
    x=subprocess.run(['du','-sxB1',d],capture_output=True,text=True).stdout.split(); return int(x[0]) if x else 0
say('started'); low=None
while True:
    f=shutil.disk_usage(H).free
    if f<12e9 and (low is None or time.time()-low>600): low=time.time(); s=sorted(((size(h),b) for h,(p,b) in agents().items()),reverse=True)[:3]; say(f'{f/1e9:.1f} GB free; largest:',[(f'{a/1e9:.1f} GB',b.replace(str(H),'')) for a,b in s])
    if f<LOW:
        A=agents(); s=sorted(((size(h),h) for h in A),reverse=True)
        if s and s[0][0]>BIG:
            g,h=s[0]; p,b=A[h]
            if any('unshare' in x for x in cmd(p)[:1]) and h in cmd(p):
                os.kill(p,signal.SIGKILL); say(f'STOPPED agent {p} of {b}: its copy of the disk was {g/1e9:.1f} GB and only {f/1e9:.1f} GB were free')
                for _ in range(40):
                    time.sleep(3)
                    if not os.path.exists(h): break
                say(f'{shutil.disk_usage(H).free/1e9:.1f} GB free now')
        else: say(f'only {f/1e9:.1f} GB free, but no agent of ours holds much:',s[:2]); time.sleep(60)
    time.sleep(3)
