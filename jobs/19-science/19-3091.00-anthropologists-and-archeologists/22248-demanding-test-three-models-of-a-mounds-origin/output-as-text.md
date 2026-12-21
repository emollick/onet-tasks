# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halfmoon\_Bayou\_Mound\_A\_calculations.xlsx

[Open the file](output/Halfmoon_Bayou_Mound_A_calculations.xlsx) · Excel workbook, 373 KB

**Sheet: README**

| Halfmoon Bayou (8HI20417): workbook behind "How Mound A came about" |   |   |
|---|---|---|
| Draft for the Research Committee, meeting of 10 February 2026. |   |   |
| How to follow a number |   |   |
| 1. Find it on the Trace sheet, listed in the order of the paper. |   |   |
| 2. Click the calculation cell. Its formula points to other C sheets or to a source sheet. |   |   |
| 3. Source sheets (S03 to S12) name their file. Sheets copied from Excel files keep the same cell addresses, so S08\_Counts!H20 is cell H20 in file 08. |   |   |
| Colors |   |   |
|   | Result |   |
|   | Assumption. Change it to see the effect |   |
|   | Not used, or failed a check |   |
| Blue text | Typed or copied number. Black is a formula or a label |   |
| Sheets |   |   |
| Sheet | What it holds | Source |
| Trace | Each number in the paper, live, with its cell and source |   |
| Model\_tests | Each claim in file 01 and the result | File 01 |
| Issues | Record problems and how each was handled |   |
| C1\_Reservoir | Local shell correction; 1974 carbon-13 correction; sensitivity |   |
| C2\_Dates | All dates, corrected and calibrated, with what each one dates |   |
| C3\_CalGrid | Calibration decade by decade |   |
| C4\_Intervals | Time between fires |   |
| C5\_Pottery | Decorated share, types by context |   |
| C6\_Rims | Wall thickness trend and step tests |   |
| C7\_Fish | Block against column |   |
| C8\_Diet | Dogs, fish and deer |   |
| C9\_Plants | How much corn could be missed |   |
| C10\_Labor | Volumes and person-days |   |
| C11\_Midden | Build-up rates, sherd density, shoreline sand |   |
| C12\_DatingPlan | Recommended dates, cost, decision ages |   |
| S03\_Contexts | Same cell addresses as the source sheet | File 03, sheet "Contexts" |
| S03\_Features | Same cell addresses as the source sheet | File 03, sheet "Features" |
| S05\_C14 | Same cell addresses as the source sheet | File 05, sheet "C14" |
| S08\_Counts | Same cell addresses as the source sheet | File 08, sheet "Counts" |
| S08\_Rims | Same cell addresses as the source sheet | File 08, sheet "Rims" |
| S08\_ThinSections | Same cell addresses as the source sheet | File 08, sheet "Thin sections" |
| S10\_FishBlock | Same cell addresses as the source sheet | File 10, sheet "Fish, block" |
| S10\_FishColumn | Same cell addresses as the source sheet | File 10, sheet "Fish, column" |
| S10\_Quahog | Same cell addresses as the source sheet | File 10, sheet "Quahog season" |
| S10\_Dogs | Same cell addresses as the source sheet | File 10, sheet "Dog isotopes" |
| S10\_Baseline | Same cell addresses as the source sheet | File 10, sheet "Baseline isotopes" |
| S02\_Field | Typed | File 02, Tables 1 and 2 and text |
| S04\_Profile | Read off the drawing | File 04, scaled drawing |
| S06\_LabReports | Typed, checked against file 05 and against F14C | File 06, pages 1 to 4 |
| S07\_1974 | Typed | File 07, pages 1 to 3 |
| S09\_Plants | Typed | File 09, Table 1 and text |
| S11\_Cores | Typed. C4 to C6 have no sand: "midden unbroken" | File 11, core log |
| S12\_CalTable | Copied | File 12 |
| Method in brief |   |   |
| Calibration uses file 12 only. It is a hand reading of IntCal20, so 15 years of reading error is added to every date. Results are good to about a century. |   |   |
| For plant dates the paper quotes the lab's ranges. The table adds a thin tail to a few of them; the main blocks agree to about 10 years. |   |   |
| File 01 holds claims, not data, so it has no source sheet. Its claims are on Model\_tests. |   |   |

**Sheet: Trace**

| Trace: from a number in the paper to its source |   |   |   |   |   |
|---|---|---|---|---|---|
| Read left to right. "Live value" recalculates. Click the calculation cell to go there; its formula leads to a source sheet (S...). |   |   |   |   |   |
| Section of paper | What it is | As used in paper | Live value | Calculation cell | Source |
| Summary, 7 | Cost of seven dates | \$2,765 | 2765 | C12\_DatingPlan!F10 | File 02 Table 2 |
| 2 | Shell minus plant, F.21 / F.14 / F.9 | 390, 395, 375 | 390 | C1\_Reservoir!H5 | File 06 report 22-118; C1 cells H5:H7 |
| 2 | Local correction | 387 | 386.667 | C1\_Reservoir!B11 | File 06; three sealed pits |
| 2 | ± on it | 20 | 20.4124 | C1\_Reservoir!B12 | File 06 |
| 2 | Carbon-13 correction to 1974 shell | 412 | 411.828 | C1\_Reservoir!B20 | File 07 letter; shell δ13C from file 06 |
| 2 | GRL-211 corrected | 1295 | 1295.16 | C2\_Dates!K31 | File 07 |
| 2, 4.3 | GRL-211 from | 610 | 610 | C2\_Dates!M31 | File 07, file 12 |
| 2, 4.3 | GRL-211 to | 940 | 940 | C2\_Dates!N31 | File 07, file 12 |
| 4.3 | GRL-211 center | 740 | 740 | C2\_Dates!O31 | File 07, file 12 |
| 2, 4.2 | F.18 shell from | 990 | 990 | C2\_Dates!M26 | File 06 report 24-209, file 12 |
| 2, 4.2 | F.18 shell to | 1150 | 1150 | C2\_Dates!N26 | File 06, file 12 |
| 2 | Built-in age of the cypress ("about 180") | 182 | 181.667 | C1\_Reservoir!B14 | File 06; wood identified in file 09 |
| 3 | Fire before mound to fire on Summit 2, most likely | 100 | 100 | C4\_Intervals!B6 | SAL-4701, SAL-4710 |
| 3 | From | 20 | 20 | C4\_Intervals!B7 |   |
| 3 | To | 230 | 230 | C4\_Intervals!B8 |   |
| 3 | Fires on Summits 2 and 3, most likely ("nearer 200") | 180 | 180 | C4\_Intervals!C6 | SAL-4710, SAL-4712 |
| 3 | From | 50 | 50 | C4\_Intervals!C7 |   |
| 3 | To | 240 | 240 | C4\_Intervals!C8 |   |
| 4.1 | Chance Summit 1 fire is before AD 1000 ("one in five" after) | 79% | 0.7878 | C2\_Dates!Q20 | File 06, file 12 |
| 4.1 | Village decorated before AD 1000 | 5% | 0.0516 | C5\_Pottery!D12 | File 08 Counts |
| 4.1 | Mound contexts pooled, as Model 1 | 38% | 0.383 | C5\_Pottery!D14 | File 08 Counts |
| 4.1 | Mound B deposit decorated | 41% | 0.4104 | C5\_Pottery!L9 | File 08 Counts; file 07 notes p. 2 |
| 4.1 | Summits 1 and 2 decorated | 35% | 0.3469 | C5\_Pottery!D16 | File 08 Counts |
| Fig. 3a | Fill, Stages 1 and 2 | 5% | 0.0499 | C5\_Pottery!D18 | File 08 Counts |
| Fig. 3a | Village Levels 4 to 1 | 6% | 0.0618 | C5\_Pottery!D13 | File 08 Counts |
| Fig. 3a | Summit 3 and F.12 | 36% | 0.3628 | C5\_Pottery!D17 | File 08 Counts |
| 4.1 | Village lowest level share ("4 to 7") | 4% | 0.0424 | C5\_Pottery!B9 | File 08 Counts |
| 4.1 | Village highest level share | 7% | 0.0665 | C5\_Pottery!J9 | File 08 Counts |
| 4.1 | Sherds on Summits 1 and 2 | 212 | 212 | C5\_Pottery!B44 | File 08 Counts |
| 4.1 | Late types there | 0 | 0 | C5\_Pottery!B45 | File 08 Counts |
| 4.1 | Late types, Summit 3 | 59 | 59 | C5\_Pottery!B47 | File 08 Counts |
| 4.1 | Sherds, Summit 3 | 193 | 193 | C5\_Pottery!T38 | File 08 Counts |
| 4.1 | Late types, F.12 | 20 | 20 | C5\_Pottery!B48 | File 08 Counts |
| 4.1 | Sherds, F.12 | 30 | 30 | C5\_Pottery!S38 | File 08 Counts |
| 4.1 | Thin sections local ("the other three") | 3 | 3 | C5\_Pottery!B52 | File 08 Thin sections |
| 4.1 | Cob age (BP); lab gives after AD 1660 | 145 | 145 | C2\_Dates!E34 | File 06 report 25-377 |
| 4.1 | Dogs, mean carbon | -10.4 | -10.4111 | C8\_Diet!B18 | File 10 Dog isotopes |
| 4.1 | Dogs, mean nitrogen | 11.6 | 11.5889 | C8\_Diet!B19 | File 10 Dog isotopes |
| 4.1 | Dogs before mound, carbon | -10.4 | -10.425 | C8\_Diet!B20 | File 10 |
| 4.1 | Sound dogs | 9 | 9 | C8\_Diet!B17 | File 10 |
| 4.1 | DG-06 yield (%) | 0.6 | 0.6 | C8\_Diet!C10 | File 10 |
| 4.1 | DG-06 C:N | 4.2 | 4.2 | C8\_Diet!D10 | File 10 |
| 4.1 | Volume, Stages 1 and 2 (m3) | 1,371 | 1371.25 | C10\_Labor!F6 | File 02 Table 1. Model 1 rounds to 1,370 |
| 4.1 | Person-days per m3 | 1.5 | 1.5179 | C10\_Labor!B22 | Assumptions in C10 |
| 4.1 | Person-days ("some 2,060") | 2,057 | 2056.88 | C10\_Labor!D25 | C10 |
| 4.1 | Working days ("about 90") | 91 | 91.4167 | C10\_Labor!F25 | File 02 section 5; C10 |
| 4.1 | Harsh case, years | 27 | 27.425 | C10\_Labor!G26 | C10 |
| 4.2 | SAL-4703 from | 450 | 450 | C2\_Dates!M19 | File 06, file 12 |
| 4.2 | SAL-4703 to | 620 | 620 | C2\_Dates!N19 | File 06, file 12 |
| 4.2 | Rim wall, Level 10 (mm) | 9.2 | 9.1533 | C6\_Rims!C5 | File 08 Rims |
| 4.2 | Rim wall, Level 1 (mm) | 6.6 | 6.6385 | C6\_Rims!C14 | File 08 Rims |
| 4.2 | Change per level (mm) | -0.3 | -0.2743 | C6\_Rims!C20 | File 08 Rims |
| Fig. 3b | Village rims | 216 | 216 | C6\_Rims!C23 | File 08 Rims |
| 4.2 | Local clay, village rims | 96% | 0.963 | C6\_Rims!C35 | File 08 Rims |
| 4.2 | Fish bone, Level 10 block | 412 | 412 | C7\_Fish!C5 | File 10 Fish, block |
| 4.2 | Fish bone, Level 1 block | 9,860 | 9860 | C7\_Fish!C14 | File 10 Fish, block |
| 4.2 | Column, lowest of Levels 10 to 4 | 409 | 409 | C7\_Fish!B22 | File 10 Fish, column |

