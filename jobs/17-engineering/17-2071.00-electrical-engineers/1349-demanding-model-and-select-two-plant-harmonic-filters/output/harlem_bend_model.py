#!/usr/bin/env python3
"""
HARLEM BEND STRIP & TUBE - 69/12.47 kV HARMONIC AND FILTER MODEL

Software : Python 3.9 or later with NumPy 1.22 or later (both free). Nothing else is needed.
           Issued results were made with Python 3.13 and NumPy 2.x.
Run      : python harlem_bend_model.py                     all cases, results to ./model_results/*.csv
           python harlem_bend_model.py --data <folder>     also re-derives the source strength and the
                                                           drive spectrum from the raw recorder files
Change   : edit the INPUTS block only. Every input carries its source document.

Method (AE-07 issue 5): balanced positive-sequence nodal model, one solution per harmonic order.
  Utility R ~ sqrt(h), X ~ h.  Transformers R and X ~ h.  Running motors X = 0.17 pu, R ~ sqrt(h).
  Drives are current sources.  Utility ambient is a voltage source behind the utility impedance.
  The three sources (mill 1, mill 2, ambient) are solved one at a time and their MAGNITUDES are added.
  Each filter takes its own corner of the stock-list tolerance: C 0/+5 %, L +/-3 % (16 pairs per case).
  Component duty is taken with the 12.47 kV bus at 105 % at 60 Hz.
"""
import argparse, csv, itertools, os, sys
import numpy as np

# ===================================================================== INPUTS
F0 = 60.0
KV, KV69 = 12.47, 69.0
ORDERS = [3, 5, 7, 11, 13, 17, 19, 23, 25]

# Utility letter TP-26-0931 (410 minimum, 1240 equipment duty); 527 is identified from the 13 Sep
# fault-recorder capture (see identify_source)
FAULT_MVA = {"min": 410.0, "measured": 527.0, "duty": 1240.0}
UTIL_XR = 10.0
AMBIENT = {3: 0.4, 5: 1.3, 7: 0.7, 11: 0.3, 13: 0.2, 17: 0.05, 19: 0.05, 23: 0.05, 25: 0.05}  # % of 69 kV
POD_KV = (71.2, 72.0, 72.5)      # delivery voltage: low, scheduled, high

# One-line E-101 rev 7
T_MVA, T_Z, T_XR = 15.0, {"T1": 8.04, "T2": 7.91}, 20.0      # X/R from AE-07

# Load schedule LS-12 rev D, coincident maximum:  kW, kvar, drive kVA, motor kVA
LOAD = {"A": dict(P=8036., Q=7244., drive_kVA=8286., motor_kVA=2600., motor_kW=2236., motor_idle=520.),
        "B": dict(P=8124., Q=6820., drive_kVA=7273., motor_kVA=3400., motor_kW=2924., motor_idle=790.)}
# kvar is the recorder value at 24 Sep 14:30, when both mains read exactly the LS-12 kW.

# Drive spectrum, % of drive fundamental: site measurement, capacitor bank OUT (see derive_spectrum)
SPECTRUM = {"A": {3: 0.64, 5: 21.78, 7: 8.69, 11: 6.68, 13: 4.65, 17: 2.92, 19: 2.13, 23: 1.42, 25: 1.11},
            "B": {3: 0.67, 5: 21.24, 7: 8.45, 11: 6.44, 13: 4.49, 17: 2.86, 19: 2.04, 23: 1.33, 25: 1.02}}
TYPICAL = {3: 0, 5: 17.5, 7: 11., 11: 4.5, 13: 2.9, 17: 1.5, 19: 1.0, 23: 0.9, 25: 0.8}   # IM-7714 app. B, comparison only
# Highest single 10-min value of each order, the two mills NOT at the same time (sensitivity only), A
PEAK10 = {"A": {3: 2.7, 5: 84.91, 7: 33.87, 11: 25.89, 13: 17.87, 17: 11.46, 19: 8.21, 23: 5.52, 25: 4.37},
          "B": {3: 2.7, 5: 72.22, 7: 28.85, 11: 21.89, 13: 15.15, 17: 9.78, 19: 6.92, 23: 4.52, 25: 3.53}}

BANK_A_UF = 1.0303 * 4 * 300e3 / 7200.0**2 / (2 * np.pi * F0) * 1e6    # EM-CAP-A: 4 x 300 kvar/ph, +3.03 % as tested

# Stock list SL-26-10: kV, kvar, free units
CAPS = {"PL-720-200": (7.20, 200, 64), "PL-720-300": (7.20, 300, 90), "PL-762-200": (7.62, 200, 12),
        "PL-796-200": (7.96, 200, 48), "PL-796-300": (7.96, 300, 72), "PL-796-400": (7.96, 400, 60),
        "PL-832-200": (8.32, 200, 30), "PL-832-300": (8.32, 300, 84), "PL-832-400": (8.32, 400, 78),
        "PL-954-200": (9.54, 200, 24), "PL-954-300": (9.54, 300, 66), "PL-954-400": (9.54, 400, 72),
        "PL-996-200": (9.96, 200, 8)}
# mH, 60 Hz A, 5th A, total rms A, free three-phase sets
REACTORS = {"FR-345": (3.45, 310, 75, 320, 4), "FR-380": (3.80, 310, 75, 320, 3), "FR-415": (4.15, 280, 75, 290, 4),
            "FR-455": (4.55, 260, 75, 270, 6), "FR-544": (5.44, 240, 90, 260, 4), "FR-660": (6.60, 240, 70, 255, 3)}
