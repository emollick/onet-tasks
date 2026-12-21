"""Builds one forecast: starts the model from the latest readings, runs the rain and coastal
forecasts as issued, then runs many versions with realistic forecast and model error."""
from floodmodel import *


# ---------------------------------------------------------------- history up to now
class History:
    """Model state and records up to the last hour of observed rain."""

    def __init__(self, rain, river, pool, start=None, keep=(), until=None):
        times = np.array(sorted(rain)); t1 = until or times[-1]
        t0 = max(times[0], (t1 - np.timedelta64(24 * 420, 'h'))) if start is None else start
        self.t = np.arange(t0, t1 + H, H)
        R = np.array([rain.get(t, [np.nan] * 4) for t in self.t], float)
        self.missing = int(np.isnan(R[:, :3]).all(1).sum())
        self.R, self.T = fill_rain(R[:, :3]), np.where(np.isnan(R[:, 3]), 50, R[:, 3])
        pet = pet_hourly(self.t); A, B = self.R @ WA, self.R @ WB
        rehab = np.datetime64(SET['rehab_date_utc'], 'h')
        obs, g = {}, sorted(pool)
        for k in g:
            obs[np.datetime64(np.datetime64(k, 's') + np.timedelta64(1800, 's'), 'h')] = pool[k]
        rv = River(); self.rec = {k: np.zeros(len(self.t)) for k in ('inflow', 'local', 'out', 'pool', 'purdy', 'spill')}
        gate = 60.; self.saved = {}; keep = set(keep)
        self.free_pool = np.full(len(self.t), np.nan)
        for i, t in enumerate(self.t):
            po = None
            if t in obs and t >= rehab:
                el, gg = obs[t]; po = el if not np.isnan(el) else None
                gate = gate if np.isnan(gg) else gg
            r = rv.step(np.array([A[i]]), np.array([B[i]]), pet[i], self.T[i], gate if t >= rehab else -1., po)
            for k in self.rec:
                self.rec[k][i] = r[k][0]
            if t in keep:
                self.saved[t] = (rv.copy(), gate if t >= rehab else -1.)
        self.river, self.gate = rv, gate
        self.PC = self.R @ WC


def fill_rain(R):
    R = R.copy()
    m = np.nanmean(np.where(np.isnan(R).all(1)[:, None], 0, R), axis=1)
    for j, alt in ((2, 1), (0, 1), (1, 0)):
        b = np.isnan(R[:, j]); R[b, j] = np.where(np.isnan(R[b, alt]), m[b], R[b, alt])
    return R


# ---------------------------------------------------------------- forecast rain
def qpf_hourly(files, t_obs, t_end, warn):
    """Hourly forecast rain (in) by gauge after the last observed hour.  Each 6-h amount is
    spread evenly.  Hours before the newest run are taken from the older runs on hand."""
    t = np.arange(t_obs + H, t_end + H, H); R = np.full((len(t), 3), np.nan)
    for p in sorted(files, key=run_time, reverse=True):          # newest first; older only fill gaps
        te, v = read_qpf(p)
        for e, x in zip(te, v):
            k = (t > e - 6 * H) & (t <= e) & np.isnan(R[:, 0]); R[k] = x / 6
    newest = run_time(max(files, key=run_time)) if files else t_obs
    gap = int(np.isnan(R[t <= newest][:, 0]).sum()); tail = int(np.isnan(R[t > newest][:, 0]).sum())
    if gap:
        warn.append(f'{gap} hours between the last observed rain and the newest rain forecast have no rain data at all. '
                    'They were run as dry. Add an up-to-date rain file or the older qpf files.')
    if tail:
        warn.append(f'The rain forecast ends {tail} hours before the coastal forecast. Those hours were run as dry.')
    return t, np.nan_to_num(R)


def fill_gaps(rain, files, t_obs, warn):
    """Hours with no observed rain inside the record: use the newest earlier forecast that covers them."""
    ts = sorted(rain); miss = [t for t in np.arange(ts[-1] - 24 * 30 * H, t_obs + H, H) if t not in rain or all(np.isnan(x) for x in rain[t][:3])]
    if not miss:
        return
    n = 0
    for p in sorted(files, key=run_time, reverse=True):
        te, v = read_qpf(p)
        for t in list(miss):
            k = np.where((t > te - 6 * H) & (t <= te))[0]
            if len(k):
                rain[t] = list(v[k[0]] / 6) + [rain.get(t, [np.nan] * 4)[3]]; miss.remove(t); n += 1
    if n:
        warn.append(f'{n} hours of observed rain are missing. Forecast rain was used for them.')


