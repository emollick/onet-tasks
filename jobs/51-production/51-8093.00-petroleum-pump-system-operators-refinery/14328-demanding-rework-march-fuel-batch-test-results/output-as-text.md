# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LAB-0417\_March\_2026\_batch\_results.xlsx

[Open the file](output/LAB-0417_March_2026_batch_results.xlsx) · Excel workbook, 138 KB

**Sheet: Start here**

| March 2026 batch results, reworked from the bench readings |   |
|---|---|
| Redbird Interface Processing, LLC  \|  Work order LAB-0417  \|  ULSD U26-031 to U26-042, gasoline G26-028 to G26-039 |   |
| Where it came out |   |
| ULSD | 7 pass, 4 fail (U26-033, 034, 035, 038), 1 has no valid sulfur (U26-036) |
| Gasoline | 11 pass, 1 fails (G26-037) |
| Against the register | 112 of 168 register lines change. All 20 issued certificates need a REVISED copy or must be pulled. |
| Tab | What is on it |
| Decisions | Tanks, certificates and reruns, with the action for each. |
| ULSD results | Twelve batches against the limits, next to the register. |
| Gasoline results | Twelve batches against the limits, next to the register. |
| Gravity | Hydrometer readings and working to 60 F. |
| Flash | Flash readings and working. |
| Distillation | Both stills. Four rows a batch: reading, thermometer, barometer, corrected. Cut points at the right. |
| Vapor pressure | Export readings and working. |
| Sulfur | Every injection, QC checks and conversion to mg/kg. |
| Calculated | Cetane index, driveability index and TV/L=20. |
| Checks | Evidence for the judgment calls: barometer offset, swapped still runs, U26-036 sulfur estimate, narrow margins. |
| Register check | The shift's arithmetic repeated. It recreates the whole register. |
| Limits | QS-02 limits. |
| Calibration | Certificate corrections and constants. |
| Register | The certificate register as received. |
| To trace a number |   |
| Click it | On a results tab, click the reworked number. It opens the working row, with the bench readings in blue on the same row or block and the sheet, run or sequence number beside them. |
| What was wrong in the register |   |
| Sulfur units, all 24 | The analyzer reports ng per uL. The register printed that as ppm. It has to be divided by density (LM-01 section 8 calls for mg/kg). True numbers are 18 to 37 percent higher. |
| New barometer, from 3/9 | Set to the airport reading, which is reduced to sea level. It reads 0.70 in Hg high for the lab. Flash came out 1 F low and manual still temperatures about 1 to 2.5 F low. The two "low" toluene checks pass once it is corrected. |
| Gasoline cut points, all 12 | T10, T50 and T90 were read at percent recovered. D4814 is on percent evaporated, so the observed loss comes off first. |
| Auto still software, from 3/17 | FW 3.4.0 prints temperatures as measured. Earlier printouts were already corrected to 101.3 kPa. Affects G26-037, G26-039 and U26-042. |
| Swapped still runs, 3/15 | Runs 0419 and 0420 carry each other's batch number. U26-038 is the heavy one. |
| Sulfur QC, 3/12 | Closing QC-10 failed. G26-033 was rerun. U26-036 was not, and its cert was issued anyway. |
| Judgment calls and assumptions |   |
| Barometer offset | 0.70 in Hg, from the log entry (29.24 as found, 29.94 as set). The still's own pressure sensor gives 0.69 to 0.72. Change it on Checks and everything follows. |
| Swapped runs | Assigned by start time against draw time. Cetane index and boiling range against gravity agree. U26-039 should still be rerun before its certificate goes out. |
| U26-041 flash | Run 2 set aside, runs 1 and 3 averaged. |
| Hydrometer corrections | Read off by straight line between the certificate points, the same as the thermometers. |
| Sulfur values | Uses the exported concentrations. Recalculated from peak area they agree to the second decimal. |
| Bench records | Readings are used as recorded. I had the records only, not the samples or the instruments. |
| Loose ends in the records | Not settled by anything in the folder. None changes a verdict here. |
| Missing still runs | Auto still run numbers 0416 (between 3/8 and 3/12) and 0422 (between 3/16 and 3/18) are not in the printouts. 0422 may be the vendor's water check on 3/17. Find both before Thursday. |
| T8F-2241 | The replacement high-range thermometer was certified 11/19/2024, 16 months ago. The folder gives no recertification interval. |
| D86 group | Every gasoline was run as Group 2. From memory, D86 puts gasoline at 65.5 kPa (9.5 psi) and over in Group 1, with a colder condenser. There is no copy of D86 in the folder. Teresa should check it. |
| Analyzer drift | The 3/12 drop was cleared by cleaning the window and changing the septum. Lamp was at 2,940 hours and a new one is on order. |

**Sheet: Decisions**

| Tanks, certificates and reruns |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Verdicts are live from the results tabs. Register status is as of 3/24/2026. |   |   |   |   |   |   |   |   |
| A. Tanks holding a batch now |   |   |   |   |   |   |   |   |
| Tank | Batch | Gallons | Cert no. | Reworked verdict | Customer | Line | Can it load? | What to do |
| Tk 14 | U26-036 | 83600 | C26-118 | NO RESULT | Ellis County Fuel &amp; Lube | Sulfur not valid | NO | Pull C26-118. Rerun sulfur on the retain before the 06:00 Thursday lift. Expect it to fail. |
| Tk 11 | U26-041 | 82400 | C26-127 | PASS | Pecan Plantation Oil Co. |   | Yes, on a REVISED cert | Issue REVISED for C26-127 before Friday 3/27. |
| Tk 17 | U26-042 | 85200 | C26-130 | PASS | Blackland Petroleum Distributors |   | Yes, on a REVISED cert | Issue REVISED for C26-130 before Monday 3/30. Sulfur 14.5 against 15.0, QC good. |
| Tk 16 | U26-037 | 77500 | - | PASS | - |   | Yes, once a cert is issued | Take off hold. Flash is right at the 130 minimum. Not sold. |
| Tk 12 | U26-039 | 75900 | - | PASS | - |   | Not yet | Passes on run 0420. Rerun D86 on the retain, then take off hold and issue a cert. |
| Tk 15 | U26-033 | 88100 | - | FAIL | - | T90 | NO | Hold stands. T90 642. Re-blend or reprocess, then sample as a new batch. |
| Tk 21 | G26-039 | 63900 | C26-129 | PASS | - |   | Yes, on a REVISED cert | Issue REVISED for C26-129. Not sold. |
| Tk 22 | G26-029 | 57900 | - | PASS | - |   | Yes, once a cert is issued | Take off hold. T10 is 136. Not sold. |
| Tk 23 | G26-038 | 62600 | C26-128 | PASS | - |   | Yes, on a REVISED cert | Issue REVISED for C26-128. Not sold. |
| Tk 24 and Tk 25: last batches in the register have shipped. |   |   |   |   |   |   |   |   |
| B. Certificates already issued, 20 in all. Every one carries at least one wrong number. |   |   |   |   |   |   |   |   |
| Cert no. | Batch | Gallons | Tank | Reworked verdict | Customer | Line | Register status | Action |
| C26-113 | U26-034 | 81900 | Tk 11 | FAIL | Blackland Petroleum Distributors | Sulfur | Shipped 3/9 | Call the customer. Issue REVISED showing sulfur 15.9, fail. Copy T. Vandenberg. |
| C26-122 | U26-038 | 87200 | Tk 11 | FAIL | Blackland Petroleum Distributors | T90 | Shipped 3/18 | Call the customer. Issue REVISED showing T90 646, fail. Copy T. Vandenberg. |
| C26-115 | U26-035 | 86700 | Tk 12 | FAIL | Cross Timbers Fuel Co. | T90 | Shipped 3/12 | Call the customer. Issue REVISED showing T90 642, fail. Copy T. Vandenberg. |
| C26-126 | G26-037 | 59100 | Tk 24 | FAIL | White Rock Fleet Fueling | FBP | Shipped 3/20 | Call the customer. Issue REVISED showing FBP 438, fail. Copy T. Vandenberg. |
| C26-118 | U26-036 | 83600 | Tk 14 | NO RESULT | Ellis County Fuel &amp; Lube | Sulfur not valid | In tank - cert issued, lifting Thu 3/26 06:00 | Pull before the lift. No replacement until sulfur is rerun with both QCs good. |
| C26-127 | U26-041 | 82400 | Tk 11 | PASS | Pecan Plantation Oil Co. |   | In tank - cert issued, lifting Fri 3/27 | Issue REVISED with the reworked numbers before it loads. Still passes. |
| C26-130 | U26-042 | 85200 | Tk 17 | PASS | Blackland Petroleum Distributors |   | In tank - cert issued, lifting Mon 3/30 | Issue REVISED with the reworked numbers before it loads. Still passes. |
| C26-128 | G26-038 | 62600 | Tk 23 | PASS | - |   | In tank - cert issued, not sold yet | Issue REVISED with the reworked numbers before it loads. Still passes. |
| C26-129 | G26-039 | 63900 | Tk 21 | PASS | - |   | In tank - cert issued, not sold yet | Issue REVISED with the reworked numbers before it loads. Still passes. |
| C26-108 | U26-031 | 84300 | Tk 11 | PASS | White Rock Fleet Fueling |   | Shipped 3/4 | Issue REVISED with the reworked numbers. Still passes. |
| C26-109 | U26-032 | 79800 | Tk 12 | PASS | Blackland Petroleum Distributors |   | Shipped 3/5 | Issue REVISED with the reworked numbers. Still passes. |
| C26-125 | U26-040 | 80700 | Tk 17 | PASS | White Rock Fleet Fueling |   | Shipped 3/20 | Issue REVISED with the reworked numbers. Still passes. |
| C26-107 | G26-028 | 61200 | Tk 21 | PASS | Cross Timbers Fuel Co. |   | Shipped 3/4 | Issue REVISED with the reworked numbers. Still passes. |
| C26-112 | G26-030 | 63500 | Tk 23 | PASS | Ellis County Fuel &amp; Lube |   | Shipped 3/9 | Issue REVISED with the reworked numbers. Still passes. |
| C26-114 | G26-031 | 59400 | Tk 21 | PASS | Cross Timbers Fuel Co. |   | Shipped 3/11 | Issue REVISED with the reworked numbers. Still passes. |
| C26-116 | G26-032 | 60800 | Tk 23 | PASS | Blackland Petroleum Distributors |   | Shipped 3/12 | Issue REVISED with the reworked numbers. Still passes. |
| C26-117 | G26-033 | 62100 | Tk 21 | PASS | Pecan Plantation Oil Co. |   | Shipped 3/16 | Issue REVISED with the reworked numbers. Still passes. |
| C26-119 | G26-034 | 58700 | Tk 24 | PASS | White Rock Fleet Fueling |   | Shipped 3/17 | Issue REVISED with the reworked numbers. Still passes. |
| C26-121 | G26-035 | 61700 | Tk 23 | PASS | Ellis County Fuel &amp; Lube |   | Shipped 3/18 | Issue REVISED with the reworked numbers. Still passes. |
| C26-124 | G26-036 | 60300 | Tk 25 | PASS | Cross Timbers Fuel Co. |   | Shipped 3/19 | Issue REVISED with the reworked numbers. Still passes. |
| REVISED certificates carry the old number on them (QS-02 note 6). Take the numbers from the Rework columns on the results tabs. |   |   |   |   |   |   |   |   |
| C. Reruns, in order |   |   |   |   |   |   |   |   |
| Order | Batch | Test |   | Needed to | Sample |   | Accept if / expect | Why |
| First | - | Set up |   | Any rerun | Barometer and auto still |   | Barometer set back to true lab pressure (as read less 0.70 in Hg). Auto still basis written on the printout. | Otherwise the new results carry the same errors. |
| 1 | U26-036 | Sulfur |   | Load Tk 14 | Retain, March shelf |   | QC-10 at 9.0 to 11.0 mg/kg at both ends (7.6 to 9.3 ng/uL). Divide by density. | Only missing line on a tank due to lift Thursday 06:00. Clean window and septum first, as on 3/13. |
| 2 | U26-034 | Sulfur |   | Back up the notice | Retain, same sequence as U26-036 |   | Same as above. | Confirms 15.9. Result already stands; do not wait for it to call Blackland. |
| 3 | U26-039 | D86 |   | Release Tk 12 | Retain |   | T90 about 598. | Printout has the wrong batch number on it. |
| 4 | U26-038 | D86 |   | Back up the notice | Retain, straight after U26-039 |   | T90 about 646. | Closes the swap. Shipped to Blackland. |
| 5 | U26-035 | D86 |   | Back up the notice | Retain |   | T90 about 642. | 2 F over. |
| 6 | G26-037 | D86 |   | Back up the notice | Retain |   | FBP about 438. | 1 F over. |

