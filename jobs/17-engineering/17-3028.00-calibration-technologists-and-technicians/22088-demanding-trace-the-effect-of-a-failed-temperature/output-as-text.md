# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RP-204\_calibration\_review.xlsx

[Open the file](output/RP-204_calibration_review.xlsx) · Excel workbook, 308 KB

**Sheet: Read me**

| RP-204 review: every calibration since December 2025 |   |
|---|---|
| For Walter Morris to review under MET-SOP-014 section 7. All temperatures in °C. Error = unit minus reference. |   |
| Result |   |
| Calibrations reviewed | 101 jobs on 99 units, 10 December 2025 to 19 November 2026. |
| Stand as they are | 47 jobs. The reference was within ±0.05 °C at every point. |
| Pass or fail stands, values change | 31 jobs. Certificates to be amended with the corrected values. |
| PASS becomes FAIL | 17 jobs, 17 units. Four of these units were adjusted later and are good now. |
| FAIL becomes PASS | 5 jobs. The units were within limits. Five deviations to reassess. |
| Not valid | 1 job. LY-02 at −40 °C. |
| To repeat on kit B | 14 units: eight before 23 December, six in January. |
| What went wrong |   |
| 1. RO-36, all year | Coefficient B was keyed with two digits swapped (5.5827 for 5.8527). Field work read low when hot: 0.10 °C at 121, 0.46 °C at 250. Nothing at 5 °C. |
| 2. RP-204, from 14 May 2026 | The probe jumped about 0.1 °C at 0 °C (more when hot) and crept upward until November. Both readouts read high. |
| 3. RO-31 re-zero, 24 August | Took most of the shift out of bench results and hid it. Field results kept it. |
| How to follow one job |   |
| Step 1 | Readings: filter on the job number. Ten reference and ten unit readings per point. |
| Step 2 | Points: the same job. Mean ohms become true temperature with R0 and A for that date. Display minus true is the reference error. Unit minus true is the corrected error. |
| Step 3 | Calibrations: the same job. Worst point against the SOP limit gives the corrected result and whether the original stands. |
| Step 4 | Parameters and Ice points: where R0, A, B, C, the shift date and the limits come from. Change the shift date and everything recalculates. Outcome text does not: it was written for the date shown. |
| Judgments to review |   |
| Shift date | 14 May at midday. LP-115 (13 May) is the only result that would change if the shift came a day or two earlier. |
| "Stands" | Used when the reference error is within ±0.05 °C at every point, because the SOP uncertainty already allows the probe that much. |
| R0 after the shift | A straight line through 30 ice points, not the single nearest check. It meets Patapsco's as-received value within 0.01 °C. |
| Uncertainty | SOP figures kept for corrected results (0.06 bench, 0.12 field). The correction is known better than the ±0.05 they already allow. |
| Reference error, as left | The main sheet shows it for the as-found run. The as-left run the same day is on Points and differs by less than 0.001 °C for the same temperature. |
| Kit B | Taken as good. The RO-33 coefficients were not in the folder and need a check before the first repeat. |
| Colors | Blue figures are typed from the source files. Black figures are formulas. Red = changes or fails. Yellow = values change. Green = stands. |

**Sheet: Calibrations**

| Every calibration done with RP-204, 10 December 2025 to 19 November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per job. All numbers are formulas from the Points sheet. Limits are the SOP section 4 acceptance limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job |   |   |   |   |   |   | Test points |   |   | Reference error (display − true) |   |   | As found, corrected |   |   |
| Job | Date | Asset | Used for | Readout | Toler-ance ± | Limit ± | Point 1 | Point 2 | Point 3 | Point 1 | Point 2 | Point 3 | Point 1 | Point 2 | Point 3 |
| TC-25-0312 | 2025-12-10 | FZ-01 | -80 C, serum samples | RO-36 | 1 | 1 | -80 |   |   | -0.0422 |   |   | -0.3927 |   |   |
| TC-25-0313 | 2025-12-16 | LP-101 | AC-05 stoppers, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0.0001 | 0.0001 | 0.0001 | 0.032 | 0.0404 | 0.0368 |
| TC-25-0314 | 2025-12-17 | DL-201 | Warehouse receiving, 2-8 C, reagents | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | -0.0001 | -0 | -0 | 0.0732 | 0.0797 | 0.0644 |
| TC-26-0002 | 2026-01-07 | CR-01 | Raw materials | RO-36 | 0.5 | 0.5 | 5 |   |   | -0.0002 |   |   | 0.1202 |   |   |
| TC-26-0004 | 2026-01-13 | LP-102 | AC-01 media, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0.0001 | -0 | -0 | -0.0645 | -0.0805 | -0.0646 |
| TC-26-0005 | 2026-01-14 | AC-01 | Media fill vessels, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | -0.103 | -0.1263 |   | -0.3228 | -0.3283 |   |
| TC-26-0007 | 2026-01-20 | TH-301 | Media prep water bath | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | -0.0001 | -0.0001 | 0.0001 | 0.0248 | 0.0304 | 0.0278 |
| TC-26-0008 | 2026-01-21 | DL-202 | Cold room mapping | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | 0.0001 | 0.0002 | 0.0001 | -0.0904 | -0.11 | -0.0929 |
| TC-26-0010 | 2026-01-27 | DH-01 | Vial depyrogenation, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.2059 | -0.456 |   | 0.4845 | 0.6942 |   |
| TC-26-0011 | 2026-01-29 | FZ-02 | -30 C, cell bank backup | RO-36 | 1 | 1 | -30 |   |   | -0.006 |   |   | 0.2739 |   |   |
| TC-26-0012 | 2026-02-03 | LP-104 | AC-09 waste decontamination cycles | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0.0002 | -0 | 0.0001 | 0.1737 | 0.1897 | 0.1735 |
| TC-26-0013 | 2026-02-04 | DH-02 | Glassware depyrogenation, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.2063 | -0.4551 |   | 0.0039 | -0.105 |   |
| TC-26-0015 | 2026-02-10 | DL-203 | Shippers, 2-8 C, cell culture media | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | -0.0002 | -0.0001 | 0 | 0.3083 | 0.3803 | 0.3049 |
| TC-26-0016 | 2026-02-11 | AC-02 | Lab glassware, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | -0.1024 | -0.1263 |   | 0.6173 | 0.455 |   |
| TC-26-0017 | 2026-02-12 | IN-01 | Process development, 37 C | RO-36 | 0.3 | 0.18 | 37 |   |   | -0.0093 |   |   | 0.0411 |   |   |
| TC-26-0019 | 2026-02-17 | TH-303 | Heat inactivation bath, 56 C, serum | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | -0 | 0.0001 | 0.0001 | -0.0582 | -0.0701 | -0.0592 |
| TC-26-0020 | 2026-02-18 | DH-03 | Glassware depyrogenation, stainless change parts, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.2053 | -0.4549 |   | -0.6017 | -1.115 |   |
| TC-26-0021 | 2026-02-19 | LY-01 | Clinical lots | RO-36 | 0.5 | 0.5 | -40 | 0 | 25 | -0.0107 | 0 | -0.0043 | 0.1051 | 0.1398 | 0.1091 |
| TC-26-0023 | 2026-02-25 | DH-05 | Glassware depyrogenation, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.2058 | -0.4549 |   | -0.2418 | -0.5147 |   |
| TC-26-0025 | 2026-03-03 | DL-204 | Shippers, 2-8 C, clinical vials to trial sites | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | -0 | -0 | 0 | 0.112 | 0.1398 | 0.1303 |
| TC-26-0026 | 2026-03-04 | CR-04 | Labels and empty kit components | RO-36 | 0.5 | 0.5 | 5 |   |   | -0.0002 |   |   | -0.1804 |   |   |
| TC-26-0028 | 2026-03-10 | LP-103 | AC-07 filling parts, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0 | -0.0001 | 0 | 0.0461 | 0.0499 | 0.0426 |
| TC-26-0029 | 2026-03-11 | AC-03 | Filter housings, porous loads, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | -0.1026 | -0.1263 |   | -0.0024 | -0.044 |   |
| TC-26-0031 | 2026-03-17 | TH-305 | ELISA water bath, 37 C, stability samples | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | -0.0002 | -0 | -0 | 0.0806 | 0.1005 | 0.0884 |
| TC-26-0032 | 2026-03-18 | DH-06 | Vial depyrogenation, development lots, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.2056 | -0.4549 |   | -0.5834 | -1.085 |   |
| TC-26-0033 | 2026-03-19 | IN-03 | Process development, 37 C | RO-36 | 0.3 | 0.18 | 37 |   |   | -0.0093 |   |   | -0.1198 |   |   |
| TC-26-0034 | 2026-03-24 | LP-106 | AC-03 filter housings, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0.0002 | 0.0001 | -0 | -0.0982 | -0.1195 | -0.1125 |
| TC-26-0035 | 2026-03-25 | AC-04 | Equipment and change parts, hard goods, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | -0.1028 | -0.1265 |   | -0.543 | -0.5096 |   |
| TC-26-0037 | 2026-03-26 | FZ-04 | -80 C, bulk intermediates | RO-36 | 1 | 1 | -80 |   |   | -0.0419 |   |   | 0.5684 |   |   |
| TC-26-0038 | 2026-03-31 | DL-205 | Warehouse receiving, 2-8 C, reagents | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | -0.0001 | -0.0001 | -0 | -0.053 | -0.0602 | -0.0518 |
| TC-26-0041 | 2026-04-08 | AC-05 | Stoppers, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | -0.1027 | -0.1262 |   | -0.2524 | -0.2651 |   |
| TC-26-0043 | 2026-04-14 | FZ-03 | -80 C, retains | RO-36 | 1 | 1 | -80 |   |   | -0.0424 |   |   | -0.462 |   |   |
| TC-26-0045 | 2026-04-16 | IN-07 | Virology, 37 C | RO-36 | 0.3 | 0.18 | 37 |   |   | -0.0094 |   |   | 0.1108 |   |   |
| TC-26-0046 | 2026-04-22 | LP-105 | AC-10 gowns and textiles | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.0001 | -0.0001 | -0.0001 | 0.1222 | 0.1399 | 0.119 |
| TC-26-0047 | 2026-04-23 | CR-03 | Buffers and media | RO-36 | 0.5 | 0.5 | 5 |   |   | -0.0002 |   |   | 0.4201 |   |   |
| TC-26-0049 | 2026-04-29 | TH-306 | Media prep water bath | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | -0 | 0.0001 | -0 | 0.0597 | 0.0701 | 0.0616 |
| TC-26-0050 | 2026-05-05 | DL-208 | Shippers, 2-8 C, clinical vials to trial sites | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | 0.0001 | -0.0001 | 0.0001 | 0.1972 | 0.2102 | 0.185 |
| TC-26-0052 | 2026-05-12 | DL-211 | Shippers, 2-8 C, cell culture media | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | -0 | -0.0001 | -0 | 0.036 | 0.0398 | 0.0348 |
| TC-26-0053 | 2026-05-13 | LP-115 | AC-05 stoppers for aseptic fill, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | -0.0002 | 0.0001 | 0.0001 | 0.1117 | 0.1305 | 0.1051 |
| TC-26-0054 | 2026-05-14 | FZ-06 | -80 C, cell bank backup | RO-36 | 1 | 1 | -80 |   |   | -0.0421 |   |   | 0.2882 |   |   |
| TC-26-0055 | 2026-05-15 | AC-06 | Buffer bottles, liquid loads, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | 0.037 | 0.0183 |   | 0.2368 | 0.1995 |   |
| TC-26-0058 | 2026-05-27 | TH-314 | Enzyme bath, 37 C, process development | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | 0.1062 | 0.1108 | 0.1181 | 0.0611 | 0.0608 | 0.0771 |
| TC-26-0060 | 2026-06-02 | LP-108 | AC-01 media, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.1367 | 0.1452 | 0.15 | 0.0874 | 0.085 | 0.0977 |
| TC-26-0062 | 2026-06-04 | DH-04 | Vial depyrogenation, 250 C | RO-36 | 1 | 1 | 170 | 250 |   | -0.0412 | -0.2579 |   | -0.8928 | -1.6777 |   |
| TC-26-0063 | 2026-06-09 | FZ-05 | -30 C, serum samples | RO-36 | 1 | 1 | -30 |   |   | 0.0817 |   |   | -0.1385 |   |   |
| TC-26-0064 | 2026-06-09 | LP-107 | AC-07 filling machine parts and stopper bowls, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.1385 | 0.147 | 0.1521 | 0.2725 | 0.2973 | 0.273 |
| TC-26-0065 | 2026-06-10 | TH-304 | Sets and verifies the 37 C baths for the lot-release potency assay | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | 0.1093 | 0.1139 | 0.1215 | 0.1749 | 0.1836 | 0.1782 |
| TC-26-0066 | 2026-06-11 | AC-08 | Lab glassware, 121.1 C and 134 C cycles | RO-36 | 0.5 | 0.5 | 121.1 | 134 |   | 0.0444 | 0.026 |   | 0.0839 | 0.0607 |   |
| TC-26-0068 | 2026-06-16 | LP-110 | AC-03 sterilizing filter housings, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.1404 | 0.1489 | 0.1542 | 0.2569 | 0.2892 | 0.2776 |
| TC-26-0069 | 2026-06-16 | TH-307 | QC bench thermometer | RO-31 | 0.2 | 0.14 | 25 | 37 | 56 | 0.1103 | 0.1152 | 0.1228 | -0.0622 | -0.0744 | -0.0474 |
| TC-26-0070 | 2026-06-17 | DL-207 | Shippers, 2-8 C, cell culture media | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | 0.1016 | 0.1025 | 0.1039 | 0.1424 | 0.1521 | 0.1446 |
| TC-26-0071 | 2026-06-18 | CR-06 | Buffers and media | RO-36 | 0.5 | 0.5 | 5 |   |   | 0.1027 |   |   | 0.253 |   |   |
| TC-26-0072 | 2026-06-23 | LP-116 | AC-07 filling machine parts, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.1422 | 0.1509 | 0.1563 | 0.275 | 0.3013 | 0.2884 |
| TC-26-0073 | 2026-06-24 | LP-114 | AC-01 media, cycle release on load probe | RO-31 | 0.25 | 0.25 | 100 | 121.1 | 134 | 0.1425 | 0.1511 | 0.1566 | 0.1252 | 0.1315 | 0.138 |
| TC-26-0074 | 2026-06-25 | DL-214 | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | RO-31 | 0.3 | 0.3 | 2 | 5 | 8 | 0.103 | 0.1044 | 0.1054 | 0.3259 | 0.3444 | 0.2978 |
| TC-26-0075 | 2026-06-25 | IN-04 | Virology, 37 C | RO-36 | 0.3 | 0.18 | 37 |   |   | 0.1075 |   |   | 0.067 |   |   |

