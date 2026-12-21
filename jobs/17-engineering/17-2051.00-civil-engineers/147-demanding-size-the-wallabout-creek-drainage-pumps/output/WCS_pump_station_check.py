#!/usr/bin/env python3
"""
Wallabout Creek Substation - drainage pump station.
Independent check of the workbook WCS_Pump_Station_Calcs.xlsx (ES-CE-417 Rev 4).

The workbook routes in live formulas at the 5-minute step of the storm files.
This script repeats the routing at a 5-second step, runs every Torrance-Hale
model, and runs the what-if cases. Its printed results are pasted into the
workbook sheets "Pump options" and "What-ifs".

Run:  python WCS_pump_station_check.py <folder with the input files> [results.json]
Needs: openpyxl, numpy
"""
import csv, json, math, os, sys
import numpy as np
import openpyxl

IN = sys.argv[1] if len(sys.argv) > 1 else "inputs"
GPM = 448.831          # gpm per cfs
G = 32.2
DT = 300.0             # s, step of the storm files

# ---------------------------------------------------------------- input files
def read_storm(name):
    with open(os.path.join(IN, name)) as f:
        rows = [r for r in csv.reader(l for l in f if not l.startswith("#"))][1:]
    a = np.array(rows, float)
    return dict(t=a[:, 1], rain=a[:, 2], stage=a[:, 3])

STORM = {"LC1": read_storm("WCS_LC1_surge_48h.csv"),
         "LC2": read_storm("WCS_LC2_cloudburst_6h.csv")}

wb = openpyxl.load_workbook(os.path.join(IN, "WCS_site_data_rev3.xlsx"), data_only=False)
ws = wb["Ponding storage"]
EL = np.array([ws.cell(r, 1).value for r in range(4, 21)], float)
VOL = np.array([ws.cell(r, 2).value + ws.cell(r, 3).value for r in range(4, 21)], float)  # moats NOT counted
VOL_MOAT = np.array([ws.cell(r, 4).value for r in range(4, 21)], float)

wb = openpyxl.load_workbook(os.path.join(IN, "Torrance-Hale_pump_data_60Hz.xlsx"), data_only=True)
ws = wb["Summary"]
PUMP = {}
for r in range(4, 10):
    v = [ws.cell(r, c).value for c in range(1, 14)]
    tab = wb[v[0].replace("TH ", "")]
    cur = np.array([[tab.cell(i, c).value for c in range(1, 6)]
                    for i in range(4, tab.max_row + 1) if tab.cell(i, 1).value is not None], float)
    PUMP[v[0]] = dict(disc=v[1], hp=v[4], eff=v[5], lra=v[6], starts=v[7], qmin=v[9], qmax=v[10],
                      sub=v[11], weeks=v[12], q=cur[:, 0], h=cur[:, 1], bhp=cur[:, 3])

# -------------------------------------------------- constants from the folder
CA = dict(A1=0.82*0.70, A2=0.64*0.70, A3=0.66*0.95, A4=0.12*0.95)   # yard
CA_ROOF = 0.44*0.95                                                # control house roof, HC-2
A_MOAT = 0.31*1.00
SEEP = 0.042*742.0                # gpm per ft of head
GATE = 3*25.0                     # gpm when stage > 7.0
RIM, HGL_TOL = 7.65, 0.3          # lowest leader boot rim; accuracy of the city model
HGL = {"LC1": ([0,6,12,15,18,20,21,22,24,26,27,28,30,32,33,34,36,40,48],
               [2.9,3.1,3.0,3.6,5.2,6.9,7.9,8.3,8.7,8.9,8.9,8.9,8.8,8.4,8.0,7.3,5.6,3.9,3.0]),
       "LC2": ([0,1.5,2,2.25,2.5,2.75,3,3.25,3.5,4,4.25,4.5,5,6],
               [3.1,3.4,6.6,8.0,8.5,8.6,8.6,8.6,8.5,8.2,7.9,7.1,5.0,3.6])}
HP_EL, STAGE_PK = 17.40, 12.64
RISER_D = {6: 6.28, 8: 8.39, 10: 10.46}
L_RISER, L_UP, L_DN, D_HDR = 24.0, 118.0, 96.0, 12.46
K_RISER = 2*0.28 + 2.2 + 0.80 + 0.20 + 0.60    # 2 bends, check, plug, increaser, wye (on riser velocity)
K_UP, K_DN = 3*0.28, 3*0.28 + 0.50 + 1.0

