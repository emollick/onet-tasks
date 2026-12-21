# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VAROC\_MU\_check\_2026-03-12.xlsx

[Open the file](output/VAROC_MU_check_2026-03-12.xlsx) · Excel workbook, 68 KB

**Sheet: Cover**

| Independent MU check record: Victoria Avenue Radiation Oncology Center (VAROC) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch 2026-03-12   \|   6 plans, 14 fields   \|   Clinac iX S/N 5127   \|   QP-07 rev 5   \|   Beam data VAROC-iX-HC rev 7   \|   Packets from L. Alvarez, VAROC, sent 2026-03-12 10:05 |   |   |   |   |   |   |   |   |   |   |   |
| 5 plans PASS, 1 on HOLD:  VA-20377 LtBrst\_Boost\_9E |   |   |   |   |   |   |   |   |   |   |   |
| # | Patient ID | Plan ID | Prescription (signed Rx) | Fields | Plan difference | Largest field difference | Action level |   | Result | First treatment | Comment |
|   |   |   |   |   |   |   | Plan | Field |   |   |   |
| 1 | VA-20418 | WBRT\_6X | 300 cGy x 10 = 3000 cGy, Ref point 100% | 2 | 0.0065 | 0.0066 | 0.03 | 0.05 | PASS | 2026-03-16 | None. |
| 2 | VA-20427 | T12-L3\_APPA | 400 cGy x 5 = 2000 cGy, Ref point 100% | 2 | 0.0051 | 0.0149 | 0.03 | 0.05 | PASS | 2026-03-16 | None. |
| 3 | VA-20402 | LtBrst\_Tang | 267 cGy x 15 = 4005 cGy, Ref point 100% | 2 | 0.0255 | 0.0306 | 0.04 | 0.05 | PASS | 2026-03-17 | Both tangents a little high, as expected with less than full scatter. Within levels. |
| 4 | VA-20431 | LUL\_3fld | 300 cGy x 10 = 3000 cGy, 97% isodose | 3 | 0.0273 | 0.0402 | 0.04 | 0.05 | PASS | 2026-03-16 | LPO +4.0% is the closest field to the ± 5% level. All three fields high, as expected in lung. Within levels. |
| 5 | VA-20396 | Pelvis\_4fld | 180 cGy x 25 = 4500 cGy, Ref point 100% | 4 | -0.0032 | -0.018 | 0.03 | 0.05 | PASS | 2026-03-18 | None. |
| 6 | VA-20377 | LtBrst\_Boost\_9E | 200 cGy x 5 = 1000 cGy, 90% isodose | 1 | -0.1125 | -0.1125 | 0.05 | 0.05 | HOLD | 2026-03-17 | MU not corrected for 105 cm SSD. Check MU 252.4, plan MU 224. Plan MU would deliver 177.5 of 200 cGy per fraction. VAROC to correct and resend; physicist to clear before Tue. |
| Not in this record: VA-20385 Prost\_VMAT and VA-20411 HN\_VMAT\_SIB are on the Rx export but go through measured QA. |   |   |   |   |   |   |   |   |   |   |   |
| Difference (%) = (plan MU - check MU) / check MU. Plan difference is the same comparison on total reference point dose. |   |   |   |   |   |   |   |   |   |   |   |
| The gray tabs are copies of the rev 7 beam data (same tabs, same cells, values unchanged) and the Rx export. Every lookup on the plan pages points to them. |   |   |   |   |   |   |   |   |   |   |   |
| Checked by |   |   | Dosimetry, for L. Sorensen |   |   |   |   |   | Date | 2026-03-12 |   |
| Reviewed by (physicist) |   |   |   |   |   |   |   |   | Date |   |   |
| QP-07 section 6 action levels |   |   |   |   |   |   |   |   |   |   |   |
|   | Case |   |   |   |   |   | Plan | Field |   |   |   |
|   | Photon, pelvis, abdomen, spine, brain |   |   |   |   |   | 0.03 | 0.05 |   |   |   |
|   | Photon, thorax or breast tangents |   |   |   |   |   | 0.04 | 0.05 |   |   |   |
|   | Electron |   |   |   |   |   | 0.05 | 0.05 |   |   |   |

**Sheet: WBRT\_6X**

