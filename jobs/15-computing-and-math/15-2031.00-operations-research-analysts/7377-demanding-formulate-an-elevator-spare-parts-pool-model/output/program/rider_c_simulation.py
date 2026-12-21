"""Independent check of the Rider C model by simulation.

Plays out each request on the real van timetable, first come first served, with repair times drawn from the
repair order record and with the dated departures of the ML-84 cars, and measures the waiting directly.
It does not use the Poisson formulas of rider_c_model.py; only the inputs are shared.

Run:  python3 rider_c_simulation.py INPUT_FOLDER PLAN.csv [REPLICATIONS]
"""
import sys
import numpy as np, pandas as pd
from rider_c_model import Model, LOC, VAN, YEARS, HRS, FINAL_BUY


def van_receipt(t, name):
    """Receipt at a stockroom of a unit ready at the Depot at time t (hours from Monday 0:00)."""
    days, rec = VAN[name]
    dep = np.sort(np.array([d * 24 + 6 for d in days] + [days[0] * 24 + 6 + 168.]))
    t = np.asarray(t, float); fin = np.isfinite(t); out = np.full(t.shape, np.inf)
    wk = np.floor(t[fin] / 168); x = t[fin] - wk * 168
    out[fin] = wk * 168 + dep[np.searchsorted(dep, x)] + rec - 6
    return out


def kth(avail, stock, t):
    """Time at which each request is met: request k is met by the (k - stock)th unit to arrive."""
    a = np.sort(avail); k = np.arange(len(t)) - stock; w = t.copy(); ok = k >= 0
    w[ok] = np.maximum(t[ok], a[k[ok]]); return w