def rain_members(R, lead0, m, rng, U):
    """Turn the smooth forecast into m plausible storms (total, timing, duration, hourly bursts).
    lead0 = hours from now to the first row of R."""
    n = len(R); w = R.sum(1)
    if w.sum() < .05:
        return np.repeat(R[:, None, :], m, axis=1), np.ones(m)
    t = np.arange(n) + .5; c = (t * w).sum() / w.sum()
    sk = float(np.clip(np.sqrt((c + lead0) / 48), .5, 1.1))      # errors shrink as the storm nears
    z = rng.normal(size=m); tot = np.exp(U['rain_total_sd'] * sk * z)
    D = (U['rain_shift_mean_h'] + U['rain_shift_sd_h'] * rng.normal(size=m)) * min(sk, 1)
    s = np.clip(U['rain_duration_factor'] * np.exp(U['rain_duration_sd'] * rng.normal(size=m) - U['rain_duration_sd'] ** 2 / 2), .2, 1.1)
    e = np.arange(n + 1); cum = np.vstack([np.zeros(3), np.cumsum(R, 0)])
    out = np.empty((n, m, 3)); r = U['rain_hourly_corr']
    nz = np.empty((n, m)); nz[0] = rng.normal(size=m)
    for i in range(1, n):
        nz[i] = r * nz[i - 1] + np.sqrt(1 - r * r) * rng.normal(size=m)
    b = np.exp(U['rain_hourly_sd'] * nz)
    for j in range(m):
        src = c + (e - D[j] - c) / s[j]
        for g in range(3):
            out[:, j, g] = np.diff(np.interp(src, e, cum[:, g]))
    out *= b[:, :, None]
    k = out.sum(0); out *= np.where(k > 0, R.sum(0) / np.maximum(k, 1e-9), 0)[None] * tot[None, :, None]
    out *= np.exp(U['area_split_sd'] * rng.normal(size=(1, m, 3)))
    return out, z


def run_river(state, gate, R3, T, pet, fA=1., fB=1.):
    """R3 hours x members x 3 gauges.  Returns dict of hours x members arrays."""
    m = R3.shape[1]; rv = state.copy(); rv.spread(m); keys = ('inflow', 'local', 'out', 'pool', 'purdy', 'spill')
    o = {k: np.empty(R3.shape[:2]) for k in keys}
    A, B = R3 @ WA, R3 @ WB
    for i in range(len(R3)):
        r = rv.step(A[i], B[i], pet[i], T[i], gate, None, fA, fB)
        for k in keys:
            o[k][i] = r[k]
    return o


def surge_member(v, z):
    lo, mid, hi = v[:, 1][:, None], v[:, 2][:, None], v[:, 3][:, None]
    return np.where(z < 0, mid + z * (mid - lo) / 1.2816, mid + z * (hi - mid) / 1.2816)


def flow_offset(t, river, purdy_hist, t_hist, U):
    """Difference between the newest gauge reading and the model, fading over about 12 h."""
    ks = [k for k in river if k <= t_hist[-1] and k >= t_hist[-1] - 24 * H]
    if not ks:
        return np.zeros(len(t)), None
    k = max(ks); d = river[k] - purdy_hist[np.searchsorted(t_hist, k)]
    return d * np.exp(-((t - k) / H).astype(float) / U['river_update_h']), k


def yard_error(level, rng):
    U = SET['uncertainty']; z = rng.normal(size=level.shape[1])
    sd = np.interp(level, [7, 12], [U['yard_sd_low'], U['yard_sd_high']])
    return level + sd * z


