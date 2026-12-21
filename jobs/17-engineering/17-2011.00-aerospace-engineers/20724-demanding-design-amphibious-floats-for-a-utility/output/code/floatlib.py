"""SB float geometry and free-to-trim hydrostatics. Units: inch, lb, degree.
Float axes: X aft from bow, Y from float centerline, Z up from keel baseline."""
import numpy as np
from scipy.optimize import brentq

RHO = 62.4/1728.0      # fresh water, lb/cu in (62.4 lb/cu ft is the figure on the SB-12 Scaling sheet)
PL, PB, PD, PSTEP = 200.0, 30.0, 24.0, 106.0
PARENT = np.array([   # X, keel Z, chine Y, chine Z, deck edge Y, deck edge Z, deck center Z
 [0,20.2,1.6,20.9,1.6,22.4,22.6],[5,14.8,5.4,18.6,4.6,23,23.4],[10,11.2,7.8,16.7,6.7,23.5,24.1],
 [20,6.5,10.8,13.6,9.3,24.1,25],[30,3.5,12.7,11.3,10.9,24.4,25.5],[40,1.7,13.9,9.5,12,24.5,25.7],
 [50,0.7,14.6,8.1,12.6,24.5,25.7],[60,0.2,15,7.2,12.9,24.4,25.6],[70,0,15,6.7,12.9,24.3,25.5],
 [80,0,15,6.4,12.9,24.2,25.4],[90,0,15,6.2,12.9,24.1,25.3],[100,0,15,6.1,12.9,24,25.2],
 [106,0,15,6.1,12.9,24,25.2],[106,1.5,15,7.6,12.9,24,25.2],[120,3.2,15,9.2,12.9,23.9,25.1],
 [130,4.4,14.8,10.2,12.7,23.7,24.9],[140,5.6,14.4,11.2,12.4,23.5,24.7],[150,6.8,13.7,12.1,11.8,23.2,24.4],
 [160,8,12.6,12.8,10.9,22.9,24],[170,9.2,11.1,13.4,9.7,22.6,23.5],[180,10.4,9,13.9,8,22.3,23],
 [190,11.6,6,14.2,5.5,22,22.5],[200,12.8,1.8,14.4,1.8,21.7,21.9]], float)
STEP_ROW = 12          # forward face of step; row 13 is the aft face


