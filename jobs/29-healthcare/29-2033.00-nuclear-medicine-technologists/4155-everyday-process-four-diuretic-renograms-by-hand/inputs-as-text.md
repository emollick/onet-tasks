# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NM-14F\_Results\_Sheet.docx

[Open the file](inputs/NM-14F_Results_Sheet.docx) · Word document, 37 KB

[TABLE]

| **Patient**                     |     | **MRN**                |     | **Study no.**              |     |
|---------------------------------|-----|------------------------|-----|----------------------------|-----|
| **DOB / age / sex**             |     | **Study date**         |     | **Referring**              |     |
| **Indication**                  |     | **Creatinine (mg/dL)** |     | **Ht / Wt**                |     |
| **Administered activity (mCi)** |     | **Injection time**     |     | **Furosemide dose / time** |     |

| \[ROI capture\] |
|-----------------|

| \[Flow, 0–60 s\] | \[Renogram, 0–40 min\] |
|------------------|------------------------|

| **Result**                           | **Left** | **Right** | **Reference**                             |
|--------------------------------------|----------|-----------|-------------------------------------------|
| Relative function (%)                |          |           | 45–55                                     |
| Tmax (min)                           |          |           | ≤ 5                                       |
| 20 min/max                           |          |           | ≤ 0.35                                    |
| Diuretic T½ (min)                    |          |           | \< 10; 10–20 indeterminate; \> 20 delayed |
| Post-void kidney residual (% of max) |          |           | ≤ 10                                      |
| Post-void bladder residual (mL)      |          |           | \< 50                                     |

| **Previous study here** |     |
|-------------------------|-----|

| **Technologist comments** |     |
|---------------------------|-----|

| **Processed by / date** |     | **Reading physician** |     |
|-------------------------|-----|-----------------------|-----|

## NM-14\_Diuretic\_Renogram\_Procedure.docx

[Open the file](inputs/NM-14_Diuretic_Renogram_Procedure.docx) · Word document, 40 KB

#### Diuretic Renogram, Tc-99m MAG3 (Adult)

| Document   | NM-14 Rev 5                                                         |
|------------|---------------------------------------------------------------------|
| Approved   | J. Collins, MD, Nuclear Medicine; N. Payne, CNMT, Lead Technologist |
| Applies to | All adult renograms with furosemide (CPT 78708)                     |
| Forms      | NM-14F results sheet; renal log                                     |

#### 1. Purpose

To measure relative renal function and drainage in patients with suspected or treated upper tract obstruction.

#### 2. Patient preparation

Oral hydration 500 mL, 30 to 60 min before injection. Void immediately before imaging. Hold diuretics on the morning of the study. Patients with an indwelling catheter are imaged with the catheter open to drainage.

#### 3. Radiopharmaceutical and diuretic

**3.1** Tc-99m MAG3 5.0 mCi IV bolus, acceptable range ±10% of prescribed activity as administered. Assay the syringe before injection and again after it.

**3.2** Furosemide 40 mg IV over 1 to 2 min at 20 min after injection (F+20). 80 mg if creatinine is above 1.8 mg/dL. Record the actual time given.

#### 4. Acquisition

Supine, detector posterior, kidneys and bladder in the field of view. LEHR collimator, 140 keV, 20% window, 128 × 128. Start the camera with the injection.

| **Phase** | **Frames** | **Duration** | **Covers** |
|-----------|------------|--------------|------------|
| 1 Flow    | 30         | 2 s          | 0–1 min    |
| 2         | 16         | 15 s         | 1–5 min    |
| 3         | 70         | 30 s         | 5–40 min   |

After the dynamic, sit the patient upright, then acquire a 60 s posterior static before voiding and another after voiding. Measure the voided volume. Catheterized patients have a single 60 s static after 10 min upright.

#### 5. Regions of interest

Whole-kidney ROI (parenchyma and pelvis) on the 1–4 min sum image. Perirenal background ROI inferolateral to each kidney. Aorta ROI above the renal arteries. Bladder and a bladder background ROI on the statics.

#### 6. Processing

**6.1** Work in counts per second (cps). Frame duration changes between phases.

**6.2** Subtract background from each kidney, scaled for ROI area: net = kidney − background × (kidney area ÷ background area). Do the same for the kidneys and bladder on the statics. The aorta is plotted without background subtraction.

**6.3** Do not decay-correct the curves or the statics. Kidney depth correction is not applied.

**6.4** Relative function: integrate net kidney counts from 1:00 to 2:30 after injection. Each side as a percentage of the two-kidney total.

**6.5** Time to peak (Tmax): mid-time of the frame with the highest net count rate, searched from 1:00 onward, unsmoothed.

**6.6** 20 min/max ratio: mean net rate from 19:00 to 20:00 divided by the net rate at Tmax.

**6.7** Diuretic half-time (T½): least-squares exponential fit to the net curve over the 10 min starting 2 min after furosemide was given. If the curve has not begun to fall by then, start the 10 min window at the highest frame after furosemide and say so in the comments.

**6.8** T½ is not given for a kidney whose 20 min/max ratio is 0.35 or less; enter DBF (drained before furosemide). T½ is not given for a kidney with relative function below 15%; enter NR (not reliable, low function). T½ over 60 min is entered as \>60.

**6.9** Post-void kidney residual: net kidney rate on the post-void static as a percentage of the net rate at Tmax. For catheterized patients use the upright static.

**6.10** Post-void bladder residual (PVR, mL): voided volume × post-void net bladder counts ÷ (pre-void net − post-void net). Enter CATH for catheterized patients.

**6.11** Administered activity: syringe assay less residual, both decay-corrected to the time of injection. Tc-99m half-life 6.01 h.

#### 7. Results sheet and log

**7.1** One NM-14F per patient, one page. Paste in the ROI capture. Plot two curves: flow, 0–60 s, both kidneys and aorta; and renogram, 0–40 min, both kidneys net, with the furosemide time marked. Left kidney red, right kidney blue, aorta purple.

