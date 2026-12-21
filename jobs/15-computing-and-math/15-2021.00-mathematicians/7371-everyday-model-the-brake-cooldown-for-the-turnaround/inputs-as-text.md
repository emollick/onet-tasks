# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-014\_thermal\_model\_requirements.docx

[Open the file](inputs/MS-014_thermal_model_requirements.docx) · Word document, 38 KB

MS-014 rev D \| Modeling & Simulation, Stillwater Wheel & Brake \| 2 February 2026 \| Owner: P. Anderson

#### 1. Scope

The turnaround simulator (TAS) steps a whole airline day, brake by brake. It needs a thermal model of each brake that is small enough to call thousands of times, and that can be trusted for energies, outside temperatures and fan use between the test points. This document sets the calling interface, the acceptance limits and the contents of the model note. The form of the model is the modeler’s choice.

#### 2. Module

One Python file, with one public function:

> simulate(times_s, stops, fan, oat_c, pack0_c, wheel0_c)  
> -\> (pack_c, wheel_c)

| **Argument**      | **Meaning**                                                                                              |
|-------------------|----------------------------------------------------------------------------------------------------------|
| times_s           | Output times in seconds. Increasing, starts at 0, may be unevenly spaced, steps from 1 s to 120 s        |
| stops             | List of (start_s, energy_MJ, duration_s). Brake power falls linearly to zero over the stop. May be empty |
| fan               | List of (on_s, off_s) intervals. Empty list means fan off throughout                                     |
| oat_c             | Outside air temperature, °C, constant over the call                                                      |
| pack0_c, wheel0_c | Heat pack and wheel temperatures at time 0, °C                                                           |
| pack_c, wheel_c   | Returned numpy arrays, same length as times_s, °C                                                        |

- Runs on Python 3.11 with numpy only. No scipy on the TAS host. No file reads.

- All parameters in one dictionary at the top of the file, with units.

- Results at a given time may not move by more than 0.5 °C when the caller changes the output spacing.

- A three-hour case at 10 s spacing returns in under 1 second.

- Extra internal states are allowed. Start them from pack0_c, wheel0_c and oat_c.

#### 3. Comparing with test

- Heat pack temperature is the mean of the pack thermocouples that are working. Wheel temperature is the fuse plug boss thermocouple.

- Leave out the first 120 s after each brake application. The discs are still evening out and the thermocouples do not represent the bulk.

- Fit on calibration runs only. Held-out runs are for checking.

#### 4. Acceptance limits

Each held-out run must meet all four.

| **Quantity**                                                    | **Limit** |
|-----------------------------------------------------------------|-----------|
| Heat pack temperature, RMS error                                | 8 °C      |
| Wheel temperature, RMS error                                    | 3 °C      |
| Peak wheel temperature, error                                   | ±4 °C     |
| Time for heat pack to fall to 250 °C after the last stop, error | ±4 min    |

#### 5. Cooling chart

The cooling chart is an Excel workbook computed with the module. For each combination of brake energy, outside temperature and fan use it gives:

- minutes from brake application until the heat pack is at or below the dispatch limit, rounded up to the next whole minute

- peak wheel temperature, to the nearest °C, with every case at or above the wheel caution temperature marked

Chart cases use a single 25 s stop with pack and wheel starting at outside temperature. Fan-on cases have the fan running from 300 s after brake application until the end. Chart values are nominal. Product Support adds the operating margin when it builds the airline’s page, so do not add one.

#### 6. Model note

A Word document of about four to six pages that another modeler could rebuild the model from. It covers:

- the equations, with the assumptions behind them and why this form was chosen over simpler ones

- fitted parameters with units and 95 % intervals. Points within a run are not independent, and the interval has to allow for that

- plots of model against test, with residuals

- the acceptance table for the held-out runs

- the range the model is good for, and any chart cases outside the tested range

## SW-2270\_dyno\_log.csv

[Open the file](inputs/SW-2270_dyno_log.csv) · CSV table, 128 KB

