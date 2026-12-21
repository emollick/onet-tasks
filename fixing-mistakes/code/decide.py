"""The decision rule of plan/plan_v1.md (with point 3 of plan/additions.md), applied to what analyse.py --json wrote. usage: decide.py results.json [results_of_the_third_round.json]
For A and T the same four points are shown for information; the plan decides only on the factory (F2, else F1)."""
import json, sys
X = json.load(open(sys.argv[1]))
if len(sys.argv) > 2: X.update({k + ', third round': o for k, o in json.load(open(sys.argv[2])).items()})
yes = lambda b: 'yes' if b else 'NO'
def points(o, v):
    """the four points for version v: [(holds, what it rests on)]"""
    x = o['versions'][v]; base = o['versions']['O']['levels']['matter']; m, lo, hi = x['diff']['matter']; f = x['diff']['free']; ra, rs = x['ratio'], x['strict_ratio']; ok = lambda r, k: r >= 2 if r is not None else x['trace'][k] > 0; s = o.get(f'outside_{v}')
    P = [(m <= -.2 * base and hi is not None and hi < 0, f'mistakes that matter {base:.2f} -> {base + m:.2f}, {100 * m / base:+.0f}%, interval of the difference {lo:+.2f} to {hi:+.2f}'),
         (f[0] >= 5, f"no human effort {o['versions']['O']['levels']['free']:.0f}% -> {x['levels']['free']:.0f}%, {f[0]:+.1f} points ({f[1]:+.1f} to {f[2]:+.1f})"),
         (ok(ra, 'fixed') and ok(rs, 'strict_fixed'), f"put right for each new one: {'no new one' if ra is None else f'{ra:.1f}'}, strict {'no new one' if rs is None else f'{rs:.1f}'}")]
    P.append((None, 'no votes of outside judges') if not s else (s['net'][1] is not None and s['net'][1] > 0, f"outside judges: {s['new']} votes for it, {s['old']} for the first try, {s['equal']} equal; new minus first per piece {s['net'][0]:+.2f}" + ('' if s['net'][1] is None else f" ({s['net'][1]:+.2f} to {s['net'][2]:+.2f})") + f", on {s['pieces']} of {o['pieces']} pieces")); return P
zero = lambda t: t[1] is None or t[1] <= 0 <= t[2]
for lv, o in X.items():
    print(f"\n# {lv}, {o['pieces']} of {o['of']} pieces"); W = {}
    for v in ('F3', 'F2', 'F1', 'T', 'A'):
        if v not in o['versions']: continue
        P = points(o, v); W[v] = all(p[0] for p in P); print(f"{v}: " + ('ALL FOUR HOLD' if W[v] else 'the three that need no outside judge hold' if all(p[0] for p in P[:3]) and P[3][0] is None else 'does not work' if v[0] == 'F' else 'not all four hold'))
        for k, (a, b) in enumerate(P, 1): print(f"   {k}. {'?' if a is None else yes(a)}  {b}")
    b = o['between']; q = b.get('F2-F1'); better = q and ((not zero(q['matter']) and q['matter'][0] < 0) or (not zero(q['free']) and q['free'][0] > 0))
    if q: print(f"second round: no human effort {q['free'][0]:+.1f} points ({q['free'][1]:+.1f} to {q['free'][2]:+.1f}), mistakes {q['matter'][0]:+.2f} ({q['matter'][1]:+.2f} to {q['matter'][2]:+.2f}) -> " + ('clearly better than one round: a third round is tried' if better else 'not clearly better than one round'))
    q = b.get('F3-F2')
    if q: third = (not zero(q['matter']) and q['matter'][0] < 0) or (not zero(q['free']) and q['free'][0] > 0); print(f"third round: no human effort {q['free'][0]:+.1f} points ({q['free'][1]:+.1f} to {q['free'][2]:+.1f}), mistakes {q['matter'][0]:+.2f} ({q['matter'][1]:+.2f} to {q['matter'][2]:+.2f}) -> " + ('clearly better than two rounds' + ('' if W.get('F3') else ', but the four points do not all hold for it') if third else 'not clearly better than two rounds'))
    q = b.get('F1-A')
    if q: print(f"factory against another look: no human effort {q['free'][0]:+.1f} points ({q['free'][1]:+.1f} to {q['free'][2]:+.1f}), mistakes {q['matter'][0]:+.2f} ({q['matter'][1]:+.2f} to {q['matter'][2]:+.2f}) -> " + ('another look does as well: SAY THIS FIRST' if zero(q['free']) and zero(q['matter']) else 'they differ'))
    print('to extend:', ('F2' if W.get('F2') and better else 'F1' if W.get('F1') else 'F2 (F1 does not hold on its own)' if W.get('F2') else 'nothing'))