**7.2** Round relative function and kidney residual to whole percent, Tmax and T½ to 0.1 min, 20 min/max to two decimals, PVR to the nearest 5 mL and activity to 0.01 mCi.

**7.3** If the patient has an earlier study in the renal log, enter its date, study number, relative function and T½ on the sheet.

**7.4** Technologist comments cover facts about the study that the reader needs: timing, catheter, departures from this procedure. The impression is the physician’s.

**7.5** Complete the patient’s line in the renal log the same day the study is processed.

#### 8. Reference values

| **Measure**               | **Reference**    | **Comment**                                           |
|---------------------------|------------------|-------------------------------------------------------|
| Relative function         | 45–55% each side |                                                       |
| Tmax                      | 5 min or less    | Whole-kidney ROI; pelvic retention prolongs it        |
| 20 min/max                | 0.35 or less     |                                                       |
| Diuretic T½               | Under 10 min     | 10–20 min indeterminate; over 20 min delayed drainage |
| Post-void kidney residual | 10% or less      |                                                       |
| PVR                       | Under 50 mL      |                                                       |

#### 9. Revision history

| **Rev** | **Date** | **Change**                                                                 |
|---------|----------|----------------------------------------------------------------------------|
| 3       | Mar 2021 | Furosemide moved from F−15 to F+20                                         |
| 4       | Jan 2023 | Creatinine threshold for 80 mg added                                       |
| 5       | Sep 2024 | Fixed 10 min window for T½; DBF and NR codes; kidney residual added to log |

## R26-017\_WOODS\_MAG3\_ROI.csv

[Open the file](inputs/R26-017_WOODS_MAG3_ROI.csv) · CSV table, 5 KB

| ROI STATISTICS EXPORT | General ROI tool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Patient | WOODS^DARNELL |   |   |   |   |   |   |   |
| MRN | 4071836 |   |   |   |   |   |   |   |
| DOB | 1967-08-21 |   |   |   |   |   |   |   |
| Sex | M |   |   |   |   |   |   |   |
| Study no. | R26-017 |   |   |   |   |   |   |   |
| Study | RENAL MAG3 LASIX |   |   |   |   |   |   |   |
| Acq start | 2026-02-12 08:06:00 |   |   |   |   |   |   |   |
| View | POSTERIOR  128x128  4.1 mm/px |   |   |   |   |   |   |   |
| Energy window | 140 keV 20% |   |   |   |   |   |   |   |
| Decay correction | NONE |   |   |   |   |   |   |   |
| Values | TOTAL COUNTS IN ROI PER FRAME |   |   |   |   |   |   |   |
| ROI | LKID | RKID | LBKG | RBKG | AORTA |   |   |   |
| Area (px) | 503 | 455 | 88 | 85 | 48 |   |   |   |
| DYNAMIC |   |   |   |   |   |   |   |   |
| Frame | Phase | Start (s) | Duration (s) | LKID | RKID | LBKG | RBKG | AORTA |
| 1 | 1 | 0 | 2 | 0 | 1 | 0 | 0 | 0 |
| 2 | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| 3 | 1 | 4 | 2 | 1 | 3 | 0 | 0 | 1 |
| 4 | 1 | 6 | 2 | 4 | 5 | 4 | 0 | 0 |
| 5 | 1 | 8 | 2 | 340 | 321 | 64 | 51 | 292 |
| 6 | 1 | 10 | 2 | 654 | 649 | 104 | 107 | 819 |
| 7 | 1 | 12 | 2 | 972 | 1030 | 153 | 168 | 1074 |
| 8 | 1 | 14 | 2 | 1214 | 1364 | 218 | 189 | 972 |
| 9 | 1 | 16 | 2 | 1506 | 1647 | 249 | 184 | 694 |
| 10 | 1 | 18 | 2 | 1679 | 1764 | 263 | 233 | 534 |
| 11 | 1 | 20 | 2 | 1727 | 1808 | 255 | 232 | 372 |
| 12 | 1 | 22 | 2 | 1763 | 1984 | 251 | 245 | 315 |
| 13 | 1 | 24 | 2 | 1796 | 2010 | 252 | 258 | 261 |
| 14 | 1 | 26 | 2 | 1841 | 1935 | 304 | 271 | 259 |
| 15 | 1 | 28 | 2 | 1918 | 2004 | 275 | 305 | 254 |
| 16 | 1 | 30 | 2 | 1914 | 2084 | 289 | 268 | 241 |
| 17 | 1 | 32 | 2 | 1958 | 2097 | 276 | 286 | 233 |
| 18 | 1 | 34 | 2 | 1969 | 2203 | 290 | 283 | 250 |
| 19 | 1 | 36 | 2 | 2063 | 2188 | 287 | 288 | 265 |
| 20 | 1 | 38 | 2 | 2078 | 2216 | 281 | 301 | 241 |
| 21 | 1 | 40 | 2 | 1978 | 2207 | 281 | 264 | 247 |
| 22 | 1 | 42 | 2 | 1990 | 2108 | 294 | 310 | 226 |
| 23 | 1 | 44 | 2 | 2011 | 2338 | 269 | 288 | 237 |
| 24 | 1 | 46 | 2 | 2047 | 2223 | 296 | 252 | 231 |
| 25 | 1 | 48 | 2 | 2151 | 2289 | 255 | 266 | 229 |
| 26 | 1 | 50 | 2 | 2103 | 2302 | 279 | 287 | 222 |
| 27 | 1 | 52 | 2 | 2208 | 2308 | 277 | 306 | 201 |
| 28 | 1 | 54 | 2 | 2091 | 2339 | 291 | 296 | 223 |
| 29 | 1 | 56 | 2 | 2219 | 2361 | 304 | 299 | 224 |
| 30 | 1 | 58 | 2 | 2130 | 2384 | 284 | 282 | 228 |
| 31 | 2 | 60 | 15 | 16441 | 19005 | 2029 | 1859 | 1681 |
| 32 | 2 | 75 | 15 | 16459 | 20100 | 1866 | 1871 | 1556 |
| 33 | 2 | 90 | 15 | 17251 | 20976 | 1798 | 1748 | 1471 |
| 34 | 2 | 105 | 15 | 17714 | 21847 | 1709 | 1686 | 1348 |
| 35 | 2 | 120 | 15 | 18148 | 22780 | 1654 | 1588 | 1376 |
| 36 | 2 | 135 | 15 | 18455 | 23460 | 1466 | 1558 | 1321 |
| 37 | 2 | 150 | 15 | 18729 | 24515 | 1539 | 1549 | 1175 |
| 38 | 2 | 165 | 15 | 19445 | 25042 | 1542 | 1524 | 1121 |
| 39 | 2 | 180 | 15 | 19857 | 25500 | 1437 | 1405 | 1167 |
| 40 | 2 | 195 | 15 | 20244 | 25314 | 1334 | 1261 | 1093 |
| 41 | 2 | 210 | 15 | 20655 | 25608 | 1347 | 1333 | 1114 |
| 42 | 2 | 225 | 15 | 20905 | 25187 | 1261 | 1246 | 1056 |
| 43 | 2 | 240 | 15 | 21453 | 25015 | 1264 | 1227 | 1031 |
| 44 | 2 | 255 | 15 | 21622 | 24564 | 1234 | 1182 | 919 |

