# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CL-4418\_test\_plan.docx

[Open the file](output/CL-4418_test_plan.docx) · Word document, 215 KB

Auxiliary transmission oil cooler with fan, outline CL-4418 rev 2, to Pine Island Truck Equipment (PITE) ES-117 Rev B

Cross Lake Cooler Works LLC, Shreveport, Louisiana. March 16, 2026. Prepared by Joe Flores for Alan Hunt and Ruth Garcia.

#### 1. The plan in short

All 14 pilot coolers (P01 to P14, finished Wednesday, March 25) are used. Every one gets proof and leak tests first. Three each then go to pressure cycling, thermal cycling and vibration, two to burst as new, two to salt fog, and one to a cold start test. Each durability unit runs **2.70 design lives**, which is what three units need to show 90% reliability at 90% confidence with no failures. No rig starts before Ruth Garcia signs. The report goes to her Friday, May 8.

Table 1. Tests, units and dates

[TABLE]

Tests 1 to 8 cover everything ES-117 asks for. Tests 8b, 9 and 10 are there because CL-4410 coolers came back with failures that no ES-117 test would find (section 5).

##### What Ruth Garcia is asked to agree by signing

Table 2. Points to agree

|     | **Point**                        | **What this plan does**                                                                                                                                                                                                                                                                               | **Initial** |
|-----|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1   | Vibration limit, para 5.4        | Takes "not over 2.0 times its g rms" as the set level. The shaker then holds ±10% about it. If you read 2.0 as a ceiling that tolerance may not cross, we run 1.9 times ±5% at 54 h per axis: vertical and lateral in the April 6 window, longitudinal in the April 20 window. The report date holds. |             |
| 2   | Air density correction, para 4.1 | Our air is 70 to 80 °F, not 115 °F. We scale heat rejection by the full density ratio. That takes about 7% off the reading. The true effect is smaller, so the correction never flatters the cooler.                                                                                                  |             |
| 3   | Test 8b pass mark (added)        | No leak at para 4.3, and no pit under the mud deeper than half the plate thickness.                                                                                                                                                                                                                   |             |
| 4   | Test 9 pass mark (added)         | Fan runs all through and after, not over 22 A. No water on the pins when J1 is opened after vibration, no corroded pins after salt fog. P05 and P10 are sprayed before their para 4.6 salt fog, which makes 4.6 harder to pass.                                                                       |             |
| 5   | Test 10 pass mark (added)        | No leak at para 4.3. No bulge or set over 0.020 in., the para 4.4 limit.                                                                                                                                                                                                                              |             |
| 6   | Axes on the truck                | Air blows through the core across the truck. So lateral is through the core, and longitudinal is along its 22 in. width (Figure 1). Please correct this if it is mounted another way.                                                                                                                 |             |
| 7   | Burst date                       | Tuesday, April 7, 10 am. Reserve Thursday, April 9.                                                                                                                                                                                                                                                   |             |

#### 2. Which cooler goes where

ES-117 needs 13 units: three each for the three durability tests, two new for burst and two for salt fog. The fourteenth, P14, does the cold start test. Serials are spread across the build so that one bad stretch in production does not land on one test.

Table 3. Order of tests for every serial number

