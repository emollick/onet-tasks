"""Keep the machine responsive while agents work: long computations started by our agents give way to short commands, and runaways are stopped.
usage: tidy.py <pid file or pid> [...]   (only touches descendants of those processes)"""
import os, sys, time, signal, pathlib
NICE = [(12, 8), (40, 15), (90, 19)]; KILL = 1500  # processor seconds -> niceness; stopped after this much (260 until 06:40Z on 2026-12-11, which cut short ordinary simulations)
KEEP = ('claude', 'node', 'unshare', 'bash', 'sh', 'timeout')
done = {}
def pool(p, n, pp, info, roots):
    """a program, the one of the same name that started it, and that one's other workers. A pool that loses a single worker waits for it for ever, and the agent with it, so they are stopped together"""
    top = p
    while pp.get(top) in info and pp[top] not in roots and info[pp[top]][0] == n: top = pp[top]
    def under(x):
        while x > 1 and x != top: x = pp.get(x, 0)
        return x == top
    return [top] + [x for x in info if x != top and info[x][0] == n and under(x)]
while True:
    roots = set(); gone = set()
    for a in sys.argv[1:]:
        try: roots.add(int(pathlib.Path(a).read_text()) if os.path.exists(a) else int(a))
        except ValueError: pass
    pp = {}; info = {}
    for p in os.listdir('/proc'):
        if p.isdigit():
            try:
                s = open(f'/proc/{p}/stat').read(); r = s.rindex(')'); f = s[r + 2:].split(); pp[int(p)] = int(f[1]); info[int(p)] = (s[s.index('(') + 1:r], (int(f[11]) + int(f[12])) / 100, int(f[16]), f[19])
            except (OSError, ValueError): pass
    for p, (n, cpu, nice, born) in info.items():
        if n in KEEP or cpu < NICE[0][0] or p in gone: continue
        q = p
        while q > 1 and q not in roots: q = pp.get(q, 0)
        if q not in roots or p in roots: continue
        want = max(v for s, v in NICE if cpu >= s)
        try:
            if cpu > KILL:
                g = pool(p, n, pp, info, roots); gone |= set(g); print(time.strftime('%T'), 'stopped', n, round(cpu), 's', f'and {len(g) - 1} with it' if len(g) > 1 else '', flush=True)
                for x in g:
                    try: os.kill(x, signal.SIGKILL)
                    except (ProcessLookupError, PermissionError): pass
            elif nice < want:
                for x in os.listdir(f'/proc/{p}/task'): os.setpriority(os.PRIO_PROCESS, int(x), want)  # every thread; a program's own number means its first one only
        except (ProcessLookupError, PermissionError, FileNotFoundError): pass
    time.sleep(2)
