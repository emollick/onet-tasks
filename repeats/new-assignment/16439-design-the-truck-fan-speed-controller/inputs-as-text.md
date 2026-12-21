# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF650\_fan\_request\_curves\_r3.xlsx

[Open the file](inputs/CF650_fan_request_curves_r3.xlsx) · Excel workbook, 7 KB

**Sheet: Request curves**

| CF650 fan speed request curves, r3 |   |   |   |
|---|---|---|---|
| Soo-ah Kelley, Cooling Systems. Released 2026-06-04. From cell 2 heat balance, 36 C ambient, A/C on. |   |   |   |
| Fan rpm, not input rpm. Straight line between points, hold the end values. 0 = this system does not need the fan. |   |   |   |
| Coolant, C | Fan request, rpm | Intake manifold, C | Fan request, rpm |
| 92 | 0 | 60 | 0 |
| 94 | 600 | 64 | 600 |
| 97 | 1100 | 70 | 1200 |
| 100 | 1700 | 76 | 1900 |
| 103 | 2200 | 82 | 2500 |
| 106 | 2650 |   |   |
| Trans oil, C | Fan request, rpm | A/C head pressure, kPa gauge | Fan request, rpm |
| 108 | 0 | 1450 | 0 |
| 112 | 800 | 1700 | 600 |
| 118 | 1600 | 2000 | 1200 |
| 124 | 2300 | 2300 | 1600 |

**Sheet: Rules**

| Item | Rule |
|---|---|
| Arbitration | Highest request wins. Requests are not added together. |
| Falling temperature | Use the same curve moved 2 C lower, so the fan stays on a little longer on the way down. Applies to coolant, intake manifold and trans oil. The request must not move when the reading flips back and forth by one count. |
| Falling A/C pressure | Same idea, curve moved 100 kPa lower. |
| Compressor off | No A/C request, whatever the pressure reads. |
| Engine brake assist | Full fan when retarder torque has been 60 % or more for 2 s. Ends when it has been below 40 % for 5 s. Helps hold the truck on grade and the energy is free. |
| Full fan | The highest fan speed the drive can reach at the present input speed. |
| No request | Drive released. Fan idles at whatever the drag gives. |

**Sheet: Rev history**

| Rev | Date | By | Change |
|---|---|---|---|
| r1 | 2026-03-12 | SK | First issue from simulation |
| r2 | 2026-04-28 | SK | Trans oil curve moved up 3 C after Judy's team confirmed the new cooler |
| r3 | 2026-06-04 | SK | Coolant and intake manifold points from cell 2 test. Added falling rule for A/C pressure. |

## EFD660\_stand\_tests.xlsx

[Open the file](inputs/EFD660_stand_tests.xlsx) · Excel workbook, 9 KB

**Sheet: Run log**

| EFD-660 fan drive, component stand 3 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Drive s/n EFD660-B-0117, 660 mm 9-blade fan, stand air 24-27 C. Tested 2026-06-01 to 06-03, E. Schultz / P. Cooper |   |   |   |   |   |   |
| Traces are in EFD660\_step\_runs.csv (10 Hz). Every step run: 52 % duty, step to 37 %, hold, step back to 52 %. |   |   |   |   |   |   |
| Run | Date | Fan input speed, rpm | Step to 37 % at, s | Step back to 52 % at, s | Length, s | Comment |
| S01 | 2026-06-01 | 800 | 20 | 95 | 200 |   |
| S02 | 2026-06-01 | 1400 | 20 | 85 | 180 |   |
| S03 | 2026-06-01 | 1900 | 20 | 75 | 160 |   |
| S04 | 2026-06-02 | 2400 | 20 |   | 44 | Belt slipping from about 31 s, input speed falling. Stopped. Re-run as S05, do not use. |
| S05 | 2026-06-02 | 2400 | 20 | 65 | 140 | New belt, good run |
| S06 | 2026-06-03 | 2900 | 20 | 60 | 130 | Spot cooler on drive housing for the whole run. Stand limit is 2900 at the input. |
| S07 | 2026-06-03 | 1400 | 20 | 85 | 180 | Repeat of S02 to check for drift over the three days |
| Motor rpm in the trace is the stand motor. Stand pulleys are the truck pair, 1.15 : 1, so the motor stands in for the engine: fan input = 1.15 x motor rpm. |   |   |   |   |   |   |
| Fan speed is read from the drive's own Hall sensor through the production conditioning card. |   |   |   |   |   |   |

