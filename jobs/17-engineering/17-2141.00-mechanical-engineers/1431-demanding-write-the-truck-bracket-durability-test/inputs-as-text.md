# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 5174820\_drawing\_and\_fatigue\_data.pdf

[Open the file](inputs/5174820_drawing_and_fatigue_data.pdf) · PDF, 153 KB

```
--- page 1 of 2 ---
4
1
5
2
6
3
Truck centerline
32°
32°
Left leg, FL
Right leg, FR
420
2x 180 = 360
240
190
150
PLAN, base plate down, legs toward axle
190
105
HS-1: toe of gusset weld
on base plate, SG1
HS-2: toe of side flange weld
on base plate, left, SG2
8, both sides
full length
6, both sides, full length
both flanges
REAR, looking forward
188 gusset and flange length
SIDE, right side
Item
Description
Material
1
Base plate, 12 x 240 x 420
ASTM A572 Gr 50
2
Center gusset, 10 thick
ASTM A572 Gr 50
3
Side flange, 8 thick, 2 off
ASTM A572 Gr 50
4
Leg ear, 22 thick, 2 off
ASTM A572 Gr 50
5
Tie strap, 8 thick, 2 off
ASTM A572 Gr 50
Notes
1. Dimensions in mm. Weld GMAW, ER70S-6, AWS D1.1. No weld dressing.
2. Yield 345 MPa min, tensile 450 MPa min. Not stress relieved.
3. Mounting: six M16 x 2.0 class 10.9 flange bolts and class 10 nuts, new each time.
    Torque 280 N·m, sequence 2-5-1-6-3-4, two passes (140, then 280). No oil on the threads.
4. E-coat black, 20 to 25 µm, after weld.
5. Mass 14.6 kg. Bracket is symmetric about the truck centerline.
Tolliver & Stroud Vehicles, Houston, TX
Title
BRACKET WELDMENT, V-ROD FRAME
Part no.
5174820    Rev B
Replaces 5168033
Drawn
M. Ibarra  2026-06-18
Checked
E. Marshall  2026-06-25
Scale
1:2 at D size, do not scale this print

--- page 2 of 2 ---
Tolliver & Stroud Vehicles  |  5174820 analysis and fatigue data  |  2026-10-02
Page 1
Bracket 5174820: stress analysis summary and fatigue data
Eric Marshall, Structures. October 2, 2026. Report SA-26-203, condensed.
1. Model
Shell model, 2 mm elements at the welds, linear elastic. Base plate held fixed at the six bolt holes. Loads put in
at the leg ears along the leg axes, 32 degrees each side of the truck centerline. Stress is the structural hot-spot
value at the plate surface, from 0.4t and 1.0t, normal to the weld.
2. Hot-spot stress per unit leg load
Location
Per kN in left leg (MPa)
Per kN in right leg (MPa)
At FL = FR = +60 kN (MPa)
HS-1, center gusset toe
+0.61
+0.55
+69.6
HS-2, left side flange toe
+0.38
−0.26
+7.2
HS-2 mirror, right side flange toe
−0.26
+0.38
+7.2
Bolt hole edge, worst
+0.21
+0.21
+25.2
Worst static case is 100 kN in one leg: 61 MPa at HS-1, well below yield.
3. Weld fatigue data
Use the structural hot-spot curve below for both weld toes, as welded, plate 8 to 12 mm. It is the 97.7 % survival
curve from our constant-amplitude component tests, 64 specimens, R from −1 to 0.1. No effect of R was found
in as-welded parts.
Item
Value
Class, stress range at 2,000,000 cycles
90 MPa
Slope m
3.0
Constant-amplitude fatigue limit
52.6 MPa range, at 10,000,000 cycles
Standard deviation of log10 life
0.20
Figure 1. Constant-amplitude hot-spot curve, as-welded toes.
```

## DTP-0391\_rev\_C.docx

[Open the file](inputs/DTP-0391_rev_C.docx) · Word document, 38 KB

| **Rev** | **Date**   | **Prepared**  | **Approved** |
|---------|------------|---------------|--------------|
| C       | 2019-04-22 | Lawrence Long | Martha McCoy |

#### 1. Purpose

This test checks the weld life of V-rod frame bracket 5168033 under braking and drive loads before release.

#### 2. References

Drawing 5168033. LS-214 rev B. TS-4 rig data book.

#### 3. Test parts

Six production brackets, e-coated, with mill and weld lot recorded. Stamp each 1 to 6 on the base plate edge.

#### 4. Equipment

Station TS-4 with two 100 kN actuators. Fixture FX-090. Two instrumented dummy V-rod legs. Gauge bar for 32 degree leg angle. Wet fluorescent MPI kit. Torque wrench, 60 to 340 N·m.

#### 5. Setup

1.  Lock out the station. Bolt FX-090 to the T-slots and torque the clamps to 400 N·m.

2.  Bolt the bracket to FX-090 with new M16 class 10.9 bolts, sequence 2-5-1-6-3-4, 140 N·m then 280 N·m.

3.  Fit the dummy legs. Set both to 32 degrees with the gauge bar, within 0.5 degree.

4.  Zero the load cells with the legs hanging free. Connect the clevis pins.

5.  Ramp both legs to +20 kN, then −20 kN, three times. Check that load and displacement return to zero within 0.2 kN and 0.1 mm.

6.  Close the guard. Remove the lock.

#### 6. Load program

| **Step** | **Left leg (kN)** | **Right leg (kN)** | **Phase (deg)** | **Frequency (Hz)** | **Cycles** |
|----------|-------------------|--------------------|-----------------|--------------------|------------|
| 1        | ±55               | ±55                | 0               | 3.0                | 500,000    |

#### 7. Interlocks

| **Interlock**      | **Setting**       | **Action**             |
|--------------------|-------------------|------------------------|
| Load limit         | ±60 kN either leg | Ramp to zero, pump off |
| Load error         | 3 kN peak         | Hold                   |
| Displacement limit | ±4 mm from mean   | Ramp to zero, pump off |
| Guard door         | Open              | Pump off               |

After any stop, find the cause and log it. The lab supervisor signs before restart.

#### 8. Running and inspection

Log load and displacement peaks every 1,000 cycles. Stop at 100,000 cycle intervals and inspect all welds by MPI at zero load. Inspect bolt marks for movement.

#### 9. Failure and acceptance

Failure is a crack of 10 mm or more, or a broken bolt. The bracket is accepted if all six parts reach 500,000 cycles with no failure.

#### 10. Records

File the log, MPI photos and torque sheet under the test number. Keep failed parts for two years.

#### Record sheet

| **Part no.** | **Lot** | **Start date** | **Bolt torque OK** | **Zero check OK** | **Technician** |
|--------------|---------|----------------|--------------------|-------------------|----------------|
|              |         |                |                    |                   |                |
|              |         |                |                    |                   |                |

| **Cycles** | **FL peak (kN)** | **FR peak (kN)** | **Left disp. (mm)** | **Right disp. (mm)** | **MPI result** | **Initials** |
|------------|------------------|------------------|---------------------|----------------------|----------------|--------------|
| 0          |                  |                  |                     |                      |                |              |
| 100,000    |                  |                  |                     |                      |                |              |
| 200,000    |                  |                  |                     |                      |                |              |
| 300,000    |                  |                  |                     |                      |                |              |
| 400,000    |                  |                  |                     |                      |                |              |
| 500,000    |                  |                  |                     |                      |                |              |

## LS-214\_rev\_F\_block\_cycle\_tests.docx

[Open the file](inputs/LS-214_rev_F_block_cycle_tests.docx) · Word document, 38 KB

Rev F, effective March 2, 2026. Owner: Martha McCoy, Structural Test and Durability.

#### 1. Scope

1.1 This standard covers constant-amplitude and block-cycle fatigue tests of chassis and suspension components run under load control in the Houston lab. It does not cover full-vehicle road simulation or elastomers.

1.2 Every test is run to an approved durability test procedure (DTP). A technician who has not worked on the program must be able to run the test from the DTP alone.

#### 2. Life target

2.1 Vocational chassis parts: 250,000 miles for the 90th percentile customer.

2.2 A release test must demonstrate 90 % reliability at 90 % confidence (R90C90) at the life target.

2.3 Service loads come from a road load data report (RLDA). Customer usage comes from Reliability.

