# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EP-417\_RevD\_Production\_Cost\_Comparison.pdf

[Open the file](inputs/EP-417_RevD_Production_Cost_Comparison.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Falling Creek Power Products, Inc.   Engineering Procedure
EP-417 Rev D
Controlled document. Printed copies are for reference.
Page 1
Production Cost Comparison of Alternative Designs
EP-417 Rev D    Effective 2025-06-02    Owner: Ingrid Kelly, Manufacturing Engineering
1. Purpose and scope
1.1
This procedure covers studies that compare the production cost of two designs of the same product
from lot records. It applies where both designs have been built on production equipment.
1.2
Production cost here means material, direct labor, cure energy, scrap and disposal. Tooling, fixed
overhead, freight and warranty are outside it.
2. Data
2.1
The lot is the unit of observation. Each lot gives one cost per good unit and counts equally, whatever
its size.
2.2
Leave out first articles and engineering trials. Keep every other closed lot, including lots with bad
yield or equipment trouble. List what was left out and why.
2.3
Units started are the quantity into the first operation. Good units are the quantity out of final test (op
50). Scrapped units are charged with full material.
2.4
Use the current Cost Accounting rates and standard costs for all lots.
3. Cost elements
Element
What goes in it
Fixed material
BOM lines marked FIXED, per unit started.
Bulk material
Compound or coating dispensed into product (trans. type DISP), actual quantity at
standard price. Do not also take the BULK line from the BOM.
Setup
Setup labor at all operations, plus material purged (trans. type PURGE) and its disposal.
Incurred once per lot.
Run labor
Run minutes at all operations except rework, at the rate for each work center.
Rework
Op 60 labor plus rework parts (trans. type RWK).
Cure energy
Metered kWh for the lot at the blended rate.
Scrap
The added cost per good unit caused by units lost, plus disposal or credit on scrapped
units. See 4.3.
4. Cost per good unit at the standard lot
4.1
Setup depends on lot size, and pilot lots are usually small. Compare designs at the standard
production lot, N, by spreading each lot's setup cost over N units in place of the number it actually
started.
4.2
For a lot with n units started, g good and x scrapped:
C = ( S / N + V / n + x · d / n ) × n / g
where S is the setup cost of the lot, V is the sum of fixed material, bulk material, run labor, rework
and cure energy for the lot, and d is the disposal cost (or credit) per scrapped unit.

--- page 2 of 2 ---
Falling Creek Power Products, Inc.   Engineering Procedure
EP-417 Rev D
Controlled document. Printed copies are for reference.
Page 2
4.3
Report fixed material, bulk material, setup, run labor, rework and energy per unit started. Scrap is
then C less the sum of those six, so the seven elements add to C.
5. Statistics
5.1
Plot cost per good unit in build order for each design before doing anything else. Pilot lots often show
a run-in.
5.2
Report number of lots, mean, standard deviation, minimum, median and maximum for each design.
5.3
Compare means with a two-sample t procedure that does not assume equal variances. State the
difference as new design minus current design, with the two-sided 95% confidence interval and the
p-value.
5.4
Check the shape of both samples. If either is clearly not normal, confirm the result with a rank test
and report both.
5.5
Give the mean difference and 95% confidence interval for each cost element as well as for the total.
5.6
Repeat the total comparison without any single lot that stands apart from the rest of its design, and
say whether the conclusion changes.
6. Cost gate
6.1
Where a design review sets a cost gate in dollars per unit, the new design meets it when the upper
end of the 95% confidence interval on the difference is at or below the gate.
7. Records
7.1
The study is filed as a report and a workbook. The report states the result against the gate first, then
the data used, the comparison, the cost elements, the checks and any limits on the result. It includes
the build-order plot. It normally runs two to four pages.
7.2
The workbook shows the cost of every lot by element, with rates and prices held in one place and
calculations left as live formulas, so that Cost Accounting can trace any lot.
Revision history
Rev
Date
Change
By
B
2021-03-15
Added standard lot adjustment (section 4)
I. Kelly
C
2023-09-11
Disposal moved into scrap. Energy from meters in place of
nameplate
I. Kelly
D
2025-06-02
Added cost gate rule (section 6) and element intervals (5.5)
I. Kelly
```

## L3\_Cure\_Energy\_Log.xlsx

[Open the file](inputs/L3_Cure_Energy_Log.xlsx) · Excel workbook, 10 KB

**Sheet: OV-3 oven**

| Line 3 cure energy log, OBC-2425 lots |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Equipment: OV-3 batch oven, 480 V 3-ph, 40 units per load, 4 h at 65 °C |   |   |   |   |   |   |   |
| Meter: PM-3307, CTs 200:5. Register reads secondary kWh. Multiply by 40. |   |   |   |   |   |   |   |
| Readings taken at start and end of each lot. The oven runs other products between these lots. |   |   |   |   |   |   |   |
| Date | Lot | Qty in | Loads | Start reading | End reading | By | Remarks |
| 2025-09-08 | 25-4141 | 120 | 3 | 3171.79 | 3175.6 | TJ |   |
| 2025-09-11 | 25-4157 | 80 | 2 | 3200.26 | 3202.68 | RC |   |
| 2025-09-23 | 25-4167 | 120 | 3 | 3231.66 | 3235.51 | TJ |   |
| 2025-09-26 | 25-4174 | 160 | 4 | 3242.99 | 3247.81 | RC |   |
| 2025-09-30 | 25-4190 | 80 | 2 | 3253.9 | 3256.44 | TJ |   |
| 2025-10-09 | 25-4210 | 160 | 4 | 3287.51 | 3292.6 | TJ |   |
| 2025-10-14 | 25-4231 | 80 | 2 | 3305.38 | 3307.82 | TJ |   |
| 2025-10-24 | 25-4251 | 120 | 3 | 3327.75 | 3331.47 | TJ |   |
| 2025-10-28 | 25-4260 | 40 | 1 | 3345.03 | 3346.32 | DM |   |
| 2025-11-06 | 25-4267 | 160 | 4 | 3363.66 | 3368.75 | RC |   |
| 2025-11-13 | 25-4284 | 120 | 3 | 3398.22 | 3401.93 | TJ |   |
| 2025-11-20 | 25-4320 | 120 | 3 | 3433.13 | 3437 | DM |   |
| 2025-12-01 | 25-4343 | 120 | 3 | 3444.67 | 3448.74 | RC |   |
| 2025-12-05 | 25-4361 | 120 | 3 | 3454.89 | 3458.88 | DM |   |
| 2025-12-11 | 25-4380 | 120 | 3 | 3464.9 | 3468.93 | RC |   |
| 2025-12-16 | 25-4401 | 40 | 1 | 3498.69 | 3499.98 | TJ | trial |
| 2026-01-05 | 25-4436 | 160 | 4 | 3507.01 | 3512.04 | DM |   |
| 2026-01-08 | 26-4464 | 120 | 3 | 3539.67 | 3543.6 | RC |   |
| 2026-01-15 | 26-4483 | 160 | 4 | 3569.72 | 3575.03 | DM |   |
| 2026-01-22 | 26-4520 | 160 | 4 | 3612.3 | 3620.69 | DM | OT trip, loads 3-4 recured |
| 2026-01-27 | 26-4555 | 80 | 2 | 3657.32 | 3659.77 | DM |   |
| 2026-02-05 | 26-4588 | 120 | 3 | 3697.69 | 3701.54 | DM |   |
| 2026-02-12 | 26-4625 | 120 | 3 | 3732.35 | 3736.38 | DM |   |
| 2026-02-19 | 26-4649 | 120 | 3 | 3766.2 | 3770.24 | DM |   |
| 2026-02-26 | 26-4686 | 120 | 3 | 3803.7 | 3807.56 | DM |   |
| 2026-03-03 | 26-4708 | 40 | 1 | 3821.71 | 3822.98 | RC |   |

**Sheet: UV-1 conveyor**

| Line 3 cure energy log, OBC-2425 lots |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Equipment: UV-1 LED cure conveyor, 480 V 3-ph |   |   |   |   |   |   |
| Meter: PM-3312, direct connected. Register reads kWh. Multiplier 1. |   |   |   |   |   |   |
| Readings taken at start and end of each lot, warm-up included. |   |   |   |   |   |   |
| Date | Lot | Qty in | Start reading | End reading | By | Remarks |
| 2025-11-05 | 25-4276 | 20 | 843.4 | 848.5 | RC | first article |
| 2025-11-13 | 25-4305 | 40 | 880.5 | 886.7 | RC |   |
| 2025-11-21 | 25-4336 | 40 | 909.6 | 915.6 | RC |   |
| 2025-12-02 | 25-4352 | 80 | 927.9 | 936.3 | KW |   |
| 2025-12-10 | 25-4389 | 40 | 966.6 | 972.6 | RC |   |
| 2025-12-17 | 25-4419 | 80 | 992.6 | 1000.8 | RC |   |
| 2025-12-23 | 25-4447 | 80 | 1027.1 | 1035.4 | RC |   |
| 2026-01-07 | 26-4474 | 80 | 1052 | 1060.5 | KW |   |
| 2026-01-16 | 26-4503 | 120 | 1083.8 | 1094 | KW |   |
| 2026-01-22 | 26-4539 | 80 | 1110.5 | 1119 | RC |   |
| 2026-02-02 | 26-4574 | 120 | 1134 | 1145.2 | KW |   |
| 2026-02-05 | 26-4605 | 80 | 1164.1 | 1172.6 | RC |   |
| 2026-02-13 | 26-4641 | 120 | 1179.6 | 1190.5 | RC |   |
| 2026-02-23 | 26-4669 | 120 | 1218 | 1228.8 | RC |   |
| 2026-02-25 | 26-4701 | 80 | 1248 | 1256.2 | RC |   |

## MES\_LotOps\_OBC-2425\_2026-03-13.csv

[Open the file](inputs/MES_LotOps_OBC-2425_2026-03-13.csv) · CSV table, 20 KB

| LOT | PART\_NO | REV | OP | OP\_DESC | WORK\_CTR | START\_DT | SETUP\_MIN | RUN\_MIN | QTY\_IN | QTY\_OUT | QTY\_SCRAP | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25-4141 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-09-03 | 17 | 1514 | 120 | 120 | 0 |   |
| 25-4141 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-09-04 | 9 | 321 | 120 | 120 | 0 |   |
| 25-4141 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-09-05 | 56 | 711 | 120 | 120 | 0 |   |
| 25-4141 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-09-08 | 5 | 332 | 120 | 120 | 0 |   |
| 25-4141 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-09-09 | 10 | 543 | 120 | 119 | 1 |   |
| 25-4141 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-09-09 | 0 | 53 | 3 | 3 | 0 |   |
| 25-4157 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-09-10 | 15 | 994 | 80 | 80 | 0 |   |
| 25-4157 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-09-10 | 11 | 210 | 80 | 80 | 0 |   |
| 25-4157 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-09-11 | 60 | 459 | 80 | 80 | 0 |   |
| 25-4157 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-09-11 | 9 | 189 | 80 | 80 | 0 |   |
| 25-4157 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-09-12 | 13 | 359 | 80 | 79 | 1 |   |
| 25-4157 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-09-12 | 0 | 34 | 2 | 2 | 0 |   |
| 25-4167 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-09-18 | 15 | 1650 | 120 | 120 | 0 |   |
| 25-4167 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-09-19 | 10 | 312 | 120 | 120 | 0 |   |
| 25-4167 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-09-22 | 49 | 724 | 120 | 120 | 0 |   |
| 25-4167 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-09-23 | 6 | 351 | 120 | 120 | 0 |   |
| 25-4167 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-09-24 | 11 | 582 | 120 | 116 | 4 |   |
| 25-4167 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-09-24 | 0 | 56 | 3 | 3 | 0 |   |
| 25-4174 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-09-23 | 18 | 2249 | 160 | 160 | 0 |   |
| 25-4174 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-09-24 | 10 | 412 | 160 | 160 | 0 |   |
| 25-4174 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-09-25 | 53 | 1022 | 160 | 160 | 0 |   |
| 25-4174 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-09-26 | 5 | 449 | 160 | 160 | 0 |   |
| 25-4174 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-09-29 | 11 | 809 | 160 | 158 | 2 |   |
| 25-4174 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-09-29 | 0 | 53 | 3 | 3 | 0 |   |
| 25-4190 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-09-29 | 16 | 1079 | 80 | 80 | 0 |   |
| 25-4190 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-09-29 | 10 | 263 | 80 | 80 | 0 |   |
| 25-4190 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-09-30 | 49 | 564 | 80 | 80 | 0 |   |
| 25-4190 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-09-30 | 6 | 207 | 80 | 80 | 0 |   |
| 25-4190 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-10-01 | 13 | 406 | 80 | 78 | 2 |   |
| 25-4210 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-10-06 | 13 | 2328 | 160 | 160 | 0 |   |
| 25-4210 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-10-07 | 9 | 510 | 160 | 160 | 0 |   |
| 25-4210 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-10-08 | 55 | 1119 | 160 | 160 | 0 |   |
| 25-4210 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-10-09 | 6 | 414 | 160 | 160 | 0 |   |
| 25-4210 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-10-10 | 12 | 840 | 160 | 153 | 7 |   |
| 25-4210 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-10-10 | 0 | 61 | 4 | 4 | 0 |   |
| 25-4231 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-10-13 | 16 | 1149 | 80 | 80 | 0 |   |
| 25-4231 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-10-13 | 12 | 234 | 80 | 80 | 0 |   |
| 25-4231 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-10-14 | 40 | 560 | 80 | 80 | 0 |   |
| 25-4231 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-10-14 | 8 | 206 | 80 | 80 | 0 |   |
| 25-4231 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-10-15 | 11 | 388 | 80 | 78 | 2 |   |
| 25-4231 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-10-15 | 0 | 14 | 1 | 1 | 0 |   |
| 25-4251 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-10-21 | 16 | 1590 | 120 | 120 | 0 |   |
| 25-4251 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-10-22 | 10 | 339 | 120 | 120 | 0 |   |
| 25-4251 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-10-23 | 48 | 776 | 120 | 120 | 0 |   |
| 25-4251 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-10-24 | 6 | 312 | 120 | 120 | 0 |   |
| 25-4251 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-10-27 | 11 | 560 | 120 | 118 | 2 |   |
| 25-4251 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-10-27 | 0 | 48 | 3 | 3 | 0 |   |
| 25-4260 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-10-27 | 16 | 542 | 40 | 40 | 0 |   |
| 25-4260 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-10-27 | 9 | 116 | 40 | 40 | 0 |   |
| 25-4260 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-10-28 | 54 | 245 | 40 | 40 | 0 |   |
| 25-4260 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-10-28 | 6 | 107 | 40 | 40 | 0 |   |
| 25-4260 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-10-29 | 13 | 204 | 40 | 40 | 0 |   |
| 25-4260 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-10-29 | 0 | 31 | 2 | 2 | 0 |   |
| 25-4267 | 41-2425-06 | F | 20 | FINAL ASSY | L3-ASSY | 2025-11-03 | 15 | 2358 | 160 | 160 | 0 |   |
| 25-4267 | 41-2425-06 | F | 25 | FUNC TEST PRE-POT | L3-TEST | 2025-11-04 | 11 | 407 | 160 | 160 | 0 |   |
| 25-4267 | 41-2425-06 | F | 30 | POT, 2-PART PU | L3-ENCAP | 2025-11-05 | 47 | 1023 | 160 | 160 | 0 |   |
| 25-4267 | 41-2425-06 | F | 40 | OVEN CURE / LOAD-UNLOAD | L3-ENCAP | 2025-11-06 | 6 | 416 | 160 | 160 | 0 |   |
| 25-4267 | 41-2425-06 | F | 50 | FINAL TEST + HIPOT | L3-TEST | 2025-11-07 | 11 | 772 | 160 | 148 | 12 | soft pot - ratio |
| 25-4267 | 41-2425-06 | F | 60 | REWORK | L3-RWK | 2025-11-07 | 0 | 38 | 2 | 2 | 0 |   |

… (200 more rows in the original file)

## MES\_MatlTrans\_OBC-2425\_2026-03-13.csv

[Open the file](inputs/MES_MatlTrans_OBC-2425_2026-03-13.csv) · CSV table, 9 KB

| LOT | PART\_NO | TRANS\_DT | TRANS\_TYPE | ITEM | ITEM\_DESC | QTY | UOM | AMT\_USD |
|---|---|---|---|---|---|---|---|---|
| 25-4141 | 41-2425-06 | 2025-09-05 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 3.6 | KG |   |
| 25-4141 | 41-2425-06 | 2025-09-05 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 136.2 | KG |   |
| 25-4141 | 41-2425-06 | 2025-09-09 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 23.73 |
| 25-4157 | 41-2425-06 | 2025-09-11 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.5 | KG |   |
| 25-4157 | 41-2425-06 | 2025-09-11 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 95.1 | KG |   |
| 25-4157 | 41-2425-06 | 2025-09-12 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 8.75 |
| 25-4167 | 41-2425-06 | 2025-09-22 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.5 | KG |   |
| 25-4167 | 41-2425-06 | 2025-09-22 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 140.7 | KG |   |
| 25-4167 | 41-2425-06 | 2025-09-24 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 19.19 |
| 25-4174 | 41-2425-06 | 2025-09-25 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.5 | KG |   |
| 25-4174 | 41-2425-06 | 2025-09-25 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 187.0 | KG |   |
| 25-4174 | 41-2425-06 | 2025-09-29 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 13.98 |
| 25-4190 | 41-2425-06 | 2025-09-30 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.3 | KG |   |
| 25-4190 | 41-2425-06 | 2025-09-30 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 91.4 | KG |   |
| 25-4210 | 41-2425-06 | 2025-10-08 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 3.8 | KG |   |
| 25-4210 | 41-2425-06 | 2025-10-08 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 179.2 | KG |   |
| 25-4210 | 41-2425-06 | 2025-10-10 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 16.14 |
| 25-4231 | 41-2425-06 | 2025-10-14 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.3 | KG |   |
| 25-4231 | 41-2425-06 | 2025-10-14 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 91.3 | KG |   |
| 25-4231 | 41-2425-06 | 2025-10-15 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 7.47 |
| 25-4251 | 41-2425-06 | 2025-10-23 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.2 | KG |   |
| 25-4251 | 41-2425-06 | 2025-10-23 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 141.5 | KG |   |
| 25-4251 | 41-2425-06 | 2025-10-27 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 8.78 |
| 25-4260 | 41-2425-06 | 2025-10-28 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.3 | KG |   |
| 25-4260 | 41-2425-06 | 2025-10-28 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 46.3 | KG |   |
| 25-4260 | 41-2425-06 | 2025-10-29 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 9.03 |
| 25-4267 | 41-2425-06 | 2025-11-05 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.2 | KG |   |
| 25-4267 | 41-2425-06 | 2025-11-05 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 182.3 | KG |   |
| 25-4267 | 41-2425-06 | 2025-11-07 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 10.64 |
| 25-4276 | 41-2425-10 | 2025-11-05 | PURGE | 71-0518 | COATING, UV ACRYLATE, CLEAR | 60 | ML |   |
| 25-4276 | 41-2425-10 | 2025-11-05 | DISP | 71-0518 | COATING, UV ACRYLATE, CLEAR | 185 | ML |   |
| 25-4276 | 41-2425-10 | 2025-11-06 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 9.25 |
| 25-4284 | 41-2425-06 | 2025-11-12 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.1 | KG |   |
| 25-4284 | 41-2425-06 | 2025-11-12 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 133.0 | KG |   |
| 25-4284 | 41-2425-06 | 2025-11-14 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 8.95 |
| 25-4305 | 41-2425-10 | 2025-11-13 | PURGE | 71-0518 | COATING, UV ACRYLATE, CLEAR | 60 | ML |   |
| 25-4305 | 41-2425-10 | 2025-11-13 | DISP | 71-0518 | COATING, UV ACRYLATE, CLEAR | 355 | ML |   |
| 25-4305 | 41-2425-10 | 2025-11-14 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 10.40 |
| 25-4320 | 41-2425-06 | 2025-11-19 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.4 | KG |   |
| 25-4320 | 41-2425-06 | 2025-11-19 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 137.9 | KG |   |
| 25-4320 | 41-2425-06 | 2025-11-21 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 4.64 |
| 25-4336 | 41-2425-10 | 2025-11-21 | PURGE | 71-0518 | COATING, UV ACRYLATE, CLEAR | 65 | ML |   |
| 25-4336 | 41-2425-10 | 2025-11-21 | DISP | 71-0518 | COATING, UV ACRYLATE, CLEAR | 385 | ML |   |
| 25-4336 | 41-2425-10 | 2025-11-24 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 59.25 |
| 25-4343 | 41-2425-06 | 2025-11-26 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 5.4 | KG |   |
| 25-4343 | 41-2425-06 | 2025-11-26 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 137.4 | KG |   |
| 25-4343 | 41-2425-06 | 2025-12-02 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 24.09 |
| 25-4352 | 41-2425-10 | 2025-12-02 | PURGE | 71-0518 | COATING, UV ACRYLATE, CLEAR | 60 | ML |   |
| 25-4352 | 41-2425-10 | 2025-12-02 | DISP | 71-0518 | COATING, UV ACRYLATE, CLEAR | 760 | ML |   |
| 25-4352 | 41-2425-10 | 2025-12-03 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 26.15 |
| 25-4361 | 41-2425-06 | 2025-12-04 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 3.6 | KG |   |
| 25-4361 | 41-2425-06 | 2025-12-04 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 137.3 | KG |   |
| 25-4361 | 41-2425-06 | 2025-12-08 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 32.08 |
| 25-4380 | 41-2425-06 | 2025-12-10 | PURGE | 71-0330 | CMPD, PU 2-PART, BLACK | 4.3 | KG |   |
| 25-4380 | 41-2425-06 | 2025-12-10 | DISP | 71-0330 | CMPD, PU 2-PART, BLACK | 139.6 | KG |   |
| 25-4380 | 41-2425-06 | 2025-12-12 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 46.95 |
| 25-4389 | 41-2425-10 | 2025-12-10 | PURGE | 71-0518 | COATING, UV ACRYLATE, CLEAR | 55 | ML |   |
| 25-4389 | 41-2425-10 | 2025-12-10 | DISP | 71-0518 | COATING, UV ACRYLATE, CLEAR | 380 | ML |   |
| 25-4389 | 41-2425-10 | 2025-12-11 | RWK | RWK-MISC | REWORK PARTS, VARIOUS | 1 | LT | 60.56 |

… (62 more rows in the original file)

## OBC-2425\_Costed\_BOMs\_FY26.xlsx

[Open the file](inputs/OBC-2425_Costed_BOMs_FY26.xlsx) · Excel workbook, 14 KB

**Sheet: 41-2425-06**

| Costed bill of material   41-2425-06 Rev F |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Charger, on-board, 24 V 25 A, potted |   |   |   |   |   |   |   |
| FY26 standard costs, effective 2026-01-05   Ref. CA-26-014   Cost Accounting, J. Austin |   |   |   |   |   |   |   |
| Line | Part no. | Description | UOM | Qty per | Unit cost, \$ | Extended, \$ | Cost type |
| 10 | 24-1180 | Cord, AC input, 14/3 SJTW, 6 ft, 5-15P | EA | 1 | 3.72 | 3.72 | FIXED |
| 20 | 24-1216 | Cable assy, DC output, 8 AWG, ring term. | EA | 1 | 5.28 | 5.28 | FIXED |
| 30 | 24-1240 | Sensor lead, battery temp, NTC 10K | EA | 1 | 1.14 | 1.14 | FIXED |
| 40 | 27-0220 | Ground stud kit, M5 | KT | 1 | 0.245 | 0.245 | FIXED |
| 50 | 27-0306 | Mounting hardware kit, 1/4-20 | KT | 1 | 0.62 | 0.62 | FIXED |
| 60 | 28-0409 | Strain relief, AC, PG11 | EA | 1 | 0.38 | 0.38 | FIXED |
| 70 | 28-0412 | Strain relief, DC, PG16 | EA | 1 | 0.46 | 0.46 | FIXED |
| 80 | 29-0033 | Screw, PCB mount, M3x8 SEMS | EA | 8 | 0.0215 | 0.172 | FIXED |
| 90 | 33-0071 | Insulator, Kapton/alumina, TO-247 | EA | 4 | 0.215 | 0.86 | FIXED |
| 100 | 33-0115 | Clip, spring, semiconductor | EA | 4 | 0.094 | 0.376 | FIXED |
| 110 | 41-2425-101 | PCBA, power stage, 24V/25A | EA | 1 | 56.4 | 56.4 | FIXED |
| 120 | 41-2425-102 | PCBA, control/display, prog. FW 3.12 | EA | 1 | 13.85 | 13.85 | FIXED |
| 130 | 52-0611 | Light pipe, 3-position, status LED | EA | 1 | 0.31 | 0.31 | FIXED |
| 140 | 55-0017 | Label, serial/lot bar code | EA | 1 | 0.04 | 0.04 | FIXED |
| 150 | 55-0902 | Label, warning, hydrogen/ventilation | EA | 1 | 0.09 | 0.09 | FIXED |
| 160 | 55-2425 | Label, rating, UL/cUL, poly | EA | 1 | 0.17 | 0.17 | FIXED |
| 170 | 58-0140 | Carton, single pack, w/ insert | EA | 1 | 1.36 | 1.36 | FIXED |
| 180 | 58-0211 | Quick-start card, EN/ES/FR | EA | 1 | 0.11 | 0.11 | FIXED |
| 190 | 62-1406 | Tray, finned, extruded/milled, AL 6063 | EA | 1 | 11.6 | 11.6 | FIXED |
| 200 | 62-1411 | Dam, potting, foam PE | EA | 1 | 0.64 | 0.64 | FIXED |
| 210 | 62-1420 | Cover, snap-on, ABS | EA | 1 | 0.88 | 0.88 | FIXED |
| 220 | 71-0330 | Compound, PU 2-part, black, A+B mixed | KG | 1.15 | 5.85 | 6.7275 | BULK |
|   |   | Total, FIXED lines |   |   |   | 98.703 |   |
|   |   | BULK line at standard usage (for reference; charge actual usage by lot) |   |   |   | 6.7275 |   |
| PCBAs 41-2425-101 and -102 are bought in complete from the SMT cell at standard cost. No SMT labor is carried on these routings. |   |   |   |   |   |   |   |

**Sheet: 41-2425-10**

| Costed bill of material   41-2425-10 Rev A |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Charger, on-board, 24 V 25 A, serviceable |   |   |   |   |   |   |   |
| FY26 standard costs, effective 2026-01-05   Ref. CA-26-014   Cost Accounting, J. Austin |   |   |   |   |   |   |   |
| Line | Part no. | Description | UOM | Qty per | Unit cost, \$ | Extended, \$ | Cost type |
| 10 | 24-1180 | Cord, AC input, 14/3 SJTW, 6 ft, 5-15P | EA | 1 | 3.72 | 3.72 | FIXED |
| 20 | 24-1216 | Cable assy, DC output, 8 AWG, ring term. | EA | 1 | 5.28 | 5.28 | FIXED |
| 30 | 24-1240 | Sensor lead, battery temp, NTC 10K | EA | 1 | 1.14 | 1.14 | FIXED |
| 40 | 27-0220 | Ground stud kit, M5 | KT | 1 | 0.245 | 0.245 | FIXED |
| 50 | 27-0306 | Mounting hardware kit, 1/4-20 | KT | 1 | 0.62 | 0.62 | FIXED |
| 60 | 28-0409 | Strain relief, AC, PG11 | EA | 1 | 0.38 | 0.38 | FIXED |
| 70 | 28-0412 | Strain relief, DC, PG16 | EA | 1 | 0.46 | 0.46 | FIXED |
| 80 | 29-0033 | Screw, PCB mount, M3x8 SEMS | EA | 8 | 0.0215 | 0.172 | FIXED |
| 90 | 29-0061 | Screw, captive, M4x12 Torx | EA | 8 | 0.076 | 0.608 | FIXED |
| 100 | 33-0071 | Insulator, Kapton/alumina, TO-247 | EA | 4 | 0.215 | 0.86 | FIXED |
| 110 | 33-0115 | Clip, spring, semiconductor | EA | 4 | 0.094 | 0.376 | FIXED |
| 120 | 33-0208 | Gap pad, 3 W/m-K, 2.0 mm, die-cut | EA | 3 | 0.84 | 2.52 | FIXED |
| 130 | 41-2425-101 | PCBA, power stage, 24V/25A | EA | 1 | 56.4 | 56.4 | FIXED |
| 140 | 41-2425-102 | PCBA, control/display, prog. FW 3.12 | EA | 1 | 13.85 | 13.85 | FIXED |
| 150 | 52-0611 | Light pipe, 3-position, status LED | EA | 1 | 0.31 | 0.31 | FIXED |
| 160 | 55-0017 | Label, serial/lot bar code | EA | 1 | 0.04 | 0.04 | FIXED |
| 170 | 55-0902 | Label, warning, hydrogen/ventilation | EA | 1 | 0.09 | 0.09 | FIXED |
| 180 | 55-2425 | Label, rating, UL/cUL, poly | EA | 1 | 0.17 | 0.17 | FIXED |
| 190 | 58-0140 | Carton, single pack, w/ insert | EA | 1 | 1.36 | 1.36 | FIXED |
| 200 | 58-0211 | Quick-start card, EN/ES/FR | EA | 1 | 0.11 | 0.11 | FIXED |
| 210 | 62-1510 | Housing, base, die-cast A380, finned | EA | 1 | 14.9 | 14.9 | FIXED |
| 220 | 62-1514 | Cover, gasketed, die-cast A380 | EA | 1 | 4.75 | 4.75 | FIXED |
| 230 | 62-1520 | Gasket, perimeter, EPDM, molded | EA | 1 | 1.12 | 1.12 | FIXED |
| 240 | 62-1533 | Vent, membrane, M12 | EA | 1 | 0.71 | 0.71 | FIXED |
| 250 | 71-0518 | Coating, conformal, UV-cure acrylate | ML | 9 | 0.148 | 1.332 | BULK |
|   |   | Total, FIXED lines |   |   |   | 110.191 |   |
|   |   | BULK line at standard usage (for reference; charge actual usage by lot) |   |   |   | 1.332 |   |
| PCBAs 41-2425-101 and -102 are bought in complete from the SMT cell at standard cost. No SMT labor is carried on these routings. |   |   |   |   |   |   |   |

**Sheet: Rates FY26**

| Production cost rates, FY26 |   |   |   |
|---|---|---|---|
| Ref. CA-26-014   Issued 2026-01-05   Cost Accounting, J. Austin |   |   |   |
| Use these rates for every lot in a study, whatever date it was built. |   |   |   |
| Item | Rate | Unit | Notes |
| Labor, L3-ASSY | 37.2 | \$/labor hour | Includes fringe and variable overhead. Fixed overhead is not in these rates. |
| Labor, L3-ENCAP | 39.6 | \$/labor hour | Potting, coating and cure |
| Labor, L3-TEST | 43.8 | \$/labor hour |   |
| Labor, L3-RWK | 43.8 | \$/labor hour | Rework is done by test technicians |
| Electricity, Plant 1 blended | 0.0872 | \$/kWh | Energy and demand, 12-month average |
| Compound 71-0330 | 5.85 | \$/kg | Same as BOM |
| Coating 71-0518 | 0.148 | \$/mL | Same as BOM |
| Disposal, PU purge waste | 2.15 | \$/kg | Drummed, hauled monthly |
| Disposal, coating purge | 0 | \$/mL | Cured on wipes, goes with general trash |
| Disposal, scrapped charger 41-2425-06 | 3.1 | \$/unit | Potted unit, cannot be separated, landfilled as mixed waste |
| Disposal, scrapped charger 41-2425-10 | -1.85 | \$/unit | Credit. Recycler pays for separated aluminum, copper and boards |

## RE\_OBC-2425\_lots\_for\_the\_cost\_study.eml

[Open the file](inputs/RE_OBC-2425_lots_for_the_cost_study.eml) · email, 2 KB

```
From: Agnieszka Hussain <ahussain@fallingcreekpower.com>
To: Michelle Bowman <mbowman@fallingcreekpower.com>
Cc: Laura Thomas <lthomas@fallingcreekpower.com>
Date: Fri, 13 Mar 2026 15:42:00 -0400
Subject: RE: OBC-2425 lots for the cost study

Michelle,

Both exports are run as of this morning, -06 and -10, everything on Line 3 since
September. All of these lots are closed. Here is what I remember about the odd ones.

25-4276   First article on the -10. Twenty units, built by hand with Laura and
          two of her people standing there. Not a production lot.

25-4401   Engineering trial on the -06 with the bio-based compound (71-0344),
          for Laura. It never set up right and she has dropped that material.
          Not a production lot.

25-4267   -06, twelve scrapped. The A/B ratio drifted on the meter-mix and we
          didn't catch it until final test. That is a regular production lot.
          We get one like it once or twice a year.

26-4520   -06. Oven tripped on overtemp in load 3, so we ran loads 3 and 4
          through a full cure again. Nothing wrong with the units. Regular lot.

25-4336   -10, seven reworked, nearly all pinched gaskets. We added locating
          pins to the close-up fixture the week after. Regular lot.

26-4641 and 26-4669   -10, eight reworked on each. Dim status LEDs on the
          control board, one supplier date code. We opened them up and swapped
          boards on most of them. The -06 lots that month were on a different date code.
          Regular lots.

On the -10 generally, the crew was still finding its way for the first month or
so. Masking and close-up were the slow parts.

Labor minutes in the export are total labor minutes for everybody clocked on the
operation, not elapsed time.

Agnieszka

Agnieszka Hussain
Production Supervisor, Line 3
Falling Creek Power Products, Inc.
Richmond, VA


> From: Michelle Bowman
> Sent: Thursday, March 12, 2026 9:18 AM
> To: Agnieszka Hussain
> Subject: OBC-2425 lots for the cost study
>
> Agnieszka,
>
> Alan is doing the potted vs. serviceable cost comparison for the design
> review. Can you export the lot history and material transactions for both
> part numbers, and let me know about any lots that weren't normal?
>
> Michelle
```