| VA-20418   WBRT\_6X |   |   | PASS |
|---|---|---|---|
| Whole brain, C79.31   \|   Clinac iX S/N 5127   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 2 |   |   |   |
| Plan approved Dr. Rachel Romero, 2026-03-11 16:42   \|   Rx signed 2026-03-11   \|   First treatment Mon 2026-03-16 |   |   |   |
| PRESCRIPTION CHECK |   |   |   |
| Item | Plan report | Signed Rx | Match |
| Patient ID | VA-20418 | VA-20418 | OK |
| Plan ID | WBRT\_6X | WBRT\_6X | OK |
| Energy | 6X | 6X | OK |
| Dose per fraction (cGy) | 300 | 300 | OK |
| Fractions | 10 | 10 | OK |
| Total dose (cGy) | 3000 | 3000 | OK |
| Prescription point / isodose | 1 | Ref point 100% | OK |
| Ref. point dose: field sum vs required (cGy) | 300 | 300 | OK |
| GEOMETRY (from plan report) | 1 RT LAT | 2 LT LAT | Source / method |
| Gantry (deg) | 270 | 90 | Plan report |
| Collimator (deg) | 0 | 0 | Plan report. Couch 0 on all fields |
| X1 (cm) | 9.5 | 9.5 | Plan report, at isocenter |
| X2 (cm) | 9.5 | 9.5 | Plan report |
| Y1 (cm) | 7.5 | 7.5 | Plan report |
| Y2 (cm) | 9.8 | 9.8 | Plan report |
| MLC open area (cm²) | 283.4 | 283.4 | Plan report, at isocenter |
| Wedge | none | none | Plan report |
| SSD, central axis (cm) | 92.3 | 92.5 | Plan report. Not used in the calculation |
| SPD (cm) | 100 | 100 | Plan report |
| Ref. point offset X (cm) | 0 | 0 | Plan report, at isocenter |
| Ref. point offset Y (cm) | 0 | 0 | Plan report |
| Depth, physical (cm) | 7.7 | 7.5 | Plan report. Not used in the calculation |
| Depth, effective (cm) | 8 | 7.8 | Plan report. Used for TMR and OAR |
| Enters through couch | No | No | Plan report |
| FIELD SIZE | 1 RT LAT | 2 LT LAT | Source / method |
| Field X (cm) | 19 | 19 | X1 + X2 |
| Field Y (cm) | 17.3 | 17.3 | Y1 + Y2 |
| Jaw eq. square (cm) | 18.1102 | 18.1102 | 2ab / (a + b), at isocenter. Used for Sc |
| Blocked eq. square at isocenter (cm) | 16.816 | 16.816 | Jaw eq. sq. x √(MLC area / jaw area) |
| Blocked eq. square at ref. point (cm) | 16.816 | 16.816 | x SPD / 100. Used for Sp and TMR |
| Off-axis distance (cm) | 0 | 0 | √(X² + Y²), at isocenter |
| TMR AND OAR TABLE LOOKUPS | 1 RT LAT | 2 LT LAT | Source / method |
| TMR table depth, shallower (cm) | 8 | 7 | 6X TMR tab, nearest shallower row |
| TMR table depth, deeper (cm) | 9 | 8 | Next depth row |
| TMR at shallower depth | 0.8691 | 0.8971 | Interpolated across eq. square |
| TMR at deeper depth | 0.8407 | 0.8691 | Interpolated across eq. square |
| OAR table depth, shallower (cm) | 5 | 5 | OAR tab, 6X depth columns |
| OAR table depth, deeper (cm) | 10 | 10 | Next depth column |
| OAR at shallower depth | 1 | 1 | Interpolated across off-axis distance |
| OAR at deeper depth | 1 | 1 | Interpolated across off-axis distance |
| CHECK FACTORS | 1 RT LAT | 2 LT LAT | Source / method |
| Output (cGy/MU) | 1 | 1 | Data rev 7 cover, reference conditions |
| SCD (cm) | 101.5 | 101.5 | Data rev 7 cover, 6X |
| ISF | 1.0302 | 1.0302 | (SCD / SPD)² |
| Sc | 1.0255 | 1.0255 | Sc Sp tab, 6X Sc at jaw eq. square |
| Sp | 1.0149 | 1.0149 | Sc Sp tab, 6X Sp at blocked eq. square |
| TMR | 0.8691 | 0.8747 | Interpolated to effective depth |
| OAR | 1 | 1 | Interpolated to effective depth |
| WF | 1 | 1 | EDW tab at full Y length; 1 if no wedge |
| CF | 1 | 1 | Couch &amp; tray tab, by gantry angle |
| Check dose per MU (cGy/MU) | 0.9318 | 0.9378 | Product of the factors above |
| MU COMPARISON | 1 RT LAT | 2 LT LAT | Source / method |
| Field dose at ref. point (cGy) | 150 | 150 | Plan report |
| Check MU | 160.978 | 159.947 | Field dose / check dose per MU |
| Plan MU | 162 | 161 | Plan report |

… (14 more rows in the original file)

**Sheet: T12-L3\_APPA**

| VA-20427   T12-L3\_APPA |   |   | PASS |
|---|---|---|---|
| Lumbar spine T12-L3, C79.51   \|   Clinac iX S/N 5127   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 3 |   |   |   |
| Plan approved Dr. Ruben Sanders, 2026-03-12 08:15   \|   Rx signed 2026-03-12   \|   First treatment Mon 2026-03-16 |   |   |   |
| PRESCRIPTION CHECK |   |   |   |
| Item | Plan report | Signed Rx | Match |
| Patient ID | VA-20427 | VA-20427 | OK |
| Plan ID | T12-L3\_APPA | T12-L3\_APPA | OK |
| Energy | 15X | 15X | OK |
| Dose per fraction (cGy) | 400 | 400 | OK |
| Fractions | 5 | 5 | OK |
| Total dose (cGy) | 2000 | 2000 | OK |
| Prescription point / isodose | 1 | Ref point 100% | OK |
| Ref. point dose: field sum vs required (cGy) | 400 | 400 | OK |
| GEOMETRY (from plan report) | 1 AP | 2 PA | Source / method |
| Gantry (deg) | 0 | 180 | Plan report |
| Collimator (deg) | 0 | 0 | Plan report. Couch 0 on all fields |
| X1 (cm) | 4.5 | 4.5 | Plan report, at isocenter |
| X2 (cm) | 4.5 | 4.5 | Plan report |
| Y1 (cm) | 8.5 | 8.5 | Plan report |
| Y2 (cm) | 8.5 | 8.5 | Plan report |
| MLC open area (cm²) | 148.8 | 148.8 | Plan report, at isocenter |
| Wedge | none | none | Plan report |
| SSD, central axis (cm) | 89.1 | 88.8 | Plan report. Not used in the calculation |
| SPD (cm) | 103 | 97 | Plan report |
| Ref. point offset X (cm) | 0 | 0 | Plan report, at isocenter |
| Ref. point offset Y (cm) | 0 | 0 | Plan report |
| Depth, physical (cm) | 13.9 | 8.2 | Plan report. Not used in the calculation |
| Depth, effective (cm) | 13.6 | 8.5 | Plan report. Used for TMR and OAR |
| Enters through couch | No | Yes | Plan report |
| FIELD SIZE | 1 AP | 2 PA | Source / method |
| Field X (cm) | 9 | 9 | X1 + X2 |
| Field Y (cm) | 17 | 17 | Y1 + Y2 |
| Jaw eq. square (cm) | 11.7692 | 11.7692 | 2ab / (a + b), at isocenter. Used for Sc |
| Blocked eq. square at isocenter (cm) | 11.6066 | 11.6066 | Jaw eq. sq. x √(MLC area / jaw area) |
| Blocked eq. square at ref. point (cm) | 11.9548 | 11.2584 | x SPD / 100. Used for Sp and TMR |
| Off-axis distance (cm) | 0 | 0 | √(X² + Y²), at isocenter |
| TMR AND OAR TABLE LOOKUPS | 1 AP | 2 PA | Source / method |
| TMR table depth, shallower (cm) | 13 | 8 | 15X TMR tab, nearest shallower row |
| TMR table depth, deeper (cm) | 14 | 9 | Next depth row |
| TMR at shallower depth | 0.8119 | 0.9181 | Interpolated across eq. square |
| TMR at deeper depth | 0.7908 | 0.8971 | Interpolated across eq. square |
| OAR table depth, shallower (cm) | 10 | 5 | OAR tab, 15X depth columns |
| OAR table depth, deeper (cm) | 15 | 10 | Next depth column |
| OAR at shallower depth | 1 | 1 | Interpolated across off-axis distance |
| OAR at deeper depth | 1 | 1 | Interpolated across off-axis distance |
| CHECK FACTORS | 1 AP | 2 PA | Source / method |
| Output (cGy/MU) | 1 | 1 | Data rev 7 cover, reference conditions |
| SCD (cm) | 103 | 103 | Data rev 7 cover, 15X |
| ISF | 1 | 1.1275 | (SCD / SPD)² |
| Sc | 1.0071 | 1.0071 | Sc Sp tab, 15X Sc at jaw eq. square |
| Sp | 1.0039 | 1.0025 | Sc Sp tab, 15X Sp at blocked eq. square |
| TMR | 0.7993 | 0.9076 | Interpolated to effective depth |
| OAR | 1 | 1 | Interpolated to effective depth |
| WF | 1 | 1 | EDW tab at full Y length; 1 if no wedge |
| CF | 1 | 0.986 | Couch &amp; tray tab, by gantry angle |
| Check dose per MU (cGy/MU) | 0.8081 | 1.0188 | Product of the factors above |
| MU COMPARISON | 1 AP | 2 PA | Source / method |
| Field dose at ref. point (cGy) | 140 | 260 | Plan report |
| Check MU | 173.256 | 255.208 | Field dose / check dose per MU |
| Plan MU | 171 | 259 | Plan report |