REACTOR_XR, OTHER_ORDER_A = 45.0, 80.0
TOLERANCE = list(itertools.product((0.0, 0.05), (-0.03, 0.03)))          # (dC, dL)

RELEASE = ("PL-796-300", 5, "FR-544")

# Limits. Drive builder IM-7714; IEEE 18 overload limits; IEEE 519-2022 at 69 kV
V_IND, V_THD = 3.5, 8.0
CAP_LIM = dict(rms=1.10, peak=1.20, amps=1.35, kvar=1.35)
PCC_V_IND, PCC_V_THD = 3.0, 5.0
TDD_ROWS = [(20, (4, 2, 1.5, 0.6), 5), (50, (7, 3.5, 2.5, 1.0), 8), (100, (10, 4.5, 4, 1.5), 12),
            (1000, (12, 5.5, 5, 2), 15), (1e9, (15, 7, 6, 2.5), 20)]

# Schedule LPS-69
RATE, PF_MIN, MAX_LEAD = 11.85, 0.95, 1500.0
# Billing history: month, kW, kvar, bank A in service at that interval (EM-CAP-A), PF adjustment billed $
BILLING = [("2025-10", 15144, 13344, 0, 47855.04), ("2025-11", 14832, 8832, 1, 18619.43), ("2025-12", 14232, 8196, 1, 16145.19),
           ("2026-01", 14544, 12708, 0, 45089.30), ("2026-02", 14952, 13008, 0, 46057.71), ("2026-03", 15240, 9288, 1, 20300.96),
           ("2026-04", 15396, 9468, 1, 20985.18), ("2026-05", 15552, 13752, 0, 49455.98), ("2026-06", 16008, 15240, 0, 59214.12),
           ("2026-07", 16248, 11472, 1, 31343.53), ("2026-08", 16164, 15636, 0, 61538.98), ("2026-09", 16224, 15276, 0, 58627.03)]
# ============================================================================

W0 = 2 * np.pi * F0
ZB = KV**2                       # ohm at 1 MVA
VLN = KV * 1000 / np.sqrt(3)


def z_util(mva, h):
    x = ZB / mva / np.sqrt(1 + 1 / UTIL_XR**2)
    return x / UTIL_XR * np.sqrt(h) + 1j * x * h


def z_xfmr(t, h):
    x = T_Z[t] / 100 * ZB / T_MVA / np.sqrt(1 + 1 / T_XR**2)
    return (x / T_XR + 1j * x) * h


def z_motor(kva, h):
    x = 0.17 * ZB / (kva / 1000)
    return x / 8 * np.sqrt(h) + 1j * x * h


class Filter:
    """Single-tuned, ungrounded wye, n units per phase."""
    def __init__(self, cap, n, reactor, dC=0.0, dL=0.0):
        self.kv, self.kvar, _ = CAPS[cap]
        self.n = n
        self.L, self.i60, self.i5, self.irms, _ = REACTORS[reactor]
        self.xc = 1000 * self.kv**2 / self.kvar / n / (1 + dC)
        self.xl = W0 * self.L / 1000 * (1 + dL)
        self.h0 = np.sqrt(self.xc / self.xl)
        self.mvar = ZB / (self.xc - self.xl)          # at 12.47 kV

    def z(self, h):
        return self.xl * h / REACTOR_XR + 1j * (self.xl * h - self.xc / h)


class Bank:
    """Existing bank A, plain capacitor."""
    def __init__(self, uF):
        self.xc = 1e6 / (W0 * uF)

    def z(self, h):
        return -1j * self.xc / h


def injections(basis="measured"):
    if basis == "peak10":
        return PEAK10
    sp = SPECTRUM if basis == "measured" else {"A": TYPICAL, "B": TYPICAL}
    return {b: {h: sp[b][h] / 100 * LOAD[b]["drive_kVA"] / np.sqrt(3) / KV for h in ORDERS} for b in "AB"}


def solve(mva, topo, fa, fb, ja=1.0, jb=1.0, ka=None, kb=None, amb=1.0, basis="measured", cancel=False):
    """topo: 'N' normal, 'T2out' / 'T1out' tie closed on the other transformer.
    Returns percent volts and amps by order. 'IPc' is the plant's own current at 69 kV, 'IP' includes the
    current the utility ambient drives."""
    ka = LOAD["A"]["motor_kVA"] if ka is None else ka
    kb = LOAD["B"]["motor_kVA"] if kb is None else kb
    J = injections(basis)
    r = {k: {} for k in ("VA", "VB", "VP", "IFA", "IFB", "IPc", "IP")}
    for h in ORDERS:
        ys = 1 / z_util(mva, h)
        ya = 1 / z_motor(ka, h) + (1 / fa.z(h) if fa else 0)
        yb = 1 / z_motor(kb, h) + (1 / fb.z(h) if fb else 0)
        E = amb * AMBIENT[h] / 100 * VLN
        JA, JB = ja * J["A"][h], jb * J["B"][h]
        if topo == "N":
            y1, y2 = 1 / z_xfmr("T1", h), 1 / z_xfmr("T2", h)
            Y = np.array([[ys + y1 + y2, -y1, -y2], [-y1, y1 + ya, 0], [-y2, 0, y2 + yb]])
            src, ib = [[0, JA, 0], [0, 0, JB], [E * ys, 0, 0]], 2
        else:
            yt = 1 / z_xfmr("T1" if topo == "T2out" else "T2", h)
            Y = np.array([[ys + yt, -yt], [-yt, yt + ya + yb]])
            src, ib = [[0, JA], [0, JB], [E * ys, 0]], 1
        if cancel and h in (5, 7, 17, 19):            # D-d0 against D-yn11: these orders oppose
            src = [list(np.array(src[0]) - np.array(src[1])), [0] * len(src[0]), src[2]]
        V = [np.linalg.solve(Y, np.array(s, complex)) for s in src]
        tot = lambda k: sum(abs(v[k]) for v in V)
        r["VP"][h], r["VA"][h], r["VB"][h] = (tot(k) / VLN * 100 for k in (0, 1, ib))
        r["IFA"][h] = tot(1) / abs(fa.z(h)) if fa else 0.0
        r["IFB"][h] = tot(ib) / abs(fb.z(h)) if fb else 0.0
        own = abs(V[0][0] * ys) + abs(V[1][0] * ys)
        r["IPc"][h] = own * KV / KV69
        r["IP"][h] = (own + abs((V[2][0] - E) * ys)) * KV / KV69
    return r


