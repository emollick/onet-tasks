# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-05\_CureSignal\_proposal.eml

[Open the file](inputs/2026-03-05_CureSignal_proposal.eml) · email, 2 KB

```
From: Madison Wood <madison.wood@curesignal-systems.com>
To: Carol Hill <carol.hill@blackland-structural.com>
Cc: Andre Ford <andre.ford@blackland-structural.com>, Reggie Rios <reggie.rios@blackland-structural.com>
Date: Thu, 05 Mar 2026 16:22:41 -0600
Subject: Hutchins DT trial: our read and proposal for April 6

Carol,

Thank you for the trial data. Thirty-six casts is more than most plants ever run. Here is our read and what we propose.

Results at the mid-bed core sensor (S1)
- The app reached 4,000 psi at about 8.7 hours on average with our recommended cycle (your recipe C) and 10.7 hours with recipe B.
- App strength tracked the match-cured cylinders with an R-squared of 0.85 at 8 to 17 hours. Most of the scatter is cylinder testing.
- On every recipe C cast the dead-end cylinders were also over 4,000 psi at the 12-hour break, so 12 hours carries plenty of reserve.

Proposal, start date Monday, April 6
1. Recipe C on beds 1 to 4: two-hour delay, 160F set point.
2. One core sensor per bed at mid-bed, S1 position. S2 and S3 were added at your lab's request and are not needed in production.
3. Release at 12 hours, or sooner when the app shows 4,000 psi.
4. Retire the release cylinders. Keep 28-day sets.
5. Use the library curve already in the app. No calibration needed.

For your engineers, the library curve for Type I/II SCC 6000 is

  S = 8350 x 0.0030 x (M - 250) / (1 + 0.0030 x (M - 250))

S is psi. M is Nurse-Saul maturity in deg F-hours with a 32F datum, counted from last concrete placed.

At four beds and your wait cost, going from today's average to 12 hours is worth more than $700,000 a year before fuel. Our white paper is attached to the project folder. Graciela Kelley's new paper on limestone cement also supports the higher temperature.

I can be in Hutchins the week of March 30 to set up the beds and train the crews.

Madison

Madison Wood, P.E.
Applications Engineering, CureSignal Systems
```

## DT\_release\_trial\_beds1-4.xlsx

[Open the file](inputs/DT_release_trial_beds1-4.xlsx) · Excel workbook, 28 KB

**Sheet: Trial setup**

- Hutchins Plant - DT release trial, beds 1-4
- Nov 10, 2025 to Feb 25, 2026. 36 casts. Compiled by QC lab, A. Ford. Last update Mar 9, 2026
- Mix and product
- Product: 12DT30 and 12DT28 parking-deck double tees. Required strength at release f'ci = 4,000 psi. 28-day design strength f'c = 6,000 psi.
- Mix DT-6000-IL: cement 640 lb/cy (Ellis Prairie Type IL(10), in use since Oct 6, 2025), Class F fly ash 140 lb/cy, w/cm 0.37, HRWR, 5% air. No change to the mix design during the trial except where the cast log shows NCA (non-chloride accelerator).
- How each cast was run
- Clock zero is last concrete placed. Pour runs live end to dead end, so the dead end goes in last. All trial casts were kept under heat and logged to 20 h no matter what the breaks showed.
- Sensor S1: stem, mid-depth, mid-bed. This is where CureSignal puts its one production sensor.
- Sensor S2: stem at strand level, 18 in. from the dead-end bulkhead.
- Sensor S3: top flange, mid-bed.
- Sensor log is the separate CSV, 15-minute readings, deg F. CureSignal app settings: Nurse-Saul, datum 32F, curve "Type I/II SCC 6000" from the CureSignal library.
- Cylinders
- 4x8 in. Two pairs per cure type per cast, broken at two ages. Match-cured pairs sit in the match-cure box slaved to S1. Companion pairs sit under the cover against the dead-end bulkhead and track S2 within about 2F.
- Plant releases today on the average of one companion pair (QP-14). Match-cured pairs were added for the trial only.
- 28-day sets are three 4x8 per cast, held in the match-cure box to 20 h then moved to the moist room.

**Sheet: Cure recipes**

| Cure recipes used in the trial |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Set point is enclosure air at mid-bed. Times run from last concrete placed. |   |   |   |   |   |   |
| Recipe | Delay before heat, h | Ramp, F per h | Set point, F | Covers and ends | Casts | Comment |
| A | 4 | 30 | 125 | Standard tarps | 10 | Current practice |
| B | 4 | 35 | 140 | Standard tarps | 12 |   |
| C | 2 | 55 | 160 | Standard tarps | 8 | CureSignal recommended cycle |
| D | 4 | 35 | 140 | Standard tarps plus insulated blankets on both bulkheads and the last 12 ft of bed | 6 | Blankets arrived Feb 6. On loan, one set |

**Sheet: Cast log**