… (14 more rows in the original file)

**Sheet: LtBrst\_Tang**

| VA-20402   LtBrst\_Tang |   |   | PASS |
|---|---|---|---|
| Left breast, C50.412   \|   Clinac iX S/N 5127   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 4 |   |   |   |
| Plan approved Dr. Rachel Romero, 2026-03-11 17:05   \|   Rx signed 2026-03-11   \|   First treatment Tue 2026-03-17 |   |   |   |
| PRESCRIPTION CHECK |   |   |   |
| Item | Plan report | Signed Rx | Match |
| Patient ID | VA-20402 | VA-20402 | OK |
| Plan ID | LtBrst\_Tang | LtBrst\_Tang | OK |
| Energy | 6X | 6X | OK |
| Dose per fraction (cGy) | 267 | 267 | OK |
| Fractions | 15 | 15 | OK |
| Total dose (cGy) | 4005 | 4005 | OK |
| Prescription point / isodose | 1 | Ref point 100% | OK |
| Ref. point dose: field sum vs required (cGy) | 267 | 267 | OK |
| GEOMETRY (from plan report) | 1 MED TANG | 2 LAT TANG | Source / method |
| Gantry (deg) | 308 | 134 | Plan report |
| Collimator (deg) | 85 | 95 | Plan report. Couch 0 on all fields |
| X1 (cm) | 9 | 9 | Plan report, at isocenter |
| X2 (cm) | 9 | 9 | Plan report |
| Y1 (cm) | 5.4 | 5.4 | Plan report |
| Y2 (cm) | 5.4 | 5.4 | Plan report |
| MLC open area (cm²) | 190.7 | 190.7 | Plan report, at isocenter |
| Wedge | EDW15OUT | EDW30IN | Plan report |
| SSD, central axis (cm) | 90.6 | 89.9 | Plan report. Not used in the calculation |
| SPD (cm) | 100 | 100 | Plan report |
| Ref. point offset X (cm) | 0 | 0 | Plan report, at isocenter |
| Ref. point offset Y (cm) | 0 | 0 | Plan report |
| Depth, physical (cm) | 9.4 | 10.1 | Plan report. Not used in the calculation |
| Depth, effective (cm) | 8.9 | 9.8 | Plan report. Used for TMR and OAR |
| Enters through couch | No | No | Plan report |
| FIELD SIZE | 1 MED TANG | 2 LAT TANG | Source / method |
| Field X (cm) | 18 | 18 | X1 + X2 |
| Field Y (cm) | 10.8 | 10.8 | Y1 + Y2 |
| Jaw eq. square (cm) | 13.5 | 13.5 | 2ab / (a + b), at isocenter. Used for Sc |
| Blocked eq. square at isocenter (cm) | 13.3709 | 13.3709 | Jaw eq. sq. x √(MLC area / jaw area) |
| Blocked eq. square at ref. point (cm) | 13.3709 | 13.3709 | x SPD / 100. Used for Sp and TMR |
| Off-axis distance (cm) | 0 | 0 | √(X² + Y²), at isocenter |
| TMR AND OAR TABLE LOOKUPS | 1 MED TANG | 2 LAT TANG | Source / method |
| TMR table depth, shallower (cm) | 8 | 9 | 6X TMR tab, nearest shallower row |
| TMR table depth, deeper (cm) | 9 | 10 | Next depth row |
| TMR at shallower depth | 0.8554 | 0.8259 | Interpolated across eq. square |
| TMR at deeper depth | 0.8259 | 0.7959 | Interpolated across eq. square |
| OAR table depth, shallower (cm) | 5 | 5 | OAR tab, 6X depth columns |
| OAR table depth, deeper (cm) | 10 | 10 | Next depth column |
| OAR at shallower depth | 1 | 1 | Interpolated across off-axis distance |
| OAR at deeper depth | 1 | 1 | Interpolated across off-axis distance |
| CHECK FACTORS | 1 MED TANG | 2 LAT TANG | Source / method |
| Output (cGy/MU) | 1 | 1 | Data rev 7 cover, reference conditions |
| SCD (cm) | 101.5 | 101.5 | Data rev 7 cover, 6X |
| ISF | 1.0302 | 1.0302 | (SCD / SPD)² |
| Sc | 1.0135 | 1.0135 | Sc Sp tab, 6X Sc at jaw eq. square |
| Sp | 1.0082 | 1.0082 | Sc Sp tab, 6X Sp at blocked eq. square |
| TMR | 0.8288 | 0.8019 | Interpolated to effective depth |
| OAR | 1 | 1 | Interpolated to effective depth |
| WF | 0.9168 | 0.8362 | EDW tab at full Y length; 1 if no wedge |
| CF | 1 | 1 | Couch &amp; tray tab, by gantry angle |
| Check dose per MU (cGy/MU) | 0.7999 | 0.7058 | Product of the factors above |
| MU COMPARISON | 1 MED TANG | 2 LAT TANG | Source / method |
| Field dose at ref. point (cGy) | 133.5 | 133.5 | Plan report |
| Check MU | 166.898 | 189.136 | Field dose / check dose per MU |
| Plan MU | 172 | 193 | Plan report |

… (14 more rows in the original file)

**Sheet: LUL\_3fld**

