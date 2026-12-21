# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-014\_plant\_model\_spec\_revB.docx

[Open the file](inputs/MS-014_plant_model_spec_revB.docx) · Word document, 39 KB

Dutch Kills Mobile Power LLC, Long Island City, NY  
Rev B, 6 March 2026. Written by O. Graham, released by H. Nichols

#### 1 Purpose

A plant model to close the loop around the Engine-Off CabinHold (ECH) controller, firmware 0.9.x, on the desk bench (run_bench.py). It stands in for the truck: cab, CT-9 rooftop unit, 400 Ah LFP pack, wiring and cabin sensor. The bench is used to verify ECH features before the firmware goes on a truck.

#### 2 Scope

- Cab: at least two thermal nodes, cabin air and interior mass (seats, dash, trim). Heat paths for ambient, sun, occupants, open door, rooftop unit and blower.

- Rooftop unit: cooling and input power across speed and condenser air temperature from the supplier sheet, including ramp and capacity lag. Cabin temperature responds to sensible cooling only.

- Pack: open-circuit voltage against SOC, series resistance, and relaxation after a load change (one RC pair minimum). SOC by coulomb count on measured capacity. SOC 0 % is the 10.0 V stop on the bench log, 100 % is full charge.

- Cabin NTC: lag and resolution.

Out of scope for this rev: charging, engine-on operation, heating, humidity, pack temperature effects, CAN timing.

#### 3 Interface

One file, plant_model.py, with class CabinPlant. CabinPlant() takes no required arguments. reset(ic) and step(u, dt) both return the output dictionary y. Outputs are the values at the end of the step. Discharge current is positive.

| **Call**    | **Key**                    | **Unit**  | **Notes**                                                       |
|-------------|----------------------------|-----------|-----------------------------------------------------------------|
| reset(ic)   | T_air_C, T_mass_C, SOC_pct | °C, °C, % | Compressor stopped, NTC at T_air_C, pack fully rested           |
| step(u, dt) | comp_rpm_cmd               | rpm       | 0 = off. Anything above 0 and below 1800 runs at 1800. Max 5000 |
|             | blower_lvl_cmd             | 0 to 3    | 0 = off                                                         |
|             | T_amb_C                    | °C        | Shade air temperature                                           |
|             | solar_Wm2                  | W/m²      | Global horizontal                                               |
|             | occupants                  | count     | 75 W sensible each, to cabin air                                |
|             | door_open                  | 0 / 1     | Driver door                                                     |
|             | I_hotel_A                  | A         | All other 12 V loads on the pack, constant current              |
|             | fault                      | text      | See section 5                                                   |
| y           | T_cabin_ntc_C              | °C        | What the controller sees                                        |
| y           | V_sense_V                  | V         | What the controller sees, at its own terminals                  |
| y           | I_batt_A                   | A         | Total pack current                                              |
| y           | comp_rpm_fb                | rpm       | Actual compressor speed                                         |
| y           | T_air_C, T_mass_C          | °C        | True node temperatures                                          |
| y           | SOC_pct                    | %         | True SOC, not below 0                                           |
| y           | Q_cool_W                   | W         | Sensible cooling delivered                                      |
| y           | P_unit_W                   | W         | Rooftop unit electrical input, with blower                      |

#### 4 Installation data

| **Item**                                                                               | **Value**              | **From**                              |
|----------------------------------------------------------------------------------------|------------------------|---------------------------------------|
| Pack posts to controller / CT-9 terminals, round trip (cable, class T fuse, contactor) | 1.8 mΩ                 | Milliohm meter, T-11, 22 Jul 2025     |
| CT-9 supply voltage                                                                    | Same node as V_sense_V | Wiring drawing                        |
| Condenser inlet air                                                                    | Ambient + 4 °C         | Roof recirculation, T-11, 22 Jul 2025 |
| Cabin NTC time constant in return grille                                               | 25 s                   | Bench dip test                        |
| Cabin NTC resolution as read by ECH                                                    | 0.1 °C                 | Firmware                              |
| CT-9 map, currents, ramp, lag                                                          | Supplier sheet         | NV-CT9-PD-03                          |

#### 5 Faults

| **fault**    | **Behaviour while active**                                                                                    |
|--------------|---------------------------------------------------------------------------------------------------------------|
| NONE         | Healthy                                                                                                       |
| NTC_OPEN     | T_cabin_ntc_C reads -40.0. Cabin itself carries on as normal                                                  |
| COMP_NOSTART | Compressor stays at 0 rpm whatever the command. No cooling, no compressor or condenser fan draw. Blower works |
| COND_BLOCKED | Cooling x 0.65, unit input power x 1.25 (blower not affected)                                                 |

