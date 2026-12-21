# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-23\_Aguilar\_KED\_trial.eml

[Open the file](inputs/2026-04-23_Aguilar_KED_trial.eml) · email, 2 KB

```
From: Jose Aguilar <j.aguilar@stansburymineral.com>
To: Emeka Harris <e.harris@stansburymineral.com>
Cc: Linh Cruz <l.cruz@stansburymineral.com>
Date: Thu, 23 Apr 2026 16:12:08 -0600
Subject: KED trial on EL-02, 22 April

Emeka,

I finished the helium trial yesterday. The export is saved as
KED_trial_2026-04-22.csv. I read every tube in both modes.

Arsenic standard at 10 ug/L:
   Standard mode   82,385 cps
   KED             11,355 cps

That is a loss of 86 % of the signal. Lead lost about 44 %. We are trying
to get lower LOQs, so I do not think KED takes us in the right direction.
I did not calculate concentrations for the KED readings.

I did work up arsenic in Standard mode with our equation and Y-89:
   Basin Drops Original   151 ug/L at 1:50, 155 ug/L at 1:200
   Trailhead Concentrate   51 ug/L at 1:50, 50 ug/L at 1:100, 52 ug/L at 1:200
   1 ug/L spikes           93 to 107 % across the five products

The results do not move with dilution and the spikes come back. The chloride
check has passed in every batch since we added it in 2023. I take that as
proof that the arsenic results are right as they are.

I used the lower standards (0.05 to 10 ug/L) because I expected weak signals.
The lots came from the March and April batches. Aliquots were pipetted as
usual and I wrote down the masses.

I would prefer to stay in Standard mode and spend the time on the dilution.

Jose

Jose Aguilar
QC Analyst, Stansbury Mineral Products, Inc.
Salt Lake City, Utah
```

## EL-02\_equipment\_file\_extract.pdf

[Open the file](inputs/EL-02_equipment_file_extract.pdf) · PDF, 4 KB

```
EL-02 equipment file   printed 13 May 2026
Page 1
Equipment File EL-02: ICP-MS
Stansbury Mineral Products, Inc., QC Laboratory. Extract printed 13 May 2026 by E. Harris.
1 Configuration
Item
Detail
Type
Single quadrupole ICP-MS with collision cell. Installed August 2016, purchased refurbished
Cell gas
One channel, plumbed for helium (KED). Helium regulator in place. KED tune saved as
EL_KED_0422 on 22 Apr 2026
Change from Standard to KED
30 s stabilization within a tube. The change back takes place during the rinse
KED reading time
90 s for As, Cd, Hg and Pb with internal standards, 3 replicates
Nebulizer and chamber
Concentric glass, 0.4 mL/min; cyclonic, 2 C
Aerosol (argon) dilution
Not fitted
Detector
Dual stage: pulse counting at low signal, analog at high signal (above about 1.2 million
cps). Cross-calibrated monthly
Online addition
Internal standard by mixing tee, constant ratio
Hours
Attended shift 07:30 to 15:00, 7.5 h
2 Routine maintenance, November 2025 to April 2026
Date
Work
By
28 Oct 2025
Dual detector cross-calibration. Pump tubing changed
JA
19 Nov 2025
Cones cleaned: white salt deposit on sampler
JA
26 Nov 2025
Dual detector cross-calibration
LC
3 Dec 2025
Cones cleaned, deposit on sampler and skimmer
LC
26 Dec 2025
Dual detector cross-calibration. Torch cleaned
EH
26 Jan 2026
Dual detector cross-calibration. New sampler cone
JA
4 Feb 2026
Cones cleaned, sampler orifice partly blocked
LC
25 Feb 2026
Dual detector cross-calibration
LC
4 Mar 2026
Cones cleaned, salt deposit
LC
18 Mar 2026
Cones cleaned, salt deposit. Pump tubing changed
LC
27 Mar 2026
Dual detector cross-calibration
JA
22 Apr 2026
KED tune and trial run. Clean cones fitted
JA
27 Apr 2026
Dual detector cross-calibration
EH
29 Apr 2026
Cones cleaned, salt deposit
LC
3 Related equipment
Item
Last check
Result
Pipette P-07, 100 to 1000 uL (J. Aguilar)
9 Feb 2026, gravimetric with water, 10 drops
of 1.000 mL
Mean 0.998 mL, CV 0.2 %.
Pass
Pipette P-11, 100 to 1000 uL (L. Cruz)
9 Feb 2026, gravimetric with water, 10 drops
of 1.000 mL
Mean 0.999 mL, CV 0.2 %.
Pass
Balance BAL-03, 220 g x 0.1 mg
12 Jan 2026, external
Pass. Daily check weights
within tolerance
Acid lots in use
Nitric acid lot 4125030 since 2 Oct 2025; lot
4126011 since 9 Feb 2026
Certificates: Pb below 0.01
ug/L in the bottle for both lots
```

## ICPMS\_raw\_export\_EL-26-010\_to\_017.csv

[Open the file](inputs/ICPMS_raw_export_EL-26-010_to_017.csv) · CSV table, 54 KB

| # Stansbury Mineral Products | Inc. - QC Laboratory - ICP-MS EL-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Export: elemental runs EL-26-010 to EL-26-017 | first pass. Method file EL\_TM014\_r6. Mode: Standard. Intensities = mean cps of 3 replicates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # As\_ugL | Cd\_ugL | Hg\_ugL | Pb\_ugL = result in the measured solution as calculated by the method file. Hg standards and spikes are one tenth of Nominal\_ugL. |   |   |   |   |   |   |   |   |   |   |   |   |
| # Exported 2026-05-12 08:51 J. Aguilar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Seq | AcqTime | SampleID | Type | Product | Lot | Dilution | Nominal\_ugL | m75\_As | m77 | m82 | m111\_Cd | m202\_Hg | m206-208\_Pb | IS\_Sc45 |
| EL-26-010 | 1 | 2026-03-10 09:23 | Rinse | RB |   |   | 1 |   | 45 | 156 | 211 | 7 | 51 | 99 | 904728 |
| EL-26-010 | 2 | 2026-03-10 09:26 | CAL0 | CAL |   |   | 1 | 0.0 | 37 | 164 | 227 | 10 | 45 | 133 | 933600 |
| EL-26-010 | 3 | 2026-03-10 09:29 | CAL1 | CAL |   |   | 1 | 0.5 | 4239 | 144 | 211 | 2597 | 517 | 21281 | 917622 |
| EL-26-010 | 4 | 2026-03-10 09:32 | CAL2 | CAL |   |   | 1 | 1.0 | 8421 | 172 | 217 | 5311 | 998 | 43195 | 921772 |
| EL-26-010 | 5 | 2026-03-10 09:35 | CAL3 | CAL |   |   | 1 | 5.0 | 40779 | 127 | 207 | 25353 | 4937 | 209929 | 898647 |
| EL-26-010 | 6 | 2026-03-10 09:38 | CAL4 | CAL |   |   | 1 | 10.0 | 83172 | 149 | 202 | 51623 | 9743 | 419505 | 904864 |
| EL-26-010 | 7 | 2026-03-10 09:41 | CAL5 | CAL |   |   | 1 | 50.0 | 414861 | 178 | 203 | 259563 | 48650 | 2158331 | 915678 |
| EL-26-010 | 8 | 2026-03-10 09:44 | CAL6 | CAL |   |   | 1 | 100.0 | 831307 | 167 | 215 | 515618 | 96312 | 4402768 | 902979 |
| EL-26-010 | 9 | 2026-03-10 09:47 | Rinse | RB |   |   | 1 |   | 35 | 148 | 201 | 5 | 1776 | 89 | 903919 |
| EL-26-010 | 10 | 2026-03-10 09:50 | Rinse | RB |   |   | 1 |   | 46 | 166 | 217 | 9 | 640 | 123 | 915083 |
| EL-26-010 | 11 | 2026-03-10 09:53 | ICV | ICV |   |   | 1 | 10.0 | 81642 | 177 | 197 | 51739 | 9854 | 422844 | 905037 |
| EL-26-010 | 12 | 2026-03-10 09:56 | ICB | ICB |   |   | 1 |   | 36 | 157 | 217 | 9 | 255 | 137 | 897333 |
| EL-26-010 | 13 | 2026-03-10 09:59 | ICS-Cl | ICS |   |   | 1 |   | 34167 | 10928 | 213 | 11 | 112 | 193 | 433593 |
| EL-26-010 | 14 | 2026-03-10 10:02 | MB-1 | MB |   |   | 1 |   | 77 | 156 | 201 | 10 | 93 | 923 | 899740 |
| EL-26-010 | 15 | 2026-03-10 10:05 | LCS | LCS |   |   | 1 | 5.0 | 40624 | 157 | 209 | 25779 | 4773 | 214229 | 889512 |
| EL-26-010 | 16 | 2026-03-10 10:08 | BDO-2603-21-B | SMP | BDO | BDO-2603-21 | 50 |   | 46266 | 11361 | 2046 | 5942 | 183 | 36167 | 470746 |
| EL-26-010 | 17 | 2026-03-10 10:11 | BDO-2603-21-M | SMP | BDO | BDO-2603-21 | 50 |   | 46779 | 11343 | 2085 | 6087 | 199 | 36417 | 465801 |
| EL-26-010 | 18 | 2026-03-10 10:14 | BDO-2603-21-E | SMP | BDO | BDO-2603-21 | 50 |   | 44614 | 11045 | 1977 | 5897 | 185 | 35645 | 459888 |
| EL-26-010 | 19 | 2026-03-10 10:17 | BDO-2603-22-B | SMP | BDO | BDO-2603-22 | 50 |   | 44823 | 11092 | 2036 | 6326 | 174 | 37645 | 445630 |
| EL-26-010 | 20 | 2026-03-10 10:20 | BDO-2603-22-M | SMP | BDO | BDO-2603-22 | 50 |   | 45412 | 11015 | 1964 | 6204 | 173 | 38011 | 452339 |
| EL-26-010 | 21 | 2026-03-10 10:23 | BDO-2603-22-E | SMP | BDO | BDO-2603-22 | 50 |   | 42291 | 10343 | 1947 | 6259 | 171 | 36387 | 448177 |
| EL-26-010 | 22 | 2026-03-10 10:26 | BDO-2603-22-E MS | MS | BDO | BDO-2603-22 | 50 | 5.0 | 63566 | 10360 | 1826 | 22185 | 3383 | 191728 | 419335 |
| EL-26-010 | 23 | 2026-03-10 10:29 | BDL-2603-07-B | SMP | BDL | BDL-2603-07 | 50 |   | 42599 | 10566 | 2085 | 5345 | 215 | 36885 | 429087 |
| EL-26-010 | 24 | 2026-03-10 10:32 | CCV | CCV |   |   | 1 | 10.0 | 75263 | 161 | 216 | 49491 | 9359 | 417353 | 804045 |
| EL-26-010 | 25 | 2026-03-10 10:35 | CCB | CCB |   |   | 1 |   | 41 | 175 | 214 | 9 | 184 | 149 | 766665 |
| EL-26-010 | 26 | 2026-03-10 10:38 | BDL-2603-07-B MS | MS | BDL | BDL-2603-07 | 50 | 5.0 | 62753 | 10325 | 1983 | 21859 | 3357 | 193065 | 409543 |
| EL-26-010 | 27 | 2026-03-10 10:41 | BDL-2603-07-M | SMP | BDL | BDL-2603-07 | 50 |   | 40762 | 10132 | 1993 | 5142 | 225 | 35565 | 412357 |
| EL-26-010 | 28 | 2026-03-10 10:44 | BDL-2603-07-E | SMP | BDL | BDL-2603-07 | 50 |   | 40141 | 10029 | 1904 | 5073 | 179 | 36074 | 402264 |
| EL-26-010 | 29 | 2026-03-10 10:47 | TSS-2603-12-B | SMP | TSS | TSS-2603-12 | 50 |   | 5051 | 1455 | 282 | 142 | 87 | 3009 | 678400 |
| EL-26-010 | 30 | 2026-03-10 10:50 | TSS-2603-12-B DUP | DUP | TSS | TSS-2603-12 | 50 |   | 5209 | 1453 | 287 | 168 | 77 | 3295 | 677907 |
| EL-26-010 | 31 | 2026-03-10 10:53 | TSS-2603-12-M | SMP | TSS | TSS-2603-12 | 50 |   | 5155 | 1409 | 289 | 159 | 77 | 3175 | 681625 |
| EL-26-010 | 32 | 2026-03-10 10:56 | TSS-2603-12-E | SMP | TSS | TSS-2603-12 | 50 |   | 5123 | 1451 | 286 | 154 | 104 | 2933 | 679650 |
| EL-26-010 | 33 | 2026-03-10 10:59 | TEC-2603-10-B | SMP | TEC | TEC-2603-10 | 50 |   | 17145 | 4281 | 836 | 479 | 87 | 6169 | 540015 |
| EL-26-010 | 34 | 2026-03-10 11:02 | TEC-2603-10-M | SMP | TEC | TEC-2603-10 | 50 |   | 17216 | 4461 | 807 | 470 | 82 | 6678 | 543387 |
| EL-26-010 | 35 | 2026-03-10 11:05 | TEC-2603-10-M DUP | DUP | TEC | TEC-2603-10 | 50 |   | 16811 | 4387 | 826 | 455 | 111 | 6089 | 535809 |
| EL-26-010 | 36 | 2026-03-10 11:08 | CCV | CCV |   |   | 1 | 10.0 | 68547 | 155 | 214 | 46125 | 8734 | 391801 | 727112 |
| EL-26-010 | 37 | 2026-03-10 11:11 | CCB | CCB |   |   | 1 |   | 35 | 161 | 234 | 5 | 173 | 153 | 718489 |
| EL-26-010 | 38 | 2026-03-10 11:14 | TEC-2603-10-E | SMP | TEC | TEC-2603-10 | 50 |   | 16907 | 4396 | 823 | 435 | 159 | 6400 | 536713 |
| EL-26-010 | 39 | 2026-03-10 11:17 | VMB-2603-17-B | SMP | VMB | VMB-2603-17 | 50 |   | 32045 | 8461 | 1551 | 1213 | 173 | 6195 | 408258 |
| EL-26-010 | 40 | 2026-03-10 11:20 | VMB-2603-17-M | SMP | VMB | VMB-2603-17 | 50 |   | 32207 | 8564 | 1476 | 1224 | 167 | 6496 | 401461 |
| EL-26-010 | 41 | 2026-03-10 11:23 | VMB-2603-17-E | SMP | VMB | VMB-2603-17 | 50 |   | 32607 | 8693 | 1582 | 1247 | 159 | 6525 | 392833 |
| EL-26-010 | 42 | 2026-03-10 11:26 | MB-2 | MB |   |   | 1 |   | 71 | 170 | 216 | 17 | 61 | 489 | 685470 |
| EL-26-010 | 43 | 2026-03-10 11:29 | CCV | CCV |   |   | 1 | 10.0 | 64757 | 164 | 195 | 44606 | 8509 | 388869 | 681803 |
| EL-26-010 | 44 | 2026-03-10 11:32 | CCB | CCB |   |   | 1 |   | 48 | 162 | 222 | 10 | 172 | 159 | 684367 |
| EL-26-011 | 1 | 2026-03-17 09:26 | Rinse | RB |   |   | 1 |   | 43 | 163 | 221 | 7 | 46 | 107 | 933891 |
| EL-26-011 | 2 | 2026-03-17 09:29 | CAL0 | CAL |   |   | 1 | 0.0 | 39 | 165 | 210 | 7 | 40 | 157 | 915633 |
| EL-26-011 | 3 | 2026-03-17 09:32 | CAL1 | CAL |   |   | 1 | 0.5 | 4167 | 164 | 210 | 2571 | 540 | 21996 | 924135 |
| EL-26-011 | 4 | 2026-03-17 09:35 | CAL2 | CAL |   |   | 1 | 1.0 | 8563 | 177 | 198 | 5257 | 1052 | 44128 | 941787 |
| EL-26-011 | 5 | 2026-03-17 09:38 | CAL3 | CAL |   |   | 1 | 5.0 | 43281 | 155 | 211 | 26431 | 4961 | 220507 | 940117 |
| EL-26-011 | 6 | 2026-03-17 09:41 | CAL4 | CAL |   |   | 1 | 10.0 | 83901 | 151 | 200 | 52359 | 9823 | 433476 | 925641 |
| EL-26-011 | 7 | 2026-03-17 09:44 | CAL5 | CAL |   |   | 1 | 50.0 | 426379 | 146 | 223 | 264318 | 49269 | 2231694 | 935871 |
| EL-26-011 | 8 | 2026-03-17 09:47 | CAL6 | CAL |   |   | 1 | 100.0 | 856193 | 173 | 211 | 531833 | 99750 | 4588535 | 933755 |
| EL-26-011 | 9 | 2026-03-17 09:50 | Rinse | RB |   |   | 1 |   | 31 | 169 | 201 | 7 | 1801 | 108 | 919689 |
| EL-26-011 | 10 | 2026-03-17 09:53 | Rinse | RB |   |   | 1 |   | 38 | 163 | 207 | 7 | 681 | 105 | 929842 |
| EL-26-011 | 11 | 2026-03-17 09:56 | ICV | ICV |   |   | 1 | 10.0 | 84944 | 163 | 197 | 53655 | 9886 | 433369 | 928822 |