**Sheet: Steady sweep**

| Steady fan speed, rpm. Duty held until fan speed moved less than 5 rpm in 30 s. |   |   |   |   |   |
|---|---|---|---|---|---|
| Duty rising 5 to 95 %, checked falling at 35 / 50 / 65 %: within 12 rpm of rising. |   |   |   |   |   |
| Duty, % | Input 800 rpm | Input 1400 rpm | Input 1900 rpm | Input 2400 rpm | Input 2900 rpm |
| 5 | 767 | 1330 | 1787 | 2222 | 2641 |
| 10 | 765 | 1329 | 1784 | 2221 | 2638 |
| 15 | 754 | 1309 | 1755 | 2184 | 2597 |
| 20 | 730 | 1263 | 1696 | 2107 | 2505 |
| 25 | 702 | 1209 | 1621 | 2014 | 2389 |
| 30 | 670 | 1147 | 1535 | 1908 | 2264 |
| 35 | 631 | 1081 | 1441 | 1785 | 2123 |
| 40 | 597 | 1009 | 1341 | 1659 | 1972 |
| 45 | 553 | 928 | 1235 | 1525 | 1814 |
| 50 | 510 | 853 | 1123 | 1388 | 1646 |
| 55 | 467 | 773 | 1014 | 1250 | 1482 |
| 60 | 428 | 694 | 904 | 1116 | 1321 |
| 65 | 391 | 620 | 806 | 979 | 1170 |
| 70 | 350 | 545 | 707 | 864 | 1017 |
| 75 | 318 | 482 | 616 | 748 | 885 |
| 80 | 286 | 426 | 540 | 652 | 767 |
| 85 | 262 | 375 | 473 | 563 | 667 |
| 90 | 241 | 339 | 421 | 497 | 589 |
| 95 | 241 | 343 | 418 | 503 | 591 |

(1 chart on this sheet)

## EFD660\_step\_runs.csv

[Open the file](inputs/EFD660_step_runs.csv) · CSV table, 381 KB

