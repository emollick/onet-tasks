# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Level\_2\_notice\_DRAFT.docx

[Open the file](output/Level_2_notice_DRAFT.docx) · Word document, 37 KB

**Level 2 notice, Laurel Narrows Dam**

DRAFT for A. Carpenter to check and send. Required by plan Section 6.7 on the day the result is known.

**To:** Frances Thomas, Chief Dam Safety Engineer

**From:** Survey & Mapping

**Copies:** Brian Clark, Licensing; Jonathan Esposito, Instrumentation; Martha Marquez, Plant Manager

**Date and time sent:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**The April 2026 survey puts Monoliths 13 and 14 above the Level 2 horizontal threshold (0.035 ft).** Both have moved downstream since the September 2024 flood and are still moving.

| **Point**         | **Change since October 2020** | **Status** | **Part that is not seasonal** |
|-------------------|-------------------------------|------------|-------------------------------|
| C13, crest of M13 | 12.3 mm (0.0403 ft)           | Level 2    | 8.7 mm (0.029 ft)             |
| C14, crest of M14 | 14.1 mm (0.0461 ft)           | Level 2    | 12.1 mm (0.040 ft)            |
| T13, toe of M13   | 9.5 mm (0.0311 ft)            | Level 1    | 8.9 mm (0.029 ft)             |
| T14, toe of M14   | 11.6 mm (0.0381 ft)           | Level 2    | 10.9 mm (0.036 ft)            |

Uncertainty is ±2.5 mm (±0.008 ft) at 95% on the change since October 2020, and ±2.0 mm on the part that is not seasonal.

**Why this is new.** Reference pillar RP-3 has been moving since 2024. The plan holds the direction to it fixed, and that hid more than half of the movement. These figures use the three stable pillars, RP-1, RP-2 and RP-4. On the same basis the October 2025 survey was already at Level 2.

**What agrees with it.** JM-14/15, marked SUSPECT, shows M14 11.2 mm (0.441 in) downstream of M15 on April 14 and 0.451 in on May 6, moving about 5 mm a year. PZ-14 has read about 5 ft higher since the flood. PL-14 looks normal, but it is fixed inside M14 at both ends and cannot show the block sliding.

**What we ask of you**

- Arrange the engineering evaluation required at Level 2.

- Decide whether the refill to El 795, planned for Monday, June 1, goes ahead. We recommend holding at about El 792 until the evaluation has been made.

- Decide with Licensing whether and when to notify FERC. Please do not wait for the June 30 filing.

**What we will do.** Re-observe Monoliths 12 to 15 within 14 days of this notice, by \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. The full report, LN-DEF-26-1, follows.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## LN-DEF-26-1\_displacements\_F20-S26.xlsx

[Open the file](output/LN-DEF-26-1_displacements_F20-S26.xlsx) · Excel workbook, 225 KB

**Sheet: README**

