"""
run_bench.py  -  ECH desk bench (model-in-the-loop)
O. Graham, Dutch Kills Mobile Power      rev 3, 2026-03-04

Put this next to ech_controller.py, test_cases.csv and plant_model.py, then

    python run_bench.py                all cases
    python run_bench.py TC-02 TC-05    just those

Needs a plant_model.py with class CabinPlant as laid out in MS-014 section 3.
Writes bench_summary.csv, and one trace per case in traces/ (10 s rows).
"""
import csv
import os
import sys

from ech_controller import EchController
from plant_model import CabinPlant

DT = 1.0


def door_is_open(sched, t):
    """sched '' or 'start/open_s/period_s', all in seconds"""
    if not sched:
        return 0
    start, open_s, period = (float(x) for x in sched.split("/"))
    return int(t >= start and (t - start) % period < open_s)


def run_case(c):
    plant = CabinPlant()
    sp = float(c["setpoint_C"])
    ctl = EchController(sp)
    y = plant.reset({"T_air_C": float(c["T_air0_C"]),
                     "T_mass_C": float(c["T_mass0_C"]),
                     "SOC_pct": float(c["SOC0_pct"])})
    n = int(float(c["duration_s"]) / DT)
    t_fault = float(c["fault_at_s"] or 0)
    rows = []
    for k in range(n):
        t = k * DT
        rpm, blw = ctl.step(y["T_cabin_ntc_C"], y["V_sense_V"], y["I_batt_A"], y["comp_rpm_fb"])
        door = door_is_open(c["door_sched"], t)
        u = {"comp_rpm_cmd": rpm, "blower_lvl_cmd": blw,
             "T_amb_C": float(c["T_amb_C"]), "solar_Wm2": float(c["solar_Wm2"]),
             "occupants": int(c["occupants"]), "door_open": door,
             "I_hotel_A": float(c["I_hotel_A"]),
             "fault": c["fault"] if c["fault"] != "NONE" and t >= t_fault else "NONE"}
        y = plant.step(u, DT)
        rows.append(dict(t_s=t + DT, state=ctl.state, fault_code=ctl.fault_code, rpm_cmd=rpm,
                         blower=blw, door=door, **{k2: float(v) for k2, v in y.items()}))
    return rows, sp, t_fault


def metrics(rows, sp, t_fault):
    m = {}
    first = next((r["t_s"] for r in rows if r["T_air_C"] <= 26.0), None)
    m["t_to_26C_min"] = first / 60 if first is not None else float("inf")
    hold = [abs(r["T_air_C"] - sp) for r in rows if r["t_s"] > 3600]
    m["hold_max_dev_C"] = max(hold) if hold else float("nan")
    m["soc_end_pct"] = rows[-1]["SOC_pct"]
    m["i_peak_A"] = max(r["I_batt_A"] for r in rows)
    # compressor starts, shortest off time
    starts, offs, last_stop, prev = 0, [], None, 0.0
    for r in rows:
        if r["rpm_cmd"] > 0 and prev == 0:
            starts += 1
            if last_stop is not None:
                offs.append(r["t_s"] - last_stop)
        if r["rpm_cmd"] == 0 and prev > 0:
            last_stop = r["t_s"]
        prev = r["rpm_cmd"]
    m["starts"] = starts
    m["starts_per_h"] = starts / (rows[-1]["t_s"] / 3600)
    m["min_off_s"] = min(offs) if offs else float("inf")
    # low-voltage disconnect
    trips = [b["t_s"] for a, b in zip(rows, rows[1:]) if b["state"] == "LVD" and a["state"] != "LVD"]
    m["lvd_trips"] = len(trips)
    m["t_first_lvd_min"] = trips[0] / 60 if trips else float("inf")
    prev, n = 0.0, 0
    for r in rows:
        if trips and r["t_s"] > trips[0] and r["rpm_cmd"] > 0 and prev == 0:
            n += 1
        prev = r["rpm_cmd"]
    m["restarts_after_lvd"] = n
    # fault reaction
    after = [r["t_s"] for r in rows if r["t_s"] > t_fault and r["rpm_cmd"] == 0]
    m["t_fault_to_off_s"] = after[0] - t_fault if after else float("inf")
    m["latched"] = int(rows[-1]["state"] == "FAULT")
    # longest time above setpoint + 2 C once past the first hour (door cases)
    run = best = 0
    for r in rows:
        run = run + DT if r["t_s"] > 3600 and r["T_air_C"] > sp + 2.0 else 0
        best = max(best, run)
    m["longest_warm_s"] = best
    return m


def check(expr, m):
    for op in ("<=", ">=", "=="):
        if op in expr:
            name, lim = (s.strip() for s in expr.split(op))
            v = m[name]
            lim = float(lim)
            ok = v <= lim if op == "<=" else v >= lim if op == ">=" else v == lim
            return name, op, lim, v, ok
    raise ValueError(expr)


def main():
    want = set(sys.argv[1:])
    os.makedirs("traces", exist_ok=True)
    out = []
    with open("test_cases.csv", newline="") as f:
        cases = list(csv.DictReader(f))
    for c in cases:
        if want and c["case_id"] not in want:
            continue
        rows, sp, tf = run_case(c)
        m = metrics(rows, sp, tf)
        with open(os.path.join("traces", c["case_id"] + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}
                        for r in rows[9::10])
        for expr in c["criteria"].split(";"):
            name, op, lim, v, ok = check(expr, m)
            out.append([c["case_id"], c["title"], name, f"{op} {lim:g}", round(v, 2), "PASS" if ok else "FAIL"])
            print(f"{c['case_id']}  {name:20s} {v:10.2f}   {op} {lim:<8g} {'PASS' if ok else 'FAIL'}")
    with open("bench_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case_id", "title", "metric", "limit", "result", "verdict"])
        w.writerows(out)


if __name__ == "__main__":
    main()