rss = lambda d: float(np.sqrt(sum(v * v for v in d.values())))


def duty(f, I, vbus=1.05):
    i1 = vbus * VLN / (f.xc - f.xl)
    total = float(np.hypot(i1, rss(I)))
    vh = {h: I[h] * f.xc / h for h in ORDERS}
    v1 = i1 * f.xc
    kv = 1000 * f.kv
    return dict(i60=i1, i5=I[5], iother=float(np.sqrt(sum(I[h]**2 for h in ORDERS if h != 5))), irms=total,
                u_i60=i1 / f.i60, u_i5=I[5] / f.i5, u_irms=total / f.irms,
                c_rms=float(np.hypot(v1, rss(vh))) / kv, c_peak=(v1 + sum(vh.values())) / kv,
                c_amps=total / (f.n * f.kvar / f.kv), c_kvar=(v1 * i1 + sum(vh[h] * I[h] for h in ORDERS)) / 1000 / f.n / f.kvar)


def case(build, topo, sources=("min", "measured", "duty"), fa=True, fb=True, tol=None, vbus=1.05, **kw):
    """Worst value of each result over the sources and tolerance pairs."""
    w = {k: {h: 0.0 for h in ORDERS} for k in ("VA", "VB", "VP", "IFA", "IFB", "IPc", "IP")}
    s = {}
    tol = tol or [(a, b) for a in (TOLERANCE if fa else [None]) for b in (TOLERANCE if fb else [None])]
    for src in sources:
        mva = FAULT_MVA[src] if isinstance(src, str) else src
        for ta, tb in tol:
            A = Filter(*build, *ta) if fa and build else None
            B = Filter(*build, *tb) if fb and build else None
            r = solve(mva, topo, A, B, **kw)
            for k in w:
                for h in ORDERS:
                    w[k][h] = max(w[k][h], r[k][h])
            one = dict(thdA=rss(r["VA"]), thdB=rss(r["VB"]), thdP=rss(r["VP"]), tddA=rss(r["IPc"]))
            for f, key in ((A, "IFA"), (B, "IFB")):
                if f:
                    for k, v in duty(f, r[key], vbus).items():
                        one[k] = max(one.get(k, 0), v)
            for k, v in one.items():
                if v > s.get(k, 0):
                    s[k] = v
                    if k == "i5":
                        s["i5_at"] = f"{src}, A C{ta[0]*100:+.0f}% L{ta[1]*100:+.0f}%" if ta else src
                        s["i5_at"] += f", B C{tb[0]*100:+.0f}% L{tb[1]*100:+.0f}%" if tb else ""
    s["vmax"] = max(max(w["VA"].values()), max(w["VB"].values()))
    s["vmax_order"] = max(ORDERS, key=lambda h: max(w["VA"][h], w["VB"][h]))
    s["thd"] = max(s["thdA"], s["thdB"])
    return w, s


def passes(s, caps=True):
    ok = s["vmax"] <= V_IND and s["thd"] <= V_THD
    if "u_i5" in s:
        ok = ok and max(s["u_i60"], s["u_i5"], s["u_irms"], s["iother"] / OTHER_ORDER_A) <= 1
        if caps:
            ok = ok and s["c_rms"] <= CAP_LIM["rms"] and s["c_peak"] <= CAP_LIM["peak"] and s["c_amps"] <= CAP_LIM["amps"] and s["c_kvar"] <= CAP_LIM["kvar"]
    return ok


def matched_pairs(tol=0.03):
    """Tolerance pairs whose as-built C x L products are within tol of each other."""
    g = [(c, l) for c in np.linspace(0, .05, 6) for l in np.linspace(-.03, .03, 7)]
    k = lambda t: (1 + t[0]) * (1 + t[1])
    return [(a, b) for a in g for b in g if abs(k(a) / k(b) - 1) <= tol + 1e-9]


# ------------------------------------------------------------------ 60 Hz load flow and billing
def loadflow(PA, QA, PB, QB, vpod, qa=0.0, qb=0.0, topo="N", mva=None, tap=1.0):
    """MW, Mvar at 12.47 kV. qa, qb = filter Mvar at 12.47 kV. vpod in kV (behind mva if mva given).
    tap = NLTC position, 1.025 is one step up. Returns V bus A, V bus B (pu), P, Q at the meter, V at the meter (kV)."""
    e = vpod / KV69 + 0j
    z = {t: complex(z_xfmr(t, 1)) / ZB for t in T_Z}
    zs = complex(z_util(mva, 1)) / ZB if mva else 0
    vs, a, b = e, e / tap, e / tap
    for _ in range(100):
        ia = np.conj((PA + 1j * (QA - qa * abs(a)**2)) / a)
        ib = np.conj((PB + 1j * (QB - qb * abs(b)**2)) / b)
        vs = e - (ia + ib) / tap * zs
        if topo == "N":
            a, b = vs / tap - ia * z["T1"], vs / tap - ib * z["T2"]
        else:
            a = b = vs / tap - (ia + ib) * z["T1" if topo == "T2out" else "T2"]
    S = vs * np.conj((ia + ib) / tap)
    return abs(a), abs(b), S.real, S.imag, abs(vs) * KV69


