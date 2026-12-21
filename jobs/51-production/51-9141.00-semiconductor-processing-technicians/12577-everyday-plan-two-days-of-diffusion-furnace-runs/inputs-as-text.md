# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DF-12\_RevE\_blank.xlsx

[Open the file](inputs/DF-12_RevE_blank.xlsx) · Excel workbook, 13 KB

**Sheet: Run plan**

| DF-12 Diffusion Bay Plan: Run plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates covered: |   |   |   | Prepared by: |   |   | Reviewed by: |   |   |   |   |   |   |
| Run no. | Day | Tube | Recipe and temp. | Work order(s) | Lot(s) | Product wafers | Push start | At temp. | Pull start | Pull end | In cassette | Need-by | Next step / notes |

**Sheet: Step times**

| DF-12 Diffusion Bay Plan: Step times |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates covered: |   |   |   | Prepared by: |   | Reviewed by: |   |   |   |   |   |   |   |   |   |
| Run no. | Tube | Recipe and temp. | Target | Chart | Tube factor F | Chart entry (target ÷ F) | Chart time, min | Less starting oxide or other steps, min | Set time, min | Push | Ramp up | Stabilize | Step 1, name / min | Step 2, name / min | Step 3, name / min |

… (more columns in the original file)

**Sheet: Boat map**

| DF-12 Diffusion Bay Plan: Boat map |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Dates covered: |   |   |   | Prepared by: |   | Reviewed by: |   |
| Run no. | Boat type | Slots, from | Slots, to | Contents (lot, monitor, dummy, source) | Scribe nos. | Wafers | Facing / notes |

**Sheet: Bench schedule**

| DF-12 Diffusion Bay Plan: Bench schedule |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Dates covered: |   |   |   | Prepared by: |   | Reviewed by: |   |   |   |
| Day | Bench | Step | Work order(s) and lot(s) | Wafers incl. monitors | Start | End | Feeds / follows run no. | Wait to push, or wait since pull, min | Notes |

## DI-204\_RevK\_Run\_Planning\_and\_Loading.docx

[Open the file](inputs/DI-204_RevK_Run_Planning_and_Loading.docx) · Word document, 41 KB

#### 1. Scope

Covers planning and loading of 100 mm product wafers in the diffusion bay. Process times come from PC-11 Process Charts. Tube condition comes from the weekly tube status sheet. The plan is recorded on form DF-12.

#### 2. Hours and staffing

- The bay is staffed 06:00 to 22:00, Monday to Friday. Every run must be pulled by 22:00. No run is left in a tube overnight. Benches start and finish inside the same hours.

- One operator covers the tubes. A push or a pull holds the operator for 15 min. No two pushes or pulls in the bay may overlap.

- Wet benches have their own operator. W1, W2 and W3 can run at the same time.

- Push times go on the 5-minute mark.

#### 3. Tubes and recipes

Tubes are dedicated. A recipe runs only in the tube shown. Times are in minutes. "Set" is the step the operator keys in.

| **Recipe** | **Tube** | **Push at 800 °C** | **Ramp up** | **Stabilize** | **Process steps at temperature**                 | **Ramp down** | **Pull** |
|------------|----------|--------------------|-------------|---------------|--------------------------------------------------|---------------|----------|
| OX-W 1050  | T1       | 15                 | 25          | 10            | Dry O2 10 / wet, Set / dry O2 10                 | 50            | 15       |
| OX-D 1000  | T2       | 15                 | 20          | 10            | Dry O2 + TCA, Set / N2 anneal 15                 | 40            | 15       |
| BN-DEP 950 | T3       | 15                 | 15          | 20 (recovery) | N2 soak, Set                                     | 30            | 15       |
| DRV-C 1100 | T4       | 15                 | 30          | 10            | N2 drive, Set / dry O2 10 / wet, Set / dry O2 10 | 60            | 15       |
| POC 1000   | T5       | 15                 | 20          | 10            | POCl3 source, Set / drive-out 10                 | 40            | 15       |
| SIN-AL 440 | T8       | 15 (at 440 °C)     | \-          | 10            | Forming gas 30                                   | \-            | 15       |
| SIN-AU 400 | T8       | 15 (at 400 °C)     | \-          | 10            | Forming gas 20                                   | \-            | 15       |

Service runs, no product in the tube:

| **Recipe** | **Tube**   | **Use**                                                                                                                                                    | **Total time, min** |
|------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| TCA-CLN    | T1, T2, T4 | When the TCA clean is due on the tube status sheet. Run it before the first product of that day. No push or pull.                                          | 150                 |
| BN-ACT     | T3         | Before the first product run if the BN sources have been idle more than 72 h. BN boat with sources only. Push and pull 15 min each, included in the total. | 145                 |

- Allow 15 min from the end of a pull, or of a TCA-CLN, to the next push in the same tube. In T8, allow 30 min instead when the set point changes.

- Gold-back lots run in T8 only, in the gold boat, and go after any aluminum-back lot planned that day.

#### 4. Setting the process time

