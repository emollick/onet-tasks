# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EP40\_slew\_memo.pdf

[Open the file](output/EP40_slew_memo.pdf) · PDF, 554 KB

```
--- page 1 of 3 ---
EP-40 slew axis. Every figure traces to EP40_slew_results.xlsx, sheet Memo_numbers or the sheet for that concept.
Page 1
Memo
To:
Mary Andrews, Engineering Manager
Date:
Wednesday, May 20, 2026
Copy:
Earl Weaver
From:
Alan Pruitt
Subject:
EP-40 slew axis: recommendation to freeze
The answer for Joyce is no. Do not release requisition R-26-0388 for the three CX-40-100 gearboxes. Build the pilots with
the PG-115-70 and the 3/16 boom, the same hardware as the mule, and set the drive filters move by move. That runs pattern
P7 in 72.9 s against the 75.0 s limit and meets every clause of PS-118 section 4. It adds no hardware cost.
None of the four concepts meets section 4 as written.
Concepts against PS-118
1  Mule as built
2  Stiff drive
3  Stiff boom
4  One filter
Recommended
Gearbox, boom
PG-115, 3/16
CX-40, 3/16
PG-115, 5/16
PG-115, 3/16
PG-115, 3/16
Pattern time, s (max 75.0)
105.2
105.1
103.8
83.3
72.9
  of which waiting for sway, s
34.9
34.8
33.5
12.5
0.0
Worst sway after a stop, mm
44.8
55.2
52.9
14.7
2.9
Gearbox peak, N·m
1,761 of 640
1,666 of 980
1,863 of 640
1,144 of 640
487 of 640
Motor peak, N·m (max 22.0)
27.3
20.4
28.9
18.0
7.7
Motor speed, rpm (max 3,000)
2,379
3,398
2,379
2,379
2,350
Gearbox rated −10 to 110 °F
yes
no
yes
yes
yes
Steady position, mm (max 25)
10.6
8.8
9.5
10.6
10.6
Meets section 4
No
No
No
No
Yes
Why the four fail
• All four accelerate too hard. At long reach, 0.90 rad/s² loads the gearbox to between 1.7 and 2.9 times its T2B limit.
Concepts 1 and 3 also ask for more than the motor can give. After a hard stop the boom loses sway slowly, about 1 %
damping, so three concepts wait more than 33 s in the pattern.
• Concept 2, the CX-40. The gearhead is four times stiffer, as Marlow says, but it is only 16 % of the flex at hole 2. The boom
tubes are 43 %, the pads 19 % and column twist 18 %. The first mode goes up 7 %. It does not double. Lash does not show
in the April data. The 100:1 ratio also needs 3,398 rpm for 0.55 rad/s and the drive trips above 3,000. Marlow rates it for
−10 to +40 °C and PS-118 asks for −23 to +43 °C. With our recommended motion it would still fail on speed and
temperature.
• Concept 3, the 5/16 boom. It adds 81 kg of tube. Slew inertia goes up 10 % and the first mode 5 %. It would pass with the
recommended motion, but so does the 3/16 boom, for $890 less.
• Concept 4, one filter. The filter is the right idea with the wrong number. 2.88 Hz was the mule with 48 kg of plates and the
lock pin in. With the 142 kg head and the drive holding, the first mode runs from 1.76 Hz at hole 2 to 3.92 Hz at hole 4, so
one time cannot suit every move. Set to the hole 2 period, 568 ms, Concept 4 still puts 854 N·m on a 640 N·m gearbox.
Needed from you
• Sign-off on the gearbox, boom and motion table on page 2 for Thursday's review.
• Whether the pilots already have PG-115-70s. If not, Joyce can order three from stock at $1,730 each, $5,190 in all, on a
three-week lead. That is $9,420 less than the CX-40s.

--- page 2 of 3 ---
EP-40 slew axis. Every figure traces to EP40_slew_results.xlsx, sheet Memo_numbers or the sheet for that concept.
Page 2
Recommendation to freeze
Gearbox: Marlow PG-115-70. Boom: 3/16 wall, both tubes. Motion: the eight rows below, typed into the HX motion table.
Deceleration equals acceleration.
Row
Move
Target, deg
Target, counts
Velocity,
rpm
Accel. and
decel., rev/s²
F1,
ms
F2,
ms
Commanded
stop, s
Sway after
stop, mm
Gearbox
peak, N·m
1
Park to 1
48.61
64,128,511
2,350
55
370
0
2.64
1.0
412
2
1 to 2
58.84
77,627,753
1,000
15
570
0
2.42
2.3
296
3
2 to 3
78.18
103,139,878
1,300
25
480
0
2.47
2.0
469
4
3 to 4
90.00
118,735,812
1,000
15
330
250
3.01
0.4
279
5
4 to 5
101.82
134,331,745
1,000
15
570
390
3.01
0.1
202
6
5 to 6
121.16
159,843,871
1,300
45
740
170
2.51
2.9
487
7
6 to 7
131.39
173,343,112
1,000
20
480
330
2.42
0.8
373
8
7 to Park
0.00
0
2,350
45
300
0
5.39
n/a
468
For Liam. Park is zero and CCW is positive. Each row must wait for the probe-clear input, because filters only latch at
standstill. Start down-feed when both axes reach commanded stop, filter time included. No dwell is needed. On four moves
the slew finishes inside the time the frozen extension axis takes anyway. The total leaves 2.1 s in hand. Check the direction
sign and encoder scaling before the first move.
Left: sway at hole 6, the worst stop in the pattern. Right: the CX-40 or the 5/16 boom moves the curve a little. The heavier head moves it a lot.
How far off the model can be
• Frequency. The table holds if the real machine rings anywhere from 22 % below the model to 40 % above, the highest I
tried. At 25 % below, waiting returns and the pattern takes 79.4 s. The motion table would then change but the hardware
would not: at 30 % below, a new table on the same gearbox and boom passes in 73.0 s.
• Mass. The head can be 45 kg heavier than the parameter book and the table still passes.
• Slew friction. It was measured at 68 °F only, at 90 N·m. It would have to reach about 1,000 N·m before the gearbox
reached its limit.
• Together. With pads half as stiff, 15 kg more head, half the damping and three times the friction, it still passes, with the
gearbox at 586 N·m.
• The gearbox answer does not rest on the model. The CX-40 temperature range on Marlow's own data sheet is enough to
rule it out.

--- page 3 of 3 ---
EP-40 slew axis. Every figure traces to EP40_slew_results.xlsx, sheet Memo_numbers or the sheet for that concept.
Page 3
Model against the April tests
I fitted four numbers: pad stiffness to T1, drive stiffness to T2, and two damping numbers to T1 to T3. The T3 frequency and
all of T4 are predictions.
Quantity
Test
Model
Difference
Status
T1 first mode, Hz (4900 mm, lock pin)
2.883
2.883
0.0 %
fitted
T2 first mode, Hz (4900 mm, brake)
2.583
2.583
0.0 %
fitted
T3 first mode, Hz (3600 mm, lock pin)
5.280
5.258
−0.4 %
predicted
T4 first mode, Hz (4300 mm, drive holding)
3.397
3.390
−0.2 %
predicted
T4 sway 1 s after the stop, mm at flange
3.99
4.39
+9.9 %
predicted
T4 peak motor torque, accelerating, N·m
5.14
5.13
−0.2 %
predicted
T4 peak motor torque, braking, N·m
−3.78
−3.89
+3.0 %
predicted
T3 second mode, Hz (worst of three runs)
31.0
27.7
−10.5 %
predicted
The model over-predicts sway after the T4 stop by about 10 %, which is on the safe side. The second mode is up to 11 % low.
It does not decide any result here.
What the tests do not prove. Nothing heavier than 48 kg was ever hung on the boom, there was no run with the drive
holding at short reach, and the mule is gone. So before the first pilot ships, pull and release the boom with the real head on
and the drive enabled. Expect 1.76 Hz at extension reading 4825 and 2.71 Hz at 3732. Accept 1.4 Hz and 2.2 Hz or higher. If it
is lower, Liam runs the search in the model (tune.py) and types in new rows.
Assumed
• Pads, damping and drive mount behave the same under the 142 kg head as under the plates. Pads are the same in the 5/16
boom.
• Each move starts from rest. The motor holds its angle, as it did in T4.
• Wind, slope and friction all oppose the motion at peak torque, as PS-118 4.4 says. I also ran wind from behind during
braking. The recommendation passes both ways, at 490 N·m or less.
• Steel properties are handbook values. The 5/16 tube masses are scaled from the weighed 3/16 tubes.
Left out
• Vertical bounce, boom twist, hose swing and gusts. Lash in the motion; data-sheet lash is in the position check.
• Hot and cold values for the pads and slew friction. Nobody has measured them.
```

## EP40\_slew\_model/analysis.py

[Open the file](output/EP40_slew_model/analysis.py) · Python code, 20 KB