… (80 more rows in the original file)

## R26-018\_CRAWFORD\_MAG3\_ROI.csv

[Open the file](inputs/R26-018_CRAWFORD_MAG3_ROI.csv) · CSV table, 5 KB

| ROI STATISTICS EXPORT | General ROI tool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Patient | CRAWFORD^NATHAN |   |   |   |   |   |   |   |
| MRN | 3958214 |   |   |   |   |   |   |   |
| DOB | 1991-11-03 |   |   |   |   |   |   |   |
| Sex | M |   |   |   |   |   |   |   |
| Study no. | R26-018 |   |   |   |   |   |   |   |
| Study | RENAL MAG3 LASIX |   |   |   |   |   |   |   |
| Acq start | 2026-02-12 09:38:00 |   |   |   |   |   |   |   |
| View | POSTERIOR  128x128  4.1 mm/px |   |   |   |   |   |   |   |
| Energy window | 140 keV 20% |   |   |   |   |   |   |   |
| Decay correction | NONE |   |   |   |   |   |   |   |
| Values | TOTAL COUNTS IN ROI PER FRAME |   |   |   |   |   |   |   |
| ROI | LKID | RKID | LBKG | RBKG | AORTA |   |   |   |
| Area (px) | 465 | 509 | 85 | 87 | 48 |   |   |   |
| DYNAMIC |   |   |   |   |   |   |   |   |
| Frame | Phase | Start (s) | Duration (s) | LKID | RKID | LBKG | RBKG | AORTA |
| 1 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 1 |
| 2 | 1 | 2 | 2 | 1 | 1 | 0 | 0 | 0 |
| 3 | 1 | 4 | 2 | 2 | 6 | 0 | 1 | 0 |
| 4 | 1 | 6 | 2 | 91 | 111 | 25 | 19 | 57 |
| 5 | 1 | 8 | 2 | 396 | 464 | 85 | 87 | 585 |
| 6 | 1 | 10 | 2 | 649 | 774 | 101 | 121 | 980 |
| 7 | 1 | 12 | 2 | 969 | 1144 | 147 | 133 | 1027 |
| 8 | 1 | 14 | 2 | 1240 | 1397 | 174 | 181 | 752 |
| 9 | 1 | 16 | 2 | 1467 | 1624 | 174 | 211 | 555 |
| 10 | 1 | 18 | 2 | 1504 | 1662 | 229 | 199 | 415 |
| 11 | 1 | 20 | 2 | 1641 | 1806 | 224 | 227 | 308 |
| 12 | 1 | 22 | 2 | 1650 | 1845 | 220 | 221 | 260 |
| 13 | 1 | 24 | 2 | 1650 | 1836 | 212 | 247 | 225 |
| 14 | 1 | 26 | 2 | 1708 | 1846 | 232 | 218 | 198 |
| 15 | 1 | 28 | 2 | 1680 | 1896 | 253 | 236 | 213 |
| 16 | 1 | 30 | 2 | 1838 | 1972 | 249 | 214 | 209 |
| 17 | 1 | 32 | 2 | 1754 | 1984 | 237 | 226 | 200 |
| 18 | 1 | 34 | 2 | 1734 | 2047 | 267 | 261 | 226 |
| 19 | 1 | 36 | 2 | 1750 | 2002 | 247 | 219 | 203 |
| 20 | 1 | 38 | 2 | 1899 | 2041 | 243 | 251 | 187 |
| 21 | 1 | 40 | 2 | 1910 | 2086 | 231 | 226 | 227 |
| 22 | 1 | 42 | 2 | 1895 | 2084 | 247 | 230 | 222 |
| 23 | 1 | 44 | 2 | 1982 | 2195 | 246 | 252 | 185 |
| 24 | 1 | 46 | 2 | 1981 | 2170 | 238 | 226 | 223 |
| 25 | 1 | 48 | 2 | 1958 | 2079 | 228 | 236 | 229 |
| 26 | 1 | 50 | 2 | 2019 | 2206 | 214 | 235 | 219 |
| 27 | 1 | 52 | 2 | 2053 | 2080 | 266 | 234 | 189 |
| 28 | 1 | 54 | 2 | 2040 | 2161 | 221 | 251 | 202 |
| 29 | 1 | 56 | 2 | 2164 | 2242 | 244 | 227 | 202 |
| 30 | 1 | 58 | 2 | 2124 | 2252 | 271 | 247 | 200 |
| 31 | 2 | 60 | 15 | 16250 | 16939 | 1606 | 1689 | 1445 |
| 32 | 2 | 75 | 15 | 17545 | 17717 | 1544 | 1583 | 1377 |
| 33 | 2 | 90 | 15 | 18595 | 18114 | 1469 | 1468 | 1277 |
| 34 | 2 | 105 | 15 | 19783 | 19275 | 1466 | 1389 | 1177 |
| 35 | 2 | 120 | 15 | 20535 | 19617 | 1307 | 1464 | 1171 |
| 36 | 2 | 135 | 15 | 21419 | 20694 | 1245 | 1291 | 1127 |
| 37 | 2 | 150 | 15 | 21901 | 21088 | 1227 | 1268 | 1065 |
| 38 | 2 | 165 | 15 | 22778 | 21461 | 1148 | 1225 | 1011 |
| 39 | 2 | 180 | 15 | 22978 | 22429 | 1077 | 1158 | 1040 |
| 40 | 2 | 195 | 15 | 22705 | 22638 | 1032 | 1133 | 891 |
| 41 | 2 | 210 | 15 | 22691 | 23271 | 1046 | 1065 | 959 |
| 42 | 2 | 225 | 15 | 22198 | 24179 | 1055 | 1017 | 913 |
| 43 | 2 | 240 | 15 | 22039 | 24473 | 1038 | 1025 | 794 |
| 44 | 2 | 255 | 15 | 21441 | 24745 | 1008 | 1011 | 818 |

