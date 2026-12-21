"""
cobb_pv.py - simulation of the Cobb Canyon PV field (1,008 kWdc, 30 tracker rows, 6 inverters)

What it does, for every 5-minute step inside each weather interval:
  1. sun position
  2. tracker angle of each zone, worked out the way the TC-400 controller does it (guide section 6)
  3. true row-to-row shade from the 2020 as-built survey (pitch and height of every row)
  4. in-plane light (Perez), reflection loss, module temperature
  5. DC power. A shaded cell row holds back the whole string, because the modules are portrait, full-cell
     and all 84 modules of a row are shaded alike
  6. inverter efficiency and the active-power limit set by the power factor
Sign convention: rotation and sun angle are + to the WEST; ground slope is + where the ground RISES to the west.
Units: m, degrees, W/m2, deg C, kW.
"""
import json, os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
LAT, LON = 32.812, -116.958
US_FT = 1200 / 3937                       # U.S. survey foot
WIDTH = 2.008                             # collector width, m (module long side, data sheet)
ZONE_OF_ROW = np.repeat(['A', 'B', 'C'], 10)
INV_OF_ROW = np.repeat(np.arange(6), 5)
KWDC_INV = 15 * 28 * 0.400                # 168 kWdc per inverter
KVA = 125.0

# Perez 1990 coefficients, all-sites composite
_PZ = np.array([[-.008, .588, -.062, -.060, .072, -.022], [.130, .683, -.151, -.019, .066, -.029],
                [.330, .487, -.221, .055, -.064, -.026], [.568, .187, -.295, .109, -.152, -.014],
                [.873, -.392, -.362, .226, -.462, .001], [1.132, -1.237, -.412, .288, -.823, .056],
                [1.060, -1.600, -.359, .264, -1.127, .131], [.678, -.327, -.250, .156, -1.377, .251]])
# Data sheet efficiency by load fraction of 125 kW (points below 10% are assumed)
_EFF_X = [0, .02, .05, .10, .20, .30, .50, .75, 1.0, 1.6]
_EFF_Y = [.60, .85, .945, .966, .980, .984, .986, .984, .981, .981]


# ------------------------------------------------------------------ geometry
def load_survey(path):
    """Torque-tube position (m west of row 1) and height of each row, mean of the S, M, N bearings."""
    s = pd.read_csv(path, comment='#')
    s = s[s.description.str.startswith('TT')].copy()
    s['row'] = s.description.str[4:6].astype(int)
    g = s.groupby('row')[['easting', 'elevation']].mean()
    x = -(g.easting - g.easting.iloc[0]).values * US_FT
    return x, g.elevation.values * US_FT


def as_designed():
    """The 2019 report layout: 5.70 m pitch, level."""
    return np.arange(30) * 5.70, np.zeros(30)


def sun_position(utc):
    """Apparent zenith and azimuth (deg) for a naive-UTC DatetimeIndex."""
    utc = pd.DatetimeIndex(utc)
    n = np.asarray((utc - pd.Timestamp('2000-01-01 12:00')) / pd.Timedelta(days=1), float)
    L = np.radians((280.460 + .9856474 * n) % 360)
    g = np.radians((357.528 + .9856003 * n) % 360)
    lam = L + np.radians(1.915 * np.sin(g) + .020 * np.sin(2 * g))
    ep = np.radians(23.439 - 4e-7 * n)
    ra = np.arctan2(np.cos(ep) * np.sin(lam), np.cos(lam))
    dec = np.arcsin(np.sin(ep) * np.sin(lam))
    ha = np.radians(((18.697374558 + 24.06570982441908 * n) % 24) * 15 + LON) - ra
    ph = np.radians(LAT)
    el = np.degrees(np.arcsin(np.sin(ph) * np.sin(dec) + np.cos(ph) * np.cos(dec) * np.cos(ha)))
    az = np.degrees(np.arctan2(-np.sin(ha) * np.cos(dec),
                               np.cos(ph) * np.sin(dec) - np.sin(ph) * np.cos(dec) * np.cos(ha))) % 360
    e = np.maximum(el, -.575)
    refr = np.where(el > -.6, 1.02 / np.tan(np.radians(e + 10.3 / (e + 5.11))) / 60, 0)
    return 90 - el - refr, az