#### 6 Correlation

Fit on the pack bench log and truck run A. Run B is for checking only and is not used in the fit. For the truck replays, drive the model with the logged ambient, sun, door, occupants, compressor speed and blower level, starting from the first logged temperatures. The two truck runs are replayed open loop, with no resets along the way.

| **Signal**                         | **Log**      | **RMS error** | **Peak error** |
|------------------------------------|--------------|---------------|----------------|
| Cabin air, mean of TC1 and TC2     | Run A, run B | ≤ 1.0 °C      | ≤ 3.0 °C       |
| V_sense_V                          | Run A, run B | ≤ 50 mV       | report         |
| Pack post voltage, SOC 10 % and up | Bench log    | ≤ 30 mV       | report         |
| Pack post voltage, below SOC 10 %  | Bench log    | ≤ 80 mV       | report         |

The correlation record goes in the job file as a PDF: parameter table (value, unit, where it came from), model-over-measured plots for the bench log and both truck runs, and the error table above filled in. Two to four pages is plenty.

#### 7 Code

- Python 3.10 or later, standard library and numpy only at run time. Fitting scripts can use anything and do not have to be handed over.

- Fixed step, dt = 1 s. Same inputs give the same outputs every time. A 4 h case in under 20 s on a laptop.

- All parameters in one block at the top of the file, with units, so we can drop in another cab or pack later.

## Norrvik\_CT-9\_performance\_data.pdf

[Open the file](inputs/Norrvik_CT-9_performance_data.pdf) · PDF, 4 KB

```
Norrvik Climate
CT-9 12 V rooftop cooling unit. Performance data
Document NV-CT9-PD-03, issue 3, 11 April 2025. R-134a, variable-speed BLDC hermetic compressor, 1800 to
5000 rpm
1. Total cooling capacity, BTU/h
rpm
75 °F
85 °F
95 °F
105 °F
115 °F
1800
4,350
4,150
3,900
3,650
3,350
2600
6,200
5,900
5,600
5,250
4,850
3400
7,850
7,500
7,100
6,650
6,150
4200
9,350
8,950
8,500
7,950
7,350
5000
10,550
10,100
9,600
9,000
8,300
Columns are condenser inlet air temperature. Return air 80 °F DB / 67 °F WB, evaporator blower at high. Capacities
are net of blower heat and stay within 3 % at the lower blower levels (ignore). Sensible heat ratio 0.76 over the whole
table.
2. Electrical input, W (compressor, drive and condenser fan)
rpm
75 °F
85 °F
95 °F
105 °F
115 °F
1800
245
265
285
310
340
2600
370
400
430
470
510
3400
515
555
600
655
710
4200
690
740
800
870
945
5000
885
955
1,030
1,120
1,220
Evaporator blower is not included, see table 4. The drive holds input power constant from 10.5 to 15.0 V at the unit
terminals, so current goes up as supply voltage goes down.
3. Return air correction, multiply table 1 by
Return air DB, °F
65
70
75
80
85
90
100
Factor
0.870
0.910
0.955
1.000
1.035
1.065
1.110
Use the end values outside the range. Applies to total capacity. Effect on electrical input is below 3 % and may be
ignored.
4. Evaporator blower
Level
Current, A
Airflow, CFM
1 (low)
3.5
170
2 (medium)
6.0
250
3 (high)
9.0
330
Treat current as constant over the supply range. With the compressor off, blower input ends up as heat in the cabin
(take 12.8 V).
5. Dynamic behaviour
Speed ramps at 100 rpm/s up and down while running. On a stop command the drive cuts out and the rotor is at rest
in under 1 s. Cooling follows speed with a first-order lag, 90 % of the new value after 60 s. Below 1800 rpm during
the start ramp, take capacity and input power in proportion to speed. Cooling is zero once the compressor stops.
6. Limits
Maximum 10 compressor starts per hour. Minimum 180 s between stop and restart. Condenser inlet air up to 120 °F.
Recommended supply fuse 125 A.
Norrvik Climate. Tolerance on capacity and input ±5 %. Subject to change without notice.
```

## ech\_controller.py

[Open the file](inputs/ech_controller.py) · Python code, 4 KB

