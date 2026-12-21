"""Small planar vortex lattice for the fin, tailcone side plate and ventral fin (all in the plane of symmetry)."""
import numpy as np
def panels(le, te, z, nc, ns):
    """strip between z[0] and z[1]; le, te: x at each end. returns panel corner x/z"""
    P = []
    for j in range(ns):
        e0, e1 = j/ns, (j+1)/ns
        z0, z1 = z[0]+(z[1]-z[0])*e0, z[0]+(z[1]-z[0])*e1
        l0, l1 = le[0]+(le[1]-le[0])*e0, le[0]+(le[1]-le[0])*e1
        t0, t1 = te[0]+(te[1]-te[0])*e0, te[0]+(te[1]-te[0])*e1
        for i in range(nc):
            c0, c1 = (t0-l0)/nc, (t1-l1)/nc
            P.append((l0+(i+.25)*c0, z0, l1+(i+.25)*c1, z1, (l0+l1)/2+(i+.75)*(c0+c1)/2, (z0+z1)/2))
    return P
def solve(P):
    """unit sideslip; returns side force slope (per rad, as area) and bound vortex mid x for each panel"""
    P = np.array(P); n = len(P)
    xa, za, xb, zb, xc, zc = [P[:, k] for k in range(6)]
    X = xc[:, None]; Z = zc[:, None]
    def seg(x1, z1, x2, z2):                      # planar Biot-Savart normal component, unit circulation
        rx1, rz1, rx2, rz2 = X-x1, Z-z1, X-x2, Z-z2
        cr = rx1*rz2-rz1*rx2; n1 = np.hypot(rx1, rz1); n2 = np.hypot(rx2, rz2)
        dot = (x2-x1)*(rx1/n1-rx2/n2)+(z2-z1)*(rz1/n1-rz2/n2)
        return np.where(np.abs(cr) < 1e-9, 0, dot/(4*np.pi*np.where(np.abs(cr) < 1e-9, 1, cr)))
    far = 1e5
    A = seg(xa, za, xb, zb)+seg(xb, zb, xb+far, zb)+seg(xa+far, za, xa, za)
    g = np.linalg.solve(A, np.ones(n))
    F = 2*g*(zb-za); s = np.sign(F.sum())
    return F*s, (xa+xb)/2
if __name__ == '__main__':
    for AR in (1, 2, 6):                           # rectangular wing check
        F, x = solve(panels((0, 0), (1, 1), (0, AR), 4, 24)); print(AR, F.sum()/AR, 2*np.pi*AR/(2+np.sqrt(AR**2+4)))