… (30 more rows in the original file)

**Sheet: Model\_tests**

| Every claim the authors rest on, and how it came out |   |   |   |   |
|---|---|---|---|---|
| One row per claim in file 01. This is the working behind Tables 3 to 6 of the paper. |   |   |   |   |
| Model | Claim (file 01) | Finding | Result | Where checked |
| 1 | Decorated pottery 5% before AD 1000, 38% in mound contexts | Sums correct. Pools Mound B (AD 510-640, 41%). Share depends on place, not date | Does not support | C5\_Pottery A |
| 1 | Shell-tempered pottery on the first summit, in F.12 | F.12 is cut from Summit 3 (file 04). None on Summits 1 and 2 | Contradicts | S04\_Profile; C5\_Pottery B, C |
| 1 | Charred cob on Summit 2 | 145 ± 20 BP. Came with fence post F.26 | Contradicts | S06\_LabReports; S03\_Features |
| 1 | Dogs near -10‰ are corn-fed | Match bay fish in carbon and nitrogen; same before the mound. DG-06 collagen failed | Does not support | C8\_Diet |
| 1 | 1,370 m3 needed outside labor | Volume correct. About 90 days for 20-25 carriers | Does not support | C10\_Labor |
| 1 | Copper on Summit 3 | Real contact, AD 1150-1250. Silent on the start | Supports later links | S03\_Contexts |
| 2 | Mound-body dates run from the 400s | Shells are from older midden, and lie out of order | Does not support | C2\_Dates; S03\_Contexts |
| 2 | Summit 2 in use by AD 760-900 | Cypress heartwood, about 180 years old when burned | Does not support | C1\_Reservoir row 8, B14; S09\_Plants |
| 2 | Plain pottery does not change | It thins steadily with no step | Wrong as stated, but supports continuity | C6\_Rims |
| 2 | Fish bone climbs all the way up | Screen change. Column flat to Level 4, up 1.7 times after | Contradicts timing | C7\_Fish |
| 3 | No Block N dates AD 640-870 | Samples from Levels 6 and 7 never sent. Levels full of living debris | Does not support | S03\_Contexts; C11\_Midden; S10\_Quahog |
| 3 | Unit 7 sand shows the same hole | Wave-laid sand that cut away midden | Does not support | S11\_Cores |
| 3 | GRL-211 is 870 BP after correction | Carbon-13 step left out. About 1295 BP, AD 610-940 | Contradicts | C1\_Reservoir; C2\_Dates |
| 3 | The mound went up fast | True of Stages 1 and 2. Model 1 expects the same | Does not separate models | C4\_Intervals |
| 4 | Two quick stages, stop, then Stage 3 with new goods | Fits. Proposed after the evidence was seen, so not an independent test | Fits | C2, C4, C5 |
| 4 | Village carried on through the pause | Thinnest build-up in the column, about 4 cm per century | Weak point | C11\_Midden G9 |

**Sheet: C1\_Reservoir**

| C1. Local reservoir offset and the 1974 shell correction |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each pair is plant and shell from one closed pit. Offset = shell age minus plant age. |   |   |   |   |   |   |   |   |   |
| Pair | Plant lab no. | Plant age | ± | Shell lab no. | Shell age | ± | Offset | ± | Use |
| Level 8, F.21 | SAL-4103 | 1485 | 25 | SAL-4104 | 1875 | 25 | 390 | 35.3553 | Used. Sealed under 8 cm unbroken shell |
| Level 5, F.14 | SAL-4105 | 1130 | 25 | SAL-4106 | 1525 | 25 | 395 | 35.3553 | Used. Clay-capped |
| Level 3, F.9 | SAL-4108 | 885 | 25 | SAL-4109 | 1260 | 25 | 375 | 35.3553 | Used. Sealed. Shell is whelk, not quahog |
| Summit 2, F.18 | SAL-4709 | 1190 | 25 | SAL-4710 | 1395 | 25 | 205 | 35.3553 | Not used. The "plant" is cypress heartwood |
| Offset used |   |   |   |   |   |   |   |   |   |
| Mean of three pairs | 386.667 |   |   |   |   |   |   |   |   |
| ± of mean | 20.4124 |   |   |   |   |   |   |   |   |
| Chi-square, 2 df | 0.1733 | Below 5.99, so the three pairs agree |   |   |   |   |   |   |   |
| F.18 offset short of local value by | 181.667 | 14C years. This is the built-in age of the cypress wood |   |   |   |   |   |   |   |
| ± | 40.8248 |   |   |   |   |   |   |   |   |
| Carbon-13 correction for GRL-211 and GRL-212 (ages as counted, never normalized) |   |   |   |   |   |   |   |   |   |
| Mean δ13C, 8 shells from this site (‰) | -0.0125 |   |   |   |   |   |   |   |   |
| Assumed ± on that (‰) | 1 |   |   |   |   |   |   |   |   |
| Correction to add (14C years) | 411.828 | Stuiver and Polach (1977) normalization to -25‰ |   |   |   |   |   |   |   |
| ± | 16.9111 |   |   |   |   |   |   |   |   |
| Net change to a 1974 shell age | 25.161 | The two corrections nearly cancel. File 01 took off 400 without adding the first |   |   |   |   |   |   |   |
| Table reading error (14C years) | 15 | File 12 header. Added to every date read from the table |   |   |   |   |   |   |   |
| How far off could the offset be before SAL-4702 (Stage 1 fill) left the AD 640 to 870 stretch? |   |   |   |   |   |   |   |   |   |
| Offset tried | Adjusted age | Share of years in 640-870 |   |   |   |   |   |   |   |
| 200 | 1450 | 0.1609 |   |   |   |   |   |   |   |
| 225 | 1425 | 0.3564 |   |   |   |   |   |   |   |
| 250 | 1400 | 0.629 |   |   |   |   |   |   |   |
| 275 | 1375 | 0.8735 |   |   |   |   |   |   |   |
| 300 | 1350 | 0.9795 |   |   |   |   |   |   |   |
| 325 | 1325 | 0.9984 |   |   |   |   |   |   |   |
| 350 | 1300 | 0.9998 |   |   |   |   |   |   |   |
| 375 | 1275 | 0.9987 |   |   |   |   |   |   |   |
| 400 | 1250 | 0.9925 |   |   |   |   |   |   |   |
| 425 | 1225 | 0.9669 |   |   |   |   |   |   |   |
| 450 | 1200 | 0.881 |   |   |   |   |   |   |   |
| 475 | 1175 | 0.6457 |   |   |   |   |   |   |   |
| 500 | 1150 | 0.2851 |   |   |   |   |   |   |   |

**Sheet: C2\_Dates**

| C2. Every date: corrections, calibration and what it dates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Adjusted age = lab age + carbon-13 correction - reservoir offset. Calendar columns come from C3\_CalGrid. Rounded to decades, read as centuries. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab no. | Context in register | Position used in paper | Material (file 09) | Lab age BP | ± | + 13C corr. | ± | - Reservoir | ± | Adjusted age | ± all | Cal AD from | Cal AD to | Median | Share in 640-870 |
| SAL-4102 | Village Level 10 | Village Level 10 | Hickory nutshell | 1590 | 25 | 0 | 0 | 0 | 0 | 1590 | 29.1548 | 420 | 540 | 470 | 0 |
| SAL-4103 | Village Level 8, F.21 | Village Level 8 | Hickory nutshell | 1485 | 25 | 0 | 0 | 0 | 0 | 1485 | 29.1548 | 540 | 630 | 590 | 0.0183 |
| SAL-4104 | Village Level 8, F.21 | Village Level 8 | Quahog | 1875 | 25 | 0 | 0 | 386.667 | 20.4124 | 1488.33 | 35.5903 | 520 | 640 | 580 | 0.0287 |
| SAL-4105 | Village Level 5, F.14 | Village Level 5 | Saw palmetto seed | 1130 | 25 | 0 | 0 | 0 | 0 | 1130 | 29.1548 | 870 | 990 | 930 | 0.0417 |
| SAL-4106 | Village Level 5, F.14 | Village Level 5 | Quahog | 1525 | 25 | 0 | 0 | 386.667 | 20.4124 | 1138.33 | 35.5903 | 820 | 990 | 920 | 0.1585 |
| SAL-4107 | Village Level 4 | Village Level 4 | Hickory nutshell | 1015 | 25 | 0 | 0 | 0 | 0 | 1015 | 29.1548 | 990 | 1120 | 1020 | 0 |
| SAL-4108 | Village Level 3, F.9 | Village Level 3 base | Hickory nutshell | 885 | 25 | 0 | 0 | 0 | 0 | 885 | 29.1548 | 1050 | 1220 | 1170 | 0 |
| SAL-4109 | Village Level 3, F.9 | Village Level 3 base | Whelk | 1260 | 25 | 0 | 0 | 386.667 | 20.4124 | 873.333 | 35.5903 | 1050 | 1240 | 1180 | 0 |
| SAL-4110 | Village Level 2 | Village Level 2 | Hickory nutshell | 690 | 25 | 0 | 0 | 0 | 0 | 690 | 29.1548 | 1270 | 1390 | 1300 | 0 |
| SAL-4111 | Village Level 1 | Village Level 1 | Hickory nutshell | 480 | 25 | 0 | 0 | 0 | 0 | 480 | 29.1548 | 1420 | 1450 | 1440 | 0 |
| SAL-4388 | Unit 7, 7-04, F.30 | Unit 7 below sand | Hickory nutshell | 1560 | 25 | 0 | 0 | 0 | 0 | 1560 | 29.1548 | 430 | 550 | 500 | 0 |
| SAL-4389 | Unit 7, 7-02 | Unit 7 above sand | Hickory nutshell | 790 | 25 | 0 | 0 | 0 | 0 | 790 | 29.1548 | 1220 | 1270 | 1250 | 0 |
| SAL-4701 | 4-10, F.23 | Pre-mound surface | Hickory nutshell | 1125 | 25 | 0 | 0 | 0 | 0 | 1125 | 29.1548 | 880 | 990 | 930 | 0.0263 |
| SAL-4702 | 4-09 lower | Stage 1 fill | Quahog | 1650 | 25 | 0 | 0 | 386.667 | 20.4124 | 1263.33 | 35.5903 | 680 | 850 | 740 | 0.997 |
| SAL-4703 | 4-09 upper | Stage 1 fill | Quahog | 1905 | 25 | 0 | 0 | 386.667 | 20.4124 | 1518.33 | 35.5903 | 450 | 620 | 550 | 0.0039 |
| SAL-4704 | 4-08, F.17 | Summit 1 | Saw palmetto seed | 1070 | 25 | 0 | 0 | 0 | 0 | 1070 | 29.1548 | 900 | 1010 | 980 | 0.0001 |
| SAL-4705 | 4-08, F.12 | Summit 3 | Hickory nutshell | 860 | 25 | 0 | 0 | 0 | 0 | 860 | 29.1548 | 1060 | 1250 | 1200 | 0 |
| SAL-4706 | 4-07 lower | Stage 2 fill | Quahog | 1580 | 25 | 0 | 0 | 386.667 | 20.4124 | 1193.33 | 35.5903 | 710 | 940 | 830 | 0.8371 |
| SAL-4707 | 4-07 upper | Stage 2 fill | Quahog | 1790 | 25 | 0 | 0 | 386.667 | 20.4124 | 1403.33 | 35.5903 | 590 | 670 | 640 | 0.591 |
| SAL-4708 | 4-07 | Stage 2 fill | Hickory nutshell | 1085 | 25 | 0 | 0 | 0 | 0 | 1085 | 29.1548 | 900 | 1000 | 960 | 0.0004 |
| SAL-4709 | 4-06, F.18 | Summit 2 | Cypress heartwood | 1190 | 25 | 0 | 0 | 0 | 0 | 1190 | 29.1548 | 760 | 940 | 840 | 0.8546 |
| SAL-4710 | 4-06, F.18 | Summit 2 | Quahog | 1395 | 25 | 0 | 0 | 386.667 | 20.4124 | 1008.33 | 35.5903 | 990 | 1150 | 1020 | 0 |
| SAL-4711 | 4-04 | Stage 3 fill | Hickory nutshell | 905 | 25 | 0 | 0 | 0 | 0 | 905 | 29.1548 | 1050 | 1210 | 1130 | 0 |
| SAL-4712 | 4-03, F.11 | Summit 3 | Saw palmetto seed | 850 | 25 | 0 | 0 | 0 | 0 | 850 | 29.1548 | 1160 | 1250 | 1210 | 0 |
| SAL-4713 | 4-01b, F.6 | Summit 4 | Hickory nutshell | 590 | 25 | 0 | 0 | 0 | 0 | 590 | 29.1548 | 1310 | 1410 | 1350 | 0 |
| SAL-4714 | Mound B east-side deposit | Mound B edge | Hickory nutshell | 1505 | 25 | 0 | 0 | 0 | 0 | 1505 | 29.1548 | 470 | 630 | 570 | 0.0036 |
| GRL-211 | Trench 1, stratum S-1 | Pre-mound midden | Whelk and quahog | 1270 | 75 | 411.828 | 16.9111 | 386.667 | 20.4124 | 1295.16 | 80.9485 | 610 | 940 | 740 | 0.8934 |
| GRL-212 | Trench 1, stratum S-2 | Mound fill, stage not known | Quahog | 1100 | 80 | 411.828 | 16.9111 | 386.667 | 20.4124 | 1125.16 | 85.6017 | 680 | 1120 | 910 | 0.3771 |
| GRL-213 | Trench 1, stratum S-3 | Summit 3 | Wood, not identified | 880 | 80 | 0 | 0 | 0 | 0 | 880 | 81.3941 | 1020 | 1270 | 1150 | 0.0002 |
| SAL-5236 | 4-06, FS 588 | Intrusive | Maize cob | 145 | 20 |   |   |   |   |   |   |   |   |   |   |
| Used: "Yes" = dates the event. "Offset" = shell half of a pair, used to get the offset. "Source" = dates the midden the fill was dug from, not the building. "Limit" = building is this age or later. "Support" = agrees but too coarse or too uncertain to lean on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the likely years fall in two blocks, "from" and "to" span both. Table and lab ranges for the plant samples agree to within about 10 years at each end, which is the check on the method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: C3\_CalGrid**

