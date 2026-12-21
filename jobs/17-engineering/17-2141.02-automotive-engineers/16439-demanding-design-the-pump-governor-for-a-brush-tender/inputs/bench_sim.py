"""
bench_sim.py - desk simulator for the pump panel governor
H. Pena   rev D   Oct 2026     (python 3, no extra packages)

    python bench_sim.py governor_J1187.py plant_J1187.json scenarios.json
    python bench_sim.py governor_J1187.py plant_J1187.json scenarios.json closeall_150 --csv out.csv

or from a script:   rows = run(load_governor("governor.py"), plant_dict, scenario_dict)

GOVERNOR FILE
  Needs a class Governor with no-argument __init__ and  step(t, inp) -> out
  It is called every 50 ms, same as the task rate on the panel controller.

  inp  p_disch_ma   discharge transducer, raw mA
       p_intake_ma  intake (compound) transducer, raw mA
       n_eng_rpm    engine speed off the J1939 bus (EEC1)
       mph          wheel-based vehicle speed off the bus
       tank_pct     tank level probe, quarters only (0, 25, 50, 75, 100)
       park_brake   True = set        neutral  True = trans in neutral
       pto_engaged  True = pump turning
       mode         panel selector: "OFF", "RPM" or "PSI"
       set_psi, set_rpm    panel set points
       idle_btn     True while the red IDLE button is pushed
  out  tsc1_mode    0 = not asking for anything, 1 = speed control, 3 = speed limit
       tsc1_rpm     requested / limit speed
       state        any short text, shows up in the trace
       alarms       list of short texts, shows up in the trace

PLANT FILE (json, one per truck - see plant_J1187.json)
  a_psi_krpm2      pump pressure rise at zero flow, psi per (1000 ENGINE rpm)^2
  b_psi_gpm2       loss inside pump and discharge plumbing, psi per gpm^2
  h_tank_psi       static head at the pump intake from a full-ish tank, psi
  ks_psi_gpm2      tank-to-pump line loss, psi per gpm^2
  atm_less_vap_psi local barometer less vapor pressure, psi
  npshr_psi_krpm2  suction pressure the impeller eye needs, psi per (1000 engine rpm)^2
  dead_s           command on bus to engine starting to move, s
  tau_s            lag after that, s
  ramp_up_rpm_s, ramp_dn_rpm_s   ECM remote-speed ramps
  idle_rpm, ecm_max_rpm
  disch_lo_psi, disch_hi_psi, intake_lo_psi, intake_hi_psi   transducer ranges at 4 / 20 mA
  xdcr_lag_s, noise_psi
  tank_gal
  r_first, r_axle, r_low, tire_rev_mile     for road speed with the PTO in and converter locked

SCENARIOS
  init = starting values, events = list of {"t": seconds, "set": {...}, "ramp": seconds}
  ramp is optional and only applies to numbers. Things you can set:
       cv            everything open on the discharge side lumped together, gpm per sqrt(psi)
       suction_open  1.0 = tank-to-pump valve wide open, down to 0
       supply_psi    null = on tank water, number = pressurized supply at the intake
       tank_gal      gallons in the tank
       park_brake, neutral, pto_engaged
       gear          "N", "1H" (first, high range), "1L" (first, low range)
       pedal_rpm     what the driver's foot is asking for, 0 = off the pedal
       mode, set_psi, set_rpm, idle_btn
       disch_ma_force, intake_ma_force    null = normal, number = wire held at that mA

Every run starts at idle with the selector OFF. The operators are taught: PTO in, push IDLE,
then turn the selector to PSI, so start your own scenarios the same way (see scenarios.json).
Let it settle 25 s or so before you throw anything at it.

Engine obeys mode 1 over the pedal, same as the real ECM. Mode 3 caps the pedal.
No hose stretch, no water hammer, no engine droop under load.
"""
import argparse, collections, csv, importlib.util, json, math, random

DT = 0.01          # plant step
GOV_EVERY = 5      # governor each 5th step = 50 ms

DEFAULT = dict(cv=0.0, suction_open=1.0, supply_psi=None, tank_gal=None,
               park_brake=True, neutral=True, pto_engaged=True, gear="N",
               pedal_rpm=0.0, mode="OFF", set_psi=100.0, set_rpm=1000.0,
               idle_btn=False, disch_ma_force=None, intake_ma_force=None)