```
"""Test identification, calibration, PS-118 checks, tuning and sensitivity.  Inputs from params.py only."""
import os
import types
import numpy as np
from scipy.optimize import brentq, least_squares
import slew_model as S

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_params(P, **changes):
    """A modifiable copy of the parameter file, for what-if cases."""
    Q = types.SimpleNamespace(**{k: getattr(P, k) for k in dir(P) if not k.startswith("_")})
    for k, v in changes.items():
        setattr(Q, k, v)
    return Q


def head_mass(P):
    return float(sum(P.HEAD_ITEMS.values()))


# ---------------------------------------------------------------- reading and reducing the test runs
def load_test(P, name):
    d = np.genfromtxt(os.path.join(HERE, "test_data", P.TESTS[name]["file"]), delimiter=",", comments="#",
                      skip_header=6)
    t, acc = d[:, 0], d[:, -1]
    acc = (acc - acc[-800:].mean()) * S.G0                            # zero from the last 4 s; g to m/s2
    return dict(t=t, acc=acc, motor=d[:, 1:4] if d.shape[1] > 2 else None)


def _window_fit(t, a, f0):
    """Decaying sine over one short window -> frequency, damping ratio, acceleration amplitude, std errors."""
    tm = t - t.mean()
    def res(p):
        return np.exp(-p[1] * tm) * (p[2] * np.cos(2*np.pi*p[0]*tm) + p[3] * np.sin(2*np.pi*p[0]*tm)) + p[4] - a
    r = least_squares(res, [f0, 0.3, 1.0, 1.0, 0.0], x_scale=[0.1, 0.1, 1, 1, 0.1])
    cov = np.linalg.inv(r.jac.T @ r.jac) * np.mean(r.fun**2)
    w = 2 * np.pi * r.x[0]
    return r.x[0], r.x[1] / w, np.hypot(r.x[2], r.x[3]), np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1]) / w


def ringdown(t, acc, t0, skip=0.6, cycles=3.0, floor_mm=1.0):
    """Frequency and damping against flange sway amplitude, window by window."""
    m = t > t0 + skip
    tt, aa = t[m], acc[m]
    n = min(2**16, 8 * len(aa))
    n = 2**17
    sp = np.abs(np.fft.rfft(aa * np.hanning(len(aa)), n)); fr = np.fft.rfftfreq(n, t[1] - t[0])
    f0 = fr[np.argmax(np.where(fr > 1.0, sp, 0))]
    rows, c, W = [], tt[0], cycles / f0
    while c + W < tt[-1]:
        k = (tt >= c) & (tt < c + W)
        f, z, A, sf, sz = _window_fit(tt[k], aa[k], f0)
        mm = A / (2 * np.pi * f) ** 2 * 1e3
        if mm < floor_mm:
            break
        rows.append((c + W / 2 - t0, f, z, mm, sf, sz)); c += W
    R = np.array(rows)
    wt = 1 / R[:, 4] ** 2
    return dict(rows=R, f=float(np.sum(R[:, 1] * wt) / wt.sum()))


def release_time(t, acc):
    """First sample where the trace leaves the pre-trigger noise by a wide margin."""
    q = acc[t < 1.0]
    return float(t[np.argmax(np.abs(acc - q.mean()) > 12 * q.std())])


def identify_tests(P):
    out = {}
    for name, T in P.TESTS.items():
        d = load_test(P, name)
        if d["motor"] is None:
            d["t0"] = release_time(d["t"], d["acc"])
            d["ring"] = ringdown(d["t"], d["acc"], d["t0"])
        else:
            rpm = d["motor"][:, 1]
            on = d["t"][rpm > 50]
            N = S.motor_ratio(P, T["gearbox"])
            # start and stop of the commanded trapezoid from the 50 rpm crossings
            lag = 50 / (T["acc"] * N * 30 / np.pi)
            d["t0"], d["t_stop"] = float(on[0] - lag), float(on[-1] + lag)
            d["ring"] = ringdown(d["t"], d["acc"], d["t_stop"], skip=0.2)
        out[name] = d
    return out


# ---------------------------------------------------------------- calibration on the mule
def mule_boom(P, cal, gearbox, freq_scale=1.0):
    return S.Boom(P, P.WALL_WEIGHED, P.PLATE_MASS, P.PLATE_OFFSET, P.PLATE_YAW_INERTIA,
                  S.root_stiffness(P, gearbox, cal["k_mount"]), cal["k_pad"], freq_scale=freq_scale)


def calibrate(P, tests):
    """Pads from T1, mount from T2, damping from T1-T3.  T3 frequency and everything in T4 stay as checks."""
    cal = dict(k_mount=1e12, k_pad=P.PAD_STIFFNESS, mount_note="")
    if cal["k_pad"] is None:
        cal["k_pad"] = brentq(lambda k: mule_boom(P, dict(k_mount=1, k_pad=k), None).f1(P.TESTS["T1"]["ext"])
                              - tests["T1"]["ring"]["f"], 0.3, 2000)
    if P.MOUNT_STIFFNESS is not None:
        cal["k_mount"] = P.MOUNT_STIFFNESS
    else:
        gb, ext, ft = P.TESTS["T2"]["gearbox"], P.TESTS["T2"]["ext"], tests["T2"]["ring"]["f"]
        g = lambda lk: mule_boom(P, dict(k_mount=10**lk, k_pad=cal["k_pad"]), gb).f1(ext) - ft
        if g(10) <= 0:                                                # gearhead alone already softer than T2
            cal["k_mount"], cal["mount_note"] = 1e10, "mount taken as rigid"
        else:
            cal["k_mount"] = 10 ** brentq(g, 5, 10)
    R = np.vstack([tests[n]["ring"]["rows"] for n in ("T1", "T2", "T3")])
    A = np.column_stack([np.ones(len(R)), R[:, 3]]) / R[:, 5:6]
    b = np.linalg.lstsq(A, R[:, 2] / R[:, 5], rcond=None)[0]
    cal["zeta0"] = float(b[0]) if P.DAMP_BASE is None else P.DAMP_BASE
    cal["zeta1"] = float(b[1]) if P.DAMP_PER_MM is None else P.DAMP_PER_MM
    return cal


def simulate_test(P, cal, tests, name):
    """Model run on the test time base."""
    T, d = P.TESTS[name], tests[name]
    b = mule_boom(P, cal, T["gearbox"])
    dt = 0.001
    t = np.arange(0, d["t"][-1] - d["t0"], dt)
    s = np.full(len(t), T["ext"])
    if "pull" in T:
        f = np.zeros(len(b.keep)); f[b.ifl] = 1
        u0 = np.linalg.solve(b.K(T["ext"]), f); u0 *= T["pull"] / 1e3 / u0[b.ifl]
        r = b.simulate(t, np.zeros(len(t)), s, cal["zeta0"], cal["zeta1"], P.DAMP_HIGHER_MODES, u0=u0)
    else:
        th, te, _ = S.slew_command(t, np.radians(T["angle"]), T["vel"], T["acc"], T["acc"], 0, 0)
        r = b.simulate(t, th, s, cal["zeta0"], cal["zeta1"], P.DAMP_HIGHER_MODES)
        N, G = S.motor_ratio(P, T["gearbox"]), P.GEARBOXES[T["gearbox"]]
        J = (P.ROTOR_INERTIA + G["inertia"]) * 1e-4
        fric = P.SLEW_FRICTION * np.sign(np.where(np.abs(r["thd"]) > 1e-6, r["thd"], 0))
        Tp = r["tq"] + fric
        # losses charged against the motor in both directions: the T4 braking torque shows they do not help
        r["motor_torque"] = (J * N * r["thdd"] + Tp / N / (P.MESH_EFF * G["eff"]))[:, 0]
        r["te"] = te
    r["t"] = t + d["t0"]
    return r


# ---------------------------------------------------------------- pattern P7
def pattern(P):
    xy = np.array(P.PATTERN_XY)
    r = np.hypot(xy[:, 0], xy[:, 1]) * 1e3
    return np.arctan2(xy[:, 1], xy[:, 0]), r, r - P.HEAD_OFFSET       # slew angle, probe radius, extension


def production_boom(P, cal, cfg, freq_scale=1.0):
    return S.Boom(P, cfg["wall"], head_mass(P), P.HEAD_OFFSET, P.HEAD_YAW_INERTIA,
                  S.root_stiffness(P, cfg["gearbox"], cal["k_mount"]), cal["k_pad"], freq_scale=freq_scale)


def extension_motion(P, t, s0, s1):
    p, te, _ = S.trapezoid(t, s1 - s0, P.EXT_VEL, P.EXT_ACC)
    return s0 + p, te


def move_settings(P, cfg, i):
    """Settings of move i (0..7) in rad/s, rad/s2, ms: one set for all moves, or one drive-table row per move."""
    if "table" not in cfg:
        return {k: cfg[k] for k in ("vel", "acc", "F1", "F2")}
    r, N = cfg["table"][i], S.motor_ratio(P, cfg.get("table_gearbox", cfg["gearbox"]))
    return dict(vel=r["rpm"] * np.pi / 30 / N, acc=r["acc"] * 2 * np.pi / N, F1=r["F1"], F2=r["F2"])


def drive_loads(P, gearbox, r, s, loads):
    """Gearbox output and motor torque traces with wind, slope and friction. Columns: opposing, aiding."""
    G = P.GEARBOXES[gearbox]
    gi, N = S.pinion_ratio(P), S.motor_ratio(P, gearbox)
    J = (P.ROTOR_INERTIA + G["inertia"]) * 1e-4
    sg = np.sign(r["thd"].sum(axis=0))
    dyn, acc = r["tq"] * sg, r["thdd"] * sg                            # + = driving
    steady = np.interp(s, loads[0], loads[1])[:, None]
    moving = np.abs(r["thd"]) > 1e-6
    opp = dyn + steady + P.SLEW_FRICTION * moving                      # PS-118 4.4: all opposing the motion
    aid = dyn - steady + P.SLEW_FRICTION * moving                      # following wind while braking
    out = {}
    for k, T in (("opp", opp), ("aid", aid)):
        gb = T / gi / P.MESH_EFF                                       # efficiency always taken against us
        out[k] = (gb, J * N * acc + gb / (G["ratio"] * G["eff"]))
    return out


def run_move(P, cal, boom, cfg, i, tail=40.0, dt=None, u0=None, v0=None, zeta=None, hold=0.0):
    """One move of P7, from rest unless u0/v0 given."""
    dt = dt or P.DT
    ang, _, ext = pattern(P)
    m = move_settings(P, cfg, i)
    dist = ang[i + 1] - ang[i]
    tmax = 3 + abs(dist) / m["vel"] + m["vel"] / m["acc"] + (m["F1"] + m["F2"]) / 1e3
    tmax = max(tmax, 6.0) + tail
    t = np.arange(0, tmax, dt)
    s, te_ext = extension_motion(P, t, ext[i], ext[i + 1])
    th, te_slew, vp = S.slew_command(t, dist, m["vel"], m["acc"], m["acc"], m["F1"], m["F2"])
    z0, z1 = zeta or (cal["zeta0"], cal["zeta1"])
    r = boom.simulate(t, th, s, z0, z1, P.DAMP_HIGHER_MODES, u0=u0, v0=v0)
    stop = max(te_ext, te_slew)
    grid = np.linspace(P.EXT_MIN, P.EXT_MAX, 12)
    loads = (grid, [boom.steady_load(x)[1] for x in grid])
    L = drive_loads(P, cfg["gearbox"], r, s, loads)
    after = t >= stop
    y = r["y"][:, 0]
    last = i == len(ang) - 2
    settled = stop if last else max(stop, S.settle_time(t, y, P.SWAY_LIMIT))
    N = S.motor_ratio(P, cfg["gearbox"])
    return dict(move=f"{P.STOP_NAMES[i]}-{P.STOP_NAMES[i+1]}", i=i, dist=np.degrees(dist), ext0=ext[i], ext1=ext[i + 1],
                settings=m, vp=vp, te_slew=te_slew, te_ext=te_ext, stop=stop, f_stop=boom.f1(ext[i + 1]),
                resid=float(np.abs(y[after]).max()), settle=settled - stop, ready=settled,
                gb=float(np.abs(L["opp"][0]).max()), gb_aid=float(np.abs(L["aid"][0]).max()),
                gb_dyn=float(np.abs(r["tq"]).max()) / S.pinion_ratio(P) / P.MESH_EFF,
                mot=float(np.abs(L["opp"][1]).max()), mot_aid=float(np.abs(L["aid"][1]).max()),
                rpm=vp * N * 30 / np.pi, offset=boom.steady_offset(ext[i + 1]),
                t=t, y=y, tm=L["opp"][1][:, 0], tgb=L["opp"][0][:, 0], th=th, s=s, r=r, last=last,
                hold=boom.steady_load(ext[i + 1])[1] / N / P.MESH_EFF / P.GEARBOXES[cfg["gearbox"]]["eff"])


def lash_at_probe(P, gearbox, r_mm):
    """Full free play at the probe from data-sheet gearhead lash and mesh lash, mm."""
    R = P.RING_TEETH * P.RING_MODULE / 2
    return (P.GEARBOXES[gearbox]["lash"] * S.ARCMIN / S.pinion_ratio(P) + P.MESH_LASH / R) * r_mm


def run_pattern(P, cal, cfg, freq_scale=1.0, tail=40.0, carry=False, boom=None, zeta=None, dt=None):
    """All eight moves and the PS-118 section 4 verdicts."""
    boom = boom or production_boom(P, cal, cfg, freq_scale)
    ang, rad, ext = pattern(P)
    moves, clock, sq, u, v = [], 0.0, 0.0, None, None
    for i in range(len(ang) - 1):
        m = run_move(P, cal, boom, cfg, i, tail=tail, u0=u, v0=v, zeta=zeta, dt=dt)
        k = m["t"] <= m["ready"]
        sq += np.sum(m["tm"][k] ** 2) * (m["t"][1] - m["t"][0])
        clock += m["ready"]
        m["clock_ready"] = clock
        if not m["last"]:
            clock += P.PROBE_CYCLE; sq += m["hold"] ** 2 * P.PROBE_CYCLE
        moves.append(m)
        if carry:                                                     # sway left over after the probe cycle
            n = int(round((m["ready"] + P.PROBE_CYCLE) / (m["t"][1] - m["t"][0])))
            t = m["t"][:n + 1]
            r = boom.simulate(t, m["th"][:n + 1], m["s"][:n + 1], *(zeta or (cal["zeta0"], cal["zeta1"])),
                              P.DAMP_HIGHER_MODES, u0=u, v0=v)
            u, v = r["u"], r["v"]
    G = P.GEARBOXES[cfg["gearbox"]]
    res = dict(cfg=cfg, moves=moves, total=clock, rms=float(np.sqrt(sq / clock)), boom=boom,
               settle_total=sum(m["settle"] for m in moves),
               gb=max(m["gb"] for m in moves), gb_aid=max(m["gb_aid"] for m in moves),
               mot=max(m["mot"] for m in moves), mot_aid=max(m["mot_aid"] for m in moves),
               rpm=max(m["rpm"] for m in moves), T2B=G["T2B"],
               offset=max(abs(boom.steady_offset(x)) + lash_at_probe(P, cfg["gearbox"], x + P.HEAD_OFFSET) for x in ext))
    c = {}
    c["4.1 Reach"] = (f"{ext.min():.0f} to {ext.max():.0f} mm", f"{P.EXT_MIN:.0f} to {P.EXT_MAX:.0f} mm",
                      P.EXT_MIN - 1e-6 <= ext.min() and ext.max() <= P.EXT_MAX + 1e-6)
    c["4.2 Pattern time"] = (f"{clock:.1f} s", f"{P.PATTERN_TIME_MAX:.1f} s", clock <= P.PATTERN_TIME_MAX)
    c["4.4a Gearbox peak"] = (f"{res['gb']:.0f} N·m", f"{G['T2B']:.0f} N·m", res["gb"] <= G["T2B"])
    c["4.4b Motor peak"] = (f"{res['mot']:.1f} N·m", f"{P.MOTOR_PEAK:.1f} N·m", res["mot"] <= P.MOTOR_PEAK)
    c["4.4b Motor RMS"] = (f"{res['rms']:.1f} N·m", f"{P.MOTOR_CONT:.1f} N·m", res["rms"] <= P.MOTOR_CONT)
    c["Motor speed"] = (f"{res['rpm']:.0f} rpm", f"{P.MOTOR_SPEED_MAX:.0f} rpm", res["rpm"] <= P.MOTOR_SPEED_MAX)
    c["4.5 Temperature"] = (f"{G['Tmin']:.0f} to {G['Tmax']:.0f} °C", f"{P.SITE_TEMP_MIN:.0f} to {P.SITE_TEMP_MAX:.0f} °C",
                            G["Tmin"] <= P.SITE_TEMP_MIN and G["Tmax"] >= P.SITE_TEMP_MAX)
    c["4.6 Position"] = (f"{res['offset']:.1f} mm", f"{P.POSITION_LIMIT:.0f} mm", res["offset"] <= P.POSITION_LIMIT)
    res["checks"], res["ok"] = c, all(v[2] for v in c.values())
    return res


# ---------------------------------------------------------------- settings as the drive sees them
def drive_rows(P, cfg):
    """Motion-table rows: target counts, rpm, rev/s2, filter times, and the same in slew units."""
    ang = pattern(P)[0]
    N = S.motor_ratio(P, cfg["gearbox"])
    rows = []
    for i in range(len(ang) - 1):
        m, r = move_settings(P, cfg, i), cfg["table"][i]
        rows.append(dict(row=i + 1, move=f"{P.STOP_NAMES[i]}-{P.STOP_NAMES[i+1]}", angle=np.degrees(ang[i + 1]),
                         counts=int(round(ang[i + 1] / (2 * np.pi) * N * P.ENCODER_COUNTS)), rpm=r["rpm"], acc=r["acc"],
                         F1=r["F1"], F2=r["F2"], vel_slew=m["vel"], acc_slew=m["acc"]))
    return rows


def check_settings(P, cfg):
    """Plain-language complaints about settings the drive would refuse or the motor cannot do."""
    bad = []
    for r in drive_rows(P, cfg):
        if r["rpm"] > P.MOTOR_SPEED_MAX:
            bad.append(f"row {r['row']}: {r['rpm']} rpm is above the {P.MOTOR_SPEED_MAX:.0f} rpm trip")
        for f in ("F1", "F2"):
            if not (0 <= r[f] <= 1000 and r[f] == int(r[f])):
                bad.append(f"row {r['row']}: {f} must be a whole number from 0 to 1000 ms")
        if not (1 <= r["acc"] <= 9999):
            bad.append(f"row {r['row']}: acceleration must be 1 to 9999 rev/s2")
    return bad


# ---------------------------------------------------------------- where the sway comes from
def flex_budget(P, cal, cfg, s_mm):
    """Share of first-mode strain energy in each part, percent."""
    b = production_boom(P, cal, cfg)
    _, V = b.modes(s_mm, 1); u = V[:, 0]
    tot = u @ b.K(s_mm) @ u
    root = b.k_root * u[b.ir] ** 2
    soft = copy_params(P); bb = production_boom(soft, dict(cal, k_pad=0.0), cfg)
    pads = tot - u @ bb.K(s_mm) @ u
    c = [1 / S.column_stiffness(P), 1 / S.gearhead_stiffness(P, cfg["gearbox"]), 1 / cal["k_mount"]]
    sh = [root * x / sum(c) for x in c]
    parts = dict(zip(("Column twist", "Gearhead", "Pinion shaft, mesh, bracket"), sh))
    parts["Boom tubes"], parts["Wear pads"] = tot - root - pads, pads
    return {k: 100 * v / tot for k, v in parts.items()}


# ---------------------------------------------------------------- does the code do what it says
def selfcheck(P, cal):
    """Three checks that do not use the test data."""
    from scipy.integrate import solve_ivp
    out = []
    # 1 rigid boom on a soft root, extending while slewing: compare with the angular-momentum equation
    Q = copy_params(P, E_STEEL=P.E_STEEL * 1e4)
    k, m = 3e5, head_mass(P)
    b = S.Boom(Q, P.WALL_WEIGHED, m, P.HEAD_OFFSET, P.HEAD_YAW_INERTIA, k, 1e5)
    t = np.arange(0, 6, 0.001)
    s, _ = extension_motion(P, t, 3700.0, 4800.0)
    th = S.slew_command(t, 0.6, 0.5, 0.6, 0.6, 200, 0)[0]
    psi = -b.simulate(t, th, s, 0, 0, 0)["tq"][:, 0] / k
    Lo, Lr, Li = P.OUTER_LENGTH / 1e3, P.OUTER_REAR / 1e3, P.INNER_LENGTH / 1e3
    def J(x):
        x = x / 1e3
        return (P.J_PLATFORM + P.M_OUTER * ((Lo + Lr)**2 / 12 + ((Lo - Lr) / 2)**2) + P.M_INNER * (Li**2 / 12 + (x - Li / 2)**2)
                + P.M_FLANGE * x * x + m * (x + P.HEAD_OFFSET / 1e3)**2 + P.HEAD_YAW_INERTIA)
    thd = np.gradient(th, t)
    sol = solve_ivp(lambda tt, y: [-k * y[1], y[0] / J(np.interp(tt, t, s)) - np.interp(tt, t, thd)],
                    (0, t[-1]), [0, 0], t_eval=t, rtol=1e-8, atol=1e-12, max_step=0.004)
    out.append(("Rigid boom extending while it slews, against the angular-momentum equation: worst error in wind-up",
                100 * np.abs(psi - sol.y[1]).max() / np.abs(sol.y[1]).max(), "%"))
    # 2 finer beam mesh and extension table, 3 finer time step, on the worst move of Concept 1
    cfg = P.CONCEPTS["Concept 1"]
    def worst(Q, dt):
        m = run_move(Q, cal, production_boom(Q, cal, cfg), cfg, 5, tail=2.0, dt=dt)
        return np.array([m["resid"], m["gb"]])
    a = worst(P, P.DT)
    f = worst(copy_params(P, ELEMENT_LENGTH=P.ELEMENT_LENGTH / 2, TABLE_STEP=P.TABLE_STEP / 2), P.DT)
    h = worst(P, P.DT / 4)
    out.append(("Mesh and table step halved: worst change in sway or torque, Concept 1 move 5-6", 100 * np.abs(f / a - 1).max(), "%"))
    out.append(("Time step quartered: worst change in sway or torque, Concept 1 move 5-6", 100 * np.abs(h / a - 1).max(), "%"))
    return out


# ---------------------------------------------------------------- model against tests, as numbers
def second_mode(t, acc, t0, f1):
    k = (t > t0) & (t < t0 + 1.0)
    sp = np.abs(np.fft.rfft(acc[k] * np.hanning(k.sum()), 8192)); fr = np.fft.rfftfreq(8192, t[1] - t[0])
    sp[(fr < 3.5 * f1) | (fr > 60)] = 0
    return float(fr[np.argmax(sp)])


def compare_tests(P, cal, tests):
    """Rows: run, quantity, unit, measured, model, tuned?   plus the model traces."""
    rows, traces = [], {}
    used = {"T1": "pads fitted here", "T2": "drive fitted here", "T3": "prediction", "T4": "prediction"}
    for name, T in P.TESTS.items():
        d, r = tests[name], simulate_test(P, cal, tests, name)
        acc = r["acc"][:, 0]
        # put the model on the test clock
        am = np.interp(d["t"], r["t"], acc, left=0.0)
        t0 = d.get("t_stop", d["t0"])
        R = ringdown(d["t"], am, t0, skip=0.2 if "angle" in T else 0.6)
        traces[name] = dict(t=d["t"], test=d["acc"], model=am, ring=R, r=r)
        rows.append((name, "First slew mode", "Hz", d["ring"]["f"], R["f"], used[name]))
        # damping and sway at the same times after release/stop
        a, b = d["ring"]["rows"], R["rows"]
        for sec in (1.0, 5.0, 10.0) if name != "T4" else (1.0, 3.0, 6.0):
            A = np.exp(np.interp(sec, a[:, 0], np.log(a[:, 3]))); B = np.exp(np.interp(sec, b[:, 0], np.log(b[:, 3])))
            rows.append((name, f"Flange sway, {sec:.0f} s after {'stop' if name=='T4' else 'release'}", "mm", A, B,
                         "prediction" if name == "T4" else "damping fitted to T1-T3"))
        if name != "T4":
            rows.append((name, "Second mode (buzz at release)", "Hz", second_mode(d["t"], d["acc"], d["t0"], d["ring"]["f"]),
                         mule_boom(P, cal, T["gearbox"]).modes(T["ext"])[0][1], "prediction"))
        else:
            k = (d["t"] > d["t0"]) & (d["t"] < d["t_stop"] + 0.0)
            mt = d["motor"][:, 2] - d["motor"][d["t"] < 1.0, 2].mean()
            mm = np.interp(d["t"], r["t"], r["motor_torque"], left=0.0)
            ac = np.convolve(d["acc"], np.ones(5) / 5, "same"); mc = np.convolve(mt, np.ones(5) / 5, "same")
            rows += [(name, "Peak flange acceleration during the move", "g", np.abs(ac[k]).max() / S.G0, np.abs(am[k]).max() / S.G0, "prediction"),

… (the rest is in the original file)
```

## EP40\_slew\_model/params.py

[Open the file](output/EP40_slew_model/params.py) · Python code, 8 KB