| C3. Calibration grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For each calendar decade: how well the table age fits the sample, scaled to sum to 1, then the smallest set of decades holding 95.4%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block 1 (columns D on): fit = exp(-(table age - adjusted age)^2 / (2 x error^2)). Block 2 (AN on): share of total. Block 3 (BX on): 1 if inside the 95% set. Block 4 (DH on): running total, for the median. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Age |   | 1590 | 1485 | 1488.33 | 1130 | 1138.33 | 1015 | 885 | 873.333 | 690 | 480 | 1560 | 790 | 1125 | 1263.33 |
| ± all |   | 29.1548 | 29.1548 | 35.5903 | 29.1548 | 35.5903 | 29.1548 | 29.1548 | 35.5903 | 29.1548 | 29.1548 | 29.1548 | 29.1548 | 29.1548 | 35.5903 |
| cal AD | Table 14C | SAL-4102 | SAL-4103 | SAL-4104 | SAL-4105 | SAL-4106 | SAL-4107 | SAL-4108 | SAL-4109 | SAL-4110 | SAL-4111 | SAL-4388 | SAL-4389 | SAL-4701 | SAL-4702 |
| 300 | 1745 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 310 | 1745 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 320 | 1740 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 330 | 1725 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 340 | 1710 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 350 | 1700 | 0.0008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 360 | 1690 | 0.0028 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 370 | 1685 | 0.0049 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0 | 0 |
| 380 | 1685 | 0.0049 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0 | 0 |
| 390 | 1675 | 0.0143 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0004 | 0 | 0 | 0 |
| 400 | 1665 | 0.0366 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0015 | 0 | 0 | 0 |
| 410 | 1650 | 0.1203 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0085 | 0 | 0 | 0 |
| 420 | 1625 | 0.4865 | 0 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0833 | 0 | 0 | 0 |
| 430 | 1600 | 0.9429 | 0.0004 | 0.0073 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3902 | 0 | 0 | 0 |
| 440 | 1590 | 1 | 0.0015 | 0.0169 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.589 | 0 | 0 | 0 |
| 450 | 1585 | 0.9854 | 0.0028 | 0.025 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6924 | 0 | 0 | 0 |
| 460 | 1580 | 0.9429 | 0.0049 | 0.0363 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7903 | 0 | 0 | 0 |
| 470 | 1575 | 0.876 | 0.0085 | 0.0516 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.876 | 0 | 0 | 0 |
| 480 | 1575 | 0.876 | 0.0085 | 0.0516 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.876 | 0 | 0 | 0 |
| 490 | 1575 | 0.876 | 0.0085 | 0.0516 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.876 | 0 | 0 | 0 |
| 500 | 1575 | 0.876 | 0.0085 | 0.0516 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.876 | 0 | 0 | 0 |
| 510 | 1575 | 0.876 | 0.0085 | 0.0516 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.876 | 0 | 0 | 0 |
| 520 | 1570 | 0.7903 | 0.0143 | 0.0719 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9429 | 0 | 0 | 0 |
| 530 | 1560 | 0.589 | 0.0366 | 0.1317 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 540 | 1540 | 0.2298 | 0.1687 | 0.3486 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7903 | 0 | 0 | 0 |
| 550 | 1520 | 0.056 | 0.4865 | 0.6731 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3902 | 0 | 0 | 0 |
| 560 | 1505 | 0.0143 | 0.7903 | 0.8961 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.1687 | 0 | 0 | 0 |
| 570 | 1495 | 0.0049 | 0.9429 | 0.9826 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0833 | 0 | 0 | 0 |
| 580 | 1490 | 0.0028 | 0.9854 | 0.9989 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.056 | 0 | 0 | 0 |
| 590 | 1485 | 0.0015 | 1 | 0.9956 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0366 | 0 | 0 | 0 |
| 600 | 1475 | 0.0004 | 0.9429 | 0.9322 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0143 | 0 | 0 | 0 |
| 610 | 1460 | 0 | 0.6924 | 0.7284 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0028 | 0 | 0 | 0 |
| 620 | 1450 | 0 | 0.4865 | 0.5599 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0008 | 0 | 0 | 0 |
| 630 | 1440 | 0 | 0.3039 | 0.3977 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0 | 0 | 0 |
| 640 | 1425 | 0 | 0.1203 | 0.2053 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 650 | 1395 | 0 | 0.0085 | 0.0321 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0011 |
| 660 | 1355 | 0 | 0 | 0.0009 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0363 |
| 670 | 1325 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2229 |
| 680 | 1305 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5039 |
| 690 | 1285 | 0 | 0 | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.8308 |
| 700 | 1275 | 0 | 0 | 0 | 0 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9477 |
| 710 | 1270 | 0 | 0 | 0 | 0 | 0.0011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9826 |
| 720 | 1265 | 0 | 0 | 0 | 0 | 0.0018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9989 |
| 730 | 1270 | 0 | 0 | 0 | 0 | 0.0011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9826 |
| 740 | 1265 | 0 | 0 | 0 | 0 | 0.0018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9989 |
| 750 | 1265 | 0 | 0 | 0 | 0 | 0.0018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9989 |
| 760 | 1255 | 0 | 0 | 0 | 0.0001 | 0.0046 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.973 |
| 770 | 1245 | 0 | 0 | 0 | 0.0004 | 0.0112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0.8757 |
| 780 | 1220 | 0 | 0 | 0 | 0.0085 | 0.0719 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0049 | 0.4765 |
| 790 | 1215 | 0 | 0 | 0 | 0.0143 | 0.0983 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0085 | 0.3977 |
| 800 | 1220 | 0 | 0 | 0 | 0.0085 | 0.0719 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0049 | 0.4765 |
| 810 | 1215 | 0 | 0 | 0 | 0.0143 | 0.0983 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0085 | 0.3977 |
| 820 | 1210 | 0 | 0 | 0 | 0.0232 | 0.1317 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0143 | 0.3254 |
| 830 | 1205 | 0 | 0 | 0 | 0.0366 | 0.173 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0232 | 0.261 |

… (77 more rows and more columns in the original file)

**Sheet: C4\_Intervals**