… (80 more rows in the original file)

## R26-019\_WHITE\_MAG3\_ROI.csv

[Open the file](inputs/R26-019_WHITE_MAG3_ROI.csv) · CSV table, 5 KB

| ROI STATISTICS EXPORT | General ROI tool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Patient | WHITE^JESSE |   |   |   |   |   |   |   |
| MRN | 4102277 |   |   |   |   |   |   |   |
| DOB | 1954-05-17 |   |   |   |   |   |   |   |
| Sex | F |   |   |   |   |   |   |   |
| Study no. | R26-019 |   |   |   |   |   |   |   |
| Study | RENAL MAG3 LASIX |   |   |   |   |   |   |   |
| Acq start | 2026-02-12 11:12:00 |   |   |   |   |   |   |   |
| View | POSTERIOR  128x128  4.1 mm/px |   |   |   |   |   |   |   |
| Energy window | 140 keV 20% |   |   |   |   |   |   |   |
| Decay correction | NONE |   |   |   |   |   |   |   |
| Values | TOTAL COUNTS IN ROI PER FRAME |   |   |   |   |   |   |   |
| ROI | LKID | RKID | LBKG | RBKG | AORTA |   |   |   |
| Area (px) | 267 | 499 | 64 | 91 | 48 |   |   |   |
| DYNAMIC |   |   |   |   |   |   |   |   |
| Frame | Phase | Start (s) | Duration (s) | LKID | RKID | LBKG | RBKG | AORTA |
| 1 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 2 | 2 | 2 | 1 | 0 | 1 | 0 |
| 3 | 1 | 4 | 2 | 1 | 4 | 0 | 0 | 0 |
| 4 | 1 | 6 | 2 | 2 | 1 | 0 | 0 | 1 |
| 5 | 1 | 8 | 2 | 3 | 2 | 1 | 1 | 0 |
| 6 | 1 | 10 | 2 | 55 | 101 | 12 | 22 | 62 |
| 7 | 1 | 12 | 2 | 238 | 487 | 63 | 80 | 559 |
| 8 | 1 | 14 | 2 | 389 | 769 | 89 | 120 | 950 |
| 9 | 1 | 16 | 2 | 535 | 1142 | 124 | 176 | 988 |
| 10 | 1 | 18 | 2 | 598 | 1379 | 119 | 191 | 795 |
| 11 | 1 | 20 | 2 | 655 | 1563 | 129 | 197 | 522 |
| 12 | 1 | 22 | 2 | 708 | 1672 | 158 | 255 | 386 |
| 13 | 1 | 24 | 2 | 769 | 1760 | 170 | 261 | 298 |
| 14 | 1 | 26 | 2 | 810 | 1832 | 168 | 270 | 268 |
| 15 | 1 | 28 | 2 | 760 | 1885 | 199 | 275 | 243 |
| 16 | 1 | 30 | 2 | 796 | 1795 | 198 | 267 | 239 |
| 17 | 1 | 32 | 2 | 931 | 1976 | 186 | 301 | 216 |
| 18 | 1 | 34 | 2 | 851 | 1848 | 191 | 290 | 220 |
| 19 | 1 | 36 | 2 | 883 | 2097 | 211 | 287 | 230 |
| 20 | 1 | 38 | 2 | 867 | 2098 | 174 | 280 | 242 |
| 21 | 1 | 40 | 2 | 878 | 2051 | 182 | 320 | 234 |
| 22 | 1 | 42 | 2 | 906 | 2062 | 187 | 259 | 252 |
| 23 | 1 | 44 | 2 | 890 | 2120 | 198 | 298 | 212 |
| 24 | 1 | 46 | 2 | 895 | 2120 | 210 | 256 | 247 |
| 25 | 1 | 48 | 2 | 925 | 2107 | 209 | 280 | 227 |
| 26 | 1 | 50 | 2 | 942 | 2138 | 187 | 289 | 201 |
| 27 | 1 | 52 | 2 | 846 | 2112 | 213 | 292 | 234 |
| 28 | 1 | 54 | 2 | 907 | 2263 | 207 | 260 | 218 |
| 29 | 1 | 56 | 2 | 870 | 2256 | 176 | 269 | 208 |
| 30 | 1 | 58 | 2 | 927 | 2234 | 190 | 263 | 253 |
| 31 | 2 | 60 | 15 | 6747 | 17572 | 1456 | 2078 | 1684 |
| 32 | 2 | 75 | 15 | 6729 | 18302 | 1383 | 2042 | 1691 |
| 33 | 2 | 90 | 15 | 6778 | 19477 | 1406 | 2026 | 1624 |
| 34 | 2 | 105 | 15 | 6641 | 20102 | 1370 | 1955 | 1605 |
| 35 | 2 | 120 | 15 | 6639 | 21047 | 1360 | 1925 | 1477 |
| 36 | 2 | 135 | 15 | 6458 | 22197 | 1294 | 1875 | 1534 |
| 37 | 2 | 150 | 15 | 6460 | 22389 | 1241 | 1782 | 1485 |
| 38 | 2 | 165 | 15 | 6671 | 23232 | 1242 | 1772 | 1351 |
| 39 | 2 | 180 | 15 | 6596 | 23997 | 1254 | 1728 | 1386 |
| 40 | 2 | 195 | 15 | 6605 | 24755 | 1156 | 1626 | 1342 |
| 41 | 2 | 210 | 15 | 6598 | 25536 | 1251 | 1712 | 1302 |
| 42 | 2 | 225 | 15 | 6518 | 26123 | 1121 | 1571 | 1238 |
| 43 | 2 | 240 | 15 | 6546 | 26889 | 1130 | 1577 | 1174 |
| 44 | 2 | 255 | 15 | 6675 | 27510 | 1082 | 1463 | 1247 |