| Cast log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Overnight ambient is the mean from last placed to 14 h, yard station. |   |   |   |   |   |   |   |   |
| Cast | Date | Bed | Recipe | Last concrete placed | Concrete temp at placement, F | Overnight ambient, F | NCA used | Notes |
| H26-01 | 2025-11-10 | 2 | A | 16:00 | 70 | 52 |   |   |
| H26-02 | 2025-11-11 | 1 | A | 16:00 | 69 | 47 |   |   |
| H26-03 | 2025-11-13 | 3 | B | 15:45 | 72 | 54.9 |   |   |
| H26-04 | 2025-11-17 | 2 | B | 15:30 | 71 | 50.1 |   |   |
| H26-05 | 2025-11-18 | 4 | A | 15:00 | 71 | 56 |   |   |
| H26-06 | 2025-11-20 | 1 | B | 14:45 | 68 | 46 |   |   |
| H26-07 | 2025-11-24 | 3 | A | 14:30 | 67 | 43 |   |   |
| H26-08 | 2025-12-01 | 2 | B | 14:15 | 66 | 37.9 |   |   |
| H26-09 | 2025-12-02 | 4 | C | 16:00 | 67 | 41 |   |   |
| H26-10 | 2025-12-03 | 1 | B | 14:45 | 64 | 35.1 |   |   |
| H26-11 | 2025-12-08 | 3 | C | 15:15 | 68 | 44 |   |   |
| H26-12 | 2025-12-09 | 2 | A | 16:00 | 66 | 39 |   |   |
| H26-13 | 2025-12-11 | 4 | B | 14:45 | 67 | 42 |   | S2 logger cable pulled at strip-down check, 2.5 h lost; re-seated |
| H26-14 | 2025-12-15 | 1 | C | 15:30 | 65 | 37 |   |   |
| H26-15 | 2025-12-16 | 3 | A | 15:30 | 64 | 34 |   |   |
| H26-16 | 2025-12-18 | 2 | C | 14:45 | 68 | 46 |   |   |
| H26-17 | 2026-01-05 | 4 | B | 14:15 | 66 | 40 |   |   |
| H26-18 | 2026-01-06 | 1 | C | 15:15 | 66 | 39 |   |   |
| H26-19 | 2026-01-08 | 3 | A | 15:00 | 63 | 36 |   |   |
| H26-20 | 2026-01-12 | 2 | B | 15:00 | 62 | 29 | Yes | NCA 20 oz/cwt added, hard freeze forecast |
| H26-21 | 2026-01-13 | 4 | A | 14:30 | 62 | 28 | Yes | NCA 20 oz/cwt added, hard freeze forecast |
| H26-22 | 2026-01-15 | 1 | C | 14:45 | 66 | 41.9 |   |   |
| H26-23 | 2026-01-19 | 3 | B | 14:45 | 63 | 30.9 | Yes | NCA 20 oz/cwt, per R. Rios |
| H26-24 | 2026-01-20 | 2 | C | 14:45 | 64 | 35 |   | Form oil smell on bulkhead, N/A to trial |
| H26-25 | 2026-01-22 | 4 | B | 14:15 | 64 | 33 |   |   |
| H26-26 | 2026-01-26 | 1 | B | 14:45 | 61 | 27 | Yes | NCA 24 oz/cwt, 19F low, wind |
| H26-27 | 2026-01-27 | 3 | A | 14:30 | 63 | 32 |   |   |
| H26-28 | 2026-01-29 | 2 | C | 15:15 | 66 | 40 |   |   |
| H26-29 | 2026-02-02 | 4 | A | 14:30 | 67 | 45.1 |   |   |
| H26-30 | 2026-02-04 | 1 | B | 15:00 | 69 | 48.1 |   | West tarp off over flange for about 2 h, re-laid |
| H26-31 | 2026-02-09 | 3 | D | 15:00 | 71 | 59 |   | First cast with end blankets |
| H26-32 | 2026-02-11 | 2 | D | 15:30 | 68 | 47 |   |   |
| H26-33 | 2026-02-16 | 4 | D | 14:30 | 72 | 61.9 |   |   |
| H26-34 | 2026-02-18 | 1 | D | 15:30 | 70 | 58 |   |   |
| H26-35 | 2026-02-23 | 3 | D | 16:00 | 72 | 61 |   |   |
| H26-36 | 2026-02-25 | 2 | D | 14:30 | 70 | 55 |   |   |

**Sheet: Cylinder breaks**

| Early-age cylinder breaks, 4x8 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Strength = load / 12.566 sq in, rounded to 10 psi. Fracture types per ASTM C39. |   |   |   |   |   |   |   |
| Cast | Cylinder no. | Cure | Age at break, h | Max load, lbf | Strength, psi | Fracture type | Remarks |
| H26-01 | 4101 | Match-cured (S1) | 12.25 | 52020 | 4140 | 3 |   |
| H26-01 | 4102 | Match-cured (S1) | 12.25 | 54480 | 4340 | 2 |   |
| H26-01 | 4103 | Companion, dead end | 12.25 | 38500 | 3060 | 1 |   |
| H26-01 | 4104 | Companion, dead end | 12.25 | 36810 | 2930 | 3 |   |
| H26-01 | 4105 | Match-cured (S1) | 16.75 | 71050 | 5650 | 2 |   |
| H26-01 | 4106 | Match-cured (S1) | 16.75 | 68750 | 5470 | 2 |   |
| H26-01 | 4107 | Companion, dead end | 16.75 | 52240 | 4160 | 2 |   |
| H26-01 | 4108 | Companion, dead end | 16.75 | 54570 | 4340 | 2 |   |
| H26-02 | 4109 | Match-cured (S1) | 12.5 | 50330 | 4010 | 1 |   |
| H26-02 | 4110 | Match-cured (S1) | 12.5 | 46610 | 3710 | 3 |   |
| H26-02 | 4111 | Companion, dead end | 12.5 | 33070 | 2630 | 2 |   |
| H26-02 | 4112 | Companion, dead end | 12.5 | 34530 | 2750 | 2 |   |
| H26-02 | 4113 | Match-cured (S1) | 16.75 | 64330 | 5120 | 3 |   |
| H26-02 | 4114 | Match-cured (S1) | 16.75 | 62620 | 4980 | 2 |   |
| H26-02 | 4115 | Companion, dead end | 16.75 | 48320 | 3850 | 1 |   |
| H26-02 | 4116 | Companion, dead end | 16.75 | 49950 | 3980 | 2 |   |
| H26-03 | 4117 | Match-cured (S1) | 11.25 | 58690 | 4670 | 2 |   |
| H26-03 | 4118 | Match-cured (S1) | 11.25 | 59250 | 4720 | 2 |   |
| H26-03 | 4119 | Companion, dead end | 11.25 | 45350 | 3610 | 1 |   |
| H26-03 | 4120 | Companion, dead end | 11.25 | 45210 | 3600 | 2 |   |
| H26-03 | 4121 | Match-cured (S1) | 16 | 79090 | 6290 | 1 |   |
| H26-03 | 4122 | Match-cured (S1) | 16 | 74690 | 5940 | 1 |   |
| H26-03 | 4123 | Companion, dead end | 16 | 68880 | 5480 | 2 |   |
| H26-03 | 4124 | Companion, dead end | 16 | 63490 | 5050 | 3 |   |
| H26-04 | 4125 | Match-cured (S1) | 11.5 | 50000 | 3980 | 3 |   |
| H26-04 | 4126 | Match-cured (S1) | 11.5 | 49690 | 3950 | 3 |   |
| H26-04 | 4127 | Companion, dead end | 11.5 | 40220 | 3200 | 1 |   |
| H26-04 | 4128 | Companion, dead end | 11.5 | 39750 | 3160 | 1 |   |
| H26-04 | 4129 | Match-cured (S1) | 15.25 | 68830 | 5480 | 1 |   |
| H26-04 | 4130 | Match-cured (S1) | 15.25 | 66400 | 5280 | 3 |   |
| H26-04 | 4131 | Companion, dead end | 15.25 | 56050 | 4460 | 1 |   |
| H26-04 | 4132 | Companion, dead end | 15.25 | 52150 | 4150 | 3 |   |
| H26-05 | 4133 | Match-cured (S1) | 12.5 | 57660 | 4590 | 2 |   |
| H26-05 | 4134 | Match-cured (S1) | 12.5 | 59160 | 4710 | 2 |   |
| H26-05 | 4135 | Companion, dead end | 12.5 | 43300 | 3450 | 3 |   |
| H26-05 | 4136 | Companion, dead end | 12.5 | 45180 | 3600 | 1 |   |
| H26-05 | 4137 | Match-cured (S1) | 17 | 78050 | 6210 | 3 |   |
| H26-05 | 4138 | Match-cured (S1) | 17 | 78000 | 6210 | 3 |   |
| H26-05 | 4139 | Companion, dead end | 17 | 59460 | 4730 | 3 |   |
| H26-05 | 4140 | Companion, dead end | 17 | 60160 | 4790 | 2 |   |
| H26-06 | 4141 | Match-cured (S1) | 11.75 | 51400 | 4090 | 2 |   |
| H26-06 | 4142 | Match-cured (S1) | 11.75 | 53500 | 4260 | 1 |   |
| H26-06 | 4143 | Companion, dead end | 11.75 | 39360 | 3130 | 2 |   |
| H26-06 | 4144 | Companion, dead end | 11.75 | 40330 | 3210 | 3 |   |
| H26-06 | 4145 | Match-cured (S1) | 15 | 68210 | 5430 | 1 |   |
| H26-06 | 4146 | Match-cured (S1) | 15 | 74800 | 5950 | 1 |   |
| H26-06 | 4147 | Companion, dead end | 15 | 54980 | 4380 | 2 |   |
| H26-06 | 4148 | Companion, dead end | 15 | 52230 | 4160 | 2 |   |
| H26-07 | 4149 | Match-cured (S1) | 12.25 | 44350 | 3530 | 3 |   |
| H26-07 | 4150 | Match-cured (S1) | 12.25 | 44540 | 3540 | 3 |   |
| H26-07 | 4151 | Companion, dead end | 12.25 | 34610 | 2750 | 1 |   |
| H26-07 | 4152 | Companion, dead end | 12.25 | 32780 | 2610 | 1 |   |
| H26-07 | 4153 | Match-cured (S1) | 17 | 67550 | 5380 | 2 |   |
| H26-07 | 4154 | Match-cured (S1) | 17 | 64630 | 5140 | 2 |   |
| H26-07 | 4155 | Companion, dead end | 17 | 49240 | 3920 | 2 |   |
| H26-07 | 4156 | Companion, dead end | 17 | 50640 | 4030 | 3 |   |
| H26-08 | 4157 | Match-cured (S1) | 11 | 42960 | 3420 | 1 |   |