| C4. How long between events on the mound |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Chance of each gap in decades between two dated events, given that the first came before the second. |   |   |   |   |   |   |   |   |   |   |
| Gap (years) | Last fire before Stage 1 to fire on Summit 2 | Fire on Summit 2 to fire on Summit 3 | Fire on Summit 2 to nutshell in Stage 3 fill | Village Level 8 pit to Level 5 pit | Village Level 4 to pit at base of Level 3 |   |   |   |   |   |
| Lab nos. | SAL-4701 to SAL-4710 | SAL-4710 to SAL-4712 | SAL-4710 to SAL-4711 | SAL-4103 to SAL-4105 | SAL-4107 to SAL-4108 |   |   |   |   |   |
| Median gap | 100 | 180 | 100 | 340 | 150 |   |   |   |   |   |
| 95% from | 20 | 50 | 10 | 260 | 30 |   |   |   |   |   |
| 95% to | 230 | 240 | 200 | 420 | 220 |   |   |   |   |   |
| Chance of 100 years or more | 0.5448 | 0.8896 | 0.5399 | 1 | 0.7781 |   |   |   |   |   |
| Chance of 50 years or more | 0.9037 | 0.9811 | 0.826 | 1 | 0.9342 |   |   |   |   |   |
| Gap (years) | Chance | Chance | Chance | Chance | Chance | Running share | Running share | Running share | Running share | Running share |
| 0 | 0.0033 | 0.0007 | 0.0141 | 0 | 0.0019 | 0.0033 | 0.0007 | 0.0152 | 0 | 0.0019 |
| 10 | 0.0073 | 0.0014 | 0.0201 | 0 | 0.0038 | 0.0107 | 0.0021 | 0.0369 | 0 | 0.0058 |
| 20 | 0.0155 | 0.0029 | 0.0305 | 0 | 0.0095 | 0.0263 | 0.005 | 0.0698 | 0 | 0.0154 |
| 30 | 0.0276 | 0.0053 | 0.0431 | 0 | 0.0196 | 0.054 | 0.0103 | 0.1163 | 0 | 0.0352 |
| 40 | 0.0421 | 0.0085 | 0.0536 | 0 | 0.0303 | 0.0963 | 0.0189 | 0.174 | 0 | 0.0658 |
| 50 | 0.0563 | 0.0119 | 0.0586 | 0 | 0.0364 | 0.1529 | 0.0308 | 0.2371 | 0 | 0.1026 |
| 60 | 0.0671 | 0.0153 | 0.0577 | 0 | 0.0356 | 0.2205 | 0.0462 | 0.2993 | 0 | 0.1386 |
| 70 | 0.0744 | 0.0187 | 0.0534 | 0 | 0.0309 | 0.2953 | 0.0649 | 0.3568 | 0 | 0.1698 |
| 80 | 0.0785 | 0.0216 | 0.0491 | 0 | 0.0266 | 0.3742 | 0.0866 | 0.4097 | 0 | 0.1967 |
| 90 | 0.0805 | 0.0237 | 0.0467 | 0 | 0.0249 | 0.4552 | 0.1104 | 0.4601 | 0 | 0.2219 |
| 100 | 0.0812 | 0.0249 | 0.0469 | 0 | 0.0257 | 0.5369 | 0.1354 | 0.5107 | 0 | 0.2479 |
| 110 | 0.079 | 0.0251 | 0.0495 | 0 | 0.0291 | 0.6164 | 0.1606 | 0.564 | 0 | 0.2773 |
| 120 | 0.0721 | 0.0262 | 0.054 | 0 | 0.037 | 0.6889 | 0.1868 | 0.6222 | 0 | 0.3147 |
| 130 | 0.0606 | 0.0308 | 0.0586 | 0 | 0.0516 | 0.7499 | 0.2177 | 0.6854 | 0 | 0.3668 |
| 140 | 0.0471 | 0.0405 | 0.0602 | 0 | 0.0709 | 0.7973 | 0.2584 | 0.7503 | 0 | 0.4384 |
| 150 | 0.0347 | 0.0554 | 0.0571 | 0.0001 | 0.0883 | 0.8322 | 0.314 | 0.8118 | 0.0001 | 0.5277 |
| 160 | 0.027 | 0.0732 | 0.0496 | 0.0002 | 0.0971 | 0.8594 | 0.3875 | 0.8653 | 0.0003 | 0.6258 |
| 170 | 0.0236 | 0.0896 | 0.0401 | 0.0003 | 0.0958 | 0.8832 | 0.4774 | 0.9085 | 0.0005 | 0.7226 |
| 180 | 0.022 | 0.1012 | 0.0304 | 0.0005 | 0.087 | 0.9054 | 0.5789 | 0.9412 | 0.001 | 0.8105 |
| 190 | 0.0206 | 0.1046 | 0.0217 | 0.0007 | 0.0726 | 0.9261 | 0.6839 | 0.9646 | 0.0017 | 0.8839 |
| 200 | 0.0185 | 0.0972 | 0.0144 | 0.0011 | 0.0537 | 0.9447 | 0.7814 | 0.9801 | 0.0028 | 0.9382 |
| 210 | 0.0157 | 0.0806 | 0.0084 | 0.0015 | 0.0332 | 0.9605 | 0.8624 | 0.9892 | 0.0043 | 0.9717 |
| 220 | 0.0127 | 0.0587 | 0.0042 | 0.002 | 0.0164 | 0.9732 | 0.9212 | 0.9938 | 0.0063 | 0.9884 |
| 230 | 0.0097 | 0.0366 | 0.0021 | 0.0028 | 0.0066 | 0.9829 | 0.958 | 0.996 | 0.0091 | 0.9951 |
| 240 | 0.0068 | 0.0197 | 0.0012 | 0.0043 | 0.0025 | 0.9897 | 0.9778 | 0.9973 | 0.0134 | 0.9975 |
| 250 | 0.0044 | 0.0095 | 0.0008 | 0.0077 | 0.001 | 0.9942 | 0.9873 | 0.9982 | 0.0211 | 0.9986 |
| 260 | 0.0026 | 0.0044 | 0.0006 | 0.0135 | 0.0005 | 0.9967 | 0.9918 | 0.9988 | 0.0346 | 0.9991 |
| 270 | 0.0013 | 0.0024 | 0.0004 | 0.0218 | 0.0003 | 0.998 | 0.9942 | 0.9993 | 0.0564 | 0.9994 |
| 280 | 0.0007 | 0.0016 | 0.0003 | 0.0327 | 0.0002 | 0.9987 | 0.9958 | 0.9996 | 0.0891 | 0.9996 |
| 290 | 0.0004 | 0.0013 | 0.0002 | 0.0458 | 0.0002 | 0.9991 | 0.9971 | 0.9998 | 0.1349 | 0.9998 |
| 300 | 0.0003 | 0.001 | 0.0001 | 0.0593 | 0.0001 | 0.9994 | 0.9981 | 0.9999 | 0.1943 | 0.9999 |
| 310 | 0.0002 | 0.0008 | 0.0001 | 0.0721 | 0.0001 | 0.9996 | 0.9989 | 1 | 0.2664 | 1 |
| 320 | 0.0001 | 0.0006 | 0 | 0.0834 | 0 | 0.9998 | 0.9994 | 1 | 0.3498 | 1 |
| 330 | 0.0001 | 0.0003 | 0 | 0.0912 | 0 | 0.9999 | 0.9998 | 1 | 0.4411 | 1 |
| 340 | 0.0001 | 0.0002 | 0 | 0.0939 | 0 | 0.9999 | 0.9999 | 1 | 0.535 | 1 |
| 350 | 0 | 0.0001 | 0 | 0.0915 | 0 | 1 | 1 | 1 | 0.6265 | 1 |
| 360 | 0 | 0 | 0 | 0.0851 | 0 | 1 | 1 | 1 | 0.7116 | 1 |
| 370 | 0 | 0 | 0 | 0.076 | 0 | 1 | 1 | 1 | 0.7876 | 1 |
| 380 | 0 | 0 | 0 | 0.0646 | 0 | 1 | 1 | 1 | 0.8522 | 1 |
| 390 | 0 | 0 | 0 | 0.0514 | 0 | 1 | 1 | 1 | 0.9036 | 1 |
| 400 | 0 | 0 | 0 | 0.0381 | 0 | 1 | 1 | 1 | 0.9416 | 1 |
| 410 | 0 | 0 | 0 | 0.0259 | 0 | 1 | 1 | 1 | 0.9676 | 1 |
| 420 | 0 | 0 | 0 | 0.0158 | 0 | 1 | 1 | 1 | 0.9834 | 1 |
| 430 | 0 | 0 | 0 | 0.0083 | 0 | 1 | 1 | 1 | 0.9916 | 1 |
| 440 | 0 | 0 | 0 | 0.0036 | 0 | 1 | 1 | 1 | 0.9953 | 1 |
| 450 | 0 | 0 | 0 | 0.0016 | 0 | 1 | 1 | 1 | 0.9968 | 1 |
| 460 | 0 | 0 | 0 | 0.0009 | 0 | 1 | 1 | 1 | 0.9977 | 1 |
| 470 | 0 | 0 | 0 | 0.0007 | 0 | 1 | 1 | 1 | 0.9984 | 1 |
| 480 | 0 | 0 | 0 | 0.0005 | 0 | 1 | 1 | 1 | 0.9989 | 1 |
| 490 | 0 | 0 | 0 | 0.0004 | 0 | 1 | 1 | 1 | 0.9993 | 1 |

… (20 more rows in the original file)

**Sheet: C5\_Pottery**

| C5. Pottery: decorated share, and where each type first appears |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts pulled from S08\_Counts. Decorated share uses sherds of 1/2 inch and up, because the 1974 screen was 1/2 inch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Decorated share, 1/2 inch and up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Level 10 | Level 9 | Level 8 | Level 7 | Level 6 | Level 5 | Level 4 | Level 3 | Level 2 | Level 1 | Mound B deposit | 4-10 pre-mound surface | 4-09 Stage 1 fill | 4-08 Summit 1 (no F.12) | 4-07 Stage 2 fill |
| Context code in file 08 | Level 10 | Level 9 | Level 8 | Level 7 | Level 6 | Level 5 | Level 4 | Level 3 | Level 2 | Level 1 | East-side deposit | 4-10 | 4-09 | 4-08 | 4-07 |
| Decorated | 5 | 6 | 9 | 9 | 8 | 10 | 10 | 18 | 23 | 18 | 87 | 2 | 10 | 14 | 12 |
| All sherds | 118 | 131 | 164 | 172 | 158 | 167 | 181 | 299 | 346 | 290 | 212 | 38 | 204 | 41 | 237 |
| Decorated share | 0.0424 | 0.0458 | 0.0549 | 0.0523 | 0.0506 | 0.0599 | 0.0552 | 0.0602 | 0.0665 | 0.0621 | 0.4104 | 0.0526 | 0.049 | 0.3415 | 0.0506 |
| Groups | Decorated | All | Share |   |   |   |   |   |   |   |   |   |   |   |   |
| Village Levels 10 to 5 | 47 | 910 | 0.0516 |   |   |   |   |   |   |   |   |   |   |   |   |
| Village Levels 4 to 1 | 69 | 1116 | 0.0618 |   |   |   |   |   |   |   |   |   |   |   |   |
| Model 1 pooling: summits, F.12 and Mound B | 162 | 423 | 0.383 |   |   |   |   |   |   |   |   |   |   |   |   |
| Summits 1 to 3 without F.12 | 68 | 191 | 0.356 |   |   |   |   |   |   |   |   |   |   |   |   |
| Summits 1 and 2 | 34 | 98 | 0.3469 |   |   |   |   |   |   |   |   |   |   |   |   |
| Summit 3 with F.12 | 41 | 113 | 0.3628 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill of Stages 1 and 2 | 22 | 441 | 0.0499 |   |   |   |   |   |   |   |   |   |   |   |   |
| B. All sherds 1/4 inch and up, by type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Level 10 | Level 9 | Level 8 | Level 7 | Level 6 | Level 5 | Level 4 | Level 3 | Level 2 | Level 1 | Mound B deposit | 4-10 pre-mound surface | 4-09 Stage 1 fill | 4-08 Summit 1 (no F.12) | 4-07 Stage 2 fill |
| Sand-tempered plain | 284 | 317 | 402 | 420 | 385 | 398 | 399 | 605 | 556 | 467 | 105 | 84 | 533 | 51 | 619 |
| Belle Glade Plain | 11 | 10 | 11 | 14 | 11 | 18 | 25 | 32 | 39 | 28 | 2 | 1 | 20 | 4 | 15 |
| St. Johns Plain | 11 | 8 | 8 | 12 | 12 | 16 | 27 | 39 | 52 | 50 | 18 | 1 | 25 | 11 | 25 |
| Pinellas Plain | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 80 | 221 | 186 | 0 | 0 | 0 | 0 | 0 |
| Weeden Island Incised | 6 | 2 | 2 | 4 | 3 | 3 | 1 | 0 | 0 | 0 | 39 | 0 | 8 | 2 | 8 |
| Weeden Island Punctated | 2 | 5 | 2 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 15 | 0 | 4 | 0 | 3 |
| Weeden Island Red | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| Carrabelle Punctated | 0 | 2 | 6 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 2 | 0 | 9 |
| Papys Bayou Incised | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 |
| Wakulla Check Stamped | 0 | 1 | 4 | 2 | 3 | 5 | 6 | 0 | 0 | 0 | 0 | 0 | 3 | 11 | 0 |
| St. Johns Check Stamped | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 8 | 6 | 3 | 0 | 2 | 0 | 5 | 0 |
| Englewood Incised | 0 | 0 | 0 | 0 | 0 | 4 | 3 | 2 | 7 | 3 | 0 | 1 | 0 | 5 | 0 |
| Safety Harbor Incised | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 9 | 12 | 0 | 0 | 0 | 0 | 0 |
| Pinellas Incised | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 11 | 9 | 0 | 0 | 0 | 0 | 0 |
| Shell-tempered plain | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 7 | 5 | 0 | 0 | 0 | 0 | 0 |
| Shell-tempered incised | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| All | 314 | 345 | 435 | 460 | 420 | 448 | 483 | 789 | 909 | 763 | 212 | 89 | 595 | 89 | 679 |
| Shell-tempered, both types | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 8 | 5 | 0 | 0 | 0 | 0 | 0 |
| Safety Harbor and Pinellas types | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 98 | 241 | 207 | 0 | 0 | 0 | 0 | 0 |
| Pinellas Plain share | 0 | 0 | 0 | 0 | 0 | 0 | 0.0331 | 0.1014 | 0.2431 | 0.2438 | 0 | 0 | 0 | 0 | 0 |
| C. Is the absence of late types on Summits 1 and 2 just small numbers? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sherds, Summits 1 and 2 (no F.12) | 212 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late types there | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sherds, Summit 3 (no F.12) | 193 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late types there | 59 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F.12: late types | 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chance of none on Summits 1-2 if rate were as on Summit 3 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same, shell-tempered only | 0.0001 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shell-tempered share, Village Levels 3 to 1 | 0.0073 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thin sections: local of all | 3 | 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: C6\_Rims**

