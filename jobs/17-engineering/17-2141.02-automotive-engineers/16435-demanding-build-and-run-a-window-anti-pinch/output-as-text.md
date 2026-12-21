# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## model.zip

[Open the file](output/model.zip) · ZIP archive, 421 KB

```
wl2_model/wl2/__init__.py  (0 bytes)
wl2_model/wl2/campaign.py  (20,967 bytes)
wl2_model/wl2/figures.py  (4,912 bytes)
wl2_model/wl2/calibrate.py  (4,162 bytes)
wl2_model/wl2/validate.py  (4,266 bytes)
wl2_model/wl2/workbook.py  (17,715 bytes)
wl2_model/wl2/model.py  (6,748 bytes)
wl2_model/plant/plant.c  (10,256 bytes)
wl2_model/data/bench_pull.csv  (4,592 bytes)
wl2_model/data/bench_pinch.csv  (583,721 bytes)
wl2_model/data/bench_freerun.csv  (1,446,611 bytes)
wl2_model/firmware/apinch_cal.h  (1,709 bytes)
wl2_model/firmware/apinch.h  (1,715 bytes)
wl2_model/firmware/apinch.c  (4,937 bytes)
wl2_model/README.md  (3,183 bytes)
wl2_model/run_all.py  (6,035 bytes)
```

## report.docx

[Open the file](output/report.docx) · Word document, 386 KB

| **To**   | Julie Lindqvist, Sandhills Coachworks                           | **Release checked** | SW 0.9.4, calibration D           |
|----------|-----------------------------------------------------------------|---------------------|-----------------------------------|
| **Copy** | Walter                                                          | **Method**          | Simulation, checked on bench data |
| **From** | Crabtree Regulator Works. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_ | **Date**            | October 15, 2026                  |

#### 1. Result

**Software 0.9.4 with calibration D does not meet the specification and should not be released with express-up or fob closing active.** At room temperature and nominal supply the window can press on a test rod with well over 100 N. On small rods near the header the motor stalls and the window does not reverse. **Moving the two detection thresholds does not fix this** (section 4).

| **ID** | **Verdict**                     | **What decides it**                                                                                                                                                                                                                                         | **Conditions covered**                                            |
|--------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| AP-01  | **Not met**                     | At 23 °C, 13.5 V with the rod met at full speed: 153 N on a 25 mm rod, 114 N on 30 mm, 92 to 94 N on 50 mm and larger. Rod touching the glass at the start: 162 to 282 N. Worst case 443 N.                                                                 | Rods 4 to 200 mm, start gap 0 to 150 mm, −30 to 80 °C, 10 to 16 V |
| AP-02  | **Not met**                     | Small rods stall the motor, the software logs “closed” and the rod stays loaded. At 23 °C, 13.5 V: rods up to 10 mm met at speed, up to 15 mm if touching at the start. Up to 35 mm in the worst case. Windows that do reverse stop at an accepted opening. | Same as AP-01                                                     |
| AP-03  | **Not met at −30 °C**           | False reversal on the header seal at 10.0 to 10.5 V. This rests on seal drag we had to extrapolate. No false reversal at −25 °C or warmer.                                                                                                                  | −30 to 80 °C, 10 to 16 V, start 5 to 430 mm                       |
| AP-04  | **Not met at −20 °C and below** | False reversal if the dip starts with the glass 6 to 37 mm open. No false reversal at 0, 23 or 80 °C.                                                                                                                                                       | Dip at every point of the travel, −30 to 80 °C                    |
| AP-05  | **Met**, thin margin when cold  | 4.4 s against 5.0 s. At −30 °C, 10 V: 7.5 s to touch, 7.9 s to motor off, against 8.0 s. Cold friction is extrapolated.                                                                                                                                     | The two stated conditions                                         |
| AP-06  | **Met** at steady supply        | Longest 0.53 s against 0.6 s. If an AP-04 dip lands as the glass touches the header, 0.67 s.                                                                                                                                                                | −30 to 80 °C, 10 to 16 V                                          |
| AP-07  | **Open**                        | Not assessed. The door acceleration trace has not been supplied.                                                                                                                                                                                            | None                                                              |

**Rods used.** 4 to 25 mm diameter at 65 N/mm and over 25 to 200 mm at 20 N/mm, held against the header, so the glass meets the rod at an opening equal to its diameter. For AP-02 we accept 125 mm more open than at reversal, as open as at the start, or 200 mm open. These are our understanding of FMVSS No. 118. We did not have the text to hand, so please confirm them.

#### 2. Pinch force and reversal (AP-01, AP-02)

**Figure 1.** Peak force on the rod, calibration D, worst of eight motor rest angles per point.

(picture: Peak force against rod diameter with the 100 N limit)

There are four separate causes. Only the first depends on the thresholds.

- **Detection is slow for a stiff rod.** The software needs three hall edges in a row over the threshold. On a 65 N/mm rod the force has already built up by then, and the motor runs on after the relay opens.

- **Nothing is checked at the start.** The first 16 hall edges (12 mm of drum travel) are ignored. With a 25 mm rod touching the glass, 100 N is reached after 10 edges.

- **Detection is off near the top.** It stops 19 counts from the top, and a stall within 40 counts is taken as “fully closed”. The worm gear then holds the force on the rod: about 270 N at 23 °C, 13.5 V.

- **The position count drifts.** The run-down after each reversal is counted as upward travel. Each reversal without a full close in between moves the detection-off zone 4 to 5 mm further open. After three reversals at 13.5 V a 20 mm rod is no longer detected. Bench run P06 shows the same error (count 318 shown, about 327 from the laser).

**Table 1.** Why the August pinch runs read about 50 N. Each row changes one thing from the row above. 23 °C, 13.5 V.

| **Step**                                                                                              | **Peak force** |
|-------------------------------------------------------------------------------------------------------|----------------|
| Bench set-up at 30 mm: 10 N/mm gauge, calibration C, read through the 3 Hz filter (bench P04: 52.7 N) | 52 to 56 N     |
| Same runs, true force on the gauge. The filter hides about a fifth of the peak                        | 64 to 69 N     |
| Calibration D instead of C. No pinch run was made with D                                              | 94 to 99 N     |
| 30 mm rod at 20 N/mm instead of the 10 N/mm gauge                                                     | 107 to 114 N   |
| 25 mm rod at 65 N/mm                                                                                  | 140 to 153 N   |
| Same rod, 2 mm above the glass at the start                                                           | 220 to 231 N   |

#### 3. False reversals (AP-03, AP-04)

With calibration C the module reversed on the cold header seal with nothing in the opening (bench run F07, −20 °C, three times out of three). Calibration D raised both thresholds to stop that. In the model it does stop it at −20 °C at steady supply, but a supply dip just before the seal brings it back, and at −30 °C and 10 V it returns without a dip. The higher thresholds also raised the pinch force at 30 mm by about 30 N.

#### 4. Does moving the two thresholds fix pinch force? No

**Figure 2.** Each threshold swept alone, rod met at full speed. A usable setting would be outside the pink area with every line below 100 N.

(picture: Peak force against each detection threshold, with the range that causes false reversals shaded)

- **THR_RUN** has to be 280 rpm or more to ride through the supply dip, and 140 rpm or less to keep a 20 N/mm rod under 100 N at 80 °C, 16 V. There is no overlap.

- **THR_SEAL** has to be 940 rpm or more (780 rpm if −30 °C is left out). A 65 N/mm rod is over 100 N even at 20 rpm: 109 N at 23 °C, 13.5 V.

- **Rod at the glass, or in the last few millimeters:** no threshold is in use there. The force is over 100 N at any setting.

**Table 2.** Both thresholds moved together. Worst peak force over −30, 23, 80 °C and 10, 13.5, 16 V.

| **THR_RUN / THR_SEAL, rpm**                           | **65 N/mm rods, met at speed** | **20 N/mm rods, met at speed** | **65 N/mm rods, touching at start** | **AP-03 cases failed** | **AP-04 cases failed** |
|-------------------------------------------------------|--------------------------------|--------------------------------|-------------------------------------|------------------------|------------------------|
| 340 / 620 (cal D)                                     | 386 N                          | 165 N                          | 396 N                               | 2 of 30                | 50 of 828              |
| 260 / 320 (cal C values)                              | 345 N                          | 106 N                          | 386 N                               | 14 of 30               | 473 of 828             |
| 300 / 1020 (lowest pair tried with no false reversal) | 386 N                          | 324 N                          | 396 N                               | 0 of 30                | 0 of 828               |
| 1 / 1 (most sensitive possible)                       | Reverses before it gets there  | 79 N                           | 386 N                               | 30 of 30               | 828 of 828             |

We also tried 3,000 random sets of ten calibration values, including the start blanking and the top cut-off. None passed the six pinch screening cases. The fix has to be structural.

#### 5. How far the model can be trusted

The model was set up from the motor data sheet, the parts list, the winch pull test and free runs F01, F04 and F06. The other ten runs were held out and used for checking. One detail came from all 13 logs: an extra hall count 1 ms after each request, which the model reproduces.

**Table 3.** Largest error in the held-out runs.

| **Quantity**                                           | **Runs**         | **Largest error**              |
|--------------------------------------------------------|------------------|--------------------------------|
| Peak pinch force, as read through the 3 Hz filter      | P01 to P06       | 0.4 N (0.8 %)                  |
| True peak pinch force, from gauge deflection × 10 N/mm | P01 to P06       | 0.4 N (0.6 %)                  |
| Time of the reversal decision                          | P01 to P06 / F07 | 1 ms / 19 ms                   |
| Request to glass touching the header; to motor off     | F02, F03, F05    | 0.02 s (0.3 %); 0.04 s (0.5 %) |
| Opening at rest after reversal                         | P06, F07         | 1.3 mm                         |

**Figure 3.** Two held-out runs.

(picture: Bench and model traces for runs P06 and F07)

**Read these errors with care.** The motor rest angle was taken from each log. If it is unknown, the peak moves by several newtons, which is why we judge the worst of eight angles. The model has not been compared with measurements in these areas:

- **Prescribed rods.** The bench gauge was 10 N/mm. The prescribed rods are 2 and 6.5 times stiffer.

- **Temperature.** Nothing was logged below −20 °C or above 70 °C. Friction and seal drag at −30 and 80 °C are extrapolated.

- **Calibration D.** No bench run used it. The code is the same and only its constants differ, but section 4.3 of the specification asks for evidence on the release that ships.

- **Other modules.** One module and one left window were tested.

- **Position after a normal lowering.** We assume the count is right when closing starts. The code that keeps it is not in the file we ran.

