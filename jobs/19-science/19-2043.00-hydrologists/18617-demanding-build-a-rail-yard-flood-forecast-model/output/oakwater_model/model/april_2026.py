"""Estimate for the 18-19 April 2026 storm (river gauge and yard logger both out).
Writes april_2026.json, which the forecast workbook shows.  Not needed by the duty desk."""
from forecast import *
from verify_past_storms import ARCH, IN


def main(m=2000):
    rain = read_rain(IN); river, _ = read_river(IN); pool = read_pool(IN); tide = read_tide(ARCH); rng = np.random.default_rng(42)
    t0, t1, te = (np.datetime64(x, 'h') for x in ('2026-04-18T16', '2026-04-19T02', '2026-04-20T12'))
    H1 = History(rain, river, pool, start=np.datetime64('2025-01-01T00', 'h'), keep=[t0], until=te)
    st, gate = H1.saved[t0]; tf = np.arange(t0 + H, te + H, H); i = np.searchsorted(H1.t, tf); R = H1.R[i]; pet = pet_hourly(tf)
    tn = np.array([tide[x] for x in tf]) - SET['navd88_minus_mllw_ft']
    obs = np.array([river.get(x, np.nan) for x in tf]); k = np.isfinite(obs)
    one = run_river(st, gate, R[:, None, :], H1.T[i], pet)
    off = np.where(tf <= t1, np.nan_to_num(obs - one['purdy'][:, 0]), (obs[k][-1] - one['purdy'][k][-1, 0]) * np.exp(-np.clip((tf - t1) / H, 0, None).astype(float) / 12))
    def yard(R3, q): return yard_level(tn[:, None], q, local_runoff(R3 @ WC))
    qb = one['purdy'] + off[:, None]; yb = yard(R[:, None, :], qb)
    # rain-gauge and model error, then keep the versions that match the dam pool log best
    R3 = R[:, None, :] * np.exp(.10 * rng.normal(size=(1, m, 1)) + .07 * rng.normal(size=(1, m, 3)))
    fa, fb = np.exp(.12 * rng.normal(size=m)), np.exp(.14 * rng.normal(size=m))
    en = run_river(st, gate, R3, H1.T[i], pet, fa, fb); q = en['purdy'] + off[:, None]
    lw = np.zeros(m); pl = []
    for a in sorted(pool):
        if np.datetime64('2026-04-19T06') < a < np.datetime64('2026-04-20T00'):
            x = np.interp(((a - tf[0].astype('datetime64[s]')) / H), np.arange(len(tf)), np.arange(len(tf))); j = int(x); f = x - j
            mod = en['pool'][j] * (1 - f) + en['pool'][j + 1] * f; lw += -.5 * ((mod - pool[a][0]) / .35) ** 2
            pl.append(dict(time=lab(a), obs=pool[a][0], model=float(one['pool'][j, 0] * (1 - f) + one['pool'][j + 1, 0] * f), outflow=float(dam_outflow(np.array([pool[a][0]]), 60.)[0])))
    w = np.exp(lw - lw.max()); w /= w.sum(); pick = rng.choice(m, m, p=w); q = q[:, pick]; y = yard_error(yard(R3, en['purdy'] + off[:, None])[:, pick], rng)
    P = lambda x: [float(v) for v in np.percentile(x, [10, 50, 90])]
    jt = lambda x: [lab(v) for v in np.sort(tf[x.argmax(0)])[[int(.1 * m), m // 2, int(.9 * m)]]]
    rail = SET['tracks'][0]['rail_plan_ft']
    out = dict(best_q=float(qb.max()), best_q_time=lab(tf[qb[:, 0].argmax()]), best_y=float(yb.max()), best_y_time=lab(tf[yb[:, 0].argmax()]),
               q=P(q.max(0)), y=P(y.max(0)), q_times=jt(q), y_times=jt(y), p_over_rail=float((to_plan(y.max(0)) > rail).mean()), y_99=float(np.percentile(y.max(0), 99)),
               tide_peak=float(tn.max()), tide_time=lab(tf[tn.argmax()]), pool=pl, n_eff=float(1 / (w ** 2).sum()), last_gauge=[lab(t1), float(obs[k][-1]), float(one['purdy'][k][-1, 0])],
               rain=[float(x) for x in H1.R[i][:36].sum(0)],
               hourly=[dict(time=str(a), rain=float(r @ ((16.4 * WA + 22 * WB) / 38.4)), tide=float(b), q=float(c), gauge=None if np.isnan(o) else float(o), dam=float(d), pool=float(p), y=float(e), y10=float(f), y90=float(g))
                       for a, r, b, c, o, d, p, e, f, g in zip(tf, R, tn, qb[:, 0], obs, one['out'][:, 0], one['pool'][:, 0], yb[:, 0], np.percentile(y, 10, 1), np.percentile(y, 90, 1))])
    # flow that would be needed, at that tide, to put water over the rail
    T = float(tn[yb[:, 0].argmax() - 1]); qs = np.arange(500, 9000, 10.); lv = yard_level(np.full((2, len(qs)), T), np.repeat(qs[None], 2, 0), np.zeros((2, len(qs))))[1]
    out['q_needed'] = float(np.interp(rail - SET['plan_minus_navd88_ft'], lv, qs)); out['q_needed_low_tide'] = float(np.interp(rail - SET['plan_minus_navd88_ft'], yard_level(np.full((2, len(qs)), -1.), np.repeat(qs[None], 2, 0), np.zeros((2, len(qs))))[1], qs))
    json.dump(out, open(os.path.join(HERE, 'april_2026.json'), 'w'), indent=1)
    return out


if __name__ == '__main__':
    o = main(); print({k: v for k, v in o.items() if k != 'hourly'})
    for r in o['hourly'][4:26]: print(r)