def controller_angle(th, gcr, slope, max_angle, backtrack=True):
    """TC-400 rotation command. th = sun angle square to the axis (+ west), slope + rising to the west."""
    r = th.copy()
    if backtrack:
        c = np.cos(np.radians(th + slope)) / (gcr * np.cos(np.radians(slope)))
        turn = np.degrees(np.arccos(np.clip(np.abs(c), 0, 1)))
        r = np.where(np.abs(c) < 1, th - np.sign(th + slope) * turn, th)
    return np.clip(r, -max_angle, max_angle)


def shaded_depth(th, rot, x, z):
    """Depth (m) of neighbor-row shade on each row. th [T], rot [T, 30]."""
    t = np.radians(th)[:, None]
    u = x[None] * np.cos(t) - z[None] * np.sin(t)          # position square to the sunbeam
    hw = WIDTH / 2 * np.abs(np.cos(np.radians(rot) - t))    # projected half width
    d = np.zeros_like(u)
    over = (u[:, :-1] + hw[:, :-1]) - (u[:, 1:] - hw[:, 1:])
    west = (th > 0)[:, None]
    d[:, :-1] = np.where(west, over / np.maximum(2 * hw[:, :-1], 1e-6), 0)
    d[:, 1:] += np.where(~west, over / np.maximum(2 * hw[:, 1:], 1e-6), 0)
    return np.clip(d, 0, 1) * WIDTH


# ------------------------------------------------------------------ light
def perez(ghi, dhi, dni, zen, cos_aoi, tilt, doy, albedo=.2):
    """Beam, circumsolar and remaining diffuse + ground light on the module plane."""
    e0 = 1367 * (1 + .033 * np.cos(2 * np.pi * doy / 365))
    zr, t, a = np.radians(zen), np.radians(tilt), np.maximum(cos_aoi, 0)
    eps = ((dhi + dni) / np.maximum(dhi, 1e-3) + 1.041 * zr ** 3) / (1 + 1.041 * zr ** 3)
    i = np.digitize(eps, [1.065, 1.23, 1.5, 1.95, 2.8, 4.5, 6.2])
    am = air_mass(zen)
    D = dhi * am / e0
    F1 = np.maximum(0, _PZ[i, 0] + _PZ[i, 1] * D + zr * _PZ[i, 2])
    F2 = _PZ[i, 3] + _PZ[i, 4] * D + zr * _PZ[i, 5]
    b = np.maximum(np.cos(np.radians(85)), np.cos(zr))
    beam = dni * a
    circ = dhi * F1 * a / b
    rest = dhi * (1 - F1) * (1 + np.cos(t)) / 2 + dhi * F2 * np.sin(t) + ghi * albedo * (1 - np.cos(t)) / 2
    return beam, circ, rest


def air_mass(zen):
    z = np.minimum(zen, 89.)
    return 1 / (np.cos(np.radians(z)) + .50572 * (96.08 - z) ** -1.6364)


def clear_dni(zen, doy):
    """Clear-sky beam for this site, fitted to the upper edge of the 2025 mast data."""
    return 1367 * (1 + .033 * np.cos(2 * np.pi * (doy - 3) / 365)) * .963 * .696 ** (air_mass(zen) ** .661)


def clearness(dni, zen, doy, daykey):
    """Beam as a fraction of that day's clear-sky beam (0 to 1)."""
    dc = clear_dni(zen, doy)
    k = dni / dc
    s = pd.Series(np.where(zen < 80, k, np.nan)).groupby(daykey).quantile(.9).reindex(daykey).values
    s = np.clip(np.where(np.isfinite(s), s, 1), .9, 1.12)
    return np.clip(k / s, 0, 1)


def inverter_eff(load):
    return np.interp(load, _EFF_X, _EFF_Y)