```
# EP-40 slew axis model: ALL inputs.  Change a number, save, run:  python run_all.py
# Units: kg, mm, N.m, s unless the line says otherwise.  Source in [brackets].

# ------------------------------------------------------------------ production head  [PB-01 rev C, Mass]
HEAD_ITEMS = {
    "Probe mast and slide": 61.5,
    "Feed servo, gearbox, chain case": 17.5,
    "Core probe tube and tip": 24.0,
    "Vacuum hose share": 14.5,
    "Adapter bracket": 12.0,
    "Junction box, cable, guard": 12.5,
}
HEAD_OFFSET = 200.0          # head CG and probe centreline, outboard of flange face [GA-01 note 6]
HEAD_YAW_INERTIA = 7.5       # kg.m2 about its own vertical axis [PB-01]

# ------------------------------------------------------------------ boom and platform
M_OUTER = 75.0               # kg, weighed at WALL_WEIGHED [PB-01]
M_INNER = 53.0               # kg, without flange, weighed at WALL_WEIGHED [PB-01]
M_FLANGE = 9.0               # kg, at flange face [PB-01]
J_PLATFORM = 48.0            # kg.m2, CAD [PB-01]
WALL_WEIGHED = 4.7625        # mm (3/16 in).  Other walls: tube mass scaled by steel area
OUTER_DEPTH, OUTER_WIDTH = 203.2, 152.4   # mm (8 x 6 in), width is horizontal [GA-01]
INNER_DEPTH, INNER_WIDTH = 152.4, 101.6   # mm (6 x 4 in) [GA-01]
OUTER_LENGTH = 2500.0        # mm, slew axis to open end and fixed pads [GA-01]
OUTER_REAR = 400.0           # mm, tail behind slew axis [GA-01]
INNER_LENGTH = 2900.0        # mm, flange face to inboard end and its pads [GA-01]
EXT_MIN, EXT_MAX = 2700.0, 4900.0         # mm extension reading [GA-01]
E_STEEL = 200000.0           # MPa (assumed, handbook)
G_STEEL = 77000.0            # MPa (assumed, handbook)

# ------------------------------------------------------------------ column  [PB-01, GA-01]
COLUMN_OD, COLUMN_WALL, COLUMN_HEIGHT = 273.05, 9.271, 3400.0   # 10.75 in OD, 0.365 in wall

# ------------------------------------------------------------------ drive  [PB-01 Drive, Marlow 4107-EN]
RING_TEETH, PINION_TEETH = 110, 17
MESH_EFF = 0.95
SLEW_FRICTION = 90.0         # N.m at ring, 68 F shop value.  Cold value not measured
MESH_LASH = 0.05             # mm at ring pitch circle
RING_MODULE = 6.0            # mm
GEARBOXES = {
    "PG-115-70":  dict(ratio=70,  rigidity=24.0, T2B=640.0, eff=0.94, inertia=2.6, lash=4.0, n1max=6000, Tmin=-25.0, Tmax=50.0, T2N=340.0),
    "CX-40-100":  dict(ratio=100, rigidity=96.0, T2B=980.0, eff=0.85, inertia=3.1, lash=1.0, n1max=4500, Tmin=-10.0, Tmax=40.0, T2N=560.0),
}                            # rigidity N.m/arcmin at output; inertia kg.cm2 at input; lash arcmin; T in deg C
GEARBOX_RIGIDITY_FACTOR = 1.0   # Marlow: rigidity is up to 15 % lower below half of T2N (then use 0.85)
MOTOR_SPEED_MAX = 3000.0     # rpm, drive trips above
MOTOR_PEAK = 22.0            # N.m
MOTOR_CONT = 6.8             # N.m continuous at 3000 rpm
ROTOR_INERTIA = 11.2         # kg.cm2 incl. brake
ENCODER_COUNTS = 2**20       # per motor rev

# ------------------------------------------------------------------ mule tests  [TR-0426]
PLATE_MASS, PLATE_OFFSET, PLATE_YAW_INERTIA = 48.0, 50.0, 0.9    # kg, mm, kg.m2
TESTS = {
    "T1": dict(file="T1_ringdown_4900_lockpin.csv", ext=4900.0, gearbox=None,        pull=70.0),
    "T2": dict(file="T2_ringdown_4900_brake.csv",   ext=4900.0, gearbox="PG-115-70", pull=70.0),
    "T3": dict(file="T3_ringdown_3600_lockpin.csv", ext=3600.0, gearbox=None,        pull=22.0),
    "T4": dict(file="T4_slew40deg_4300.csv",        ext=4300.0, gearbox="PG-115-70", angle=40.0, vel=0.40, acc=0.55),
}
# Stiffness not in any document.  None = find it from the tests (pads from T1 and T3, mount from T2).
PAD_STIFFNESS = None         # kN/mm per pad set, sideways
MOUNT_STIFFNESS = None       # N.m/rad at slew axis: pinion shaft, mesh and bracket together
# Damping.  None = find it from T1, T2, T3.  ratio = DAMP_BASE + DAMP_PER_MM * flange sway (mm)
DAMP_BASE = None             # fraction of critical
DAMP_PER_MM = None           # per mm of flange sway
DAMP_HIGHER_MODES = 0.03     # tube-wall buzz, gone inside 2 s (assumed, TR-0426 note 2)

# ------------------------------------------------------------------ PS-118 limits and pattern P7
PATTERN_XY = [(2.90, 0.00), (2.60, 2.95), (2.60, 4.30), (0.90, 4.30), (0.00, 2.95),
              (-0.90, 4.30), (-2.60, 4.30), (-2.60, 2.95), (2.90, 0.00)]   # metres; park, holes 1-7, park
STOP_NAMES = ["Park", "1", "2", "3", "4", "5", "6", "7", "Park"]
PATTERN_TIME_MAX = 75.0      # s [4.2]
PROBE_CYCLE = 7.0            # s [4.2]
SWAY_LIMIT = 6.0             # mm [4.3]
POSITION_LIMIT = 25.0        # mm [4.6]
WIND_SPEED = 30 * 0.44704    # m/s (30 mph) [4.5]
AIR_DENSITY = 1.225          # kg/m3
WIND_BOOM_DEPTH, WIND_CF_BOOM = 200.0, 2.0      # mm, -
WIND_HEAD_AREA, WIND_CF_HEAD = 0.55, 1.3        # m2, -
PAD_SLOPE = 1.0              # degrees
SITE_TEMP_MIN, SITE_TEMP_MAX = (-10 - 32) / 1.8, (110 - 32) / 1.8   # deg C (-10 F to 110 F)

# ------------------------------------------------------------------ extension axis: FROZEN [PB-01 Motion]
EXT_VEL, EXT_ACC = 600.0, 1000.0         # mm/s, mm/s2

# ------------------------------------------------------------------ concepts exactly as EP40-CN-014
# motion: vel rad/s, acc rad/s2 at the slew axis, F1/F2 ms
WALL_3_16, WALL_5_16 = 4.7625, 7.9375
CONCEPTS = {
    "Concept 1": dict(title="Mule as built",   gearbox="PG-115-70", wall=WALL_3_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 2": dict(title="Stiff drive",     gearbox="CX-40-100", wall=WALL_3_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 3": dict(title="Stiff boom",      gearbox="PG-115-70", wall=WALL_5_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 4": dict(title="Filtered motion", gearbox="PG-115-70", wall=WALL_3_16, vel=0.55, acc=0.90, F1=347, F2=0),
}

# ------------------------------------------------------------------ numerics
ELEMENT_LENGTH = 250.0       # mm
TABLE_STEP = 5.0             # mm, extension step for stored matrices
DT = 0.002                   # s

# ------------------------------------------------------------------ RECOMMENDED: what is typed into the drive
# One row per move, in the units of the HX motion table (AN-31):
#   rpm = velocity at the motor, acc = acceleration and deceleration in rev/s2, F1/F2 = filter times in ms (whole numbers)
RECOMMENDED = dict(
    title="Mule hardware, filters set per move", gearbox="PG-115-70", wall=WALL_3_16,
    table=[
        dict(rpm=2350, acc=55, F1=370, F2=0),     # Park-1
        dict(rpm=1000, acc=15, F1=570, F2=0),     # 1-2
        dict(rpm=1300, acc=25, F1=480, F2=0),     # 2-3
        dict(rpm=1000, acc=15, F1=330, F2=250),   # 3-4
        dict(rpm=1000, acc=15, F1=570, F2=390),   # 4-5
        dict(rpm=1300, acc=45, F1=740, F2=170),   # 5-6
        dict(rpm=1000, acc=20, F1=480, F2=330),   # 6-7
        dict(rpm=2350, acc=45, F1=300, F2=0),     # 7-Park
    ],
)

# ------------------------------------------------------------------ what-if cases in run_all.py
FREQ_ERRORS = [-0.40, -0.35, -0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40]

# Fallback only, NOT for release.  Found with:  python tune.py --freq -30 --band 5 --time 74.8
# run_all.py uses it to show that the same gearbox and boom still work if the real frequency is 30 % low.
FALLBACK_FREQ = -0.30
FALLBACK_TABLE = [
    dict(rpm=2350, acc=55, F1=470, F2=0), dict(rpm=1000, acc=30, F1=730, F2=240), dict(rpm=1600, acc=30, F1=680, F2=0),
    dict(rpm=1000, acc=15, F1=470, F2=360), dict(rpm=1000, acc=15, F1=620, F2=370), dict(rpm=1300, acc=30, F1=730, F2=0),
    dict(rpm=1000, acc=20, F1=630, F2=160), dict(rpm=2350, acc=55, F1=460, F2=0)]

# ------------------------------------------------------------------ settings search (tune.py)
TUNE_BAND = 0.15             # frequency error the settings must tolerate, fraction
TUNE_TIME = 73.0             # s, pattern time to aim for
TUNE_RPM = range(1000, 2400, 150)
TUNE_ACC = range(15, 70, 5)  # rev/s2
TUNE_F1 = [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]      # times the first-mode period at the stop
TUNE_F2 = [0, 0.3, 0.45, 0.6, 0.7, 0.8, 0.9, 1.0]
```

## EP40\_slew\_model/README.txt

[Open the file](output/EP40_slew_model/README.txt) · text, 1 KB

```
EP-40 slew axis model

Run            python run_all.py            (about 3 minutes; needs numpy, scipy, matplotlib, openpyxl)
Writes         results/EP40_slew_results.xlsx and four plots in results/
Change inputs  params.py only. Masses, geometry, drive data, limits, concepts and the recommended motion table are all there.
               Close the workbook in Excel before running again.

Change a motion setting      edit the row in RECOMMENDED (rpm, rev/s2, ms, exactly as typed into the drive), run again,
                             read sheets Summary and P7_Recommended.
Change a mass                edit HEAD_ITEMS or the tube masses, run again. If Summary shows a FAIL, search for new rows:
                                 python tune.py
                             and paste what it prints into RECOMMENDED. It takes a minute or two and changes nothing by itself.
Real machine rings lower     measure the first mode, work out the difference from sheet Mode_vs_extension in percent, then e.g.
than the model                   python tune.py --freq -25 --band 5

Files          params.py inputs | slew_model.py physics | analysis.py tests, PS-118 checks | report.py workbook and plots
               run_all.py the one command | tune.py optional search for settings | test_data/ TR-0426 files, unchanged
```

## EP40\_slew\_model/report.py

[Open the file](output/EP40_slew_model/report.py) · Python code, 29 KB