| C6. Plain pottery rims: wall thickness, level by level |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From S08\_Rims. Tests whether there is a step anywhere on top of the steady trend. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Context | Rims | Mean wall (mm) | SD | Non-local paste | Local paste share | Pinched coil share | Chamfered rim share | Trend line (mm) | Rim no. | Wall (mm) | Level idx | Step 8\|7 | Level idx | Step 7\|6 | Level idx |
| Level 10 | 15 | 9.1533 | 0.3998 | 1 | 0.9333 | 0.8667 | 0.2 | 9.1941 | HB-2101 | 9.3 | 0 | 0 | 0 | 0 | 0 |
| Level 9 | 16 | 8.8063 | 0.5949 | 1 | 0.9375 | 0.9375 | 0.0625 | 8.9198 | HB-2102 | 8.8 | 0 | 0 | 0 | 0 | 0 |
| Level 8 | 19 | 8.6632 | 0.6247 | 1 | 0.9474 | 1 | 0.1053 | 8.6455 | HB-2103 | 9.5 | 0 | 0 | 0 | 0 | 0 |
| Level 7 | 21 | 8.4143 | 0.7185 | 0 | 1 | 1 | 0.2381 | 8.3712 | HB-2104 | 8.9 | 0 | 0 | 0 | 0 | 0 |
| Level 6 | 20 | 8.205 | 0.5176 | 1 | 0.95 | 0.85 | 0.15 | 8.0969 | HB-2105 | 9.9 | 0 | 0 | 0 | 0 | 0 |
| Level 5 | 21 | 7.7524 | 0.7346 | 2 | 0.9048 | 0.9048 | 0.1905 | 7.8225 | HB-2106 | 9.2 | 0 | 0 | 0 | 0 | 0 |
| Level 4 | 22 | 7.6409 | 0.7122 | 0 | 1 | 0.9091 | 0.0909 | 7.5482 | HB-2107 | 8.9 | 0 | 0 | 0 | 0 | 0 |
| Level 3 | 27 | 7.2926 | 0.5449 | 1 | 0.963 | 0.9259 | 0.3333 | 7.2739 | HB-2108 | 9.2 | 0 | 0 | 0 | 0 | 0 |
| Level 2 | 29 | 7.0069 | 0.6047 | 1 | 0.9655 | 0.8276 | 0.4138 | 6.9996 | HB-2109 | 8.5 | 0 | 0 | 0 | 0 | 0 |
| Level 1 | 26 | 6.6385 | 0.5762 | 0 | 1 | 0.9231 | 0.4231 | 6.7253 | HB-2110 | 9.7 | 0 | 0 | 0 | 0 | 0 |
| 4-08 (S1) | 7 | 7.9 | 1.0661 | 0 | 1 | 0.8571 | 0.2857 |   | HB-2111 | 9.7 | 0 | 0 | 0 | 0 | 0 |
| 4-06 (S2) | 9 | 7.8556 | 0.5703 | 0 | 1 | 1 | 0.2222 |   | HB-2112 | 9.1 | 0 | 0 | 0 | 0 | 0 |
| 4-03 (S3) | 12 | 7.3667 | 0.4559 | 0 | 1 | 0.9167 | 0.3333 |   | HB-2113 | 8.8 | 0 | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | HB-2114 | 8.9 | 0 | 0 | 0 | 0 | 0 |
| Straight-line trend, Level 10 = 0 to Level 1 = 9 |   |   |   |   |   |   |   |   | HB-2115 | 8.9 | 0 | 0 | 0 | 0 | 0 |
| Change per level (mm) |   | -0.2743 |   |   |   |   |   |   | HB-2116 | 7.8 | 1 | 0 | 1 | 0 | 1 |
| Level 10 value (mm) |   | 9.1941 |   |   |   |   |   |   | HB-2117 | 8.9 | 1 | 0 | 1 | 0 | 1 |
| r squared |   | 0.6209 |   |   |   |   |   |   | HB-2118 | 8.7 | 1 | 0 | 1 | 0 | 1 |
| Village rims |   | 216 |   |   |   |   |   |   | HB-2119 | 8 | 1 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | HB-2120 | 9.7 | 1 | 0 | 1 | 0 | 1 |
| Adding a step between two levels on top of the trend |   |   |   |   |   |   |   |   | HB-2121 | 8.8 | 1 | 0 | 1 | 0 | 1 |
| Between levels | What would put a break there | Step (mm) | SE | t | Chance of a step this big by luck |   |   |   | HB-2122 | 8.9 | 1 | 0 | 1 | 0 | 1 |
| 8 and 7 | Model 3 | 0.1349 | 0.154 | 0.8757 | 0.3822 |   |   |   | HB-2123 | 9.9 | 1 | 0 | 1 | 0 | 1 |
| 7 and 6 | Model 3 | 0.0863 | 0.1638 | 0.527 | 0.5987 |   |   |   | HB-2124 | 8.1 | 1 | 0 | 1 | 0 | 1 |
| 6 and 5 | Model 3 | -0.0771 | 0.1709 | -0.4514 | 0.6521 |   |   |   | HB-2125 | 9.2 | 1 | 0 | 1 | 0 | 1 |
| 5 and 4 | Model 1 | 0.0365 | 0.1646 | 0.2219 | 0.8246 |   |   |   | HB-2126 | 8.3 | 1 | 0 | 1 | 0 | 1 |
| 4 and 3 | Later arrival | -0.0918 | 0.1482 | -0.6192 | 0.5364 |   |   |   | HB-2127 | 8.9 | 1 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | HB-2128 | 9.1 | 1 | 0 | 1 | 0 | 1 |
| Largest step, any position (mm) |   | 0.1349 |   |   |   |   |   |   | HB-2129 | 8.3 | 1 | 0 | 1 | 0 | 1 |
| Smallest chance |   | 0.3822 |   |   |   |   |   |   | HB-2130 | 8.9 | 1 | 0 | 1 | 0 | 1 |
| Local paste, all village rims |   | 0.963 |   |   |   |   |   |   | HB-2131 | 9.4 | 1 | 0 | 1 | 0 | 1 |
|   |   |   |   |   |   |   |   |   | HB-2132 | 8.7 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2133 | 9.2 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2134 | 8.8 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2135 | 8 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2136 | 9.5 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2137 | 9.4 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2138 | 8 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2139 | 9.9 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2140 | 8.3 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2141 | 8.5 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2142 | 8.3 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2143 | 8.2 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2144 | 8.9 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2145 | 8.8 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2146 | 7.7 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2147 | 8.7 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2148 | 8.8 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2149 | 7.6 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2150 | 9.3 | 2 | 0 | 2 | 0 | 2 |
|   |   |   |   |   |   |   |   |   | HB-2151 | 6.8 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2152 | 7.2 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2153 | 8.7 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2154 | 8.3 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2155 | 8.5 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2156 | 8 | 3 | 1 | 3 | 0 | 3 |
|   |   |   |   |   |   |   |   |   | HB-2157 | 8.5 | 3 | 1 | 3 | 0 | 3 |

… (159 more rows and more columns in the original file)

**Sheet: C7\_Fish**

