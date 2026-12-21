# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRMP-FD-0612\_rC\_HPT-60\_genload.docx

[Open the file](inputs/LRMP-FD-0612_rC_HPT-60_genload.docx) · Word document, 169 KB

Functional description for the genload module, PCM-4 controller

| **Rev** | **Date**   | **By**   | **Change**                                                                                                                                               |
|---------|------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| A       | 2026-06-22 | R. Brown | First issue, based on HPT-45                                                                                                                             |
| B       | 2026-07-27 | R. Brown | Quiet hours. Fourth feeder. Restore rules rewritten                                                                                                      |
| C       | 2026-09-09 | R. Brown | After Skookum Butte camp: pre-quiet top-up (3.3), bumpless KG close and open (5.2, 5.6), welded KG rule (6.4). Setpoint values moved out to LRMP-SL-0612 |

#### 1 Equipment

1.1 The HPT-60 is a towed power trailer for fire camps and remote sites. The battery and its bidirectional inverter (PCS) carry the camp. The diesel genset runs only when the battery needs charge or the load needs help.

1.2 With KG open the PCS forms the 208Y/120 V bus. With KG closed the genset holds voltage and frequency and the PCS follows it, charging or discharging at the power genload asks for.

(picture)

Figure 1. One-line

1.3 Feeder priority is F1 (highest), F2, F3, F4 (lowest). F1 is never shed.

1.4 Setpoint names in this document are the member names in genload.h. Values and limits are in LRMP-SL-0612. Signal sense and units are there too.

#### 2 General rules

2.1 genload_step() is called every 100 ms. Where a condition has a time, it must hold for that whole time without a break. One scan either way on any timer is fine.

2.2 "Feeder total" means the sum of the four feeder_kw readings. "Engine stopped" means gen_rpm below crank_inhibit_rpm. "Quiet hours" run from quiet_start_min up to quiet_end_min and normally pass through midnight.

2.3 The mode switch acts on the generator only. Section 7 feeder control works in every mode and every generator state.

#### 3 Start requests

3.1 HAND: request at once. OFF: no request.

3.2 AUTO: request on either of these.  
(a) SOC at or below soc_start_pct for soc_start_s. In quiet hours use soc_start_quiet_pct in place of soc_start_pct.  
(b) Feeder total at or above load_start_kw for load_start_s.

3.3 AUTO top-up: from topup_start_min up to quiet_start_min, request if SOC is at or below topup_soc_pct for soc_start_s.

3.4 Requests are looked at only in OFF and COOLDOWN, with no fault latched. Their timers start from zero on entering either state. If several are true together, report the first of HAND, SOC, LOAD, TOPUP as start_reason.

3.5 Once a start has begun it carries on even if the request goes away. Mode OFF is the exception, see 5.9.

#### 4 Starting

(picture)

Figure 2. Normal sequence. Trips and stops from other states are in 5.9 and section 6.

4.1 PREHEAT: glow_cmd on for preheat_s. If coolant is at or above preheat_skip_c, go straight through with the glow plugs off.

4.2 CRANK: fuel_cmd and crank_cmd on, glow_cmd off. The starter must never engage on a turning engine, so do not enter CRANK until the engine is stopped.

4.3 Drop crank_cmd in the same scan that gen_rpm reaches crank_disc_rpm and go to WARMUP. fuel_cmd stays on until STOPPING.

4.4 If crank_max_s passes first, drop crank_cmd and fuel_cmd and go to REST for crank_rest_s, then crank again. After crank_attempts failed cranks, latch OVERCRANK and go to STOPPING with no rest. Each new start gets a full set of attempts.

4.5 WARMUP is done when both are true:  
(a) volts and hertz have been inside the accept window (v_ok_lo..v_ok_hi, f_ok_lo..f_ok_hi) for vf_ok_s, and  
(b) warmup_min_s has passed with coolant at or above warmup_temp_c, or warmup_max_s has passed whatever the coolant.  
If WARMUP lasts warmup_fail_s, latch VOLT_FREQ and make a cooldown stop (6.2).

4.6 SYNC: sync_req on. When pcs_in_sync has held for sync_dwell_s, set kg_cmd. If sync is not reached within sync_max_s of entering SYNC, latch SYNC_TIMEOUT and make a cooldown stop.

4.7 When kg_aux shows KG closed, go to ONLINE. If it does not within kg_time_s of kg_cmd, latch KG_FAIL_CLOSE, drop kg_cmd and make a cooldown stop.

#### 5 Running and stopping

5.1 sync_req stays on from SYNC until KG is proved open.

5.2 While KG is open, pcs_chg_kw tracks minus the feeder total. The generator then picks up from zero when KG closes.

5.3 ONLINE: the target for pcs_chg_kw is gen_target_kw minus the feeder total. Hold the target to no more than the lower of pcs_chg_max_kw and bms_chg_lim_kw. Hold it to no less than minus the battery assist available (5.5).

5.4 Move pcs_chg_kw up toward the target at chg_ramp_kw_s. Move it down to the target at once, so a load step or a falling BMS limit does not land on the generator or the battery. The climb from the KG-close value is not held to the limits in 5.3; they apply to the target.

5.5 Battery assist is the lower of pcs_dis_max_kw and bms_dis_lim_kw when allowed, else zero. Allow it when SOC is at or above assist_on_pct, stop it when SOC is below assist_off_pct, and in between leave it as it was. At power-up it is not allowed until SOC has been at or above assist_on_pct.

5.6 UNLOAD: move pcs_chg_kw down to minus the feeder total at unload_ramp_kw_s, then track it. Drop kg_cmd when gen_kw is at or below unload_kw, or after unload_max_s. When kg_aux shows KG open, go to COOLDOWN.

5.7 COOLDOWN: run unloaded for cooldown_s, then STOPPING. A start request in COOLDOWN goes back to WARMUP with the WARMUP times starting over. It counts as a new start for start_reason and min_run_min.

5.8 AUTO stop: go from ONLINE to UNLOAD when all of these have been true for stop_delay_s: at least min_run_min since entering ONLINE, SOC at or above soc_stop_pct (soc_stop_quiet_pct in quiet hours), and feeder total below load_stop_kw. In HAND there is no automatic stop. Going from HAND to AUTO with the engine running leaves it running under the AUTO rule.

5.9 Mode OFF at any point: from PREHEAT, CRANK or REST go to STOPPING; from WARMUP or SYNC go to COOLDOWN; from ONLINE go to UNLOAD. Cooldown is always the full time.

5.10 STOPPING: fuel_cmd off. When the engine is stopped, go to LOCKOUT if any fault is latched, else OFF.

#### 6 Faults

6.1 Trip: fuel_cmd, crank_cmd, glow_cmd, sync_req and kg_cmd off in the same scan, state to STOPPING. No cooldown. The PCS picks the bus up by itself.

6.2 Cooldown stop: same path as mode OFF (5.9). From OFF, go to LOCKOUT.