… (45 more rows and more columns in the original file)

**Sheet: Repeat plan**

| What gets repeated on kit B, and what waits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Eight slots before the building closes on 23 December 2026. |   |   |   |   |   |   |   |
| Before the first repeat: check every coefficient in RO-33 against PMS-26-07711 with a second person. Four units checked on both kits agree within 0.02 °C (Checks, part 5), so no fault is expected. Swaps below assume probes listed for the same autoclave are interchangeable. Owners to confirm. |   |   |   |   |   |   |   |
| A. The eight, in order |   |   |   |   |   |   |   |
| Order | Unit | Used for | Corrected error | Limit ± | Which way | Why here | Until it is done |
| 1 | CR-02 | LV-12 filled vials (aluminum hydroxide adjuvant), finished goods | 0.5479 | 0.5 | High: actual colder | Holds LV-12 filled vials and finished goods. Runs colder than shown and the adjuvant must not freeze. Nothing in the folder says the stock can move. | Take 0.55 off every displayed value. Raise the low alarm to 2.6 on the display. Nancy decides whether LV-12 stays. Do not adjust before the kit B as-found. |
| 2 | LP-118 | AC-01 aseptic media fill vessels, cycle release on load probe | 0.3349 | 0.25 | High: actual colder | Releases AC-01 aseptic media fill vessels. Load colder than shown. Largest error of the three load probes. | Stop using it now. Use LP-102, LP-108, LP-114 or LP-120 on AC-01. |
| 3 | LP-112 | AC-03 sterilizing filter housings, cycle release on load probe | 0.3147 | 0.25 | High: actual colder | Releases AC-03 sterilizing filter housings. Load colder than shown. | Stop using it now. Use LP-106 or LP-110 on AC-03. |
| 4 | LP-107 | AC-07 filling machine parts and stopper bowls, cycle release on load probe | 0.2973 | 0.25 | High: actual colder | Releases AC-07 filling machine parts and stopper bowls. Load colder than shown. | Stop using it now. Use LP-116, LP-103 or LP-109 on AC-07. |
| 5 | DL-214 | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | 0.3444 | 0.3 | High: actual colder | Ships LV-12 clinical vials to trial sites. Shipper colder than shown, freeze-sensitive. Can be left on the shelf, so it follows the probes. | Do not ship with it. Use DL-204, DL-208, DL-212, DL-216, DL-220 or DL-224. |
| 6 | TH-304 | Sets and verifies the 37 C baths for the lot-release potency assay | 0.1836 | 0.14 | High: actual colder | Sets and verifies the 37 °C baths for the lot-release potency assay. | Do not set baths with it. Use TH-307, TH-312 or TH-317. |
| 7 | IN-05 | GMP cell expansion, master cell bank work, 37 C | 0.2602 | 0.18 | High: actual colder | GMP cell expansion and master cell bank work. Outside the limit but inside the ±0.30 tolerance. | Take 0.26 off every displayed value. Do not change the setpoint before the kit B as-found. |
| 8 | AC-04 | Equipment and change parts, hard goods, 121.1 C and 134 C cycles | -0.543 | 0.5 | Low: actual hotter | Runs hotter than shown, so sterilizing is not short. Takes the last slot ahead of DH-03 and DH-06 because no other autoclave is listed for its loads. Those ovens have others. | Limited-use tag, hard goods only: add 0.5 to every displayed value. Needs Nancy's agreement. If she does not agree, hold it. |
| B. Waits until January, in order |   |   |   |   |   |   |   |
| Order | Unit | Used for | Corrected error | Limit ± | Which way | Why it can wait | What we do with it until then |
| 1 | LY-02 | Clinical lots. No campaign booked until February 2027 | 0.229 | 0.5 | Not known at −40 °C | Reference wandered 0.61 at −40 °C, so that point is not valid. 0 and 25 °C pass. | Idle. Tag "do not use". Must be done before the February 2027 campaign. |
| 2 | DH-03 | Glassware depyrogenation, stainless change parts, 250 C | -1.115 | 1 | Low: actual hotter | Hotter than shown, so depyrogenation is not short. Glassware and stainless parts. Next due 18 February anyway. | Limited-use tag: 250 shown is 251.1. Leave the setpoint alone. Needs Nancy's agreement. If she does not agree, use DH-02, DH-05 or DH-07. |
| 3 | DH-06 | Vial depyrogenation, development lots, 250 C | -1.085 | 1 | Low: actual hotter | Hotter than shown, so depyrogenation is not short. Development lots only. | Limited-use tag: 250 shown is 251.1. Leave the setpoint alone. Needs Nancy's agreement. If she does not agree, use DH-01 or DH-04. |
| 4 | LP-121 | Spare. Never issued | 0.3401 | 0.25 | High: actual colder | Spare. Never issued, so no cycle was released on it. | Hold tag, stays in the crib. |
| 5 | TH-309 | Technician training, demonstration baths only. Non-GMP | 0.1953 | 0.14 | High: actual colder | Training and demonstration baths only. Non-GMP. | Tag "demonstration only, not for measurement". |
| 6 | DL-206 | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | 0.3382 | 0.3 | High: actual colder | Withdrawn 2 October 2026. | Stays withdrawn. Calibrate only if Supply Chain wants it back. |
| C. Routine calibrations falling due, not in the eight |   |   |   |   |   |   |   |
| These have no slot. With RP-204 on hold, kit B is the only kit. The SOP has no rule for extending a due date, so each December one needs a decision. All passed their last calibration. |   |   |   |   |   |   |   |
|   | Unit | Used for | Due | Last error |   | Suggestion |   |
|   | FZ-01 | -80 C, serum samples | 2026-12-10 | -0.3927 | Last done on kit A | Passed due date on 10 December. −0.39 against ±1.00. Ask Nancy to approve an extension to January. Cannot be swapped out. |   |
|   | LP-101 | AC-05 stoppers, cycle release on load probe | 2026-12-16 | 0.0404 | Last done on kit A | Take out of use from 17 December. Use LP-113, LP-115 or LP-119 on AC-05. |   |
|   | DL-201 | Warehouse receiving, 2-8 C, reagents | 2026-12-17 | 0.0797 | Last done on kit A | Take out of use from 18 December. Use DL-205, DL-213 or DL-221 at receiving. |   |
|   | RF-401 | Reference materials | 2027-01-06 | 0.21 | Last done on kit B | January, kit B |   |
|   | CR-01 | Raw materials | 2027-01-07 | 0.1202 | Last done on kit A | January, kit B |   |
|   | RF-402 | Antibodies | 2027-01-08 | -0.1 | Last done on kit B | January, kit B |   |
|   | LP-102 | AC-01 media, cycle release on load probe | 2027-01-13 | -0.0805 | Last done on kit A | January, kit B |   |
|   | AC-01 | Media fill vessels, 121.1 C and 134 C cycles | 2027-01-14 | -0.3283 | Last done on kit A | January, kit B |   |
|   | DL-217 | Warehouse receiving, 2-8 C, reagents | 2027-01-15 | 0.07 | Last done on kit B | January, kit B |   |
|   | TH-301 | Media prep water bath | 2027-01-20 | 0.0304 | Last done on kit A | January, kit B |   |
|   | DL-202 | Cold room mapping | 2027-01-21 | -0.11 | Last done on kit A | January, kit B |   |
|   | RF-403 | Samples in process | 2027-01-22 | 0.05 | Last done on kit B | January, kit B |   |
|   | DH-01 | Vial depyrogenation, 250 C | 2027-01-27 | -0.3557 | Last done on kit A | January, kit B |   |
|   | FZ-02 | -30 C, cell bank backup | 2027-01-29 | 0.2739 | Last done on kit A | January, kit B |   |

