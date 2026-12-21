"""What a task's questions about time come to: a person's hours from scratch and what is left for a person after the AI (judge4.py), and where the judges left nothing to do although a mistake that matters was confirmed, the minutes to put it right (judge5.py).
The answers sit in the task's record. Tasks finished before the run asked these questions itself (2026-12-11, about 03:35Z) got them afterwards from time4.py, in the shared folder time/; patch() puts those into the records.
In a record: person = [[hours, why] x 3], time = [{left, todo: [[what, minutes], ..], why, reading} x 3], fix = [[[what, minutes], ..] x 3], one entry for each confirmed mistake that matters.

The rule (since 2026-12-12, agreed with the author of the study): no human effort is needed only where the middle judge leaves nothing to do AND no mistake that matters was confirmed. Where one was, the minutes to put it right count as the time left, so "0 minutes" and "no human effort needed" are the same everywhere."""
import json, os, pathlib, statistics as st
from concurrent.futures import ThreadPoolExecutor
import judge4 as J4, judge5 as J5
SHARED = pathlib.Path('/mnt/shared/time'); FIX = pathlib.Path('/mnt/shared/fix')
slim = lambda x: dict(left=x['left'], todo=[[y['what'], y['minutes']] for y in x['todo']], why=x['why'], reading=x['reading'])


def tally(person, time):
    """the middle answers: h hours from scratch, left minutes, share of the time left, how many of the three say nothing is left, minutes of reading; votes from least to most work"""
    h = st.median(x[0] for x in person); V = sorted(([J4.minutes(dict(left=x['left'], todo=[dict(minutes=y[1]) for y in x['todo']]), h), x] for x in time), key=lambda a: a[0])
    return dict(h=h, left=round(V[1][0], 1), share=min(1, V[1][0] / (h * 60)), none=sum(x['left'] == 'nothing' for x in time), again=sum(x['left'] == 'start again' for x in time), reading=st.median(x['reading'] for x in time), votes=V)


def bad(mistakes):
    """the texts of the confirmed mistakes that matter"""
    return [x[0] for x in mistakes if x[1]]


def rule(t, mistakes, fix=None):
    """t (tally) by the rule above. said: what the judges themselves left to do, in minutes. fix: the three answers on the mistakes, from least to most work, where they count. None if such answers are needed and not there yet"""
    t['said'] = t['left']; B = bad(mistakes)
    if t['left'] or not B: return t
    if not fix or any(len(v) != len(B) for v in fix): return None
    F = sorted(([min(t['h'] * 60, sum(m for _, m in v)), v] for v in fix), key=lambda a: a[0]); t.update(left=round(F[1][0], 1), share=min(1, F[1][0] / (t['h'] * 60)), fix=F); assert t['left'] > 0; return t


def asked(r):
    """has somebody said what is left to do, and is it this AI's own work?"""
    return bool(r.get('person') and r.get('time')) and not set(r.get('models') or ()) - {'claude-opus-5-6'}


def of(r):
    """None if nobody has said what is left to do, if another model did part of the work (then it is not this AI's result), or if the minutes for a confirmed mistake are still missing"""
    return rule(tally(r['person'], r['time']), r['mistakes'], r.get('fix')) if asked(r) else None


def free(r):
    """is no human effort needed? By the rule, also where the minutes for a confirmed mistake are not known. None: nobody has said what is left to do"""
    return not tally(r['person'], r['time'])['left'] and not bad(r['mistakes']) if asked(r) else None


_there = {}
def answers(k, i, mistakes):
    """what fix5.py got for the mistakes of one grading: [[[what, minutes], ..] x 3], or None. k: e, h or gdp"""
    if k not in _there: _there[k] = set(os.listdir(FIX / k)) if (FIX / k).exists() else set()
    B = bad(mistakes); n = f'{i}.{J5.key(B)}.json'
    if not B or n not in _there[k]: return None
    return [[[y['what'], y['minutes']] for y in sorted(v['fixes'], key=lambda y: y['mistake'])] for v in json.loads((FIX / k / n).read_text())['votes']]


def mend(k, i, r):
    """put the answers about the mistakes into a record, where they are needed and there. -> whether anything changed"""
    new = False
    for x in [r, *(r.get('twins') or {}).values()]:
        if x is not r and not x.get('time') or not r.get('person') or not r.get('time'): continue
        need = bad(x['mistakes']) and not tally(r['person'], x['time'])['left']; a = answers(k, i, x['mistakes']) if need else None
        if a and x.get('fix') != a: x['fix'] = a; new = True
        elif not need and x.get('fix'): del x['fix']; new = True
    return new