#### 3. Damage calculation

3.1 Count cycles by rainflow to ASTM E1049. Sum damage by the linear rule (Palmgren-Miner).

3.2 A range gate may be used to drop noise, set no higher than 5 MPa.

3.3 Use the S-N data issued for the part by Structures. Use the same data for the service loads and for the test program.

3.4 Fatigue-critical locations are those gauged in the RLDA.

#### 4. Block program

4.1 The program shall produce 100 to 115 % of the required damage at each fatigue-critical location.

4.2 Each loading condition shall have at least four amplitude levels. The lowest shall be no more than 60 % of the highest.

4.3 Each level shall give at least 10 % and no more than 40 % of the damage at the location it is meant to drive.

4.4 The hot-spot stress range in any step shall not exceed the largest range counted in the RLDA at that location. No leg, link or mount load shall exceed the largest measured in the RLDA for that member.

4.5 Frequency shall be within what the station can hold at full load. Show the figures.

#### 5. Sample size

5.1 Zero-failure (success-run) tests are the normal route to R90C90.

5.2 Extended-life testing may be used to trade sample size against test length by the Weibull method. At least two parts are needed, and no part may be credited beyond three lives.

5.3 Take the Weibull slope from our own lab failures where there are five or more. Otherwise use 2.0.

#### 6. Setup

6.1 The DTP shall name the fixture and describe how loads go in and react out, with a setup figure.

6.2 A static strain survey shall be run before the first part. The DTP shall state what is compared and what is acceptable.

6.3 Fasteners shall be new for each part and torqued to the drawing.

#### 7. Running

7.1 The DTP shall give interlock settings as numbers, with what the station does on each and who may restart.

7.2 Inspection shall be by wet fluorescent magnetic particle (MPI) on both sides of each weld named in the DTP. The DTP sets the intervals.

#### 8. Failure

8.1 A part has failed when any of these is first met: a crack 10 mm or longer at any weld or in parent metal; a change of 15 % in displacement range at constant load; a broken or loose fastener.

8.2 A part with a shorter crack is logged and kept running.

#### 9. Contents of a DTP

9.1 Purpose and claim, references, test parts, equipment and fixture, setup figure, setup steps, load program, interlocks, running and inspection, failure and stop rules, acceptance, records. Blank record sheets go at the back.

9.2 The derivation of the load program is kept as a workbook with the DTP.

#### Revision history

| **Rev** | **Date**   | **Change**                                                            |
|---------|------------|-----------------------------------------------------------------------|
| D       | 2022-08-15 | Life target for vocational parts raised from 200,000 to 250,000 miles |
| E       | 2024-11-20 | Section 4.4 added                                                     |
| F       | 2026-03-02 | Sections 4.2 and 4.3 revised. Section 5.2 limit of three lives added  |

## RLDA\_26-118\_R1\_highway.csv

[Open the file](inputs/RLDA_26-118_R1_highway.csv) · CSV table, 500 KB

| # RLDA 26-118 | Truck PT-07 (6x4 vocational | 66000 lb GVW) |   |   |   |
|---|---|---|---|---|---|
| # Run R1 | Highway |   |   |   |   |
| # Start | 2026-10-13 08:42 |   |   |   |   |
| # Distance\_mi | 2.58 |   |   |   |   |
| # Sample\_rate\_Hz | 100 |   |   |   |   |
| time\_s | FL\_kN | FR\_kN | SG1\_ue | SG2\_ue | speed\_mph |
| 0.00 | 10.75 | 5.28 | 64.1 | -16.2 | 82.8 |
| 0.01 | 10.96 | 4.41 | 58.4 | -12.3 | 82.7 |
| 0.02 | 10.98 | 3.42 | 59.7 | -7.9 | 82.7 |
| 0.03 | 11.07 | 2.53 | 59.6 | -7.3 | 82.7 |
| 0.04 | 11.53 | 1.94 | 62.4 | 1.2 | 82.6 |
| 0.05 | 12.54 | 1.84 | 64.1 | 1.8 | 82.6 |
| 0.06 | 14.19 | 2.27 | 62.0 | 3.2 | 82.6 |
| 0.07 | 16.35 | 3.17 | 73.9 | 11.9 | 82.5 |
| 0.08 | 18.78 | 4.34 | 82.0 | 15.5 | 82.5 |
| 0.09 | 21.10 | 5.48 | 90.1 | 21.3 | 82.5 |
| 0.10 | 22.91 | 6.30 | 100.0 | 20.6 | 82.4 |
| 0.11 | 23.88 | 6.53 | 102.4 | 26.9 | 82.4 |
| 0.12 | 23.82 | 6.03 | 101.3 | 29.3 | 82.4 |
| 0.13 | 22.75 | 4.85 | 93.5 | 23.0 | 82.3 |
| 0.14 | 20.87 | 3.18 | 85.3 | 25.0 | 82.3 |
| 0.15 | 18.57 | 1.34 | 77.5 | 21.6 | 82.3 |
| 0.16 | 16.34 | -0.29 | 62.3 | 18.7 | 82.2 |
| 0.17 | 14.64 | -1.36 | 58.1 | 18.7 | 82.2 |
| 0.18 | 13.83 | -1.63 | 59.6 | 13.4 | 82.1 |
| 0.19 | 14.11 | -1.02 | 55.4 | 8.8 | 82.1 |
| 0.20 | 15.43 | 0.35 | 63.8 | 14.1 | 82.1 |
| 0.21 | 17.56 | 2.21 | 77.8 | 11.9 | 82.0 |
| 0.22 | 20.10 | 4.20 | 86.8 | 20.5 | 82.0 |
| 0.23 | 22.60 | 5.92 | 94.7 | 22.8 | 82.0 |
| 0.24 | 24.61 | 7.05 | 103.1 | 32.1 | 81.9 |
| 0.25 | 25.78 | 7.42 | 109.1 | 28.1 | 81.9 |
| 0.26 | 25.93 | 7.00 | 113.1 | 26.1 | 81.9 |
| 0.27 | 25.05 | 5.96 | 106.1 | 29.6 | 81.8 |
| 0.28 | 23.30 | 4.63 | 93.1 | 28.3 | 81.8 |
| 0.29 | 20.97 | 3.39 | 85.9 | 22.5 | 81.7 |
| 0.30 | 18.41 | 2.64 | 78.8 | 19.3 | 81.7 |
| 0.31 | 15.93 | 2.68 | 68.7 | 8.5 | 81.7 |
| 0.32 | 13.75 | 3.66 | 67.9 | -4.7 | 81.6 |
| 0.33 | 12.00 | 5.56 | 69.3 | -15.3 | 81.6 |
| 0.34 | 10.63 | 8.17 | 69.2 | -20.0 | 81.6 |
| 0.35 | 9.52 | 11.13 | 72.4 | -29.1 | 81.5 |
| 0.36 | 8.47 | 14.05 | 82.2 | -41.0 | 81.5 |
| 0.37 | 7.31 | 16.54 | 81.4 | -48.4 | 81.4 |
| 0.38 | 5.92 | 18.30 | 79.9 | -61.0 | 81.4 |
| 0.39 | 4.29 | 19.21 | 76.6 | -66.7 | 81.4 |
| 0.40 | 2.50 | 19.28 | 71.7 | -71.0 | 81.3 |
| 0.41 | 0.75 | 18.69 | 72.5 | -81.1 | 81.3 |
| 0.42 | -0.73 | 17.72 | 60.4 | -82.0 | 81.3 |
| 0.43 | -1.71 | 16.67 | 59.5 | -77.1 | 81.2 |
| 0.44 | -2.06 | 15.82 | 56.1 | -76.9 | 81.2 |
| 0.45 | -1.76 | 15.30 | 52.0 | -72.1 | 81.1 |
| 0.46 | -0.96 | 15.15 | 56.3 | -74.5 | 81.1 |
| 0.47 | 0.09 | 15.24 | 63.3 | -71.7 | 81.1 |
| 0.48 | 1.06 | 15.36 | 54.4 | -65.6 | 81.0 |
| 0.49 | 1.63 | 15.29 | 60.2 | -66.7 | 81.0 |
| 0.50 | 1.57 | 14.84 | 65.5 | -64.3 | 81.0 |
| 0.51 | 0.80 | 13.91 | 62.1 | -69.9 | 80.9 |
| 0.52 | -0.63 | 12.56 | 54.0 | -66.2 | 80.9 |
| 0.53 | -2.48 | 10.92 | 43.3 | -68.6 | 80.8 |