| run | t\_s | motor\_rpm | fan\_in\_rpm | duty\_pct | fan\_rpm | hsg\_temp\_C |
|---|---|---|---|---|---|---|
| S01 | 0.0 | 695.5 | 800 | 52 | 489.5 | 69.0 |
| S01 | 0.1 | 695.75 | 800 | 52 | 493.1 | 68.8 |
| S01 | 0.2 | 695.5 | 800 | 52 | 486.4 | 68.9 |
| S01 | 0.3 | 695.875 | 800 | 52 | 494.6 | 69.3 |
| S01 | 0.4 | 694.375 | 799 | 52 | 493.5 | 69.0 |
| S01 | 0.5 | 694.5 | 799 | 52 | 492.2 | 69.3 |
| S01 | 0.6 | 693.875 | 798 | 52 | 491.6 | 69.0 |
| S01 | 0.7 | 693.625 | 798 | 52 | 497.5 | 68.9 |
| S01 | 0.8 | 694.0 | 798 | 52 | 494.6 | 69.0 |
| S01 | 0.9 | 693.375 | 797 | 52 | 492.5 | 69.0 |
| S01 | 1.0 | 693.75 | 798 | 52 | 494.0 | 69.1 |
| S01 | 1.1 | 693.0 | 797 | 52 | 492.9 | 69.0 |
| S01 | 1.2 | 692.0 | 796 | 52 | 489.4 | 68.8 |
| S01 | 1.3 | 692.5 | 796 | 52 | 494.4 | 69.1 |
| S01 | 1.4 | 691.625 | 795 | 52 | 490.6 | 68.9 |
| S01 | 1.5 | 692.5 | 796 | 52 | 495.2 | 69.1 |
| S01 | 1.6 | 691.625 | 795 | 52 | 492.6 | 69.3 |
| S01 | 1.7 | 691.75 | 796 | 52 | 495.2 | 69.3 |
| S01 | 1.8 | 692.125 | 796 | 52 | 494.5 | 69.3 |
| S01 | 1.9 | 691.875 | 796 | 52 | 494.9 | 69.2 |
| S01 | 2.0 | 692.5 | 796 | 52 | 487.2 | 69.0 |
| S01 | 2.1 | 692.25 | 796 | 52 | 495.9 | 69.5 |
| S01 | 2.2 | 693.375 | 797 | 52 | 496.0 | 69.0 |
| S01 | 2.3 | 694.0 | 798 | 52 | 492.1 | 68.9 |
| S01 | 2.4 | 693.375 | 797 | 52 | 491.9 | 69.2 |
| S01 | 2.5 | 694.125 | 798 | 52 | 493.9 | 69.2 |
| S01 | 2.6 | 693.875 | 798 | 52 | 490.4 | 68.9 |
| S01 | 2.7 | 692.375 | 796 | 52 | 487.2 | 68.8 |
| S01 | 2.8 | 691.125 | 795 | 52 | 493.8 | 69.1 |
| S01 | 2.9 | 691.5 | 795 | 52 | 495.6 | 69.1 |
| S01 | 3.0 | 691.25 | 795 | 52 | 493.4 | 69.1 |
| S01 | 3.1 | 692.5 | 796 | 52 | 489.0 | 69.3 |
| S01 | 3.2 | 691.75 | 796 | 52 | 497.4 | 69.2 |
| S01 | 3.3 | 691.0 | 795 | 52 | 490.1 | 69.2 |
| S01 | 3.4 | 691.75 | 796 | 52 | 489.5 | 69.3 |
| S01 | 3.5 | 691.875 | 796 | 52 | 490.2 | 69.1 |
| S01 | 3.6 | 692.125 | 796 | 52 | 495.9 | 69.2 |
| S01 | 3.7 | 692.75 | 797 | 52 | 493.2 | 69.4 |
| S01 | 3.8 | 692.875 | 797 | 52 | 494.5 | 69.1 |
| S01 | 3.9 | 692.0 | 796 | 52 | 490.2 | 69.2 |
| S01 | 4.0 | 692.25 | 796 | 52 | 497.2 | 69.0 |
| S01 | 4.1 | 693.75 | 798 | 52 | 492.1 | 69.5 |
| S01 | 4.2 | 693.375 | 797 | 52 | 494.8 | 69.2 |
| S01 | 4.3 | 693.5 | 798 | 52 | 495.8 | 69.1 |
| S01 | 4.4 | 694.125 | 798 | 52 | 498.5 | 69.2 |
| S01 | 4.5 | 693.25 | 797 | 52 | 491.5 | 69.2 |
| S01 | 4.6 | 693.375 | 797 | 52 | 491.4 | 68.9 |
| S01 | 4.7 | 693.125 | 797 | 52 | 495.6 | 69.1 |
| S01 | 4.8 | 693.875 | 798 | 52 | 490.6 | 69.1 |
| S01 | 4.9 | 693.25 | 797 | 52 | 486.9 | 69.0 |
| S01 | 5.0 | 692.0 | 796 | 52 | 487.6 | 69.2 |
| S01 | 5.1 | 691.875 | 796 | 52 | 495.9 | 69.1 |
| S01 | 5.2 | 692.75 | 797 | 52 | 497.6 | 69.3 |
| S01 | 5.3 | 692.625 | 797 | 52 | 494.9 | 69.1 |
| S01 | 5.4 | 691.75 | 795 | 52 | 493.9 | 68.8 |
| S01 | 5.5 | 691.25 | 795 | 52 | 495.1 | 69.0 |
| S01 | 5.6 | 690.25 | 794 | 52 | 488.2 | 69.1 |
| S01 | 5.7 | 690.0 | 794 | 52 | 489.8 | 69.3 |
| S01 | 5.8 | 689.125 | 793 | 52 | 496.4 | 69.2 |

… (10,281 more rows in the original file)

## Norvane\_EFD-660\_interface\_IS-2207r4.pdf

[Open the file](inputs/Norvane_EFD-660_interface_IS-2207r4.pdf) · PDF, 72 KB

