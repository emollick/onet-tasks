"""Shares the agents out among the stages of the main run AND of the factory: the map's own program (code/pools.py, unchanged) with the factory's stages added behind its own. Only ONE program of this kind may run at a time, on one machine.
usage: pools_all.py [--low 150] [--high 420] [--start 160]      settings as in pools.py. Without --order: run2,new+again,run3,ever,demanding,everyday,gdpval+second+look
A stage gets what it can use, and what is left goes to the next one. So the factory begins by itself, on every machine, when the run has nothing left to begin there, and the last tasks of the run are not held up.
After the main run: --order demanding,everyday,gdpval+second+look does the same for the factory alone. The list of machines is taken from run2/plan.json."""
import asyncio, json, os, pathlib, sys, time
S = pathlib.Path(os.environ.get('FACTORY', '/mnt/shared/factory')); CODE = os.environ.get('ONET_CODE', '/mnt/shared/code')
STAGES = [x for l in (S / 'stages.txt').read_text().splitlines() if l[:1] != '#' for x in l.split()]; big = [x for x in ('demanding', 'everyday') if x in STAGES]; small = [x for x in STAGES if x not in big]
if not any(x.startswith('--order') for x in sys.argv): sys.argv += ['--order', ','.join(['run2', 'new+again', 'run3', 'ever', *big] + (['+'.join(small)] if small else []))]
pathlib.Path('/home/study/probe').mkdir(parents=True, exist_ok=True)   # pools.py keeps its log there
sys.path.insert(0, CODE); import pools
pools.DIR.update({x: S / x for x in STAGES}); ORG = pools.plan
def plan(pool):
    """the machines that take part are those of run2/plan.json, also when the run's own stages are no longer asked for"""
    return ORG(pool)
steer = pools.divide
def divide(total, plans, st):
    if 'run2' not in pools.POOLS: plans = {**plans, 'run2': {m: {k: v for k, v in x.items() if k == 'out'} for m, x in ORG('run2').items()}}
    new = steer(total, plans, st)
    if not pools.A.dry:   # once a minute: a sign of life that the factory's thread can read, pools.json in the factory's folder
        try: part = S / '.pools.json.part'; part.write_text(json.dumps(dict(t=round(time.time()), host=os.uname().nodename, order=pools.A.order, total=total, stages={p: dict(given=sum(new[p].values()), active=sum(s['active'] for s in st[p].values()), left=max([s.get('left') or 0 for s in st[p].values()] or [0]), machines=len(st[p])) for p in pools.POOLS}))); os.replace(part, S / 'pools.json')
        except OSError: pass
    return new
pools.divide = divide
if __name__ == '__main__': print('stages:', pools.ORDER, flush=True); asyncio.run(pools.main())