**The AP-01 and AP-02 verdicts do not hang on these gaps.** Changing each plant value by 5 to 25 % leaves a 20 mm rod at 137 to 163 N and a 4 mm rod at 242 to 278 N, at 23 °C and 13.5 V. Four results are close enough to change: rods of 50 mm and over at 13.5 V (87 to 98 N), AP-05 cold (7.3 to 8.6 s to motor off), AP-06 (up to 0.62 s), and AP-03 at −30 °C, which fails only if seal drag is about 80 N or more. We used 84 N; the bench gave 59 N at −20 °C.

#### 6. What to do next

| **Action**                                                                                                                                                                                                                                                                                                                                                                                                                                 | **Who**                          |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| **Do not release calibration D for express-up or fob closing.** Going back to calibration C is not an alternative: it fails AP-01, AP-03 and AP-04 as well. If modules must ship first, ship with both functions disabled. That is a different release, and Sandhills would need to agree that the window then meets FMVSS No. 118 another way.                                                                                            | Walter, decision Friday          |
| **Start the structural change, and try it in this model before writing it.** It has to: detect from the first edge; detect a 4 mm rod; reverse on any stall that is not proven to be the header; count the run-down after a reversal as downward; and allow for cold seal drag and supply dips.                                                                                                                                            | Jin Nunez                        |
| **First check that the hall sensor is fast enough.** If the relay is told to open by 50 N of rod force, the peak stays at 83 N or less in every corner we tried. On a 25 mm rod that force comes 6 to 10 ms after contact, or one hall edge. Today’s logic needs at least three. If the sensor cannot do it, the options are a finer speed or current signal, or slower closing near the top. The software change alone may not be enough. | Jin Nunez, Dakota Webb           |
| **Retest on the rig with the new release:** 65 and 20 N/mm rods, unfiltered force, rods of 4 to 25 mm, rod touching at the start, repeated reversals, supply dips, and seal drag at −30 °C.                                                                                                                                                                                                                                                | Tamika Kelly; rig from Sandhills |
| **Confirm the rods and accepted openings** against the current FMVSS No. 118 text. Say whether AP-06 applies during an AP-04 dip. Supply the door trace for AP-07.                                                                                                                                                                                                                                                                         | Julie Lindqvist                  |

Every case is in results.xlsx. The model, the C files as received and the bench data are in model.zip.

## results.xlsx

[Open the file](output/results.xlsx) · Excel workbook, 995 KB

**Sheet: Summary**

| WL2 express-up: model results against SCW-ES-0417 rev 2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Software 0.9.4, calibration D, apinch.c compiled as supplied. All results are simulation unless a sheet says bench. |   |   |   |   |   |   |
| Each case is repeated at several hall-magnet rest angles (column 'Runs'). The worst run decides the verdict. |   |   |   |   |   |   |
| ID | Verdict | Cases | Cases failed | Governing result | Conditions covered | Sheet |
| AP-01 | Not met | 4488 | 3854 | At 23 C, 13.5 V, met at speed: 25 mm rod 153 N, 30 mm 114 N, 200 mm 94 N, 4 mm 265 N and no reversal. Rod touching the glass at the start: 162 to 282 N. Worst of all cases 443 N. | 17 rod sizes from 4 to 200 mm, start gap 0 to 150 mm, -30/-20/23/80 C, 10/13.5/16 V, last full close at 10/13.5/16 V | AP-01 AP-02 pinch |
| AP-02 | Not met | 4480 | 1334 | 1334 cases stall on the rod near the top, are logged as CLOSED and do not reverse at all. Rods up to 35 mm. Every window that does reverse stops at an accepted opening. | Same cases as AP-01 in which the glass reached the rod | AP-01 AP-02 pinch |
| AP-03 | Not met at -30 C | 576 | 20 | All failures at -30 C, 10.0 to 10.5 V, last full close at 13.5 V or more. False reversal on the header seal at about 7 mm. Rests on seal drag extrapolated from -20 C. Passes in every case at -25 C and warmer. | -30 to 80 C, 10 to 16 V, start 5 to 430 mm, last full close at 10/13.5/16 V | AP-03 AP-06 free |
| AP-04 | Not met at -20 C and below | 2466 | 109 | False reversal at -30 C, -20 C when the dip starts with the glass 6 to 37 mm open, just before or in the header seal. Passes at 0, 23 and 80 C at every onset. | Dip onset over the whole closing from 430 mm, -30/-20/0/23/80 C, last full close at 10/13.5/16 V | AP-04 supply dip |
| AP-05 | Met, thin margin when cold | 2 | 0 | 23 C, 13.5 V: 4.41 s to motor off (limit 5.0). -30 C, 10 V: 7.48 s to touch, 7.86 s to motor off (limit 8.0). Channel friction at -30 C is extrapolated. | The two conditions in the requirement | AP-05 travel time |
| AP-06 | Met at steady supply | 557 | 0 | Longest 0.53 s, limit 0.6 s. If an AP-04 dip lands as the glass meets the header it reaches 0.67 s; those cases are on the AP-04 sheet and are not counted here. | All AP-03 cases that close | AP-03 AP-06 free |
| AP-07 | Open, not assessed |   |   | Sandhills has not supplied the door acceleration trace (open since revision 1). No case was run. | None |   |
| How to read the case sheets |   |   |   |   |   |   |
| AP-01 passes when the worst peak force is under 100 N and the window reverses. AP-02 passes when the glass rests at least 125 mm more open than at reversal, or as open as at the start, or 200 mm open. |   |   |   |   |   |   |
| Rod diameters and stiffness follow FMVSS No. 118 test rods: 4 to 25 mm at 65 N/mm, over 25 to 200 mm at 20 N/mm, rod held against the header, so contact is at an opening equal to the rod diameter. The standard was not in the project folder; Sandhills should confirm these values. |   |   |   |   |   |   |
| 'Supply at last full close' matters because the module zeroes its position when the motor stalls at the top, and the cable stretch at that moment depends on supply. |   |   |   |   |   |   |
| 'Slack' start: the window was last opened. 'Taut' start: the window was last stopped while closing. |   |   |   |   |   |   |
| Temperatures of -30 and +80 C are outside the bench data (-20 to +70 C). Channel friction and seal drag there are extrapolated. |   |   |   |   |   |   |
| Other sheets: Repeat obstruction, Thresholds, Threshold pairs, Cal search, Trip budget (design study), Bench to spec, Sensitivity, Seal at -30 C, Validation, Parameters. |   |   |   |   |   |   |

**Sheet: AP-01 AP-02 pinch**

| AP-01 and AP-02: rod in the opening |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limit 100 N. Group 'Main' decides the verdict. The other groups are for comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Group | Cal | Temp, C | Supply, V | Supply at last full close, V | Rod diameter = opening at contact, mm | Rod stiffness, N/mm | Glass to rod at start, mm | Cable at start | Runs | Peak force, lowest run, N | Peak force, worst run, N | Time at or above 100 N, worst, ms | Force left on rod at end, worst, N | Software event |
| P-0001 | Main | D | -30 | 10 | 10 | 4 | 65 | 0 | slack | 8 | 143.65 | 155.68 | 537.7 | 155.68 | CLOSED |
| P-0002 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 0 | slack | 8 | 143.65 | 155.68 | 537.7 | 155.68 | CLOSED |
| P-0003 | Main | D | -30 | 10 | 16 | 4 | 65 | 0 | slack | 8 | 143.65 | 155.68 | 537.7 | 155.68 | CLOSED |
| P-0004 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 0 | taut | 8 | 146 | 155.704 | 538 | 155.704 | CLOSED |
| P-0005 | Main | D | -30 | 10 | 10 | 4 | 65 | 2 | slack | 8 | 145.994 | 155.702 | 537.7 | 155.702 | CLOSED |
| P-0006 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 2 | slack | 8 | 145.994 | 155.702 | 537.7 | 155.702 | CLOSED |
| P-0007 | Main | D | -30 | 10 | 16 | 4 | 65 | 2 | slack | 8 | 145.994 | 155.702 | 537.7 | 155.702 | CLOSED |
| P-0008 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 2 | taut | 8 | 143.589 | 155.726 | 538 | 155.726 | CLOSED |
| P-0009 | Main | D | -30 | 10 | 10 | 4 | 65 | 5 | slack | 8 | 143.62 | 155.663 | 537.1 | 155.663 | CLOSED |
| P-0010 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 5 | slack | 8 | 143.62 | 155.663 | 537.1 | 155.663 | CLOSED |
| P-0011 | Main | D | -30 | 10 | 16 | 4 | 65 | 5 | slack | 8 | 143.62 | 155.663 | 537.1 | 155.663 | CLOSED |
| P-0012 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 5 | taut | 8 | 145.971 | 155.687 | 537.4 | 155.687 | CLOSED |
| P-0013 | Main | D | -30 | 10 | 10 | 4 | 65 | 10 | slack | 8 | 143.564 | 155.712 | 537.65 | 155.712 | CLOSED |
| P-0014 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 10 | slack | 8 | 143.564 | 155.712 | 537.65 | 155.712 | CLOSED |
| P-0015 | Main | D | -30 | 10 | 16 | 4 | 65 | 10 | slack | 8 | 143.564 | 155.712 | 537.65 | 155.712 | CLOSED |
| P-0016 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 10 | taut | 8 | 143.612 | 155.658 | 537.05 | 155.658 | CLOSED |
| P-0017 | Main | D | -30 | 10 | 10 | 4 | 65 | 20 | slack | 8 | 143.623 | 155.665 | 537.05 | 155.665 | CLOSED |
| P-0018 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 20 | slack | 8 | 0 | 0 | 0 | 0 | PINCH |
| P-0019 | Main | D | -30 | 10 | 16 | 4 | 65 | 20 | slack | 8 | 0 | 0 | 0 | 0 | PINCH |
| P-0020 | Main | D | -30 | 10 | 10 | 4 | 65 | 150 | slack | 8 | 145.996 | 155.703 | 537.6 | 155.703 | CLOSED |
| P-0021 | Main | D | -30 | 10 | 13.5 | 4 | 65 | 150 | slack | 8 | 0 | 0 | 0 | 0 | PINCH |
| P-0022 | Main | D | -30 | 10 | 16 | 4 | 65 | 150 | slack | 8 | 0 | 0 | 0 | 0 | PINCH |
| P-0023 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 0 | slack | 8 | 267.664 | 270.998 | 728.75 | 270.998 | CLOSED |
| P-0024 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 0 | slack | 8 | 267.664 | 270.998 | 728.75 | 270.998 | CLOSED |
| P-0025 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 0 | slack | 8 | 267.664 | 270.998 | 728.75 | 270.998 | CLOSED |
| P-0026 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 0 | taut | 8 | 267.684 | 270.981 | 728.15 | 270.981 | CLOSED |
| P-0027 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 2 | slack | 8 | 267.644 | 270.988 | 728.35 | 270.988 | CLOSED |
| P-0028 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 2 | slack | 8 | 267.644 | 270.988 | 728.35 | 270.988 | CLOSED |
| P-0029 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 2 | slack | 8 | 267.644 | 270.988 | 728.35 | 270.988 | CLOSED |
| P-0030 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 2 | taut | 8 | 267.664 | 270.998 | 728.7 | 270.998 | CLOSED |
| P-0031 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 5 | slack | 8 | 267.673 | 270.976 | 729.2 | 270.976 | CLOSED |
| P-0032 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 5 | slack | 8 | 267.673 | 270.976 | 729.2 | 270.976 | CLOSED |
| P-0033 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 5 | slack | 8 | 267.673 | 270.976 | 729.2 | 270.976 | CLOSED |
| P-0034 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 5 | taut | 8 | 267.637 | 270.985 | 729.55 | 270.985 | CLOSED |
| P-0035 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 10 | slack | 8 | 267.665 | 270.998 | 730.5 | 270.998 | CLOSED |
| P-0036 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 10 | slack | 8 | 267.665 | 270.998 | 730.5 | 270.998 | CLOSED |
| P-0037 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 10 | slack | 8 | 267.665 | 270.998 | 730.5 | 270.998 | CLOSED |
| P-0038 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 10 | taut | 8 | 267.688 | 270.983 | 729.95 | 270.983 | CLOSED |
| P-0039 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 20 | slack | 8 | 267.684 | 270.981 | 729.8 | 270.981 | CLOSED |
| P-0040 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 20 | slack | 8 | 267.684 | 270.981 | 729.8 | 270.981 | CLOSED |
| P-0041 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 20 | slack | 8 | 267.684 | 270.981 | 729.8 | 270.981 | CLOSED |
| P-0042 | Main | D | -30 | 13.5 | 10 | 4 | 65 | 150 | slack | 8 | 267.663 | 270.997 | 730.5 | 270.997 | CLOSED |
| P-0043 | Main | D | -30 | 13.5 | 13.5 | 4 | 65 | 150 | slack | 8 | 267.663 | 270.997 | 730.5 | 270.997 | CLOSED |
| P-0044 | Main | D | -30 | 13.5 | 16 | 4 | 65 | 150 | slack | 8 | 267.663 | 270.997 | 730.5 | 270.997 | CLOSED |
| P-0045 | Main | D | -30 | 16 | 10 | 4 | 65 | 0 | slack | 8 | 297.127 | 300.462 | 735.5 | 300.462 | CLOSED |
| P-0046 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 0 | slack | 8 | 297.127 | 300.462 | 735.5 | 300.462 | CLOSED |
| P-0047 | Main | D | -30 | 16 | 16 | 4 | 65 | 0 | slack | 8 | 297.127 | 300.462 | 735.5 | 300.462 | CLOSED |
| P-0048 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 0 | taut | 8 | 297.128 | 300.463 | 735.55 | 300.463 | CLOSED |
| P-0049 | Main | D | -30 | 16 | 10 | 4 | 65 | 2 | slack | 8 | 297.151 | 300.446 | 736.15 | 300.446 | CLOSED |
| P-0050 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 2 | slack | 8 | 297.151 | 300.446 | 736.15 | 300.446 | CLOSED |
| P-0051 | Main | D | -30 | 16 | 16 | 4 | 65 | 2 | slack | 8 | 297.151 | 300.446 | 736.15 | 300.446 | CLOSED |
| P-0052 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 2 | taut | 8 | 297.153 | 300.447 | 736.25 | 300.447 | CLOSED |
| P-0053 | Main | D | -30 | 16 | 10 | 4 | 65 | 5 | slack | 8 | 297.12 | 300.458 | 735.8 | 300.458 | CLOSED |
| P-0054 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 5 | slack | 8 | 297.12 | 300.458 | 735.8 | 300.458 | CLOSED |
| P-0055 | Main | D | -30 | 16 | 16 | 4 | 65 | 5 | slack | 8 | 297.12 | 300.458 | 735.8 | 300.458 | CLOSED |
| P-0056 | Main | D | -30 | 16 | 13.5 | 4 | 65 | 5 | taut | 8 | 297.122 | 300.459 | 735.85 | 300.459 | CLOSED |
| P-0057 | Main | D | -30 | 16 | 10 | 4 | 65 | 10 | slack | 8 | 297.154 | 300.448 | 736.95 | 300.448 | CLOSED |

