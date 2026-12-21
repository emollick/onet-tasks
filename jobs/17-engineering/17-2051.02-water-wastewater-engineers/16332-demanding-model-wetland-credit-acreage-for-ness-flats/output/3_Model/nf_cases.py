"""nf_cases.py - 30-year runs and the two hydrology tests.

For every cell and year the model keeps two numbers, both in feet below the peat surface:
  d_ps1  the shallowest threshold depth at which the cell would still meet the PS-1 duration
         (28 consecutive days, or two separate 14-day periods) in that year's growing season;
  d_tech the same for the Corps technical standard (14 consecutive days).
A year passes when the number is <= 1.0 ft (12 inches).  A cell passes PS-1 when at least 21 of
30 years pass (70 percent), i.e. when the 21st smallest d_ps1 is <= 1.0 ft; it passes the
technical standard when at least 15 of 30 years pass (5 years in 10), the 15th smallest d_tech.
Keeping the depths instead of yes/no lets class lines be drawn between cell centres.
"""
import numpy as np, pandas as pd
import nf_data as D, nf_model as M

YEARS = np.arange(1996, 2026)
N_PS1, N_TECH = 21, 15
LIMIT = 1.0

def window_max(d, n):
    """Rolling maximum over n days along axis 0."""
    out = d[n - 1:].copy(); m = d.shape[0]
    k = 1; cur = d.copy()                  # doubling
    while 2 * k <= n:
        cur = np.maximum(cur[:cur.shape[0] - k], cur[k:]); k *= 2
    if k < n:
        cur = np.maximum(cur[:m - n + 1], cur[n - k:n - k + m - n + 1])
    return cur

def year_metrics(d):
    """d: (days, ...) depth to water over one growing season."""
    m14 = window_max(d, 14)
    tech = m14.min(axis=0)
    cm = np.minimum.accumulate(m14, axis=0)
    ps1 = np.maximum(m14[14:], cm[:-14]).min(axis=0)
    return ps1, tech, d.mean(axis=0)

def run30(par, lays, q, sf, win, eto, rise, dates, grid=None, nsub=1, xsand=D.XSAND, dz=0.0, keep=None, log=None, hook=None):
    """Returns model; d_ps1, d_tech and mean growing-season depth, each (year, nx, ny, K); and optional daily depths at cells `keep` [(ix, iy)]."""
    ex, ey = M.make_grid(**(grid or {}))
    m = M.Model(ex, ey, q, sf, par, lays, nsub=nsub, xsand=xsand, dz=dz)
    if callable(keep): keep = keep(m)
    m.init(0.3)
    doy = dates.month * 100 + dates.day
    gs = (doy >= D.GS_START[0] * 100 + D.GS_START[1]) & (doy <= D.GS_END[0] * 100 + D.GS_END[1])
    n1 = int((dates.year == dates.year[0]).sum())
    for t in range(n1):                    # spin-up: first year run once and discarded
        m.step(win[t], eto[t], rise[t])
    A = np.zeros((len(YEARS), m.nx, m.ny, m.K), np.float32); B = A.copy(); Cm = A.copy()
    buf = []; kd = None if keep is None else np.zeros((len(dates), len(keep), m.K), np.float32)
    for t in range(len(dates)):
        d = m.step(win[t], eto[t], rise[t])
        if keep is not None:
            for j, (ix, iy) in enumerate(keep): kd[t, j] = d[ix, iy]
        if hook: hook(t, m)
        if gs[t]: buf.append(d.astype(np.float32))
        if t + 1 == len(dates) or dates[t + 1].year != dates[t].year:
            iy = dates[t].year - YEARS[0]
            A[iy], B[iy], Cm[iy] = year_metrics(np.stack(buf)); buf = []
            if log: log(dates[t].year)
    return m, A, B, Cm, kd

# ------------------------------------------------------------------ acres
class Mapper:
    """Fine map grid (5 ft) over the section; bilinear interpolation between soil cell centres.

    Ditch channels are cut out: an open channel is never credited.  A filled channel takes the
    hydrology modeled for the fill surface."""
    def __init__(self, m, cell=5.0):
        self.cell = cell
        self.gx = np.arange(cell / 2, D.SIDE, cell); self.gy = np.arange(cell / 2, D.SIDE, cell)
        self.m = m
        self.ac = cell * cell / 43560.0
        xx, yy = np.meshgrid(self.gx, self.gy, indexing="ij")
        da, db, dj = D.ditch_distance(xx, yy)
        self.near = np.argmin(np.stack([da, db, dj]), axis=0)       # 0 A, 1 B, 2 JD-9
        self.fx = self._w(m.x, self.gx); self.fy = self._w(m.y, self.gy)
        hw = D.DITCH_W / 2
        self.chan = [(np.abs(xx - D.XA) < hw + 1e-6) & (yy < D.YA_HEAD), np.abs(xx - D.XB) < hw + 1e-6]
        self.xx, self.yy = xx, yy

    @staticmethod
    def _w(c, g):
        j = np.clip(np.searchsorted(c, g) - 1, 0, len(c) - 2)
        return j, np.clip((g - c[j]) / (c[j + 1] - c[j]), 0, 1)

    def open_channel(self, k):
        """Fine-grid mask of channel left open in run k."""
        o = np.zeros_like(self.chan[0])
        jy = np.clip(np.searchsorted(self.m.ey, self.gy) - 1, 0, self.m.ny - 1)
        for i in (0, 1):
            o |= self.chan[i] & self.m.lat_open[i][jy, k][None, :]
        return o

    def fine(self, F, k):
        """F (nx, ny) for run k -> fine grid.  Ditch cells take the neighbouring soil value first."""
        G = F.copy()
        for i, ix in enumerate(self.m.ix):
            op = self.m.lat_open[i][:, k]
            G[ix, op] = np.maximum(G[ix - 1, op], G[ix + 1, op])
        G[:, 0] = G[:, 1]
        (jx, wx), (jy, wy) = self.fx, self.fy
        H = G[jx] * (1 - wx)[:, None] + G[jx + 1] * wx[:, None]
        return H[:, jy] * (1 - wy) + H[:, jy + 1] * wy

def kth(A, n):
    return np.sort(A, axis=0)[n - 1]

def classes(mp, ex_ps1, ex_tech, wp_ps1, k_ex, k_wp):
    """Crediting class on the fine grid (draft plan section 5).  Inputs: (nx, ny) decision depths."""
    e1, et, w1 = (mp.fine(F, k) for F, k in ((ex_ps1, k_ex), (ex_tech, k_ex), (wp_ps1, k_wp)))
    ch_ex, ch_wp = mp.open_channel(k_ex), mp.open_channel(k_wp)
    meets_wp = (w1 <= LIMIT) & ~ch_wp
    ps1_ex = (e1 <= LIMIT) & ~ch_ex
    tech_ex = (et <= LIMIT) & ~ch_ex
    c = np.full(e1.shape, 4, np.int8)
    c[meets_wp & ps1_ex] = 3
    c[meets_wp & ~ps1_ex & tech_ex] = 2
    c[meets_wp & ~ps1_ex & ~tech_ex] = 1
    return c

def acres(mp, c):
    """acres[class 1..4][ditch A, B, JD-9]"""
    return np.array([[((c == k) & (mp.near == j)).sum() * mp.ac for j in range(3)] for k in (1, 2, 3, 4)])

def credits(a):
    t = a.sum(axis=-1) if a.ndim == 2 else a
    return t[0] * 1.0 + t[1] * 0.5