def monthly_loads():
    """Take the transformers and bank A back out of each metered interval."""
    out = []
    fp = LOAD["A"]["P"] / (LOAD["A"]["P"] + LOAD["B"]["P"])
    fq = LOAD["A"]["Q"] / (LOAD["A"]["Q"] + LOAD["B"]["Q"])
    qbank = 3 * (VLN**2 * W0 * BANK_A_UF * 1e-6) / 1e6
    for m, p, q, bank, pen in BILLING:
        x, y = p / 1000, q / 1000
        for _ in range(60):
            _, _, P, Q, _ = loadflow(x * fp, y * fq, x * (1 - fp), y * (1 - fq), POD_KV[1], qa=bank * qbank)
            x, y = x + p / 1000 - P, y + q / 1000 - Q
        out.append((m, x * fp, y * fq, x * (1 - fp), y * (1 - fq)))
    return out


def bill(P_MW, Q_Mvar):
    pf = round(P_MW / np.hypot(P_MW, Q_Mvar), 3)
    return pf, max(0.0, PF_MIN / pf - 1) * RATE * P_MW * 1000


def year(mvar, feb_T2out=True, vpod=POD_KV[1], tap=1.0):
    rows = []
    for m, PA, QA, PB, QB in monthly_loads():
        topo = "T2out" if feb_T2out and m.endswith("-02") else "N"
        a, b, P, Q, _ = loadflow(PA, QA, PB, QB, vpod, mvar, mvar, topo, tap=tap)
        pf, pen = bill(P, Q)
        rows.append((m, P, Q, pf, pen, a, b))
    return rows


# ------------------------------------------------------------------ one unit out (unbalanced)
def unit_out(build, mva, topo, dC=0.0, dL=0.0, lost=1, vbus=1.0, dC_phase=(0, 0, 0)):
    """Filter A with `lost` units out of phase A. Returns neutral volts at 60 Hz, worst phase amps at the 5th,
    worst remaining-unit 60 Hz voltage (pu of unit rating)."""
    f = Filter(*build, dC, dL)
    xc = [f.xc / (1 + d) for d in dC_phase]
    xc[0] *= f.n / (f.n - lost)
    a = np.exp(-2j * np.pi / 3)
    def star(h, E, zth):
        ph = [E, E * a, E * a * a] if h != 5 else [E, E / a, E / a / a]
        z = [zth + f.xl * h / REACTOR_XR + 1j * (f.xl * h - x / h) for x in xc]
        vn = sum(e / q for e, q in zip(ph, z)) / sum(1 / q for q in z)
        return vn, [(e - vn) / q for e, q in zip(ph, z)]
    vn1, i1 = star(1, vbus * VLN, 0)
    # 5th: Thevenin at the bus without filter A, sources added by magnitude
    other = Filter(*build)
    v_open = solve(mva, topo, None, other)["VA"][5] / 100 * VLN
    zt, zu = z_xfmr("T1", 5), z_util(mva, 5)
    ma, mb = z_motor(LOAD["A"]["motor_kVA"], 5), z_motor(LOAD["B"]["motor_kVA"], 5)
    if topo == "N":
        zup = zt + 1 / (1 / zu + 1 / (z_xfmr("T2", 5) + 1 / (1 / mb + 1 / other.z(5))))
        zth = 1 / (1 / zup + 1 / ma)
    else:
        zth = 1 / (1 / (zt + zu) + 1 / ma + 1 / mb + 1 / other.z(5))
    _, i5 = star(5, v_open, zth)
    return abs(vn1), max(abs(x) for x in i5), max(abs(i) * x for i, x in zip(i1, xc)) / (1000 * f.kv)


def scan(mva, topo, A, B, hs):
    """Driving-point impedance at bus A, ohm."""
    z = []
    for h in hs:
        ya = 1 / z_motor(LOAD["A"]["motor_kVA"], h) + (1 / A.z(h) if A else 0)
        yb = 1 / z_motor(LOAD["B"]["motor_kVA"], h) + (1 / B.z(h) if B else 0)
        if topo == "N":
            zo = 1 / (1 / z_util(mva, h) + 1 / (z_xfmr("T2", h) + 1 / yb))
            z.append(abs(1 / (ya + 1 / (z_xfmr("T1", h) + zo))))
        else:
            z.append(abs(1 / (ya + yb + 1 / (z_xfmr("T1", h) + z_util(mva, h)))))
    return np.array(z)


# ------------------------------------------------------------------ derivations from the raw files
def ring_frequency(mva, motor_a=500.0, motor_b=790.0, uF=BANK_A_UF):
    """Undamped natural frequency, Hz, of bank A against the system. Motors as running at 06:10 on 13 Sep."""
    x = lambda z: z.imag
    up = x(z_xfmr("T1", 1)) + 1 / (1 / x(z_util(mva, 1)) + 1 / (x(z_xfmr("T2", 1)) + x(z_motor(motor_b, 1))))
    xt = 1 / (1 / up + 1 / x(z_motor(motor_a, 1)))
    return F0 * np.sqrt(1e6 / (W0 * uF) / xt)


def identify_source(f_ring, sigma=0.0, **kw):
    fn = np.hypot(f_ring, sigma / 2 / np.pi)
    lo, hi = 200.0, 3000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ring_frequency(mid, **kw) < fn else (lo, mid)
    return mid