| run | t\_s | T\_pack1\_C | T\_pack2\_C | T\_wheel\_C | T\_cell\_C | fan |
|---|---|---|---|---|---|---|
| R01 | 0 | 21.3 | 22.3 | 21.9 | 21.1 | 0 |
| R01 | 10 | 270.0 | 247.4 | 21.6 | 21.2 | 0 |
| R01 | 20 | 343.7 | 319.5 | 22.0 | 21.1 | 0 |
| R01 | 30 | 341.0 | 321.8 | 22.1 | 21.1 | 0 |
| R01 | 40 | 338.9 | 322.7 | 22.7 | 21.2 | 0 |
| R01 | 50 | 335.8 | 323.4 | 23.1 | 21.2 | 0 |
| R01 | 60 | 334.1 | 323.4 | 23.4 | 21.1 | 0 |
| R01 | 70 | 332.5 | 323.7 | 22.9 | 21.0 | 0 |
| R01 | 80 | 331.5 | 324.8 | 23.2 | 21.1 | 0 |
| R01 | 90 | 330.4 | 324.0 | 23.9 | 21.1 | 0 |
| R01 | 100 | 329.4 | 323.5 | 23.6 | 21.2 | 0 |
| R01 | 110 | 327.8 | 322.4 | 24.3 | 21.1 | 0 |
| R01 | 120 | 326.5 | 323.1 | 24.0 | 21.3 | 0 |
| R01 | 130 | 325.5 | 321.1 | 24.5 | 21.1 | 0 |
| R01 | 140 | 325.8 | 321.4 | 25.3 | 21.0 | 0 |
| R01 | 150 | 325.1 | 320.1 | 24.5 | 21.2 | 0 |
| R01 | 160 | 323.5 | 319.7 | 25.0 | 21.3 | 0 |
| R01 | 170 | 323.9 | 319.5 | 25.5 | 21.2 | 0 |
| R01 | 180 | 323.0 | 319.5 | 25.7 | 21.2 | 0 |
| R01 | 190 | 321.5 | 316.7 | 25.9 | 21.1 | 0 |
| R01 | 200 | 319.7 | 316.5 | 26.2 | 21.2 | 0 |
| R01 | 210 | 321.3 | 316.2 | 26.3 | 21.0 | 0 |
| R01 | 220 | 320.3 | 314.6 | 26.7 | 21.2 | 0 |
| R01 | 230 | 318.4 | 315.2 | 27.1 | 21.4 | 0 |
| R01 | 240 | 318.8 | 313.8 | 26.6 | 21.1 | 0 |
| R01 | 250 | 316.9 | 313.3 | 26.9 | 21.0 | 0 |
| R01 | 260 | 316.9 | 313.0 | 27.9 | 21.1 | 0 |
| R01 | 270 | 315.7 | 313.0 | 27.8 | 21.1 | 0 |
| R01 | 280 | 314.9 | 312.5 | 28.1 | 21.2 | 0 |
| R01 | 290 | 313.6 | 311.9 | 28.0 | 21.2 | 0 |
| R01 | 300 | 313.3 | 309.8 | 28.1 | 21.1 | 0 |
| R01 | 310 | 313.1 | 309.5 | 28.4 | 21.2 | 0 |
| R01 | 320 | 312.7 | 308.3 | 28.5 | 21.3 | 0 |
| R01 | 330 | 311.5 | 308.9 | 29.1 | 21.1 | 0 |
| R01 | 340 | 311.8 | 308.5 | 29.2 | 21.1 | 0 |
| R01 | 350 | 310.7 | 307.8 | 29.2 | 21.2 | 0 |
| R01 | 360 | 309.1 | 308.6 | 29.7 | 21.2 | 0 |
| R01 | 370 | 309.2 | 306.2 | 29.2 | 21.2 | 0 |
| R01 | 380 | 307.8 | 306.3 | 29.6 | 21.2 | 0 |
| R01 | 390 | 308.5 | 305.1 | 30.4 | 21.1 | 0 |
| R01 | 400 | 306.6 | 305.0 | 30.0 | 21.2 | 0 |
| R01 | 410 | 305.9 | 303.2 | 30.6 | 21.2 | 0 |
| R01 | 420 | 306.3 | 302.4 | 30.6 | 21.2 | 0 |
| R01 | 430 | 305.2 | 302.4 | 30.9 | 21.1 | 0 |
| R01 | 440 | 304.4 | 301.5 | 31.2 | 21.1 | 0 |
| R01 | 450 | 305.2 | 300.7 | 31.1 | 21.0 | 0 |
| R01 | 460 | 303.8 | 300.0 | 31.6 | 21.1 | 0 |
| R01 | 470 | 303.1 | 299.6 | 31.3 | 21.0 | 0 |
| R01 | 480 | 303.3 | 298.9 | 31.9 | 21.2 | 0 |
| R01 | 490 | 301.3 | 299.1 | 31.8 | 21.0 | 0 |
| R01 | 500 | 300.7 | 298.3 | 31.9 | 21.1 | 0 |
| R01 | 510 | 300.5 | 297.2 | 31.9 | 21.3 | 0 |
| R01 | 520 | 299.2 | 296.5 | 32.3 | 21.2 | 0 |
| R01 | 530 | 298.3 | 296.1 | 32.9 | 21.1 | 0 |
| R01 | 540 | 298.0 | 295.1 | 32.9 | 21.3 | 0 |
| R01 | 550 | 297.5 | 294.4 | 33.0 | 21.3 | 0 |
| R01 | 560 | 298.2 | 293.5 | 33.6 | 21.2 | 0 |
| R01 | 570 | 296.8 | 292.4 | 33.2 | 21.1 | 0 |
| R01 | 580 | 295.2 | 292.3 | 33.1 | 20.9 | 0 |