| **Fault**     | **Condition**                                                                               | **Looked at**                                     | **Action**                            |
|---------------|---------------------------------------------------------------------------------------------|---------------------------------------------------|---------------------------------------|
| ESTOP         | estop_ok = 0, no delay                                                                      | Always                                            | Trip, and open all four feeders (7.8) |
| LOW_OIL       | gen_oil_kpa below oil_trip_kpa for oil_trip_s                                               | From arm_delay_s after starter out until fuel off | Trip                                  |
| LOSS_OF_SPEED | gen_rpm below underspeed_rpm for underspeed_s                                               | Same as LOW_OIL                                   | Trip                                  |
| HIGH_COOLANT  | gen_coolant_c above coolant_trip_c for coolant_trip_s                                       | fuel_cmd on                                       | Trip                                  |
| OVERSPEED     | gen_rpm above overspeed_rpm for overspeed_s                                                 | fuel_cmd on                                       | Trip                                  |
| VOLT_FREQ     | gen_volts outside v_trip_lo..v_trip_hi or gen_hz outside f_trip_lo..f_trip_hi for vf_trip_s | ONLINE and UNLOAD with KG closed                  | Trip                                  |
| VOLT_FREQ     | WARMUP not finished in warmup_fail_s (4.5)                                                  | WARMUP                                            | Cooldown stop                         |
| OVERCRANK     | All attempts failed (4.4)                                                                   | CRANK                                             | STOPPING                              |
| SYNC_TIMEOUT  | 4.6                                                                                         | SYNC                                              | Cooldown stop                         |
| KG_FAIL_CLOSE | 4.7                                                                                         | SYNC                                              | Cooldown stop                         |
| KG_FAIL_OPEN  | kg_cmd off and kg_aux still closed for kg_time_s                                            | Always                                            | 6.4 in UNLOAD, else cooldown stop     |

6.3 Faults latch. They clear only in LOCKOUT, on the press of fault_reset, with estop_ok = 1, the engine stopped and KG open. The module then goes to OFF. A press that comes too early is ignored, and holding the button in does not count.

6.4 KG will not open in UNLOAD: latch the fault and stay in UNLOAD with the engine running, sync_req on and pcs_chg_kw tracking minus the feeder total. Stopping fuel with KG welded would have the PCS motoring the genset. When KG does open, carry on through COOLDOWN and STOPPING to LOCKOUT. Trips still act during this time.

#### 7 Feeders

7.1 Capacity. KG open: the lower of pcs_dis_max_kw and bms_dis_lim_kw. KG closed: gen_max_kw plus battery assist (5.5), but no more than bus_max_kw.

7.2 Overload shed: if the feeder total is above capacity for shed_delay_s, open the lowest-priority feeder that is still closed. The timer then starts over, so feeders go one at a time.

7.3 SOC shed: with KG open, a feeder opens when SOC has been at or below its level (shed_soc_f2_pct, shed_soc_f3_pct, shed_soc_f4_pct) for shed_soc_s. SOC shed does not act while KG is closed.

7.4 At the moment a feeder opens, store its kW reading. At most one feeder opens in a scan, lowest priority first.

7.5 Restore: one at a time, highest priority first. A lower feeder waits for the one above it. Close the feeder when it has been off for restore_min_s and both of these have been true for restore_dwell_s:  
(a) feeder total plus its stored kW is no more than capacity minus restore_margin_kw, and  
(b) KG is closed, or SOC is at or above its shed level plus restore_hyst_pct.

7.6 The restore_dwell_s time may run inside restore_min_s. It starts over whenever any feeder opens or closes.

7.7 Power-up: F1 closes on the first scan. F2, F3 and F4 start open with a stored kW of zero and restore_min_s already served, so they come on by the 7.5 rule one dwell apart.

7.8 E-stop: all four feeders stay open until the ESTOP fault is reset. They then come back as at power-up. Other faults do not touch the feeders.

#### 8 Module rules

8.1 C99, stdint, stdbool, stddef and math.h only. No dynamic memory, no I/O, no file-scope variables except const tables. All working data goes in gl_t.

8.2 Times are built up from dt_ms. Setpoint values appear once, in the default table. The step code reads them from m-\>p.

8.3 Clean under gcc -std=c99 -Wall -Wextra. Mark code with the paragraph number it carries out, as in batt_heater.c.

#### 9 Bench cases

Run with bench.c and cases.csv. gen_max_kw in the summary includes sub-second peaks on a load step while the PCS catches up; those are normal.

| **Case** | **Set-up**                                                                           | **What it is for**                                                    |
|----------|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| C1       | 24 h of the Skookum Butte profile from 06:00, AUTO                                   | Day, top-up and quiet-hour starts; normal stops                       |
| C2       | Engine will not fire. Repaired and reset after 2 h 40 min                            | Overcrank, SOC shed on battery alone, recovery and restore at low SOC |
| C3       | Evening peak, first crank fails, 20 kW extra put on F4                               | Load start, retry, overload shed and restore                          |
| C4       | Warm engine, oil pressure lost while ONLINE                                          | Arming, trip, reset                                                   |
| C5       | PCS never syncs                                                                      | Sync timeout, cooldown stop, lockout                                  |
| C6       | HAND run, mode to OFF, KG welded for 5 min                                           | Welded KG rule                                                        |
| C7       | E-stop while ONLINE, reset pressed once before the E-stop is released and once after | E-stop, reset conditions, feeder return                               |
| C8       | Evening top-up into quiet hours, HAND during cooldown, then AUTO                     | Quiet stop, restart from COOLDOWN, HAND to AUTO, min run              |

## LRMP-SL-0612\_rC\_HPT-60\_signals\_setpoints.xlsx

[Open the file](inputs/LRMP-SL-0612_rC_HPT-60_signals_setpoints.xlsx) · Excel workbook, 12 KB

**Sheet: Signals**

| Signals to and from genload |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LRMP-SL-0612 rev C   2026-09-09   HPT-60 / PCM-4   R. Brown |   |   |   |   |   |   |
| Tag | genload.h member | Dir | Source / sink | Unit | Range | Notes |
| S1 | mode | In | DI 1, DI 2 | enum | 0..2 | Selector switch on the door. 0 OFF, 1 AUTO, 2 HAND. Debounced in io\_scan |
| ES1 | estop\_ok | In | DI 3 | bool | 0/1 | NC chain. 1 = healthy, 0 = pressed or broken wire |
| PB1 | fault\_reset | In | DI 4 | bool | 0/1 | 1 while pressed. Act on the 0 to 1 edge only |
| RTC | tod\_min | In | PCM-4 clock | min | 0..1439 | Local time |
| - | dt\_ms | In | scheduler | ms | 100 | 90 to 130 seen on target |
| BMS-SOC | soc\_pct | In | CAN2 | % | 0..100 |   |
| BMS-CL | bms\_chg\_lim\_kw | In | CAN2 | kW | 0..60 | Falls off above about 88 % SOC and below 5 °C cell |
| BMS-DL | bms\_dis\_lim\_kw | In | CAN2 | kW | 0..60 | Falls off below about 20 % SOC. BMS opens its own contactor at 5 % |
| PM1..PM4 | feeder\_kw\[0..3\] | In | RS-485 meters | kW | 0..40 | F1..F4. Reads 0 with the feeder contactor open |
| PCS-SYN | pcs\_in\_sync | In | CAN2 | bool | 0/1 | 1 = PCS has matched the bus to the generator, OK to close KG |
| KG-AUX | kg\_aux | In | DI 7 | bool | 0/1 | NO aux. 1 = KG closed |
| ENG-190 | gen\_rpm | In | CAN1 J1939 | rpm | 0..2500 | 1800 rated |
| ENG-100 | gen\_oil\_kpa | In | CAN1 J1939 | kPa | 0..1000 | Gauge. About 345 warm |
| ENG-110 | gen\_coolant\_c | In | CAN1 J1939 | °C | -40..150 |   |
| GM-V | gen\_volts | In | CAN1 | V L-L | 0..300 | Average of three, generator side of KG |
| GM-F | gen\_hz | In | CAN1 | Hz | 0..80 | Generator side of KG |
| GM-P | gen\_kw | In | CAN1 | kW | -60..70 | + = out of the generator |
| K-GLOW | glow\_cmd | Out | DO 1 | bool | 0/1 |   |
| K-FUEL | fuel\_cmd | Out | DO 2 | bool | 0/1 | Run solenoid. 1 = fuel on |
| K-CRK | crank\_cmd | Out | DO 3 | bool | 0/1 | Starter relay |
| PCS-SRQ | sync\_req | Out | CAN2 | bool | 0/1 | 1 = match the generator, and follow it once KG is closed. 0 = PCS forms the bus on its own |
| KG | kg\_cmd | Out | DO 4 | bool | 0/1 | 1 = close. De-energize to open |
| KF1..KF4 | feeder\_cmd\[0..3\] | Out | DO 5..DO 8 | bool | 0/1 | 1 = close |
| PCS-PSP | pcs\_chg\_kw | Out | CAN2 | kW | -60..60 | + charges the battery, - discharges it. PCS uses it only while KG is closed; it must still be live before that |
| - | state | Out | HMI | enum | 0..10 | See genload.h |
| - | start\_reason | Out | HMI | enum | 0..4 | Latest start |
| - | faults | Out | HMI, telematics | bits |   |   |
| HOUR-M | - | - | HMI |   |   | Hour meter is done in the HMI from fuel\_cmd |
| FL-LVL | - | - | AI 1 |   |   | Fuel level. Telematics only, not used here |
| SPARE | - | - | DI 8, DO 9 |   |   |   |
| io\_scan checks every input before genload sees it. A stale BMS or meter value is held at last good and alarmed there. If the genset CAN goes quiet for 1 s, all gen\_ values are passed as 0. |   |   |   |   |   |   |