| C7. Fish bone: whole block against the column sample |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The block changed from a dry 1/4 inch screen to a wet 1/8 inch screen between Levels 5 and 4. The column was sorted to 1/16 inch throughout. |   |   |   |   |   |   |   |   |   |
| Level | Block screen | Block bones | Block volume (m3) | Block bones per m3 | Column bones | Column liters | Column bones per liter | Pinfish per liter | Pinfish share, column |
| Level 10 | 1/4 in, dry | 412 | 1.6 | 257.5 | 431 | 10 | 43.1 | 11.5 | 0.2668 |
| Level 9 | 1/4 in, dry | 438 | 1.6 | 273.75 | 418 | 10 | 41.8 | 10 | 0.2392 |
| Level 8 | 1/4 in, dry | 497 | 1.6 | 310.625 | 447 | 10 | 44.7 | 12 | 0.2685 |
| Level 7 | 1/4 in, dry | 521 | 1.76 | 296.023 | 409 | 10 | 40.9 | 11.6 | 0.2836 |
| Level 6 | 1/4 in, dry | 486 | 1.6 | 303.75 | 439 | 10 | 43.9 | 12 | 0.2733 |
| Level 5 | 1/4 in, dry | 530 | 1.6 | 331.25 | 425 | 10 | 42.5 | 11.1 | 0.2612 |
| Level 4 | 1/8 in, water | 3290 | 1.92 | 1713.54 | 452 | 10 | 45.2 | 11.1 | 0.2456 |
| Level 3 | 1/8 in, water | 9120 | 3.52 | 2590.91 | 698 | 10 | 69.8 | 18.7 | 0.2679 |
| Level 2 | 1/8 in, water | 11340 | 3.84 | 2953.12 | 781 | 10 | 78.1 | 22.5 | 0.2881 |
| Level 1 | 1/8 in, water | 9860 | 3.52 | 2801.14 | 744 | 10 | 74.4 | 19 | 0.2554 |
| Column mean, Levels 10 to 4 | 431.571 |   |   |   |   |   |   |   |   |
| Column mean, Levels 3 to 1 | 741 |   |   |   |   |   |   |   |   |
| Later over earlier | 1.717 |   |   |   |   |   |   |   |   |
| Block: Level 4 over Level 5, per m3 | 5.173 |   |   |   |   |   |   |   |   |
| Column: Level 4 over Level 5 | 1.0635 |   |   |   |   |   |   |   |   |
| Spread of Levels 10 to 4 (lowest) | 409 |   |   |   |   |   |   |   |   |
| (highest) | 452 |   |   |   |   |   |   |   |   |
| Pinfish per liter, Levels 7 and 6 | 11.8 |   |   |   |   |   |   |   |   |
| Pinfish per liter, Levels 10-8 and 5-4 | 11.14 |   |   |   |   |   |   |   |   |
| Season of quahog collection (S10\_Quahog) |   |   |   |   |   |   |   |   |   |
| Level | Valves | Winter | Spring | Summer | Fall |   |   |   |   |
| Level 9 | 22 | 5 | 6 | 7 | 4 |   |   |   |   |
| Level 7 | 18 | 4 | 5 | 6 | 3 |   |   |   |   |
| Level 6 | 24 | 6 | 5 | 8 | 5 |   |   |   |   |
| Level 5 | 20 | 4 | 6 | 6 | 4 |   |   |   |   |
| Level 3 | 25 | 6 | 7 | 7 | 5 |   |   |   |   |

**Sheet: C8\_Diet**

| C8. Dog diet and the corn question |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Good collagen: C:N 2.9 to 3.6 and yield of 1% or more (DeNiro 1985; van Klinken 1999). |   |   |   |   |   |   |   |   |
| Dog | Context | Yield (%) | C:N | δ13C collagen | δ15N collagen | δ13C apatite | Apatite minus collagen | Collagen sound? |
| DG-01 | Village Level 8 | 6.2 | 3.2 | -10.4 | 11.6 | -7.6 | 2.8 | yes |
| DG-02 | Village Level 6 | 4.8 | 3.3 | -10.1 | 11.9 | -7.2 | 2.9 | yes |
| DG-03 | Village Level 6 | 5.5 | 3.2 | -10.9 | 11.1 | -7.9 | 3 | yes |
| DG-04 | Village Level 5 | 3.9 | 3.3 | -10.3 | 11.7 | -7.3 | 3 | yes |
| DG-05 | Village Level 4 | 4.4 | 3.3 | -10.6 | 11.4 | -7.7 | 2.9 | yes |
| DG-06 | Mound A 4-06 (S2) | 0.6 | 4.2 | -9.1 | 6.4 | -3.8 | 5.3 | NO |
| DG-07 | Village Level 3 | 5.1 | 3.2 | -10.2 | 11.8 | -7.4 | 2.8 | yes |
| DG-08 | Village Level 2 | 6 | 3.2 | -10.5 | 11.5 | -7.5 | 3 | yes |
| DG-09 | Mound A 4-03 (S3) | 4.1 | 3.3 | -10 | 12 | -7.2 | 2.8 | yes |
| DG-10 | Village Level 1 | 5.7 | 3.2 | -10.7 | 11.3 | -7.9 | 2.8 | yes |
| Sound dogs | 9 |   |   |   |   |   |   |   |
| Mean δ13C, sound dogs | -10.4111 |   |   |   |   |   |   |   |
| Mean δ15N, sound dogs | 11.5889 |   |   |   |   |   |   |   |
| Mean δ13C, Levels 8 to 5 (before mound) | -10.425 |   |   |   |   |   |   |   |
| Mean δ13C, Level 4 on and Summit 3 | -10.4 |   |   |   |   |   |   |   |
| Mean δ15N, Levels 8 to 5 | 11.575 |   |   |   |   |   |   |   |
| Mean δ15N, Level 4 on and Summit 3 | 11.6 |   |   |   |   |   |   |   |
| Mean δ13C, 8 bay fish | -11.1125 |   |   |   |   |   |   |   |
| Mean δ15N, 8 bay fish | 9.375 |   |   |   |   |   |   |   |
| Mean δ13C, 3 deer | -21.4333 |   |   |   |   |   |   |   |
| Mean δ15N, 3 deer | 5.2 |   |   |   |   |   |   |   |
| Dogs minus fish, δ13C | 0.7014 |   |   |   |   |   |   |   |
| Dogs minus fish, δ15N | 2.2139 |   |   |   |   |   |   |   |
| Mean apatite minus collagen, sound dogs | 2.8889 |   |   |   |   |   |   |   |
| Reading: one step up the food chain adds roughly 1‰ to carbon and 3‰ to nitrogen. Dogs fed on bay fish should sit close to where these dogs sit, with no corn needed. |   |   |   |   |   |   |   |   |
| Limit: fish from seagrass flats and corn look alike in carbon, so carbon alone cannot rule out a little corn. The nitrogen, the early dogs and the plant samples carry the argument. |   |   |   |   |   |   |   |   |

**Sheet: C9\_Plants**

| C9. How hard have we looked for corn? |   |   |   |   |   |
|---|---|---|---|---|---|
| If corn turned up in a given share of samples, how likely is it that we would have found none? |   |   |   |   |   |
| Flotation samples, all | 31 |   |   |   |   |
| Samples from Level 4 up and Mound A | 20 |   |   |   |   |
| Samples with ancient corn | 0 | The one cob (FS 588) is modern, SAL-5236 |   |   |   |
| Soil samples checked for phytoliths | 11 |   |   |   |   |
| If corn were in this share of samples | 5% | 10% | 15% | 20% | 30% |
| Share | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 |
| Chance of none in all samples | 0.2039 | 0.0382 | 0.0065 | 0.001 | 0 |
| Chance of none in Level 4 up and Mound A | 0.3585 | 0.1216 | 0.0388 | 0.0115 | 0.0008 |
| Highest share still allowed at 95%, all samples | 0.0921 |   |   |   |   |
| Same, Level 4 up and Mound A | 0.1391 |   |   |   |   |

… (22 more sheets in the original file: C10\_Labor, C11\_Midden, C12\_DatingPlan, Issues, S02\_Field, S03\_Contexts, S03\_Features, S04\_Profile, S05\_C14, S06\_LabReports, S07\_1974, S08\_Counts, S08\_Rims, S08\_ThinSections, S09\_Plants, S10\_Baseline, S10\_Dogs, S10\_FishBlock, S10\_FishColumn, S10\_Quahog, S11\_Cores, S12\_CalTable)

## Halfmoon\_Bayou\_Mound\_A\_paper.docx

[Open the file](output/Halfmoon_Bayou_Mound_A_paper.docx) · Word document, 695 KB

#### Summary

None of the three models stands whole. Each is right about something, and the parts that hold fit together into a fourth account.

- **The village was probably not empty between AD 640 and 870.** The samples from those levels were bagged but never sent to the lab. People were here from the 400s or 500s into the 1400s. An unbroken village is the core of Slow growth (Model 2), and it is the best reading we have.

- **The first two stages of Mound A went up fast, between about AD 900 and 1050.** Return (Model 3) is right about the speed and close on the date. The mound did not grow little by little.

- **Building then stopped, and a soil formed on the mound.** Stage 3 came around AD 1150 to 1250.

- **Shell-tempered pots, Safety Harbor pottery and copper came with Stage 3,** a century or more after the first two stages. Arrival (Model 1) is right that some of these came from outside. They cannot explain why the mound was started.

- **We have no ancient corn.** The one cob is modern, and the dogs ate bay fish.

We are most sure of the order of events on the mound. We are least sure of how long the pause lasted and what the village was doing during it. Seven nutshell dates, costing \$2,765, would test the two weakest points directly. We recommend them in section 7.

#### 1. What each model predicts

Much of the evidence the models quote would fit more than one of them. A mound built fast fits both Arrival and Return. Outside copper fits any model that allows trade. Table 1 sets out what separates the models. Predictions in bold belong to one model alone. Where an author did not state one, we have marked it “implied” or “none”.

**Table 1.** Predictions of the three models.

| **Question**                   | **1. Arrival (Bryant)**              | **2. Slow growth (Thibodeaux)**               | **3. Return (Marshall)**                                 |
|--------------------------------|--------------------------------------|-----------------------------------------------|----------------------------------------------------------|
| When does Mound A start?       | **AD 1000 to 1050**                  | **About AD 450**                              | Soon after AD 900                                        |
| How does it grow?              | Fast (implied)                       | **A little each generation, without a break** | Fast                                                     |
| Is anyone here AD 640 to 870?  | Yes (implied)                        | Yes                                           | **No**                                                   |
| What is the sand at the shore? | None                                 | None                                          | **Ground left dry and empty**                            |
| Everyday pottery               | **A sharp break at the first stage** | No break anywhere                             | **A difference between people before 640 and after 870** |
| Northern pots and goods        | **All at once, with Stage 1**        | No single moment (implied)                    | None                                                     |
| Corn farming                   | **Yes, from Stage 1**                | None                                          | None                                                     |
| Fishing                        | None                                 | **Grows before and during the mound**         | Fewer grass-flat fish in the low-water years (implied)   |

#### 2. What the dates can and cannot tell us

Five points change how the evidence reads. All three models rest on at least one of them. Dates on nutshell and seeds use the lab’s own ranges. Shell dates were read from the office calibration table (file 12) and are good to about a century. All ranges are 95 percent. As a check we ran the plant dates through the same table, and the main ranges match the lab’s to within about ten years. Appendix A lists every date.

**Shell needs a local correction, and we can measure it.** Shell takes in old carbon from the water, so it dates too old. Three sealed pits in the village hold nutshell or seed and marine shell thrown out together. The shell reads 390, 395 and 375 years older than the plant remains. The three agree, and their mean is 387 ± 20 years.

**The 1974 shell dates need two corrections.** The 1974 lab wrote that it had made no adjustment for carbon-13. That adds about 412 years to a shell date. The local correction then takes off 387. The two nearly cancel, leaving GRL-211 at about 1295 BP, or AD 610 to 940. Taking off 400 alone, as Model 3 does, makes it about four centuries too young.

**Loose shell in the mound fill dates the old midden it was dug from.** The fill is basket loads of village midden. In both Stage 1 and Stage 2 the older shell lies above the younger, as happens when a midden is dug from the top down and dumped. These dates say who was eating shellfish and when. They do not say when the mound was built.

**The charcoal in the Summit 2 hearth (SAL-4709) is old wood.** It is cypress heartwood with no outer edge, so it dates rings laid down long before the fire. Quahog from the same ash comes out at AD 990 to 1150. The wood is about 180 years too old, and it would put Summit 2 earlier than the fires beneath it.