def fit_ring(path):
    """Damped-sine fit to the positive-sequence (alpha, beta) bank current, 3 to 160 ms after trigger."""
    d = np.genfromtxt(path, delimiter=",", comments="#", skip_header=6)
    t, i = d[:, 0] / 1000, d[:, 4:7]
    y = np.c_[(2 * i[:, 0] - i[:, 1] - i[:, 2]) / 3, (i[:, 1] - i[:, 2]) / np.sqrt(3)]
    m = (t > 0.003) & (t < 0.160)
    t, y = t[m] - 0.003, y[m]
    base = np.array([g(h * W0 * t) for h in (1, 3, 5, 7, 11, 13) for g in (np.cos, np.sin)]).T
    def cost(f, s):
        A = np.c_[np.exp(-s * t) * np.cos(2 * np.pi * f * t), np.exp(-s * t) * np.sin(2 * np.pi * f * t), base]
        c = np.linalg.lstsq(A, y, rcond=None)[0]
        return ((A @ c - y)**2).sum()
    f, s, df, ds = 370.0, 40.0, 16.0, 16.0
    while df > 1e-3:
        best = min((cost(f + a * df, max(1, s + b * ds)), f + a * df, max(1, s + b * ds)) for a in (-1, 0, 1) for b in (-1, 0, 1))
        if best[1] == f and best[2] == s:
            df, ds = df / 2, ds / 2
        f, s = best[1], best[2]
    return f, s


def read_recorder(p):
    with open(p) as fh:
        rows = list(csv.DictReader(fh))
    t = [r["interval_start_CDT"] for r in rows]
    return t, {k: np.array([float(r[k]) if r[k] else np.nan for r in rows]) for k in rows[0] if k != "interval_start_CDT"}


def bank_out(t):
    return np.array([("2026-09-15 14:30" <= x < "2026-09-18 09:30") or ("2026-09-22 03:20" <= x < "2026-09-26 05:50") for x in t])


def replay(file_a, file_b, close_at=4.0, tap=1.0):
    """Put the filters on the recorded loads (bank A out, tie open) behind the voltage the recorders imply.
    A filter is in whenever its bus draws more than close_at Mvar."""
    ta, A = read_recorder(file_a); _, B = read_recorder(file_b)
    z = {t: complex(z_xfmr(t, 1)) / ZB for t in T_Z}
    sa, sb = (A["P_kW"] + 1j * A["Q_kvar"]) / 1000, (B["P_kW"] + 1j * B["Q_kvar"]) / 1000
    v = A["V_LL_kV"] / KV
    va = v + np.conj(sa / v) * z["T1"]                                   # 69 kV bus, pu
    s = va * np.conj(np.conj(sa / v) + np.conj(sb / (B["V_LL_kV"] / KV)))
    e = abs(abs(va) + np.conj(s / abs(va)) * complex(z_util(FAULT_MVA["measured"], 1)) / ZB) * KV69
    m = bank_out(ta)
    q = Filter(*RELEASE).mvar
    fa, fb = sa.imag > close_at, sb.imag > close_at
    a, b, P, Q, pod = loadflow(sa.real[m], sa.imag[m], sb.real[m], sb.imag[m], e[m], q * fa[m], q * fb[m], mva=FAULT_MVA["measured"], tap=tap)
    both = fa[m] & fb[m]
    inr = both & (pod <= POD_KV[2])
    return dict(e_mean=e.mean(), over_A=float((a[fa[m]] > 1.05).mean()), over_B=float((b[fb[m]] > 1.05).mean()), vmax=float(max(a[fa[m]].max(), b[fb[m]].max())),
                pod_min=float(pod[both].min()), pod_max=float(pod[both].max()), pod_over=float((pod[both] > POD_KV[2]).mean()), q_min=float(Q.min()),
                vmax_in_range=float(max(a[inr].max(), b[inr].max())))


def bank_a_stress(file_a):
    """Bank A loading while mill 1 ran at 60 %: rms current, peak and rms volts as multiples of rating."""
    t, A = read_recorder(file_a)
    m = np.array([("2026-09-13 06:12" <= x < "2026-09-15 14:20") or ("2026-09-18 09:40" <= x < "2026-09-22 03:10") for x in t]) & (A["P_kW"] > 4000)
    xc = Bank(BANK_A_UF).xc
    v1 = A["V_LL_kV"][m] * 1000 / np.sqrt(3)
    vh = {h: A[f"V{h}_pct"][m] / 100 * VLN for h in ORDERS}
    i = np.sqrt((v1 / xc)**2 + sum((vh[h] * h / xc)**2 for h in ORDERS))
    pk = v1 + sum(vh.values())
    return dict(amps_mean=float(i.mean()) / (1200 / 7.2), amps_max=float(i.max()) / (1200 / 7.2), peak_mean=float(pk.mean()) / 7200, peak_max=float(pk.max()) / 7200)