| **Serials**       | **Order of work**                                                                                                                                                                                                                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P01, P06, P11** | Proof, leak and fan check Mar 26 to 27. Pressure cycling Mar 31 to Apr 2, with leak checks at 15,800 and 31,600 cycles. Fan, leak and dye check Fri Apr 3. Burst Tue Apr 7.                                                                                                                               |
| **P02, P07, P12** | Proof and leak Mar 26 to 27. Heat rejection, pressure drop and fan Mon Mar 30. Thermal cycling Apr 7 to 24, with stops Apr 13 and Apr 20. Fan and leak Apr 24. Heat rejection and pressure drop Mon Apr 27. Dye check Apr 28.                                                                             |
| **P03, P08, P13** | Proof and leak Mar 26. Heat rejection, pressure drop and fan Fri Mar 27. To Sabine Thu Apr 2. Vibration Apr 6 to 11. Back Mon Apr 13: fan and leak. Heat rejection and pressure drop Tue Apr 14. Dye check Apr 15. To Sabine Mon Apr 20. Water spray Tue Apr 21. J1 opened the same day. Back Thu Apr 23. |
| **P04, P09**      | Proof and leak Mar 26 to 27. Held as new. Burst Tue Apr 7, before the cycled units.                                                                                                                                                                                                                       |
| **P05, P10**      | Proof, leak and fan Mar 26 to 27. To Sabine Mon Mar 30. Water spray Wed Apr 1. Mud patch on and salt fog from noon Mon Apr 6 to 8 am Mon Apr 27. Fan check at Sabine Apr 27. Back Thu Apr 30. Leak, J1 opened, pits measured Fri May 1.                                                                   |
| **P14**           | Proof and leak Mar 26 to 27. Cold start pulses Wed Apr 8. Cold soaks Apr 9, 10 and 13. Leak and bulge check Apr 14.                                                                                                                                                                                       |

**There are no spares.** Until April 8, P14 can replace a cooler that is dropped or damaged before its test starts (with a heat rejection run first if it goes to thermal cycling or vibration). The cold start test would then be lost, and Ruth would be told. P14 may not replace a cooler that failed.

#### 3. Where the cycle counts and hours come from

Duty is from the PITE file CL-4418_duty_and_road_data.xlsx (trucks 31, 44 and 52, reduced February 6, 2026). As para 5.2 says, the design duty is the highest of the three trucks in each class. One design life is 8 years × 260 days = 2,080 operating days.

##### 3.1 Units and lives

With no failures, 90% reliability at 90% confidence takes ln(0.10) / ln(0.90) = 21.85 units at one life each. With a Weibull slope of 2.0, n units need √(21.85 / n) lives each:

Table 4. Why three units

| **Units in test** | **Lives per unit** | **Pressure cycling** | **Thermal cycling**           | **Vibration, three axes** |
|-------------------|--------------------|----------------------|-------------------------------|---------------------------|
| **3 (used)**      | **2.70**           | **24 h**             | **16.4 days**                 | **109 h**                 |
| 4                 | 2.34               | 21 h                 | 14.2 days, plus a second load | 95 h, plus a second load  |
| 5                 | 2.09               | 18 h                 | 12.7 days, plus a second load | 85 h, plus a second load  |
| 22                | 1.00               | 9 h a load           | 6.1 days a load, 8 loads      | 40 h a load, 8 loads      |

Three is the fewest para 5.3 allows, and 2.70 is inside its limit of three lives. Three is also what the thermal rig and the shaker fixture hold. Four units in any one test would leave no cooler for the cold start test.

##### 3.2 Pressure cycling

Damage goes as pressure swing to the 5th power. The peak may not pass 80% of 300 psig, which is 240 psig. We set 230 ±5 psig so that it stays under 240 with transducer error included. The valley is 0 to 5 psig. The smallest swing inside those tolerances is 225 − 5 = 220 psi, and the count is worked at 220, so every cycle earns at least the damage it is credited with.

Table 5. Pressure duty turned into test cycles

| **Class**               | **Swing, psi** | **Truck 31** | **Truck 44** | **Truck 52** | **Design duty, per day** | **(swing / 220)⁵** | **Test cycles per day** |
|-------------------------|----------------|--------------|--------------|--------------|--------------------------|--------------------|-------------------------|
| P1 Cold start           | 185            | 3            | 4            | 3            | 4                        | 0.42048            | 1.682                   |
| P2 Hot restart          | 120            | 13           | 11           | 16           | 16                       | 0.04828            | 0.773                   |
| P3 Idle to PTO and back | 90             | 410          | 355          | 268          | 410                      | 0.01146            | 4.698                   |
| P4 Shift, lockup        | 45             | 880          | 620          | 1,040        | 1,040                    | 0.000358           | 0.372                   |
| P5 Ripple               | 20             | 8,600        | 9,900        | 11,200       | 11,200                   | 0.00000621         | 0.070                   |
| **Total**               |                |              |              |              |                          |                    | **7.594**               |