… (14,946 more rows in the original file)

## RLDA\_26-118\_R2\_county.csv

[Open the file](inputs/RLDA_26-118_R2_county.csv) · CSV table, 502 KB

| # RLDA 26-118 | Truck PT-07 (6x4 vocational | 66000 lb GVW) |   |   |   |
|---|---|---|---|---|---|
| # Run R2 | County road |   |   |   |   |
| # Start | 2026-10-13 10:15 |   |   |   |   |
| # Distance\_mi | 1.96 |   |   |   |   |
| # Sample\_rate\_Hz | 100 |   |   |   |   |
| time\_s | FL\_kN | FR\_kN | SG1\_ue | SG2\_ue | speed\_mph |
| 0.00 | 5.01 | 2.27 | 43.6 | -24.8 | 65.3 |
| 0.01 | 3.04 | 0.29 | 27.0 | -20.7 | 65.3 |
| 0.02 | 2.05 | -0.78 | 26.5 | -31.9 | 65.3 |
| 0.03 | 2.22 | -0.74 | 31.0 | -27.9 | 65.2 |
| 0.04 | 3.47 | 0.32 | 29.6 | -20.3 | 65.2 |
| 0.05 | 5.51 | 2.14 | 47.6 | -22.3 | 65.1 |
| 0.06 | 7.88 | 4.27 | 52.6 | -18.9 | 65.1 |
| 0.07 | 10.09 | 6.24 | 69.2 | -21.2 | 65.1 |
| 0.08 | 11.69 | 7.63 | 78.8 | -17.4 | 65.0 |
| 0.09 | 12.39 | 8.15 | 73.8 | -13.8 | 65.0 |
| 0.10 | 12.10 | 7.70 | 70.4 | -15.6 | 64.9 |
| 0.11 | 10.91 | 6.38 | 67.7 | -14.2 | 64.9 |
| 0.12 | 9.07 | 4.44 | 60.8 | -16.9 | 64.9 |
| 0.13 | 6.94 | 2.22 | 43.6 | -16.6 | 64.8 |
| 0.14 | 4.89 | 0.08 | 30.9 | -22.5 | 64.8 |
| 0.15 | 3.24 | -1.67 | 26.6 | -23.1 | 64.7 |
| 0.16 | 2.19 | -2.81 | 19.5 | -27.7 | 64.7 |
| 0.17 | 1.85 | -3.25 | 20.9 | -22.7 | 64.6 |
| 0.18 | 2.17 | -3.02 | 19.3 | -19.8 | 64.6 |
| 0.19 | 2.99 | -2.26 | 26.6 | -19.1 | 64.6 |
| 0.20 | 4.13 | -1.15 | 25.2 | -18.2 | 64.5 |
| 0.21 | 5.34 | 0.10 | 41.2 | -17.3 | 64.5 |
| 0.22 | 6.42 | 1.31 | 44.1 | -18.7 | 64.4 |
| 0.23 | 7.18 | 2.29 | 46.5 | -19.4 | 64.4 |
| 0.24 | 7.52 | 2.96 | 52.3 | -18.2 | 64.4 |
| 0.25 | 7.37 | 3.25 | 54.6 | -23.5 | 64.3 |
| 0.26 | 6.79 | 3.21 | 45.5 | -23.4 | 64.3 |
| 0.27 | 5.87 | 2.92 | 43.1 | -19.4 | 64.2 |
| 0.28 | 4.83 | 2.56 | 39.7 | -23.4 | 64.2 |
| 0.29 | 3.89 | 2.34 | 35.5 | -28.9 | 64.2 |
| 0.30 | 3.30 | 2.46 | 37.3 | -26.4 | 64.1 |
| 0.31 | 3.25 | 3.06 | 44.6 | -34.9 | 64.1 |
| 0.32 | 3.83 | 4.20 | 44.1 | -35.2 | 64.0 |
| 0.33 | 4.99 | 5.80 | 50.6 | -34.1 | 64.0 |
| 0.34 | 6.57 | 7.68 | 62.6 | -32.8 | 63.9 |
| 0.35 | 8.32 | 9.55 | 69.0 | -31.8 | 63.9 |
| 0.36 | 9.95 | 11.14 | 74.8 | -29.7 | 63.9 |
| 0.37 | 11.25 | 12.23 | 82.0 | -28.8 | 63.8 |
| 0.38 | 12.13 | 12.76 | 85.7 | -23.8 | 63.8 |
| 0.39 | 12.62 | 12.80 | 89.2 | -23.4 | 63.7 |
| 0.40 | 12.89 | 12.55 | 85.9 | -28.4 | 63.7 |
| 0.41 | 13.16 | 12.30 | 88.1 | -18.6 | 63.7 |
| 0.42 | 13.63 | 12.29 | 92.8 | -21.1 | 63.6 |
| 0.43 | 14.41 | 12.70 | 93.8 | -23.7 | 63.6 |
| 0.44 | 15.46 | 13.55 | 97.0 | -22.0 | 63.5 |
| 0.45 | 16.61 | 14.70 | 97.6 | -16.5 | 63.5 |
| 0.46 | 17.61 | 15.93 | 108.8 | -15.6 | 63.5 |
| 0.47 | 18.15 | 16.96 | 107.5 | -18.7 | 63.4 |
| 0.48 | 18.02 | 17.54 | 111.6 | -20.5 | 63.4 |
| 0.49 | 17.10 | 17.54 | 111.0 | -23.6 | 63.3 |
| 0.50 | 15.45 | 16.95 | 101.1 | -28.0 | 63.3 |
| 0.51 | 13.27 | 15.90 | 91.3 | -30.2 | 63.2 |
| 0.52 | 10.85 | 14.59 | 85.5 | -33.2 | 63.2 |
| 0.53 | 8.53 | 13.29 | 76.7 | -36.2 | 63.2 |

… (14,946 more rows in the original file)

## RLDA\_26-118\_R3\_city.csv

[Open the file](inputs/RLDA_26-118_R3_city.csv) · CSV table, 602 KB