… (297 more rows and more columns in the original file)

## KED\_trial\_2026-04-22.csv

[Open the file](inputs/KED_trial_2026-04-22.csv) · CSV table, 16 KB

| # Stansbury Mineral Products | Inc. - ICP-MS EL-02 - KED trial 22 Apr 2026 - analyst J. Aguilar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Each tube read in Standard mode (STD) then He KED mode. Low standards used: 0 | 0.05 | 0.1 | 0.5 | 1 | 5 | 10 ug/L (Hg one tenth). |   |   |   |   |   |   |   |   |   |
| # Raw intensities only (cps | mean of 3). Concentrations not calculated in this export. Every dilution: one 1.000 mL aliquot by pipette | made up to 50 | 100 or 200 mL. |   |   |   |   |   |   |   |   |   |   |   |   |
| # '+1 ppb' = 1.0 ug/L As | Cd | Pb and 0.1 ug/L Hg added to the final solution |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tube | AcqTime | Mode | SampleID | Type | Product | Lot | Dilution | Nominal\_ugL | Aliquot\_g\_(1.000 mL) | m75\_As | m77 | m82 | m111\_Cd | m202\_Hg | m206-208\_Pb |
| 1 | 2026-04-22 09:42 | STD | Rinse | RB |   |   | 1 |   |   | 31 | 141 | 218 | 9 | 52 | 110 |
| 2 | 2026-04-22 09:47 | STD | L0 | CAL |   |   | 1 | 0.0 |   | 41 | 165 | 211 | 10 | 48 | 113 |
| 3 | 2026-04-22 09:53 | STD | L1 | CAL |   |   | 1 | 0.05 |   | 463 | 157 | 198 | 259 | 95 | 2221 |
| 4 | 2026-04-22 09:58 | STD | L2 | CAL |   |   | 1 | 0.1 |   | 853 | 141 | 216 | 524 | 145 | 4297 |
| 5 | 2026-04-22 10:04 | STD | L3 | CAL |   |   | 1 | 0.5 |   | 4037 | 147 | 229 | 2498 | 519 | 21266 |
| 6 | 2026-04-22 10:09 | STD | L4 | CAL |   |   | 1 | 1.0 |   | 8130 | 165 | 209 | 5073 | 1025 | 41647 |
| 7 | 2026-04-22 10:15 | STD | L5 | CAL |   |   | 1 | 5.0 |   | 40725 | 157 | 223 | 25356 | 4816 | 208775 |
| 8 | 2026-04-22 10:20 | STD | L6 | CAL |   |   | 1 | 10.0 |   | 82385 | 177 | 193 | 51058 | 9574 | 424105 |
| 9 | 2026-04-22 10:26 | STD | Rinse | RB |   |   | 1 |   |   | 43 | 151 | 205 | 7 | 211 | 105 |
| 10 | 2026-04-22 10:31 | STD | Rinse | RB |   |   | 1 |   |   | 38 | 143 | 209 | 8 | 95 | 101 |
| 11 | 2026-04-22 10:37 | STD | MB-01 | MB |   |   | 1 |   |   | 75 | 159 | 201 | 21 | 100 | 311 |
| 12 | 2026-04-22 10:42 | STD | MB-02 | MB |   |   | 1 |   |   | 60 | 143 | 212 | 13 | 59 | 708 |
| 13 | 2026-04-22 10:48 | STD | MB-03 | MB |   |   | 1 |   |   | 55 | 173 | 222 | 9 | 75 | 632 |
| 14 | 2026-04-22 10:53 | STD | MB-04 | MB |   |   | 1 |   |   | 75 | 169 | 212 | 15 | 54 | 708 |
| 15 | 2026-04-22 10:59 | STD | MB-05 | MB |   |   | 1 |   |   | 102 | 159 | 211 | 9 | 63 | 517 |
| 16 | 2026-04-22 11:04 | STD | MB-06 | MB |   |   | 1 |   |   | 85 | 165 | 219 | 11 | 65 | 415 |
| 17 | 2026-04-22 11:10 | STD | MB-07 | MB |   |   | 1 |   |   | 74 | 153 | 227 | 13 | 57 | 491 |
| 18 | 2026-04-22 11:15 | STD | MB-08 | MB |   |   | 1 |   |   | 59 | 169 | 207 | 15 | 49 | 691 |
| 19 | 2026-04-22 11:21 | STD | MB-09 | MB |   |   | 1 |   |   | 71 | 156 | 219 | 19 | 83 | 675 |
| 20 | 2026-04-22 11:26 | STD | MB-10 | MB |   |   | 1 |   |   | 87 | 136 | 195 | 13 | 44 | 770 |
| 21 | 2026-04-22 11:32 | STD | BDO-2604-34 1:50 rep1 | SMP | BDO | BDO-2604-34 | 50 |   | 1.195 | 47441 | 11630 | 2090 | 6090 | 187 | 35202 |
| 22 | 2026-04-22 11:37 | STD | BDO-2604-34 1:50 rep2 | SMP | BDO | BDO-2604-34 | 50 |   | 1.173 | 46403 | 11429 | 2081 | 6014 | 196 | 33932 |
| 23 | 2026-04-22 11:43 | STD | BDO-2604-34 1:200 rep1 | SMP | BDO | BDO-2604-34 | 200 |   | 1.154 | 16912 | 4257 | 819 | 1915 | 100 | 10535 |
| 24 | 2026-04-22 11:48 | STD | BDO-2604-34 1:200 rep2 | SMP | BDO | BDO-2604-34 | 200 |   | 1.191 | 17163 | 4441 | 883 | 1917 | 95 | 10590 |
| 25 | 2026-04-22 11:54 | STD | BDO-2604-34 1:200 +1 ppb | MS | BDO | BDO-2604-34 | 200 | 1.0 | 1.193 | 23713 | 4175 | 889 | 6324 | 956 | 48425 |
| 26 | 2026-04-22 11:59 | STD | CCV | CCV |   |   | 1 | 5.0 |   | 40151 | 181 | 203 | 25376 | 4805 | 207383 |
| 27 | 2026-04-22 12:05 | STD | CCB | CCB |   |   | 1 |   |   | 43 | 171 | 223 | 10 | 129 | 101 |
| 28 | 2026-04-22 12:10 | STD | LMG-2604-33 1:50 rep1 | SMP | LMG | LMG-2604-33 | 50 |   | 1.187 | 52395 | 11287 | 216 | 794 | 152 | 13623 |
| 29 | 2026-04-22 12:16 | STD | LMG-2604-33 1:50 rep2 | SMP | LMG | LMG-2604-33 | 50 |   | 1.125 | 53055 | 11169 | 247 | 791 | 137 | 13247 |
| 30 | 2026-04-22 12:21 | STD | LMG-2604-33 1:200 rep1 | SMP | LMG | LMG-2604-33 | 200 |   | 1.189 | 19693 | 4310 | 221 | 267 | 94 | 4468 |
| 31 | 2026-04-22 12:27 | STD | LMG-2604-33 1:200 rep2 | SMP | LMG | LMG-2604-33 | 200 |   | 1.172 | 19161 | 4171 | 245 | 263 | 80 | 4353 |
| 32 | 2026-04-22 12:32 | STD | LMG-2604-33 1:200 +1 ppb | MS | LMG | LMG-2604-33 | 200 | 1.0 | 1.195 | 26448 | 4251 | 233 | 4853 | 889 | 43481 |
| 33 | 2026-04-22 12:38 | STD | CCV | CCV |   |   | 1 | 5.0 |   | 39374 | 157 | 180 | 24799 | 4684 | 205569 |
| 34 | 2026-04-22 12:43 | STD | CCB | CCB |   |   | 1 |   |   | 46 | 179 | 191 | 9 | 114 | 99 |
| 35 | 2026-04-22 12:49 | STD | TEC-2604-17 1:50 rep1 | SMP | TEC | TEC-2604-17 | 50 |   | 1.071 | 20482 | 5067 | 935 | 500 | 122 | 7251 |
| 36 | 2026-04-22 12:54 | STD | TEC-2604-17 1:50 rep2 | SMP | TEC | TEC-2604-17 | 50 |   | 1.06 | 20028 | 5057 | 935 | 520 | 118 | 6894 |
| 37 | 2026-04-22 13:00 | STD | TEC-2604-17 1:100 rep1 | SMP | TEC | TEC-2604-17 | 100 |   | 1.069 | 11423 | 2940 | 597 | 287 | 105 | 3913 |
| 38 | 2026-04-22 13:05 | STD | TEC-2604-17 1:100 rep2 | SMP | TEC | TEC-2604-17 | 100 |   | 1.079 | 11387 | 2959 | 593 | 295 | 68 | 4055 |
| 39 | 2026-04-22 13:11 | STD | TEC-2604-17 1:100 +1 ppb | MS | TEC | TEC-2604-17 | 100 | 1.0 | 1.077 | 18350 | 3077 | 587 | 4846 | 931 | 42615 |
| 40 | 2026-04-22 13:16 | STD | TEC-2604-17 1:200 rep1 | SMP | TEC | TEC-2604-17 | 200 |   | 1.072 | 5976 | 1654 | 427 | 159 | 99 | 2450 |
| 41 | 2026-04-22 13:22 | STD | TEC-2604-17 1:200 rep2 | SMP | TEC | TEC-2604-17 | 200 |   | 1.082 | 6299 | 1653 | 413 | 141 | 93 | 2212 |
| 42 | 2026-04-22 13:27 | STD | TEC-2604-17 1:200 +1 ppb | MS | TEC | TEC-2604-17 | 200 | 1.0 | 1.067 | 13402 | 1643 | 407 | 4843 | 961 | 42579 |
| 43 | 2026-04-22 13:33 | STD | CCV | CCV |   |   | 1 | 5.0 |   | 39405 | 161 | 213 | 25003 | 4589 | 205837 |
| 44 | 2026-04-22 13:38 | STD | CCB | CCB |   |   | 1 |   |   | 43 | 165 | 197 | 7 | 114 | 99 |
| 45 | 2026-04-22 13:44 | STD | TSS-2603-13 1:50 rep1 | SMP | TSS | TSS-2603-13 | 50 |   | 1.022 | 5766 | 1621 | 305 | 153 | 99 | 3152 |
| 46 | 2026-04-22 13:49 | STD | TSS-2603-13 1:50 rep2 | SMP | TSS | TSS-2603-13 | 50 |   | 1.022 | 5947 | 1623 | 280 | 159 | 97 | 3345 |
| 47 | 2026-04-22 13:55 | STD | TSS-2603-13 1:200 rep1 | SMP | TSS | TSS-2603-13 | 200 |   | 1.019 | 1618 | 541 | 238 | 45 | 67 | 1297 |
| 48 | 2026-04-22 14:00 | STD | TSS-2603-13 1:200 rep2 | SMP | TSS | TSS-2603-13 | 200 |   | 1.025 | 1565 | 539 | 242 | 61 | 74 | 924 |
| 49 | 2026-04-22 14:06 | STD | TSS-2603-13 1:200 +1 ppb | MS | TSS | TSS-2603-13 | 200 | 1.0 | 1.018 | 9297 | 559 | 223 | 5128 | 997 | 42495 |
| 50 | 2026-04-22 14:11 | STD | CCV | CCV |   |   | 1 | 5.0 |   | 39421 | 151 | 205 | 24859 | 4693 | 207102 |
| 51 | 2026-04-22 14:17 | STD | CCB | CCB |   |   | 1 |   |   | 37 | 159 | 208 | 7 | 117 | 105 |
| 52 | 2026-04-22 14:22 | STD | VMB-2604-20 1:50 rep1 | SMP | VMB | VMB-2604-20 | 50 |   | 1.168 | 39289 | 10242 | 1827 | 1241 | 144 | 6708 |
| 53 | 2026-04-22 14:28 | STD | VMB-2604-20 1:50 rep2 | SMP | VMB | VMB-2604-20 | 50 |   | 1.166 | 38749 | 10168 | 1817 | 1197 | 157 | 7145 |
| 54 | 2026-04-22 14:33 | STD | VMB-2604-20 1:100 rep1 | SMP | VMB | VMB-2604-20 | 100 |   | 1.143 | 23299 | 6200 | 1143 | 697 | 101 | 4030 |
| 55 | 2026-04-22 14:39 | STD | VMB-2604-20 1:100 rep2 | SMP | VMB | VMB-2604-20 | 100 |   | 1.134 | 23553 | 6175 | 1215 | 725 | 122 | 3989 |

