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