# ------------------------------------------------------------------ hydraulics
def vh(q, d):                     # velocity head, ft; q gpm, d in
    return (q/GPM/(math.pi/4*(d/12)**2))**2/(2*G)
def hw(q, d, L, C):               # Hazen-Williams, ft
    return 10.44*L*q**1.852/(C**1.852*d**4.8704)

def pump_level(p, n, q, C=120., siphon=False, hscale=1.0, qscale=1.0,
               stage=STAGE_PK, kv=1.0):
    """Wet well level at which each of n pumps delivers q gpm."""
    qt, d = n*q, RISER_D[p["disc"]]
    up = K_RISER*vh(q, d) + hw(q, d, L_RISER, C) + K_UP*vh(qt, D_HDR) + hw(qt, D_HDR, L_UP, C)
    dn = K_DN*vh(qt, D_HDR) + hw(qt, D_HDR, L_DN, C)
    top = stage + dn if siphon else max(HP_EL + kv*vh(qt, D_HDR), stage + dn)
    return top + up - np.interp(q/qscale, p["q"], p["h"])*hscale

def q_each(p, n, wl, **kw):
    if n == 0: return 0.0
    lo, hi = 0.0, p["q"][-1]
    for _ in range(50):
        mid = (lo + hi)/2
        if pump_level(p, n, mid, **kw) < wl: lo = mid
        else: hi = mid
    return lo

def q_gravity(level, stage):      # 15-in RCP outfall, full pipe, cfs (ES-CE-417 s.6)
    D, n, L = 1.25, 0.013, 212.0
    K = 0.5 + 0.8 + 1.0 + 29.16*n**2*L/(D/4)**(4/3)
    return math.pi/4*D*D*math.sqrt(2*G*max(level - stage, 0)/K)

def route(case, p=None, n=2, q_const=None, roof="grade", moat=False, moat_storage=False, gravity=None,
          sub=60, **kw):
    s = STORM[case]
    vol = VOL + (VOL_MOAT - VOL_MOAT[0] if moat_storage else 0)
    gravity = (case == "LC2") if gravity is None else gravity
    grid = np.linspace(7.4, 9.0, 33)
    Qp = (np.full(33, q_const) if q_const is not None else
          np.array([n*q_each(p, n, e, **kw) for e in grid]))/GPM
    S, out, dt = 0.0, [(0, 7.4, 0, 0, 0, 0)], DT/sub
    for i in range(1, len(s["t"])):
        hgl = np.interp(s["t"][i], *HGL[case])
        on = {"grade": hgl + HGL_TOL >= RIM, "always": True, "never": False}[roof]
        ca = sum(CA.values()) + (CA_ROOF if on else 0) + (A_MOAT if moat else 0)
        runoff = ca*s["rain"][i]*12*1.00833          # acre-in/hr to cfs
        for k in range(sub):
            z = np.interp(S, vol, EL)
            st = s["stage"][i-1] + (k + .5)/sub*(s["stage"][i] - s["stage"][i-1])
            seep = (SEEP*max(st - z, 0) + (GATE if st > 7.0 else 0))/GPM
            qp, qg = np.interp(z, grid, Qp), q_gravity(z, st) if gravity else 0.0
            S = max(0.0, S + (runoff + seep - qp - qg)*dt)
        out.append((s["t"][i], np.interp(S, vol, EL), runoff, seep, qp, qg))
    a = np.array(out)
    j = a[:, 1].argmax()
    return dict(peak=float(a[j, 1]), t=float(a[j, 0]), qp=float(a[j, 4]*GPM), qg=float(a[j, 5]),
                inflow=float((a[:, 2] + a[:, 3]).max()), seep=float(a[:, 3].max()*GPM), series=a)

def required(case, limit, **kw):  # constant pump flow that holds the limit
    lo, hi = 0.0, 12000.0
    for _ in range(30):
        mid = (lo + hi)/2
        if route(case, q_const=mid, sub=30, **kw)["peak"] > limit: lo = mid
        else: hi = mid
    return hi