**Post pit F.12 belongs to Summit 3, not Summit 1.** It was first recognized at Summit 1 and registered there. The drawn profile shows it starting at Summit 3 and cutting down through Stage 3, the buried soil and Stage 2 (Figure 1). Its date (AD 1150 to 1250) matches the Summit 3 hearth (AD 1160 to 1250), and its pottery matches Summit 3. Had Stage 2 sealed it, it could not be younger than the hearth above it.

(picture: Simplified section through Mound A showing four stages, the buried soil, post pit F.12 cut from Summit 3, and the modern post hole beside the corn cob)

**Figure 1.** Mound A, Trench 4, simplified from the south profile (file 04), with the dates that matter. Dark line: soil that formed on Stage 2 before Stage 3 was added. Orange outlines: the two later holes that confused the record.

#### 3. The sequence

Figure 2 places every usable date. Table 2 turns them into a sequence.

Stage 1 followed the last fire with no sign of a gap: there is no leaf litter or root zone between the old surface and the fill. Summit 1 is a thin, clean skin with no roots, so Stage 2 followed soon after. The fire before the mound and the fire on Summit 2 are most likely about 100 years apart, and could be anywhere from 20 to 230.

Summit 2 is different. It carries 9 cm of dark soil with roots, worm casts and etched shell. The 1974 crew cut the same layer on the west side, a dark streak “full of roots” about 3 feet below the burned floor. So the soil covered the mound and was not a local patch. The fires on Summits 2 and 3 are 50 to 240 years apart, most likely nearer 200. That gap also includes the building of Stage 3.

(picture: Timeline from AD 400 to 1500 showing dates from the village, Mound A and redeposited material, with building stages shaded)

**Figure 2.** Dated sequence for the village and Mound A. Numbers are SAL lab numbers unless marked. Bars are 95 percent ranges. Shaded bands are our reading of the building stages, and their edges are approximate.

**Table 2.** What happened when.

| **cal AD**            | **Village**                     | **Mound A**                                        | **Rests on**                                                       |
|-----------------------|---------------------------------|----------------------------------------------------|--------------------------------------------------------------------|
| 400s to 600s          | Village begins. Levels 10 to 8  | No mound. Fine pottery left at the edge of Mound B | Nutshell from Level 10, F.21, F.30 and the Mound B deposit         |
| 600s to 800s          | Levels 7 and 6, not yet dated   | Midden builds up on the spot                       | Position between dated levels; GRL-211; shells in the fill         |
| 880 to 990            | Level 5                         | Last fire on the flat ground (F.23)                | Nutshell, F.23; seed, F.14                                         |
| About 900 to 1050     | Levels 5 and 4                  | **Stage 1, then Stage 2.** Fires on both summits   | Seed, F.17; shell, F.18; nutshell in Stage 2 fill (AD 890 to 1010) |
| About 1050 to 1150    | Midden builds up slowly         | **Pause.** Nine centimeters of rooted soil form    | Soil 4-05; fires above and below it                                |
| About 1150 to 1250    | Level 3. More fish. New pottery | **Stage 3.** Shell-tempered pots, copper           | Seed, F.11; nutshell, F.12                                         |
| Between 1250 and 1420 | Level 2                         | **Stage 4**                                        | Nutshell, F.6 (AD 1300 to 1420)                                    |
| 1400s                 | Level 1                         | No later dates                                     | Nutshell, Level 1. The plowed soil above is lost                   |

#### 4. Testing the models

##### 4.1 Arrival

**Table 3.** The evidence for Model 1.

| **The case made**                                                                        | **What we find**                                                                                                                                                                                                                                                                                                                                                                                  |
|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Decorated pottery: 5 percent in the village before AD 1000, 38 percent in mound contexts | The sums are right, but the mound figure pools places and centuries. More than half its decorated sherds come from the Mound B deposit, dated AD 510 to 640, which is 41 percent decorated. Summits 1 and 2 are 35 percent. The village stays at 4 to 7 percent throughout. The difference is **where** the pots were used, and it was here 400 years before Model 1 needs it (Figure 3a).        |
| Shell-tempered pottery on the first summit, from F.12                                    | F.12 was dug from Summit 3. Summits 1 and 2 have no shell-tempered, Safety Harbor or Pinellas pottery among 212 sherds. Summit 3 has 59 such pieces in 193, and F.12 has 20 in 30.                                                                                                                                                                                                                |
| A corn cob on Summit 2; dogs with corn-fed carbon                                        | The cob dates to after AD 1660 (SAL-5236, reported in November 2025). It lay 35 cm from a fence-post hole with a wire nail in it. Nine sound dogs average −10.4‰ carbon and +11.6‰ nitrogen, which fits a diet of bay fish (Figure 4b). Dogs from before the mound read the same. The “clearest” dog, DG-06, failed the collagen checks (0.6 percent yield, C:N 4.2), so its values mean nothing. |
| Labor for 1,370 cubic meters was beyond a hamlet                                         | The volume is right. At about 1.5 person-days per cubic meter it is some 2,060 person-days, or about 90 days for 20 to 25 carriers. At half that crew and a far slower rate, it is 27 years of 20-day seasons. The time was there.                                                                                                                                                                |
| Copper on Summit 3                                                                       | Accepted as outside material, though it has not been sourced. It shows contact at AD 1150 to 1250, and nothing about the start.                                                                                                                                                                                                                                                                   |

**Verdict: fails on its main claim.** New things should come together at the first stage. They come at the third, and corn does not come at all. The start date alone does not refute it. There is about a one in five chance that the Summit 1 fire burned after AD 1000. It is refuted by what is missing from Summits 1 and 2. What survives is that some of the Stage 3 goods came from elsewhere. Five of the eight shell-tempered sherds that were sectioned are non-local. The other three are local clay with local shell, so people here were making their own.

(picture: Three charts: decorated pottery by place, rim wall thickness by level, and fish bone density by level for two recovery methods)

**Figure 3.** (a) Decorated share by place, oldest to youngest. (b) Mean wall thickness of plain rims, 216 from the village and 28 from the summits. Summits are placed by date. (c) Fish bone density by level, in the whole block and in the column sample.

##### 4.2 Slow growth

**Table 4.** The evidence for Model 2.

| **The case made**                                               | **What we find**                                                                                                                                                                                                                                                                                                        |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dates from the mound body run over many centuries from the 400s | The correction for SAL-4703 is right (AD 450 to 620), but it dates an old shell in basket-loaded fill. The mound stands on a hearth of AD 880 to 990.                                                                                                                                                                   |
| Summit 2 was in use by AD 760 to 900                            | Old wood. The shell from the same hearth gives AD 990 to 1150.                                                                                                                                                                                                                                                          |
| Plain pottery doesn’t change                                    | It does. Rim walls thin from 9.2 mm in Level 10 to 6.6 mm in Level 1. They do so steadily, about 0.3 mm per level, with no step anywhere (Figure 3b). That is better support for an unbroken village than no change would be.                                                                                           |
| Fish bone climbs from 412 pieces to 9,860                       | Mostly the screen. Levels 10 to 5 were dry-screened at 1/4 inch and Levels 4 to 1 wet-screened at 1/8 inch. The column sample, sorted the same way throughout, is flat from Level 10 to Level 4 (409 to 452 bones per 10 liters). It then rises 1.7 times in Levels 3 to 1, **after** the first two stages (Figure 3c). |

**Verdict: right about the people, wrong about the mound.** One community through time is the best reading of the pottery, the clay (96 percent of village rims are local), the food and the midden. But the mound was built in four separate stages with a long stop, and it began around 900, not 450. Better fishing followed the first two stages, so it cannot have paid for them.

##### 4.3 Return after low water

**Table 5.** The evidence for Model 3.

| **The case made**                                      | **What we find**                                                                                                                                                                                                                                                                                                                                                    |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| No dates from Block N between AD 640 and 870           | True, because nobody sent any. Levels 6 and 7 fall in the gap, and their four nutshell samples are still on the shelf. Those levels have hearths, a smudge pit, mullet backbone still in order and fresh shell. Quahogs were gathered in all four seasons. There are as many sherds per cubic meter as in the levels around them, and no soil or weathered surface. |
| Clean sand between two middens in Unit 7               | The sand was laid by waves. It has a sharp, uneven base, lumps of torn-up midden and layers dipping inland. It thins from 26 cm near the shore to nothing by 22 m, where the midden is unbroken (Figure 4a). The missing centuries at the shore were washed away. Ground left dry for two centuries should have a soil on it, and this has none.                    |
| The midden under the mound is late (GRL-211 at 870 BP) | One correction was missed. Properly corrected it is AD 610 to 940, centered near 740. That puts people on this spot **during** the gap.                                                                                                                                                                                                                             |
| The mound went up fast                                 | True of Stages 1 and 2. Arrival expects the same, so it does not favor this model over that one.                                                                                                                                                                                                                                                                    |

**Verdict: fails on its main claim, right on the mound’s timing and speed.** Two food shells from the fill also fall largely in the gap: SAL-4702 (AD 680 to 850) and SAL-4706 (AD 710 to 940). For SAL-4702 that holds for any local correction from 300 to 425 years. Grass-flat fish do not drop either: pinfish are 11.8 bones per liter in Levels 7 and 6 and 11.1 in the other levels up to Level 4. Whether the Gulf stood lower is a regional question we cannot settle here. If it did, we see no sign that it emptied this village.

(picture: Two charts: core logs showing the sand thinning inland, and carbon and nitrogen isotope values for dogs, fish and deer)

**Figure 4.** (a) Shoreline cores: the pale sand (yellow) cuts into midden near the water and is gone by 22 m. (b) Dog bone collagen against bay fish and deer from the site.

#### 5. A fourth account: local start, later links

The parts that survive make a better account than any one model. People who had long lived here built two stages quickly in the 900s and early 1000s, using their own old midden. They then stopped, and plants took over the mound. Around AD 1150 to 1250 they or their descendants built again. This time they had outside pots, local copies of them, copper and more fish.

This account predicts a start near 900, two quick stages, a real stop, gradual change in everyday pottery, northern goods only from Stage 3, and fishing that rises only after the first stages. Table 6 tests it beside the others.

**Table 6.** The four accounts against the evidence.

| **Test**       | **What we found**                  | **1. Arrival** | **2. Slow growth** | **3. Return** | **4. Local start** |
|----------------|------------------------------------|----------------|--------------------|---------------|--------------------|
| Start of mound | After a fire of AD 880 to 990      | Partly         | Fails              | Fits          | Fits               |
| Pace           | Two quick stages, a stop, two more | Partly         | Fails              | Partly        | Fits               |
| AD 640 to 870  | Midden, hearths and food shells    | Fits           | Fits               | Fails         | Fits               |
| Shore sand     | Laid by waves, undated             | Silent         | Silent             | Fails         | Silent             |
| Plain pottery  | Steady change, no step             | Fails          | Fits               | Fails         | Fits               |
| Northern goods | From Stage 3 only                  | Fails          | Partly             | Silent        | Fits               |
| Corn           | None that is ancient               | Fails          | Silent             | Silent        | Fits               |
| Fishing        | Flat, then up from Level 3         | Silent         | Fails              | Partly        | Fits               |