> One life: 7.594 × 2,080 days = 15,800 cycles
>
> Per unit: 15,796 × 2.699 = 42,633. **Run 43,000 cycles.**
>
> Time: 43,000 / 0.5 Hz = 86,000 s = 24 h

At the full 240 psi the count would be 27,600. That saves only 8 h and leaves no room for tolerance.

##### 3.3 Thermal cycling

Damage goes as oil temperature swing to the 4th power, with oil not over 265 °F. We set hot oil at 260 ±3 °F, which stays under 265 °F with ±2 °F of thermocouple error, and cold oil at 63 ±3 °F (the rig goes down to 60 °F). The smallest swing is 257 − 66 = 191 °F.

Table 6. Thermal duty turned into test cycles

| **Class**                | **Swing, °F** | **Truck 31** | **Truck 44** | **Truck 52** | **Design duty, per day** | **(swing / 191)⁴** | **Test cycles per day** |
|--------------------------|---------------|--------------|--------------|--------------|--------------------------|--------------------|-------------------------|
| T1 Cold start to working | 150           | 1.6          | 2.0          | 1.8          | 2.0                      | 0.38039            | 0.761                   |
| T2 Work and idle         | 70            | 9            | 7            | 8            | 9                        | 0.01804            | 0.162                   |
| T3 Fan cycling           | 25            | 58           | 64           | 71           | 71                       | 0.000294           | 0.021                   |
| **Total**                |               |              |              |              |                          |                    | **0.944**               |

> One life: 0.9440 × 2,080 days = 1,964 cycles
>
> Per unit: 1,963.5 × 2.699 = 5,300. **Run 5,300 cycles.**
>
> Time: 5,300 × 4.0 min = 353 h. At 90% running time, 393 h = 16.4 days, plus two stops for inspection

##### 3.4 Vibration

Damage goes as overall g rms to the 7.5 power. The lease road is the roughest surface in every axis. Highest hours per day are 1.1 lease road (truck 31), 1.4 gravel (truck 44) and 3.2 highway (truck 52). Gravel and highway hours are turned into lease road hours first, and then into hours at 2.0 times the lease road level.

Table 7. Road hours turned into shaker hours

| **Axis**     | **g rms: lease / gravel / highway** | **Gravel: 1.4 × ratio⁷·⁵** | **Highway: 3.2 × ratio⁷·⁵** | **Lease road h per day** | **h per life** | **h per life at 2.0 ×** | **× 2.699** |
|--------------|-------------------------------------|----------------------------|-----------------------------|--------------------------|----------------|-------------------------|-------------|
| Vertical     | 1.29 / 0.86 / 0.51                  | 0.0669                     | 0.0030                      | 1.170                    | 2,434          | 13.44                   | 36.3 h      |
| Lateral      | 0.95 / 0.64 / 0.37                  | 0.0724                     | 0.0027                      | 1.175                    | 2,444          | 13.50                   | 36.4 h      |
| Longitudinal | 0.86 / 0.58 / 0.33                  | 0.0730                     | 0.0024                      | 1.175                    | 2,445          | 13.51                   | 36.5 h      |

> Ratio is the surface g rms over the lease road g rms in the same axis. 2.0⁷·⁵ = 181.
>
> **Run 37 h in each axis, 111 h in all.**

The window is 132 h (8 am Monday, April 6, to 8 pm Saturday, April 11). Set-up 4 h, running 111 h and two axis changes at 4 h come to 123 h, which leaves 9 h.

#### 4. Test instructions

These apply to every test:

- Coolers sit on their own brackets and isolators, upright as on the truck, with no extra support. Isolators 35 lbf·ft, ports 70 lbf·ft (wrench TW-03). Oil is synthetic ATF to TES 668.

- **Dye check** means looking at the tank to core corners, port welds, brackets and bends with penetrant kit VS-01, after a 10× glass.