**Sheet: Use to review**

| Use that Quality Assurance has to look at |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each window starts at the unit's last good calibration, because the records cannot show when in between it went out. |   |   |   |   |   |   |   |
| Unit | Used for | Corrected error | Limit ± | Actual was | Look at use from | to | What to look for |
| CR-02 | LV-12 filled vials (aluminum hydroxide adjuvant), finished goods | 0.5479 | 0.5 | Colder than shown | 2025-09-10 | Today, or the day it leaves use | Any displayed value below 2.6 was really below 2.0. LV-12 must not freeze. Compare with its freeze limit after taking off 0.55. |
| DL-214 | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | 0.3444 | 0.3 | Colder than shown | 2025-06-27 | Today, or the day it leaves use | LV-12 trial shipments. Any displayed value below 2.4 was really below 2.0. |
| DL-206 | Shippers, 2-8 C, LV-12 clinical vials (aluminum hydroxide adjuvant) to trial sites | 0.3382 | 0.3 | Colder than shown | 2025-07-18 | 2026-10-02 | LV-12 trial shipments. Any displayed value below 2.4 was really below 2.0. |
| DL-209 | Warehouse receiving, 2-8 C, LV-12 bulk adjuvanted product | 0.3508 | 0.3 | Colder than shown | 2025-08-01 | 2026-07-29 | LV-12 bulk receipts. Any displayed value below 2.4 was really below 2.0. |
| LP-118 | AC-01 aseptic media fill vessels, cycle release on load probe | 0.3349 | 0.25 | Colder than shown | 2025-08-21 | Today, or the day it leaves use | AC-01 media fill vessel cycles released on this probe. Recalculate with 0.33 taken off. |
| LP-112 | AC-03 sterilizing filter housings, cycle release on load probe | 0.3147 | 0.25 | Colder than shown | 2025-07-14 | Today, or the day it leaves use | AC-03 filter housing cycles released on this probe. Recalculate with 0.31 taken off. |
| LP-110 | AC-03 sterilizing filter housings, cycle release on load probe | 0.2892 | 0.25 | Colder than shown | 2025-06-20 | 2026-11-12 | AC-03 filter housing cycles released on this probe. Recalculate with 0.29 taken off. |
| LP-107 | AC-07 filling machine parts and stopper bowls, cycle release on load probe | 0.2973 | 0.25 | Colder than shown | 2025-06-12 | Today, or the day it leaves use | AC-07 filling parts and stopper bowl cycles released on this probe. Recalculate with 0.30 taken off. |
| LP-116 | AC-07 filling machine parts, cycle release on load probe | 0.3013 | 0.25 | Colder than shown | 2025-07-03 | 2026-10-06 | AC-07 filling parts cycles released on this probe. Recalculate with 0.30 taken off. |
| TH-304 | Sets and verifies the 37 C baths for the lot-release potency assay | 0.1836 | 0.14 | Colder than shown | 2025-06-18 | Today, or the day it leaves use | Potency assay baths set to 37.0 ran at about 36.8. Check against the assay's bath limits. |
| TH-302 | Heat inactivation bath, 56 C, clinical serum samples | 0.2286 | 0.14 | Colder than shown | 2025-06-26 | 2026-06-30 | Serum heated at 56.0 was at about 55.8. Check against the method's minimum. |
| IN-05 | GMP cell expansion, master cell bank work, 37 C | 0.2602 | 0.18 | Colder than shown | 2025-10-10 | Today, or the day it leaves use | 37.0 shown was about 36.7. Check against the cell culture limits. |
| AC-04 | Equipment and change parts, hard goods, 121.1 C and 134 C cycles | -0.543 | 0.5 | Hotter than shown | 2025-04-01 | Today, or the day it leaves use | 121.1 shown was about 121.6. Sterilizing was not short. Look only for loads with an upper limit. |
| DH-03 | Glassware depyrogenation, stainless change parts, 250 C | -1.115 | 1 | Hotter than shown | 2025-02-14 | Today, or the day it leaves use | 250 shown was about 251.1. Depyrogenation was not short. Look only for loads with an upper limit. |
| DH-06 | Vial depyrogenation, development lots, 250 C | -1.085 | 1 | Hotter than shown | 2025-03-28 | Today, or the day it leaves use | 250 shown was about 251.1. Depyrogenation was not short. Look only for loads with an upper limit. |
| LY-02 is not on this list. Its −40 °C point was not valid on 23 September 2026 and will be repeated in January. 0 and 25 °C pass, and nothing suggests a fault. Its last valid −40 °C check was 2 October 2025. |   |   |   |   |   |   |   |
| LP-121 (never issued) and TH-309 (training only) failed as well, but have no product use. |   |   |   |   |   |   |   |
| Load probes: the correction is for the worst test point. At 121 °C, 0.3 °C colder is about 7% less lethality per minute (z = 10 °C). |   |   |   |   |   |   |   |
| All prior calibrations were in tolerance, as the asset list states. The RO-36 coefficients used before December 2025 were not in the folder and have not been checked. |   |   |   |   |   |   |   |

**Sheet: Points**