| VA-20431   LUL\_3fld |   |   |   | PASS |
|---|---|---|---|---|
| Left upper lobe / hilum, C34.12   \|   Clinac iX S/N 5127   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 5 |   |   |   |   |
| Plan approved Dr. Ruben Sanders, 2026-03-12 08:31   \|   Rx signed 2026-03-12   \|   First treatment Mon 2026-03-16 |   |   |   |   |
| PRESCRIPTION CHECK |   |   |   |   |
| Item | Plan report | Signed Rx | Match |   |
| Patient ID | VA-20431 | VA-20431 | OK |   |
| Plan ID | LUL\_3fld | LUL\_3fld | OK |   |
| Energy | 6X | 6X | OK |   |
| Dose per fraction (cGy) | 300 | 300 | OK |   |
| Fractions | 10 | 10 | OK |   |
| Total dose (cGy) | 3000 | 3000 | OK |   |
| Prescription point / isodose | 0.97 | 97% isodose | OK |   |
| Ref. point dose: field sum vs required (cGy) | 309.3 | 309.278 | OK |   |
| GEOMETRY (from plan report) | 1 AP | 2 PA | 3 LPO | Source / method |
| Gantry (deg) | 0 | 180 | 140 | Plan report |
| Collimator (deg) | 0 | 0 | 0 | Plan report. Couch 0 on all fields |
| X1 (cm) | 3.5 | 8.5 | 8 | Plan report, at isocenter |
| X2 (cm) | 8.5 | 3.5 | 2 | Plan report |
| Y1 (cm) | 6.5 | 6.5 | 6.5 | Plan report |
| Y2 (cm) | 8 | 8 | 8 | Plan report |
| MLC open area (cm²) | 159.1 | 159.1 | 131.1 | Plan report, at isocenter |
| Wedge | none | none | none | Plan report |
| SSD, central axis (cm) | 88.6 | 87.9 | 86.9 | Plan report. Not used in the calculation |
| SPD (cm) | 99 | 101 | 98.8 | Plan report |
| Ref. point offset X (cm) | 3 | -3 | -3 | Plan report, at isocenter |
| Ref. point offset Y (cm) | 1.5 | 1.5 | 1.5 | Plan report |
| Depth, physical (cm) | 10.4 | 13.1 | 12.6 | Plan report. Not used in the calculation |
| Depth, effective (cm) | 8.3 | 10.9 | 9.1 | Plan report. Used for TMR and OAR |
| Enters through couch | No | Yes | Yes | Plan report |
| FIELD SIZE | 1 AP | 2 PA | 3 LPO | Source / method |
| Field X (cm) | 12 | 12 | 10 | X1 + X2 |
| Field Y (cm) | 14.5 | 14.5 | 14.5 | Y1 + Y2 |
| Jaw eq. square (cm) | 13.1321 | 13.1321 | 11.8367 | 2ab / (a + b), at isocenter. Used for Sc |
| Blocked eq. square at isocenter (cm) | 12.5572 | 12.5572 | 11.2551 | Jaw eq. sq. x √(MLC area / jaw area) |
| Blocked eq. square at ref. point (cm) | 12.4317 | 12.6828 | 11.12 | x SPD / 100. Used for Sp and TMR |
| Off-axis distance (cm) | 3.3541 | 3.3541 | 3.3541 | √(X² + Y²), at isocenter |
| TMR AND OAR TABLE LOOKUPS | 1 AP | 2 PA | 3 LPO | Source / method |
| TMR table depth, shallower (cm) | 8 | 10 | 9 | 6X TMR tab, nearest shallower row |
| TMR table depth, deeper (cm) | 9 | 11 | 10 | Next depth row |
| TMR at shallower depth | 0.851 | 0.7924 | 0.8137 | Interpolated across eq. square |
| TMR at deeper depth | 0.8212 | 0.7634 | 0.7837 | Interpolated across eq. square |
| OAR table depth, shallower (cm) | 5 | 10 | 5 | OAR tab, 6X depth columns |
| OAR table depth, deeper (cm) | 10 | 15 | 10 | Next depth column |
| OAR at shallower depth | 1.0158 | 1.0124 | 1.0158 | Interpolated across off-axis distance |
| OAR at deeper depth | 1.0124 | 1.0091 | 1.0124 | Interpolated across off-axis distance |
| CHECK FACTORS | 1 AP | 2 PA | 3 LPO | Source / method |
| Output (cGy/MU) | 1 | 1 | 1 | Data rev 7 cover, reference conditions |
| SCD (cm) | 101.5 | 101.5 | 101.5 | Data rev 7 cover, 6X |
| ISF | 1.0511 | 1.0099 | 1.0554 | (SCD / SPD)² |
| Sc | 1.0124 | 1.0124 | 1.0083 | Sc Sp tab, 6X Sc at jaw eq. square |
| Sp | 1.006 | 1.0066 | 1.0028 | Sc Sp tab, 6X Sp at blocked eq. square |
| TMR | 0.8421 | 0.7663 | 0.8107 | Interpolated to effective depth |
| OAR | 1.0136 | 1.0118 | 1.013 | Interpolated to effective depth |
| WF | 1 | 1 | 1 | EDW tab at full Y length; 1 if no wedge |
| CF | 1 | 0.978 | 0.965 | Couch &amp; tray tab, by gantry angle |
| Check dose per MU (cGy/MU) | 0.9137 | 0.7804 | 0.8457 | Product of the factors above |
| MU COMPARISON | 1 AP | 2 PA | 3 LPO | Source / method |
| Field dose at ref. point (cGy) | 110 | 99.3 | 100 | Plan report |
| Check MU | 120.39 | 127.236 | 118.243 | Field dose / check dose per MU |
| Plan MU | 122 | 131 | 123 | Plan report |

… (14 more rows in the original file)

**Sheet: Pelvis\_4fld**

