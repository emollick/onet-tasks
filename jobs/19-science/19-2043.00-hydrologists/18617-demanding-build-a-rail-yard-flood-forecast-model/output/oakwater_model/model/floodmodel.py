"""Oakwater Yard flood model: rain, river, dam and tide to water level at the yard.

Needs only Python 3.9+, numpy and openpyxl.  All times inside the code are UTC
(numpy datetime64, hours).  Rain is "hour ending".  Levels are ft NAVD88 unless a
name says "plan" (yard plan Y-114, NGVD 1929).

Chain of calculation
  1. Rain (3 gauges) -> average rain on area A (above Silver Kill Dam), B (dam to
     Purdy Avenue) and C (Purdy Avenue to the yard), using the basin-data weights.
  2. Soil-moisture account -> runoff -> hydrograph, hour by hour, for A and B.
  3. A goes through Silver Kill Dam (storage, gate, spillway table of SK-23-041),
     starting from the latest pool reading and gate setting.
  4. Dam outflow, delayed about 2 h, plus B = river flow at Purdy Avenue.
  5. River flow + local runoff C + tide and surge -> water level at the throat culvert.
"""
import csv, datetime as dt, glob, json, os, re
import numpy as np
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
CFS_PER_IN = 645.33            # 1 in/h over 1 sq mi, in cfs
H = np.timedelta64(1, 'h')


class InputProblem(Exception):
    """Raised with a plain-language message the desk can act on."""


# ---------------------------------------------------------------- times
def _dst(d):
    """True if local (New York) clock datetime d is on daylight time."""
    mar = dt.datetime(d.year, 3, 8, 2); mar += dt.timedelta(days=(6 - mar.weekday()) % 7)
    nov = dt.datetime(d.year, 11, 1, 2); nov += dt.timedelta(days=(6 - nov.weekday()) % 7)
    return mar <= d < nov


def local_to_utc(d):
    return np.datetime64(d + dt.timedelta(hours=4 if _dst(d) else 5), 's')


def utc_to_local(t):
    d = np.datetime64(t, 's').astype(dt.datetime)
    e = d - dt.timedelta(hours=4)
    return e if _dst(e) else d - dt.timedelta(hours=5)


def tz_name(t):
    return 'EDT' if _dst(np.datetime64(t, 's').astype(dt.datetime) - dt.timedelta(hours=4)) else 'EST'


def parse_dt(s):
    s = str(s).strip()
    for f in ('%Y-%m-%d %H:%M', '%Y-%m-%d %H:%M:%S', '%m/%d/%Y %H:%M', '%Y-%m-%dT%H:%M', '%m/%d/%y %H:%M'):
        try:
            return dt.datetime.strptime(s, f)
        except ValueError:
            pass
    raise InputProblem(f'I cannot read this as a date and time: "{s}". Use the form 2026-10-23 14:00.')


def _num(v):
    try:
        x = float(v)
        return x
    except (TypeError, ValueError):
        return np.nan


def _csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = [r for r in csv.reader(f) if r and not r[0].lstrip().startswith('#') and any(c.strip() for c in r)]
    return [c.strip() for c in rows[0]], rows[1:]