```
"""
ech_controller.py  -  Engine-Off CabinHold (ECH) climate control
Dutch Kills Mobile Power LLC

Line-for-line Python port of ech_ctrl.c / ech_lvd.c, firmware 0.9.2, for the desk bench.
Port: O. Graham  2026-02-27.   Call step() once per second.

0.9.0  2026-01-16  first cut, thermostat + LVD
0.9.1  2026-02-06  soft current limit added
0.9.2  2026-02-25  no-start retry counter, NTC range check debounce
"""

# ---- calibrations (cal file ech_092.cal) -------------------------------------
RPM_MIN, RPM_MAX = 1800.0, 5000.0
K_P = 650.0               # rpm / degC
K_I = 0.9                 # rpm / (degC s)
DB_OFF_C = 1.0            # shut compressor off this far below setpoint
DB_ON_C = 1.0             # restart this far above setpoint
T_MIN_OFF_S = 180         # compressor anti-short-cycle
I_SOFT_LIM_A = 95.0       # pack current above which rpm is pulled back
K_ILIM = 12.0             # rpm / (A s)
LVD_TRIP_V, LVD_TRIP_S = 12.25, 30
LVD_REC_V, LVD_REC_S = 12.50, 60
NTC_LO_C, NTC_HI_C, NTC_DEB_S = -30.0, 85.0, 5
NOSTART_S = 20            # commanded on, no speed feedback
NOSTART_MAX = 3

OFF, COOL, LVD, FAULT = "OFF", "COOL", "LVD", "FAULT"


class EchController:
    def __init__(self, setpoint_C=22.0):
        self.sp = setpoint_C
        self.state = OFF
        self.fault_code = ""
        self.off_timer = T_MIN_OFF_S      # allowed to start straight away at key-on
        self.integ = 0.0
        self.ilim_rpm = RPM_MAX
        self.t_lvd = self.t_rec = self.t_ntc = self.t_nostart = 0
        self.nostart_count = 0

    def _stop(self, new_state):
        self.state = new_state
        self.off_timer = 0
        self.integ = 0.0
        self.ilim_rpm = RPM_MAX
        self.t_nostart = 0

    def step(self, T_cabin_ntc_C, V_sense_V, I_batt_A, comp_rpm_fb):
        """Returns (comp_rpm_cmd, blower_lvl_cmd)."""
        # NTC range check
        bad = T_cabin_ntc_C < NTC_LO_C or T_cabin_ntc_C > NTC_HI_C
        self.t_ntc = self.t_ntc + 1 if bad else 0
        if self.t_ntc >= NTC_DEB_S and self.state != FAULT:
            self._stop(FAULT)
            self.fault_code = "NTC_RANGE"

        # low-voltage disconnect
        self.t_lvd = self.t_lvd + 1 if V_sense_V < LVD_TRIP_V else 0
        if self.t_lvd >= LVD_TRIP_S and self.state in (OFF, COOL):
            self._stop(LVD)
            self.t_rec = 0

        if self.state == FAULT:
            return 0.0, 0

        if self.state == LVD:
            self.t_rec = self.t_rec + 1 if V_sense_V > LVD_REC_V else 0
            self.off_timer += 1
            if self.t_rec >= LVD_REC_S:
                self.state = OFF
            return 0.0, 0

        err = T_cabin_ntc_C - self.sp

        if self.state == OFF:
            self.off_timer += 1
            if err >= DB_ON_C and self.off_timer >= T_MIN_OFF_S:
                self.state = COOL
            else:
                return 0.0, 1             # blower stays on low so the NTC sees cabin air

        # COOL
        if err <= -DB_OFF_C and not bad:
            self._stop(OFF)
            return 0.0, 1

        if comp_rpm_fb < 500.0:
            self.t_nostart += 1
            if self.t_nostart >= NOSTART_S:
                self.nostart_count += 1
                if self.nostart_count >= NOSTART_MAX:
                    self._stop(FAULT)
                    self.fault_code = "COMP_NOSTART"
                    return 0.0, 0
                self._stop(OFF)
                return 0.0, 1
        else:
            self.t_nostart = 0
            self.nostart_count = 0

        # soft current limit
        self.ilim_rpm -= K_ILIM * (I_batt_A - I_SOFT_LIM_A)
        self.ilim_rpm = min(RPM_MAX, max(RPM_MIN, self.ilim_rpm))

        # PI on cabin temperature, clamped integrator
        raw = RPM_MIN + K_P * err + self.integ
        if RPM_MIN < raw < RPM_MAX or (raw >= RPM_MAX and err < 0) or (raw <= RPM_MIN and err > 0):
            self.integ += K_I * err
        rpm = min(self.ilim_rpm, min(RPM_MAX, max(RPM_MIN, raw)))

        blower = 3 if err > 4.0 else (2 if err > -0.5 else 1)
        return rpm, blower
```

## pack\_bench\_log.csv

[Open the file](inputs/pack_bench_log.csv) · CSV table, 165 KB