```
"""Workbook and plots.  No engineering here, only presentation."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.drawing.image import Image
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import slew_model as S
import analysis as A

COL = {"test": "#222222", "model": "#D1495B", "a": "#1F5A7A", "b": "#D98324", "c": "#5A8F5A", "d": "#8C6BB1", "grey": "#8A8A8A"}
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#E4E4E4", "grid.linewidth": 0.6, "axes.titlesize": 8.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False, "font.family": "DejaVu Sans"})
WALL_NAME = lambda P, w: f"{w / 25.4 * 16:.0f}/16 boom"


def cname(P, c):
    return f"{c[0]}, {WALL_NAME(P, c[1])}"


# ------------------------------------------------------------------------------------------ plots
def plots(R, out):
    P, tr = R["P"], R["traces"]
    fig, ax = plt.subplots(2, 2, figsize=(7.4, 3.7), constrained_layout=True)
    span = {"T1": (0, 5), "T2": (0, 5), "T3": (0, 3), "T4": (-2.7, 4)}
    note = {"T1": "pads fitted to this run", "T2": "drive fitted to this run", "T3": "frequency predicted", "T4": "all predicted"}
    for a, n in zip(ax.flat, P.TESTS):
        d, t0 = tr[n], R["tests"][n].get("t_stop", R["tests"][n]["t0"])
        a.plot(d["t"] - t0, d["test"] / S.G0, color=COL["test"], lw=1.3, label="test")
        a.plot(d["t"] - t0, d["model"] / S.G0, color=COL["model"], lw=0.8, label="model")
        a.set_xlim(*span[n]); a.set_title(f"{n}: {P.TESTS[n]['ext']:.0f} mm, {note[n]}")
        a.set_ylabel("flange accel., g")
        a.set_xlabel("s after the stop" if n == "T4" else "s after release")
    for n, a in zip(P.TESTS, ax.flat):
        if n != "T4":
            m = 1.15 * np.abs(tr[n]["test"]).max() / S.G0; a.set_ylim(-m, m)
    ax[0, 0].legend(ncol=2, loc="upper right")
    fig.savefig(os.path.join(out, "fig1_model_vs_tests.png"), dpi=200); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 2.75), constrained_layout=True)
    M = R["modes"]; sty = [("-", COL["a"]), ("-", COL["b"]), ("--", COL["a"]), ("--", COL["b"])]
    for c, (ls, co) in zip(M["combos"], sty):
        ax.plot(M["ext"], M["table"][c], ls=ls, color=co, lw=1.4, label=cname(P, c))
    ax.plot(M["ext"], M["mule"], ":", color=COL["grey"], lw=1.2, label="Mule with plates, PG-115-70")
    for n, T in P.TESTS.items():
        if T["gearbox"]:
            ax.plot(T["ext"], R["tests"][n]["ring"]["f"], "o", color=COL["test"], ms=4)
            ax.annotate(n, (T["ext"], R["tests"][n]["ring"]["f"]), xytext=(4, 4), textcoords="offset points", fontsize=7)
    ax.set_xlabel("extension reading, mm"); ax.set_ylabel("first slew mode, Hz"); ax.set_ylim(0, None)
    ax.legend(fontsize=6.3, loc="lower left"); ax.set_title("Production head, drive holding")
    fig.savefig(os.path.join(out, "fig2_mode_vs_extension.png"), dpi=200); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 2.75), constrained_layout=True)
    i = 5
    for n, co, lw in (("Concept 1", COL["grey"], 1.0), ("Concept 2", COL["b"], 1.0), ("Concept 4", COL["a"], 1.1), ("Recommended", COL["model"], 1.8)):
        m = R["runs"][n]["moves"][i]
        ax.plot(m["t"] - m["stop"], m["y"], color=co, lw=lw, label=n)
    ax.axhspan(-P.SWAY_LIMIT, P.SWAY_LIMIT, color="#DDEBDD", zorder=0); ax.set_xlim(0, 8)
    ax.set_xlabel("s after commanded stop at hole 6"); ax.set_ylabel("probe sway, mm")
    ax.legend(fontsize=6.5, ncol=2, loc="lower right"); ax.set_title("Move 5-6. Band is PS-118 4.3, ±6 mm")
    lim = 1.5 * max(np.abs(R["runs"][n]["moves"][i]["y"][R["runs"][n]["moves"][i]["t"] >= R["runs"][n]["moves"][i]["stop"]]).max() for n in ("Concept 1", "Concept 2"))
    ax.set_ylim(-lim, lim)
    fig.savefig(os.path.join(out, "fig3_sway_hole6.png"), dpi=200); plt.close(fig)

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.2), constrained_layout=True)
    e = np.array([x[0] for x in R["freq"]]) * 100
    a.plot(e, [x[1]["total"] for x in R["freq"]], "-o", color=COL["model"], ms=3, lw=1.3)
    a.axhline(P.PATTERN_TIME_MAX, color=COL["test"], lw=0.9, ls="--"); a.text(e.max(), P.PATTERN_TIME_MAX + 0.5, "limit 75 s", ha="right", fontsize=7)
    a.set_title("Pattern time"); a.set_ylabel("s")
    b.plot(e, [max(x[1]["gb"], x[1]["gb_aid"]) for x in R["freq"]], "-o", color=COL["a"], ms=3, lw=1.3)
    b.axhline(R["runs"]["Recommended"]["T2B"], color=COL["test"], lw=0.9, ls="--"); b.text(e.max(), R["runs"]["Recommended"]["T2B"] + 8, "T2B 640 N·m", ha="right", fontsize=7)
    b.set_ylim(0, 720); b.set_title("Peak gearbox torque, worst wind direction"); b.set_ylabel("N·m")
    for x in (a, b):
        x.set_xlabel("real frequency against model, %")
    fig.savefig(os.path.join(out, "fig4_frequency_error.png"), dpi=200); plt.close(fig)


# ------------------------------------------------------------------------------------------ workbook helpers
def _F(**k):
    return Font(name="Calibri", **{"size": 11, **k})


HEAD = PatternFill("solid", fgColor="1F3B4D"); SUB = PatternFill("solid", fgColor="E6EDF1")
GOOD, BAD = PatternFill("solid", fgColor="DCEFDC"), PatternFill("solid", fgColor="F6D5D5")
THIN = Side(style="thin", color="C9D1D6"); BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


class Sheet:
    def __init__(self, wb, name, title, widths, note=None, left=(1,), one_page=True):
        self.ws = wb.create_sheet(name); self.r = 1; self.left = left
        self.ws.sheet_view.showGridLines = False
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.n = len(widths)
        c = self.ws.cell(1, 1, title); c.font = _F(bold=True, size=14, color="1F3B4D"); self.r = 2
        self.ws.page_setup.orientation = "landscape"; self.ws.page_setup.fitToWidth = 1; self.ws.page_setup.fitToHeight = 1 if one_page else 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True
        if note:
            self.text(note)
        self.r += 1

    def text(self, s, bold=False, height=None):
        for line in ([s] if isinstance(s, str) else s):
            c = self.ws.cell(self.r, 1, line); c.font = _F(bold=bold, color="333333"); c.alignment = Alignment(wrap_text=True, vertical="top")
            self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=self.n)
            w = sum(self.ws.column_dimensions[get_column_letter(i)].width for i in range(1, self.n + 1))
            self.ws.row_dimensions[self.r].height = 15 * max(1, int(np.ceil(len(line) * 1.08 / w)))
            self.r += 1

    def section(self, s):
        c = self.ws.cell(self.r, 1, s); c.font = _F(bold=True, size=11, color="1F3B4D"); self.r += 1

    def header(self, cols):
        for i, h in enumerate(cols, 1):
            c = self.ws.cell(self.r, i, h); c.fill, c.font, c.border = HEAD, _F(bold=True, color="FFFFFF"), BOX
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i in self.left else "center")
        longest = max(len(h) / max(6, self.ws.column_dimensions[get_column_letter(i)].width - 2) for i, h in enumerate(cols, 1))
        self.ws.row_dimensions[self.r].height = 15 * (int(np.ceil(longest)) + 0.7 * (longest > 1)) + 4; self.r += 1

    def row(self, vals, fmt=None, bold=False, fill=None):
        for i, v in enumerate(vals, 1):
            if isinstance(v, (np.floating, np.integer)):
                v = v.item()
            if isinstance(v, (bool, np.bool_)):
                v = "PASS" if v else "FAIL"
            c = self.ws.cell(self.r, i, v); c.border = BOX; c.font = _F(bold=bold)
            f = fmt[i - 1] if fmt else None
            if f and isinstance(v, (int, float)):
                c.number_format = f
            c.alignment = Alignment(horizontal="left" if i in self.left else "center", vertical="center", wrap_text=True)
            if fill:
                c.fill = fill
            if v == "PASS":
                c.fill = GOOD
            elif isinstance(v, str) and v.startswith("FAIL"):
                c.fill = BAD
        need = max((len(v) / max(5, self.ws.column_dimensions[get_column_letter(i)].width + 1) for i, v in enumerate(vals, 1) if isinstance(v, str)), default=1)
        if need > 1:
            self.ws.row_dimensions[self.r].height = 15 * int(np.ceil(need))
        self.r += 1

    def gap(self):
        self.r += 1


def settings_text(P, cfg):
    if "table" in cfg:
        return "One motion-table row per move, see Drive_settings"
    return f"{cfg['vel']:.2f} rad/s, {cfg['acc']:.2f} rad/s², F1 {cfg['F1']} ms, F2 {cfg['F2']} ms, every move"


def pattern_sheet(wb, name, title, P, r):
    cfg = r["cfg"]; G = P.GEARBOXES[cfg["gearbox"]]
    sh = Sheet(wb, name, title, [11, 9, 14, 11, 9, 9, 13, 9, 10, 10, 10, 12, 9, 13, 13, 12, 12, 12, 12],
               [f"{cfg['gearbox']}, {WALL_NAME(P, cfg['wall'])}. Slew: {settings_text(P, cfg)}. Extension 600 mm/s, 1000 mm/s² (frozen).",
                "Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park."])
    if r["rpm"] > P.MOTOR_SPEED_MAX:
        sh.text(f"This concept cannot run as written: {cfg['vel']:.2f} rad/s needs {r['rpm']:.0f} rpm and the drive trips above {P.MOTOR_SPEED_MAX:.0f} rpm. The table shows what would happen if it did not trip.", bold=True)
    if r["mot"] > P.MOTOR_PEAK:
        sh.text(f"Motor demand passes {P.MOTOR_PEAK:.0f} N·m. The real drive would clamp the current and can trip on following error (AN-31 section 5). The table assumes it does not.", bold=True)
    sh.section("Move by move")
    sh.header(["Move", "Slew angle, deg", "Extension reading, mm", "Motor speed, rpm", "Slew stop, s", "Ext. stop, s", "Commanded stop, s", "Mode at stop, Hz",
               "Peak sway after stop, mm", "Wait for ±6 mm, s", "Move total, s", "Clock at down-feed, s", "Steady offset, mm",
               "Gearbox peak, N·m (4.4a)", "Gearbox peak, wind behind, N·m", "Motor peak, N·m (4.4b)", "Motor, wind behind, N·m", "4.4 (a) and (b) peaks", "Motor speed"])
    f = [None, "0.0", None, "0", "0.00", "0.00", "0.00", "0.00", "0.0", "0.00", "0.00", "0.0", "0.0", "0", "0", "0.0", "0.0", None, None]
    for m in r["moves"]:
        sh.row([m["move"], m["dist"], f"{m['ext0']:.0f} to {m['ext1']:.0f}", m["rpm"], m["te_slew"], m["te_ext"], m["stop"], m["f_stop"], m["resid"],
                "-" if m["last"] else m["settle"], m["ready"], m["clock_ready"], m["offset"], m["gb"], m["gb_aid"], m["mot"], m["mot_aid"],
                m["gb"] <= G["T2B"] and m["mot"] <= P.MOTOR_PEAK, m["rpm"] <= P.MOTOR_SPEED_MAX], f)
    moving = sum(m["stop"] for m in r["moves"])
    sh.row(["Pattern", "", "", r["rpm"], "", "", moving, "", max(m["resid"] for m in r["moves"][:-1]), r["settle_total"], moving + r["settle_total"], r["total"],
            max(m["offset"] for m in r["moves"]), r["gb"], r["gb_aid"], r["mot"], r["mot_aid"], r["gb"] <= r["T2B"] and r["mot"] <= P.MOTOR_PEAK, r["rpm"] <= P.MOTOR_SPEED_MAX], f, bold=True, fill=SUB)
    sh.text(["Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3.",
             "Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information."])
    sh.gap(); sh.section("PS-118 section 4")
    ws = sh.ws
    for c, h in zip((1, 4, 7, 10), ("Clause", "Model", "Limit", "Result")):
        x = ws.cell(sh.r, c, h); x.fill, x.font = HEAD, _F(bold=True, color="FFFFFF")
        for k in range(c, c + (3 if c < 10 else 1)):
            ws.cell(sh.r, k).fill = HEAD
    sh.r += 1
    for k, v in clauses(P, r):
        for c, val in zip((1, 4, 7, 10), (k, v[0], v[1], "PASS" if v[2] else "FAIL")):
            x = ws.cell(sh.r, c, val)
            if c == 10:
                x.fill = GOOD if v[2] else BAD; x.alignment = Alignment(horizontal="center")
        sh.r += 1
    ws.freeze_panes = "B4"


def clauses(P, r):
    """Checks plus the two clauses that are met by how the sequence is built."""
    c = list(r["checks"].items())
    k = [i for i, x in enumerate(c) if x[0].startswith("4.4a")][0]
    c.insert(k, ("4.3 Sway at probe entry", (f"waits {r['settle_total']:.1f} s in total", "inside ±6 mm first", True)))
    c.append(("4.7 Holding", ("drive enabled", "drive enabled", True)))
    return c


def workbook(R, path):
    P, runs, cal = R["P"], R["runs"], R["cal"]
    wb = Workbook(); wb.remove(wb.active)
    rec = runs["Recommended"]

    sh = Sheet(wb, "Summary", "EP-40 slew axis: results against PS-118 section 4", [34, 25, 25, 25, 25, 27],
               "Written by run_all.py from params.py and the four test files. Values are model output, not formulas: change params.py and run again. Units: kg, mm, N·m, s.")
    sh.header(["", *[n for n in runs]])
    sh.row(["Gearbox"] + [r["cfg"]["gearbox"] for r in runs.values()]); sh.row(["Boom"] + [WALL_NAME(P, r["cfg"]["wall"]) for r in runs.values()])
    sh.row(["Motion"] + ["trapezoid, no filter" if r["cfg"].get("F1", 1) == 0 else (f"F1 {r['cfg']['F1']} ms, all moves" if "F1" in r["cfg"] else "rows and filters per move") for r in runs.values()])
    names = [k for k, _ in clauses(P, rec)]
    for i, k in enumerate(names):
        sh.row([k + " (limit " + clauses(P, rec)[i][1][1] + ")" if not k.startswith(("4.3", "4.4a", "4.7")) else k] +
               [("" if clauses(P, r)[i][1][2] else "FAIL: ") + clauses(P, r)[i][1][0] + (f" of {r['T2B']:.0f}" if k.startswith("4.4a") else "") for r in runs.values()])
    sh.row(["Meets section 4"] + [r["ok"] for r in runs.values()], bold=True)
    sh.gap(); sh.section("Time lost waiting for sway, and worst sway at a hole")
    sh.header(["", *runs]); sh.row(["Waiting in the pattern, s"] + [r["settle_total"] for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["Worst sway after a stop, mm"] + [max(m["resid"] for m in r["moves"][:-1]) for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["First mode at hole 2, Hz"] + [r["moves"][1]["f_stop"] for r in runs.values()], [None] + ["0.00"] * 5)
    sh.row(["Motor peak, wind behind, N·m"] + [r["mot_aid"] for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["Gearbox peak, wind behind, N·m"] + [r["gb_aid"] for r in runs.values()], [None] + ["0"] * 5)
    sh.gap(); sh.text("Motor speed is not a PS-118 clause. It is the drive trip point in the parameter book. Wind-behind torques are for information (see the P7 sheets).")

    sh = Sheet(wb, "Drive_settings", "Recommended motion table, HX drive (AN-31)", [8, 12, 15, 17, 14, 17, 17, 11, 11, 15, 16],
               "Type one row per move. Acceleration and deceleration are equal. Filter times latch at the start of a row, with the axis at commanded standstill, so each row must wait for the probe-clear input.")
    sh.header(["Row", "Move", "Target angle, deg", "Target position, counts", "Velocity, rpm", "Acceleration, rev/s²", "Deceleration, rev/s²", "F1, ms", "F2, ms", "Velocity at slew, rad/s", "Accel. at slew, rad/s²"])
    for r in A.drive_rows(P, P.RECOMMENDED):
        sh.row([r["row"], r["move"], r["angle"], r["counts"], r["rpm"], r["acc"], r["acc"], r["F1"], r["F2"], r["vel_slew"], r["acc_slew"]],
               ["0", None, "0.00", "#,##0", "0", "0", "0", "0", "0", "0.000", "0.000"])
    sh.gap(); sh.text([f"Counts are from park = 0, CCW positive, {P.ENCODER_COUNTS:,} counts per motor rev, {S.motor_ratio(P, P.RECOMMENDED['gearbox']):.2f} motor revs per slew rev. Check direction sign and encoder scaling in the drive before the first move.",
                       "Velocity is an upper limit. The short moves do not reach it."] + [f"CHECK: {x}" for x in A.check_settings(P, P.RECOMMENDED)])

    sh = Sheet(wb, "Tests_vs_model", "Model against TR-0426 runs T1 to T4", [8, 42, 8, 12, 12, 12, 14, 26],
               "Four numbers were tuned to the tests: pad stiffness (T1), drive stiffness beyond the gearhead (T2), and two damping numbers (T1 to T3). Everything marked prediction was not used in tuning.", left=(1, 2))
    sh.header(["Run", "Quantity", "Unit", "Test", "Model", "Difference", "Difference, %", "Used for tuning?"])
    for n, q, u, a, b, t in R["compare"]:
        d = "0.000" if u == "Hz" and "First" in q else ("0.00" if u in ("g", "N.m", "mm") else ("0.0" if u == "Hz" else "#,##0.0"))
        sh.row([n, q, u.replace("N.m", "N·m"), a, b, b - a, round(100 * (b / a - 1), 1) + 0.0, t], [None, None, None, d, d, d, "+0.0;-0.0;0.0", None])
    sh.gap(); sh.ws.add_image(_img(path, "fig1_model_vs_tests.png", 900), f"A{sh.r}")

    sh = Sheet(wb, "Ringdown_detail", "Frequency and damping against sway, three-cycle windows", [8, 13, 15, 15, 17, 17],
               "Test data only, as reduced from the CSV files. Frequency does not shift as the sway dies away, so lash is not showing. Damping falls as sway falls.", one_page=False)
    sh.header(["Run", "Time, s", "Sway at flange, mm", "Frequency, Hz", "Damping, % critical", "± one std. error"])
    for n in P.TESTS:
        for x in R["tests"][n]["ring"]["rows"]:
            sh.row([n, x[0], x[3], x[1], 100 * x[2], 100 * x[5]], [None, "0.00", "0.0", "0.000", "0.00", "0.00"])

    M = R["modes"]
    sh = Sheet(wb, "Mode_vs_extension", "First slew mode against extension, Hz", [18, 17, 17, 17, 17, 19, 19],
               f"Production head {A.head_mass(P):.1f} kg, drive holding, for each boom and drive. The last two columns are the mule with {P.PLATE_MASS:.0f} kg plates, for comparison with the tests.")
    top = sh.r
    sh.header(["Extension, mm"] + [cname(P, c) for c in M["combos"]] + ["Mule, drive holding", "Mule, lock pin in"])
    for i, x in enumerate(M["ext"]):
        sh.row([x] + [M["table"][c][i] for c in M["combos"]] + [M["mule"][i], M["mule_pin"][i]], ["0"] + ["0.00"] * 6)
    last = sh.r - 1
    ch = ScatterChart(); ch.style = 2; ch.height, ch.width = 9.5, 17; ch.title = "First slew mode, production head"
    ch.x_axis.title, ch.y_axis.title = "Extension reading, mm", "Hz"; ch.x_axis.scaling.min, ch.x_axis.scaling.max = P.EXT_MIN - 100, P.EXT_MAX + 100
    ch.y_axis.scaling.min = 0; ch.x_axis.delete = ch.y_axis.delete = False; ch.x_axis.number_format = "0"; ch.y_axis.number_format = "0.0"; ch.legend.position = "b"
    for k in range(4):
        se = Series(Reference(sh.ws, min_col=2 + k, min_row=top + 1, max_row=last), Reference(sh.ws, min_col=1, min_row=top + 1, max_row=last), title=cname(P, M["combos"][k]))
        se.marker.symbol = "none"; se.graphicalProperties.line.solidFill = ("1F5A7A", "D98324", "5A8F5A", "8C6BB1")[k]; se.graphicalProperties.line.width = 22000; se.smooth = False
        ch.series.append(se)
    sh.ws.add_chart(ch, f"I{top}")
    sh.gap(); sh.section("At the holes of P7")
    sh.header(["Stop"] + [cname(P, c) for c in M["combos"]] + ["Extension, mm", "Period, PG and 3/16, ms"])
    for i, x in enumerate(A.pattern(P)[2][:-1]):
        f = [R["modes_holes"][c][i] for c in M["combos"]]
        sh.row([P.STOP_NAMES[i]] + f + [x, 1e3 / f[0]], [None] + ["0.00"] * 4 + ["0", "0"])
    sh.gap(); sh.section("Where the sway comes from at hole 2, % of first-mode strain energy")
    sh.header(["Part"] + [f"{n}" for n in R["budget"]])
    for k in R["budget"]["Concept 1"]:
        sh.row([k] + [R["budget"][n][k] for n in R["budget"]], [None] + ["0"] * 3)

    for n, r in runs.items():
        pattern_sheet(wb, n.replace("Concept ", "P7_Concept_") if n != "Recommended" else "P7_Recommended", f"Pattern P7, {n}: {r['cfg']['title']}", P, r)

    sh = Sheet(wb, "Sensitivity", "How far off can the model be?", [70, 14, 12, 16, 18, 14, 10, 64],

… (the rest is in the original file)
```

## EP40\_slew\_model/run\_all.py

[Open the file](output/EP40_slew_model/run_all.py) · Python code, 5 KB

```
"""
EP-40 slew axis: regenerates every number and plot.      python run_all.py
Inputs: params.py and test_data/.   Outputs: results/EP40_slew_results.xlsx and results/*.png
"""
import os
import time
import numpy as np
import params as P
import slew_model as S
import analysis as A
import report

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def main():
    t0 = time.time()
    say = lambda s: print(f"[{time.time() - t0:5.0f} s] {s}", flush=True)
    os.makedirs(OUT, exist_ok=True)
    R = dict(P=P)
    for msg in A.check_settings(P, P.RECOMMENDED):
        print("WARNING, recommended table:", msg)

    say("Reading the four test runs and fitting pads, drive mount and damping")
    R["tests"] = A.identify_tests(P)
    R["cal"] = cal = A.calibrate(P, R["tests"])
    R["compare"], R["traces"] = A.compare_tests(P, cal, R["tests"])
    R["selfcheck"] = A.selfcheck(P, cal)

    say("First slew mode against extension")
    ext = np.arange(P.EXT_MIN, P.EXT_MAX + 1, 100.0)
    combos = [(g, w) for w in (P.WALL_3_16, P.WALL_5_16) for g in P.GEARBOXES]
    R["modes"] = dict(ext=ext, combos=combos, table={c: [A.production_boom(P, cal, dict(gearbox=c[0], wall=c[1])).f1(x) for x in ext] for c in combos},
                      mule=[A.mule_boom(P, cal, "PG-115-70").f1(x) for x in ext], mule_pin=[A.mule_boom(P, cal, None).f1(x) for x in ext])
    holes = A.pattern(P)[2][:-1]
    R["modes_holes"] = {c: [A.production_boom(P, cal, dict(gearbox=c[0], wall=c[1])).f1(x) for x in holes] for c in combos}
    s2 = holes.max()
    R["budget"] = {n: A.flex_budget(P, cal, P.CONCEPTS[n], s2) for n in ("Concept 1", "Concept 2", "Concept 3")}

    R["runs"] = {}
    for name, cfg in list(P.CONCEPTS.items()) + [("Recommended", P.RECOMMENDED)]:
        R["runs"][name] = r = A.run_pattern(P, cal, cfg)
        fails = ", ".join(k for k, v in r["checks"].items() if not v[2]) or "none"
        say(f"{name}: {r['total']:.1f} s, fails: {fails}")

    say("Sensitivity of the recommendation")
    rec, short = P.RECOMMENDED, 12.0
    go = lambda cal_=cal, P_=P, cfg=rec, **k: A.run_pattern(P_, cal_, cfg, tail=short, **k)
    R["freq"] = [(e, go(freq_scale=1 + e)) for e in P.FREQ_ERRORS]
    lo, hi = min(P.FREQ_ERRORS), 0.0                                  # lowest frequency that still passes
    if not go()["ok"]:
        R["freq_low"] = None
    elif go(freq_scale=1 + lo)["ok"]:
        R["freq_low"] = lo
    else:
        while hi - lo > 0.004:
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if go(freq_scale=1 + mid)["ok"] else (mid, hi)
        R["freq_low"] = hi

    hm = A.head_mass(P)
    what = [("As recommended", go()),
            ("Sway left from the last hole carried into the next move", go(carry=True)),
            ("Damping halved, none of the extra damping at large sway", go(zeta=(cal["zeta0"] / 2, 0.0))),
            ("Pads half as stiff (hot day)", go(dict(cal, k_pad=cal["k_pad"] * 0.5))),
            ("Pads twice as stiff (cold day)", go(dict(cal, k_pad=cal["k_pad"] * 2))),
            ("Column 20 % softer in twist, pads and drive refitted to T1 and T2", None),
            ("Gearhead 15 % softer (Marlow, below half of T2N), drive refitted to T2", None),
            ("Slew friction 5 times the shop value", go(P_=A.copy_params(P, SLEW_FRICTION=5 * P.SLEW_FRICTION)))]
    for j, ch in ((5, dict(G_STEEL=0.8 * P.G_STEEL)), (6, dict(GEARBOX_RIGIDITY_FACTOR=0.85))):
        Q = A.copy_params(P, **ch); what[j] = (what[j][0], go(A.calibrate(Q, R["tests"]), P_=Q))
    for dm in (15, 30, 45):
        what.append((f"Head {dm} kg heavier ({hm + dm:.0f} kg)", go(P_=A.copy_params(P, HEAD_ITEMS={"head": hm + dm}))))
    what.append(("All against us: pads half as stiff, head 15 kg heavier, damping halved, friction 3 times, sway carried over",
                 go(dict(cal, k_pad=cal["k_pad"] * 0.5), P_=A.copy_params(P, HEAD_ITEMS={"head": hm + 15}, SLEW_FRICTION=3 * P.SLEW_FRICTION),
                    zeta=(cal["zeta0"] / 2, 0.0), carry=True)))
    e = P.FALLBACK_FREQ
    what.append((f"Frequency {e*100:.0f} %, same gearbox and boom, motion table searched again", go(cfg=dict(rec, table=P.FALLBACK_TABLE), freq_scale=1 + e)))
    R["what"] = what
    say("What-if: other hardware and corrected versions of the concepts")
    C = P.CONCEPTS
    vmax = P.MOTOR_SPEED_MAX * np.pi / 30 / S.motor_ratio(P, "CX-40-100")
    f2 = A.production_boom(P, cal, C["Concept 4"]).f1(s2)
    R["other"] = [
        ("CX-40-100 with the recommended motion", go(cfg=dict(rec, gearbox="CX-40-100", table_gearbox=rec["gearbox"]))),
        ("5/16 boom with the recommended motion", go(cfg=dict(rec, wall=P.WALL_5_16))),
        (f"Concept 2 slowed to {vmax:.3f} rad/s so the motor stays at 3000 rpm", A.run_pattern(P, cal, dict(C["Concept 2"], vel=vmax * 0.9999))),
        (f"Concept 4 with F1 = {1e3/f2:.0f} ms (production period at hole 2)", A.run_pattern(P, cal, dict(C["Concept 4"], F1=int(round(1e3 / f2)))))]
    R["band"] = [(n, e, A.run_pattern(P, cal, C[n], freq_scale=1 + e, tail=25.0)) for n in C for e in (-0.15, 0.15)]
    # cold friction the drive could take before T2B is reached
    r = R["runs"]["Recommended"]
    R["friction_room"] = P.SLEW_FRICTION + (r["T2B"] - r["gb"]) * S.pinion_ratio(P) * P.MESH_EFF

    say("Writing workbook and plots")
    report.plots(R, OUT)
    report.workbook(R, os.path.join(OUT, "EP40_slew_results.xlsx"))
    say(f"Done. See {OUT}")
    return R


if __name__ == "__main__":
    main()
```