**Sheet: Setpoints**

| genload setpoints |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LRMP-SL-0612 rev C   2026-09-09   HPT-60 / PCM-4   R. Brown |   |   |   |   |   |   |
| SP | genload.h member | Default | Min | Max | Unit | Notes |
| SP-01 | soc\_start\_pct | 35 | 25 | 60 | % | Day start level |
| SP-02 | soc\_start\_quiet\_pct | 22 | 20 | 50 | % | Start level in quiet hours |
| SP-03 | soc\_start\_s | 10 | 1 | 120 | s | Also used for top-up |
| SP-04 | load\_start\_kw | 42 | 20 | 55 | kW | Feeder total |
| SP-05 | load\_start\_s | 60 | 5 | 600 | s |   |
| SP-06 | topup\_soc\_pct | 75 | 40 | 88 | % | Top up before quiet hours if at or below this |
| SP-07 | topup\_start\_min | 1170 | 720 | 1439 | min of day | 19:30 |
| SP-08 | quiet\_start\_min | 1320 | 1080 | 1439 | min of day | 22:00 |
| SP-09 | quiet\_end\_min | 360 | 0 | 600 | min of day | 06:00 |
| SP-10 | preheat\_s | 8 | 0 | 30 | s | Glow plugs. Was 15 on rev B |
| SP-11 | preheat\_skip\_c | 40 | 20 | 80 | °C | Coolant |
| SP-12 | crank\_max\_s | 10 | 3 | 15 | s | Per attempt |
| SP-13 | crank\_rest\_s | 15 | 10 | 60 | s | Starter cooling |
| SP-14 | crank\_attempts | 3 | 1 | 5 | count |   |
| SP-15 | crank\_disc\_rpm | 600 | 400 | 900 | rpm | Starter out |
| SP-16 | crank\_inhibit\_rpm | 50 | 10 | 100 | rpm | Also used as 'engine stopped' |
| SP-17 | warmup\_min\_s | 30 | 10 | 300 | s |   |
| SP-18 | warmup\_temp\_c | 40 | 0 | 70 | °C |   |
| SP-19 | warmup\_max\_s | 300 | 60 | 900 | s | Take load after this even if still below SP-18 |
| SP-20 | warmup\_fail\_s | 360 | 90 | 1200 | s | No good volts/hertz by now = fault |
| SP-21 | v\_ok\_lo | 198 | 190 | 208 | V L-L | Accept window, 208 V -5 % |
| SP-22 | v\_ok\_hi | 218 | 208 | 226 | V L-L | Accept window, 208 V +5 % |
| SP-23 | f\_ok\_lo | 59.5 | 58 | 60 | Hz | Accept window |
| SP-24 | f\_ok\_hi | 60.5 | 60 | 62 | Hz | Accept window |
| SP-25 | vf\_ok\_s | 5 | 1 | 30 | s |   |
| SP-26 | sync\_dwell\_s | 1 | 0.2 | 5 | s |   |
| SP-27 | sync\_max\_s | 30 | 10 | 120 | s |   |
| SP-28 | kg\_time\_s | 0.5 | 0.2 | 2 | s | Contactor travel allowance, close and open |
| SP-29 | gen\_target\_kw | 40 | 20 | 48 | kW | 83 % of prime rating |
| SP-30 | gen\_max\_kw | 48 | 30 | 48 | kW | Prime rating, 60 kVA at 0.8 pf |
| SP-31 | pcs\_chg\_max\_kw | 40 | 5 | 60 | kW |   |
| SP-32 | pcs\_dis\_max\_kw | 60 | 20 | 60 | kW |   |
| SP-33 | assist\_on\_pct | 30 | 15 | 60 | % | SOC |
| SP-34 | assist\_off\_pct | 25 | 10 | 55 | % | SOC |
| SP-35 | chg\_ramp\_kw\_s | 2 | 0.5 | 10 | kW/s | Upward only |
| SP-36 | min\_run\_min | 45 | 10 | 240 | min | Counted from KG closed |
| SP-37 | soc\_stop\_pct | 92 | 70 | 95 | % | Was 95 on rev B, charge taper made the last 3 % take too long |
| SP-38 | soc\_stop\_quiet\_pct | 60 | 40 | 95 | % | Replaces SP-37 in quiet hours |
| SP-39 | load\_stop\_kw | 36 | 15 | 50 | kW | Feeder total |
| SP-40 | stop\_delay\_s | 60 | 10 | 600 | s |   |
| SP-41 | unload\_ramp\_kw\_s | 4 | 1 | 20 | kW/s |   |
| SP-42 | unload\_kw | 2 | 0.5 | 5 | kW | Generator kW at which KG may open |
| SP-43 | unload\_max\_s | 30 | 10 | 120 | s |   |
| SP-44 | cooldown\_s | 180 | 60 | 600 | s |   |
| SP-45 | arm\_delay\_s | 10 | 5 | 30 | s | From starter out |
| SP-46 | oil\_trip\_kpa | 140 | 100 | 200 | kPa | Genset OEM limit 138 |
| SP-47 | oil\_trip\_s | 2 | 0.5 | 10 | s |   |
| SP-48 | coolant\_trip\_c | 107 | 95 | 112 | °C |   |
| SP-49 | coolant\_trip\_s | 2 | 0.5 | 10 | s |   |
| SP-50 | overspeed\_rpm | 1980 | 1890 | 2070 | rpm | 110 % |
| SP-51 | overspeed\_s | 0.2 | 0.1 | 1 | s |   |
| SP-52 | underspeed\_rpm | 1500 | 1200 | 1700 | rpm |   |
| SP-53 | underspeed\_s | 1 | 0.5 | 5 | s |   |
| SP-54 | v\_trip\_lo | 187 | 170 | 200 | V L-L | 208 V -10 % |
| SP-55 | v\_trip\_hi | 229 | 216 | 240 | V L-L | 208 V +10 % |
| SP-56 | f\_trip\_lo | 57 | 55 | 59 | Hz |   |
| SP-57 | f\_trip\_hi | 63 | 61 | 65 | Hz |   |

… (11 more rows in the original file)

**Sheet: Revisions**