… (67 more rows and more columns in the original file)

## Product\_composition\_and\_limits.xlsx

[Open the file](inputs/Product_composition_and_limits.xlsx) · Excel workbook, 8 KB

**Sheet: Composition**

| Typical composition, finished liquids - PD-COMP rev 9, 14 Jan 2026 (ion chromatography, gravimetric TDS) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Code | Product | Brine source | TDS (g/100 mL) | Density 20 C (g/mL) | Viscosity 20 C (mPa.s) | Mg (mg/L) | Na (mg/L) | K (mg/L) | Cl (mg/L) | SO4 (mg/L) | Br (mg/L) |
| BDO | Basin Drops Original | Great Salt Lake north arm concentrate | 36.2 | 1.262 | 9.8 | 93000 | 5200 | 3100 | 257000 | 19400 | 2150 |
| BDL | Basin Drops Low-Sodium | Great Salt Lake north arm concentrate, sodium-reduced | 34.9 | 1.254 | 9.1 | 94500 | 1900 | 2600 | 254000 | 12100 | 2310 |
| BDK | Basin Drops Kids | North arm concentrate cut with purified water, natural flavor | 17.6 | 1.131 | 2.9 | 45600 | 2400 | 1500 | 126000 | 9100 | 1060 |
| LMG | Liquid Magnesium 400 | Magnesium chloride solution, Sevier Desert well brine | 33.8 | 1.247 | 12.6 | 86100 | 900 | 300 | 251000 | 420 | 45 |
| TEC | Trailhead Electrolyte Concentrate | North arm concentrate, sea salt, potassium citrate | 13.6 | 1.096 | 2.3 | 14800 | 24100 | 6900 | 81500 | 5200 | 610 |
| TSS | Trailhead Sport Shot | Ready to drink; sea salt, potassium citrate, well-brine MgCl2 | 3.4 | 1.022 | 1.1 | 1700 | 8600 | 1500 | 19300 | 1900 | 60 |
| VMB | Verdane Mineral Drink Base | Contract product for Verdane Beverage Co.; north arm concentrate | 30.5 | 1.218 | 6.7 | 74200 | 8800 | 2700 | 213000 | 15800 | 1750 |

**Sheet: Servings**

| Maximum daily serving by label |   |   |   |
|---|---|---|---|
| Code | Product | Label direction | Maximum daily serving (mL) |
| BDO | Basin Drops Original | 40 drops (2.5 mL) once daily | 2.5 |
| BDL | Basin Drops Low-Sodium | 40 drops (2.5 mL) once daily | 2.5 |
| BDK | Basin Drops Kids | 1 teaspoon (5 mL) daily | 5 |
| LMG | Liquid Magnesium 400 | 1 tablespoon (15 mL) daily | 15 |
| TEC | Trailhead Electrolyte Concentrate | 15 mL in water, up to twice daily | 30 |
| TSS | Trailhead Sport Shot | One bottle (59 mL) daily | 59 |
| VMB | Verdane Mineral Drink Base | 30 mL per finished drink, one daily | 30 |

**Sheet: Limits**

| Elemental limits, ug per maximum daily serving - SPEC-EL rev 4, approved 30 Apr 2026 |   |   |   |
|---|---|---|---|
| Element | In force now | Effective 3 Aug 2026 | Basis of new limit |
| As (total) | 10 | 3 | Customer specification, Verdane and two retail chains; adopted for all products |
| Cd | 4.1 | 4.1 | Unchanged |
| Hg (total) | 2 | 2 | Unchanged |
| Pb | 5 | 0.5 | California Proposition 65 safe harbor level; adopted for all products |

## QP-022\_rev3\_method\_changes\_extract.pdf

[Open the file](inputs/QP-022_rev3_method_changes_extract.pdf) · PDF, 3 KB

```
QP-022 rev 3   6 October 2025   Extract
Page 1
QP-022 Changes to Test Methods (extract)
Stansbury Mineral Products, Inc. Revision 3, effective 6 October 2025. Owner: A. Richards, Document Control.
Approved: L. Owens.
4 Requirements for a quantitative method
4.1 The LOQ in product, multiplied by the maximum daily serving, must be no more than 30 % of the specification
limit for that product.
4.2 The Quality Director may approve an exception to 4.1 for one product. The LOQ must not exceed 50 % of the
limit, and the written reason must be kept with the method.
4.3 LOQ in solution = 10 x the standard deviation of the results of at least 10 separately prepared method blanks
from at least three runs. LOQ in product = LOQ in solution x the dilution.
4.4 If a method covers several products, the requirement applies to each product.
5 Verification of changes
5.1 A change to a validated method may not be used for release until the verification work is complete and
approved. The minimum instrument time is in the table.
Type of change
Instrument-days if filed alone
Sample preparation or dilution, per dilution level
3
Calibration range or curve model
2
Internal standard assignment
2
Cell mode, mass or interference correction
4
Diluent, stabilizer or rinse
2
QC limit or sequence only
0 (document review)
5.2 Changes filed separately are verified one after the other. Each is tested against the method as it stands at that
point.
5.3 Two or more changes may be filed together as one combined change. A combined change needs 7
instrument-days, which covers one dilution level. Add 1 instrument-day for each further dilution level or plasma
condition.
6 Filing
6.1 The change request states the reason, the evidence, the work to be done and the effect on results already
reported.
6.2 Requests are heard at the change control meeting on the last Friday of each month.
```