class Float:
    def __init__(s, L, B, D, main_x0, nose_xc, bulkheads=(), boxes=True, ds=1.0,
                 main=(34.0, 12.5, 15.0), nose=(22.0, 8.5, 18.0)):
        s.L, s.B, s.D = L, B, D
        s.kl, s.kb, s.kd = L/PL, B/PB, D/PD
        s.step = PSTEP*s.kl
        s.off = PARENT*np.array([s.kl, s.kd, s.kb, s.kd, s.kb, s.kd, s.kd])
        s.main_x0, s.nose_xc = main_x0, nose_xc
        s.boxes = []
        if boxes:
            s.boxes = [(main_x0, main_x0+main[0], main[1]/2, main[2]),
                       (nose_xc-nose[0]/2, nose_xc+nose[0]/2, nose[1]/2, nose[2])]
        s.bh = list(bulkheads)
        s._slices(ds)

    def at(s, x):
        """offsets at x (aft face at the step itself)"""
        o = s.off
        i = np.searchsorted(o[:, 0], x, side='right')-1
        i = np.clip(i, 0, len(o)-2)
        t = (x-o[i, 0])/(o[i+1, 0]-o[i, 0])
        return o[i]+(o[i+1]-o[i])*np.asarray(t)[..., None]

    def _slices(s, ds):
        brk = set(np.round(s.off[:, 0], 6)) | set(s.bh)
        for b in s.boxes: brk |= {b[0], b[1]}
        brk = sorted(brk)
        g = []
        a = 1/np.sqrt(3)                      # 2 point Gauss in each slice: exact for the quadratic section area
        for x0, x1 in zip(brk[:-1], brk[1:]):
            n = max(1, int(np.ceil((x1-x0)/(2*ds)))); h = (x1-x0)/n
            for k in range(n):
                m = x0+(k+.5)*h
                g += [(m-a*h/2, h/2), (m+a*h/2, h/2)]
        g = np.array(g); s.x, s.w = g[:, 0], g[:, 1]
        o = s.at(s.x); zk, yc, zc, ye, ze, zd = o[:, 1:].T
        z0 = 0*zk
        s.hull = np.stack([np.stack([z0, zk], -1), np.stack([yc, zc], -1), np.stack([ye, ze], -1), np.stack([z0, zd], -1),
                           np.stack([-ye, ze], -1), np.stack([-yc, zc], -1)], 1)
        s.vmask = np.zeros(len(s.x), bool)
        s.void = np.zeros((len(s.x), 6, 2))
        for (a0, a1, hw, zt) in s.boxes:
            m = (s.x > a0) & (s.x < a1); s.vmask |= m
            zb = zk+(zc-zk)*hw/yc
            P = np.stack([np.stack([z0, zk], -1), np.stack([z0+hw, zb], -1), np.stack([z0+hw, z0+zt], -1), np.stack([z0, z0+zt], -1),
                          np.stack([z0-hw, z0+zt], -1), np.stack([z0-hw, zb], -1)], 1)
            s.void[m] = P[m]
        s.comp = np.searchsorted(np.array(s.bh), s.x)

    @staticmethod
    def _clip(P, ny, nz, c):
        """area and first moments (y,z) of polygons P (n,k,2) below the line ny*y+nz*z=c (c: n)"""
        q = ny*ny+nz*nz
        ref = np.stack([ny*c/q, nz*c/q], -1)[:, None, :]
        A = P-ref; B = np.roll(P, -1, 1)-ref
        sa = A@np.array([ny, nz]); sb = B@np.array([ny, nz])
        den = np.where(np.abs(sa-sb) < 1e-12, 1.0, sa-sb)
        t = np.clip(sa/den, 0, 1)[..., None]
        X = A+(B-A)*t
        a = np.where((sa > 0)[..., None], X, A); b = np.where((sb > 0)[..., None], X, B)
        out = (sa > 0) & (sb > 0)
        cr = a[..., 0]*b[..., 1]-a[..., 1]*b[..., 0]; cr = np.where(out, 0, cr)/2
        ar = cr.sum(1)
        m = (cr[..., None]*(a+b)/3).sum(1)+ar[:, None]*ref[:, 0, :]
        return ar, m

    def volume(s, nx, ny, nz, d, flooded=()):
        """volume and first moments about float axes below plane n.r=d"""
        c = d-nx*s.x
        A, M = s._clip(s.hull, ny, nz, c)
        if s.vmask.any():
            k = s.vmask
            a2, m2 = s._clip(s.void[k], ny, nz, c[k])
            A = A.copy(); M = M.copy(); A[k] -= a2; M[k] -= m2
        w = s.w
        if len(flooded): w = np.where(np.isin(s.comp, list(flooded)), 0, w)
        V = (A*w).sum()
        return V, np.array([(A*w*s.x).sum(), (M[:, 0]*w).sum(), (M[:, 1]*w).sum()])

    def gross(s):
        V, _ = s.volume(0, 0, 1, 1e4); return V

    def comp_volumes(s):
        A, _ = s._clip(s.hull, 0, 1, 0*s.x+1e4)
        if s.vmask.any():
            a2, _ = s._clip(s.void[s.vmask], 0, 1, 0*s.x[s.vmask]+1e4); A = A.copy(); A[s.vmask] -= a2
        return np.array([(A*s.w)[s.comp == i].sum() for i in range(len(s.bh)+1)])