def make_forecast(folder, members=None, seed=20261021, until_pool=None, gate_override=None):
    """Read the inputs folder and return everything the report needs."""
    warn = []; U = SET['uncertainty']; m = members or U['members']; rng = np.random.default_rng(seed)
    rain = read_rain(folder); river, rating = read_river(folder); pool = read_pool(folder); desk = read_desk(folder)
    for t, v in desk['rain'].items():
        k = np.datetime64(t, 'h'); old = rain.get(k, [np.nan] * 4)
        rain[k] = [a if not np.isnan(a) else b for a, b in zip(v, old[:3])] + [old[3]]
    for t, v in desk['river'].items():
        q = v[0]
        if np.isnan(q):
            if v[1] > rating[-1, 0] or v[1] < rating[0, 0]:
                raise InputProblem(f'Gage height {v[1]} ft is outside the rating ({rating[0, 0]:.2f} to {rating[-1, 0]:.2f} ft).')
            q = float(np.interp(v[1], rating[:, 0], rating[:, 1]))
        river[np.datetime64(np.datetime64(t, 's') + np.timedelta64(1800, 's'), 'h')] = q
    for t, v in desk['pool'].items():
        pool[t] = (v[0], v[1])
    qf = glob.glob(os.path.join(folder, 'qpf_2*.csv')); qf = [p for p in qf if re.search(r'qpf_\d{8}_\d{2}Z', os.path.basename(p))]
    cf = glob.glob(os.path.join(folder, 'coastal_2*.csv'))
    if not qf:
        raise InputProblem('No rain forecast file (qpf_YYYYMMDD_HHZ.csv) in the inputs folder.')
    if not cf:
        raise InputProblem('No coastal forecast file (coastal_YYYYMMDD_HHZ.csv) in the inputs folder.')
    q_run, c_file = run_time(max(qf, key=run_time)), max(cf, key=run_time); c_run = run_time(c_file)
    if q_run != c_run:
        warn.append(f'The newest rain forecast ({lab(q_run)}) and coastal forecast ({lab(c_run)}) are from different times.')
    tc, vc = read_coastal(c_file)
    # observed rain: use the unbroken record; readings later than now are ignored
    t_obs = max(k for k in rain if not all(np.isnan(x) for x in rain[k][:3]))
    newest = max(q_run, c_run)
    for nm, d in (('River', desk['river']), ('Pool', desk['pool']), ('Rain', desk['rain'])):
        for k in d:
            if np.datetime64(k, 'h') > newest + 12 * H:
                raise InputProblem(f'Desk_Readings.xlsx, sheet "{nm}": the reading at {lab(k)} is more than 12 hours later than the '
                                   f'newest forecast file ({lab(newest)}). Check the date, or add the new forecast files.')
    fill_gaps(rain, qf, t_obs, warn)
    now = max([t_obs, max(q_run, c_run)] + [np.datetime64(k, 'h') for k in river] + [np.datetime64(k, 'h') for k in pool])
    t_end = tc[-1]
    h = History(rain, river, pool)                                # spin up to the last observed rain
    if h.missing:
        warn.append(f'{h.missing} hours of observed rain are missing inside the record and were run as dry.')
    t_run0 = t_obs
    t, Rf = qpf_hourly(qf, t_obs, t_end, warn)
    hrs = int((now - t_obs) / H)
    if hrs > 3:
        warn.append(f'Observed rain stops {hrs} hours before this run. Forecast rain was used for those hours, so the result '
                    'is less reliable. Add the latest rain_temp_hourly_utc.csv, or type rain into Desk_Readings.xlsx.')
    T = np.interp((t - tc[0]) / H, (tc - tc[0]) / H, vc[:, 4]); pet = pet_hourly(t)
    # pool readings taken after the last observed rain: step to them, then restart from the reading
    later = sorted(k for k in pool if np.datetime64(k, 'h') > t_obs)
    pk = max(pool); p_el, p_gate = pool[pk]; gate = h.gate
    if not np.isnan(p_gate):
        gate = p_gate
    if gate_override is not None:
        gate = gate_override
    if (now - np.datetime64(pk, 'h')) > 12 * H:
        warn.append(f'The last pool reading is from {lab(pk)}. Ask the dam desk for a fresh one.')
    rv0 = h.river; hist_t, hist_q = h.t, h.rec['purdy']
    ts_l = np.array([np.datetime64(k, 'h') for k in later])
    i0 = int((ts_l.max() - t_obs) / H) if len(later) else 0
    if i0:
        pre = np.repeat(Rf[:i0, None, :], 1, axis=1)
        rv = rv0.copy(); A, B = pre @ WA, pre @ WB; qs = []
        for i in range(i0):
            po = [pool[k][0] for k in later if np.datetime64(k, 'h') == t[i] and not np.isnan(pool[k][0])]
            qs.append(rv.step(A[i], B[i], pet[i], T[i], gate, po[-1] if po else None)['purdy'][0])
        rv0 = rv; hist_t = np.r_[hist_t, t[:i0]]; hist_q = np.r_[hist_q, qs]
        PCpre = np.r_[h.PC, (Rf[:i0] @ WC)]
        t, Rf, T, pet = t[i0:], Rf[i0:], T[i0:], pet[i0:]
    else:
        PCpre = h.PC
    # river reading newer than the model start: run the as-issued storm past it, then fade the difference in
    det = run_river(rv0, gate, Rf[:, None, :], T, pet)
    full_t = np.r_[hist_t, t]; full_q = np.r_[hist_q, det['purdy'][:, 0]]
    rk = [k for k in river if k <= now]; kq = max(rk) if rk else None
    off = np.zeros(len(t))
    if kq is None or (now - kq) > 12 * H:
        warn.append('No river reading in the last 12 hours. The forecast runs on rain and the dam alone.')
    if kq is not None and kq in full_t:
        d = river[kq] - full_q[np.searchsorted(full_t, kq)]; lead = ((t - kq) / H).astype(float)
        off = np.where(lead >= 0, d * np.exp(-np.clip(lead, 0, None) / U['river_update_h']), 0)
    tide = np.interp((t - tc[0]) / H, (tc - tc[0]) / H, vc[:, 0])
    sv = np.column_stack([np.interp((t - tc[0]) / H, (tc - tc[0]) / H, vc[:, j]) for j in range(4)])
    nd = SET['navd88_minus_mllw_ft']; npre = 48

    def yard(R3, purdy, surge):
        PC = np.vstack([np.repeat(PCpre[-npre:, None], R3.shape[1], 1), R3 @ WC])
        return yard_level(tide[:, None] + surge - nd, purdy, local_runoff(PC)[npre:])
    det['purdy'] = np.maximum(det['purdy'] + off[:, None], 0)
    det['yard'] = yard(Rf[:, None, :], det['purdy'], sv[:, 2:3])
    # ensemble
    lead0 = float((t[0] - max(q_run, t_obs)) / H) if t[0] > q_run else 0.
    R3, zr = rain_members(Rf, lead0, m, rng, U)
    zc = rng.normal(size=m); fA = np.exp(U['flow_sd'] * zc + U['flow_area_sd'] * rng.normal(size=m)); fB = np.exp(U['flow_sd'] * zc + U['flow_area_sd'] * rng.normal(size=m))
    ens = run_river(rv0, gate, R3, T, pet, fA, fB); ens['purdy'] = np.maximum(ens['purdy'] + off[:, None], 0)
    zs = U['surge_rain_corr'] * zr + np.sqrt(1 - U['surge_rain_corr'] ** 2) * rng.normal(size=m)
    ens['surge'] = surge_member(sv, zs)
    ens['yard'] = yard_error(yard(R3, ens['purdy'], ens['surge']), rng)
    ens['rain'] = R3
    return dict(t=t, det=det, ens=ens, Rf=Rf, tide=tide, surge=sv[:, 1:], warn=warn, now=now, q_run=q_run, c_run=c_run, t_obs=t_obs,
                pool=(pk, p_el), gate=gate, river=(kq, river.get(kq)), hist=h, river_obs=river, pool_obs=pool, offset=off, model_q_at_reading=None if kq is None or kq not in full_t else full_q[np.searchsorted(full_t, kq)])


def lab(t, year=False):
    d = utc_to_local(t); s = d.strftime('%a %b ') + str(d.day) + ', ' + d.strftime('%I:%M %p').lstrip('0').replace(':00', '')
    return s


# ---------------------------------------------------------------- what it means for the yard
def to_plan(navd):
    return navd + SET['plan_minus_navd88_ft']


def track_chances(yard_navd):
    """yard_navd hours x members -> rows of track results."""
    pk = to_plan(yard_navd.max(0)); out = []
    for k in SET['tracks']:
        wet = k['rail_plan_ft']; dam = wet + SET['damage_depth_in'] / 12
        p = float((pk >= dam).mean())
        out.append(dict(k, damage_plan_ft=dam, p_wet=float((pk > wet).mean()), p_damage=p,
                        exp_loss=p * SET['repair_usd'], move_cost=SET['move_usd']))
    return out