… (231 more rows in the original file)

**Sheet: 28-day**

| 28-day cylinders, 4x8 |   |   |   |   |   |
|---|---|---|---|---|---|
| Held in match-cure box to 20 h, then moist room. |   |   |   |   |   |
| Cast | Break date | Cyl 1, psi | Cyl 2, psi | Cyl 3, psi | Remarks |
| H26-01 | 2025-12-08 | 7710 | 7970 | 7770 |   |
| H26-02 | 2025-12-09 | 7630 | 7270 | 7290 |   |
| H26-03 | 2025-12-11 | 7650 | 7700 | 7810 |   |
| H26-04 | 2025-12-15 | 7200 | 7420 | 7300 |   |
| H26-05 | 2025-12-16 | 7740 | 7860 | 7590 |   |
| H26-06 | 2025-12-18 | 7260 | 7010 | 7120 |   |
| H26-07 | 2025-12-22 | 7940 | 7940 | 8040 |   |
| H26-08 | 2025-12-29 | 7930 | 7760 | 7920 |   |
| H26-09 | 2025-12-30 | 6550 | 6760 | 6640 |   |
| H26-10 | 2025-12-31 | 7440 | 7460 | 7600 |   |
| H26-11 | 2026-01-05 | 6000 | 6060 | 6290 |   |
| H26-12 | 2026-01-06 | 7170 | 7230 | 7290 |   |
| H26-13 | 2026-01-08 | 7390 | 7260 | 7460 |   |
| H26-14 | 2026-01-12 | 6020 | 5860 | 5670 |   |
| H26-15 | 2026-01-13 | 7910 | 7550 | 7820 |   |
| H26-16 | 2026-01-15 | 5770 | 5840 | 5550 |   |
| H26-17 | 2026-02-02 | 7770 | 7640 | 7630 |   |
| H26-18 | 2026-02-03 | 5940 | 6030 | 6000 |   |
| H26-19 | 2026-02-05 | 7470 | 7620 | 7650 |   |
| H26-20 | 2026-02-09 | 6950 | 7120 | 7160 |   |
| H26-21 | 2026-02-10 | 7850 | 7890 | 7920 |   |
| H26-22 | 2026-02-12 | 6790 | 6620 | 6990 |   |
| H26-23 | 2026-02-16 | 7730 | 7440 | 7600 |   |
| H26-24 | 2026-02-17 | 6070 | 6210 | 6260 |   |
| H26-25 | 2026-02-19 | 7770 | 7780 | 7760 |   |
| H26-26 | 2026-02-23 | 7300 | 7170 | 7250 |   |
| H26-27 | 2026-02-24 | 7430 | 7450 | 7470 |   |
| H26-28 | 2026-02-26 | 6550 | 6660 | 6610 |   |
| H26-29 | 2026-03-02 | 7520 | 7660 | 7540 |   |
| H26-30 | 2026-03-04 | 7440 | 7310 | 7450 |   |
| H26-31 | 2026-03-09 | 7260 | 7360 | 7190 |   |
| H26-32 | 2026-03-11 |   |   |   | Not due yet |
| H26-33 | 2026-03-16 |   |   |   | Not due yet |
| H26-34 | 2026-03-18 |   |   |   | Not due yet |
| H26-35 | 2026-03-23 |   |   |   | Not due yet |
| H26-36 | 2026-03-25 |   |   |   | Not due yet |

**Sheet: Lab calibration**

| Strength-maturity calibration, mix DT-6000-IL |   |   |   |   |
|---|---|---|---|---|
| Cast Oct 22, 2025, cement lot EP-1025-3. Three cylinders per age. Maturity is Nurse-Saul, datum 32F, deg F-h. |   |   |   |   |
| Chamber set follows the 140F bed cycle (4 h delay). A. Ford: chamber set is the one meant for the app if we drop the library curve. |   |   |   |   |
| Cure | Age, h | Maturity, F-h | Cylinder | Strength, psi |
| Chamber, 140F profile | 8 | 394 | L-001 | 1840 |
| Chamber, 140F profile | 8 | 394 | L-002 | 1760 |
| Chamber, 140F profile | 8 | 394 | L-003 | 1830 |
| Chamber, 140F profile | 10 | 605 | L-004 | 3600 |
| Chamber, 140F profile | 10 | 605 | L-005 | 3800 |
| Chamber, 140F profile | 10 | 605 | L-006 | 3600 |
| Chamber, 140F profile | 12 | 844 | L-007 | 4700 |
| Chamber, 140F profile | 12 | 844 | L-008 | 4890 |
| Chamber, 140F profile | 12 | 844 | L-009 | 4900 |
| Chamber, 140F profile | 14 | 1083 | L-010 | 5570 |
| Chamber, 140F profile | 14 | 1083 | L-011 | 5380 |
| Chamber, 140F profile | 14 | 1083 | L-012 | 5450 |
| Chamber, 140F profile | 16 | 1317 | L-013 | 6150 |
| Chamber, 140F profile | 16 | 1317 | L-014 | 6230 |
| Chamber, 140F profile | 16 | 1317 | L-015 | 5800 |
| Chamber, 140F profile | 20 | 1769 | L-016 | 6740 |
| Chamber, 140F profile | 20 | 1769 | L-017 | 6520 |
| Chamber, 140F profile | 20 | 1769 | L-018 | 6350 |
| Chamber, 140F profile | 24 | 2176 | L-019 | 6610 |
| Chamber, 140F profile | 24 | 2176 | L-020 | 6800 |
| Chamber, 140F profile | 24 | 2176 | L-021 | 6800 |
| Moist room, 73F | 12 | 497 | L-022 | 2010 |
| Moist room, 73F | 12 | 497 | L-023 | 2130 |
| Moist room, 73F | 12 | 497 | L-024 | 2140 |
| Moist room, 73F | 18 | 745 | L-025 | 3300 |
| Moist room, 73F | 18 | 745 | L-026 | 3370 |
| Moist room, 73F | 18 | 745 | L-027 | 3180 |
| Moist room, 73F | 24 | 994 | L-028 | 3950 |
| Moist room, 73F | 24 | 994 | L-029 | 4060 |
| Moist room, 73F | 24 | 994 | L-030 | 3980 |
| Moist room, 73F | 36 | 1490 | L-031 | 5170 |
| Moist room, 73F | 36 | 1490 | L-032 | 4940 |
| Moist room, 73F | 36 | 1490 | L-033 | 5110 |
| Moist room, 73F | 48 | 1987 | L-034 | 5520 |
| Moist room, 73F | 48 | 1987 | L-035 | 5670 |
| Moist room, 73F | 48 | 1987 | L-036 | 5780 |
| Moist room, 73F | 72 | 2981 | L-037 | 6570 |
| Moist room, 73F | 72 | 2981 | L-038 | 6410 |
| Moist room, 73F | 72 | 2981 | L-039 | 6550 |
| Moist room, 73F | 168 | 6955 | L-040 | 7480 |
| Moist room, 73F | 168 | 6955 | L-041 | 7420 |
| Moist room, 73F | 168 | 6955 | L-042 | 7500 |