# ------------------------------------------------------------------ weather
class Weather:
    """Interval-mean weather. start_utc = interval start (naive UTC), minutes = interval length."""

    def __init__(self, start_utc, local_start, minutes, ghi, dhi, tamb, ws, dni=None, tmod=None, step=5):
        self.start, self.local, self.minutes = pd.DatetimeIndex(start_utc), pd.DatetimeIndex(local_start), minutes
        self.ghi, self.dhi = np.asarray(ghi, float), np.asarray(dhi, float)
        self.tamb, self.ws = np.asarray(tamb, float), np.asarray(ws, float)
        self.tmod = None if tmod is None else np.asarray(tmod, float)
        self.day = self.local.normalize()
        self.doy = self.local.dayofyear.values.astype(float)
        self.hours = minutes / 60
        n = minutes // step
        self.sub = []
        for k in range(n):
            zen, az = sun_position(self.start + pd.Timedelta(minutes=minutes * (k + .5) / n))
            s, a = np.sin(np.radians(zen)), np.radians(az)
            self.sub.append(dict(zen=zen, w=-s * np.sin(a), n=s * np.cos(a), u=np.cos(np.radians(zen)),
                                 up=(zen < 89.7).astype(float)))
        cz = np.mean([np.maximum(q['u'], 0) * q['up'] for q in self.sub], axis=0)
        self.cosz = cz
        self.zen = np.degrees(np.arccos(np.clip(np.mean([q['u'] for q in self.sub], axis=0), -1, 1)))
        # beam while the sun is up, consistent with GHI - DHI over the interval
        self.dni = np.clip((self.ghi - self.dhi) / np.maximum(cz, .03), 0, 1100) * (cz > 0)
        self.kc = clearness(self.dni, np.minimum(self.zen, 89), self.doy, self.day)


def load_historian(path):
    h = pd.read_csv(path, comment='#', parse_dates=['TIME'])
    end = h.TIME - pd.Timedelta(seconds=1)                  # stamps are interval END, local clock time
    utc = end.dt.tz_localize('America/Los_Angeles').dt.tz_convert('UTC').dt.tz_localize(None) + pd.Timedelta(seconds=1)
    start = h.TIME - pd.Timedelta(minutes=15)
    w = Weather(utc - pd.Timedelta(minutes=15), start, 15, h.GHI, h.DHI, h.TAMB, h.WS, tmod=h.TMOD)
    return h, w


def load_typical(path):
    t = pd.read_csv(path, comment='#', parse_dates=['TIME_PST'])
    utc = t.TIME_PST + pd.Timedelta(hours=8)                # file is standard time all year, stamped at START
    loc = utc.dt.tz_localize('UTC').dt.tz_convert('America/Los_Angeles').dt.tz_localize(None)
    day = (t.GHI > 0).values
    w = Weather(utc[day], loc[day], 60, t.GHI[day], t.DHI[day], t.TAMB[day], t.WS[day])
    w.dni_file = t.DNI[day].values
    return t, w


# ------------------------------------------------------------------ simulation
def load_params(path=None):
    with open(path or os.path.join(HERE, 'fitted_parameters.json')) as f:
        return json.load(f)


TODAY = {z: dict(gcr=.352, slope=0., max_angle=52., backtrack=True) for z in 'ABC'}


def light_by_inverter(w, p, settings=TODAY, xz=None, shade=True, record=False):
    """Interval-mean effective beam, circumsolar and diffuse light on each inverter's rows, W/m2."""
    x, z = xz
    n = len(w.ghi)
    B, C, D = np.zeros((n, 6)), np.zeros((n, 6)), np.zeros((n, 6))
    poa = np.zeros((n, 6)); rot0 = np.zeros((n, 3))
    tau = np.radians(p['axis_tilt_deg']) if x[1] - x[0] < 5.5 else 0.
    iam = lambda c: (1 - np.exp(-np.clip(c, 0, 1) / p['iam_ar'])) / (1 - np.exp(-1 / p['iam_ar']))
    zones = 'ABC'
    for q in w.sub:
        th = np.degrees(np.arctan2(q['w'], q['u']))
        R = [controller_angle(th, settings[k]['gcr'], settings[k]['slope'], settings[k]['max_angle'],
                              settings[k]['backtrack']) for k in zones]
        if shade:
            dep = shaded_depth(th, np.repeat(np.array(R).T, 10, axis=1), x, z)
            lost = np.clip((dep - p['edge_m']) / p['cell_m'], 0, 1).reshape(n, 6, 5).mean(axis=2)
        else:
            lost = np.zeros((n, 6))
        for j, r in enumerate(R):
            rr = np.radians(r)
            ca = q['w'] * np.sin(rr) + np.cos(rr) * (q['u'] * np.cos(tau) - q['n'] * np.sin(tau))
            b, c, d = perez(w.ghi, w.dhi, w.dni * q['up'], np.minimum(q['zen'], 89.9), ca, np.abs(r), w.doy)
            s = slice(2 * j, 2 * j + 2)
            ia = iam(ca)[:, None]
            B[:, s] += b[:, None] * ia * (1 - lost[:, s])
            C[:, s] += c[:, None] * ia * (1 - lost[:, s])
            D[:, s] += (d * p['diffuse_tr'])[:, None]
            poa[:, s] += (b + c + d)[:, None]
            rot0[:, j] += r
    m = len(w.sub)
    return dict(B=B / m, C=C / m, D=D / m, poa=poa / m, rot=rot0 / m)


