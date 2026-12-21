"""
EP-40 slew axis physics.  No numbers live here; every input is in params.py.

What is modelled (plan view, sideways motion only)
  * Outer tube: beam on the platform, pinned sideways at the slew axis, turning against a root spring.
  * Root spring: column twist in series with the slew drive (gearhead, then everything the gearhead
    data sheet leaves out: pinion shaft, mesh, bracket).  Lock pin in = column twist only.
  * Inner tube: second beam carried on two pad sets.  One set is fixed to the open end of the outer tube,
    the other to the inboard end of the inner tube, so the pad spacing shrinks as the boom extends.
  * Flange, head (or test plates) as rigid bodies with yaw inertia on the end of the inner tube.
  * Motor holds its commanded angle (encoder is on the motor).  TR-0426 note 4 supports this.
  * Extension moves during the slew: changing pad spacing, changing inertia and Coriolis load are included.

Coordinates: u = sideways offset of a material point from the line the motor is commanding.
Beam nodes are fixed to steel, so the mass matrix is constant and only the pad locations move:

      M u'' + C u' + K(s) u = - [ m_r(s) * theta'' + 2 s' theta' m_1 ]

Internally SI (m, N, rad).  params.py and all outputs are kg, mm, N.m, s.
"""
import numpy as np
from scipy.linalg import eigh

ARCMIN = np.pi / 180 / 60
G0 = 9.80665


# ---------------------------------------------------------------- sections and stiffnesses
def tube(depth_mm, width_mm, wall_mm):
    """Area (m2) and second moment for SIDEWAYS bending (m4) of a square-corner box. Width is horizontal."""
    d, w, t = depth_mm / 1e3, width_mm / 1e3, wall_mm / 1e3
    area = d * w - (d - 2 * t) * (w - 2 * t)
    inertia = (d * w**3 - (d - 2 * t) * (w - 2 * t) ** 3) / 12
    return area, inertia


def column_stiffness(P):
    """Twist stiffness of the column, N.m/rad at the slew axis."""
    od, wall = P.COLUMN_OD / 1e3, P.COLUMN_WALL / 1e3
    J = np.pi / 32 * (od**4 - (od - 2 * wall) ** 4)
    return P.G_STEEL * 1e6 * J / (P.COLUMN_HEIGHT / 1e3)


def pinion_ratio(P):
    return P.RING_TEETH / P.PINION_TEETH


def motor_ratio(P, gearbox):
    """Motor turns (relative to the platform it rides on) per slew turn."""
    return P.GEARBOXES[gearbox]["ratio"] * pinion_ratio(P)


def gearhead_stiffness(P, gearbox):
    """Gearhead data-sheet rigidity referred to the slew axis, N.m/rad."""
    return P.GEARBOXES[gearbox]["rigidity"] * P.GEARBOX_RIGIDITY_FACTOR / ARCMIN * pinion_ratio(P) ** 2


def root_stiffness(P, gearbox, k_mount):
    """Column, gearhead and gearbox mounting in series. gearbox=None means lock pin in."""
    c = 1 / column_stiffness(P)
    if gearbox is not None:
        c += 1 / gearhead_stiffness(P, gearbox) + 1 / k_mount
    return 1 / c


# ---------------------------------------------------------------- finite-element boom
def _beam(L, EI, rhoA):
    k = EI / L**3 * np.array([[12, 6*L, -12, 6*L], [6*L, 4*L*L, -6*L, 2*L*L],
                              [-12, -6*L, 12, -6*L], [6*L, 2*L*L, -6*L, 4*L*L]])
    m = rhoA * L / 420 * np.array([[156, 22*L, 54, -13*L], [22*L, 4*L*L, 13*L, -3*L*L],
                                   [54, 13*L, 156, -22*L], [-13*L, -3*L*L, -22*L, 4*L*L]])
    return k, m


def _hermite(nodes, x):
    """Element index and weights that give deflection at x from (w, slope) at the element ends."""
    e = int(np.clip(np.searchsorted(nodes, x, side="right") - 1, 0, len(nodes) - 2))
    L = nodes[e + 1] - nodes[e]
    z = (x - nodes[e]) / L
    return e, np.array([1 - 3*z*z + 2*z**3, L * (z - 2*z*z + z**3), 3*z*z - 2*z**3, L * (z**3 - z*z)])