It should be read with care, for three reasons.

- **It was written after seeing the evidence.** Fitting Table 6 is no independent test. The dates in section 7 are.

- **The village during the pause is poorly known.** Between Level 4 (AD 980 to 1050) and the pit at the base of Level 3 (AD 1050 to 1230), the midden grew about 4 cm per century. Through the supposed gap of AD 640 to 870 it grew 9. Above that point the midden turns blacker, fish increase and Safety Harbor pottery appears. If the village ever shrank or emptied, it was more likely then.

- **It does not say why people built.** We have no evidence on that. Nor do we have a building plan on any summit, only two post molds, so “leaders’ houses” is a guess.

**Could newcomers have arrived at Stage 3 instead?** This is the strongest rival. If they had replaced the village, plain pottery should jump between Levels 4 and 3. The step there is under 0.1 mm, well within chance (p = 0.54). Dogs’ diets do not change. Shell-tempered pots are 0.7 percent of village sherds in Levels 3 to 1. Pinellas Plain is already present in Level 4, before Stage 3, and grows gradually. So a replacement is unlikely. A few people marrying or moving in would leave no trace we could see, and we cannot rule that out.

#### 6. How sure we are

**Table 7.** Main conclusions, confidence, and what would change our minds.

| **Conclusion**                                       | **How sure**                               | **Why not surer**                                                                                       | **What would change our minds**                                                                    |
|------------------------------------------------------|--------------------------------------------|---------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Stages 1 and 2 were built about AD 900 to 1050       | High                                       | Summit 2 rests on one shell date, whose range runs to 1150                                              | A nutshell date from Summit 2 (FS 590) outside about AD 950 to 1150                                |
| Building stopped before Stage 3                      | High that it stopped; moderate on how long | The fires bracket the stop but do not date its ends                                                     | FS 590 in the 1100s would shorten it to decades                                                    |
| Outside pots and copper came with Stage 3            | High                                       | F.12’s top was seen only when the profile was cleaned                                                   | A shell-tempered sherd sealed on Summit 1 or 2, or a photo showing Stage 2 fill unbroken over F.12 |
| The village was lived in AD 640 to 870               | Moderate to high                           | No direct date from Levels 6 and 7                                                                      | All four dates from those levels falling outside the gap                                           |
| The same community throughout                        | Moderate                                   | One 16-square-meter block. Pots are not people                                                          | A break in pottery or building in another part of the village                                      |
| No corn farming                                      | Moderate                                   | Corn in fewer than about 1 in 10 of our samples could be missed. Fish and corn look alike in dog carbon | A directly dated ancient kernel or cob                                                             |
| The shore sand was laid by waves                     | High; its date is unknown                  | It falls somewhere between about AD 420 and 1280                                                        | A buried soil beneath it farther along the shore                                                   |
| Villagers could have built Stages 1 and 2 themselves | High that they could                       | Being able is not proof that they did. Crew size could be off by half                                   | Evidence of a much shorter building time, such as a single season                                  |

#### 7. How to spend \$3,000

We recommend seven nutshell dates at \$395 each, \$2,765 in all. Send them together. Table 8 gives what we expect from each, so that nobody can fit the story to the results afterward.

**Table 8.** Recommended dates, in order of value.

| **Sample**                               | **No.** | **Cost** | **Question**                                                   | **If our sequence is right** | **Would count against it**                                                            |
|------------------------------------------|---------|----------|----------------------------------------------------------------|------------------------------|---------------------------------------------------------------------------------------|
| Summit 2, burned patch (FS 590)          | 1       | \$395    | When was Summit 2 last used, and how long was the pause?       | 1080 to 940 BP               | 1130 BP or older: something is wrong below it. 930 to 880 BP: a pause under a century |
| Village Level 6, hearth scrapes          | 2       | \$790    | Was anyone here AD 640 to 870?                                 | 1265 to 1205 BP              | All four from Levels 6 and 7 older than about 1460 BP or younger than 1140 BP         |
| Village Level 7, one from the smudge pit | 2       | \$790    | The same                                                       | 1465 to 1265 BP              | As above                                                                              |
| Midden under the mound, bottom           | 1       | \$395    | How old is the midden, and is our correction of GRL-211 right? | Older than 1265 BP           | Younger than about 1140 BP                                                            |
| Midden under the mound, top              | 1       | \$395    | Was the spot in use right up to the mound?                     | 1210 to 1125 BP              | Much older: an empty spot before the mound                                            |

Any age between about 1380 and 1200 BP from Levels 6 or 7 puts people in the gap. Two such dates would close Model 3’s main question. A single odd result should not, which is why we ask for two per level.

**What we would not date.** Loose quahogs in the fill would date the old midden again. Shell hash from the Unit 7 sand is of mixed age and would not date the storm. Dog bone costs more, and fish-eating dogs need a correction we can only guess at. Level 9 sits between two dated levels. The \$235 left should be held toward a nutshell from the Level 4 to 3 boundary, if one can be picked from the flotation samples. That would test the weakest point in our own account.

**Two checks cost nothing.** Look at the section photos for where F.12 starts. Look again at the boundary between Levels 4 and 3 for any sign of a weathered surface.

#### Sources

Site data are from the twelve project files: the field summary, context register and shoreline report (E. Tucker), ceramics and lab records (D. Spencer), plant report (H. Hudson), Suwannee AMS Laboratory reports 22-118, 23-061, 24-209 and 25-377, and the 1974 letter and notes (Gulf Radiocarbon Laboratory; T. Thibodeaux). The workbook traces each figure to its file. The record problems we found, and how we handled each, are on its Issues sheet. One matters here: the toes of the stages in the profile fall short of the base sizes in the field summary. Volumes may be up to about 30 percent too high, which would only make the labor lighter.

DeNiro, M. J. 1985. Postmortem preservation and alteration of in vivo bone collagen isotope ratios in relation to palaeodietary reconstruction. Nature 317: 806–809.

Erasmus, C. J. 1965. Monument building: some field experiments. American Antiquity 31: 277–301.

Reimer, P. J., and others. 2020. The IntCal20 Northern Hemisphere radiocarbon age calibration curve. Radiocarbon 62: 725–757.

Stuiver, M., and H. A. Polach. 1977. Discussion: reporting of 14C data. Radiocarbon 19: 355–363.

van Klinken, G. J. 1999. Bone collagen quality indicators for palaeodietary and radiocarbon measurements. Journal of Archaeological Science 26: 687–695.

#### Appendix A. Every date used or set aside

**Table 9.** All radiocarbon dates. Plant ranges are the lab’s. Shell ranges and the three 1974 ranges are read from the office table and include its error.

| **Lab no.** | **Position**                | **Material**         | **Age BP** | **Corrected** | **cal AD, 95%**                  | **Use here**                       |
|-------------|-----------------------------|----------------------|------------|---------------|----------------------------------|------------------------------------|
| SAL-4102    | Level 10                    | Hickory nutshell     | 1590 ± 25  | –             | 410–540                          | Dates the event                    |
| SAL-4103    | Level 8                     | Hickory nutshell     | 1485 ± 25  | –             | 540–640                          | Dates the event                    |
| SAL-4104    | Level 8                     | Quahog               | 1875 ± 25  | 1488          | 520–640                          | Sets the local correction          |
| SAL-4105    | Level 5                     | Saw palmetto seed    | 1130 ± 25  | –             | 870–990                          | Dates the event                    |
| SAL-4106    | Level 5                     | Quahog               | 1525 ± 25  | 1138          | 820–990                          | Sets the local correction          |
| SAL-4107    | Level 4                     | Hickory nutshell     | 1015 ± 25  | –             | 980–1050                         | Dates the event                    |
| SAL-4108    | Level 3 base                | Hickory nutshell     | 885 ± 25   | –             | 1050–1230                        | Dates the event                    |
| SAL-4109    | Level 3 base                | Whelk                | 1260 ± 25  | 873           | 1050–1240                        | Sets the local correction          |
| SAL-4110    | Level 2                     | Hickory nutshell     | 690 ± 25   | –             | 1260–1320 (69%), 1360–1400 (26%) | Dates the event                    |
| SAL-4111    | Level 1                     | Hickory nutshell     | 480 ± 25   | –             | 1410–1460                        | Dates the event                    |
| SAL-4388    | Unit 7 below sand           | Hickory nutshell     | 1560 ± 25  | –             | 420–560                          | Dates the event                    |
| SAL-4389    | Unit 7 above sand           | Hickory nutshell     | 790 ± 25   | –             | 1210–1280                        | Dates the event                    |
| SAL-4701    | Pre-mound surface           | Hickory nutshell     | 1125 ± 25  | –             | 880–990                          | Dates the last fire before Stage 1 |
| SAL-4702    | Stage 1 fill                | Quahog               | 1650 ± 25  | 1263          | 680–850                          | Dates the source midden            |
| SAL-4703    | Stage 1 fill                | Quahog               | 1905 ± 25  | 1518          | 450–620                          | Dates the source midden            |
| SAL-4704    | Summit 1                    | Saw palmetto seed    | 1070 ± 25  | –             | 900–1020                         | Dates the event                    |
| SAL-4705    | Summit 3                    | Hickory nutshell     | 860 ± 25   | –             | 1150–1250                        | Dates Summit 3, not Summit 1       |
| SAL-4706    | Stage 2 fill                | Quahog               | 1580 ± 25  | 1193          | 710–940                          | Dates the source midden            |
| SAL-4707    | Stage 2 fill                | Quahog               | 1790 ± 25  | 1403          | 590–670                          | Dates the source midden            |
| SAL-4708    | Stage 2 fill                | Hickory nutshell     | 1085 ± 25  | –             | 890–1010                         | Building is later                  |
| SAL-4709    | Summit 2                    | Cypress heartwood    | 1190 ± 25  | –             | 760–900                          | Not used: old wood                 |
| SAL-4710    | Summit 2                    | Quahog               | 1395 ± 25  | 1008          | 990–1150                         | Dates the event                    |
| SAL-4711    | Stage 3 fill                | Hickory nutshell     | 905 ± 25   | –             | 1040–1210                        | Building is later                  |
| SAL-4712    | Summit 3                    | Saw palmetto seed    | 850 ± 25   | –             | 1160–1250                        | Dates the event                    |
| SAL-4713    | Summit 4                    | Hickory nutshell     | 590 ± 25   | –             | 1300–1420                        | Dates the event                    |
| SAL-4714    | Mound B edge                | Hickory nutshell     | 1505 ± 25  | –             | 510–640                          | Dates the event                    |
| GRL-211     | Pre-mound midden            | Whelk and quahog     | 1270 ± 75  | 1295          | 610–940                          | Dates the event                    |
| GRL-212     | Mound fill, stage not known | Quahog               | 1100 ± 80  | 1125          | 680–1120                         | Dates the source midden            |
| GRL-213     | Summit 3                    | Wood, not identified | 880 ± 80   | –             | 1020–1270                        | Agrees, not relied on              |
| SAL-5236    | Summit 2, FS 588            | Maize cob            | 145 ± 20   | –             | after 1660                       | Not used: modern                   |

#### Trail panel text

[TABLE]

107 words, including the heading.
