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