| Laurel Narrows Dam, deformation surveys F20 to S26: displacement workbook |   |
|---|---|
| Goes with | Report LN-DEF-26-1 (spring 2026 survey). Every number in the report tables and figures comes from this file. |
| Short version | The surveys were reduced with the direction RP-1 to RP-3 held fixed (plan Section 6.5). RP-3 has been moving since between April and October 2024, so that direction swung and the whole dam was turned with it. Here each survey is laid back onto the three pillars that have not moved (RP-1, RP-2, … |
| How to follow it | 1  Calc: one row per point per survey. Read left to right: adjusted coordinate, C07 bracket correction, displacement in the plan datum, rotation and shift from Datum, coordinate in the three-pillar datum, displacement in mm and ft, threshold level. |
|   | 2  Datum: the rotation and shift for each survey, worked from RP-1, RP-2 and RP-4. |
|   | 3  Disp\_mm, Disp\_ft, Disp\_plan65: the same results as point-by-survey tables. These feed the report tables and plots. |
|   | 4  Levels: crest elevations, change since F20, and the part explained by concrete temperature. |
|   | 5  Status: threshold level at every survey. Season: spring 2026 against the earlier springs, and the M12 to M15 line check that needs no pillar. |
|   | 6  Pillars, GNSS, SetB, Uncertainty: checks on the datum and the precision. |
|   | 7  Instr\_at\_survey, Instr\_monthly: plumblines, joint meters and piezometers against the survey. |
|   | 8  Report\_map: which sheet stands behind each report table and figure. |
| Color | Blue = value copied from a source file. Black = formula. Yellow = Level 1. Red = Level 2. |
| Signs | X positive toward the right bank, Y positive downstream, Z positive up (settlement negative). Left and right as seen looking downstream. |
| Survey codes | F = autumn (October), S = spring (April), then the year. F20 is the baseline. |
| Points | RP = reference pillar. C01 to C16 = crest prisms, one per monolith. T05 to T15 = toe prisms. The level disc beside each crest prism carries the same number. |
| C07 correction | The C07 bracket was replaced on 12 Apr 2023. Tie in the field book: new minus old dX +3.2 mm, dY -9.4 mm. This is taken off C07 coordinates from S23 onward. The level disc was not touched, so there is no level correction. |
| Set A and set B | The record uses set A throughout, because set B was not reduced for F20 to F25. S26 set B is used as an independent check (sheet SetB). |
| Horizontal threshold | Compared with the resultant of dX and dY. Section 6.7 says "horizontal displacement" without saying which component. Using dY alone gives the same levels at every survey. |
| JM-14/15 | Carries SUSPECT in the database, so it is shown but has no threshold level (plan 6.7). See report Section 6. |
| Sources | LN\_adjusted\_coordinates\_F20-S26.xlsx; LN\_S26\_adjustment\_listing.txt; LN\_S26\_setB.csv; LN\_pillar\_GNSS\_campaigns.csv; LN\_instrument\_readings\_2020-2026.csv; LN\_field\_book\_remarks\_F20-S26.pdf; LN\_DSSMP\_Section6\_Rev3.docx |
| Constants |   |
| mm per US survey ft | 304.801 |
| Horizontal Level 1, ft | 0.025 |
| Horizontal Level 2, ft | 0.035 |
| Vertical Level 1, ft | 0.02 |
| Vertical Level 2, ft | 0.035 |
| Joint meter U-D Level 1, in | 0.1 |
| Joint meter U-D Level 2, in | 0.2 |
| C07 bracket dX, m | 0.0032 |
| C07 bracket dY, m | -0.0094 |
| Azimuth of dam +Y in UTM, deg | 141.333 |
| mm per inch | 25.4 |

**Sheet: Report\_map**

| Where each report table and figure comes from |   |   |
|---|---|---|
| In report | Content | Sheet and columns |
| Page 1 chart | Lasting movement at the crest, April 2026 | Season, column G |
| Table 1 | Threshold status, S26 | Status; Calc AA, AB; Levels (dZ ft) |
| Table 2 | Reference pillars, movement by survey and GNSS | GNSS, S26 rows, columns O to R, U, V |
| Table 3 | S26 dY in the two datums | Calc P and W, S26 rows; Disp\_plan65; Disp\_mm; Disp\_ft |
| Table 4 | The twelve surveys | Surveys |
| Table 5 | Uncertainty estimates | Uncertainty |
| Table 6 | S26 displacements, all points | Calc V to AB, S26 rows; Levels (dZ) |
| Table 7 | M13 and M14 with the season removed | Season, columns D to K; Instr\_at\_survey row 15 |
| Table 8 | Crest levels, S26 | Levels, elevation, dZ, columns Q and R |
| Table 9 | Corrected threshold status, October 2024 to April 2026 | Status; Calc Z, AA, AB |
| Table 10 | Survey against plumbline and joint meter | Instr\_at\_survey rows 7 to 17 |
| Tables A1 to A6 | Displacements, all surveys | Disp\_mm; Disp\_ft; Levels (dZ) |
| Table A7 | Crest elevations, all surveys | Levels, first block |
| Table A8 | dY in the plan datum, all surveys | Disp\_plan65 |
| Figure 1 | Network plan | Pillars (RP-3, S26). Outline from drawing LN-SV-014 |
| Figure 2 | Pillar movement | Pillars, first two blocks; GNSS columns O and P |
| Figure 3 | S26 dY along the dam, both datums | Disp\_plan65 and Disp\_mm, column M |
| Figure 4 | dY against time | Disp\_mm, dY block |
| Figure 5 | Change with the season removed | Season, columns D to G |
| Figure 6 | Crest levels along the dam | Levels, dZ mm block, column Q |
| Figure 7 | Joint meters and survey | Instr\_monthly (U-D columns, change from first reading); Instr\_at\_survey rows 16, 17 |
| Figure 8 | Plumbline and survey at M14 | Instr\_at\_survey rows 8, 10, 11, 12. Left panel is a sketch |
| Figure 9 | Uplift and pool | Instr\_monthly, PZ and POOL columns, less the pre-flood mean in Instr\_at\_survey |
| Figures A1, A2 | dX and dY against time, every point | Disp\_mm, dX and dY blocks |
| Section 2.5 | Re-adjustment of the S26 listing, and the test with two pillars in place of three | Done outside this workbook. Results are quoted in the text only: agreement to 0.1 mm in both cases |

**Sheet: Surveys**

| The twelve surveys: dates, crew, instrument, conditions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: Epochs sheet of the adjusted coordinates workbook. Field book remarks condensed in the last column. |   |   |   |   |   |   |   |   |
| The chiefs for S22 and S23 differ between the two sources (coordinates workbook: Ortega for S22, Lawrence for S23; field book: Lawrence for S22, Ortega for S23). Shown as in the coordinates workbook. Same for the RP-5 fog note: field book has it in F21, not S22. |   |   |   |   |   |   |   |   |
| Survey | Start | End | Party chief | Total station | Air temp °C | Concrete temp °C | Pool El ft | Field book remarks (condensed) |
| F20 | 2020-10-12 | 2020-10-15 | E. Lawrence | TS60 s/n 886214 | 9-19 | 19.4 | 794.8 | Baseline. All pillar plates central. RP-3 shaft: 10 ft deep and still no clean rock. |
| S21 | 2021-04-12 | 2021-04-15 | E. Lawrence | TS60 s/n 886214 | 7-18 | 8.6 | 794.2 | Plates central. |
| F21 | 2021-10-11 | 2021-10-14 | E. Lawrence | TS60 s/n 886214 | 8-21 | 18.9 | 793.9 | RP-5 fogged in day 1, observed day 3. |
| S22 | 2022-04-18 | 2022-04-21 | B. Ortega | TS60 s/n 886214 | 6-17 | 8.9 | 795.1 | T11 cleaned and re-shot. Plates central. |
| F22 | 2022-10-10 | 2022-10-13 | B. Ortega | TS60 s/n 886214 | 7-20 | 19.6 | 794.4 | RP-5 guard post flattened, scrape on the uphill face. Timber crew on the track since summer. |
| S23 | 2023-04-17 | 2023-04-20 | E. Lawrence | TS60 s/n 886214 | 9-22 | 9.3 | 794.6 | C07 bracket replaced Apr 12, tied before and after. GNSS on all pillars. |
| F23 | 2023-10-16 | 2023-10-19 | E. Lawrence | TS60 s/n 886214 | 5-16 | 19.1 | 794.9 | Nothing to report. Deck joint sealant redone over the summer, all 15 joints. |
| S24 | 2024-04-15 | 2024-04-18 | E. Lawrence | TS60 s/n 889930 | 8-23 | 8.4 | 794 | New total station, agrees with the old one inside 0.4 mm. Plates central. |
| F24 | 2024-10-21 | 2024-10-24 | E. Lawrence | TS60 s/n 889930 | 6-19 | 19.3 | 795.3 | One week late because of the flood (pool 804.7 on Sept 28). Bench cut below RP-3 in August. RP-3 bubble off toward the river about 1.5 divisions, re-leveled. |
| S25 | 2025-04-14 | 2025-04-17 | E. Lawrence | TS60 s/n 889930 | 10-21 | 9 | 794.7 | RP-3 bubble off again the same way, re-leveled. |
| F25 | 2025-10-13 | 2025-10-16 | E. Lawrence | TS60 s/n 889930 | 9-18 | 18.8 | 794.1 | RP-3 re-leveled. Long crack in the turf uphill of the pillar. |
| S26 | 2026-04-13 | 2026-04-16 | E. Lawrence | TS60 s/n 889930 | 4-16 | 6.7 | 792.2 | RP-3 re-leveled. Joint sealant torn at M12/M13 and M14/M15 only. Sets A and B with full re-setup. GNSS on all pillars the week before. |

**Sheet: Calc**

| Displacement calculation, one row per point per survey |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns E to H: as adjusted (plan 6.5, set A). I to J: C07 bracket correction. O to P: displacement in the plan datum. Q to S: rotation and shift from sheet Datum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T = cos(Q)·K - sin(Q)·L + R.   U = sin(Q)·K + cos(Q)·L + S.   Displacement = coordinate minus the F20 coordinate. Resultant = square root of dX² + dY². Levels apply to crest and toe points only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey | Point | Type | Order | X adjusted m | Y adjusted m | sX mm | sY mm | C07 corr X m | C07 corr Y m | X used m | Y used m | X at F20 m | Y at F20 m | dX plan datum mm | dY plan datum mm |
| F20 | RP-1 | pillar | 1 | -70.556 | 40.7415 | 0 | 0 | 0 | 0 | -70.556 | 40.7415 | -70.556 | 40.7415 | 0 | 0 |
| F20 | RP-2 | pillar | 1 | -40.5862 | 270.837 | 0.24 | 0.22 | 0 | 0 | -40.5862 | 270.837 | -40.5862 | 270.837 | 0 | 0 |
| F20 | RP-3 | pillar | 1 | 329.976 | 215.223 | 0.17 | 0.07 | 0 | 0 | 329.976 | 215.223 | 329.976 | 215.223 | 0 | 0 |
| F20 | RP-4 | pillar | 1 | 320.532 | 20.0366 | 0.23 | 0.24 | 0 | 0 | 320.532 | 20.0366 | 320.532 | 20.0366 | 0 | 0 |
| F20 | RP-5 | pillar | 1 | 139.594 | 429.375 | 0.33 | 0.17 | 0 | 0 | 139.594 | 429.375 | 139.594 | 429.375 | 0 | 0 |
| F20 | C01 | crest | 1 | 7.2857 | 2.6233 | 0.35 | 0.25 | 0 | 0 | 7.2857 | 2.6233 | 7.2857 | 2.6233 | 0 | 0 |
| F20 | C02 | crest | 1 | 22.8135 | 2.5657 | 0.36 | 0.26 | 0 | 0 | 22.8135 | 2.5657 | 22.8135 | 2.5657 | 0 | 0 |
| F20 | C03 | crest | 1 | 38.4042 | 2.5769 | 0.36 | 0.27 | 0 | 0 | 38.4042 | 2.5769 | 38.4042 | 2.5769 | 0 | 0 |
| F20 | C04 | crest | 1 | 53.2704 | 2.5789 | 0.37 | 0.28 | 0 | 0 | 53.2704 | 2.5789 | 53.2704 | 2.5789 | 0 | 0 |
| F20 | C05 | crest | 1 | 68.6828 | 2.6078 | 0.37 | 0.29 | 0 | 0 | 68.6828 | 2.6078 | 68.6828 | 2.6078 | 0 | 0 |
| F20 | C06 | crest | 1 | 83.8992 | 2.5776 | 0.37 | 0.3 | 0 | 0 | 83.8992 | 2.5776 | 83.8992 | 2.5776 | 0 | 0 |
| F20 | C07 | crest | 1 | 98.8864 | 2.5749 | 0.37 | 0.31 | 0 | 0 | 98.8864 | 2.5749 | 98.8864 | 2.5749 | 0 | 0 |
| F20 | C08 | crest | 1 | 114.161 | 2.5637 | 0.37 | 0.32 | 0 | 0 | 114.161 | 2.5637 | 114.161 | 2.5637 | 0 | 0 |
| F20 | C09 | crest | 1 | 129.271 | 2.6453 | 0.4 | 0.32 | 0 | 0 | 129.271 | 2.6453 | 129.271 | 2.6453 | 0 | 0 |
| F20 | C10 | crest | 1 | 145.148 | 2.5676 | 0.4 | 0.32 | 0 | 0 | 145.148 | 2.5676 | 145.148 | 2.5676 | 0 | 0 |
| F20 | C11 | crest | 1 | 159.64 | 2.5696 | 0.4 | 0.31 | 0 | 0 | 159.64 | 2.5696 | 159.64 | 2.5696 | 0 | 0 |
| F20 | C12 | crest | 1 | 175.419 | 2.6275 | 0.4 | 0.3 | 0 | 0 | 175.419 | 2.6275 | 175.419 | 2.6275 | 0 | 0 |
| F20 | C13 | crest | 1 | 190.12 | 2.6079 | 0.39 | 0.29 | 0 | 0 | 190.12 | 2.6079 | 190.12 | 2.6079 | 0 | 0 |
| F20 | C14 | crest | 1 | 205.343 | 2.602 | 0.39 | 0.28 | 0 | 0 | 205.343 | 2.602 | 205.343 | 2.602 | 0 | 0 |
| F20 | C15 | crest | 1 | 221.092 | 2.6466 | 0.39 | 0.27 | 0 | 0 | 221.092 | 2.6466 | 221.092 | 2.6466 | 0 | 0 |
| F20 | C16 | crest | 1 | 236.027 | 2.6293 | 0.39 | 0.26 | 0 | 0 | 236.027 | 2.6293 | 236.027 | 2.6293 | 0 | 0 |
| F20 | T05 | toe | 1 | 69.0232 | 33.9347 | 0.45 | 0.4 | 0 | 0 | 69.0232 | 33.9347 | 69.0232 | 33.9347 | 0 | 0 |
| F20 | T08 | toe | 1 | 113.702 | 39.2083 | 0.44 | 0.39 | 0 | 0 | 113.702 | 39.2083 | 113.702 | 39.2083 | 0 | 0 |
| F20 | T11 | toe | 1 | 160.598 | 36.6587 | 0.44 | 0.38 | 0 | 0 | 160.598 | 36.6587 | 160.598 | 36.6587 | 0 | 0 |
| F20 | T13 | toe | 1 | 190.876 | 32.1874 | 0.44 | 0.38 | 0 | 0 | 190.876 | 32.1874 | 190.876 | 32.1874 | 0 | 0 |
| F20 | T14 | toe | 1 | 206.066 | 29.8704 | 0.44 | 0.39 | 0 | 0 | 206.066 | 29.8704 | 206.066 | 29.8704 | 0 | 0 |
| F20 | T15 | toe | 1 | 220.416 | 21.2713 | 0.44 | 0.39 | 0 | 0 | 220.416 | 21.2713 | 220.416 | 21.2713 | 0 | 0 |
| S21 | RP-1 | pillar | 2 | -70.556 | 40.7415 | 0 | 0 | 0 | 0 | -70.556 | 40.7415 | -70.556 | 40.7415 | 0 | 0 |
| S21 | RP-2 | pillar | 2 | -40.5872 | 270.837 | 0.24 | 0.22 | 0 | 0 | -40.5872 | 270.837 | -40.5862 | 270.837 | -1 | 0.3 |
| S21 | RP-3 | pillar | 2 | 329.977 | 215.224 | 0.17 | 0.07 | 0 | 0 | 329.977 | 215.224 | 329.976 | 215.223 | 0.5 | 0.2 |
| S21 | RP-4 | pillar | 2 | 320.531 | 20.037 | 0.23 | 0.24 | 0 | 0 | 320.531 | 20.037 | 320.532 | 20.0366 | -0.4 | 0.4 |
| S21 | RP-5 | pillar | 2 | 139.594 | 429.376 | 0.33 | 0.17 | 0 | 0 | 139.594 | 429.376 | 139.594 | 429.375 | 0.4 | 1.2 |
| S21 | C01 | crest | 2 | 7.2851 | 2.6257 | 0.35 | 0.25 | 0 | 0 | 7.2851 | 2.6257 | 7.2857 | 2.6233 | -0.6 | 2.4 |
| S21 | C02 | crest | 2 | 22.8136 | 2.5671 | 0.36 | 0.26 | 0 | 0 | 22.8136 | 2.5671 | 22.8135 | 2.5657 | 0.1 | 1.4 |
| S21 | C03 | crest | 2 | 38.4049 | 2.5792 | 0.36 | 0.27 | 0 | 0 | 38.4049 | 2.5792 | 38.4042 | 2.5769 | 0.7 | 2.3 |
| S21 | C04 | crest | 2 | 53.2711 | 2.5826 | 0.37 | 0.28 | 0 | 0 | 53.2711 | 2.5826 | 53.2704 | 2.5789 | 0.7 | 3.7 |
| S21 | C05 | crest | 2 | 68.6825 | 2.612 | 0.37 | 0.29 | 0 | 0 | 68.6825 | 2.612 | 68.6828 | 2.6078 | -0.3 | 4.2 |
| S21 | C06 | crest | 2 | 83.9003 | 2.579 | 0.37 | 0.3 | 0 | 0 | 83.9003 | 2.579 | 83.8992 | 2.5776 | 1.1 | 1.4 |
| S21 | C07 | crest | 2 | 98.8888 | 2.5795 | 0.37 | 0.31 | 0 | 0 | 98.8888 | 2.5795 | 98.8864 | 2.5749 | 2.4 | 4.6 |
| S21 | C08 | crest | 2 | 114.163 | 2.5684 | 0.37 | 0.32 | 0 | 0 | 114.163 | 2.5684 | 114.161 | 2.5637 | 1.4 | 4.7 |
| S21 | C09 | crest | 2 | 129.273 | 2.6521 | 0.4 | 0.32 | 0 | 0 | 129.273 | 2.6521 | 129.271 | 2.6453 | 1.8 | 6.8 |
| S21 | C10 | crest | 2 | 145.148 | 2.5738 | 0.4 | 0.32 | 0 | 0 | 145.148 | 2.5738 | 145.148 | 2.5676 | -0.8 | 6.2 |
| S21 | C11 | crest | 2 | 159.641 | 2.5741 | 0.4 | 0.31 | 0 | 0 | 159.641 | 2.5741 | 159.64 | 2.5696 | 0.7 | 4.5 |
| S21 | C12 | crest | 2 | 175.421 | 2.6314 | 0.4 | 0.3 | 0 | 0 | 175.421 | 2.6314 | 175.419 | 2.6275 | 2.3 | 3.9 |
| S21 | C13 | crest | 2 | 190.119 | 2.6119 | 0.39 | 0.29 | 0 | 0 | 190.119 | 2.6119 | 190.12 | 2.6079 | -0.5 | 4 |
| S21 | C14 | crest | 2 | 205.34 | 2.6034 | 0.39 | 0.28 | 0 | 0 | 205.34 | 2.6034 | 205.343 | 2.602 | -2.1 | 1.4 |
| S21 | C15 | crest | 2 | 221.091 | 2.65 | 0.39 | 0.27 | 0 | 0 | 221.091 | 2.65 | 221.092 | 2.6466 | -0.9 | 3.4 |
| S21 | C16 | crest | 2 | 236.028 | 2.6317 | 0.39 | 0.26 | 0 | 0 | 236.028 | 2.6317 | 236.027 | 2.6293 | 1.1 | 2.4 |
| S21 | T05 | toe | 2 | 69.0229 | 33.9338 | 0.45 | 0.4 | 0 | 0 | 69.0229 | 33.9338 | 69.0232 | 33.9347 | -0.3 | -0.9 |
| S21 | T08 | toe | 2 | 113.703 | 39.2104 | 0.44 | 0.39 | 0 | 0 | 113.703 | 39.2104 | 113.702 | 39.2083 | 1.1 | 2.1 |
| S21 | T11 | toe | 2 | 160.597 | 36.6599 | 0.44 | 0.38 | 0 | 0 | 160.597 | 36.6599 | 160.598 | 36.6587 | -0.4 | 1.2 |
| S21 | T13 | toe | 2 | 190.876 | 32.1871 | 0.44 | 0.38 | 0 | 0 | 190.876 | 32.1871 | 190.876 | 32.1874 | 0.6 | -0.3 |
| S21 | T14 | toe | 2 | 206.066 | 29.8717 | 0.44 | 0.39 | 0 | 0 | 206.066 | 29.8717 | 206.066 | 29.8704 | -0.6 | 1.3 |
| S21 | T15 | toe | 2 | 220.414 | 21.2719 | 0.44 | 0.39 | 0 | 0 | 220.414 | 21.2719 | 220.416 | 21.2713 | -1.9 | 0.6 |
| F21 | RP-1 | pillar | 3 | -70.556 | 40.7415 | 0 | 0 | 0 | 0 | -70.556 | 40.7415 | -70.556 | 40.7415 | 0 | 0 |
| F21 | RP-2 | pillar | 3 | -40.5865 | 270.837 | 0.24 | 0.22 | 0 | 0 | -40.5865 | 270.837 | -40.5862 | 270.837 | -0.3 | 0.4 |

… (268 more rows and more columns in the original file)

**Sheet: Datum**

| Rotation and shift that put each survey back on RP-1, RP-2 and RP-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two-dimensional fit with no scale change: one rotation and one X, Y shift per survey, least squares, equal weight on the three pillars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rotation = ATAN2(sum of dot products, sum of cross products) of pillar coordinates taken from their centroid. Shift = F20 centroid minus the rotated survey centroid. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why these three: GNSS in 2020, 2023 and 2026 and the distances between them in all twelve surveys show no movement between them above about 1 mm (sheets GNSS, Pillars). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey | RP-1 X | RP-1 Y | RP-2 X | RP-2 Y | RP-4 X | RP-4 Y | F20 RP-1 X | F20 RP-1 Y | F20 RP-2 X | F20 RP-2 Y | F20 RP-4 X | F20 RP-4 Y | Mean X | Mean Y | F20 mean X |
| F20 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7965 | 110.538 | 69.7965 |
| S21 | -70.556 | 40.7415 | -40.5872 | 270.837 | 320.531 | 20.037 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7961 | 110.539 | 69.7965 |
| F21 | -70.556 | 40.7415 | -40.5865 | 270.837 | 320.532 | 20.0369 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7966 | 110.539 | 69.7965 |
| S22 | -70.556 | 40.7415 | -40.5869 | 270.838 | 320.531 | 20.0368 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7962 | 110.539 | 69.7965 |
| F22 | -70.556 | 40.7415 | -40.587 | 270.837 | 320.532 | 20.0364 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7963 | 110.538 | 69.7965 |
| S23 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.531 | 20.0366 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7963 | 110.538 | 69.7965 |
| F23 | -70.556 | 40.7415 | -40.5869 | 270.837 | 320.531 | 20.0362 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7962 | 110.538 | 69.7965 |
| S24 | -70.556 | 40.7415 | -40.5861 | 270.837 | 320.532 | 20.0369 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7967 | 110.538 | 69.7965 |
| F24 | -70.556 | 40.7415 | -40.5826 | 270.837 | 320.531 | 20.0315 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7976 | 110.537 | 69.7965 |
| S25 | -70.556 | 40.7415 | -40.5816 | 270.837 | 320.531 | 20.0292 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.798 | 110.536 | 69.7965 |
| F25 | -70.556 | 40.7415 | -40.5813 | 270.837 | 320.531 | 20.0279 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.798 | 110.535 | 69.7965 |
| S26 | -70.556 | 40.7415 | -40.58 | 270.836 | 320.531 | 20.0262 | -70.556 | 40.7415 | -40.5862 | 270.837 | 320.532 | 20.0366 | 69.7983 | 110.535 | 69.7965 |

… (more columns in the original file)

**Sheet: Disp\_mm**

| Horizontal displacement since F20, three-pillar datum, mm |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From sheet Calc, columns V, W, Z. Yellow: above Level 1 (7.62 mm). Red: above Level 2 (10.67 mm). |   |   |   |   |   |   |   |   |   |   |   |   |
| dX, mm (positive toward right bank) |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | -0.2879 | -1.0266 | -2.9639 | -1.6421 | -1.7472 | -0.1137 | -0.1031 | -1.3374 | -1.5246 | 0.1738 | -0.9929 |
| C02 | 0 | 0.412 | -0.6266 | 0.2361 | -1.2421 | -1.3472 | -0.0137 | -0.2032 | -3.2365 | 0.3766 | -0.7249 | -0.4913 |
| C03 | 0 | 1.012 | -0.7266 | 0.9361 | -0.3421 | 0.4528 | 1.2863 | -0.8032 | -1.2367 | -1.9236 | -0.6251 | -0.3917 |
| C04 | 0 | 1.012 | 1.1734 | 1.7361 | 0.0579 | 1.4528 | 2.3863 | 2.1969 | 0.6633 | 1.7762 | 2.0748 | 1.1082 |
| C05 | 0 | 0.012 | 0.0734 | 0.0361 | 0.0579 | 1.3528 | 1.3863 | 0.4969 | 0.8629 | -0.4243 | 0.6742 | -0.2925 |
| C06 | 0 | 1.412 | 1.7734 | 1.1361 | 0.1579 | 1.3528 | 0.0863 | -0.5032 | 1.4633 | 2.4763 | 0.8749 | 0.9083 |
| C07 | 0 | 2.712 | 0.3734 | 1.0361 | 1.0579 | 2.7528 | 2.5863 | 1.3968 | 1.9633 | 0.9763 | 2.6749 | 2.6083 |
| C08 | 0 | 1.712 | 1.5734 | 1.9361 | 0.7579 | 1.6528 | 1.0863 | 0.8968 | 1.3635 | 1.7766 | 0.9752 | 0.5086 |
| C09 | 0 | 2.1121 | 2.6734 | 1.2361 | 2.1579 | 0.6528 | 0.4863 | 0.5969 | 1.5623 | 2.5749 | 2.2733 | 1.3065 |
| C10 | 0 | -0.488 | -1.5266 | 0.2361 | 1.7579 | -1.8472 | -0.6137 | -1.3032 | -1.6366 | -0.5235 | 0.7751 | 0.9085 |
| C11 | 0 | 1.012 | -2.7266 | -0.5639 | -0.4421 | -0.4472 | -1.6137 | -0.9032 | -0.4366 | -0.4235 | -1.125 | 1.3085 |
| C12 | 0 | 2.6121 | 1.6734 | 2.1361 | 0.4579 | 1.5528 | 2.2863 | 1.4969 | 1.5626 | 1.4753 | 1.0737 | 1.407 |
| C13 | 0 | -0.188 | -2.1266 | -0.4639 | -1.8421 | -0.8472 | -1.1137 | -1.2031 | -0.1372 | -0.4243 | 0.0741 | -0.9927 |
| C14 | 0 | -1.788 | -0.4266 | -0.5639 | 0.3579 | -1.8472 | -2.2137 | -2.2031 | -2.8371 | -2.0243 | -0.4259 | 0.6074 |
| C15 | 0 | -0.5879 | -1.6266 | -1.3639 | -0.6421 | -1.6472 | -0.4137 | -0.6031 | -0.1377 | 0.275 | 0.1733 | 0.8065 |
| C16 | 0 | 1.4121 | -0.7266 | 0.5361 | 1.2579 | 0.2528 | 1.0863 | 0.0969 | -0.7374 | -1.2247 | 0.0737 | 0.407 |
| T05 | 0 | 0.0569 | 2.6005 | 2.0449 | -0.5299 | 1.7375 | 1.9806 | 1.3171 | 2.8189 | 1.4636 | 0.8851 | 1.1637 |
| T08 | 0 | 1.4645 | 0.505 | 0.9464 | -0.1278 | -0.3651 | 0.8796 | 0.4205 | -0.4558 | -0.2395 | 0.669 | 0.1216 |
| T11 | 0 | -0.0392 | -0.1972 | -1.5543 | 1.3712 | 0.8362 | 0.5801 | 0.3189 | 0.8803 | 0.0104 | 1.6252 | -0.0097 |
| T13 | 0 | 0.9544 | 0.399 | 1.6445 | 0.6695 | 1.3383 | 1.1809 | 2.716 | -0.6564 | 0.1977 | 0.6234 | 0.5105 |
| T14 | 0 | -0.2489 | -1.303 | -1.1562 | -2.0314 | -0.1605 | -2.4187 | -0.4855 | -0.4235 | -1.3571 | -0.8257 | -1.8271 |
| T15 | 0 | -1.5612 | -0.1105 | -1.7586 | -1.9348 | -0.1563 | -0.2171 | -1.4911 | -1.1016 | -0.889 | -0.6363 | 0.2048 |
| dY, mm (positive downstream) |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | 2.2562 | -0.5793 | 2.2844 | 0.0577 | 1.8361 | 1.522 | 1.6404 | 2.2141 | 0.5784 | 0.2249 | 0.9159 |
| C02 | 0 | 1.234 | -0.1927 | 1.38 | -0.5484 | 1.1437 | -0.5752 | 1.1304 | 0.1341 | 0.9819 | -0.9335 | 0.1343 |
| C03 | 0 | 2.1116 | 0.4938 | 1.2756 | 1.7456 | 2.4513 | 2.1276 | 1.8203 | 0.4551 | -0.9135 | -0.2906 | 3.0543 |
| C04 | 0 | 3.4903 | -0.4191 | 1.8714 | -0.6602 | 1.3586 | 2.4303 | 3.0107 | -0.7342 | 3.8771 | 1.2365 | 3.3548 |
| C05 | 0 | 3.9683 | 0.0676 | 3.867 | 0.2338 | 2.9661 | -0.0669 | 3.7007 | 1.3842 | 4.0782 | 0.8755 | 4.1699 |
| C06 | 0 | 1.1465 | 0.4545 | 1.9627 | -1.1722 | 2.4736 | -1.1641 | 2.6909 | -1.0001 | 2.0756 | -1.1898 | 2.4799 |
| C07 | 0 | 4.325 | 0.9415 | 3.6584 | -1.078 | 4.0809 | 1.8386 | 5.1812 | 0.9123 | 3.0684 | 0.7399 | 5.9837 |
| C08 | 0 | 4.4031 | 0.0283 | 3.9541 | -0.784 | 4.4884 | 1.7414 | 2.1713 | 1.4287 | 2.867 | -0.6241 | 5.8951 |
| C09 | 0 | 6.4815 | 1.1153 | 5.4498 | -0.1898 | 4.4958 | -0.1558 | 3.7615 | 0.0429 | 4.4622 | 1.4083 | 4.0022 |
| C10 | 0 | 5.8587 | 2.7016 | 5.8453 | 1.704 | 5.2035 | 1.347 | 4.6513 | 2.7678 | 4.4724 | 0.6575 | 5.9299 |
| C11 | 0 | 4.1379 | 1.189 | 4.1412 | 0.5983 | 4.1106 | 0.6497 | 4.0419 | 1.5732 | 2.7556 | 0.0763 | 3.5203 |
| C12 | 0 | 3.5153 | 0.3754 | 3.6367 | 1.4922 | 2.5184 | 0.3525 | 2.5317 | -1.3032 | 4.464 | 1.2234 | 3.2454 |
| C13 | 0 | 3.5943 | -0.2373 | 3.6326 | -2.0136 | 3.7256 | -0.4448 | 3.1222 | 4.1051 | 5.2512 | 5.7467 | 12.2413 |
| C14 | 0 | 0.9725 | -0.7505 | 2.6282 | -0.5195 | 1.733 | 0.458 | 2.5123 | 5.2208 | 9.2487 | 8.9816 | 14.0515 |
| C15 | 0 | 2.9499 | 2.8359 | 4.1238 | 0.3744 | 2.5407 | 1.5609 | 2.8022 | 2.6441 | 2.3565 | 1.7281 | 4.4758 |
| C16 | 0 | 1.9285 | 0.323 | 2.4195 | 0.8685 | 2.148 | 1.2636 | 2.2925 | 0.5557 | 0.9483 | 0.6566 | 1.8781 |
| T05 | 0 | -1.1322 | -1.7327 | -0.0331 | 0.8336 | -2.1337 | 0.1332 | -2.3995 | -0.7109 | -0.6151 | -1.217 | -1.5208 |
| T08 | 0 | 1.8038 | 1.6287 | 1.3542 | 2.4162 | 2.2882 | 1.6413 | 2.0716 | 0.8222 | 1.6579 | 1.5658 | 0.5828 |
| T11 | 0 | 0.8366 | 0.9882 | 1.2409 | 1.1979 | 0.0111 | 2.4499 | 0.1413 | 0.7868 | 0.9743 | 0.1974 | 0.2461 |
| T13 | 0 | -0.7068 | 1.262 | -0.4677 | 0.2861 | 1.9259 | 1.7554 | 1.4217 | 4.3159 | 4.766 | 6.1634 | 9.4618 |
| T14 | 0 | 0.8714 | 2.3489 | 2.128 | 0.1802 | -0.2666 | 1.7581 | -0.4881 | 3.3311 | 7.6628 | 10.9975 | 11.4709 |
| T15 | 0 | 0.1509 | 0.1365 | 2.024 | -1.8254 | -0.0596 | 0.1607 | 0.1026 | 0.4345 | 2.4432 | 0.5132 | 0.6575 |
| Resultant, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | 2.2745 | 1.1788 | 3.7421 | 1.6431 | 2.5345 | 1.5262 | 1.6437 | 2.5867 | 1.6306 | 0.2842 | 1.3509 |
| C02 | 0 | 1.3009 | 0.6556 | 1.4 | 1.3577 | 1.7672 | 0.5754 | 1.1485 | 3.2393 | 1.0516 | 1.1819 | 0.5093 |
| C03 | 0 | 2.3416 | 0.8785 | 1.5822 | 1.7788 | 2.4928 | 2.4862 | 1.9896 | 1.3178 | 2.1295 | 0.6894 | 3.0793 |
| C04 | 0 | 3.6341 | 1.246 | 2.5526 | 0.6628 | 1.9891 | 3.406 | 3.727 | 0.9894 | 4.2646 | 2.4153 | 3.5331 |
| C05 | 0 | 3.9683 | 0.0998 | 3.8672 | 0.2408 | 3.2601 | 1.3879 | 3.7339 | 1.6311 | 4.1002 | 1.105 | 4.1802 |
| C06 | 0 | 1.8188 | 1.8307 | 2.2678 | 1.1828 | 2.8193 | 1.1673 | 2.7375 | 1.7724 | 3.2311 | 1.4768 | 2.641 |
| C07 | 0 | 5.1049 | 1.0129 | 3.8023 | 1.5104 | 4.9226 | 3.1733 | 5.3662 | 2.1649 | 3.22 | 2.7753 | 6.5275 |
| C08 | 0 | 4.7242 | 1.5736 | 4.4026 | 1.0904 | 4.783 | 2.0524 | 2.3492 | 1.9749 | 3.3728 | 1.1578 | 5.917 |

… (14 more rows in the original file)

**Sheet: Disp\_ft**

| Horizontal displacement since F20, three-pillar datum, US survey ft |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From sheet Calc, columns X, Y, AA. Yellow: above Level 1 (0.025 ft). Red: above Level 2 (0.035 ft). |   |   |   |   |   |   |   |   |   |   |   |   |
| dX, ft (positive toward right bank) |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | -0.0009 | -0.0034 | -0.0097 | -0.0054 | -0.0057 | -0.0004 | -0.0003 | -0.0044 | -0.005 | 0.0006 | -0.0033 |
| C02 | 0 | 0.0014 | -0.0021 | 0.0008 | -0.0041 | -0.0044 | -0 | -0.0007 | -0.0106 | 0.0012 | -0.0024 | -0.0016 |
| C03 | 0 | 0.0033 | -0.0024 | 0.0031 | -0.0011 | 0.0015 | 0.0042 | -0.0026 | -0.0041 | -0.0063 | -0.0021 | -0.0013 |
| C04 | 0 | 0.0033 | 0.0038 | 0.0057 | 0.0002 | 0.0048 | 0.0078 | 0.0072 | 0.0022 | 0.0058 | 0.0068 | 0.0036 |
| C05 | 0 | 0 | 0.0002 | 0.0001 | 0.0002 | 0.0044 | 0.0045 | 0.0016 | 0.0028 | -0.0014 | 0.0022 | -0.001 |
| C06 | 0 | 0.0046 | 0.0058 | 0.0037 | 0.0005 | 0.0044 | 0.0003 | -0.0017 | 0.0048 | 0.0081 | 0.0029 | 0.003 |
| C07 | 0 | 0.0089 | 0.0012 | 0.0034 | 0.0035 | 0.009 | 0.0085 | 0.0046 | 0.0064 | 0.0032 | 0.0088 | 0.0086 |
| C08 | 0 | 0.0056 | 0.0052 | 0.0064 | 0.0025 | 0.0054 | 0.0036 | 0.0029 | 0.0045 | 0.0058 | 0.0032 | 0.0017 |
| C09 | 0 | 0.0069 | 0.0088 | 0.0041 | 0.0071 | 0.0021 | 0.0016 | 0.002 | 0.0051 | 0.0084 | 0.0075 | 0.0043 |
| C10 | 0 | -0.0016 | -0.005 | 0.0008 | 0.0058 | -0.0061 | -0.002 | -0.0043 | -0.0054 | -0.0017 | 0.0025 | 0.003 |
| C11 | 0 | 0.0033 | -0.0089 | -0.0019 | -0.0015 | -0.0015 | -0.0053 | -0.003 | -0.0014 | -0.0014 | -0.0037 | 0.0043 |
| C12 | 0 | 0.0086 | 0.0055 | 0.007 | 0.0015 | 0.0051 | 0.0075 | 0.0049 | 0.0051 | 0.0048 | 0.0035 | 0.0046 |
| C13 | 0 | -0.0006 | -0.007 | -0.0015 | -0.006 | -0.0028 | -0.0037 | -0.0039 | -0.0005 | -0.0014 | 0.0002 | -0.0033 |
| C14 | 0 | -0.0059 | -0.0014 | -0.0019 | 0.0012 | -0.0061 | -0.0073 | -0.0072 | -0.0093 | -0.0066 | -0.0014 | 0.002 |
| C15 | 0 | -0.0019 | -0.0053 | -0.0045 | -0.0021 | -0.0054 | -0.0014 | -0.002 | -0.0005 | 0.0009 | 0.0006 | 0.0026 |
| C16 | 0 | 0.0046 | -0.0024 | 0.0018 | 0.0041 | 0.0008 | 0.0036 | 0.0003 | -0.0024 | -0.004 | 0.0002 | 0.0013 |
| T05 | 0 | 0.0002 | 0.0085 | 0.0067 | -0.0017 | 0.0057 | 0.0065 | 0.0043 | 0.0092 | 0.0048 | 0.0029 | 0.0038 |
| T08 | 0 | 0.0048 | 0.0017 | 0.0031 | -0.0004 | -0.0012 | 0.0029 | 0.0014 | -0.0015 | -0.0008 | 0.0022 | 0.0004 |
| T11 | 0 | -0.0001 | -0.0006 | -0.0051 | 0.0045 | 0.0027 | 0.0019 | 0.001 | 0.0029 | 0 | 0.0053 | -0 |
| T13 | 0 | 0.0031 | 0.0013 | 0.0054 | 0.0022 | 0.0044 | 0.0039 | 0.0089 | -0.0022 | 0.0006 | 0.002 | 0.0017 |
| T14 | 0 | -0.0008 | -0.0043 | -0.0038 | -0.0067 | -0.0005 | -0.0079 | -0.0016 | -0.0014 | -0.0045 | -0.0027 | -0.006 |
| T15 | 0 | -0.0051 | -0.0004 | -0.0058 | -0.0063 | -0.0005 | -0.0007 | -0.0049 | -0.0036 | -0.0029 | -0.0021 | 0.0007 |
| dY, ft (positive downstream) |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | 0.0074 | -0.0019 | 0.0075 | 0.0002 | 0.006 | 0.005 | 0.0054 | 0.0073 | 0.0019 | 0.0007 | 0.003 |
| C02 | 0 | 0.004 | -0.0006 | 0.0045 | -0.0018 | 0.0038 | -0.0019 | 0.0037 | 0.0004 | 0.0032 | -0.0031 | 0.0004 |
| C03 | 0 | 0.0069 | 0.0016 | 0.0042 | 0.0057 | 0.008 | 0.007 | 0.006 | 0.0015 | -0.003 | -0.001 | 0.01 |
| C04 | 0 | 0.0115 | -0.0014 | 0.0061 | -0.0022 | 0.0045 | 0.008 | 0.0099 | -0.0024 | 0.0127 | 0.0041 | 0.011 |
| C05 | 0 | 0.013 | 0.0002 | 0.0127 | 0.0008 | 0.0097 | -0.0002 | 0.0121 | 0.0045 | 0.0134 | 0.0029 | 0.0137 |
| C06 | 0 | 0.0038 | 0.0015 | 0.0064 | -0.0038 | 0.0081 | -0.0038 | 0.0088 | -0.0033 | 0.0068 | -0.0039 | 0.0081 |
| C07 | 0 | 0.0142 | 0.0031 | 0.012 | -0.0035 | 0.0134 | 0.006 | 0.017 | 0.003 | 0.0101 | 0.0024 | 0.0196 |
| C08 | 0 | 0.0144 | 0.0001 | 0.013 | -0.0026 | 0.0147 | 0.0057 | 0.0071 | 0.0047 | 0.0094 | -0.002 | 0.0193 |
| C09 | 0 | 0.0213 | 0.0037 | 0.0179 | -0.0006 | 0.0147 | -0.0005 | 0.0123 | 0.0001 | 0.0146 | 0.0046 | 0.0131 |
| C10 | 0 | 0.0192 | 0.0089 | 0.0192 | 0.0056 | 0.0171 | 0.0044 | 0.0153 | 0.0091 | 0.0147 | 0.0022 | 0.0195 |
| C11 | 0 | 0.0136 | 0.0039 | 0.0136 | 0.002 | 0.0135 | 0.0021 | 0.0133 | 0.0052 | 0.009 | 0.0003 | 0.0115 |
| C12 | 0 | 0.0115 | 0.0012 | 0.0119 | 0.0049 | 0.0083 | 0.0012 | 0.0083 | -0.0043 | 0.0146 | 0.004 | 0.0106 |
| C13 | 0 | 0.0118 | -0.0008 | 0.0119 | -0.0066 | 0.0122 | -0.0015 | 0.0102 | 0.0135 | 0.0172 | 0.0189 | 0.0402 |
| C14 | 0 | 0.0032 | -0.0025 | 0.0086 | -0.0017 | 0.0057 | 0.0015 | 0.0082 | 0.0171 | 0.0303 | 0.0295 | 0.0461 |
| C15 | 0 | 0.0097 | 0.0093 | 0.0135 | 0.0012 | 0.0083 | 0.0051 | 0.0092 | 0.0087 | 0.0077 | 0.0057 | 0.0147 |
| C16 | 0 | 0.0063 | 0.0011 | 0.0079 | 0.0028 | 0.007 | 0.0041 | 0.0075 | 0.0018 | 0.0031 | 0.0022 | 0.0062 |
| T05 | 0 | -0.0037 | -0.0057 | -0.0001 | 0.0027 | -0.007 | 0.0004 | -0.0079 | -0.0023 | -0.002 | -0.004 | -0.005 |
| T08 | 0 | 0.0059 | 0.0053 | 0.0044 | 0.0079 | 0.0075 | 0.0054 | 0.0068 | 0.0027 | 0.0054 | 0.0051 | 0.0019 |
| T11 | 0 | 0.0027 | 0.0032 | 0.0041 | 0.0039 | 0 | 0.008 | 0.0005 | 0.0026 | 0.0032 | 0.0006 | 0.0008 |
| T13 | 0 | -0.0023 | 0.0041 | -0.0015 | 0.0009 | 0.0063 | 0.0058 | 0.0047 | 0.0142 | 0.0156 | 0.0202 | 0.031 |
| T14 | 0 | 0.0029 | 0.0077 | 0.007 | 0.0006 | -0.0009 | 0.0058 | -0.0016 | 0.0109 | 0.0251 | 0.0361 | 0.0376 |
| T15 | 0 | 0.0005 | 0.0004 | 0.0066 | -0.006 | -0.0002 | 0.0005 | 0.0003 | 0.0014 | 0.008 | 0.0017 | 0.0022 |
| Resultant, ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | 0.0075 | 0.0039 | 0.0123 | 0.0054 | 0.0083 | 0.005 | 0.0054 | 0.0085 | 0.0053 | 0.0009 | 0.0044 |
| C02 | 0 | 0.0043 | 0.0022 | 0.0046 | 0.0045 | 0.0058 | 0.0019 | 0.0038 | 0.0106 | 0.0035 | 0.0039 | 0.0017 |
| C03 | 0 | 0.0077 | 0.0029 | 0.0052 | 0.0058 | 0.0082 | 0.0082 | 0.0065 | 0.0043 | 0.007 | 0.0023 | 0.0101 |
| C04 | 0 | 0.0119 | 0.0041 | 0.0084 | 0.0022 | 0.0065 | 0.0112 | 0.0122 | 0.0032 | 0.014 | 0.0079 | 0.0116 |
| C05 | 0 | 0.013 | 0.0003 | 0.0127 | 0.0008 | 0.0107 | 0.0046 | 0.0123 | 0.0054 | 0.0135 | 0.0036 | 0.0137 |
| C06 | 0 | 0.006 | 0.006 | 0.0074 | 0.0039 | 0.0092 | 0.0038 | 0.009 | 0.0058 | 0.0106 | 0.0048 | 0.0087 |
| C07 | 0 | 0.0167 | 0.0033 | 0.0125 | 0.005 | 0.0162 | 0.0104 | 0.0176 | 0.0071 | 0.0106 | 0.0091 | 0.0214 |
| C08 | 0 | 0.0155 | 0.0052 | 0.0144 | 0.0036 | 0.0157 | 0.0067 | 0.0077 | 0.0065 | 0.0111 | 0.0038 | 0.0194 |

… (14 more rows in the original file)

**Sheet: Disp\_plan65**

| Horizontal displacement since F20, plan datum (Section 6.5, RP-1 to RP-3 azimuth held), mm |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For comparison with earlier reports only. F24, S25, F25 and S26 are turned by the movement of RP-3 and should not be used for threshold checks. C07 bracket correction applied. |   |   |   |   |   |   |   |   |   |   |   |   |
| dX, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | -0.6 | -0.9 | -3.3 | -1.8 | -2 | -0.5 | 0.1 | -1.8 | -2.2 | -0.7 | -2.1 |
| C02 | 0 | 0.1 | -0.5 | -0.1 | -1.4 | -1.6 | -0.4 | 0 | -3.7 | -0.3 | -1.6 | -1.6 |
| C03 | 0 | 0.7 | -0.6 | 0.6 | -0.5 | 0.2 | 0.9 | -0.6 | -1.7 | -2.6 | -1.5 | -1.5 |
| C04 | 0 | 0.7 | 1.3 | 1.4 | -0.1 | 1.2 | 2 | 2.4 | 0.2 | 1.1 | 1.2 | 0 |
| C05 | 0 | -0.3 | 0.2 | -0.3 | -0.1 | 1.1 | 1 | 0.7 | 0.4 | -1.1 | -0.2 | -1.4 |
| C06 | 0 | 1.1 | 1.9 | 0.8 | 0 | 1.1 | -0.3 | -0.3 | 1 | 1.8 | 0 | -0.2 |
| C07 | 0 | 2.4 | 0.5 | 0.7 | 0.9 | 2.5 | 2.2 | 1.6 | 1.5 | 0.3 | 1.8 | 1.5 |
| C08 | 0 | 1.4 | 1.7 | 1.6 | 0.6 | 1.4 | 0.7 | 1.1 | 0.9 | 1.1 | 0.1 | -0.6 |
| C09 | 0 | 1.8 | 2.8 | 0.9 | 2 | 0.4 | 0.1 | 0.8 | 1.1 | 1.9 | 1.4 | 0.2 |
| C10 | 0 | -0.8 | -1.4 | -0.1 | 1.6 | -2.1 | -1 | -1.1 | -2.1 | -1.2 | -0.1 | -0.2 |
| C11 | 0 | 0.7 | -2.6 | -0.9 | -0.6 | -0.7 | -2 | -0.7 | -0.9 | -1.1 | -2 | 0.2 |
| C12 | 0 | 2.3 | 1.8 | 1.8 | 0.3 | 1.3 | 1.9 | 1.7 | 1.1 | 0.8 | 0.2 | 0.3 |
| C13 | 0 | -0.5 | -2 | -0.8 | -2 | -1.1 | -1.5 | -1 | -0.6 | -1.1 | -0.8 | -2.1 |
| C14 | 0 | -2.1 | -0.3 | -0.9 | 0.2 | -2.1 | -2.6 | -2 | -3.3 | -2.7 | -1.3 | -0.5 |
| C15 | 0 | -0.9 | -1.5 | -1.7 | -0.8 | -1.9 | -0.8 | -0.4 | -0.6 | -0.4 | -0.7 | -0.3 |
| C16 | 0 | 1.1 | -0.6 | 0.2 | 1.1 | 0 | 0.7 | 0.3 | -1.2 | -1.9 | -0.8 | -0.7 |
| T05 | 0 | -0.3 | 2.7 | 1.7 | -0.7 | 1.5 | 1.6 | 1.5 | 2.8 | 1.4 | 0.7 | 0.9 |
| T08 | 0 | 1.1 | 0.6 | 0.6 | -0.3 | -0.6 | 0.5 | 0.6 | -0.4 | -0.2 | 0.6 | 0 |
| T11 | 0 | -0.4 | -0.1 | -1.9 | 1.2 | 0.6 | 0.2 | 0.5 | 0.9 | 0 | 1.5 | -0.2 |
| T13 | 0 | 0.6 | 0.5 | 1.3 | 0.5 | 1.1 | 0.8 | 2.9 | -0.7 | 0.1 | 0.4 | 0.2 |
| T14 | 0 | -0.6 | -1.2 | -1.5 | -2.2 | -0.4 | -2.8 | -0.3 | -0.5 | -1.5 | -1.1 | -2.2 |
| T15 | 0 | -1.9 | 0 | -2.1 | -2.1 | -0.4 | -0.6 | -1.3 | -1.3 | -1.2 | -1.1 | -0.4 |
| dY, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | 0 | 2.4 | -0.4 | 2.6 | 0.1 | 1.9 | 1.4 | 1.7 | 1.4 | -0.7 | -1.5 | -1.1 |
| C02 | 0 | 1.4 | 0 | 1.7 | -0.5 | 1.2 | -0.7 | 1.2 | -0.9 | -0.6 | -3 | -2.3 |
| C03 | 0 | 2.3 | 0.7 | 1.6 | 1.8 | 2.5 | 2 | 1.9 | -0.8 | -2.8 | -2.7 | 0.2 |
| C04 | 0 | 3.7 | -0.2 | 2.2 | -0.6 | 1.4 | 2.3 | 3.1 | -2.2 | 1.7 | -1.5 | 0.1 |
| C05 | 0 | 4.2 | 0.3 | 4.2 | 0.3 | 3 | -0.2 | 3.8 | -0.3 | 1.6 | -2.2 | 0.5 |
| C06 | 0 | 1.4 | 0.7 | 2.3 | -1.1 | 2.5 | -1.3 | 2.8 | -2.9 | -0.7 | -4.6 | -1.6 |
| C07 | 0 | 4.6 | 1.2 | 4 | -1 | 4.1 | 1.7 | 5.3 | -1.2 | 0 | -3 | 1.5 |
| C08 | 0 | 4.7 | 0.3 | 4.3 | -0.7 | 4.5 | 1.6 | 2.3 | -0.9 | -0.5 | -4.7 | 1 |
| C09 | 0 | 6.8 | 1.4 | 5.8 | -0.1 | 4.5 | -0.3 | 3.9 | -2.5 | 0.8 | -3 | -1.3 |
| C10 | 0 | 6.2 | 3 | 6.2 | 1.8 | 5.2 | 1.2 | 4.8 | 0 | 0.5 | -4.1 | 0.2 |
| C11 | 0 | 4.5 | 1.5 | 4.5 | 0.7 | 4.1 | 0.5 | 4.2 | -1.4 | -1.5 | -5 | -2.6 |
| C12 | 0 | 3.9 | 0.7 | 4 | 1.6 | 2.5 | 0.2 | 2.7 | -4.5 | -0.1 | -4.2 | -3.3 |
| C13 | 0 | 4 | 0.1 | 4 | -1.9 | 3.7 | -0.6 | 3.3 | 0.7 | 0.4 | 0 | 5.3 |
| C14 | 0 | 1.4 | -0.4 | 3 | -0.4 | 1.7 | 0.3 | 2.7 | 1.6 | 4.1 | 2.9 | 6.7 |
| C15 | 0 | 3.4 | 3.2 | 4.5 | 0.5 | 2.5 | 1.4 | 3 | -1.2 | -3.1 | -4.7 | -3.3 |
| C16 | 0 | 2.4 | 0.7 | 2.8 | 1 | 2.1 | 1.1 | 2.5 | -3.5 | -4.8 | -6.1 | -6.3 |
| T05 | 0 | -0.9 | -1.5 | 0.3 | 0.9 | -2.1 | 0 | -2.3 | -2.4 | -3.1 | -4.3 | -5.2 |
| T08 | 0 | 2.1 | 1.9 | 1.7 | 2.5 | 2.3 | 1.5 | 2.2 | -1.5 | -1.7 | -2.5 | -4.3 |
| T11 | 0 | 1.2 | 1.3 | 1.6 | 1.3 | 0 | 2.3 | 0.3 | -2.2 | -3.3 | -4.9 | -5.9 |
| T13 | 0 | -0.3 | 1.6 | -0.1 | 0.4 | 1.9 | 1.6 | 1.6 | 0.9 | -0.1 | 0.4 | 2.5 |
| T14 | 0 | 1.3 | 2.7 | 2.5 | 0.3 | -0.3 | 1.6 | -0.3 | -0.3 | 2.5 | 4.9 | 4.1 |
| T15 | 0 | 0.6 | 0.5 | 2.4 | -1.7 | -0.1 | 0 | 0.3 | -3.4 | -3 | -5.9 | -7.1 |

**Sheet: Levels**

| Crest levels: elevations, change since F20, and temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Elevations as reduced, US survey ft, NAVD 88, LN-A held. LN-B is the check at the far end of the line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temperature fit: dZ = coefficient × (concrete temperature minus F20 concrete temperature), least squares through zero at F20, all twelve surveys. Concrete expands about 10 parts per million per °C, which is what the fitted column shows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elevation ft | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |   |   |   |
| C01 | 812.05 | 812.045 | 812.049 | 812.046 | 812.052 | 812.047 | 812.05 | 812.047 | 812.051 | 812.046 | 812.05 | 812.046 |   |   |   |
| C02 | 812.017 | 812.011 | 812.017 | 812.009 | 812.018 | 812.011 | 812.017 | 812.011 | 812.018 | 812.01 | 812.017 | 812.009 |   |   |   |
| C03 | 812.03 | 812.019 | 812.03 | 812.019 | 812.03 | 812.022 | 812.031 | 812.02 | 812.032 | 812.023 | 812.031 | 812.018 |   |   |   |
| C04 | 811.957 | 811.944 | 811.955 | 811.945 | 811.957 | 811.944 | 811.955 | 811.944 | 811.958 | 811.946 | 811.957 | 811.942 |   |   |   |
| C05 | 811.951 | 811.935 | 811.951 | 811.935 | 811.951 | 811.936 | 811.949 | 811.934 | 811.95 | 811.936 | 811.95 | 811.932 |   |   |   |
| C06 | 812.035 | 812.017 | 812.034 | 812.017 | 812.035 | 812.018 | 812.034 | 812.018 | 812.033 | 812.019 | 812.034 | 812.014 |   |   |   |
| C07 | 811.979 | 811.961 | 811.979 | 811.962 | 811.981 | 811.962 | 811.979 | 811.962 | 811.979 | 811.962 | 811.978 | 811.958 |   |   |   |
| C08 | 812.005 | 811.986 | 812.003 | 811.988 | 812.005 | 811.987 | 812.003 | 811.987 | 812.003 | 811.988 | 812.003 | 811.985 |   |   |   |
| C09 | 811.969 | 811.95 | 811.967 | 811.953 | 811.97 | 811.952 | 811.969 | 811.95 | 811.969 | 811.952 | 811.968 | 811.948 |   |   |   |
| C10 | 812.005 | 811.988 | 812.004 | 811.988 | 812.006 | 811.989 | 812.005 | 811.987 | 812.004 | 811.99 | 812.004 | 811.984 |   |   |   |
| C11 | 811.988 | 811.969 | 811.986 | 811.971 | 811.988 | 811.972 | 811.988 | 811.972 | 811.987 | 811.972 | 811.987 | 811.969 |   |   |   |
| C12 | 812.026 | 812.012 | 812.025 | 812.012 | 812.026 | 812.012 | 812.025 | 812.008 | 812.025 | 812.013 | 812.025 | 812.008 |   |   |   |
| C13 | 812.04 | 812.025 | 812.04 | 812.025 | 812.041 | 812.027 | 812.041 | 812.027 | 812.04 | 812.028 | 812.038 | 812.022 |   |   |   |
| C14 | 812.011 | 811.997 | 812.011 | 811.998 | 812.011 | 811.999 | 812.01 | 811.995 | 812.01 | 811.997 | 812.009 | 811.993 |   |   |   |
| C15 | 811.976 | 811.965 | 811.975 | 811.966 | 811.975 | 811.968 | 811.975 | 811.966 | 811.976 | 811.966 | 811.976 | 811.964 |   |   |   |
| C16 | 811.974 | 811.969 | 811.973 | 811.969 | 811.974 | 811.968 | 811.972 | 811.966 | 811.975 | 811.969 | 811.974 | 811.967 |   |   |   |
| LN-A | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 | 818.413 |   |   |   |
| LN-B | 815.906 | 815.905 | 815.906 | 815.909 | 815.908 | 815.908 | 815.906 | 815.907 | 815.907 | 815.908 | 815.905 | 815.906 |   |   |   |
| dZ ft | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |   |   |   |
| C01 | 0 | -0.0048 | -0.0016 | -0.0041 | 0.0016 | -0.0031 | -0.0003 | -0.0036 | 0.001 | -0.004 | -0.0007 | -0.0046 |   |   |   |
| C02 | 0 | -0.0056 | 0 | -0.008 | 0.0005 | -0.0065 | -0.0003 | -0.0059 | 0.0008 | -0.0066 | 0.0001 | -0.0079 |   |   |   |
| C03 | 0 | -0.0111 | -0.0005 | -0.0112 | 0 | -0.0083 | 0.0005 | -0.0101 | 0.0016 | -0.0078 | 0.001 | -0.0126 |   |   |   |
| C04 | 0 | -0.0129 | -0.0014 | -0.0116 | 0.0008 | -0.0126 | -0.0018 | -0.0125 | 0.0016 | -0.0106 | 0.0001 | -0.0149 |   |   |   |
| C05 | 0 | -0.0153 | 0.0003 | -0.0152 | 0.0002 | -0.0149 | -0.0016 | -0.0163 | -0.0005 | -0.0149 | -0.0008 | -0.0183 |   |   |   |
| C06 | 0 | -0.0172 | -0.0006 | -0.0172 | 0.0002 | -0.0168 | -0.0006 | -0.0167 | -0.0016 | -0.0161 | -0.001 | -0.021 |   |   |   |
| C07 | 0 | -0.0178 | -0.0005 | -0.0168 | 0.0017 | -0.0174 | -0.0005 | -0.0174 | -0.0004 | -0.0172 | -0.0013 | -0.0214 |   |   |   |
| C08 | 0 | -0.0184 | -0.0016 | -0.0165 | 0 | -0.0174 | -0.0021 | -0.0179 | -0.0016 | -0.0169 | -0.0024 | -0.0203 |   |   |   |
| C09 | 0 | -0.0186 | -0.0018 | -0.0162 | 0.0015 | -0.0165 | 0.0001 | -0.019 | 0.0002 | -0.0169 | -0.0008 | -0.0212 |   |   |   |
| C10 | 0 | -0.0178 | -0.0011 | -0.0171 | 0.0004 | -0.0164 | -0.001 | -0.0188 | -0.0013 | -0.0158 | -0.0015 | -0.0219 |   |   |   |
| C11 | 0 | -0.0187 | -0.0018 | -0.0175 | 0.0002 | -0.016 | -0.0002 | -0.0163 | -0.0008 | -0.016 | -0.0007 | -0.0189 |   |   |   |
| C12 | 0 | -0.0139 | -0.0009 | -0.0141 | 0.0002 | -0.014 | -0.0009 | -0.0175 | -0.0011 | -0.0131 | -0.0006 | -0.0182 |   |   |   |
| C13 | 0 | -0.0152 | -0.0002 | -0.015 | 0.0004 | -0.0138 | 0.0007 | -0.0134 | -0.0004 | -0.0129 | -0.0022 | -0.0184 |   |   |   |
| C14 | 0 | -0.0139 | 0.0001 | -0.013 | 0.0004 | -0.0116 | -0.0011 | -0.0151 | -0.0001 | -0.0131 | -0.0013 | -0.0173 |   |   |   |
| C15 | 0 | -0.0103 | -0.0005 | -0.0098 | -0.0006 | -0.0074 | -0.001 | -0.0091 | 0.0002 | -0.0098 | 0.0001 | -0.0115 |   |   |   |
| C16 | 0 | -0.005 | -0.0004 | -0.0046 | 0.0007 | -0.0054 | -0.0019 | -0.0073 | 0.0014 | -0.0045 | 0.0004 | -0.0067 |   |   |   |
| LN-A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| LN-B | 0 | -0.001 | 0.0001 | 0.0024 | 0.0012 | 0.0016 | 0 | 0.0003 | 0.0002 | 0.0021 | -0.0011 | -0.0003 |   |   |   |
| Concrete °C | 19.4 | 8.6 | 18.9 | 8.9 | 19.6 | 9.3 | 19.1 | 8.4 | 19.3 | 9 | 18.8 | 6.7 |   |   |   |
| dZ mm | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 | Coefficient mm/°C | Height above foundation m | Expansion ppm/°C |
| C01 | 0 | -1.463 | -0.4877 | -1.2497 | 0.4877 | -0.9449 | -0.0914 | -1.0973 | 0.3048 | -1.2192 | -0.2134 | -1.4021 | 0.1132 | 12 | 9.4302 |
| C02 | 0 | -1.7069 | 0 | -2.4384 | 0.1524 | -1.9812 | -0.0914 | -1.7983 | 0.2438 | -2.0117 | 0.0305 | -2.4079 | 0.188 | 20 | 9.3978 |
| C03 | 0 | -3.3833 | -0.1524 | -3.4138 | 0 | -2.5298 | 0.1524 | -3.0785 | 0.4877 | -2.3774 | 0.3048 | -3.8405 | 0.2848 | 28 | 10.1721 |
| C04 | 0 | -3.9319 | -0.4267 | -3.5357 | 0.2438 | -3.8405 | -0.5486 | -3.81 | 0.4877 | -3.2309 | 0.0305 | -4.5415 | 0.3498 | 36 | 9.7181 |
| C05 | 0 | -4.6634 | 0.0914 | -4.633 | 0.061 | -4.5415 | -0.4877 | -4.9682 | -0.1524 | -4.5415 | -0.2438 | -5.5779 | 0.4414 | 43 | 10.2659 |
| C06 | 0 | -5.2426 | -0.1829 | -5.2426 | 0.061 | -5.1207 | -0.1829 | -5.0902 | -0.4877 | -4.9073 | -0.3048 | -6.4008 | 0.489 | 48 | 10.1865 |
| C07 | 0 | -5.4255 | -0.1524 | -5.1207 | 0.5182 | -5.3035 | -0.1524 | -5.3035 | -0.1219 | -5.2426 | -0.3962 | -6.5227 | 0.5029 | 50 | 10.057 |
| C08 | 0 | -5.6083 | -0.4877 | -5.0292 | 0 | -5.3035 | -0.6401 | -5.4559 | -0.4877 | -5.1511 | -0.7315 | -6.1875 | 0.5 | 50.3 | 9.9399 |
| C09 | 0 | -5.6693 | -0.5486 | -4.9378 | 0.4572 | -5.0292 | 0.0305 | -5.7912 | 0.061 | -5.1511 | -0.2438 | -6.4618 | 0.5051 | 50 | 10.1016 |
| C10 | 0 | -5.4255 | -0.3353 | -5.2121 | 0.1219 | -4.9987 | -0.3048 | -5.7303 | -0.3962 | -4.8158 | -0.4572 | -6.6751 | 0.5031 | 49 | 10.2678 |
| C11 | 0 | -5.6998 | -0.5486 | -5.334 | 0.061 | -4.8768 | -0.061 | -4.9682 | -0.2438 | -4.8768 | -0.2134 | -5.7607 | 0.4802 | 47 | 10.2175 |
| C12 | 0 | -4.2367 | -0.2743 | -4.2977 | 0.061 | -4.2672 | -0.2743 | -5.334 | -0.3353 | -3.9929 | -0.1829 | -5.5474 | 0.4236 | 44 | 9.6264 |
| C13 | 0 | -4.633 | -0.061 | -4.572 | 0.1219 | -4.2062 | 0.2134 | -4.0843 | -0.1219 | -3.9319 | -0.6706 | -5.6083 | 0.4138 | 41 | 10.0926 |
| C14 | 0 | -4.2367 | 0.0305 | -3.9624 | 0.1219 | -3.5357 | -0.3353 | -4.6025 | -0.0305 | -3.9929 | -0.3962 | -5.2731 | 0.3924 | 38 | 10.3255 |
| C15 | 0 | -3.1394 | -0.1524 | -2.987 | -0.1829 | -2.2555 | -0.3048 | -2.7737 | 0.061 | -2.987 | 0.0305 | -3.5052 | 0.2698 | 27 | 9.9909 |
| C16 | 0 | -1.524 | -0.1219 | -1.4021 | 0.2134 | -1.6459 | -0.5791 | -2.225 | 0.4267 | -1.3716 | 0.1219 | -2.0422 | 0.1564 | 15 | 10.4284 |
| LN-A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |

… (19 more rows and more columns in the original file)

**Sheet: Status**

| Threshold level at every survey |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Horizontal: resultant since F20, three-pillar datum. Vertical: size of dZ since F20. Levels from plan Section 6.7. |   |   |   |   |   |   |   |   |   |   |   |   |
| "L1" = above Level 1. "L2" = above Level 2. The last block shows what the plan datum would have given. |   |   |   |   |   |   |   |   |   |   |   |   |
| Horizontal, three-pillar datum |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | - | - | - | - | - | - | - | - | - | - | - | - |
| C02 | - | - | - | - | - | - | - | - | - | - | - | - |
| C03 | - | - | - | - | - | - | - | - | - | - | - | - |
| C04 | - | - | - | - | - | - | - | - | - | - | - | - |
| C05 | - | - | - | - | - | - | - | - | - | - | - | - |
| C06 | - | - | - | - | - | - | - | - | - | - | - | - |
| C07 | - | - | - | - | - | - | - | - | - | - | - | - |
| C08 | - | - | - | - | - | - | - | - | - | - | - | - |
| C09 | - | - | - | - | - | - | - | - | - | - | - | - |
| C10 | - | - | - | - | - | - | - | - | - | - | - | - |
| C11 | - | - | - | - | - | - | - | - | - | - | - | - |
| C12 | - | - | - | - | - | - | - | - | - | - | - | - |
| C13 | - | - | - | - | - | - | - | - | - | - | - | L2 |
| C14 | - | - | - | - | - | - | - | - | - | L1 | L1 | L2 |
| C15 | - | - | - | - | - | - | - | - | - | - | - | - |
| C16 | - | - | - | - | - | - | - | - | - | - | - | - |
| T05 | - | - | - | - | - | - | - | - | - | - | - | - |
| T08 | - | - | - | - | - | - | - | - | - | - | - | - |
| T11 | - | - | - | - | - | - | - | - | - | - | - | - |
| T13 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| T14 | - | - | - | - | - | - | - | - | - | L1 | L2 | L2 |
| T15 | - | - | - | - | - | - | - | - | - | - | - | - |
| Vertical |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | - | - | - | - | - | - | - | - | - | - | - | - |
| C02 | - | - | - | - | - | - | - | - | - | - | - | - |
| C03 | - | - | - | - | - | - | - | - | - | - | - | - |
| C04 | - | - | - | - | - | - | - | - | - | - | - | - |
| C05 | - | - | - | - | - | - | - | - | - | - | - | - |
| C06 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| C07 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| C08 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| C09 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| C10 | - | - | - | - | - | - | - | - | - | - | - | L1 |
| C11 | - | - | - | - | - | - | - | - | - | - | - | - |
| C12 | - | - | - | - | - | - | - | - | - | - | - | - |
| C13 | - | - | - | - | - | - | - | - | - | - | - | - |
| C14 | - | - | - | - | - | - | - | - | - | - | - | - |
| C15 | - | - | - | - | - | - | - | - | - | - | - | - |
| C16 | - | - | - | - | - | - | - | - | - | - | - | - |
| Horizontal, plan datum |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| C01 | - | - | - | - | - | - | - | - | - | - | - | - |
| C02 | - | - | - | - | - | - | - | - | - | - | - | - |
| C03 | - | - | - | - | - | - | - | - | - | - | - | - |
| C04 | - | - | - | - | - | - | - | - | - | - | - | - |
| C05 | - | - | - | - | - | - | - | - | - | - | - | - |
| C06 | - | - | - | - | - | - | - | - | - | - | - | - |
| C07 | - | - | - | - | - | - | - | - | - | - | - | - |
| C08 | - | - | - | - | - | - | - | - | - | - | - | - |
| C09 | - | - | - | - | - | - | - | - | - | - | - | - |
| C10 | - | - | - | - | - | - | - | - | - | - | - | - |
| C11 | - | - | - | - | - | - | - | - | - | - | - | - |
| C12 | - | - | - | - | - | - | - | - | - | - | - | - |
| C13 | - | - | - | - | - | - | - | - | - | - | - | - |

… (9 more rows in the original file)

**Sheet: Season**

| Movement with the seasonal part taken out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The crest leans downstream in cold weather and back in warm. Comparing a spring with earlier springs, and an autumn with earlier autumns, takes most of that out. All in mm, dY, three-pillar datum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spring reference = mean of S21, S22, S23, S24. Autumn reference = mean of F20, F21, F22, F23. Both sets were observed before the September 2024 flood. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Spring mean | Autumn mean | F24 change mm | S25 change mm | F25 change mm | S26 change mm | F24 change ft | S25 change ft | F25 change ft | S26 change ft |   |   |   |   |
| C01 | 2.0043 | 0.2501 | 1.964 | -1.4259 | -0.0252 | -1.0883 | 0.0064 | -0.0047 | -0.0001 | -0.0036 |   |   |   |   |
| C02 | 1.222 | -0.3291 | 0.4632 | -0.2401 | -0.6045 | -1.0877 | 0.0015 | -0.0008 | -0.002 | -0.0036 |   |   |   |   |
| C03 | 1.9147 | 1.0917 | -0.6367 | -2.8282 | -1.3823 | 1.1396 | -0.0021 | -0.0093 | -0.0045 | 0.0037 |   |   |   |   |
| C04 | 2.4327 | 0.3378 | -1.072 | 1.4443 | 0.8987 | 0.922 | -0.0035 | 0.0047 | 0.0029 | 0.003 |   |   |   |   |
| C05 | 3.6255 | 0.0586 | 1.3256 | 0.4527 | 0.8169 | 0.5444 | 0.0043 | 0.0015 | 0.0027 | 0.0018 |   |   |   |   |
| C06 | 2.0684 | -0.4704 | -0.5297 | 0.0072 | -0.7193 | 0.4115 | -0.0017 | 0 | -0.0024 | 0.0014 |   |   |   |   |
| C07 | 4.3114 | 0.4255 | 0.4867 | -1.2429 | 0.3144 | 1.6723 | 0.0016 | -0.0041 | 0.001 | 0.0055 |   |   |   |   |
| C08 | 3.7542 | 0.2464 | 1.1823 | -0.8873 | -0.8705 | 2.1409 | 0.0039 | -0.0029 | -0.0029 | 0.007 |   |   |   |   |
| C09 | 5.0471 | 0.1924 | -0.1495 | -0.5849 | 1.2159 | -1.045 | -0.0005 | -0.0019 | 0.004 | -0.0034 |   |   |   |   |
| C10 | 5.3897 | 1.4381 | 1.3297 | -0.9173 | -0.7806 | 0.5402 | 0.0044 | -0.003 | -0.0026 | 0.0018 |   |   |   |   |
| C11 | 4.1079 | 0.6093 | 0.9639 | -1.3523 | -0.533 | -0.5876 | 0.0032 | -0.0044 | -0.0017 | -0.0019 |   |   |   |   |
| C12 | 3.0505 | 0.555 | -1.8582 | 1.4135 | 0.6684 | 0.1949 | -0.0061 | 0.0046 | 0.0022 | 0.0006 |   |   |   |   |
| C13 | 3.5186 | -0.6739 | 4.7791 | 1.7326 | 6.4207 | 8.7227 | 0.0157 | 0.0057 | 0.0211 | 0.0286 |   |   |   |   |
| C14 | 1.9615 | -0.203 | 5.4238 | 7.2872 | 9.1846 | 12.09 | 0.0178 | 0.0239 | 0.0301 | 0.0397 |   |   |   |   |
| C15 | 3.1041 | 1.1928 | 1.4513 | -0.7477 | 0.5353 | 1.3716 | 0.0048 | -0.0025 | 0.0018 | 0.0045 |   |   |   |   |
| C16 | 2.1971 | 0.6138 | -0.0581 | -1.2489 | 0.0428 | -0.3191 | -0.0002 | -0.0041 | 0.0001 | -0.001 |   |   |   |   |
| T05 | -1.4246 | -0.1915 | -0.5195 | 0.8095 | -1.0256 | -0.0962 | -0.0017 | 0.0027 | -0.0034 | -0.0003 |   |   |   |   |
| T08 | 1.8794 | 1.4216 | -0.5994 | -0.2215 | 0.1442 | -1.2967 | -0.002 | -0.0007 | 0.0005 | -0.0043 |   |   |   |   |
| T11 | 0.5575 | 1.159 | -0.3722 | 0.4169 | -0.9616 | -0.3114 | -0.0012 | 0.0014 | -0.0032 | -0.001 |   |   |   |   |
| T13 | 0.5433 | 0.8259 | 3.49 | 4.2227 | 5.3375 | 8.9185 | 0.0115 | 0.0139 | 0.0175 | 0.0293 |   |   |   |   |
| T14 | 0.5612 | 1.0718 | 2.2593 | 7.1017 | 9.9257 | 10.9098 | 0.0074 | 0.0233 | 0.0326 | 0.0358 |   |   |   |   |
| T15 | 0.5545 | -0.382 | 0.8165 | 1.8888 | 0.8952 | 0.1031 | 0.0027 | 0.0062 | 0.0029 | 0.0003 |   |   |   |   |
| Check without any pillar: M13 and M14 against the straight line from M12 to M15 (crest prisms) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How far C13 and C14 lie downstream of the line joining C12 and C15, change since F20, mm. A turned or shifted datum moves all four together, so this number is the same in either datum. Plan datum values are used here on purpose. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 | S21-S24 mean | S26 minus that mean |
| C13 | 0 | 0.2609 | -1.4047 | -0.1609 | -3.1459 | 1.2 | -1.1862 | 0.5034 | 4.1378 | 1.4656 | 4.3609 | 8.6 | 0.4509 | 8.1491 |
| C14 | 0 | -2.1724 | -2.7379 | -1.3276 | -1.2793 | -0.8 | -0.6862 | -0.1966 | 3.9379 | 6.1655 | 7.4276 | 10 | -1.1241 | 11.1241 |

**Sheet: Pillars**

| Reference pillars: movement and the distances between them, all surveys |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Displacement since F20 in the three-pillar datum, mm, from Calc. RP-1, RP-2 and RP-4 define the datum, so they stay near zero. RP-3 and RP-5 are free. |   |   |   |   |   |   |   |   |   |   |   |   |
| Distances between pillars do not depend on the datum at all. |   |   |   |   |   |   |   |   |   |   |   |   |
| dX, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Pillar | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| RP-1 | 0 | 0.3667 | -0.0936 | 0.3469 | 0.1728 | 0.2342 | 0.3794 | -0.1785 | -0.0775 | -0.0694 | 0.0353 | 0.0802 |
| RP-2 | 0 | -0.3037 | -0.1948 | -0.2879 | -0.5375 | 0.1215 | -0.3625 | 0.0703 | 0.2616 | 0.0342 | -0.1262 | 0.0816 |
| RP-3 | 0 | 1.1166 | 0.9571 | 1.0963 | 0.2408 | 0.9488 | 0.6476 | 0.6344 | -3.3503 | -4.3791 | -5.2029 | -6.9203 |
| RP-4 | 0 | -0.063 | 0.2885 | -0.059 | 0.3647 | -0.3557 | -0.0169 | 0.1081 | -0.1841 | 0.0352 | 0.0908 | -0.1619 |
| RP-5 | 0 | 1.3235 | 0.0422 | 0.3571 | 4.2243 | 4.644 | 4.4087 | 4.5729 | 3.915 | 3.7363 | 4.6866 | 3.7109 |
| dY, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Pillar | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| RP-1 | 0 | -0.0323 | -0.1121 | -0.2935 | -0.012 | -0.102 | 0.1078 | -0.0092 | -0.289 | -0.2427 | 0.0126 | -0.081 |
| RP-2 | 0 | 0.2248 | 0.262 | 0.498 | 0.3764 | 0.0126 | 0.1133 | -0.0286 | 0.1357 | 0.243 | 0.0719 | 0.0264 |
| RP-3 | 0 | -0.4061 | -0.1581 | -0.1071 | -0.1681 | 0.394 | 0.2807 | 0.0317 | 4.9871 | 7.1842 | 8.1231 | 9.6089 |
| RP-4 | 0 | -0.1926 | -0.15 | -0.2044 | -0.3644 | 0.0894 | -0.2211 | 0.0378 | 0.1533 | -0.0004 | -0.0845 | 0.0546 |
| RP-5 | 0 | 0.8667 | 1.2064 | 0.8469 | -3.1939 | -3.6992 | -3.654 | -3.9451 | -3.6108 | -3.636 | -3.6645 | -3.7195 |
| Change in distance between pillars since F20, mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | F20 | S21 | F21 | S22 | F22 | S23 | F23 | S24 | F24 | S25 | F25 | S26 |
| RP-1 to RP-2 | 0 | 0.1683 | 0.3579 | 0.7029 | 0.2933 | 0.0992 | -0.0904 | 0.0129 | 0.465 | 0.495 | 0.038 | 0.1067 |
| RP-1 to RP-3 | 0 | 0.5383 | 0.9449 | 0.7616 | 0 | 0.8532 | 0.315 | 0.7616 | -0.8932 | -0.9849 | -1.5631 | -2.5479 |
| RP-1 to RP-4 | 0 | -0.4206 | 0.3836 | -0.41 | 0.2103 | -0.5992 | -0.3783 | 0.2837 | -0.1298 | 0.0917 | 0.0606 | -0.2489 |
| RP-1 to RP-5 | 0 | 1.2458 | 1.2243 | 1.008 | -0.8718 | -1.0666 | -1.3924 | -1.2021 | -1.0228 | -1.1746 | -1.0221 | -1.4736 |
| RP-2 to RP-3 | 0 | 1.4982 | 1.2016 | 1.4587 | 0.8505 | 0.7615 | 0.9741 | 0.5488 | -4.2919 | -5.3946 | -6.2154 | -8.3465 |
| RP-2 to RP-4 | 0 | 0.4358 | 0.632 | 0.5887 | 1.1636 | -0.4358 | 0.4746 | -0.0069 | -0.3761 | 0.1397 | 0.2675 | -0.216 |
| RP-2 to RP-5 | 0 | 1.6456 | 0.8017 | 0.7147 | 1.2166 | 0.9433 | 1.0935 | 0.7932 | 0.268 | 0.2171 | 1.1451 | 0.2503 |
| RP-3 to RP-4 | 0 | -0.1563 | 0.0242 | 0.153 | 0.1901 | 0.3673 | 0.5332 | 0.0193 | 4.6752 | 6.9628 | 7.9423 | 9.2166 |
| RP-3 to RP-5 | 0 | 0.8138 | 1.6277 | 1.2042 | -4.908 | -5.5142 | -5.4395 | -5.589 | -11.2529 | -13.4786 | -15.3804 | -17.0247 |
| RP-4 to RP-5 | 0 | 0.4083 | 1.3401 | 0.7933 | -4.1483 | -5.4864 | -4.929 | -5.448 | -5.1 | -4.8215 | -5.1323 | -5.0176 |

… (5 more sheets in the original file: GNSS, SetB, Uncertainty, Instr\_at\_survey, Instr\_monthly)

## LN-DEF-26-1\_S26\_survey\_report.docx

[Open the file](output/LN-DEF-26-1_S26_survey_report.docx) · Word document, 1.7 MB

**Deformation Survey Report, April 2026 (S26)**

Report LN-DEF-26-1. Draft for review and seal. Survey & Mapping, Bent Mountain Power & Light Company.  
To Frances Thomas, Chief Dam Safety Engineer. Copies: Hydro Licensing & Compliance; Instrumentation Engineer; Plant Manager.

#### 1. Summary

| **Two of the dam’s 16 blocks have moved downstream since the September 2024 flood, and they are still moving. The movement is above Level 2, the higher of the two alarm levels in the monitoring plan.** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**What moved.** Monolith 14, near the right abutment, has moved about 11 mm (7/16 inch). Monolith 13 beside it has moved about 9 mm (3/8 inch). These figures leave out the normal lean of the dam between summer and winter. With the lean included, the top of Monolith 14 is 14.1 mm (0.046 ft) downstream of where it was in October 2020. Level 2 is 0.035 ft. The joint meter beside Monolith 14 shows the movement continuing at about 5 mm (0.2 inch) a year. The other 14 blocks show no lasting movement.

**Why earlier reports did not show it.** The surveys are lined up on a concrete pillar, RP-3, that was assumed to be fixed. RP-3 stands on soil and has itself been sliding toward the river since some time between April and October 2024. That turned the results and hid more than half of the movement. This report uses the three pillars that have stayed still. Done the same way, the October 2025 survey was already at Level 2. The report for it said nothing was above Level 1, and it needs to be corrected.

**What backs it up.** A joint meter in the gallery, set aside as faulty since 2024, shows the same movement. Water pressure under Monolith 14 rose about 5 ft in the same flood and has stayed up.

| **What is needed**                                                                                                                | **Who**                           | **When**                         |
|-----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|----------------------------------|
| Send the written Level 2 notice the plan requires. A draft goes with this report.                                                 | Survey & Mapping                  | The day the result is known      |
| Decide whether to refill the pool on June 1. We recommend holding at about El 792 until the engineering evaluation has been made. | F. Thomas, with the Plant Manager | Before June 1                    |
| Start the engineering evaluation of Monoliths 13 and 14.                                                                          | F. Thomas                         | Now                              |
| Decide what FERC is told and when. The survey cannot be described as “consistent with prior years”.                               | F. Thomas, Licensing              | Now, not with the June 30 filing |
| Measure Monoliths 12 to 15 again.                                                                                                 | Survey & Mapping                  | Within 14 days of the notice     |

(picture: Bar chart of lasting downstream movement of the crest by block. Blocks 13 and 14 stand out at 9 and 12 mm.)

Lasting downstream movement at the crest of each block, April 2026. The base of Monolith 14 has moved 11 mm, and the report rounds the block as a whole to 11.

This is a survey report. It says what moved, by how much and since when. It does not say why, or what the movement means for the safety of the dam. Those are questions for the engineering evaluation.

##### 1.1 Threshold status

**Table 1.** Points above a threshold in April 2026, change since October 2020

| **Where**  | **Point** | **Quantity** | **mm** | **ft**  | **Level 1 / 2, ft** | **Status** | **Cause**                                   |
|------------|-----------|--------------|--------|---------|---------------------|------------|---------------------------------------------|
| Crest, M13 | C13       | Horizontal   | 12.3   | 0.0403  | 0.025 / 0.035       | Level 2    | Lasting movement downstream                 |
| Crest, M14 | C14       | Horizontal   | 14.1   | 0.0461  | 0.025 / 0.035       | Level 2    | Lasting movement downstream                 |
| Toe, M13   | T13       | Horizontal   | 9.5    | 0.0311  | 0.025 / 0.035       | Level 1    | Lasting movement downstream                 |
| Toe, M14   | T14       | Horizontal   | 11.6   | 0.0381  | 0.025 / 0.035       | Level 2    | Lasting movement downstream                 |
| Crest, M06 | C06       | Vertical     | −6.4   | −0.0210 | 0.020 / 0.035       | Level 1    | Cold concrete. Not settlement (Section 5.4) |
| Crest, M07 | C07       | Vertical     | −6.5   | −0.0214 | 0.020 / 0.035       | Level 1    | Cold concrete. Not settlement (Section 5.4) |
| Crest, M08 | C08       | Vertical     | −6.2   | −0.0203 | 0.020 / 0.035       | Level 1    | Cold concrete. Not settlement (Section 5.4) |
| Crest, M09 | C09       | Vertical     | −6.5   | −0.0212 | 0.020 / 0.035       | Level 1    | Cold concrete. Not settlement (Section 5.4) |
| Crest, M10 | C10       | Vertical     | −6.7   | −0.0219 | 0.020 / 0.035       | Level 1    | Cold concrete. Not settlement (Section 5.4) |

All other points are below Level 1. The horizontal figure is the resultant of dX and dY. The joint meter JM-14/15 is marked SUSPECT, so the plan keeps it out of this table. Its change is 0.441 in on April 14, against a Level 2 of 0.20 in (Section 6.1).

##### 1.2 Paragraph for the annual DSSMR

For Licensing to use in place of the sentence “consistent with prior years”. It should be read by the Chief Dam Safety Engineer before it goes out, and a sentence on the response should be added to it.

| The twelfth survey of the deformation network was made on April 13 to 16, 2026. Monoliths 13 and 14 exceed the Level 2 horizontal threshold of 0.035 ft. The largest displacement since the October 2020 baseline is 0.046 ft (14.1 mm) downstream, at the crest of Monolith 14. With seasonal movement removed, Monolith 14 has moved about 0.036 ft (11 mm) and Monolith 13 about 0.029 ft (9 mm) downstream since the flood of September 2024, and the movement is continuing. No lasting movement was found at the other fourteen monoliths. Crest levels at Monoliths 6 to 10 were slightly beyond the Level 1 vertical threshold because the concrete was unusually cold. No settlement was found. These results differ from those reported for the surveys of October 2024, April 2025 and October 2025. Those surveys were referred to a pillar that has since been found to be moving. Corrected results for all three are given in report LN-DEF-26-1. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 1.3 Terms used

- **Survey codes.** F is an October survey, S an April survey, followed by the year. F20, October 2020, is the baseline.

- **Signs.** dX is positive toward the right bank, dY positive downstream, dZ positive up. Left and right are as seen looking downstream.

- **Points.** C01 to C16 are the crest prisms, one on each monolith M01 to M16. T05, T08, T11, T13, T14 and T15 are prisms near the toe. RP-1 to RP-5 are the reference pillars.

- **Plan datum.** The survey lined up as Section 6.5 of the monitoring plan says: RP-1 held, direction RP-1 to RP-3 held.

- **Three-pillar datum.** The survey lined up on RP-1, RP-2 and RP-4 together. All displacements in this report are in this datum unless the table or figure says otherwise.

#### 2. Network, datum and reduction

##### 2.1 The network

A deformation survey measures the dam from points on the ground that are taken not to move. At Laurel Narrows these are five concrete pillars on the valley sides (Figure 1). From them a total station measures directions and distances to each other and to 22 prisms on the dam. A least squares adjustment turns the measurements into coordinates. The displacement of a prism is its coordinate now minus its coordinate in October 2020.

(picture: Plan of the dam, five reference pillars, the river and the access bench. RP-3 on the right bank has moved toward the river.)

**Figure 1.** Survey network. Outline, river and access bench from drawing LN-SV-014 Rev D.

##### 2.2 What the plan does, and where it fails

Directions and distances fix the shape of the network. They do not fix which way it faces. The plan settles that by holding RP-1 in place and holding the direction from RP-1 to RP-3 at its October 2020 value. If RP-3 moves sideways, the whole network is turned about RP-1 to suit, and every point on the dam takes on a false displacement that grows with its distance from RP-1.

The adjustment cannot warn of this. Its test of fit (chi-square, passed in S26 with a variance factor of 1.092) asks whether the measurements agree with each other. They do, because the shape is right. Only the direction it is laid down in is wrong.

##### 2.3 RP-3 has moved

RP-3 stayed within about 1 mm of its 2020 position in every survey up to April 2024. Since then it has moved 11.8 mm, toward the river and downstream (Figure 2). Five separate observations say so:

- **Distances between pillars.** These do not depend on the datum. The three distances among RP-1, RP-2 and RP-4 have not changed by more than 1.2 mm in any survey, and by 0.2 mm in S26. RP-2 to RP-3 is 8.3 mm shorter and RP-4 to RP-3 is 9.2 mm longer.

- **GNSS.** Satellite positions from 2020, 2023 and 2026, which use no line of sight to the dam, give RP-3 a movement of 14.0 mm in the same direction. RP-1, RP-2 and RP-4 each keep their place to within 1 mm.

- **Plate bubble.** Level until April 2024. Off toward the river in every survey since October 2024.

- **Ground.** In October 2025 the party chief noted a long crack in the turf uphill of the pillar.

- **Foundation.** The other four pillars are on rock. RP-3 is on a 10 ft shaft in soil and weathered phyllite. An access bench was cut into the slope below it in August 2024.

The first survey to show the movement is October 2024. Both the bench and the flood of September 28 fall between that survey and the one before. The surveys cannot say which set it off.

(picture: Line charts of pillar dX and dY. RP-3 departs after April 2024, RP-5 steps once in 2022, the other three stay near zero.)

**Figure 2.** Movement of the reference pillars. Lines: total station surveys. Diamonds: GNSS.

**Table 2.** Reference pillars, movement from October 2020 to April 2026

| **Pillar** | **Founded on**           | **dX, dY survey mm** | **dX, dY GNSS mm** | **Total survey mm (ft)** | **Total GNSS mm (ft)** | **Finding**                 |
|------------|--------------------------|----------------------|--------------------|--------------------------|------------------------|-----------------------------|
| RP-1       | Rock                     | +0.1, −0.1           | 0.0, −0.7          | 0.1 (0.0004)             | 0.7 (0.0022)           | Stable. In the datum        |
| RP-2       | Rock                     | +0.1, 0.0            | +0.6, +0.7         | 0.1 (0.0003)             | 0.9 (0.0030)           | Stable. In the datum        |
| RP-3       | Soil, weathered phyllite | −6.9, +9.6           | −8.7, +11.0        | 11.8 (0.0389)            | 14.0 (0.0460)          | Moving since 2024. Not used |
| RP-4       | Rock                     | −0.2, +0.1           | −0.6, 0.0          | 0.2 (0.0006)             | 0.6 (0.0020)           | Stable. In the datum        |
| RP-5       | Rock                     | +3.7, −3.7           | +2.8, −3.6         | 5.3 (0.0172)             | 4.6 (0.0150)           | One step in 2022. Not used  |

GNSS positions all drift together with the continent, about 15 mm a year to the west. That shared part, taken as the mean of RP-1, RP-2 and RP-4, has been removed. GNSS and survey differ by 1.8 mm in dX and 1.4 mm in dY at RP-3, which is within their combined uncertainty. GNSS heights scatter by up to 5 mm between pillars and were not used.

##### 2.4 RP-5 moved once, in 2022

RP-5 shifted 5 mm between April and October 2022 and has held its new place since. The field book for October 2022 records a flattened guard post and a fresh scrape on the pillar. RP-5 is not used to line up the surveys. It is still a good station to observe from.

##### 2.5 Datum used in this report

**This is a departure from Section 6.5 of the plan.** The adjusted coordinates of each survey are turned and shifted, with no change of scale, so that RP-1, RP-2 and RP-4 fit their October 2020 positions as closely as possible. The same step is applied to all twelve surveys, so the record is uniform. The turn is under 0.3 arc-second in every survey up to April 2024. It is 2.9 arc-seconds in October 2024 and 5.6 in April 2026. The three pillars fit to 0.5 mm or better in every survey.

Choosing only two of the three pillars changes the April 2026 result at M13 and M14 by 0.1 mm. The April 2026 observations were also adjusted again from the listing. That gave the same coordinates as the listing to 0.1 mm, and the same displacements as the turn and shift to 0.1 mm. The workbook sheets Calc and Datum show every step.

##### 2.6 What the change of datum does

Table 3 and Figure 3 show April 2026 both ways. In the plan datum nothing passes a horizontal threshold, M14 reads 6.7 mm, and the right end of the dam seems to have moved 6 to 7 mm upstream. In the three-pillar datum that upstream movement disappears, and M13 and M14 stand out alone.

(picture: Two bar charts of dY by monolith. In the three-pillar datum monoliths 13 and 14 exceed Level 2.)

**Figure 3.** Downstream displacement along the dam, October 2020 to April 2026, in the two datums.

**A check that needs no pillar.** A turned datum moves neighboring monoliths by nearly the same amount, so M13 and M14 can be compared with a straight line from M12 to M15. Against that line, and against the average of the four springs before the flood, the crest of M14 is 11.1 mm and that of M13 is 8.1 mm further downstream in April 2026. These figures come from the plan datum coordinates, unaltered.

**Table 3.** dY, October 2020 to April 2026, in the two datums

| **Point** | **Plan datum mm** | **Plan datum ft** | **Three-pillar mm** | **Three-pillar ft** | **Hidden by the plan datum, mm** |
|-----------|-------------------|-------------------|---------------------|---------------------|----------------------------------|
| C01       | −1.1              | −0.0036           | +0.9                | +0.0030             | +2.0                             |
| C02       | −2.3              | −0.0075           | +0.1                | +0.0004             | +2.4                             |
| C03       | +0.2              | +0.0007           | +3.1                | +0.0100             | +2.9                             |
| C04       | +0.1              | +0.0003           | +3.4                | +0.0110             | +3.3                             |
| C05       | +0.5              | +0.0016           | +4.2                | +0.0137             | +3.7                             |
| C06       | −1.6              | −0.0052           | +2.5                | +0.0081             | +4.1                             |
| C07       | +1.5              | +0.0049           | +6.0                | +0.0196             | +4.5                             |
| C08       | +1.0              | +0.0033           | +5.9                | +0.0193             | +4.9                             |
| C09       | −1.3              | −0.0043           | +4.0                | +0.0131             | +5.3                             |
| C10       | +0.2              | +0.0007           | +5.9                | +0.0195             | +5.7                             |
| C11       | −2.6              | −0.0085           | +3.5                | +0.0115             | +6.1                             |
| C12       | −3.3              | −0.0108           | +3.2                | +0.0106             | +6.5                             |
| C13       | +5.3              | +0.0174           | +12.2               | +0.0402             | +6.9                             |
| C14       | +6.7              | +0.0220           | +14.1               | +0.0461             | +7.4                             |
| C15       | −3.3              | −0.0108           | +4.5                | +0.0147             | +7.8                             |
| C16       | −6.3              | −0.0207           | +1.9                | +0.0062             | +8.2                             |
| T05       | −5.2              | −0.0171           | −1.5                | −0.0050             | +3.7                             |
| T08       | −4.3              | −0.0141           | +0.6                | +0.0019             | +4.9                             |
| T11       | −5.9              | −0.0194           | +0.2                | +0.0008             | +6.1                             |
| T13       | +2.5              | +0.0082           | +9.5                | +0.0310             | +7.0                             |
| T14       | +4.1              | +0.0135           | +11.5               | +0.0376             | +7.4                             |
| T15       | −7.1              | −0.0233           | +0.7                | +0.0022             | +7.8                             |

##### 2.7 C07 bracket

The prism bracket on M07 was replaced on April 12, 2023. The tie made that day (new minus old, dX +3.2 mm, dY −9.4 mm) is taken off all C07 coordinates from S23 on. The level disc was not touched.

#### 3. Field work

The twelfth survey was made on April 13 to 16, 2026. E. Lawrence was party chief and D. Abebe second observer. The whole network was observed twice: set A on April 13 and 14, set B on April 15 and 16, with every setup taken down and made again in between.

- **Total station.** TS60, s/n 889930, 0.5 second, calibrated January 2024. Four sets from each pillar, forced centering.

- **Levels.** Digital level with invar rods, double run from LN-A to LN-B. The loop closed to 0.2 mm. The level’s serial number and calibration date are not in the records we were given.

- **GNSS.** Three 24-hour sessions on each pillar in the week before (mid-date April 9).

- **Conditions.** Air 4 to 16 °C, frost on the first two mornings. Concrete 6.7 °C, the coldest of any survey. Pool El 792.2, held low for the gate 2 seals.

- **Seen on the dam.** The deck joint sealant is torn at M12/M13 and at M14/M15. The other 13 joints look as they did when it was put in, in summer 2023.

- **Adjustment.** 204 observations, 148 degrees of freedom, variance factor 1.092, chi-square test passed at 95%. Largest standardized residual 2.67.

**Table 4.** The twelve surveys

| **Survey** | **Dates**          | **Party chief** | **Total station** | **Air °C** | **Concrete °C** | **Pool El ft** |
|------------|--------------------|-----------------|-------------------|------------|-----------------|----------------|
| F20        | Oct 12 to 15, 2020 | E. Lawrence     | s/n 886214        | 9 to 19    | 19.4            | 794.8          |
| S21        | Apr 12 to 15, 2021 | E. Lawrence     | s/n 886214        | 7 to 18    | 8.6             | 794.2          |
| F21        | Oct 11 to 14, 2021 | E. Lawrence     | s/n 886214        | 8 to 21    | 18.9            | 793.9          |
| S22        | Apr 18 to 21, 2022 | B. Ortega       | s/n 886214        | 6 to 17    | 8.9             | 795.1          |
| F22        | Oct 10 to 13, 2022 | B. Ortega       | s/n 886214        | 7 to 20    | 19.6            | 794.4          |
| S23        | Apr 17 to 20, 2023 | E. Lawrence     | s/n 886214        | 9 to 22    | 9.3             | 794.6          |
| F23        | Oct 16 to 19, 2023 | E. Lawrence     | s/n 886214        | 5 to 16    | 19.1            | 794.9          |
| S24        | Apr 15 to 18, 2024 | E. Lawrence     | s/n 889930        | 8 to 23    | 8.4             | 794.0          |
| F24        | Oct 21 to 24, 2024 | E. Lawrence     | s/n 889930        | 6 to 19    | 19.3            | 795.3          |
| S25        | Apr 14 to 17, 2025 | E. Lawrence     | s/n 889930        | 10 to 21   | 9.0             | 794.7          |
| F25        | Oct 13 to 16, 2025 | E. Lawrence     | s/n 889930        | 9 to 18    | 18.8            | 794.1          |
| S26        | Apr 13 to 16, 2026 | E. Lawrence     | s/n 889930        | 4 to 16    | 6.7             | 792.2          |

The records disagree on who was party chief in S22 and S23. See Appendix B.

#### 4. Uncertainty

**At 95% confidence, dX and dY between two surveys are each good to ±2.5 mm (±0.008 ft), and dZ to ±0.8 mm (±0.003 ft).** A change measured from the average of four earlier springs or autumns is good to ±2.0 mm (±0.007 ft).

**Table 5.** One-sigma error of one coordinate in one survey, three estimates

| **Estimate**                     | **X mm** | **Y mm** | **What it tests**                                        |
|----------------------------------|----------|----------|----------------------------------------------------------|
| From the adjustment, S26         | 0.40     | 0.32     | Agreement of the observations with each other, one setup |
| Set A against set B, S26         | 0.79     | 0.65     | Fresh setups, second observer, two days later            |
| Same season repeated, F20 to S24 | 0.88     | 0.85     | Four springs and four autumns, before the flood          |
| **Used in this report**          | **0.9**  | **0.9**  | Largest of the three, rounded up                         |

The adjustment figure is the one earlier reports relied on. It is about half of what repeated measurement shows, because it leaves out what changes between one setup and the next. The displacement figure is 0.9 × √2 (two surveys) × 1.96 (95%) = 2.5 mm. The statement in LN-DEF-25-2 that crest positions are good to better than 1 mm should not be relied on.

The level figure comes from LN-B, at the far end of the crest, which has varied by 0.37 mm RMS since 2020 (× 1.96 = 0.7, rounded up).

**What this means for the thresholds.** At the crest of M14, 14.1 mm less 2.5 mm is 11.6 mm, still above Level 2 (10.7 mm). The crest of M13 (12.3 mm) and the toe of M14 (11.6 mm) are clearly above Level 1 (7.6 mm), and above Level 2 on the measured value. The toe of M13 (9.5 mm) is above Level 1 on the measured value. Set B on its own puts the same four points at the same levels: 11.0 and 14.2 mm at the crest of M13 and M14, 8.7 and 12.6 mm at the toe.

#### 5. Results

##### 5.1 April 2026

**Table 6.** Displacements, October 2020 to April 2026

| **Point** | **dX mm** | **dY mm** | **Result. mm** | **dZ mm** | **dX ft** | **dY ft** | **Result. ft** | **dZ ft** | **Horiz. status** | **Vert. status** |
|-----------|-----------|-----------|----------------|-----------|-----------|-----------|----------------|-----------|-------------------|------------------|
| C01       | −1.0      | +0.9      | 1.4            | −1.4      | −0.0033   | +0.0030   | 0.0044         | −0.0046   | –                 | –                |
| C02       | −0.5      | +0.1      | 0.5            | −2.4      | −0.0016   | +0.0004   | 0.0017         | −0.0079   | –                 | –                |
| C03       | −0.4      | +3.1      | 3.1            | −3.8      | −0.0013   | +0.0100   | 0.0101         | −0.0126   | –                 | –                |
| C04       | +1.1      | +3.4      | 3.5            | −4.5      | +0.0036   | +0.0110   | 0.0116         | −0.0149   | –                 | –                |
| C05       | −0.3      | +4.2      | 4.2            | −5.6      | −0.0010   | +0.0137   | 0.0137         | −0.0183   | –                 | –                |
| C06       | +0.9      | +2.5      | 2.6            | −6.4      | +0.0030   | +0.0081   | 0.0087         | −0.0210   | –                 | Level 1          |
| C07       | +2.6      | +6.0      | 6.5            | −6.5      | +0.0086   | +0.0196   | 0.0214         | −0.0214   | –                 | Level 1          |
| C08       | +0.5      | +5.9      | 5.9            | −6.2      | +0.0017   | +0.0193   | 0.0194         | −0.0203   | –                 | Level 1          |
| C09       | +1.3      | +4.0      | 4.2            | −6.5      | +0.0043   | +0.0131   | 0.0138         | −0.0212   | –                 | Level 1          |
| C10       | +0.9      | +5.9      | 6.0            | −6.7      | +0.0030   | +0.0195   | 0.0197         | −0.0219   | –                 | Level 1          |
| C11       | +1.3      | +3.5      | 3.8            | −5.8      | +0.0043   | +0.0115   | 0.0123         | −0.0189   | –                 | –                |
| C12       | +1.4      | +3.2      | 3.5            | −5.5      | +0.0046   | +0.0106   | 0.0116         | −0.0182   | –                 | –                |
| C13       | −1.0      | +12.2     | 12.3           | −5.6      | −0.0033   | +0.0402   | 0.0403         | −0.0184   | Level 2           | –                |
| C14       | +0.6      | +14.1     | 14.1           | −5.3      | +0.0020   | +0.0461   | 0.0461         | −0.0173   | Level 2           | –                |
| C15       | +0.8      | +4.5      | 4.5            | −3.5      | +0.0026   | +0.0147   | 0.0149         | −0.0115   | –                 | –                |
| C16       | +0.4      | +1.9      | 1.9            | −2.0      | +0.0013   | +0.0062   | 0.0063         | −0.0067   | –                 | –                |
| T05       | +1.2      | −1.5      | 1.9            |           | +0.0038   | −0.0050   | 0.0063         |           | –                 |                  |
| T08       | +0.1      | +0.6      | 0.6            |           | +0.0004   | +0.0019   | 0.0020         |           | –                 |                  |
| T11       | 0.0       | +0.2      | 0.2            |           | 0.0000    | +0.0008   | 0.0008         |           | –                 |                  |
| T13       | +0.5      | +9.5      | 9.5            |           | +0.0017   | +0.0310   | 0.0311         |           | Level 1           |                  |
| T14       | −1.8      | +11.5     | 11.6           |           | −0.0060   | +0.0376   | 0.0381         |           | Level 2           |                  |
| T15       | +0.2      | +0.7      | 0.7            |           | +0.0007   | +0.0022   | 0.0023         |           | –                 |                  |

Crest points include the seasonal lean of the dam. In April the cold downstream face pulls the crest about 2 to 5 mm downstream of its October position. The toe prisms barely respond to the season, so they show lasting movement most directly. Toe points have no level disc.

##### 5.2 All twelve surveys

Figure 4 shows the full record. Up to April 2024, M13 and M14 moved with the season like their neighbors. In October 2024, the first survey after the flood, both were out of line. The gap at M14 has widened at every survey since. At M13 it is less regular, but widest in April 2026. Appendix A has the values for every point and survey.

(picture: Crest and toe dY from 2020 to 2026. M13 and M14 rise after the flood while other monoliths stay in a seasonal band.)

**Figure 4.** Downstream displacement against time, all surveys.

##### 5.3 With the season taken out

Comparing each April with the average of the four Aprils before the flood, and each October with the four Octobers, removes most of the seasonal lean (Table 7, Figure 5). What is left is lasting movement. Outside M13 and M14 it stays within or close to the ±2 mm the survey can resolve, with no pattern. At M13 and M14 the crest and the toe have moved by about the same amount. That is what a block sliding on its base looks like. A block tipping forward would move more at the crest.

**Table 7.** Lasting downstream movement since before the September 2024 flood

| **Where**                               | **Oct 2024** | **Apr 2025** | **Oct 2025** | **Apr 2026** |
|-----------------------------------------|--------------|--------------|--------------|--------------|
| M13 crest, mm                           | +4.8         | +1.7         | +6.4         | +8.7         |
| M13 crest, ft                           | +0.0157      | +0.0057      | +0.0211      | +0.0286      |
| M13 toe, mm                             | +3.5         | +4.2         | +5.3         | +8.9         |
| M13 toe, ft                             | +0.0115      | +0.0139      | +0.0175      | +0.0293      |
| M14 crest, mm                           | +5.4         | +7.3         | +9.2         | +12.1        |
| M14 crest, ft                           | +0.0178      | +0.0239      | +0.0301      | +0.0397      |
| M14 toe, mm                             | +2.3         | +7.1         | +9.9         | +10.9        |
| M14 toe, ft                             | +0.0074      | +0.0233      | +0.0326      | +0.0358      |
| JM-14/15, M14 against M15, mm (SUSPECT) | +4.2         | +6.6         | +9.0         | +11.2        |
| JM-14/15, M14 against M15, in (SUSPECT) | +0.167       | +0.261       | +0.354       | +0.441       |

(picture: Change by monolith for the last four surveys. Only M13 and M14 exceed plus or minus 2 mm in April 2026 beyond scatter.)

**Figure 5.** Change in dY from the same season before the flood.

In April 2026, M14 has moved 12.1 mm at the crest and 10.9 mm at the toe. M13 has moved 8.7 and 8.9 mm. We round these to about 11 mm and about 9 mm. There is no sideways movement at either block: dX is within 2 mm of zero.

##### 5.4 Crest levels

Discs at M06 to M10 are 6.2 to 6.7 mm (0.0203 to 0.0219 ft) lower than in October 2020, just past the Level 1 limit of 0.020 ft. The cause is temperature. The dam is up to 165 ft tall and shrinks as it cools. Over the twelve surveys each disc follows the concrete temperature closely, at about 10 parts per million per °C, which is normal for concrete. At 6.7 °C the expected drop at M10 is 6.4 mm, and 6.7 mm was measured. With temperature allowed for, no disc is more than 0.4 mm from its 2020 height, including those on M13 and M14.

(picture: dZ by monolith. April 2026 matches the value expected from temperature.)

**Figure 6.** Change in crest level along the dam, October 2020 to April 2026.

**Table 8.** Crest levels, April 2026

| **Disc**     | **Elevation ft** | **dZ mm** | **dZ ft** | **From temperature mm** | **Left over mm** | **Status** |
|--------------|------------------|-----------|-----------|-------------------------|------------------|------------|
| C01          | 812.0457         | −1.4      | −0.0046   | −1.4                    | 0.0              | –          |
| C02          | 812.0092         | −2.4      | −0.0079   | −2.4                    | 0.0              | –          |
| C03          | 812.0178         | −3.8      | −0.0126   | −3.6                    | −0.2             | –          |
| C04          | 811.9418         | −4.5      | −0.0149   | −4.4                    | −0.1             | –          |
| C05          | 811.9322         | −5.6      | −0.0183   | −5.6                    | 0.0              | –          |
| C06          | 812.0136         | −6.4      | −0.0210   | −6.2                    | −0.2             | Level 1    |
| C07          | 811.9577         | −6.5      | −0.0214   | −6.4                    | −0.1             | Level 1    |
| C08          | 811.9846         | −6.2      | −0.0203   | −6.3                    | +0.2             | Level 1    |
| C09          | 811.9476         | −6.5      | −0.0212   | −6.4                    | 0.0              | Level 1    |
| C10          | 811.9836         | −6.7      | −0.0219   | −6.4                    | −0.3             | Level 1    |
| C11          | 811.9692         | −5.8      | −0.0189   | −6.1                    | +0.3             | –          |
| C12          | 812.0076         | −5.5      | −0.0182   | −5.4                    | −0.2             | –          |
| C13          | 812.0220         | −5.6      | −0.0184   | −5.3                    | −0.4             | –          |
| C14          | 811.9933         | −5.3      | −0.0173   | −5.0                    | −0.3             | –          |
| C15          | 811.9640         | −3.5      | −0.0115   | −3.4                    | −0.1             | –          |
| C16          | 811.9670         | −2.0      | −0.0067   | −2.0                    | −0.1             | –          |
| LN-B (check) | 815.9060         | −0.1      | −0.0003   |                         |                  |            |

##### 5.5 The last four surveys, corrected

Table 9 gives the threshold status the last four surveys should carry. Every survey before October 2024 is below all thresholds in either datum.

**Table 9.** Corrected horizontal status, resultant since October 2020

| **Point**            | **Oct 2024**       | **Apr 2025**              | **Oct 2025**               | **Apr 2026**               |
|----------------------|--------------------|---------------------------|----------------------------|----------------------------|
| C13                  | 4.1 mm (0.0135 ft) | 5.3 mm (0.0173 ft)        | 5.7 mm (0.0189 ft)         | 12.3 mm (0.0403 ft) **L2** |
| C14                  | 5.9 mm (0.0195 ft) | 9.5 mm (0.0311 ft) **L1** | 9.0 mm (0.0295 ft) **L1**  | 14.1 mm (0.0461 ft) **L2** |
| T13                  | 4.4 mm (0.0143 ft) | 4.8 mm (0.0156 ft)        | 6.2 mm (0.0203 ft)         | 9.5 mm (0.0311 ft) **L1**  |
| T14                  | 3.4 mm (0.0110 ft) | 7.8 mm (0.0255 ft) **L1** | 11.0 mm (0.0362 ft) **L2** | 11.6 mm (0.0381 ft) **L2** |
| Status reported      | Not seen           | Not seen                  | Below Level 1              | This report                |
| **Corrected status** | Below Level 1      | **Level 1**               | **Level 2**                | **Level 2**                |

In October 2025 the toe of M14 was at 11.0 mm (0.0362 ft), just over Level 2. The reports for October 2024 and April 2025 were not in the files for this survey. Their coordinates were reduced the same way as October 2025, so they carry the same error.

#### 6. Comparison with the plumblines, joint meters and uplift

##### 6.1 Joint meters

JM-06/07 and JM-10/11 show no change across their joints: less than 0.01 in upstream-downstream since 2020. JM-14/15 read steadily for four years. Between September 16 and September 30, 2024 its U-D axis stepped by 0.143 in (3.6 mm). It has crept on in the same direction at every reading since, at about 4.8 mm (0.19 in) a year. The sign means M14 is moving downstream relative to M15.

(picture)

**Figure 7.** Movement across the joints, joint meters and survey. Dashed lines: joint meter thresholds.

Instrumentation put this down to a knocked bracket or a wet sensor, and the database marks the meter SUSPECT. Following Section 6.7 of the plan, it is not used here to judge a threshold. But the evidence says the meter is working:

- The survey, which shares nothing with the meter, finds the same movement. In April 2026 the meter gives 11.2 mm. The survey gives 10.8 mm at the toe and 9.6 mm at the crest.

- A knock would give one jump and then steady readings. This is a jump followed by 19 months of even movement.

- The other axis of the same meter, joint opening, still follows the temperature just as it did before the flood. So do both meters that were under water the same day.

- The joint sealant on the deck is torn above this joint.

If the meter is cleared, its change of 0.441 in on April 14 (0.451 in on May 6) is more than twice Level 2. It would have passed Level 1 at the first reading after the flood and Level 2 by January 2025.

##### 6.2 Plumblines

Both plumblines repeat their earlier seasonal readings to about 1 mm. That is a good result, but it does not show that M14 has stayed put. PL-14 hangs from a point in M14 and is read on a table in M14. If the block slides, wire and table slide together and the reading does not change (Figure 8, left). A plumbline measures lean, not position.

Put together, the two methods separate lean from sliding. Taking the plumbline change away from the crest displacement leaves the movement of the block at gallery level. At M07 that is within 2 mm of zero throughout. At M14 it is 10.2 mm in April 2026, close to the joint meter (Table 10).

(picture: Sketch of a block sliding with its plumbline, and a chart of survey minus plumbline at M14 rising to 10 mm.)

**Figure 8.** Left: why PL-14 does not see sliding (sketch, movement exaggerated). Right: crest survey less plumbline, the movement at gallery level.

**Table 10.** Survey against plumbline and joint meter, change since October 2020, mm (ft below)

| **Quantity**                             | **S21** | **S22** | **S23** | **S24** | **F24** | **S25** | **F25** | **S26** |
|------------------------------------------|---------|---------|---------|---------|---------|---------|---------|---------|
| C14 dY, survey                           | +1.0    | +2.6    | +1.7    | +2.5    | +5.2    | +9.2    | +9.0    | +14.1   |
| ft                                       | +0.003  | +0.009  | +0.006  | +0.008  | +0.017  | +0.030  | +0.029  | +0.046  |
| PL-14, lean of M14                       | +2.3    | +2.5    | +2.6    | +3.0    | +0.4    | +3.1    | +0.7    | +3.9    |
| ft                                       | +0.008  | +0.008  | +0.009  | +0.010  | +0.001  | +0.010  | +0.002  | +0.013  |
| **C14 less PL-14: M14 at gallery level** | −1.3    | +0.1    | −0.9    | −0.5    | +4.8    | +6.1    | +8.3    | +10.2   |
| ft                                       | −0.004  | 0.000   | −0.003  | −0.002  | +0.016  | +0.020  | +0.027  | +0.033  |
| JM-14/15: M14 against M15 (SUSPECT)      | −0.1    | 0.0     | 0.0     | +0.1    | +4.2    | +6.6    | +9.0    | +11.2   |
| ft                                       | 0.000   | 0.000   | 0.000   | 0.000   | +0.014  | +0.022  | +0.029  | +0.037  |
| T14 less T15, survey                     | +0.7    | +0.1    | −0.2    | −0.6    | +2.9    | +5.2    | +10.5   | +10.8   |
| ft                                       | +0.002  | 0.000   | −0.001  | −0.002  | +0.010  | +0.017  | +0.034  | +0.035  |
| C07 less PL-07: M07 at gallery level     | +0.2    | −0.2    | +0.5    | +1.0    | +0.8    | −0.6    | +0.5    | +1.4    |
| ft                                       | +0.001  | −0.001  | +0.002  | +0.003  | +0.003  | −0.002  | +0.002  | +0.005  |

PL-14 does show a small change. With concrete temperature allowed for, it has read on average 0.5 mm further downstream since the flood than before it. PL-07 shows no such change. This is small, but Instrumentation should look at it alongside the sliding.

##### 6.3 Uplift


… (the rest is in the original file)