**Sheet: Bed economics**

| Beds 1-4: calendar, hours and costs |   |   |   |   |
|---|---|---|---|---|
| Night ambient is the average from 3 pm to 5 am, yard station, 2021-2025. Release hours are averages for 2025, all recipe A, waiting on lab breaks included. |   |   |   |   |
| Month | Night ambient, F | Concrete temp at placement, F | Casts per month, beds 1-4 | 2025 actual release, h after last placed |
| Jan | 39 | 62 | 74 | 17.9 |
| Feb | 43 | 64 | 72 | 17.5 |
| Mar | 51 | 68 | 80 | 16.9 |
| Apr | 58 | 74 | 82 | 16.1 |
| May | 67 | 80 | 80 | 15.3 |
| Jun | 75 | 87 | 82 | 14.7 |
| Jul | 79 | 91 | 78 | 14.4 |
| Aug | 79 | 91 | 80 | 14.4 |
| Sep | 71 | 85 | 78 | 15 |
| Oct | 60 | 77 | 84 | 16 |
| Nov | 49 | 69 | 74 | 16.9 |
| Dec | 41 | 64 | 66 | 17.7 |
| Cost item | Amount | Basis |   |   |
| Crew wait | 210 | \$ per bed-hour. Strip crew clocks in 3:00 am, 12 h after a 3:00 pm last pour. Release before 12 h saves nothing |   |   |
| Fuel, recipe A | 118 | \$ per cast |   |   |
| Fuel, recipe B | 151 | \$ per cast |   |   |
| Fuel, recipe C | 192 | \$ per cast |   |   |
| Fuel, recipe D | 141 | \$ per cast |   |   |
| Insulated blankets, beds 1-4 | 46800 | \$ one time, 3-year life |   |   |
| Embedded sensors | 38 | \$ each, not recovered |   |   |
| CureSignal subscription | 2900 | \$ per month, plant |   |   |
| Release cylinders | 64 | \$ per cast, two pairs, lab labor included |   |   |

## EllisPrairie\_cement\_letter\_2026-02-27.pdf

[Open the file](inputs/EllisPrairie_cement_letter_2026-02-27.pdf) · PDF, 59 KB

```
Ellis Prairie Cement Company
Letter 26-04
1
Ellis Prairie Cement Company
Midlothian Works, Midlothian, Texas
Customer technical letter 26-04
February 27, 2026
Blackland Structural Products, Hutchins Plant
Attn: Purchasing and Quality Control
Subject: Spring product update, Midlothian Type IL, and mill data for recent shipments
Thank you for your business through the winter. Mill test averages for the cement shipped to Hutchins are below, as
Andre Ford requested.
Mill test averages. C150/C595 test methods as listed
Property
Nov 2025
Dec 2025
Jan 2026
Feb 2026
From Apr 6, 2026 (target)
Designation, ASTM C595
IL(10)
IL(10)
IL(10)
IL(10)
IL(14)
Limestone, %
10.2
10.4
10.1
10.3
14.0
Blaine fineness, m²/kg
436
433
438
435
484
SO3, %
3.2
3.2
3.3
3.2
3.5
Vicat initial set, min
118
121
116
119
104
1-day strength, C109, psi
2,980
2,940
3,010
2,970
3,080
7-day strength, C109, psi
4,890
4,860
4,920
4,880
4,760
28-day strength, C109, psi
6,240
6,190
6,270
Pending
6,050
Change in limestone content. The new separator at Midlothian is finished. All bulk Type IL shipped from Midlothian on
or after Monday, April 6, 2026 will carry a nominal 14 percent limestone at the higher fineness shown. The product meets
ASTM C595 as your specification requires, and the change lowers its carbon footprint by about 4 percent. Your purchase
order, price and silo do not change. No action is needed on your part for ordering.
Most ready-mixed customers will see no difference in use. Some heat-cured customers have reported slightly quicker set
and first-night strength. Product from the current stock will run out in the silos at both terminals by the end of that week,
and we cannot hold back the older material.
Sample pails of the new cement, 90 lb each, can be shipped to your lab from March 16. Please call or write if you would
like some.
Jeremy Chavez
Technical Sales Representative, Ellis Prairie Cement Company
```

## L1\_CureSignal\_whitepaper\_WP-25-07.pdf

[Open the file](inputs/L1_CureSignal_whitepaper_WP-25-07.pdf) · PDF, 127 KB