| VA-20396   Pelvis\_4fld |   |   |   |   | PASS |
|---|---|---|---|---|---|
| Pelvis, post-op endometrium, C54.1   \|   Clinac iX S/N 5127   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 6 |   |   |   |   |   |
| Plan approved Dr. Rachel Romero, 2026-03-10 12:20   \|   Rx signed 2026-03-10   \|   First treatment Wed 2026-03-18 |   |   |   |   |   |
| PRESCRIPTION CHECK |   |   |   |   |   |
| Item | Plan report | Signed Rx | Match |   |   |
| Patient ID | VA-20396 | VA-20396 | OK |   |   |
| Plan ID | Pelvis\_4fld | Pelvis\_4fld | OK |   |   |
| Energy | 15X | 15X | OK |   |   |
| Dose per fraction (cGy) | 180 | 180 | OK |   |   |
| Fractions | 25 | 25 | OK |   |   |
| Total dose (cGy) | 4500 | 4500 | OK |   |   |
| Prescription point / isodose | 1 | Ref point 100% | OK |   |   |
| Ref. point dose: field sum vs required (cGy) | 180 | 180 | OK |   |   |
| GEOMETRY (from plan report) | 1 AP | 2 PA | 3 RT LAT | 4 LT LAT | Source / method |
| Gantry (deg) | 0 | 180 | 270 | 90 | Plan report |
| Collimator (deg) | 0 | 0 | 0 | 0 | Plan report. Couch 0 on all fields |
| X1 (cm) | 8.3 | 8.3 | 6 | 6 | Plan report, at isocenter |
| X2 (cm) | 8.3 | 8.3 | 6 | 6 | Plan report |
| Y1 (cm) | 8.5 | 8.5 | 8.5 | 8.5 | Plan report |
| Y2 (cm) | 9 | 9 | 9 | 9 | Plan report |
| MLC open area (cm²) | 260.2 | 260.2 | 199.5 | 199.5 | Plan report, at isocenter |
| Wedge | none | none | none | none | Plan report |
| SSD, central axis (cm) | 88.8 | 89.4 | 81.7 | 81.9 | Plan report. Not used in the calculation |
| SPD (cm) | 100 | 100 | 100 | 100 | Plan report |
| Ref. point offset X (cm) | 0 | 0 | 0 | 0 | Plan report, at isocenter |
| Ref. point offset Y (cm) | 0 | 0 | 0 | 0 | Plan report |
| Depth, physical (cm) | 11.2 | 10.6 | 18.3 | 18.1 | Plan report. Not used in the calculation |
| Depth, effective (cm) | 11 | 11.1 | 19 | 18.7 | Plan report. Used for TMR and OAR |
| Enters through couch | No | Yes | No | No | Plan report |
| FIELD SIZE | 1 AP | 2 PA | 3 RT LAT | 4 LT LAT | Source / method |
| Field X (cm) | 16.6 | 16.6 | 12 | 12 | X1 + X2 |
| Field Y (cm) | 17.5 | 17.5 | 17.5 | 17.5 | Y1 + Y2 |
| Jaw eq. square (cm) | 17.0381 | 17.0381 | 14.2373 | 14.2373 | 2ab / (a + b), at isocenter. Used for Sc |
| Blocked eq. square at isocenter (cm) | 16.1251 | 16.1251 | 13.8768 | 13.8768 | Jaw eq. sq. x √(MLC area / jaw area) |
| Blocked eq. square at ref. point (cm) | 16.1251 | 16.1251 | 13.8768 | 13.8768 | x SPD / 100. Used for Sp and TMR |
| Off-axis distance (cm) | 0 | 0 | 0 | 0 | √(X² + Y²), at isocenter |
| TMR AND OAR TABLE LOOKUPS | 1 AP | 2 PA | 3 RT LAT | 4 LT LAT | Source / method |
| TMR table depth, shallower (cm) | 11 | 11 | 19 | 18 | 15X TMR tab, nearest shallower row |
| TMR table depth, deeper (cm) | 12 | 12 | 20 | 19 | Next depth row |
| TMR at shallower depth | 0.8639 | 0.8639 | 0.695 | 0.714 | Interpolated across eq. square |
| TMR at deeper depth | 0.8429 | 0.8429 | 0.676 | 0.695 | Interpolated across eq. square |
| OAR table depth, shallower (cm) | 10 | 10 | 15 | 15 | OAR tab, 15X depth columns |
| OAR table depth, deeper (cm) | 15 | 15 | 20 | 20 | Next depth column |
| OAR at shallower depth | 1 | 1 | 1 | 1 | Interpolated across off-axis distance |
| OAR at deeper depth | 1 | 1 | 1 | 1 | Interpolated across off-axis distance |
| CHECK FACTORS | 1 AP | 2 PA | 3 RT LAT | 4 LT LAT | Source / method |
| Output (cGy/MU) | 1 | 1 | 1 | 1 | Data rev 7 cover, reference conditions |
| SCD (cm) | 103 | 103 | 103 | 103 | Data rev 7 cover, 15X |
| ISF | 1.0609 | 1.0609 | 1.0609 | 1.0609 | (SCD / SPD)² |
| Sc | 1.0211 | 1.0211 | 1.0147 | 1.0147 | Sc Sp tab, 15X Sc at jaw eq. square |
| Sp | 1.0104 | 1.0104 | 1.0071 | 1.0071 | Sc Sp tab, 15X Sp at blocked eq. square |
| TMR | 0.8639 | 0.8618 | 0.695 | 0.7007 | Interpolated to effective depth |
| OAR | 1 | 1 | 1 | 1 | Interpolated to effective depth |
| WF | 1 | 1 | 1 | 1 | EDW tab at full Y length; 1 if no wedge |
| CF | 1 | 0.986 | 1 | 1 | Couch &amp; tray tab, by gantry angle |
| Check dose per MU (cGy/MU) | 0.9455 | 0.93 | 0.7535 | 0.7597 | Product of the factors above |
| MU COMPARISON | 1 AP | 2 PA | 3 RT LAT | 4 LT LAT | Source / method |
| Field dose at ref. point (cGy) | 50 | 48 | 41 | 41 | Plan report |
| Check MU | 52.8828 | 51.6138 | 54.4119 | 53.9693 | Field dose / check dose per MU |
| Plan MU | 53 | 52 | 54 | 53 | Plan report |

… (14 more rows in the original file)

**Sheet: LtBrst\_Boost\_9E**