| Revisions |   |   |   |
|---|---|---|---|
| LRMP-SL-0612 rev C   2026-09-09   HPT-60 / PCM-4   R. Brown |   |   |   |
| Rev | Date | By | Change |
| A | 2026-06-22 | R. Brown | First issue, from LRMP-SL-0533 (HPT-45) |
| B | 2026-07-27 | R. Brown | Quiet hours added. Feeder F4 added. Meters moved from CAN2 to RS-485 |
| C | 2026-09-09 | R. Brown | SP-10 15 to 8 s and SP-37 95 to 92 % after the Skookum Butte camp. Top-up (SP-06, SP-07) added. Min and max filled in for all rows |

## batt\_heater.c

[Open the file](inputs/batt_heater.c) · C file, 4 KB

```
/*
 * batt_heater.c   HPT-45 / HPT-60 battery enclosure heater
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0587 rev B    Setpoints: LRMP-SL-0587 rev B
 *
 * 2026-02-11  R. Brown    first release
 * 2026-03-03  T. Johnston BH-14: fan ran on after a thermostat trip, now tied to contactor (4.3)
 * 2026-05-19  R. Brown    range check on setpoints, HMI writes were not being checked
 */
#include "batt_heater.h"

#include <stddef.h>

/* ---- setpoint table: SP number order, values from LRMP-SL-0587 ------------ */

typedef struct {
    size_t offset;
    float  def;
    float  min;
    float  max;
} bh_sp_row_t;

#define BH_SP(member, def, min, max)  { offsetof(bh_params_t, member), (def), (min), (max) }

static const bh_sp_row_t bh_sp[] = {
    BH_SP(t_on_c,         4.0f,   0.0f,  10.0f),    /* SP-01 */
    BH_SP(t_off_c,        9.0f,   5.0f,  20.0f),    /* SP-02 */
    BH_SP(soc_min_pct,   12.0f,   8.0f,  40.0f),    /* SP-03 */
    BH_SP(on_delay_s,    30.0f,   1.0f, 300.0f),    /* SP-04 */
    BH_SP(fan_run_on_s,  90.0f,  30.0f, 600.0f),    /* SP-05 */
    BH_SP(no_rise_s,   1200.0f, 300.0f, 3600.0f),   /* SP-06 */
    BH_SP(no_rise_c,      1.5f,   0.5f,   5.0f),    /* SP-07 */
};

#define BH_SP_COUNT  (sizeof bh_sp / sizeof bh_sp[0])

/* ---- helpers -------------------------------------------------------------- */

/* On-delay. True once cond has held for limit_s without a break. */
static bool bh_on_delay(uint32_t *acc_ms, bool cond, uint32_t dt_ms, float limit_s)
{
    if (!cond) {
        *acc_ms = 0u;
        return false;
    }
    if (*acc_ms < UINT32_MAX - dt_ms) {
        *acc_ms += dt_ms;
    }
    return (float)*acc_ms >= limit_s * 1000.0f;
}

static void bh_enter(bh_t *m, bh_state_t next)
{
    m->state = next;
    m->state_ms = 0u;
    m->delay_ms = 0u;
}

/* ---- public --------------------------------------------------------------- */

void batt_heater_defaults(bh_params_t *p)
{
    for (size_t i = 0u; i < BH_SP_COUNT; i++) {
        *(float *)((char *)p + bh_sp[i].offset) = bh_sp[i].def;
    }
}

int batt_heater_check_params(const bh_params_t *p)
{
    for (size_t i = 0u; i < BH_SP_COUNT; i++) {
        float v = *(const float *)((const char *)p + bh_sp[i].offset);
        if (!(v >= bh_sp[i].min && v <= bh_sp[i].max)) {    /* written this way round so NaN fails */
            return (int)i + 1;
        }
    }
    return 0;
}

void batt_heater_init(bh_t *m, const bh_params_t *p)
{
    *m = (bh_t){ 0 };
    m->p = *p;
    bh_enter(m, BH_IDLE);
}

void batt_heater_step(bh_t *m, const bh_in_t *in, bh_out_t *out)
{
    const bh_params_t *p = &m->p;
    bool supply_ok = in->soc_pct >= p->soc_min_pct || in->gen_online;    /* 4.1 */

    m->state_ms += in->dt_ms;

    /* 5.1 thermostat trip: any state, no delay */
    if (!in->tstat_ok && m->state != BH_FAULT) {
        m->faults |= BH_FLT_TSTAT;
        bh_enter(m, BH_FAULT);
    }

    switch (m->state) {

    case BH_IDLE:                                                        /* 4.2 */
        if (bh_on_delay(&m->delay_ms, in->cell_min_c <= p->t_on_c && supply_ok,
                        in->dt_ms, p->on_delay_s)) {
            m->t_start_c = in->cell_min_c;
            bh_enter(m, BH_HEAT);
        }
        break;

    case BH_HEAT:                                                        /* 4.3 */
        if (in->cell_min_c >= p->t_off_c || !supply_ok) {
            bh_enter(m, BH_RUN_ON);
        } else if ((float)m->state_ms >= p->no_rise_s * 1000.0f &&
                   in->cell_min_c < m->t_start_c + p->no_rise_c) {       /* 5.2 element open */
            m->faults |= BH_FLT_NO_RISE;
            bh_enter(m, BH_FAULT);
        }
        break;

    case BH_RUN_ON:                                                      /* 4.4 */
        if ((float)m->state_ms >= p->fan_run_on_s * 1000.0f) {
            bh_enter(m, BH_IDLE);
        }
        break;

    case BH_FAULT:                                                       /* 5.3 */
        if (in->fault_reset && in->tstat_ok) {
            m->faults = 0u;
            bh_enter(m, BH_IDLE);
        }
        break;

    default:
        bh_enter(m, BH_FAULT);
        break;
    }

    out->heater_cmd = (m->state == BH_HEAT);
    out->fan_cmd    = (m->state == BH_HEAT || m->state == BH_RUN_ON);
    out->state      = m->state;
    out->faults     = m->faults;
}
```

## bench.c

[Open the file](inputs/bench.c) · C file, 11 KB