| # RLDA 26-118 | Truck PT-07 (6x4 vocational | 66000 lb GVW) |   |   |   |
|---|---|---|---|---|---|
| # Run R3 | City |   |   |   |   |
| # Start | 2026-10-13 13:28 |   |   |   |   |
| # Distance\_mi | 1.05 |   |   |   |   |
| # Sample\_rate\_Hz | 100 |   |   |   |   |
| time\_s | FL\_kN | FR\_kN | SG1\_ue | SG2\_ue | speed\_mph |
| 0.00 | 1.26 | 2.97 | 34.9 | -39.0 | 18.8 |
| 0.01 | 1.25 | 2.23 | 28.1 | -37.1 | 18.8 |
| 0.02 | 1.07 | 1.63 | 30.9 | -35.5 | 18.8 |
| 0.03 | 0.76 | 1.21 | 26.6 | -37.8 | 18.8 |
| 0.04 | 0.40 | 1.00 | 21.3 | -37.7 | 18.8 |
| 0.05 | 0.08 | 1.02 | 20.1 | -40.9 | 18.8 |
| 0.06 | -0.14 | 1.25 | 25.3 | -41.3 | 18.8 |
| 0.07 | -0.21 | 1.64 | 29.9 | -40.6 | 18.8 |
| 0.08 | -0.16 | 2.08 | 26.6 | -39.8 | 18.8 |
| 0.09 | -0.03 | 2.45 | 29.2 | -39.5 | 18.8 |
| 0.10 | 0.09 | 2.63 | 27.6 | -42.0 | 18.8 |
| 0.11 | 0.15 | 2.52 | 32.1 | -39.6 | 18.8 |
| 0.12 | 0.13 | 2.11 | 29.9 | -37.4 | 18.8 |
| 0.13 | 0.06 | 1.45 | 24.5 | -40.2 | 18.8 |
| 0.14 | 0.05 | 0.68 | 18.8 | -38.8 | 18.9 |
| 0.15 | 0.24 | -0.01 | 21.7 | -36.0 | 18.9 |
| 0.16 | 0.76 | -0.42 | 22.6 | -30.0 | 18.9 |
| 0.17 | 1.73 | -0.38 | 26.0 | -27.6 | 18.9 |
| 0.18 | 3.17 | 0.18 | 30.6 | -25.1 | 18.9 |
| 0.19 | 5.00 | 1.25 | 36.9 | -23.6 | 18.9 |
| 0.20 | 7.06 | 2.68 | 48.4 | -17.7 | 18.9 |
| 0.21 | 9.09 | 4.25 | 57.7 | -15.9 | 18.9 |
| 0.22 | 10.85 | 5.70 | 65.4 | -12.4 | 18.9 |
| 0.23 | 12.12 | 6.82 | 70.4 | -11.8 | 18.9 |
| 0.24 | 12.80 | 7.44 | 74.4 | -10.3 | 18.9 |
| 0.25 | 12.89 | 7.55 | 72.7 | -12.2 | 18.9 |
| 0.26 | 12.53 | 7.20 | 74.0 | -11.0 | 18.9 |
| 0.27 | 11.94 | 6.58 | 69.2 | -9.7 | 18.9 |
| 0.28 | 11.37 | 5.89 | 65.4 | -10.5 | 18.9 |
| 0.29 | 11.02 | 5.33 | 65.9 | -9.3 | 18.9 |
| 0.30 | 11.06 | 5.04 | 69.2 | -8.7 | 18.9 |
| 0.31 | 11.50 | 5.07 | 60.1 | -6.6 | 18.9 |
| 0.32 | 12.27 | 5.40 | 69.2 | -9.2 | 18.9 |
| 0.33 | 13.21 | 5.92 | 72.9 | -6.6 | 18.9 |
| 0.34 | 14.11 | 6.47 | 76.2 | -5.1 | 18.9 |
| 0.35 | 14.78 | 6.92 | 73.7 | -4.1 | 18.9 |
| 0.36 | 15.04 | 7.15 | 81.4 | -5.2 | 18.9 |
| 0.37 | 14.82 | 7.09 | 77.7 | -4.8 | 18.9 |
| 0.38 | 14.13 | 6.76 | 75.3 | -7.8 | 18.9 |
| 0.39 | 13.05 | 6.23 | 73.2 | -7.6 | 18.9 |
| 0.40 | 11.72 | 5.61 | 70.4 | -8.8 | 18.9 |
| 0.41 | 10.32 | 5.02 | 61.6 | -11.1 | 18.9 |
| 0.42 | 9.03 | 4.58 | 57.5 | -15.2 | 18.9 |
| 0.43 | 7.97 | 4.37 | 55.0 | -15.2 | 18.9 |
| 0.44 | 7.22 | 4.42 | 51.9 | -20.5 | 18.9 |
| 0.45 | 6.77 | 4.69 | 49.7 | -24.5 | 18.9 |
| 0.46 | 6.57 | 5.08 | 51.6 | -26.8 | 18.9 |
| 0.47 | 6.48 | 5.49 | 54.3 | -32.4 | 18.9 |
| 0.48 | 6.36 | 5.78 | 51.0 | -28.7 | 18.9 |
| 0.49 | 6.10 | 5.85 | 55.2 | -31.4 | 18.9 |
| 0.50 | 5.61 | 5.66 | 48.5 | -31.8 | 18.9 |
| 0.51 | 4.89 | 5.22 | 45.2 | -28.2 | 18.9 |
| 0.52 | 3.99 | 4.64 | 46.6 | -33.2 | 18.9 |
| 0.53 | 3.06 | 4.07 | 36.4 | -32.9 | 18.9 |

… (17,946 more rows in the original file)

## RLDA\_26-118\_R4\_haulroad.csv

[Open the file](inputs/RLDA_26-118_R4_haulroad.csv) · CSV table, 831 KB

| # RLDA 26-118 | Truck PT-07 (6x4 vocational | 66000 lb GVW) |   |   |   |
|---|---|---|---|---|---|
| # Run R4 | Haul road |   |   |   |   |
| # Start | 2026-10-14 09:06 |   |   |   |   |
| # Distance\_mi | 1.27 |   |   |   |   |
| # Sample\_rate\_Hz | 100 |   |   |   |   |
| time\_s | FL\_kN | FR\_kN | SG1\_ue | SG2\_ue | speed\_mph |
| 0.00 | 6.09 | 5.25 | 52.1 | -27.7 | 17.1 |
| 0.01 | 7.01 | 3.97 | 46.6 | -23.8 | 17.2 |
| 0.02 | 7.74 | 2.86 | 49.3 | -19.0 | 17.2 |
| 0.03 | 8.23 | 2.01 | 47.0 | -13.3 | 17.2 |
| 0.04 | 8.46 | 1.51 | 45.9 | -12.4 | 17.2 |
| 0.05 | 8.43 | 1.38 | 49.4 | -12.8 | 17.2 |
| 0.06 | 8.18 | 1.61 | 49.0 | -13.7 | 17.2 |
| 0.07 | 7.74 | 2.16 | 50.0 | -16.7 | 17.2 |
| 0.08 | 7.16 | 2.95 | 47.1 | -19.5 | 17.2 |
| 0.09 | 6.52 | 3.88 | 49.0 | -25.2 | 17.2 |
| 0.10 | 5.90 | 4.83 | 52.6 | -23.1 | 17.2 |
| 0.11 | 5.38 | 5.71 | 52.2 | -31.4 | 17.2 |
| 0.12 | 5.03 | 6.42 | 52.0 | -35.7 | 17.2 |
| 0.13 | 4.89 | 6.90 | 50.2 | -40.1 | 17.2 |
| 0.14 | 5.01 | 7.11 | 51.9 | -36.7 | 17.2 |
| 0.15 | 5.39 | 7.04 | 55.0 | -37.5 | 17.2 |
| 0.16 | 5.99 | 6.69 | 58.3 | -27.3 | 17.2 |
| 0.17 | 6.77 | 6.13 | 55.9 | -31.6 | 17.2 |
| 0.18 | 7.65 | 5.40 | 55.2 | -18.6 | 17.2 |
| 0.19 | 8.58 | 4.60 | 57.7 | -16.0 | 17.2 |
| 0.20 | 9.46 | 3.81 | 61.0 | -13.5 | 17.2 |
| 0.21 | 10.24 | 3.09 | 60.8 | -10.9 | 17.2 |
| 0.22 | 10.86 | 2.53 | 60.1 | -7.9 | 17.2 |
| 0.23 | 11.29 | 2.15 | 58.6 | -3.6 | 17.2 |
| 0.24 | 11.50 | 1.97 | 56.8 | -6.7 | 17.2 |
| 0.25 | 11.50 | 1.99 | 58.4 | 0.0 | 17.2 |
| 0.26 | 11.29 | 2.19 | 61.4 | -3.7 | 17.2 |
| 0.27 | 10.90 | 2.53 | 55.6 | -5.2 | 17.2 |
| 0.28 | 10.35 | 2.99 | 56.9 | -7.2 | 17.2 |
| 0.29 | 9.68 | 3.52 | 56.9 | -13.7 | 17.2 |
| 0.30 | 8.93 | 4.11 | 57.5 | -13.7 | 17.3 |
| 0.31 | 8.15 | 4.73 | 54.7 | -14.5 | 17.3 |
| 0.32 | 7.38 | 5.37 | 51.8 | -30.7 | 17.3 |
| 0.33 | 6.66 | 5.99 | 55.2 | -29.7 | 17.3 |
| 0.34 | 6.03 | 6.57 | 54.9 | -33.9 | 17.3 |
| 0.35 | 5.50 | 7.06 | 54.5 | -36.7 | 17.3 |
| 0.36 | 5.09 | 7.42 | 50.4 | -36.4 | 17.3 |
| 0.37 | 4.82 | 7.62 | 55.9 | -36.6 | 17.3 |
| 0.38 | 4.69 | 7.62 | 54.3 | -38.3 | 17.3 |
| 0.39 | 4.70 | 7.41 | 53.4 | -40.6 | 17.3 |
| 0.40 | 4.84 | 7.00 | 51.4 | -30.8 | 17.3 |
| 0.41 | 5.09 | 6.45 | 51.4 | -37.0 | 17.3 |
| 0.42 | 5.41 | 5.81 | 51.4 | -30.9 | 17.3 |
| 0.43 | 5.76 | 5.17 | 43.9 | -28.2 | 17.3 |
| 0.44 | 6.08 | 4.62 | 49.0 | -23.4 | 17.3 |
| 0.45 | 6.30 | 4.25 | 49.3 | -29.8 | 17.3 |
| 0.46 | 6.35 | 4.13 | 49.0 | -24.1 | 17.3 |
| 0.47 | 6.19 | 4.27 | 46.4 | -26.3 | 17.3 |
| 0.48 | 5.79 | 4.71 | 49.7 | -28.4 | 17.3 |
| 0.49 | 5.14 | 5.39 | 44.5 | -31.1 | 17.3 |
| 0.50 | 4.30 | 6.28 | 48.5 | -34.7 | 17.3 |
| 0.51 | 3.32 | 7.28 | 47.6 | -39.1 | 17.3 |
| 0.52 | 2.31 | 8.31 | 47.8 | -49.0 | 17.3 |
| 0.53 | 1.35 | 9.26 | 52.8 | -50.6 | 17.3 |

