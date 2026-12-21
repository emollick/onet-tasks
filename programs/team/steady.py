"""Changes a plan.json so that the change stays. The program that shares out the agents (pools_all.py on m1) reads and writes the same files once a minute, and through the network folder it can see an older copy for some seconds. Seen on 2026-12-13 at 06:30Z: a number set by hand was gone a minute later.
steady({file: change}, seconds=80): change(plan) alters the plan in place. It is written, looked at every ten seconds and written again if another program has put the old state back, until it has stood for the given time. Returns how often it had to be written again."""
import json, os, time


def steady(todo, seconds=80, every=10, most=900):
    def need(f, change):
        p = json.loads(f.read_text()); old = json.dumps(p); change(p); new = json.dumps(p)
        if new == old: return False
        t = f.with_name('.plan.steady.part'); t.write_text(new); os.replace(t, f); return True
    again = -1; good = None; t0 = time.time()
    while time.time() - t0 < most:
        try: wrote = [f for f, c in todo.items() if need(f, c)]
        except (OSError, ValueError): wrote = [None]   # half written, or the folder does not answer: look again
        if wrote or good is None: again += bool(wrote) or again < 0; good = time.time()
        elif time.time() - good >= seconds: return max(0, again)
        time.sleep(every)
    raise SystemExit('the change does not stay: look who else writes ' + ', '.join(map(str, todo)))