```
/*
 * bench.c   HPT-60 host bench for genload
 *
 * Runs genload_step() at 100 ms against a simple trailer model (battery, PCS,
 * genset, KG, feeders) for every case in the case file.
 *
 *   gcc -std=c99 -Wall -Wextra -o bench bench.c genload.c -lm
 *   ./bench camp_profile_2026-08-14.csv cases.csv
 *
 * Writes bench_log.csv      a row at every discrete output / state change and every 15 min
 *        bench_summary.csv  one row per case
 *
 * Case file items (case,t_s,item,value). Rows at t_s = 0 set up the case.
 *   start_min    clock at t = 0, minutes after midnight
 *   duration_s   length of run
 *   soc          battery SOC, %
 *   coolant      engine coolant, C
 *   mode         0 OFF, 1 AUTO, 2 HAND
 *   fail_cranks  number of crank attempts from now on that will not fire
 *   oil_loss     1 = oil pressure collapses
 *   no_sync      1 = PCS never reports in sync
 *   kg_weld      1 = KG will not open
 *   estop        1 = pressed
 *   reset        1 = reset button held
 *   add_f1..4    kW added to the profile on that feeder
 *
 * L. Taylor  2026-09-10  from the HPT-45 bench; feeders, KG weld and E-stop added
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "genload.h"

#define DT_MS      100u
#define DT_S       0.1
#define DAY_MIN    1440
#define MAX_EV     400
#define LOG_S      900

#define BATT_KWH   115.0
#define PCS_EFF    0.96
#define PV_EFF     0.97
#define AMBIENT_C  18.0

typedef struct { double feeder[GL_NFEEDERS]; double pv; } prof_t;
typedef struct { char cs[8]; long t_s; char item[16]; double val; } ev_t;

typedef struct {
    double soc, pcs_act, coolant, rpm, oil;
    double crank_t, run_t, sync_t;
    double add[GL_NFEEDERS];
    bool   firing, kg_closed, crank_prev;
    int    fail_cranks;
    bool   this_crank_fails;
    bool   oil_loss, no_sync, kg_weld, estop, reset;
    int    mode, start_min;
    long   duration_s;
} plant_t;

static prof_t prof[DAY_MIN];
static ev_t   ev[MAX_EV];
static int    n_ev;

static const char *st_name[] = { "OFF", "PREHEAT", "CRANK", "REST", "WARMUP", "SYNC",
    "ONLINE", "UNLOAD", "COOLDOWN", "STOPPING", "LOCKOUT" };
static const char *rs_name[] = { "-", "HAND", "SOC", "LOAD", "TOPUP" };

static void die(const char *msg, const char *arg)
{
    fprintf(stderr, "bench: %s %s\n", msg, arg);
    exit(1);
}

static void read_profile(const char *fn)
{
    char ln[256];
    int n = 0;
    FILE *f = fopen(fn, "r");
    if (!f) die("cannot open", fn);
    while (fgets(ln, sizeof ln, f)) {
        int hh, mm;
        prof_t r;
        if (sscanf(ln, "%*d-%*d-%*d %d:%d,%lf,%lf,%lf,%lf,%lf", &hh, &mm, &r.feeder[0],
                   &r.feeder[1], &r.feeder[2], &r.feeder[3], &r.pv) == 7) {
            prof[hh * 60 + mm] = r;
            n++;
        }
    }
    fclose(f);
    if (n != DAY_MIN) die("profile needs 1440 rows:", fn);
}

static void read_cases(const char *fn)
{
    char ln[256];
    FILE *f = fopen(fn, "r");
    if (!f) die("cannot open", fn);
    while (fgets(ln, sizeof ln, f) && n_ev < MAX_EV) {
        ev_t *e = &ev[n_ev];
        if (sscanf(ln, "%7[^,],%ld,%15[^,],%lf", e->cs, &e->t_s, e->item, &e->val) == 4) n_ev++;
    }
    fclose(f);
}

static void apply(plant_t *pl, const ev_t *e)
{
    const char *s = e->item;
    if      (!strcmp(s, "start_min"))   pl->start_min = (int)e->val;
    else if (!strcmp(s, "duration_s"))  pl->duration_s = (long)e->val;
    else if (!strcmp(s, "soc"))         pl->soc = e->val;
    else if (!strcmp(s, "coolant"))     pl->coolant = e->val;
    else if (!strcmp(s, "mode"))        pl->mode = (int)e->val;
    else if (!strcmp(s, "fail_cranks")) pl->fail_cranks = (int)e->val;
    else if (!strcmp(s, "oil_loss"))    pl->oil_loss = e->val > 0.5;
    else if (!strcmp(s, "no_sync"))     pl->no_sync = e->val > 0.5;
    else if (!strcmp(s, "kg_weld"))     pl->kg_weld = e->val > 0.5;
    else if (!strcmp(s, "estop"))       pl->estop = e->val > 0.5;
    else if (!strcmp(s, "reset"))       pl->reset = e->val > 0.5;
    else if (!strncmp(s, "add_f", 5) && s[5] >= '1' && s[5] <= '4') pl->add[s[5] - '1'] = e->val;
    else die("unknown item", s);
}

static double lerp_clamp(double x, double x0, double y0, double x1, double y1)
{
    if (x <= x0) return y0;
    if (x >= x1) return y1;
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0);
}

static double chg_lim(double soc) { return soc >= 99.5 ? 0.0 : lerp_clamp(soc, 88.0, 45.0, 96.0, 6.0); }
static double dis_lim(double soc) { return soc <= 5.0 ? 0.0 : lerp_clamp(soc, 6.0, 15.0, 20.0, 60.0); }

/* advance the trailer by one scan using the commands from the previous scan */
static void plant_step(plant_t *pl, const gl_out_t *o, const prof_t *pr, gl_in_t *in)
{
    double load = 0.0, batt, pv, room;
    unsigned i;

    for (i = 0; i < GL_NFEEDERS; i++) {
        double kw = o->feeder_cmd[i] ? pr->feeder[i] + pl->add[i] : 0.0;
        in->feeder_kw[i] = (float)kw;
        load += kw;
    }

    /* engine */
    if (o->crank_cmd && !pl->crank_prev) {
        pl->crank_t = 0.0;
        pl->this_crank_fails = pl->fail_cranks > 0;
        if (pl->fail_cranks > 0) pl->fail_cranks--;
    }
    pl->crank_prev = o->crank_cmd;
    if (o->crank_cmd) {
        pl->crank_t += DT_S;
        if (o->fuel_cmd && pl->crank_t >= 3.0 && !pl->this_crank_fails) pl->firing = true;
    }
    if (!o->fuel_cmd) pl->firing = false;
    if (pl->firing)        pl->rpm = fmin(1800.0, pl->rpm + 800.0 * DT_S);
    else if (o->crank_cmd) pl->rpm = fmax(180.0, pl->rpm - 220.0 * DT_S);
    else                   pl->rpm = fmax(0.0, pl->rpm - 220.0 * DT_S);
    pl->run_t = pl->rpm >= 1790.0 ? pl->run_t + DT_S : 0.0;
    pl->oil += ((pl->rpm > 500.0 && !pl->oil_loss ? 345.0 : 0.0) - pl->oil) * 0.08;
    if (pl->rpm > 500.0) pl->coolant += (84.0 - pl->coolant) * DT_S / 600.0;
    else                 pl->coolant += (AMBIENT_C - pl->coolant) * DT_S / 14400.0;

    /* PCS sync check and KG */
    pl->sync_t = o->sync_req && pl->run_t > 0.0 && !pl->no_sync ? pl->sync_t + DT_S : 0.0;
    if (o->kg_cmd) pl->kg_closed = true;
    else if (!pl->kg_weld) pl->kg_closed = false;

    /* power balance: KG open, PCS carries the bus; KG closed, PCS follows its setpoint */
    if (pl->kg_closed) pl->pcs_act += (o->pcs_chg_kw - pl->pcs_act) * 0.3;
    else               pl->pcs_act = -load;
    in->gen_kw = pl->kg_closed ? (float)(load + pl->pcs_act) : 0.0f;

    batt = pl->pcs_act >= 0.0 ? pl->pcs_act * PCS_EFF : pl->pcs_act / PCS_EFF;
    room = fmax(0.0, chg_lim(pl->soc) - batt);
    pv = fmin(pr->pv * PV_EFF, room);
    pl->soc += (batt + pv) * DT_S / 3600.0 / BATT_KWH * 100.0;
    pl->soc = fmax(0.0, fmin(100.0, pl->soc));

    in->soc_pct        = (float)pl->soc;
    in->bms_chg_lim_kw = (float)chg_lim(pl->soc);
    in->bms_dis_lim_kw = (float)dis_lim(pl->soc);
    in->gen_rpm        = (float)pl->rpm;
    in->gen_oil_kpa    = (float)pl->oil;
    in->gen_coolant_c  = (float)pl->coolant;
    in->gen_volts      = pl->rpm > 1000.0 ? (float)(208.0 * pl->rpm / 1800.0) : 0.0f;
    in->gen_hz         = pl->rpm > 1000.0 ? (float)(pl->rpm / 30.0) : 0.0f;
    in->pcs_in_sync    = pl->sync_t >= 6.0;
    in->kg_aux         = pl->kg_closed;
    in->estop_ok       = !pl->estop;
    in->fault_reset    = pl->reset;
    in->mode           = (gl_mode_t)pl->mode;
    in->dt_ms          = DT_MS;
}

static void log_row(FILE *f, const char *cs, double t, int start_min, const gl_in_t *in, const gl_out_t *o)
{
    long c = ((long)start_min * 60 + (long)(t + 0.001)) % 86400;
    double load = in->feeder_kw[0] + in->feeder_kw[1] + in->feeder_kw[2] + in->feeder_kw[3];
    fprintf(f, "%s,%.1f,%02ld:%02ld:%02ld,%s,%s,0x%04X,%d,%d,%d,%d,%d,%d%d%d%d,%.1f,%.1f,%.1f,%.2f\n",
            cs, t, c / 3600, c / 60 % 60, c % 60, st_name[o->state], rs_name[o->start_reason],
            (unsigned)o->faults, o->glow_cmd, o->fuel_cmd, o->crank_cmd, o->sync_req, o->kg_cmd,
            o->feeder_cmd[0], o->feeder_cmd[1], o->feeder_cmd[2], o->feeder_cmd[3],
            o->pcs_chg_kw, in->gen_kw, load, in->soc_pct);
}

static bool changed(const gl_out_t *a, const gl_out_t *b)
{
    return a->state != b->state || a->faults != b->faults || a->glow_cmd != b->glow_cmd ||
           a->fuel_cmd != b->fuel_cmd || a->crank_cmd != b->crank_cmd || a->sync_req != b->sync_req ||
           a->kg_cmd != b->kg_cmd || a->feeder_cmd[0] != b->feeder_cmd[0] ||
           a->feeder_cmd[1] != b->feeder_cmd[1] || a->feeder_cmd[2] != b->feeder_cmd[2] ||
           a->feeder_cmd[3] != b->feeder_cmd[3];
}

static void run_case(const char *cs, const gl_params_t *p, FILE *flog, FILE *fsum)
{
    static gl_t gl;
    plant_t  pl;
    gl_in_t  in;
    gl_out_t out, prev;
    long n, steps;
    int i, starts = 0, cranks = 0;
    unsigned k;
    double kwh = 0.0, run_s = 0.0, soc_min = 100.0, gen_max = 0.0, off_s[GL_NFEEDERS] = { 0 };

    memset(&pl, 0, sizeof pl);
    memset(&in, 0, sizeof in);
    memset(&out, 0, sizeof out);
    memset(&prev, 0, sizeof prev);
    pl.coolant = AMBIENT_C;
    pl.mode = GL_MODE_AUTO;
    for (i = 0; i < n_ev; i++)
        if (!strcmp(ev[i].cs, cs) && ev[i].t_s == 0) apply(&pl, &ev[i]);

    genload_init(&gl, p);
    steps = pl.duration_s * 10;
    for (n = 0; n < steps; n++) {
        double t = n * DT_S;
        int tod = (int)((pl.start_min + n / 600) % DAY_MIN);
        if (n > 0 && n % 10 == 0)
            for (i = 0; i < n_ev; i++)
                if (!strcmp(ev[i].cs, cs) && ev[i].t_s == n / 10) apply(&pl, &ev[i]);
        in.tod_min = (uint16_t)tod;
        plant_step(&pl, &out, &prof[tod], &in);
        genload_step(&gl, &in, &out);

        if (n == 0 || changed(&out, &prev) || n % (LOG_S * 10) == 0)
            log_row(flog, cs, t, pl.start_min, &in, &out);
        if (out.state == GL_WARMUP && prev.state == GL_CRANK) starts++;
        if (out.crank_cmd && !prev.crank_cmd) cranks++;
        if (out.fuel_cmd) run_s += DT_S;
        kwh += in.gen_kw * DT_S / 3600.0;
        if (in.gen_kw > gen_max) gen_max = in.gen_kw;
        if (in.soc_pct < soc_min) soc_min = in.soc_pct;
        for (k = 0; k < GL_NFEEDERS; k++) if (!out.feeder_cmd[k]) off_s[k] += DT_S;
        prev = out;
    }
    fprintf(fsum, "%s,%d,%d,%.2f,%.1f,%.1f,%.2f,%.2f,%.1f,%.1f,%.1f,%.1f,%s,0x%04X\n", cs, cranks, starts,
            run_s / 3600.0, kwh, gen_max, soc_min, in.soc_pct, off_s[0] / 60.0, off_s[1] / 60.0,
            off_s[2] / 60.0, off_s[3] / 60.0, st_name[out.state], (unsigned)out.faults);
}

int main(int argc, char **argv)
{
    gl_params_t p;
    FILE *flog, *fsum;
    int i, rc;

    if (argc != 3) die("usage: bench <profile.csv>", "<cases.csv>");
    read_profile(argv[1]);
    read_cases(argv[2]);

    genload_defaults(&p);
    rc = genload_check_params(&p);
    printf("default setpoints: %s (%d)\n", rc == 0 ? "in range" : "OUT OF RANGE", rc);

    flog = fopen("bench_log.csv", "w");
    fsum = fopen("bench_summary.csv", "w");
    if (!flog || !fsum) die("cannot write", "output files");
    fprintf(flog, "case,t_s,clock,state,start_reason,faults,glow,fuel,crank,sync_req,kg_cmd,"
                  "feeders_F1F2F3F4,pcs_chg_kw,gen_kw,load_kw,soc_pct\n");
    fprintf(fsum, "case,cranks,starts,fuel_on_h,gen_kwh,gen_max_kw,soc_min,soc_end,"
                  "f1_off_min,f2_off_min,f3_off_min,f4_off_min,end_state,end_faults\n");
    for (i = 0; i < n_ev; i++)
        if (i == 0 || strcmp(ev[i].cs, ev[i - 1].cs)) {
            run_case(ev[i].cs, &p, flog, fsum);
            printf("%s done\n", ev[i].cs);
        }
    fclose(flog);
    fclose(fsum);
    return 0;
}
```