```
--- page 1 of 2 ---
NORVANE FLUID DRIVES
EFD-660-12-K   Control interface sheet   IS-2207 rev 4   2026-04-17
Page 1
EFD-660 electronically controlled viscous fan drive
Customer part: Kellar Truck & Bus, CF650. 12 V coil, normally engaged, integral Hall speed sensor.
1. Control input
Item
Value
Note
Signal
PWM, low-side switched, 100 Hz
On-time in percent is called duty here
Sense
More duty = valve more closed = less fluid in the
working chamber = slower fan
Coil or wiring loss gives a fully engaged drive
Working range
5 % to 95 %
Below 5 % the card reads an open coil, above 95
% a short. 0 % is allowed with the engine stopped.
Fully engaged
12 % and below
Fully released
90 % and above
Fan still turns from drag, see section 3
Rate of change
20 % per second, max
Faster changes wear the valve seat and make the
fluid level hunt. A single jump of up to 5 points at a
mode change is acceptable.
2. Speed sensor
Item
Value
Output
6 pulses per fan revolution, open collector, pull-up 2.2 kohm to 5 V
Lowest usable speed
90 rpm
Noise after the Kellar conditioning card
about 5 rpm either side at steady speed
3. How the drive responds
Fan speed follows duty with a short transport delay (fluid moving between reservoir and working chamber) and then
close to a first-order lag. Both get shorter as input speed rises. Filling is faster than emptying, so the fan speeds up
more quickly than it slows down. The slope of fan speed against duty grows with input speed. Values depend on the
installation and should be taken from a stand test of the customer's fan.
After standing: fluid drains back into the working chamber when the engine is stopped, and the fan runs near full
speed at the next start. To pump it out, hold 95 % duty for 45 s from the start. This is a one-time action at each engine
start.
4. Power and slip heat
With fan speed Nfan and input speed Nin in rpm, and the 660 mm fan at 1.2 kg/m3 air:
Quantity
kW
Power into the air
C x Nfan³
Power taken from the engine
C x Nfan² x Nin
Slip heat in the drive
C x Nfan² x (Nin - Nfan)
C
1.013 x 10-9 kW/rpm3 (14.0 kW into the air at 2400 rpm fan)
Continuous slip heat limit: 3.0 kW. Up to 5.0 kW is allowed for 60 s at a time. Longer running above 3.0 kW breaks
down the fluid. Slip heat is highest when the fan turns at two thirds of input speed. At low input speeds the limit is never
reached.

--- page 2 of 2 ---
NORVANE FLUID DRIVES
EFD-660-12-K   Control interface sheet   IS-2207 rev 4   2026-04-17
Page 2
5. Mechanical limits
Item
Value
Input speed, continuous
3100 rpm
Input speed, up to 60 s
3400 rpm
Fan speed, max
3000 rpm
Housing temperature, continuous
120 C
```

## VC-CF650-117\_fan\_control\_targets\_revB.docx

[Open the file](inputs/VC-CF650-117_fan_control_targets_revB.docx) · Word document, 39 KB

Judy Jones, Vehicle Controls. Applies to the CF650 cab chassis and its school bus version, 6.7 L diesel, EFD-660 viscous fan drive, fan pulley ratio 1.15 : 1 (fan faster). Engine idles at 700 rpm and is governed at 2600 rpm. On grade with the engine brake on it can be pushed to 2800 rpm.

#### 1. Speed loop

The request is stepped with input speed held steady. Time runs from the step in the request, so the set-point slew in section 2 is included. "Settled" means within 40 rpm of the new request and staying there.

| **Fan input speed, rpm** | **Step, fan rpm (both directions)** | **Settled within, s** | **Overshoot, rpm, max** |
|--------------------------|-------------------------------------|-----------------------|-------------------------|
| 800                      | 400 to 650 and back                 | 22                    | 45                      |
| 1400                     | 600 to 900 and back                 | 18                    | 45                      |
| 1900                     | 800 to 1100 and back                | 15                    | 45                      |
| 2400                     | 1000 to 1300 and back               | 13                    | 45                      |
| 2900                     | 900 to 1200 and back                | 13                    | 45                      |

Gain margin at least 6 dB and phase margin at least 50 degrees at every one of these input speeds. Check them for both directions, with the steepest slope the steady sweep shows at that input speed and with one task period of extra delay.

#### 2. Set-point