def late():
    """{('e', '16333'): 4200.0}: an attempt that was cut off (by the limit of 70 minutes, or by a call that was refused for too long) goes on in the same folder in its next try, but run.json has the seconds of the last try only. These are the seconds of the tries before it: for a refused call the seconds in which the model was at work, since the rest was waiting"""
    out = {}
    for k, run in (('e', 'run2'), ('h', 'run3')):
        q = SHARED.parent / run / 't_redo'; anew = {n.split('.')[0] for n in os.listdir(q)} if q.exists() else set()  # made again from the start in a folder of its own: the goes of the attempt that was replaced do not count
        for f in pathlib.Path('/mnt/shared/logs').glob(f'{run}/*/ledger*.jsonl'):
            L = {}
            for l in f.read_text(errors='replace').splitlines():
                if '"real:' not in l: continue
                try: x = json.loads(l)
                except ValueError: continue
                x['secs'] = clock(x['secs']); L.setdefault(x['tag'], []).append(x)
            for tag, a in L.items():
                n = max((i for i, x in enumerate(a) if x.get('ok')), default=0); s = 0
                while n and same(a[n - 1], a[n]): n -= 1; s += a[n]['secs'] if a[n].get('rc') == 'timeout' else (a[n].get('api_ms') or 0) / 1000
                if s and (tag.split(':')[1] not in anew or f.parent.name.startswith('m1long')): out[k, tag.split(':')[1]] = s  # m1long: the attempts with six hours (long_in.py), which take the place of ordinary ones
    return out


def clock(s):
    """the clock of m8 was wrong by 183 days for three minutes (2026-12-13, 00:21Z): the true running time of a call that was at work when it jumped (an/fixclock.py puts it into the archives)"""
    return s + 15834053 if s < -1e5 else s - 15834015 if s > 1e6 else s


def same(a, b):
    """did try b go on in the folder of try a? A refusal for too many calls at once does not count as a try; a new folder begins with try 0 and, after a restart of the program, with a longer gap"""
    t, u = a.get('try_') or 0, b.get('try_') or 0; gap = b['t'] - b['secs'] - (b.get('wait') or 0) - a['t']
    return not a.get('ok') and gap < 150 and (t < u or t == u and 'usage limit' in (a.get('err') or '').lower())


def patch(root):
    """root/<e|h>/<id>/rec.json: add the answers that came later. redo/<id>.<k>.json (demanding tasks: redo_h/): estimate k (0 to 2) of a person's hours, made once more; the reason is in the file"""
    redo, more = dict(e={}, h={}), late(); long_ = {n.split('.')[0] for d in (SHARED.parent / 'regrade').glob('long*/t') for n in os.listdir(d)}
    for k in redo:
        for f in (SHARED / ('redo' if k == 'e' else 'redo_h')).glob('*.json'): i, n = f.stem.split('.'); redo[k].setdefault(i, {})[int(n)] = json.loads(f.read_text())
    for k in 'eh':
        d, s = pathlib.Path(root) / k, SHARED / k
        if not d.exists(): continue
        here = set(os.listdir(s)) if s.exists() else set()
        def one(q):
            if q.name not in redo[k] and (k, q.name) not in more and (q / '.timed').exists() and (q / '.timed').stat().st_mtime >= (q / 'rec.json').stat().st_mtime: return 1
            r = json.loads((q / 'rec.json').read_text()); i = q.name; was = json.dumps(r, sort_keys=True)
            if (k, i) in more and r.get('late') != more[k, i]:  # late: the seconds that were added (records with more than 70 minutes got them before 14:40Z on 2026-12-11, when this was not noted yet)
                r['secs'] += more[k, i] - r.get('late', more[k, i] if r['secs'] > 4201 and not (k == 'h' and i in long_) else 0); r['late'] = more[k, i]; print(k, i, 'took', round(r['secs'] / 60), 'minutes with the tries before the last one')
            get = lambda n: json.loads((s / f'{i}.{n}.json').read_text())['votes'] if f'{i}.{n}.json' in here else None
            if not r.get('person') and (v := get('hours')): r['person'] = [[x['hours'], x['why']] for x in v]
            if r.get('person'):
                for n, x in redo[k].get(i, {}).items(): r['person'][n] = [x['hours'], x['why']]
            if not r.get('time') and (v := get('real')): r['time'] = [slim(x) for x in v]
            full = bool(r.get('person') and r.get('time'))
            for n, t in (r.get('twins') or {}).items():
                if 'time' not in t:
                    if v := get(n): t['time'] = [slim(x) for x in v]
                    else: full = False
            if json.dumps(r, sort_keys=True) != was: (q / 'rec.json').write_text(json.dumps(r, ensure_ascii=False))
            if full: (q / '.timed').write_text('')
            return int(bool(r.get('person') and r.get('time')))
        with ThreadPoolExecutor(10) as ex: L = list(ex.map(one, [q for q in d.iterdir() if (q / 'rec.json').exists()]))
        _there.clear(); n = 0; lack = []
        for q in d.iterdir():  # the minutes for confirmed mistakes
            f = q / 'rec.json'
            if not f.exists(): continue
            r = json.loads(f.read_text())
            if mend(k, q.name, r): t = f.stat().st_mtime; f.write_text(json.dumps(r, ensure_ascii=False)); os.utime(f, (t, t)); n += 1
            if asked(r) and not of(r): lack.append(q.name)
        print(k, sum(L), 'of', len(L), 'have the answers about time;', n, 'got minutes for confirmed mistakes,', len(lack), 'still wait for them', sorted(lack, key=int)[:10])
