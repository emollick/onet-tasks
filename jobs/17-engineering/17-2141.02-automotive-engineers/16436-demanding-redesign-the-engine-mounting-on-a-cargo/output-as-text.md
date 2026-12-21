# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BCR-40\_mounting\_calculation.xlsx

[Open the file](output/BCR-40_mounting_calculation.xlsx) · Excel workbook, 395 KB

**Sheet: Summary**

| BCR-40 power unit mounting, HD29T with PS-3200 |   |   |   |   |   |
|---|---|---|---|---|---|
| PO 88-20417, Units 01 to 14. Mounting calculation for HD-IG-29T section 6. Calculated figures are live links to the other sheets. |   |   |   |   |   |
| HD29T guide, section 6 | Limit | As built, 750 setting | Old brackets with CM-40-45N, 750 | NEW, 800 setting | CM-40-45N at new housing brackets, 800 |
| 6.3 Firing / highest roll mode, in gear | at least 2.00 | 1.1146 | 1.3843 | 2.0549 | 2.3867 |
| 6.4 Lowest mode / machine pitch on tyres | at least 1.40 | 2.5853 | 2.0785 | 1.4787 | 1.3653 |
| 6.5 Bending at RFOB, N·m, either sense | at most 450 | -517.782 | -517.785 | 372.115 | 371.979 |
| 6.6 Highest share of axial rating, B and C (repeated) | at most 100% | 0.5309 | 0.7585 | 0.9083 | 1.2428 |
| 6.6 Highest share of axial rating, A | at most 100% | 0.4831 | 0.6517 | 0.7154 | 0.9618 |
| 6.6 Highest share of axial rating, D, E, F | at most 100% | 0.467 | 0.6568 | 0.6916 | 0.9693 |
| 6.6 Highest share of radial rating | at most 100% | 0.4398 | 0.6185 | 0.7623 | 0.986 |
| 6.7 Fan tip to shroud, least gap mm | at least 10.0 | 14.3685 | 12.4297 | 14.7175 | 14.1837 |
| 6.7 Fan to core, least gap mm | at least 10.0 | 15.4044 | 12.1895 | 10.5733 | 7.2568 |
| 6.8 Exhaust outlet, repeated (B, C) mm | at most 8.0 | 2.4063 | 3.4136 | 6.2661 | 8.2322 |
| 6.8 Exhaust outlet, occasional (D, E, F) mm | at most 16.0 | 7.5781 | 10.7858 | 12.4873 | 15.8428 |
| 6.10 Crankshaft attitude, worst deg | at most 0.50 | 0.013 | 0.0239 | 0.064 | 0.259 |
| CM-2024 Front isolator temperature °C | by compound | 79 | 79 | 91 | 91 |
| CM-2024 Rear isolator temperature °C | by compound | 55 | 55 | 66 | 66 |
| Result |   | FAIL: 3 | FAIL: 3 | PASS | FAIL: 4 |
| Red = limit missed. The last column is the sheet CheckAny and changes if you change that sheet. |   |   |   |   |   |
| 6.5 does not depend on the rubber. With the supports at X = +432 and -566 the front pair always carries 277 kg and bends the block at RFOB by about 520 N·m. No isolator can fix that. |   |   |   |   |   |
| Wolf River's list | Limit | Today, 750 |   | NEW, 800 setting | Verdict |
| Floor, in gear, brakes on, main order, mm/s rms | 1.5 | 8.4 |   | 0.674 | PASS (predicted) |
| Creep, Forward 1, mph | 3 | 2.3 |   | 2.7 | PASS |
| Idle setting, r/min | 750 | 750 |   | 800 | Needs sign-off |
| Drawbar pull, Forward 1, lbf | 5000 | 5150 |   | 5150 | PASS (no change) |
| Isolator life: worst repeated load share, at 4,000 h counts | 1 | 0.5309 |   | 0.9083 | PASS |
| Engine maker approval | On file | None |   | To be submitted | Open |
| Bolt-on, no hot work at Wolf River | Yes |   |   | Yes: 8 new holes drilled in the rails | PASS |
| New mounting, at a glance |   | Front |   | Housing |   |
| Engine bracket |   | FS-240 |   | HS-255 |   |
| Isolator |   | CM-20-45C |   | CM-40-55N |   |
| Position X / ±Y, mm |   | +432 / 240 |   | -48 / 255 |   |
| Seat face Z, mm |   | 30 |   | 50 |   |
| Frame plate top Z, mm |   | -6 |   | -7 |   |
| H loaded, left / right, mm |   | 36.2 / 35.9 |   | 56.9 / 56.6 |   |
| Dead load, left / right, N |   | 303 / 349 |   | 1,897 / 2,075 |   |
| How to follow it |   |   |   |   |   |
| Inputs and Isolators: source data. Mass: the complete power unit, checked against the crane scales. |   |   |   |   |   |
| AsBuilt, OldBrackets\_45N, New, CheckAny: one full calculation each, same layout, ending in the pass/fail table at rows 111 to 126. |   |   |   |   |   |
| Floor: why the floor shakes and what it should drop to. The as-built model lands within 2 % of all five frequencies measured. |   |   |   |   |   |
| Duty\_Temp: which rating and which rubber. Options: the 3,888 combinations. Sensitivity: how much room there is. |   |   |   |   |   |
| FrameBrackets: plate, weld, bolts and rail. Buy\_list. Assumptions: read this one before signing. |   |   |   |   |   |
| Eig\_ sheets: the arithmetic behind the natural frequencies. No macros. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed in from the source named. Everything else in the workbook is calculated from these. SI units. |   |   |   |
| Item | Value | Unit | Source |
| Gravity | 9.8066 | m/s² | Standard |
| Net engine torque at full-throttle stall | 283 | N·m | PS-3200 sheet, at 1,860 r/min. Deepa measured 1,860 at stall |
| Converter stall torque ratio | 2.25 | - | PS-3200 sheet |
| Forward 1 ratio | 2.45 | - | PS-3200 sheet |
| Reverse ratio | 2.2 | - | PS-3200 sheet |
| Torque reaction, forward (case B) | 1560.04 | N·m | Engine torque x converter ratio x range ratio. Acts +X: right side pressed down, left side lifted |
| Torque reaction, reverse (case C) | 1400.85 | N·m | As above. Acts -X: left side pressed down |
| Torque fluctuation at main order, loaded idle | 172 | N·m 0-pk | HD29T guide section 2 |
| Fore-and-aft shock used in case E | 2 | g | Section 6.6: 1.5 g, or measured peak if higher. Logger measured 2.0 g on 09-Jul, so 2.0 g is used |
| Vertical shock, case D | 3 | g total | Section 6.6. Logger peak was 2.6 g |
| Lateral, case F | 1 | g | Section 6.6 |
| Speed held, 750 setting, Forward, brakes on | 710 | r/min | Unit 01 survey, idle points |
| Speed held, 800 setting, Forward, brakes on | 758 | r/min | Unit 01 survey |
| Speed held, 850 setting, Forward, brakes on | 806 | r/min | Unit 01 survey |
| Speed held, 900 setting, Forward, brakes on | 853 | r/min | Unit 01 survey |
| Creep, 750 setting | 2.3 | mph | Unit 01 survey, Forward 1, brakes off, no trailers |
| Creep, 800 setting | 2.7 | mph | Unit 01 survey |
| Creep, 850 setting | 3.2 | mph | Unit 01 survey |
| Creep, 900 setting | 3.7 | mph | Unit 01 survey |
| Machine bounce on tyres | 3.1 | Hz | Unit 01 tap test |
| Machine pitch on tyres | 3.5 | Hz | Unit 01 tap test |
| Drawbar pull, Forward 1, measured | 5150 | lbf | Unit 01 test notes |
| Axle ratio | 6.17 | - | Unit 01 test notes |
| Loaded tyre radius | 0.37 | m | Unit 01 test notes |
| Section 6.3 least ratio, firing / roll mode | 2 | - | HD29T guide 6.3 |
| Section 6.3 roll energy share that brings a mode in | 0.2 | - | HD29T guide 6.3 |
| Section 6.4 least ratio, lowest mode / machine mode | 1.4 | - | HD29T guide 6.4 |
| Section 6.5 bending at RFOB | 450 | N·m | HD29T guide 6.5 |
| Section 6.7 least gap left, fan to shroud and fan to core | 10 | mm | HD29T guide 6.7 |
| Section 6.8 exhaust outlet movement, repeated | 8 | mm | HD29T guide 6.8 |
| Section 6.8 exhaust outlet movement, occasional | 16 | mm | HD29T guide 6.8 |
| Section 6.10 crankshaft attitude | 0.5 | deg | HD29T guide 6.10 |
| Moment at transmission front face with no rear support | 550 | N·m | PS-3200 sheet, Installation |
| Fan radius | 220 | mm | BCR-4417, 440 dia |
| Shroud inside radius | 239 | mm | BCR-4417, 478 dia |
| Fan rear face X | 553 | mm | BCR-4417 |
| Fan front face X | 573 | mm | BCR-4417 |
| Fan centre Z | 168 | mm | HD29T guide 3 and BCR-4417 |
| Radiator core face X | 596 | mm | BCR-4417 |
| Aftertreatment outlet X | -70 | mm | HD29T guide 6.8 |
| Aftertreatment outlet Y | -260 | mm | HD29T guide 6.8 |
| Aftertreatment outlet Z | 345 | mm | HD29T guide 6.8 |
| Floor vibration limit, main order, in gear, brakes on | 1.5 | mm/s rms | Wolf River letter, 31 July 2026 |
| Creep limit | 3 | mph | Wolf River letter |
| Drawbar pull limit | 5000 | lbf | Wolf River letter |
| Isolator service interval | 4000 | h | Wolf River letter |
| Cycles above which a load counts as repeated | 10000 | - | CM-2024 rev C, Ratings |
| Extra static deflection after about 500 h | 0.2 | - | CM-2024 rev C: typically 20 % |
| Temperature limit, natural rubber (N) | 75 | °C | CM-2024 rev C |
| Temperature limit, chloroprene (C) | 100 | °C | CM-2024 rev C |

**Sheet: Isolators**