## Supplier\_quotes\_May2026.xlsx

[Open the file](inputs/Supplier_quotes_May2026.xlsx) · Excel workbook, 6 KB

**Sheet: Quotes**

| Supplier quotes held by Purchasing, valid to 31 July 2026, freight included |   |   |   |   |   |
|---|---|---|---|---|---|
| Quote | Supplier | Item | Price (USD) | Lead time | Note |
| WLS-40217 | Wasatch Lab Supply | Hydrochloric acid, trace metal grade, 500 mL | 186 | 1 week | One bottle lasts about 5 months at 0.5 % v/v |
| WLS-40217 | Wasatch Lab Supply | Gold standard, 1000 mg/L, 100 mL | 72 | 1 week |   |
| WLS-40217 | Wasatch Lab Supply | Custom multi-element standard, As Cd Pb 1 mg/L, Hg 0.1 mg/L, 100 mL | 238 | 3 weeks | Certificate supplied |
| WLS-40217 | Wasatch Lab Supply | Internal standard mix, Sc Ge Y In Tb Bi, 100 mL | 264 | 2 weeks | Same item as in use |
| WLS-40233 | Wasatch Lab Supply | High-purity salts: MgCl2.6H2O, NaCl, Na2SO4, KBr, 25 g each | 310 | 2 weeks | Certified trace metals |
| WLS-40233 | Wasatch Lab Supply | Nitric and hydrochloric acid, double-distilled, annual supply | 4380 | 2 weeks | Standing order |
| BRG-1186 | Beehive Reference &amp; Gas | NIST SRM 1640a, trace elements in natural water, 250 mL | 742 | 2 weeks | Per bottle |
| BRG-1186 | Beehive Reference &amp; Gas | CASS-6, nearshore seawater reference material for trace metals, 500 mL | 415 | 4 weeks | Per bottle |
| BRG-1186 | Beehive Reference &amp; Gas | Helium, 99.9995 %, cylinder | 385 | 3 days | About 4 months at two KED runs a week |
| CLN-0772 | Canyon Lab Equipment | Positive-displacement pipette, 0.1 to 1 mL, with 200 tips | 1130 | 2 weeks |   |
| CLN-0772 | Canyon Lab Equipment | HEPA preparation enclosure, bench top, 4 ft | 3250 | 6 weeks | Installation included |
| CLN-0772 | Canyon Lab Equipment | Aerosol dilution kit for EL-02 with installation | 11400 | 10 weeks | Not fitted on EL-02 at purchase |
| CLN-0772 | Canyon Lab Equipment | Sampler and skimmer cones, nickel, set | 1290 | 2 weeks | Usual spare |

## TM-014\_QC\_log\_Nov2025-Apr2026.xlsx

[Open the file](inputs/TM-014_QC_log_Nov2025-Apr2026.xlsx) · Excel workbook, 70 KB

**Sheet: Batch summary**

| Elemental (TM-014 rev 6) batch log - Nov 2025 to Apr 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch | Date | Prepared and run by | Tubes | Samples | r As | r Cd | r Hg | r Pb | ICV As % | ICV Cd % | ICV Hg % | ICV Pb % | ICS-Cl As (ug/L) | Lowest Y-89 (% of CAL0) | First-pass disposition |
| EL-25-101 | 2025-11-04 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 1 | 100.2 | 99.1 | 101.6 | 97.9 | 0.003 | 57 | Accepted |
| EL-25-102 | 2025-11-11 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9998 | 100.6 | 98.7 | 101.9 | 97.8 | 0.123 | 55 | Accepted |
| EL-25-103 | 2025-11-18 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 1 | 100.5 | 99.4 | 100.7 | 97.5 | -0.055 | 49 | Rejected |
| EL-25-104 | 2025-12-02 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 99 | 102 | 100.3 | 98.1 | -0.046 | 51 | Rejected |
| EL-25-105 | 2025-12-09 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9999 | 99.8 | 98.6 | 102.1 | 99.7 | -0.08 | 58 | Accepted |
| EL-25-106 | 2025-12-16 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 1 | 99.6 | 100.2 | 100 | 99 | 0.051 | 56 | Accepted |
| EL-25-107 | 2025-12-23 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9999 | 100.2 | 102.4 | 100.8 | 97.2 | -0.145 | 58 | Accepted |
| EL-26-001 | 2026-01-06 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 1 | 100.3 | 100.1 | 103.3 | 100.1 | 0.067 | 56 | Accepted |
| EL-26-002 | 2026-01-13 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9999 | 98.7 | 99.3 | 101.3 | 98 | -0.026 | 54 | Accepted |
| EL-26-003 | 2026-01-20 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9998 | 99.6 | 98.3 | 101.6 | 98.7 | -0.04 | 51 | Accepted |
| EL-26-004 | 2026-01-27 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 1 | 100.9 | 101.5 | 101.3 | 100.1 | 0.097 | 54 | Accepted |
| EL-26-005 | 2026-02-03 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 101.6 | 101.1 | 104.3 | 100.4 | -0.061 | 47 | Rejected |
| EL-26-006 | 2026-02-10 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 1 | 100.5 | 99.5 | 101.2 | 98.9 | -0.002 | 54 | Accepted |
| EL-26-007 | 2026-02-17 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 99.1 | 100.5 | 101.5 | 97.8 | -0.076 | 53 | Accepted |
| EL-26-008 | 2026-02-24 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9999 | 101 | 99.8 | 101.9 | 97 | 0.085 | 52 | Accepted |
| EL-26-009 | 2026-03-03 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 98.5 | 96.6 | 101.4 | 98.2 | -0.073 | 51 | Rejected |
| EL-26-010 | 2026-03-10 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 1 | 99.9 | 101.7 | 102.9 | 99.9 | 0.099 | 56 | Accepted |
| EL-26-011 | 2026-03-17 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 100.3 | 102.2 | 100.4 | 97.8 | 0.061 | 53 | Rejected |
| EL-26-012 | 2026-03-24 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9998 | 100.2 | 100.3 | 99.7 | 99.6 | 0.096 | 52 | Accepted |
| EL-26-013 | 2026-03-31 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 98.5 | 100.1 | 101.3 | 97.2 | 0.145 | 53 | Accepted |
| EL-26-014 | 2026-04-07 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9999 | 100.2 | 100.6 | 101 | 97.7 | 0.114 | 55 | Accepted |
| EL-26-015 | 2026-04-14 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 0.9999 | 98.2 | 99.8 | 100.5 | 97.2 | 0.009 | 56 | Accepted |
| EL-26-016 | 2026-04-21 | J. Aguilar | 44 | 18 | 1 | 1 | 1 | 0.9998 | 99.9 | 101.1 | 102.1 | 97.9 | -0.044 | 55 | Accepted |
| EL-26-017 | 2026-04-28 | L. Cruz | 44 | 18 | 1 | 1 | 1 | 1 | 100.7 | 100 | 101.1 | 98.8 | -0.028 | 52 | Rejected |

… (more columns in the original file)

**Sheet: CCV**

| Continuing calibration verification, % of nominal (As, Cd, Pb 10 ug/L; Hg 1 ug/L). Limits 90-110 % |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Batch | Seq | CCV | As % | Cd % | Hg % | Pb % |
| EL-25-101 | 24 | CCV1 | 97.67 | 102.11 | 100.9 | 101.85 |
| EL-25-101 | 36 | CCV2 | 95.49 | 102.81 | 102.4 | 105.11 |
| EL-25-101 | 43 | CCV3 | 94.45 | 102.45 | 103 | 105.12 |
| EL-25-102 | 24 | CCV1 | 98.17 | 101.15 | 101.7 | 100.97 |
| EL-25-102 | 36 | CCV2 | 93.38 | 103.71 | 106.7 | 107.16 |
| EL-25-102 | 43 | CCV3 | 91.75 | 104.37 | 106.6 | 108.41 |
| EL-25-103 | 24 | CCV1 | 96.5 | 102.03 | 101.3 | 103.76 |
| EL-25-103 | 36 | CCV2 | 92.9 | 103.44 | 104.9 | 108.55 |
| EL-25-103 | 43 | CCV3 | 89.87 | 104.08 | 105.7 | 110.38 |
| EL-25-103R | 24 | CCV1 | 99.7 | 101.08 | 100.4 | 99.94 |
| EL-25-103R | 36 | CCV2 | 96.69 | 100.59 | 102 | 100.5 |
| EL-25-103R | 43 | CCV3 | 97.31 | 100.98 | 103 | 102.38 |
| EL-25-104 | 24 | CCV1 | 97.13 | 102.18 | 102.7 | 104.53 |
| EL-25-104 | 36 | CCV2 | 92.6 | 104.16 | 104.3 | 108.49 |
| EL-25-104 | 43 | CCV3 | 91.22 | 104.99 | 107.4 | 110.02 |
| EL-25-104R | 24 | CCV1 | 99.38 | 100.46 | 100 | 99.71 |
| EL-25-104R | 36 | CCV2 | 98.58 | 101.52 | 99.7 | 101.06 |
| EL-25-104R | 43 | CCV3 | 98.38 | 101.57 | 100.4 | 101.53 |
| EL-25-105 | 24 | CCV1 | 98.44 | 101.19 | 102.4 | 100.79 |
| EL-25-105 | 36 | CCV2 | 95.07 | 102.7 | 104.1 | 106.21 |
| EL-25-105 | 43 | CCV3 | 94.89 | 102.81 | 106.1 | 106.33 |
| EL-25-106 | 24 | CCV1 | 98.14 | 101.99 | 99.7 | 101.73 |
| EL-25-106 | 36 | CCV2 | 93.33 | 102.76 | 102.6 | 106.15 |
| EL-25-106 | 43 | CCV3 | 93.44 | 102.83 | 105.5 | 105.62 |
| EL-25-107 | 24 | CCV1 | 96.29 | 101.25 | 99.1 | 100.84 |
| EL-25-107 | 36 | CCV2 | 94.88 | 103.31 | 104.3 | 104.87 |
| EL-25-107 | 43 | CCV3 | 93.53 | 103.15 | 102.1 | 104.31 |
| EL-26-001 | 24 | CCV1 | 97.22 | 101.6 | 99.4 | 101.8 |
| EL-26-001 | 36 | CCV2 | 93.97 | 102.16 | 102.7 | 104.82 |
| EL-26-001 | 43 | CCV3 | 93.88 | 105.28 | 104.7 | 106.98 |
| EL-26-002 | 24 | CCV1 | 96.82 | 101.14 | 102.8 | 102.91 |
| EL-26-002 | 36 | CCV2 | 93 | 101.91 | 104.9 | 106.28 |
| EL-26-002 | 43 | CCV3 | 91.39 | 103.23 | 105.4 | 109.57 |
| EL-26-003 | 24 | CCV1 | 96.87 | 99.82 | 102.4 | 101.83 |
| EL-26-003 | 36 | CCV2 | 93.27 | 103.32 | 105 | 107.58 |
| EL-26-003 | 43 | CCV3 | 91.35 | 103.57 | 107.5 | 109.8 |
| EL-26-004 | 24 | CCV1 | 96.95 | 101.9 | 101.2 | 102.95 |
| EL-26-004 | 36 | CCV2 | 94.91 | 102.92 | 102.3 | 107.07 |
| EL-26-004 | 43 | CCV3 | 92.17 | 103.9 | 104.3 | 109.19 |
| EL-26-005 | 24 | CCV1 | 94.49 | 102.07 | 105 | 105.12 |
| EL-26-005 | 36 | CCV2 | 90.24 | 107.01 | 108.2 | 114.15 |
| EL-26-005 | 43 | CCV3 | 88.47 | 105.78 | 110.1 | 115.71 |
| EL-26-005R | 24 | CCV1 | 98.31 | 101.32 | 100.3 | 100.46 |
| EL-26-005R | 36 | CCV2 | 96.77 | 101.77 | 102.9 | 102.55 |
| EL-26-005R | 43 | CCV3 | 97.63 | 101.67 | 101.4 | 103.44 |
| EL-26-006 | 24 | CCV1 | 97.92 | 100.75 | 101.6 | 101.21 |
| EL-26-006 | 36 | CCV2 | 94.8 | 102.1 | 102.9 | 104.82 |
| EL-26-006 | 43 | CCV3 | 93.37 | 104.45 | 105.3 | 108.45 |
| EL-26-007 | 24 | CCV1 | 97.11 | 102.48 | 102.3 | 102.61 |
| EL-26-007 | 36 | CCV2 | 92.86 | 103.22 | 105.4 | 108.48 |
| EL-26-007 | 43 | CCV3 | 91.24 | 104.02 | 107.1 | 108.88 |
| EL-26-008 | 24 | CCV1 | 97.72 | 102.25 | 103.4 | 103.26 |
| EL-26-008 | 36 | CCV2 | 93.08 | 103.97 | 107.3 | 108.44 |
| EL-26-008 | 43 | CCV3 | 91.03 | 103.48 | 105.8 | 109.64 |
| EL-26-009 | 24 | CCV1 | 96.23 | 102.07 | 103.7 | 105.09 |
| EL-26-009 | 36 | CCV2 | 91.11 | 104.84 | 107.2 | 110.11 |
| EL-26-009 | 43 | CCV3 | 89.32 | 104.53 | 106.6 | 113.29 |
| EL-26-009R | 24 | CCV1 | 100.56 | 102.7 | 98.9 | 101.19 |