Fan noise at pull-away was the main driver complaint on the old clutch. The set-point moves up no faster than 200 rpm/s and down no faster than 100 rpm/s. It never asks for a fan speed the drive cannot reach at the present input speed, high or low, and the integrator must not wind up when the duty is at a limit.

#### 3. Slip heat

The set-point must not rest where slip heat is above the continuous limit on the Norvane sheet. Passing through is fine. If the request lands inside that range, run at the top edge of it, since cooling comes first. Come back down only when the request is 100 rpm below the bottom edge. Cover input speeds up to 3220 rpm.

#### 4. Modes and faults

A signal counts as lost when its ok flag has been false for 2 s. Until then keep the last good value. A lost signal is back when its flag has been true for 5 s.

| **Condition**                   | **Action**                                                                                                                                                    |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Engine below 300 rpm            | Off. Duty 0 %, integrator cleared.                                                                                                                            |
| Engine passes 500 rpm after Off | Purge for 45 s as on the Norvane sheet. End it early if coolant is at 100 C or above, or intake manifold at 75 C or above.                                    |
| Fan speed lost                  | Open loop, duty from the steady sweep at the present input speed. Back to closed loop when it returns. Duty may not jump more than 5 points at either change. |
| Coolant lost                    | Request full fan, also during purge.                                                                                                                          |
| Intake manifold lost            | Substitute request of 1900 rpm.                                                                                                                               |
| Trans oil lost                  | Substitute request of 1600 rpm.                                                                                                                               |
| A/C pressure lost               | Substitute request of 1200 rpm while the compressor is on.                                                                                                    |
| Retarder lost                   | No engine brake assist.                                                                                                                                       |
| Engine speed lost               | Failsafe. Duty 5 %, drive fully engaged.                                                                                                                      |

#### 5. Grade loop

Run the finished controller over the 4 June grade loop (grade_loop_0604_onoff_clutch.csv), with fan speed from the drive model identified from the stand runs. The recorded temperatures go in as they are. They came from a truck with the old on/off clutch, so this shows the requests, modes and fan tracking and a first look at energy. It does not show what the temperatures would do with the new drive.

Give the energy the fan drive takes from the engine over the loop, new against old, in kWh. Count engine brake time (retarder_pct above 0) separately, because that energy costs no fuel. The old truck carries the same 660 mm fan and the same pulleys.

#### Revisions

| **Rev** | **Date**   | **Change**                                                     |
|---------|------------|----------------------------------------------------------------|
| A       | 2026-05-15 | First issue                                                    |
| B       | 2026-06-05 | Settling times revised after the stand tests. Section 5 added. |

## fan\_ctl.h

[Open the file](inputs/fan_ctl.h) · H file, 3 KB

