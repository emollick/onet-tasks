"""The second group of demanding tasks that are attempted once more with more time (main thread, 2026-12-12). The first group is in regrade/long, the reasons are in its long_go.py and in notes/design_log.md (13:10 to 13:50 UTC).
A task comes here when its attempt ran out of time in all five goes of its first folder. The same program, assignment, prompts, model, effort and graders as for every other demanding task (run2.py with ONET_LEVEL=hard). Only our own limits differ, and no agent is told of them, as before:
1. An attempt may take six hours at a stretch instead of 70 minutes, and if that is not enough, six more in the same folder. After that it is given up: no new folder.
2. Inspectors, checker and judges may take three hours instead of 40 minutes.
3. No limit on processor time (there is no tidy.py here). A program above 5 GB of memory is stopped (3 GB elsewhere).
It does not copy this machine's ledgers to the shared logs, and it ends by itself when every task is finished or given up.
If an attempt made here finishes, it counts, whatever the one on the task's own machine gives.
usage: as run2.py"""
import asyncio, json, os, pathlib, signal, sys, time
sys.path.insert(0, '/home/study/onetcode')
import common, run_all as R, run2
run2.copy_logs = lambda: None
run2.CODE['long'] = 'attempt up to 6 hours at a stretch, graders up to 3 hours, no limit on processor time (regrade/long2/long_go.py)'
ask = common.run_agent; over = set(); LONG = dict(attempt=21600, inspect=10800, check=10800, judge=10800, left=10800)
async def longer(prompt, **k):
    st = (k.get('meta') or {}).get('stage'); i = (k.get('meta') or {}).get('task')
    if st in LONG: k['timeout'] = LONG[st]
    if st != 'attempt': return await ask(prompt, **k)
    if i in over: raise RuntimeError('given up after two goes of six hours')
    print(time.strftime('%T'), 'attempt begins', i, flush=True); k['retries'] = 1; r = await ask(prompt, **k); print(time.strftime('%T'), 'attempt ended', i, r['ok'], round(r['secs']), 's', (r.get('error') or '')[:200], flush=True)
    if not r['ok']: over.add(i); raise RuntimeError('given up: ' + (r.get('error') or 'out of time')[:300])
    return r
common.run_agent = longer


def reap():
    me = os.getpid(); pp = {}; info = {}
    for p in os.listdir('/proc'):
        if p.isdigit():
            try: s = open(f'/proc/{p}/stat').read(); r = s.rindex(')'); f = s[r + 2:].split(); pp[int(p)] = int(f[1]); info[int(p)] = (s[s.index('(') + 1:r], int(f[21]) * 4096 / 1e9)
            except (OSError, ValueError): pass
    for p, (n, gb) in info.items():
        q = p
        while q and q != me: q = pp.get(q, 0)
        if q == me and p != me and n not in ('claude', 'node', 'unshare') and gb > 5:
            try: os.kill(p, signal.SIGKILL); print(time.strftime('%T'), 'stopped for its memory', n, round(gb, 1), 'GB', flush=True)
            except ProcessLookupError: pass
R.reap = reap


async def main():
    async def end():
        while not R.STOP:
            n = len(json.load(open(R.A.order))); f = R.SH / 'failed' / f'{R.A.name}.jsonl'; lost = len({json.loads(x)['id'] for x in f.read_text().splitlines()}) if f.exists() else 0
            if n and R.STAT['done'] + R.STAT['had'] + lost >= n: R.STOP = True
            await asyncio.sleep(10)
    t = asyncio.create_task(end()); await run2.main(); t.cancel()
asyncio.run(main())