… (32 more rows in the original file)

**Sheet: Blanks**

| Calibration blanks (ICB, CCB) and method blanks (MB), ug/L in solution |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Batch | Seq | Blank | As ug/L | Cd ug/L | Hg ug/L | Pb ug/L |
| EL-25-101 | 12 | ICB | 0.005 | 0.017 | 0.02 | 0.188 |
| EL-25-101 | 25 | CCB1 | -0.008 | 0.018 | 0.011 | 0.188 |
| EL-25-101 | 37 | CCB2 | -0.009 | 0.017 | 0.012 | 0.188 |
| EL-25-101 | 44 | CCB3 | -0.007 | 0.017 | 0.014 | 0.188 |
| EL-25-101 | 14 | MB-1 | 0 | 0.018 | 0 | 0.201 |
| EL-25-101 | 42 | MB-2 | -0.003 | 0.019 | 0.001 | 0.195 |
| EL-25-102 | 12 | ICB | 0.012 | -0.013 | 0.015 | 0.309 |
| EL-25-102 | 25 | CCB1 | 0.01 | -0.012 | 0.013 | 0.309 |
| EL-25-102 | 37 | CCB2 | 0.008 | -0.013 | 0.013 | 0.31 |
| EL-25-102 | 44 | CCB3 | 0.023 | -0.013 | 0.013 | 0.309 |
| EL-25-102 | 14 | MB-1 | 0.02 | -0.011 | -0.001 | 0.316 |
| EL-25-102 | 42 | MB-2 | 0.017 | -0.011 | 0.008 | 0.318 |
| EL-25-103 | 12 | ICB | -0.071 | -0.106 | 0.024 | 0.153 |
| EL-25-103 | 25 | CCB1 | -0.076 | -0.106 | 0.019 | 0.153 |
| EL-25-103 | 37 | CCB2 | -0.074 | -0.107 | 0.018 | 0.153 |
| EL-25-103 | 44 | CCB3 | -0.079 | -0.106 | 0.018 | 0.154 |
| EL-25-103 | 14 | MB-1 | -0.082 | -0.104 | 0.007 | 0.164 |
| EL-25-103 | 42 | MB-2 | -0.081 | -0.103 | 0.004 | 0.158 |
| EL-25-103R | 12 | ICB | 0.047 | 0.009 | 0.026 | 0.299 |
| EL-25-103R | 25 | CCB1 | 0.043 | 0.009 | 0.019 | 0.299 |
| EL-25-103R | 37 | CCB2 | 0.05 | 0.01 | 0.023 | 0.3 |
| EL-25-103R | 44 | CCB3 | 0.038 | 0.01 | 0.02 | 0.299 |
| EL-25-103R | 14 | MB-1 | 0.045 | 0.01 | 0.008 | 0.309 |
| EL-25-103R | 42 | MB-2 | 0.057 | 0.01 | 0.007 | 0.304 |
| EL-25-104 | 12 | ICB | -0.012 | 0.055 | 0.024 | 0.189 |
| EL-25-104 | 25 | CCB1 | -0.016 | 0.056 | 0.017 | 0.189 |
| EL-25-104 | 37 | CCB2 | -0.017 | 0.055 | 0.018 | 0.189 |
| EL-25-104 | 44 | CCB3 | -0.02 | 0.057 | 0.019 | 0.189 |
| EL-25-104 | 14 | MB-1 | -0.002 | 0.056 | 0.007 | 0.196 |
| EL-25-104 | 42 | MB-2 | -0.009 | 0.058 | 0.007 | 0.203 |
| EL-25-104R | 12 | ICB | -0.011 | -0.078 | 0.016 | 0.16 |
| EL-25-104R | 25 | CCB1 | -0.005 | -0.079 | 0.011 | 0.161 |
| EL-25-104R | 37 | CCB2 | 0.004 | -0.078 | 0.01 | 0.161 |
| EL-25-104R | 44 | CCB3 | -0.001 | -0.079 | 0.009 | 0.161 |
| EL-25-104R | 14 | MB-1 | 0.006 | -0.077 | -0.002 | 0.168 |
| EL-25-104R | 42 | MB-2 | 0.007 | -0.077 | -0.001 | 0.173 |
| EL-25-105 | 12 | ICB | -0.023 | -0.038 | 0.03 | 0.202 |
| EL-25-105 | 25 | CCB1 | -0.022 | -0.037 | 0.022 | 0.202 |
| EL-25-105 | 37 | CCB2 | -0.026 | -0.038 | 0.024 | 0.202 |
| EL-25-105 | 44 | CCB3 | -0.018 | -0.036 | 0.022 | 0.202 |
| EL-25-105 | 14 | MB-1 | -0.026 | -0.036 | 0.014 | 0.21 |
| EL-25-105 | 42 | MB-2 | -0.019 | -0.034 | 0.015 | 0.215 |
| EL-25-106 | 12 | ICB | -0.002 | 0.034 | 0.025 | 0.169 |
| EL-25-106 | 25 | CCB1 | -0.008 | 0.034 | 0.018 | 0.17 |
| EL-25-106 | 37 | CCB2 | -0.006 | 0.035 | 0.018 | 0.17 |
| EL-25-106 | 44 | CCB3 | -0.009 | 0.034 | 0.018 | 0.17 |
| EL-25-106 | 14 | MB-1 | -0.002 | 0.036 | 0.007 | 0.183 |
| EL-25-106 | 42 | MB-2 | 0.001 | 0.035 | 0.01 | 0.177 |
| EL-25-107 | 12 | ICB | -0.049 | 0.015 | 0.022 | 0.284 |
| EL-25-107 | 25 | CCB1 | -0.033 | 0.014 | 0.013 | 0.284 |
| EL-25-107 | 37 | CCB2 | -0.043 | 0.014 | 0.016 | 0.284 |
| EL-25-107 | 44 | CCB3 | -0.037 | 0.015 | 0.013 | 0.285 |
| EL-25-107 | 14 | MB-1 | -0.033 | 0.015 | 0.002 | 0.291 |
| EL-25-107 | 42 | MB-2 | -0.045 | 0.017 | 0.001 | 0.291 |
| EL-26-001 | 12 | ICB | 0.005 | -0.041 | 0.028 | 0.182 |
| EL-26-001 | 25 | CCB1 | 0.009 | -0.041 | 0.019 | 0.182 |
| EL-26-001 | 37 | CCB2 | 0.009 | -0.041 | 0.023 | 0.182 |
| EL-26-001 | 44 | CCB3 | 0.005 | -0.04 | 0.027 | 0.182 |

… (122 more rows in the original file)

**Sheet: Spikes and duplicates**