| VA-20377   LtBrst\_Boost\_9E |   |   | HOLD |
|---|---|---|---|
| Left breast lumpectomy cavity, C50.412   \|   Clinac iX S/N 5127, 9 MeV   \|   Beam data VAROC-iX-HC rev 7   \|   Plan packet PDF page 7 |   |   |   |
| Plan approved Dr. Rachel Romero, 2026-03-11 17:20   \|   Rx signed 2026-03-11   \|   First treatment Tue 2026-03-17 |   |   |   |
| PRESCRIPTION CHECK |   |   |   |
| Item | Plan report | Signed Rx | Match |
| Patient ID | VA-20377 | VA-20377 | OK |
| Plan ID | LtBrst\_Boost\_9E | LtBrst\_Boost\_9E | OK |
| Energy (MeV, electrons) | 9 | 9 MeV e- | OK |
| Dose per fraction (cGy) | 200 | 200 | OK |
| Fractions | 5 | 5 | OK |
| Total dose (cGy) | 1000 | 1000 | OK |
| Prescription isodose | 0.9 | 90% isodose | OK |
| SETUP | Value |   | Source / method |
| Cone | 10 x 10 cm |   | Setup sheet |
| Insert side a (cm) | 6 |   | Setup sheet, insert E-0312 |
| Insert side b (cm) | 8 |   | Setup sheet |
| Treatment SSD (cm) | 105 |   | Setup sheet: cone clears upper arm at 105 |
| Cavity depth, posterior edge (cm) | 2.6 |   | Setup sheet. No bolus |
| R90, 9 MeV (cm) | 2.8 |   | e- depth dose tab. Covers the cavity depth; information only |
| CHECK FACTORS | Check | Client sheet | Source / method |
| Output, 10 x 10 cone, SSD 100 (cGy/MU) | 1 | 1 | e- inserts tab, open cones, 9 MeV |
| Insert factor, 6 x 6 | 0.986 |   | e- inserts tab, 9 MeV |
| Insert factor, 8 x 8 | 0.996 |   | e- inserts tab, 9 MeV |
| Insert factor, 6 x 8 | 0.991 | 0.991 | Square-root method: √(OF 6x6 · OF 8x8) |
| Gap beyond SSD 100, g (cm) | 5 |   | Treatment SSD - 100 |
| dmax, 9 MeV (cm) | 2.1 |   | e- depth dose tab |
| Insert eq. square (cm) | 6.8571 |   | 2ab / (a + b) |
| Effective SSD (cm) | 80 |   | e- eff SSD tab, 9 MeV, interpolated |
| SSD factor at 105 cm | 0.8885 | not applied | \[(SSDeff + dmax) / (SSDeff + dmax + g)\]² |
| Check dose at dmax per MU (cGy/MU) | 0.8805 | 0.991 | Output x insert factor x SSD factor |
| MU COMPARISON | Check | Client sheet | Source / method |
| Dose per fraction at 90% isodose (cGy) | 200 | 200 | Signed Rx |
| Dose per fraction at dmax (cGy) | 222.222 |   | Rx dose / isodose |
| Check MU | 252.388 |   | Dose at dmax / check dose per MU |
| Plan MU | 224 | 224 | MU sheet: MU per fraction entered in plan |
| Difference | -0.1125 |   | (plan MU - check MU) / check MU. One field, so plan = field |
| WHAT THE PLAN MU WOULD DELIVER | By check factors | Prescribed | Source / method |
| Dose per fraction at 90% isodose (cGy) | 177.504 | 200 | Plan MU x check dose per MU x 0.90 |
| Dose per fraction at dmax (cGy) | 197.227 | 222.222 | Plan MU x check dose per MU |
| Total at 90% isodose if all fractions given (cGy) | 887.521 | 1000 | x fractions |
| LIKELY CAUSE | MU | Client MU | Source / method |
| Check MU with the SSD factor left out | 224.243 | 224 | Same calculation at SSD 100. It reproduces the client MU |
| Output was not corrected for the 105 cm treatment SSD. The client sheet uses the SSD 100 output and insert factor with no SSD term, although the setup on the same page is 105 cm. The correction is 0.888, which accounts for the whole difference. The check entries were rechecked against packet page 7 … |   |   |   |
| RESULT |   |   |   |
| QP-07 case | Electron | Selects the action levels from the table on the Cover |   |
| Plan difference | -0.1125 | Single field |   |
| Largest field difference | -0.1125 | Single field |   |
| Action level, plan | 0.05 | QP-07 section 6 |   |
| Action level, any one field | 0.05 | QP-07 section 6 |   |
| Result | HOLD | PASS needs the difference and the prescription check in order |   |
| Action (QP-07 section 7): HOLD. Do not treat at 224 MU. The client planner corrects the MU sheet and the plan and resends; the physicist clears it before the first fraction on Tue 2026-03-17. The tangents finish Mon 2026-03-16. |   |   |   |
| Blue: entered from the packet.  Green: looked up in the beam-data or Rx export tabs.  Black: calculated. Calculations carry full precision; check MU is shown to 0.1. |   |   |   |

**Sheet: Rx export**

| Signed prescriptions, VAROC record system export 2026-03-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from VAROC\_rx\_export\_2026-03-12.csv. The plan pages look up each prescription here by patient ID. Gray rows go through measured QA and are not part of this record. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| patient\_id | course | plan\_id | site | modality | technique | dose\_per\_fx\_cGy | fractions | total\_cGy | prescribed\_to | physician | rx\_signed | first\_tx | qa\_route |
| VA-20377 | C1 | LtBrst\_Boost\_9E | Left breast boost | 9 MeV e- | En face electron | 200 | 5 | 1000 | 90% isodose | Romero | 2026-03-11 | 2026-03-17 | MU check |
| VA-20385 | C1 | Prost\_VMAT | Prostate/SV | 6X | VMAT 2 arcs | 250 | 28 | 7000 | PTV D95 | Sanders | 2026-03-05 | 2026-03-17 | Measured QA |
| VA-20396 | C1 | Pelvis\_4fld | Pelvis post-op | 15X | 3D 4-field | 180 | 25 | 4500 | Ref point 100% | Romero | 2026-03-10 | 2026-03-18 | MU check |
| VA-20402 | C1 | LtBrst\_Tang | Left breast | 6X | 3D tangents EDW | 267 | 15 | 4005 | Ref point 100% | Romero | 2026-03-11 | 2026-03-17 | MU check |
| VA-20411 | C1 | HN\_VMAT\_SIB | Oropharynx and neck | 6X | VMAT 3 arcs | 212 | 33 | 6996 | PTV70 D95 | Sanders | 2026-03-09 | 2026-03-18 | Measured QA |
| VA-20418 | C1 | WBRT\_6X | Whole brain | 6X | 3D opposed laterals | 300 | 10 | 3000 | Ref point 100% | Romero | 2026-03-11 | 2026-03-16 | MU check |
| VA-20427 | C1 | T12-L3\_APPA | Spine T12-L3 | 15X | 3D AP/PA | 400 | 5 | 2000 | Ref point 100% | Sanders | 2026-03-12 | 2026-03-16 | MU check |
| VA-20431 | C1 | LUL\_3fld | Left upper lobe | 6X | 3D 3-field | 300 | 10 | 3000 | 97% isodose | Sanders | 2026-03-12 | 2026-03-16 | MU check |

**Sheet: Data rev 7 cover**