## camp\_profile\_2026-08-14.csv

[Open the file](inputs/camp_profile_2026-08-14.csv) · CSV table, 53 KB

| time | f1\_kw | f2\_kw | f3\_kw | f4\_kw | pv\_kw |
|---|---|---|---|---|---|
| 2026-08-14 00:00 | 2.6 | 4.2 | 2.8 | 0.4 | 0.0 |
| 2026-08-14 00:01 | 2.5 | 4.1 | 2.8 | 0.4 | 0.0 |
| 2026-08-14 00:02 | 2.6 | 3.8 | 2.9 | 0.4 | 0.0 |
| 2026-08-14 00:03 | 2.6 | 3.9 | 2.9 | 0.3 | 0.0 |
| 2026-08-14 00:04 | 2.5 | 3.8 | 2.7 | 0.3 | 0.0 |
| 2026-08-14 00:05 | 2.4 | 3.8 | 2.5 | 0.3 | 0.0 |
| 2026-08-14 00:06 | 2.5 | 4.3 | 2.4 | 0.4 | 0.0 |
| 2026-08-14 00:07 | 2.4 | 4.5 | 2.6 | 0.4 | 0.0 |
| 2026-08-14 00:08 | 2.5 | 4.4 | 2.8 | 0.3 | 0.0 |
| 2026-08-14 00:09 | 2.5 | 4.5 | 2.2 | 0.3 | 0.0 |
| 2026-08-14 00:10 | 2.7 | 4.4 | 2.1 | 0.3 | 0.0 |
| 2026-08-14 00:11 | 2.7 | 4.5 | 2.0 | 0.2 | 0.0 |
| 2026-08-14 00:12 | 2.5 | 4.4 | 1.9 | 0.2 | 0.0 |
| 2026-08-14 00:13 | 2.6 | 4.4 | 2.0 | 0.2 | 0.0 |
| 2026-08-14 00:14 | 2.5 | 4.3 | 1.8 | 0.2 | 0.0 |
| 2026-08-14 00:15 | 2.7 | 4.3 | 1.9 | 0.2 | 0.0 |
| 2026-08-14 00:16 | 2.9 | 4.1 | 1.9 | 0.2 | 0.0 |
| 2026-08-14 00:17 | 2.8 | 4.5 | 2.0 | 0.2 | 0.0 |
| 2026-08-14 00:18 | 2.7 | 4.3 | 2.0 | 0.2 | 0.0 |
| 2026-08-14 00:19 | 2.7 | 1.4 | 1.9 | 0.2 | 0.0 |
| 2026-08-14 00:20 | 2.8 | 1.5 | 1.7 | 0.2 | 0.0 |
| 2026-08-14 00:21 | 2.9 | 1.5 | 1.7 | 0.3 | 0.0 |
| 2026-08-14 00:22 | 2.7 | 1.2 | 2.8 | 0.5 | 0.0 |
| 2026-08-14 00:23 | 2.7 | 1.5 | 2.8 | 0.3 | 0.0 |
| 2026-08-14 00:24 | 2.8 | 1.3 | 2.8 | 0.4 | 0.0 |
| 2026-08-14 00:25 | 2.8 | 1.3 | 2.7 | 0.4 | 0.0 |
| 2026-08-14 00:26 | 2.8 | 1.3 | 3.0 | 0.4 | 0.0 |
| 2026-08-14 00:27 | 2.7 | 1.2 | 3.1 | 0.6 | 0.0 |
| 2026-08-14 00:28 | 2.8 | 1.2 | 2.9 | 0.5 | 0.0 |
| 2026-08-14 00:29 | 2.7 | 1.3 | 2.9 | 0.5 | 0.0 |
| 2026-08-14 00:30 | 2.6 | 1.4 | 2.9 | 0.6 | 0.0 |
| 2026-08-14 00:31 | 2.6 | 1.4 | 2.4 | 0.7 | 0.0 |
| 2026-08-14 00:32 | 2.6 | 1.4 | 2.3 | 0.8 | 0.0 |
| 2026-08-14 00:33 | 2.6 | 1.3 | 2.3 | 0.9 | 0.0 |
| 2026-08-14 00:34 | 2.6 | 4.2 | 2.3 | 0.7 | 0.0 |
| 2026-08-14 00:35 | 2.7 | 4.0 | 2.1 | 0.8 | 0.0 |
| 2026-08-14 00:36 | 2.6 | 4.2 | 2.3 | 0.7 | 0.0 |
| 2026-08-14 00:37 | 2.6 | 4.5 | 2.3 | 0.7 | 0.0 |
| 2026-08-14 00:38 | 2.7 | 4.8 | 2.3 | 0.7 | 0.0 |
| 2026-08-14 00:39 | 2.8 | 4.7 | 2.3 | 0.8 | 0.0 |
| 2026-08-14 00:40 | 2.9 | 4.7 | 2.1 | 0.7 | 0.0 |
| 2026-08-14 00:41 | 2.9 | 4.7 | 2.2 | 0.7 | 0.0 |
| 2026-08-14 00:42 | 3.0 | 4.6 | 1.9 | 0.8 | 0.0 |
| 2026-08-14 00:43 | 2.8 | 4.7 | 1.8 | 0.7 | 0.0 |
| 2026-08-14 00:44 | 2.8 | 4.7 | 2.5 | 0.7 | 0.0 |
| 2026-08-14 00:45 | 2.8 | 4.7 | 2.8 | 0.7 | 0.0 |
| 2026-08-14 00:46 | 2.7 | 4.7 | 2.8 | 0.7 | 0.0 |
| 2026-08-14 00:47 | 2.8 | 4.7 | 2.3 | 0.7 | 0.0 |
| 2026-08-14 00:48 | 2.8 | 4.4 | 2.4 | 0.7 | 0.0 |
| 2026-08-14 00:49 | 2.9 | 4.5 | 2.4 | 0.7 | 0.0 |
| 2026-08-14 00:50 | 2.9 | 4.4 | 2.4 | 0.8 | 0.0 |
| 2026-08-14 00:51 | 2.9 | 4.4 | 2.5 | 0.8 | 0.0 |
| 2026-08-14 00:52 | 2.9 | 4.4 | 2.3 | 0.9 | 0.0 |
| 2026-08-14 00:53 | 2.9 | 1.3 | 1.8 | 0.9 | 0.0 |
| 2026-08-14 00:54 | 2.9 | 1.2 | 2.0 | 0.9 | 0.0 |
| 2026-08-14 00:55 | 2.7 | 1.1 | 1.9 | 0.8 | 0.0 |
| 2026-08-14 00:56 | 2.6 | 1.4 | 1.8 | 0.7 | 0.0 |
| 2026-08-14 00:57 | 2.5 | 1.4 | 1.7 | 0.7 | 0.0 |
| 2026-08-14 00:58 | 2.5 | 1.5 | 1.7 | 0.6 | 0.0 |