## EP40\_slew\_model/slew\_model.py

[Open the file](output/EP40_slew_model/slew_model.py) · Python code, 14 KB

```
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
```

## EP40\_slew\_model/test\_data/T1\_ringdown\_4900\_lockpin.csv

[Open the file](output/EP40_slew_model/test_data/T1_ringdown_4900_lockpin.csv) · CSV table, 132 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T1 |   |   |   |
|---|---|---|---|
| # Pull-and-release | transit lock pin IN |   |   |
| # extension reading 4900 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 09:42 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0143 |   |   |
| 0.005 | 0.0162 |   |   |
| 0.010 | 0.0188 |   |   |
| 0.015 | 0.0099 |   |   |
| 0.020 | 0.0133 |   |   |
| 0.025 | 0.0139 |   |   |
| 0.030 | 0.0157 |   |   |
| 0.035 | 0.0173 |   |   |
| 0.040 | 0.0105 |   |   |
| 0.045 | 0.0206 |   |   |
| 0.050 | 0.0084 |   |   |
| 0.055 | 0.0123 |   |   |
| 0.060 | 0.0153 |   |   |
| 0.065 | 0.0080 |   |   |
| 0.070 | 0.0147 |   |   |
| 0.075 | -0.0027 |   |   |
| 0.080 | 0.0151 |   |   |
| 0.085 | 0.0017 |   |   |
| 0.090 | 0.0112 |   |   |
| 0.095 | 0.0203 |   |   |
| 0.100 | 0.0153 |   |   |
| 0.105 | 0.0144 |   |   |
| 0.110 | 0.0092 |   |   |
| 0.115 | 0.0094 |   |   |
| 0.120 | 0.0255 |   |   |
| 0.125 | 0.0079 |   |   |
| 0.130 | 0.0067 |   |   |
| 0.135 | 0.0186 |   |   |
| 0.140 | 0.0100 |   |   |
| 0.145 | 0.0155 |   |   |
| 0.150 | 0.0152 |   |   |
| 0.155 | 0.0150 |   |   |
| 0.160 | 0.0118 |   |   |
| 0.165 | 0.0061 |   |   |
| 0.170 | 0.0090 |   |   |
| 0.175 | 0.0062 |   |   |
| 0.180 | 0.0151 |   |   |
| 0.185 | 0.0180 |   |   |
| 0.190 | 0.0086 |   |   |
| 0.195 | 0.0156 |   |   |
| 0.200 | 0.0075 |   |   |
| 0.205 | 0.0012 |   |   |
| 0.210 | 0.0151 |   |   |
| 0.215 | 0.0127 |   |   |
| 0.220 | 0.0145 |   |   |
| 0.225 | 0.0128 |   |   |
| 0.230 | 0.0056 |   |   |
| 0.235 | 0.0223 |   |   |
| 0.240 | 0.0147 |   |   |
| 0.245 | 0.0112 |   |   |
| 0.250 | 0.0069 |   |   |
| 0.255 | 0.0076 |   |   |
| 0.260 | 0.0096 |   |   |
| 0.265 | 0.0134 |   |   |

… (8,946 more rows in the original file)

## EP40\_slew\_model/test\_data/T2\_ringdown\_4900\_brake.csv

[Open the file](output/EP40_slew_model/test_data/T2_ringdown_4900_brake.csv) · CSV table, 132 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T2 |   |   |   |
|---|---|---|---|
| # Pull-and-release | lock pin OUT | motor brake ON |   |
| # extension reading 4900 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 10:26 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0186 |   |   |
| 0.005 | 0.0146 |   |   |
| 0.010 | 0.0080 |   |   |
| 0.015 | 0.0070 |   |   |
| 0.020 | 0.0043 |   |   |
| 0.025 | 0.0211 |   |   |
| 0.030 | 0.0186 |   |   |
| 0.035 | 0.0119 |   |   |
| 0.040 | 0.0208 |   |   |
| 0.045 | 0.0059 |   |   |
| 0.050 | 0.0151 |   |   |
| 0.055 | 0.0110 |   |   |
| 0.060 | 0.0116 |   |   |
| 0.065 | 0.0174 |   |   |
| 0.070 | 0.0248 |   |   |
| 0.075 | 0.0155 |   |   |
| 0.080 | 0.0163 |   |   |
| 0.085 | 0.0074 |   |   |
| 0.090 | 0.0103 |   |   |
| 0.095 | 0.0032 |   |   |
| 0.100 | 0.0124 |   |   |
| 0.105 | 0.0073 |   |   |
| 0.110 | 0.0036 |   |   |
| 0.115 | 0.0101 |   |   |
| 0.120 | 0.0134 |   |   |
| 0.125 | 0.0118 |   |   |
| 0.130 | 0.0140 |   |   |
| 0.135 | 0.0180 |   |   |
| 0.140 | 0.0162 |   |   |
| 0.145 | 0.0106 |   |   |
| 0.150 | 0.0107 |   |   |
| 0.155 | 0.0090 |   |   |
| 0.160 | 0.0106 |   |   |
| 0.165 | 0.0218 |   |   |
| 0.170 | 0.0117 |   |   |
| 0.175 | 0.0144 |   |   |
| 0.180 | 0.0165 |   |   |
| 0.185 | 0.0112 |   |   |
| 0.190 | 0.0108 |   |   |
| 0.195 | 0.0168 |   |   |
| 0.200 | 0.0067 |   |   |
| 0.205 | 0.0076 |   |   |
| 0.210 | 0.0126 |   |   |
| 0.215 | 0.0078 |   |   |
| 0.220 | 0.0115 |   |   |
| 0.225 | 0.0122 |   |   |
| 0.230 | 0.0118 |   |   |
| 0.235 | 0.0040 |   |   |
| 0.240 | 0.0096 |   |   |
| 0.245 | 0.0132 |   |   |
| 0.250 | 0.0124 |   |   |
| 0.255 | 0.0146 |   |   |
| 0.260 | 0.0021 |   |   |
| 0.265 | 0.0130 |   |   |

… (8,946 more rows in the original file)

## EP40\_slew\_model/test\_data/T3\_ringdown\_3600\_lockpin.csv

[Open the file](output/EP40_slew_model/test_data/T3_ringdown_3600_lockpin.csv) · CSV table, 87 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T3 |   |   |   |
|---|---|---|---|
| # Pull-and-release | transit lock pin IN |   |   |
| # extension reading 3600 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 13:15 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0205 |   |   |
| 0.005 | 0.0218 |   |   |
| 0.010 | 0.0041 |   |   |
| 0.015 | 0.0210 |   |   |
| 0.020 | 0.0271 |   |   |
| 0.025 | 0.0181 |   |   |
| 0.030 | 0.0149 |   |   |
| 0.035 | 0.0154 |   |   |
| 0.040 | 0.0127 |   |   |
| 0.045 | 0.0057 |   |   |
| 0.050 | 0.0132 |   |   |
| 0.055 | 0.0133 |   |   |
| 0.060 | 0.0093 |   |   |
| 0.065 | 0.0067 |   |   |
| 0.070 | 0.0165 |   |   |
| 0.075 | 0.0168 |   |   |
| 0.080 | 0.0198 |   |   |
| 0.085 | 0.0176 |   |   |
| 0.090 | 0.0188 |   |   |
| 0.095 | 0.0153 |   |   |
| 0.100 | 0.0150 |   |   |
| 0.105 | 0.0313 |   |   |
| 0.110 | 0.0111 |   |   |
| 0.115 | 0.0208 |   |   |
| 0.120 | 0.0093 |   |   |
| 0.125 | 0.0206 |   |   |
| 0.130 | 0.0183 |   |   |
| 0.135 | 0.0082 |   |   |
| 0.140 | 0.0125 |   |   |
| 0.145 | 0.0132 |   |   |
| 0.150 | 0.0216 |   |   |
| 0.155 | 0.0186 |   |   |
| 0.160 | 0.0101 |   |   |
| 0.165 | 0.0164 |   |   |
| 0.170 | 0.0231 |   |   |
| 0.175 | 0.0191 |   |   |
| 0.180 | 0.0052 |   |   |
| 0.185 | 0.0234 |   |   |
| 0.190 | 0.0224 |   |   |
| 0.195 | 0.0156 |   |   |
| 0.200 | 0.0217 |   |   |
| 0.205 | 0.0204 |   |   |
| 0.210 | 0.0177 |   |   |
| 0.215 | 0.0135 |   |   |
| 0.220 | 0.0141 |   |   |
| 0.225 | 0.0265 |   |   |
| 0.230 | 0.0206 |   |   |
| 0.235 | 0.0148 |   |   |
| 0.240 | 0.0165 |   |   |
| 0.245 | 0.0202 |   |   |
| 0.250 | 0.0132 |   |   |
| 0.255 | 0.0187 |   |   |
| 0.260 | 0.0111 |   |   |
| 0.265 | 0.0092 |   |   |

… (5,946 more rows in the original file)

## EP40\_slew\_model/test\_data/T4\_slew40deg\_4300.csv

[Open the file](output/EP40_slew_model/test_data/T4_slew40deg_4300.csv) · CSV table, 145 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T4 |   |   |   |   |
|---|---|---|---|---|
| # Powered slew 40 deg CCW | drive enabled and holding after stop | lock pin OUT |   |   |
| # extension reading 4300 mm (not moving) | plates 48.0 kg |   |   |   |
| # recorded 2026-04-29 08:55 |   |   |   |   |
| # motor channels from drive trace; ACC-2217 tangential at flange face | zero not trimmed |   |   |   |
| time\_s | motor\_pos\_deg | motor\_speed\_rpm | motor\_torque\_Nm | acc\_flange\_g |
| 0.000 | -0.06 | -0.8 | -0.03 | 0.0131 |
| 0.005 | -0.03 | -2.2 | 0.09 | 0.0136 |
| 0.010 | -0.00 | -0.9 | -0.02 | 0.0145 |
| 0.015 | -0.05 | 0.6 | 0.08 | 0.0034 |
| 0.020 | -0.00 | -0.8 | 0.09 | 0.0127 |
| 0.025 | -0.03 | -0.5 | 0.04 | 0.0309 |
| 0.030 | -0.02 | 0.2 | 0.07 | 0.0135 |
| 0.035 | -0.10 | 0.1 | -0.01 | 0.0243 |
| 0.040 | 0.00 | 1.7 | -0.09 | 0.0137 |
| 0.045 | 0.01 | -0.9 | -0.15 | 0.0130 |
| 0.050 | 0.03 | 0.3 | 0.03 | 0.0090 |
| 0.055 | 0.04 | 2.0 | -0.04 | 0.0312 |
| 0.060 | 0.05 | 0.1 | 0.02 | 0.0110 |
| 0.065 | 0.07 | 0.7 | 0.08 | 0.0203 |
| 0.070 | -0.06 | -2.2 | 0.06 | 0.0035 |
| 0.075 | 0.01 | 0.0 | -0.03 | 0.0135 |
| 0.080 | -0.02 | -2.4 | 0.10 | 0.0122 |
| 0.085 | -0.03 | 0.4 | 0.20 | 0.0127 |
| 0.090 | -0.02 | -1.5 | 0.03 | 0.0146 |
| 0.095 | -0.03 | 1.2 | 0.06 | 0.0163 |
| 0.100 | -0.04 | -1.6 | -0.09 | 0.0043 |
| 0.105 | 0.04 | 0.4 | 0.09 | 0.0171 |
| 0.110 | 0.02 | 1.6 | -0.04 | 0.0121 |
| 0.115 | -0.00 | 1.3 | -0.02 | 0.0115 |
| 0.120 | -0.03 | -0.7 | 0.09 | 0.0009 |
| 0.125 | -0.01 | 0.4 | -0.07 | 0.0015 |
| 0.130 | -0.02 | 0.5 | 0.07 | 0.0034 |
| 0.135 | -0.02 | -1.8 | 0.10 | 0.0094 |
| 0.140 | -0.04 | 1.2 | 0.03 | 0.0081 |
| 0.145 | 0.09 | -2.0 | 0.11 | 0.0149 |
| 0.150 | -0.04 | 0.8 | 0.04 | 0.0159 |
| 0.155 | 0.10 | -0.6 | 0.04 | 0.0082 |
| 0.160 | 0.08 | 0.9 | 0.16 | 0.0084 |
| 0.165 | -0.03 | 1.6 | 0.16 | 0.0230 |
| 0.170 | 0.04 | -3.4 | 0.09 | 0.0186 |
| 0.175 | 0.07 | 1.8 | 0.17 | 0.0084 |
| 0.180 | 0.00 | -2.1 | -0.06 | 0.0130 |
| 0.185 | -0.01 | -1.6 | 0.16 | 0.0161 |
| 0.190 | 0.01 | 0.2 | -0.14 | 0.0067 |
| 0.195 | -0.03 | -1.1 | 0.13 | 0.0158 |
| 0.200 | 0.06 | -0.9 | 0.12 | 0.0111 |
| 0.205 | -0.05 | 2.4 | 0.09 | 0.0050 |
| 0.210 | -0.03 | -0.5 | 0.09 | 0.0144 |
| 0.215 | 0.02 | 0.7 | 0.23 | 0.0052 |
| 0.220 | -0.01 | 0.7 | 0.04 | 0.0079 |
| 0.225 | -0.04 | 0.6 | 0.14 | 0.0229 |
| 0.230 | 0.03 | -1.7 | 0.09 | 0.0120 |
| 0.235 | 0.04 | 0.7 | -0.00 | 0.0172 |
| 0.240 | 0.06 | 0.5 | -0.01 | 0.0007 |
| 0.245 | -0.09 | -1.4 | 0.11 | 0.0078 |
| 0.250 | 0.08 | 0.1 | 0.14 | 0.0142 |
| 0.255 | -0.01 | 0.1 | 0.11 | 0.0146 |
| 0.260 | 0.07 | 1.4 | 0.04 | 0.0058 |
| 0.265 | 0.00 | 3.1 | 0.21 | -0.0024 |

… (4,347 more rows in the original file)

## EP40\_slew\_model/tune.py

[Open the file](output/EP40_slew_model/tune.py) · Python code, 5 KB