- **Fan check** means 13.5 ±0.1 V at J1, read after 5 min. The pass limit is 22 A. Clamp meter CM-01 is good to ±2%, so accept a reading of 21.5 A or less. Supply PS-02 is 50 A: run no more than two fans at once.

- Any leak, crack or loss of fan function is a failure. Stop, photograph, and follow section 8.

##### Test 1. Proof (para 4.4)

| **Units, setup** | All 14, in this order: P03 P08 P13, P05 P10, then the rest. Rig BH-1, water-glycol, port B plugged, all air bled.    |
|------------------|----------------------------------------------------------------------------------------------------------------------|
| **Conditions**   | 300 psig, +5 / −0, held 2 min. Room temperature.                                                                     |
| **Instruments**  | Gauge PG-04. Dial indicator and bridge DI-06.                                                                        |
| **Inspection**   | Read DI-06 across both tanks before filling and after release.                                                       |
| **Pass**         | No leak. Permanent set not over 0.020 in.                                                                            |
| **Afterwards**   | Drain, blow dry, and rinse with ATF any cooler that goes to an oil rig. Glycol must not get into HB-1, PR-1 or TR-1. |

##### Test 2. Leak (para 4.3)

| **Units, setup** | All 14 after proof, and again at each point named in Table 3. Tank LT-1. Drain the oil and clean the outside first. |
|------------------|---------------------------------------------------------------------------------------------------------------------|
| **Conditions**   | 150 psig air, +5 / −0, fully under water, 60 s minimum after bubbles from the surface have cleared.                 |
| **Instruments**  | Gauge PG-09. Stopwatch.                                                                                             |
| **Pass**         | No bubbles.                                                                                                         |

##### Test 3. Heat rejection, pressure drop and fan (para 4.1, 4.2, 4.7, 4.8)

[TABLE]

##### Test 4. Pressure cycling (para 5)

| **Units, setup** | P01 P06 P11 on rig PR-1, fourth station blanked. Oil volume 3 × 0.45 = 1.35 gal (limit 2.0). Put PT-08 at the far port of one cooler for the first 100 cycles to show the full peak gets through, then at the manifold. |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Conditions**   | Peak 230 ±5 psig, valley 0 to 5 psig. Square wave, 0.5 Hz. Do not run at 1 Hz, as the peak falls short. Oil 250 ±10 °F. Fan off.                                                                                        |
| **Instruments**  | PT-08 (not PT-07, see section 7), TC-21 to 23 at oil in, DL-02 at 200 samples a second or faster.                                                                                                                       |
| **Duration**     | 43,000 cycles. Count only cycles inside tolerance.                                                                                                                                                                      |
| **Inspection**   | Leak at 15,800 (one life) and 31,600 (two lives). At the end: leak, fan check, dye check.                                                                                                                               |
| **Pass**         | No leak, no crack in core, tanks, ports or mounts. Fan check good. Then burst, Test 5.                                                                                                                                  |

##### Test 5. Burst (para 4.5)

| **Units, setup** | P04, P09, then P01, P06, P11. Rig BH-1 in the steel box, water-glycol, all air bled. Nobody at the box under pressure. Watch on the camera.         |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Conditions**   | Room temperature. Raise at about 100 psi every 10 s to 620 psig, hold 60 s, then raise to failure or 1,400 psig.                                    |
| **Instruments**  | PT-12, read to ±20 psi. PG-04 stops at 600 psig, so take it off.                                                                                    |
| **Pass**         | No leak or rupture below 600 psig. To be sure of that with ±20 psi on PT-12, the reading must reach 620. Record burst pressure and where it let go. |
| **Witness**      | Ruth Garcia, Tuesday, April 7, 10 am. Reserve Thursday, April 9.                                                                                    |

##### Test 6. Thermal cycling (para 5, 4.8)