| Calculation, one line per test point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Follows the readings: mean ohms → true temperature → reference error → corrected unit error. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Date | Asset | Readout | Phase | Nominal | Readings | First reading | Mean reference (ohm) | Mean reference displayed | Mean unit | Reference spread | Spread within limit? | Error as recorded | Probe state | R0 used (ohm) |
|   |   |   |   |   |   | count | min | mean | mean | mean | max − min |   | K − J | time against Parameters B12 | certificate or ice-point line |
| TC-25-0312 | 2025-12-10 | FZ-01 | RO-36 | AF | -80 | 10 | 2025-12-10 08:00 | 67.7852 | -79.9055 | -80.256 | 0.014 | Yes | -0.3505 | Before | 100.022 |
| TC-25-0313 | 2025-12-16 | LP-101 | RO-31 | AF | 100 | 10 | 2025-12-16 09:01 | 139.281 | 99.9879 | 100.02 | 0.015 | Yes | 0.0321 | Before | 100.022 |
| TC-25-0313 | 2025-12-16 | LP-101 | RO-31 | AF | 121.1 | 10 | 2025-12-16 09:47 | 147.421 | 121.1 | 121.14 | 0.006 | Yes | 0.0403 | Before | 100.022 |
| TC-25-0313 | 2025-12-16 | LP-101 | RO-31 | AF | 134 | 10 | 2025-12-16 10:36 | 152.352 | 133.956 | 133.993 | 0.009 | Yes | 0.0367 | Before | 100.022 |
| TC-25-0314 | 2025-12-17 | DL-201 | RO-31 | AF | 2 | 10 | 2025-12-17 09:05 | 100.824 | 2.0137 | 2.087 | 0.015 | Yes | 0.0733 | Before | 100.022 |
| TC-25-0314 | 2025-12-17 | DL-201 | RO-31 | AF | 5 | 10 | 2025-12-17 09:48 | 102.012 | 4.9983 | 5.078 | 0.014 | Yes | 0.0797 | Before | 100.022 |
| TC-25-0314 | 2025-12-17 | DL-201 | RO-31 | AF | 8 | 10 | 2025-12-17 10:31 | 103.217 | 8.0276 | 8.092 | 0.012 | Yes | 0.0644 | Before | 100.022 |
| TC-26-0002 | 2026-01-07 | CR-01 | RO-36 | AF | 5 | 10 | 2026-01-07 08:25 | 101.981 | 4.9216 | 5.042 | 0.015 | Yes | 0.1204 | Before | 100.022 |
| TC-26-0004 | 2026-01-13 | LP-102 | RO-31 | AF | 100 | 10 | 2026-01-13 09:14 | 139.296 | 100.026 | 99.962 | 0.012 | Yes | -0.0644 | Before | 100.022 |
| TC-26-0004 | 2026-01-13 | LP-102 | RO-31 | AF | 121.1 | 10 | 2026-01-13 10:08 | 147.416 | 121.087 | 121.006 | 0.014 | Yes | -0.0805 | Before | 100.022 |
| TC-26-0004 | 2026-01-13 | LP-102 | RO-31 | AF | 134 | 10 | 2026-01-13 10:43 | 152.403 | 134.088 | 134.023 | 0.012 | Yes | -0.0646 | Before | 100.022 |
| TC-26-0005 | 2026-01-14 | AC-01 | RO-36 | AF | 121.1 | 10 | 2026-01-14 08:30 | 147.409 | 120.966 | 120.746 | 0.015 | Yes | -0.2198 | Before | 100.022 |
| TC-26-0005 | 2026-01-14 | AC-01 | RO-36 | AF | 134 | 10 | 2026-01-14 09:10 | 152.359 | 133.847 | 133.645 | 0.01 | Yes | -0.202 | Before | 100.022 |
| TC-26-0007 | 2026-01-20 | TH-301 | RO-31 | AF | 25 | 10 | 2026-01-20 09:48 | 109.963 | 25.0391 | 25.064 | 0.012 | Yes | 0.0249 | Before | 100.022 |
| TC-26-0007 | 2026-01-20 | TH-301 | RO-31 | AF | 37 | 10 | 2026-01-20 10:29 | 114.675 | 36.9715 | 37.002 | 0.02 | Yes | 0.0305 | Before | 100.022 |
| TC-26-0007 | 2026-01-20 | TH-301 | RO-31 | AF | 56 | 10 | 2026-01-20 11:20 | 122.141 | 55.9673 | 55.995 | 0.008 | Yes | 0.0277 | Before | 100.022 |
| TC-26-0008 | 2026-01-21 | DL-202 | RO-31 | AF | 2 | 10 | 2026-01-21 09:06 | 100.81 | 1.9805 | 1.89 | 0.014 | Yes | -0.0905 | Before | 100.022 |
| TC-26-0008 | 2026-01-21 | DL-202 | RO-31 | AF | 5 | 10 | 2026-01-21 09:44 | 102.019 | 5.0172 | 4.907 | 0.008 | Yes | -0.1102 | Before | 100.022 |
| TC-26-0008 | 2026-01-21 | DL-202 | RO-31 | AF | 8 | 10 | 2026-01-21 10:38 | 103.195 | 7.972 | 7.879 | 0.011 | Yes | -0.093 | Before | 100.022 |
| TC-26-0010 | 2026-01-27 | DH-01 | RO-36 | AF | 170 | 10 | 2026-01-27 08:37 | 166.115 | 169.901 | 170.591 | 0.013 | Yes | 0.6904 | Before | 100.022 |
| TC-26-0010 | 2026-01-27 | DH-01 | RO-36 | AF | 250 | 10 | 2026-01-27 09:15 | 196.033 | 249.668 | 250.818 | 0.009 | Yes | 1.1502 | Before | 100.022 |
| TC-26-0010 | 2026-01-27 | DH-01 | RO-36 | AL | 170 | 10 | 2026-01-27 10:29 | 166.057 | 169.749 | 169.809 | 0.014 | Yes | 0.0599 | Before | 100.022 |
| TC-26-0010 | 2026-01-27 | DH-01 | RO-36 | AL | 250 | 10 | 2026-01-27 11:14 | 195.999 | 249.577 | 249.677 | 0.011 | Yes | 0.0999 | Before | 100.022 |
| TC-26-0011 | 2026-01-29 | FZ-02 | RO-36 | AF | -30 | 10 | 2026-01-29 08:05 | 87.9843 | -30.0759 | -29.796 | 0.012 | Yes | 0.2799 | Before | 100.022 |
| TC-26-0012 | 2026-02-03 | LP-104 | RO-31 | AF | 100 | 10 | 2026-02-03 09:47 | 139.297 | 100.029 | 100.203 | 0.017 | Yes | 0.1739 | Before | 100.022 |
| TC-26-0012 | 2026-02-03 | LP-104 | RO-31 | AF | 121.1 | 10 | 2026-02-03 10:26 | 147.411 | 121.073 | 121.263 | 0.018 | Yes | 0.1897 | Before | 100.022 |
| TC-26-0012 | 2026-02-03 | LP-104 | RO-31 | AF | 134 | 10 | 2026-02-03 11:17 | 152.38 | 134.028 | 134.201 | 0.008 | Yes | 0.1734 | Before | 100.022 |
| TC-26-0013 | 2026-02-04 | DH-02 | RO-36 | AF | 170 | 10 | 2026-02-04 08:21 | 166.16 | 170.021 | 170.231 | 0.013 | Yes | 0.2102 | Before | 100.022 |
| TC-26-0013 | 2026-02-04 | DH-02 | RO-36 | AF | 250 | 10 | 2026-02-04 08:59 | 195.954 | 249.456 | 249.806 | 0.009 | Yes | 0.3501 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AF | 2 | 10 | 2026-02-10 09:13 | 100.828 | 2.0235 | 2.332 | 0.016 | Yes | 0.3085 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AF | 5 | 10 | 2026-02-10 09:56 | 102.032 | 5.0496 | 5.43 | 0.01 | Yes | 0.3804 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AF | 8 | 10 | 2026-02-10 10:45 | 103.245 | 8.0981 | 8.403 | 0.017 | Yes | 0.3049 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AL | 2 | 10 | 2026-02-10 12:01 | 100.79 | 1.9283 | 1.945 | 0.013 | Yes | 0.0167 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AL | 5 | 10 | 2026-02-10 12:47 | 101.981 | 4.9218 | 4.942 | 0.01 | Yes | 0.0202 | Before | 100.022 |
| TC-26-0015 | 2026-02-10 | DL-203 | RO-31 | AL | 8 | 10 | 2026-02-10 13:36 | 103.213 | 8.0184 | 8.035 | 0.013 | Yes | 0.0166 | Before | 100.022 |
| TC-26-0016 | 2026-02-11 | AC-02 | RO-36 | AF | 121.1 | 10 | 2026-02-11 08:22 | 147.332 | 120.766 | 121.486 | 0.016 | Yes | 0.7197 | Before | 100.022 |
| TC-26-0016 | 2026-02-11 | AC-02 | RO-36 | AF | 134 | 10 | 2026-02-11 09:09 | 152.329 | 133.77 | 134.351 | 0.012 | Yes | 0.5813 | Before | 100.022 |
| TC-26-0016 | 2026-02-11 | AC-02 | RO-36 | AL | 121.1 | 10 | 2026-02-11 10:13 | 147.394 | 120.926 | 120.976 | 0.006 | Yes | 0.0502 | Before | 100.022 |
| TC-26-0016 | 2026-02-11 | AC-02 | RO-36 | AL | 134 | 10 | 2026-02-11 11:06 | 152.423 | 134.014 | 134.057 | 0.013 | Yes | 0.0434 | Before | 100.022 |
| TC-26-0017 | 2026-02-12 | IN-01 | RO-36 | AF | 37 | 10 | 2026-02-12 08:37 | 114.584 | 36.7336 | 36.784 | 0.012 | Yes | 0.0504 | Before | 100.022 |
| TC-26-0019 | 2026-02-17 | TH-303 | RO-31 | AF | 25 | 10 | 2026-02-17 09:12 | 109.965 | 25.0432 | 24.985 | 0.015 | Yes | -0.0582 | Before | 100.022 |
| TC-26-0019 | 2026-02-17 | TH-303 | RO-31 | AF | 37 | 10 | 2026-02-17 10:03 | 114.681 | 36.9892 | 36.919 | 0.013 | Yes | -0.0702 | Before | 100.022 |
| TC-26-0019 | 2026-02-17 | TH-303 | RO-31 | AF | 56 | 10 | 2026-02-17 10:53 | 122.164 | 56.0263 | 55.967 | 0.011 | Yes | -0.0593 | Before | 100.022 |
| TC-26-0020 | 2026-02-18 | DH-03 | RO-36 | AF | 170 | 10 | 2026-02-18 08:21 | 166.013 | 169.632 | 169.236 | 0.004 | Yes | -0.3964 | Before | 100.022 |
| TC-26-0020 | 2026-02-18 | DH-03 | RO-36 | AF | 250 | 10 | 2026-02-18 09:03 | 195.959 | 249.47 | 248.81 | 0.012 | Yes | -0.6601 | Before | 100.022 |
| TC-26-0021 | 2026-02-19 | LY-01 | RO-36 | AF | -40 | 10 | 2026-02-19 08:46 | 84.0189 | -39.9248 | -39.809 | 0.019 | Yes | 0.1158 | Before | 100.022 |
| TC-26-0021 | 2026-02-19 | LY-01 | RO-36 | AF | 0 | 10 | 2026-02-19 09:33 | 100.061 | 0.1002 | 0.24 | 0.008 | Yes | 0.1398 | Before | 100.022 |
| TC-26-0021 | 2026-02-19 | LY-01 | RO-36 | AF | 25 | 10 | 2026-02-19 10:08 | 109.903 | 24.8836 | 24.997 | 0.015 | Yes | 0.1134 | Before | 100.022 |
| TC-26-0023 | 2026-02-25 | DH-05 | RO-36 | AF | 170 | 10 | 2026-02-25 08:13 | 166.089 | 169.832 | 169.796 | 0.015 | Yes | -0.036 | Before | 100.022 |
| TC-26-0023 | 2026-02-25 | DH-05 | RO-36 | AF | 250 | 10 | 2026-02-25 08:50 | 195.939 | 249.414 | 249.354 | 0.012 | Yes | -0.0598 | Before | 100.022 |
| TC-26-0025 | 2026-03-03 | DL-204 | RO-31 | AF | 2 | 10 | 2026-03-03 09:33 | 100.814 | 1.989 | 2.101 | 0.008 | Yes | 0.112 | Before | 100.022 |
| TC-26-0025 | 2026-03-03 | DL-204 | RO-31 | AF | 5 | 10 | 2026-03-03 10:13 | 102.011 | 4.9972 | 5.137 | 0.005 | Yes | 0.1398 | Before | 100.022 |
| TC-26-0025 | 2026-03-03 | DL-204 | RO-31 | AF | 8 | 10 | 2026-03-03 10:58 | 103.216 | 8.0267 | 8.157 | 0.007 | Yes | 0.1303 | Before | 100.022 |
| TC-26-0026 | 2026-03-04 | CR-04 | RO-36 | AF | 5 | 10 | 2026-03-04 08:48 | 102.035 | 5.0562 | 4.876 | 0.009 | Yes | -0.1802 | Before | 100.022 |
| TC-26-0028 | 2026-03-10 | LP-103 | RO-31 | AF | 100 | 10 | 2026-03-10 09:07 | 139.269 | 99.9559 | 100.002 | 0.016 | Yes | 0.0461 | Before | 100.022 |
| TC-26-0028 | 2026-03-10 | LP-103 | RO-31 | AF | 121.1 | 10 | 2026-03-10 09:53 | 147.447 | 121.167 | 121.217 | 0.013 | Yes | 0.05 | Before | 100.022 |