… (23,946 more rows in the original file)

## RLDA\_26-118\_R5\_jobsite.csv

[Open the file](inputs/RLDA_26-118_R5_jobsite.csv) · CSV table, 585 KB

| # RLDA 26-118 | Truck PT-07 (6x4 vocational | 66000 lb GVW) |   |   |   |
|---|---|---|---|---|---|
| # Run R5 | Jobsite |   |   |   |   |
| # Start | 2026-10-14 11:51 |   |   |   |   |
| # Distance\_mi | 0.35 |   |   |   |   |
| # Sample\_rate\_Hz | 100 |   |   |   |   |
| time\_s | FL\_kN | FR\_kN | SG1\_ue | SG2\_ue | speed\_mph |
| 0.00 | 6.67 | 6.10 | 51.9 | -29.7 | 8.2 |
| 0.01 | 4.62 | 4.25 | 42.1 | -29.9 | 8.2 |
| 0.02 | 0.60 | 1.04 | 30.1 | -33.5 | 8.2 |
| 0.03 | -4.66 | -2.86 | 7.2 | -42.2 | 8.2 |
| 0.04 | -10.12 | -6.53 | -20.8 | -56.2 | 8.2 |
| 0.05 | -14.63 | -9.00 | -38.7 | -60.5 | 8.2 |
| 0.06 | -17.22 | -9.50 | -41.1 | -67.0 | 8.2 |
| 0.07 | -17.28 | -7.63 | -41.6 | -72.9 | 8.2 |
| 0.08 | -14.72 | -3.48 | -25.6 | -73.4 | 8.2 |
| 0.09 | -9.99 | 2.37 | 1.0 | -69.8 | 8.2 |
| 0.10 | -3.98 | 8.95 | 32.2 | -68.4 | 8.2 |
| 0.11 | 2.21 | 15.15 | 63.3 | -67.2 | 8.2 |
| 0.12 | 7.43 | 19.88 | 90.5 | -57.2 | 8.2 |
| 0.13 | 10.80 | 22.35 | 102.0 | -55.8 | 8.2 |
| 0.14 | 11.81 | 22.18 | 102.9 | -46.4 | 8.2 |
| 0.15 | 10.43 | 19.49 | 92.6 | -49.8 | 8.2 |
| 0.16 | 7.09 | 14.83 | 74.8 | -49.0 | 8.2 |
| 0.17 | 2.57 | 9.10 | 49.3 | -50.3 | 8.2 |
| 0.18 | -2.15 | 3.36 | 25.3 | -49.6 | 8.2 |
| 0.19 | -6.08 | -1.35 | 0.5 | -53.8 | 8.2 |
| 0.20 | -8.42 | -4.21 | -16.3 | -53.2 | 8.2 |
| 0.21 | -8.73 | -4.83 | -16.1 | -51.9 | 8.2 |
| 0.22 | -6.99 | -3.22 | -4.3 | -47.6 | 8.2 |
| 0.23 | -3.63 | 0.11 | 13.5 | -45.8 | 8.2 |
| 0.24 | 0.61 | 4.36 | 35.4 | -41.6 | 8.2 |
| 0.25 | 4.86 | 8.59 | 55.0 | -38.6 | 8.2 |
| 0.26 | 8.29 | 11.94 | 77.5 | -32.4 | 8.2 |
| 0.27 | 10.36 | 13.81 | 82.1 | -34.4 | 8.2 |
| 0.28 | 10.85 | 13.97 | 81.0 | -36.2 | 8.2 |
| 0.29 | 9.93 | 12.61 | 80.1 | -34.1 | 8.2 |
| 0.30 | 8.06 | 10.24 | 65.0 | -33.9 | 8.1 |
| 0.31 | 5.87 | 7.52 | 58.5 | -37.0 | 8.1 |
| 0.32 | 3.97 | 5.13 | 37.1 | -33.2 | 8.1 |
| 0.33 | 2.82 | 3.59 | 38.3 | -32.4 | 8.1 |
| 0.34 | 2.61 | 3.16 | 32.1 | -30.8 | 8.1 |
| 0.35 | 3.27 | 3.81 | 38.8 | -30.1 | 8.1 |
| 0.36 | 4.52 | 5.26 | 45.7 | -28.9 | 8.1 |
| 0.37 | 5.96 | 7.11 | 56.9 | -34.2 | 8.1 |
| 0.38 | 7.24 | 8.93 | 64.8 | -32.2 | 8.1 |
| 0.39 | 8.11 | 10.41 | 66.4 | -34.3 | 8.1 |
| 0.40 | 8.55 | 11.40 | 76.2 | -36.1 | 8.1 |
| 0.41 | 8.70 | 11.93 | 76.3 | -38.5 | 8.1 |
| 0.42 | 8.80 | 12.12 | 76.0 | -36.4 | 8.1 |
| 0.43 | 9.07 | 12.12 | 73.6 | -32.0 | 8.1 |
| 0.44 | 9.66 | 12.01 | 75.5 | -31.9 | 8.1 |
| 0.45 | 10.53 | 11.77 | 79.6 | -26.1 | 8.1 |
| 0.46 | 11.49 | 11.27 | 79.3 | -24.0 | 8.1 |
| 0.47 | 12.30 | 10.35 | 80.7 | -17.9 | 8.1 |
| 0.48 | 12.72 | 8.92 | 75.7 | -11.4 | 8.1 |
| 0.49 | 12.62 | 7.02 | 75.4 | -8.9 | 8.1 |
| 0.50 | 12.03 | 4.84 | 69.3 | -6.0 | 8.1 |
| 0.51 | 11.10 | 2.70 | 57.6 | -3.3 | 8.1 |
| 0.52 | 10.01 | 0.89 | 55.7 | -9.1 | 8.1 |
| 0.53 | 8.88 | -0.37 | 44.9 | -7.9 | 8.1 |

… (17,946 more rows in the original file)

## RLDA\_26-118\_report.pdf

[Open the file](inputs/RLDA_26-118_report.pdf) · PDF, 256 KB