| **Units, setup** | P02 P07 P12 on rig TR-1, 4 gpm per station. Fan off and J1 unplugged, so that oil out can follow oil in.                                                          |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Conditions**   | Hot oil 260 ±3 °F, cold oil 63 ±3 °F at the cooler inlet. Change over when oil out is within 5 °F of oil in. Expected 4.0 min per cycle.                          |
| **Instruments**  | TC-21 to 26 at oil in and out, FM-02 (after calibration, section 7), DL-02.                                                                                       |
| **Duration**     | 5,300 cycles. Count only cycles that meet both temperatures.                                                                                                      |
| **First day**    | The 4.0 min is from the CL-4410. Time the first 20 cycles. Up to 5 min a cycle still finishes by April 29. If it is longer, call Joe Flores.                      |
| **Inspection**   | Leak, fan check, S1 on at 180 °F and off at 165 °F, 10× glass: at 1,964 cycles (about Apr 13) and 3,928 (about Apr 20). At the end: fan, leak, Test 3, dye check. |
| **Pass**         | No leak, no crack, fan check good, heat rejection at least 90% of first result.                                                                                   |

##### Test 7. Vibration (para 5, 4.8), at Sabine

(picture)

Figure 1. Test axes, response accelerometers and mud patch. Not to scale.

| **Units, setup** | P03 P08 P13 side by side on the 24 × 26 in. magnesium fixture, 22 in. width along the 24 in. side. Holes 20.00 × 11.50 in. per cooler, on isolators. Vertical on the head expander, lateral and longitudinal on the slip table.                                                                            |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **On the part**  | Filled with ATF, small air pocket left, 50 ±5 psig static (lab limit 60). Pressure switch set at 40 psig wired to the shutdown. Fans running all through at 13.5 V at J1, pins 3 and 4 jumped in the mating harness. Three fans draw up to 66 A (supply 80 A). Hoses tied only to the fixture, with slack. |
| **Conditions**   | Random, 5 to 500 Hz, Table 8. Each line ±3 dB, overall ±10% g rms. Control on the average of four accelerometers on the fixture next to the isolator feet. Before full level, a low-level sweep to show no fixture mode under 500 Hz with the coolers on.                                                  |
| **Instruments**  | Sabine's controller, four control and six response accelerometers, DC supply, pressure switch. All in calibration, with dates in the report.                                                                                                                                                               |
| **Response**     | Two accelerometers on each cooler: top of the port-side tank, and fan motor. Stop and look if a resonance moves more than 20%.                                                                                                                                                                             |
| **Duration**     | 37 h per axis: vertical, lateral, longitudinal. Credited hours = run hours × (average g rms on the log / set g rms)⁷·⁵, with no credit above set level. Each axis must reach 36.5 credited hours. An average 1% low costs about 3 h per axis, so trim the average to the set level early.                  |
| **Inspection**   | At each axis change: pressure held, fan current, isolator torque, brackets and corners by eye. Back here: fan, leak, Test 3, dye check.                                                                                                                                                                    |
| **Pass**         | No leak, no crack, fan check good, heat rejection at least 90% of first result.                                                                                                                                                                                                                            |

Table 8. Shaker setting, g²/Hz (lease road PSD × 4.0, straight lines on log-log axes)

| **Axis**     | **5 Hz** | **8 Hz** | **15 Hz** | **25 Hz** | **40 Hz** | **60 Hz** | **100 Hz** | **200 Hz** | **350 Hz** | **500 Hz** | **g rms** |
|--------------|----------|----------|-----------|-----------|-----------|-----------|------------|------------|------------|------------|-----------|
| Vertical     | 0.0800   | 0.1200   | 0.1200    | 0.0480    | 0.0320    | 0.0320    | 0.0200     | 0.0080     | 0.0040     | 0.0020     | 2.58      |
| Lateral      | 0.0400   | 0.0560   | 0.0480    | 0.0240    | 0.0180    | 0.0200    | 0.0120     | 0.0048     | 0.0024     | 0.0012     | 1.90      |
| Longitudinal | 0.0280   | 0.0360   | 0.0320    | 0.0200    | 0.0160    | 0.0168    | 0.0104     | 0.0040     | 0.0020     | 0.0008     | 1.72      |