… (4,961 more rows and more columns in the original file)

**Sheet: AP-03 AP-06 free**

| AP-03 and AP-06: nothing in the opening |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP-06 limit 0.6 s from first touch to up relay open. Cal C rows are for comparison and do not count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cal | Temp, C | Supply, V | Temp at last full close, C | Supply at last full close, V | Start opening, mm | Cable at start | Runs | Software event | False reversals | Opening at false reversal, mm | Largest 3-edge speed drop seen, rpm | Highest count at header touch | Request to touch, s | Touch to drive off, s |
| F-0001 | D | -30 | 10 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 460 | 7 | 7.4792 | 0.3798 |
| F-0002 | D | -30 | 10 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 462 | 7 | 1.922 | 0.38 |
| F-0003 | D | -30 | 10 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 464 | 7 | 0.7308 | 0.4022 |
| F-0004 | D | -30 | 10 | -30 | 13.5 | 430 | slack | 8 | PINCH | 8 | 7.4233 | 660 |   |   |   |
| F-0005 | D | -30 | 10 | -30 | 13.5 | 100 | slack | 8 | PINCH | 8 | 7.4225 | 660 |   |   |   |
| F-0006 | D | -30 | 10 | -30 | 13.5 | 30 | slack | 8 | PINCH | 8 | 7.4232 | 661 |   |   |   |
| F-0007 | D | -30 | 10 | -30 | 16 | 430 | slack | 8 | PINCH | 8 | 7.4233 | 660 |   |   |   |
| F-0008 | D | -30 | 10 | -30 | 16 | 100 | slack | 8 | PINCH | 8 | 7.4225 | 660 |   |   |   |
| F-0009 | D | -30 | 10 | -30 | 16 | 30 | slack | 8 | PINCH | 8 | 7.4232 | 661 |   |   |   |
| F-0010 | D | -30 | 10.5 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 438 | 7 | 6.9398 | 0.3982 |
| F-0011 | D | -30 | 10.5 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 438 | 7 | 1.7771 | 0.398 |
| F-0012 | D | -30 | 10.5 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 438 | 7 | 0.6712 | 0.3988 |
| F-0013 | D | -30 | 10.5 | -30 | 13.5 | 430 | slack | 8 | PINCH | 8 | 6.6713 | 643 |   |   |   |
| F-0014 | D | -30 | 10.5 | -30 | 13.5 | 100 | slack | 8 | PINCH | 8 | 6.6703 | 644 |   |   |   |
| F-0015 | D | -30 | 10.5 | -30 | 13.5 | 30 | slack | 8 | PINCH | 8 | 6.6701 | 641 |   |   |   |
| F-0016 | D | -30 | 10.5 | -30 | 16 | 430 | slack | 8 | PINCH | 8 | 6.6713 | 643 |   |   |   |
| F-0017 | D | -30 | 10.5 | -30 | 16 | 100 | slack | 8 | PINCH | 8 | 6.6703 | 644 |   |   |   |
| F-0018 | D | -30 | 10.5 | -30 | 16 | 30 | slack | 8 | PINCH | 8 | 6.6701 | 641 |   |   |   |
| F-0019 | D | -30 | 11 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 417 | 7 | 6.4735 | 0.4155 |
| F-0020 | D | -30 | 11 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 416 | 7 | 1.653 | 0.4151 |
| F-0021 | D | -30 | 11 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 413 | 7 | 0.6211 | 0.4149 |
| F-0022 | D | -30 | 11 | -30 | 13.5 | 430 | slack | 8 | CLOSED | 0 |   | 614 | 14 | 6.4735 | 0.4155 |
| F-0023 | D | -30 | 11 | -30 | 13.5 | 100 | slack | 8 | CLOSED | 0 |   | 615 | 14 | 1.653 | 0.4151 |
| F-0024 | D | -30 | 11 | -30 | 13.5 | 30 | slack | 8 | CLOSED | 0 |   | 612 | 14 | 0.6211 | 0.4149 |
| F-0025 | D | -30 | 11 | -30 | 16 | 430 | slack | 8 | CLOSED | 0 |   | 614 | 19 | 6.4735 | 0.4155 |
| F-0026 | D | -30 | 11 | -30 | 16 | 100 | slack | 8 | CLOSED | 0 |   | 615 | 19 | 1.653 | 0.4151 |
| F-0027 | D | -30 | 11 | -30 | 16 | 30 | slack | 8 | CLOSED | 0 |   | 612 | 19 | 0.6211 | 0.4149 |
| F-0028 | D | -30 | 12 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 374 | 7 | 5.7078 | 0.4382 |
| F-0029 | D | -30 | 12 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 374 | 7 | 1.4515 | 0.4385 |
| F-0030 | D | -30 | 12 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 370 | 7 | 0.5414 | 0.4376 |
| F-0031 | D | -30 | 12 | -30 | 13.5 | 430 | slack | 8 | CLOSED | 0 |   | 567 | 14 | 5.7078 | 0.4382 |
| F-0032 | D | -30 | 12 | -30 | 13.5 | 100 | slack | 8 | CLOSED | 0 |   | 567 | 14 | 1.4515 | 0.4385 |
| F-0033 | D | -30 | 12 | -30 | 13.5 | 30 | slack | 8 | CLOSED | 0 |   | 566 | 14 | 0.5414 | 0.4376 |
| F-0034 | D | -30 | 12 | -30 | 16 | 430 | slack | 8 | CLOSED | 0 |   | 567 | 19 | 5.7078 | 0.4382 |
| F-0035 | D | -30 | 12 | -30 | 16 | 100 | slack | 8 | CLOSED | 0 |   | 567 | 19 | 1.4515 | 0.4385 |
| F-0036 | D | -30 | 12 | -30 | 16 | 30 | slack | 8 | CLOSED | 0 |   | 566 | 19 | 0.5414 | 0.4376 |
| F-0037 | D | -30 | 13.5 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 323 | 7 | 4.8489 | 0.4751 |
| F-0038 | D | -30 | 13.5 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 323 | 7 | 1.2283 | 0.4757 |
| F-0039 | D | -30 | 13.5 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 325 | 7 | 0.455 | 0.475 |
| F-0040 | D | -30 | 13.5 | -30 | 13.5 | 430 | slack | 8 | CLOSED | 0 |   | 505 | 14 | 4.8489 | 0.4751 |
| F-0041 | D | -30 | 13.5 | -30 | 13.5 | 100 | slack | 8 | CLOSED | 0 |   | 505 | 14 | 1.2283 | 0.4757 |
| F-0042 | D | -30 | 13.5 | -30 | 13.5 | 30 | slack | 8 | CLOSED | 0 |   | 508 | 14 | 0.455 | 0.475 |
| F-0043 | D | -30 | 13.5 | -30 | 16 | 430 | slack | 8 | CLOSED | 0 |   | 505 | 19 | 4.8489 | 0.4751 |
| F-0044 | D | -30 | 13.5 | -30 | 16 | 100 | slack | 8 | CLOSED | 0 |   | 505 | 19 | 1.2283 | 0.4757 |
| F-0045 | D | -30 | 13.5 | -30 | 16 | 30 | slack | 8 | CLOSED | 0 |   | 508 | 19 | 0.455 | 0.475 |
| F-0046 | D | -30 | 16 | -30 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 278 | 7 | 3.879 | 0.525 |
| F-0047 | D | -30 | 16 | -30 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 276 | 7 | 0.9799 | 0.5251 |
| F-0048 | D | -30 | 16 | -30 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 295 | 7 | 0.3616 | 0.5254 |
| F-0049 | D | -30 | 16 | -30 | 13.5 | 430 | slack | 8 | CLOSED | 0 |   | 431 | 14 | 3.879 | 0.525 |
| F-0050 | D | -30 | 16 | -30 | 13.5 | 100 | slack | 8 | CLOSED | 0 |   | 431 | 14 | 0.9799 | 0.5251 |
| F-0051 | D | -30 | 16 | -30 | 13.5 | 30 | slack | 8 | CLOSED | 0 |   | 440 | 14 | 0.3616 | 0.5254 |
| F-0052 | D | -30 | 16 | -30 | 16 | 430 | slack | 8 | CLOSED | 0 |   | 431 | 19 | 3.879 | 0.525 |
| F-0053 | D | -30 | 16 | -30 | 16 | 100 | slack | 8 | CLOSED | 0 |   | 431 | 19 | 0.9799 | 0.5251 |
| F-0054 | D | -30 | 16 | -30 | 16 | 30 | slack | 8 | CLOSED | 0 |   | 440 | 19 | 0.3616 | 0.5254 |
| F-0055 | D | -25 | 10 | -25 | 10 | 430 | slack | 8 | CLOSED | 0 |   | 425 | 8 | 7.1821 | 0.3899 |
| F-0056 | D | -25 | 10 | -25 | 10 | 100 | slack | 8 | CLOSED | 0 |   | 425 | 8 | 1.8218 | 0.3903 |
| F-0057 | D | -25 | 10 | -25 | 10 | 30 | slack | 8 | CLOSED | 0 |   | 427 | 8 | 0.6727 | 0.3903 |