| Matrix spike recovery (%) and duplicate RPD (%). Limits: recovery 70-130; RPD 20. Separate aliquots |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Batch | Sample | Product | Type | As | Cd | Hg | Pb |
| EL-25-101 | BDK-2511-01-B | BDK | Duplicate RPD | 0.1 | 1.1 |   | 2.5 |
| EL-25-101 | TSS-2511-01-B | TSS | Duplicate RPD | 0.6 | 3.8 |   | 0.7 |
| EL-25-101 | TSS-2511-01-B | TSS | Matrix spike | 94.4 | 102.9 | 104.4 | 105.4 |
| EL-25-101 | TSS-2511-01-E | TSS | Matrix spike | 93.9 | 103.6 | 106.4 | 106.1 |
| EL-25-102 | TEC-2511-03-B | TEC | Duplicate RPD | 1.3 | 6.8 |   | 1 |
| EL-25-102 | TEC-2511-03-E | TEC | Matrix spike | 92.2 | 103.7 | 110.2 | 107 |
| EL-25-102 | BDL-2511-01-B | BDL | Duplicate RPD | 3.8 | 1.3 |   | 1.2 |
| EL-25-102 | VMB-2511-02-E | VMB | Matrix spike | 80.2 | 110.7 | 113.6 | 122.4 |
| EL-25-103R | LMG-2511-02-B | LMG | Matrix spike | 82.4 | 106 | 106.6 | 112 |
| EL-25-103R | LMG-2511-02-E | LMG | Duplicate RPD | 2.8 | 8.9 |   | 0.1 |
| EL-25-103R | LMG-2511-04-B | LMG | Matrix spike | 92.9 | 107.2 | 108.6 | 117.1 |
| EL-25-103R | LMG-2511-05-M | LMG | Duplicate RPD | 2.2 | 2.1 |   | 0.9 |
| EL-25-104R | LMG-2512-06-M | LMG | Duplicate RPD | 6.2 | 4.8 |   | 2.1 |
| EL-25-104R | TEC-2512-04-E | TEC | Duplicate RPD | 3 | 6.3 |   | 1 |
| EL-25-104R | TEC-2512-04-E | TEC | Matrix spike | 91.8 | 104.3 | 108 | 107.4 |
| EL-25-104R | BDO-2512-06-B | BDO | Matrix spike | 91 | 106.9 | 111.6 | 120.2 |
| EL-25-105 | TEC-2512-05-E | TEC | Matrix spike | 92.4 | 105 | 105.2 | 106 |
| EL-25-105 | LMG-2512-08-B | LMG | Duplicate RPD | 1.4 | 10.7 |   | 3.5 |
| EL-25-105 | LMG-2512-08-E | LMG | Duplicate RPD | 6.2 | 9.5 |   | 3.4 |
| EL-25-105 | TSS-2512-03-M | TSS | Matrix spike | 93.5 | 104.6 | 105.8 | 106.5 |
| EL-25-106 | LMG-2512-09-M | LMG | Duplicate RPD | 7.5 | 2 |   | 1.7 |
| EL-25-106 | BDO-2512-09-B | BDO | Duplicate RPD | 3.5 | 0.4 |   | 1.2 |
| EL-25-106 | BDO-2512-09-B | BDO | Matrix spike | 81.1 | 109.5 | 115.8 | 123 |
| EL-25-106 | TSS-2512-05-B | TSS | Matrix spike | 92.2 | 105 | 105 | 106.3 |
| EL-25-107 | LMG-2512-10-B | LMG | Matrix spike | 92 | 107.6 | 108 | 113.9 |
| EL-25-107 | TEC-2512-08-E | TEC | Matrix spike | 91.2 | 104.4 | 107.8 | 108.6 |
| EL-25-107 | LMG-2512-11-M | LMG | Duplicate RPD | 0.8 | 4.5 |   | 0 |
| EL-25-107 | LMG-2512-11-E | LMG | Duplicate RPD | 1.1 | 1.7 |   | 1.9 |
| EL-26-001 | BDO-2601-10-B | BDO | Duplicate RPD | 5.4 | 2 |   | 2.9 |
| EL-26-001 | LMG-2601-12-M | LMG | Duplicate RPD | 2.6 | 2.4 |   | 2.4 |
| EL-26-001 | TSS-2601-07-M | TSS | Matrix spike | 93.3 | 103.7 | 106.2 | 106.2 |
| EL-26-001 | VMB-2601-05-B | VMB | Matrix spike | 87.8 | 110.4 | 109.2 | 122.4 |
| EL-26-002 | LMG-2601-14-E | LMG | Matrix spike | 86.4 | 106.2 | 109.2 | 115.3 |
| EL-26-002 | LMG-2601-16-M | LMG | Duplicate RPD | 0.6 | 8.3 |   | 4.7 |
| EL-26-002 | LMG-2601-17-M | LMG | Duplicate RPD | 1.8 | 9.3 |   | 2.5 |
| EL-26-002 | VMB-2601-06-M | VMB | Matrix spike | 82.4 | 109.9 | 118.2 | 123.9 |
| EL-26-003 | BDO-2601-11-E | BDO | Duplicate RPD | 12 | 0.8 |   | 0.5 |
| EL-26-003 | LMG-2601-19-M | LMG | Duplicate RPD | 6.1 | 1.8 |   | 3 |
| EL-26-003 | LMG-2601-20-B | LMG | Matrix spike | 86.1 | 108.7 | 117.8 | 125.2 |
| EL-26-003 | LMG-2601-20-M | LMG | Matrix spike | 78.5 | 113.6 | 115 | 127.5 |
| EL-26-004 | LMG-2601-21-B | LMG | Duplicate RPD | 0.6 | 6.4 |   | 3 |
| EL-26-004 | BDK-2601-04-M | BDK | Matrix spike | 85.7 | 103.9 | 108.4 | 113.9 |
| EL-26-004 | BDK-2601-04-E | BDK | Duplicate RPD | 0.8 | 7.2 |   | 2.5 |
| EL-26-004 | BDK-2601-04-E | BDK | Matrix spike | 87 | 108.1 | 105.2 | 114.4 |
| EL-26-005R | BDO-2602-13-E | BDO | Duplicate RPD | 6.1 | 0.7 |   | 0.4 |
| EL-26-005R | BDO-2602-15-M | BDO | Matrix spike | 85.1 | 108.4 | 111.2 | 120.6 |
| EL-26-005R | BDO-2602-16-M | BDO | Duplicate RPD | 4.1 | 3.9 |   | 1.4 |
| EL-26-005R | BDO-2602-16-M | BDO | Matrix spike | 82.7 | 107.7 | 110.6 | 120.2 |
| EL-26-006 | LMG-2602-23-E | LMG | Matrix spike | 88 | 108.2 | 113.2 | 117.6 |
| EL-26-006 | TSS-2602-11-M | TSS | Matrix spike | 98.2 | 103.8 | 104.8 | 102.3 |
| EL-26-006 | BDK-2602-05-E | BDK | Duplicate RPD | 2 | 1.4 |   | 1.7 |
| EL-26-006 | VMB-2602-10-E | VMB | Duplicate RPD | 8.5 | 1.5 |   | 0.2 |
| EL-26-007 | LMG-2602-26-E | LMG | Duplicate RPD | 1.9 | 8 |   | 2.3 |
| EL-26-007 | BDO-2602-17-M | BDO | Duplicate RPD | 1.2 | 0.4 |   | 0.1 |
| EL-26-007 | BDO-2602-17-M | BDO | Matrix spike | 82.2 | 109.2 | 114.4 | 126.7 |
| EL-26-007 | BDL-2602-04-B | BDL | Matrix spike | 86.1 | 111.9 | 114.4 | 128.3 |
| EL-26-008 | BDO-2602-18-M | BDO | Duplicate RPD | 1.4 | 0.2 |   | 1.3 |
| EL-26-008 | VMB-2602-14-M | VMB | Matrix spike | 81 | 108.3 | 113.2 | 121.2 |

… (38 more rows in the original file)

**Sheet: Reported results**

| Finished product results, ug/L in product (B, M, E = beginning, middle, end of fill) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch | Date | Lot | Product | Position | As calc ug/L | Cd calc ug/L | Hg calc ug/L | Pb calc ug/L | As reported ug/L | Cd reported ug/L | Hg reported ug/L | Pb reported ug/L |
| EL-25-101 | 2025-11-04 | VMB-2511-01 | Verdane Mineral Drink Base | B | 117.1 | 20.1 | 1.3 | 21.8 | 117.1 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | VMB-2511-01 | Verdane Mineral Drink Base | M | 117.1 | 19.7 | 0.9 | 22.1 | 117.1 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | VMB-2511-01 | Verdane Mineral Drink Base | E | 116.3 | 19.4 | 0.95 | 21.9 | 116.3 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | BDK-2511-01 | Basin Drops Kids | B | 80.2 | 48.5 | 0.5 | 40.1 | 80.2 | 48.5 | &lt;2.5 | 40.1 |
| EL-25-101 | 2025-11-04 | BDK-2511-01 | Basin Drops Kids | M | 79.3 | 47.9 | 0.5 | 39.4 | 79.3 | 47.9 | &lt;2.5 | 39.4 |
| EL-25-101 | 2025-11-04 | BDK-2511-01 | Basin Drops Kids | E | 74.9 | 48.9 | 0.45 | 39.1 | 74.9 | 48.9 | &lt;2.5 | 39.1 |
| EL-25-101 | 2025-11-04 | LMG-2511-01 | Liquid Magnesium 400 | B | 178.8 | 12.2 | 0.65 | 35.3 | 178.8 | &lt;25 | &lt;2.5 | 35.3 |
| EL-25-101 | 2025-11-04 | LMG-2511-01 | Liquid Magnesium 400 | M | 179.5 | 12.9 | 1 | 34.7 | 179.5 | &lt;25 | &lt;2.5 | 34.7 |
| EL-25-101 | 2025-11-04 | LMG-2511-01 | Liquid Magnesium 400 | E | 170.9 | 11.6 | 0.9 | 34.1 | 170.9 | &lt;25 | &lt;2.5 | 34.1 |
| EL-25-101 | 2025-11-04 | BDO-2511-01 | Basin Drops Original | B | 145 | 89.5 | 1.2 | 77.8 | 145 | 89.5 | &lt;2.5 | 77.8 |
| EL-25-101 | 2025-11-04 | BDO-2511-01 | Basin Drops Original | M | 150 | 89.9 | 1.25 | 76.2 | 150 | 89.9 | &lt;2.5 | 76.2 |
| EL-25-101 | 2025-11-04 | BDO-2511-01 | Basin Drops Original | E | 161.3 | 92.3 | 1.2 | 80 | 161.3 | 92.3 | &lt;2.5 | 80 |
| EL-25-101 | 2025-11-04 | TSS-2511-01 | Trailhead Sport Shot | B | 9.1 | 2.5 | 0.25 | 13.8 | &lt;25 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | TSS-2511-01 | Trailhead Sport Shot | M | 9.7 | 2.7 | 0.4 | 13.5 | &lt;25 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | TSS-2511-01 | Trailhead Sport Shot | E | 9 | 2.5 | 0.35 | 14 | &lt;25 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | TEC-2511-01 | Trailhead Electrolyte Concentrate | B | 44.9 | 7.5 | 0.75 | 19.3 | 44.9 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | TEC-2511-01 | Trailhead Electrolyte Concentrate | M | 43.8 | 7.4 | 0.5 | 19.8 | 43.8 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-101 | 2025-11-04 | TEC-2511-01 | Trailhead Electrolyte Concentrate | E | 47.7 | 6.8 | 0.4 | 18.7 | 47.7 | &lt;25 | &lt;2.5 | &lt;25 |
| EL-25-102 | 2025-11-11 | TEC-2511-02 | Trailhead Electrolyte Concentrate | B | 53 | 5.5 | 0.7 | 25.9 | 53 | &lt;25 | &lt;2.5 | 25.9 |
| EL-25-102 | 2025-11-11 | TEC-2511-02 | Trailhead Electrolyte Concentrate | M | 50.1 | 5.9 | 0.35 | 25.4 | 50.1 | &lt;25 | &lt;2.5 | 25.4 |
| EL-25-102 | 2025-11-11 | TEC-2511-02 | Trailhead Electrolyte Concentrate | E | 49.8 | 5.7 | 0.35 | 25.4 | 49.8 | &lt;25 | &lt;2.5 | 25.4 |
| EL-25-102 | 2025-11-11 | TEC-2511-03 | Trailhead Electrolyte Concentrate | B | 50.6 | 5.3 | 0.3 | 25.8 | 50.6 | &lt;25 | &lt;2.5 | 25.8 |
| EL-25-102 | 2025-11-11 | TEC-2511-03 | Trailhead Electrolyte Concentrate | M | 54.2 | 5.6 | 0.3 | 25.4 | 54.2 | &lt;25 | &lt;2.5 | 25.4 |
| EL-25-102 | 2025-11-11 | TEC-2511-03 | Trailhead Electrolyte Concentrate | E | 46.8 | 5.5 | 0.35 | 25.2 | 46.8 | &lt;25 | &lt;2.5 | 25.2 |
| EL-25-102 | 2025-11-11 | BDO-2511-02 | Basin Drops Original | B | 149.6 | 88.2 | 1.4 | 86.9 | 149.6 | 88.2 | &lt;2.5 | 86.9 |
| EL-25-102 | 2025-11-11 | BDO-2511-02 | Basin Drops Original | M | 154.1 | 88.9 | 1.25 | 88.1 | 154.1 | 88.9 | &lt;2.5 | 88.1 |
| EL-25-102 | 2025-11-11 | BDO-2511-02 | Basin Drops Original | E | 148 | 88.5 | 1.15 | 87 | 148 | 88.5 | &lt;2.5 | 87 |
| EL-25-102 | 2025-11-11 | BDO-2511-03 | Basin Drops Original | B | 155.9 | 90 | 1 | 85.6 | 155.9 | 90 | &lt;2.5 | 85.6 |
| EL-25-102 | 2025-11-11 | BDO-2511-03 | Basin Drops Original | M | 153.6 | 89.6 | 1 | 86.7 | 153.6 | 89.6 | &lt;2.5 | 86.7 |
| EL-25-102 | 2025-11-11 | BDO-2511-03 | Basin Drops Original | E | 147 | 90.5 | 0.9 | 87.4 | 147 | 90.5 | &lt;2.5 | 87.4 |
| EL-25-102 | 2025-11-11 | BDL-2511-01 | Basin Drops Low-Sodium | B | 149.3 | 92.2 | 1.45 | 84.2 | 149.3 | 92.2 | &lt;2.5 | 84.2 |
| EL-25-102 | 2025-11-11 | BDL-2511-01 | Basin Drops Low-Sodium | M | 150.7 | 89.2 | 1.05 | 82.5 | 150.7 | 89.2 | &lt;2.5 | 82.5 |
| EL-25-102 | 2025-11-11 | BDL-2511-01 | Basin Drops Low-Sodium | E | 146.3 | 92.5 | 1.2 | 84.5 | 146.3 | 92.5 | &lt;2.5 | 84.5 |
| EL-25-102 | 2025-11-11 | VMB-2511-02 | Verdane Mineral Drink Base | B | 109.5 | 19 | 1.15 | 28.6 | 109.5 | &lt;25 | &lt;2.5 | 28.6 |
| EL-25-102 | 2025-11-11 | VMB-2511-02 | Verdane Mineral Drink Base | M | 102.5 | 18.6 | 1.05 | 27.8 | 102.5 | &lt;25 | &lt;2.5 | 27.8 |
| EL-25-102 | 2025-11-11 | VMB-2511-02 | Verdane Mineral Drink Base | E | 102.4 | 19.1 | 0.95 | 28.1 | 102.4 | &lt;25 | &lt;2.5 | 28.1 |
| EL-25-103R | 2025-11-18 | LMG-2511-02 | Liquid Magnesium 400 | B | 187.9 | 12.3 | 1.7 | 38.5 | 187.9 | &lt;25 | &lt;2.5 | 38.5 |
| EL-25-103R | 2025-11-18 | LMG-2511-02 | Liquid Magnesium 400 | M | 173.4 | 11.7 | 1.75 | 36.4 | 173.4 | &lt;25 | &lt;2.5 | 36.4 |
| EL-25-103R | 2025-11-18 | LMG-2511-02 | Liquid Magnesium 400 | E | 176.2 | 13 | 1.4 | 37.9 | 176.2 | &lt;25 | &lt;2.5 | 37.9 |
| EL-25-103R | 2025-11-18 | LMG-2511-03 | Liquid Magnesium 400 | B | 203 | 11.9 | 1.05 | 39.2 | 203 | &lt;25 | &lt;2.5 | 39.2 |
| EL-25-103R | 2025-11-18 | LMG-2511-03 | Liquid Magnesium 400 | M | 200.1 | 11 | 1 | 39.1 | 200.1 | &lt;25 | &lt;2.5 | 39.1 |
| EL-25-103R | 2025-11-18 | LMG-2511-03 | Liquid Magnesium 400 | E | 192.4 | 11.9 | 1.05 | 38.2 | 192.4 | &lt;25 | &lt;2.5 | 38.2 |
| EL-25-103R | 2025-11-18 | BDO-2511-04 | Basin Drops Original | B | 168.8 | 99.5 | 1.85 | 83.4 | 168.8 | 99.5 | &lt;2.5 | 83.4 |
| EL-25-103R | 2025-11-18 | BDO-2511-04 | Basin Drops Original | M | 155.5 | 95 | 1.55 | 79.4 | 155.5 | 95 | &lt;2.5 | 79.4 |
| EL-25-103R | 2025-11-18 | BDO-2511-04 | Basin Drops Original | E | 163.4 | 93.7 | 1.55 | 79.8 | 163.4 | 93.7 | &lt;2.5 | 79.8 |
| EL-25-103R | 2025-11-18 | LMG-2511-04 | Liquid Magnesium 400 | B | 170.2 | 12 | 1.25 | 39 | 170.2 | &lt;25 | &lt;2.5 | 39 |
| EL-25-103R | 2025-11-18 | LMG-2511-04 | Liquid Magnesium 400 | M | 173.9 | 11.8 | 1.5 | 39 | 173.9 | &lt;25 | &lt;2.5 | 39 |
| EL-25-103R | 2025-11-18 | LMG-2511-04 | Liquid Magnesium 400 | E | 175.8 | 12.1 | 1.2 | 39 | 175.8 | &lt;25 | &lt;2.5 | 39 |
| EL-25-103R | 2025-11-18 | LMG-2511-05 | Liquid Magnesium 400 | B | 188.2 | 11.5 | 1.25 | 39.4 | 188.2 | &lt;25 | &lt;2.5 | 39.4 |
| EL-25-103R | 2025-11-18 | LMG-2511-05 | Liquid Magnesium 400 | M | 185.7 | 11.9 | 1.25 | 39.4 | 185.7 | &lt;25 | &lt;2.5 | 39.4 |
| EL-25-103R | 2025-11-18 | LMG-2511-05 | Liquid Magnesium 400 | E | 176.2 | 12.3 | 1.45 | 38.9 | 176.2 | &lt;25 | &lt;2.5 | 38.9 |
| EL-25-103R | 2025-11-18 | BDO-2511-05 | Basin Drops Original | B | 142.9 | 81.8 | 1.95 | 83.3 | 142.9 | 81.8 | &lt;2.5 | 83.3 |
| EL-25-103R | 2025-11-18 | BDO-2511-05 | Basin Drops Original | M | 142.7 | 81.8 | 1.9 | 82 | 142.7 | 81.8 | &lt;2.5 | 82 |
| EL-25-103R | 2025-11-18 | BDO-2511-05 | Basin Drops Original | E | 149.7 | 90.6 | 2.05 | 89.1 | 149.7 | 90.6 | &lt;2.5 | 89.1 |
| EL-25-104R | 2025-12-02 | LMG-2512-06 | Liquid Magnesium 400 | B | 183.9 | 8.6 | 0.85 | 32.6 | 183.9 | &lt;25 | &lt;2.5 | 32.6 |
| EL-25-104R | 2025-12-02 | LMG-2512-06 | Liquid Magnesium 400 | M | 180.4 | 8.2 | 0.85 | 32.5 | 180.4 | &lt;25 | &lt;2.5 | 32.5 |
| EL-25-104R | 2025-12-02 | LMG-2512-06 | Liquid Magnesium 400 | E | 186 | 8.1 | 0.85 | 33.4 | 186 | &lt;25 | &lt;2.5 | 33.4 |
| EL-25-104R | 2025-12-02 | TEC-2512-04 | Trailhead Electrolyte Concentrate | B | 50 | 2.5 | 0.2 | 18.6 | 50 | &lt;25 | &lt;2.5 | &lt;25 |