Shaker check, worst case: moving weight 102 + 52 fixture + 3 × 24.5 lb coolers = 227.5 lb. At 2.58 g that is 587 lbf rms (limit 1,500). Horizontal is 263.5 lb × 1.90 g = 501 lbf. At 3 sigma the stroke is about 1.0 in. peak to peak (limit 2.0) and the velocity 24 in/s (limit 70).

##### Test 8. Salt fog (para 4.6), with mud patch 8b ADDED, at Sabine

[TABLE]

##### Test 9. Water spray (ADDED), at Sabine

| **Units**       | P05 P10 as new, Wednesday, April 1, so any water that gets into J1 has the salt fog hours to do its work. P03 P08 P13 on Tuesday, April 21, after vibration has worked the seals.                                                                                                                           |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Setup**       | Booth WB-1, upright on the turntable, ports plugged. J1 plugged into its production mating half, pins 3 and 4 jumped in the harness. The far end of the harness stays dry.                                                                                                                                  |
| **Conditions**  | Fan at 13.5 V for 30 min to warm up. IPX6K: 75 L/min ±5% at about 145 psi, 6.3 mm nozzle, 3 min, aimed at J1 and the fan motor. Then IPX9K: 176 ±9 °F water, 14 to 16 L/min, 1,160 to 1,450 psi, 4 to 6 in. away, 30 s each at 0, 30, 60 and 90°, 5 rpm. Fan runs through both. Then off 30 min, on 10 min. |
| **Instruments** | Sabine's supply and current log.                                                                                                                                                                                                                                                                            |
| **Inspection**  | P03 P08 P13: open J1 the same day and photograph the pins and boot. P05 P10: do not open J1 until after the salt fog.                                                                                                                                                                                       |
| **Pass**        | Fan runs throughout and restarts, not over 22 A. No water on the pins of P03 P08 P13. No corrosion on the pins of P05 P10 after the fog.                                                                                                                                                                    |

##### Test 10. Cold start (ADDED)

[TABLE]

#### 5. CL-4410 returns and the test that would catch each one

The 2024 and 2025 list has 18 returns. Sixteen were the cooler's fault. Each of those is matched to at least one test here.

Table 9. Returns matched to tests

| **What failed**                                                                                | **Returns**                                    | **Test that would show it**                                                                                    | **In ES-117?**                                    |
|------------------------------------------------------------------------------------------------|------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| Crack at tank to core corner (6)                                                               | 24-031, 24-038, 24-071, 25-011, 25-046, 25-079 | Thermal cycling (6), pressure cycling (4) and vibration (7), each at 2.70 lives, with dye check at the corners | Yes                                               |
| Bracket cracked at bend, core or tank then rubbed (4)                                          | 24-052, 24-090, 25-019, 25-063                 | Vibration (7), on the cooler's own brackets and isolators, full life in each axis                              | Yes                                               |
| Water and corrosion in fan connector (3)                                                       | 24-067, 24-104, 25-058                         | Water spray (9): before salt fog, and after vibration                                                          | **No. Added.** Para 4.6 has fog but no spray      |
| Pinhole in outer plate, white corrosion under mud (1)                                          | 24-088                                         | Mud patch in salt fog (8b)                                                                                     | **No. Added.** B117 wets a clean plate            |
| Plate split between passes, bulged, cold morning (2)                                           | 24-113, 25-006                                 | Cold start (10)                                                                                                | **No. Added.** Para 5.4 cycles with oil at 250 °F |
| Not the cooler: forklift tine (25-027); fins packed with mud, cleaned and tested good (25-040) | 2 returns                                      | None                                                                                                           | Not needed                                        |

**What the added tests do not show.** Tests 8b, 9 and 10 look for a known weakness. They are not a 90/90 life demonstration, and we have no data that ties 500 h of fog or six cold soaks to years on a truck. Also, the durability tests put on pressure, heat and vibration one at a time, as ES-117 asks. The truck puts them on together.

#### 6. Calendar

(picture)

Figure 2. Calendar by group

Table 10. Dates