class Seaplane:
    """two floats at y=+/-sp/2. CG given in float axes (X from bow, Y from airplane centerline, Z from keel baseline)"""
    def __init__(s, fl, spacing): s.f, s.sp = fl, spacing

    def disp(s, n, d, flood=((), ())):
        V = 0; M = np.zeros(3)
        for side, fc in zip((-1, 1), flood):
            y0 = side*s.sp/2
            v, m = s.f.volume(n[0], n[1], n[2], d-n[1]*y0, fc)
            V += v; M += m+np.array([0, v*y0, 0])
        return V, M

    @staticmethod
    def n(trim, heel):
        """up vector in float axes. trim + bow up, heel + right (+Y) side down; deg"""
        t, h = np.radians(trim), np.radians(heel)
        return np.array([-np.sin(t), -np.sin(h)*np.cos(t), np.cos(h)*np.cos(t)])

    def level(s, W, trim, heel, flood=((), ()), d0=None):
        """waterplane height d that floats weight W at a given attitude: safeguarded secant/bisection"""
        n = s.n(trim, heel); V0 = W/RHO
        lo, hi = (d0-6, d0+6) if d0 is not None else (-60., 120.)
        f = lambda d: s.disp(n, d, flood)[0]-V0
        a, b = f(lo), f(hi)
        while a > 0: lo -= 40; a = f(lo)
        while b < 0:
            hi += 40; b = f(hi)
            if hi > 400: return None
        d = brentq(f, lo, hi, xtol=1e-5, rtol=1e-12)
        V, M = s.disp(n, d, flood)
        return n, d, M/V

    @staticmethod
    def dn(trim, heel):
        t, h = np.radians(trim), np.radians(heel)
        return (np.array([-np.cos(t), np.sin(h)*np.sin(t), -np.cos(h)*np.sin(t)]),
                np.array([0, -np.cos(h)*np.cos(t), -np.sin(h)*np.cos(t)]))

    def grad(s, p, W, cg, flood, d0=None):
        """arm of the weight/buoyancy couple about the trim and heel axes, in. This is the exact gradient per radian of the
        height of the CG above the center of buoyancy at constant displacement."""
        r = s.level(W, p[0], p[1], flood, d0); n, d, cb = r
        a, b = s.dn(*p); v = np.asarray(cg)-cb
        return np.array([v@a, v@b]), d, r

    def equilibrium(s, W, cg, flood=((), ()), start=(0., 0.), cap=2.0, tol=1e-4, nmax=150):
        """Follow the attitude downhill from 'start' to the first stable attitude (minimum potential energy at constant
        displacement). Newton steps, each capped at 'cap' degrees, so it cannot jump over a barrier."""
        p = np.array(start, float); e = 0.05; R = np.pi/180; ok = False; d = None
        for it in range(nmax):
            G, d, r = s.grad(p, W, cg, flood, d)
            ga = s.grad(p+[e, 0], W, cg, flood, d)[0]; gb = s.grad(p+[0, e], W, cg, flood, d)[0]
            H = np.column_stack([ga-G, gb-G])/(e*R); H = (H+H.T)/2
            ev, Q = np.linalg.eigh(H)
            step = -(Q@((Q.T@G)/np.maximum(np.abs(ev), 1.0)))/R
            k = np.abs(step).max()
            if k > cap: step *= cap/k
            if k < tol:
                ok = ev.min() > 0; break
            p = p+step
            if abs(p[1]) > 60 or abs(p[0]) > 45: break
        n, d, cb = r
        return dict(ok=bool(ok), trim=float(p[0]), heel=float(p[1]), n=n, d=d, cb=cb, gm=ev, GMt=H[1, 1], GMl=H[0, 0])

    def trimmed(s, W, cg, heel, flood, start):
        """fixed heel, free to trim: returns trim and righting arm in heel (in). + means it wants to heel further (+Y down) is
        negative here: value = d(height)/d(heel), so at heel beyond equilibrium a same-sign value is restoring."""
        t = start; e = 0.05; R = np.pi/180; d = None
        for _ in range(60):
            g, d, _r = s.grad((t, heel), W, cg, flood, d); g2 = s.grad((t+e, heel), W, cg, flood, d)[0]
            k = max(abs(g2[0]-g[0])/(e*R), 1.0); dt = np.clip(-g[0]/k/R, -2, 2)
            if abs(dt) < 1e-3: break
            t += dt
        return t, g[1]