def simulate(m, S, reps=2000, seed=14, start_up=False, order_date='2026-06-10'):
    """start_up=False: full pool in place (the planning basis). start_up=True: on 1 July 2026 only the owned units are
    there; units at a shop come back over the following weeks and bought units one purchase lead time after order_date."""
    rng = np.random.default_rng(seed); T0 = YEARS[0][0]; warm = 0. if start_up else 365 * 24.
    wd = T0.weekday() * 24.                                         # 1 July 2026 is a Wednesday
    ye = [(y[1] - T0).days * 24. for y in YEARS]; ys = [0.] + ye[:-1]
    end = np.array([min((l - T0).days * 24., ye[-1]) for l in m.leave])
    buy = m.buy(S); opening = (T0 - pd.Timestamp(order_date)).days
    done = m.ro[m.ro.outcome != 'Open'].copy(); done['days'] = (done.date_closed - done.date_removed_from_car).dt.days
    tot = np.zeros((reps, 3)); wait = np.zeros((reps, 5, 3)); C = len(m.cars); week = np.zeros((reps, 3))
    mates = [c for c in range(C) if m.partner[c] > c]
    for rep in range(reps):
        iv = [[] for _ in range(C)]
        for i, p in enumerate(m.P):
            if not m.oos[i]: continue
            cs = np.where(m.U[:, i] > 0)[0]; s0 = 0. if p == FINAL_BUY else -warm
            n = rng.poisson(m.lam[i] * (end[cs] - s0) / HRS); who = np.repeat(cs, n)
            if len(who) == 0: continue
            t = s0 + rng.random(len(who)) * (end[who] - s0); o = np.argsort(t); t = t[o]; who = who[o]
            if m.repairable[i]:
                days = rng.choice(done[done.part_no == p].days.values, len(t)) + rng.random(len(t)) - .5
                cond = rng.random(len(t)) < m.pc[i]
                back = t + 24 * (days + np.where(cond, np.inf if p == FINAL_BUY else m.lead_days[i], 0.))
            else: back = t + 24 * m.lead_days[i]
            if start_up:
                lead = 21. if p == FINAL_BUY else m.lead_days[i]
                shop = m.owned[i] - m.owned_serviceable[i]
                first = np.r_[np.zeros(m.owned_serviceable[i]), np.full(buy[i], max(lead - opening, 0.) * 24),
                              rng.random(shop) * m.L[i] * 24]
                fills = np.repeat(np.arange(5), np.r_[0, S[i, 1:]])            # opening stock of the stockrooms
                tt = np.r_[np.zeros(len(fills)), t]; dest = np.r_[fills, m.reg[who]]
                iss = kth(np.r_[first, back], 0, tt); met = iss[len(fills):].copy()
                for r in range(1, 5):
                    k = m.reg[who] == r
                    if k.any():
                        z = iss[dest == r]                                     # opening units already on the shelf count as time 0
                        met[k] = kth(np.where(z == 0, 0., van_receipt(z + wd, LOC[r]) - wd), 0, t[k])
            else:
                issue = kth(back, S[i, 0], t); met = issue.copy()
                for r in range(1, 5):
                    k = m.reg[who] == r
                    if k.any(): met[k] = kth(van_receipt(issue[k] + wd, LOC[r]) - wd, S[i, r], t[k])
            for c, a, b in zip(who, t, np.minimum(met, end[who])):
                if b > a: iv[c].append((a, b))
        merged = []
        for c in range(C):
            out = []
            for a, b in sorted(iv[c]):
                if b <= 0: continue
                a = max(a, 0.)
                if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
                else: out.append([a, b])
            merged.append(out)
            for a, b in out:
                for y in range(3): wait[rep, m.reg[c], y] += max(min(b, ye[y]) - max(a, ys[y]), 0)
        for c in range(C):
            if m.cars.type[c] != 'Passenger': continue
            d = m.partner[c]; both_until = min(end[c], end[d]) if d >= 0 else 0.
            for a, b in merged[c]:
                if b - max(a, both_until) > 168: week[rep, min(int(a // 8766), 2)] += 1     # outages over a week
                for y in range(3):
                    lo, hi = max(a, ys[y]), min(b, ye[y])
                    if hi <= lo: continue
                    sole = max(hi - max(lo, both_until), 0); pr = (hi - lo) - sole
                    tot[rep, y] += sole + (pr * m.down[d] if d >= 0 else 0)
        for c in mates:
            d = m.partner[c]
            for a, b in merged[c]:
                for e, f in merged[d]:
                    for y in range(3): tot[rep, y] += max(min(b, f, ye[y]) - max(a, e, ys[y]), 0)
    hrs = np.array([(y[1] - y[0]).days * 24. for y in YEARS])
    av = 1 - wait / (m.N * hrs)                                     # [run, region, year]
    return dict(los=tot, avail=av, week=week)


if __name__ == '__main__':
    m = Model(sys.argv[1]); d = pd.read_csv(sys.argv[2], index_col=0)
    S = d[LOC].values.astype(int); reps = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    e = m.evaluate(S)
    for label, su in (('FULL POOL IN PLACE (planning basis)', False), ('WITH START-UP: orders placed 10 June 2026', True)):
        x = simulate(m, S, reps, start_up=su); yr = x['los'].sum(1) / 3; av = x['avail'].mean(0)
        print(label)
        print(f'  Loss-of-Service Hours per year: formulas {e["los"]/3:,.0f}; simulation {yr.mean():,.0f} '
              f'(+/- {1.96*yr.std()/np.sqrt(reps):,.0f}, 95 % sampling margin, {reps} runs)')
        print('  By contract year: formulas', e['los_year'].round(0), 'simulation', x['los'].mean(0).round(0))
        print(f'  One three-year run in ten is below {np.percentile(yr,10):,.0f} and one in ten above {np.percentile(yr,90):,.0f}')
        print('  Outages longer than a week, per year:', x['week'].mean(0).round(2))
        print('  Parts Availability %: formulas | simulation | chance that the measured year reaches 99.3 %')
        for r, l in enumerate(LOC):
            print(f'    {l:13s}', (100*e['avail'][r]).round(2), (100*av[r]).round(2), (100*(x['avail'][:, r] >= .993).mean(0)).round(0))