def power(w, p, L, clean=1., strings=1., cap_kw=118.75, use_tmod=False, dc_factor=None, spread=True):
    """Inverter AC output, kW [n, 6]. clean and strings are factors that broadcast to [n, 6]."""
    k = np.array(p['inverter_factor'])[None] * (p['dc_factor'] if dc_factor is None else dc_factor)
    tm = w.tmod[:, None] if use_tmod else (w.tamb[:, None] + L['poa'] / (p['u0'] + p['u1'] * w.ws[:, None]))
    f = np.ones_like(strings * np.ones((1, 6))) * strings * clean * k

    def ac(e):
        tc = tm + p['cell_minus_back'] * e / 1000
        ll = 1 + p['low_light'] * np.log(np.maximum(e, 5) / 1000) / np.log(5)
        dc = KWDC_INV * f * e / 1000 * (1 - .0036 * (tc - 25)) * ll * (1 - .012 * e / 1000)   # 1.2% wiring at full sun
        return np.minimum(dc * inverter_eff(dc / KVA), cap_kw)

    if not spread:
        return ac(L['B'] + L['C'] + L['D'])
    # Passing clouds inside an interval: part of the time clear, part of the time dimmed.
    # Without this, clipping is understated on broken-cloud intervals.
    mins = str(w.minutes)
    lo0, top = p['cloud_low'][mins], p['cloud_top'][mins]
    kc = w.kc[:, None]
    mix = (kc > lo0) & (kc < top)
    safe = np.where(mix, kc, 1)
    t_clear = np.where(mix, (safe - lo0) / (1 - lo0), 1.)
    hi = np.where(mix, 1 / safe, 1.); lo = np.where(mix, lo0 / safe, 1.)
    base = L['C'] + L['D']
    return t_clear * ac(L['B'] * hi + base) + (1 - t_clear) * ac(L['B'] * lo + base)


# ------------------------------------------------------------------ dust
def cleanliness(days, rain, p, washes=(), start_days=0., rate=None, rain_in=None):
    """Daily light-transmission factor. Dust adds a fixed loss each dry day; enough rain or a wash resets it.
    start_days = equivalent dry days already on the glass at the start."""
    rate = p['dust_per_day'] if rate is None else rate
    rain_in = p['rain_clean_in'] if rain_in is None else rain_in
    washes = set(pd.DatetimeIndex(washes))
    out, x = np.zeros(len(days)), float(start_days)
    for i, d in enumerate(days):
        x = 0. if (rain[i] >= rain_in or d in washes) else x + 1
        out[i] = 1 - rate * x
    return out


# ------------------------------------------------------------------ value
def price(local_start):
    """$/kWh at the NGOM meter by local clock time (finance workbook, VALUE_2026), and period name."""
    t = pd.DatetimeIndex(local_start)
    h, m, wd = t.hour.values, t.month.values, t.dayofweek.values
    summer = (m >= 6) & (m <= 10)
    on = (h >= 16) & (h < 21)
    sop = np.where(wd < 5, (h < 6) | (np.isin(m, [3, 4]) & (h >= 10) & (h < 14)), h < 14) & ~on
    name = np.where(on, 'On-peak', np.where(sop, 'Super off-peak', 'Off-peak'))
    pr = np.select([on & summer, on, sop & summer, sop, summer], [.302, .218, .096, .089, .148], .131)
    return pr, name