… (79 more rows in the original file)

## R26-020\_GUZMAN\_MAG3\_ROI.csv

[Open the file](inputs/R26-020_GUZMAN_MAG3_ROI.csv) · CSV table, 5 KB

| ROI STATISTICS EXPORT | General ROI tool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Patient | GUZMAN^ELIJAH |   |   |   |   |   |   |   |
| MRN | 4118609 |   |   |   |   |   |   |   |
| DOB | 1999-09-30 |   |   |   |   |   |   |   |
| Sex | M |   |   |   |   |   |   |   |
| Study no. | R26-020 |   |   |   |   |   |   |   |
| Study | RENAL MAG3 LASIX |   |   |   |   |   |   |   |
| Acq start | 2026-02-12 13:21:00 |   |   |   |   |   |   |   |
| View | POSTERIOR  128x128  4.1 mm/px |   |   |   |   |   |   |   |
| Energy window | 140 keV 20% |   |   |   |   |   |   |   |
| Decay correction | NONE |   |   |   |   |   |   |   |
| Values | TOTAL COUNTS IN ROI PER FRAME |   |   |   |   |   |   |   |
| ROI | LKID | RKID | LBKG | RBKG | AORTA |   |   |   |
| Area (px) | 465 | 469 | 88 | 84 | 48 |   |   |   |
| DYNAMIC |   |   |   |   |   |   |   |   |
| Frame | Phase | Start (s) | Duration (s) | LKID | RKID | LBKG | RBKG | AORTA |
| 1 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 2 | 2 | 2 | 1 | 0 | 0 | 0 |
| 3 | 1 | 4 | 2 | 3 | 2 | 1 | 0 | 0 |
| 4 | 1 | 6 | 2 | 116 | 92 | 12 | 20 | 68 |
| 5 | 1 | 8 | 2 | 414 | 477 | 53 | 57 | 651 |
| 6 | 1 | 10 | 2 | 677 | 754 | 99 | 113 | 1036 |
| 7 | 1 | 12 | 2 | 995 | 1049 | 143 | 147 | 1040 |
| 8 | 1 | 14 | 2 | 1292 | 1319 | 168 | 147 | 824 |
| 9 | 1 | 16 | 2 | 1451 | 1535 | 192 | 158 | 572 |
| 10 | 1 | 18 | 2 | 1565 | 1673 | 200 | 189 | 415 |
| 11 | 1 | 20 | 2 | 1572 | 1680 | 219 | 200 | 343 |
| 12 | 1 | 22 | 2 | 1632 | 1731 | 205 | 213 | 228 |
| 13 | 1 | 24 | 2 | 1709 | 1777 | 242 | 213 | 229 |
| 14 | 1 | 26 | 2 | 1644 | 1771 | 239 | 228 | 222 |
| 15 | 1 | 28 | 2 | 1675 | 1883 | 247 | 222 | 219 |
| 16 | 1 | 30 | 2 | 1687 | 1867 | 233 | 227 | 204 |
| 17 | 1 | 32 | 2 | 1787 | 1837 | 210 | 234 | 217 |
| 18 | 1 | 34 | 2 | 1693 | 1885 | 242 | 182 | 198 |
| 19 | 1 | 36 | 2 | 1774 | 1837 | 228 | 244 | 222 |
| 20 | 1 | 38 | 2 | 1802 | 1986 | 245 | 209 | 196 |
| 21 | 1 | 40 | 2 | 1925 | 1999 | 232 | 219 | 217 |
| 22 | 1 | 42 | 2 | 1841 | 2055 | 234 | 225 | 202 |
| 23 | 1 | 44 | 2 | 1825 | 2083 | 232 | 222 | 192 |
| 24 | 1 | 46 | 2 | 1971 | 2061 | 250 | 219 | 188 |
| 25 | 1 | 48 | 2 | 1934 | 2019 | 225 | 213 | 221 |
| 26 | 1 | 50 | 2 | 2009 | 2063 | 219 | 218 | 206 |
| 27 | 1 | 52 | 2 | 1923 | 2092 | 251 | 232 | 192 |
| 28 | 1 | 54 | 2 | 2027 | 2061 | 227 | 244 | 193 |
| 29 | 1 | 56 | 2 | 1987 | 2051 | 226 | 236 | 205 |
| 30 | 1 | 58 | 2 | 2046 | 2158 | 205 | 205 | 203 |
| 31 | 2 | 60 | 15 | 16000 | 16768 | 1597 | 1587 | 1359 |
| 32 | 2 | 75 | 15 | 17233 | 17715 | 1534 | 1492 | 1309 |
| 33 | 2 | 90 | 15 | 18066 | 18162 | 1441 | 1349 | 1279 |
| 34 | 2 | 105 | 15 | 19293 | 19606 | 1416 | 1311 | 1194 |
| 35 | 2 | 120 | 15 | 20154 | 20037 | 1320 | 1292 | 1137 |
| 36 | 2 | 135 | 15 | 20588 | 21049 | 1265 | 1251 | 1048 |
| 37 | 2 | 150 | 15 | 21733 | 21725 | 1188 | 1157 | 1020 |
| 38 | 2 | 165 | 15 | 21894 | 22443 | 1163 | 1106 | 1003 |
| 39 | 2 | 180 | 15 | 21862 | 23228 | 1129 | 1087 | 968 |
| 40 | 2 | 195 | 15 | 21768 | 24102 | 1077 | 997 | 913 |
| 41 | 2 | 210 | 15 | 21634 | 24636 | 1013 | 982 | 923 |
| 42 | 2 | 225 | 15 | 21492 | 24959 | 1043 | 987 | 867 |
| 43 | 2 | 240 | 15 | 20940 | 26154 | 965 | 962 | 811 |
| 44 | 2 | 255 | 15 | 20140 | 26371 | 913 | 907 | 818 |