**Sheet: ULSD results**

| ULSD No. 2 - reworked results against QS-02 rev 11, next to the register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click a reworked number to go to its working and the bench readings beside it. Red = fails the limit. Yellow = no valid result. Orange register number = differs from the reworked result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Tank | Reworked verdict | Line that fails | API gravity at 60 F |   |   | Flash point, F |   |   | Distillation T90, F |   |   | Calculated cetane index |   |   |
|   |   |   |   | report only |   |   | min 130 |   |   | min 540, max 640 |   |   | min 40.0 |   |   |
|   |   |   |   | Rework | Register | Result | Rework | Register | Result | Rework | Register | Result | Rework | Register | Result |
| U26-031 | Tk 11 | PASS |   | 37 | 37 | report | 148 | 148 | Pass | 617 | 617 | Pass | 49.4 | 49.4 | Pass |
| U26-032 | Tk 12 | PASS |   | 37.6 | 37.6 | report | 143 | 143 | Pass | 611 | 611 | Pass | 49.6 | 49.6 | Pass |
| U26-033 | Tk 15 | FAIL | T90 | 35.4 | 35.4 | report | 156 | 156 | Pass | 642 | 642 | FAIL | 48.6 | 48.6 | Pass |
| U26-034 | Tk 11 | FAIL | Sulfur | 37.1 | 37.1 | report | 145 | 145 | Pass | 615 | 615 | Pass | 49.3 | 49.3 | Pass |
| U26-035 | Tk 12 | FAIL | T90 | 35.8 | 35.8 | report | 153 | 152 | Pass | 642 | 639 | FAIL | 48.8 | 48.5 | Pass |
| U26-036 | Tk 14 | NO RESULT | Sulfur not valid | 36.4 | 36.4 | report | 150 | 149 | Pass | 623 | 623 | Pass | 48.9 | 48.9 | Pass |
| U26-037 | Tk 16 | PASS |   | 38.6 | 38.6 | report | 130 | 129 | Pass | 604 | 602 | Pass | 49.8 | 49.5 | Pass |
| U26-038 | Tk 11 | FAIL | T90 | 33.9 | 33.9 | report | 163 | 162 | Pass | 646 | 598 | FAIL | 47.7 | 40.5 | Pass |
| U26-039 | Tk 12 | PASS |   | 39.4 | 39.4 | report | 137 | 136 | Pass | 598 | 646 | Pass | 50.1 | 59 | Pass |
| U26-040 | Tk 17 | PASS |   | 37.3 | 37.3 | report | 146 | 145 | Pass | 614 | 612 | Pass | 49.3 | 49 | Pass |
| U26-041 | Tk 11 | PASS |   | 37.8 | 37.8 | report | 142 | 141 | Pass | 609 | 606 | Pass | 49.7 | 49.4 | Pass |
| U26-042 | Tk 17 | PASS |   | 36.2 | 36.2 | report | 151 | 150 | Pass | 626 | 624 | Pass | 48.8 | 48.5 | Pass |
| Lines that differ from the register: |   |   |   | 34 | of 60 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gasoline results**

| Regular gasoline - reworked results against QS-02 rev 11, next to the register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click a reworked number to go to its working and the bench readings beside it. Red = fails the limit. Yellow = no valid result. Orange register number = differs from the reworked result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Tank | Reworked verdict | Line that fails | API gravity at 60 F |   |   | Vapor pressure (DVPE), psi |   |   | Distillation T10, F |   |   | Distillation T50, F |   |   |
|   |   |   |   | report only |   |   | max 11.5 |   |   | max 140 |   |   | min 170, max 240 |   |   |
|   |   |   |   | Rework | Register | Result | Rework | Register | Result | Rework | Register | Result | Rework | Register | Result |
| G26-028 | Tk 21 | PASS |   | 59.8 | 59.8 | report | 9.8 | 9.8 | Pass | 126 | 131 | Pass | 210 | 214 | Pass |
| G26-029 | Tk 22 | PASS |   | 58.1 | 58.1 | report | 8.7 | 8.7 | Pass | 136 | 143 | Pass | 216 | 220 | Pass |
| G26-030 | Tk 23 | PASS |   | 60.3 | 60.3 | report | 10.2 | 10.2 | Pass | 122 | 128 | Pass | 206 | 211 | Pass |
| G26-031 | Tk 21 | PASS |   | 59.2 | 59.2 | report | 9.5 | 9.5 | Pass | 128 | 133 | Pass | 213 | 216 | Pass |
| G26-032 | Tk 23 | PASS |   | 58.8 | 58.8 | report | 9.9 | 9.9 | Pass | 129 | 133 | Pass | 213 | 215 | Pass |
| G26-033 | Tk 21 | PASS |   | 60 | 60 | report | 10 | 10 | Pass | 124 | 130 | Pass | 208 | 212 | Pass |
| G26-034 | Tk 24 | PASS |   | 59.5 | 59.5 | report | 9.6 | 9.6 | Pass | 126 | 131 | Pass | 211 | 214 | Pass |
| G26-035 | Tk 23 | PASS |   | 58.5 | 58.5 | report | 9.2 | 9.2 | Pass | 130 | 135 | Pass | 215 | 218 | Pass |
| G26-036 | Tk 25 | PASS |   | 59 | 59 | report | 9.5 | 9.5 | Pass | 129 | 134 | Pass | 213 | 216 | Pass |
| G26-037 | Tk 24 | FAIL | FBP | 57.9 | 57.9 | report | 9.1 | 9.1 | Pass | 132 | 136 | Pass | 218 | 220 | Pass |
| G26-038 | Tk 23 | PASS |   | 59.7 | 59.7 | report | 9.8 | 9.8 | Pass | 126 | 130 | Pass | 209 | 211 | Pass |
| G26-039 | Tk 21 | PASS |   | 60.6 | 60.6 | report | 10.3 | 10.3 | Pass | 121 | 126 | Pass | 205 | 208 | Pass |
| Lines that differ from the register: |   |   |   | 78 | of 108 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gravity**

