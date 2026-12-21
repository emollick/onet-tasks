"""Minutes of attempts that needed more than one go. A go that was cut off by the limit of 70 minutes, or that the service broke off, goes on in the same folder, but run.json holds the last go only. The same rule as code/times.py of the thread that runs the experiment.
usage: late.py <working folder> [folder with the ledgers]     Writes late.json: {"e16333": {"secs": 4200.0, "goes": 2, "cut": 1, "broken": 0}}"""
import json, pathlib, sys
W = pathlib.Path(sys.argv[1]).resolve(); LOGS = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/mnt/shared/logs'); out = {}


def same(a, b):
    """did try b go on in the folder of try a? A refusal for too many calls at once does not count as a try, and a new folder begins with try 0"""
    t, u = a.get('try_') or 0, b.get('try_') or 0; gap = b['t'] - b['secs'] - (b.get('wait') or 0) - a['t']
    return not a.get('ok') and gap < 150 and (t < u or t == u and 'usage limit' in (a.get('err') or '').lower())


for l, run in dict(e='run2', h='run3', a='rep_again', n='rep_new').items():
    for f in LOGS.glob(f'{run}/*/ledger*.jsonl'):
        L = {}
        for x in f.read_text(errors='replace').splitlines():
            if '"real:' not in x: continue
            try: x = json.loads(x)
            except ValueError: continue
            L.setdefault(x['tag'].split(':')[1], []).append(x)
        for i, a in L.items():
            n = max((k for k, x in enumerate(a) if x.get('ok')), default=0); s = dict(secs=0, goes=1, cut=0, broken=0)
            while n and same(a[n - 1], a[n]):
                n -= 1; cut = a[n].get('rc') == 'timeout'; s['secs'] += a[n]['secs'] if cut else (a[n].get('api_ms') or 0) / 1000; s['goes'] += 1; s['cut' if cut else 'broken'] += 1
            if s['goes'] > 1: out[f'{l}{i}'] = s
(W / 'late.json').write_text(json.dumps(out, sort_keys=True)); print(len(out), 'attempts needed more than one go:', ', '.join(f'{k} {round(x["secs"] / 60)} minutes before the last' for k, x in sorted(out.items())))