def derive_spectrum(file_a, file_b):
    """Both mills running, bank A out, tie open. Injection = main current + motor-branch current (V/Zm).
    Mean ratio to drive fundamental over the top tenth of load. 3rd order: main current only, because the
    ambient 3rd opposes the plant's own."""
    ta, A = read_recorder(file_a); _, B = read_recorder(file_b)
    out = bank_out(ta)
    run = out & (A["P_kW"] > 4000) & (B["P_kW"] > 4000)
    res, inj = {}, {}
    for b, D in (("A", A), ("B", B)):
        L = LOAD[b]
        i1 = np.hypot(D["P_kW"] - L["motor_kW"], D["Q_kvar"] - L["motor_kVA"] * np.sqrt(1 - 0.86**2)) / np.sqrt(3) / D["V_LL_kV"]
        hi = run & (D["P_kW"] >= np.quantile(D["P_kW"][run], 0.9))
        res[b] = {}
        for h in ORDERS:
            j = D[f"I{h}_A"] + (0 if h == 3 else D[f"V{h}_pct"] / 100 * VLN / abs(z_motor(L["motor_kVA"], h)))
            res[b][h] = float(np.mean(j[hi] / i1[hi]) * 100)
            inj[b, h] = j
    coincident = {h: float(np.max((inj["A", h] + inj["B", h])[run])) for h in ORDERS}
    return res, coincident, int(run.sum())


# ------------------------------------------------------------------ case list
def one_filter_limit(build, topo="T2out"):
    """Highest equal drive load on both mills (motors at full) with one filter in service."""
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = (lo + hi) / 2
        _, s = case(build, topo, fb=False, ja=mid, jb=mid)
        lo, hi = (mid, hi) if passes(s) else (lo, mid)
    return lo


def case_list():
    ia, ib = LOAD["A"]["motor_idle"], LOAD["B"]["motor_idle"]
    R = RELEASE
    x = np.floor(one_filter_limit(R) * 20) / 20
    c = []
    add = lambda i, d, b, t, **k: c.append((i, d, b, t, k))
    add("B1", "Today without bank A: normal, no filters, both mills full", None, "N", fa=False, fb=False)
    add("B2", "T2 out, tie closed, no filters, both mills full", None, "T2out", fa=False, fb=False)
    for n, t in (("N", "N"), ("T", "T2out")):
        d = {"N": "Normal, both filters, both mills full", "T": "T2 out, tie closed, both filters, both mills full"}[n]
        for j, s in enumerate(("min", "measured", "duty"), 1):
            add(f"{n}{j}", f"{d}, {FAULT_MVA[s]:.0f} MVA", R, t, sources=(s,))
    add("N4", "Normal, both filters, both mills full, 814 MVA (just under Isc/IL = 50, the tightest point for IEEE 519)", R, "N", sources=(814.0,))
    add("T4", "T1 out, tie closed, both filters, both mills full", R, "T1out")
    add("P1", "Normal, mill 2 down and filter B open, mill 1 full", R, "N", fb=False, jb=0.0, kb=ib)
    add("P2", "Normal, mill 1 down and filter A open, mill 2 full", R, "N", fa=False, ja=0.0, ka=ia)
    add("P3", "T2 out, mill 2 down, filter A only, mill 1 full", R, "T2out", fb=False, jb=0.0, kb=ib)
    add("P4", "T2 out, mill 2 down, both filters still in, mill 1 full", R, "T2out", jb=0.0, kb=ib)
    add("F1", "Normal, filter B lost, both mills full", R, "N", fb=False)
    add("F2", "Normal, filter A lost, both mills full", R, "N", fa=False)
    add("F5", "Normal, filter B lost, mill 2 drives cut to 35 %", R, "N", fb=False, jb=0.35)
    add("F6", "Normal, filter A lost, mill 1 drives cut to 35 %", R, "N", fa=False, ja=0.35)
    add("F3", "T2 out, one filter lost, both mills full", R, "T2out", fb=False)
    add("F4", f"T2 out, one filter lost, both mills' drives cut to {x*100:.0f} %", R, "T2out", fb=False, ja=x, jb=x)
    M = matched_pairs()
    peak = "highest single 10-min value of each mill stacked"
    add("P5", "T2 out, both mills down, both filters wrongly left in", R, "T2out", ja=0.0, jb=0.0, ka=ia, kb=ib)
    add("T5", "T2 out, both filters, C x L matched within 3 % (release condition)", R, "T2out", tol=M)
    add("S1", "T2 out, both filters: utility ambient 1.5 x letter", R, "T2out", amb=1.5)
    add("S1M", "  same, filters matched within 3 %", R, "T2out", amb=1.5, tol=M)
    add("S2", f"T2 out, both filters: {peak}", R, "T2out", basis="peak10")
    add("S2M", "  same, filters matched within 3 %", R, "T2out", basis="peak10", tol=M)
    add("S3", "T2 out, both filters: only 90 % of the motors running", R, "T2out", ka=2340., kb=3060.)
    add("S4", "T2 out, both filters: only 80 % of the motors running", R, "T2out", ka=2080., kb=2720.)
    add("S5", "T2 out, both filters: 5th, 7th, 17th, 19th of the two mills opposing (not relied on)", R, "T2out", cancel=True)
    add("S6", "T2 out, both filters: drive builder's typical spectrum (not used)", R, "T2out", basis="typical")
    add("S7", f"Normal, both filters: {peak}", R, "N", basis="peak10")
    nom = [((0.025, 0.0), (0.025, 0.0))]
    ex = dict(sources=("measured",), cancel=True)
    add("V1", "Check on recorder: no filters, 527 MVA, 5/7/17/19 opposing", None, "N", fa=False, fb=False, **ex)
    add("E1", "Expected reading, normal: mid-tolerance, 527 MVA, 5/7/17/19 opposing", R, "N", tol=nom, **ex)
    add("E2", "Expected reading, T2 out: mid-tolerance, 527 MVA, 5/7/17/19 opposing", R, "T2out", tol=nom, **ex)
    alts = [("PL-796-300", 6, "FR-544"), ("PL-832-400", 5, "FR-544"), ("PL-954-400", 6, "FR-544"),
            ("PL-796-400", 4, "FR-544"), ("PL-832-400", 4, "FR-544"), ("PL-720-300", 4, "FR-544")]
    for k, b in enumerate(alts, 1):
        add(f"A{k}N", f"Alternative {b[0]} x {b[1]} + {b[2]}: normal", b, "N")
        add(f"A{k}T", f"Alternative {b[0]} x {b[1]} + {b[2]}: T2 out, both filters", b, "T2out")
    add("A3F", "Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, both mills full", alts[2], "T2out", fb=False)
    y = np.floor(one_filter_limit(alts[2]) * 100) / 100
    add("A3L", f"Alternative PL-954-400 x 6 + FR-544: T2 out, one filter, drives cut to {y*100:.0f} %", alts[2], "T2out", fb=False, ja=y, jb=y)
    return c


