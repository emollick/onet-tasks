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
                     (name, "Peak motor torque, accelerating", "N.m", mc[k].max(), mm[k].max(), "prediction"),
                     (name, "Peak motor torque, braking", "N.m", mc[k].min(), mm[k].min(), "prediction"),
                     (name, "Motor travel for 40 deg", "deg", d["motor"][-400:, 0].mean(), T["angle"] * S.motor_ratio(P, T["gearbox"]), "arithmetic")]
            traces[name].update(mt=mt, mm=mm)
    return rows, traces