# ------------------------------------------------------------------- results
def main():
    R = {}
    print("Constant pump flow needed (gpm)")
    for lim in (7.80, 8.20):
        R[f"req{lim:.2f}"] = {c: required(c, lim) for c in STORM}
        print(f"  limit {lim:.2f}", {k: round(v) for k, v in R[f'req{lim:.2f}'].items()})

    print("\nAll models, 2 pumps running (firm). Levels: off = floor -5.60 + submergence, lead on 1.50, lag 2.00")
    R["models"] = {}
    for m, p in PUMP.items():
        off = -5.60 + p["sub"]
        a, b = route("LC1", p), route("LC2", p)
        pk = max(a["peak"], b["peak"])
        q1off, q1lag = q_each(p, 1, off), q_each(p, 1, 2.0)
        q1on = q_each(p, 1, 1.5)
        q2off, q2pk = q_each(p, 2, off), q_each(p, 2, pk)
        qs = [q1off, q1lag, q2off, q2pk]
        starts = 15*q1on/((1.5 - off)*76*7.4805)
        R["models"][m] = dict(LC1=a["peak"], LC2=b["peak"], q1off=q1off, q1lag=q1lag, q2off=q2off, q2pk=q2pk,
            v1=q1off/GPM/(math.pi/4*(D_HDR/12)**2), v2=2*q2pk/GPM/(math.pi/4*(D_HDR/12)**2),
            kw=2*p["hp"]*.746/p["eff"], kva=p["lra"]*.46*3**.5, starts=starts, maxstarts=p["starts"],
            bhp=float(max(np.interp(q, p["q"], p["bhp"]) for q in np.linspace(min(qs), max(qs), 60))),
            hp=p["hp"], aor=bool(min(qs) >= p["qmin"] and max(qs) <= p["qmax"]), weeks=p["weeks"],
            qmin=p["qmin"], qmax=p["qmax"])
        print(m, {k: round(v, 2) if isinstance(v, float) else v for k, v in R["models"][m].items()})

    p = PUMP["TH 8S-15"]
    print("\nWhat-ifs, two TH 8S-15 unless noted")
    base = {}
    W = [("Base case", {}),
         ("Control house roof left out (as the site data sheet has it)", dict(roof="never")),
         ("Control house roof on the yard for the whole storm", dict(roof="always")),
         ("Moat stone counted as storage (not allowed, 5.2)", dict(moat_storage=True)),
         ("Moats already full, moat rain spills to the yard", dict(moat=True)),
         ("Pump at low end of grade 1B: head 3% low, flow 5% low", dict(hscale=.97, qscale=.95)),
         ("Velocity head at the header high point left out", dict(kv=0.)),
         ("Pipe like new, C = 140", dict(C=140.)),
         ("Only one pump runs", dict(n=1)),
         ("Cloudburst with the outfall gate left shut", dict(gravity=False))]
    R["whatif"] = []
    for name, kw in W:
        a, b = route("LC1", p, **kw), route("LC2", p, **kw)
        R["whatif"].append((name, a["peak"], b["peak"]))
        print(f"  {name:62s} LC1 {a['peak']:.3f} at {a['t']:.2f} h   LC2 {b['peak']:.3f} at {b['t']:.2f} h")
    q = PUMP["TH 10N-25"]
    R["quote"] = {x: route(x, q)["peak"] for x in STORM}
    R["quote"]["q1on"] = q_each(q, 1, 1.5)
    R["siphon"] = {f"{st}": [q_each(p, n, 2.0, siphon=True, stage=st) for n in (1, 2)] for st in (2.5, 4.8, 12.64)}
    print("  If AV-1 sticks shut and the header siphons, gpm each at el 2.0, 1 and 2 pumps, by creek stage:", R["siphon"])
    a, b = route("LC1", p), route("LC2", p)
    for k, r in (("LC1", a), ("LC2", b)):
        R[k] = {x: r[x] for x in r if x != "series"}
        print(k, {x: round(v, 3) for x, v in R[k].items()})
    print("  steps of 300/60/5 s, LC1:", [round(route("LC1", p, sub=s)["peak"], 3) for s in (1, 5, 60)],
          "LC2:", [round(route("LC2", p, sub=s)["peak"], 3) for s in (1, 5, 60)])

    print("\nOperating points TH 8S-15")
    R["op"] = []
    for n, wl, C in [(1,-2.5,120),(1,1.5,120),(1,2.0,120),(2,-2.5,120),(2,2.0,120),(2,a["peak"],120),(2,8.2,120),
                     (1,8.2,120),(1,2.0,140),(2,8.2,140),(1,8.2,140)]:
        q = q_each(p, n, wl, C=C)
        R["op"].append((n, wl, C, q, float(np.interp(q, p["q"], p["h"])), float(np.interp(q, p["q"], p["bhp"]))))
        print("  n=%d level %.2f C=%d: %.0f gpm each, %.1f ft, %.1f bhp" % R["op"][-1])
    if len(sys.argv) > 2:
        R["series"] = {c: route(c, p)["series"].tolist() for c in STORM}
        json.dump(R, open(sys.argv[2], "w"))

if __name__ == "__main__":
    main()