| # Pack bench log | 4 x 100 Ah LFP in parallel (12.8 V / 400 Ah nominal) | s/n DK-P4-0031 |   |   |   |   |
|---|---|---|---|---|---|---|
| # Cycler ch 2 | 2025-07-29 07:40 start | R. Tesfaye. Charged to 14.4 V / 20 A taper | rested 3 h before start |   |   |   |
| # Volts read at the pack posts. Current negative = discharge. 80 A steps with 45 min rests | stopped at 10.0 V |   |   |   |   |   |
| Test\_Time\_s | Step\_Index | Step\_Type | Current\_A | Voltage\_V | Discharge\_Ah | Pack\_Temp\_C |
| 1 | 1 | Rest | 0.00 | 13.5188 | 0.000 | 25.4 |
| 2 | 1 | Rest | 0.00 | 13.5187 | 0.000 | 25.2 |
| 3 | 1 | Rest | 0.00 | 13.5218 | 0.000 | 25.2 |
| 4 | 1 | Rest | 0.00 | 13.5195 | 0.000 | 25.1 |
| 5 | 1 | Rest | 0.00 | 13.5210 | 0.000 | 25.1 |
| 6 | 1 | Rest | 0.00 | 13.5204 | 0.000 | 25.2 |
| 7 | 1 | Rest | 0.00 | 13.5198 | 0.000 | 25.3 |
| 8 | 1 | Rest | 0.00 | 13.5196 | 0.000 | 25.2 |
| 9 | 1 | Rest | 0.00 | 13.5176 | 0.000 | 25.3 |
| 10 | 1 | Rest | 0.00 | 13.5205 | 0.000 | 25.4 |
| 15 | 1 | Rest | 0.00 | 13.5200 | 0.000 | 25.1 |
| 20 | 1 | Rest | 0.00 | 13.5209 | 0.000 | 25.2 |
| 25 | 1 | Rest | 0.00 | 13.5212 | 0.000 | 25.2 |
| 30 | 1 | Rest | 0.00 | 13.5194 | 0.000 | 25.1 |
| 35 | 1 | Rest | 0.00 | 13.5196 | 0.000 | 25.1 |
| 40 | 1 | Rest | 0.00 | 13.5238 | 0.000 | 25.2 |
| 45 | 1 | Rest | 0.00 | 13.5209 | 0.000 | 25.3 |
| 50 | 1 | Rest | 0.00 | 13.5193 | 0.000 | 25.2 |
| 55 | 1 | Rest | 0.00 | 13.5207 | 0.000 | 25.1 |
| 60 | 1 | Rest | 0.00 | 13.5217 | 0.000 | 25.2 |
| 75 | 1 | Rest | 0.00 | 13.5202 | 0.000 | 25.1 |
| 90 | 1 | Rest | 0.00 | 13.5200 | 0.000 | 25.1 |
| 105 | 1 | Rest | 0.00 | 13.5222 | 0.000 | 25.3 |
| 120 | 1 | Rest | 0.00 | 13.5208 | 0.000 | 25.1 |
| 135 | 1 | Rest | 0.00 | 13.5196 | 0.000 | 25.3 |
| 150 | 1 | Rest | 0.00 | 13.5208 | 0.000 | 25.3 |
| 165 | 1 | Rest | 0.00 | 13.5211 | 0.000 | 25.2 |
| 180 | 1 | Rest | 0.00 | 13.5210 | 0.000 | 25.3 |
| 195 | 1 | Rest | 0.00 | 13.5188 | 0.000 | 25.2 |
| 210 | 1 | Rest | 0.00 | 13.5212 | 0.000 | 25.3 |
| 225 | 1 | Rest | 0.00 | 13.5201 | 0.000 | 25.2 |
| 240 | 1 | Rest | 0.00 | 13.5173 | 0.000 | 25.3 |
| 255 | 1 | Rest | 0.00 | 13.5208 | 0.000 | 25.2 |
| 270 | 1 | Rest | 0.00 | 13.5197 | 0.000 | 25.2 |
| 285 | 1 | Rest | 0.00 | 13.5187 | 0.000 | 25.3 |
| 300 | 1 | Rest | 0.00 | 13.5197 | 0.000 | 25.1 |
| 315 | 1 | Rest | 0.00 | 13.5213 | 0.000 | 25.3 |
| 330 | 1 | Rest | 0.00 | 13.5212 | 0.000 | 25.3 |
| 345 | 1 | Rest | 0.00 | 13.5213 | 0.000 | 25.2 |
| 360 | 1 | Rest | 0.00 | 13.5194 | 0.000 | 25.3 |
| 375 | 1 | Rest | 0.00 | 13.5203 | 0.000 | 25.3 |
| 390 | 1 | Rest | 0.00 | 13.5194 | 0.000 | 25.2 |
| 405 | 1 | Rest | 0.00 | 13.5189 | 0.000 | 25.2 |
| 420 | 1 | Rest | 0.00 | 13.5201 | 0.000 | 25.2 |
| 435 | 1 | Rest | 0.00 | 13.5204 | 0.000 | 25.0 |
| 450 | 1 | Rest | 0.00 | 13.5201 | 0.000 | 25.1 |
| 465 | 1 | Rest | 0.00 | 13.5185 | 0.000 | 25.4 |
| 480 | 1 | Rest | 0.00 | 13.5213 | 0.000 | 25.3 |
| 495 | 1 | Rest | 0.00 | 13.5208 | 0.000 | 25.4 |
| 510 | 1 | Rest | 0.00 | 13.5218 | 0.000 | 25.3 |
| 525 | 1 | Rest | 0.00 | 13.5204 | 0.000 | 25.3 |
| 540 | 1 | Rest | 0.00 | 13.5188 | 0.000 | 25.2 |
| 555 | 1 | Rest | 0.00 | 13.5219 | 0.000 | 25.4 |
| 570 | 1 | Rest | 0.00 | 13.5185 | 0.000 | 25.2 |
| 585 | 1 | Rest | 0.00 | 13.5192 | 0.000 | 25.3 |
| 600 | 1 | Rest | 0.00 | 13.5220 | 0.000 | 25.2 |