- Use the chart for the recipe, the temperature and the wafer orientation. Interpolate between table rows. Round the set time to the nearest whole minute.

- Tube factor F is measured result divided by chart result, averaged over the last three monitors. Enter the chart at target ÷ F. This applies to oxide thickness and to sheet resistance. There is no factor for junction depth.

- Wafers that already carry oxide which stays on: divide both the final and the starting thickness by F, read a time for each, and set the difference.

- DRV-C: read the total time at temperature from chart B-2. Read the wet step for the cap oxide from chart W-1 at 1100 °C. The N2 drive is the total less the wet step and the two 10 min dry steps.

#### 5. Combining work orders

- Work orders share a run when recipe, temperature and target are the same, the load fits, and arrival and need-by times allow it. Do not run them separately if they can share.

- Oxidation and drive runs take one orientation and one target only. BN-DEP and POC runs may mix orientations.

- Priority 1 goes first at any tube or bench where it competes with other work.

- Need-by is met when the last operation in the release is finished and the wafers are in the cassette. Wafers cool 20 min on the loading station after the pull before they go into a cassette or to a bench.

#### 6. Cleans and queue limits

| **Bench** | **Step**                         | **Time, min** | **Used for**                                                                                    | **Queue limit**                                                                              |
|-----------|----------------------------------|---------------|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| W1        | RCA-A (SC-1, 50:1 HF 30 s, SC-2) | 75            | Before OX-W, OX-D, BN-DEP, DRV-C and POC. Field and cap oxide lose about 40 Å, which is allowed | Push within 120 min of end of clean                                                          |
| W1        | RCA-B (SC-1, SC-2, no HF)        | 65            | Before OX-D only, where the work order says to keep the pad oxide                               | Push within 120 min of end of clean                                                          |
| W2        | BSG or PSG deglaze               | 45            | After BN-DEP or POC                                                                             | Start within 4 h of end of pull. After BSG deglaze, hold in the N2 box up to 24 h before RCA |
| W3        | Solvent and DI rinse, spin dry   | 30            | Metallized wafers before T8. Never in W1                                                        | Push within 4 h of end of rinse                                                              |

- Each bench takes one batch at a time, 50 wafers at most, monitors included. A lot is not split between batches.

- RCA-A and RCA-B are not mixed in a batch. Lots for different tubes may share an RCA-A batch.

- Gold-back lots are rinsed after aluminum-back lots, in a separate batch.

- Monitors go through the RCA clean or rinse with their run. Dummies stay in the tube boats and are not cleaned daily.

#### 7. Boat loading

Standard load, T1, T2, T4 and T5. Quartz boats hold 25 wafers. The flat zone takes four boats. Number the slots straight through from the load end (door), starting at 1. Use as few boats as will hold the load.

- First three and last three slots: baffle dummies.

- Three monitors: the slot after the load-end baffles, the center slot (slot 12, 25, 37 or 50 for one, two, three or four boats), and the slot before the source-end baffles.

- Product next, from the load end, each lot kept together in scribe order. Fill what is left with dummies ahead of the source-end monitor. No empty slots.

- OX-W, OX-D, DRV-C: polished side toward the load end. POC: back toward the source end.

BN boat, T3. 61 slots. BN sources stay in slots 1, 4, 7 and so on to 61 (21 sources). The two slots between sources hold a back-to-back pair, each polished side facing its source. That gives 40 wafer slots. Two monitors go in slots 2 and 60. Fill what is left with dummies at the source end.

T8. 25-slot boats, two at most. One monitor in slot 1, product from slot 2. No baffles and no fill. Gold-back lots use the gold boat only (one boat, 25 slots).

Monitors are the same orientation as the product for oxidation and drive, n-type for BN-DEP, and p-type for POC. In a mixed POC or BN-DEP load use (100).

#### 8. Form DF-12

- Run plan: every run in push order, service runs included. Number runs by date and sequence, for example 0420-01.

- Step times: one line per run, with the chart reading that each set time came from.

- Boat map: one line per group of slots, every slot accounted for.

- Bench schedule: every RCA, deglaze and rinse batch, with the run it feeds or follows.

#### Revision history

| **Rev** | **Date**    | **Change**                                                            | **By**   |
|---------|-------------|-----------------------------------------------------------------------|----------|
| H       | 14 Oct 2024 | T6 LPCVD removed to DI-211                                            | C. Moore |
| J       | 9 Jun 2025  | BN-ACT idle limit 96 h changed to 72 h                                | C. Moore |
| K       | 2 Mar 2026  | Chart references updated to PC-11 Rev F. Slot numbering from load end | C. Moore |

## PC-11\_Process\_Charts\_RevF.pdf

[Open the file](inputs/PC-11_Process_Charts_RevF.pdf) · PDF, 78 KB