… (202 more rows and more columns in the original file)

**Sheet: Parameters**

| Coefficients, shift date and limits |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue cells are typed from the source files. Change one and every sheet follows. |   |   |   |   |   |
| Coefficients | R0 (ohm) | A | B | C (below 0 °C) | Source |
| Certificate December 2025 (true before the shift) | 100.022 | 0.004 | -0 | -0 | PMS-25-11874. What both readouts should have held. |
| After the shift (R0 comes from the ice points instead) | see below | 0.004 | -0 | -0 | A, B and C from PMS-26-12093 as left. They also reproduce the as-found run to 0.005 °C (Checks, part 4). |
| Found in RO-36, all year | 100.022 | 0.004 | -0 | -0 | Worked back from the stored ohms and displayed temperatures. B was keyed with two digits swapped: 5.5827, not 5.8527. |
| Found in RO-31 from 24 August 2026 | 100.065 | 0.004 | -0 | -0 | R0 re-zeroed to that morning's ice point (ice-point log). Same working back. |
| Shift | Value |   |   |   | Basis |
| Shift date and time used | 2026-05-14 12:00 |   |   |   | Ice point good on 11 May, high on 18 May. Probe went from a −80 °C freezer to a block at 250 °C on 14 May (sign-out sheet). Change this cell to test any other date, for example 2026-04-14 06:00 for the cart tip. |
| Day zero of the trend line | 2026-05-14 |   |   |   | Start of the straight line through the ice points after the shift. |
| R0 on day zero (ohm) | 100.059 |   |   |   | Fitted to all 30 ice points from 18 May to 23 November, both readouts. |
| R0 rise per day (ohm) | 0.0001 |   |   |   | The probe kept creeping up after the shift. |
| Scatter about the line (°C) | 0.0049 |   |   |   | One standard deviation. Small against the ±0.05 allowed for the probe. |
| Mean R0 before the shift, against certificate (°C) | 0.0017 |   |   |   | No correction to R0 is needed before the shift. |
| Limits (SOP sections 2 to 4) | Value |   |   |   | Basis |
| Process uncertainty, bench | 0.06 |   |   |   | SOP section 4, k=2. |
| Process uncertainty, field | 0.12 |   |   |   | SOP section 4, k=2. |
| Ratio at which the limit equals the tolerance | 4 |   |   |   | SOP section 4. Below this, limit = tolerance − uncertainty. |
| Most the reference may spread at a point | 0.05 |   |   |   | SOP section 3. More than this and the point is not valid. |
| Reference error that still counts as "stands" | 0.05 |   |   |   | The SOP uncertainty assumes the probe is inside its own ±0.05. Up to that, the original numbers are left alone. Above it, pass or fail may stand but the values are amended. |
| Ice-point limit under rev 6 | 0.15 |   |   |   | SOP section 5 and revision history. |
| Ice-point limit before rev 6 | 0.05 |   |   |   | SOP revision history. |

**Sheet: Ice points**

| RP-204 at the ice point, with RP-198 checked the same morning |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every check was logged OK under the ±0.15 limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RP-204 certificate R0 |   | 100.022 |   | RP-198 certificate R0 |   | 100.01 |   |   |   |   |   |   |   |
| Date | Readout | RP-204 (ohm) | RP-204 displayed | Logged result | RP-204 change from certificate (°C) | RP-198 same morning (ohm) | RP-198 change from certificate (°C) | Used as | Line fitted after the shift (ohm) | Off the line (°C) | Over the old ±0.05 limit? | Log note |   |
| 2025-12-08 | RO-31 | 100.024 | 0.007 | OK | 0.0073 | 100.012 | 0.0038 | Before |   |   | No |   |   |
| 2025-12-15 | RO-31 | 100.019 | -0.005 | OK | -0.005 | 100.007 | -0.0083 | Before |   |   | No |   |   |
| 2025-12-22 | RO-31 | 100.019 | -0.006 | OK | -0.0063 | 100.008 | -0.005 | Before |   |   | No |   |   |
| 2026-01-05 | RO-31 | 100.024 | 0.007 | OK | 0.007 | 100.01 | -0.0008 | Before |   |   | No |   |   |
| 2026-01-05 | RO-36 | 100.021 | -0.001 | OK | -0.001 |   |   | Before |   |   | No | quarterly portable check |   |
| 2026-01-12 | RO-31 | 100.021 | -0.001 | OK | -0.0008 | 100.01 | -0.0018 | Before |   |   | No |   |   |
| 2026-01-20 | RO-31 | 100.024 | 0.006 | OK | 0.0055 | 100.013 | 0.006 | Before |   |   | No |   |   |
| 2026-01-26 | RO-31 | 100.02 | -0.004 | OK | -0.0038 | 100.008 | -0.005 | Before |   |   | No |   |   |
| 2026-02-02 | RO-31 | 100.021 | -0.002 | OK | -0.0018 | 100.011 | 0.0023 | Before |   |   | No |   |   |
| 2026-02-09 | RO-31 | 100.021 | -0.001 | OK | -0.001 | 100.009 | -0.0038 | Before |   |   | No |   |   |
| 2026-02-17 | RO-31 | 100.022 | 0.002 | OK | 0.0018 | 100.007 | -0.0075 | Before |   |   | No |   |   |
| 2026-02-23 | RO-31 | 100.026 | 0.012 | OK | 0.012 | 100.01 | -0.0008 | Before |   |   | No |   |   |
| 2026-03-02 | RO-31 | 100.025 | 0.009 | OK | 0.009 | 100.01 | -0.0005 | Before |   |   | No |   |   |
| 2026-03-09 | RO-31 | 100.02 | -0.003 | OK | -0.0025 | 100.01 | -0.0003 | Before |   |   | No |   |   |
| 2026-03-16 | RO-31 | 100.022 | 0.002 | OK | 0.0015 | 100.01 | -0.0013 | Before |   |   | No |   |   |
| 2026-03-23 | RO-31 | 100.021 | -0.001 | OK | -0.0005 | 100.012 | 0.0038 | Before |   |   | No |   |   |
| 2026-03-30 | RO-31 | 100.025 | 0.009 | OK | 0.0093 | 100.011 | 0.0028 | Before |   |   | No |   |   |
| 2026-04-06 | RO-31 | 100.02 | -0.003 | OK | -0.0025 | 100.012 | 0.0043 | Before |   |   | No |   |   |
| 2026-04-06 | RO-36 | 100.021 | -0.001 | OK | -0.0008 |   |   | Before |   |   | No | quarterly portable check |   |
| 2026-04-13 | RO-31 | 100.024 | 0.005 | OK | 0.0053 | 100.013 | 0.006 | Before |   |   | No |   | What this shows |
| 2026-04-20 | RO-31 | 100.05 | 0.072 | OK | 0.072 | 100.04 | 0.0739 | Poor ice, not used |   |   | Yes | ice machine down, thin bath | 20 and 27 April, after the cart tip on 14 April: both probes read high together. |
| 2026-04-27 | RO-31 | 100.047 | 0.065 | OK | 0.0652 | 100.035 | 0.0633 | Poor ice, not used |   |   | Yes | still bagged ice, not much of it | One thin ice bath explains both. RP-198 was not on the cart. |
| 2026-05-04 | RO-31 | 100.021 | -0.002 | OK | -0.0015 | 100.011 | 0.003 | Before |   |   | No | ice machine back | 4 and 11 May: RP-204 was back on its certificate value. |
| 2026-05-11 | RO-31 | 100.024 | 0.006 | OK | 0.006 | 100.014 | 0.0085 | Before |   |   | No |   | 18 May: RP-204 alone was high by about 0.1 °C, and it never came back. |
| 2026-05-18 | RO-31 | 100.06 | 0.096 | OK | 0.0964 | 100.009 | -0.0028 | After | 100.059 | 0.0011 | Yes |   | 24 August: RO-31 was re-zeroed, so its display looked right. The ohms did not change. |
| 2026-05-26 | RO-31 | 100.059 | 0.094 | OK | 0.0944 | 100.01 | -0.0003 | After | 100.06 | -0.0024 | Yes |   |   |
| 2026-06-01 | RO-31 | 100.062 | 0.102 | OK | 0.1024 | 100.011 | 0.002 | After | 100.061 | 0.0046 | Yes |   |   |
| 2026-06-08 | RO-31 | 100.063 | 0.103 | OK | 0.1034 | 100.012 | 0.004 | After | 100.061 | 0.0043 | Yes |   |   |
| 2026-06-15 | RO-31 | 100.063 | 0.105 | OK | 0.1046 | 100.01 | 0.0008 | After | 100.061 | 0.0043 | Yes |   |   |
| 2026-06-22 | RO-31 | 100.06 | 0.096 | OK | 0.0961 | 100.009 | -0.0023 | After | 100.062 | -0.0056 | Yes |   |   |
| 2026-06-29 | RO-31 | 100.065 | 0.109 | OK | 0.1092 | 100.012 | 0.0045 | After | 100.062 | 0.0062 | Yes |   |   |
| 2026-07-06 | RO-31 | 100.06 | 0.097 | OK | 0.0974 | 100.01 | 0.0008 | After | 100.063 | -0.0069 | Yes |   |   |
| 2026-07-06 | RO-36 | 100.062 | 0.101 | OK | 0.1014 |   |   | After | 100.063 | -0.0028 | Yes | quarterly portable check |   |
| 2026-07-13 | RO-31 | 100.062 | 0.101 | OK | 0.1014 | 100.008 | -0.005 | After | 100.064 | -0.0041 | Yes |   |   |
| 2026-07-20 | RO-31 | 100.061 | 0.099 | OK | 0.0986 | 100.006 | -0.0108 | After | 100.064 | -0.0082 | Yes |   |   |
| 2026-07-27 | RO-31 | 100.068 | 0.116 | OK | 0.1164 | 100.011 | 0.0023 | After | 100.065 | 0.0084 | Yes |   |   |
| 2026-08-03 | RO-31 | 100.064 | 0.106 | OK | 0.1064 | 100.007 | -0.0078 | After | 100.065 | -0.003 | Yes |   |   |
| 2026-08-10 | RO-31 | 100.069 | 0.119 | OK | 0.1194 | 100.014 | 0.0106 | After | 100.066 | 0.0088 | Yes |   |   |
| 2026-08-17 | RO-31 | 100.065 | 0.11 | OK | 0.1099 | 100.009 | -0.0035 | After | 100.066 | -0.002 | Yes |   |   |
| 2026-08-24 | RO-31 | 100.065 | 0.11 | OK | 0.1102 | 100.012 | 0.0053 | After | 100.067 | -0.0031 | Yes | re-zeroed ch1 RP-204 after check |   |
| 2026-08-31 | RO-31 | 100.066 | 0.002 | OK | 0.1119 | 100.01 | -0.0003 | After | 100.067 | -0.0026 | Yes |   |   |
| 2026-09-08 | RO-31 | 100.067 | 0.005 | OK | 0.1149 | 100.011 | 0.003 | After | 100.068 | -0.001 | Yes |   |   |
| 2026-09-14 | RO-31 | 100.069 | 0.01 | OK | 0.12 | 100.011 | 0.0018 | After | 100.068 | 0.0029 | Yes |   |   |
| 2026-09-21 | RO-31 | 100.069 | 0.009 | OK | 0.1189 | 100.011 | 0.0015 | After | 100.069 | 0.0006 | Yes |   |   |
| 2026-09-28 | RO-31 | 100.07 | 0.011 | OK | 0.1207 | 100.013 | 0.0063 | After | 100.069 | 0.0011 | Yes |   |   |
| 2026-10-05 | RO-31 | 100.07 | 0.012 | OK | 0.1222 | 100.012 | 0.0035 | After | 100.07 | 0.0013 | Yes |   |   |
| 2026-10-05 | RO-36 | 100.066 | 0.111 | OK | 0.1112 |   |   | After | 100.07 | -0.0098 | Yes | quarterly portable check |   |
| 2026-10-13 | RO-31 | 100.07 | 0.012 | OK | 0.1222 | 100.011 | 0.0025 | After | 100.07 | -0.0002 | Yes |   |   |
| 2026-10-19 | RO-31 | 100.07 | 0.011 | OK | 0.1212 | 100.007 | -0.007 | After | 100.071 | -0.0023 | Yes |   |   |
| 2026-10-26 | RO-31 | 100.074 | 0.021 | OK | 0.131 | 100.011 | 0.0013 | After | 100.071 | 0.0062 | Yes |   |   |
| 2026-11-02 | RO-31 | 100.074 | 0.022 | OK | 0.132 | 100.011 | 0.0013 | After | 100.072 | 0.0059 | Yes |   |   |
| 2026-11-09 | RO-31 | 100.071 | 0.013 | OK | 0.1235 | 100.01 | 0 | After | 100.072 | -0.0039 | Yes |   |   |
| 2026-11-16 | RO-31 | 100.075 | 0.024 | OK | 0.1338 | 100.01 | 0.0008 | After | 100.073 | 0.0051 | Yes |   |   |
| 2026-11-23 | RO-31 | 100.072 | 0.017 | OK | 0.127 | 100.009 | -0.002 | After | 100.073 | -0.0029 | Yes | last check before shipping to Patapsco |   |