```
--- page 1 of 2 ---
CureSignal Systems
WP-25-07
1
Twelve-hour release: maturity-based detensioning in structural
precast
Madison Wood, P.E., Applications Engineering, CureSignal Systems
White paper WP-25-07
A double tee producer cut release time to 12 hours and stopped breaking release cylinders. The app matched cylinders within
4.2 percent over 1,152 comparisons.
The problem every bed crew knows
A pretensioned bed sits idle from the moment the concrete is strong enough until somebody proves it. The proof is usually
a pair of cylinders, a lab technician and a compression machine that is across the yard. In the plants we visit, that gap
runs two to five hours a night. The maturity method, standardized as ASTM C1074, closes the gap by turning a
temperature history into a strength.
This paper reports a summer program at one Gulf Coast structural precaster using CureSignal embedded sensors and
the CureSignal strength library. The goal was release at 12 hours after the last concrete was placed, with a required
release strength of 4,000 psi.
Program
Eight double tee casts were instrumented between June 9 and August 21, 2025. Each cast carried four sensors at
mid-depth of the stems in the middle third of the bed. Every sensor was paired with match-cured cylinders at 36 points
from 6 hours to 28 days, for 1,152 sensor-cylinder pairs. The mix used a Type I/II portland cement with 28 percent Class
F fly ash at a water-cementitious ratio of 0.36. Enclosures were set at 160F with a two-hour delay.
Table 1. Casts in the program
Cast
Overnight ambient, F
Concrete at placement, F
Peak sensor temp, F
App reached 4,000 psi, h
1
76
86
163
9.4
2
78
88
165
9.1
3
79
89
166
8.9
4
81
91
168
8.6
5
83
92
168
8.5
6
82
91
167
8.6
7
80
90
164
9.0
8
79
88
165
9.1
Results
Across all 1,152 pairs the average absolute difference between the CureSignal strength and the cylinder was 4.2 percent,
with a coefficient of determination of 0.97 (Figure 1). That is well inside the 10 percent that most producers would accept
from two different labs. All eight beds were released at or before 12 hours. There was no strand slip, no end cracking
beyond the normal, and no rejected piece.

--- page 2 of 2 ---
CureSignal Systems
WP-25-07
2
Figure 1. CureSignal strength against match-cured cylinder strength, all pairs, 6 hours to 28 days.
Table 2. Differences by age
Age of pair
Pairs
Mean difference, app minus cylinder
Mean absolute difference
Largest over-read
6 to 16 h
212
+7.9%
9.6%
+22%
16 to 48 h
268
+2.4%
4.6%
+13%
2 to 7 days
304
+0.6%
2.7%
+7%
7 to 28 days
368
-0.3%
1.9%
+5%
All
1,152
+2.1%
4.2%
+22%
What it means for production
We recommend a 160F enclosure cycle with a two-hour delay, one sensor per bed at mid-bed, and release at 12 hours or
when the app shows the required strength, whichever the plant prefers. The plant stopped breaking its own release
cylinders after the fourth cast. The library holds curves for 41 common mix families, so most plants can start without a
calibration of their own.
At 250 casts a bed each year, four recovered hours a night is 1,000 bed-hours. For a four-bed plant that is the output of
an additional bed with no concrete poured for a foundation.
Next steps
CureSignal is extending the library to the new blended and limestone cements. Plants running these materials can use
the nearest Type I/II curve in the meantime.
CureSignal Systems supplied the sensors, software and staff time for this program. WP-25-07, October 2025.
```

## L2\_Ortiz\_TypeIL\_heat\_curing.pdf

[Open the file](inputs/L2_Ortiz_TypeIL_heat_curing.pdf) · PDF, 115 KB

```
--- page 1 of 2 ---
Journal of Precast Materials and Curing
Vol. 12, No. 3, September 2025
211
Delay period, peak temperature and 28-day strength of heat-cured
concrete made with portland-limestone cement
Martha Ortiz
Department of Civil Engineering, Brazos Valley Polytechnic University. Received March 2025, accepted August 2025.
Abstract. Paired Type I/II and Type IL(11) mixtures with 20 percent Class F ash were heat-cured with 2 h and 4 h delays to peaks of 122 to
172F. Type IL gained more strength at 16 h and lost more at 28 days. The worst case retained 79 percent of moist-cured strength.
1. Background
Cement plants across the southern United States have moved
most of their output from ASTM C150 Type I/II to ASTM C595
Type IL. Limestone is softer than clinker, so producers grind the
blended product finer to hold early strength. Precasters see the
change as a faster first night and, in some plants, a disappointing
28-day break. Reports disagree on how much of the second
effect belongs to the cement and how much to heat curing.
We separated the two by curing the same mixtures under
controlled cycles, varying only the delay before heat and the
peak concrete temperature.
2. Materials and methods
Two cements from one clinker source were used: a Type I/II
(Blaine 388 m²/kg, 3.1 percent limestone) and a Type IL(11)
(Blaine 441 m²/kg, 11.2 percent limestone). Both mixtures held
780 lb/cy of cementitious material with 20 percent Class F fly
ash, w/cm of 0.37 and a polycarboxylate admixture. Three
batches were made for each cement.
4x8 in. cylinders were placed in programmable chambers. Heat
began at 2 h or 4 h after casting. At a placement temperature of
70F, initial set by penetration resistance was 3.4 h for the Type
I/II mixture and 3.2 h for the Type IL. The ramp was 35F per
hour and the chamber was driven by a thermocouple in a
dummy cylinder, so the temperatures reported here are concrete
temperatures. Cylinders were broken at 16 h, or moved to 73F
moist curing and broken at 28 days. Each value is the mean of
nine cylinders, three from each batch.
Mortar cubes at 55, 73 and 104F gave the apparent activation
energy of each binder following the annex procedure in ASTM
C1074.
3. Results
Type IL was stronger at 16 h in every cycle, by 110 to 310 psi
(Table 1). At 28 days it was the weaker of the two, and the gap
widened as peak temperature rose (Table 2, Figure 1).
Moist-cured 28-day strength was 7,960 psi for Type I/II and
7,880 psi for Type IL.
Table 1. Strength at 16 h, psi, by peak concrete temperature
Cement, delay
122F
140F
158F
172F
I/II, 4 h
3,310
3,960
4,450
4,820
I/II, 2 h
3,480
4,160
4,690
4,970
IL, 4 h
3,420
4,180
4,760
5,090
IL, 2 h
3,610
4,420
4,980
5,230
Table 2. 28-day strength as a percent of the same mixture moist-cured at
73F
Cement, delay
122F
140F
158F
172F
I/II, 4 h
99
98
96
92
I/II, 2 h
98
95
91
86
IL, 4 h
98
96
93
87
IL, 2 h
96
93
86
79
Figure 1. 28-day strength retained after heat curing.
Table 3. Apparent activation energy
Binder
Apparent activation energy,
kJ/mol
Std. error
I/II, 20% ash
41.7
1.7
IL(11), no ash
42.6
1.6
IL(11), 20% ash
39.4
1.9
4. Discussion
Heat applied before set appears to do most of the damage. With
a 4 h delay the Type IL mixture kept 93 percent of its
moist-cured strength at a 158F peak. With a 2 h delay it kept 86
percent, and at 172F only 79 percent. The same steps cost the
Type I/II mixture about two-thirds as much. A finer cement
reacts faster in the first hours and builds a coarser, less uniform
structure when that reaction is forced.
The 16 h gain from a shorter delay was 140 to 240 psi for Type
IL. Producers should weigh that gain against the 28-day loss.
5. Limits of this work
One clinker source and one fly ash were tested. Cylinders in
chambers do not have the temperature gradients of a real
member. Sulfate content was not adjusted between cements, and
an optimized Type IL may lose less.

--- page 2 of 2 ---
Journal of Precast Materials and Curing
Vol. 12, No. 3, September 2025
212
6. Conclusions
(1) Type IL at this fineness gained early strength under heat and
lost more 28-day strength than its parent Type I/II. (2) The loss
depended on delay as much as on peak temperature. (3) Trial
batches with moist-cured companions should accompany any
change in curing cycle made after a cement change.
Acknowledgments
Funded by the Brazos Valley Concrete Materials Consortium.
The cement producers had no part in the analysis.
```