```
"""
Search for motion-table rows that stay inside PS-118 when the real frequency is off by +/- TUNE_BAND.
Run after a mass or hardware change:      python tune.py
If a ring-down on the real machine shows the first mode, say, 25 % low:      python tune.py --freq -25
Takes a minute or two.  Prints rows to paste into RECOMMENDED in params.py; it changes nothing by itself.
"""
import argparse
import itertools
import numpy as np
import params as P
import slew_model as S
import analysis as A


def search(P, cal, gearbox, wall, centre=1.0, log=print):
    Q = A.copy_params(P, ELEMENT_LENGTH=500.0, TABLE_STEP=10.0)
    cfg = dict(gearbox=gearbox, wall=wall)
    scales = np.array([1 - P.TUNE_BAND, 1 - P.TUNE_BAND / 2, 1.0, 1 + P.TUNE_BAND / 2, 1 + P.TUNE_BAND]) * centre
    booms = [A.production_boom(Q, cal, cfg, f) for f in scales]
    ang, _, ext = A.pattern(Q)
    N = S.motor_ratio(P, gearbox)
    grid = np.linspace(P.EXT_MIN, P.EXT_MAX, 12)
    loads = (grid, [booms[2].steady_load(x)[1] for x in grid])
    dt, front = 0.004, []
    for i in range(len(ang) - 1):
        D, last = abs(ang[i + 1] - ang[i]), i == len(ang) - 2
        te_ext = A.extension_motion(Q, np.zeros(1), ext[i], ext[i + 1])[1]
        T1 = 1e3 / booms[2].f1(ext[i + 1])
        seen, cases = set(), []
        for rpm, a, k1, k2 in itertools.product(P.TUNE_RPM, P.TUNE_ACC, P.TUNE_F1, P.TUNE_F2):
            if k2 > k1:
                continue
            F1, F2 = 10 * round(k1 * T1 / 10), 10 * round(k2 * T1 / 10)
            v, acc = rpm * np.pi / 30 / N, a * 2 * np.pi / N
            vp = min(v, np.sqrt(D * acc))
            if max(F1, F2) > 1000:                                  # AN-31 limit
                continue
            stop = max(te_ext, D / vp + vp / acc + (F1 + F2) / 1e3)
            key = (round(vp, 3), a, F1, F2)
            if key in seen or stop > te_ext + (4.0 if last else 1.0):
                continue
            seen.add(key); cases.append((rpm, a, F1, F2, v, acc, stop))
        c = np.array(cases)
        use = np.zeros(len(c))
        for block in np.array_split(np.arange(len(c)), max(1, len(c) // 700)):
            t = np.arange(0, c[block, 6].max() + 1.2, dt)
            s, _ = A.extension_motion(Q, t, ext[i], ext[i + 1])
            th = np.column_stack([S.slew_command(t, ang[i + 1] - ang[i], x[4], x[5], x[5], x[2], x[3])[0] for x in c[block]])
            for b in booms:
                r = b.simulate(t, th, s, cal["zeta0"], cal["zeta1"], P.DAMP_HIGHER_MODES)
                L = A.drive_loads(Q, gearbox, r, s, loads)
                sway = np.where(t[:, None] >= c[block, 6], np.abs(r["y"]), 0).max(0) / P.SWAY_LIMIT
                tq = np.maximum(np.abs(L["opp"][0]).max(0), np.abs(L["aid"][0]).max(0)) / P.GEARBOXES[gearbox]["T2B"]
                use[block] = np.maximum(use[block], np.maximum(0 if last else sway, tq))
        front.append((c, use))
        log(f"  move {i + 1}/{len(ang) - 1}: {len(c)} settings tried, best uses {use.min()*100:.0f} % of the limits")
    probes = P.PROBE_CYCLE * (len(ang) - 2)

    def pick(level):
        rows = []
        for c, u in front:
            ok = np.nonzero(u <= level)[0]
            if len(ok) == 0:
                return None
            # shortest first (to 0.02 s), then the one with most in hand
            rows.append(ok[np.lexsort((u[ok], np.round(c[ok, 6] / 0.02)))[0]])
        return rows
    best = None
    for level in np.arange(0.40, 1.0001, 0.01):
        j = pick(level)
        if j is None:
            continue
        total = probes + sum(front[i][0][k, 6] for i, k in enumerate(j))
        if total <= P.TUNE_TIME:
            best = (level, total, j); break
    if best is None:
        log("No set of rows meets the limits with that band and time."); return None
    level, total, j = best
    rows = [dict(rpm=int(front[i][0][k, 0]), acc=int(front[i][0][k, 1]), F1=int(front[i][0][k, 2]), F2=int(front[i][0][k, 3]))
            for i, k in enumerate(j)]
    log(f"Worst use of any limit inside the band: {level*100:.0f} %.  Pattern time {total:.1f} s")
    return rows, front


if __name__ == "__main__":
    cal = A.calibrate(P, A.identify_tests(P))
    R = P.RECOMMENDED
    ap = argparse.ArgumentParser(description="Search for motion-table rows")
    ap.add_argument("--freq", type=float, default=0.0, help="measured frequency against model, percent")
    ap.add_argument("--band", type=float, default=100 * P.TUNE_BAND, help="frequency error to tolerate, percent")
    ap.add_argument("--time", type=float, default=P.TUNE_TIME, help="pattern time to aim for, s")
    o = ap.parse_args()
    P.TUNE_BAND, P.TUNE_TIME = o.band / 100, o.time
    out = search(P, cal, R["gearbox"], R["wall"], centre=1 + o.freq / 100)
    if out:
        ang = A.pattern(P)[0]
        print('    "table": [')
        for i, r in enumerate(out[0]):
            print(f'        dict(rpm={r["rpm"]}, acc={r["acc"]}, F1={r["F1"]}, F2={r["F2"]}),   # {P.STOP_NAMES[i]}-{P.STOP_NAMES[i+1]}')
        print("    ],")
```

## EP40\_slew\_results.xlsx

[Open the file](output/EP40_slew_results.xlsx) · Excel workbook, 377 KB

**Sheet: Summary**

| EP-40 slew axis: results against PS-118 section 4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Written by run\_all.py from params.py and the four test files. Values are model output, not formulas: change params.py and run again. Units: kg, mm, N·m, s. |   |   |   |   |   |
|   | Concept 1 | Concept 2 | Concept 3 | Concept 4 | Recommended |
| Gearbox | PG-115-70 | CX-40-100 | PG-115-70 | PG-115-70 | PG-115-70 |
| Boom | 3/16 boom | 3/16 boom | 5/16 boom | 3/16 boom | 3/16 boom |
| Motion | trapezoid, no filter | trapezoid, no filter | trapezoid, no filter | F1 347 ms, all moves | rows and filters per move |
| 4.1 Reach (limit 2700 to 4900 mm) | 2700 to 4825 mm | 2700 to 4825 mm | 2700 to 4825 mm | 2700 to 4825 mm | 2700 to 4825 mm |
| 4.2 Pattern time (limit 75.0 s) | FAIL: 105.2 s | FAIL: 105.1 s | FAIL: 103.8 s | FAIL: 83.3 s | 72.9 s |
| 4.3 Sway at probe entry | waits 34.9 s in total | waits 34.8 s in total | waits 33.5 s in total | waits 12.5 s in total | waits 0.0 s in total |
| 4.4a Gearbox peak | FAIL: 1761 N·m of 640 | FAIL: 1666 N·m of 980 | FAIL: 1863 N·m of 640 | FAIL: 1144 N·m of 640 | 487 N·m of 640 |
| 4.4b Motor peak (limit 22.0 N·m) | FAIL: 27.3 N·m | 20.4 N·m | FAIL: 28.9 N·m | 18.0 N·m | 7.7 N·m |
| 4.4b Motor RMS (limit 6.8 N·m) | 4.6 N·m | 4.0 N·m | 5.3 N·m | 3.4 N·m | 2.5 N·m |
| Motor speed (limit 3000 rpm) | 2379 rpm | FAIL: 3398 rpm | 2379 rpm | 2379 rpm | 2350 rpm |
| 4.5 Temperature (limit -23 to 43 °C) | -25 to 50 °C | FAIL: -10 to 40 °C | -25 to 50 °C | -25 to 50 °C | -25 to 50 °C |
| 4.6 Position (limit 25 mm) | 10.6 mm | 8.8 mm | 9.5 mm | 10.6 mm | 10.6 mm |
| 4.7 Holding | drive enabled | drive enabled | drive enabled | drive enabled | drive enabled |
| Meets section 4 | FAIL | FAIL | FAIL | FAIL | PASS |
| Time lost waiting for sway, and worst sway at a hole |   |   |   |   |   |
|   | Concept 1 | Concept 2 | Concept 3 | Concept 4 | Recommended |
| Waiting in the pattern, s | 34.9048 | 34.8061 | 33.5108 | 12.541 | 0 |
| Worst sway after a stop, mm | 44.7587 | 55.1977 | 52.906 | 14.7355 | 2.8714 |
| First mode at hole 2, Hz | 1.7591 | 1.8757 | 1.847 | 1.7591 | 1.7591 |
| Motor peak, wind behind, N·m | 32.3261 | 24.1971 | 33.8826 | 20.0531 | 7.8889 |
| Gearbox peak, wind behind, N·m | 2090.04 | 1985.97 | 2192.46 | 1282.48 | 489.763 |
| Motor speed is not a PS-118 clause. It is the drive trip point in the parameter book. Wind-behind torques are for information (see the P7 sheets). |   |   |   |   |   |

**Sheet: Drive\_settings**

| Recommended motion table, HX drive (AN-31) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Type one row per move. Acceleration and deceleration are equal. Filter times latch at the start of a row, with the axis at commanded standstill, so each row must wait for the probe-clear input. |   |   |   |   |   |   |   |   |   |   |
| Row | Move | Target angle, deg | Target position, counts | Velocity, rpm | Acceleration, rev/s² | Deceleration, rev/s² | F1, ms | F2, ms | Velocity at slew, rad/s | Accel. at slew, rad/s² |
| 1 | Park-1 | 48.6085 | 64128511 | 2350 | 55 | 55 | 370 | 0 | 0.5433 | 0.763 |
| 2 | 1-2 | 58.8407 | 77627753 | 1000 | 15 | 15 | 570 | 0 | 0.2312 | 0.2081 |
| 3 | 2-3 | 78.1785 | 103139878 | 1300 | 25 | 25 | 480 | 0 | 0.3006 | 0.3468 |
| 4 | 3-4 | 90 | 118735812 | 1000 | 15 | 15 | 330 | 250 | 0.2312 | 0.2081 |
| 5 | 4-5 | 101.822 | 134331745 | 1000 | 15 | 15 | 570 | 390 | 0.2312 | 0.2081 |
| 6 | 5-6 | 121.159 | 159843871 | 1300 | 45 | 45 | 740 | 170 | 0.3006 | 0.6242 |
| 7 | 6-7 | 131.392 | 173343112 | 1000 | 20 | 20 | 480 | 330 | 0.2312 | 0.2774 |
| 8 | 7-Park | 0 | 0 | 2350 | 45 | 45 | 300 | 0 | 0.5433 | 0.6242 |
| Counts are from park = 0, CCW positive, 1,048,576 counts per motor rev, 452.94 motor revs per slew rev. Check direction sign and encoder scaling in the drive before the first move. |   |   |   |   |   |   |   |   |   |   |
| Velocity is an upper limit. The short moves do not reach it. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tests\_vs\_model**

| Model against TR-0426 runs T1 to T4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Four numbers were tuned to the tests: pad stiffness (T1), drive stiffness beyond the gearhead (T2), and two damping numbers (T1 to T3). Everything marked prediction was not used in tuning. |   |   |   |   |   |   |   |
| Run | Quantity | Unit | Test | Model | Difference | Difference, % | Used for tuning? |
| T1 | First slew mode | Hz | 2.8834 | 2.8832 | -0.0002 | 0 | pads fitted here |
| T1 | Flange sway, 1 s after release | mm | 39.5826 | 40.0828 | 0.5001 | 1.3 | damping fitted to T1-T3 |
| T1 | Flange sway, 5 s after release | mm | 12.1189 | 12.2775 | 0.1586 | 1.3 | damping fitted to T1-T3 |
| T1 | Flange sway, 10 s after release | mm | 4.2438 | 4.2886 | 0.0448 | 1.1 | damping fitted to T1-T3 |
| T1 | Second mode (buzz at release) | Hz | 17.6025 | 17.1103 | -0.4923 | -2.8 | prediction |
| T2 | First slew mode | Hz | 2.5835 | 2.5833 | -0.0002 | 0 | drive fitted here |
| T2 | Flange sway, 1 s after release | mm | 40.7193 | 41.1413 | 0.422 | 1 | damping fitted to T1-T3 |
| T2 | Flange sway, 5 s after release | mm | 13.8198 | 13.9566 | 0.1368 | 1 | damping fitted to T1-T3 |
| T2 | Flange sway, 10 s after release | mm | 5.1807 | 5.24 | 0.0592 | 1.1 | damping fitted to T1-T3 |
| T2 | Second mode (buzz at release) | Hz | 15.8936 | 14.9064 | -0.9871 | -6.2 | prediction |
| T3 | First slew mode | Hz | 5.2796 | 5.2582 | -0.0213 | -0.4 | prediction |
| T3 | Flange sway, 1 s after release | mm | 13.1424 | 13.3548 | 0.2124 | 1.6 | damping fitted to T1-T3 |
| T3 | Flange sway, 5 s after release | mm | 2.9295 | 2.9881 | 0.0586 | 2 | damping fitted to T1-T3 |
| T3 | Flange sway, 10 s after release | mm | 1.0347 | 1.0443 | 0.0095 | 0.9 | damping fitted to T1-T3 |
| T3 | Second mode (buzz at release) | Hz | 30.9814 | 27.7224 | -3.2591 | -10.5 | prediction |
| T4 | First slew mode | Hz | 3.3975 | 3.39 | -0.0075 | -0.2 | prediction |
| T4 | Flange sway, 1 s after stop | mm | 3.994 | 4.3911 | 0.3971 | 9.9 | prediction |
| T4 | Flange sway, 3 s after stop | mm | 2.5996 | 2.8403 | 0.2407 | 9.3 | prediction |
| T4 | Flange sway, 6 s after stop | mm | 1.4015 | 1.5263 | 0.1248 | 8.9 | prediction |
| T4 | Peak flange acceleration during the move | g | 0.4867 | 0.4923 | 0.0056 | 1.1 | prediction |
| T4 | Peak motor torque, accelerating | N·m | 5.1424 | 5.1319 | -0.0104 | -0.2 | prediction |
| T4 | Peak motor torque, braking | N·m | -3.7757 | -3.889 | -0.1134 | 3 | prediction |
| T4 | Motor travel for 40 deg | deg | 18117.6 | 18117.6 | 0.0022 | 0 | arithmetic |

**Sheet: Ringdown\_detail**

| Frequency and damping against sway, three-cycle windows |   |   |   |   |   |
|---|---|---|---|---|---|
| Test data only, as reduced from the CSV files. Frequency does not shift as the sway dies away, so lash is not showing. Damping falls as sway falls. |   |   |   |   |   |
| Run | Time, s | Sway at flange, mm | Frequency, Hz | Damping, % critical | ± one std. error |
| T1 | 1.1251 | 39.5826 | 2.8825 | 2.3271 | 0.0452 |
| T1 | 2.1654 | 26.7909 | 2.8824 | 1.8433 | 0.0164 |
| T1 | 3.2056 | 19.3854 | 2.883 | 1.5887 | 0.0177 |
| T1 | 4.2459 | 14.6401 | 2.884 | 1.3934 | 0.0224 |
| T1 | 5.2861 | 11.2802 | 2.8847 | 1.2844 | 0.0293 |
| T1 | 6.3264 | 8.8842 | 2.8845 | 1.1919 | 0.0373 |
| T1 | 7.3667 | 7.1217 | 2.8836 | 1.2028 | 0.0451 |
| T1 | 8.4069 | 5.7388 | 2.8878 | 1.0395 | 0.0541 |
| T1 | 9.4472 | 4.6862 | 2.8852 | 1.0807 | 0.0753 |
| T1 | 10.4874 | 3.8885 | 2.8826 | 0.9291 | 0.08 |
| T1 | 11.5277 | 3.1377 | 2.8858 | 1.2084 | 0.1049 |
| T1 | 12.5679 | 2.5975 | 2.8841 | 0.891 | 0.1308 |
| T1 | 13.6082 | 2.1872 | 2.8833 | 1.1498 | 0.1595 |
| T1 | 14.6484 | 1.8152 | 2.8869 | 0.9704 | 0.185 |
| T1 | 15.6887 | 1.5219 | 2.8764 | 0.7882 | 0.2003 |
| T1 | 16.7289 | 1.2278 | 2.8939 | 0.8348 | 0.2626 |
| T1 | 17.7692 | 1.0918 | 2.8723 | 0.8695 | 0.3083 |
| T2 | 1.1856 | 40.7193 | 2.5831 | 2.4028 | 0.0486 |
| T2 | 2.3469 | 27.4201 | 2.5834 | 1.8554 | 0.0161 |
| T2 | 3.5082 | 19.7936 | 2.5834 | 1.5792 | 0.0202 |
| T2 | 4.6695 | 14.8753 | 2.5843 | 1.3954 | 0.0254 |
| T2 | 5.8308 | 11.4853 | 2.5825 | 1.3651 | 0.0337 |
| T2 | 6.9921 | 9.0695 | 2.5831 | 1.2738 | 0.0435 |
| T2 | 8.1534 | 7.2826 | 2.584 | 1.1863 | 0.0505 |
| T2 | 9.3147 | 5.882 | 2.5819 | 1.1296 | 0.0675 |
| T2 | 10.476 | 4.7434 | 2.588 | 1.0323 | 0.0757 |
| T2 | 11.6373 | 3.8803 | 2.5841 | 1.2673 | 0.0952 |
| T2 | 12.7986 | 3.2196 | 2.5812 | 1.0356 | 0.118 |
| T2 | 13.9599 | 2.6681 | 2.5842 | 0.9396 | 0.14 |
| T2 | 15.1212 | 2.2046 | 2.5844 | 1.0783 | 0.1756 |
| T2 | 16.2825 | 1.8424 | 2.5818 | 0.5458 | 0.2105 |
| T2 | 17.4438 | 1.5749 | 2.5921 | 1.2495 | 0.2238 |
| T2 | 18.6051 | 1.3201 | 2.5864 | 0.7102 | 0.2929 |
| T2 | 19.7664 | 1.0878 | 2.5799 | 0.9405 | 0.3384 |
| T3 | 0.889 | 13.8088 | 5.2794 | 1.3801 | 0.0377 |
| T3 | 1.4571 | 10.7198 | 5.2798 | 1.2777 | 0.0174 |
| T3 | 2.0252 | 8.5016 | 5.2795 | 1.2267 | 0.0163 |
| T3 | 2.5932 | 6.8071 | 5.2794 | 1.097 | 0.0197 |
| T3 | 3.1613 | 5.5106 | 5.2799 | 1.0842 | 0.0245 |
| T3 | 3.7294 | 4.5075 | 5.2773 | 1.018 | 0.0276 |
| T3 | 4.2974 | 3.6855 | 5.2798 | 1.0815 | 0.0329 |
| T3 | 4.8655 | 3.0668 | 5.2824 | 0.9324 | 0.0445 |
| T3 | 5.4336 | 2.5273 | 5.2799 | 0.9997 | 0.0596 |
| T3 | 6.0016 | 2.0916 | 5.2833 | 0.9442 | 0.0667 |
| T3 | 6.5697 | 1.7475 | 5.283 | 1.0055 | 0.0815 |
| T3 | 7.1378 | 1.4516 | 5.2733 | 1.1552 | 0.0884 |
| T3 | 7.7058 | 1.2137 | 5.2777 | 1.0784 | 0.1139 |
| T3 | 8.2739 | 1.0347 | 5.2784 | 0.8056 | 0.1324 |
| T4 | 0.6456 | 4.3385 | 3.3963 | 1.0109 | 0.0625 |
| T4 | 1.5288 | 3.5301 | 3.3968 | 1.1845 | 0.0744 |
| T4 | 2.4121 | 2.9329 | 3.3969 | 1.1152 | 0.0899 |
| T4 | 3.2953 | 2.4467 | 3.4053 | 0.8247 | 0.1043 |
| T4 | 4.1785 | 2.0518 | 3.3939 | 1.0105 | 0.1281 |
| T4 | 5.0618 | 1.6965 | 3.3933 | 1.2434 | 0.1573 |
| T4 | 5.945 | 1.4173 | 3.4037 | 0.8803 | 0.1718 |
| T4 | 6.8282 | 1.1842 | 3.3887 | 0.9118 | 0.2395 |
| T4 | 7.7115 | 1.0138 | 3.4032 | 0.9754 | 0.2648 |