| Isolator and bracket data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CM-2024 revision C and HD-IG-29T section 6.9, as printed. Rates are per complete isolator. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Axial static N/mm | Radial static N/mm | Dyn. / static | Max static N | Repeated N | Occasional N | Repeated rebound N | Radial occasional N | H0 mm | Outside dia. mm | Temp. limit °C | Frame plate hole mm | Plate min mm | Plate max mm | Bolt |
| CM-20-45N | 165 | 107 | 1.15 | 800 | 1600 | 2500 | 900 | 1500 | 38 | 64 | 75 | 36 | 8 | 13 | M12 |
| CM-20-45C | 165 | 107 | 1.3 | 800 | 1600 | 2500 | 900 | 1500 | 38 | 64 | 100 | 36 | 8 | 13 | M12 |
| CM-20-55N | 235 | 153 | 1.25 | 1100 | 2150 | 3500 | 1250 | 2100 | 38 | 64 | 75 | 36 | 8 | 13 | M12 |
| CM-20-55C | 235 | 153 | 1.45 | 1100 | 2150 | 3500 | 1250 | 2100 | 38 | 64 | 100 | 36 | 8 | 13 | M12 |
| CM-20-65N | 335 | 218 | 1.45 | 1450 | 2800 | 4800 | 1700 | 2880 | 38 | 64 | 75 | 36 | 8 | 13 | M12 |
| CM-20-65C | 335 | 218 | 1.7 | 1450 | 2800 | 4800 | 1700 | 2880 | 38 | 64 | 100 | 36 | 8 | 13 | M12 |
| CM-30-45N | 270 | 162 | 1.15 | 1300 | 2350 | 4000 | 1300 | 2400 | 48 | 89 | 75 | 48 | 8 | 13 | M16 |
| CM-30-45C | 270 | 162 | 1.3 | 1300 | 2350 | 4000 | 1300 | 2400 | 48 | 89 | 100 | 48 | 8 | 13 | M16 |
| CM-30-55N | 385 | 231 | 1.25 | 1850 | 3300 | 5700 | 1800 | 3420 | 48 | 89 | 75 | 48 | 8 | 13 | M16 |
| CM-30-55C | 385 | 231 | 1.45 | 1850 | 3300 | 5700 | 1800 | 3420 | 48 | 89 | 100 | 48 | 8 | 13 | M16 |
| CM-30-65N | 550 | 330 | 1.45 | 2450 | 4700 | 8000 | 2500 | 4800 | 48 | 89 | 75 | 48 | 8 | 13 | M16 |
| CM-30-65C | 550 | 330 | 1.7 | 2450 | 4700 | 8000 | 2500 | 4800 | 48 | 89 | 100 | 48 | 8 | 13 | M16 |
| CM-40-45N | 430 | 236 | 1.15 | 2150 | 3500 | 6400 | 2100 | 3840 | 60 | 114 | 75 | 63 | 9 | 16 | M20 |
| CM-40-45C | 430 | 236 | 1.3 | 2150 | 3500 | 6400 | 2100 | 3840 | 60 | 114 | 100 | 63 | 9 | 16 | M20 |
| CM-40-55N | 610 | 336 | 1.25 | 2900 | 5000 | 9000 | 2900 | 5400 | 60 | 114 | 75 | 63 | 9 | 16 | M20 |
| CM-40-55C | 610 | 336 | 1.45 | 2900 | 5000 | 9000 | 2900 | 5400 | 60 | 114 | 100 | 63 | 9 | 16 | M20 |
| CM-40-65N | 870 | 478 | 1.45 | 3900 | 7000 | 12500 | 3900 | 7500 | 60 | 114 | 75 | 63 | 9 | 16 | M20 |
| CM-40-65C | 870 | 478 | 1.7 | 3900 | 7000 | 12500 | 3900 | 7500 | 60 | 114 | 100 | 63 | 9 | 16 | M20 |
| Engine-side support brackets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine bracket | X mm | Y mm (±) | Z seat mm | Price, pair \$ | Right-side temp. °C | Left-side temp. °C | Note |   |   |   |   |   |   |   |   |
| FS-240 | 432 | 240 | 30 | 168 | 91 | 61 | Front of block. Temps from survey at same X and Y |   |   |   |   |   |   |   |   |
| FS-290 | 432 | 290 | 30 | 174 | 87 | 59 | Left side interpolated between survey points |   |   |   |   |   |   |   |   |
| FS-340 | 432 | 340 | 30 | 183 | 83 | 56 | Left side interpolated |   |   |   |   |   |   |   |   |
| HS-255 | -48 | 255 | 50 | 212 | 66 | 57 | Flywheel housing. Temps from survey at same X and Y |   |   |   |   |   |   |   |   |
| HS-305 | -48 | 305 | 50 | 219 | 64 | 57 | Right side interpolated; left taken at the Y = 255 reading |   |   |   |   |   |   |   |   |
| HS-355 | -48 | 355 | 50 | 231 | 62 | 57 | Right from survey; left taken at the Y = 255 reading |   |   |   |   |   |   |   |   |
| BCR-4412 | 432 | 390 | 10 | 0 | 79 | 54 | Existing front bracket, BCR-4417 rev B |   |   |   |   |   |   |   |   |
| BCR-4415 | -566 | 300 | -70 | 0 | 55 | 52 | Existing rear bracket, BCR-4417 rev B |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Mass**

| Complete power unit, filled: mass, centre of gravity and inertia |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Engine axes: origin at RFOB on the crankshaft, X forward, Y left, Z up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Source axes | Mass kg | x or x' mm | y or y' mm | z or z' mm | X mm | Y mm | Z mm | m·X kg·mm | m·Y kg·mm | m·Z kg·mm | Ixx | Iyy | Izz | Pxy |
| Engine, dry | E | 238 | 231 | 9 | 127 | 231 | 9 | 127 | 54978 | 2142 | 30226 | 11.6 | 18.9 | 14.7 | 0.3 |
| Lubricating oil | E | 7.8 | 210 | 0 | -165 | 210 | 0 | -165 | 1638 | 0 | -1287 | 0 | 0 | 0 | 0 |
| Coolant in block and head | E | 4.6 | 245 | 0 | 150 | 245 | 0 | 150 | 1127 | 0 | 690 | 0 | 0 | 0 | 0 |
| Fan, spacer, drive F440 | E | 8.2 | 563 | 0 | 168 | 563 | 0 | 168 | 4616.6 | 0 | 1377.6 | 0 | 0 | 0 | 0 |
| Aftertreatment with cradle | E | 36.5 | 118 | -260 | 330 | 118 | -260 | 330 | 4307 | -9490 | 12045 | 0.9 | 2 | 1.9 | 0 |
| Hydraulic pump | E | 13.6 | -40 | 158 | 172 | -40 | 158 | 172 | -544 | 2148.8 | 2339.2 | 0 | 0 | 0 | 0 |
| Transmission and converter, dry | T | 131 | 212 | 4 | -31 | -308 | -4 | -31 | -40348 | -524 | -4061 | 2.9 | 6.1 | 5.7 | 0 |
| Transmission fluid | T | 10.4 | 236 | 0 | -118 | -332 | 0 | -118 | -3452.8 | 0 | -1227.2 | 0 | 0 | 0 | 0 |
| Parking brake | T | 15.8 | 498 | 0 | -62 | -594 | 0 | -62 | -9385.2 | 0 | -979.6 | 0.12 | 0.09 | 0.09 | 0 |
| Front half of propeller shaft | T | 5.6 | 560 | 0 | -62 | -656 | 0 | -62 | -3673.6 | 0 | -347.2 | 0 | 0 | 0 | 0 |
| Total |   | 471.5 |   |   |   |   |   |   | 9263 | -5723.2 | 38775.8 |   |   |   |   |
| Centre of gravity, mm |   |   |   |   |   | 19.6458 | -12.1383 | 82.2392 |   |   |   |   |   |   |   |
| Transmission axes run the other way in X and Y (half turn about Z), so Y' = +4 is 4 mm to the right, and Pxz and Pyz change sign while Pxy does not. 'T' rows are converted in columns G to I and S to T. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inertia about the combined centre of gravity, kg·m² (off-diagonals carry the minus sign: -Σ(P + m·dx·dy)) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| roll θx | 24.2061 | 0.1371 | -9.9904 |   |   |   |   |   |   |   |   |   |   |   |   |
| pitch θy | 0.1371 | 70.8426 | 1.8032 |   |   |   |   |   |   |   |   |   |   |   |   |
| yaw θz | -9.9904 | 1.8032 | 62.9742 |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks against the crane scales (14 May 2026) and other data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit | Value | Compare with |   | Difference |   |   |   |   |   |   |   |   |   |   |
| Crane scale, front pair at X = +432 | kg | 277.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crane scale, rear pair at X = -566 | kg | 195.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flywheel housing depth, RFOB to transmission face | mm | 96 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total, built up from parts vs scales | kg | 471.5 | 473 |   | -0.0032 |   |   |   |   |   |   |   |   |   |   |
| CG X, built up vs scales | mm | 19.6458 | 19.5074 |   | 0.1384 |   |   |   |   |   |   |   |   |   |   |
| Propshaft torque implied by 5,150 lbf drawbar pull | N·m | 1373.76 | 1560.04 |   | -0.1194 |   |   |   |   |   |   |   |   |   |   |
| The pull at the hitch accounts for 88 % of the calculated torque; axle, tyre and rolling losses explain the rest. The full calculated torque is used for case B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Static moments used in the bending checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Moment of items forward of RFOB, about RFOB | N·m | 653.776 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Moment of transmission group about its front face (no rear support) | N·m | 404.336 | 550 | PASS |   |   |   |   |   |   |   |   |   |   |   |
| The guide lists the dry engine as one mass including flywheel and housing, which sit behind RFOB. Taking about 45 kg of them out at X = -50 would move the moment by about +22 N·m, which changes no result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: AsBuilt**

