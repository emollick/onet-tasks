"""
ageing.py - reads the supplied files, sets up the gas history of each AGE-0412 cell from the e-log,
and fits the material parameters of both glasses to all 18 cells at once.
"""
import datetime as dt
from pathlib import Path
import numpy as np
import pandas as pd
import openpyxl
from scipy.optimize import least_squares
from cellgas import (AIR, ATM, BETA, NU0, TRACER_HE, Cell, arrhenius)

DAY0 = dt.datetime(2026, 1, 12)                 # ovens and soak gas started 00:00 (e-log 11-12 Jan)


def day(*a):
    return (dt.datetime(*a) - DAY0).total_seconds() / 86400


T_CART = day(2026, 2, 13, 16, 50)               # cart left in Bay 3, cylinder at 148 bar
T_DOOR = day(2026, 2, 17, 7, 40)                # cylinder at 21 bar, closed, bay door rolled up
T_VENT = day(2026, 3, 16)                       # S1, S2 to room air
T_N2 = day(2026, 3, 24, 9, 35)                  # oven 2 to house dry nitrogen
T_END = day(2026, 5, 4, 16, 52)

# name, start value, prior mean, prior sigma (None = no prior), lower and upper bound.
# Fitted combinations are those the data fix best, at 80 C:
#   helium:  K = D*S (permeability, sets the rate) and D (sets the delay)
#   neon  :  Q = S*sqrt(D) (uptake by the inner glass surface, goes as sqrt(t)) and D (sets how deep it is)
# E_ are activation energies in kJ/mol of the same quantities.
INF = np.inf
PARS = []
for _g, _v in {"BF": (6e-3, 29., .4, 30., 4e-5, 27., -10.5, 55.), "AS": (1.8e-5, 38., 3.46e-3, 35., 1.9e-6, 31., -10.5, 60.)}.items():
    PARS += [(f"{_g} lnK_He", np.log(_v[0]), None, None, -INF, INF), (f"{_g} E_K_He", _v[1], None, None, 0, 150),
             (f"{_g} lnD_He", np.log(_v[2]), None, None, -9, 3), (f"{_g} E_D_He", _v[3], None, None, 5, 120),
             (f"{_g} lnQ_Ne", np.log(_v[4]), None, None, -INF, INF), (f"{_g} E_Q_Ne", _v[5], None, None, 0, 150),
             (f"{_g} lnD_Ne", _v[6], None, None, -16, -5), (f"{_g} E_D_Ne", _v[7], None, None, 5, 120)]
PARS += [("ln pulse Torr.day", np.log(0.024), None, None, -INF, INF),
         ("pulse start day", 32.8, None, None, T_CART, T_DOOR - .2),
         ("N2 He, fraction of air", 0.01, None, None, -0.2, 1.0)]
H_SIGMA = 10.0      # kJ/mol: heat of solution of He and Ne in glass, weak prior 0 +/- 10
# The tracer cells' signal is 10^4 times the noise, so sub-percent differences between cells are visible:
# thickness error (mean of both windows; traveller +/-1 um each) and a cell-to-cell scale on solubility/volume.
TRACER = ("A-03", "A-04", "A-07")
for _k in TRACER:
    PARS += [(f"{_k} d_thickness um", 0.0, 0.0, 0.7, -5, 5), (f"{_k} d_ln(S/V)", 0.0, 0.0, 0.01, -.1, .1)]
NAMES = [p[0] for p in PARS]
DRIFT_SIGMA = 2.5e-14 * NU0                     # Hz/day per channel: TN-031 limit 5e-14/day taken as 2 sigma


def load(folder):
    folder = Path(folder)
    log = pd.read_csv(folder / "AGE-0412_frequency_log.csv", comment="#")
    ws = openpyxl.load_workbook(folder / "Cell_travellers_AGE-0412.xlsx", data_only=True)["AGE-0412 cells"]
    cells = {}
    for r in ws.iter_rows(min_row=5, max_row=22, values_only=True):
        cells[r[0]] = dict(glass="BF" if r[2].startswith("Boro") else "AS", L1=r[3] / 1e3, L2=r[4] / 1e3,
                           depth=r[5], fill=r[6], seal=(r[8] - DAY0).total_seconds() / 86400,
                           oven=str(r[11]), T=float(r[12]))
    return log, cells


def functions(p, glass, gas):
    """D(T) and S(T) of one gas in one glass."""
    i = NAMES.index(f"{glass} ln{'K' if gas == 'He' else 'Q'}_{gas}")
    m = 1.0 if gas == "He" else 0.5
    return arrhenius(p[i + 2], p[i + 3]), arrhenius(p[i] - m * p[i + 2], p[i + 1] - m * p[i + 3])


def heats(p):
    """Heats of solution (kJ/mol) implied by p."""
    q = dict(zip(NAMES, p))
    return np.array([x for g in ("BF", "AS") for x in (q[f"{g} E_K_He"] - q[f"{g} E_D_He"],
                                                       q[f"{g} E_Q_Ne"] - .5 * q[f"{g} E_D_Ne"])])


def phases(cell, gas, p):
    """Gas and temperature history of one cell: (t0, t1, T, P_outside)."""
    air, T = AIR[gas], cell["T"]
    ph = [(cell["seal"], 0.0, 21.0, air)]
    if cell["oven"].startswith("S"):
        ph += [(0.0, T_VENT, T, TRACER_HE * ATM if gas == "He" else 0.0), (T_VENT, T_END, T, air)]
        return ph
    a = p[NAMES.index("pulse start day")]
    extra = np.exp(p[NAMES.index("ln pulse Torr.day")]) / (T_DOOR - a) if gas == "He" else 0.0
    ph += [(0.0, a, T, air), (a, T_DOOR, T, air + extra)]
    if cell["oven"] == "2":
        frac = p[NAMES.index("N2 He, fraction of air")] if gas == "He" else 0.0
        ph += [(T_DOOR, T_N2, T, air), (T_N2, T_END, T, frac * air)]
    else:
        ph += [(T_DOOR, T_END, T, air)]
    return ph