**Sheet: Mode\_vs\_extension**

| First slew mode against extension, Hz |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Production head 142.0 kg, drive holding, for each boom and drive. The last two columns are the mule with 48 kg plates, for comparison with the tests. |   |   |   |   |   |   |
| Extension, mm | PG-115-70, 3/16 boom | CX-40-100, 3/16 boom | PG-115-70, 5/16 boom | CX-40-100, 5/16 boom | Mule, drive holding | Mule, lock pin in |
| 2700 | 3.9964 | 4.5071 | 4.0505 | 4.6544 | 5.9784 | 7.4381 |
| 2800 | 3.8504 | 4.3358 | 3.9123 | 4.4904 | 5.7846 | 7.1872 |
| 2900 | 3.7078 | 4.1675 | 3.7777 | 4.3295 | 5.5923 | 6.9334 |
| 3000 | 3.5693 | 4.0033 | 3.647 | 4.1725 | 5.4023 | 6.6789 |
| 3100 | 3.4358 | 3.8448 | 3.5206 | 4.0203 | 5.2159 | 6.4268 |
| 3200 | 3.3073 | 3.6922 | 3.3988 | 3.8732 | 5.0338 | 6.1791 |
| 3300 | 3.1842 | 3.5461 | 3.2815 | 3.7316 | 4.8569 | 5.9374 |
| 3400 | 3.0664 | 3.4063 | 3.1688 | 3.5953 | 4.6854 | 5.7031 |
| 3500 | 2.9537 | 3.273 | 3.0606 | 3.4645 | 4.5196 | 5.4767 |
| 3600 | 2.8461 | 3.146 | 2.9566 | 3.3389 | 4.3599 | 5.2589 |
| 3700 | 2.7433 | 3.0248 | 2.8567 | 3.2183 | 4.2059 | 5.0497 |
| 3800 | 2.645 | 2.9092 | 2.7606 | 3.1025 | 4.0578 | 4.8491 |
| 3900 | 2.5509 | 2.7988 | 2.668 | 2.9909 | 3.9151 | 4.6566 |
| 4000 | 2.4606 | 2.6931 | 2.5785 | 2.8831 | 3.7776 | 4.4718 |
| 4100 | 2.3737 | 2.5915 | 2.4917 | 2.7787 | 3.6447 | 4.2939 |
| 4200 | 2.2895 | 2.4934 | 2.407 | 2.6767 | 3.5159 | 4.122 |
| 4300 | 2.2075 | 2.398 | 2.3237 | 2.5764 | 3.3903 | 3.9549 |
| 4400 | 2.1269 | 2.3041 | 2.2409 | 2.4765 | 3.2668 | 3.7908 |
| 4500 | 2.0465 | 2.2105 | 2.1572 | 2.3754 | 3.1438 | 3.6276 |
| 4600 | 1.9646 | 2.1151 | 2.0707 | 2.2707 | 3.0191 | 3.462 |
| 4700 | 1.8786 | 2.015 | 1.9783 | 2.1586 | 2.8889 | 3.2889 |
| 4800 | 1.7846 | 1.9054 | 1.8752 | 2.0334 | 2.7474 | 3.1007 |
| 4900 | 1.675 | 1.7779 | 1.753 | 1.8855 | 2.5835 | 2.8834 |
| At the holes of P7 |   |   |   |   |   |   |
| Stop | PG-115-70, 3/16 boom | CX-40-100, 3/16 boom | PG-115-70, 5/16 boom | CX-40-100, 5/16 boom | Extension, mm | Period, PG and 3/16, ms |
| Park | 3.9964 | 4.5071 | 4.0505 | 4.6544 | 2700 | 250.224 |
| 1 | 2.7112 | 2.9869 | 2.8253 | 3.1805 | 3732.24 | 368.846 |
| 2 | 1.7591 | 1.8757 | 1.847 | 1.9992 | 4824.94 | 568.474 |
| 3 | 2.2952 | 2.5 | 2.4127 | 2.6836 | 4193.18 | 435.701 |
| 4 | 3.923 | 4.4211 | 3.981 | 4.572 | 2750 | 254.906 |
| 5 | 2.2952 | 2.5 | 2.4127 | 2.6836 | 4193.18 | 435.701 |
| 6 | 1.7591 | 1.8757 | 1.847 | 1.9992 | 4824.94 | 568.474 |
| 7 | 2.7112 | 2.9869 | 2.8253 | 3.1805 | 3732.24 | 368.846 |
| Where the sway comes from at hole 2, % of first-mode strain energy |   |   |   |   |   |   |
| Part | Concept 1 | Concept 2 | Concept 3 |   |   |   |
| Column twist | 18.349 | 20.7594 | 22.3294 |   |   |   |
| Gearhead | 16.0963 | 4.5527 | 19.588 |   |   |   |
| Pinion shaft, mesh, bracket | 3.1775 | 3.5949 | 3.8668 |   |   |   |
| Boom tubes | 43.4898 | 49.5306 | 32.5527 |   |   |   |
| Wear pads | 18.8874 | 21.5624 | 21.663 |   |   |   |

(1 chart on this sheet)

**Sheet: P7\_Concept\_1**

| Pattern P7, Concept 1: Mule as built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-115-70, 3/16 boom. Slew: 0.55 rad/s, 0.90 rad/s², F1 0 ms, F2 0 ms, every move. Extension 600 mm/s, 1000 mm/s² (frozen). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor demand passes 22 N·m. The real drive would clamp the current and can trip on following error (AN-31 section 5). The table assumes it does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move by move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move | Slew angle, deg | Extension reading, mm | Motor speed, rpm | Slew stop, s | Ext. stop, s | Commanded stop, s | Mode at stop, Hz | Peak sway after stop, mm | Wait for ±6 mm, s | Move total, s | Clock at down-feed, s | Steady offset, mm | Gearbox peak, N·m (4.4a) | Gearbox peak, wind behind, N·m | Motor peak, N·m (4.4b) |
| Park-1 | 48.6085 | 2700 to 3732 | 2378.9 | 2.1536 | 2.3204 | 2.3204 | 2.7112 | 16.8334 | 4.9516 | 7.272 | 7.272 | 3.5234 | 772.431 | 1014.04 | 12.3016 |
| 1-2 | 10.2322 | 3732 to 4825 | 1734.04 | 0.8909 | 2.4212 | 2.4212 | 1.7591 | 8.1582 | 2.4448 | 4.866 | 19.138 | 8.9752 | 1014.29 | 1279.5 | 15.9772 |
| 2-3 | 19.3378 | 4825 to 4193 | 2378.9 | 1.2248 | 1.6529 | 1.6529 | 2.2952 | 27.44 | 7.9511 | 9.604 | 35.742 | 5.1033 | 1499.37 | 1585.51 | 23.3494 |
| 3-4 | 11.8215 | 4193 to 2750 | 1863.84 | 0.9576 | 3.0053 | 3.0053 | 3.923 | 6.8635 | 0.5007 | 3.506 | 46.248 | 1.4932 | 1157.78 | 1271.05 | 18.158 |
| 4-5 | 11.8215 | 2750 to 4193 | 1863.84 | 0.9576 | 3.0053 | 3.0053 | 2.2952 | 7.5176 | 1.4407 | 4.446 | 57.694 | 5.1033 | 580.071 | 715.5 | 9.3782 |
| 5-6 | 19.3378 | 4193 to 4825 | 2378.9 | 1.2248 | 1.6529 | 1.6529 | 1.7591 | 44.7587 | 12.4971 | 14.15 | 78.844 | 8.9752 | 1599.94 | 1922.35 | 24.8778 |
| 6-7 | 10.2322 | 4825 to 3732 | 1734.04 | 0.8909 | 2.4212 | 2.4212 | 2.7112 | 17.8818 | 5.1188 | 7.54 | 93.384 | 3.5234 | 1760.78 | 2090.04 | 27.3222 |
| 7-Park | -131.392 | 3732 to 2700 | 2378.9 | 4.7806 | 2.3204 | 4.7806 | 3.9964 | 3.3558 | - | 4.7806 | 105.165 | 1.4265 | 941.967 | 790.533 | 14.8782 |
| Pattern |   |   | 2378.9 |   |   | 21.2598 |   | 44.7587 | 34.9048 | 56.1646 | 105.165 | 8.9752 | 1760.78 | 2090.04 | 27.3222 |
| Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-118 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   |   | Model |   |   | Limit |   |   | Result |   |   |   |   |   |   |
| 4.1 Reach |   |   | 2700 to 4825 mm |   |   | 2700 to 4900 mm |   |   | PASS |   |   |   |   |   |   |
| 4.2 Pattern time |   |   | 105.2 s |   |   | 75.0 s |   |   | FAIL |   |   |   |   |   |   |
| 4.3 Sway at probe entry |   |   | waits 34.9 s in total |   |   | inside ±6 mm first |   |   | PASS |   |   |   |   |   |   |
| 4.4a Gearbox peak |   |   | 1761 N·m |   |   | 640 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor peak |   |   | 27.3 N·m |   |   | 22.0 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor RMS |   |   | 4.6 N·m |   |   | 6.8 N·m |   |   | PASS |   |   |   |   |   |   |
| Motor speed |   |   | 2379 rpm |   |   | 3000 rpm |   |   | PASS |   |   |   |   |   |   |
| 4.5 Temperature |   |   | -25 to 50 °C |   |   | -23 to 43 °C |   |   | PASS |   |   |   |   |   |   |
| 4.6 Position |   |   | 10.6 mm |   |   | 25 mm |   |   | PASS |   |   |   |   |   |   |
| 4.7 Holding |   |   | drive enabled |   |   | drive enabled |   |   | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: P7\_Concept\_2**

| Pattern P7, Concept 2: Stiff drive |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CX-40-100, 3/16 boom. Slew: 0.55 rad/s, 0.90 rad/s², F1 0 ms, F2 0 ms, every move. Extension 600 mm/s, 1000 mm/s² (frozen). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This concept cannot run as written: 0.55 rad/s needs 3398 rpm and the drive trips above 3000 rpm. The table shows what would happen if it did not trip. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move by move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move | Slew angle, deg | Extension reading, mm | Motor speed, rpm | Slew stop, s | Ext. stop, s | Commanded stop, s | Mode at stop, Hz | Peak sway after stop, mm | Wait for ±6 mm, s | Move total, s | Clock at down-feed, s | Steady offset, mm | Gearbox peak, N·m (4.4a) | Gearbox peak, wind behind, N·m | Motor peak, N·m (4.4b) |
| Park-1 | 48.6085 | 2700 to 3732 | 3398.43 | 2.1536 | 2.3204 | 2.3204 | 2.9869 | 8.7947 | 1.8356 | 4.156 | 4.156 | 2.8813 | 589.725 | 647.92 | 7.7707 |
| 1-2 | 10.2322 | 3732 to 4825 | 2477.19 | 0.8909 | 2.4212 | 2.4212 | 1.8757 | 18.6819 | 7.6968 | 10.118 | 21.274 | 7.7944 | 1217.52 | 1481.03 | 15.1566 |
| 2-3 | 19.3378 | 4825 to 4193 | 3398.43 | 1.2248 | 1.6529 | 1.6529 | 2.5 | 37.524 | 8.2491 | 9.902 | 38.176 | 4.2592 | 1577.82 | 1893.8 | 19.3953 |
| 3-4 | 11.8215 | 4193 to 2750 | 2662.63 | 0.9576 | 3.0053 | 3.0053 | 4.4211 | 10.2957 | 1.6067 | 4.612 | 49.788 | 1.1729 | 1293.09 | 1558.43 | 16.0456 |
| 4-5 | 11.8215 | 2750 to 4193 | 2662.63 | 0.9576 | 3.0053 | 3.0053 | 2.5 | 3.4536 | 0 | 3.0053 | 59.7933 | 4.2592 | 573.29 | 653.419 | 7.5773 |
| 5-6 | 19.3378 | 4193 to 4825 | 3398.43 | 1.2248 | 1.6529 | 1.6529 | 1.8757 | 55.1977 | 12.4431 | 14.096 | 80.8893 | 7.7944 | 1665.91 | 1985.97 | 20.4317 |
| 6-7 | 10.2322 | 4825 to 3732 | 2477.19 | 0.8909 | 2.4212 | 2.4212 | 2.9869 | 11.4079 | 2.9748 | 5.396 | 93.2853 | 2.8813 | 1564.51 | 1895.01 | 19.2388 |
| 7-Park | -131.392 | 3732 to 2700 | 3398.43 | 4.7806 | 2.3204 | 4.7806 | 4.5071 | 2.9534 | - | 4.7806 | 105.066 | 1.1189 | 944.573 | 701.115 | 11.9454 |
| Pattern |   |   | 3398.43 |   |   | 21.2598 |   | 55.1977 | 34.8061 | 56.0659 | 105.066 | 7.7944 | 1665.91 | 1985.97 | 20.4317 |
| Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-118 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   |   | Model |   |   | Limit |   |   | Result |   |   |   |   |   |   |
| 4.1 Reach |   |   | 2700 to 4825 mm |   |   | 2700 to 4900 mm |   |   | PASS |   |   |   |   |   |   |
| 4.2 Pattern time |   |   | 105.1 s |   |   | 75.0 s |   |   | FAIL |   |   |   |   |   |   |
| 4.3 Sway at probe entry |   |   | waits 34.8 s in total |   |   | inside ±6 mm first |   |   | PASS |   |   |   |   |   |   |
| 4.4a Gearbox peak |   |   | 1666 N·m |   |   | 980 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor peak |   |   | 20.4 N·m |   |   | 22.0 N·m |   |   | PASS |   |   |   |   |   |   |
| 4.4b Motor RMS |   |   | 4.0 N·m |   |   | 6.8 N·m |   |   | PASS |   |   |   |   |   |   |
| Motor speed |   |   | 3398 rpm |   |   | 3000 rpm |   |   | FAIL |   |   |   |   |   |   |
| 4.5 Temperature |   |   | -10 to 40 °C |   |   | -23 to 43 °C |   |   | FAIL |   |   |   |   |   |   |
| 4.6 Position |   |   | 8.8 mm |   |   | 25 mm |   |   | PASS |   |   |   |   |   |   |
| 4.7 Holding |   |   | drive enabled |   |   | drive enabled |   |   | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: P7\_Concept\_3**

| Pattern P7, Concept 3: Stiff boom |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-115-70, 5/16 boom. Slew: 0.55 rad/s, 0.90 rad/s², F1 0 ms, F2 0 ms, every move. Extension 600 mm/s, 1000 mm/s² (frozen). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor demand passes 22 N·m. The real drive would clamp the current and can trip on following error (AN-31 section 5). The table assumes it does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move by move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move | Slew angle, deg | Extension reading, mm | Motor speed, rpm | Slew stop, s | Ext. stop, s | Commanded stop, s | Mode at stop, Hz | Peak sway after stop, mm | Wait for ±6 mm, s | Move total, s | Clock at down-feed, s | Steady offset, mm | Gearbox peak, N·m (4.4a) | Gearbox peak, wind behind, N·m | Motor peak, N·m (4.4b) |
| Park-1 | 48.6085 | 2700 to 3732 | 2378.9 | 2.1536 | 2.3204 | 2.3204 | 2.8253 | 8.3563 | 1.7156 | 4.036 | 4.036 | 3.0964 | 813.421 | 1061.09 | 12.9246 |
| 1-2 | 10.2322 | 3732 to 4825 | 1734.04 | 0.8909 | 2.4212 | 2.4212 | 1.847 | 13.9299 | 5.9888 | 8.41 | 19.446 | 7.7939 | 1236.93 | 1508.95 | 19.3609 |
| 2-3 | 19.3378 | 4825 to 4193 | 2378.9 | 1.2248 | 1.6529 | 1.6529 | 2.4127 | 34.9447 | 8.3591 | 10.012 | 36.458 | 4.4175 | 1655.22 | 1971.47 | 25.7179 |
| 3-4 | 11.8215 | 4193 to 2750 | 1863.84 | 0.9576 | 3.0053 | 3.0053 | 3.981 | 9.1448 | 1.4467 | 4.452 | 47.91 | 1.3661 | 1288.18 | 1560.57 | 20.1398 |
| 4-5 | 11.8215 | 2750 to 4193 | 1863.84 | 0.9576 | 3.0053 | 3.0053 | 2.4127 | 6.0939 | 0.0287 | 3.034 | 57.944 | 4.4175 | 630.918 | 752.673 | 10.151 |
| 5-6 | 19.3378 | 4193 to 4825 | 2378.9 | 1.2248 | 1.6529 | 1.6529 | 1.847 | 52.906 | 12.3951 | 14.048 | 78.992 | 7.7939 | 1863.34 | 2192.46 | 28.8808 |
| 6-7 | 10.2322 | 4825 to 3732 | 1734.04 | 0.8909 | 2.4212 | 2.4212 | 2.8253 | 13.0078 | 3.5768 | 5.998 | 91.99 | 3.0964 | 1795.71 | 2134.82 | 27.853 |
| 7-Park | -131.392 | 3732 to 2700 | 2378.9 | 4.7806 | 2.3204 | 4.7806 | 4.0505 | 8.3935 | - | 4.7806 | 103.771 | 1.3071 | 1027.63 | 777.439 | 16.18 |
| Pattern |   |   | 2378.9 |   |   | 21.2598 |   | 52.906 | 33.5108 | 54.7706 | 103.771 | 7.7939 | 1863.34 | 2192.46 | 28.8808 |
| Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-118 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   |   | Model |   |   | Limit |   |   | Result |   |   |   |   |   |   |
| 4.1 Reach |   |   | 2700 to 4825 mm |   |   | 2700 to 4900 mm |   |   | PASS |   |   |   |   |   |   |
| 4.2 Pattern time |   |   | 103.8 s |   |   | 75.0 s |   |   | FAIL |   |   |   |   |   |   |
| 4.3 Sway at probe entry |   |   | waits 33.5 s in total |   |   | inside ±6 mm first |   |   | PASS |   |   |   |   |   |   |
| 4.4a Gearbox peak |   |   | 1863 N·m |   |   | 640 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor peak |   |   | 28.9 N·m |   |   | 22.0 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor RMS |   |   | 5.3 N·m |   |   | 6.8 N·m |   |   | PASS |   |   |   |   |   |   |
| Motor speed |   |   | 2379 rpm |   |   | 3000 rpm |   |   | PASS |   |   |   |   |   |   |
| 4.5 Temperature |   |   | -25 to 50 °C |   |   | -23 to 43 °C |   |   | PASS |   |   |   |   |   |   |
| 4.6 Position |   |   | 9.5 mm |   |   | 25 mm |   |   | PASS |   |   |   |   |   |   |
| 4.7 Holding |   |   | drive enabled |   |   | drive enabled |   |   | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: P7\_Concept\_4**