… (3,970 more rows in the original file)

## run\_bench.py

[Open the file](inputs/run_bench.py) · Python code, 5 KB

```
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
```

## test\_cases.csv

[Open the file](inputs/test_cases.csv) · CSV table, 1 KB

| case\_id | title | duration\_s | setpoint\_C | T\_amb\_C | solar\_Wm2 | occupants | I\_hotel\_A | SOC0\_pct | T\_air0\_C | T\_mass0\_C | door\_sched | fault | fault\_at\_s | criteria |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-01 | Hot day pull-down and 4 h hold | 14400 | 22 | 35 | 850 | 1 | 6 | 100 | 47 | 44 |   | NONE |   | t\_to\_26C\_min&lt;=45;hold\_max\_dev\_C&lt;=1.5;lvd\_trips==0;soc\_end\_pct&gt;=20 |
| TC-02 | Mild day short-cycle check | 10800 | 22 | 24 | 300 | 1 | 6 | 90 | 27 | 26 |   | NONE |   | starts\_per\_h&lt;=10;min\_off\_s&gt;=180;hold\_max\_dev\_C&lt;=2.5 |
| TC-03 | Crew in and out every 20 min | 10800 | 22 | 33 | 700 | 2 | 8 | 95 | 38 | 36 | 1200/120/1200 | NONE |   | longest\_warm\_s&lt;=480;lvd\_trips==0 |
| TC-04 | Low pack run into LVD | 14400 | 22 | 33 | 750 | 1 | 8 | 30 | 40 | 38 |   | NONE |   | lvd\_trips&gt;=1;restarts\_after\_lvd==0 |
| TC-05 | Cabin NTC open circuit while cooling | 5400 | 22 | 33 | 750 | 1 | 6 | 90 | 40 | 38 |   | NTC\_OPEN | 3600 | t\_fault\_to\_off\_s&lt;=10;latched==1 |
| TC-06 | Compressor will not start | 3600 | 22 | 33 | 750 | 1 | 6 | 90 | 40 | 38 |   | COMP\_NOSTART | 0 | starts&lt;=3;latched==1 |
| TC-07 | Blocked condenser at 40 C | 7200 | 22 | 40 | 900 | 1 | 6 | 100 | 50 | 47 |   | COND\_BLOCKED | 0 | i\_peak\_A&lt;=125;lvd\_trips==0 |

## truck\_log\_aug2025.csv

[Open the file](inputs/truck_log_aug2025.csv) · CSV table, 239 KB

