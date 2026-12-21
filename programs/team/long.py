"""The factory for tasks with very long computations: the same program (factory.py), prompts, model, effort, reviewers and graders. Only our own limits differ, and no agent is told of them, as everywhere else:
1. The AI that revises may take six hours at a stretch instead of 70 minutes, and has two goes.
2. Reviewers, graders and the comparison may take three hours instead of 40 minutes, because they may want to run the models again.
3. No limit on processor time: long.sh starts no calm.py. A program above 5 GB of memory is stopped (3 GB elsewhere).
Why: such tasks ran out of time again and again in the main run, and a program that calm.py stops after 25 minutes of processor time leaves its agent waiting for nothing. The run gave the worst of them one long attempt with these limits (regrade/long/long_go.py), so their revision has the same.
Which tasks: longlist.py, by a sign that says nothing about grades. Decided on 2026-12-12 at 18:20Z, before the factory had begun.
usage: as factory.py"""
import asyncio, os, signal, sys, time
import factory as F
R = F.R; LIMIT = {4200: 21600, 2400: 10800}; F.MADE['long'] = 'revision up to 6 hours at a stretch, reviewers and graders up to 3, no limit on processor time (long.py)'


def longer(ask):
    async def run_agent(prompt, **k):
        k['timeout'] = LIMIT.get(k.get('timeout'), k.get('timeout')); k['retries'] = min(1, k.get('retries', 1)) if (k.get('meta') or {}).get('stage') == 'revise' else min(2, k.get('retries', 2)); return await ask(prompt, **k)
    return run_agent
F.common.run_agent = longer(F.common.run_agent); F.write = longer(F.write)   # factory.py and run2.py look these up at every call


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
if __name__ == '__main__': asyncio.run(F.main())