… (539 more rows and more columns in the original file)

**Sheet: AP-04 supply dip**

| AP-04: 13.5 V to 11.0 V in 5 ms, 500 ms hold, back in 5 ms |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Closing from 430 mm, nothing in the opening. Onset every 50 ms, every 10 ms over the last 80 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cal | Temp, C | Supply at last full close, V | Dip onset after request, s | Opening at onset, mm | Runs | Software event | False reversals | Opening at false reversal, mm | Largest 3-edge speed drop seen, rpm | Touch to drive off, s | AP-04 | AP-06 |
| D-0001 | D | -30 | 10 | 0 | 430 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0002 | D | -30 | 13.5 | 0 | 430 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0003 | D | -30 | 16 | 0 | 430 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0004 | D | -30 | 10 | 0.05 | 430 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0005 | D | -30 | 13.5 | 0.05 | 430 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0006 | D | -30 | 16 | 0.05 | 430 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0007 | D | -30 | 10 | 0.1 | 425.989 | 4 | CLOSED | 0 |   | 323 | 0.4554 | Pass | Pass |
| D-0008 | D | -30 | 13.5 | 0.1 | 425.989 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |
| D-0009 | D | -30 | 16 | 0.1 | 425.989 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |
| D-0010 | D | -30 | 10 | 0.15 | 421.662 | 4 | CLOSED | 0 |   | 325 | 0.4553 | Pass | Pass |
| D-0011 | D | -30 | 13.5 | 0.15 | 421.662 | 4 | CLOSED | 0 |   | 503 | 0.4553 | Pass | Pass |
| D-0012 | D | -30 | 16 | 0.15 | 421.662 | 4 | CLOSED | 0 |   | 503 | 0.4553 | Pass | Pass |
| D-0013 | D | -30 | 10 | 0.2 | 417.117 | 4 | CLOSED | 0 |   | 323 | 0.4552 | Pass | Pass |
| D-0014 | D | -30 | 13.5 | 0.2 | 417.117 | 4 | CLOSED | 0 |   | 503 | 0.4552 | Pass | Pass |
| D-0015 | D | -30 | 16 | 0.2 | 417.117 | 4 | CLOSED | 0 |   | 503 | 0.4552 | Pass | Pass |
| D-0016 | D | -30 | 10 | 0.25 | 412.548 | 4 | CLOSED | 0 |   | 323 | 0.4551 | Pass | Pass |
| D-0017 | D | -30 | 13.5 | 0.25 | 412.548 | 4 | CLOSED | 0 |   | 503 | 0.4551 | Pass | Pass |
| D-0018 | D | -30 | 16 | 0.25 | 412.548 | 4 | CLOSED | 0 |   | 503 | 0.4551 | Pass | Pass |
| D-0019 | D | -30 | 10 | 0.3 | 407.993 | 4 | CLOSED | 0 |   | 323 | 0.455 | Pass | Pass |
| D-0020 | D | -30 | 13.5 | 0.3 | 407.993 | 4 | CLOSED | 0 |   | 503 | 0.455 | Pass | Pass |
| D-0021 | D | -30 | 16 | 0.3 | 407.993 | 4 | CLOSED | 0 |   | 503 | 0.455 | Pass | Pass |
| D-0022 | D | -30 | 10 | 0.35 | 403.445 | 4 | CLOSED | 0 |   | 323 | 0.455 | Pass | Pass |
| D-0023 | D | -30 | 13.5 | 0.35 | 403.445 | 4 | CLOSED | 0 |   | 503 | 0.455 | Pass | Pass |
| D-0024 | D | -30 | 16 | 0.35 | 403.445 | 4 | CLOSED | 0 |   | 503 | 0.455 | Pass | Pass |
| D-0025 | D | -30 | 10 | 0.4 | 398.9 | 4 | CLOSED | 0 |   | 323 | 0.4559 | Pass | Pass |
| D-0026 | D | -30 | 13.5 | 0.4 | 398.9 | 4 | CLOSED | 0 |   | 503 | 0.4559 | Pass | Pass |
| D-0027 | D | -30 | 16 | 0.4 | 398.9 | 4 | CLOSED | 0 |   | 503 | 0.4559 | Pass | Pass |
| D-0028 | D | -30 | 10 | 0.45 | 394.359 | 4 | CLOSED | 0 |   | 325 | 0.4558 | Pass | Pass |
| D-0029 | D | -30 | 13.5 | 0.45 | 394.359 | 4 | CLOSED | 0 |   | 503 | 0.4558 | Pass | Pass |
| D-0030 | D | -30 | 16 | 0.45 | 394.359 | 4 | CLOSED | 0 |   | 503 | 0.4558 | Pass | Pass |
| D-0031 | D | -30 | 10 | 0.5 | 389.822 | 4 | CLOSED | 0 |   | 323 | 0.4557 | Pass | Pass |
| D-0032 | D | -30 | 13.5 | 0.5 | 389.822 | 4 | CLOSED | 0 |   | 503 | 0.4557 | Pass | Pass |
| D-0033 | D | -30 | 16 | 0.5 | 389.822 | 4 | CLOSED | 0 |   | 503 | 0.4557 | Pass | Pass |
| D-0034 | D | -30 | 10 | 0.55 | 385.287 | 4 | CLOSED | 0 |   | 323 | 0.4556 | Pass | Pass |
| D-0035 | D | -30 | 13.5 | 0.55 | 385.287 | 4 | CLOSED | 0 |   | 503 | 0.4556 | Pass | Pass |
| D-0036 | D | -30 | 16 | 0.55 | 385.287 | 4 | CLOSED | 0 |   | 503 | 0.4556 | Pass | Pass |
| D-0037 | D | -30 | 10 | 0.6 | 380.755 | 4 | CLOSED | 0 |   | 323 | 0.4556 | Pass | Pass |
| D-0038 | D | -30 | 13.5 | 0.6 | 380.755 | 4 | CLOSED | 0 |   | 503 | 0.4556 | Pass | Pass |
| D-0039 | D | -30 | 16 | 0.6 | 380.755 | 4 | CLOSED | 0 |   | 503 | 0.4556 | Pass | Pass |
| D-0040 | D | -30 | 10 | 0.65 | 376.226 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0041 | D | -30 | 13.5 | 0.65 | 376.226 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0042 | D | -30 | 16 | 0.65 | 376.226 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0043 | D | -30 | 10 | 0.7 | 371.699 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0044 | D | -30 | 13.5 | 0.7 | 371.699 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0045 | D | -30 | 16 | 0.7 | 371.699 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0046 | D | -30 | 10 | 0.75 | 367.174 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0047 | D | -30 | 13.5 | 0.75 | 367.174 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0048 | D | -30 | 16 | 0.75 | 367.174 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0049 | D | -30 | 10 | 0.8 | 362.65 | 4 | CLOSED | 0 |   | 323 | 0.4555 | Pass | Pass |
| D-0050 | D | -30 | 13.5 | 0.8 | 362.65 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0051 | D | -30 | 16 | 0.8 | 362.65 | 4 | CLOSED | 0 |   | 503 | 0.4555 | Pass | Pass |
| D-0052 | D | -30 | 10 | 0.85 | 358.127 | 4 | CLOSED | 0 |   | 323 | 0.4554 | Pass | Pass |
| D-0053 | D | -30 | 13.5 | 0.85 | 358.127 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |
| D-0054 | D | -30 | 16 | 0.85 | 358.127 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |
| D-0055 | D | -30 | 10 | 0.9 | 353.606 | 4 | CLOSED | 0 |   | 323 | 0.4554 | Pass | Pass |
| D-0056 | D | -30 | 13.5 | 0.9 | 353.606 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |
| D-0057 | D | -30 | 16 | 0.9 | 353.606 | 4 | CLOSED | 0 |   | 503 | 0.4554 | Pass | Pass |

… (2,409 more rows in the original file)

**Sheet: AP-05 travel time**