… (80 more rows in the original file)

## ROI\_Captures\_2026-02-12.pdf

[Open the file](inputs/ROI_Captures_2026-02-12.pdf) · PDF, 1.4 MB

```
--- page 1 of 4 ---
Kingsbridge Urology Partners – Nuclear Medicine – Camera 2 – screen capture, 12-Feb-2026
ROIs: LKID red, RKID blue, LBKG orange, RBKG teal, AORTA purple.  Right: 4 min sums, common scale.

--- page 2 of 4 ---
Kingsbridge Urology Partners – Nuclear Medicine – Camera 2 – screen capture, 12-Feb-2026
ROIs: LKID red, RKID blue, LBKG orange, RBKG teal, AORTA purple.  Right: 4 min sums, common scale.

--- page 3 of 4 ---
Kingsbridge Urology Partners – Nuclear Medicine – Camera 2 – screen capture, 12-Feb-2026
ROIs: LKID red, RKID blue, LBKG orange, RBKG teal, AORTA purple.  Right: 4 min sums, common scale.

--- page 4 of 4 ---
Kingsbridge Urology Partners – Nuclear Medicine – Camera 2 – screen capture, 12-Feb-2026
ROIs: LKID red, RKID blue, LBKG orange, RBKG teal, AORTA purple.  Right: 4 min sums, common scale.
```

## Renal\_Log\_2025-26.xlsx

[Open the file](inputs/Renal_Log_2025-26.xlsx) · Excel workbook, 20 KB

**Sheet: Renal log**