## L3\_Rodriguez\_five\_plant\_comparison.pdf

[Open the file](inputs/L3_Rodriguez_five_plant_comparison.pdf) · PDF, 88 KB

```
Southwest Precast Producers Council
TR-118, January 2026
1
Maturity sensors against release cylinders: a five-plant comparison
Folake Rodriguez, for the Quality Committee, Southwest Precast Producers Council
Technical report TR-118, presented at the Council winter meeting, January 2026
Abstract. Five plants ran maturity sensors beside their normal release cylinders on 61 casts. Maturity over-predicted release strength at
every plant, by 14 percent on average. The committee does not recommend maturity for release.
Why we ran it
Several members of the Southwest Precast Producers Council
asked whether embedded maturity sensors could stand in for
release cylinders. Published comparisons come mostly from
suppliers. Five member plants agreed to run sensors beside their
normal release procedure for one season and to send in
everything, good or bad.
How it was run
Each plant built its own strength-maturity curve for its own mix
under ASTM C1074 before starting. Maturity was Nurse-Saul
with a 32F datum. One sensor was cast at mid-depth of a stem or
web near mid-bed. Release strength was measured on the
cylinders the plant normally uses, which sit beside the form
under the cover. Breaks were made between 11 and 17 h. The
sensors came from three suppliers.
A temperature probe was also placed in one side-cured cylinder
for each cast. Table 1 lists the average amount by which the
member sensor ran warmer than the cylinder between placement
and break.
Plants B and C own match-cure systems. For 17 of their casts
they also broke cylinders match-cured to the sensor.
Results
In 61 casts, the strength predicted from maturity was higher than
the side-cured cylinders by an average of 14.1 percent. In nine
casts the prediction cleared the required release strength while
the cylinders did not. All five plants showed the same direction
(Figure 1).
Table 1. Predicted strength against side-cured release cylinders
Plant
Casts
Cement
Sensor warmer
than cylinder,
F
Mean over-pre
diction, %
Std. dev.,
%
A
14
I/II
6.1
20.2
8.8
B
11
I/II
3.2
11.0
7.4
C
13
IL(10)
2.1
8.3
6.9
D
12
IL(12)
4.9
16.1
9.1
E
11
III
4.0
13.9
8.0
All
61
14.1
Figure 1. Over-prediction by cast. Bars are plant means.
Table 2. Casts with both cylinder types
Comparison, plants B and C
Casts
Mean
over-prediction,
%
Std. dev.,
%
Side-cured cylinders, same 17
casts
17
10.1
7.3
Match-cured cylinders
17
1.8
5.9
Discussion
An average error of 14 percent, always on the unsafe side, is not
acceptable for transfer of prestress. A plant with a 4,000 psi
requirement would be releasing near 3,500 psi and would not
know it. Cement type did not explain the result: the best plant
and the second-worst both ran Type IL.
We considered asking members to apply a flat 15 percent
reduction to the predicted strength. The plant averages range
from 8 to 20 percent, so a single number would penalize some
beds and leave others short.
Recommendation
The committee recommends that members do not use maturity
for release of prestress and continue with cylinder tests.
The committee thanks the five plants for letting their numbers
be published without names.
```

## L4\_Kelley\_peak\_temperature\_PLC.pdf

[Open the file](inputs/L4_Kelley_peak_temperature_PLC.pdf) · PDF, 109 KB

```
Journal of Precast Materials and Curing
Vol. 13, No. 1, January 2026
14
Can portland-limestone cement concrete be cured hotter? Expansion
after peak temperatures of 158 to 185F
Graciela Kelley
Center for Construction Materials, Red River Technical Institute. Accepted November 2025.
Abstract. Prisms made with two Type IL cements and a Type I/II reference were heat-cured to peaks between 158 and 185F and measured
for 26 weeks. No mixture reached 0.040 percent expansion. The results suggest room to raise curing temperature with limestone cements.
1. Introduction
Delayed ettringite formation (DEF) is the main reason precasters
limit concrete temperature during heat curing. The limits in use
date from studies of portland cements with little or no limestone.
Carbonate from limestone favors carboaluminate phases and
stabilizes ettringite formed at early age. It is reasonable to ask
whether portland-limestone cements can be cured hotter.
2. Experimental program
Concrete prisms, 3x3x11.25 in., were cast with two Type IL
cements containing 10 and 12 percent limestone and with a
Type I/II reference. Each cement was tested with no fly ash and
with 20 and 30 percent Class F ash. The fine aggregate was a
siliceous river sand.
After a 3 h delay, prisms were heated at 36F per hour to peaks of
158, 167, 176 or 185F, held for 12 h and cooled. They were
demolded at 24 h and moved to a room controlled at 73F and 50
percent relative humidity. Length was read through 26 weeks.
An expansion of 0.040 percent was taken as the failure criterion.
Moist-stored companion prisms are in progress and will be
reported separately.
3. Results
No prism reached the criterion (Table 1, Figure 1). Expansion
rose with peak temperature and fell with fly ash. The Type IL
prisms expanded less than the Type I/II reference in 23 of 24
pairings.
Table 1. Expansion at 26 weeks, percent, by peak temperature
Binder
158F
167F
176F
185F
I/II, no ash
0.012
0.016
0.023
0.031
I/II, 20% ash
0.010
0.013
0.019
0.025
I/II, 30% ash
0.008
0.009
0.012
0.016
IL(10), no ash
0.009
0.011
0.016
0.022
IL(10), 20% ash
0.008
0.010
0.013
0.018
IL(10), 30% ash
0.007
0.008
0.009
0.012
IL(12), no ash
0.009
0.011
0.015
0.021
IL(12), 20% ash
0.007
0.009
0.013
0.017
IL(12), 30% ash
0.008
0.008
0.010
0.011
Figure 1. Expansion of IL(10) prisms without fly ash.
Compressive strength of companion cubes at 26 weeks was
between 94 and 103 percent of the 158F set. Petrographic
examination of the 185F prisms found ettringite in a few air
voids and no gaps around aggregate.
4. Discussion
At 176F, Type IL concrete with 20 percent ash expanded 0.013
percent, one-third of the criterion. The results support the view
that limestone improves resistance to DEF. Producers who
change to Type IL may be able to raise peak concrete
temperature from 158F to 176F and recover bed time.
5. Conclusions
Within the limits of this program, portland-limestone cement
concrete heat-cured to 176F showed no damaging expansion.
Curing limits written for older cements deserve review.
Funding
This work was supported by Northgate Accelerated Curing
Equipment and by the author's institution.
```

## L5\_Jensen\_machine\_learning\_release.pdf

[Open the file](inputs/L5_Jensen_machine_learning_release.pdf) · PDF, 90 KB