| Gravity, D1298 - bench readings and working (LM-01 section 4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a bench record or a certificate. Black = formula. Orange = a reading set aside or moved, with the reason beside it.  Hydrometer correction, glass expansion and volume correction as LM-01; rho60 solved by five repeats. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Date/time | Reading | Hydrometer | Observed API | Sample temp, F | Init | Remarks | Hydrom. corr. | Corrected API | rho at t, kg/m3 | after glass corr. | rho60 pass 1 | pass 2 | pass 3 | pass 4 |
| U26-031 | 3/2 13:40 | 1 | H5-88214 | 37.8 | 70.5 | LC |   | -0.0467 | 37.7533 | 835.202 | 835.09 | 839.27 | 839.231 | 839.231 | 839.231 |
| U26-031 | 3/2 13:46 | 2 | H5-88214 | 38.1 | 74 | LC |   | -0.0517 | 38.0483 | 833.749 | 833.599 | 839.194 | 839.123 | 839.124 | 839.124 |
| U26-032 | 3/3 15:50 | 1 | H5-88214 | 38.8 | 74 | RC |   | -0.0633 | 38.7367 | 830.378 | 830.228 | 835.847 | 835.771 | 835.772 | 835.772 |
| U26-032 | 3/3 15:56 | 2 | H5-88214 | 38.4 | 69.5 | RC |   | -0.0567 | 38.3433 | 832.301 | 832.199 | 835.992 | 835.958 | 835.958 | 835.958 |
| U26-033 | 3/5 10:10 | 1 | H5-88214 | 35.9 | 66.5 | LC |   | -0.015 | 35.885 | 844.525 | 844.454 | 847.02 | 847.009 | 847.009 | 847.009 |
| U26-033 | 3/5 10:16 | 2 | H5-88214 | 36.3 | 71 | LC | haze, settled out before reading | -0.0217 | 36.2783 | 842.545 | 842.426 | 846.782 | 846.753 | 846.753 | 846.753 |
| U26-034 | 3/7 10:50 | 1 | H5-88214 | 38.3 | 74.5 | RC |   | -0.055 | 38.245 | 832.783 | 832.628 | 838.432 | 838.351 | 838.352 | 838.352 |
| U26-034 | 3/7 10:56 | 2 | H5-88214 | 37.9 | 69 | RC |   | -0.0483 | 37.8517 | 834.717 | 834.621 | 838.202 | 838.172 | 838.172 | 838.172 |
| U26-035 | 3/10 08:50 | 1 | H5-88214 | 36.9 | 74 | LC |   | -0.0317 | 36.8683 | 839.592 | 839.441 | 845.002 | 844.954 | 844.954 | 844.954 |
| U26-035 | 3/10 08:56 | 2 | H5-88214 | 36.8 | 73.5 | LC |   | -0.03 | 36.77 | 840.083 | 839.937 | 845.297 | 845.252 | 845.252 | 845.252 |
| U26-036 | 3/12 12:00 | 1 | H5-88214 | 37.3 | 72 | RC |   | -0.0383 | 37.2617 | 837.635 | 837.506 | 842.274 | 842.235 | 842.235 | 842.235 |
| U26-036 | 3/12 12:06 | 2 | H5-88214 | 37.3 | 71 | RC |   | -0.0383 | 37.2617 | 837.635 | 837.517 | 841.885 | 841.852 | 841.852 | 841.852 |
| U26-037 | 3/14 08:20 | 1 | H5-88214 | 39.3 | 67.5 | LC |   | -0.0717 | 39.2283 | 827.987 | 827.907 | 830.913 | 830.891 | 830.891 | 830.891 |
| U26-037 | 3/14 08:26 | 2 | H5-88214 | 39.6 | 71 | LC |   | -0.0767 | 39.5233 | 826.558 | 826.442 | 830.868 | 830.821 | 830.822 | 830.822 |
| U26-038 | 3/15 11:10 | 1 | H5-88214 | 34.6 | 69.5 | RC |   | 0.0067 | 34.6067 | 851.024 | 850.92 | 854.667 | 854.645 | 854.646 | 854.646 |
| U26-038 | 3/15 11:16 | 2 | H5-88214 | 34.5 | 68 | RC | dark, read bottom of meniscus through the cylinder ok | 0.0083 | 34.5083 | 851.528 | 851.441 | 854.593 | 854.577 | 854.577 | 854.577 |
| U26-039 | 3/15 16:40 | 1 | H5-88214 | 40.3 | 69.5 | RC |   | -0.0883 | 40.2117 | 823.245 | 823.144 | 826.98 | 826.944 | 826.944 | 826.944 |
| U26-039 | 3/15 16:46 | 2 | H5-88214 | 40.3 | 69.5 | RC |   | -0.0883 | 40.2117 | 823.245 | 823.144 | 826.98 | 826.944 | 826.944 | 826.944 |
| U26-040 | 3/17 09:20 | 1 | H5-88214 | 38 | 69 | LC |   | -0.05 | 37.95 | 834.233 | 834.136 | 837.72 | 837.689 | 837.69 | 837.69 |
| U26-040 | 3/17 09:26 | 2 | H5-88214 | 38.5 | 74.5 | LC |   | -0.0583 | 38.4417 | 831.819 | 831.664 | 837.475 | 837.394 | 837.395 | 837.395 |
| U26-041 | 3/19 09:15 | 1 | H5-88214 | 38.3 | 66.5 | RC |   | -0.055 | 38.245 | 832.783 | 832.714 | 835.302 | 835.286 | 835.286 | 835.286 |
| U26-041 | 3/19 09:21 | 2 | H5-88214 | 38.9 | 72.5 | RC |   | -0.065 | 38.835 | 829.899 | 829.765 | 834.78 | 834.719 | 834.72 | 834.72 |
| U26-042 | 3/21 12:55 | 1 | H5-88214 | 37.1 | 71.5 | LC |   | -0.035 | 37.065 | 838.613 | 838.489 | 843.052 | 843.019 | 843.019 | 843.019 |
| U26-042 | 3/21 13:01 | 2 | H5-88214 | 37.2 | 73 | LC |   | -0.0367 | 37.1633 | 838.124 | 837.984 | 843.149 | 843.106 | 843.106 | 843.106 |
| G26-028 | 3/2 07:45 | 1 | H7-90377 | 60.3 | 65 | LC |   | 0.1 | 60.4 | 736.638 | 736.591 | 739.127 | 739.114 | 739.114 | 739.114 |
| G26-028 | 3/2 07:51 | 2 | H7-90377 | 60.4 | 65.5 | LC |   | 0.1 | 60.5 | 736.254 | 736.202 | 738.995 | 738.978 | 738.979 | 738.979 |
| G26-029 | 3/4 08:40 | 1 | H7-90377 | 58.3 | 62.5 | RC |   | 0.1 | 58.4 | 744.396 | 744.372 | 745.631 | 745.627 | 745.627 | 745.627 |
| G26-029 | 3/4 08:46 | 2 | H7-90377 | 58.7 | 65.5 | RC |   | 0.1 | 58.8 | 742.831 | 742.779 | 745.558 | 745.542 | 745.543 | 745.543 |
| G26-030 | 3/6 07:20 | 1 | H7-90377 | 60.4 | 61.5 | LC |   | 0.1 | 60.5 | 736.254 | 736.24 | 736.999 | 736.997 | 736.997 | 736.997 |
| G26-030 | 3/6 07:26 | 2 | H7-90377 | 60.3 | 61 | LC | kept on ice till read | 0.1 | 60.4 | 736.638 | 736.628 | 737.134 | 737.133 | 737.133 | 737.133 |
| G26-031 | 3/8 08:10 | 1 | H7-90377 | 59.8 | 65.5 | RC |   | 0.1 | 59.9 | 738.562 | 738.51 | 741.298 | 741.282 | 741.282 | 741.282 |
| G26-031 | 3/8 08:16 | 2 | H7-90377 | 59.8 | 65 | RC |   | 0.1 | 59.9 | 738.562 | 738.515 | 741.048 | 741.035 | 741.035 | 741.035 |
| G26-032 | 3/10 15:10 | 1 | H7-90377 | 58.9 | 61.5 | LC |   | 0.1 | 59 | 742.051 | 742.037 | 742.793 | 742.792 | 742.792 | 742.792 |
| G26-032 | 3/10 15:16 | 2 | H7-90377 | 59.5 | 66 | LC |   | 0.1 | 59.6 | 739.721 | 739.664 | 742.705 | 742.686 | 742.686 | 742.686 |
| G26-033 | 3/12 07:30 | 1 | H7-90377 | 60 | 61 | RC |   | 0.1 | 60.1 | 737.791 | 737.782 | 738.287 | 738.286 | 738.286 | 738.286 |
| G26-033 | 3/12 07:36 | 2 | H7-90377 | 60.4 | 64 | RC |   | 0.1 | 60.5 | 736.254 | 736.216 | 738.244 | 738.236 | 738.236 | 738.236 |
| G26-034 | 3/13 09:40 | 1 | H7-90377 | 59.5 | 60.5 | LC |   | 0.1 | 59.6 | 739.721 | 739.717 | 739.969 | 739.969 | 739.969 | 739.969 |
| G26-034 | 3/13 09:46 | 2 | H7-90377 | 59.5 | 61 | LC |   | 0.1 | 59.6 | 739.721 | 739.712 | 740.216 | 740.216 | 740.216 | 740.216 |
| G26-035 | 3/15 07:10 | 1 | H7-90377 | 58.7 | 62.5 | RC |   | 0.1 | 58.8 | 742.831 | 742.807 | 744.067 | 744.064 | 744.064 | 744.064 |
| G26-035 | 3/15 07:16 | 2 | H7-90377 | 58.6 | 61.5 | RC |   | 0.1 | 58.7 | 743.222 | 743.207 | 743.963 | 743.961 | 743.961 | 743.961 |
| G26-036 | 3/16 08:35 | 1 | H7-90377 | 59.2 | 62 | RC |   | 0.1 | 59.3 | 740.885 | 740.866 | 741.875 | 741.872 | 741.872 | 741.872 |
| G26-036 | 3/16 08:41 | 2 | H7-90377 | 59.5 | 64.5 | RC |   | 0.1 | 59.6 | 739.721 | 739.679 | 741.956 | 741.945 | 741.945 | 741.945 |
| G26-037 | 3/18 07:50 | 1 | H7-90377 | 58.4 | 64.5 | LC |   | 0.1 | 58.5 | 744.004 | 743.961 | 746.231 | 746.221 | 746.221 | 746.221 |
| G26-037 | 3/18 07:56 | 2 | H7-90377 | 58.4 | 65 | LC | ok | 0.1 | 58.5 | 744.004 | 743.956 | 746.48 | 746.467 | 746.467 | 746.467 |
| G26-038 | 3/19 14:30 | 1 | H7-90377 | 59.9 | 62 | RC |   | 0.1 | 60 | 738.176 | 738.157 | 739.168 | 739.166 | 739.166 | 739.166 |
| G26-038 | 3/19 14:36 | 2 | H7-90377 | 59.9 | 62.5 | RC |   | 0.1 | 60 | 738.176 | 738.153 | 739.417 | 739.413 | 739.414 | 739.414 |
| G26-039 | 3/21 07:40 | 1 | H7-90377 | 60.6 | 61 | LC |   | 0.1 | 60.7 | 735.488 | 735.478 | 735.984 | 735.984 | 735.984 | 735.984 |
| G26-039 | 3/21 07:46 | 2 | H7-90377 | 60.6 | 60.5 | LC |   | 0.1 | 60.7 | 735.488 | 735.483 | 735.736 | 735.736 | 735.736 | 735.736 |
| Source: bench\_gravity\_flash\_2026-03.xlsx, sheet Gravity. 15 C = 59 F. Density at 15 C feeds the cetane index; rho60 and a feed the sulfur conversion at sample temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Flash**

| Flash point, D93 A - bench readings and working (LM-01 section 6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a bench record or a certificate. Black = formula. Orange = a reading set aside or moved, with the reason beside it.  New barometer (in Hg readings, from 3/9) is corrected to true lab pressure with the offset on the Checks tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Date/time | Run | Thermom. | Flash observed, F | Baro as read | Unit | Init | Remarks | Use run? | Therm. corr., F | True lab pressure, mm Hg | Baro corr., F | Corrected flash, F | Pair within 3 F? | BATCH flash, F |
| U26-031 | 3/2 15:00 | 1 | T9F-1150 | 147 | 745 | mm Hg | LC |   | Yes | 0 | 745 | 0.9 | 147.9 | OK | 148.4 |
| U26-031 | 3/2 15:22 | 2 | T9F-1150 | 148 | 745 | mm Hg | LC |   | Yes | 0 | 745 | 0.9 | 148.9 |   |   |
| U26-032 | 3/3 17:05 | 1 | T9F-1150 | 141 | 740.5 | mm Hg | RC |   | Yes | 0 | 740.5 | 1.17 | 142.17 | OK | 142.67 |
| U26-032 | 3/3 17:27 | 2 | T9F-1150 | 142 | 740.5 | mm Hg | RC |   | Yes | 0 | 740.5 | 1.17 | 143.17 |   |   |
| U26-033 | 3/5 11:30 | 1 | T9F-1150 | 154 | 743 | mm Hg | LC |   | Yes | 0.04 | 743 | 1.02 | 155.06 | OK | 156.07 |
| U26-033 | 3/5 11:52 | 2 | T9F-1150 | 156 | 743 | mm Hg | LC |   | Yes | 0.06 | 743 | 1.02 | 157.08 |   |   |
| U26-034 | 3/7 11:55 | 1 | T9F-1150 | 143 | 744.5 | mm Hg | RC |   | Yes | 0 | 744.5 | 0.93 | 143.93 | OK | 144.93 |
| U26-034 | 3/7 12:17 | 2 | T9F-1150 | 145 | 744.5 | mm Hg | RC |   | Yes | 0 | 744.5 | 0.93 | 145.93 |   |   |
| U26-035 | 3/10 10:20 | 1 | T9F-1150 | 151 | 29.98 | in Hg | LC |   | Yes | 0.01 | 743.712 | 0.9773 | 151.987 | OK | 152.997 |
| U26-035 | 3/10 10:42 | 2 | T9F-1150 | 153 | 29.98 | in Hg | LC |   | Yes | 0.03 | 743.712 | 0.9773 | 154.007 |   |   |
| U26-036 | 3/12 13:20 | 1 | T9F-1150 | 148 | 30.01 | in Hg | RC |   | Yes | 0 | 744.474 | 0.9316 | 148.932 | OK | 149.932 |
| U26-036 | 3/12 13:42 | 2 | T9F-1150 | 150 | 30.01 | in Hg | RC |   | Yes | 0 | 744.474 | 0.9316 | 150.932 |   |   |
| U26-037 | 3/14 09:10 | 1 | T9F-1150 | 129 | 30.02 | in Hg | LC |   | Yes | 0 | 744.728 | 0.9163 | 129.916 | OK | 130.416 |
| U26-037 | 3/14 09:32 | 2 | T9F-1150 | 130 | 30.02 | in Hg | LC | close to the line | Yes | 0 | 744.728 | 0.9163 | 130.916 |   |   |
| U26-038 | 3/15 12:00 | 1 | T9F-1150 | 162 | 30.16 | in Hg | RC |   | Yes | 0.12 | 748.284 | 0.703 | 162.823 | OK | 163.328 |
| U26-038 | 3/15 12:22 | 2 | T9F-1150 | 163 | 30.16 | in Hg | RC |   | Yes | 0.13 | 748.284 | 0.703 | 163.833 |   |   |
| U26-039 | 3/15 17:40 | 1 | T9F-1150 | 136 | 30.19 | in Hg | RC |   | Yes | 0 | 749.046 | 0.6572 | 136.657 | OK | 137.157 |
| U26-039 | 3/15 18:02 | 2 | T9F-1150 | 137 | 30.19 | in Hg | RC |   | Yes | 0 | 749.046 | 0.6572 | 137.657 |   |   |
| U26-040 | 3/17 10:35 | 1 | T9F-1150 | 145 | 30.1 | in Hg | LC |   | Yes | 0 | 746.76 | 0.7944 | 145.794 | OK | 146.294 |
| U26-040 | 3/17 10:57 | 2 | T9F-1150 | 146 | 30.1 | in Hg | LC |   | Yes | 0 | 746.76 | 0.7944 | 146.794 |   |   |
| U26-041 | 3/19 10:35 | 1 | T9F-1150 | 141 | 29.99 | in Hg | RC |   | Yes | 0 | 743.966 | 0.962 | 141.962 | OK | 142.462 |
| U26-041 | 3/19 10:57 | 2 | T9F-1150 | 146 | 29.99 | in Hg | RC | cup not seated right, flame blew out once | No | 0 | 743.966 | 0.962 | 146.962 |   |   |
| U26-041 | 3/19 11:19 | 3 | T9F-1150 | 142 | 29.99 | in Hg | RC | third run, dried cup | Yes | 0 | 743.966 | 0.962 | 142.962 |   |   |
| U26-042 | 3/21 14:20 | 1 | T9F-1150 | 149 | 29.93 | in Hg | LC |   | Yes | 0 | 742.442 | 1.0535 | 150.054 | OK | 151.059 |
| U26-042 | 3/21 14:42 | 2 | T9F-1150 | 151 | 29.93 | in Hg | LC |   | Yes | 0.01 | 742.442 | 1.0535 | 152.064 |   |   |
| U26-041 run 2 (146) is set aside: it is 5 F off run 1 and 4 F off run 3, and the bench remark says the cup was not seated. Runs 1 and 3 agree within 1 F and are averaged (LM-01 section 6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: bench\_gravity\_flash\_2026-03.xlsx, sheet Flash. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Distillation**

| Distillation, D86 - readings and working, both stills (LM-01 section 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a bench record or a certificate. Black = formula. Orange = a reading set aside or moved, with the reason beside it.  Order: thermometer, barometer, cut points. Diesel cut points are on percent recovered (D975), gasoline on percent evaporated (D4814). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Percent recovered, used for look-up | 0 | 5 | 10 | 20 |
| Batch | Source | Started | Thermom. / probe | Pressure as read | Unit | True lab pressure | Basis of readings | Recov., % | Residue, % | Observed loss, % | Row | IBP | 5 | 10 | 20 |
| U26-031 | Sheet M26-062 | 3/2 14:05 | T8F-2087 | 745 | mm Hg | 745 | As measured | 98.2 | 1.3 | 0.5 | Reading as taken, F | 350 | 387 | 407 | 435 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0.5 | 0.5 | 0.465 | 0.325 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.4589 | 1.5255 | 1.5614 | 1.6116 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 351.959 | 389.026 | 409.026 | 436.937 |
| U26-032 | Run 0413 | 3/03 16:25 | S/N 70418 probe | 98.8 | kPa | 98.8 | 101.3 kPa | 98.4 | 1.2 | 0.4 | Reading as taken, C | 174.7 | 194.1 | 205.6 | 221.3 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 346.46 | 381.38 | 402.08 | 430.34 |
| U26-033 | Sheet M26-064 | 3/5 10:30 | T8F-2087 | 743 | mm Hg | 743 | As measured | 97.9 | 1.3 | 0.8 | Reading as taken, F | 360 | 399 | 419 | 448 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0.5 | 0.5 | 0.405 | 0.26 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.6738 | 1.7534 | 1.794 | 1.8529 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 362.174 | 401.253 | 421.199 | 450.113 |
| U26-034 | Run 0414 | 3/07 11:20 | S/N 70418 probe | 99.3 | kPa | 99.3 | 101.3 kPa | 98.3 | 1.2 | 0.5 | Reading as taken, C | 176.2 | 195.9 | 207.2 | 223 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 349.16 | 384.62 | 404.96 | 433.4 |
| U26-035 | Sheet M26-066 | 3/10 09:25 | T8F-2087 | 29.98 | in Hg | 743.712 | As measured | 98.1 | 1.2 | 0.7 | Reading as taken, F | 358 | 395 | 416 | 444 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0.5 | 0.5 | 0.42 | 0.28 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.5998 | 1.6721 | 1.713 | 1.7675 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 360.1 | 397.172 | 418.133 | 446.048 |
| U26-036 | Run 0418 | 3/12 12:25 | S/N 70418 probe | 99.3 | kPa | 99.3 | 101.3 kPa | 98.3 | 1.2 | 0.5 | Reading as taken, C | 179.8 | 199.8 | 211.1 | 226.7 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 355.64 | 391.64 | 411.98 | 440.06 |
| U26-037 | Sheet M26-069 | 3/14 08:55 | T8F-2241 | 30.02 | in Hg | 744.728 | As measured | 98.4 | 1.1 | 0.5 | Reading as taken, F | 330 | 367 | 387 | 416 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0.08 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.4478 | 1.5156 | 1.5522 | 1.6055 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 331.448 | 368.516 | 388.552 | 417.685 |
| U26-038 | Run 0419 | 3/15 11:35 | S/N 70418 probe | 99.7 | kPa | 99.7 | 101.3 kPa | 98.2 | 1.3 | 0.5 | Reading as taken, C | 192.7 | 213.1 | 225 | 240.3 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 378.86 | 415.58 | 437 | 464.54 |
| U26-039 | Run 0420 | 3/15 17:10 | S/N 70418 probe | 99.8 | kPa | 99.8 | 101.3 kPa | 98.5 | 1.1 | 0.4 | Reading as taken, C | 167.6 | 185.7 | 195.6 | 210.6 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 333.68 | 366.26 | 384.08 | 411.08 |
| U26-040 | Sheet M26-071 | 3/17 09:55 | T8F-2241 | 30.11 | in Hg | 747.014 | As measured | 98.2 | 1.2 | 0.6 | Reading as taken, F | 347 | 383 | 403 | 431 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0.015 | 0.155 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.2576 | 1.3137 | 1.3449 | 1.3887 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 348.258 | 384.314 | 404.36 | 432.544 |
| U26-041 | Sheet M26-072 | 3/19 09:40 | T8F-2241 | 29.98 | in Hg | 743.712 | As measured | 98.3 | 1.2 | 0.5 | Reading as taken, F | 344 | 378 | 398 | 426 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0.13 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.5715 | 1.6379 | 1.677 | 1.732 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 345.572 | 379.638 | 399.677 | 427.862 |
| U26-042 | Run 0425 | 3/21 13:25 | S/N 70418 probe | 99 | kPa | 99 | As measured | 98.2 | 1.3 | 0.5 | Reading as taken, C | 179 | 199.7 | 211.2 | 227.1 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0.9356 | 0.9785 | 1.0023 | 1.0352 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 355.884 | 393.221 | 413.964 | 442.643 |
| G26-028 | Run 0412 | 3/02 08:15 | S/N 70418 probe | 99.4 | kPa | 99.4 | 101.3 kPa | 97.4 | 1.1 | 1.5 | Reading as taken, C | 33.1 | 44.9 | 55 | 64.7 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 91.58 | 112.82 | 131 | 148.46 |
| G26-029 | Sheet M26-063 | 3/4 09:10 | T7F-3316 | 739.5 | mm Hg | 739.5 | As measured | 97.3 | 1.1 | 1.6 | Reading as taken, F | 94 | 121 | 141 | 158 |
|   |   |   |   |   |   |   |   |   |   |   | Thermometer correction | 0 | 0.21 | 0.41 | 0.5 |
|   |   |   |   |   |   |   |   |   |   |   | Barometric correction | 1.3628 | 1.4298 | 1.4795 | 1.5215 |
|   |   |   |   |   |   |   |   |   |   |   | Corrected to 760 mm Hg, F | 95.3628 | 122.64 | 142.889 | 160.022 |

… (41 more rows and more columns in the original file)

**Sheet: Vapor pressure**

| Vapor pressure, D5191 - export readings and working (LM-01 section 7) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a bench record or a certificate. Black = formula. Orange = a reading set aside or moved, with the reason beside it. |   |   |   |   |   |   |   |   |   |   |
| Sample | Date/time | Run | Cell temp, C | V/L ratio | Ptot, kPa | Oper | QC within 1.0 kPa? | Mean Ptot, kPa | DVPE, kPa | BATCH DVPE, psi |
| VP-QC | 2026-03-02 07:32 | 1 | 37.8 | 4 | 72.8 | LC | OK |   |   |   |
| G26-028 | 2026-03-02 07:40 | 1 | 37.8 | 4 | 73.8 | LC |   | 73.75 | 67.3888 | 9.7739 |
| G26-028 | 2026-03-02 07:47 | 2 | 37.8 | 4 | 73.7 | LC |   |   |   |   |
| VP-QC | 2026-03-04 08:27 | 1 | 37.8 | 4 | 72.4 | RC | OK |   |   |   |
| G26-029 | 2026-03-04 08:35 | 1 | 37.8 | 4 | 66.2 | RC |   | 66.3 | 60.1995 | 8.7312 |
| G26-029 | 2026-03-04 08:42 | 2 | 37.8 | 4 | 66.4 | RC |   |   |   |   |
| VP-QC | 2026-03-06 07:02 | 1 | 37.8 | 4 | 72.8 | LC | OK |   |   |   |
| G26-030 | 2026-03-06 07:10 | 1 | 37.8 | 4 | 76.7 | LC |   | 76.9 | 70.4285 | 10.2148 |
| G26-030 | 2026-03-06 07:17 | 2 | 37.8 | 4 | 77.1 | LC |   |   |   |   |
| VP-QC | 2026-03-08 07:57 | 1 | 37.8 | 4 | 72.3 | RC | OK |   |   |   |
| G26-031 | 2026-03-08 08:05 | 1 | 37.8 | 4 | 71.5 | RC |   | 71.45 | 65.1693 | 9.452 |
| G26-031 | 2026-03-08 08:12 | 2 | 37.8 | 4 | 71.4 | RC |   |   |   |   |
| VP-QC | 2026-03-10 15:02 | 1 | 37.8 | 4 | 72.3 | LC | OK |   |   |   |
| G26-032 | 2026-03-10 15:10 | 1 | 37.8 | 4 | 74.8 | LC |   | 74.85 | 68.4502 | 9.9279 |
| G26-032 | 2026-03-10 15:17 | 2 | 37.8 | 4 | 74.9 | LC |   |   |   |   |
| VP-QC | 2026-03-12 07:22 | 1 | 37.8 | 4 | 72 | RC | OK |   |   |   |
| G26-033 | 2026-03-12 07:30 | 1 | 37.8 | 4 | 75.5 | RC |   | 75.45 | 69.0293 | 10.0118 |
| G26-033 | 2026-03-12 07:37 | 2 | 37.8 | 4 | 75.4 | RC |   |   |   |   |
| VP-QC | 2026-03-13 09:32 | 1 | 37.8 | 4 | 72.3 | LC | OK |   |   |   |
| G26-034 | 2026-03-13 09:40 | 1 | 37.8 | 4 | 72.8 | LC |   | 72.75 | 66.4237 | 9.6339 |
| G26-034 | 2026-03-13 09:47 | 2 | 37.8 | 4 | 72.7 | LC |   |   |   |   |
| VP-QC | 2026-03-15 06:52 | 1 | 37.8 | 4 | 72.9 | RC | OK |   |   |   |
| G26-035 | 2026-03-15 07:00 | 1 | 37.8 | 4 | 69.9 | RC |   | 69.95 | 63.7218 | 9.2421 |
| G26-035 | 2026-03-15 07:07 | 2 | 37.8 | 4 | 70 | RC |   |   |   |   |
| VP-QC | 2026-03-16 08:22 | 1 | 37.8 | 4 | 72.2 | RC | OK |   |   |   |
| G26-036 | 2026-03-16 08:30 | 1 | 37.8 | 4 | 71.8 | RC |   | 71.8 | 65.507 | 9.501 |
| G26-036 | 2026-03-16 08:37 | 2 | 37.8 | 4 | 71.8 | RC |   |   |   |   |
| VP-QC | 2026-03-18 07:42 | 1 | 37.8 | 4 | 72.2 | LC | OK |   |   |   |
| G26-037 | 2026-03-18 07:50 | 1 | 37.8 | 4 | 69 | LC |   | 68.95 | 62.7567 | 9.1021 |
| G26-037 | 2026-03-18 07:57 | 2 | 37.8 | 4 | 68.9 | LC |   |   |   |   |
| VP-QC | 2026-03-19 14:22 | 1 | 37.8 | 4 | 72.2 | RC | OK |   |   |   |
| G26-038 | 2026-03-19 14:30 | 1 | 37.8 | 4 | 73.9 | RC |   | 74.05 | 67.6783 | 9.8159 |
| G26-038 | 2026-03-19 14:37 | 2 | 37.8 | 4 | 74.2 | RC |   |   |   |   |
| VP-QC | 2026-03-21 07:27 | 1 | 37.8 | 4 | 72.4 | LC | OK |   |   |   |
| G26-039 | 2026-03-21 07:35 | 1 | 37.8 | 4 | 77.2 | LC |   | 77.2 | 70.718 | 10.2568 |
| G26-039 | 2026-03-21 07:42 | 2 | 37.8 | 4 | 77.2 | LC |   |   |   |   |
| Source: vapor\_pressure\_export\_2026-03.csv. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sulfur**

| Total sulfur, D5453 - export readings and working (LM-01 section 8) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a bench record or a certificate. Black = formula. Orange = a reading set aside or moved, with the reason beside it.  mg/kg = ng/uL divided by density (g/mL) at the sample temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sequence | Date/time | Sample | Inj | Area | Conc., ng/uL | Sample temp, F | Conc. from area (check) | Vial mean, ng/uL | QC-10, mg/kg | QC within 1.0? | Opening and closing QC OK? | Density at sample temp, g/mL | Result, mg/kg | BATCH sulfur, mg/kg | Note |
| S26-041 | 2026-03-02 16:30 | QC-10 | 1 | 8995 | 8.42 | 72 | 8.4153 | 8.42 | 9.9988 | OK |   |   |   |   |   |
| S26-041 | 2026-03-02 16:34 | QC-10 | 2 | 9016 | 8.44 | 72 | 8.4354 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 16:38 | QC-10 | 3 | 8983 | 8.4 | 72 | 8.4038 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 16:44 | G26-028 | 1 | 18900 | 17.91 | 72 | 17.9055 | 17.9233 |   |   | OK | 0.733 | 24.4527 | 24.4527 |   |
| S26-041 | 2026-03-02 16:48 | G26-028 | 2 | 18885 | 17.89 | 72 | 17.8912 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 16:52 | G26-028 | 3 | 18966 | 17.97 | 72 | 17.9688 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 16:58 | U26-031 | 1 | 8390 | 7.84 | 72 | 7.8356 | 7.8467 |   |   | OK | 0.8344 | 9.4035 | 9.4035 |   |
| S26-041 | 2026-03-02 17:02 | U26-031 | 2 | 8411 | 7.86 | 72 | 7.8557 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 17:06 | U26-031 | 3 | 8398 | 7.84 | 72 | 7.8432 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 17:12 | QC-10 | 1 | 8928 | 8.35 | 72 | 8.3511 | 8.36 | 9.9276 | OK |   |   |   |   |   |
| S26-041 | 2026-03-02 17:16 | QC-10 | 2 | 8920 | 8.34 | 72 | 8.3434 |   |   |   |   |   |   |   |   |
| S26-041 | 2026-03-02 17:20 | QC-10 | 3 | 8967 | 8.39 | 72 | 8.3884 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:20 | QC-10 | 1 | 8987 | 8.41 | 71 | 8.4076 | 8.3933 | 9.9671 | OK |   |   |   |   |   |
| S26-042 | 2026-03-04 13:24 | QC-10 | 2 | 8954 | 8.38 | 71 | 8.376 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:28 | QC-10 | 3 | 8965 | 8.39 | 71 | 8.3865 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:34 | U26-032 | 1 | 9923 | 9.3 | 71 | 9.3044 | 9.3 |   |   | OK | 0.8315 | 11.1845 | 11.1845 |   |
| S26-042 | 2026-03-04 13:38 | U26-032 | 2 | 9889 | 9.27 | 71 | 9.2718 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:42 | U26-032 | 3 | 9945 | 9.33 | 71 | 9.3255 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:48 | G26-029 | 1 | 24105 | 22.89 | 71 | 22.8926 | 22.8933 |   |   | OK | 0.7401 | 30.9348 | 30.9348 |   |
| S26-042 | 2026-03-04 13:52 | G26-029 | 2 | 24125 | 22.91 | 71 | 22.9118 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 13:56 | G26-029 | 3 | 24088 | 22.88 | 71 | 22.8763 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 14:02 | QC-10 | 1 | 8910 | 8.33 | 71 | 8.3338 | 8.3467 | 9.9117 | OK |   |   |   |   |   |
| S26-042 | 2026-03-04 14:06 | QC-10 | 2 | 8916 | 8.34 | 71 | 8.3396 |   |   |   |   |   |   |   |   |
| S26-042 | 2026-03-04 14:10 | QC-10 | 3 | 8944 | 8.37 | 71 | 8.3664 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 10:30 | QC-10 | 1 | 9032 | 8.45 | 72 | 8.4507 | 8.46 | 10.0463 | OK |   |   |   |   |   |
| S26-043 | 2026-03-06 10:34 | QC-10 | 2 | 9057 | 8.47 | 72 | 8.4747 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 10:38 | QC-10 | 3 | 9037 | 8.46 | 72 | 8.4555 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 10:44 | U26-033 | 1 | 11268 | 10.59 | 72 | 10.5931 | 10.5833 |   |   | OK | 0.8422 | 12.5669 | 12.5669 |   |
| S26-043 | 2026-03-06 10:48 | U26-033 | 2 | 11247 | 10.57 | 72 | 10.573 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 10:52 | U26-033 | 3 | 11263 | 10.59 | 72 | 10.5883 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 10:58 | G26-030 | 1 | 15247 | 14.41 | 72 | 14.4055 | 14.4867 |   |   | OK | 0.731 | 19.8178 | 19.8178 |   |
| S26-043 | 2026-03-06 11:02 | G26-030 | 2 | 15361 | 14.51 | 72 | 14.5147 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 11:06 | G26-030 | 3 | 15390 | 14.54 | 72 | 14.5425 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 11:12 | QC-10 | 1 | 9077 | 8.49 | 72 | 8.4938 | 8.4533 | 10.0384 | OK |   |   |   |   |   |
| S26-043 | 2026-03-06 11:16 | QC-10 | 2 | 8982 | 8.4 | 72 | 8.4028 |   |   |   |   |   |   |   |   |
| S26-043 | 2026-03-06 11:20 | QC-10 | 3 | 9053 | 8.47 | 72 | 8.4708 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:10 | QC-10 | 1 | 8980 | 8.4 | 71 | 8.4009 | 8.42 | 9.9988 | OK |   |   |   |   |   |
| S26-044 | 2026-03-08 13:14 | QC-10 | 2 | 9004 | 8.42 | 71 | 8.4239 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:18 | QC-10 | 3 | 9026 | 8.44 | 71 | 8.445 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:24 | U26-034 | 1 | 14029 | 13.24 | 71 | 13.2385 | 13.2433 |   |   | OK | 0.8339 | 15.8808 | 15.8808 |   |
| S26-044 | 2026-03-08 13:28 | U26-034 | 2 | 14020 | 13.23 | 71 | 13.2299 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:32 | U26-034 | 3 | 14048 | 13.26 | 71 | 13.2567 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:38 | G26-031 | 1 | 21067 | 19.98 | 71 | 19.9818 | 20.0667 |   |   | OK | 0.7356 | 27.279 | 27.279 |   |
| S26-044 | 2026-03-08 13:42 | G26-031 | 2 | 21123 | 20.04 | 71 | 20.0355 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:46 | G26-031 | 3 | 21274 | 20.18 | 71 | 20.1801 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 13:52 | QC-10 | 1 | 8987 | 8.41 | 71 | 8.4076 | 8.4467 | 10.0305 | OK |   |   |   |   |   |
| S26-044 | 2026-03-08 13:56 | QC-10 | 2 | 9050 | 8.47 | 71 | 8.468 |   |   |   |   |   |   |   |   |
| S26-044 | 2026-03-08 14:00 | QC-10 | 3 | 9045 | 8.46 | 71 | 8.4632 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 17:40 | QC-10 | 1 | 8996 | 8.42 | 72 | 8.4162 | 8.38 | 9.9513 | OK |   |   |   |   |   |
| S26-045 | 2026-03-10 17:44 | QC-10 | 2 | 8948 | 8.37 | 72 | 8.3702 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 17:48 | QC-10 | 3 | 8924 | 8.35 | 72 | 8.3472 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 17:54 | U26-035 | 1 | 9766 | 9.15 | 72 | 9.154 | 9.17 |   |   | OK | 0.8404 | 10.9117 | 10.9117 |   |
| S26-045 | 2026-03-10 17:58 | U26-035 | 2 | 9797 | 9.18 | 72 | 9.1837 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 18:02 | U26-035 | 3 | 9794 | 9.18 | 72 | 9.1808 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 18:08 | G26-032 | 1 | 26081 | 24.79 | 72 | 24.7859 | 24.71 |   |   | OK | 0.7367 | 33.542 | 33.542 |   |
| S26-045 | 2026-03-10 18:12 | G26-032 | 2 | 25951 | 24.66 | 72 | 24.6613 |   |   |   |   |   |   |   |   |
| S26-045 | 2026-03-10 18:16 | G26-032 | 3 | 25972 | 24.68 | 72 | 24.6814 |   |   |   |   |   |   |   |   |

… (95 more rows in the original file)

**Sheet: Calculated**

| Calculated lines: cetane index (D4737 A), DI and TV/L=20 (D4814) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cetane index, D4737 Procedure A (temperatures in C at 760 mm Hg, percent recovered) |   |   |   |   |   |   |   |   |   |
| Batch | Density 15 C | T10, C | T50, C | T90, C | B | T10N | T50N | T90N | CCI |
| U26-031 | 0.8396 | 209.459 | 260.96 | 325.242 | 0.0372 | -5.5409 | 0.96 | 15.2422 | 49.3846 |
| U26-032 | 0.8363 | 205.6 | 257.2 | 321.7 | 0.0493 | -9.4 | -2.8 | 11.7 | 49.6334 |
| U26-033 | 0.8473 | 216.222 | 268.843 | 338.746 | 0.0096 | 1.2217 | 8.8427 | 28.7461 | 48.5586 |
| U26-034 | 0.8387 | 207.2 | 259.4 | 323.9 | 0.0405 | -7.8 | -0.6 | 13.9 | 49.2616 |
| U26-035 | 0.8455 | 214.518 | 267.135 | 338.694 | 0.0159 | -0.4817 | 7.1349 | 28.6939 | 48.8149 |
| U26-036 | 0.8424 | 211.1 | 263.3 | 328.3 | 0.0268 | -3.9 | 3.3 | 18.3 | 48.8718 |
| U26-037 | 0.8313 | 198.085 | 251.187 | 318.037 | 0.0678 | -16.9154 | -8.8127 | 8.0373 | 49.8299 |
| U26-038 | 0.855 | 225 | 277.2 | 341.1 | -0.0174 | 10 | 17.2 | 31.1 | 47.6653 |
| U26-039 | 0.8273 | 195.6 | 246.1 | 314.4 | 0.0825 | -19.4 | -13.9 | 4.4 | 50.1065 |
| U26-040 | 0.8379 | 206.867 | 258.313 | 323.495 | 0.0431 | -8.1334 | -1.6867 | 13.4953 | 49.3186 |
| U26-041 | 0.8354 | 204.265 | 256.286 | 320.358 | 0.0524 | -10.735 | -3.7141 | 10.3581 | 49.6733 |
| U26-042 | 0.8435 | 212.202 | 264.41 | 330.046 | 0.0232 | -2.7977 | 4.4101 | 20.0457 | 48.7918 |
| Driveability index and TV/L=20, D4814 (temperatures in F, percent evaporated; no ethanol) |   |   |   |   |   |   |   |   |   |
| Batch | DVPE, psi | T10, F | T50, F | T90, F | DI | TV/L=20, F |   |   |   |
| G26-028 | 9.7739 | 125.546 | 210.497 | 329.261 | 1149.07 | 135.421 |   |   |   |
| G26-029 | 8.7312 | 136.41 | 216.489 | 332.516 | 1186.6 | 142.887 |   |   |   |
| G26-030 | 10.2148 | 122.429 | 206.404 | 325.311 | 1128.17 | 132.294 |   |   |   |
| G26-031 | 9.452 | 127.99 | 212.583 | 331.635 | 1161.37 | 137.584 |   |   |   |
| G26-032 | 9.9279 | 128.949 | 212.806 | 335.877 | 1167.72 | 135.863 |   |   |   |
| G26-033 | 10.0118 | 124.275 | 208.17 | 326.962 | 1137.88 | 133.795 |   |   |   |
| G26-034 | 9.6339 | 126.292 | 211.446 | 329.866 | 1153.64 | 136.305 |   |   |   |
| G26-035 | 9.2421 | 130.397 | 215.498 | 334.705 | 1176.8 | 139.422 |   |   |   |
| G26-036 | 9.501 | 128.919 | 212.709 | 332.384 | 1163.89 | 137.59 |   |   |   |
| G26-037 | 9.1021 | 132.018 | 217.804 | 341.205 | 1192.64 | 140.712 |   |   |   |
| G26-038 | 9.8159 | 125.571 | 209.132 | 327.916 | 1143.67 | 135.022 |   |   |   |
| G26-039 | 10.2568 | 121.481 | 205.076 | 323.572 | 1121.02 | 131.706 |   |   |   |

**Sheet: Checks**

| Checks behind the judgment calls |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Everything a call in the memo rests on, with its source. |   |   |   |   |   |   |   |   |   |
| 1. The new barometer reads sea-level pressure, not lab pressure |   |   |   |   |   |   |   |   |   |
| Log 3/9 09:30: out of the box it read 29.24. It was reset to 29.94 to match Executive Airport. Airports report pressure reduced to sea level; the methods need true pressure in the lab, 655 ft up. Every "in Hg" reading since 3/9 is therefore high by the size of that reset. |   |   |   |   |   |   |   |   |   |
| As found, in Hg | 29.24 |   |   |   |   |   |   |   |   |
| Set to, in Hg | 29.94 |   |   |   |   |   |   |   |   |
| Expected from 655 ft elevation | -0.7015 | Standard atmosphere, as a cross-check only. |   |   |   |   |   |   |   |
| OFFSET USED, in Hg | -0.7 | Change B6 or B7 and every flash and manual still result follows. |   |   |   |   |   |   |   |
| Cross-check: auto still cell sensor against the barometer on the same day. The sensor passed against a traceable gauge on 1/22/2026. |   |   |   |   |   |   |   |   |   |
| Pairing | Still, kPa | Still, in Hg | Barometer as read | Unit | Barometer, in Hg | Barometer minus still |   |   |   |
| 3/3, old barometer | 98.8 | 29.1756 | 740.5 | mm Hg | 29.1535 | -0.0221 |   |   |   |
| 3/7, old barometer | 99.3 | 29.3233 | 744.5 | mm Hg | 29.311 | -0.0123 |   |   |   |
| 3/12, new barometer | 99.3 | 29.3233 | 30.01 | in Hg | 30.01 | 0.6867 |   |   |   |
| 3/15 midday, new | 99.7 | 29.4414 | 30.16 | in Hg | 30.16 | 0.7186 |   |   |   |
| 3/15 evening, new | 99.8 | 29.4709 | 30.19 | in Hg | 30.19 | 0.7191 |   |   |   |
| 3/21, new barometer | 99 | 29.2347 | 29.93 | in Hg | 29.93 | 0.6953 |   |   |   |
| Weekly toluene check, manual still. Must be 231.1 +/- 1.0 F. It only looked low because of the barometer. |   |   |   |   |   |   |   |   |   |
| Date | T50 read, F | Therm. corr. | Baro as read | Unit | As logged, F | With true pressure, F | In range? |   |   |
| 3/4 | 229 | 0.2 | 739.5 | mm Hg | 230.895 | 230.895 | OK |   |   |
| 3/11 | 229.5 | 0.2 | 30.13 | in Hg | 229.261 | 230.733 | OK |   |   |
| 3/18 | 229 | 0.2 | 29.86 | in Hg | 229.329 | 230.799 | OK |   |   |
| 2. Auto still runs 0419 and 0420 carry each other's batch number |   |   |   |   |   |   |   |   |   |
| Run 0419 is labelled U26-039 and started 3/15 11:35. U26-039 was not drawn until 16:20 (log). U26-038 was drawn at 10:40. Run 0420, labelled U26-038, started 17:10 with U26-039 already drawn. It is the only test in March that starts before its sample was drawn. The log also says the heavy overnight … |   |   |   |   |   |   |   |   |   |
| Batch | API at 60 F | T50 as printed, F | T90 as printed, F | CCI as printed | T50 as assigned, F | T90 as assigned, F | CCI as assigned | Watson K as printed | Watson K as assigned (other ten batches run 11.70 to 11.79) |
| U26-038 | 33.9094 | 474.98 | 597.92 | 40.4639 | 530.96 | 645.98 | 47.6653 | 11.4293 | 11.6531 |
| U26-039 | 39.4435 | 530.96 | 645.98 | 58.9867 | 474.98 | 597.92 | 50.1065 | 12.043 | 11.8117 |
| Watson K (cube root of T50 in Rankine over specific gravity) is a quick sanity check of boiling range against gravity. It is not a certificate line. |   |   |   |   |   |   |   |   |   |
| 3. U26-036 sulfur: what the valid number is likely to be |   |   |   |   |   |   |   |   |   |
| The analyzer read low by the end of sequence S26-046. G26-033, run just before U26-036, was rerun with good QC on 3/13 and gives the size of the error at that point. The closing QC gives it just after. This is an estimate for planning only. It must not go on a certificate (QS-02 note 2). |   |   |   |   |   |   |   |   |   |
| Basis | Before drift, ng/uL | In drift, ng/uL | Step-up factor | U26-036 as exported, mg/kg | Estimated true, mg/kg | Limit, mg/kg |   |   |   |
| G26-033, rerun over first | 21.8567 | 19.2467 | 1.1356 | 13.5154 | 15.3482 | 15 |   |   |   |
| QC-10, opening over closing | 8.4233 | 7.0367 | 1.1971 | 13.5154 | 16.1788 | 15 |   |   |   |
| 4. U26-037 flash: at the limit, and what it depends on |   |   |   |   |   |   |   |   |   |
| Mean of two runs, F | 129.5 |   |   |   |   |   |   |   |   |
| Barometric correction, true pressure, F | 0.9163 |   |   |   |   |   |   |   |   |
| Corrected flash, F | 130.416 |   |   |   |   |   |   |   |   |
| Corrected flash with barometer as read, F | 129.35 |   |   |   |   |   |   |   |   |
| Reports as 130 against a minimum of 130 at any true lab pressure below 760 mm Hg. Lab pressure at 655 ft was about 745 that morning. The pass does not hinge on the exact offset, but there is no margin in it. |   |   |   |   |   |   |   |   |   |
| 5. Failures by narrow margins |   |   |   |   |   |   |   |   |   |
| Batch and line | Result, unrounded | Reported | Limit | Over by |   |   |   |   |   |
| U26-034 sulfur, mg/kg | 15.8808 | 15.9 | 15 | 0.9 |   |   |   |   |   |
| U26-035 T90, F | 641.649 | 642 | 640 | 2 |   |   |   |   |   |
| U26-033 T90, F | 641.743 | 642 | 640 | 2 |   |   |   |   |   |
| U26-038 T90, F | 645.98 | 646 | 640 | 6 |   |   |   |   |   |
| G26-037 FBP, F | 438.115 | 438 | 437 | 1 |   |   |   |   |   |

**Sheet: Register check**

| Register check - the shift's arithmetic repeated, to show why the register differs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Repeats the four shortcuts (barometer as read, still printouts taken as already corrected and as labelled, gasoline cut at percent recovered, sulfur not divided by density). Orange = does not match the register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Temperatures without loss or true pressure, F |   |   |   | Recreated certificate lines |   |   |   |   |   |   |   |   | Same as register? |   |
| Batch | T10 | T50 | T90 | FBP | API | Flash / DVPE | T10 | T50 | T90 | FBP | Cetane / DI | TV/L | Sulfur | API | Flash / DVPE |
| U26-031 | 409.026 | 501.728 | 617.436 | 662.407 | 37 | 148 |   |   | 617 |   | 49.4 |   | 7.8 | same | same |
| U26-032 | 402.08 | 494.96 | 611.06 | 656.96 | 37.6 | 143 |   |   | 611 |   | 49.6 |   | 9.3 | same | same |
| U26-033 | 421.199 | 515.917 | 641.743 | 683.508 | 35.4 | 156 |   |   | 642 |   | 48.6 |   | 10.6 | same | same |
| U26-034 | 404.96 | 498.92 | 615.02 | 660.02 | 37.1 | 145 |   |   | 615 |   | 49.3 |   | 13.2 | same | same |
| U26-035 | 416.263 | 510.771 | 639.303 | 680.976 | 35.8 | 152 |   |   | 639 |   | 48.5 |   | 9.2 | same | same |
| U26-036 | 411.98 | 505.94 | 622.94 | 667.94 | 36.4 | 149 |   |   | 623 |   | 48.9 |   | 11.3 | same | same |
| U26-037 | 386.745 | 482.126 | 602.2 | 647.636 | 38.6 | 129 |   |   | 602 |   | 49.5 |   | 6.7 | same | same |
| U26-038 | 384.08 | 474.98 | 597.92 | 645.08 | 33.9 | 162 |   |   | 598 |   | 40.5 |   | 10.3 | same | same |
| U26-039 | 437 | 530.96 | 645.98 | 689 | 39.4 | 136 |   |   | 646 |   | 59 |   | 5.8 | same | same |
| U26-040 | 402.519 | 494.925 | 612.003 | 656.357 | 37.3 | 145 |   |   | 612 |   | 49 |   | 8.6 | same | same |
| U26-041 | 397.846 | 491.285 | 606.369 | 652.801 | 37.8 | 141 |   |   | 606 |   | 49.4 |   | 8.2 | same | same |
| U26-042 | 412.16 | 505.94 | 623.84 | 668.66 | 36.2 | 150 |   |   | 624 |   | 48.5 |   | 12.2 | same | same |
| G26-028 | 131 | 213.98 | 334.04 | 411.98 | 59.8 | 9.8 | 131 | 214 | 334 | 412 | 1172 | 137 | 17.9 | same | same |
| G26-029 | 142.889 | 219.989 | 337.597 | 416.651 | 58.1 | 8.7 | 143 | 220 | 338 | 417 | 1212 | 145 | 22.9 | same | same |
| G26-030 | 128.257 | 210.535 | 331.027 | 408.957 | 60.3 | 10.2 | 128 | 211 | 331 | 409 | 1155 | 134 | 14.5 | same | same |
| G26-031 | 132.98 | 215.96 | 336.02 | 415.04 | 59.2 | 9.5 | 133 | 216 | 336 | 415 | 1183 | 139 | 20.1 | same | same |
| G26-032 | 133.188 | 215.188 | 339.408 | 418.289 | 58.8 | 9.9 | 133 | 215 | 339 | 418 | 1185 | 137 | 24.7 | same | same |
| G26-033 | 129.92 | 212 | 332.06 | 410 | 60 | 10 | 130 | 212 | 332 | 410 | 1163 | 136 | 21.9 | same | same |
| G26-034 | 130.5 | 213.598 | 332.939 | 411.796 | 59.5 | 9.6 | 131 | 214 | 333 | 412 | 1169 | 138 | 16.3 | same | same |
| G26-035 | 134.953 | 217.868 | 338.078 | 416.915 | 58.5 | 9.2 | 135 | 218 | 338 | 417 | 1194 | 141 | 26.9 | same | same |
| G26-036 | 134.06 | 215.96 | 336.92 | 415.94 | 59 | 9.5 | 134 | 216 | 337 | 416 | 1186 | 139 | 19 | same | same |
| G26-037 | 135.68 | 219.56 | 344.12 | 436.1 | 57.9 | 9.1 | 136 | 220 | 344 | 436 | 1206 | 142 | 28.5 | same | same |
| G26-038 | 130.14 | 211.208 | 331.466 | 409.265 | 59.7 | 9.8 | 130 | 211 | 331 | 409 | 1160 | 136 | 15.7 | same | same |
| G26-039 | 125.78 | 207.68 | 327.38 | 405.32 | 60.6 | 10.3 | 126 | 208 | 327 | 405 | 1139 | 133 | 13.6 | same | same |
| Register lines recreated: |   |   | 168 | of 168 |   |   |   |   |   |   |   |   |   |   |   |
| The causes listed on Start here account for every register number. There are no stray typing errors behind it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (3 more sheets in the original file: Limits, Calibration, Register)

## LAB-0417\_memo\_March\_batch\_results.docx

[Open the file](output/LAB-0417_memo_March_batch_results.docx) · Word document, 38 KB

**To:** Nadia Grant **Cc:** Teresa Vandenberg, Jessica Lucas **From:** Day shift lead operator **Date:** 3/25/2026

**Subject:** LAB-0417, March batch results. What loads, what does not, who to call

##### Decide tonight

1.  **Stop the U26-036 lift (Tk 14, Thursday 06:00) and pull C26-118.** It has no valid sulfur result: the check sample failed on 3/12 and the batch was never rerun. I estimate 15.3 to 16.2 mg/kg against a 15.0 maximum. Warn Ellis County. Tk 16 passes and is unsold if you want to offer it (77,500 gal against 83,600).

2.  **Tell Christine about two shipped Blackland batches that fail,** before she finds them: U26-034 and U26-038.

3.  **Call Cross Timbers (U26-035) and White Rock (G26-037).** Those two fail as well. Ask all three customers to hold whatever is left.

##### Tanks

| **Tank, batch**                | **Load?**   | **Condition**                                                         |
|--------------------------------|-------------|-----------------------------------------------------------------------|
| Tk 14, U26-036                 | **NO**      | Sulfur rerun must come back 15.0 or less first                        |
| Tk 15, U26-033                 | **NO**      | T90 642, max 640. The hold is right. Re-blend or reprocess            |
| Tk 12, U26-039                 | **Not yet** | Passes (T90 598), but rerun the distillation before certifying        |
| Tk 11, U26-041                 | **Yes**     | Lifts Fri 3/27. REVISED certificate first                             |
| Tk 17, U26-042                 | **Yes**     | Blackland, Mon 3/30. REVISED certificate first. Sulfur 14.5, max 15.0 |
| Tk 16, U26-037                 | **Yes**     | Take off hold, issue certificate. Flash 130, min 130                  |
| Tk 22, G26-029                 | **Yes**     | Take off hold, issue certificate. T10 136, max 140                    |
| Tk 21, G26-039; Tk 23, G26-038 | **Yes**     | REVISED certificates first                                            |

##### Certificates already out

| **Certificate, batch** | **Customer, shipped** | **Fails on**                                  |
|------------------------|-----------------------|-----------------------------------------------|
| C26-113, U26-034       | Blackland, 3/9        | Sulfur 15.9, max 15.0 (certificate says 13.2) |
| C26-122, U26-038       | Blackland, 3/18       | T90 646, max 640 (certificate says 598)       |
| C26-115, U26-035       | Cross Timbers, 3/12   | T90 642, max 640 (certificate says 639)       |
| C26-126, G26-037       | White Rock, 3/20      | End point 438, max 437 (certificate says 436) |

Jessica: issue these four as REVISED, copy Teresa. Teresa: decide whether U26-034, shipped over 15 ppm, has to be reported. The other 15 issued certificates still pass, but the analyzer units were never converted, so every one shows sulfur too low. Gasoline T10, T50 and T90 are wrong too. All 15 need REVISED copies: the four in tank before they load, then Blackland's C26-109 and C26-116, then the other nine (Decisions tab).

##### Reruns, in this order, from the retains

**Before any rerun,** take 0.70 in Hg off the lab barometer reading. Since the 3/17 service the auto still no longer corrects for pressure, so that has to be done by hand.

- **U26-036 sulfur, tonight.** Check sample good at both ends (9.0 to 11.0 mg/kg). At 15.0 or less, issue REVISED and load. Over 15.0, Tk 14 goes on hold. Run **U26-034** in the same sequence.

- **U26-039 distillation,** then **U26-038.** The first frees Tk 12.

- **U26-035 distillation,** then **G26-037.**

U26-034, 038, 035 and G26-037 are back-up only. Their results stand; do not hold the calls for them.

##### My judgment calls

- **Barometer.** On 3/9 it was set to the airport number, which is sea level. I took 0.70 off every reading since. The auto still's own sensor agrees. This fails U26-035 and clears U26-037.

- **U26-038 and U26-039 still printouts are swapped.** The one marked U26-039 started at 11:35, before that batch was drawn at 16:20. Gravity and cetane index agree.

- **U26-037 has no margin on flash.** I would release it: both runs agree, and 130 meets the limit.

- **U26-036 estimate** comes from how far the analyzer had drifted. It is for planning, not for a certificate.