class Boom:
    """One boom + end load + root spring. All position arguments in mm (extension reading)."""

    def __init__(self, P, wall, end_mass, end_offset, end_yaw, k_root, k_pad, probe_offset=None, freq_scale=1.0):
        self.P = P
        E = P.E_STEEL * 1e6
        Lo, Lr, Li = P.OUTER_LENGTH / 1e3, P.OUTER_REAR / 1e3, P.INNER_LENGTH / 1e3
        h = P.ELEMENT_LENGTH / 1e3
        Ao, Io = tube(P.OUTER_DEPTH, P.OUTER_WIDTH, wall)
        Ai, Ii = tube(P.INNER_DEPTH, P.INNER_WIDTH, wall)
        # weighed masses are for the weighed wall; other walls are scaled by steel area
        self.m_outer = P.M_OUTER * Ao / tube(P.OUTER_DEPTH, P.OUTER_WIDTH, P.WALL_WEIGHED)[0]
        self.m_inner = P.M_INNER * Ai / tube(P.INNER_DEPTH, P.INNER_WIDTH, P.WALL_WEIGHED)[0]
        self.m_end, self.k_root = end_mass, k_root
        self.Li, self.Lo, self.k_pad = Li, Lo, k_pad * 1e6          # N/mm given in kN/mm -> N/m
        self.poff = (end_offset if probe_offset is None else probe_offset) / 1e3
        self.eoff = end_offset / 1e3
        self.scale = freq_scale

        xo = np.concatenate([np.linspace(-Lr, 0, max(1, round(Lr / h)) + 1)[:-1],
                             np.linspace(0, Lo, round(Lo / h) + 1)])
        xi = np.linspace(-Li, 0, round(Li / h) + 1)                  # measured back from the flange face
        no, ni = len(xo), len(xi)
        n = 2 * (no + ni)
        M, K = np.zeros((n, n)), np.zeros((n, n))
        for nodes, EI, rA, base in ((xo, E * Io, self.m_outer / (Lr + Lo), 0), (xi, E * Ii, self.m_inner / Li, 2 * no)):
            for e in range(len(nodes) - 1):
                k, m = _beam(nodes[e + 1] - nodes[e], EI, rA)
                j = slice(base + 2 * e, base + 2 * e + 4)
                K[j, j] += k
                M[j, j] += m
        self.i0 = 2 * int(np.argmin(abs(xo)))                        # sideways dof at slew axis (held)
        M[self.i0 + 1, self.i0 + 1] += P.J_PLATFORM
        K[self.i0 + 1, self.i0 + 1] += k_root
        f, a = n - 2, self.eoff                                       # flange dof, end-load arm
        M[f, f] += P.M_FLANGE + end_mass
        M[f, f + 1] += end_mass * a
        M[f + 1, f] += end_mass * a
        M[f + 1, f + 1] += end_mass * a * a + end_yaw
        self.keep = np.delete(np.arange(n), self.i0)
        self.M0, self.K0, self.xo, self.xi, self.no, self.n = M, K, xo, xi, no, n
        self.M = M[np.ix_(self.keep, self.keep)]
        self.ir = self.i0                                             # root slope index after deletion of i0
        self.ifl = len(self.keep) - 2
        self._tab = None

    # ---- matrices at one extension reading
    def K(self, s_mm):
        s = s_mm / 1e3
        K = self.K0.copy()
        # pad set 1: outer open end against inner tube; pad set 2: inner inboard end against outer tube
        for xo, xi in ((self.Lo, self.Lo - s), (s - self.Li, -self.Li)):
            g = np.zeros(self.n)
            e, N = _hermite(self.xo, xo); g[2*e:2*e + 4] += N
            e, N = _hermite(self.xi, xi); g[2*self.no + 2*e:2*self.no + 2*e + 4] -= N
            K += self.k_pad * np.outer(g, g)
        return K[np.ix_(self.keep, self.keep)] * self.scale**2

    def rigid(self, s_mm):
        """(unit rotation about slew axis, unit sideways translation) as dof vectors."""
        r, o = np.zeros(self.n), np.zeros(self.n)
        r[0:2*self.no:2], r[1:2*self.no:2] = self.xo, 1
        r[2*self.no::2], r[2*self.no + 1::2] = self.xi + s_mm / 1e3, 1
        o[2*self.no::2] = 1                                          # only the inner tube and head slide
        return r[self.keep], o[self.keep]

    def inertia(self, s_mm):
        """Total inertia about the slew axis, kg.m2 (rotor not included)."""
        r, _ = self.rigid(s_mm)
        return float(r @ self.M @ r)

    def modes(self, s_mm, n=3):
        w2, V = eigh(self.K(s_mm), self.M)
        return np.sqrt(w2[:n]) / 2 / np.pi, V[:, :n]

    def f1(self, s_mm):
        return self.modes(s_mm, 1)[0][0]

    def gap_probe(self):
        v = np.zeros(len(self.keep)); v[self.ifl], v[self.ifl + 1] = 1, self.poff
        return v

    # ---- steady loads (PS-118 4.5)
    def steady_load(self, s_mm, wind=True, slope=True):
        """dof load vector and moment about the slew axis (N.m)."""
        P, s = self.P, s_mm / 1e3
        F = np.zeros(self.n)
        q = 0.5 * P.AIR_DENSITY * P.WIND_SPEED**2
        moment = 0.0
        if wind:
            p = q * P.WIND_CF_BOOM * P.WIND_BOOM_DEPTH / 1e3         # N per m of boom
            moment += p * s * s / 2
            # outer tube takes it out to its open end, inner tube the exposed length beyond
            X = np.linspace(0, self.Lo, 101); d = X[1] - X[0]
            for x in (X[:-1] + X[1:]) / 2:
                e, N = _hermite(self.xo, x); F[2*e:2*e + 4] += p * d * N
            X = np.linspace(self.Lo - s, 0, 101); d = X[1] - X[0]
            for x in (X[:-1] + X[1:]) / 2:
                e, N = _hermite(self.xi, x); F[2*self.no + 2*e:2*self.no + 2*e + 4] += p * d * N
            h = q * P.WIND_CF_HEAD * P.WIND_HEAD_AREA
            moment += h * (s + self.poff)
            F[self.n - 2] += h; F[self.n - 1] += h * self.poff
        F = F[self.keep]
        if slope:
            g = G0 * np.sin(np.radians(P.PAD_SLOPE))
            r, _ = self.rigid(s_mm)
            one = np.zeros(self.n); one[0::2] = 1
            fs = self.M @ one[self.keep] * g
            F = F + fs
            moment += float(r @ fs)
        return F, moment

    def steady_offset(self, s_mm, **kw):
        """Probe centreline offset under steady load, mm."""
        F, _ = self.steady_load(s_mm, **kw)
        return float(self.gap_probe() @ np.linalg.solve(self.K(s_mm), F)) * 1e3

    # ---- time stepping (Newmark, average acceleration), many slew commands at once
    def _tables(self, dt, zeta0, zeta_hi, s_need):
        key = (dt, zeta0, zeta_hi)
        if self._tab is None or self._tab[0] != key:
            self._tab = (key, {})
        tab = self._tab[1]
        for i in s_need:
            if i in tab:
                continue
            s = i * self.P.TABLE_STEP
            K = self.K(s)
            w2, V = eigh(K, self.M)
            w = np.sqrt(w2); z = np.full(len(w), zeta_hi); z[0] = zeta0
            MV = self.M @ V
            C = (MV * (2 * z * w)) @ MV.T
            Ainv = np.linalg.inv(self.M * 4 / dt**2 + C * 2 / dt + K)
            p = V[:, 0] / V[self.ifl, 0]                              # mode 1, unit flange movement
            mp = self.M @ p
            tab[i] = (Ainv, K, C, mp, mp / (p @ mp))
        return tab

    def simulate(self, t, theta, s_mm, zeta0, zeta1, zeta_hi, u0=None, v0=None):
        """
        t: uniform time base.  theta: (nt,) or (nt, ncases) motor command at the slew axis, rad.
        s_mm: (nt,) extension reading.  zeta1: added damping ratio per mm of flange sway.
        Returns dict with probe sway (mm), flange sideways acceleration (m/s2), root torque (N.m), all (nt, ncases).
        """
        dt = t[1] - t[0]
        th = theta.reshape(len(t), -1)
        nc = th.shape[1]
        # central differences of the command; matches how the drive would differentiate it
        thd = np.gradient(th, dt, axis=0)
        thdd = np.zeros_like(th); thdd[1:-1] = (th[2:] - 2 * th[1:-1] + th[:-2]) / dt**2
        s = np.asarray(s_mm, float)
        sd = np.gradient(s, dt) / 1e3
        idx = np.rint(s / self.P.TABLE_STEP).astype(int)
        tab = self._tables(dt, zeta0, zeta_hi, np.unique(idx))
        r0, one = self.rigid(0.0)
        Mr0, M1 = self.M @ r0, self.M @ one                          # m_r(s) = Mr0 + s*M1
        nd = len(self.keep)
        u = np.zeros((nd, nc)) if u0 is None else np.array(u0, float).reshape(nd, -1) * np.ones(nc)
        v = np.zeros((nd, nc)) if v0 is None else np.array(v0, float).reshape(nd, -1) * np.ones(nc)
        gp = self.gap_probe()
        c2 = zeta1 * 1e3 * 3 * np.pi / 4                              # velocity-squared law giving zeta1*amplitude
        _, K, C, mp, pf = tab[idx[0]]
        a = np.linalg.solve(self.M, -K @ u - C @ v - np.outer(Mr0 + s[0] / 1e3 * M1, thdd[0]))
        y, acc, tq = (np.empty((len(t), nc)) for _ in range(3))
        x_fl = s / 1e3
        def out(k):
            y[k] = gp @ u * 1e3
            acc[k] = a[self.ifl] + x_fl[k] * thdd[k] + 2 * sd[k] * thd[k]
            tq[k] = -self.k_root * self.scale**2 * u[self.ir]        # torque the drive puts into the platform
        out(0)
        for k in range(1, len(t)):
            Ainv, K, C, mp, pf = tab[idx[k]]
            vm = pf @ v                                              # mode-1 flange velocity
            F = -np.outer(Mr0 + x_fl[k] * M1, thdd[k]) - np.outer(M1, 2 * sd[k] * thd[k]) \
                - np.outer(mp, c2 * np.abs(vm) * vm)
            rhs = F + self.M @ (4 / dt**2 * u + 4 / dt * v + a) + C @ (2 / dt * u + v)
            un = Ainv @ rhs
            vn = 2 / dt * (un - u) - v
            a = 4 / dt**2 * (un - u) - 4 / dt * v - a
            u, v = un, vn
            out(k)
        return dict(y=y, acc=acc, tq=tq, u=u, v=v, thd=thd, thdd=thdd)


