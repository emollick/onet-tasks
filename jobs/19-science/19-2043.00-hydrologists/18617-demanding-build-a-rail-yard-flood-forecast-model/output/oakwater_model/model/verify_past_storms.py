"""Re-runs past storms and writes past_storms.json, which the forecast workbook shows.
Not needed by the duty desk.  Run it again only if parameters.json changes (about 3 minutes).
  A. Observed rain in: how good is the river, dam and yard model itself?
  B. Archived rain forecasts in, starting from what was known at the time: how good is the whole
     chain two to three days ahead?  (No past surge forecasts are on file, so B uses the observed tide.)
"""
from forecast import *
ARCH = os.path.join(HERE, 'history')
IN = os.path.join(HERE, '..', 'inputs')


def main(members=400):
    rain = read_rain(IN); river, _ = read_river(IN); pool = read_pool(IN); tide = read_tide(ARCH)
    h, rows = _read(os.path.join(ARCH, 'oakwater_yard_level_events.csv'))
    yd = {}
    for r in rows:
        t = np.datetime64(dt.datetime.strptime(r[1], '%m/%d/%Y %H:%M') + dt.timedelta(hours=5), 'h'); yd[t] = (int(r[0]), float(r[2]))
    h, rows = _read(os.path.join(ARCH, 'qpf_archive_2021_2026.csv')); arch = {}
    for r in rows:
        arch.setdefault(r[0], []).append((np.datetime64(r[1].replace(' ', 'T')[:13], 'h'), [float(x) for x in r[2:5]]))
    t0 = min(rain); runs = {k: np.datetime64(dt.datetime.strptime(k, '%Y%m%d_%HZ'), 'h') for k in arch}
    ap = np.datetime64('2026-04-18T16', 'h')
    print('Running the full record ...')
    # free-running pool (no resetting to the log) so that the test is of the model, not of the readings
    free = History(rain, river, {k: (np.nan, v[1]) for k, v in pool.items()}, start=t0)
    H1 = History(rain, river, pool, start=t0, keep=list(runs.values()) + [ap])
    t = free.t; Q = np.array([river.get(x, np.nan) for x in t]); S = free.rec['purdy']
    tn = np.array([tide.get(x, np.nan) for x in t]) - SET['navd88_minus_mllw_ft']
    lc = local_runoff(free.PC[:, None])
    ym = np.full(len(t), np.nan); ok = ~np.isnan(tn); tt = np.where(ok, tn, 0)
    z = yard_level(tt[:, None], S[:, None], lc)[:, 0]; ym[ok] = z[ok]
    yo = np.array([yd[x][1] if x in yd else np.nan for x in t]); ev = np.array([yd[x][0] if x in yd else 0 for x in t])
    qs = np.where(np.isnan(Q), 0, Q); used = np.zeros(len(t), bool); A = []
    for i in np.argsort(-qs):
        if qs[i] < 900: break
        if used[max(0, i - 36):i + 37].any() or i < 400: used[i] = True; continue
        used[max(0, i - 36):i + 37] = True
        a = slice(max(0, i - 10), i + 11); j = a.start + int(np.argmax(S[a]))
        w = slice(max(0, i - 30), i + 31); yo_, ym_ = (None, None)
        if np.isfinite(yo[w]).any() and np.isfinite(ym[w]).any():
            k = np.isfinite(yo[w]) & np.isfinite(ym[w]); yo_, ym_ = float(yo[w][k].max()), float(ym[w][k].max())
        A.append(dict(peak_time=str(t[i]), obs_q=float(Q[i]), mod_q=float(S[j]), dt=int(j - i), rain48=float((free.R[max(0, i - 48):i + 1] @ ((16.4 * WA + 22 * WB) / 38.4)).sum()),
                      dam='new' if t[i] >= np.datetime64(SET['rehab_date_utc'], 'h') else 'old', obs_y=yo_, mod_y=ym_))
    A.sort(key=lambda d: d['peak_time'])
    Y = []
    for e in sorted(set(ev) - {0}):
        k = (ev == e) & np.isfinite(ym)
        if k.sum() > 40: Y.append(dict(event=int(e), start=str(t[k][0]), obs=float(yo[k].max()), mod=float(ym[k].max()), tide=float(tn[k].max()), q=float(np.nanmax(Q[k]))))
    P = []
    for k in sorted(pool):
        if pool[k][0] > 315 and pool[k][1] > 0:
            i = int((np.datetime64(np.datetime64(k, 's') + np.timedelta64(1800, 's'), 'h') - t[0]) / H); P.append(dict(time=str(k), obs=pool[k][0], mod=float(free.rec['pool'][i])))
    print('Running the archived forecasts ...')
    U = SET['uncertainty']; W = (16.4 * WA + 22 * WB) / 38.4; B = []
    rng = np.random.default_rng(7)
    for k, r0 in sorted(runs.items()):
        te = np.array([a for a, _ in arch[k]]); v = np.array([b for _, b in arch[k]])
        tf = np.arange(r0 + H, te[-1] + H, H); i = np.searchsorted(t, tf); R = np.repeat(v / 6, 6, axis=0); assert len(R) == len(tf)
        st, gate = H1.saved[r0]; pet = pet_hourly(tf); T = H1.T[i]
        off, _ = flow_offset(tf, river, H1.rec['purdy'][:i[0]], t[:i[0]], U)
        det = run_river(st, gate, R[:, None, :], T, pet)['purdy'] + off[:, None]
        R3, zr = rain_members(R, 0, members, rng, U); zc = rng.normal(size=members)
        fa, fb = (np.exp(U['flow_sd'] * zc + U['flow_area_sd'] * rng.normal(size=members)) for _ in 'ab')
        en = np.maximum(run_river(st, gate, R3, T, pet, fa, fb)['purdy'] + off[:, None], 0)
        per = run_river(st, gate, H1.R[i][:, None, :], T, pet)['purdy'] + off[:, None]
        qo = Q[i]; d = dict(run=k, f_rain=float((v @ W).sum()), o_rain=float((H1.R[i] @ W).sum()), obs_q=None, obs_y=None)
        pq = en.max(0)
        d.update(q_issued=float(det.max()), q_perfect=float(per.max()), q10=float(np.percentile(pq, 10)), q50=float(np.percentile(pq, 50)), q90=float(np.percentile(pq, 90)))
        if np.isfinite(qo).all():
            j = int(np.argmax(qo)); d.update(obs_q=float(qo[j]), lead=j + 1, q_rank=float((pq < qo[j]).mean()))
        ok = np.isfinite(yo[i]) & np.isfinite(tn[i])
        if ok.sum() > 40 and k[:8] != '20260417':
            def yy(R_, q): return yard_level(np.where(np.isfinite(tn[i]), tn[i], 0)[:, None], q, local_runoff(R_ @ WC))
            ye = yard_error(yy(R3, en), rng)[ok].max(0); yd_ = yy(R[:, None, :], det)[ok].max()
            d.update(obs_y=float(yo[i][ok].max()), y_issued=float(yd_), y10=float(np.percentile(ye, 10)), y50=float(np.percentile(ye, 50)), y90=float(np.percentile(ye, 90)), y_rank=float((ye < yo[i][ok].max()).mean()))
        B.append(d)
    json.dump(dict(observed_rain=A, yard=Y, pool=P, forecasts=B), open(os.path.join(HERE, 'past_storms.json'), 'w'), indent=1)
    return A, Y, P, B


def _read(p):
    import floodmodel
    return floodmodel._csv(p)


if __name__ == '__main__':
    main(); print('Wrote past_storms.json')