| Victoria Avenue Radiation Oncology Center (VAROC) |   |
|---|---|
| Hand-calculation beam data  -  Varian Clinac iX, S/N 5127 |   |
| Data set | VAROC-iX-HC, revision 7 |
| Effective | 2025-09-08 |
| Prepared by | Alan Reid, Box Springs Medical Physics Group |
| Reviewed by | Andre Nichols, Box Springs Medical Physics Group |
| Photon reference conditions |   |
| Output | 1.000 cGy/MU at dmax on central axis, 10 x 10 cm, SSD = 100 cm |
| 6X | dmax 1.5 cm; source-calibration distance SCD = 101.5 cm |
| 15X | dmax 3.0 cm; SCD = 103.0 cm |
| Electron reference conditions |   |
| Output | 1.000 cGy/MU at dmax on central axis, 10 x 10 cm cone with open insert, SSD = 100 cm (6, 9, 12, 16 MeV) |
| Daily output is held within 1% of these values; no output correction is applied in second checks. |   |
| Revision history |   |
| rev 4  2018-02 | Physical wedge tables removed (wedges retired). EDW only from this point. |
| rev 5  2019-10 | Tray factor kept for reference only. No block trays in clinical use since 2019-10. |
| rev 6  2022-06 | Couch factors added after IGRT couch top installed. |
| rev 7  2025-09 | Electron insert factors re-measured for 10 x 10 cone. All other tables confirmed at annual QA, no change. |

**Sheet: 6X TMR**