```
--- page 1 of 7 ---
10
100
5
6
7
8
9
20
30
40
50
60
70
80 90
200
Wet step time, min
1,000
10,000
500
600
700
800
900
2,000
3,000
4,000
5,000
6,000
7,000
8,000
9,000
Oxide thickness, Å
950 °C
1000 °C
1050 °C
1100 °C
Wet step time, min
950 °C
1000 °C
1050 °C
1100 °C
5
510
760
1,120
1,530
10
720
1,130
1,660
2,210
15
920
1,470
2,110
2,780
20
1,110
1,770
2,520
3,260
25
1,300
2,050
2,890
3,700
30
1,480
2,320
3,220
4,100
40
1,820
2,810
3,830
4,810
50
2,130
3,250
4,380
5,450
60
2,430
3,660
4,880
6,030
70
2,720
4,040
5,340
6,560
80
2,990
4,400
5,770
7,060
90
3,250
4,740
6,180
7,520
100
3,510
5,070
6,570
7,970
110
3,750
5,380
6,930
8,390
120
3,980
5,680
7,290
8,790
130
4,210
5,970
7,630
9,180
140
4,430
6,250
7,950
9,550
150
4,650
6,510
8,270
9,910
160
4,860
6,780
8,570
10,260
180
5,260
7,280
9,160
10,930
200
5,650
7,750
9,710
11,560
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART W-1A   Wet oxidation (OX-W sequence), (100) silicon
Thickness is for the whole sequence: 10 min dry + wet step + 10 min dry, starting from bare silicon.
Read the wet step time directly.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
1 of 7

--- page 2 of 7 ---
10
100
5
6
7
8
9
20
30
40
50
60
70
80 90
200
Wet step time, min
1,000
10,000
600
700
800
900
2,000
3,000
4,000
5,000
6,000
7,000
8,000
9,000
Oxide thickness, Å
950 °C
1000 °C
1050 °C
1100 °C
Wet step time, min
950 °C
1000 °C
1050 °C
1100 °C
5
650
970
1,350
1,740
10
950
1,430
1,950
2,460
15
1,220
1,820
2,450
3,050
20
1,480
2,170
2,880
3,540
25
1,710
2,490
3,260
3,990
30
1,930
2,780
3,610
4,390
40
2,340
3,310
4,240
5,120
50
2,720
3,790
4,800
5,760
60
3,070
4,220
5,310
6,340
70
3,390
4,620
5,780
6,880
80
3,700
5,000
6,220
7,380
90
3,990
5,360
6,630
7,850
100
4,270
5,690
7,030
8,290
110
4,530
6,010
7,400
8,720
120
4,790
6,320
7,760
9,120
130
5,040
6,620
8,100
9,510
140
5,270
6,900
8,430
9,890
150
5,500
7,180
8,740
10,250
160
5,730
7,440
9,050
10,600
180
6,160
7,960
9,640
11,270
200
6,560
8,440
10,200
11,900
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART W-1B   Wet oxidation (OX-W sequence), (111) silicon
Thickness is for the whole sequence: 10 min dry + wet step + 10 min dry, starting from bare silicon.
Read the wet step time directly.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
2 of 7

--- page 3 of 7 ---
10
100
5
6
7
8
9
20
30
40
50
60
70
80 90
200
300
400
Dry O2 step time, min
1,000
300
400
500
600
700
800
900
2,000
Oxide thickness, Å
950 °C
1000 °C
1050 °C
Dry O2 step time, min
950 °C
1000 °C
1050 °C
5
244
258
282
10
257
285
331
15
271
311
379
20
285
338
424
25
298
363
469
30
311
388
511
40
337
438
593
50
363
485
670
60
389
532
744
75
427
599
849
90
464
664
947
105
500
726
1,041
120
535
786
1,130
135
570
845
1,215
150
605
902
1,297
165
639
957
1,376
180
672
1,011
1,452
195
705
1,063
1,526
210
737
1,115
1,597
225
769
1,165
1,667
240
801
1,214
1,734
270
862
1,309
1,865
300
922
1,401
1,989
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART D-1A   Dry oxidation, (100) silicon
Starting from bare silicon. N2 anneal adds no oxide.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
3 of 7

--- page 4 of 7 ---
10
100
5
6
7
8
9
20
30
40
50
60
70
80 90
200
300
400
Dry O2 step time, min
1,000
300
400
500
600
700
800
900
2,000
Oxide thickness, Å
950 °C
1000 °C
1050 °C
Dry O2 step time, min
950 °C
1000 °C
1050 °C
5
251
271
304
10
272
311
372
15
292
348
435
20
312
385
494
25
332
420
550
30
351
455
603
40
389
520
702
50
426
582
794
60
462
641
879
75
514
725
999
90
564
804
1,109
105
613
879
1,213
120
660
951
1,311
135
705
1,020
1,403
150
750
1,086
1,492
165
793
1,149
1,576
180
835
1,210
1,658
195
876
1,270
1,736
210
916
1,328
1,812
225
956
1,384
1,885
240
994
1,438
1,957
270
1,069
1,543
2,093
300
1,141
1,644
2,223
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART D-1B   Dry oxidation, (111) silicon
Starting from bare silicon. N2 anneal adds no oxide.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
4 of 7

--- page 5 of 7 ---
10
20
30
40
50
60
70
Soak time, min
100
30
40
50
60
70
80
90
Sheet resistance, Ω/sq
925 °C
950 °C
975 °C
Soak time, min
925 °C
950 °C
975 °C
10
104.9
72.1
50.8
12
96.7
66.5
46.8
14
90.2
62.0
43.7
16
84.9
58.4
41.1
18
80.5
55.4
39.0
20
76.8
52.8
37.2
22
73.6
50.6
35.6
24
70.8
48.6
34.3
26
68.3
46.9
33.1
28
66.0
45.4
32.0
30
64.0
44.0
31.0
32
62.2
42.7
30.1
34
60.5
41.6
29.3
36
59.0
40.5
28.6
38
57.5
39.6
27.9
40
56.2
38.7
27.2
45
53.3
36.7
25.8
50
50.9
35.0
24.6
60
46.9
32.2
22.7
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART B-1   Boron predep, planar BN sources: sheet resistance
n-type monitor, four-point probe after deglaze. Recovery step not counted in soak time.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
5 of 7

--- page 6 of 7 ---
100
30
40
50
60
70
80
90
200
300
400
Total time at temperature, min
1
0.9
2
3
4
5
6
7
8
Junction depth xj, µm
1050 °C
1100 °C
1150 °C
Total time at temperature, min
1050 °C
1100 °C
1150 °C
30
0.89
1.43
2.31
45
1.05
1.73
2.80
60
1.19
1.97
3.21
75
1.32
2.19
3.58
90
1.43
2.39
3.91
105
1.53
2.57
4.21
120
1.63
2.74
4.48
135
1.72
2.90
4.75
150
1.81
3.05
4.99
165
1.89
3.19
5.23
180
1.97
3.33
5.45
195
2.04
3.46
5.67
210
2.12
3.58
5.87
225
2.19
3.70
6.07
240
2.25
3.82
6.26
255
2.32
3.93
6.45
270
2.38
4.04
6.63
300
2.51
4.25
6.98
330
2.62
4.45
7.31
360
2.73
4.64
7.62
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART B-2   Boron drive: junction depth after BN-DEP at 45 Ω/sq
n-type, 1,000-3,000 Ω·cm. Time at temperature = N2 drive + cap oxidation (dry + wet + dry).
Stabilize and ramps not counted.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
6 of 7

--- page 7 of 7 ---
10
20
30
40
50
60
70
Source step time, min
10
4
5
6
7
8
9
20
30
40
Sheet resistance, Ω/sq
950 °C
1000 °C
1050 °C
Source step time, min
950 °C
1000 °C
1050 °C
10
39.6
18.4
10.5
12
36.1
16.8
9.6
14
33.5
15.5
8.8
16
31.3
14.5
8.3
18
29.5
13.7
7.8
20
28.0
13.0
7.4
22
26.7
12.4
7.1
24
25.6
11.9
6.8
26
24.6
11.4
6.5
28
23.7
11.0
6.3
30
22.9
10.6
6.0
32
22.1
10.3
5.9
34
21.5
10.0
5.7
36
20.9
9.7
5.5
38
20.3
9.4
5.4
40
19.8
9.2
5.2
45
18.7
8.7
4.9
50
17.7
8.2
4.7
60
16.2
7.5
4.3
ROBLEDO DETECTOR CORP.
PC-11 Rev F   9 Feb 2026
CHART P-1   POCl3 deposition: sheet resistance
p-type monitor, four-point probe after deglaze. Bubbler at 20 °C. 10 min drive-out already included.
House data, Las Cruces fab, 100 mm wafers, barometer 655-665 torr. Do not use sea-level handbook curves.
7 of 7
```