… (374 more rows in the original file)

**Sheet: Aliquot log**

| Preparation log transcribed from bench sheets F-014-2. Mass recorded for information only |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Batch | Date | Analyst | Tube | Product | Volume set (mL) | Aliquot mass (g) | Final volume (mL) |
| EL-25-101 | 2025-11-04 | JA | VMB-2511-01-B | VMB | 1 | 1.186 | 50 |
| EL-25-101 | 2025-11-04 | JA | VMB-2511-01-M | VMB | 1 | 1.167 | 50 |
| EL-25-101 | 2025-11-04 | JA | VMB-2511-01-E | VMB | 1 | 1.17 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDK-2511-01-B | BDK | 1 | 1.109 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDK-2511-01-B DUP | BDK | 1 | 1.083 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDK-2511-01-M | BDK | 1 | 1.095 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDK-2511-01-E | BDK | 1 | 1.093 | 50 |
| EL-25-101 | 2025-11-04 | JA | LMG-2511-01-B | LMG | 1 | 1.203 | 50 |
| EL-25-101 | 2025-11-04 | JA | LMG-2511-01-M | LMG | 1 | 1.186 | 50 |
| EL-25-101 | 2025-11-04 | JA | LMG-2511-01-E | LMG | 1 | 1.153 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDO-2511-01-B | BDO | 1 | 1.195 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDO-2511-01-M | BDO | 1 | 1.162 | 50 |
| EL-25-101 | 2025-11-04 | JA | BDO-2511-01-E | BDO | 1 | 1.22 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-B | TSS | 1 | 1.017 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-B DUP | TSS | 1 | 1.022 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-B MS | TSS | 1 | 1.019 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-M | TSS | 1 | 1.019 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-E | TSS | 1 | 1.021 | 50 |
| EL-25-101 | 2025-11-04 | JA | TSS-2511-01-E MS | TSS | 1 | 1.023 | 50 |
| EL-25-101 | 2025-11-04 | JA | TEC-2511-01-B | TEC | 1 | 1.089 | 50 |
| EL-25-101 | 2025-11-04 | JA | TEC-2511-01-M | TEC | 1 | 1.057 | 50 |
| EL-25-101 | 2025-11-04 | JA | TEC-2511-01-E | TEC | 1 | 1.06 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-02-B | TEC | 1 | 1.081 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-02-M | TEC | 1 | 1.083 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-02-E | TEC | 1 | 1.087 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-03-B | TEC | 1 | 1.079 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-03-B DUP | TEC | 1 | 1.089 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-03-M | TEC | 1 | 1.09 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-03-E | TEC | 1 | 1.089 | 50 |
| EL-25-102 | 2025-11-11 | LC | TEC-2511-03-E MS | TEC | 1 | 1.088 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-02-B | BDO | 1 | 1.219 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-02-M | BDO | 1 | 1.23 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-02-E | BDO | 1 | 1.229 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-03-B | BDO | 1 | 1.235 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-03-M | BDO | 1 | 1.241 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDO-2511-03-E | BDO | 1 | 1.228 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDL-2511-01-B | BDL | 1 | 1.246 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDL-2511-01-B DUP | BDL | 1 | 1.224 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDL-2511-01-M | BDL | 1 | 1.21 | 50 |
| EL-25-102 | 2025-11-11 | LC | BDL-2511-01-E | BDL | 1 | 1.229 | 50 |
| EL-25-102 | 2025-11-11 | LC | VMB-2511-02-B | VMB | 1 | 1.204 | 50 |
| EL-25-102 | 2025-11-11 | LC | VMB-2511-02-M | VMB | 1 | 1.197 | 50 |
| EL-25-102 | 2025-11-11 | LC | VMB-2511-02-E | VMB | 1 | 1.183 | 50 |
| EL-25-102 | 2025-11-11 | LC | VMB-2511-02-E MS | VMB | 1 | 1.205 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-02-B | LMG | 1 | 1.227 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-02-B MS | LMG | 1 | 1.125 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-02-M | LMG | 1 | 1.145 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-02-E | LMG | 1 | 1.204 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-02-E DUP | LMG | 1 | 1.193 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-03-B | LMG | 1 | 1.185 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-03-M | LMG | 1 | 1.174 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-03-E | LMG | 1 | 1.144 | 50 |
| EL-25-103 | 2025-11-18 | JA | BDO-2511-04-B | BDO | 1 | 1.228 | 50 |
| EL-25-103 | 2025-11-18 | JA | BDO-2511-04-M | BDO | 1 | 1.16 | 50 |
| EL-25-103 | 2025-11-18 | JA | BDO-2511-04-E | BDO | 1 | 1.172 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-04-B | LMG | 1 | 1.23 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-04-B MS | LMG | 1 | 1.201 | 50 |
| EL-25-103 | 2025-11-18 | JA | LMG-2511-04-M | LMG | 1 | 1.209 | 50 |

… (470 more rows in the original file)

## TM-014\_rev6\_As\_Cd\_Hg\_Pb\_by\_ICPMS.docx

[Open the file](inputs/TM-014_rev6_As_Cd_Hg_Pb_by_ICPMS.docx) · Word document, 40 KB

**Test Method TM-014**

**Arsenic, Cadmium, Mercury and Lead in Finished Liquid Products by ICP-MS**

| **Written by**         | **Reviewed by**       | **Approved by**      |
|------------------------|-----------------------|----------------------|
| J. Aguilar, 4 Mar 2024 | E. Harris, 6 Mar 2024 | L. Owens, 8 Mar 2024 |