# ---------------------------------------------------------------- settings
def load_json(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return json.load(f)


PAR = load_json('parameters.json')
SET = load_json('settings.json')
DAM = np.array(SET['dam_table'], float)            # el, storage, gate60, gate100, spillway
EL, ST, Q60, Q100, SPILL = DAM.T
WA, WB, WC = (np.array(SET['rain_weights'][k]) for k in 'ABC')
PET = np.array(SET['pet_in_per_month'])


# ---------------------------------------------------------------- input files
def run_time(path):
    m = re.search(r'(\d{8})_(\d{2})Z', os.path.basename(path))
    if not m:
        raise InputProblem(f'The file name {os.path.basename(path)} has no run time in it. '
                           'It should look like qpf_20261022_00Z.csv.')
    return np.datetime64(dt.datetime.strptime(m.group(1) + m.group(2), '%Y%m%d%H'), 'h')


def read_rain(folder):
    """Observed hourly rain and temperature, merged from every rain_temp*.csv."""
    files = sorted(glob.glob(os.path.join(folder, 'rain_temp*.csv')), key=os.path.getmtime)
    if not files:
        raise InputProblem('No observed rain file (rain_temp_hourly_utc.csv) in the inputs folder.')
    d = {}
    for p in files:
        h, rows = _csv(p)
        ix = [h.index(c) for c in ('time_utc', 'CBH_in', 'MRF_in', 'PUR_in', 'MRF_temp_F')]
        for r in rows:
            d[np.datetime64(r[ix[0]].replace(' ', 'T')[:13], 'h')] = [_num(r[i]) for i in ix[1:]]
    return d


def read_river(folder):
    files = sorted(glob.glob(os.path.join(folder, 'siwanoy_river*.csv')), key=os.path.getmtime)
    out, pairs = {}, []
    for p in files:
        h, rows = _csv(p)
        a, z, q, g = (h.index(c) for c in ('datetime', 'tz', 'discharge_cfs', 'gage_ht_ft'))
        for r in rows:
            x = _num(r[q])
            if np.isnan(x):
                continue
            d = dt.datetime.strptime(r[a].strip(), '%Y-%m-%d %H:%M')
            t = np.datetime64(d + dt.timedelta(hours=4 if r[z].strip() == 'EDT' else 5), 'h')
            out[t] = x
            pairs.append((_num(r[g]), x))
    pairs = np.array(sorted(pairs)) if pairs else np.zeros((0, 2))
    return out, pairs


def read_pool(folder):
    """List of (utc time, pool el, gate %) sorted by time, from every *pool_log*.xlsx."""
    out = {}
    for p in sorted(glob.glob(os.path.join(folder, '*pool_log*.xlsx')), key=os.path.getmtime):
        ws = openpyxl.load_workbook(p, data_only=True, read_only=True).worksheets[0]
        for r in ws.iter_rows(values_only=True):
            if r and isinstance(r[0], dt.datetime) and isinstance(r[1], dt.time) and isinstance(r[2], (int, float)):
                out[local_to_utc(dt.datetime.combine(r[0].date(), r[1]))] = (float(r[2]), float(r[3] if r[3] is not None else np.nan))
    return out


def read_tide(folder):
    out = {}
    for p in glob.glob(os.path.join(folder, 'mamaquid*.csv')):
        h, rows = _csv(p)
        for r in rows:
            x = _num(r[2])
            if not np.isnan(x):
                out[np.datetime64(r[1].replace(' ', 'T')[:13], 'h')] = x
    return out


def read_desk(folder):
    """Readings typed by the duty desk in Desk_Readings.xlsx (local clock time)."""
    p = os.path.join(folder, 'Desk_Readings.xlsx')
    res = dict(river={}, pool={}, rain={})
    if not os.path.exists(p):
        return res
    wb = openpyxl.load_workbook(p, data_only=True)

    def when(a, b, sheet, i):
        if isinstance(a, str):
            try:
                a = dt.datetime.strptime(a.strip(), '%Y-%m-%d')
            except ValueError:
                try:
                    a = dt.datetime.strptime(a.strip(), '%m/%d/%Y')
                except ValueError:
                    raise InputProblem(f'Desk_Readings.xlsx, sheet "{sheet}", row {i}: I cannot read the date "{a}".')
        if isinstance(b, dt.datetime):
            b = b.time()
        if isinstance(b, (int, float)) and 0 <= b < 1:
            b = (dt.datetime(2000, 1, 1) + dt.timedelta(days=float(b))).time()
        if isinstance(b, str):
            for f in ('%H:%M', '%I:%M %p', '%I %p', '%I:%M%p'):
                try:
                    b = dt.datetime.strptime(b.strip().upper(), f).time(); break
                except ValueError:
                    pass
        if not isinstance(a, dt.datetime) or not isinstance(b, dt.time):
            raise InputProblem(f'Desk_Readings.xlsx, sheet "{sheet}", row {i}: the date or time is missing or '
                               'not readable. Use a date such as 10/23/2026 and a time such as 14:00.')
        return local_to_utc(dt.datetime.combine(a.date(), b))

    for name, key in (('River', 'river'), ('Pool', 'pool'), ('Rain', 'rain')):
        if name not in wb.sheetnames:
            continue
        for i, r in enumerate(wb[name].iter_rows(min_row=5, max_col=5, values_only=True), 5):
            if not r or all(c is None for c in r[2:5]):
                continue
            t = when(r[0], r[1], name, i)
            v = [_num(c) for c in r[2:5]]
            if key == 'pool' and not (300 <= v[0] <= 330):
                raise InputProblem(f'Desk_Readings.xlsx, sheet "Pool", row {i}: pool elevation {r[2]} is outside 300 to 330 ft.')
            if key == 'pool' and not np.isnan(v[1]) and not (0 <= v[1] <= 100):
                raise InputProblem(f'Desk_Readings.xlsx, sheet "Pool", row {i}: gate opening {r[3]} is not between 0 and 100 percent.')
            if key == 'river' and np.isnan(v[0]) and np.isnan(v[1]):
                raise InputProblem(f'Desk_Readings.xlsx, sheet "River", row {i}: no flow or gage height.')
            if key == 'river' and v[0] < 0:
                raise InputProblem(f'Desk_Readings.xlsx, sheet "River", row {i}: flow cannot be negative.')
            if key == 'rain' and any(x < 0 or x > 6 for x in v if not np.isnan(x)):
                raise InputProblem(f'Desk_Readings.xlsx, sheet "Rain", row {i}: hourly rain must be 0 to 6 inches.')
            res[key][t] = v
    return res


def read_qpf(path):
    h, rows = _csv(path)
    need = ('valid_end_utc', 'CBH_qpf_in', 'MRF_qpf_in', 'PUR_qpf_in')
    if any(c not in h for c in need):
        raise InputProblem(f'{os.path.basename(path)} does not have the usual column names.')
    ix = [h.index(c) for c in need]
    t = np.array([np.datetime64(r[ix[0]].replace(' ', 'T')[:13], 'h') for r in rows])
    v = np.array([[_num(r[i]) for i in ix[1:]] for r in rows])
    if np.isnan(v).any() or (v < 0).any() or (v > 12).any():
        raise InputProblem(f'{os.path.basename(path)} has a missing or impossible rain amount.')
    if len(t) > 1 and not (np.diff(t) == 6 * H).all():
        raise InputProblem(f'{os.path.basename(path)} should have one line every 6 hours, with none missing.')
    return t, v


def read_coastal(path):
    h, rows = _csv(path)
    need = ('time_utc', 'tide_ft_mllw', 'surge_p10_ft', 'surge_p50_ft', 'surge_p90_ft')
    if any(c not in h for c in need):
        raise InputProblem(f'{os.path.basename(path)} does not have the usual column names.')
    ix = [h.index(c) for c in need]
    k = h.index('mrf_temp_F') if 'mrf_temp_F' in h else None
    t = np.array([np.datetime64(r[ix[0]].replace(' ', 'T')[:13], 'h') for r in rows])
    v = np.array([[_num(r[i]) for i in ix[1:]] + [_num(r[k]) if k is not None else 50.0] for r in rows])
    if np.isnan(v).any():
        raise InputProblem(f'{os.path.basename(path)} has a missing value.')
    if len(t) > 1 and not (np.diff(t) == H).all():
        raise InputProblem(f'{os.path.basename(path)} should have one line every hour, with none missing.')
    return t, v


# ---------------------------------------------------------------- river model
def pet_hourly(times):
    out = np.empty(len(times))
    w = np.clip(np.sin((np.arange(24) - 6) / 12 * np.pi), 0, None); w /= w.sum()
    for i, t in enumerate(times):
        d = (np.datetime64(t, 's') - np.timedelta64(5, 'h')).astype(dt.datetime)
        dim = (dt.date(d.year + d.month // 12, d.month % 12 + 1, 1) - dt.date(d.year, d.month, 1)).days
        out[i] = PET[d.month - 1] / dim * w[d.hour]
    return out


class Basin:
    """Soil store (variable saturated area) + three quick reservoirs + interflow + groundwater."""

    def __init__(self, which, m=1):
        p = PAR['runoff']; A = which == 'A'
        self.area = SET['area_sq_mi'][which]
        self.fimp = p['fA'] if A else p['fB']
        self.Sm = p['Smax'] * (1 if A else p['smax_B_ratio'])
        self.fi = p['fi_A'] if A else p['fi']
        self.Kq = p['KqA'] if A else p['KqB']
        self.p = p
        self.S = np.full(m, self.Sm * .5); self.snow = np.zeros(m)
        self.c = np.zeros((3, m)); self.i = np.zeros((2, m)); self.gb = np.full(m, .3)

    def spread(self, m):
        for k in ('S', 'snow', 'gb'):
            setattr(self, k, np.repeat(getattr(self, k), m))
        self.c = np.repeat(self.c, m, axis=1); self.i = np.repeat(self.i, m, axis=1)

    def step(self, P, pet, T):
        p = self.p; Sm = self.Sm; b = p['b']
        liq = P
        if T <= p['ts']:
            self.snow = self.snow + P; liq = np.zeros_like(P)
        elif self.snow.any():
            melt = max(0., p['ddf'] / 24 * (T - 32)) + .007 * liq * max(T - 32, 0.)
            melt = np.minimum(np.where(self.snow > 0, melt, 0), self.snow)
            self.snow = self.snow - melt; liq = liq + melt
        ex = np.maximum(liq - p['fcap'], 0) * .5
        pv = liq - ex
        im = Sm * (1 + b)
        i0 = im * (1 - np.maximum(1 - self.S / Sm, 0) ** (1 / (1 + b)))
        inf = np.where(i0 + pv >= im, Sm - self.S,
                       Sm * ((1 - i0 / im).clip(0) ** (1 + b) - (1 - (i0 + pv) / im).clip(0) ** (1 + b)))
        inf = np.where(pv > 0, np.minimum(inf, pv), 0)
        ex = ex + pv - inf; S = self.S + inf
        w = S / Sm
        S = S - np.minimum(pet * p['petx'] * np.minimum(w / .5, 1), S)
        pc = np.minimum(p['ks'] * (S / Sm) ** p['c'], S); S = S - pc; self.S = S
        perv = 1 - self.fimp
        quick = self.fimp * liq + perv * ex * (1 - self.fi); inter = perv * ex * self.fi
        self.gb = self.gb + perv * pc * (1 - p['loss'])
        h = .25; ai = 1 - np.exp(-h / p['Ki']); ab = 1 - np.exp(-h / p['Kb'])
        c1, c2, c3 = self.c; u = quick * h
        for _ in range(4):
            K = self.Kq * (1 + c3 / self.Kq / .02) ** (-p['qnl'])
            a = 1 - np.exp(-h / K)
            o1 = c1 * a + u * a * .5; c1 = c1 + u - o1
            o2 = c2 * a + o1 * a * .5; c2 = c2 + o1 - o2
            o3 = c3 * a + o2 * a * .5; c3 = c3 + o2 - o3
            self.i[0] += inter * h; x = self.i[0] * ai; self.i[0] -= x
            self.i[1] += x; y = self.i[1] * ai; self.i[1] -= y
            g = self.gb * ab; self.gb = self.gb - g
            out = (o3 + y + g) / h
        self.c = np.array([c1, c2, c3])
        return out * self.area * CFS_PER_IN


def dam_outflow(el, gate):
    if gate <= 0:
        o = np.full_like(el, SET['siphon_cfs'])
    elif gate <= 60:
        o = np.interp(el, EL, Q60) * gate / 60
    else:
        a, b = np.interp(el, EL, Q60), np.interp(el, EL, Q100); o = a + (b - a) * (gate - 60) / 40
    return o + np.interp(el, EL, SPILL)


class River:
    """Areas A and B, the dam, and the reach from the dam to Purdy Avenue."""

    def __init__(self):
        self.A, self.B = Basin('A'), Basin('B')
        self.V = np.array([90.]); self.qin = None
        p = PAR['runoff']; self.lag = p['lag_dam_h']; self.K = p['K_reach_h']
        self.hist = None; self.s = None

    def spread(self, m):
        self.A.spread(m); self.B.spread(m)
        for k in ('V', 'qin', 's'):
            setattr(self, k, np.repeat(getattr(self, k), m))
        self.hist = [np.repeat(h, m) for h in self.hist]

    def copy(self):
        import copy
        return copy.deepcopy(self)

    def step(self, PA, PB, pet, T, gate, pool_obs=None, fA=1., fB=1.):
        """Advance one hour.  gate < 0 means the old fixed weir (before 1 Nov 2023)."""
        qa = self.A.step(PA, pet, T) * fA; qb = self.B.step(PB, pet, T) * fB
        if self.qin is None:
            self.qin = qa; self.hist = [qa] * 5; self.s = qa * self.K
        if gate < 0:
            out = qa; self.V = np.full_like(qa, 90.); pool = np.full_like(qa, 306.)
        else:
            if pool_obs is not None:
                self.V = np.full_like(self.V, np.interp(pool_obs, EL, ST))
            m = 12
            for s in range(m):
                el = np.interp(self.V, ST, EL); out = dam_outflow(el, gate)
                qi = self.qin + (qa - self.qin) * (s + .5) / m
                self.V = np.maximum(self.V + (qi - out) * (3600 / m) / 43560, 0)
            pool = np.interp(self.V, ST, EL)
        self.qin = qa
        self.hist = [out] + self.hist[:4]
        j = int(self.lag); f = self.lag - j
        q = self.hist[j] * (1 - f) + self.hist[j + 1] * f
        a = np.exp(-1 / self.K) if self.K > .05 else 0.
        self.s = self.s * a + q * self.K * (1 - a)
        return dict(inflow=qa, local=qb, out=out, pool=pool, purdy=qb + self.s / self.K, spill=np.interp(pool, EL, SPILL))


def local_runoff(PC, dt_state=None):
    """Runoff from area C (storm sewers), cfs.  PC is hours x members."""
    y = PAR['yard']; a = np.exp(-1 / y['K_local_h']); c = y['rc_local'] * SET['area_sq_mi']['C'] * CFS_PER_IN
    o1 = np.zeros(PC.shape[1]); o2 = o1.copy(); out = np.empty_like(PC)
    for i in range(len(PC)):
        o1 = o1 * a + (1 - a) * PC[i] * c; o2 = o2 * a + (1 - a) * o1; out[i] = o2
    return out


def yard_level(tide, purdy, local):
    """Yard level, ft NAVD88.  tide = ft NAVD88.  First axis is hours.  Tide reaches the yard 1 h late."""
    y = PAR['yard']
    def lagged(x, L):
        n = len(x); k = np.arange(n) - L; j = np.clip(np.floor(k).astype(int), 0, n - 1); f = (k - np.floor(k))
        j2 = np.clip(j + 1, 0, n - 1)
        return x[j] * (1 - f)[:, None] + x[j2] * f[:, None]
    T = lagged(tide, y['lag_tide_h']); Q = lagged(purdy, y['lag_river_h']) + local
    h = np.maximum(T - y['z0'], .01); g = y['a'] * (np.maximum(Q, 0) / 1000) ** y['b']
    return y['z0'] + (h ** y['m'] + g ** y['m']) ** (1 / y['m'])