… (1,381 more rows in the original file)

## cases.csv

[Open the file](inputs/cases.csv) · CSV table, 1 KB

| case | t\_s | item | value |
|---|---|---|---|
| C1 | 0 | start\_min | 360 |
| C1 | 0 | duration\_s | 86400 |
| C1 | 0 | soc | 58 |
| C2 | 0 | start\_min | 840 |
| C2 | 0 | duration\_s | 14400 |
| C2 | 0 | soc | 37 |
| C2 | 0 | fail\_cranks | 99 |
| C2 | 9600 | fail\_cranks | 0 |
| C2 | 9600 | reset | 1 |
| C2 | 9602 | reset | 0 |
| C3 | 0 | start\_min | 1080 |
| C3 | 0 | duration\_s | 9000 |
| C3 | 0 | soc | 72 |
| C3 | 0 | fail\_cranks | 1 |
| C3 | 600 | add\_f4 | 20 |
| C3 | 1500 | add\_f4 | 0 |
| C4 | 0 | start\_min | 600 |
| C4 | 0 | duration\_s | 5400 |
| C4 | 0 | soc | 34 |
| C4 | 0 | coolant | 55 |
| C4 | 3000 | oil\_loss | 1 |
| C4 | 3060 | oil\_loss | 0 |
| C4 | 3600 | reset | 1 |
| C4 | 3602 | reset | 0 |
| C5 | 0 | start\_min | 570 |
| C5 | 0 | duration\_s | 2400 |
| C5 | 0 | soc | 34 |
| C5 | 0 | no\_sync | 1 |
| C6 | 0 | start\_min | 780 |
| C6 | 0 | duration\_s | 3600 |
| C6 | 0 | soc | 66 |
| C6 | 0 | mode | 0 |
| C6 | 120 | mode | 2 |
| C6 | 1700 | kg\_weld | 1 |
| C6 | 1800 | mode | 0 |
| C6 | 2100 | kg\_weld | 0 |
| C6 | 2700 | reset | 1 |
| C6 | 2702 | reset | 0 |
| C7 | 0 | start\_min | 900 |
| C7 | 0 | duration\_s | 3600 |
| C7 | 0 | soc | 33 |
| C7 | 1500 | estop | 1 |
| C7 | 1560 | reset | 1 |
| C7 | 1562 | reset | 0 |
| C7 | 1600 | estop | 0 |
| C7 | 1650 | reset | 1 |
| C7 | 1652 | reset | 0 |
| C8 | 0 | start\_min | 1275 |
| C8 | 0 | duration\_s | 10800 |
| C8 | 0 | soc | 45 |
| C8 | 0 | coolant | 70 |
| C8 | 2880 | mode | 2 |
| C8 | 4200 | mode | 1 |