#### 1 Scope

1.1 This method applies to all finished liquid mineral products. It gives the total concentration of arsenic, cadmium, mercury and lead in ug/L of product. Each lot is sampled at the beginning, middle and end of fill.

1.2 The method was validated on Basin Drops Original in 2023 (VR-014).

#### 2 Principle

2.1 The product is diluted 1:50 in dilute nitric acid and read directly by ICP-MS in Standard mode. An internal standard is added on line. Digestion is not needed because the products contain no suspended or organic solids.

#### 3 Equipment

3.1 ICP-MS EL-02 with autosampler, concentric nebulizer, cooled cyclonic spray chamber and nickel cones.

3.2 Air-displacement pipettes, 100 to 1000 uL and 1 to 10 mL, within calibration.

3.3 Analytical balance BAL-03, readable to 0.1 mg.

3.4 Polypropylene tubes, 15 mL and 50 mL, certified for trace metals.

#### 4 Reagents

4.1 Nitric acid, trace metal grade. Diluent and rinse: 2 % v/v nitric acid in 18.2 megohm water.

4.2 Calibration stock: As, Cd and Pb 10 mg/L, Hg 1 mg/L. Second-source stock at the same levels for the ICV.

4.3 Internal standard mix containing Sc, Ge, Y, In, Tb and Bi, added on line through a mixing tee. All six are acquired. Results use Y-89.

4.4 Chloride check solution (ICS-Cl): 5,000 mg/L chloride as sodium chloride in diluent.

#### 5 Calibration

5.1 Prepare standards at the levels below on the day of use.

| **Level**         | **CAL0** | **CAL1** | **CAL2** | **CAL3** | **CAL4** | **CAL5** | **CAL6** |
|-------------------|----------|----------|----------|----------|----------|----------|----------|
| As, Cd, Pb (ug/L) | 0        | 0.5      | 1        | 5        | 10       | 50       | 100      |
| Hg (ug/L)         | 0        | 0.05     | 0.1      | 0.5      | 1        | 5        | 10       |

5.2 Fit the ratio of analyte to Y-89 against concentration by linear least squares. All levels have equal weight. The intercept is calculated, not forced.

5.3 The correlation coefficient must be at least 0.998 for each element.

#### 6 Sample preparation

6.1 Invert the bottle ten times. Set the pipette to 1.000 mL. Dispense one aliquot into a tared 50 mL tube.

6.2 Record the mass of the aliquot on bench sheet F-014-2 for information.

6.3 Make up to 50.0 mL with diluent and mix.

6.4 Prepare two method blanks and one laboratory control sample (LCS) with each batch. Prepare duplicates and matrix spikes on two samples each. Spike level in the tube is 5 ug/L for As, Cd and Pb, and 0.5 ug/L for Hg.

#### 7 Instrument conditions

| **Item**                                    | **Setting**                                                        |
|---------------------------------------------|--------------------------------------------------------------------|
| RF power                                    | 1600 W                                                             |
| Mode                                        | Standard                                                           |
| Isotopes read                               | As 75; m/z 77; m/z 82; Cd 111; Hg 202; Pb 206 + 207 + 208 (summed) |
| Replicates                                  | 3                                                                  |
| Sample uptake                               | 35 s                                                               |
| Stabilization                               | 25 s                                                               |
| Reading time, all isotopes                  | 75 s                                                               |
| Rinse between tubes                         | 45 s                                                               |
| Warm-up, tuning and daily performance check | 65 min before the first tube                                       |

7.1 Do not use cell gas.

#### 8 Run sequence

8.1 Rinse, seven calibration levels, two rinses, ICV, ICB, ICS-Cl, then MB-1, LCS, samples with duplicates and spikes, and MB-2. Read a CCV and CCB after every ten tubes and at the end. A batch of 18 samples takes 44 tubes.

8.2 A batch must start and finish within one shift. The instrument is not run unattended.

#### 9 Calculation

9.1 Arsenic is corrected for argon chloride before the ratio to the internal standard is taken:

> **As(corrected) = I(75) - 3.127 x \[ I(77) - 0.815 x I(82) \]**

The signal at m/z 82 is used to remove selenium from the signal at m/z 77.

9.2 Result in product (ug/L) = concentration in solution x 50. Method blanks are not subtracted.

9.3 Amount per daily serving (ug) = result in product x maximum daily serving (mL) / 1000.

#### 10 Limit of quantitation

10.1 The LOQ in solution is 0.5 ug/L for As, Cd and Pb, and 0.05 ug/L for Hg. In product it is 25 ug/L and 2.5 ug/L. Report lower results as less than the LOQ.

#### 11 Quality control limits

| **Check**      | **Limit**                       | **Action if outside**                                  |
|----------------|---------------------------------|--------------------------------------------------------|
| ICV            | 90 to 110 %                     | Recalibrate                                            |
| CCV            | 90 to 110 %                     | Reject the batch. Clean the cones and re-run all tubes |
| ICB, CCB, MB   | Below the LOQ                   | Find the cause and re-run                              |
| LCS            | 85 to 115 %                     | Prepare the batch again                                |
| ICS-Cl         | Apparent As within +/- 0.5 ug/L | Stop. Check the correction equation                    |
| Matrix spike   | 70 to 130 %                     | Report with a comment                                  |
| Duplicate RPD  | 20 % when above the LOQ         | Repeat the pair                                        |
| Y-89 intensity | 40 to 130 % of CAL0             | Dilute and re-run                                      |

#### 12 Revision history

| **Rev** | **Date**    | **Change**                                                                                            |
|---------|-------------|-------------------------------------------------------------------------------------------------------|
| 4       | 2 Jun 2023  | First issue after validation VR-014                                                                   |
| 5       | 18 Sep 2023 | ICS-Cl added to every batch                                                                           |
| 6       | 11 Mar 2024 | Matrix spike limits changed from 80-120 % to 70-130 %. Scope extended to all finished liquid products |

## TM-014\_suggestion\_register.xlsx

[Open the file](inputs/TM-014_suggestion_register.xlsx) · Excel workbook, 6 KB

**Sheet: Register**

| TM-014 suggestion register - collected 4 to 15 May 2026 |   |   |   |
|---|---|---|---|
| No. | Raised by | Suggestion | Reason given |
| S-1 | J. Aguilar | Reduce the product dilution from 1:50 to 1:20 for all products. | The lead LOQ of 25 ug/L in product is too high for the new 0.5 ug limit. At 1:20 it becomes 10 ug/L. |
| S-2 | S. Soto | Buy double-distilled acids and a HEPA preparation enclosure. | Method blanks average about 0.23 ug/L lead, close to half the LOQ. The acid or the room is contributing lead. |
| S-3 | L. Cruz | Prepare every sample in triplicate and report the mean. | Duplicates scatter more on the thick products, and J. Aguilar and I do not get quite the same numbers. Three preparations would average this out. |
| S-4 | R. Edwards | Quantify all product samples by the method of standard additions. | Removes matrix effects altogether. Used successfully at a previous employer. Three added levels per sample. |
| S-5 | A. Richards | Run NIST SRM 1640a (trace elements in natural water) in every batch. | Auditors ask for a certified material. It would prove the accuracy of the method. |
| S-6 | E. Harris | Add 0.5 % v/v hydrochloric acid and 200 ug/L gold to all standards, samples and rinse. | Mercury is slow to wash out after the top standard. J. Aguilar objects: more chloride will make arsenic worse. |
| S-7 | J. Aguilar | Stay in Standard mode for arsenic; do not adopt KED. | Trial of 22 April: KED lost most of the arsenic signal. Standard mode with the correction equation already passes spike recovery and the chloride check. |
| S-8 | E. Harris | Widen the CCV limits from 90-110 % to 85-115 %. | A quarter of batches are rejected on CCV and re-run. Most of the failures are only a few percent outside. |
| S-9 | L. Cruz | Raise the minimum correlation coefficient from 0.998 to 0.9995. | Gives better assurance of results at the low end of the curve. |

## VR-014\_validation\_report\_2023.pdf

[Open the file](inputs/VR-014_validation_report_2023.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
VR-014   1 June 2023   Stansbury Mineral Products, Inc.
Page 1
Validation Report VR-014
TM-014: As, Cd, Hg and Pb in liquid mineral products by ICP-MS
Stansbury Mineral Products, Inc., Salt Lake City, Utah. Work carried out 8 to 26 May 2023 on ICP-MS EL-02.
Report dated 1 June 2023. Prepared by J. Aguilar. Approved by L. Owens.
1 Summary
The method was validated for Basin Drops Original, lot BDO-2304-09, at a dilution of 1:50. All acceptance criteria
were met. The specification limits at the time were As 10 ug, Cd 4.1 ug, Hg 2 ug and Pb 5 ug per daily serving of
2.5 mL.
2 Linearity
Seven levels on three days, equal weighting. The range is 0.5 to 100 ug/L (Hg 0.05 to 10 ug/L).
Element
r, day 1
r, day 2
r, day 3
Criterion
As
0.99999
0.99999
1.00000
0.998
Cd
0.99999
1.00000
1.00000
0.998
Hg
1.00000
0.99999
0.99999
0.998
Pb
0.99993
0.99995
0.99990
0.998
3 Limit of quantitation
The LOQ was set at the lowest calibration standard, 0.5 ug/L (Hg 0.05 ug/L). This is 25 ug/L in product, or 0.06 ug
per daily serving of Basin Drops Original. Six injections of the lowest standard gave RSD values of 2.1 % (As), 1.4
% (Cd), 3.3 % (Hg) and 2.6 % (Pb).
4 Selectivity
Single solutions were read in Standard mode and arsenic was calculated with the correction equation. Signals are
means of three readings.
Solution
Level
m/z 75 (cps)
m/z 77 (cps)
m/z 82 (cps)
Apparent As
(ug/L)
Blank, 2 % nitric acid
40
160
210
-
Chloride (NaCl)
1,000 mg/L Cl
12,980
4,310
212
0.00
Chloride (NaCl)
5,000 mg/L Cl
64,350
20,727
208
0.00
Magnesium (nitrate)
2,000 mg/L Mg
43
158
209
0.00
Sodium (nitrate)
500 mg/L Na
41
163
211
0.00
Potassium (nitrate)
200 mg/L K
38
161
207
0.00
Calcium (nitrate)
100 mg/L Ca
42
159
212
0.00
Sulfate (ammonium)
400 mg/L SO4
44
164
214
0.00
Bromide (KBr)
50 mg/L Br
47
163
4,228
1.25
Selenium
5 ug/L Se
42
3,014
3,655
-0.02
Acceptance criterion: apparent arsenic not more than 0.5 ug/L in 5,000 mg/L chloride. Criterion met. Chloride in
Basin Drops Original at 1:50 is about 5,100 mg/L.
5 Accuracy
Basin Drops Original was spiked after dilution at 5 ug/L (Hg 0.5 ug/L), six preparations on two days.
Element
Mean recovery
Range
Criterion
As
87 %
83 to 92 %
80 to 120 %

--- page 2 of 2 ---
VR-014   1 June 2023   Stansbury Mineral Products, Inc.
Page 2
Element
Mean recovery
Range
Criterion
Cd
107 %
104 to 110 %
80 to 120 %
Hg
110 %
106 to 114 %
80 to 120 %
Pb
117 %
112 to 120 %
80 to 120 %
6 Precision
Six preparations of one sample by one analyst on one day. The analyst pre-wetted the tip before each aliquot.
Element
Mean (ug/L in product)
RSD
As
154
1.9 %
Cd
93
1.8 %
Pb
79
2.2 %
7 Conclusion
TM-014 is suitable for release testing of Basin Drops Original against the specification limits listed in section 1.
```