(1 chart on this sheet)

**Sheet: Causes**

| The two faults and what each one does to the reference |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Positive = kit A displayed higher than the true temperature. |   |   |   |   |   |   |   |   |
| Temperature | Ohms, 2025 certificate | Slope (ohm per °C) | RO-36 keying error | Probe shift on 18 May 2026 | Probe shift on 19 Nov 2026 | RO-36 total, 18 May | RO-36 total, 19 Nov | RO-31 after re-zero, 19 Nov |
| -80 | 67.7292 | 0.4095 | -0.0422 | 0.0657 | 0.0881 | 0.0235 | 0.0459 | 0.0155 |
| -40 | 83.9843 | 0.4035 | -0.0107 | 0.0805 | 0.1086 | 0.0698 | 0.0979 | 0.0173 |
| -30 | 88.0124 | 0.4022 | -0.006 | 0.0842 | 0.1138 | 0.0781 | 0.1077 | 0.0177 |
| 0 | 100.022 | 0.3985 | 0 | 0.0952 | 0.1292 | 0.0952 | 0.1292 | 0.019 |
| 5 | 102.013 | 0.3979 | -0.0002 | 0.0971 | 0.1318 | 0.0969 | 0.1316 | 0.0192 |
| 25 | 109.947 | 0.3956 | -0.0043 | 0.1045 | 0.1421 | 0.1002 | 0.1378 | 0.0201 |
| 37 | 114.686 | 0.3942 | -0.0094 | 0.109 | 0.1483 | 0.0996 | 0.139 | 0.0206 |
| 56 | 122.154 | 0.3919 | -0.0216 | 0.1161 | 0.1583 | 0.0945 | 0.1367 | 0.0215 |
| 100 | 139.286 | 0.3868 | -0.0698 | 0.1328 | 0.1815 | 0.0629 | 0.1116 | 0.0234 |
| 121.1 | 147.421 | 0.3843 | -0.1031 | 0.1408 | 0.1927 | 0.0378 | 0.0896 | 0.0243 |
| 134 | 152.369 | 0.3828 | -0.1267 | 0.1458 | 0.1996 | 0.0191 | 0.0729 | 0.0249 |
| 170 | 166.074 | 0.3786 | -0.2061 | 0.1597 | 0.219 | -0.0464 | 0.0129 | 0.0265 |
| 250 | 195.987 | 0.3692 | -0.4571 | 0.1912 | 0.263 | -0.2659 | -0.1941 | 0.0301 |
| Fault 1. RO-36, the field readout, from the first job on 10 December 2025. B was keyed as −5.5827E-07 instead of −5.8527E-07. It makes no difference at 0 °C, so no ice-point check can see it. It grows with temperature. |   |   |   |   |   |   |   |   |
| Fault 2. RP-204 itself, from 14 May 2026. A jump of about 0.1 °C at 0 °C, larger when hot, then a slow rise to about 0.13 °C by November. Both readouts were affected. |   |   |   |   |   |   |   |   |
| Re-zero. RO-31, the bench readout, on 24 August 2026. It removed most of fault 2 on the bench and hid it from the display. RO-36 was not re-zeroed. |   |   |   |   |   |   |   |   |
| Likely cause of fault 2: the trip from a −80 °C freezer to a block at 250 °C, the probe's maximum, on 14 May. The date fits. The cause is not proven. |   |   |   |   |   |   |   |   |
| Patapsco annealed the probe at 250 °C. R0 fell from 100.0733 to 100.0561, about a third of the way back, then rose again to 100.0598 during the calibration. The element is not stable. |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks on the calculation and on the source records |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each check is live unless it says otherwise. |   |   |   |   |   |   |
| 1. Totals |   |   |   |   |   |   |
|   | Count |   |   |   |   |   |
| Calibrations done with RP-204 | 101 |   |   |   |   |   |
| Stands | 47 |   |   |   |   |   |
| Pass or fail stands, values change | 31 |   |   |   |   |   |
| PASS becomes FAIL | 17 |   |   |   |   |   |
| FAIL becomes PASS | 5 |   |   |   |   |   |
| A point is not valid | 1 |   |   |   |   |   |
| Jobs that left the unit outside the limit (13 units still are, LP-110 and LP-116 were adjusted later) | 15 |   |   |   |   |   |
| Outcome text was written for the result shown (jobs that differ) | 0 | OK |   |   |   |   |
| Lines above add up | OK |   |   |   |   |   |
| 2. The readings match the register |   |   |   |   |   |   |
|   | Value | Should be | Result |   |   |   |
| Fewest and most readings at any point | 10 to 10 | 10 to 10 | OK |   |   |   |
| Readings used, against readings exported | 0 | 0 | OK |   |   |   |
| Largest gap between register error and worst recorded error, as found | 0.0005 | under 0.006 | OK |   |   | Rounding only. |
| Largest gap, as left | 0.0005 | under 0.006 | OK |   |   |   |
| Points with too much reference spread | 1 | 0 | LOOK |   |   | LY-02 at −40 °C, 23 September. Originally accepted as valid. |
| Closest any corrected worst point comes to its limit | 0.0382 | over 0.02 | OK |   |   | The ice-point scatter is about 0.005 °C, so no result turns on it. |
| 3. The coefficients found in the readouts explain the displays |   |   |   |   |   |   |
| Largest gap between stored display and calculated temperature (°C) | Value | Should be | Result |   |   |   |
| Using certificate coefficients for every reading | 0.4562 | 0.000 | LOOK |   |   | This is how the keying error shows: the display does not follow from the ohms. |
| Using the coefficients found | 0.0003 | 0.000 | OK |   |   |   |
| 4. Patapsco's 2026 as-found run |   |   |   |   |   |   |
| Actual temperature | Measured (ohm) | Certificate error | This method | Difference |   |   |
| -79.995 | 67.7685 | 0.09 | 0.0879 | -0.0021 |   |   |
| -40.022 | 84.0195 | 0.109 | 0.1084 | -0.0006 |   |   |
| 0 | 100.073 | 0.129 | 0.129 | -0 |   |   |
| 37.019 | 114.752 | 0.149 | 0.1481 | -0.0009 |   |   |
| 100.015 | 139.362 | 0.181 | 0.1812 | 0.0002 |   |   |
| 121.018 | 147.465 | 0.195 | 0.1923 | -0.0027 |   |   |
| 200.017 | 177.473 | 0.233 | 0.235 | 0.002 |   |   |
| 249.993 | 196.081 | 0.26 | 0.2626 | 0.0026 |   |   |
| Ice-point line on 23 November, against R0 as received 100.0733 (°C) | -0.0001 | under 0.01 | OK |   |   |   |
| 5. Units also checked on kit B |   |   |   |   |   |   |
| Unit and point | Kit A as recorded | Kit A corrected | Kit B | Corrected − kit B | Result | What it tells us |
| LP-110 at 121.1, June and 12 November | 0.1403 | 0.2892 | 0.29 | -0.0008 | OK | The register asks "drifting?". It was not. Kit A was wrong. |
| AC-08 at 121.1, June and 18 November | 0.0395 | 0.0839 | 0.09 | -0.0061 | OK | The door gasket change made no difference. |
| CR-07 at 5, July and 3 December | 0.0198 | 0.1265 | 0.13 | -0.0035 | OK | The fan swap made no difference. |
| DH-05 at 250, February and 19 August | -0.0598 | -0.5147 | -0.5 | -0.0147 | OK | Shows the RO-36 keying error was there in February, before the probe shifted. The heater bank is not to blame. |
| LP-116 at 121.1, June and 6 October (both kit A, before and after the re-zero) | 0.1504 | 0.3013 | 0.3223 | -0.021 | OK | The register says "drifted +0.3 since June". It had hardly moved. The fourth column here is October on kit A, corrected. |
| 6. Bench baths as a second witness to the shift date |   |   |   |   |   |   |
| The baths are set by their own controllers. If RP-204 is good, its temperature from the 2025 certificate sits close to the bath setting. If it has shifted, every bath looks hot. Bench jobs only, mean of the points. |   |   |   |   |   |   |
| Bench job | Date | Above setting (°C) |   |   |   | Reading |
| LP-101  TC-25-0313 | 2025-12-16 | -0.0188 |   |   |   |   |
| DL-201  TC-25-0314 | 2025-12-17 | 0.0132 |   |   |   |   |
| LP-102  TC-26-0004 | 2026-01-13 | 0.0335 |   |   |   |   |
| TH-301  TC-26-0007 | 2026-01-20 | -0.0073 |   |   |   |   |
| DL-202  TC-26-0008 | 2026-01-21 | -0.0102 |   |   |   |   |
| LP-104  TC-26-0012 | 2026-02-03 | 0.01 |   |   |   |   |
| DL-203  TC-26-0015 | 2026-02-10 | 0.0572 |   |   |   |   |
| TH-303  TC-26-0019 | 2026-02-17 | 0.0195 |   |   |   |   |
| DL-204  TC-26-0025 | 2026-03-03 | 0.0043 |   |   |   |   |
| LP-103  TC-26-0028 | 2026-03-10 | 0.0065 |   |   |   |   |
| TH-305  TC-26-0031 | 2026-03-17 | 0.0015 |   |   |   |   |
| LP-106  TC-26-0034 | 2026-03-24 | 0.0197 |   |   |   |   |
| DL-205  TC-26-0038 | 2026-03-31 | -0.0143 |   |   |   |   |
| LP-105  TC-26-0046 | 2026-04-22 | -0.0033 |   |   |   | First bench job after the cart tip on 14 April. No change. |