| **Date, 2026**              | **What happens**                                                                                    |
|-----------------------------|-----------------------------------------------------------------------------------------------------|
| **Wed Mar 18**              | Plan to Ruth Garcia. Sabine asked to hold the dates in section 9.                                   |
| **Fri Mar 20**              | Plan signed or marked up. Sabine bookings confirmed (free holds end today).                         |
| **Mon Mar 23**              | Vibration fixture collected from Sabine and drilled this week.                                      |
| **Wed Mar 25**              | 14 pilot coolers finished. HB-1 and PR-1 free. PT-07 goes for calibration.                          |
| **Thu Mar 26 to Fri 27**    | Proof and leak, all 14. Fri: Test 3 on P03 P08 P13.                                                 |
| **Mon Mar 30**              | Test 3 on P02 P07 P12. TR-1 free, FM-02 goes for calibration. P05 P10 to Sabine (tell them Friday). |
| **Tue Mar 31 to Thu Apr 2** | Pressure cycling. Wed: water spray on P05 P10. Thu: P03 P08 P13 and the fixture to Sabine.          |
| **Fri Apr 3**               | End checks on P01 P06 P11. It is Good Friday: if the shop is closed, do them Monday.                |
| **Mon Apr 6**               | Vibration starts 8 am. Salt fog starts noon. FM-02 back.                                            |
| **Tue Apr 7**               | Thermal cycling starts. **Burst, five coolers, 10 am, Ruth Garcia present.**                        |
| **Wed Apr 8 to Mon 13**     | Cold start test on P14. Vibration ends Sat Apr 11.                                                  |
| **Mon Apr 13 to Wed 15**    | Vibration units back. Fan, leak, Test 3 (Tue), dye check. Release or keep the V-2 reserve window.   |
| **Tue Apr 21**              | Water spray on P03 P08 P13.                                                                         |
| **Fri Apr 24 to Tue 28**    | Thermal cycling ends. Test 3 (Mon), dye check. Salt fog ends Mon 8 am.                              |
| **Thu Apr 30 to Fri May 1** | P05 P10 back, leak and pit check. All testing complete.                                             |
| **Mon May 4 to Fri May 8**  | Last Sabine report due Mon. Draft to Alan Hunt Tue. **Report to Ruth Garcia Fri May 8.**            |

Where the slack is:

- **Salt fog has none.** Cabinet starts are Mondays. A start on April 13 would end May 4, with Sabine's report on May 11.

- **Thermal cycling** has about four days before it touches the report.

- **Vibration** has 9 h in its window. The reserve window, April 20 to 24, has room for two axes, not all three. If it is used, the spray on P03 P08 P13 moves to April 28 or 29.

- **Burst** can slip to April 9, then to April 21 or 23, as Ruth is away April 13 to 17.

#### 7. Instruments and calibration

ES-117 section 7 wants every instrument in calibration on the day it is used. **Two would run out during this work:**

- **PT-07**, on PR-1, is due March 31, the day pressure cycling starts. Send it March 25, back April 1. PT-08 does Test 4. PT-07 is used only in Test 10.

- **FM-02**, on TR-1, is due April 10, in the middle of thermal cycling. Send it March 30 when the rig comes free, back April 6. Thermal cycling does not start without it.

DL-02 is the only logger for PR-1 and TR-1. It is on PR-1 until April 3 and on TR-1 from April 6. Test 10 therefore uses DL-01, which HB-1 does not need from March 31 to April 13. DL-03 is dead and is not used.

Table 11. Cross Lake instruments. Sabine uses its own, and its reports must give their calibration dates.