| Pattern P7, Concept 4: Filtered motion |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-115-70, 3/16 boom. Slew: 0.55 rad/s, 0.90 rad/s², F1 347 ms, F2 0 ms, every move. Extension 600 mm/s, 1000 mm/s² (frozen). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move by move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move | Slew angle, deg | Extension reading, mm | Motor speed, rpm | Slew stop, s | Ext. stop, s | Commanded stop, s | Mode at stop, Hz | Peak sway after stop, mm | Wait for ±6 mm, s | Move total, s | Clock at down-feed, s | Steady offset, mm | Gearbox peak, N·m (4.4a) | Gearbox peak, wind behind, N·m | Motor peak, N·m (4.4b) |
| Park-1 | 48.6085 | 2700 to 3732 | 2378.9 | 2.5006 | 2.3204 | 2.5006 | 2.7112 | 1.4964 | 0 | 2.5006 | 2.5006 | 3.5234 | 440.953 | 552.235 | 7.1675 |
| 1-2 | 10.2322 | 3732 to 4825 | 1734.04 | 1.2379 | 2.4212 | 2.4212 | 1.7591 | 0.7339 | 0 | 2.4212 | 11.9218 | 8.9752 | 612.965 | 697.197 | 9.8781 |
| 2-3 | 19.3378 | 4825 to 4193 | 2378.9 | 1.5718 | 1.6529 | 1.6529 | 2.2952 | 11.1138 | 3.5751 | 5.228 | 24.1498 | 5.1033 | 1144.43 | 1064.08 | 17.9552 |
| 3-4 | 11.8215 | 4193 to 2750 | 1863.84 | 1.3046 | 3.0053 | 3.0053 | 3.923 | 1.0708 | 0 | 3.0053 | 34.1551 | 1.4932 | 760.913 | 666.23 | 12.1266 |
| 4-5 | 11.8215 | 2750 to 4193 | 1863.84 | 1.3046 | 3.0053 | 3.0053 | 2.2952 | 2.1306 | 0 | 3.0053 | 44.1604 | 5.1033 | 415.74 | 443.56 | 6.8808 |
| 5-6 | 19.3378 | 4193 to 4825 | 2378.9 | 1.5718 | 1.6529 | 1.6529 | 1.7591 | 14.7355 | 6.7111 | 8.364 | 59.5244 | 8.9752 | 830.08 | 1148.01 | 13.1778 |
| 6-7 | 10.2322 | 4825 to 3732 | 1734.04 | 1.2379 | 2.4212 | 2.4212 | 2.7112 | 9.4101 | 2.2548 | 4.676 | 71.2004 | 3.5234 | 1144.43 | 1282.48 | 17.9552 |
| 7-Park | -131.392 | 3732 to 2700 | 2378.9 | 5.1276 | 2.3204 | 5.1276 | 3.9964 | 1.4128 | - | 5.1276 | 83.328 | 1.4265 | 552.637 | 330.091 | 8.9402 |
| Pattern |   |   | 2378.9 |   |   | 21.787 |   | 14.7355 | 12.541 | 34.328 | 83.328 | 8.9752 | 1144.43 | 1282.48 | 17.9552 |
| Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-118 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   |   | Model |   |   | Limit |   |   | Result |   |   |   |   |   |   |
| 4.1 Reach |   |   | 2700 to 4825 mm |   |   | 2700 to 4900 mm |   |   | PASS |   |   |   |   |   |   |
| 4.2 Pattern time |   |   | 83.3 s |   |   | 75.0 s |   |   | FAIL |   |   |   |   |   |   |
| 4.3 Sway at probe entry |   |   | waits 12.5 s in total |   |   | inside ±6 mm first |   |   | PASS |   |   |   |   |   |   |
| 4.4a Gearbox peak |   |   | 1144 N·m |   |   | 640 N·m |   |   | FAIL |   |   |   |   |   |   |
| 4.4b Motor peak |   |   | 18.0 N·m |   |   | 22.0 N·m |   |   | PASS |   |   |   |   |   |   |
| 4.4b Motor RMS |   |   | 3.4 N·m |   |   | 6.8 N·m |   |   | PASS |   |   |   |   |   |   |
| Motor speed |   |   | 2379 rpm |   |   | 3000 rpm |   |   | PASS |   |   |   |   |   |   |
| 4.5 Temperature |   |   | -25 to 50 °C |   |   | -23 to 43 °C |   |   | PASS |   |   |   |   |   |   |
| 4.6 Position |   |   | 10.6 mm |   |   | 25 mm |   |   | PASS |   |   |   |   |   |   |
| 4.7 Holding |   |   | drive enabled |   |   | drive enabled |   |   | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: P7\_Recommended**

| Pattern P7, Recommended: Mule hardware, filters set per move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PG-115-70, 3/16 boom. Slew: One motion-table row per move, see Drive\_settings. Extension 600 mm/s, 1000 mm/s² (frozen). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move by move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move | Slew angle, deg | Extension reading, mm | Motor speed, rpm | Slew stop, s | Ext. stop, s | Commanded stop, s | Mode at stop, Hz | Peak sway after stop, mm | Wait for ±6 mm, s | Move total, s | Clock at down-feed, s | Steady offset, mm | Gearbox peak, N·m (4.4a) | Gearbox peak, wind behind, N·m | Motor peak, N·m (4.4b) |
| Park-1 | 48.6085 | 2700 to 3732 | 2350 | 2.6436 | 2.3204 | 2.6436 | 2.7112 | 1.023 | 0 | 2.6436 | 2.6436 | 3.5234 | 412.343 | 487.708 | 6.7429 |
| 1-2 | 10.2322 | 3732 to 4825 | 833.78 | 2.4228 | 2.4212 | 2.4228 | 1.7591 | 2.3266 | 0 | 2.4228 | 12.0664 | 8.9752 | 296.057 | 314.692 | 4.5885 |
| 2-3 | 19.3378 | 4825 to 4193 | 1300 | 2.4696 | 1.6529 | 2.4696 | 2.2952 | 1.9617 | 0 | 2.4696 | 21.536 | 5.1033 | 468.839 | 380.39 | 7.3384 |
| 3-4 | 11.8215 | 4193 to 2750 | 896.195 | 2.5715 | 3.0053 | 3.0053 | 3.923 | 0.4102 | 0 | 3.0053 | 31.5413 | 1.4932 | 278.537 | 222.206 | 4.3568 |
| 4-5 | 11.8215 | 2750 to 4193 | 896.195 | 2.9515 | 3.0053 | 3.0053 | 2.2952 | 0.1161 | 0 | 3.0053 | 41.5466 | 5.1033 | 202.348 | 201.721 | 3.1974 |
| 5-6 | 19.3378 | 4193 to 4825 | 1300 | 2.5144 | 1.6529 | 2.5144 | 1.7591 | 2.8714 | 0 | 2.5144 | 51.061 | 8.9752 | 487.272 | 489.763 | 7.6525 |
| 6-7 | 10.2322 | 4825 to 3732 | 962.766 | 2.4146 | 2.4212 | 2.4212 | 2.7112 | 0.8494 | 0 | 2.4212 | 60.4822 | 3.5234 | 373.251 | 302.309 | 5.827 |
| 7-Park | -131.392 | 3732 to 2700 | 2350 | 5.3911 | 2.3204 | 5.3911 | 3.9964 | 0.2419 | - | 5.3911 | 72.8733 | 1.4265 | 468.142 | 239.822 | 7.5048 |
| Pattern |   |   | 2350 |   |   | 23.8733 |   | 2.8714 | 0 | 23.8733 | 72.8733 | 8.9752 | 487.272 | 489.763 | 7.6525 |
| Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PS-118 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clause |   |   | Model |   |   | Limit |   |   | Result |   |   |   |   |   |   |
| 4.1 Reach |   |   | 2700 to 4825 mm |   |   | 2700 to 4900 mm |   |   | PASS |   |   |   |   |   |   |
| 4.2 Pattern time |   |   | 72.9 s |   |   | 75.0 s |   |   | PASS |   |   |   |   |   |   |
| 4.3 Sway at probe entry |   |   | waits 0.0 s in total |   |   | inside ±6 mm first |   |   | PASS |   |   |   |   |   |   |
| 4.4a Gearbox peak |   |   | 487 N·m |   |   | 640 N·m |   |   | PASS |   |   |   |   |   |   |
| 4.4b Motor peak |   |   | 7.7 N·m |   |   | 22.0 N·m |   |   | PASS |   |   |   |   |   |   |
| 4.4b Motor RMS |   |   | 2.5 N·m |   |   | 6.8 N·m |   |   | PASS |   |   |   |   |   |   |
| Motor speed |   |   | 2350 rpm |   |   | 3000 rpm |   |   | PASS |   |   |   |   |   |   |
| 4.5 Temperature |   |   | -25 to 50 °C |   |   | -23 to 43 °C |   |   | PASS |   |   |   |   |   |   |
| 4.6 Position |   |   | 10.6 mm |   |   | 25 mm |   |   | PASS |   |   |   |   |   |   |
| 4.7 Holding |   |   | drive enabled |   |   | drive enabled |   |   | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sensitivity**

| How far off can the model be? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The recommended motion table is held fixed unless the line says otherwise. Torques are the worse of wind opposing and wind behind; PASS or FAIL uses the PS-118 4.4 reading (wind opposing). |   |   |   |   |   |   |   |
| Real frequency different from the model at every reach |   |   |   |   |   |   |   |
| Case | Pattern time, s | Waiting, s | Worst sway at a hole, mm | Gearbox peak, N·m | Motor peak, N·m | PS-118 | Fails on |
| -40 % | 97.7476 | 24.8742 | 24.5445 | 593.475 | 9.2718 | FAIL | 4.2 Pattern time, 4.6 Position |
| -35 % | 97.4909 | 24.6175 | 17.1361 | 590.629 | 9.23 | FAIL | 4.2 Pattern time |
| -30 % | 85.6553 | 12.782 | 15.0707 | 572.022 | 8.9472 | FAIL | 4.2 Pattern time |
| -25 % | 79.3641 | 6.4908 | 9.5181 | 544.19 | 8.5933 | FAIL | 4.2 Pattern time |
| -20 % | 72.8733 | 0 | 5.9706 | 525.708 | 8.3797 | PASS |   |
| -15 % | 72.8733 | 0 | 4.704 | 511.194 | 8.1591 | PASS |   |
| -10 % | 72.8733 | 0 | 3.9225 | 509.574 | 7.9982 | PASS |   |
| -5 % | 72.8733 | 0 | 3.5114 | 503.817 | 8.0667 | PASS |   |
| Model as is | 72.8733 | 0 | 2.8714 | 489.763 | 7.8889 | PASS |   |
| +5 % | 72.8733 | 0 | 2.0507 | 499.988 | 8.0755 | PASS |   |
| +10 % | 72.8733 | 0 | 1.4239 | 494.688 | 7.9949 | PASS |   |
| +15 % | 72.8733 | 0 | 1.9702 | 503.117 | 8.0787 | PASS |   |
| +20 % | 72.8733 | 0 | 2.46 | 525.815 | 8.4201 | PASS |   |
| +25 % | 72.8733 | 0 | 2.096 | 512.712 | 8.248 | PASS |   |
| +30 % | 72.8733 | 0 | 1.7491 | 498.403 | 7.9059 | PASS |   |
| +40 % | 72.8733 | 0 | 2.0878 | 514.852 | 8.2395 | PASS |   |
| Lowest frequency that still passes: -22.2 %. |   |   |   |   |   |   |   |
| One cause at a time |   |   |   |   |   |   |   |
| Case | Pattern time, s | Waiting, s | Worst sway at a hole, mm | Gearbox peak, N·m | Motor peak, N·m | PS-118 | Fails on |
| As recommended | 72.8733 | 0 | 2.8714 | 489.763 | 7.8889 | PASS |   |
| Sway left from the last hole carried into the next move | 72.8733 | 0 | 2.9026 | 489.764 | 7.8889 | PASS |   |
| Damping halved, none of the extra damping at large sway | 72.8733 | 0 | 3.0328 | 496.32 | 8.0197 | PASS |   |
| Pads half as stiff (hot day) | 72.8733 | 0 | 4.1224 | 511.905 | 8.0333 | PASS |   |
| Pads twice as stiff (cold day) | 72.8733 | 0 | 1.9927 | 491.117 | 7.9407 | PASS |   |
| Column 20 % softer in twist, pads and drive refitted to T1 and T2 | 72.8733 | 0 | 2.8626 | 491.967 | 7.9205 | PASS |   |
| Gearhead 15 % softer (Marlow, below half of T2N), drive refitted to T2 | 72.8733 | 0 | 2.8714 | 489.763 | 7.8889 | PASS |   |
| Slew friction 5 times the shop value | 72.8733 | 0 | 2.8714 | 545.836 | 8.5425 | PASS |   |
| Head 15 kg heavier (157 kg) | 72.8733 | 0 | 3.4525 | 532.225 | 8.5052 | PASS |   |
| Head 30 kg heavier (172 kg) | 72.8733 | 0 | 3.5888 | 577.228 | 9.1792 | PASS |   |
| Head 45 kg heavier (187 kg) | 72.8733 | 0 | 4.1785 | 602.409 | 9.5432 | PASS |   |
| All against us: pads half as stiff, head 15 kg heavier, damping halved, friction 3 times, sway carried over | 72.8733 | 0 | 3.8165 | 586.106 | 9.2976 | PASS |   |
| Frequency -30 %, same gearbox and boom, motion table searched again | 73.0458 | 0 | 3.4331 | 502.733 | 8.0449 | PASS |   |
| Other hardware, and concepts with their obvious fault corrected |   |   |   |   |   |   |   |
| Case | Pattern time, s | Waiting, s | Worst sway at a hole, mm | Gearbox peak, N·m | Motor peak, N·m | PS-118 | Fails on |
| CX-40-100 with the recommended motion | 72.8733 | 0 | 1.7282 | 492.944 | 6.5053 | FAIL | Motor speed, 4.5 Temperature |
| 5/16 boom with the recommended motion | 72.8733 | 0 | 2.0622 | 547.017 | 8.7902 | PASS |   |
| Concept 2 slowed to 0.486 rad/s so the motor stays at 3000 rpm | 104.488 | 33.7461 | 43.3951 | 1895.01 | 23.1269 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.5 Temperature |
| Concept 4 with F1 = 568 ms (production period at hole 2) | 75.0391 | 3.5305 | 7.8272 | 889.085 | 13.9287 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak |
| The four concepts as written, with the frequency 15 % off either way |   |   |   |   |   |   |   |
| Case | Pattern time, s | Waiting, s | Worst sway at a hole, mm | Gearbox peak, N·m | Motor peak, N·m | PS-118 | Fails on |
| Concept 1, -15 % | 111.877 | 41.6168 | 43.6011 | 2421.78 | 37.3677 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak |
| Concept 1, +15 % | 101.276 | 31.0165 | 55.3079 | 2220.5 | 34.3088 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak |
| Concept 2, -15 % | 107.661 | 37.4013 | 31.1623 | 2330.55 | 28.251 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak, Motor speed, 4.5 Temperature |
| Concept 2, +15 % | 98.9579 | 28.6981 | 45.4756 | 2475.37 | 29.9548 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak, Motor speed, 4.5 Temperature |
| Concept 3, -15 % | 108.954 | 38.6941 | 34.0557 | 2568.75 | 39.6013 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak |
| Concept 3, +15 % | 99.8263 | 29.5665 | 50.436 | 2657.24 | 40.9462 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak, 4.4b Motor peak |
| Concept 4, -15 % | 89.5648 | 18.7778 | 26.1658 | 1663.86 | 25.8491 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak |
| Concept 4, +15 % | 80.7711 | 9.9841 | 15.9484 | 1177.54 | 18.4583 | FAIL | 4.2 Pattern time, 4.4a Gearbox peak |

**Sheet: Model\_basis**

| Fitted values, assumptions and self-checks |   |   |   |
|---|---|---|---|
| Stiffness at the slew axis and fitted values |   |   |   |
| Item | Value | Unit | Source |
| Column twist | 3,030,296.17 | N·m/rad | Pipe section and height from PB-01 and GA-01 |
| PG-115-70 gearhead | 3,454,400.22 | N·m/rad | 24 N·m/arcmin, Marlow 4107-EN, times ratio squared |
| CX-40-100 gearhead | 13,817,600.86 | N·m/rad | 96 N·m/arcmin, Marlow 4107-EN, times ratio squared |
| Pinion shaft, mesh and bracket | 17,498,755.62 | N·m/rad | Fitted to T2. Poorly defined on its own; the gearhead plus this value is well defined |
| Drive as measured (the two above in series) | 2,884,897.42 | N·m/rad | T2 |
| Pads, sideways, per set | 5061.07 | N/mm | Fitted to T1. Checked on T3 |

… (the rest is in the original file)