| 6X  Tissue-maximum ratio |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field size = side of equivalent square at the depth of the calculation point (cm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth in cm, water. Normalized to dmax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Equivalent square (cm) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 1.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 0.985 | 0.986 | 0.988 | 0.99 | 0.991 | 0.993 | 0.995 | 0.997 | 0.998 | 0.999 | 1 | 1 | 1 | 1 |
| 3 | 0.952 | 0.956 | 0.961 | 0.965 | 0.969 | 0.975 | 0.98 | 0.985 | 0.989 | 0.991 | 0.994 | 0.997 | 0.999 | 1 |
| 4 | 0.917 | 0.924 | 0.931 | 0.937 | 0.943 | 0.953 | 0.959 | 0.967 | 0.973 | 0.976 | 0.981 | 0.985 | 0.988 | 0.99 |
| 5 | 0.882 | 0.89 | 0.899 | 0.907 | 0.915 | 0.926 | 0.934 | 0.944 | 0.952 | 0.956 | 0.963 | 0.968 | 0.971 | 0.974 |
| 6 | 0.847 | 0.856 | 0.866 | 0.876 | 0.884 | 0.898 | 0.907 | 0.919 | 0.928 | 0.932 | 0.941 | 0.946 | 0.951 | 0.953 |
| 7 | 0.812 | 0.822 | 0.833 | 0.843 | 0.853 | 0.868 | 0.879 | 0.891 | 0.901 | 0.906 | 0.916 | 0.922 | 0.927 | 0.93 |
| 8 | 0.778 | 0.789 | 0.8 | 0.811 | 0.822 | 0.838 | 0.849 | 0.863 | 0.873 | 0.879 | 0.889 | 0.896 | 0.902 | 0.905 |
| 9 | 0.744 | 0.756 | 0.768 | 0.779 | 0.79 | 0.807 | 0.819 | 0.834 | 0.845 | 0.851 | 0.862 | 0.869 | 0.875 | 0.878 |
| 10 | 0.712 | 0.724 | 0.736 | 0.748 | 0.759 | 0.777 | 0.789 | 0.804 | 0.816 | 0.822 | 0.834 | 0.842 | 0.848 | 0.851 |
| 11 | 0.68 | 0.692 | 0.705 | 0.717 | 0.729 | 0.747 | 0.76 | 0.775 | 0.787 | 0.794 | 0.806 | 0.814 | 0.82 | 0.824 |
| 12 | 0.65 | 0.662 | 0.675 | 0.688 | 0.699 | 0.718 | 0.731 | 0.747 | 0.759 | 0.766 | 0.778 | 0.786 | 0.793 | 0.797 |
| 13 | 0.621 | 0.633 | 0.646 | 0.659 | 0.671 | 0.689 | 0.703 | 0.719 | 0.731 | 0.738 | 0.75 | 0.759 | 0.766 | 0.77 |
| 14 | 0.593 | 0.605 | 0.618 | 0.631 | 0.643 | 0.662 | 0.675 | 0.691 | 0.704 | 0.711 | 0.724 | 0.732 | 0.739 | 0.743 |
| 15 | 0.566 | 0.579 | 0.591 | 0.604 | 0.616 | 0.635 | 0.648 | 0.665 | 0.678 | 0.685 | 0.697 | 0.706 | 0.713 | 0.717 |
| 16 | 0.541 | 0.553 | 0.566 | 0.578 | 0.59 | 0.609 | 0.623 | 0.639 | 0.652 | 0.659 | 0.672 | 0.681 | 0.688 | 0.692 |
| 17 | 0.516 | 0.528 | 0.541 | 0.554 | 0.566 | 0.585 | 0.598 | 0.614 | 0.627 | 0.634 | 0.647 | 0.656 | 0.663 | 0.667 |
| 18 | 0.493 | 0.505 | 0.517 | 0.53 | 0.542 | 0.561 | 0.574 | 0.59 | 0.603 | 0.61 | 0.623 | 0.632 | 0.639 | 0.644 |
| 19 | 0.47 | 0.482 | 0.495 | 0.507 | 0.519 | 0.538 | 0.551 | 0.567 | 0.58 | 0.587 | 0.6 | 0.609 | 0.616 | 0.621 |
| 20 | 0.449 | 0.461 | 0.473 | 0.485 | 0.497 | 0.516 | 0.529 | 0.545 | 0.558 | 0.565 | 0.578 | 0.587 | 0.594 | 0.598 |
| 22 | 0.409 | 0.42 | 0.432 | 0.444 | 0.456 | 0.474 | 0.487 | 0.503 | 0.516 | 0.522 | 0.535 | 0.545 | 0.551 | 0.556 |
| 24 | 0.372 | 0.383 | 0.395 | 0.407 | 0.418 | 0.436 | 0.448 | 0.464 | 0.476 | 0.483 | 0.496 | 0.505 | 0.512 | 0.516 |
| 26 | 0.339 | 0.35 | 0.361 | 0.372 | 0.383 | 0.4 | 0.413 | 0.428 | 0.44 | 0.447 | 0.459 | 0.468 | 0.475 | 0.479 |
| 28 | 0.309 | 0.319 | 0.33 | 0.341 | 0.351 | 0.368 | 0.38 | 0.395 | 0.407 | 0.413 | 0.426 | 0.434 | 0.441 | 0.445 |
| 30 | 0.281 | 0.291 | 0.302 | 0.312 | 0.322 | 0.338 | 0.35 | 0.364 | 0.376 | 0.382 | 0.394 | 0.403 | 0.409 | 0.413 |

**Sheet: 15X TMR**

| 15X  Tissue-maximum ratio |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field size = side of equivalent square at the depth of the calculation point (cm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth in cm, water. Normalized to dmax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Equivalent square (cm) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0.978 | 0.98 | 0.982 | 0.984 | 0.986 | 0.988 | 0.99 | 0.991 | 0.992 | 0.993 | 0.994 | 0.995 | 0.996 | 0.996 |
| 5 | 0.955 | 0.959 | 0.962 | 0.966 | 0.969 | 0.973 | 0.976 | 0.978 | 0.98 | 0.981 | 0.984 | 0.985 | 0.987 | 0.987 |
| 6 | 0.932 | 0.936 | 0.941 | 0.946 | 0.95 | 0.956 | 0.959 | 0.963 | 0.965 | 0.967 | 0.97 | 0.972 | 0.974 | 0.975 |
| 7 | 0.907 | 0.913 | 0.918 | 0.924 | 0.929 | 0.936 | 0.94 | 0.945 | 0.948 | 0.95 | 0.954 | 0.956 | 0.959 | 0.96 |
| 8 | 0.882 | 0.889 | 0.895 | 0.902 | 0.907 | 0.915 | 0.92 | 0.925 | 0.929 | 0.931 | 0.936 | 0.939 | 0.941 | 0.943 |
| 9 | 0.858 | 0.865 | 0.872 | 0.879 | 0.885 | 0.894 | 0.899 | 0.905 | 0.909 | 0.911 | 0.916 | 0.92 | 0.923 | 0.924 |
| 10 | 0.833 | 0.841 | 0.849 | 0.856 | 0.862 | 0.872 | 0.877 | 0.884 | 0.888 | 0.891 | 0.896 | 0.9 | 0.903 | 0.905 |
| 11 | 0.809 | 0.817 | 0.825 | 0.833 | 0.84 | 0.85 | 0.856 | 0.862 | 0.867 | 0.87 | 0.876 | 0.88 | 0.883 | 0.885 |
| 12 | 0.786 | 0.794 | 0.802 | 0.81 | 0.817 | 0.828 | 0.834 | 0.841 | 0.846 | 0.849 | 0.855 | 0.86 | 0.863 | 0.865 |
| 13 | 0.763 | 0.771 | 0.78 | 0.788 | 0.795 | 0.806 | 0.812 | 0.82 | 0.825 | 0.828 | 0.835 | 0.839 | 0.843 | 0.845 |
| 14 | 0.74 | 0.749 | 0.757 | 0.766 | 0.773 | 0.784 | 0.791 | 0.798 | 0.804 | 0.807 | 0.814 | 0.819 | 0.822 | 0.825 |
| 15 | 0.718 | 0.727 | 0.736 | 0.744 | 0.752 | 0.763 | 0.77 | 0.778 | 0.783 | 0.787 | 0.794 | 0.799 | 0.802 | 0.805 |
| 16 | 0.696 | 0.705 | 0.714 | 0.723 | 0.731 | 0.742 | 0.749 | 0.757 | 0.763 | 0.766 | 0.774 | 0.779 | 0.783 | 0.785 |
| 17 | 0.675 | 0.685 | 0.694 | 0.703 | 0.711 | 0.722 | 0.729 | 0.737 | 0.743 | 0.746 | 0.754 | 0.759 | 0.763 | 0.766 |
| 18 | 0.655 | 0.664 | 0.674 | 0.682 | 0.691 | 0.702 | 0.709 | 0.717 | 0.723 | 0.727 | 0.735 | 0.74 | 0.744 | 0.747 |
| 19 | 0.635 | 0.645 | 0.654 | 0.663 | 0.671 | 0.683 | 0.69 | 0.698 | 0.704 | 0.708 | 0.716 | 0.721 | 0.725 | 0.728 |
| 20 | 0.616 | 0.626 | 0.635 | 0.644 | 0.652 | 0.664 | 0.671 | 0.679 | 0.686 | 0.689 | 0.697 | 0.703 | 0.707 | 0.71 |
| 22 | 0.58 | 0.589 | 0.598 | 0.607 | 0.615 | 0.627 | 0.635 | 0.643 | 0.65 | 0.653 | 0.661 | 0.667 | 0.672 | 0.674 |
| 24 | 0.545 | 0.554 | 0.564 | 0.573 | 0.581 | 0.593 | 0.6 | 0.609 | 0.615 | 0.619 | 0.627 | 0.633 | 0.638 | 0.641 |
| 26 | 0.512 | 0.522 | 0.531 | 0.54 | 0.548 | 0.56 | 0.568 | 0.576 | 0.583 | 0.587 | 0.595 | 0.601 | 0.606 | 0.609 |
| 28 | 0.482 | 0.491 | 0.5 | 0.509 | 0.517 | 0.529 | 0.537 | 0.545 | 0.552 | 0.556 | 0.564 | 0.571 | 0.575 | 0.578 |
| 30 | 0.453 | 0.462 | 0.472 | 0.48 | 0.488 | 0.5 | 0.508 | 0.516 | 0.523 | 0.527 | 0.535 | 0.541 | 0.546 | 0.549 |

**Sheet: Sc Sp**

| Collimator scatter (Sc) and phantom scatter (Sp) |   |   |   |   |
|---|---|---|---|---|
| Sc: equivalent square of the jaw setting, at isocenter. MLC is tertiary and does not change Sc. EDW fields: use the initial open jaw setting. |   |   |   |   |
| Sp: equivalent square of the MLC-shaped field at the depth of the calculation point. |   |   |   |   |
| Eq. sq. (cm) | 6X Sc | 6X Sp | 15X Sc | 15X Sp |
| 4 | 0.956 | 0.972 | 0.95 | 0.973 |
| 5 | 0.966 | 0.978 | 0.962 | 0.98 |
| 6 | 0.975 | 0.984 | 0.972 | 0.986 |
| 8 | 0.989 | 0.993 | 0.988 | 0.994 |
| 10 | 1 | 1 | 1 | 1 |
| 12 | 1.009 | 1.005 | 1.008 | 1.004 |
| 15 | 1.018 | 1.012 | 1.017 | 1.009 |
| 20 | 1.03 | 1.02 | 1.027 | 1.015 |
| 25 | 1.037 | 1.026 | 1.033 | 1.019 |
| 30 | 1.042 | 1.031 | 1.038 | 1.022 |
| 40 | 1.048 | 1.038 | 1.043 | 1.026 |

… (6 more sheets in the original file: EDW, OAR, Couch &amp; tray, e- inserts, e- eff SSD, e- depth dose)