… (3,966 more rows in the original file)

## SW-2270\_run\_sheet.xlsx

[Open the file](inputs/SW-2270_run_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: Runs**

| SW-2270 heat sink cooldown series – run sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dyno 3, Building 2 test cell   \|   Test order TO-26-0417   \|   Brake s/n 2270-0031, new carbon   \|   Lead: D. Harper |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use column: C = calibration, V = held out for validation. All times in seconds from first brake application. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Use | Stop | Brake applied (s) | Brake energy (MJ) | Stop duration (s) | Cell temp at start (°C) | Pack at start (°C) | Wheel at start (°C) | Fan | Fan on (s) | Fan off (s) | Log length (s) | Remarks |
| R01 | 2026-04-21 | 08:40 | C | 1 | 0 | 10.12 | 21.8 | 21.6 | 21.9 | 21.7 | Off |   |   | 9000 |   |
| R02 | 2026-04-21 | 13:15 | C | 1 | 0 | 14.07 | 23.6 | 22.3 | 34.8 | 30.2 | On | 300 | end | 6300 | Started warm from R01, not cooled to cell temp. |
| R03 | 2026-04-22 | 08:25 | C | 1 | 0 | 18.21 | 25.1 | 21.2 | 21.8 | 21.5 | Off |   |   | 10800 | Wheel TC connector loose 5400–5640 s, readings blank. Reseated, OK after. |
| R04 | 2026-04-22 | 13:40 | V | 1 | 0 | 21.86 | 26.4 | 22.7 | 36.5 | 33.1 | On | 300 | end | 6300 | Started warm from R03. |
| R05 | 2026-04-23 | 08:30 | C | 1 | 0 | 26.15 | 27.9 | 21.9 | 22.2 | 22 | Off |   |   | 10800 |   |
| R06 | 2026-04-24 | 08:20 | C | 1 | 0 | 25.88 | 27.6 | 22.1 | 22.6 | 22.4 | On | 300 | end | 3990 | Logger stopped at 3990 s (disk full). Data good to that point, not repeated. |
| R07 | 2026-04-27 | 08:35 | C | 1 | 0 | 30.24 | 29.3 | 20.8 | 21.3 | 21 | Off |   |   | 12600 | Pack TC 2 failed open at 1860 s. Pack TC 1 only from there. TC 2 replaced before R08. |
| R08 | 2026-04-28 | 08:30 | C | 1 | 0 | 29.91 | 29 | 21.5 | 22 | 21.8 | On | 300 | end | 6300 |   |
| R09 | 2026-04-29 | 08:45 | V | 1 | 0 | 22.09 | 26.6 | 21.4 | 21.9 | 21.6 | Off |   |   | 10800 |   |
| R10 | 2026-05-05 | 09:10 | C | 1 | 0 | 22.17 | 26.5 | 38.9 | 38.6 | 38.7 | Off |   |   | 10800 | Cell heated. Brake soaked overnight. |
| R11 | 2026-05-06 | 09:05 | C | 1 | 0 | 18.04 | 25 | 39.2 | 39 | 39.1 | On | 300 | end | 6300 | Cell heated. Brake soaked overnight. |
| R12 | 2026-05-07 | 08:30 | V | 1 | 0 | 18.16 | 25.2 | 22.4 | 22.8 | 22.6 | On, then off | 300 | 2400 | 10800 | Turnaround case: two stops, 45 min apart. Fan off 5 min before second stop and left off. |
| R12 | 2026-05-07 | 08:30 | V | 2 | 2700 | 14.11 | 23.5 |   |   |   |   |   |   |   |   |

**Sheet: Log columns**

| Column | Meaning |
|---|---|
| run | Run number, as on the Runs sheet |
| t\_s | Seconds from first brake application. Every 10 s for 10 min after a stop, then every 30 s |
| T\_pack1\_C | Heat pack thermocouple 1, embedded at mid-thickness of stator 2 (°C) |
| T\_pack2\_C | Heat pack thermocouple 2, embedded at mid-thickness of stator 4 (°C) |
| T\_wheel\_C | Inboard wheel half, at fuse plug boss (°C) |
| T\_cell\_C | Still-air temperature in the cell, 2 m from the brake (°C) |
| fan | 1 = brake cooling fan running, 0 = off |
| Brake energy | Torque × speed integrated over the stop. All of it goes into the carbon; tire and roadwheel losses are already taken out. |
| Stops | Constant deceleration, so brake power falls in a straight line from its peak at brake application to zero at rest. |
| Wheel | Stationary after each stop. No airflow over the brake other than the fan. |

## SW-2270\_thermal\_data\_sheet.pdf

[Open the file](inputs/SW-2270_thermal_data_sheet.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Stillwater Wheel & Brake – SW-2270 thermal data sheet, EDS-2270-07 rev B, 14 April 2026
Page 1
SW-2270 main wheel brake: thermal data sheet
EDS-2270-07 rev B  |  14 April 2026  |  K. Matthews, Brake Design  |  100-seat regional jet, four main wheels
1. Layout
axle
outboard wheel half
inboard wheel half
heat pack: 5 stationary discs (dark)
and 4 rotors (light), carbon
torque tube
piston
housing
wheel thermocouple, at fuse plug boss
pack thermocouples 1 and 2
The heat pack sits inside the inboard wheel half with a 12 mm air gap all round and a stainless heat shield in the gap.
Rotors drive off keys on the wheel; stationary discs are splined to the torque tube. The two wheel halves are bolted
together at the web.
2. Masses and materials
Part
Material
Mass (kg)
Specific heat (J/g·K)
Heat pack, new
Carbon-carbon, grade CX-41
29.4
see table in section 3
Wheel, inboard half with keys and heat
shield
2014-T6 aluminum
26.9
0.90
Wheel, outboard half
2014-T6 aluminum
20.7
0.90
Torque tube
Steel, 17-4PH
11.8
0.48
Piston housing, with pistons
7050 aluminum
9.3
0.90
Wheel halves stay within 4 °C of each other after 10 minutes (thermal survey TS-2270-02), so the wheel may be
treated as one body.
3. Heat pack specific heat, CX-41
Temp (°C)
cp (J/g·K)
25
0.742
100
0.924
200
1.148
300
1.331
400
1.474
500
1.583
Temp (°C)
cp (J/g·K)
600
1.668
700
1.737
800
1.794
900
1.841
1000
1.880
Differential scanning calorimetry, materials lab report ML-1188, mean of three specimens. Uncertainty ±2 %.
Interpolate linearly; below 25 °C extend the first segment.

--- page 2 of 2 ---
Stillwater Wheel & Brake – SW-2270 thermal data sheet, EDS-2270-07 rev B, 14 April 2026
Page 2
4. Temperature limits
Limit
Value
Where it applies
Dispatch limit, heat pack
250 °C
Pack must be at or below this before the next takeoff
Wheel caution
150 °C
Peak wheel temperature at the fuse plug boss
Fuse plug release
177 °C nominal
Plug melts and deflates the tire
Heat pack, structural
1650 °C
Rejected takeoff only
```