## Tube\_Status\_wk17.xlsx

[Open the file](inputs/Tube_Status_wk17.xlsx) · Excel workbook, 8 KB

**Sheet: Tube status**

| Diffusion tube status, week of 20 April 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Issued Fri 17 Apr 2026 10:50, C. Riley, Equipment Maintenance |   |   |   |   |   |   |   |   |
| Tube | Use | Status | Available from | Last product or source use | Last TCA clean | Next TCA clean due | Tube factor F | Notes |
| T1 | Wet oxidation | Up | 2026-04-20 06:00 | 2026-04-16 17:40 | 2026-04-15 | 2026-04-22 | 0.97 | Torch igniter replaced 8 Apr. OK. |
| T2 | Dry oxidation | Up | 2026-04-20 06:00 | 2026-04-16 20:15 | 2026-04-13 | 2026-04-20 | 1.03 | TCA clean falls due Monday. TCA bubbler at 60% level. |
| T3 | Boron predep, BN sources | Up | 2026-04-20 06:00 | 2026-04-16 14:30 |   |   | 1.04 | Not on TCA. BN sources last hot Thu 16 Apr 14:30. |
| T4 | Boron drive, cap oxide | Down for PM | 2026-04-20 14:00 | 2026-04-16 21:10 | 2026-04-15 | 2026-04-22 | 1.02 | Spike thermocouple change and profile, Mon 06:00 to 14:00. Back at 800 °C and ready to push at 14:00. |
| T5 | POCl3 | Up | 2026-04-20 10:00 | 2026-04-15 19:05 |   |   | 0.97 | POCl3 bubbler change Mon 06:00 to 10:00. |
| T6 | LPCVD nitride | Up | 2026-04-20 06:00 | 2026-04-17 09:20 |   |   |   | See DI-211. |
| T7 | Spare | Down |   |   |   |   |   | No liner. Not scheduled. |
| T8 | Sinter, forming gas | Up | 2026-04-20 06:00 | 2026-04-16 16:00 |   |   |   | At 440 °C Monday 06:00. Forming gas cylinder changed 15 Apr. |