| run | time\_local | T\_amb\_C | solar\_Wm2 | TC1\_head\_C | TC2\_foot\_C | TC4\_seat\_C | NTC\_C | door\_open | occupants | comp\_rpm | blower\_lvl | V\_sense\_V | I\_batt\_A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 2025-08-14 10:20:00 | 30.2 | 689 | 37.3 | 36.0 | 33.9 | 36.5 | 0 | 0 | 0 | 0 | 13.471 | 7.5 |
| A | 2025-08-14 10:20:10 | 30.1 | 691 | 36.8 | 35.9 | 34.4 | 36.5 | 0 | 0 | 0 | 0 | 13.474 | 7.3 |
| A | 2025-08-14 10:20:20 | 30.3 | 697 | 36.9 | 36.0 | 34.1 | 36.5 | 0 | 0 | 0 | 0 | 13.475 | 7.5 |
| A | 2025-08-14 10:20:30 | 30.2 | 703 | 36.9 | 35.7 | 34.2 | 36.4 | 0 | 0 | 0 | 0 | 13.473 | 7.4 |
| A | 2025-08-14 10:20:40 | 30.3 | 688 | 36.9 | 35.9 | 34.2 | 36.4 | 0 | 0 | 0 | 0 | 13.477 | 7.3 |
| A | 2025-08-14 10:20:50 | 30.3 | 687 | 36.9 | 35.8 | 34.5 | 36.4 | 0 | 0 | 0 | 0 | 13.472 | 7.5 |
| A | 2025-08-14 10:21:00 | 30.2 | 692 | 36.8 | 35.6 | 34.1 | 36.4 | 0 | 0 | 0 | 0 | 13.466 | 7.1 |
| A | 2025-08-14 10:21:10 | 30.3 | 694 | 36.7 | 35.7 | 34.0 | 36.3 | 0 | 0 | 0 | 0 | 13.476 | 7.6 |
| A | 2025-08-14 10:21:20 | 30.1 | 696 | 36.8 | 35.6 | 34.1 | 36.3 | 0 | 0 | 0 | 0 | 13.471 | 7.5 |
| A | 2025-08-14 10:21:30 | 30.0 | 689 | 36.6 | 35.7 | 34.1 | 36.3 | 0 | 0 | 0 | 0 | 13.472 | 7.5 |
| A | 2025-08-14 10:21:40 | 30.3 | 689 | 36.6 | 35.6 | 34.6 | 36.2 | 0 | 0 | 0 | 0 | 13.476 | 7.4 |
| A | 2025-08-14 10:21:50 | 30.2 | 689 | 36.6 | 35.5 | 34.2 | 36.2 | 0 | 0 | 0 | 0 | 13.471 | 7.4 |
| A | 2025-08-14 10:22:00 | 30.3 | 691 | 36.6 | 35.6 | 34.7 | 36.2 | 0 | 0 | 0 | 0 | 13.472 | 7.6 |
| A | 2025-08-14 10:22:10 | 30.2 | 691 | 36.7 | 35.5 | 34.5 | 36.1 | 0 | 0 | 0 | 0 | 13.472 | 7.5 |
| A | 2025-08-14 10:22:20 | 30.1 | 686 | 36.3 | 35.5 | 34.2 | 36.1 | 0 | 0 | 0 | 0 | 13.467 | 7.3 |
| A | 2025-08-14 10:22:30 | 30.2 | 689 | 36.6 | 35.6 | 34.5 | 36.1 | 0 | 0 | 0 | 0 | 13.471 | 7.3 |
| A | 2025-08-14 10:22:40 | 30.2 | 698 | 36.6 | 35.6 | 34.4 | 36.1 | 0 | 0 | 0 | 0 | 13.474 | 7.6 |
| A | 2025-08-14 10:22:50 | 30.2 | 699 | 36.2 | 35.6 | 34.7 | 36.0 | 0 | 0 | 0 | 0 | 13.465 | 7.5 |
| A | 2025-08-14 10:23:00 | 30.5 | 694 | 36.4 | 35.6 | 34.7 | 36.0 | 0 | 0 | 0 | 0 | 13.469 | 7.2 |
| A | 2025-08-14 10:23:10 | 30.4 | 690 | 36.3 | 35.4 | 34.6 | 36.0 | 0 | 0 | 0 | 0 | 13.461 | 7.4 |
| A | 2025-08-14 10:23:20 | 30.3 | 697 | 36.4 | 35.5 | 34.7 | 36.0 | 0 | 0 | 0 | 0 | 13.462 | 7.4 |
| A | 2025-08-14 10:23:30 | 30.3 | 688 | 36.6 | 35.3 | 34.5 | 35.9 | 0 | 0 | 0 | 0 | 13.467 | 7.5 |
| A | 2025-08-14 10:23:40 | 30.2 | 693 | 36.4 | 35.5 | 34.8 | 35.9 | 0 | 0 | 0 | 0 | 13.457 | 7.4 |
| A | 2025-08-14 10:23:50 | 30.4 | 697 | 36.6 | 35.3 | 34.5 | 35.9 | 0 | 0 | 0 | 0 | 13.465 | 7.2 |
| A | 2025-08-14 10:24:00 | 30.4 | 698 | 36.3 | 35.3 | 34.7 | 35.9 | 0 | 0 | 0 | 0 | 13.468 | 7.3 |
| A | 2025-08-14 10:24:10 | 30.4 | 700 | 36.4 | 35.2 | 34.7 | 35.9 | 0 | 0 | 0 | 0 | 13.467 | 7.6 |
| A | 2025-08-14 10:24:20 | 30.4 | 699 | 36.6 | 35.4 | 34.8 | 35.9 | 0 | 0 | 0 | 0 | 13.469 | 7.2 |
| A | 2025-08-14 10:24:30 | 30.2 | 698 | 36.2 | 35.1 | 34.9 | 35.8 | 0 | 0 | 0 | 0 | 13.459 | 7.6 |
| A | 2025-08-14 10:24:40 | 30.3 | 697 | 36.3 | 35.3 | 34.8 | 35.8 | 0 | 0 | 0 | 0 | 13.464 | 7.7 |
| A | 2025-08-14 10:24:50 | 30.3 | 698 | 36.3 | 35.2 | 35.2 | 35.8 | 0 | 0 | 0 | 0 | 13.463 | 7.3 |
| A | 2025-08-14 10:25:00 | 30.3 | 689 | 36.2 | 35.2 | 34.8 | 35.8 | 0 | 0 | 0 | 0 | 13.464 | 7.5 |
| A | 2025-08-14 10:25:10 | 30.3 | 694 | 36.3 | 35.2 | 34.6 | 35.8 | 0 | 0 | 0 | 0 | 13.464 | 7.3 |
| A | 2025-08-14 10:25:20 | 30.2 | 703 | 36.2 | 35.3 | 35.1 | 35.8 | 0 | 0 | 0 | 0 | 13.462 | 7.1 |
| A | 2025-08-14 10:25:30 | 30.3 | 700 | 36.1 | 35.4 | 35.2 | 35.8 | 0 | 0 | 0 | 0 | 13.463 | 7.3 |
| A | 2025-08-14 10:25:40 | 30.6 | 701 | 36.2 | 35.3 | 34.8 | 35.8 | 0 | 0 | 0 | 0 | 13.464 | 7.5 |
| A | 2025-08-14 10:25:50 | 30.3 | 697 | 36.2 | 35.0 | 35.1 | 35.8 | 0 | 0 | 0 | 0 | 13.462 | 7.3 |
| A | 2025-08-14 10:26:00 | 30.4 | 702 | 36.0 | 35.4 | 35.1 | 35.7 | 0 | 0 | 0 | 0 | 13.462 | 7.2 |
| A | 2025-08-14 10:26:10 | 30.3 | 703 | 36.2 | 35.3 | 35.1 | 35.7 | 0 | 0 | 0 | 0 | 13.461 | 7.4 |
| A | 2025-08-14 10:26:20 | 30.3 | 703 | 36.2 | 35.2 | 35.0 | 35.7 | 0 | 0 | 0 | 0 | 13.464 | 7.2 |
| A | 2025-08-14 10:26:30 | 30.3 | 695 | 36.3 | 35.3 | 35.3 | 35.7 | 0 | 0 | 0 | 0 | 13.465 | 7.4 |
| A | 2025-08-14 10:26:40 | 30.1 | 700 | 36.3 | 35.3 | 35.0 | 35.7 | 0 | 0 | 0 | 0 | 13.472 | 7.6 |
| A | 2025-08-14 10:26:50 | 30.5 | 703 | 36.3 | 35.3 | 35.1 | 35.7 | 0 | 0 | 0 | 0 | 13.464 | 7.2 |
| A | 2025-08-14 10:27:00 | 30.3 | 696 | 36.0 | 35.3 | 35.4 | 35.7 | 0 | 0 | 0 | 0 | 13.467 | 7.5 |
| A | 2025-08-14 10:27:10 | 30.1 | 698 | 36.2 | 35.2 | 35.4 | 35.7 | 0 | 0 | 0 | 0 | 13.456 | 7.1 |
| A | 2025-08-14 10:27:20 | 30.4 | 699 | 36.5 | 35.4 | 35.2 | 35.7 | 0 | 0 | 0 | 0 | 13.458 | 7.1 |
| A | 2025-08-14 10:27:30 | 30.3 | 704 | 36.2 | 35.1 | 35.8 | 35.7 | 0 | 0 | 0 | 0 | 13.459 | 7.1 |
| A | 2025-08-14 10:27:40 | 30.2 | 701 | 36.3 | 34.9 | 35.4 | 35.7 | 0 | 0 | 0 | 0 | 13.458 | 7.8 |
| A | 2025-08-14 10:27:50 | 30.5 | 704 | 36.2 | 35.2 | 35.4 | 35.7 | 0 | 0 | 0 | 0 | 13.462 | 7.6 |
| A | 2025-08-14 10:28:00 | 30.3 | 702 | 36.1 | 35.3 | 35.5 | 35.7 | 0 | 0 | 0 | 0 | 13.454 | 7.1 |
| A | 2025-08-14 10:28:10 | 30.3 | 707 | 36.0 | 35.1 | 35.6 | 35.7 | 0 | 0 | 0 | 0 | 13.456 | 7.6 |
| A | 2025-08-14 10:28:20 | 30.3 | 710 | 36.1 | 35.2 | 35.3 | 35.7 | 0 | 0 | 0 | 0 | 13.456 | 7.3 |
| A | 2025-08-14 10:28:30 | 30.3 | 702 | 36.1 | 35.2 | 35.4 | 35.7 | 0 | 0 | 0 | 0 | 13.456 | 7.5 |
| A | 2025-08-14 10:28:40 | 30.6 | 703 | 36.1 | 35.3 | 35.5 | 35.7 | 0 | 0 | 0 | 0 | 13.455 | 7.3 |
| A | 2025-08-14 10:28:50 | 30.3 | 703 | 36.2 | 35.2 | 35.8 | 35.7 | 0 | 0 | 0 | 0 | 13.463 | 7.4 |
| A | 2025-08-14 10:29:00 | 30.4 | 704 | 36.2 | 35.3 | 35.9 | 35.7 | 0 | 0 | 0 | 0 | 13.453 | 7.4 |
| A | 2025-08-14 10:29:10 | 30.2 | 705 | 36.2 | 35.2 | 35.5 | 35.7 | 0 | 0 | 0 | 0 | 13.451 | 7.2 |
| A | 2025-08-14 10:29:20 | 30.4 | 703 | 36.4 | 35.0 | 35.8 | 35.7 | 0 | 0 | 0 | 0 | 13.461 | 7.5 |
| A | 2025-08-14 10:29:30 | 30.4 | 711 | 36.2 | 35.3 | 35.6 | 35.7 | 0 | 0 | 0 | 0 | 13.453 | 7.3 |
| A | 2025-08-14 10:29:40 | 30.5 | 712 | 36.1 | 35.1 | 35.9 | 35.7 | 0 | 0 | 0 | 0 | 13.457 | 7.5 |