| Kingsbridge Urology Partners – Renal log, Tc-99m MAG3 with furosemide (NM-14) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Study no. | Date | MRN | Age | Sex | Indication | Ref. MD | Activity (mCi) | Furosemide (mg) | L func (%) | R func (%) | L Tmax (min) | R Tmax (min) | L 20/max | R 20/max | L T½ (min) |
| R25-051 | 2025-06-03 | 4082039 | 40 | F | L hydro, s/p stent removal | Howell | 4.88 | 40 | 47 | 53 | 9.8 | 3.9 | 0.79 | 0.25 | 5.8 |
| R25-052 | 2025-06-03 | 3951230 | 24 | M | L hydro, incidental on CT | Howell | 4.82 | 40 | 51 | 49 | 8.2 | 3.4 | 0.64 | 0.22 | 7.4 |
| R25-053 | 2025-06-05 | 3918242 | 56 | M | R UPJO, pre-op | Howell | 4.88 | 40 | 62 | 38 | 4.6 | 21.2 | 0.19 | 0.99 | DBF |
| R25-054 | 2025-06-10 | 4044977 | 65 | M | s/p L pyeloplasty, f/u | Howell | 4.77 | 40 | 48 | 52 | 14.8 | 2.6 | 0.63 | 0.29 | 6.5 |
| R25-055 | 2025-06-10 | 4074622 | 50 | M | R flank pain, stone hx | Howell | 5.28 | 40 | 44 | 56 | 2.4 | 3.4 | 0.3 | 0.22 | DBF |
| R25-056 | 2025-06-12 | 3916664 | 66 | F | L hydro, incidental on CT | Outside | 5.24 | 40 | 50 | 50 | 14.8 | 3.6 | 0.88 | 0.2 | 7.4 |
| R25-057 | 2025-06-17 | 3958214 | 33 | M | R UPJO, pre-op | Howell | 5.04 | 40 | 59 | 41 | 3.4 | 22.8 | 0.24 | 0.98 | DBF |
| R25-058 | 2025-06-17 | 4109467 | 78 | M | s/p L pyeloplasty, f/u | Howell | 4.79 | 40 | 54 | 46 | 9.8 | 3.6 | 0.92 | 0.34 | 5.3 |
| R25-059 | 2025-06-24 | 4040028 | 34 | F | Bilat mild hydro on US | Outside | 5.12 | 40 | 47 | 53 | 3.4 | 2.6 | 0.26 | 0.28 | DBF |
| R25-060 | 2025-06-26 | 3987151 | 64 | M | R hydro, stone disease | Outside | 4.79 | 40 | 66 | 34 | 3.6 | 14.8 | 0.25 | 0.89 | DBF |
| R25-061 | 2025-07-01 | 3972576 | 41 | M | R extrarenal pelvis | Howell | 4.8 | 40 | 56 | 44 | 4.1 | 13.8 | 0.29 | 0.71 | DBF |
| R25-062 | 2025-07-03 | 3992644 | 55 | F | L hydro, ?UPJO | Howell | 4.93 | 40 | 29 | 71 | 20.2 | 4.4 | 0.99 | 0.27 | &gt;60 |
| R25-063 | 2025-07-08 | 3995266 | 49 | F | s/p R pyeloplasty, f/u | Howell | 5.08 | 40 | 47 | 53 | 3.4 | 7.2 | 0.21 | 0.64 | DBF |
| R25-064 | 2025-07-08 | 4067306 | 73 | M | R extrarenal pelvis | Howell | 5.27 | 40 | 56 | 44 | 4.1 | 15.2 | 0.3 | 0.65 | DBF |
| R25-065 | 2025-07-10 | 4049577 | 68 | M | R extrarenal pelvis | Howell | 4.89 | 40 | 50 | 50 | 2.9 | 7.8 | 0.27 | 0.75 | DBF |
| R25-066 | 2025-07-15 | 4117745 | 67 | F | L flank pain w/ fluids | Howell | 4.89 | 40 | 44 | 56 | 4.1 | 4.4 | 0.17 | 0.21 | DBF |
| R25-067 | 2025-07-17 | 3935838 | 69 | M | R ureteral stricture | Outside | 4.75 | 40 | 90 | 10 | 3.6 | 22.2 | 0.32 | 0.98 | DBF |
| R25-068 | 2025-07-17 | 3945567 | 24 | F | L hydro, stone disease | Outside | 4.91 | 40 | 48 | 52 | 15.8 | 2.6 | 0.85 | 0.26 | 17.7 |
| R25-069 | 2025-07-22 | 4003340 | 62 | M | R hydro, stone disease | Howell | 5.13 | 40 | 54 | 46 | 3.1 | 19.8 | 0.33 | 0.84 | DBF |
| R25-070 | 2025-07-24 | 4005237 | 67 | M | L UPJO, pre-op | Outside | 4.74 | 80 | 44 | 56 | 25.8 | 2.6 | 0.94 | 0.18 | 38.1 |
| R25-071 | 2025-07-29 | 4100232 | 23 | M | L flank pain w/ fluids | Outside | 4.75 | 40 | 53 | 47 | 3.4 | 2.4 | 0.23 | 0.23 | DBF |
| R25-072 | 2025-07-29 | 3948131 | 30 | F | s/p L pyeloplasty, f/u | Outside | 5.16 | 40 | 46 | 54 | 8.2 | 2.9 | 0.77 | 0.31 | 6.3 |
| R25-073 | 2025-07-31 | 4040854 | 41 | M | L hydro, stone disease | Howell | 5.12 | 40 | 38 | 62 | 17.2 | 2.9 | 0.93 | 0.25 | 10.9 |
| R25-074 | 2025-08-05 | 3906422 | 61 | M | R hydro, s/p stent removal | Outside | 5.18 | 40 | 49 | 51 | 3.4 | 16.8 | 0.34 | 0.69 | DBF |
| R25-075 | 2025-08-07 | 4073232 | 42 | M | R hydro, s/p stent removal | Outside | 5.28 | 40 | 51 | 49 | 3.6 | 7.2 | 0.22 | 0.78 | DBF |
| R25-076 | 2025-08-07 | 4023860 | 41 | M | L ureteral reimplant, f/u | Howell | 4.93 | 40 | 42 | 58 | 17.2 | 3.6 | 0.88 | 0.27 | 15.1 |
| R25-077 | 2025-08-12 | 3968420 | 27 | M | R UPJO, pre-op | Howell | 5.2 | 40 | 69 | 31 | 3.6 | 23.2 | 0.25 | 0.93 | DBF |
| R25-078 | 2025-08-14 | 4097251 | 82 | F | L hydro, incidental on CT | Outside | 5.12 | 40 | 53 | 47 | 15.2 | 3.4 | 0.7 | 0.33 | 7.9 |
| R25-079 | 2025-08-19 | 4108954 | 33 | M | L UPJO, pre-op | Howell | 5.24 | 40 | 19 | 81 | 19.2 | 3.9 | 0.95 | 0.25 | 46.5 |
| R25-080 | 2025-08-21 | 4066214 | 37 | M | L extrarenal pelvis | Outside | 5.22 | 40 | 44 | 56 | 11.2 | 2.9 | 0.7 | 0.28 | 7.7 |
| R25-081 | 2025-08-21 | 4052824 | 69 | M | R extrarenal pelvis | Howell | 4.93 | 40 | 54 | 46 | 3.4 | 14.8 | 0.24 | 0.78 | DBF |
| R25-082 | 2025-08-26 | 4035820 | 77 | M | R hydro, incidental on CT | Outside | 5.22 | 40 | 56 | 44 | 3.1 | 7.8 | 0.29 | 0.91 | DBF |
| R25-083 | 2025-08-28 | 3947565 | 34 | M | R UPJO, pre-op | Howell | 4.96 | 80 | 90 | 10 | 4.4 | 25.8 | 0.2 | 0.95 | DBF |
| R25-084 | 2025-09-02 | 4059904 | 54 | F | R ureteral stricture | Howell | 4.82 | 40 | 60 | 40 | 3.6 | 26.2 | 0.21 | 0.97 | DBF |
| R25-085 | 2025-09-02 | 4084826 | 47 | F | s/p L pyeloplasty, f/u | Howell | 4.89 | 40 | 44 | 56 | 8.2 | 3.6 | 0.74 | 0.34 | 6.7 |
| R25-086 | 2025-09-04 | 3910340 | 49 | M | s/p R pyeloplasty, f/u | Outside | 4.87 | 40 | 48 | 52 | 4.1 | 9.2 | 0.32 | 0.74 | DBF |
| R25-087 | 2025-09-09 | 3984522 | 50 | M | R hydro, ?UPJO | Howell | 5.13 | 40 | 82 | 18 | 3.4 | 21.2 | 0.2 | 0.98 | DBF |
| R25-088 | 2025-09-11 | 3949138 | 45 | M | L extrarenal pelvis | Howell | 5.29 | 40 | 51 | 49 | 15.8 | 3.9 | 0.69 | 0.32 | 5.8 |
| R25-089 | 2025-09-16 | 4010209 | 47 | M | R hydro, incidental on CT | Outside | 4.95 | 40 | 47 | 53 | 4.4 | 8.8 | 0.29 | 0.6 | DBF |
| R25-090 | 2025-09-16 | 3974781 | 78 | F | R hydro, ?UPJO | Howell | 5.06 | 40 | 81 | 19 | 3.9 | 24.2 | 0.34 | 0.95 | DBF |
| R25-091 | 2025-09-18 | 4102277 | 71 | F | R hydro, CKD; small L kidney | Howell | 4.91 | 80 | 13 | 87 | 12.2 | 13.8 | 0.84 | 0.88 | NR |
| R25-092 | 2025-09-18 | 4060151 | 74 | F | R ureteral reimplant, f/u | Howell | 5.15 | 40 | 67 | 33 | 3.6 | 17.8 | 0.21 | 0.92 | DBF |
| R25-093 | 2025-09-23 | 3998415 | 34 | M | L hydro, stone disease | Outside | 5.22 | 40 | 43 | 57 | 14.2 | 3.6 | 0.84 | 0.24 | 12.9 |
| R25-094 | 2025-09-23 | 4103403 | 24 | M | R hydro, s/p stent removal | Howell | 5.28 | 40 | 51 | 49 | 4.1 | 7.2 | 0.23 | 0.73 | DBF |
| R25-095 | 2025-09-25 | 3931438 | 21 | M | R hydro, ?UPJO | Outside | 4.74 | 40 | 70 | 30 | 3.6 | 24.2 | 0.18 | 0.93 | DBF |
| R25-096 | 2025-09-25 | 4078032 | 29 | M | L hydro, s/p stent removal | Howell | 5.18 | 80 | 54 | 46 | 10.2 | 2.9 | 0.79 | 0.29 | 8.7 |
| R25-097 | 2025-09-30 | 4082157 | 82 | M | s/p L pyeloplasty, f/u | Howell | 5.12 | 40 | 47 | 53 | 7.8 | 2.6 | 0.64 | 0.2 | 9.6 |
| R25-098 | 2025-10-02 | 4101200 | 24 | F | R hydro, stone disease | Howell | 4.86 | 40 | 52 | 48 | 4.4 | 19.8 | 0.25 | 0.84 | DBF |
| R25-099 | 2025-10-07 | 4017336 | 29 | M | R flank pain, stone hx | Howell | 5.24 | 40 | 48 | 52 | 3.4 | 3.6 | 0.28 | 0.3 | DBF |
| R25-100 | 2025-10-09 | 3936242 | 47 | M | L hydro, stone disease | Howell | 5.23 | 40 | 48 | 52 | 14.8 | 4.6 | 0.96 | 0.27 | 11.9 |
| R25-101 | 2025-10-14 | 3940430 | 32 | M | R ureteral reimplant, f/u | Howell | 5.07 | 40 | 61 | 39 | 4.6 | 17.8 | 0.33 | 0.86 | DBF |
| R25-102 | 2025-10-14 | 3980601 | 63 | F | L UPJO, pre-op | Howell | 4.75 | 40 | 32 | 68 | 19.2 | 4.1 | 0.99 | 0.27 | 42.9 |
| R25-103 | 2025-10-16 | 4065322 | 48 | M | Bilat mild hydro on US | Howell | 5.31 | 40 | 52 | 48 | 3.9 | 3.4 | 0.2 | 0.17 | DBF |
| R25-104 | 2025-10-16 | 4115792 | 52 | F | R hydro, incidental on CT | Outside | 5.17 | 40 | 54 | 46 | 2.9 | 13.2 | 0.28 | 0.89 | DBF |
| R25-105 | 2025-10-21 | 3944285 | 61 | M | s/p R pyeloplasty, f/u | Howell | 4.73 | 80 | 51 | 49 | 3.6 | 13.2 | 0.2 | 0.66 | DBF |
| R25-106 | 2025-10-23 | 4023593 | 21 | M | R extrarenal pelvis | Howell | 5.31 | 80 | 46 | 54 | 2.6 | 13.8 | 0.28 | 0.6 | DBF |
| R25-107 | 2025-10-28 | 4063306 | 49 | M | L hydro, s/p stent removal | Howell | 5.24 | 40 | 51 | 49 | 10.8 | 3.1 | 0.69 | 0.34 | 6.3 |
| R25-108 | 2025-10-28 | 3957897 | 57 | M | Flank pain, r/o obstruction | Outside | 5.2 | 40 | 55 | 45 | 3.6 | 3.1 | 0.32 | 0.32 | DBF |