**Sheet: Monitor log**

| Last three monitors per tube |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tube | Recipe | Run date | Measure | Chart result | Measured result | Measured ÷ chart |
| T1 | OX-W 1050 | 2026-04-09 | Oxide, Å | 6730 | 6520 | 0.969 |
| T1 | OX-W 1050 | 2026-04-14 | Oxide, Å | 8150 | 7930 | 0.973 |
| T1 | OX-W 1050 | 2026-04-16 | Oxide, Å | 6600 | 6390 | 0.968 |
| T2 | OX-D 1000 | 2026-04-13 | Oxide, Å | 1205 | 1240 | 1.029 |
| T2 | OX-D 1000 | 2026-04-15 | Oxide, Å | 1010 | 1044 | 1.034 |
| T2 | OX-D 1000 | 2026-04-16 | Oxide, Å | 398 | 408 | 1.025 |
| T3 | BN-DEP 950 | 2026-04-09 | Rs, Ω/sq | 43.3 | 44.9 | 1.037 |
| T3 | BN-DEP 950 | 2026-04-14 | Rs, Ω/sq | 43.5 | 45.4 | 1.044 |
| T3 | BN-DEP 950 | 2026-04-16 | Rs, Ω/sq | 43 | 44.8 | 1.042 |
| T4 | DRV-C 1100 | 2026-04-10 | Oxide, Å | 2950 | 3010 | 1.02 |
| T4 | DRV-C 1100 | 2026-04-14 | Oxide, Å | 2940 | 3000 | 1.02 |
| T4 | DRV-C 1100 | 2026-04-16 | Oxide, Å | 4890 | 4990 | 1.02 |
| T5 | POC 1000 | 2026-04-09 | Rs, Ω/sq | 12.4 | 12 | 0.968 |
| T5 | POC 1000 | 2026-04-13 | Rs, Ω/sq | 12.3 | 11.9 | 0.967 |
| T5 | POC 1000 | 2026-04-15 | Rs, Ω/sq | 12.4 | 12.1 | 0.976 |

## Work\_Orders\_DIFF\_wk17.pdf

[Open the file](inputs/Work_Orders_DIFF_wk17.pdf) · PDF, 78 KB