def screen():
    rows = []
    for cap, n, rx in itertools.product(CAPS, range(1, 7), REACTORS):
        f = Filter(cap, n, rx)
        if f.xc <= f.xl * 4:                    # tuned below the 2nd: not a filter
            continue
        _, N = case((cap, n, rx), "N"); _, T = case((cap, n, rx), "T2out")
        stock = CAPS[cap][2] >= 6 * n and REACTORS[rx][4] >= 2
        rows.append((cap, n, rx, f.h0, f.mvar, stock, N, T, passes(N), passes(T)))
    return sorted(rows, key=lambda r: -r[4])


def tdd_row(mva, IL):
    ratio = mva * 1000 / np.sqrt(3) / KV69 / IL
    for top, lim, tdd in TDD_ROWS:
        if ratio < top:
            return ratio, {h: lim[0] if h < 11 else lim[1] if h < 17 else lim[2] if h < 23 else lim[3] for h in ORDERS}, tdd


# recorder maxima, 13-26 Sep: (a) mills full, bank A out; (b) bank A in, mill 1 held at 60 %
RECORDED = {"full": {"A": {3: .41, 5: 5.67, 7: 3.71, 11: 4.63, 13: 3.98, 17: 2.64, 19: 2.10, 23: 2.07, 25: 1.72, "thd": 9.39},
                     "B": {3: .40, 5: 5.52, 7: 2.69, 11: 4.13, 13: 3.50, 17: 2.24, 19: 1.71, 23: 1.77, 25: 1.48, "thd": 8.08}},
            "bankA": {"A": {3: .45, 5: 8.81, 7: 10.89, 11: 1.62, 13: .82, 17: .25, 19: .16, 23: .11, 25: .08, "thd": 12.99}}}


def validation():
    """Model with 5/7/17/19 of the two mills opposing (as the recorders show) against the recorder maxima."""
    out = []
    for mva in FAULT_MVA.values():
        r = solve(mva, "N", None, None, cancel=True)
        for b in "AB":
            out.append((f"Mills full, bank A out, bus {b}", mva, {**r["V" + b], "thd": rss(r["V" + b])}, RECORDED["full"][b]))
        r = solve(mva, "N", Bank(BANK_A_UF), None, ja=0.6, cancel=True)
        out.append(("Bank A in, mill 1 drives at 60 %, bus A", mva, {**r["VA"], "thd": rss(r["VA"])}, RECORDED["bankA"]["A"]))
    return out


def kvar_cases():
    """Meter kvar and bus volts at 72.5 kV delivery, filters at the top of tolerance."""
    q = Filter(*RELEASE, 0.05, 0.03).mvar
    load = lambda b, on: (LOAD[b]["P"] / 1000, LOAD[b]["Q"] / 1000) if on else (LOAD[b]["motor_idle"] * .86 / 1000, LOAD[b]["motor_idle"] * .51 / 1000)
    out = []
    for d, a, b, fa, fb, t in (("Both mills full, both filters in", 1, 1, 1, 1, "N"), ("Mill 1 down, filter A left in, mill 2 full", 0, 1, 1, 1, "N"),
                               ("Mill 2 down, filter B left in, mill 1 full", 1, 0, 1, 1, "N"), ("Both mills down, both filters left in", 0, 0, 1, 1, "N"),
                               ("Both mills down, both filters open", 0, 0, 0, 0, "N"), ("T2 out, both mills full, both filters in", 1, 1, 1, 1, "T2out"),
                               ("T2 out, one mill down, both filters left in", 0, 1, 1, 1, "T2out")):
        r = loadflow(*load("A", a), *load("B", b), POD_KV[2], fa * q, fb * q, t)
        out.append((d, r[3] * 1000, r[0], r[1]))
    return out