| AP-05: travel time from 430 mm |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Judged on the later of the two times, up relay open. |   |   |   |   |   |   |   |   |
| Case | Temp, C | Supply, V | Runs | Request to glass on header, s | Request to motor drive off, s | Limit, s | Software event | AP-05 |
| T-0001 | 23 | 13.5 | 8 | 4.0259 | 4.408 | 5 | CLOSED | Pass |
| T-0002 | -30 | 10 | 8 | 7.4792 | 7.859 | 8 | CLOSED | Pass |
| T-0003 | -20 | 10 | 8 | 6.9425 | 7.348 |   | CLOSED | For information |
| T-0004 | 23 | 10 | 8 | 5.9511 | 6.294 |   | CLOSED | For information |
| T-0005 | 80 | 10 | 8 | 5.6354 | 5.879 |   | CLOSED | For information |
| T-0006 | -30 | 13.5 | 8 | 4.8489 | 5.324 |   | CLOSED | For information |
| T-0007 | 80 | 13.5 | 8 | 3.7316 | 4.015 |   | CLOSED | For information |
| T-0008 | 23 | 16 | 8 | 3.2721 | 3.671 |   | CLOSED | For information |

**Sheet: Repeat obstruction**

| Repeated obstruction: position count drifts after each reversal |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 23 C. The window reverses on a 100 mm rod N times without a full close between, then closes on the listed rod. |   |   |   |   |   |   |   |   |   |   |   |
| apinch.c counts the run-down after a reversal as upward travel, so detection switches off at a larger real opening each time. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Supply, V | Reversals before | Count error, counts | Count error, mm | Rod, mm | Rod stiffness, N/mm | Runs | Peak force, worst, N | Force left on rod, N | Software event | AP-01 |
| R-0001 | 13.5 | 0 | 0 | 0 | 10 | 65 | 8 | 275.966 | 275.966 | CLOSED | Fail |
| R-0002 | 13.5 | 0 | 0 | 0 | 15 | 65 | 8 | 143.751 | 0 | PINCH | Fail |
| R-0003 | 13.5 | 0 | 0 | 0 | 20 | 65 | 8 | 151.122 | 0 | PINCH | Fail |
| R-0004 | 13.5 | 0 | 0 | 0 | 25 | 65 | 8 | 152.733 | 0 | PINCH | Fail |
| R-0005 | 13.5 | 0 | 0 | 0 | 30 | 20 | 8 | 114.353 | 0 | PINCH | Fail |
| R-0006 | 13.5 | 0 | 0 | 0 | 35 | 20 | 8 | 115.43 | 0 | PINCH | Fail |
| R-0007 | 13.5 | 0 | 0 | 0 | 40 | 20 | 8 | 114.331 | 0 | PINCH | Fail |
| R-0008 | 13.5 | 1 | -5 | -3.7656 | 10 | 65 | 8 | 275.961 | 275.961 | CLOSED | Fail |
| R-0009 | 13.5 | 1 | -5 | -3.7656 | 15 | 65 | 8 | 146.835 | 0 | PINCH | Fail |
| R-0010 | 13.5 | 1 | -5 | -3.7656 | 20 | 65 | 8 | 151.154 | 0 | PINCH | Fail |
| R-0011 | 13.5 | 1 | -5 | -3.7656 | 25 | 65 | 8 | 152.755 | 0 | PINCH | Fail |
| R-0012 | 13.5 | 1 | -5 | -3.7656 | 30 | 20 | 8 | 114.283 | 0 | PINCH | Fail |
| R-0013 | 13.5 | 1 | -5 | -3.7656 | 35 | 20 | 8 | 115.375 | 0 | PINCH | Fail |
| R-0014 | 13.5 | 1 | -5 | -3.7656 | 40 | 20 | 8 | 114.304 | 0 | PINCH | Fail |
| R-0015 | 13.5 | 2 | -10 | -7.5312 | 10 | 65 | 8 | 275.961 | 275.961 | CLOSED | Fail |
| R-0016 | 13.5 | 2 | -10 | -7.5312 | 15 | 65 | 8 | 282.392 | 282.392 | CLOSED | Fail |
| R-0017 | 13.5 | 2 | -10 | -7.5312 | 20 | 65 | 8 | 151.118 | 0 | PINCH | Fail |
| R-0018 | 13.5 | 2 | -10 | -7.5312 | 25 | 65 | 8 | 152.716 | 0 | PINCH | Fail |
| R-0019 | 13.5 | 2 | -10 | -7.5312 | 30 | 20 | 8 | 114.296 | 0 | PINCH | Fail |
| R-0020 | 13.5 | 2 | -10 | -7.5312 | 35 | 20 | 8 | 115.367 | 0 | PINCH | Fail |
| R-0021 | 13.5 | 2 | -10 | -7.5312 | 40 | 20 | 8 | 114.317 | 0 | PINCH | Fail |
| R-0022 | 13.5 | 3 | -15 | -11.2968 | 10 | 65 | 8 | 275.961 | 275.961 | CLOSED | Fail |
| R-0023 | 13.5 | 3 | -15 | -11.2968 | 15 | 65 | 8 | 282.392 | 282.392 | CLOSED | Fail |
| R-0024 | 13.5 | 3 | -15 | -11.2968 | 20 | 65 | 8 | 293.594 | 293.594 | CLOSED | Fail |
| R-0025 | 13.5 | 3 | -15 | -11.2968 | 25 | 65 | 8 | 152.73 | 0 | PINCH | Fail |
| R-0026 | 13.5 | 3 | -15 | -11.2968 | 30 | 20 | 8 | 114.307 | 0 | PINCH | Fail |
| R-0027 | 13.5 | 3 | -15 | -11.2968 | 35 | 20 | 8 | 115.36 | 0 | PINCH | Fail |
| R-0028 | 13.5 | 3 | -15 | -11.2968 | 40 | 20 | 8 | 114.328 | 0 | PINCH | Fail |
| R-0029 | 13.5 | 5 | -25 | -18.828 | 10 | 65 | 8 | 275.961 | 275.961 | CLOSED | Fail |
| R-0030 | 13.5 | 5 | -25 | -18.828 | 15 | 65 | 8 | 282.393 | 282.393 | CLOSED | Fail |
| R-0031 | 13.5 | 5 | -25 | -18.828 | 20 | 65 | 8 | 293.593 | 293.593 | CLOSED | Fail |
| R-0032 | 13.5 | 5 | -25 | -18.828 | 25 | 65 | 8 | 295.161 | 295.161 | CLOSED | Fail |
| R-0033 | 13.5 | 5 | -25 | -18.828 | 30 | 20 | 8 | 288.965 | 288.965 | CLOSED | Fail |
| R-0034 | 13.5 | 5 | -25 | -18.828 | 35 | 20 | 8 | 115.385 | 0 | PINCH | Fail |
| R-0035 | 13.5 | 5 | -25 | -18.828 | 40 | 20 | 8 | 114.315 | 0 | PINCH | Fail |
| R-0036 | 13.5 | 8 | -40 | -30.1249 | 10 | 65 | 8 | 275.961 | 275.961 | CLOSED | Fail |
| R-0037 | 13.5 | 8 | -40 | -30.1249 | 15 | 65 | 8 | 282.392 | 282.392 | CLOSED | Fail |
| R-0038 | 13.5 | 8 | -40 | -30.1249 | 20 | 65 | 8 | 293.593 | 293.593 | CLOSED | Fail |
| R-0039 | 13.5 | 8 | -40 | -30.1249 | 25 | 65 | 8 | 295.161 | 295.161 | CLOSED | Fail |
| R-0040 | 13.5 | 8 | -40 | -30.1249 | 30 | 20 | 8 | 288.964 | 288.964 | CLOSED | Fail |
| R-0041 | 13.5 | 8 | -40 | -30.1249 | 35 | 20 | 8 | 290.038 | 290.038 | CLOSED | Fail |
| R-0042 | 13.5 | 8 | -40 | -30.1249 | 40 | 20 | 8 | 289.228 | 289.228 | CLOSED | Fail |
| R-0043 | 16 | 0 | 0 | 0 | 10 | 65 | 8 | 153.283 | 0 | PINCH | Fail |
| R-0044 | 16 | 0 | 0 | 0 | 15 | 65 | 8 | 165.004 | 0 | PINCH | Fail |
| R-0045 | 16 | 0 | 0 | 0 | 20 | 65 | 8 | 172.908 | 0 | PINCH | Fail |
| R-0046 | 16 | 0 | 0 | 0 | 25 | 65 | 8 | 170.702 | 0 | PINCH | Fail |
| R-0047 | 16 | 0 | 0 | 0 | 30 | 20 | 8 | 134.494 | 0 | PINCH | Fail |
| R-0048 | 16 | 0 | 0 | 0 | 35 | 20 | 8 | 133.349 | 0 | PINCH | Fail |
| R-0049 | 16 | 0 | 0 | 0 | 40 | 20 | 8 | 131.714 | 0 | PINCH | Fail |
| R-0050 | 16 | 1 | -7 | -5.2719 | 10 | 65 | 8 | 345.366 | 345.366 | CLOSED | Fail |
| R-0051 | 16 | 1 | -7 | -5.2719 | 15 | 65 | 8 | 164.997 | 0 | PINCH | Fail |
| R-0052 | 16 | 1 | -7 | -5.2719 | 20 | 65 | 8 | 172.963 | 0 | PINCH | Fail |
| R-0053 | 16 | 1 | -7 | -5.2719 | 25 | 65 | 8 | 170.699 | 0 | PINCH | Fail |
| R-0054 | 16 | 1 | -7 | -5.2719 | 30 | 20 | 8 | 134.476 | 0 | PINCH | Fail |
| R-0055 | 16 | 1 | -7 | -5.2719 | 35 | 20 | 8 | 133.371 | 0 | PINCH | Fail |
| R-0056 | 16 | 1 | -7 | -5.2719 | 40 | 20 | 8 | 132.255 | 0 | PINCH | Fail |

… (28 more rows in the original file)

**Sheet: Thresholds**