```
--- page 1 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1109
Work order
26-1109
Lot
2606-03
Priority
3 - Normal
Part
RD-100S
Customer
Stock
Ship date
24 Apr 2026
Description
Si photodiode, 100 mm² active
Wafers
31 (of 32 started)
Missing scribe
nos.
22
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
Mon 20 Apr 13:00 (at op 110)
Need-by, in cassette
Mon 20 Apr 18:00
Operation
Recipe
Temp.
Target
Starting surface
Op 120
SIN-AL
440 °C
30 min, fixed
Al front / Al back
NOTES
To probe Tue day shift.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
3 Feb
MB
32 in, 31 out; #22 chipped
020
Field oxidation, wet
DIFF
6 Feb
JH
6,460 Å
030
Photo 1 - P+ window
PHOTO
12 Feb
KH
CD OK
040
Oxide etch, resist strip
WET
13 Feb
HH
Windows clear
050
Boron predep
DIFF
19 Feb
JH
44.1 Ω/sq
055
BSG deglaze
WET
19 Feb
HH
Dewet
060
Boron drive with cap oxide
DIFF
20 Feb
JH
2.4 µm; 2,960 Å
070
Photo 2 - contact
PHOTO
3 Mar
KH
CD OK
080
Back oxide strip
WET
5 Mar
HH
Back clear
090
POCl3 back N+
DIFF
10 Mar
JH
11.7 Ω/sq
095
PSG deglaze
WET
10 Mar
HH
Dewet
100
Metal, front and back
METAL
9 Apr
IH
Al 1.0 µm / Al 1.0 µm
110
Photo 3 - metal, etch
PHOTO
In process
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 1 of 12

--- page 2 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1116
Work order
26-1116
Lot
2607-02
Priority
3 - Normal
Part
RD-50Q/G
Customer
C-0417
Ship date
27 Apr 2026
Description
Quadrant detector, gold back
Wafers
18 (of 18 started)
Missing scribe
nos.
none
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF metal rack
Need-by, in cassette
Mon 20 Apr 20:00
Operation
Recipe
Temp.
Target
Starting surface
Op 120
SIN-AU
400 °C
20 min, fixed
Al front / Cr-Au back
NOTES
Gold-back lot. Yellow cassette, gold boat.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
10 Feb
MB
18 in, 18 out
020
Field oxidation, wet
DIFF
12 Feb
JH
6,520 Å
030
Photo 1 - P+ window
PHOTO
18 Feb
KH
CD OK
040
Oxide etch, resist strip
WET
19 Feb
HH
Windows clear
050
Boron predep
DIFF
24 Feb
JH
46.0 Ω/sq
055
BSG deglaze
WET
24 Feb
HH
Dewet
060
Boron drive with cap oxide
DIFF
25 Feb
JH
2.5 µm; 3,040 Å
070
Photo 2 - contact
PHOTO
9 Mar
KH
CD OK
080
Back oxide strip
WET
11 Mar
HH
Back clear
090
POCl3 back N+
DIFF
16 Mar
JH
12.3 Ω/sq
095
PSG deglaze
WET
16 Mar
HH
Dewet
100
Metal, front and back
METAL
10 Apr
IH
Al 1.0 µm / Cr-Au 0.5 µm
110
Photo 3 - metal, etch
PHOTO
16 Apr
KH
Etch OK
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 2 of 12

--- page 3 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1131
Work order
26-1131
Lot
2609-04
Priority
3 - Normal
Part
RD-100L
Customer
C-0388
Ship date
1 May 2026
Description
Si photodiode, low-noise, 100 mm²
Wafers
19 (of 20 started)
Missing scribe
nos.
14
Substrate
100 mm, n-type (P), (111), SSP
Resistivity
4,000-8,000 Ω·cm
Thickness
400 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Tue 21 Apr 16:00
Operation
Recipe
Temp.
Target
Starting surface
Op 090
POC
1000 °C
Rs 12 ± 1.5 Ω/sq, back
Back bare; cap oxide on front
Op 095
PSG deglaze
-
Back dewets
-
NOTES
Need-by is for op 095 complete.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
26 Feb
MB
20 in, 20 out
020
Field oxidation, wet
DIFF
4 Mar
JH
7,950 Å
030
Photo 1 - P+ window
PHOTO
11 Mar
KH
CD OK
040
Oxide etch, resist strip
WET
12 Mar
HH
Windows clear
050
Boron predep
DIFF
17 Mar
JH
45.8 Ω/sq
055
BSG deglaze
WET
17 Mar
HH
Dewet
060
Boron drive with cap oxide
DIFF
19 Mar
JH
2.6 µm; 3,090 Å
070
Photo 2 - contact
PHOTO
2 Apr
KH
#14 broken at coater, 19 out
080
Back oxide strip
WET
16 Apr
HH
Back clear
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 3 of 12

--- page 4 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1136
Work order
26-1136
Lot
2610-02
Priority
3 - Normal
Part
RD-100S
Customer
Stock
Ship date
6 May 2026
Description
Si photodiode, 100 mm² active
Wafers
21 (of 22 started)
Missing scribe
nos.
3
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
Tue 21 Apr 08:00 (at op 080)
Need-by, in cassette
Tue 21 Apr 18:00
Operation
Recipe
Temp.
Target
Starting surface
Op 090
POC
1000 °C
Rs 12 ± 1.5 Ω/sq, back
Back bare; cap oxide on front
Op 095
PSG deglaze
-
Back dewets
-
NOTES
Need-by is for op 095 complete.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
4 Mar
MB
22 in, 21 out; #3 chipped
020
Field oxidation, wet
DIFF
9 Mar
JH
6,530 Å
030
Photo 1 - P+ window
PHOTO
16 Mar
KH
CD OK
040
Oxide etch, resist strip
WET
17 Mar
HH
Windows clear
050
Boron predep
DIFF
23 Mar
JH
45.2 Ω/sq
055
BSG deglaze
WET
23 Mar
HH
Dewet
060
Boron drive with cap oxide
DIFF
24 Mar
JH
2.5 µm; 3,010 Å
070
Photo 2 - contact
PHOTO
15 Apr
KH
CD OK
080
Back oxide strip
WET
In process
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 4 of 12

--- page 5 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1144
Work order
26-1144
Lot
2611-01
Priority
3 - Normal
Part
RD-60R
Customer
C-0409
Ship date
4 May 2026
Description
Guard-ring photodiode, 60 mm²
Wafers
36 (of 38 started)
Missing scribe
nos.
2, 30
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
Mon 20 Apr 13:00 (at op 060)
Need-by, in cassette
Tue 21 Apr 08:00
Operation
Recipe
Temp.
Target
Starting surface
Op 070
OX-D
1000 °C
Oxide 1,200 Å ± 4%, total
Pad oxide 392 Å, keep
NOTES
Target is total oxide, pad included. Three (100) pilots P1-P3 with the same pad oxide travel with the lot; use them as the monitors.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
11 Mar
MB
38 in, 36 out; #2, #30 chipped
020
Field oxidation, wet
DIFF
17 Mar
JH
6,550 Å
030
Photo 1 - active area
PHOTO
24 Mar
KH
CD OK
040
Oxide etch, resist strip
WET
26 Mar
HH
Active clear
045
Pad oxide, dry
DIFF
31 Mar
JH
392 Å avg, 5 pt, range 8 Å
050
Boron implant (outside service)
OSV
14 Apr
OSV
B 5E14 @ 40 keV, cert on file
060
Implant resist strip
WET
In process
070
AR oxide, dry
DIFF
080
Photo 2 - contact
PHOTO
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 5 of 12

--- page 6 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1148
Work order
26-1148
Lot
2611-04
Priority
3 - Normal
Part
RD-200UV
Customer
C-0388
Ship date
8 May 2026
Description
UV-enhanced photodiode, 200 mm²
Wafers
44 (of 46 started)
Missing scribe
nos.
8, 29
Substrate
100 mm, n-type (P), (111), SSP
Resistivity
4,000-8,000 Ω·cm
Thickness
400 ± 15 µm
THIS RELEASE
At diffusion
Tue 21 Apr 07:00 (at op 065)
Need-by, in cassette
Tue 21 Apr 17:00
Operation
Recipe
Temp.
Target
Starting surface
Op 070
OX-D
1000 °C
Oxide 1,100 Å ± 4%
Bare in active area
NOTES
FZ material. Teflon tweezers only.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
12 Mar
MB
46 in, 45 out; #8 chipped
020
Field oxidation, wet
DIFF
18 Mar
JH
8,060 Å
030
Photo 1 - active area
PHOTO
25 Mar
KH
CD OK
040
Oxide etch, resist strip
WET
27 Mar
HH
Active clear
045
Pad oxide, dry
DIFF
1 Apr
JH
398 Å
050
Boron implant (outside service)
OSV
14 Apr
OSV
#29 broken in transit, 44 back
060
Implant resist strip
WET
16 Apr
HH
Clean under scope
065
Pad oxide strip
WET
In process
070
AR oxide, dry
DIFF
080
Photo 2 - contact
PHOTO
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 6 of 12

--- page 7 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1152
Work order
26-1152
Lot
2612-02
Priority
3 - Normal
Part
RD-100S
Customer
C-0402
Ship date
8 May 2026
Description
Si photodiode, 100 mm² active
Wafers
24 (of 25 started)
Missing scribe
nos.
9
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Tue 21 Apr 08:00
Operation
Recipe
Temp.
Target
Starting surface
Op 050
BN-DEP
950 °C
Rs 45 ± 4 Ω/sq
Bare in windows
Op 055
BSG deglaze
-
Dewet in windows
-
Op 060
DRV-C
1100 °C
xj 2.5 ± 0.25 µm; cap oxide 3,000 Å ± 10%
Bare in windows
NOTES
Release covers ops 050, 055 and 060. Need-by is for op 060 complete.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
18 Mar
MB
25 in, 24 out; #9 chipped
020
Field oxidation, wet
DIFF
25 Mar
JH
6,480 Å
030
Photo 1 - P+ window
PHOTO
6 Apr
KH
CD OK
040
Oxide etch, resist strip
WET
16 Apr
HH
Windows clear
050
Boron predep
DIFF
055
BSG deglaze
WET
060
Boron drive with cap oxide
DIFF
070
Photo 2 - contact
PHOTO
080
Back oxide strip
WET
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 7 of 12

--- page 8 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1158
Work order
26-1158
Lot
2612-05
Priority
3 - Normal
Part
RD-36D
Customer
C-0421
Ship date
12 May 2026
Description
Deep-junction photodiode, 36 mm²
Wafers
12 (of 12 started)
Missing scribe
nos.
none
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Tue 21 Apr 17:00
Operation
Recipe
Temp.
Target
Starting surface
Op 050
BN-DEP
950 °C
Rs 45 ± 4 Ω/sq
Bare in windows
Op 055
BSG deglaze
-
Dewet in windows
-
Op 060
DRV-C
1100 °C
xj 3.5 ± 0.3 µm; cap oxide 5,000 Å ± 10%
Bare in windows
NOTES
Release covers ops 050, 055 and 060. Need-by is for op 060 complete.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
19 Mar
MB
12 in, 12 out
020
Field oxidation, wet
DIFF
25 Mar
JH
6,510 Å
030
Photo 1 - P+ window
PHOTO
7 Apr
KH
CD OK
040
Oxide etch, resist strip
WET
16 Apr
HH
Windows clear
050
Boron predep
DIFF
055
BSG deglaze
WET
060
Boron drive with cap oxide
DIFF
070
Photo 2 - contact
PHOTO
080
Back oxide strip
WET
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 8 of 12

--- page 9 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1179
Work order
26-1179
Lot
2615-06
Priority
3 - Normal
Part
RD-200UV
Customer
C-0388
Ship date
5 Jun 2026
Description
UV-enhanced photodiode, 200 mm²
Wafers
25 (of 25 started)
Missing scribe
nos.
none
Substrate
100 mm, n-type (P), (111), SSP
Resistivity
4,000-8,000 Ω·cm
Thickness
400 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Mon 20 Apr 20:00
Operation
Recipe
Temp.
Target
Starting surface
Op 020
OX-W
1050 °C
Oxide 8,000 Å ± 5%
Bare silicon
NOTES
FZ material. Teflon tweezers only.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
15 Apr
MB
25 in, 25 out
020
Field oxidation, wet
DIFF
030
Photo 1 - active area
PHOTO
040
Oxide etch, resist strip
WET
045
Pad oxide, dry
DIFF
050
Boron implant (outside service)
OSV
060
Implant resist strip
WET
065
Pad oxide strip
WET
070
AR oxide, dry
DIFF
080
Photo 2 - contact
PHOTO
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 9 of 12

--- page 10 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1183
Work order
26-1183
Lot
2616-01
Priority
3 - Normal
Part
RD-100S
Customer
Stock
Ship date
22 May 2026
Description
Si photodiode, 100 mm² active
Wafers
48 (of 50 started)
Missing scribe
nos.
11, 37
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Mon 20 Apr 16:00
Operation
Recipe
Temp.
Target
Starting surface
Op 020
OX-W
1050 °C
Oxide 6,500 Å ± 5%
Bare silicon
NOTES
After op 020 to Photo 1 (K. Harris), coater booked Mon swing.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
16 Apr
MB
50 in, 48 out; #11, #37 edge chips
020
Field oxidation, wet
DIFF
030
Photo 1 - P+ window
PHOTO
040
Oxide etch, resist strip
WET
050
Boron predep
DIFF
055
BSG deglaze
WET
060
Boron drive with cap oxide
DIFF
070
Photo 2 - contact
PHOTO
080
Back oxide strip
WET
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 10 of 12

--- page 11 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1187
Work order
26-1187
Lot
2616-03
Priority
3 - Normal
Part
RD-50Q
Customer
C-0417
Ship date
29 May 2026
Description
Quadrant detector, 50 mm²
Wafers
22 (of 24 started)
Missing scribe
nos.
5, 18
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Mon 20 Apr 16:00
Operation
Recipe
Temp.
Target
Starting surface
Op 020
OX-W
1050 °C
Oxide 6,500 Å ± 5%
Bare silicon
NOTES
After op 020 to Photo 1.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
16 Apr
MB
24 in, 22 out; #5, #18 scratched
020
Field oxidation, wet
DIFF
030
Photo 1 - P+ window
PHOTO
040
Oxide etch, resist strip
WET
050
Boron predep
DIFF
055
BSG deglaze
WET
060
Boron drive with cap oxide
DIFF
070
Photo 2 - contact
PHOTO
080
Back oxide strip
WET
090
POCl3 back N+
DIFF
095
PSG deglaze
WET
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 11 of 12

--- page 12 of 12 ---
ROBLEDO DETECTOR CORP.
Las Cruces, NM  |  Wafer Fab  |  Lot traveler / work order
WO26-1194
Work order
26-1194
Lot
2614-E2
Priority
1 - Hot
Part
RD-60X
Customer
Eng. (H. Abernathy)
Ship date
30 Apr 2026
Description
Guard-ring photodiode, eng. split
Wafers
12 (of 12 started)
Missing scribe
nos.
none
Substrate
100 mm, n-type (P), (100), SSP
Resistivity
1,000-3,000 Ω·cm
Thickness
380 ± 15 µm
THIS RELEASE
At diffusion
In DIFF rack
Need-by, in cassette
Mon 20 Apr 16:00
Operation
Recipe
Temp.
Target
Starting surface
Op 070
OX-D
1000 °C
Oxide 1,000 Å ± 4%
Bare in active area
NOTES
Hot lot. Goes ahead of other OX-D work.
ROUTING
Op
Operation
Area
Date
By
Result / count
010
Scribe / incoming inspect
INSP
30 Mar
MB
12 in, 12 out
020
Field oxidation, wet
DIFF
31 Mar
JH
6,490 Å
030
Photo 1 - active area
PHOTO
2 Apr
KH
CD OK
040
Oxide etch, resist strip
WET
3 Apr
HH
Active clear
045
Pad oxide, dry
DIFF
6 Apr
JH
405 Å
050
Boron implant (outside service)
OSV
14 Apr
OSV
B 3E14 @ 30 keV, cert on file
060
Implant resist strip
WET
15 Apr
HH
Clean under scope
065
Pad oxide strip
WET
17 Apr
HH
Active dewets
070
AR oxide, dry
DIFF
080
Photo 2 - contact
PHOTO
100
Metal, front and back
METAL
110
Photo 3 - metal, etch
PHOTO
120
Sinter, forming gas
DIFF
130
Wafer probe
TEST
Printed 17 Apr 2026 11:40  L. Day, Production Planning
Page 12 of 12
```