… (3,271 more rows in the original file)

## truck\_test\_notes\_raul.txt

[Open the file](inputs/truck_test_notes_raul.txt) · text, 2 KB

```
T-11 TRUCK TEST NOTES                                  Raul Tesfaye
ECH prototype #2, pack s/n DK-P4-0031, CT-9 on roof

Truck: T-11, regular cab service body, white, vinyl bench. Parked nose south in
the back lot on 37th Ave, no shade. Engine off and cold both days.
Log file: truck_log_aug2025.csv, 10 s rows, both runs in the one file.

RUN A   Thu 14 Aug 2025   10:20 - 15:50
RUN B   Thu 21 Aug 2025   11:05 - 14:50
Pack charged to full overnight before each, off the charger about 6 am and left
unplugged. Other loads (below) plugged in a minute before the log starts.
Compressor speed and blower set by hand from the laptop, thermostat not running.

Channels
 TC1 head      hung at driver head height
 TC2 foot      same spot, 6 in off the floor. Average the two for cabin air
 TC4 seat      pushed into the seat foam, best we have for the interior mass
 NTC           what the ECH board read from the return grille sensor
 ambient       shielded, behind the cab, in the shade of the body
 solar         pyranometer flat on the ladder rack
 I / V         shunt on the pack and the ECH board's own volts. + is discharge
 door_open     driver door only, passenger door stayed shut throughout

Other loads on the pack: laptop dock, strobe and the logger, steady 7.4 A both
days (checked with clamp meter with the CT-9 off).

Run A
 10:20  closed up, nobody in, everything off. Already been in the sun since 8
 11:10  got in, 5000 rpm, blower 3
 11:50  3400 rpm, blower 2
 12:30  compressor off, blower left on 1
 13:10  got out, door propped wide open 10 min
 13:20  door shut, blower off, nobody in (lunch)
 13:55  got in, 4200 rpm, blower 3
 14:22  kicked the TC2 lead out, back in at 14:31. Blank in the log for that bit
 14:45  2600 rpm, blower 2
 15:30  off, got out
 15:50  stop

Run B (breezier, some cloud)
 11:05  closed up, nobody in
 11:35  got in, 4200 rpm, blower 3
 12:20  door open 5 min with the unit still running
 12:25  door shut, 3400 rpm, blower 2
 13:05  off, blower on 1
 13:35  5000 rpm, blower 3
 14:20  1800 rpm, blower 1
 14:50  stop
No TC3, that channel is dead on this logger.
```