```
--- page 1 of 2 ---
Tolliver & Stroud Vehicles  |  RLDA 26-118  |  Issued 2026-11-06
Page 1
RLDA 26-118: V-rod frame bracket 5174820, road loads
Tariq Estrada, Road Load Data. Issued November 6, 2026.
1. What was measured
Prototype truck PT-07, 6x4 vocational chassis, ran five surfaces on October 13 and 14, 2026, with prototype
bracket 5174820 SN P-03 on the production frame and crossmember. The two V-rod legs were strain gauged
and calibrated as load cells. Two hot spots on the bracket were gauged. Channels were recorded at 100 Hz after
a 40 Hz anti-alias filter.
Channel
What it is
Sign and units
FL
Axial load in the left V-rod leg
Tension positive, kN
FR
Axial load in the right V-rod leg
Tension positive, kN
SG1
Hot spot HS-1, weld toe of center gusset to base plate
Microstrain, extrapolated
SG2
Hot spot HS-2, weld toe of left side flange to base plate
Microstrain, extrapolated
speed
GPS speed
mph
SG1 and SG2 are each a pair of gauges at 0.4t and 1.0t from the toe. The files hold the value already
extrapolated to the toe, normal to the weld. Use E = 207 GPa and treat it as uniaxial. The right side flange is the
mirror image of the left and was not gauged; there were no spare channels. Gauge zeros were taken with the
legs disconnected, then drifted a little with temperature.
2. Runs
Run
Route
Start
Length (s)
Distance
(mi)
File
R1
Highway, I-10 near Sealy
Oct 13 08:42
150
2.58
RLDA_26-118_R1_highway.csv
R2
County road, FM 362 and FM 529
Oct 13 10:15
150
1.96
RLDA_26-118_R2_county.csv
R3
City, Westheimer and Hillcroft
Oct 13 13:28
180
1.05
RLDA_26-118_R3_city.csv
R4
Haul road, Brazos pit, two laps
Oct 14 09:06
240
1.27
RLDA_26-118_R4_haulroad.csv
R5
Jobsite, proving area south lot
Oct 14 11:51
180
0.35
RLDA_26-118_R5_jobsite.csv
Each run is cut to a whole number of laps and holds loaded and empty running in the usual proportion for that
surface. Use each file as it stands and scale by distance.
3. Channel summary
Run
FL min
FL max
FL
st.dev.
FR min
FR max
FR
st.dev.
SG1 min
SG1 max
SG2 min
SG2 max
R1
-24.5
43.8
6.7
-22.6
52.0
6.7
-86
260
-150
95
R2
-49.6
54.8
9.9
-36.2
49.2
9.3
-195
293
-233
147
R3
-42.5
55.0
9.4
-40.0
52.5
9.1
-187
294
-130
56
R4
-48.6
66.3
11.6
-47.3
69.1
11.3
-197
358
-181*
203*
R5
-57.8
66.5
10.1
-54.5
61.9
9.9
-145
167
-367
306
Loads in kN, strains in microstrain. *First 70 s of the run only; see section 4.

--- page 2 of 2 ---
Tolliver & Stroud Vehicles  |  RLDA 26-118  |  Issued 2026-11-06
Page 2
4. Run log notes
R1. Clean. Light crosswind.
R2. Clean. Some loose chip seal near FM 529.
R3. Clean. Heavier traffic than planned, so more stops than the July pilot run.
R4. SG2 went open at 71 s when a rock cut the lead wire. The channel reads 9999.9 from there on. FL, FR and
SG1 were checked on the truck afterwards and are good for the full run. The pit entrance section is at the start
of the lap and the bench ramps come after it. Not re-run, as the pit was only ours for the morning.
R5. SG2 rewired at the pit and shunt checked before the run. Clean.
Figure 1. Run R4, haul road, all four channels. SG2 is off scale after 71 s.
5. Calibration
V-rod legs: calibrated in the 250 kN frame on September 29, 2026, linear within 0.6 % of reading to 100 kN,
crosstalk between legs under 0.3 %. Strain channels: shunt checked before and after each day.
P-03 was pulled from the truck on October 20 and sent to the Structural Test lab with its gauges in place.
```

## TS-4\_rig\_data\_book.pdf

[Open the file](inputs/TS-4_rig_data_book.pdf) · PDF, 58 KB

```
--- page 1 of 3 ---
Tolliver & Stroud Vehicles  |  Structural Test lab  |  TS-4 data book, rev 11, 2026-12-04
Page 1
Test station TS-4: rig data book
Bobby Soto, Structural Test lab, Houston. Revision 11, December 4, 2026.
1. Station
TS-4 is a 3.6 m x 6.0 m T-slot bedplate with a reaction frame and two servo-hydraulic actuators that pivot to any
angle from 0 to 45 degrees off the centerline. Both actuators are under load control from one controller and
may run at any phase to each other.
Item
Value
Actuators
2 off, double acting, equal area, spherical clevis each end
Force rating, each
100 kN at 207 bar supply
Effective piston area, each
4,831 mm²
Stroke, each
150 mm (±75 mm)
Servovalve, each
57 L/min rated at 70 bar drop
Load cell, each
±125 kN, 0.5 % of reading, calibration due 2027-08-14
Displacement
LVDT in each actuator, ±75 mm, resolution 0.01 mm
Strain inputs
4 quarter-bridge channels, logged with peak and valley every cycle
Oil for TS-4
60 L/min average flow for the two actuators together. Accumulators at the actuators
carry the peaks. TS-2 and TS-6 hold the rest of the pump until March 2027.
Frequency
8 Hz maximum on this station in load control
2. Fixtures on hand for V-rod brackets
Fixture
Description
Install and align
FX-090
75 mm ductile iron plate bolted to the T-slots. Bracket bolts straight to the plate through six
drilled and bushed holes.
1 day
FX-118
Two 1.4 m lengths of production rail with a production crossmember between them. Rail
ends clamped to pedestals. Bracket bolts to the crossmember as on the truck.
3 days
Dummy V-rod legs with spherical ends, instrumented, fit either fixture. Leg angle is 32 degrees each side of the
centerline, set with the gauge bar.
3. Static survey, bracket 5174820 SN P-03
Run November 23 and 24, 2026, by Zachary Arnold with the RLDA gauges still on the part. SG2 was rewired and
shunt checked first. Strains are zeroed at no load. Displacement is measured at each actuator clevis, tension
positive.

--- page 2 of 3 ---
Tolliver & Stroud Vehicles  |  Structural Test lab  |  TS-4 data book, rev 11, 2026-12-04
Page 2
On FX-090
Case
FL (kN)
FR (kN)
SG1 (µε)
SG2 (µε)
Left actuator (mm)
Right actuator (mm)
1
+40
0
+116
+78
+1.01
-0.06
2
-40
0
-116
-77
-1.04
+0.07
3
0
+40
+104
-51
-0.07
+1.04
4
0
-40
-107
+50
+0.09
-1.02
5
+40
+40
+224
+25
+0.94
+0.97
6
-40
-40
-219
-23
-0.96
-0.95
7
+40
-40
+11
+129
+1.11
-1.10
8
-40
+40
-13
-127
-1.11
+1.10
On FX-118
Case
FL (kN)
FR (kN)
SG1 (µε)
SG2 (µε)
Left actuator (mm)
Right actuator (mm)
1
+40
0
+105
+126
+3.66
-0.80
2
-40
0
-106
-126
-3.65
+0.79
3
0
+40
+97
-95
-0.80
+3.66
4
0
-40
-98
+96
+0.78
-3.65
5
+40
+40
+203
+28
+2.85
+2.87
6
-40
-40
-201
-30
-2.85
-2.87
7
+40
-40
+9
+221
+4.45
-4.45
8
-40
+40
-11
-221
-4.45
+4.44
4. Running time and calendar
Item
Plan on
TS-4 booked for bracket 5174820
Mon Jan 11 to Fri Feb 19, 2027, both days included
Next job
Cab mount program starts install on Sat Feb 20. No overlap.
Running hours
20 hours per calendar day, seven days a week. The other 4 hours cover daily
checks and inspection stops. Nights and weekends run unattended under
interlock.
Pump room shutdown
Sat Jan 30 and Sun Jan 31, filter and cooler work. No oil to any station.
Static survey and tuning after fixture install
1 day
Bracket change, including torque, zero and
restart
1 day between brackets
Strip the station at the end
1 day
Step change in a block program
12 s, loads ramp to zero and back
5. Interlocks
Each can be set to hold, ramp to zero, or pump off: load upper and lower limit, load error (command less
feedback, peak), displacement upper and lower limit, displacement range change from a stored baseline, strain
limit on any logged channel, oil temperature, oil level, guard door, E-stop. Unattended running needs load,
displacement and guard interlocks all live.

--- page 3 of 3 ---
Tolliver & Stroud Vehicles  |  Structural Test lab  |  TS-4 data book, rev 11, 2026-12-04
Page 3
6. Block program file
The controller reads a plain CSV. The first three lines are the title, the bracket part number and the number of
passes. Line 4 is the column header, exactly as shown. One row is one step. The whole list of steps is one pass,
and the controller repeats it for the number of passes given. All waves are sine. PHASE_DEG is the lag of FR
behind FL, 0 to 359. Limits: 40 steps, 999 passes, cycles a whole number of 50 or more. Amplitude is half the
peak-to-peak. Lines must not have trailing notes.
TITLE,Mirror arm shake 26-071
PART,5170466
PASSES,12
STEP,FL_MEAN_KN,FL_AMP_KN,FR_MEAN_KN,FR_AMP_KN,PHASE_DEG,FREQ_HZ,CYCLES
1,0.0,2.4,0.0,2.4,0,6.0,1500
2,0.5,3.1,0.5,3.1,90,5.0,400
```