| One threshold at a time, everything else at cal D |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pinch rows: rod met at settled speed, 9 supply and temperature corners. No-rod rows: the other threshold is switched off. |   |   |   |   |   |   |   |   |
| thr\_run is judged with the dip starting at 60 mm or more open, thr\_seal below 80 mm. |   |   |   |   |   |   |   |   |
| Case | Threshold | Value, rpm | Check | Runs | Peak force at 23 C, 13.5 V, N | Peak force, worst corner, N | False reversals | Worst corner, or temperatures with false reversals |
| H-0001 | thr\_run | 20 | pinch 20 N/mm | 144 | 70.9798 | 85.2663 |   | 80 C, 16.0 V |
| H-0002 | thr\_run | 20 | AP-03 no rod | 120 |   |   | 44 | -30C -20C 0C 23C 80C |
| H-0003 | thr\_run | 20 | AP-04 dip | 282 |   |   | 277 | -30C -20C 0C 23C 80C |
| H-0004 | thr\_run | 60 | pinch 20 N/mm | 144 | 75.163 | 91.54 |   | 80 C, 16.0 V |
| H-0005 | thr\_run | 60 | AP-03 no rod | 120 |   |   | 8 | -30C -20C |
| H-0006 | thr\_run | 60 | AP-04 dip | 282 |   |   | 274 | -30C -20C 0C 23C 80C |
| H-0007 | thr\_run | 100 | pinch 20 N/mm | 144 | 79.0746 | 95.4717 |   | 80 C, 16.0 V |
| H-0008 | thr\_run | 100 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0009 | thr\_run | 100 | AP-04 dip | 282 |   |   | 272 | -30C -20C 0C 23C 80C |
| H-0010 | thr\_run | 140 | pinch 20 N/mm | 144 | 82.8298 | 99.2138 |   | 80 C, 16.0 V |
| H-0011 | thr\_run | 140 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0012 | thr\_run | 140 | AP-04 dip | 282 |   |   | 272 | -30C -20C 0C 23C 80C |
| H-0013 | thr\_run | 180 | pinch 20 N/mm | 144 | 84.6488 | 101.053 |   | 80 C, 16.0 V |
| H-0014 | thr\_run | 180 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0015 | thr\_run | 180 | AP-04 dip | 282 |   |   | 272 | -30C -20C 0C 23C 80C |
| H-0016 | thr\_run | 220 | pinch 20 N/mm | 144 | 86.4966 | 102.778 |   | 80 C, 16.0 V |
| H-0017 | thr\_run | 220 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0018 | thr\_run | 220 | AP-04 dip | 282 |   |   | 218 | -30C -20C 0C 23C 80C |
| H-0019 | thr\_run | 240 | pinch 20 N/mm | 144 | 88.3485 | 104.565 |   | 80 C, 16.0 V |
| H-0020 | thr\_run | 240 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0021 | thr\_run | 240 | AP-04 dip | 282 |   |   | 134 | -30C -20C 80C |
| H-0022 | thr\_run | 260 | pinch 20 N/mm | 144 | 88.3485 | 106.249 |   | 80 C, 16.0 V |
| H-0023 | thr\_run | 260 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0024 | thr\_run | 260 | AP-04 dip | 282 |   |   | 67 | -30C 80C |
| H-0025 | thr\_run | 280 | pinch 20 N/mm | 144 | 90.2227 | 106.249 |   | 80 C, 16.0 V |
| H-0026 | thr\_run | 280 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0027 | thr\_run | 280 | AP-04 dip | 282 |   |   | 0 |   |
| H-0028 | thr\_run | 300 | pinch 20 N/mm | 144 | 90.2227 | 107.95 |   | 80 C, 16.0 V |
| H-0029 | thr\_run | 300 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0030 | thr\_run | 300 | AP-04 dip | 282 |   |   | 0 |   |
| H-0031 | thr\_run | 320 | pinch 20 N/mm | 144 | 92.1794 | 107.95 |   | 80 C, 16.0 V |
| H-0032 | thr\_run | 320 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0033 | thr\_run | 320 | AP-04 dip | 282 |   |   | 0 |   |
| H-0034 | thr\_run | 340 | pinch 20 N/mm | 144 | 94.1832 | 109.619 |   | 80 C, 16.0 V |
| H-0035 | thr\_run | 340 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0036 | thr\_run | 340 | AP-04 dip | 282 |   |   | 0 |   |
| H-0037 | thr\_run | 400 | pinch 20 N/mm | 144 | 96.2828 | 120.23 |   | -30 C, 16.0 V |
| H-0038 | thr\_run | 400 | AP-03 no rod | 120 |   |   | 0 |   |
| H-0039 | thr\_run | 400 | AP-04 dip | 282 |   |   | 0 |   |
| H-0040 | thr\_seal | 20 | pinch 20 N/mm | 72 | 68.9062 | 84.97 |   | 80 C, 16.0 V |
| H-0041 | thr\_seal | 20 | pinch 65 N/mm | 216 | 108.843 | 131.272 |   | 80 C, 16.0 V |
| H-0042 | thr\_seal | 20 | AP-03 no rod | 120 |   |   | 120 | -30C -20C 0C 23C 80C |
| H-0043 | thr\_seal | 20 | AP-04 dip | 184 |   |   | 182 | -30C -20C 0C 23C 80C |
| H-0044 | thr\_seal | 60 | pinch 20 N/mm | 72 | 75.1607 | 91.1734 |   | 80 C, 16.0 V |
| H-0045 | thr\_seal | 60 | pinch 65 N/mm | 216 | 112.522 | 137.966 |   | 80 C, 16.0 V |
| H-0046 | thr\_seal | 60 | AP-03 no rod | 120 |   |   | 117 | -30C -20C 0C 23C 80C |
| H-0047 | thr\_seal | 60 | AP-04 dip | 184 |   |   | 180 | -30C -20C 0C 23C 80C |
| H-0048 | thr\_seal | 100 | pinch 20 N/mm | 72 | 79.0289 | 95.0876 |   | 80 C, 16.0 V |
| H-0049 | thr\_seal | 100 | pinch 65 N/mm | 216 | 114.073 | 140.186 |   | 80 C, 16.0 V |
| H-0050 | thr\_seal | 100 | AP-03 no rod | 120 |   |   | 110 | -30C -20C 0C 23C 80C |
| H-0051 | thr\_seal | 100 | AP-04 dip | 184 |   |   | 167 | -30C -20C 0C 23C 80C |
| H-0052 | thr\_seal | 150 | pinch 20 N/mm | 72 | 82.7623 | 98.8023 |   | 80 C, 16.0 V |
| H-0053 | thr\_seal | 150 | pinch 65 N/mm | 216 | 117.034 | 143.146 |   | 80 C, 16.0 V |
| H-0054 | thr\_seal | 150 | AP-03 no rod | 120 |   |   | 97 | -30C -20C 0C 23C 80C |
| H-0055 | thr\_seal | 150 | AP-04 dip | 184 |   |   | 154 | -30C -20C 0C 23C 80C |
| H-0056 | thr\_seal | 200 | pinch 20 N/mm | 72 | 84.5853 | 102.338 |   | 80 C, 16.0 V |

… (51 more rows in the original file)

**Sheet: Threshold pairs**

| Both thresholds moved together, reduced case set |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| far = 150 mm of travel before the rod, near2 = 2 mm, contact = glass on the rod at the start. |   |   |   |   |   |   |   |
| Case | Pair | THR\_RUN, rpm | THR\_SEAL, rpm | Check | Cases | Failed | Worst peak force, N |
| Q-0001 | Cal D as released | 340 | 620 | AP-01 far, 65 N/mm | 45 | 43 | 386.372 |
| Q-0002 | Cal D as released | 340 | 620 | AP-01 far, 20 N/mm | 36 | 16 | 164.555 |
| Q-0003 | Cal D as released | 340 | 620 | AP-01 near2, 65 N/mm | 45 | 45 | 386.337 |
| Q-0004 | Cal D as released | 340 | 620 | AP-01 near2, 20 N/mm | 36 | 36 | 199.862 |
| Q-0005 | Cal D as released | 340 | 620 | AP-01 contact, 65 N/mm | 45 | 45 | 396.488 |
| Q-0006 | Cal D as released | 340 | 620 | AP-01 contact, 20 N/mm | 36 | 36 | 222.073 |
| Q-0007 | Cal D as released | 340 | 620 | AP-03 | 30 | 2 |   |
| Q-0008 | Cal D as released | 340 | 620 | AP-04 | 828 | 50 |   |
| Q-0009 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 far, 65 N/mm | 45 | 38 | 344.824 |
| Q-0010 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 far, 20 N/mm | 36 | 7 | 106.249 |
| Q-0011 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 near2, 65 N/mm | 45 | 45 | 386.337 |
| Q-0012 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 near2, 20 N/mm | 36 | 36 | 158.105 |
| Q-0013 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 contact, 65 N/mm | 45 | 45 | 386.315 |
| Q-0014 | Cal C thresholds, rest of cal D | 260 | 320 | AP-01 contact, 20 N/mm | 36 | 36 | 174.588 |
| Q-0015 | Cal C thresholds, rest of cal D | 260 | 320 | AP-03 | 30 | 14 |   |
| Q-0016 | Cal C thresholds, rest of cal D | 260 | 320 | AP-04 | 828 | 473 |   |
| Q-0017 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 far, 65 N/mm | 45 | 0 | 0 |
| Q-0018 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 far, 20 N/mm | 36 | 0 | 78.684 |
| Q-0019 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 near2, 65 N/mm | 45 | 45 | 386.337 |
| Q-0020 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 near2, 20 N/mm | 36 | 28 | 144.755 |
| Q-0021 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 contact, 65 N/mm | 45 | 45 | 386.315 |
| Q-0022 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-01 contact, 20 N/mm | 36 | 36 | 163.95 |
| Q-0023 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-03 | 30 | 30 |   |
| Q-0024 | Both at 1 rpm (most sensitive possible) | 1 | 1 | AP-04 | 828 | 828 |   |
| Q-0025 | Lowest pair with no false reversal | 300 | 1020 | AP-01 far, 65 N/mm | 45 | 45 | 386.372 |
| Q-0026 | Lowest pair with no false reversal | 300 | 1020 | AP-01 far, 20 N/mm | 36 | 17 | 323.787 |
| Q-0027 | Lowest pair with no false reversal | 300 | 1020 | AP-01 near2, 65 N/mm | 45 | 45 | 396.499 |
| Q-0028 | Lowest pair with no false reversal | 300 | 1020 | AP-01 near2, 20 N/mm | 36 | 36 | 331.044 |
| Q-0029 | Lowest pair with no false reversal | 300 | 1020 | AP-01 contact, 65 N/mm | 45 | 45 | 396.488 |
| Q-0030 | Lowest pair with no false reversal | 300 | 1020 | AP-01 contact, 20 N/mm | 36 | 36 | 402.878 |
| Q-0031 | Lowest pair with no false reversal | 300 | 1020 | AP-03 | 30 | 0 |   |
| Q-0032 | Lowest pair with no false reversal | 300 | 1020 | AP-04 | 828 | 0 |   |

**Sheet: Cal search**