## genload.h

[Open the file](inputs/genload.h) · H file, 6 KB

```
/*
 * genload.h   HPT-60 generator and load management
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0612 rev C
 * Signals and setpoints: LRMP-SL-0612 rev C
 *
 * 2026-09-09  R. Brown   interface frozen for HPT-60 (io_scan and HMI build against this)
 */
#ifndef GENLOAD_H
#define GENLOAD_H

#include <stdbool.h>
#include <stdint.h>

#define GL_NFEEDERS   4u        /* index 0..3 = F1..F4 */

typedef enum {
    GL_MODE_OFF  = 0,
    GL_MODE_AUTO = 1,
    GL_MODE_HAND = 2
} gl_mode_t;

typedef enum {
    GL_OFF = 0,
    GL_PREHEAT,
    GL_CRANK,
    GL_REST,
    GL_WARMUP,
    GL_SYNC,
    GL_ONLINE,
    GL_UNLOAD,
    GL_COOLDOWN,
    GL_STOPPING,
    GL_LOCKOUT
} gl_state_t;

typedef enum {
    GL_START_NONE = 0,
    GL_START_HAND,
    GL_START_SOC,
    GL_START_LOAD,
    GL_START_TOPUP
} gl_start_t;

/* fault word, latched until reset */
#define GL_FLT_ESTOP          0x0001u
#define GL_FLT_OVERCRANK      0x0002u
#define GL_FLT_LOW_OIL        0x0004u
#define GL_FLT_HIGH_COOLANT   0x0008u
#define GL_FLT_OVERSPEED      0x0010u
#define GL_FLT_LOSS_OF_SPEED  0x0020u
#define GL_FLT_VOLT_FREQ      0x0040u
#define GL_FLT_SYNC_TIMEOUT   0x0080u
#define GL_FLT_KG_FAIL_CLOSE  0x0100u
#define GL_FLT_KG_FAIL_OPEN   0x0200u

typedef struct {
    uint32_t  dt_ms;                    /* time since last call, 100 nominal */
    uint16_t  tod_min;                  /* local time of day, 0..1439 */
    gl_mode_t mode;
    bool      estop_ok;
    bool      fault_reset;
    float     soc_pct;
    float     bms_chg_lim_kw;
    float     bms_dis_lim_kw;
    float     feeder_kw[GL_NFEEDERS];
    bool      pcs_in_sync;
    bool      kg_aux;
    float     gen_rpm;
    float     gen_oil_kpa;
    float     gen_coolant_c;
    float     gen_volts;
    float     gen_hz;
    float     gen_kw;
} gl_in_t;

typedef struct {
    bool       glow_cmd;
    bool       fuel_cmd;
    bool       crank_cmd;
    bool       sync_req;
    bool       kg_cmd;
    bool       feeder_cmd[GL_NFEEDERS];
    float      pcs_chg_kw;              /* + charge, - discharge */
    gl_state_t state;
    gl_start_t start_reason;            /* reason for the latest start */
    uint16_t   faults;
} gl_out_t;

/* Setpoints, in SP number order. All float: they map 1:1 onto the HMI register block. */
typedef struct {
    float soc_start_pct;        /* SP-01 */
    float soc_start_quiet_pct;  /* SP-02 */
    float soc_start_s;          /* SP-03 */
    float load_start_kw;        /* SP-04 */
    float load_start_s;         /* SP-05 */
    float topup_soc_pct;        /* SP-06 */
    float topup_start_min;      /* SP-07 */
    float quiet_start_min;      /* SP-08 */
    float quiet_end_min;        /* SP-09 */
    float preheat_s;            /* SP-10 */
    float preheat_skip_c;       /* SP-11 */
    float crank_max_s;          /* SP-12 */
    float crank_rest_s;         /* SP-13 */
    float crank_attempts;       /* SP-14 */
    float crank_disc_rpm;       /* SP-15 */
    float crank_inhibit_rpm;    /* SP-16 */
    float warmup_min_s;         /* SP-17 */
    float warmup_temp_c;        /* SP-18 */
    float warmup_max_s;         /* SP-19 */
    float warmup_fail_s;        /* SP-20 */
    float v_ok_lo;              /* SP-21 */
    float v_ok_hi;              /* SP-22 */
    float f_ok_lo;              /* SP-23 */
    float f_ok_hi;              /* SP-24 */
    float vf_ok_s;              /* SP-25 */
    float sync_dwell_s;         /* SP-26 */
    float sync_max_s;           /* SP-27 */
    float kg_time_s;            /* SP-28 */
    float gen_target_kw;        /* SP-29 */
    float gen_max_kw;           /* SP-30 */
    float pcs_chg_max_kw;       /* SP-31 */
    float pcs_dis_max_kw;       /* SP-32 */
    float assist_on_pct;        /* SP-33 */
    float assist_off_pct;       /* SP-34 */
    float chg_ramp_kw_s;        /* SP-35 */
    float min_run_min;          /* SP-36 */
    float soc_stop_pct;         /* SP-37 */
    float soc_stop_quiet_pct;   /* SP-38 */
    float load_stop_kw;         /* SP-39 */
    float stop_delay_s;         /* SP-40 */
    float unload_ramp_kw_s;     /* SP-41 */
    float unload_kw;            /* SP-42 */
    float unload_max_s;         /* SP-43 */
    float cooldown_s;           /* SP-44 */
    float arm_delay_s;          /* SP-45 */
    float oil_trip_kpa;         /* SP-46 */
    float oil_trip_s;           /* SP-47 */
    float coolant_trip_c;       /* SP-48 */
    float coolant_trip_s;       /* SP-49 */
    float overspeed_rpm;        /* SP-50 */
    float overspeed_s;          /* SP-51 */
    float underspeed_rpm;       /* SP-52 */
    float underspeed_s;         /* SP-53 */
    float v_trip_lo;            /* SP-54 */
    float v_trip_hi;            /* SP-55 */
    float f_trip_lo;            /* SP-56 */
    float f_trip_hi;            /* SP-57 */
    float vf_trip_s;            /* SP-58 */
    float bus_max_kw;           /* SP-59 */
    float shed_delay_s;         /* SP-60 */
    float shed_soc_f2_pct;      /* SP-61 */
    float shed_soc_f3_pct;      /* SP-62 */
    float shed_soc_f4_pct;      /* SP-63 */
    float shed_soc_s;           /* SP-64 */
    float restore_min_s;        /* SP-65 */
    float restore_dwell_s;      /* SP-66 */
    float restore_margin_kw;    /* SP-67 */
    float restore_hyst_pct;     /* SP-68 */
} gl_params_t;

/*
 * Module data. The application allocates one of these statically and only ever
 * passes its address. Members after p belong to the module author.
 */
typedef struct {
    gl_params_t p;
    /* TODO: working data */
} gl_t;

/* Fill p with the default column of the setpoint list. */
void genload_defaults(gl_params_t *p);

/* 0 if every setpoint is inside its min..max, else the SP number of the first one that is not. */
int  genload_check_params(const gl_params_t *p);

/* Power-up. Copies p. No output is valid until the first genload_step(). */
void genload_init(gl_t *m, const gl_params_t *p);

/* One scan. Writes every member of out on every call. */
void genload_step(gl_t *m, const gl_in_t *in, gl_out_t *out);

#endif /* GENLOAD_H */
```