```
Proceedings, Precast Automation Conference
Fort Worth, November 2025
88
Machine learning for overnight strength: beyond the maturity curve
Alexander Jensen
Digital Manufacturing Group, Cross Timbers State University
Abstract. A gradient-boosted model trained on 42 casts predicted early-age strength with a mean absolute error of 1.9 percent, against 7.6
percent for a maturity curve.
1. The idea
A maturity curve uses one input, temperature. A precast plant
already records much more: batch weights, moisture corrections,
slump flow, admixture doses, air temperature and enclosure
settings. We asked whether a model trained on all of it could
predict release strength closely enough to replace both the curve
and the cylinder.
2. Data
One plant supplied 42 casts of prestressed wall panels made
between September 2024 and April 2025. Records were
resampled to five-minute intervals from 6 to 24 h, 216 rows for
each cast and 9,072 rows in all. The target was cylinder strength,
interpolated between breaks for each cast. There were 27 input
features, including the cast's batch weights, which are the same
in every row for that cast.
3. Model
We trained a gradient-boosted tree model. Rows were shuffled
and split at random, 80 percent for training and 20 percent for
testing. Hyperparameters were chosen by five-fold
cross-validation on the training rows. A Nurse-Saul curve fitted
to the same training rows served as the baseline.
4. Results
Table 1. Test-set results
Method
Test rows
R²
Mean absolute
error, %
Nurse-Saul curve
1,814
0.91
7.6
Gradient-boosted trees
1,814
0.99
1.9
The model cut error by three-quarters. The five most important
features were elapsed time, sensor temperature, cement batch
weight, sand moisture and air temperature at placement. We put
it into service at the plant in May 2025.
For the first 11 casts after go-live the mean absolute error was
12.7 percent (Figure 1). The errors ran in both directions. We
attribute the difference to warmer weather and expect it to close
as summer casts are added to the training set.
Figure 1. Error on the 11 casts made after go-live.
5. Use in the plant
The model runs on a tablet at the bed and refreshes every five
minutes. Operators liked the display. The plant kept its cylinder
program while the model is updated.
6. Conclusion
Machine learning predicted early strength with an error below 2
percent, far better than the maturity method. Plants with good
batch records have what they need to start.
```

## QP-14\_Rev6\_Curing\_and\_Release.docx

[Open the file](inputs/QP-14_Rev6_Curing_and_Release.docx) · Word document, 38 KB

| **Document** | **Revision** | **Effective**      | **Owner**                |
|--------------|--------------|--------------------|--------------------------|
| QP-14        | 6            | September 16, 2024 | A. Ford, Quality Control |

#### 1. Purpose and scope

This procedure covers accelerated curing and release of prestress for all pretensioned products cast at Hutchins. Beds 1 to 4 cast double tees. Beds 5 and 6 cast bridge girders for public owners, where the owner's specification controls if it differs from this procedure.

#### 2. Responsibilities

| **Role**                  | **Duty**                                             |
|---------------------------|------------------------------------------------------|
| Production superintendent | Covers, steam, bed readiness, release on QC sign-off |
| QC technician, night      | Cylinder breaks, bed chart, release ticket           |
| QC manager                | Procedure, calibration, hold and disposition         |
| Strip crew lead           | Detension sequence after signed ticket               |

#### 3. Preparing the bed

3.1 Covers go on within 15 minutes of finishing each piece. Lap tarps 12 in. and weight the edges.

3.2 The enclosure probe hangs at mid-bed, clear of steam outlets. Start the bed chart when the last concrete is placed.

#### 4. Curing cycle

4.1 Wait 4 h from last concrete placed before turning on steam. In cold weather the technician confirms set with a penetrometer.

4.2 Raise the enclosure to a set point of 125F at no more than 30F per hour. Hold until release.

4.3 If steam is lost for more than 30 minutes, note it on the chart and tell QC.

#### 5. Cylinders

5.1 From the last truck on each bed make two pairs of 4x8 cylinders for release and one set for 28 days.

5.2 Store release cylinders under the cover against the dead-end bulkhead. Do not set them on the steam line.

5.3 Match-cured cylinders may be used where the owner's specification calls for them.

#### 6. Release of prestress

6.1 The night technician breaks the first release pair at 14 h from last concrete placed, or later as weather requires.

6.2 The bed may be released when the average of one pair meets or exceeds the required release strength on the shop ticket. For standard double tees this is 4,000 psi.

6.3 If the first pair is low, break the second pair no sooner than 2 h later. If the second pair is low, hold the bed and call the QC manager.

6.4 The technician signs the release ticket and hands it to the strip crew lead. No strand is cut without a signed ticket.

6.5 Record age at break, both loads, average strength and the time of release on the bed chart.

#### 7. 28-day strength

7.1 Break 28-day sets per ASTM C39. Acceptance follows ACI 318 and the project specification.

7.2 Report any low result to the QC manager the same day.

#### 8. Records

Bed charts, release tickets and break reports are kept for ten years or as the contract requires.

#### Revision history

| **Rev** | **Date**       | **Change**                                   |
|---------|----------------|----------------------------------------------|
| 4       | March 2021     | Added penetrometer check in cold weather     |
| 5       | June 2023      | Cylinder storage moved to dead end           |
| 6       | September 2024 | Second pair interval changed from 1 h to 2 h |

## sensor\_log\_beds1-4.csv

[Open the file](inputs/sensor_log_beds1-4.csv) · CSV table, 161 KB