def unit_cases():
    out = []
    for lost in (0, 1, 2):
        for topo in ("N", "T2out"):
            v, i, c = zip(*(unit_out(RELEASE, s, topo, *t, lost, 1.05) for s in FAULT_MVA.values() for t in TOLERANCE))
            out.append((lost, topo, min(v), max(v), max(i), max(c)))
    hi = max(unit_out(RELEASE, 410, "N", 0, l, 0, 1.05, p)[0] for l in (-.03, .03) for p in ((.05, 0, 0), (.05, .05, 0)))
    lo = min(unit_out(RELEASE, 410, "N", 0, l, 1, .95, (.05, 0, 0))[0] for l in (-.03, .03))
    return out, hi, lo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="folder holding the raw recorder CSV files 04, 05 and 06")
    ap.add_argument("--out", default="model_results")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    print("Python", sys.version.split()[0], " NumPy", np.__version__)
    if a.data:
        p = lambda s: os.path.join(a.data, next(f for f in sorted(os.listdir(a.data)) if f.startswith(s)))
        f, s = fit_ring(p("06"))
        print(f"Ring {f:.2f} Hz, decay {s:.1f} /s -> source {identify_source(f, s):.0f} MVA (model uses {FAULT_MVA['measured']:.0f})")
        sp, co, n = derive_spectrum(p("04"), p("05"))
        J = injections()
        print(f"Spectrum from {n} intervals, % of drive fundamental; amps used; highest coincident 10-min sum, A")
        for h in ORDERS:
            print(f"  h{h:<3d} A {sp['A'][h]:6.2f} (used {SPECTRUM['A'][h]:5.2f})  B {sp['B'][h]:6.2f} (used {SPECTRUM['B'][h]:5.2f})"
                  f"   A+B used {J['A'][h] + J['B'][h]:6.1f}   recorded {co[h]:6.1f}")
        rp = replay(p("04"), p("05"))
        print("Two-week replay with filters:", {k: round(v, 4) for k, v in rp.items()})
        print("Bank A loading, multiples of rating:", {k: round(v, 3) for k, v in bank_a_stress(p("04")).items()})
    f = Filter(*RELEASE)
    print(f"\nRelease {RELEASE}: {f.mvar:.2f} Mvar at 12.47 kV, tuned to order {f.h0:.2f}\n")
    cols = ["vmax", "vmax_order", "thd", "thdP", "i60", "i5", "irms", "iother", "c_rms", "c_peak", "c_amps", "c_kvar"]
    with open(os.path.join(a.out, "cases.csv"), "w", newline="") as fc, open(os.path.join(a.out, "by_order.csv"), "w", newline="") as fo:
        wc, wo = csv.writer(fc), csv.writer(fo)
        wc.writerow(["case", "description"] + cols + ["pass"])
        wo.writerow(["case", "quantity"] + [f"h{h}" for h in ORDERS])
        print(f"{'case':5s}{'V max %':>9s}{'order':>6s}{'THD %':>7s}{'I5 A':>7s}{'cap rms':>8s}  result  description")
        for cid, d, b, t, k in case_list():
            w, s = case(b, t, **k)
            ok = "pass" if passes(s) else "FAIL"
            wc.writerow([cid, d] + [s.get(c, "") if isinstance(s.get(c, ""), (str, int)) else round(s[c], 4) for c in cols] + [ok])
            for q in w:
                wo.writerow([cid, q] + [round(w[q][h], 3) for h in ORDERS])
            print(f"{cid:5s}{s['vmax']:9.2f}{s['vmax_order']:6d}{s['thd']:7.2f}{s.get('i5', 0):7.1f}{s.get('c_rms', 0):8.3f}  {ok}    {d}")
    rows = screen()
    with open(os.path.join(a.out, "screen.csv"), "w", newline="") as fs:
        w = csv.writer(fs)
        w.writerow("cap,n,reactor,order,Mvar,in_stock,N_vmax,N_thd,N_i60,N_i5,N_irms,N_cap_rms,N_cap_peak,T_vmax,T_thd,T_i60,T_i5,T_irms,T_cap_rms,T_cap_peak,N_pass,T_pass".split(","))
        for c, n, rx, h0, q, st, N, T, pn, pt in rows:
            w.writerow([c, n, rx, round(h0, 3), round(q, 3), st] + [round(S[k], 4) for S in (N, T) for k in ("vmax", "thd", "u_i60", "u_i5", "u_irms", "c_rms", "c_peak")] + [pn, pt])
    print("\nStock builds that pass in both the normal and the T2-out arrangement, largest first:")
    for r in [r for r in rows if r[5] and r[8] and r[9]][:5]:
        print(f"  {r[0]} x {r[1]} per phase + {r[2]}: {r[4]:.2f} Mvar, order {r[3]:.2f}")
    with open(os.path.join(a.out, "validation.csv"), "w", newline="") as fv:
        w = csv.writer(fv); w.writerow(["state", "source MVA", "row"] + [f"h{h}" for h in ORDERS] + ["THD"])
        for d, mva, mod, rec in validation():
            for n, x in (("model %", mod), ("recorder max %", rec)):
                w.writerow([d, mva, n] + [round(float(x[h]), 2) for h in ORDERS + ["thd"]])
    with open(os.path.join(a.out, "kvar_and_unit_loss.csv"), "w", newline="") as fk:
        w = csv.writer(fk); w.writerow(["state", "kvar at 69 kV meter (+ lagging)", "V bus A pu", "V bus B pu"])
        w.writerows([d, round(q), round(x, 3), round(y, 3)] for d, q, x, y in kvar_cases())
        u, hi, lo = unit_cases()
        w.writerow(["units lost in one phase", "topology", "neutral V min", "neutral V max", "5th A worst phase", "remaining units 60 Hz V, pu of rating"])
        w.writerows([n, t, round(a_), round(b_), round(c_, 1), round(d_, 3)] for n, t, a_, b_, c_, d_ in u)
        w.writerow(["highest neutral V from tolerance alone", round(hi), "lowest neutral V with one unit out", round(lo)])
    with open(os.path.join(a.out, "billing.csv"), "w", newline="") as fb:
        w = csv.writer(fb); w.writerow(["month", "kW", "kvar", "PF", "PF adjustment $", "V bus A pu", "V bus B pu"])
        y = year(f.mvar)
        for r in y:
            w.writerow([r[0], round(r[1] * 1000), round(r[2] * 1000), r[3], round(r[4], 2), round(r[5], 4), round(r[6], 4)])
    print(f"\nPF adjustment: billed {sum(b[4] for b in BILLING):,.0f} $/yr; with filters {sum(r[4] for r in y):,.0f} $/yr; lowest PF {min(r[3] for r in y):.3f}")


if __name__ == "__main__":
    main()