# ---------------------------------------------------------------- motion commands
def trapezoid(t, dist, v, acc, dec=None):
    """Position of a trapezoid (triangle if too short) starting at t=0. Returns position, end time, peak speed."""
    dec = acc if dec is None else dec
    D = abs(dist)
    if D == 0:
        return np.zeros_like(t), 0.0, 0.0
    vp = min(v, np.sqrt(2 * D * acc * dec / (acc + dec)))
    ta, td = vp / acc, vp / dec
    tc = (D - vp * (ta + td) / 2) / vp
    te = ta + tc + td
    tt = np.clip(t, 0, te)
    p = np.where(tt < ta, acc * tt**2 / 2,
        np.where(tt < ta + tc, vp * ta / 2 + vp * (tt - ta), D - dec * (te - tt)**2 / 2))
    return np.sign(dist) * p, te, vp


def moving_average(x, dt, T):
    """AN-31 filter: output is the average of the input over the last T seconds. Handles T between samples."""
    if T <= 0:
        return x
    t = np.arange(len(x)) * dt
    I = np.concatenate([[0], np.cumsum((x[1:] + x[:-1]) / 2) * dt])
    back = np.interp(t - T, t, I)
    early = t < T
    back[early] = x[0] * (t[early] - T)
    return (I - back) / T


def slew_command(t, dist, v, acc, dec, f1_ms, f2_ms):
    """Filtered slew command. Filtering velocity is the same as filtering position from rest."""
    p, te, vp = trapezoid(t, dist, v, acc, dec)
    dt = t[1] - t[0]
    for T in (f1_ms, f2_ms):
        p = moving_average(p, dt, T / 1e3)
    return p, te + (f1_ms + f2_ms) / 1e3, vp


def settle_time(t, y, limit):
    """Last time |y| is outside the limit (0 if never)."""
    out = np.nonzero(np.abs(y) > limit)[0]
    return 0.0 if len(out) == 0 else float(t[min(out[-1] + 1, len(t) - 1)])