| cast\_id | local\_time | hours\_from\_last\_placed | S1\_stem\_mid\_F | S2\_stem\_dead\_end\_F | S3\_flange\_F | enclosure\_F | ambient\_F |
|---|---|---|---|---|---|---|---|
| H26-01 | 2025-11-10 16:00 | 0.0 | 69.9 | 70.5 | 69.5 | 64.1 | 57.9 |
| H26-01 | 2025-11-10 16:15 | 0.25 | 69.9 | 69.0 | 69.0 | 64.0 | 57.6 |
| H26-01 | 2025-11-10 16:30 | 0.5 | 69.5 | 68.9 | 67.9 | 64.7 | 58.1 |
| H26-01 | 2025-11-10 16:45 | 0.75 | 69.4 | 68.0 | 67.3 | 63.8 | 58.1 |
| H26-01 | 2025-11-10 17:00 | 1.0 | 69.0 | 67.8 | 66.4 | 65.0 | 58.0 |
| H26-01 | 2025-11-10 17:15 | 1.25 | 68.1 | 67.4 | 66.2 | 64.5 | 57.5 |
| H26-01 | 2025-11-10 17:30 | 1.5 | 68.4 | 66.5 | 65.8 | 64.0 | 57.3 |
| H26-01 | 2025-11-10 17:45 | 1.75 | 68.4 | 66.6 | 65.4 | 64.5 | 57.8 |
| H26-01 | 2025-11-10 18:00 | 2.0 | 67.9 | 65.8 | 64.9 | 64.6 | 57.6 |
| H26-01 | 2025-11-10 18:15 | 2.25 | 68.0 | 65.4 | 64.7 | 64.2 | 57.3 |
| H26-01 | 2025-11-10 18:30 | 2.5 | 67.6 | 65.4 | 64.4 | 64.4 | 57.4 |
| H26-01 | 2025-11-10 18:45 | 2.75 | 67.6 | 64.9 | 65.1 | 64.7 | 56.4 |
| H26-01 | 2025-11-10 19:00 | 3.0 | 66.9 | 64.4 | 64.2 | 64.0 | 57.0 |
| H26-01 | 2025-11-10 19:15 | 3.25 | 67.5 | 64.2 | 64.3 | 64.4 | 56.5 |
| H26-01 | 2025-11-10 19:30 | 3.5 | 67.0 | 63.9 | 64.0 | 64.0 | 57.1 |
| H26-01 | 2025-11-10 19:45 | 3.75 | 66.5 | 64.0 | 64.2 | 64.8 | 55.6 |
| H26-01 | 2025-11-10 20:00 | 4.0 | 67.0 | 64.1 | 63.5 | 63.6 | 56.0 |
| H26-01 | 2025-11-10 20:15 | 4.25 | 66.4 | 63.7 | 63.9 | 70.6 | 55.5 |
| H26-01 | 2025-11-10 20:30 | 4.5 | 67.3 | 63.9 | 64.3 | 78.2 | 55.0 |
| H26-01 | 2025-11-10 20:45 | 4.75 | 67.7 | 64.5 | 67.0 | 85.5 | 54.2 |
| H26-01 | 2025-11-10 21:00 | 5.0 | 69.1 | 65.7 | 69.8 | 94.4 | 54.8 |
| H26-01 | 2025-11-10 21:15 | 5.25 | 71.3 | 67.7 | 72.9 | 101.2 | 54.8 |
| H26-01 | 2025-11-10 21:30 | 5.5 | 72.6 | 69.5 | 77.8 | 109.2 | 53.7 |
| H26-01 | 2025-11-10 21:45 | 5.75 | 74.7 | 71.5 | 82.4 | 117.3 | 53.5 |
| H26-01 | 2025-11-10 22:00 | 6.0 | 77.9 | 74.4 | 87.5 | 123.9 | 53.6 |
| H26-01 | 2025-11-10 22:15 | 6.25 | 81.2 | 76.8 | 93.0 | 125.1 | 53.1 |
| H26-01 | 2025-11-10 22:30 | 6.5 | 84.2 | 79.5 | 97.6 | 124.9 | 52.4 |
| H26-01 | 2025-11-10 22:45 | 6.75 | 87.7 | 82.2 | 102.1 | 124.5 | 51.6 |
| H26-01 | 2025-11-10 23:00 | 7.0 | 91.0 | 84.7 | 105.2 | 124.4 | 51.5 |
| H26-01 | 2025-11-10 23:15 | 7.25 | 94.1 | 86.6 | 108.2 | 124.3 | 51.3 |
| H26-01 | 2025-11-10 23:30 | 7.5 | 97.3 | 88.6 | 110.4 | 126.8 | 50.9 |
| H26-01 | 2025-11-10 23:45 | 7.75 | 101.0 | 90.5 | 112.8 | 125.5 | 50.7 |
| H26-01 | 2025-11-11 00:00 | 8.0 | 104.8 | 92.4 | 114.1 | 125.5 | 50.0 |
| H26-01 | 2025-11-11 00:15 | 8.25 | 108.7 | 93.8 | 115.7 | 124.7 | 50.2 |
| H26-01 | 2025-11-11 00:30 | 8.5 | 112.0 | 95.7 | 116.5 | 125.2 | 49.6 |
| H26-01 | 2025-11-11 00:45 | 8.75 | 115.3 | 97.3 | 117.0 | 125.3 | 48.8 |
| H26-01 | 2025-11-11 01:00 | 9.0 | 118.9 | 98.6 | 118.2 | 124.3 | 49.0 |
| H26-01 | 2025-11-11 01:15 | 9.25 | 121.8 | 99.3 | 118.5 | 124.9 | 48.9 |
| H26-01 | 2025-11-11 01:30 | 9.5 | 124.6 | 101.2 | 118.5 | 125.9 | 48.7 |
| H26-01 | 2025-11-11 01:45 | 9.75 | 128.0 | 101.4 | 118.7 | 125.4 | 48.1 |
| H26-01 | 2025-11-11 02:00 | 10.0 | 129.8 | 102.5 | 119.1 | 126.1 | 48.3 |
| H26-01 | 2025-11-11 02:15 | 10.25 | 132.2 | 103.1 | 119.5 | 126.9 | 47.8 |
| H26-01 | 2025-11-11 02:30 | 10.5 | 133.4 | 103.3 | 119.2 | 125.5 | 47.5 |
| H26-01 | 2025-11-11 02:45 | 10.75 | 135.7 | 104.0 | 120.1 | 125.7 | 47.6 |
| H26-01 | 2025-11-11 03:00 | 11.0 | 136.6 | 104.4 | 119.5 | 125.5 | 47.3 |
| H26-01 | 2025-11-11 03:15 | 11.25 | 137.5 | 104.6 | 119.3 | 126.7 | 47.2 |
| H26-01 | 2025-11-11 03:30 | 11.5 | 137.8 | 105.0 | 119.4 | 127.0 | 47.1 |
| H26-01 | 2025-11-11 03:45 | 11.75 | 139.3 | 105.5 | 119.4 | 125.0 | 47.1 |
| H26-01 | 2025-11-11 04:00 | 12.0 | 139.1 | 105.4 | 119.0 | 123.6 | 47.1 |
| H26-01 | 2025-11-11 04:15 | 12.25 | 139.4 | 105.3 | 118.5 | 124.9 | 46.5 |
| H26-01 | 2025-11-11 04:30 | 12.5 | 139.7 | 105.2 | 118.8 | 125.8 | 47.1 |
| H26-01 | 2025-11-11 04:45 | 12.75 | 139.2 | 105.7 | 118.9 | 124.2 | 46.3 |
| H26-01 | 2025-11-11 05:00 | 13.0 | 139.8 | 105.2 | 118.6 | 124.6 | 46.9 |
| H26-01 | 2025-11-11 05:15 | 13.25 | 139.4 | 105.6 | 117.8 | 125.5 | 47.5 |
| H26-01 | 2025-11-11 05:30 | 13.5 | 138.9 | 105.3 | 118.3 | 124.9 | 46.9 |
| H26-01 | 2025-11-11 05:45 | 13.75 | 138.3 | 105.2 | 118.2 | 124.4 | 47.5 |
| H26-01 | 2025-11-11 06:00 | 14.0 | 137.8 | 105.1 | 117.5 | 125.5 | 47.0 |
| H26-01 | 2025-11-11 06:15 | 14.25 | 137.8 | 105.0 | 118.1 | 124.7 | 47.2 |
| H26-01 | 2025-11-11 06:30 | 14.5 | 137.1 | 104.6 | 117.3 | 124.3 | 47.4 |

… (2,857 more rows in the original file)