## vocational\_fleet\_duty\_2026.xlsx

[Open the file](inputs/vocational_fleet_duty_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Trucks**

| Vocational 6x4 fleet duty, telematics, Nov 2025 to Oct 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Miles by surface class. Customer trucks with V-rod tandem suspension. Trucks with under 90 days of data already removed. R. Lee, Reliability, 2026-11-09 |   |   |   |   |   |   |   |   |   |
| Unit | Vocation | Home base | Days monitored | Highway (mi) | County road (mi) | City (mi) | Haul road (mi) | Jobsite (mi) | Total (mi) |
| TL-1029 | Mixer 6x4 | Corpus Christi, TX | 244 | 1419 | 3248 | 5278 | 22 | 469 | 10436 |
| TL-1068 | Heavy haul tractor | Lake Charles, LA | 365 | 22132 | 15964 | 2777 | 10459 | 1 | 51333 |
| TL-1122 | Dump 6x4 | Conroe, TX | 365 | 3208 | 6536 | 6202 | 3795 | 1220 | 20961 |
| TL-1125 | Dump 6x4 | Houston, TX | 181 | 3837 | 2133 | 946 | 3547 | 36 | 10499 |
| TL-1127 | Flatbed/crane | Houston, TX | 297 | 10688 | 5776 | 4510 | 1960 | 999 | 23933 |
| TL-1134 | Water/fuel service | Shreveport, LA | 365 | 5491 | 6817 | 2221 | 4537 | 61 | 19127 |
| TL-1135 | Heavy haul tractor | San Antonio, TX | 365 | 30687 | 12278 | 3241 | 1829 | 0 | 48035 |
| TL-1141 | Mixer 6x4 | Baton Rouge, LA | 365 | 1833 | 3388 | 10093 | 5 | 1797 | 17116 |
| TL-1202 | Dump 6x4 | Lake Charles, LA | 365 | 4303 | 4032 | 1586 | 8516 | 381 | 18818 |
| TL-1241 | Dump 6x4 | Houston, TX | 365 | 3681 | 6314 | 1955 | 7502 | 69 | 19521 |
| TL-1267 | Flatbed/crane | Houston, TX | 181 | 4648 | 4320 | 3658 | 25 | 539 | 13190 |
| TL-1304 | Dump 6x4 | Lake Charles, LA | 338 | 5279 | 8294 | 1329 | 4138 | 2172 | 21212 |
| TL-1338 | Dump 6x4 | Tulsa, OK | 365 | 5905 | 5664 | 3964 | 7296 | 475 | 23304 |
| TL-1350 | Water/fuel service | Shreveport, LA | 244 | 3810 | 5982 | 426 | 1943 | 985 | 13146 |
| TL-1355 | Flatbed/crane | Shreveport, LA | 365 | 5946 | 9274 | 5848 | 81 | 631 | 21780 |
| TL-1382 | Mixer 6x4 | Conroe, TX | 365 | 1675 | 1876 | 9508 | 587 | 771 | 14417 |
| TL-1428 | Mixer 6x4 | Corpus Christi, TX | 297 | 727 | 3003 | 5287 | 615 | 1050 | 10682 |
| TL-1447 | Mixer 6x4 | Baton Rouge, LA | 126 | 395 | 1745 | 2326 | 793 | 757 | 6016 |
| TL-1460 | Dump 6x4 | Lake Charles, LA | 365 | 4329 | 3899 | 3941 | 5349 | 1573 | 19091 |
| TL-1471 | Mixer 6x4 | Midland, TX | 181 | 571 | 2666 | 3074 | 24 | 747 | 7082 |
| TL-1477 | Flatbed/crane | Tulsa, OK | 365 | 14657 | 6604 | 5570 | 756 | 1676 | 29263 |
| TL-1492 | Water/fuel service | Tulsa, OK | 365 | 4629 | 6463 | 5149 | 1302 | 727 | 18270 |
| TL-1500 | Dump 6x4 | San Antonio, TX | 365 | 5571 | 6108 | 3278 | 5564 | 1436 | 21957 |
| TL-1518 | Water/fuel service | Shreveport, LA | 365 | 1925 | 5126 | 575 | 2124 | 74 | 9824 |
| TL-1521 | Mixer 6x4 | Tulsa, OK | 244 | 973 | 765 | 4192 | 1830 | 1080 | 8840 |
| TL-1537 | Flatbed/crane | Beaumont, TX | 338 | 8576 | 5133 | 5486 | 1208 | 769 | 21172 |
| TL-1545 | Flatbed/crane | Shreveport, LA | 181 | 9435 | 1987 | 959 | 19 | 829 | 13229 |
| TL-1557 | Heavy haul tractor | Beaumont, TX | 365 | 34683 | 8500 | 6534 | 113 | 1 | 49831 |
| TL-1568 | Dump 6x4 | Lake Charles, LA | 365 | 4262 | 11546 | 3698 | 8225 | 20 | 27751 |
| TL-1586 | Dump 6x4 | Lake Charles, LA | 365 | 3166 | 6736 | 5027 | 1878 | 87 | 16894 |
| TL-1596 | Mixer 6x4 | San Antonio, TX | 126 | 1552 | 240 | 2867 | 86 | 311 | 5056 |
| TL-1639 | Flatbed/crane | Midland, TX | 126 | 5524 | 2418 | 1161 | 589 | 80 | 9772 |
| TL-1652 | Water/fuel service | Shreveport, LA | 351 | 4586 | 3934 | 657 | 1986 | 1439 | 12602 |
| TL-1673 | Water/fuel service | Baton Rouge, LA | 351 | 3412 | 7726 | 3366 | 3567 | 534 | 18605 |
| TL-1720 | Mixer 6x4 | Shreveport, LA | 365 | 1996 | 2103 | 13080 | 507 | 1013 | 18699 |
| TL-1750 | Dump 6x4 | Corpus Christi, TX | 244 | 3294 | 3763 | 2754 | 4666 | 15 | 14492 |
| TL-1764 | Dump 6x4 | Conroe, TX | 365 | 6647 | 4564 | 4078 | 2234 | 5 | 17528 |
| TL-1797 | Heavy haul tractor | Midland, TX | 365 | 26188 | 11918 | 10340 | 310 | 2 | 48758 |
| TL-1811 | Flatbed/crane | Shreveport, LA | 351 | 10533 | 5232 | 2407 | 2538 | 1656 | 22366 |
| TL-1820 | Dump 6x4 | Conroe, TX | 365 | 10283 | 7160 | 2883 | 1965 | 531 | 22822 |
| TL-1827 | Heavy haul tractor | San Antonio, TX | 181 | 13514 | 8032 | 641 | 59 | 567 | 22813 |
| TL-1832 | Mixer 6x4 | Beaumont, TX | 244 | 715 | 2622 | 5022 | 76 | 694 | 9129 |
| TL-1881 | Mixer 6x4 | Houston, TX | 338 | 5837 | 3032 | 5548 | 25 | 544 | 14986 |
| TL-1906 | Mixer 6x4 | Shreveport, LA | 297 | 2327 | 1460 | 6192 | 381 | 207 | 10567 |
| TL-1917 | Dump 6x4 | Corpus Christi, TX | 244 | 6434 | 2942 | 1913 | 1650 | 1155 | 14094 |
| TL-1918 | Flatbed/crane | Midland, TX | 181 | 5122 | 4668 | 1842 | 43 | 1530 | 13205 |
| TL-1937 | Flatbed/crane | Lake Charles, LA | 126 | 3643 | 1638 | 2615 | 892 | 205 | 8993 |
| TL-1959 | Mixer 6x4 | Midland, TX | 365 | 1814 | 3809 | 3552 | 430 | 658 | 10263 |
| TL-1960 | Mixer 6x4 | Conroe, TX | 297 | 1042 | 1785 | 6937 | 2208 | 1464 | 13436 |
| TL-1961 | Dump 6x4 | Tulsa, OK | 365 | 3512 | 2957 | 1322 | 4116 | 1527 | 13434 |
| TL-1971 | Dump 6x4 | Lake Charles, LA | 351 | 5868 | 3885 | 2599 | 2846 | 1361 | 16559 |
| TL-1979 | Water/fuel service | Tulsa, OK | 181 | 1300 | 3033 | 172 | 1547 | 748 | 6800 |

**Sheet: By vocation**

| Miles by vocation (sum of monitored trucks) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Vocation | Trucks | Highway | County road | City | Haul road | Jobsite | Total |
| Dump 6x4 | 16 | 79579 | 86533 | 47475 | 73287 | 12063 | 298937 |
| Mixer 6x4 | 14 | 22876 | 31742 | 82956 | 7589 | 11562 | 156725 |
| Flatbed/crane | 10 | 78772 | 47050 | 34056 | 8111 | 8914 | 176903 |
| Water/fuel service | 7 | 25153 | 39081 | 12566 | 17006 | 4568 | 98374 |
| Heavy haul tractor | 5 | 127204 | 56692 | 23533 | 12770 | 571 | 220770 |
| All | 52 | 333584 | 261098 | 200586 | 118763 | 37678 | 951709 |

**Sheet: Surface classes**

| Class | How telematics assigns it | RLDA run |
|---|---|---|
| Highway | Posted speed 55 mph and up, divided or controlled access | R1 |
| County road | Paved two-lane outside city limits, 35 to 55 mph, includes chip seal and patched asphalt | R2 |
| City | Inside city limits, frequent stops, speed under 45 mph | R3 |
| Haul road | Unpaved, over 0.5 mile long: quarry, pit, lease and plantation roads | R4 |
| Jobsite | Off-road maneuvering, under 12 mph, inside a customer geofence | R5 |

## vrod\_bracket\_test\_history.xlsx

[Open the file](inputs/vrod_bracket_test_history.xlsx) · Excel workbook, 11 KB

**Sheet: Lab tests**

| V-rod frame bracket 5168033 (current production): lab tests 2019 to 2024 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cycles to first 10 mm crack, or to stop. Z. Arnold, compiled from rig logs 2026-11-17 |   |   |   |   |   |   |   |   |   |   |
| Test no. | Series | Date off rig | Station | Fixture | Leg load amplitude (kN) | Phase between legs (deg) | Freq (Hz) | Cycles | Result | Location / remark |
| 19-101 | DTP-0391 | 2019-05-06 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 19-108 | DTP-0391 | 2019-05-09 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 19-115 | DTP-0391 | 2019-05-12 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 19-122 | DTP-0391 | 2019-05-15 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 19-129 | DTP-0391 | 2019-05-18 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 19-136 | DTP-0391 | 2019-05-21 | TS-4 | FX-090 | 55 | 0 | 3 | 500000 | No crack | Stopped at 500,000 per procedure |
| 21-143 | Over-test 21-03 | 2021-08-09 | TS-4 | FX-090 | 70 | 0 | 3 | 420000 | No crack | Stopped, rig needed |
| 21-150 | Over-test 21-03 | 2021-08-11 | TS-4 | FX-090 | 70 | 0 | 3 | 96200 | Crack | Bolt hole 3, fretting under washer |
| 21-157 | Over-test 21-03 | 2021-08-13 | TS-4 | FX-090 | 70 | 0 | 3 | 171500 | Crack | Center gusset toe |
| 21-164 | Over-test 21-03 | 2021-08-16 | TS-4 | FX-090 | 70 | 0 | 3 | 259300 | Crack | Center gusset toe |
| 21-171 | Over-test 21-03 | 2021-08-18 | TS-4 | FX-090 | 70 | 0 | 3 | 214800 | Crack | Center gusset toe |
| 21-178 | Over-test 21-03 | 2021-08-20 | TS-4 | FX-090 | 70 | 0 | 3 | 331900 | Crack | Center gusset toe |
| 21-185 | Over-test 21-03 | 2021-08-23 | TS-4 | FX-090 | 70 | 0 | 3 | 348100 | Crack | Bolt hole 5, fretting under washer |
| 21-192 | Over-test 21-03 | 2021-08-25 | TS-4 | FX-090 | 70 | 0 | 3 | 402700 | Crack | Center gusset toe |
| 21-199 | Over-test 21-03 | 2021-08-27 | TS-4 | FX-090 | 70 | 0 | 3 | 284600 | Crack | Center gusset toe |
| 21-206 | Over-test 21-03 | 2021-08-30 | TS-4 | FX-090 | 70 | 0 | 3 | 420000 | No crack | Stopped, rig needed |
| 24-213 | INV-24-07 | 2024-09-20 | TS-2 | FX-118 | 45 | 180 | 2.5 | 412300 | Crack | Side flange toe, LH |
| 24-220 | INV-24-07 | 2024-09-27 | TS-2 | FX-118 | 45 | 180 | 2.5 | 1016400 | Crack | Side flange toe, RH |
| 24-227 | INV-24-07 | 2024-10-08 | TS-2 | FX-118 | 45 | 180 | 2.5 | 1641900 | Crack | Side flange toe, LH |
| 24-234 | INV-24-07 | 2024-10-16 | TS-2 | FX-118 | 45 | 180 | 2.5 | 1093700 | Crack | Side flange toe, LH and RH |
| 24-241 | INV-24-07 | 2024-10-21 | TS-2 | FX-118 | 45 | 180 | 2.5 | 655800 | Crack | Side flange toe, RH |
| 24-248 | INV-24-07 | 2024-10-30 | TS-2 | FX-118 | 45 | 180 | 2.5 | 1318200 | Crack | Side flange toe, LH |
| 24-255 | INV-24-07 | 2024-11-05 | TS-2 | FX-118 | 45 | 180 | 2.5 | 742100 | Crack | Side flange toe, RH |
| 24-262 | INV-24-07 | 2024-11-11 | TS-2 | FX-118 | 45 | 180 | 2.5 | 871500 | Crack | Side flange toe, LH |

**Sheet: Field claims**

| Warranty and campaign claims, bracket 5168033, trucks built 2020 to 2023 |   |   |   |   |
|---|---|---|---|---|
| Claim | Repair date | Vocation | Odometer (mi) | Dealer description |
| W229379 | 2022-03-30 | Mixer 6x4 | 77160 | V-rod bracket cracked at flange, right side |
| W245588 | 2022-05-07 | Mixer 6x4 | 112330 | Crack along edge of flange weld, RH. Replaced bracket and bolts |
| W235545 | 2022-06-02 | Mixer 6x4 | 146700 | Found crack LH flange weld at PM |
| W258325 | 2022-07-09 | Mixer 6x4 | 116400 | Found crack LH flange weld at PM |
| W235911 | 2022-08-17 | Dump 6x4 | 98390 | V-rod bracket cracked at flange, right side |
| W221215 | 2022-09-29 | Mixer 6x4 | 161200 | Found crack LH flange weld at PM |
| W235143 | 2022-11-21 | Dump 6x4 | 128870 | Bracket bolts loose, retorqued. No crack found |
| W252616 | 2022-12-24 | Mixer 6x4 | 128800 | Crack at side flange weld, left |
| W237317 | 2023-01-28 | Water/fuel service | 113340 | Crack at side flange weld, left |
| W250294 | 2023-03-23 | Water/fuel service | 164570 | Found crack LH flange weld at PM |
| W235866 | 2023-04-21 | Dump 6x4 | 115540 | Bracket flange cracked both sides |
| W254926 | 2023-05-28 | Water/fuel service | 164530 | V-rod bracket cracked at flange, right side |
| W248033 | 2023-07-27 | Water/fuel service | 44040 | Found crack LH flange weld at PM |
| W225974 | 2023-09-13 | Dump 6x4 | 93490 | Crack at side flange weld, left |
| W257982 | 2023-09-29 | Dump 6x4 | 118000 | Tower bracket cracked at frame side weld |
| W226930 | 2023-11-28 | Dump 6x4 | 147670 | Crack at center gusset |
| W256171 | 2023-12-25 | Dump 6x4 | 83980 | Found crack LH flange weld at PM |
| W244595 | 2024-02-12 | Mixer 6x4 | 81990 | Bracket flange cracked both sides |
| W248307 | 2024-03-26 | Water/fuel service | 137290 | V-rod bracket cracked at flange, right side |
| W240109 | 2024-05-01 | Mixer 6x4 | 114570 | Bracket flange cracked both sides |
| W256597 | 2024-05-30 | Dump 6x4 | 150830 | V-rod bracket cracked at flange, right side |