… (41 more rows and more columns in the original file)

**Sheet: Day sheet 02-12**

| Renogram day sheet – Thursday 02/12/2026 – Camera 2 – J. Hicks, CNMT |   |   |   |   |
|---|---|---|---|---|
| Study no. | R26-017 | R26-018 | R26-019 | R26-020 |
| Patient | Woods, Darnell | Crawford, Nathan | White, Jesse | Guzman, Elijah |
| MRN | 4071836 | 3958214 | 4102277 | 4118609 |
| Height (cm) | 178 | 183 | 160 | 175 |
| Weight (kg) | 91 | 79 | 68 | 73 |
| Creatinine (mg/dL) | 1.1 | 0.9 | 2.1 | 0.8 |
| Oral hydration (mL) | 500 | 500 | 500 | 500 |
| Syringe assay (mCi) | 5.38 | 5.46 | 5.31 | 5.74 |
| Assay time | 07:52 | 09:21 | 10:58 | 12:49 |
| Injection / camera start | 08:06 | 09:38 | 11:12 | 13:21 |
| Residual (mCi) | 0.24 | 0.19 | 0.42 | 0.21 |
| Residual time | 08:11 | 09:44 | 11:18 | 13:28 |
| Injection site | R antecubital, clear | L antecubital, clear | R hand, clear | L antecubital, clear |
| Furosemide (mg IV) | 40 | 40 | 80 | 40 |
| Furosemide time | 08:26 | 09:58 | 11:32 | 13:43 |
| Voided volume (mL) | 340 | 415 | — | 380 |
| Notes |   |   | 14 Fr Foley, open to drainage throughout. One upright static, no void. | Line needed re-flushing, furosemide 2 min late. Dynamic still stopped at 40 min. |

**Sheet: Codes**

| Code | Meaning |
|---|---|
| DBF | Drained before furosemide, T½ not given |
| NR | T½ not reliable, relative function below 15% |
| &gt;60 | T½ over 60 min |
| CATH | Indwelling catheter, no PVR |
| JH | J. Hicks, CNMT |
| TP | T. Park, CNMT |
| NP | N. Payne, CNMT |