… (57 more rows in the original file)

**Sheet: Readings**

| Readings from both readouts, as exported 2026-12-09 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied unchanged from RO-31\_readings\_export.csv and RO-36\_readings\_export.csv. |   |   |   |   |   |   |   |   |
| Readout | Job | Phase | Nominal | No. | Time | Reference (ohm) | Reference displayed | Unit reading |
| RO-31 | TC-25-0313 | AF | 100 | 1 | 2025-12-16 09:01 | 139.281 | 99.987 | 100.03 |
| RO-31 | TC-25-0313 | AF | 100 | 2 | 2025-12-16 09:01 | 139.281 | 99.988 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 3 | 2025-12-16 09:02 | 139.28 | 99.984 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 4 | 2025-12-16 09:02 | 139.28 | 99.986 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 5 | 2025-12-16 09:03 | 139.282 | 99.989 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 6 | 2025-12-16 09:03 | 139.282 | 99.991 | 100.01 |
| RO-31 | TC-25-0313 | AF | 100 | 7 | 2025-12-16 09:04 | 139.278 | 99.98 | 100.01 |
| RO-31 | TC-25-0313 | AF | 100 | 8 | 2025-12-16 09:04 | 139.281 | 99.987 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 9 | 2025-12-16 09:05 | 139.283 | 99.992 | 100.02 |
| RO-31 | TC-25-0313 | AF | 100 | 10 | 2025-12-16 09:05 | 139.284 | 99.995 | 100.03 |
| RO-31 | TC-25-0313 | AF | 121.1 | 1 | 2025-12-16 09:47 | 147.421 | 121.1 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 2 | 2025-12-16 09:47 | 147.421 | 121.1 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 3 | 2025-12-16 09:48 | 147.421 | 121.101 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 4 | 2025-12-16 09:48 | 147.421 | 121.099 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 5 | 2025-12-16 09:49 | 147.421 | 121.1 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 6 | 2025-12-16 09:49 | 147.42 | 121.096 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 7 | 2025-12-16 09:50 | 147.421 | 121.099 | 121.13 |
| RO-31 | TC-25-0313 | AF | 121.1 | 8 | 2025-12-16 09:50 | 147.422 | 121.102 | 121.14 |
| RO-31 | TC-25-0313 | AF | 121.1 | 9 | 2025-12-16 09:51 | 147.422 | 121.102 | 121.15 |
| RO-31 | TC-25-0313 | AF | 121.1 | 10 | 2025-12-16 09:51 | 147.42 | 121.098 | 121.14 |
| RO-31 | TC-25-0313 | AF | 134 | 1 | 2025-12-16 10:36 | 152.351 | 133.954 | 134.01 |
| RO-31 | TC-25-0313 | AF | 134 | 2 | 2025-12-16 10:36 | 152.352 | 133.957 | 133.99 |
| RO-31 | TC-25-0313 | AF | 134 | 3 | 2025-12-16 10:37 | 152.352 | 133.955 | 134 |
| RO-31 | TC-25-0313 | AF | 134 | 4 | 2025-12-16 10:37 | 152.353 | 133.959 | 134 |
| RO-31 | TC-25-0313 | AF | 134 | 5 | 2025-12-16 10:38 | 152.352 | 133.957 | 133.99 |
| RO-31 | TC-25-0313 | AF | 134 | 6 | 2025-12-16 10:38 | 152.352 | 133.956 | 133.99 |
| RO-31 | TC-25-0313 | AF | 134 | 7 | 2025-12-16 10:39 | 152.351 | 133.952 | 133.99 |
| RO-31 | TC-25-0313 | AF | 134 | 8 | 2025-12-16 10:39 | 152.352 | 133.956 | 133.99 |
| RO-31 | TC-25-0313 | AF | 134 | 9 | 2025-12-16 10:40 | 152.352 | 133.956 | 133.98 |
| RO-31 | TC-25-0313 | AF | 134 | 10 | 2025-12-16 10:40 | 152.354 | 133.961 | 133.99 |
| RO-31 | TC-25-0314 | AF | 2 | 1 | 2025-12-17 09:05 | 100.823 | 2.012 | 2.08 |
| RO-31 | TC-25-0314 | AF | 2 | 2 | 2025-12-17 09:05 | 100.82 | 2.004 | 2.07 |
| RO-31 | TC-25-0314 | AF | 2 | 3 | 2025-12-17 09:06 | 100.825 | 2.016 | 2.09 |
| RO-31 | TC-25-0314 | AF | 2 | 4 | 2025-12-17 09:06 | 100.825 | 2.016 | 2.09 |
| RO-31 | TC-25-0314 | AF | 2 | 5 | 2025-12-17 09:07 | 100.826 | 2.019 | 2.1 |
| RO-31 | TC-25-0314 | AF | 2 | 6 | 2025-12-17 09:07 | 100.822 | 2.01 | 2.08 |
| RO-31 | TC-25-0314 | AF | 2 | 7 | 2025-12-17 09:08 | 100.823 | 2.012 | 2.09 |
| RO-31 | TC-25-0314 | AF | 2 | 8 | 2025-12-17 09:08 | 100.825 | 2.016 | 2.1 |
| RO-31 | TC-25-0314 | AF | 2 | 9 | 2025-12-17 09:09 | 100.825 | 2.016 | 2.09 |
| RO-31 | TC-25-0314 | AF | 2 | 10 | 2025-12-17 09:09 | 100.825 | 2.016 | 2.08 |
| RO-31 | TC-25-0314 | AF | 5 | 1 | 2025-12-17 09:48 | 102.012 | 5 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 2 | 2025-12-17 09:48 | 102.013 | 5.002 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 3 | 2025-12-17 09:49 | 102.014 | 5.003 | 5.09 |
| RO-31 | TC-25-0314 | AF | 5 | 4 | 2025-12-17 09:49 | 102.012 | 4.999 | 5.07 |
| RO-31 | TC-25-0314 | AF | 5 | 5 | 2025-12-17 09:50 | 102.01 | 4.994 | 5.07 |
| RO-31 | TC-25-0314 | AF | 5 | 6 | 2025-12-17 09:50 | 102.012 | 4.999 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 7 | 2025-12-17 09:51 | 102.012 | 4.999 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 8 | 2025-12-17 09:51 | 102.012 | 5 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 9 | 2025-12-17 09:52 | 102.012 | 4.998 | 5.08 |
| RO-31 | TC-25-0314 | AF | 5 | 10 | 2025-12-17 09:52 | 102.008 | 4.989 | 5.07 |
| RO-31 | TC-25-0314 | AF | 8 | 1 | 2025-12-17 10:31 | 103.217 | 8.029 | 8.08 |
| RO-31 | TC-25-0314 | AF | 8 | 2 | 2025-12-17 10:31 | 103.218 | 8.031 | 8.1 |
| RO-31 | TC-25-0314 | AF | 8 | 3 | 2025-12-17 10:32 | 103.215 | 8.024 | 8.08 |
| RO-31 | TC-25-0314 | AF | 8 | 4 | 2025-12-17 10:32 | 103.215 | 8.023 | 8.09 |
| RO-31 | TC-25-0314 | AF | 8 | 5 | 2025-12-17 10:33 | 103.217 | 8.028 | 8.1 |
| RO-31 | TC-25-0314 | AF | 8 | 6 | 2025-12-17 10:33 | 103.217 | 8.029 | 8.09 |
| RO-31 | TC-25-0314 | AF | 8 | 7 | 2025-12-17 10:34 | 103.216 | 8.026 | 8.09 |