class Fit:
    def __init__(self, folder, geometry="1d", exclude=(), tmax=None, drift=True, flags="S", beta=BETA, floor=1e-4):
        self.log, self.cells = load(folder)
        self.geometry, self.drift, self.beta = geometry, drift, beta
        self.data, self.sim = {}, {}
        for k, c in self.cells.items():
            if k in exclude:
                continue
            d = self.log[self.log.cell_id == k]
            d = d[~d.flag.fillna("").isin(list(flags))]      # start-up day only; day 36 (R) is good data
            if tmax is not None:
                d = d[d.test_day <= tmax]
            f, u = d.freq_offset_Hz.values, d.unc_Hz.values
            # model-error floor: 1e-4 (default) of the cell's own change since day 1 (only the tracer cells feel it)
            u = np.hypot(u, floor * (f - f[0]))
            self.data[k] = (d.test_day.values.astype(float), f, u)

    def gas_shift(self, k, p, t, half=0.5, parts=False):
        """Predicted shift (Hz) of cell k from each gas, relative to the fill."""
        out = {}
        c = self.cells[k]
        sim = self.sim_of(k, p)
        for gas in ("He", "Ne"):
            D, S = functions(p, c["glass"], gas)
            n0 = c["fill"] if gas == "Ne" else 0.0
            out[gas] = self.beta[gas] * (sim.run(phases(c, gas, p), n0, D, S, t, half) - n0)
        return out if parts else out["He"] + out["Ne"]

    def sim_of(self, k, p):
        c = self.cells[k]
        if k in TRACER:
            i = NAMES.index(f"{k} d_thickness um")
            cell = Cell(c["L1"] + p[i] / 1e3, c["L2"] + p[i] / 1e3, c["depth"], 0.50, self.geometry)
            cell.V *= np.exp(-p[i + 1])
            return cell
        if k not in self.sim:
            self.sim[k] = Cell(c["L1"], c["L2"], c["depth"], 0.50, self.geometry)
        return self.sim[k]

    def nuisance(self, k, r, t, u):
        """Best offset and (bounded) linear channel drift for residual r; returns them and the prior term."""
        A = np.c_[np.ones_like(t), t - 56.0] / u[:, None]
        b = r / u
        if not self.drift:
            o = (A[:, 0] @ b) / (A[:, 0] @ A[:, 0])
            return np.array([o, 0.0])
        A = np.vstack([A, [0, 1 / DRIFT_SIGMA]])
        return np.linalg.lstsq(A, np.r_[b, 0.0], rcond=None)[0]

    def residuals(self, p):
        out = []
        self.nu = {}
        for k, (t, f, u) in self.data.items():
            r = f - self.gas_shift(k, p, t)
            q = self.nuisance(k, r, t, u)
            self.nu[k] = q
            out.append((r - q[0] - q[1] * (t - 56.0)) / u)
            out.append([q[1] / DRIFT_SIGMA])
        out.append([(x - m) / s for x, (_, _, m, s) in ((v, q[:4]) for v, q in zip(p, PARS)) if m is not None])
        out.append(heats(p) / H_SIGMA)
        return np.concatenate(out)

    def solve(self, p0=None, fixed=None, max_nfev=60, free=None):
        """Least squares.  fixed: {name: value}.  free: optional list of names to adjust (others stay at p0)."""
        p0 = np.array([q[1] for q in PARS]) if p0 is None else np.array(p0, float)
        fixed = fixed or {}
        for k, v in fixed.items():
            p0[NAMES.index(k)] = v
        j = [i for i, n in enumerate(NAMES) if n not in fixed and (free is None or n in free)]
        lb, ub = np.array([q[4] for q in PARS])[j], np.array([q[5] for q in PARS])[j]

        def f(q):
            x = p0.copy()
            x[j] = q
            return self.residuals(x)

        def jac(q, h=1e-3):                           # central differences, absolute step
            return np.column_stack([(f(q + h * e) - f(q - h * e)) / (2 * h) for e in np.eye(len(q))])
        sol = least_squares(f, np.clip(p0[j], lb + 1e-6, ub - 1e-6), bounds=(lb, ub), x_scale="jac", jac=jac,
                            ftol=1e-7, xtol=1e-9, max_nfev=max_nfev)
        self.p = p0.copy()
        self.p[j] = sol.x
        self.nfev, self.cost = sol.nfev, 2 * sol.cost                      # chi-square including priors
        self.residuals(self.p)
        self.chi = {k: float((self.norm_resid(k) ** 2).sum()) for k in self.data}
        self.n = sum(len(v[0]) for v in self.data.values())
        self.chi2 = sum(self.chi.values())
        self.dof = self.n - len(self.data) - len(j)
        self.s2 = max(1.0, self.chi2 / self.dof)
        self.cov = np.zeros((len(p0), len(p0)))
        self.cov[np.ix_(j, j)] = np.linalg.pinv(sol.jac.T @ sol.jac) * self.s2
        return self

    def norm_resid(self, k):
        t, f, u = self.data[k]
        q = self.nu[k]
        return (f - self.gas_shift(k, self.p, t) - q[0] - q[1] * (t - 56.0)) / u