| As built: CM-40-55N at all four old positions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six-degree-of-freedom rigid body on four isolators, rigid frame, no damping (HD-IG-29T 6.2). Change the yellow cells to try another arrangement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Arrangement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Engine bracket | Isolator | X mm | ±Y mm | Z seat mm | Hottest side °C | Frame plate top Z, mm |   |   |   |   |   |   |   |   |
| Front | BCR-4412 | CM-40-55N | 432 | 390 | 10 | 79 | -47.8 |   |   |   |   |   |   |   |   |
| Rear / housing | BCR-4415 | CM-40-55N | -566 | 300 | -70 | 55 | -128.5 |   |   |   |   |   |   |   |   |
| Speed held in gear, r/min | 710 | Firing Hz (2 per rev) |   | 23.6667 |   |   |   |   |   |   |   |   |   |   |   |
| Isolator | x from CG m | y m | z m | Axial static N/mm | Radial static N/mm | Dyn/stat | Axial dyn N/mm | Radial dyn N/mm | H0 mm |   |   |   |   |   |   |
| Front left | 0.4124 | 0.4021 | -0.0722 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| Front right | 0.4124 | -0.3779 | -0.0722 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| Rear/housing left | -0.5856 | 0.3121 | -0.1522 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| Rear/housing right | -0.5856 | -0.2879 | -0.1522 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| 2  Stiffness matrix about the CG, DYNAMIC rates (natural frequencies). N/m, N, N·m/rad |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 1680000 | 0 | 0 | 0 | -188562 | -20392.3 |   |   |   |   |   |   |   |   |   |
| y | 0 | 1680000 | 0 | 188562 | 0 | -145565 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 3050000 | 37021.8 | 264270 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 188562 | 37021.8 | 393504 | 3207.78 | -49870.9 |   |   |   |   |   |   |   |   |   |
| pitch θy | -188562 | 0 | 264270 | 3207.78 | 806203 | 2288.82 |   |   |   |   |   |   |   |   |   |
| yaw θz | -20392.3 | -145565 | 0 | -49870.9 | 2288.82 | 634546 |   |   |   |   |   |   |   |   |   |
| 3  Stiffness matrix about the CG, STATIC rates (load cases) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 1344000 | 0 | 0 | 0 | -150850 | -16313.9 |   |   |   |   |   |   |   |   |   |
| y | 0 | 1344000 | 0 | 150850 | 0 | -116452 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 2440000 | 29617.4 | 211416 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 150850 | 29617.4 | 314803 | 2566.22 | -39896.7 |   |   |   |   |   |   |   |   |   |
| pitch θy | -150850 | 0 | 211416 | 2566.22 | 644962 | 1831.05 |   |   |   |   |   |   |   |   |   |
| yaw θz | -16313.9 | -116452 | 0 | -39896.7 | 1831.05 | 507637 |   |   |   |   |   |   |   |   |   |
| 4  Natural frequencies and where each mode carries its energy (section 6.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mode | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |   |   |   |
| Frequency, Hz | 9.0486 | 9.3012 | 12.4228 | 15.9144 | 17.3838 | 21.2339 |   |   |   |   |   |   |   |   |   |
| Energy in x | 0.0045 | 0.9709 | 0.01 | 0.0012 | 0.0134 | 0 |   |   |   |   |   |   |   |   |   |
| Energy in y | 0.9582 | 0.0047 | 0.0003 | 0.0263 | 0.0003 | 0.0102 |   |   |   |   |   |   |   |   |   |
| Energy in z | 0.0001 | 0.0046 | 0.9293 | 0.0009 | 0.0644 | 0.0008 |   |   |   |   |   |   |   |   |   |
| Energy in roll θx | 0.0204 | 0.0001 | 0.0008 | 0.0564 | 0.001 | 0.9213 |   |   |   |   |   |   |   |   |   |
| Energy in pitch θy | 0.0001 | 0.0196 | 0.0596 | 0.0141 | 0.9065 | 0.0001 |   |   |   |   |   |   |   |   |   |
| Energy in yaw θz | 0.0167 | 0.0001 | 0 | 0.9011 | 0.0144 | 0.0676 |   |   |   |   |   |   |   |   |   |
| Check: largest \|K·φ - ω²·M·φ\| / \|K·φ\| | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Highest mode with 20 % or more in roll, Hz | 21.2339 | The firing disturbance is a torque about the crankshaft, so the direction that counts is roll. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5  Load cases (section 6.6), static rates. Forces on the power unit at its CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right | Inverse of static stiffness → |   |   |   |   |   |   |
| Fx N | 0 | 0 | 0 | 0 | 9247.67 | -9247.67 | 0 | 0 |   | 0 | 0 | -0 | 0 | 0 | 0 |
| Fy N | 0 | 0 | 0 | 0 | 0 | 0 | 4623.84 | -4623.84 |   | 0 | 0 | 0 | -0 | 0 | 0 |
| Fz N | -4623.84 | -4623.84 | -4623.84 | -13871.5 | -4623.84 | -4623.84 | -4623.84 | -4623.84 |   | -0 | 0 | 0 | -0 | -0 | -0 |
| Mx N·m | 0 | 1560.04 | -1400.85 | 0 | 0 | 0 | 0 | 0 |   | 0 | -0 | -0 | 0 | -0 | 0 |
| My N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | -0 | -0 | 0 | 0 |
| Mz N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | -0 | 0 | 0 | 0 |
| Displacement of CG from free height | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| ux mm | 0.0739 | 0.0773 | 0.0708 | 0.2216 | 7.1484 | -7.0007 | 0.0826 | 0.0652 |   |   |   |   |   |   |   |
| uy mm | -0.0204 | -0.5872 | 0.4886 | -0.0612 | -0.003 | -0.0377 | 3.6705 | -3.7112 |   |   |   |   |   |   |   |
| uz mm | -1.9542 | -2.0182 | -1.8968 | -5.8627 | -2.102 | -1.8065 | -1.9339 | -1.9746 |   |   |   |   |   |   |   |
| θx deg | 0.0109 | 0.3128 | -0.2602 | 0.0326 | 0.012 | 0.0097 | -0.0854 | 0.1071 |   |   |   |   |   |   |   |
| θy deg | 0.0376 | 0.0376 | 0.0376 | 0.1129 | 0.1352 | -0.0599 | 0.0376 | 0.0376 |   |   |   |   |   |   |   |
| θz deg | 0.0006 | 0.0169 | -0.014 | 0.0018 | 0.0136 | -0.0124 | 0.0415 | -0.0404 |   |   |   |   |   |   |   |
| Load on each isolator, axial, N (+ down, - is net lift) | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| Front left | 1310.87 | 57.3211 | 2436.51 | 3932.61 | 1824.19 | 797.555 | 1710.52 | 911.219 |   |   |   |   |   |   |   |
| Front right | 1401.07 | 2654.62 | 275.432 | 4203.21 | 1924.12 | 878.022 | 1001.42 | 1800.72 |   |   |   |   |   |   |   |
| Rear/housing left | 921.256 | -43.0136 | 1787.13 | 2763.77 | 399.332 | 1443.18 | 1228.68 | 613.831 |   |   |   |   |   |   |   |
| Rear/housing right | 990.639 | 1954.91 | 124.764 | 2971.92 | 476.2 | 1505.08 | 683.214 | 1298.06 |   |   |   |   |   |   |   |
| Sum of axial = weight x g factor | 4623.84 | 4623.84 | 4623.84 | 13871.5 | 4623.84 | 4623.84 | 4623.84 | 4623.84 |   |   |   |   |   |   |   |

… (60 more rows in the original file)

**Sheet: OldBrackets\_45N**

| Old brackets, closeout CM-40-45N at all four positions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six-degree-of-freedom rigid body on four isolators, rigid frame, no damping (HD-IG-29T 6.2). Change the yellow cells to try another arrangement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Arrangement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Engine bracket | Isolator | X mm | ±Y mm | Z seat mm | Hottest side °C | Frame plate top Z, mm |   |   |   |   |   |   |   |   |
| Front | BCR-4412 | CM-40-45N | 432 | 390 | 10 | 79 | -47.8 |   |   |   |   |   |   |   |   |
| Rear / housing | BCR-4415 | CM-40-45N | -566 | 300 | -70 | 55 | -128.5 |   |   |   |   |   |   |   |   |
| Speed held in gear, r/min | 710 | Firing Hz (2 per rev) |   | 23.6667 |   |   |   |   |   |   |   |   |   |   |   |
| Isolator | x from CG m | y m | z m | Axial static N/mm | Radial static N/mm | Dyn/stat | Axial dyn N/mm | Radial dyn N/mm | H0 mm |   |   |   |   |   |   |
| Front left | 0.4124 | 0.4021 | -0.0722 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| Front right | 0.4124 | -0.3779 | -0.0722 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| Rear/housing left | -0.5856 | 0.3121 | -0.1522 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| Rear/housing right | -0.5856 | -0.2879 | -0.1522 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| 2  Stiffness matrix about the CG, DYNAMIC rates (natural frequencies). N/m, N, N·m/rad |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 1085600 | 0 | 0 | 0 | -121847 | -13177.3 |   |   |   |   |   |   |   |   |   |
| y | 0 | 1085600 | 0 | 121847 | 0 | -94062.7 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1978000 | 24009.5 | 171385 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 121847 | 24009.5 | 255141 | 2080.32 | -32226.1 |   |   |   |   |   |   |   |   |   |
| pitch θy | -121847 | 0 | 171385 | 2080.32 | 522787 | 1479.01 |   |   |   |   |   |   |   |   |   |
| yaw θz | -13177.3 | -94062.7 | 0 | -32226.1 | 1479.01 | 410037 |   |   |   |   |   |   |   |   |   |
| 3  Stiffness matrix about the CG, STATIC rates (load cases) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 944000 | 0 | 0 | 0 | -105954 | -11458.5 |   |   |   |   |   |   |   |   |   |
| y | 0 | 944000 | 0 | 105954 | 0 | -81793.6 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1720000 | 20877.8 | 149031 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 105954 | 20877.8 | 221862 | 1808.98 | -28022.7 |   |   |   |   |   |   |   |   |   |
| pitch θy | -105954 | 0 | 149031 | 1808.98 | 454597 | 1286.1 |   |   |   |   |   |   |   |   |   |
| yaw θz | -11458.5 | -81793.6 | 0 | -28022.7 | 1286.1 | 356554 |   |   |   |   |   |   |   |   |   |
| 4  Natural frequencies and where each mode carries its energy (section 6.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mode | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |   |   |   |
| Frequency, Hz | 7.2749 | 7.4777 | 10.0039 | 12.794 | 13.9978 | 17.0964 |   |   |   |   |   |   |   |   |   |
| Energy in x | 0.0046 | 0.9712 | 0.0098 | 0.0011 | 0.0133 | 0 |   |   |   |   |   |   |   |   |   |
| Energy in y | 0.9583 | 0.0047 | 0.0003 | 0.0263 | 0.0003 | 0.0101 |   |   |   |   |   |   |   |   |   |
| Energy in z | 0.0001 | 0.0045 | 0.9293 | 0.0008 | 0.0644 | 0.0008 |   |   |   |   |   |   |   |   |   |
| Energy in roll θx | 0.0202 | 0.0001 | 0.0008 | 0.0559 | 0.0009 | 0.922 |   |   |   |   |   |   |   |   |   |
| Energy in pitch θy | 0.0001 | 0.0194 | 0.0597 | 0.0136 | 0.9071 | 0.0001 |   |   |   |   |   |   |   |   |   |
| Energy in yaw θz | 0.0167 | 0.0001 | 0 | 0.9023 | 0.0139 | 0.067 |   |   |   |   |   |   |   |   |   |
| Check: largest \|K·φ - ω²·M·φ\| / \|K·φ\| | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Highest mode with 20 % or more in roll, Hz | 17.0964 | The firing disturbance is a torque about the crankshaft, so the direction that counts is roll. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5  Load cases (section 6.6), static rates. Forces on the power unit at its CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right | Inverse of static stiffness → |   |   |   |   |   |   |
| Fx N | 0 | 0 | 0 | 0 | 9247.67 | -9247.67 | 0 | 0 |   | 0 | 0 | -0 | 0 | 0 | 0 |
| Fy N | 0 | 0 | 0 | 0 | 0 | 0 | 4623.84 | -4623.84 |   | 0 | 0 | 0 | -0 | -0 | 0 |
| Fz N | -4623.84 | -4623.84 | -4623.84 | -13871.5 | -4623.84 | -4623.84 | -4623.84 | -4623.84 |   | -0 | 0 | 0 | -0 | -0 | -0 |
| Mx N·m | 0 | 1560.04 | -1400.85 | 0 | 0 | 0 | 0 | 0 |   | 0 | -0 | -0 | 0 | 0 | 0 |
| My N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | -0 | -0 | 0 | 0 | 0 |
| Mz N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | -0 | 0 | 0 | 0 |
| Displacement of CG from free height | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| ux mm | 0.1048 | 0.1097 | 0.1004 | 0.3144 | 10.176 | -9.9664 | 0.1172 | 0.0924 |   |   |   |   |   |   |   |
| uy mm | -0.0289 | -0.833 | 0.6931 | -0.0868 | -0.0042 | -0.0536 | 5.2249 | -5.2828 |   |   |   |   |   |   |   |
| uz mm | -2.7723 | -2.863 | -2.6908 | -8.3169 | -2.9819 | -2.5627 | -2.7434 | -2.8012 |   |   |   |   |   |   |   |
| θx deg | 0.0154 | 0.4437 | -0.3692 | 0.0462 | 0.0171 | 0.0137 | -0.1211 | 0.152 |   |   |   |   |   |   |   |
| θy deg | 0.0534 | 0.0534 | 0.0534 | 0.1602 | 0.1918 | -0.085 | 0.0534 | 0.0534 |   |   |   |   |   |   |   |
| θz deg | 0.0008 | 0.0239 | -0.0199 | 0.0025 | 0.0193 | -0.0177 | 0.0592 | -0.0575 |   |   |   |   |   |   |   |
| Load on each isolator, axial, N (+ down, - is net lift) | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| Front left | 1310.87 | 57.3125 | 2436.52 | 3932.62 | 1824.2 | 797.55 | 1710.53 | 911.217 |   |   |   |   |   |   |   |
| Front right | 1401.07 | 2654.63 | 275.426 | 4203.22 | 1924.13 | 878.019 | 1001.42 | 1800.73 |   |   |   |   |   |   |   |
| Rear/housing left | 921.253 | -43.0247 | 1787.14 | 2763.76 | 399.322 | 1443.18 | 1228.68 | 613.825 |   |   |   |   |   |   |   |
| Rear/housing right | 990.637 | 1954.91 | 124.755 | 2971.91 | 476.191 | 1505.08 | 683.209 | 1298.06 |   |   |   |   |   |   |   |
| Sum of axial = weight x g factor | 4623.84 | 4623.84 | 4623.84 | 13871.5 | 4623.84 | 4623.84 | 4623.84 | 4623.84 |   |   |   |   |   |   |   |

… (60 more rows in the original file)

**Sheet: New**

| NEW: FS-240 with CM-20-45C, HS-255 with CM-40-55N |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six-degree-of-freedom rigid body on four isolators, rigid frame, no damping (HD-IG-29T 6.2). Change the yellow cells to try another arrangement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Arrangement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Engine bracket | Isolator | X mm | ±Y mm | Z seat mm | Hottest side °C | Frame plate top Z, mm |   |   |   |   |   |   |   |   |
| Front | FS-240 | CM-20-45C | 432 | 240 | 30 | 91 | -6 |   |   |   |   |   |   |   |   |
| Rear / housing | HS-255 | CM-40-55N | -48 | 255 | 50 | 66 | -7 |   |   |   |   |   |   |   |   |
| Speed held in gear, r/min | 758 | Firing Hz (2 per rev) |   | 25.2667 |   |   |   |   |   |   |   |   |   |   |   |
| Isolator | x from CG m | y m | z m | Axial static N/mm | Radial static N/mm | Dyn/stat | Axial dyn N/mm | Radial dyn N/mm | H0 mm |   |   |   |   |   |   |
| Front left | 0.4124 | 0.2521 | -0.0522 | 165 | 107 | 1.3 | 214.5 | 139.1 | 38 |   |   |   |   |   |   |
| Front right | 0.4124 | -0.2279 | -0.0522 | 165 | 107 | 1.3 | 214.5 | 139.1 | 38 |   |   |   |   |   |   |
| Rear/housing left | -0.0676 | 0.2671 | -0.0322 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| Rear/housing right | -0.0676 | -0.2429 | -0.0322 | 610 | 336 | 1.25 | 762.5 | 420 | 60 |   |   |   |   |   |   |
| 2  Stiffness matrix about the CG, DYNAMIC rates (natural frequencies). N/m, N, N·m/rad |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 1118200 | 0 | 0 | 0 | -41613.9 | -13573 |   |   |   |   |   |   |   |   |   |
| y | 0 | 1118200 | 0 | 41613.9 | 0 | 57894.5 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1954000 | 23718.2 | -73740.1 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 41613.9 | 23718.2 | 125794 | -895.078 | 4160.81 |   |   |   |   |   |   |   |   |   |
| pitch θy | -41613.9 | 0 | -73740.1 | -895.078 | 81556 | 505.121 |   |   |   |   |   |   |   |   |   |
| yaw θz | -13573 | 57894.5 | 0 | 4160.81 | 505.121 | 121958 |   |   |   |   |   |   |   |   |   |
| 3  Stiffness matrix about the CG, STATIC rates (load cases) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 886000 | 0 | 0 | 0 | -32844 | -10754.5 |   |   |   |   |   |   |   |   |   |
| y | 0 | 886000 | 0 | 32844 | 0 | 42785.8 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1550000 | 18814.3 | -53549 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 32844 | 18814.3 | 99849.3 | -649.993 | 3144.26 |   |   |   |   |   |   |   |   |   |
| pitch θy | -32844 | 0 | -53549 | -649.993 | 62977 | 398.669 |   |   |   |   |   |   |   |   |   |
| yaw θz | -10754.5 | 42785.8 | 0 | 3144.26 | 398.669 | 95616.5 |   |   |   |   |   |   |   |   |   |
| 4  Natural frequencies and where each mode carries its energy (section 6.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mode | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |   |   |   |
| Frequency, Hz | 5.1755 | 6.6053 | 7.7739 | 7.8464 | 10.2761 | 12.2957 |   |   |   |   |   |   |   |   |   |
| Energy in x | 0.0294 | 0.0061 | 0.3371 | 0.627 | 0.0004 | 0.0001 |   |   |   |   |   |   |   |   |   |
| Energy in y | 0.0001 | 0.1601 | 0.5611 | 0.2553 | 0.0016 | 0.0217 |   |   |   |   |   |   |   |   |   |
| Energy in z | 0.0163 | 0 | 0 | 0.0021 | 0.9649 | 0.0166 |   |   |   |   |   |   |   |   |   |
| Energy in roll θx | 0 | 0.0303 | 0.0345 | 0.0283 | 0.0137 | 0.8931 |   |   |   |   |   |   |   |   |   |
| Energy in pitch θy | 0.951 | 0.0049 | 0.0118 | 0.0147 | 0.0169 | 0.0006 |   |   |   |   |   |   |   |   |   |
| Energy in yaw θz | 0.0032 | 0.7985 | 0.0554 | 0.0724 | 0.0025 | 0.0679 |   |   |   |   |   |   |   |   |   |
| Check: largest \|K·φ - ω²·M·φ\| / \|K·φ\| | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Highest mode with 20 % or more in roll, Hz | 12.2957 | The firing disturbance is a torque about the crankshaft, so the direction that counts is roll. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5  Load cases (section 6.6), static rates. Forces on the power unit at its CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right | Inverse of static stiffness → |   |   |   |   |   |   |
| Fx N | 0 | 0 | 0 | 0 | 9247.67 | -9247.67 | 0 | 0 |   | 0 | -0 | 0 | -0 | 0 | 0 |
| Fy N | 0 | 0 | 0 | 0 | 0 | 0 | 4623.84 | -4623.84 |   | -0 | 0 | 0 | -0 | 0 | -0 |
| Fz N | -4623.84 | -4623.84 | -4623.84 | -13871.5 | -4623.84 | -4623.84 | -4623.84 | -4623.84 |   | 0 | 0 | 0 | -0 | 0 | 0 |
| Mx N·m | 0 | 1560.04 | -1400.85 | 0 | 0 | 0 | 0 | 0 |   | -0 | -0 | -0 | 0 | -0 | -0 |
| My N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | -0 | 0 | 0 |
| Mz N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | -0 | 0 | -0 | 0 | 0 |
| Displacement of CG from free height | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| ux mm | -0.099 | -0.1022 | -0.0961 | -0.2969 | 10.5653 | -10.7632 | -0.1276 | -0.0703 |   |   |   |   |   |   |   |
| uy mm | -0.0207 | -0.5958 | 0.4957 | -0.0621 | -0.078 | 0.0366 | 5.3753 | -5.4167 |   |   |   |   |   |   |   |
| uz mm | -3.0822 | -3.2746 | -2.9093 | -9.2465 | -2.8842 | -3.2801 | -3.0615 | -3.1029 |   |   |   |   |   |   |   |
| θx deg | 0.0327 | 0.9413 | -0.7832 | 0.0981 | 0.0316 | 0.0338 | -0.065 | 0.1303 |   |   |   |   |   |   |   |
| θy deg | -0.1528 | -0.1528 | -0.1528 | -0.4583 | 0.1751 | -0.4806 | -0.1528 | -0.1528 |   |   |   |   |   |   |   |
| θz deg | -0.0005 | -0.0157 | 0.0131 | -0.0016 | 0.0683 | -0.0694 | -0.1359 | 0.1348 |   |   |   |   |   |   |   |
| Load on each isolator, axial, N (+ down, - is net lift) | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| Front left | 303.404 | -324.56 | 867.29 | 910.212 | 660.865 | -54.0572 | 370.901 | 235.907 |   |   |   |   |   |   |   |
| Front right | 348.588 | 976.552 | -215.298 | 1045.76 | 704.542 | -7.3654 | 281.091 | 416.085 |   |   |   |   |   |   |   |
| Rear/housing left | 1897.18 | -569.483 | 4112.14 | 5691.54 | 1543.43 | 2250.93 | 2162.31 | 1632.05 |   |   |   |   |   |   |   |
| Rear/housing right | 2074.66 | 4541.33 | -140.297 | 6223.99 | 1715 | 2434.33 | 1809.54 | 2339.79 |   |   |   |   |   |   |   |
| Sum of axial = weight x g factor | 4623.84 | 4623.84 | 4623.84 | 13871.5 | 4623.84 | 4623.84 | 4623.84 | 4623.84 |   |   |   |   |   |   |   |

… (60 more rows in the original file)

**Sheet: CheckAny**

| Scratch case, preset to the closeout CM-40-45N at the NEW housing position |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six-degree-of-freedom rigid body on four isolators, rigid frame, no damping (HD-IG-29T 6.2). Change the yellow cells to try another arrangement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  Arrangement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Engine bracket | Isolator | X mm | ±Y mm | Z seat mm | Hottest side °C | Frame plate top Z, mm |   |   |   |   |   |   |   |   |
| Front | FS-240 | CM-20-45C | 432 | 240 | 30 | 91 | -6 |   |   |   |   |   |   |   |   |
| Rear / housing | HS-255 | CM-40-45N | -48 | 255 | 50 | 66 | -7 |   |   |   |   |   |   |   |   |
| Speed held in gear, r/min | 758 | Firing Hz (2 per rev) |   | 25.2667 |   |   |   |   |   |   |   |   |   |   |   |
| Isolator | x from CG m | y m | z m | Axial static N/mm | Radial static N/mm | Dyn/stat | Axial dyn N/mm | Radial dyn N/mm | H0 mm |   |   |   |   |   |   |
| Front left | 0.4124 | 0.2521 | -0.0522 | 165 | 107 | 1.3 | 214.5 | 139.1 | 38 |   |   |   |   |   |   |
| Front right | 0.4124 | -0.2279 | -0.0522 | 165 | 107 | 1.3 | 214.5 | 139.1 | 38 |   |   |   |   |   |   |
| Rear/housing left | -0.0676 | 0.2671 | -0.0322 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| Rear/housing right | -0.0676 | -0.2429 | -0.0322 | 430 | 236 | 1.15 | 494.5 | 271.4 | 60 |   |   |   |   |   |   |
| 2  Stiffness matrix about the CG, DYNAMIC rates (natural frequencies). N/m, N, N·m/rad |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 821000 | 0 | 0 | 0 | -32032.4 | -9965.53 |   |   |   |   |   |   |   |   |   |
| y | 0 | 821000 | 0 | 32032.4 | 0 | 77998.8 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1418000 | 17212.1 | -109998 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 32032.4 | 17212.1 | 90552.4 | -1335.19 | 4808.96 |   |   |   |   |   |   |   |   |   |
| pitch θy | -32032.4 | 0 | -109998 | -1335.19 | 78794.4 | 388.818 |   |   |   |   |   |   |   |   |   |
| yaw θz | -9965.53 | 77998.8 | 0 | 4808.96 | 388.818 | 101229 |   |   |   |   |   |   |   |   |   |
| 3  Stiffness matrix about the CG, STATIC rates (load cases) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | x | y | z | roll θx | pitch θy | yaw θz |   |   |   |   |   |   |   |   |   |
| x | 686000 | 0 | 0 | 0 | -26396.1 | -8326.86 |   |   |   |   |   |   |   |   |   |
| y | 0 | 686000 | 0 | 26396.1 | 0 | 56315 |   |   |   |   |   |   |   |   |   |
| z | 0 | 0 | 1190000 | 14444.6 | -77901.5 | 0 |   |   |   |   |   |   |   |   |   |
| roll θx | 0 | 26396.1 | 14444.6 | 76179.4 | -945.59 | 3580.43 |   |   |   |   |   |   |   |   |   |
| pitch θy | -26396.1 | 0 | -77901.5 | -945.59 | 61121.8 | 320.404 |   |   |   |   |   |   |   |   |   |
| yaw θz | -8326.86 | 56315 | 0 | 3580.43 | 320.404 | 81666.8 |   |   |   |   |   |   |   |   |   |
| 4  Natural frequencies and where each mode carries its energy (section 6.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mode | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |   |   |   |
| Frequency, Hz | 4.7784 | 5.534 | 6.7 | 6.9884 | 8.9478 | 10.5865 |   |   |   |   |   |   |   |   |   |
| Energy in x | 0.0401 | 0.0025 | 0.9348 | 0.0213 | 0.0014 | 0 |   |   |   |   |   |   |   |   |   |
| Energy in y | 0.0011 | 0.3815 | 0.0238 | 0.5553 | 0.0028 | 0.0356 |   |   |   |   |   |   |   |   |   |
| Energy in z | 0.0721 | 0.0008 | 0.0071 | 0.0015 | 0.9005 | 0.0181 |   |   |   |   |   |   |   |   |   |
| Energy in roll θx | 0.0002 | 0.0144 | 0.0011 | 0.1279 | 0.014 | 0.8424 |   |   |   |   |   |   |   |   |   |
| Energy in pitch θy | 0.8804 | 0.0082 | 0.0324 | -0 | 0.077 | 0.0021 |   |   |   |   |   |   |   |   |   |
| Energy in yaw θz | 0.0062 | 0.5927 | 0.0009 | 0.294 | 0.0043 | 0.1019 |   |   |   |   |   |   |   |   |   |
| Check: largest \|K·φ - ω²·M·φ\| / \|K·φ\| | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Highest mode with 20 % or more in roll, Hz | 10.5865 | The firing disturbance is a torque about the crankshaft, so the direction that counts is roll. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5  Load cases (section 6.6), static rates. Forces on the power unit at its CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right | Inverse of static stiffness → |   |   |   |   |   |   |
| Fx N | 0 | 0 | 0 | 0 | 9247.67 | -9247.67 | 0 | 0 |   | 0 | -0 | 0 | -0 | 0 | 0 |
| Fy N | 0 | 0 | 0 | 0 | 0 | 0 | 4623.84 | -4623.84 |   | -0 | 0 | 0 | -0 | 0 | -0 |
| Fz N | -4623.84 | -4623.84 | -4623.84 | -13871.5 | -4623.84 | -4623.84 | -4623.84 | -4623.84 |   | 0 | 0 | 0 | -0 | 0 | 0 |
| Mx N·m | 0 | 1560.04 | -1400.85 | 0 | 0 | 0 | 0 | 0 |   | -0 | -0 | -0 | 0 | -0 | -0 |
| My N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | -0 | 0 | 0 |
| Mz N·m | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 | -0 | 0 | -0 | 0 | 0 |
| Displacement of CG from free height | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| ux mm | -0.2119 | -0.2165 | -0.2077 | -0.6357 | 13.5353 | -13.9591 | -0.2713 | -0.1525 |   |   |   |   |   |   |   |
| uy mm | -0.0277 | -0.7971 | 0.6632 | -0.083 | -0.1464 | 0.0911 | 7.2019 | -7.2573 |   |   |   |   |   |   |   |
| uz mm | -4.2549 | -4.5075 | -4.0281 | -12.7647 | -3.8311 | -4.6787 | -4.2272 | -4.2826 |   |   |   |   |   |   |   |
| θx deg | 0.0429 | 1.2353 | -1.0278 | 0.1287 | 0.0413 | 0.0445 | -0.0878 | 0.1736 |   |   |   |   |   |   |   |
| θy deg | -0.3153 | -0.3153 | -0.3153 | -0.9459 | 0.0554 | -0.6859 | -0.3153 | -0.3153 |   |   |   |   |   |   |   |
| θz deg | -0.0008 | -0.0227 | 0.0189 | -0.0024 | 0.0828 | -0.0844 | -0.281 | 0.2795 |   |   |   |   |   |   |   |
| Load on each isolator, axial, N (+ down, - is net lift) | A  1 g dead | B  fwd torque | C  rev torque | D  3 g down | E+ fore | E- aft | F+ left | F- right |   |   |   |   |   |   |   |
| Front left | 296.504 | -527.608 | 1036.52 | 889.513 | 667.858 | -74.8494 | 386.808 | 206.201 |   |   |   |   |   |   |   |
| Front right | 355.802 | 1179.91 | -384.217 | 1067.41 | 724.977 | -13.3725 | 265.499 | 446.106 |   |   |   |   |   |   |   |
| Rear/housing left | 1903.67 | -378.25 | 3952.74 | 5711 | 1536.42 | 2270.92 | 2153.71 | 1653.62 |   |   |   |   |   |   |   |
| Rear/housing right | 2067.86 | 4349.78 | 18.7917 | 6203.58 | 1694.58 | 2441.14 | 1817.82 | 2317.91 |   |   |   |   |   |   |   |
| Sum of axial = weight x g factor | 4623.84 | 4623.84 | 4623.84 | 13871.5 | 4623.84 | 4623.84 | 4623.84 | 4623.84 |   |   |   |   |   |   |   |

… (60 more rows in the original file)

**Sheet: Floor**

| Floor vibration at main order (two per rev) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The floor follows the roll torque that gets through the isolators. Calibrated on Deepa's eight steady points, then applied to the new roll mode. |   |   |   |   |   |   |   |   |   |   |   |
| Survey point | r/min held | Firing Hz | Floor, main order mm/s rms | Firing / roll mode (as built) | Transmission of roll torque, 1/(ratio²-1) | Floor / transmission | Fitted floor mm/s |   |   |   |   |
| 750 neutral | 750 | 25 | 5.6 | 1.1774 | 2.5895 | 2.1626 | 5.6246 |   |   |   |   |
| 750 in gear | 710 | 23.6667 | 8.4 | 1.1146 | 4.1277 | 2.035 | 8.9659 |   |   |   |   |
| 800 neutral | 801 | 26.7 | 3.8 | 1.2574 | 1.7208 | 2.2082 | 3.7379 |   |   |   |   |
| 800 in gear | 758 | 25.2667 | 5.1 | 1.1899 | 2.4044 | 2.1211 | 5.2226 |   |   |   |   |
| 850 neutral | 850 | 28.3333 | 2.8 | 1.3343 | 1.2813 | 2.1853 | 2.7831 |   |   |   |   |
| 850 in gear | 806 | 26.8667 | 3.6 | 1.2653 | 1.6641 | 2.1633 | 3.6147 |   |   |   |   |
| 900 neutral | 899 | 29.9667 | 2.3 | 1.4113 | 1.0084 | 2.2808 | 2.1904 |   |   |   |   |
| 900 in gear | 853 | 28.4333 | 2.8 | 1.3391 | 1.2609 | 2.2206 | 2.7389 |   |   |   |   |
| Mean / lowest / highest |   |   |   |   |   | 2.1721 | 2.035 | 2.2808 |   |   |   |
| The constant holds within about ±6 % over 710 to 899 r/min while the floor level changes by a factor of 3.7, so roll torque is what shakes the floor. |   |   |   |   |   |   |   |   |   |   |   |
| Prediction, in gear, brakes on | r/min held | Roll mode Hz | Ratio | Transmission | Floor mm/s rms | Floor if estimate is low by half (x2) | Limit 1.5 |   |   |   |   |
| New mounting, 800 setting | 758 | 12.2957 | 2.0549 | 0.3103 | 0.674 | 1.348 | PASS |   |   |   |   |
| New mounting, 750 setting | 710 | 12.2957 | 1.9248 | 0.3697 | 0.8031 | 1.6061 | PASS |   |   |   |   |
| Old brackets + CM-40-45N, 750 | 710 | 17.0964 | 1.3843 | 1.0913 | 2.3705 | 4.741 | FAIL |   |   |   |   |
| Old brackets + CM-40-45N, 800 | 758 | 17.0964 | 1.4779 | 0.8445 | 1.8343 | 3.6686 | FAIL |   |   |   |   |
| As built, 750 (measured 8.4) | 710 | 21.2339 | 1.1146 | 4.1277 | 8.9659 | 17.9319 | FAIL |   |   |   |   |
| As built, 800 (measured 5.1) | 758 | 21.2339 | 1.1899 | 2.4044 | 5.2226 | 10.4452 | FAIL |   |   |   |   |
| How well the as-built model matches what Deepa measured |   |   |   |   |   |   |   |   |   |   |   |
| Mode | Calculated Hz | Measured Hz | Difference | Measured how |   |   |   |   |   |   |   |
| Sideways | 9.0486 | 9.1 | -0.0056 | Tap test, block low on the side |   |   |   |   |   |   |   |
| Fore and aft | 9.3012 | 9.3 | 0.0001 | Tap test, crank pulley |   |   |   |   |   |   |   |
| Up and down | 12.4228 | 12.4 | 0.0018 | Tap test, top of flywheel housing |   |   |   |   |   |   |   |
| Coupled yaw / roll | 15.9144 | 15.8 | 0.0072 | Coastdown, small hump in rocker lateral at about 473 to 476 r/min (two per rev) |   |   |   |   |   |   |   |
| Roll | 21.2339 | 21.2 | 0.0016 | Coastdown, floor peak at 633, rocker lateral peak at 641 r/min (two per rev) |   |   |   |   |   |   |   |
| The tap test never hit the roll mode: nobody tapped in roll. 12.4 Hz is real, but it is the up-and-down mode and the firing pulses do not push that way. |   |   |   |   |   |   |   |   |   |   |   |
| First order (once per rev) |   |   |   |   |   |   |   |   |   |   |   |
| With the new mounting the roll mode (Hz) is |   |   | 12.2957 |   |   |   |   |   |   |   |   |
| and once per rev in gear at the 800 setting (Hz) is |   |   | 12.6333 |   |   |   |   |   |   |   |   |
| These nearly coincide. Measured first order is flat at about 0.3 mm/s through every as-built mode it crossed, and the cylinder balance is within 3 %, so it should stay small. |   |   |   |   |   |   |   |   |   |   |   |
| A weak injector would show up on the floor sooner than it does now. Include the once-per-rev reading in the Unit 01 acceptance run. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Raw coastdown, run 3, behind the chart |   |   |
|   |   |   |   |   |   |   |   |   | r/min | Firing Hz | Floor, 2 per rev mm/s |
|   |   |   |   |   |   |   |   |   | 900 | 30 | 2.25 |
|   |   |   |   |   |   |   |   |   | 895 | 29.8333 | 2.26 |
|   |   |   |   |   |   |   |   |   | 892 | 29.7333 | 2.27 |
|   |   |   |   |   |   |   |   |   | 889 | 29.6333 | 2.35 |
|   |   |   |   |   |   |   |   |   | 883 | 29.4333 | 2.4 |
|   |   |   |   |   |   |   |   |   | 880 | 29.3333 | 2.54 |
|   |   |   |   |   |   |   |   |   | 875 | 29.1667 | 2.39 |
|   |   |   |   |   |   |   |   |   | 871 | 29.0333 | 2.53 |
|   |   |   |   |   |   |   |   |   | 867 | 28.9 | 2.64 |
|   |   |   |   |   |   |   |   |   | 865 | 28.8333 | 2.6 |
|   |   |   |   |   |   |   |   |   | 861 | 28.7 | 2.69 |
|   |   |   |   |   |   |   |   |   | 857 | 28.5667 | 2.83 |
|   |   |   |   |   |   |   |   |   | 853 | 28.4333 | 2.84 |
|   |   |   |   |   |   |   |   |   | 849 | 28.3 | 2.93 |
|   |   |   |   |   |   |   |   |   | 843 | 28.1 | 2.99 |
|   |   |   |   |   |   |   |   |   | 840 | 28 | 3 |
|   |   |   |   |   |   |   |   |   | 837 | 27.9 | 2.97 |
|   |   |   |   |   |   |   |   |   | 832 | 27.7333 | 3.25 |
|   |   |   |   |   |   |   |   |   | 828 | 27.6 | 3.22 |
|   |   |   |   |   |   |   |   |   | 825 | 27.5 | 3.33 |
|   |   |   |   |   |   |   |   |   | 820 | 27.3333 | 3.29 |
|   |   |   |   |   |   |   |   |   | 815 | 27.1667 | 3.56 |
|   |   |   |   |   |   |   |   |   | 813 | 27.1 | 3.61 |
|   |   |   |   |   |   |   |   |   | 808 | 26.9333 | 3.57 |
|   |   |   |   |   |   |   |   |   | 805 | 26.8333 | 3.57 |

… (96 more rows in the original file)

(1 chart on this sheet)

**Sheet: Duty\_Temp**

| Duty counts and temperatures |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Which rating applies, and which rubber. |   |   |   |   |   |   |
| Shift | Engine h | Stalls, forward | Stalls, reverse | Vertical peak g | Fore-aft peak g | Remark |
| 06-Jul night | 8.6 | 171 | 22 | 2.1 | 1.2 |   |
| 07-Jul night | 9.1 | 188 | 17 | 2.3 | 1.6 |   |
| 08-Jul day | 6.4 | 104 | 19 | 1.8 | 1.4 | Rain |
| 09-Jul night | 9.4 | 206 | 24 | 2.6 | 2 | Coupled hard to a 4-dolly train |
| 10-Jul night | 8.9 | 179 | 20 | 2.2 | 1.7 |   |
| Total / peak | 42.4 | 848 | 102 | 2.6 | 2 |   |
| Per engine hour |   | 20 | 2.4057 |   |   |   |
| Over the 4,000 h interval |   | 80000 | 9622.64 |   |   |   |
| Rating used |   | Repeated | Repeated |   |   |   |
| Reverse comes out just under 10,000. One busier week would put it over, so it is treated as repeated too (anything above 80 % of the threshold). |   |   |   |   |   |   |
| Shocks (D, E, F): the logger gives one peak per shift, not counts. To reach 10,000 in 4,000 h they would have to happen 2.5 times every engine hour at full value, so they are taken as occasional. |   |   |   |   |   |   |
| Temperature against rubber compound |   |   |   |   |   |   |
| Station | Right °C | Left °C | N limit | C limit | Compound needed | Note |
| Existing front, Y = ±390 | 79 | 54 | 75 | 100 | C only | 79 °C on natural rubber. This is the isolator that split |
| FS-240 front | 91 | 61 | 75 | 100 | C only | Section 6.9 wants the same part both sides, so C goes on the left as well |
| HS-255 housing | 66 | 57 | 75 | 100 | N or C | 9 °C margin on natural rubber |
| Existing rear | 55 | 52 | 75 | 100 | N or C |   |
| Measured at 36 °C ambient. At 41 °C ambient expect about 5 °C more: front right near 96 °C (limit 100), housing right near 71 °C (limit 75). |   |   |   |   |   |   |
| Why the isolator tore at 310 h: not torque. Case B load on it was about half its repeated rating (AsBuilt, row 77). It ran 4 °C over the limit for natural rubber and worked next to a resonance every time the tractor idled in gear. |   |   |   |   |   |   |

**Sheet: Options**

| All arrangements tried |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VALUES, not formulas: one run of the same calculation for every combination. To check any row live, type its brackets and isolators into sheet CheckAny. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fronts: existing ±390 position, FS-240, FS-290, FS-340. Housing: HS-255, HS-305, HS-355. Each station with all 18 CM isolators = 3,888 combinations. Keeping the transmission isolators is ruled out separately: see section 6.5 on Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 291 combinations separate at the 750 setting (710 r/min held). Every one of them overloads an isolator, moves too far, or is too soft. None passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 481 separate at the 800 setting (758 r/min held). They are all listed below. Two pass everything, including temperature. The one with CM-40-55N is chosen: more margin, and it is on the shelf. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Front bracket | Front isolator | Housing bracket | Housing isolator | Roll mode Hz | Firing / roll at 710 | Firing / roll at 758 | Lowest mode Hz | Worst B/C load share | Exhaust B/C mm | Exhaust D/E/F mm | Fan to core gap mm | Verdict | Why not |
| FS-240 | CM-20-45C | HS-255 | CM-40-55N | 12.3 | 1.92 | 2.05 | 5.18 | 0.91 | 6.3 | 12.5 | 10.6 | PASS |   |
| FS-240 | CM-20-45C | HS-255 | CM-30-65N | 12.53 | 1.89 | 2.02 | 5.21 | 0.95 | 6.8 | 12.7 | 10.4 | PASS |   |
| FS-240 | CM-20-45N | HS-255 | CM-40-55N | 12.11 | 1.95 | 2.09 | 4.95 | 0.91 | 6.3 | 12.5 | 10.6 | FAIL | natural rubber too hot |
| FS-240 | CM-20-45N | HS-255 | CM-30-65N | 12.35 | 1.92 | 2.05 | 4.98 | 0.95 | 6.8 | 12.7 | 10.4 | FAIL | natural rubber too hot |
| FS-290 | CM-20-45N | HS-255 | CM-40-55N | 12.56 | 1.88 | 2.01 | 4.95 | 0.87 | 5.8 | 12.5 | 10.6 | FAIL | natural rubber too hot |
| FS-290 | CM-30-45C | HS-255 | CM-40-45N | 12.5 | 1.89 | 2.02 | 5.32 | 1.07 | 6.1 | 13.4 | 9.7 | FAIL | housing right 3734 N &gt; 3500 N, forward torque; fan to core 9.7 mm |
| FS-290 | CM-20-45C | HS-255 | CM-40-45C | 11.56 | 2.05 | 2.18 | 4.91 | 1.17 | 7.4 | 15.8 | 7.3 | FAIL | housing right 4103 N &gt; 3500 N, forward torque; housing left 3747 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-240 | CM-30-45C | HS-255 | CM-40-45N | 11.7 | 2.02 | 2.16 | 5.32 | 1.15 | 7.1 | 13.5 | 9.7 | FAIL | housing right 4021 N &gt; 3500 N, forward torque; housing left 3679 N &gt; 3500 N, reverse torque; fan to core 9.7 mm |
| FS-240 | CM-20-55C | HS-255 | CM-40-45N | 11.71 | 2.02 | 2.16 | 5.29 | 1.18 | 7.4 | 13.8 | 9.3 | FAIL | housing right 4120 N &gt; 3500 N, forward torque; housing left 3761 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-240 | CM-30-45C | HS-255 | CM-40-45C | 12.08 | 1.96 | 2.09 | 5.53 | 1.15 | 7.1 | 13.5 | 9.7 | FAIL | housing right 4021 N &gt; 3500 N, forward torque; housing left 3679 N &gt; 3500 N, reverse torque; fan to core 9.7 mm |
| FS-240 | CM-20-55C | HS-255 | CM-40-45C | 12.08 | 1.96 | 2.09 | 5.5 | 1.18 | 7.4 | 13.8 | 9.3 | FAIL | housing right 4120 N &gt; 3500 N, forward torque; housing left 3761 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-290 | CM-30-45N | HS-255 | CM-40-45N | 12.1 | 1.96 | 2.09 | 5.21 | 1.07 | 6.1 | 13.4 | 9.7 | FAIL | natural rubber too hot; housing right 3734 N &gt; 3500 N, forward torque; fan to core 9.7 mm |
| FS-340 | CM-20-45C | HS-255 | CM-40-45C | 12.19 | 1.94 | 2.07 | 4.91 | 1.11 | 6.6 | 15.8 | 7.3 | FAIL | housing right 3869 N &gt; 3500 N, forward torque; housing left 3553 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-240 | CM-20-45C | HS-305 | CM-40-45C | 12.47 | 1.9 | 2.03 | 4.91 | 1.18 | 6.2 | 15.8 | 7.3 | FAIL | housing right 4126 N &gt; 3500 N, forward torque; housing left 3766 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-290 | CM-30-45N | HS-255 | CM-40-45C | 12.48 | 1.9 | 2.03 | 5.4 | 1.07 | 6.1 | 13.4 | 9.7 | FAIL | natural rubber too hot; housing right 3734 N &gt; 3500 N, forward torque; fan to core 9.7 mm |
| FS-290 | CM-20-55C | HS-255 | CM-40-45N | 12.48 | 1.9 | 2.02 | 5.3 | 1.1 | 6.5 | 13.8 | 9.3 | FAIL | housing right 3841 N &gt; 3500 N, forward torque; housing left 3530 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-240 | CM-20-45C | HS-255 | CM-40-45C | 11.02 | 2.15 | 2.29 | 4.91 | 1.24 | 8.2 | 15.8 | 7.3 | FAIL | housing right 4350 N &gt; 3500 N, forward torque; exhaust moves 8.2 mm (forward torque); housing left 3953 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-290 | CM-20-45C | HS-255 | CM-40-45N | 11.15 | 2.12 | 2.27 | 4.78 | 1.17 | 7.4 | 15.8 | 7.3 | FAIL | lowest mode under 4.9 Hz; housing right 4103 N &gt; 3500 N, forward torque; housing left 3747 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-240 | CM-20-55N | HS-255 | CM-40-45N | 11.3 | 2.09 | 2.24 | 5.15 | 1.18 | 7.4 | 13.8 | 9.3 | FAIL | natural rubber too hot; housing right 4120 N &gt; 3500 N, forward torque; housing left 3761 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-240 | CM-30-45N | HS-255 | CM-40-45N | 11.36 | 2.08 | 2.22 | 5.2 | 1.15 | 7.1 | 13.5 | 9.7 | FAIL | natural rubber too hot; housing right 4021 N &gt; 3500 N, forward torque; housing left 3679 N &gt; 3500 N, reverse torque; fan to core 9.7 mm |
| FS-240 | CM-20-55N | HS-255 | CM-40-45C | 11.69 | 2.02 | 2.16 | 5.33 | 1.18 | 7.4 | 13.8 | 9.3 | FAIL | natural rubber too hot; housing right 4120 N &gt; 3500 N, forward torque; housing left 3761 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-240 | CM-30-45N | HS-255 | CM-40-45C | 11.75 | 2.01 | 2.15 | 5.39 | 1.15 | 7.1 | 13.5 | 9.7 | FAIL | natural rubber too hot; housing right 4021 N &gt; 3500 N, forward torque; housing left 3679 N &gt; 3500 N, reverse torque; fan to core 9.7 mm |
| FS-340 | CM-20-45C | HS-255 | CM-40-45N | 11.8 | 2.01 | 2.14 | 4.78 | 1.11 | 6.6 | 15.8 | 7.3 | FAIL | lowest mode under 4.9 Hz; housing right 3869 N &gt; 3500 N, forward torque; housing left 3553 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-240 | CM-20-45C | HS-305 | CM-40-45N | 11.92 | 1.99 | 2.12 | 4.78 | 1.18 | 6.2 | 15.8 | 7.3 | FAIL | lowest mode under 4.9 Hz; housing right 4126 N &gt; 3500 N, forward torque; housing left 3766 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-290 | CM-20-55N | HS-255 | CM-40-45N | 12 | 1.97 | 2.11 | 5.15 | 1.1 | 6.5 | 13.8 | 9.3 | FAIL | natural rubber too hot; housing right 3841 N &gt; 3500 N, forward torque; housing left 3530 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-290 | CM-20-55N | HS-255 | CM-40-45C | 12.38 | 1.91 | 2.04 | 5.33 | 1.1 | 6.5 | 13.8 | 9.3 | FAIL | natural rubber too hot; housing right 3841 N &gt; 3500 N, forward torque; housing left 3530 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-290 | CM-20-45C | HS-305 | CM-40-45N | 12.44 | 1.9 | 2.03 | 4.78 | 1.13 | 5.7 | 15.8 | 7.3 | FAIL | lowest mode under 4.9 Hz; housing right 3952 N &gt; 3500 N, forward torque; housing left 3622 N &gt; 3500 N, reverse torque; fan to core 7.3 mm |
| FS-240 | CM-20-55N | HS-305 | CM-40-45N | 12.52 | 1.89 | 2.02 | 5.15 | 1.13 | 5.8 | 13.8 | 9.3 | FAIL | natural rubber too hot; housing right 3964 N &gt; 3500 N, forward torque; housing left 3632 N &gt; 3500 N, reverse torque; fan to core 9.3 mm |
| FS-240 | CM-30-45N | HS-305 | CM-40-45N | 12.58 | 1.88 | 2.01 | 5.21 | 1.11 | 5.6 | 13.4 | 9.7 | FAIL | natural rubber too hot; housing right 3892 N &gt; 3500 N, forward torque; housing left 3572 N &gt; 3500 N, reverse torque; fan to core 9.7 mm |
| FS-240 | CM-20-45C | HS-255 | CM-40-45N | 10.59 | 2.24 | 2.39 | 4.78 | 1.24 | 8.2 | 15.8 | 7.3 | FAIL | lowest mode under 4.9 Hz; housing right 4350 N &gt; 3500 N, forward torque; exhaust moves 8.2 mm (forward torque); housing left 3953 N &gt; 3500 N, reverse torque; +1 more |
| FS-290 | CM-20-45N | HS-255 | CM-40-45N | 10.88 | 2.18 | 2.32 | 4.62 | 1.17 | 7.4 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4103 N &gt; 3500 N, forward torque; housing left 3747 N &gt; 3500 N, reverse torque; +1 more |
| FS-290 | CM-20-45N | HS-255 | CM-40-45C | 11.3 | 2.09 | 2.24 | 4.72 | 1.17 | 7.4 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4103 N &gt; 3500 N, forward torque; housing left 3747 N &gt; 3500 N, reverse torque; +1 more |
| FS-340 | CM-20-45N | HS-255 | CM-40-45N | 11.47 | 2.06 | 2.2 | 4.62 | 1.11 | 6.6 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 3869 N &gt; 3500 N, forward torque; housing left 3553 N &gt; 3500 N, reverse torque; +1 more |
| FS-240 | CM-20-45N | HS-305 | CM-40-45N | 11.73 | 2.02 | 2.15 | 4.62 | 1.18 | 6.2 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4126 N &gt; 3500 N, forward torque; housing left 3766 N &gt; 3500 N, reverse torque; +1 more |
| FS-340 | CM-20-45N | HS-255 | CM-40-45C | 11.87 | 1.99 | 2.13 | 4.72 | 1.11 | 6.6 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 3869 N &gt; 3500 N, forward torque; housing left 3553 N &gt; 3500 N, reverse torque; +1 more |
| FS-290 | CM-20-45N | HS-305 | CM-40-45N | 12.2 | 1.94 | 2.07 | 4.62 | 1.13 | 5.7 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 3952 N &gt; 3500 N, forward torque; housing left 3622 N &gt; 3500 N, reverse torque; +1 more |
| FS-240 | CM-20-45N | HS-305 | CM-40-45C | 12.29 | 1.92 | 2.06 | 4.72 | 1.18 | 6.2 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4126 N &gt; 3500 N, forward torque; housing left 3766 N &gt; 3500 N, reverse torque; +1 more |
| Existing | CM-20-45C | HS-255 | CM-40-45N | 12.61 | 1.88 | 2 | 4.77 | 1.04 | 5.9 | 16.1 | 6.9 | FAIL | lowest mode under 4.9 Hz; housing right 3652 N &gt; 3500 N, forward torque; exhaust moves 16.1 mm (2 g fore); fan to core 6.9 mm; +1 more |
| FS-240 | CM-20-45N | HS-255 | CM-40-45N | 10.36 | 2.28 | 2.44 | 4.61 | 1.24 | 8.2 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4350 N &gt; 3500 N, forward torque; exhaust moves 8.2 mm (forward torque); +2 more |
| FS-240 | CM-20-45N | HS-255 | CM-40-45C | 10.81 | 2.19 | 2.34 | 4.72 | 1.24 | 8.2 | 15.8 | 7.3 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 4350 N &gt; 3500 N, forward torque; exhaust moves 8.2 mm (forward torque); +2 more |
| Existing | CM-20-45N | HS-255 | CM-40-45N | 12.21 | 1.94 | 2.07 | 4.61 | 1.04 | 5.9 | 16.1 | 6.9 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 3652 N &gt; 3500 N, forward torque; exhaust moves 16.1 mm (2 g fore); +2 more |
| Existing | CM-20-45N | HS-255 | CM-40-45C | 12.59 | 1.88 | 2.01 | 4.72 | 1.04 | 5.9 | 16.1 | 6.9 | FAIL | natural rubber too hot; lowest mode under 4.9 Hz; housing right 3652 N &gt; 3500 N, forward torque; exhaust moves 16.1 mm (2 g fore); +2 more |
| FS-240 | CM-30-45C | HS-255 | CM-30-55N | 11.64 | 2.03 | 2.17 | 5.28 | 1.19 | 7.6 | 13.7 | 9.4 | FAIL | housing left 1918 N &gt; 1850 N, dead load; housing right 2053 N &gt; 1850 N, dead load; housing right 3939 N &gt; 3300 N, forward torque; housing left 3611 N &gt; 3300 N, reverse torque; +3 more |
| FS-240 | CM-30-45C | HS-255 | CM-30-55C | 12.1 | 1.96 | 2.09 | 5.54 | 1.19 | 7.6 | 13.7 | 9.4 | FAIL | housing left 1918 N &gt; 1850 N, dead load; housing right 2053 N &gt; 1850 N, dead load; housing right 3939 N &gt; 3300 N, forward torque; housing left 3611 N &gt; 3300 N, reverse torque; +3 more |
| FS-290 | CM-20-55C | HS-255 | CM-30-55N | 12.42 | 1.9 | 2.03 | 5.25 | 1.14 | 6.9 | 14.1 | 9 | FAIL | housing left 1924 N &gt; 1850 N, dead load; housing right 2047 N &gt; 1850 N, dead load; housing right 3756 N &gt; 3300 N, forward torque; housing left 3458 N &gt; 3300 N, reverse torque; +3 more |
| FS-290 | CM-30-45C | HS-255 | CM-30-55N | 12.44 | 1.9 | 2.03 | 5.28 | 1.1 | 6.5 | 13.7 | 9.4 | FAIL | housing left 1928 N &gt; 1850 N, dead load; housing right 2043 N &gt; 1850 N, dead load; housing right 3646 N &gt; 3300 N, forward torque; housing left 3367 N &gt; 3300 N, reverse torque; +3 more |
| FS-290 | CM-20-55C | HS-255 | CM-20-65N | 12.47 | 1.9 | 2.03 | 5.27 | 1.3 | 7.4 | 14.6 | 8.5 | FAIL | housing left 1928 N &gt; 1450 N, dead load; housing right 2043 N &gt; 1450 N, dead load; housing right 3646 N &gt; 2800 N, forward torque; housing left 3367 N &gt; 2800 N, reverse torque; +3 more |
| FS-290 | CM-30-45C | HS-255 | CM-20-65N | 12.48 | 1.9 | 2.02 | 5.3 | 1.26 | 6.9 | 14.2 | 8.9 | FAIL | housing left 1931 N &gt; 1450 N, dead load; housing right 2039 N &gt; 1450 N, dead load; housing right 3536 N &gt; 2800 N, forward torque; housing left 3276 N &gt; 2800 N, reverse torque; +3 more |
| FS-240 | CM-30-45N | HS-255 | CM-30-55N | 11.3 | 2.09 | 2.24 | 5.17 | 1.19 | 7.6 | 13.7 | 9.4 | FAIL | natural rubber too hot; housing left 1918 N &gt; 1850 N, dead load; housing right 2053 N &gt; 1850 N, dead load; housing right 3939 N &gt; 3300 N, forward torque; +4 more |
| FS-240 | CM-20-55C | HS-255 | CM-30-55N | 11.66 | 2.03 | 2.17 | 5.25 | 1.22 | 8 | 14.1 | 9 | FAIL | housing left 1914 N &gt; 1850 N, dead load; housing right 2057 N &gt; 1850 N, dead load; housing right 4041 N &gt; 3300 N, forward torque; exhaust moves 8.0 mm (forward torque); +4 more |
| FS-240 | CM-30-45C | HS-255 | CM-20-65N | 11.7 | 2.02 | 2.16 | 5.3 | 1.37 | 8.3 | 14.2 | 8.9 | FAIL | housing left 1921 N &gt; 1450 N, dead load; housing right 2050 N &gt; 1450 N, dead load; housing right 3833 N &gt; 2800 N, forward torque; exhaust moves 8.3 mm (forward torque); +4 more |
| FS-240 | CM-20-55C | HS-255 | CM-20-65N | 11.71 | 2.02 | 2.16 | 5.27 | 1.41 | 8.7 | 14.6 | 8.5 | FAIL | housing left 1918 N &gt; 1450 N, dead load; housing right 2053 N &gt; 1450 N, dead load; housing right 3939 N &gt; 2800 N, forward torque; exhaust moves 8.7 mm (forward torque); +4 more |
| FS-240 | CM-30-45N | HS-255 | CM-30-55C | 11.77 | 2.01 | 2.15 | 5.4 | 1.19 | 7.6 | 13.7 | 9.4 | FAIL | natural rubber too hot; housing left 1918 N &gt; 1850 N, dead load; housing right 2053 N &gt; 1850 N, dead load; housing right 3939 N &gt; 3300 N, forward torque; +4 more |
| FS-290 | CM-20-55N | HS-255 | CM-30-55N | 11.94 | 1.98 | 2.12 | 5.11 | 1.14 | 6.9 | 14.1 | 9 | FAIL | natural rubber too hot; housing left 1924 N &gt; 1850 N, dead load; housing right 2047 N &gt; 1850 N, dead load; housing right 3756 N &gt; 3300 N, forward torque; +4 more |

… (427 more rows in the original file)

**Sheet: Sensitivity**

| What happens if the numbers are a little off |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| VALUES, not formulas, from the same calculation with one thing changed at a time. New mounting. |   |   |   |   |   |   |   |
| Change | Roll mode Hz | Firing / roll (≥ 2.0) | Lowest mode Hz (≥ 4.9) | Housing load, B N (≤ 5,000) | Exhaust B mm (≤ 8) | Exhaust E mm (≤ 16) | Fan to core mm (≥ 10) |
| Nominal, 800 setting, 758 r/min held in gear | 12.3 | 2.0549 | 5.18 | 4541 | 6.27 | 12.49 | 10.57 |
| All rates 5 % low | 11.98 | 2.1083 | 5.04 | 4541 | 6.6 | 13.14 | 9.92 |
| All rates 5 % high | 12.6 | 2.0054 | 5.3 | 4541 | 5.97 | 11.89 | 11.17 |
| 800 setting with 50 r/min converter drag (top of the PS-3200 range) | 12.3 | 2.0332 | 5.18 | 4541 | 6.27 | 12.49 | 10.57 |
| Rates 5 % high and 50 r/min drag together | 12.6 | 1.9842 | 5.3 | 4541 | 5.97 | 11.89 | 11.17 |
| Power unit 1 % heavier (scale accuracy) | 12.23 | 2.0652 | 5.15 | 4562 | 6.27 | 12.61 | 10.45 |
| 775 setting, 734 r/min in gear (interpolated) | 12.3 | 1.9898 | 5.18 | 4541 | 6.27 | 12.49 | 10.57 |
| 750 setting, 710 r/min held in gear | 12.3 | 1.9248 | 5.18 | 4541 | 6.27 | 12.49 | 10.57 |
| Rubber 5 points soft (rates -18 %, from the 45 to 55 step in the table) | 11.13 | 2.2693 | 4.69 | 4541 | 7.64 | 15.23 | 7.85 |
| Rubber 5 points hard (rates +18 %) | 13.36 | 1.8917 | 5.62 | 4541 | 5.31 | 10.58 | 12.47 |
| Rail twist at housing, rail ends held (8 kN/mm) | 11.92 | 2.1205 | 5.11 | 4504 | 6.65 | 12.52 | 10.54 |
| Rail twist at housing, rail ends free to warp (3 kN/mm) | 11.4 | 2.2164 | 5 | 4444 | 7.25 | 12.57 | 10.49 |
| How to read it |   |   |   |   |   |   |   |
| 1. The separation margin is thin: 2.05 against 2.0. It survives a 5 % error in rates, or 50 r/min of converter drag, but not both together (1.98). |   |   |   |   |   |   |   |
| 2. Rubber hardness matters most. CM-2024 gives no batch tolerance. If a batch is 5 points off, a limit is missed one way or the other. Harlan-Reese must state the tolerance, and four isolators from the shelf should be press-tested before they are fitted: 2,000 N should give 3.3 mm (3.1 to 3.5) with … |   |   |   |   |   |   |   |
| 3. Fan to core is the tightest gap: 10.6 mm left after a 2 g coupling hit, 9.9 if the rubber is 5 % soft. Set the cold gap at 23 mm or a little more on every tractor. Do not accept less. |   |   |   |   |   |   |   |
| 4. Rail twist: the housing brackets hang 175 mm inboard of the rail web. Twist makes the support a little softer in the vertical. The guide says to calculate with a rigid frame, and that is what the approval sheets do. This check shows the limits are still met with twist allowed for. |   |   |   |   |   |   |   |

… (7 more sheets in the original file: FrameBrackets, Buy\_list, Assumptions, Eig\_AsBuilt, Eig\_OldBrackets\_45N, Eig\_New, Eig\_CheckAny)

## BCR-40\_mounting\_layout.dxf

[Open the file](output/BCR-40_mounting_layout.dxf) · CAD drawing (DXF), 287 KB

```
Drawing with 621 objects on the layers 0, Defpoints, FRAME, NEW_BRACKET, ENGINE, ISOLATOR, KEEPOUT, CENTRE, HOLES, EXISTING_HOLES, HIDDEN, DIM, TEXT, CUT_PATTERN, WELD, BORDER, VPORT
Text in the drawing:
XM-3
XM-2
ENGINE BLOCK
TRANSMISSION
BRAKE
FLYWHEEL HSG
AFTERTREATMENT (ABOVE)
FAN
K1 STEERING
HOSES
K2 EXH.
PIPE
FB-2L
FB-2R
FB-1
FB-1
LEFT RAIL
RIGHT RAIL

FORWARD
PLAN
SCALE 1:6. LEFT AND RIGHT ARE AS SEEN FROM BEHIND, LOOKING FORWARD
Z = 0
AFTERTREATMENT
ENGINE BLOCK
FAN
CORE FACE
K1
K2
EXISTING HOLES, NOT USED
4 x 13 DIA
EXISTING, USED
4 x 13 DIA NEW, EACH RAIL
ELEVATION FROM RIGHT-HAND SIDE
SCALE 1:6. RIGHT RAIL SHOWN, LEFT RAIL DRILLED THE SAME
LEFT
RIGHT
FAN 440 DIA
FS-240
CM-20-45C
SEAT Z +30, H 36.0
SECTION AT X = +432, LOOKING FORWARD
SCALE 1:6. FB-1 BOTH SIDES
LEFT
RIGHT
FLYWHEEL
HOUSING
HS-255
CM-40-55N
SEAT Z +50, H 56.7
SECTION AT X = -48, LOOKING FORWARD
SCALE 1:6. FB-2L ON LEFT, FB-2R ON RIGHT
36 DIA THRU
R1.5 BOTH EDGES
RAIL WEB FACE
TAPER
STARTS 35
FROM WEB
SHELF 1/2 in
PLAN
2 GUSSETS 3/8 in
6 FILLET OUTSIDE
BACK PLATE 1/2 in
SIDE
4 x 13 DIA
FACE, FROM INBOARD
K1
63 DIA THRU
R1.5 BOTH EDGES
SHELF 1/2 in
PLAN, LEFT (FB-2L)
6 FILLET EACH SIDE OF BOTH GUSSETS
GUSSETS 3/8 in: AFT LONG,
FORWARD SHORT
SIDE, LEFT BRACKET, LOOKING FORWARD
FACE, LEFT, FROM INBOARD
FORWARD IS TO THE RIGHT
63 DIA THRU
PLAN, RIGHT (FB-2R)
FACE, RIGHT, FROM INBOARD
FORWARD IS TO THE LEFT
SIDE VIEW OF FB-2R: SAME SIZES AS FB-2L. BRACKET VIEWS ARE 1:3

WELDS: 6 mm (1/4 in) FILLET, E70 / ER70S-6, IN OUR SHOP
SHELF TO BACK PLATE: TOP AND UNDERSIDE, FULL WIDTH
FB-2 GUSSETS: BOTH SIDES, TO SHELF AND BACK PLATE
FB-1 GUSSETS: OUTSIDE ONLY, RETURN 15 ROUND THE NOSE
KEEP WELD CLEAR OF THE ISOLATOR SEAT AREA (DASHED CIRCLE)
SHELF SQUARE TO BACK PLATE WITHIN 1 IN 200. FLAT WITHIN 0.5
NO WELDING TO THE RAILS, NO HOT WORK AT WOLF RIVER
FB-1  FRONT BRACKET.  SAME PART LEFT AND RIGHT.  2 PER TRACTOR
FB-2L  HOUSING BRACKET, LEFT.  1 PER TRACTOR
FB-2R  HOUSING BRACKET, RIGHT (MIRROR OF FB-2L).  1 PER TRACTOR
CUT PATTERNS (TRUE SIZE IN THE DXF, LAYER CUT_PATTERN). 1:5
P1 SHELF FB-1
1/2 in, 2 OFF
P2 SHELF FB-2
1/2 in, 2 OFF
(TURN OVER FOR R)
P3 BACK PLATE FB-1
1/2 in, 2 OFF
P4 BACK PLATE FB-2
1/2 in, 2 OFF
P5 GUSSET FB-1
3/8 in, 4 OFF
P6 AFT GUSSET FB-2
3/8 in, 2 OFF
P7 FWD GUSSET FB-2
3/8 in, 2 OFF
ISOLATOR SCHEDULE (NEW, LOADED)

FRONT LEFT
FRONT RIGHT
HOUSING LEFT
HOUSING RIGHT
ISOLATOR
CM-20-45C
CM-20-45C
CM-40-55N
CM-40-55N
ENGINE BRKT
FS-240
FS-240
HS-255
HS-255
FRAME BRKT
FB-1
FB-1
FB-2L
FB-2R
X
+432
+432
-48
-48
Y
+240
-240
+255
-255
SEAT FACE Z
+30
+30
+50
+50
SHELF TOP Z
-6
-6
-7
-7
BELOW RAIL TOP
66 ±1
66 ±1
67 ±1
67 ±1
H FREE / LOADED
38 / 36.2
38 / 35.9
60 / 56.9
60 / 56.6
DEAD LOAD N
303
349
1,897
2,075
CENTRE BOLT
M12, 95 N·m
M12, 95 N·m
M20, 460 N·m
M20, 460 N·m
SHIM
NONE
NONE
NONE
NONE
PARTS PER TRACTOR
MARK
ITEM
QTY
SOURCE
1
FS-240 BRACKET PAIR, DRILLED 13
1
HALVORSEN
2
HS-255 BRACKET PAIR, DRILLED 21
1
HALVORSEN
3
CM-20-45C ISOLATOR (C COMPOUND ONLY)
2
HARLAN-REESE
4
CM-40-55N ISOLATOR
2
SHELF STOCK
5
FB-1 FRONT BRACKET
2
SHOP
6
FB-2L HOUSING BRACKET, LEFT
1
SHOP
7
FB-2R HOUSING BRACKET, RIGHT
1
SHOP
8
M12 x 50 CL 10.9 BOLT, NUT, 2 WASHERS
16
SHOP
9
M12 CL 10.9 CENTRE BOLT AND NUT
2
SEE NOTE 9
10
M20 CL 10.9 CENTRE BOLT AND NUT
2
SEE NOTE 9
NOTES
1. DIMENSIONS IN mm. X, Y, Z ARE ENGINE AXES: ORIGIN AT REAR FACE OF BLOCK (RFOB) ON CRANKSHAFT CL. X FORWARD, Y LEFT, Z UP.
2. LEFT AND RIGHT ARE AS SEEN FROM BEHIND, LOOKING FORWARD. FB-2L AND FB-2R ARE OPPOSITE HANDS. FB-1 FITS EITHER SIDE.
3. PUNCH THE MARK AND A FORWARD ARROW ON TOP OF EVERY SHELF BEFORE WELDING. ON FB-2 THE SHORT GUSSET IS THE FORWARD ONE.
4. PLATE: ASTM A572 GR 50, 1/2 in (12.7) AND 3/8 in (9.5). NO BENDING NEEDED.
5. RAILS: DRILL WEB ONLY, 4 x 13 DIA NEW EACH RAIL AT 45 AND 155 BELOW RAIL TOP. SET OUT FROM THE EXISTING FRONT HOLES:
    452 AND 542 BEHIND THE REAR ONE (X +382). NO HOLES IN FLANGES. NO WELDING TO RAILS.
6. FRONT BRACKETS USE THE FOUR EXISTING 13 DIA HOLES EACH SIDE. TAKE OFF THE OLD FRONT BRACKETS, BCR-4412, BCR-4415 AND ALL
    FOUR OLD ISOLATORS. NOTHING GOES BACK ON THE TRANSMISSION PADS. XM-2 AND XM-3 STAY.
7. RAIL BOLTS M12 CLASS 10.9, 115 N·m DRY, HARD WASHER BOTH SIDES. ISOLATOR BOLTS 95 N·m (M12), 460 N·m (M20).
8. ISOLATOR HOLES: FREE OF BURRS, 1.5 RADIUS BOTH EDGES. SHELF MUST SUPPORT THE FULL OUTSIDE DIA (64 FRONT, 114 HOUSING).
9. LOWER ELEMENT SHOWN DASHED IS NOT TO SIZE. GET ITS HEIGHT AND THE CENTRE BOLT LENGTH FROM HARLAN-REESE BEFORE ORDERING BOLTS.
10. CUT ONE SET FIRST AND TRIAL-FIT ON UNIT 02. CHECK FS-240 AND HS-255 ARMS, STARTER, HOSES AND WRENCH ROOM BEFORE CUTTING THE REST.
11. AFTER FITTING CHECK, ENGINE WEIGHT ON: FAN TO CORE 23 OR MORE. FAN TIP TO SHROUD 19 ALL ROUND. CRANKSHAFT LEVEL WITHIN 0.5°.
    BRAKE DRUM TO XM-3 15 OR MORE. SHIM UNDER THE ISOLATOR IF NEEDED, NEVER BETWEEN BRACKET AND ENGINE.
12. K1 AND K2 KEEP CLEAR AS BCR-4417. FB-2L BACK PLATE IS 10 FROM K1, FB-2R IS 90 FROM K2.
13. IDLE SETTING 800 r/min WITH THIS MOUNTING. NEEDS WOLF RIVER SIGN-OFF BEFORE RELEASE.
```

## BCR-40\_mounting\_layout.pdf

[Open the file](output/BCR-40_mounting_layout.pdf) · PDF, 803 KB

1 drawn or scanned page (803 KB).

## BCR-40\_mounting\_memo.docx

[Open the file](output/BCR-40_mounting_memo.docx) · Word document, 39 KB

**MEMO**

**To:** Peggy Carpenter, Bluff City Ramp Equipment

**Subject:** BCR-40 engine mounting, PO 88-20417, Units 01 to 14

There is a mounting that passes section 6 of the Halvorsen guide and meets Katherine's list, with one exception she has to sign: **the idle setting must go from 750 to 800**. Floor shake should fall from 8.4 to about 0.7 mm/s. The old brackets cannot stay, and Nicholas's closeout isolators cannot be used. Parts to buy come to **\$6,316** for all fourteen. Angela has still to approve it.

##### What we are changing

|                | **Now**                          | **New**                                                                                                                        |
|----------------|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Front pair     | CM-40-55N, 390 mm each side      | CM-20-45C on Halvorsen FS-240 brackets, 240 mm each side                                                                       |
| Rear pair      | CM-40-55N under the transmission | CM-40-55N on Halvorsen HS-255 brackets at the flywheel housing, 255 mm each side. Nothing under the transmission               |
| Frame brackets | Four existing                    | Four new, cut and welded by Dennis. Front ones use the existing holes. Housing ones need four 13 mm holes drilled in each rail |
| Idle setting   | 750                              | 800                                                                                                                            |

##### Why the old brackets and the closeout isolators do not work

Dennis is right that the engine bounces at 12.4 Hz. But the firing pulses twist the engine from side to side, and in that direction it rocks at 21 Hz. In gear at idle it fires at 23.7 Hz, almost on top of that. That is the shake.

- **Old brackets, softer isolators:** still too close. Halvorsen wants the firing at least 2.0 times the rocking frequency and this gives 1.38, and the floor would be about 2.4 mm/s against Katherine's 1.5.

- **Old brackets, any isolator:** the four positions put about 520 N·m of bending on the back of the engine block. Halvorsen allows 450. Rubber cannot change that.

- **Closeout isolators on the new brackets:** every hard pull puts 4,350 N on one rated for 3,500, and the fan and exhaust move too far.

- **Heat:** the right front isolator that tore was at 79 °C in rubber rated to 75. The new front position is hotter, 91 °C, so the front pair must be the C compound, good to 100.

The good news is the 36 CM-40-55N left from the original buy. We need 28 of them at the housing. The 60 closeout pieces (\$2,460) have no use on this job.

##### Against Katherine's list

| **She asked for**                     | **Today**   | **New mounting**                                                  | **Met?**                                     |
|---------------------------------------|-------------|-------------------------------------------------------------------|----------------------------------------------|
| Floor, idle in gear, 1.5 mm/s or less | 8.4         | About 0.7 (calculated)                                            | Yes, to be proved on Unit 01                 |
| Creep 3.0 mph or less                 | 2.3         | 2.7, measured at 800                                              | Yes                                          |
| Idle stays at 750                     | 750         | 800                                                               | No. Needs her sign-off                       |
| Drawbar pull 5,000 lbf or more        | 5,150       | 5,150, driveline not touched                                      | Yes                                          |
| Isolators last 4,000 hours            | Tore at 310 | Within ratings for about 80,000 forward and 10,000 reverse stalls | Yes, on the maker's ratings                  |
| Halvorsen approval on file            | None        | Calculation and drawing ready for Angela                          | Open                                         |
| Bolt-on in one shift, no hot work     |             | Eight holes to drill in the rails, brackets welded here first     | Yes. One shift to be proved on the trial fit |

##### What to ask Katherine for

1.  **Approval in writing to set idle at 800.** The reason: in gear, 750 drops to 710 r/min and 800 drops to 758. Halvorsen's 2.0 is worked out at that speed. We get 2.05 at 800 and 1.92 at 750. I checked 3,888 combinations of their brackets and the CM isolators, and none passes at 750. Creep is 2.7 mph; 850 would be 3.2, over her limit.

2.  **Permission to drill eight 13 mm holes** in Unit 01's rails in her shop. Drilling only: no torch, welder or grinder.

3.  **A test on Unit 01 before the rest are released:** floor, creep and idle speed in gear, with her people present.

If she will not move off 750, the floor should still meet her limit, at about 0.8, but Angela would have to grant an exception to the 2.0. I would not count on it.

##### What we have to buy

| **Item**                                                             | **Order** | **Cost** |
|----------------------------------------------------------------------|-----------|----------|
| Halvorsen FS-240 bracket pairs, drilled 13 mm, \$168                 | 14        | \$2,352  |
| Halvorsen HS-255 bracket pairs, drilled 21 mm, \$212                 | 14        | \$2,968  |
| CM-20-45C isolators, \$24.90, in cartons of 20 (28 needed, 12 spare) | 40        | \$996    |
| Total, before freight and tax                                        |           | \$6,316  |

Plate is on Dennis's rack. Bolts are on top of this: 224 M12 x 50 class 10.9 for the rails, plus 28 M12 and 28 M20 isolator bolts.

##### Settle these before cutting fourteen sets

- **Halvorsen delivery time.** The guide does not give one, and it decides whether the September slots hold. Send Angela the workbook and drawing now, so you know her view before the 21st.

- **Rubber tolerance.** The margins are thin: 2.05 against 2.0, and 10.6 mm of fan-to-radiator gap against 10. The isolator sheet gives no batch tolerance, and a batch 5 hardness points off would miss a limit. Ask Harlan-Reese for it, and press-test four from the shelf: 2,000 N should give 3.1 to 3.5 mm.

- **Trial fit on Unit 02.** The guide does not show the shape of the bracket arms, and our drawing does not show the starter. Make one set, try it, time it against her one shift, then cut the rest. Hold Unit 03's engine until then.

- **Brake drum to rear crossmember.** On our drawing they overlap. The drum can now drop 9 mm in a hard bump, so Dennis should measure the real gap. It needs 15 mm.