```
/*----------------------------------------------------------------------------
 * fan_ctl.h   Fan speed control, electronic viscous fan drive
 * Kellar Truck & Bus, Vehicle Controls         Module FCTL, chassis ECU (CEC2)
 *
 * 2026-05-19  L. King   first issue for CF650 / EFD-660
 * 2026-06-02  L. King   split ac_comp_on out of the A/C pressure signal,
 *                       added FAN_SRC_DEFAULT
 *
 * Interface is frozen for the CF650 B-sample build. The scheduler and the
 * dash already use these names, so please leave this file as it is.
 *
 * Build:  C99, -Wall -Wextra clean, single precision (no double), <math.h>,
 *         <stdbool.h> and <stdint.h> only, no heap, no OS calls.
 * Timing: FanCtl_Init() once at power-up, FanCtl_Step() every 100 ms.
 * Tables, gains, limits and times go in fan_ctl_cal.h as named constants,
 * not as numbers in fan_ctl.c.
 *--------------------------------------------------------------------------*/
#ifndef FAN_CTL_H
#define FAN_CTL_H

#include <stdbool.h>
#include <stdint.h>

#define FAN_CTL_DT_S   (0.1f)      /* task period, s */

/* Scaling, range checks and message timeouts are done in base software.
 * xxx_ok goes false in the same task that a signal is out of range or late;
 * the value itself is then not defined. */
typedef struct
{
    float eng_rpm;       bool eng_rpm_ok;      /* EEC1   SPN 190, rpm        */
    float coolant_C;     bool coolant_ok;      /* ET1    SPN 110, degC, 1 degC per count */
    float imt_C;         bool imt_ok;          /* IC1    SPN 105, degC, 1 degC per count */
    float trans_oil_C;   bool trans_oil_ok;    /* TRF1   SPN 177, degC       */
    float ac_head_kPa;   bool ac_head_ok;      /* hardwired AI-07, kPa gauge */
    bool  ac_comp_on;                          /* compressor clutch command  */
    float retarder_pct;  bool retarder_ok;     /* ERC1   SPN 520, made positive: 0..100 % of retarding torque */
    float fan_rpm;       bool fan_rpm_ok;      /* EFD-660 Hall sensor, rpm   */
} FanCtl_In_t;

typedef enum
{
    FAN_MODE_OFF = 0,        /* engine not running, coil off                  */
    FAN_MODE_PURGE,          /* pump-out after start                          */
    FAN_MODE_CLOSED_LOOP,    /* speed feedback                                */
    FAN_MODE_OPEN_LOOP,      /* no speed feedback, duty from steady map       */
    FAN_MODE_FAILSAFE        /* drive held fully engaged                      */
} FanCtl_Mode_t;

typedef enum
{
    FAN_SRC_NONE = 0,
    FAN_SRC_COOLANT,
    FAN_SRC_IMT,
    FAN_SRC_TRANS_OIL,
    FAN_SRC_AC,
    FAN_SRC_RETARDER,
    FAN_SRC_DEFAULT          /* a substitute request is winning               */
} FanCtl_Source_t;

typedef struct
{
    float           duty_pct;      /* to PWM driver, 0..100 % on-time         */
    float           fan_req_rpm;   /* winning request before any limiting     */
    float           fan_sp_rpm;    /* set-point used by the speed loop        */
    FanCtl_Source_t source;        /* which request is winning                */
    FanCtl_Mode_t   mode;
} FanCtl_Out_t;

void FanCtl_Init(void);
void FanCtl_Step(const FanCtl_In_t *in, FanCtl_Out_t *out);

#endif /* FAN_CTL_H */
```

## grade\_loop\_0604\_onoff\_clutch.csv

[Open the file](inputs/grade_loop_0604_onoff_clutch.csv) · CSV table, 372 KB

| t\_s | eng\_rpm | coolant\_C | imt\_C | trans\_oil\_C | ac\_head\_kPa | ac\_comp\_on | retarder\_pct | fan\_clutch\_on | fan\_rpm |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 0.1 | 0.0 | 86 | 47 | 84.0 | 905 | 0 | 0 | 0 | 0.0 |
| 0.2 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 0.3 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 0.4 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 0.5 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 0.6 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 0.7 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 0.8 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 0.9 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 1.0 | 0.0 | 86 | 47 | 84.0 | 890 | 0 | 0 | 0 | 0.0 |
| 1.1 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 1.2 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 1.3 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 1.4 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 1.5 | 0.0 | 86 | 47 | 84.0 | 890 | 0 | 0 | 0 | 0.0 |
| 1.6 | 0.0 | 86 | 47 | 84.0 | 900 | 0 | 0 | 0 | 0.0 |
| 1.7 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 1.8 | 0.0 | 86 | 47 | 84.0 | 895 | 0 | 0 | 0 | 0.0 |
| 1.9 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 2.0 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 2.1 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 2.2 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 2.3 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 2.4 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 2.5 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 2.6 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 2.7 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 2.8 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 2.9 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 3.0 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 3.1 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 3.2 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 3.3 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 3.4 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 3.5 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 3.6 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 3.7 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 3.8 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 3.9 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.0 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 4.1 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.2 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 4.3 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.4 | 0.0 | 86 | 47 | 83.8 | 895 | 0 | 0 | 0 | 0.0 |
| 4.5 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.6 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.7 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 4.8 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 4.9 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.0 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |
| 5.1 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.2 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.3 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.4 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.5 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.6 | 0.0 | 86 | 47 | 83.8 | 880 | 0 | 0 | 0 | 0.0 |
| 5.7 | 0.0 | 86 | 47 | 83.8 | 885 | 0 | 0 | 0 | 0.0 |
| 5.8 | 0.0 | 86 | 47 | 83.8 | 890 | 0 | 0 | 0 | 0.0 |

… (8,941 more rows in the original file)