… (2,523 more rows in the original file)

## RP-204\_memo\_to\_QA.docx

[Open the file](output/RP-204_memo_to_QA.docx) · Word document, 40 KB

**To:** Nancy Wang, Quality Assurance  
**From:** Kimberly Wells, Metrology  
**Cc:** Ann Soto, Walter Morris  
**Date:** December 12, 2026  
**Subject:** RP-204: 15 units for you to review, and which way each one is off

It is not all of them. We used RP-204 for 101 calibrations of 99 units between December 10, 2025 and November 19, 2026. **Fifteen units were outside their limits and have use you need to review. Twelve ran colder than they showed. Three ran hotter.** They are listed below with dates.

For 81 units there is nothing new to review: they left calibration within limits. The other three are LP-121 (a spare, never issued), TH-309 (training only) and LY-02 (see below). Walter Morris is reviewing the calculation behind this memo.

#### What went wrong, and when

1.  **December 10, 2025: a typing error.** When the probe's new certificate was entered in the field readout, two digits were swapped. Field work then read low when hot: by 0.1 °C at 121 °C and by almost 0.5 °C at 250 °C. Nothing changed at 5 °C. Three units passed that should have failed: AC-04, DH-03 and DH-06.

2.  **May 14, 2026: the probe itself shifted.** It began to read high, by about 0.1 °C at first and more as the year went on. That day it went from a −80 °C freezer to a 250 °C block, which is the likely cause but is not proven. Fourteen more units passed that should have failed.

3.  **Our weekly check saw the shift and let it through.** It showed from May 18, but we had widened the limit from 0.05 to 0.15 °C in 2024. On August 24 the bench readout was reset to match the probe, which hid the shift there.

The cart tip on April 14 was not the cause. The next two checks read high, but so did our other probe, which was not on the cart. The ice was poor. On May 4 and May 11 RP-204 was back where it should be.

#### What to review

| **Unit**              | **Used for**                                   | **Off by (°C)** | **Dates to review**          | **What to check**                                                                                                                        |
|-----------------------|------------------------------------------------|-----------------|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **COLDER than shown** |                                                |                 |                              |                                                                                                                                          |
| **CR-02**             | Cold room: LV-12 filled vials, finished goods  | 0.55            | Sep 10, 2025 to now          | Shown below 2.6 °C was really below 2. Check against the LV-12 freezing limit.                                                           |
| **DL-214**            | Shippers: LV-12 vials to trial sites           | 0.34            | Jun 27, 2025 to now          | Shown below 2.4 °C was really below 2. Same freezing check.                                                                              |
| **DL-206**            | Shippers: LV-12 vials to trial sites           | 0.34            | Jul 18, 2025 to Oct 2, 2026  | As DL-214                                                                                                                                |
| **DL-209**            | Receiving: LV-12 bulk                          | 0.35            | Aug 1, 2025 to Jul 29, 2026  | As DL-214                                                                                                                                |
| **LP-118**            | AC-01 load probe: media fill vessels           | 0.33            | Aug 21, 2025 to now          | Cycles released on this probe. Recalculate the kill with the error taken off. At 121 °C, 0.3 °C colder is about 7% less kill per minute. |
| **LP-112**            | AC-03 load probe: filter housings              | 0.31            | Jul 14, 2025 to now          | As LP-118                                                                                                                                |
| **LP-110**            | AC-03 load probe: filter housings              | 0.29            | Jun 20, 2025 to Nov 12, 2026 | As LP-118                                                                                                                                |
| **LP-107**            | AC-07 load probe: filling parts, stopper bowls | 0.30            | Jun 12, 2025 to now          | As LP-118                                                                                                                                |
| **LP-116**            | AC-07 load probe: filling parts                | 0.30            | Jul 3, 2025 to Oct 6, 2026   | As LP-118                                                                                                                                |
| **TH-304**            | 37 °C baths, lot-release potency assay         | 0.18            | Jun 18, 2025 to now          | Baths set to 37.0 were about 36.8. Check the assay limits.                                                                               |
| **TH-302**            | 56 °C bath, clinical serum                     | 0.23            | Jun 26, 2025 to Jun 30, 2026 | Serum at 56.0 was about 55.8. Check the method minimum.                                                                                  |
| **IN-05**             | Incubator: GMP and master cell bank            | 0.26            | Oct 10, 2025 to now          | 37.0 shown was about 36.7. Check the culture limits.                                                                                     |
| **HOTTER than shown** |                                                |                 |                              |                                                                                                                                          |
| **AC-04**             | Autoclave: equipment, change parts             | 0.54            | Apr 1, 2025 to now           | Sterilizing was not short. Check only loads with an upper limit.                                                                         |
| **DH-03**             | Oven: glassware, stainless parts               | 1.1             | Feb 14, 2025 to now          | Depyrogenation was not short. Check only loads with an upper limit.                                                                      |
| **DH-06**             | Oven: vials, development lots                  | 1.1             | Mar 28, 2025 to now          | As DH-03                                                                                                                                 |

Each period starts at the unit's last good calibration, because we cannot tell when in between it went out. "To now" runs until the unit leaves use or is recalibrated.

**LY-02:** one test point, −40 °C, was not steady enough to count on September 23. Nothing suggests a fault. Its last good check at −40 °C was October 2, 2025. No campaign is booked until February, and we will repeat it before then.

**Certificates and deviations:** we will amend 54 certificates and keep the originals. We will raise 15 new deviations, for 13 of the units above plus LP-121 and TH-309. DEV-26-051 (LP-116) and DEV-26-052 (LP-110) need to reach back to the dates above. Five failures this year were not failures, so please reassess DEV-26-020 (DH-01), 039 (TH-307), 042 (LP-109), 043 (CR-05) and 050 (IN-02). Error sizes change in DEV-26-029 (AC-02) and 035 (DH-04).

#### What happens to the units, and what we need from you

RP-204 stays on hold, so repeat work uses our second probe and readout, kit B. **Before December 23, in this order:** CR-02, LP-118, LP-112, LP-107, DL-214, TH-304, IN-05, AC-04. The three load probes, DL-214 and TH-304 should come out of use now. Others in good calibration can cover for them.

**January, in this order:**

- LY-02: idle. Tagged "do not use" until its repeat, before the February campaign.

- DH-03 and DH-06: they can wait because they run hotter than shown. Until then they carry a tag with the error, if you agree (below).

- LP-121 stays in the crib on hold. TH-309 is tagged "demonstration only, not for measurement".

- DL-206 was withdrawn on October 2 and stays withdrawn. We calibrate it only if Supply Chain wants it back.

**Please decide now:**

- Whether LV-12 stays in CR-02 until it is recalibrated. If it does, take 0.55 °C off every displayed value and raise the low alarm to 2.6 °C. For IN-05, take off 0.26 °C.

- Whether AC-04, DH-03 and DH-06 may stay in use with a tag stating the error. We recommend yes, because they run hotter than shown. If not, DH-02, DH-05 or DH-07 can take the glassware, and DH-01 or DH-04 the vials. AC-04 has no listed substitute.

#### Before RP-204 goes back in use

- **It has to prove it is stable.** Patapsco's heat treatment undid only a third of the shift, and the probe moved again during the calibration. We will heat it to 250 °C and cool it five times. If its ice-point reading moves more than 0.01 °C in total, we retire and replace it.

- The new certificate values go into both readouts, a second person checks every digit, and RP-204 is compared with kit B when cold, at 121 °C and at 250 °C.

- Walter signs off this review.

#### What we change in how we check our standards

- **The weekly ice-point limit goes back to 0.05 °C**, measured against the certificate. It would have stopped RP-204 on May 18, before any of the 14 wrong passes. If both probes read high, we remake the ice. If one does, we stop.

- **No resetting a readout** to match a probe between certificates.

- **A second person checks every certificate entry**, and we test it at a hot point. An ice check cannot show an error like December's.

- **Extra checks:** the field readout weekly instead of quarterly, and the probe after any drop or any work at 200 °C or above.