def load_governor(path):
    spec = importlib.util.spec_from_file_location("gov_under_test", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.Governor


def hydraulics(p, n_rpm, s):
    """returns discharge psi, intake psi, gpm"""
    n = n_rpm / 1000.0
    if not s["pto_engaged"]:
        return max(0.0, s["supply_psi"] or 0.0), s["supply_psi"] or p["h_tank_psi"], 0.0
    if s["supply_psi"] is None and s["tank_gal"] <= 0.0:
        return 0.0, 0.0, 0.0
    head = p["h_tank_psi"] if s["supply_psi"] is None else s["supply_psi"]
    ks = p["ks_psi_gpm2"] / max(s["suction_open"], 0.02) ** 2
    cv = max(s["cv"], 0.0)
    pd = (head + p["a_psi_krpm2"] * n * n) / (1.0 + (p["b_psi_gpm2"] + ks) * cv * cv)
    q = cv * math.sqrt(max(pd, 0.0))
    ps = head - ks * q * q
    floor = -(p["atm_less_vap_psi"] - p["npshr_psi_krpm2"] * n * n)
    if ps < floor:                       # can't pull any harder than this
        ps = floor
        q = math.sqrt(max(head - floor, 0.0) / ks)
        pd = (q / cv) ** 2
    return pd, ps, q


def to_ma(x, lo, hi):
    return min(20.5, max(3.8, 4.0 + 16.0 * (x - lo) / (hi - lo)))


def run(Gov, plant, scen, seed=7):
    rnd = random.Random(seed)
    p = plant
    s = dict(DEFAULT, **scen.get("init", {}))
    if s["tank_gal"] is None:
        s["tank_gal"] = p["tank_gal"]
    n = float(p["idle_rpm"])
    ref = n
    fifo = collections.deque([n] * max(1, int(round(p["dead_s"] / DT))))
    ev = sorted(scen.get("events", []), key=lambda e: e["t"])
    ramps = []
    gov = Gov()
    out = dict(tsc1_mode=0, tsc1_rpm=0.0, state="", alarms=[])
    pf, sf, _ = hydraulics(p, n, s)
    rows = []
    for k in range(int(round(scen["t_end"] / DT)) + 1):
        t = k * DT
        while ev and t >= ev[0]["t"] - 1e-9:
            e = ev.pop(0)
            for key, val in e["set"].items():
                ramps = [r for r in ramps if r[0] != key]
                if e.get("ramp") and val is not None and s[key] is not None:
                    ramps.append((key, t, e["ramp"], s[key], val))
                else:
                    s[key] = val
        for r in list(ramps):
            f = min(1.0, (t - r[1]) / r[2])
            s[r[0]] = r[3] + f * (r[4] - r[3])
            if f >= 1.0:
                ramps.remove(r)

        pd, ps, q = hydraulics(p, n, s)
        a = DT / (p["xdcr_lag_s"] + DT)
        pf += a * (pd - pf)
        sf += a * (ps - sf)
        mph = 0.0
        if s["gear"] != "N":
            ratio = p["r_first"] * p["r_axle"] * (p["r_low"] if s["gear"] == "1L" else 1.0)
            mph = n * 60.0 / (ratio * p["tire_rev_mile"])

        if k % GOV_EVERY == 0:
            dma = to_ma(pf + rnd.gauss(0, p["noise_psi"]), p["disch_lo_psi"], p["disch_hi_psi"])
            ima = to_ma(sf + rnd.gauss(0, 0.25), p["intake_lo_psi"], p["intake_hi_psi"])
            if s["disch_ma_force"] is not None:
                dma = s["disch_ma_force"]
            if s["intake_ma_force"] is not None:
                ima = s["intake_ma_force"]
            frac = 100.0 * s["tank_gal"] / p["tank_gal"]
            inp = dict(p_disch_ma=round(dma, 3), p_intake_ma=round(ima, 3),
                       n_eng_rpm=round((n + rnd.gauss(0, 2.0)) * 8) / 8.0, mph=round(mph, 1),
                       tank_pct=25 * int(min(100.0, frac + 5.0) // 25),
                       park_brake=s["park_brake"], neutral=s["neutral"],
                       pto_engaged=s["pto_engaged"], mode=s["mode"], set_psi=s["set_psi"],
                       set_rpm=s["set_rpm"], idle_btn=s["idle_btn"])
            out = gov.step(round(t, 2), inp)
            rows.append(dict(t=round(t, 2), psi=round(pd, 1), intake_psi=round(ps, 2), gpm=round(q, 1),
                             rpm=round(n, 1), mph=round(mph, 2), set_psi=s["set_psi"],
                             tsc1_mode=out["tsc1_mode"], tsc1_rpm=round(out["tsc1_rpm"] or 0.0, 1),
                             tank_gal=round(s["tank_gal"], 1), state=out.get("state", ""),
                             alarms="; ".join(out.get("alarms", []))))

        if out["tsc1_mode"] == 1:
            want = out["tsc1_rpm"]
        elif out["tsc1_mode"] == 3:
            want = min(s["pedal_rpm"], out["tsc1_rpm"])
        else:
            want = s["pedal_rpm"]
        want = min(p["ecm_max_rpm"], max(p["idle_rpm"], want))
        fifo.append(want)
        tgt = fifo.popleft()
        step = max(-p["ramp_dn_rpm_s"] * DT, min(p["ramp_up_rpm_s"] * DT, tgt - ref))
        ref += step
        n += (ref - n) * DT / (p["tau_s"] + DT)
        if s["supply_psi"] is None:
            s["tank_gal"] = max(0.0, s["tank_gal"] - q * DT / 60.0)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("governor"); ap.add_argument("plant"); ap.add_argument("scenarios")
    ap.add_argument("name", nargs="?"); ap.add_argument("--csv")
    a = ap.parse_args()
    G = load_governor(a.governor)
    plant = json.load(open(a.plant))
    for sc in json.load(open(a.scenarios)):
        if a.name and sc["name"] != a.name:
            continue
        r = run(G, plant, sc)
        last = r[-100:]
        print("%-18s  psi min %5.0f max %5.0f  last 5 s avg %5.1f   rpm max %5.0f  last 5 s avg %5.0f"
              % (sc["name"], min(x["psi"] for x in r), max(x["psi"] for x in r),
                 sum(x["psi"] for x in last) / len(last), max(x["rpm"] for x in r),
                 sum(x["rpm"] for x in last) / len(last)))
        if a.csv:
            with open(a.csv, "w", newline="") as f:
                w = csv.DictWriter(f, r[0].keys()); w.writeheader(); w.writerows(r)


if __name__ == "__main__":
    main()