| Random search over ten calibration values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3,000 sets against 6 pinch and 8 no-obstruction screening cases. A set passes only if all 14 pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | THR\_RUN | THR\_SEAL | SEAL\_CNT | INHIBIT\_CNT | N\_CONF | BLANK\_EDGES | REF\_SHIFT | VF\_SHIFT | STALL\_MS | ZERO\_WINDOW | Pinch cases failed (of 6) | Worst peak force, N | False reversals (of 8) | Verdict |
| 1 | 119 | 954 | 33 | 13 | 2 | 17 | 4 | 2 | 46 | 27 | 5 | 296.889 | 4 | Fail |
| 2 | 122 | 109 | 36 | 30 | 4 | 17 | 7 | 1 | 55 | 20 | 6 | 350.144 | 3 | Fail |
| 3 | 494 | 431 | 76 | 21 | 2 | 20 | 6 | 6 | 107 | 16 | 6 | 361.636 | 6 | Fail |
| 4 | 150 | 300 | 33 | 22 | 2 | 18 | 7 | 2 | 55 | 29 | 5 | 270.491 | 7 | Fail |
| 5 | 590 | 701 | 90 | 10 | 1 | 5 | 2 | 4 | 72 | 25 | 6 | 263.563 | 4 | Fail |
| 6 | 190 | 230 | 76 | 2 | 3 | 13 | 2 | 2 | 65 | 16 | 5 | 212.186 | 8 | Fail |
| 7 | 263 | 818 | 82 | 15 | 1 | 14 | 3 | 1 | 100 | 22 | 5 | 264.471 | 2 | Fail |
| 8 | 514 | 728 | 83 | 20 | 4 | 7 | 4 | 4 | 69 | 13 | 6 | 263.397 | 0 | Fail |
| 9 | 447 | 946 | 48 | 22 | 3 | 14 | 4 | 1 | 61 | 23 | 6 | 283.467 | 0 | Fail |
| 10 | 545 | 149 | 58 | 17 | 4 | 2 | 2 | 6 | 94 | 9 | 6 | 264.276 | 5 | Fail |
| 11 | 24 | 111 | 79 | 5 | 2 | 7 | 7 | 4 | 49 | 18 | 4 | 131.5 | 8 | Fail |
| 12 | 503 | 637 | 100 | 4 | 3 | 4 | 6 | 3 | 109 | 19 | 6 | 241.175 | 7 | Fail |
| 13 | 175 | 76 | 99 | 6 | 2 | 3 | 2 | 2 | 56 | 37 | 3 | 156.453 | 8 | Fail |
| 14 | 567 | 484 | 89 | 19 | 4 | 12 | 3 | 0 | 53 | 17 | 6 | 258.628 | 1 | Fail |
| 15 | 286 | 685 | 92 | 2 | 1 | 20 | 7 | 3 | 58 | 6 | 5 | 311.636 | 8 | Fail |
| 16 | 460 | 675 | 83 | 16 | 1 | 19 | 5 | 6 | 43 | 19 | 5 | 296.889 | 5 | Fail |
| 17 | 172 | 854 | 43 | 24 | 3 | 9 | 4 | 1 | 34 | 25 | 5 | 242.689 | 2 | Fail |
| 18 | 504 | 833 | 94 | 24 | 4 | 17 | 3 | 0 | 119 | 36 | 6 | 362.177 | 0 | Fail |
| 19 | 218 | 304 | 100 | 6 | 3 | 10 | 5 | 3 | 98 | 8 | 5 | 171.37 | 8 | Fail |
| 20 | 600 | 538 | 92 | 4 | 2 | 11 | 3 | 3 | 98 | 27 | 6 | 200.649 | 7 | Fail |
| 21 | 235 | 881 | 93 | 28 | 4 | 15 | 7 | 4 | 99 | 11 | 6 | 361.243 | 2 | Fail |
| 22 | 198 | 365 | 70 | 25 | 1 | 17 | 3 | 5 | 72 | 13 | 5 | 263.563 | 5 | Fail |
| 23 | 552 | 496 | 77 | 0 | 4 | 10 | 2 | 3 | 99 | 25 | 6 | 212.186 | 8 | Fail |
| 24 | 457 | 441 | 72 | 30 | 4 | 20 | 4 | 1 | 66 | 7 | 6 | 351.678 | 3 | Fail |
| 25 | 34 | 929 | 49 | 4 | 4 | 5 | 2 | 2 | 59 | 35 | 5 | 350.72 | 7 | Fail |
| 26 | 229 | 550 | 96 | 15 | 3 | 2 | 3 | 0 | 94 | 14 | 5 | 269.008 | 3 | Fail |
| 27 | 35 | 451 | 81 | 14 | 4 | 17 | 3 | 3 | 104 | 6 | 5 | 296.889 | 5 | Fail |
| 28 | 134 | 595 | 31 | 16 | 3 | 15 | 4 | 5 | 79 | 37 | 5 | 263.855 | 4 | Fail |
| 29 | 118 | 346 | 97 | 2 | 1 | 2 | 5 | 2 | 31 | 8 | 4 | 324.226 | 8 | Fail |
| 30 | 53 | 189 | 58 | 20 | 2 | 17 | 7 | 1 | 41 | 24 | 4 | 241.601 | 8 | Fail |
| 31 | 300 | 653 | 31 | 12 | 2 | 20 | 5 | 4 | 39 | 21 | 5 | 324.873 | 2 | Fail |
| 32 | 131 | 925 | 68 | 28 | 1 | 6 | 7 | 4 | 97 | 25 | 5 | 264.384 | 5 | Fail |
| 33 | 221 | 301 | 81 | 28 | 4 | 2 | 2 | 6 | 114 | 11 | 6 | 361.958 | 2 | Fail |
| 34 | 546 | 689 | 94 | 19 | 4 | 6 | 2 | 6 | 34 | 9 | 6 | 255.329 | 2 | Fail |
| 35 | 75 | 588 | 76 | 5 | 3 | 16 | 3 | 0 | 50 | 26 | 5 | 283.467 | 8 | Fail |
| 36 | 80 | 313 | 99 | 16 | 2 | 7 | 2 | 5 | 101 | 31 | 5 | 264.495 | 6 | Fail |
| 37 | 160 | 264 | 39 | 7 | 3 | 18 | 6 | 0 | 80 | 12 | 5 | 285.335 | 8 | Fail |
| 38 | 217 | 924 | 47 | 22 | 1 | 4 | 5 | 0 | 47 | 28 | 5 | 257.404 | 5 | Fail |
| 39 | 239 | 737 | 22 | 25 | 4 | 8 | 4 | 2 | 113 | 25 | 6 | 264.746 | 5 | Fail |
| 40 | 244 | 720 | 71 | 11 | 3 | 15 | 3 | 2 | 54 | 14 | 6 | 283.467 | 3 | Fail |
| 41 | 455 | 822 | 69 | 8 | 4 | 5 | 7 | 1 | 78 | 39 | 6 | 241.175 | 5 | Fail |
| 42 | 170 | 577 | 43 | 25 | 2 | 13 | 6 | 1 | 64 | 7 | 5 | 263.204 | 5 | Fail |
| 43 | 311 | 659 | 24 | 6 | 1 | 11 | 3 | 5 | 79 | 39 | 5 | 157.435 | 7 | Fail |
| 44 | 191 | 190 | 42 | 1 | 3 | 19 | 5 | 1 | 70 | 5 | 4 | 283.97 | 8 | Fail |
| 45 | 229 | 350 | 87 | 29 | 4 | 13 | 5 | 2 | 105 | 38 | 6 | 361.54 | 3 | Fail |
| 46 | 86 | 79 | 60 | 29 | 4 | 9 | 6 | 1 | 46 | 33 | 5 | 257.192 | 5 | Fail |
| 47 | 571 | 89 | 51 | 3 | 3 | 20 | 6 | 5 | 104 | 33 | 5 | 296.889 | 8 | Fail |
| 48 | 454 | 458 | 54 | 29 | 3 | 4 | 6 | 0 | 91 | 27 | 6 | 360.822 | 2 | Fail |
| 49 | 80 | 925 | 21 | 0 | 1 | 20 | 3 | 6 | 104 | 36 | 3 | 270.491 | 8 | Fail |
| 50 | 434 | 83 | 39 | 15 | 2 | 11 | 4 | 6 | 58 | 6 | 5 | 157.435 | 8 | Fail |
| 51 | 404 | 318 | 44 | 16 | 4 | 16 | 2 | 0 | 69 | 23 | 6 | 270.491 | 2 | Fail |
| 52 | 133 | 434 | 21 | 13 | 1 | 8 | 7 | 1 | 35 | 35 | 3 | 115.2 | 8 | Fail |
| 53 | 320 | 462 | 49 | 11 | 4 | 13 | 2 | 5 | 53 | 9 | 6 | 258.628 | 1 | Fail |
| 54 | 114 | 152 | 53 | 14 | 2 | 8 | 5 | 1 | 30 | 14 | 4 | 131.5 | 8 | Fail |
| 55 | 561 | 335 | 78 | 20 | 4 | 3 | 3 | 0 | 78 | 28 | 6 | 263.825 | 4 | Fail |
| 56 | 219 | 85 | 62 | 26 | 4 | 10 | 2 | 6 | 98 | 30 | 6 | 264.416 | 7 | Fail |
| 57 | 165 | 330 | 40 | 12 | 2 | 15 | 6 | 5 | 120 | 13 | 4 | 228.073 | 7 | Fail |

… (2,943 more rows in the original file)

**Sheet: Trip budget**

