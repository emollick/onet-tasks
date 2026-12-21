"""
cellgas.py  -  gas exchange of a windowed Cs vapour cell by dissolution and diffusion in glass.

Physics
-------
Each gas (He, Ne) moves independently.  In each window the dissolved gas obeys Fick's law

        dc/dt = D(T) * laplacian(c)

with   c = S(T) * n_out   on the outer face (the whole plate face is open, drawing LP-2207 sh. 2)
       c = S(T) * n_cell  on the glass inside the two cavities
       no flux            where the glass is bonded to the silicon frame, and at the diced edges.

The gas in the two connected cavities is one well-mixed volume V:  V dn_cell/dt = flux from both windows.

UNITS.  Every amount of gas, in the cell, outside it or dissolved in the glass, is carried as a number
density expressed in "Torr at 0 C reference" (the P0 of TN-031).  A pressure P at temperature T is
P*273.15/T in these units.  S is then the dimensionless ratio (density in glass)/(density in gas).
Lengths are mm, time is days, D is mm^2/day.

Numerics
--------
"1d" (baseline) treats each window as a slab with the open cavity area.  "3d" is the full plate, including
gas that enters over the silicon and spreads sideways in the glass; it is kept as a check on model form.
The finite-volume operator is projected once on a small orthonormal basis (rational Krylov: solves at
logarithmically spaced rates).  A cell history then becomes a system of about 75 symmetric ODEs that is
solved exactly, with no time step, between changes of condition.
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.linalg import cho_solve_banded, cholesky_banded, eigh

# ---------------------------------------------------------------- constants and supplied data
NU0 = 9192631770.0                     # Hz
BETA = {"He": 1180.0, "Ne": 686.0}     # Hz/Torr (0 C ref), TN-031
T0K = 273.15
R_GAS = 8.314462618e-3                 # kJ/mol/K
ATM = 760.0                            # Torr
AIR = {"He": 5.24e-6 * ATM, "Ne": 18.18e-6 * ATM}   # Torr, standard dry-air composition
TRACER_HE = 0.0500                     # tracer mix, certificate
TREF = 353.15                          # K, reference temperature of the fitted parameters (80 C)
MBAR = 0.750062                        # Torr per mbar

# plan view, LP-2207 sheet 1 (mm)
PLATE = (6.0, 4.0)
HOLE_XY, HOLE_R = (1.90, 2.00), 1.00
SQ_XY, SQ_A = (4.70, 2.00), 1.60
PILL_V = np.pi * 0.5 ** 2 * 0.60
CAV_AREA = np.pi * HOLE_R ** 2 + SQ_A ** 2          # open glass per window


def cell_volume(depth):
    """Gas volume (mm^3): both through-etched cavities less the dense pill."""
    return CAV_AREA * depth - PILL_V


# ---------------------------------------------------------------- window operator
class Window:
    """Reduced diffusion operator of one window of nominal thickness L0."""

    def __init__(self, L0, geometry="1d", h=0.10, nz=None, nshift=24):
        self.L0, self.geometry = L0, geometry
        # grid in z graded towards both faces (glass next to the gas fills as sqrt(t))
        nz = nz or (200 if geometry == "1d" else 80)
        s = np.linspace(-1, 1, nz + 1)
        G = 3.0
        z = 0.5 * L0 * (1 + np.tanh(G * s) / np.tanh(G))
        dz = np.diff(z)
        if geometry == "1d":
            nx = ny = 1
            area = np.array([[CAV_AREA]])
            frac = np.ones((1, 1))
            Kx = sp.csr_matrix((nz, nz))
        else:                                       # half plate, symmetric about y = 2.0
            nx, ny = int(round(PLATE[0] / h)), int(round(PLATE[1] / 2 / h))
            x = (np.arange(nx) + .5) * h
            y = (np.arange(ny) + .5) * h            # distance from the centre line
            area = np.full((nx, ny), 2 * h * h)     # factor 2: both halves
            sub = (np.arange(20) + .5) / 20 - .5
            frac = np.zeros((nx, ny))               # fraction of each grid square over a cavity
            for a in sub:
                for b in sub:
                    X, Y = np.meshgrid(x + a * h, y + b * h, indexing="ij")
                    frac += ((X - HOLE_XY[0]) ** 2 + Y ** 2 < HOLE_R ** 2) | \
                            ((abs(X - SQ_XY[0]) < SQ_A / 2) & (Y < SQ_A / 2))
            frac /= 400.0
            frac *= CAV_AREA / (frac * area).sum()  # exact open area

            def lap(n):
                d = np.ones(n - 1)
                return sp.diags([-d, np.r_[1, np.ones(n - 2) * 2, 1], -d], [-1, 0, 1])
            K2 = sp.kron(lap(nx), sp.eye(ny)) + sp.kron(sp.eye(nx), lap(ny))
            Kx = sp.kron(2 * K2, sp.diags(dz)).tocsr()          # in-plane, h*h/h^2 = 1, two halves
        a = area.ravel()
        f = (frac * area).ravel()
        g = 2.0 / (dz[:-1] + dz[1:])
        Kz1 = sp.diags([-g, np.r_[g, 0] + np.r_[0, g], -g], [-1, 0, 1])
        Kz = sp.kron(sp.diags(a), Kz1).tolil()
        n = a.size
        bi, bo = np.zeros(n * nz), np.zeros(n * nz)
        bi[0::nz] = f * 2 / dz[0]                                # cavity side
        bo[nz - 1::nz] = a * 2 / dz[-1]                          # outer face
        Kz = (Kz.tocsr() + sp.diags(bi + bo)).tocsr()
        M = np.kron(a, dz)
        K = (Kx + Kz).tocsr()
        # rational Krylov basis
        vecs = []
        for sig in np.r_[0, np.logspace(-0.5, 6.0, nshift)] / L0 ** 2:
            A = (K + sp.diags(sig * M)).tocsr()
            if geometry == "1d":
                lu = spl.splu(A.tocsc())
                sol = [lu.solve(bi), lu.solve(bo)]
            else:
                P = _line_precond(A, nz)
                sol = []
                for b in (bi, bo):
                    v, info = spl.cg(A, b, rtol=1e-9, maxiter=4000, M=P)
                    assert info == 0
                    sol.append(v)
            vecs += sol
        W = np.array(vecs).T * np.sqrt(M)[:, None]
        W /= np.linalg.norm(W, axis=0)
        U, sv, _ = np.linalg.svd(W, full_matrices=False)
        U = U[:, sv > 1e-10 * sv[0]] / np.sqrt(M)[:, None]        # U' M U = 1
        self.Kx, self.Kz = U.T @ (Kx @ U), U.T @ (Kz @ U)
        self.bi, self.bo, self.gi, self.m1 = U.T @ bi, U.T @ bo, bi.sum(), U.T @ M
        # steady conductance (mm) between outer face and cavity
        self.G = self.bi @ np.linalg.solve(self.Kx + self.Kz, self.bo)

    def at(self, L):
        """Operator at true thickness L: in-plane terms scale as L, through terms as 1/L."""
        r = L / self.L0
        sr = np.sqrt(r)                                          # keeps the mass matrix = 1
        return self.Kx + self.Kz / r ** 2, self.bi / r / sr, self.bo / r / sr, self.gi / r


def _line_precond(A, nz):
    """Preconditioner: exact solve along z in every column."""
    d = A.diagonal()
    e = A.diagonal(1).copy()
    e[nz - 1::nz] = 0.0
    ab = np.vstack([np.r_[0, e], d])
    cb = cholesky_banded(ab)
    return spl.LinearOperator(A.shape, matvec=lambda v: cho_solve_banded((cb, False), v))


_WIN = {}


def window(L0, geometry):
    key = (L0, geometry)
    if key not in _WIN:
        _WIN[key] = Window(L0, geometry)
    return _WIN[key]


# ---------------------------------------------------------------- one cell, one gas
class Cell:
    def __init__(self, L1, L2, depth, L0, geometry="1d"):
        self.V = cell_volume(depth)
        w = window(L0, geometry)
        ops = [w.at(L1), w.at(L2)]
        m = len(w.bi)
        self.m = m
        N = 2 * m + 1
        self.A0 = np.zeros((N, N))                  # state: [u1, u2, s],  u = c/S, s = n*sqrt(V/S)
        self.Bo = np.zeros(N)
        self.bi = np.r_[ops[0][1], ops[1][1]]
        self.g = ops[0][3] + ops[1][3]
        for i, o in enumerate(ops):
            sl = slice(i * m, (i + 1) * m)
            self.A0[sl, sl] = -o[0]
            self.Bo[sl] = o[2]
        self.glass = np.r_[w.m1, w.m1]

    def run(self, phases, n0, D, S, want, half=0.5):
        """
        phases : list of (t_start, t_end, T_C, P_out[Torr]); contiguous, conditions constant in each.
        n0     : gas in the cell at the start (Torr, 0 C ref); the glass starts empty (bonded in vacuum).
        D, S   : functions of T_C.
        want   : times; returns the mean of n_cell over [t-half, t+half] (clipped at the end points),
                 or the instantaneous value if half = 0.
        """
        want = np.asarray(want, float)
        lo = np.maximum(want - half, phases[0][0])
        hi = np.minimum(want + half, phases[-1][1])
        acc = np.zeros(want.size)
        m = self.m
        n, cg = n0, np.zeros(2 * m)
        cache = {}
        for (t0, t1, Tc, Pout) in phases:
            d, s = D(Tc), S(Tc)
            if Tc not in cache:
                A = self.A0.copy()
                k = np.sqrt(s / self.V)
                A[-1, :-1] = A[:-1, -1] = self.bi * k
                A[-1, -1] = -self.g * s / self.V
                lam, Q = eigh(A)
                lam = np.minimum(lam, -1e-12)        # rounding can leave a zero mode slightly positive
                cache[Tc] = (lam * d, Q)
            lam, Q = cache[Tc]
            q = np.sqrt(self.V / s)
            x0 = np.r_[cg / s, n * q]
            no = Pout * T0K / (Tc + 273.15)
            a0 = Q.T @ x0
            f = (Q.T @ self.Bo) * d * no
            xinf = -f / lam
            da = a0 - xinf
            out = Q[-1] / q
            if half > 0:
                a, b = np.maximum(lo, t0), np.minimum(hi, t1)
                j = np.where(b > a)[0]
                if j.size:
                    aa, bb = a[j, None] - t0, b[j, None] - t0
                    integ = np.exp(lam * aa) * np.expm1(lam * (bb - aa)) / lam
                    acc[j] += (integ * da) @ out + (b[j] - a[j]) * (xinf @ out)
            else:
                j = np.where((want >= t0 - 1e-9) & (want <= t1 + 1e-9))[0]
                if j.size:
                    acc[j] = np.exp(lam * (want[j, None] - t0)) @ (da * out) + xinf @ out
            x1 = Q @ (xinf + da * np.exp(lam * (t1 - t0)))
            n, cg = x1[-1] / q, x1[:-1] * s
        self.end = (n, cg)
        return acc / (hi - lo) if half > 0 else acc


# ---------------------------------------------------------------- material parameters
def arrhenius(lnref, E):
    """value(T) = exp(lnref) * exp(-E/R (1/T - 1/Tref)), E in kJ/mol."""
    return lambda Tc: np.exp(lnref - E / R_GAS * (1 / (Tc + 273.15) - 1 / TREF))


def residual_peak(t, y):
    """KBS-7715 3.4.2/3.4.3: integrate y(t) (fractional), remove the two-point line.
    t in days from launch sync.  Returns (time error ms, residual ms)."""
    x = np.r_[0, np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(t))] * 86400e3
    x = x - x[0]
    return x, x - x[-1] * (t - t[0]) / (t[-1] - t[0])