| **Instrument**                    | **Used in test** | **Accuracy**      | **Cal due**                 |
|-----------------------------------|------------------|-------------------|-----------------------------|
| FM-01 Coriolis flow               | 3                | ±0.2%             | 11/12/2026                  |
| **FM-02 turbine flow**            | 6                | ±1.0%             | **04/10/2026, recalibrate** |
| RT-11, RT-12 oil in and out       | 3                | ±0.1 °F as a pair | 09/22/2026                  |
| TG-03, TG-04 air grids            | 3                | ±0.9 °F           | 01/15/2027                  |
| DP-02 oil pressure drop           | 3                | ±0.1 psi          | 08/04/2026                  |
| DP-05, DP-06 air pressures        | 3                | ±1% FS            | 08/04/2026                  |
| BR-01 barometer                   | 3                | ±0.3 hPa          | 06/17/2026                  |
| **PT-07 pressure, 0 to 500 psig** | 10               | ±0.5% FS          | **03/31/2026, recalibrate** |
| PT-08 pressure, 0 to 500 psig     | 4, 10            | ±0.5% FS          | 12/09/2026                  |
| PT-12 pressure, 0 to 2,000 psig   | 5                | ±1% FS            | 10/28/2026                  |
| PG-04 gauge, 0 to 600 psig        | 1                | ±0.25% FS         | 10/28/2026                  |
| PG-09 gauge, 0 to 200 psig        | 2                | ±0.25% FS         | 10/28/2026                  |
| TC-21 to 28 thermocouples         | 4, 6, 10         | ±2 °F             | 02/02/2027                  |
| DL-01, DL-02 loggers              | 3, 10 and 4, 6   |                   | 07/21/2026                  |
| PS-02 supply, CM-01 clamp meter   | 3, fan checks    | ±0.1% V, ±2%      | 05/19/2026                  |
| DI-06 dial indicator              | 1, 8, 10         | ±0.001 in.        | 01/08/2027                  |
| TW-03 torque wrench               | all              | ±4%               | 02/17/2027                  |

#### 8. If something fails, and records

- Any failure: stop that cooler, photograph it, do not repair it. Raul Tidwell or Martha Abernathy tells Joe Flores at once, and Alan Hunt tells Ruth Garcia the same day. Units in the same test carry on only if both agree.

- A failure in Tests 4, 6 or 7 means 90/90 is not shown. There are no coolers left to run it again, so it needs a fix, new units and a new date.

- A rig trip is not a failure. Find the cause, log the count, restart. Cycles out of tolerance do not count. If a level goes **over** its limit (240 psig, 265 °F, or 10% over set g rms), stop and call Joe Flores.

- Raw data, photographs and all 14 coolers are kept until at least May 8, 2027. Sabine returns every cooler and its raw logs.

#### 9. To settle before testing starts

Table 12. Open points

| **What**                                                                                                                                                                                | **Who**                      | **By**                      |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|
| Hold, then confirm: WB-1 Wed Apr 1 am; V-2 Apr 6 to 11; SF-1 Mon Apr 6; WB-1 Tue Apr 21 am; V-2 Apr 20 to 24 as reserve. Say what it costs to release the reserve on Apr 13.            | Joe Flores, Martha Abernathy | Hold Mar 18, confirm Mar 20 |
| Will Sabine change axes at night? Vertical ends about 1 am Wednesday. With day-shift changes only, the third axis would overrun the window by about 5 h and go into the reserve window. | Martha Abernathy             | Mar 20                      |
| Can V-2 hold average g rms within 1% of the set level and log fan current?                                                                                                              | Martha Abernathy             | Mar 20                      |
| Drill the fixture: three coolers, 20.00 × 11.50 in., M10. Give Joe the outer plate thickness for Test 8b.                                                                               | Kevin Mendez                 | Mar 27                      |
| Pressure switch for the shaker shutdown. None is on the equipment list. If there is none, Sabine reads pressure every 4 h and at each axis change.                                      | Raul Tidwell                 | Mar 27                      |
| Can PR-1 take return flow from port B with unheated oil, at 280 psig and 0.1 Hz (Test 10)?                                                                                              | Raul Tidwell                 | Mar 27                      |
| Approve supplies for the added tests: foam box, dry ice, kaolin. No new equipment.                                                                                                      | Alan Hunt                    | Mar 20                      |

#### 10. Signatures

Signing approves the plan and the points in Table 2. Testing starts only after both have signed.

[TABLE]