| Design study: how early would any detector have to act? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| apinch.c is bypassed here. The up relay is told to release when the rod force reaches the listed value. |   |   |   |   |   |   |   |   |   |
| Case | Rod, mm | Rod stiffness, N/mm | Temp, C | Supply, V | Relay told to open at, N | Time from contact to that force, ms | Hall edges in that time | Peak force, N | Under 100 N |
| B-0001 | 12 | 65 | 23 | 13.5 | 10 | 1 | 0 | 46.9336 | Yes |
| B-0002 | 12 | 65 | 23 | 13.5 | 20 | 3 | 0 | 47.6685 | Yes |
| B-0003 | 12 | 65 | 23 | 13.5 | 30 | 5 | 0 | 48.1077 | Yes |
| B-0004 | 12 | 65 | 23 | 13.5 | 40 | 8 | 1 | 48.296 | Yes |
| B-0005 | 12 | 65 | 23 | 13.5 | 50 | 24 | 3 | 83.3687 | Yes |
| B-0006 | 12 | 65 | 23 | 13.5 | 60 | 30 | 4 | 94.085 | Yes |
| B-0007 | 12 | 65 | 23 | 13.5 | 70 | 33 | 4 | 98.7638 | Yes |
| B-0008 | 12 | 65 | 23 | 13.5 | 80 | 37 | 4 | 101.927 | No |
| B-0009 | 12 | 65 | -30 | 16 | 10 | 2 | 1 | 40.7268 | Yes |
| B-0010 | 12 | 65 | -30 | 16 | 20 | 4 | 1 | 41.669 | Yes |
| B-0011 | 12 | 65 | -30 | 16 | 30 | 6 | 1 | 42.1815 | Yes |
| B-0012 | 12 | 65 | -30 | 16 | 40 | 10 | 2 | 42.2956 | Yes |
| B-0013 | 12 | 65 | -30 | 16 | 50 | 27 | 4 | 80.8701 | Yes |
| B-0014 | 12 | 65 | -30 | 16 | 60 | 31 | 4 | 87.3481 | Yes |
| B-0015 | 12 | 65 | -30 | 16 | 70 | 35 | 5 | 91.3289 | Yes |
| B-0016 | 12 | 65 | -30 | 16 | 80 | 38 | 5 | 94.4717 | Yes |
| B-0017 | 12 | 65 | 23 | 16 | 10 | 2 | 1 | 56.9099 | Yes |
| B-0018 | 12 | 65 | 23 | 16 | 20 | 3 | 1 | 57.7089 | Yes |
| B-0019 | 12 | 65 | 23 | 16 | 30 | 5 | 1 | 58.2594 | Yes |
| B-0020 | 12 | 65 | 23 | 16 | 40 | 6 | 2 | 58.6191 | Yes |
| B-0021 | 12 | 65 | 23 | 16 | 50 | 9 | 2 | 58.7565 | Yes |
| B-0022 | 12 | 65 | 23 | 16 | 60 | 24 | 4 | 100.507 | No |
| B-0023 | 12 | 65 | 23 | 16 | 70 | 29 | 5 | 113.885 | No |
| B-0024 | 12 | 65 | 23 | 16 | 80 | 32 | 6 | 119.421 | No |
| B-0025 | 12 | 65 | 80 | 16 | 10 | 1 | 0 | 64.0826 | Yes |
| B-0026 | 12 | 65 | 80 | 16 | 20 | 2 | 0 | 64.6754 | Yes |
| B-0027 | 12 | 65 | 80 | 16 | 30 | 3 | 1 | 65.1102 | Yes |
| B-0028 | 12 | 65 | 80 | 16 | 40 | 5 | 1 | 65.4182 | Yes |
| B-0029 | 12 | 65 | 80 | 16 | 50 | 7 | 1 | 65.5785 | Yes |
| B-0030 | 12 | 65 | 80 | 16 | 60 | 9 | 2 | 70.9941 | Yes |
| B-0031 | 12 | 65 | 80 | 16 | 70 | 26 | 5 | 119.5 | No |
| B-0032 | 12 | 65 | 80 | 16 | 80 | 30 | 5 | 127.159 | No |
| B-0033 | 25 | 65 | 23 | 13.5 | 10 | 1 | 0 | 51.7436 | Yes |
| B-0034 | 25 | 65 | 23 | 13.5 | 20 | 3 | 1 | 52.3823 | Yes |
| B-0035 | 25 | 65 | 23 | 13.5 | 30 | 4 | 1 | 52.7984 | Yes |
| B-0036 | 25 | 65 | 23 | 13.5 | 40 | 6 | 1 | 53.0075 | Yes |
| B-0037 | 25 | 65 | 23 | 13.5 | 50 | 10 | 1 | 53.0386 | Yes |
| B-0038 | 25 | 65 | 23 | 13.5 | 60 | 28 | 4 | 97.6959 | Yes |
| B-0039 | 25 | 65 | 23 | 13.5 | 70 | 32 | 4 | 104.114 | No |
| B-0040 | 25 | 65 | 23 | 13.5 | 80 | 36 | 5 | 108.073 | No |
| B-0041 | 25 | 65 | -30 | 16 | 10 | 1 | 0 | 53.9538 | Yes |
| B-0042 | 25 | 65 | -30 | 16 | 20 | 2 | 0 | 54.795 | Yes |
| B-0043 | 25 | 65 | -30 | 16 | 30 | 4 | 0 | 55.3787 | Yes |
| B-0044 | 25 | 65 | -30 | 16 | 40 | 6 | 0 | 55.7039 | Yes |
| B-0045 | 25 | 65 | -30 | 16 | 50 | 8 | 1 | 55.7837 | Yes |
| B-0046 | 25 | 65 | -30 | 16 | 60 | 26 | 3 | 97.6521 | Yes |
| B-0047 | 25 | 65 | -30 | 16 | 70 | 31 | 4 | 107.807 | No |
| B-0048 | 25 | 65 | -30 | 16 | 80 | 34 | 4 | 113.386 | No |
| B-0049 | 25 | 65 | 23 | 16 | 10 | 1 | 0 | 63.6471 | Yes |
| B-0050 | 25 | 65 | 23 | 16 | 20 | 2 | 0 | 64.3343 | Yes |
| B-0051 | 25 | 65 | 23 | 16 | 30 | 3 | 1 | 64.8312 | Yes |
| B-0052 | 25 | 65 | 23 | 16 | 40 | 5 | 1 | 65.174 | Yes |
| B-0053 | 25 | 65 | 23 | 16 | 50 | 6 | 1 | 65.3416 | Yes |
| B-0054 | 25 | 65 | 23 | 16 | 60 | 9 | 2 | 65.3726 | Yes |
| B-0055 | 25 | 65 | 23 | 16 | 70 | 26 | 4 | 116.27 | No |
| B-0056 | 25 | 65 | 23 | 16 | 80 | 31 | 5 | 125.276 | No |
| B-0057 | 25 | 65 | 80 | 16 | 10 | 1 | 0 | 69.492 | Yes |

… (71 more rows in the original file)

**Sheet: Bench to spec**

| From the August reading to the specification condition, one change at a time |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 23 C, 13.5 V. Range over 8 hall rest angles. Bench P04 read 52.7 N. |   |   |   |   |   |   |   |
| Step | Change | Opening at contact, mm | Stiffness, N/mm | Cal | Travel before contact, mm | Peak force, lowest, N | Peak force, worst, N |
| S-0001 | Bench set-up as logged through the 3 Hz filter (P04: 52.7 N) | 30 | 10 | C | 120 | 52.3411 | 56.4192 |
| S-0002 | Same run, true force on the gauge | 30 | 10 | C | 120 | 64.3988 | 68.7315 |
| S-0003 | Cal D instead of cal C | 30 | 10 | D | 120 | 94.2174 | 98.5397 |
| S-0004 | Rod of the prescribed stiffness, over 25 mm | 30 | 20 | D | 120 | 107.075 | 114.291 |
| S-0005 | Rod of the prescribed stiffness, 25 mm | 25 | 65 | D | 125 | 140.244 | 152.654 |
| S-0006 | Rod 2 mm above the glass at the start | 25 | 65 | D | 2 | 220.361 | 231.349 |
| S-0007 | 10 mm rod | 10 | 65 | D | 120 | 269.097 | 275.926 |

**Sheet: Sensitivity**

| One plant parameter changed at a time, cal D |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Force columns: worst peak in N at 23 C. |   |   |   |   |   |   |   |   |   |
| Change | 200 mm rod, 13.5 V, N | 200 mm rod, 16 V, N | 20 mm rod, 13.5 V, N | 100 mm rod in contact at start, 13.5 V, N | 4 mm rod, 13.5 V, N | False reversals, -30 C, 10 V | Dip onsets in last 60 mm that reverse, -20 C | Travel time to drive off, -30 C, 10 V, s | Touch to drive off, -30 C, 16 V, s |
| Nothing (base) | 94.1832 | 106.844 | 151.072 | 163.708 | 265.365 | 8 of 8 | 3 of 19 | 7.859 | 0.5251 |
| Motor resistance +10 % | 91.2421 | 105.787 | 148.547 | 162.065 | 243.568 | 8 of 8 | 4 of 19 | 8.267 | 0.4737 |
| Motor resistance -10 % | 95.0949 | 109.736 | 156.712 | 165.101 | 277.841 | 0 of 8 | 2 of 19 | 7.517 | 0.5746 |
| Torque constant +5 % | 93.4722 | 105.534 | 153.33 | 163.776 | 271.021 | 0 of 8 | 2 of 19 | 8.075 | 0.5762 |
| Torque constant -5 % | 93.1199 | 108.347 | 151.49 | 163.509 | 258.171 | 8 of 8 | 4 of 19 | 7.672 | 0.4834 |
| Armature inertia +15 % | 94.9983 | 109.655 | 155.344 | 164.104 | 265.419 | 8 of 8 | 3 of 19 | 7.879 | 0.5212 |
| Armature inertia -15 % | 91.3836 | 103.992 | 146.35 | 163.279 | 265.317 | 8 of 8 | 3 of 19 | 7.862 | 0.529 |
| Gear efficiency +10 % | 97.3067 | 111.871 | 160.068 | 165.098 | 276.092 | 0 of 8 | 2 of 19 | 7.593 | 0.5868 |
| Gear efficiency -10 % | 88.9068 | 103.484 | 144.9 | 161.869 | 241.524 | 8 of 8 | 4 of 19 | 8.25 | 0.4706 |
| Regulator stiffness +20 % | 96.921 | 111.874 | 162.595 | 175.636 | 265.916 | 8 of 8 | 2 of 19 | 7.817 | 0.4714 |
| Regulator stiffness -20 % | 87.2687 | 101.291 | 137.242 | 147.911 | 264.767 | 8 of 8 | 3 of 19 | 7.935 | 0.6207 |
| Cable damping x2 | 92.901 | 107.19 | 146.998 | 163.678 | 265.322 | 8 of 8 | 3 of 19 | 7.861 | 0.5351 |
| Cable damping x0.5 | 93.2131 | 107.635 | 156.535 | 164.766 | 265.41 | 8 of 8 | 3 of 19 | 7.877 | 0.5207 |
| Channel friction +25 % | 91.3647 | 105.922 | 149.713 | 158.74 | 263.301 | 8 of 8 | 3 of 19 | 8.562 | 0.5102 |
| Channel friction -25 % | 94.9992 | 107.761 | 152.304 | 171.261 | 267.67 | 8 of 8 | 2 of 19 | 7.282 | 0.5399 |
| Seal drag +25 % | 94.1832 | 106.844 | 151.072 | 163.708 | 263.752 | 8 of 8 | 8 of 19 | 7.909 | 0.5097 |
| Seal drag -25 % | 94.1832 | 106.844 | 151.072 | 163.708 | 266.823 | 0 of 8 | 0 of 19 | 7.832 | 0.5406 |
| Relay release 8 ms | 98.0329 | 111.218 | 155.444 | 166.208 | 265.423 | 8 of 8 | 3 of 19 | 7.863 | 0.5291 |
| Relay release 2 ms | 92.3177 | 104.682 | 148.496 | 162.43 | 265.329 | 8 of 8 | 3 of 19 | 7.857 | 0.5231 |

… (3 more sheets in the original file: Seal at -30 C, Validation, Parameters)
