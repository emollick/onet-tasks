# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DEV-26-118\_Calculations.xlsx

[Open the file](output/DEV-26-118_Calculations.xlsx) · Excel workbook, 144 KB

**Sheet: Read\_Me**

| DEV-26-118: calculation workbook |   |
|---|---|
| Supports the final investigation report DEV-26-118, ALG-MVC viscosity. Silver Strand Biopolymers, Inc. |   |
| How to trace a figure | Start at Lot\_Summary. Each cell links to a Calc\_ sheet, and each Calc\_ sheet links to a Src\_ sheet that shows the record and its row or sample number. |
| Colours | Yellow with blue text: copied from a record. White: formula. Green: result used in the report. |
| Lot\_Summary | The answer for each of the fourteen lots. |
| Parameters | Every constant, with its source. Named in formulas (for example k\_mo, b\_alg). |
| Calc\_Std\_Summary | Daily standard checks by bath, viscometer and analyst. Test of the proposed limits. |
| Calc\_Release | Release result corrected to 25.0 °C. The two rejected short cuts. |
| Calc\_Stability | STB-2404 corrected, storage rate, 24-month bound, predictions for the 24-month pulls. |
| Calc\_Reconciliation | Certificate to Corvane result, and certificate to retain, step by step. |
| Calc\_Stock\_17Dec | 17 December value, limits, use-by date and recommendation. |
| Calc\_Issues | Viscosity on the day of each issue, and GR26-083. |
| Calc\_Retest | Each lot at 12 and 24 months. Release value needed for a retest period. |
| Checks | Cross-checks between records. |
| Src\_ sheets | Copies of the records: LIMS, daily checks, validation and certificates, lot register, Corvane lot sheet, retain worksheet. |
| Assumptions | 1. TB-03 held 24.05 °C from 14 April to 6 July and 23.10 °C from 6 July to 20 October. The daily standard supports this (Calc\_Std\_Summary). |
|   | 2. Viscosity falls by a constant percentage each month at 25 °C, the same for every lot. Stability lots and CB-1 stock agree (Calc\_Reconciliation, section C). |
|   | 3. One drum per lot stands for all drums of that lot. |
|   | 4. Stock in CB-1 stays sealed at or below 25 °C until use. |
| Left out | Other materials and other customers (QA-CDH-07, 6.3). Analyst names are coded; Silver Strand QA holds the key. |

**Sheet: Lot\_Summary**

| Fourteen ALG-MVC lots: the answer for each, linked to the calculations |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| mPa·s, 1.0 % w/v dried basis, 25.0 °C. Specification 300 to 400. Every cell is a link; follow it back to the record. |   |   |   |   |   |   |   |   |   |
| Lot | Certificate | At release, corrected | Corvane, Nov 2026 | Retain, corrected | 17 December 2026 | Store | On hand kg | Recommendation | Use by |
| SB26-005 | 343 | 343.2 | 312 | 314.219 | 309.153 | CB-1 | 0 | No stock held | none |
| SB26-007 | 347 | 347 | 321 | 317.242 | 318.071 | CB-1 | 225 | Use | 2027-02-03 |
| SB26-014 | 338 | 337.8 | 312.5 | 313.614 | 309.649 | CB-1 | 450 | Use | 2027-01-29 |
| SB26-019 | 341 | 341.2 | 320.5 | 317.429 | 317.576 | CB-1 | 675 | Use | 2027-03-27 |
| SB26-025 | 340 | 331.24 | 291 | 312.209 | 288.345 | OM-2 | 675 | Reject | none |
| SB26-033 | 322 | 322 | 305.5 | 302.847 | 302.802 | CB-1 | 675 | Hold | none |
| SB26-037 | 312 | 303.962 | 288.5 | 289.376 | 285.952 | CB-1 | 225 | Reject | none |
| SB26-046 | 335 | 326.369 | 314 | 311.14 | 311.227 | CB-1 | 675 | Use | 2027-02-15 |
| SB26-050 | 310 | 294.232 | 282.5 | 283.254 | 280.005 | CB-1 | 450 | Reject | none |
| SB26-055 | 335 | 317.961 | 295 | 306.366 | 292.395 | OM-2 | 900 | Reject | none |
| SB26-062 | 313 | 297.08 | 290.5 | 288.509 | 288.02 | CB-1 | 450 | Reject | none |
| SB26-065 | 309 | 309.2 | 302.5 | 304.475 | 299.917 | CB-1 | 900 | Reject | none |
| SB26-073 | 305 | 289.487 | 286 | 287.137 | 283.558 | CB-1 | 900 | Reject | none |
| SB26-076 | 333 | 333 | 333 | 330.46 | 330.157 | CB-1 | 900 | Use | 2027-08-30 |
| SB26-025 and SB26-055: the 17 December figure is the most they can be. It assumes 25 °C since the November test; both were in OM-2. |   |   |   |   |   |   |   |   |   |

**Sheet: Parameters**

| Parameters used in every calculation |   |   |   |   |
|---|---|---|---|---|
| Change a value here and every sheet follows. Yellow = entered from a record. White = formula. The Name column is the defined name used in formulas. |   |   |   |   |
| Parameter | Name | Value | Unit | Source or method |
| Lower specification limit | spec\_min | 300 | mPa·s | QA-CDH-07, 4.2 |
| Upper specification limit | spec\_max | 400 | mPa·s | QA-CDH-07, 4.2 |
| Nominal test temperature | T\_nom | 25 | °C | QC-TM-014, section 1 |
| TB-03 back in use after sensor change | t\_sensor | 2026-04-14 11:15 |   | TB-03 logbook, 2026-04-14 |
| TB-03 back in use after CAL OFFSET entry | t\_offset | 2026-07-06 13:00 |   | TB-03 logbook, 2026-07-06 |
| TB-03 back in use after supplier correction | t\_cal | 2026-10-20 13:30 |   | TB-03 logbook, 2026-10-20 |
| True bath temperature, TB-02, and TB-03 in periods A and D | T\_AD | 25 | °C | Within ±0.02 °C of 25.0 on every DT-07 and Mesa Ridge reading, so no correction is made |
| True TB-03 temperature, period B | T\_B | 24.05 | °C | DT-07 reading at display 25.0, TB-03 logbook 2026-07-06 |
| True TB-03 temperature, period C | T\_C | 23.1 | °C | Mesa Ridge MR-26-4471, as found at display 25.0 |
| Alginate: change in ln(viscosity) per °C | b\_alg | -0.0275 | per °C | Fit to VR-014-02 section 3, ALG-MVC |
| Silicone: change in ln(viscosity) per °C | b\_sil | -0.019 | per °C | Mean of fits to the two Alderpoint certificates |
| Bath factor, period B | f\_B | 1.0264 | × | Reported result ÷ factor = result at 25.0 °C |
| Bath factor, period C | f\_C | 1.0536 | × | As above |
| Concentration exponent | n\_conc | 2.7 |   | Fit to VR-014-02 section 4: viscosity ∝ concentration^n |
| Standard SF500-2207, certified at 25 °C | cert\_2207 | 487 | mPa·s | Alderpoint certificate |
| Standard SF500-2319, certified at 25 °C | cert\_2319 | 478.4 | mPa·s | Alderpoint certificate |
| Loss on storage at 25 °C | k\_mo | 0.009 | per month | Common log-linear slope, 3 lots, 21 corrected STB-2404 results (Calc\_Stability) |
| Loss on storage, upper 95 % limit | k\_up | 0.0092 | per month | One-sided, 17 degrees of freedom |
| Intermediate precision of one result | RSD | 0.011 | RSD | VR-014-02, section 2 |
| One-sided 95 % normal deviate | z95 | 1.6449 |   |   |
| Days in a mean month | d\_mo | 30.4375 | days | 365.25 ÷ 12 |
| Board date | t\_mrb | 2026-12-17 |   | Request of 2026-12-11 |

**Sheet: Calc\_Std\_Summary**

| Daily standard check: bath, viscometer and analyst compared |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A = before 14 Apr 11:15. B = 14 Apr to 6 Jul. C = 6 Jul to 20 Oct 13:30. D = after. All values are live counts of Src\_Std\_Checks. |   |   |   |   |   |   |
| By bath and period |   |   |   |   |   |   |
| Group | Checks | Mean % of certificate | Lowest | Highest | Bath temp implied °C | Would alarm on proposed limits |
| TB-02, period A | 64 | 0.9996 | 0.9918 | 1.0082 | 25.0186 | 0 |
| TB-02, period B | 55 | 1 | 0.9918 | 1.0082 | 25.001 | 0 |
| TB-02, period C | 71 | 0.9999 | 0.9918 | 1.0086 | 25.0065 | 0 |
| TB-02, period D | 22 | 1.0004 | 0.9929 | 1.0086 | 24.9815 | 0 |
| TB-03, period A | 67 | 0.9994 | 0.9918 | 1.0072 | 25.0315 | 0 |
| TB-03, period B | 55 | 1.0183 | 1.0103 | 1.0267 | 24.0478 | 54 |
| TB-03, period C | 68 | 1.0365 | 1.0284 | 1.0441 | 23.1121 | 68 |
| TB-03, period D | 25 | 1.0003 | 0.9918 | 1.0065 | 24.9846 | 0 |
| Viscometer swap, 31 Aug to 14 Sep (period C): the high reading stays with the bath |   |   |   |   |   |   |
| Group | Checks | Mean % of certificate | Lowest | Highest | Bath temp implied °C | Would alarm on proposed limits |
| VM-2 on TB-03 | 59 | 1.0364 | 1.0284 | 1.0441 | 23.1169 | 59 |
| VM-1 on TB-03 | 9 | 1.0371 | 1.0305 | 1.042 | 23.0808 | 9 |
| VM-1 on TB-02 | 62 | 1.0001 | 0.9918 | 1.0086 | 24.9966 | 0 |
| VM-2 on TB-02 | 9 | 0.9986 | 0.9918 | 1.0086 | 25.0746 | 0 |
| Analysts in the same period: no difference between people |   |   |   |   |   |   |
| Group | Checks | Mean % of certificate | Lowest | Highest | Bath temp implied °C | Would alarm on proposed limits |
| Analyst 1, TB-03, period B | 17 | 1.0187 | 1.0103 | 1.0267 | 24.0237 | 16 |
| Analyst 2, TB-03, period B | 38 | 1.018 | 1.0123 | 1.0246 | 24.0586 | 38 |
| Analyst 1, TB-03, period C | 15 | 1.0362 | 1.0308 | 1.0421 | 23.1295 | 15 |
| Analyst 2, TB-03, period C | 53 | 1.0366 | 1.0284 | 1.0441 | 23.1072 | 53 |
| Analyst 1, TB-02, period B | 34 | 1.0003 | 0.9928 | 1.0082 | 24.9841 | 0 |
| Analyst 2, TB-02, period B | 21 | 0.9995 | 0.9918 | 1.0062 | 25.0283 | 0 |
| Analyst 1, TB-02, period C | 46 | 1 | 0.9918 | 1.0086 | 25.0026 | 0 |
| Analyst 2, TB-02, period C | 25 | 0.9997 | 0.9918 | 1.0065 | 25.0138 | 0 |
| Change from the last check before the sensor change to the first after it (same analyst, viscometer and standard lot) |   |   |   |   |   |   |
| Check | SampleNo | Date | Result | % of certificate | Analyst |   |
| Before | Q26-00294 | 2026-04-13 | 487.5 | 1.001 | Analyst 1 |   |
| After | Q26-00296 | 2026-04-14 | 497 | 1.0205 | Analyst 1 |   |
| How far a bath can drift before the old ±5 % limit fails |   |   |   |   |   |   |
| Silicone +5.0 % = | -2.5679 | °C |   |   |   |   |
| Alginate then reads high by | 0.0731 |   |   |   |   |   |

**Sheet: Calc\_Release**

| Viscosity at release, corrected for the true bath temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corrected = LIMS result ÷ exp(b\_alg × (true bath temperature − 25.0)). Only TB-03 results in periods B and C change. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | LIMS sample | Viscosity test | Bath | Period | LIMS result | True bath °C | Bath factor | Viscosity at release, corrected | Certificate value | Certificate too high by | Met 300 to 400 at release? | Solution conc. % w/v (check) | LOD to test, days (check) |
| SB26-005 | Q26-00138 | 2026-01-15 15:49 | TB-03 | A | 343.2 | 25 | 1 | 343.2 | 343 | -0.2 | Yes | 0.9999 | 1 |
| SB26-007 | Q26-00177 | 2026-02-10 11:15 | TB-02 | A | 347 | 25 | 1 | 347 | 347 | 0 | Yes | 0.9998 | 1 |
| SB26-014 | Q26-00226 | 2026-03-05 14:40 | TB-03 | A | 337.8 | 25 | 1 | 337.8 | 338 | 0.2 | Yes | 0.9999 | 1 |
| SB26-019 | Q26-00274 | 2026-03-31 13:31 | TB-02 | A | 341.2 | 25 | 1 | 341.2 | 341 | -0.2 | Yes | 1.0001 | 1 |
| SB26-025 | Q26-00318 | 2026-04-22 15:23 | TB-03 | B | 340 | 24.05 | 1.0264 | 331.24 | 340 | 8.7597 | Yes | 0.9998 | 1 |
| SB26-033 | Q26-00367 | 2026-05-14 12:51 | TB-02 | B | 322 | 25 | 1 | 322 | 322 | 0 | Yes | 1.0001 | 1 |
| SB26-037 | Q26-00404 | 2026-06-03 13:27 | TB-03 | B | 312 | 24.05 | 1.0264 | 303.962 | 312 | 8.0383 | Yes | 1 | 1 |
| SB26-046 | Q26-00451 | 2026-06-24 13:54 | TB-03 | B | 335 | 24.05 | 1.0264 | 326.369 | 335 | 8.6308 | Yes | 0.9999 | 1 |
| SB26-050 | Q26-00488 | 2026-07-15 11:07 | TB-03 | C | 310 | 23.1 | 1.0536 | 294.232 | 310 | 15.7677 | No | 0.9999 | 1 |
| SB26-055 | Q26-00529 | 2026-08-05 11:50 | TB-03 | C | 335 | 23.1 | 1.0536 | 317.961 | 335 | 17.0393 | Yes | 0.9998 | 1 |
| SB26-062 | Q26-00575 | 2026-08-26 12:01 | TB-03 | C | 313 | 23.1 | 1.0536 | 297.08 | 313 | 15.9203 | No | 0.9998 | 1 |
| SB26-065 | Q26-00608 | 2026-09-16 10:56 | TB-02 | C | 309.2 | 25 | 1 | 309.2 | 309 | -0.2 | Yes | 1 | 1 |
| SB26-073 | Q26-00659 | 2026-10-14 14:59 | TB-03 | C | 305 | 23.1 | 1.0536 | 289.487 | 305 | 15.5134 | No | 0.9997 | 1 |
| SB26-076 | Q26-00697 | 2026-11-05 11:41 | TB-03 | D | 333 | 25 | 1 | 333 | 333 | 0 | Yes | 1 | 1 |
| Lots below 300 at release |   |   |   |   |   |   |   | 3 |   |   |   |   |   |
| Certificates wrong because of the bath |   |   |   |   |   |   |   | 7 |   |   |   |   |   |
| Mean, first four lots (blend target 340) |   |   |   |   |   |   |   | 342.3 |   |   |   |   |   |
| Mean, next nine lots (SB26-025 to SB26-073) |   |   |   |   |   |   |   | 310.17 |   |   |   |   |   |
| Lowest and highest of those nine |   |   |   |   |   |   |   | 289.487 | 331.24 |   |   |   |   |
| Two shorter corrections proposed during the investigation, and why neither is used |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Corrected (this report) | Take 1.9 °C off every TB-03 result since Oct 2025 | Error of that |   | Take the silicone error off instead | Error of that |   |   |   |   |   |   |   |
| SB26-005 | 343.2 | 325.744 | -17.4564 |   | 343.2 | 0 |   |   |   |   |   |   |   |
| SB26-007 | 347 | 347 | 0 |   | 347 | 0 |   |   |   |   |   |   |   |
| SB26-014 | 337.8 | 320.618 | -17.1817 |   | 337.8 | 0 |   |   |   |   |   |   |   |
| SB26-019 | 341.2 | 341.2 | 0 |   | 341.2 | 0 |   |   |   |   |   |   |   |
| SB26-025 | 331.24 | 322.706 | -8.534 |   | 333.904 | 2.6637 |   |   |   |   |   |   |   |
| SB26-033 | 322 | 322 | 0 |   | 322 | 0 |   |   |   |   |   |   |   |
| SB26-037 | 303.962 | 296.131 | -7.8312 |   | 306.406 | 2.4444 |   |   |   |   |   |   |   |
| SB26-046 | 326.369 | 317.961 | -8.4085 |   | 328.994 | 2.6246 |   |   |   |   |   |   |   |
| SB26-050 | 294.232 | 294.232 | 0 |   | 299.077 | 4.8452 |   |   |   |   |   |   |   |
| SB26-055 | 317.961 | 317.961 | 0 |   | 323.197 | 5.2359 |   |   |   |   |   |   |   |
| SB26-062 | 297.08 | 297.08 | 0 |   | 301.972 | 4.8921 |   |   |   |   |   |   |   |
| SB26-065 | 309.2 | 309.2 | 0 |   | 309.2 | 0 |   |   |   |   |   |   |   |
| SB26-073 | 289.487 | 289.487 | 0 |   | 294.254 | 4.767 |   |   |   |   |   |   |   |
| SB26-076 | 333 | 333 | 0 |   | 333 | 0 |   |   |   |   |   |   |   |

**Sheet: Calc\_Stability**

| STB-2404 corrected for the bath, storage rate and 24-month test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Results and dates from STB-2404 Interim Report 3. Results from January 2026 on were traced to LIMS for the bath used. Excel fits are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Months | Reported mPa·s | Test date | Bath (LIMS) | LIMS result | Period | Bath factor | Corrected mPa·s | ln(corrected) | Used in Interim 3 trend? | Fitted, corrected | Residual % | x used | y used |
| SB24-118 | 0 | 378 | 2024-12-10 | not in file |   | A | 1 | 378 | 5.9349 | Yes | 378.321 | -0.0008 | 0 | 378 |
| SB24-118 | 3 | 369.4 | 2025-03-10 | not in file |   | A | 1 | 369.4 | 5.9119 | Yes | 368.243 | 0.0031 | 3 | 369.4 |
| SB24-118 | 6 | 357.1 | 2025-06-10 | not in file |   | A | 1 | 357.1 | 5.878 | Yes | 358.433 | -0.0037 | 6 | 357.1 |
| SB24-118 | 9 | 350.3 | 2025-09-10 | not in file |   | A | 1 | 350.3 | 5.8588 | Yes | 348.885 | 0.0041 | 9 | 350.3 |
| SB24-118 | 12 | 338.6 | 2025-12-10 | not in file |   | A | 1 | 338.6 | 5.8248 | Yes | 339.59 | -0.0029 | 12 | 338.6 |
| SB24-118 | 15 | 331.2 | 2026-03-10 | TB-03 | 331.2 | A | 1 | 331.2 | 5.8027 | Yes | 330.544 | 0.002 | 15 | 331.2 |
| SB24-118 | 18 | 321.2 | 2026-06-10 | TB-02 | 321.2 | B | 1 | 321.2 | 5.7721 | No | 321.738 | -0.0017 | 0 | 366.7 |
| SB25-007 | 0 | 366.7 | 2025-01-21 | not in file |   | A | 1 | 366.7 | 5.9045 | Yes | 366.1 | 0.0016 | 3 | 355.2 |
| SB25-007 | 3 | 355.2 | 2025-04-21 | not in file |   | A | 1 | 355.2 | 5.8727 | Yes | 356.347 | -0.0032 | 6 | 348.1 |
| SB25-007 | 6 | 348.1 | 2025-07-21 | not in file |   | A | 1 | 348.1 | 5.8525 | Yes | 346.854 | 0.0036 | 9 | 336.2 |
| SB25-007 | 9 | 336.2 | 2025-10-21 | not in file |   | A | 1 | 336.2 | 5.8177 | Yes | 337.614 | -0.0042 | 12 | 329.2 |
| SB25-007 | 12 | 329.2 | 2026-01-21 | TB-02 | 329.2 | A | 1 | 329.2 | 5.7967 | Yes | 328.62 | 0.0018 | 15 | 327.5 |
| SB25-007 | 15 | 327.5 | 2026-04-21 | TB-03 | 327.5 | B | 1.0264 | 319.062 | 5.7654 | Yes | 319.866 | -0.0025 | 18 | 329 |
| SB25-007 | 18 | 329 | 2026-07-21 | TB-03 | 329 | C | 1.0536 | 312.266 | 5.7439 | Yes | 311.345 | 0.003 | 0 | 370.3 |
| SB25-015 | 0 | 370.3 | 2025-02-18 | not in file |   | A | 1 | 370.3 | 5.9143 | Yes | 370.977 | -0.0018 | 3 | 362.6 |
| SB25-015 | 3 | 362.6 | 2025-05-19 | not in file |   | A | 1 | 362.6 | 5.8933 | Yes | 361.094 | 0.0042 | 6 | 351.8 |
| SB25-015 | 6 | 351.8 | 2025-08-18 | not in file |   | A | 1 | 351.8 | 5.8631 | Yes | 351.475 | 0.0009 | 9 | 341.1 |
| SB25-015 | 9 | 341.1 | 2025-11-18 | not in file |   | A | 1 | 341.1 | 5.8322 | Yes | 342.112 | -0.003 | 12 | 332 |
| SB25-015 | 12 | 332 | 2026-02-18 | TB-03 | 332 | A | 1 | 332 | 5.8051 | Yes | 332.998 | -0.003 | 15 | 333 |
| SB25-015 | 15 | 333 | 2026-05-18 | TB-03 | 333 | B | 1.0264 | 324.421 | 5.782 | Yes | 324.127 | 0.0009 | 18 | 333 |
| SB25-015 | 18 | 333 | 2026-08-18 | TB-03 | 333 | C | 1.0536 | 316.062 | 5.7559 | Yes | 315.493 | 0.0018 |   |   |
| Interim Report 3 fit repeated: one straight line, 20 results as reported (SB24-118 18 M left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slope per month |   | -2.5314 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted mean at 24 months |   | 307.904 |   |   |   |   |   |   |   |   |   |   |   |   |
| One-sided 95 % lower bound, 24 months |   | 301.258 | Interim Report 3 states −2.53, 307.9 and 301.3 |   |   |   |   |   |   |   |   |   |   |   |
| Same method, 21 corrected results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slope per month |   | -3.0899 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fitted mean at 24 months |   | 297.024 |   |   |   |   |   |   |   |   |   |   |   |   |
| One-sided 95 % lower bound, 24 months |   | 291.915 | Below 300 |   |   |   |   |   |   |   |   |   |   |   |
| Storage rate: ln(viscosity) against months, one slope, separate start for each lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sxx within lots |   | 756 |   |   |   |   |   |   |   |   |   |   |   |   |
| Sxy within lots |   | -6.8042 |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual SD (ln units) |   | 0.0031 |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss per month, k |   | 0.009 |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard error of k |   | 0.0001 |   |   |   |   |   |   |   |   |   |   |   |   |
| Upper 95 % limit of k (one-sided) |   | 0.0092 |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss in 12 months |   | 0.1024 |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss in 24 months |   | 0.1943 |   |   |   |   |   |   |   |   |   |   |   |   |
| Predicted 24-month results (a forward test of this report) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Pull due | Predicted mPa·s | Low (−2.2 %) | High (+2.2 %) |   |   |   |   |   |   |   |   |   |   |
| SB24-118 | 2026-12-10 | 304.825 | 298.119 | 311.531 |   |   |   |   |   |   |   |   |   |   |
| SB25-007 | 2027-01-21 | 294.978 | 288.489 | 301.468 |   |   |   |   |   |   |   |   |   |   |
| SB25-015 | 2027-02-18 | 298.908 | 292.332 | 305.484 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc\_Reconciliation**

| Lot by lot: certificate to Corvane result, and certificate to retain result |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step is a separate calculation. Steps add up exactly; the check columns must read 0.0. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Certificate to Corvane November result (mPa·s) |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Certificate | 1 Rounding on certificate | 2 Cold bath | At release, corrected | Months, release to Corvane test | 3 Normal loss at 25 °C | Expected at Corvane | 4 Warm store OM-2 (includes residual) | 5 Not explained (CB-1) | Corvane result | Not explained, % | Check |
| SB26-005 | 343 | 0.2 | 0 | 343.2 | 10.0205 | -29.5974 | 313.603 | 0 | -1.6026 | 312 | -0.0051 | 0 |
| SB26-007 | 347 | 0 | 0 | 347 | 9.1663 | -27.478 | 319.522 | 0 | 1.478 | 321 | 0.0046 | 0 |
| SB26-014 | 338 | -0.2 | 0 | 337.8 | 8.4107 | -24.6269 | 313.173 | 0 | -0.6731 | 312.5 | -0.0021 | 0 |
| SB26-019 | 341 | 0.2 | 0 | 341.2 | 7.5565 | -22.4334 | 318.767 | 0 | 1.7334 | 320.5 | 0.0054 | 0 |
| SB26-025 | 340 | 0 | -8.7597 | 331.24 | 6.8337 | -19.7589 | 311.481 | -20.4814 | 0 | 291 |   | 0 |
| SB26-033 | 322 | 0 | 0 | 322 | 6.1437 | -17.3216 | 304.678 | 0 | 0.8216 | 305.5 | 0.0027 | 0 |
| SB26-037 | 312 | 0 | -8.0383 | 303.962 | 5.4867 | -14.6453 | 289.316 | 0 | -0.8164 | 288.5 | -0.0028 | 0 |
| SB26-046 | 335 | 0 | -8.6308 | 326.369 | 4.7967 | -13.79 | 312.579 | 0 | 1.4208 | 314 | 0.0045 | 0 |
| SB26-050 | 310 | 0 | -15.7677 | 294.232 | 4.1068 | -10.6768 | 283.555 | 0 | -1.0555 | 282.5 | -0.0037 | 0 |
| SB26-055 | 335 | 0 | -17.0393 | 317.961 | 3.4168 | -9.6292 | 308.332 | -13.3315 | 0 | 295 |   | 0 |
| SB26-062 | 313 | 0 | -15.9203 | 297.08 | 2.7598 | -7.2881 | 289.792 | 0 | 0.7084 | 290.5 | 0.0024 | 0 |
| SB26-065 | 309 | 0.2 | 0 | 309.2 | 2.0698 | -5.7067 | 303.493 | 0 | -0.9933 | 302.5 | -0.0033 | 0 |
| SB26-073 | 305 | 0 | -15.5134 | 289.487 | 1.1499 | -2.9805 | 286.506 | 0 | -0.5061 | 286 | -0.0018 | 0 |
| SB26-076 | 333 | 0 | 0 | 333 | 0.4271 | -1.2776 | 331.722 | 0 | 1.2776 | 333 | 0.0039 | 0 |
| Mean | 327.357 | 0.0286 | -6.405 | 320.981 | 5.1675 | -14.8007 | 306.18 | -2.4152 | 0.1281 | 303.893 |   |   |
| Largest \|5\|, CB-1 lots |   |   |   |   |   |   |   |   | 1.7334 |   |   |   |
| B. Retain results: moisture correction and comparison (mPa·s) |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Retain, as reported | LOD used % (certificate) | LOD found % (25 Nov) | True conc. % w/v | Moisture effect | Retain, corrected | Expected from release | Not explained | Not explained, % | Corvane result | Retain corrected − Corvane |   |
| SB26-005 | 294.3 | 11.6 | 13.7 | 0.976 | -19.9189 | 314.219 | 312.954 | 1.2648 | 0.004 | 312 | 2.2189 |   |
| SB26-007 | 298.3 | 12.1 | 14.1 | 0.9775 | -18.9417 | 317.242 | 318.861 | -1.6196 | -0.0051 | 321 | -3.7583 |   |
| SB26-014 | 293.8 | 11.9 | 14 | 0.9761 | -19.8144 | 313.614 | 312.526 | 1.0888 | 0.0035 | 312.5 | 1.1144 |   |
| SB26-019 | 299.3 | 12.4 | 14.3 | 0.9785 | -18.1294 | 317.429 | 318.108 | -0.6781 | -0.0021 | 320.5 | -3.0706 |   |
| SB26-025 | 293.3 | 11.4 | 13.4 | 0.9771 | -18.9095 | 312.209 | 310.837 | 1.3721 | 0.0044 | 291 | 21.2095 |   |
| SB26-033 | 286.3 | 12 | 13.8 | 0.9794 | -16.5471 | 302.847 | 304.138 | -1.2912 | -0.0042 | 305.5 | -2.6529 |   |
| SB26-037 | 273.5 | 11.7 | 13.5 | 0.9793 | -15.8759 | 289.376 | 288.803 | 0.5724 | 0.002 | 288.5 | 0.8759 |   |
| SB26-046 | 295.3 | 12.2 | 13.9 | 0.9808 | -15.8396 | 311.14 | 311.933 | -0.7933 | -0.0025 | 314 | -2.8604 |   |
| SB26-050 | 268.8 | 11.5 | 13.2 | 0.9808 | -14.454 | 283.254 | 282.969 | 0.2849 | 0.001 | 282.5 | 0.754 |   |
| SB26-055 | 292 | 12.3 | 13.8 | 0.9824 | -14.3657 | 306.366 | 307.694 | -1.3283 | -0.0043 | 295 | 11.3657 |   |
| SB26-062 | 275.5 | 11.8 | 13.3 | 0.9831 | -13.0089 | 288.509 | 289.278 | -0.769 | -0.0027 | 290.5 | -1.9911 |   |
| SB26-065 | 292.5 | 12.5 | 13.8 | 0.9852 | -11.975 | 304.475 | 302.955 | 1.5197 | 0.005 | 302.5 | 1.975 |   |
| SB26-073 | 277.3 | 11.9 | 13 | 0.9872 | -9.8372 | 287.137 | 285.998 | 1.139 | 0.004 | 286 | 1.1372 |   |
| SB26-076 | 324.5 | 12.1 | 12.7 | 0.9933 | -5.9599 | 330.46 | 331.134 | -0.6745 | -0.002 | 333 | -2.5401 |   |
| Below 300 | 13 |   |   |   |   | 4 |   | 1.6196 |   | 6 |   |   |
| C. Storage rate seen in the stock itself: ln(release ÷ Corvane result) ÷ months |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Store | Rate per month |   |   |   |   |   |   |   |   |   |   |
| SB26-005 | CB-1 | 0.0095 |   |   |   |   |   |   |   |   |   |   |
| SB26-007 | CB-1 | 0.0085 |   |   |   |   |   |   |   |   |   |   |
| SB26-014 | CB-1 | 0.0093 |   |   |   |   |   |   |   |   |   |   |
| SB26-019 | CB-1 | 0.0083 |   |   |   |   |   |   |   |   |   |   |
| SB26-025 | OM-2 | 0.019 |   |   |   |   |   |   |   |   |   |   |
| SB26-033 | CB-1 | 0.0086 |   |   |   |   |   |   |   |   |   |   |
| SB26-037 | CB-1 | 0.0095 |   |   |   |   |   |   |   |   |   |   |
| SB26-046 | CB-1 | 0.0081 |   |   |   |   |   |   |   |   |   |   |
| SB26-050 | CB-1 | 0.0099 |   |   |   |   |   |   |   |   |   |   |
| SB26-055 | OM-2 | 0.0219 |   |   |   |   |   |   |   |   |   |   |
| SB26-062 | CB-1 | 0.0081 |   |   |   |   |   |   |   |   |   |   |
| SB26-065 | CB-1 | 0.0106 |   |   |   |   |   |   |   |   |   |   |
| SB26-073 | CB-1 | 0.0105 |   |   |   |   |   |   |   |   |   |   |
| Mean, CB-1 lots |   | 0.0092 |   |   |   |   |   |   |   |   |   |   |
| SB26-076 left out: 13 days is too short to give a rate. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc\_Stock\_17Dec**

| Stock on hand: viscosity on 17 December 2026 and recommendation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Best estimate = Corvane November result carried forward at k\_mo. Lower limit = same with one-sided 95 % allowance for one result (1.645 × 1.1 %) and k\_up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Store | On hand kg | Corvane result | Test date | 17 Dec, best estimate | 17 Dec, lower 95 % limit | 17 Dec, from release | 17 Dec, from retain | Best estimate reaches 300 | Lower limit reaches 300 | 12 months from manufacture | Retest date on certificate | Use by | Recommendation | Viscosity on use-by date (best estimate) |
| SB26-005 | CB-1 | 0 | 312 | 2026-11-16 | 309.153 | 303.499 | 310.741 | 311.997 | 2027-03-28 | 2027-01-24 | 2027-01-11 | 2027-01-11 | none | No stock held |   |
| SB26-007 | CB-1 | 225 | 321 | 2026-11-16 | 318.071 | 312.254 | 316.606 | 314.998 | 2027-07-02 | 2027-04-28 | 2027-02-03 | 2027-02-03 | 2027-02-03 | Use | 313.588 |
| SB26-014 | CB-1 | 450 | 312.5 | 2026-11-16 | 309.649 | 303.986 | 310.316 | 311.397 | 2027-04-03 | 2027-01-29 | 2027-02-26 | 2027-02-26 | 2027-01-29 | Use | 305.736 |
| SB26-019 | CB-1 | 675 | 320.5 | 2026-11-16 | 317.576 | 311.768 | 315.858 | 315.185 | 2027-06-27 | 2027-04-23 | 2027-03-27 | 2027-03-27 | 2027-03-27 | Use | 308.322 |
| SB26-025 | OM-2 | 675 | 291 | 2026-11-16 | 288.345 | 283.071 | 308.639 | 310.002 | already below | already below | 2027-04-15 | 2027-04-15 | none | Reject |   |
| SB26-033 | CB-1 | 675 | 305.5 | 2026-11-17 | 302.802 | 297.266 | 301.988 | 300.705 | 2027-01-17 | already below | 2027-05-07 | 2027-05-07 | none | Hold |   |
| SB26-037 | CB-1 | 225 | 288.5 | 2026-11-17 | 285.952 | 280.724 | 286.761 | 287.33 | already below | already below | 2027-05-28 | 2027-05-28 | none | Reject |   |
| SB26-046 | CB-1 | 675 | 314 | 2026-11-17 | 311.227 | 305.537 | 309.819 | 309.031 | 2027-04-20 | 2027-02-15 | 2027-06-16 | 2027-06-16 | 2027-02-15 | Use | 305.754 |
| SB26-050 | CB-1 | 450 | 282.5 | 2026-11-17 | 280.005 | 274.886 | 281.051 | 281.334 | already below | already below | 2027-07-09 | 2027-07-09 | none | Reject |   |
| SB26-055 | OM-2 | 900 | 295 | 2026-11-17 | 292.395 | 287.049 | 305.608 | 304.289 | already below | already below | 2027-07-30 | 2027-07-30 | none | Reject |   |
| SB26-062 | CB-1 | 450 | 290.5 | 2026-11-18 | 288.02 | 282.756 | 287.317 | 286.553 | already below | already below | 2027-08-20 | 2027-08-20 | none | Reject |   |
| SB26-065 | CB-1 | 900 | 302.5 | 2026-11-18 | 299.917 | 294.436 | 300.902 | 302.411 | 2026-12-16 | already below | 2027-09-11 | 2028-09-11 | none | Reject |   |
| SB26-073 | CB-1 | 900 | 286 | 2026-11-18 | 283.558 | 278.376 | 284.06 | 285.191 | already below | already below | 2027-10-09 | 2028-10-09 | none | Reject |   |
| SB26-076 | CB-1 | 900 | 333 | 2026-11-18 | 330.157 | 324.123 | 328.89 | 328.22 | 2027-11-05 | 2027-08-30 | 2027-10-29 | 2028-10-29 | 2027-08-30 | Use | 306.087 |
| Kilograms by recommendation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use |   | 2925 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hold |   | 675 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reject |   | 4500 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total |   | 8100 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SB26-065 and SB26-033: date the best estimate reaches 300, by each of the three measurements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | From Corvane result | From release | From retain |   |   |   |   |   |   |   |   |   |   |   |   |
| SB26-065 | 2026-12-16 | 2026-12-27 | 2027-01-13 |   |   |   |   |   |   |   |   |   |   |   |   |
| SB26-033 | 2027-01-17 | 2027-01-08 | 2026-12-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean of three fresh preparations needed on the day of test to clear SB26-033 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Needed mean |   | 303.167 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Warm-store lots: 17 December if the loss continued at the rate seen in OM-2 (Calc\_Issues, section B) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SB26-025 |   | 285.259 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SB26-055 |   | 288.211 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc\_Issues**

| Viscosity of the alginate on the day it was issued to each batch |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Main figure = corrected release result carried forward at k\_mo. Cross-check = Corvane November result carried back. GR26-083 came from the warm store and is worked separately in section B. |   |   |   |   |   |   |   |   |   |   |
| Finished batch | Alginate lot | Issued | Issued kg | From | Batch status | Months since release test | Viscosity on issue | Cross-check from November | Difference | Against 300 |
| GR26-019 | SB26-005 | 2026-02-17 | 225 | CB-1 | Released | 1.0842 | 339.867 | 338.131 | 1.7368 | Met |
| GR26-023 | SB26-005 | 2026-03-03 | 225 | CB-1 | Released | 1.5441 | 338.463 | 336.734 | 1.7296 | Met |
| GR26-029 | SB26-005 | 2026-03-24 | 225 | CB-1 | Released | 2.2341 | 336.368 | 334.649 | 1.7189 | Met |
| GR26-033 | SB26-005 | 2026-04-07 | 225 | CB-1 | Released | 2.694 | 334.978 | 333.267 | 1.7118 | Met |
| GR26-037 | SB26-007 | 2026-04-21 | 225 | CB-1 | Released | 2.2998 | 339.891 | 341.464 | -1.5723 | Met |
| GR26-041 | SB26-007 | 2026-05-05 | 225 | CB-1 | Released | 2.7598 | 338.487 | 340.053 | -1.5658 | Met |
| GR26-045 | SB26-007 | 2026-05-19 | 225 | CB-1 | Released | 3.2197 | 337.089 | 338.648 | -1.5593 | Met |
| GR26-051 | SB26-014 | 2026-06-09 | 225 | CB-1 | Released | 3.154 | 328.346 | 327.64 | 0.7058 | Met |
| GR26-055 | SB26-014 | 2026-06-23 | 225 | CB-1 | Released | 3.614 | 326.989 | 326.286 | 0.7028 | Met |
| GR26-059 | SB26-019 | 2026-07-07 | 225 | CB-1 | Released | 3.2197 | 331.455 | 333.257 | -1.8024 | Met |
| GR26-061 | SB26-037 | 2026-07-14 | 225 | CB-1 | Released | 1.347 | 300.299 | 299.452 | 0.8474 | At the limit |
| GR26-067 | SB26-037 | 2026-08-04 | 225 | CB-1 | Released | 2.037 | 298.44 | 297.598 | 0.8421 | Below 300 |
| GR26-071 | SB26-037 | 2026-08-18 | 225 | CB-1 | Released | 2.4969 | 297.207 | 296.368 | 0.8386 | Below 300 |
| GR26-075 | SB26-050 | 2026-09-01 | 225 | CB-1 | Released | 1.577 | 290.086 | 289.006 | 1.0798 | Below 300 |
| GR26-079 | SB26-050 | 2026-09-15 | 225 | CB-1 | Released | 2.037 | 288.887 | 287.812 | 1.0753 | Below 300 |
| GR26-083 | SB26-025 | 2026-09-29 | 225 | OM-2 | Released | 5.2567 | 300.117 | 295.16 | 4.9577 | At the limit |
| GR26-085 | SB26-062 | 2026-10-06 | 225 | CB-1 | On hold | 1.347 | 293.5 | 294.217 | -0.7175 | Below 300 |
| GR26-089 | SB26-062 | 2026-10-20 | 225 | CB-1 | On hold | 1.807 | 292.287 | 293.002 | -0.7145 | Below 300 |
| GR26-091 | SB26-033 | 2026-10-27 | 225 | CB-1 | On hold | 5.4538 | 306.576 | 307.403 | -0.8268 | Met |
| GR26-093 | SB26-046 | 2026-11-03 | 225 | CB-1 | On hold | 4.3368 | 313.876 | 315.303 | -1.4267 | Met |
| Largest difference, CB-1 issues |   |   |   |   |   |   |   |   | 1.8024 |   |
| Met |   |   | 12 |   |   |   |   |   |   |   |
| At the limit |   |   | 2 |   |   |   |   |   |   |   |
| Below 300 |   |   | 6 |   |   |   |   |   |   |   |
| B. Lots stored in OM-2: rate seen there, and GR26-083 |   |   |   |   |   |   |   |   |   |   |
| Lot |   | Rate per month | Viscosity on receipt | Months in OM-2 to test |   |   |   |   |   |   |
| Receipt and test dates from Src\_Corvane. Loss before receipt taken at k\_mo. |   |   |   |   |   |   |   |   |   |   |
| SB26-025 |   | 0.0196 | 330.067 | 6.4394 |   |   |   |   |   |   |
| SB26-055 |   | 0.0236 | 316.834 | 3.0226 |   |   |   |   |   |   |
| GR26-083, issued from OM-2 |   |   |   |   |   |   |   |   |   |   |
| Best estimate, steady rate |   | 300.117 | Receipt value carried forward at the rate seen for SB26-025 |   |   |   |   |   |   |   |
| Low case |   | 295.16 | November result carried back at the 25 °C rate (all the extra loss before 29 September) |   |   |   |   |   |   |   |
| High case |   | 302.046 | November result carried back at the faster rate seen for SB26-055 |   |   |   |   |   |   |   |

**Sheet: Calc\_Retest**

| Does the retest date stand? Each lot at 12 and 24 months from manufacture |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Release result carried forward at k\_mo. The minimum release values show what a 12- or 24-month date would need. |   |   |   |   |   |   |   |   |
| Lot | Manufactured | Viscosity test | Release, corrected | At 12 months | At 24 months | Retest date on certificate | Months from mfg on certificate | Best estimate reaches 300 (from release) |
| SB26-005 | 2026-01-11 | 2026-01-15 | 343.2 | 308.452 | 276.895 | 2027-01-11 | 12 | 2027-04-14 |
| SB26-007 | 2026-02-03 | 2026-02-10 | 347 | 312.144 | 280.209 | 2027-02-03 | 12 | 2027-06-17 |
| SB26-014 | 2026-02-26 | 2026-03-05 | 337.8 | 303.869 | 272.78 | 2027-02-26 | 12 | 2027-04-10 |
| SB26-019 | 2026-03-27 | 2026-03-31 | 341.2 | 306.655 | 275.2 | 2027-03-27 | 12 | 2027-06-09 |
| SB26-025 | 2026-04-15 | 2026-04-22 | 331.24 | 297.968 | 267.404 | 2027-04-15 | 12 | 2027-03-23 |
| SB26-033 | 2026-05-07 | 2026-05-14 | 322 | 289.656 | 259.945 | 2027-05-07 | 12 | 2027-01-08 |
| SB26-037 | 2026-05-28 | 2026-06-03 | 303.962 | 273.349 | 245.31 | 2027-05-28 | 12 | 2026-07-17 |
| SB26-046 | 2026-06-16 | 2026-06-24 | 326.369 | 293.673 | 263.55 | 2027-06-16 | 12 | 2027-04-04 |
| SB26-050 | 2026-07-09 | 2026-07-15 | 294.232 | 264.599 | 237.458 | 2027-07-09 | 12 | below at release |
| SB26-055 | 2026-07-30 | 2026-08-05 | 317.961 | 285.938 | 256.608 | 2027-07-30 | 12 | 2027-02-17 |
| SB26-062 | 2026-08-20 | 2026-08-26 | 297.08 | 267.16 | 239.756 | 2027-08-20 | 12 | below at release |
| SB26-065 | 2026-09-11 | 2026-09-16 | 309.2 | 277.977 | 249.464 | 2028-09-11 | 24 | 2026-12-27 |
| SB26-073 | 2026-10-09 | 2026-10-14 | 289.487 | 260.254 | 233.559 | 2028-10-09 | 24 | below at release |
| SB26-076 | 2026-10-29 | 2026-11-05 | 333 | 299.551 | 268.825 | 2028-10-29 | 24 | 2027-10-23 |
| Lots at or above 300 |   |   | 11 | 4 | 0 |   |   |   |
| Release viscosity needed to stay at or above 300 |   |   |   |   |   |   |   |   |
| Retest period, months | Best estimate | With 95 % allowance |   |   |   |   |   |   |
| 6 | 316.646 | 322.858 |   |   |   |   |   |   |
| 9 | 325.312 | 331.888 |   |   |   |   |   |   |
| 12 | 334.215 | 341.17 |   |   |   |   |   |   |
| 18 | 352.759 | 360.522 |   |   |   |   |   |   |
| 24 | 372.332 | 380.971 |   |   |   |   |   |   |
| Lots meeting the 12-month value with allowance |   |   | 3 |   |   |   |   |   |
| A lot made exactly on the 340 target, at 12 and 24 months |   |   |   | 305.193 | 273.949 |   |   |   |
| A lot made exactly on the old 370 target, at 12 and 24 months |   |   |   | 332.121 | 298.121 |   |   |   |

**Sheet: Checks**

| Cross-checks between records |   |   |   |
|---|---|---|---|
| Every line should read OK. |   |   |   |
| Check | Value | Expected | Result |
| LIMS release results rounded = certificate values, lots that differ | 0 | 0 | OK |
| Register certificate values = values on Corvane sheet, lots that differ | 0 | 0 | OK |
| Reconciliation steps add up, largest error | 0 | 0 | OK |
| Shipped − issued = on hand, lots that differ | 0 | 0 | OK |
| Stock by recommendation = stock on Corvane sheet (kg) | 8100 | 8100 | OK |
| Stability results in report = LIMS, 2026 pulls that differ | 0 | 0 | OK |
| Interim 3 lower bound repeated | 301.3 | 301.3 | OK |
| Display 25.0 − sensor error − CAL OFFSET = Mesa Ridge as found (25.00 − 0.95 − 0.95) | 23.1 | 23.1 | OK |
| Period B bath temperature: silicone check against DT-07 | 24.0478 | 24.05 | OK |
| Period C bath temperature: silicone check against Mesa Ridge | 23.1121 | 23.1 | OK |
| Release solutions made to 1.00 % w/v, largest departure | 0.0003 | 0 | OK |
| False alarms of proposed limits: TB-02 all year, TB-03 periods A and D | 0 | 0 | OK |

**Sheet: Src\_LIMS\_MVC**

| Source: LIMS export, every ALG-MVC viscosity and LOD record, Jan to Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied as exported. CSV row = line in LIMS\_Export\_QC\_Jan-Nov\_2026.csv. Records for other materials are left out (QA-CDH-07, 6.3). Analysts are coded; Silver Strand QA holds the key. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSV row | SampleNo | TestDate | Time | Test | Material | Lot | SampleType | Bath | Display °C | Viscometer | Spindle | rpm | LOD used % | Sample mass g | Vol mL |
| 19 | Q26-00135 | 2026-01-14 | 16:21 | LOD | ALG-MVC | SB26-005 | Release |   |   |   |   |   |   |   |   |
| 22 | Q26-00138 | 2026-01-15 | 15:49 | VISC | ALG-MVC | SB26-005 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.6 | 5.6553 | 500 |
| 25 | Q26-00141 | 2026-01-20 | 15:16 | LOD | ALG-MVC | SB25-007 | STB-2404 12M 25/60 |   |   |   |   |   |   |   |   |
| 29 | Q26-00145 | 2026-01-21 | 13:15 | VISC | ALG-MVC | SB25-007 | STB-2404 12M 25/60 | TB-02 | 25 | VM-1 | S62 | 60 | 12.1 | 5.6883 | 500 |
| 58 | Q26-00174 | 2026-02-09 | 13:08 | LOD | ALG-MVC | SB26-007 | Release |   |   |   |   |   |   |   |   |
| 61 | Q26-00177 | 2026-02-10 | 11:15 | VISC | ALG-MVC | SB26-007 | Release | TB-02 | 25 | VM-1 | S62 | 60 | 12.1 | 5.6874 | 500 |
| 74 | Q26-00190 | 2026-02-17 | 13:49 | LOD | ALG-MVC | SB25-015 | STB-2404 12M 25/60 |   |   |   |   |   |   |   |   |
| 76 | Q26-00192 | 2026-02-18 | 14:02 | VISC | ALG-MVC | SB25-015 | STB-2404 12M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.2 | 5.6933 | 500 |
| 107 | Q26-00223 | 2026-03-04 | 14:49 | LOD | ALG-MVC | SB26-014 | Release |   |   |   |   |   |   |   |   |
| 110 | Q26-00226 | 2026-03-05 | 14:40 | VISC | ALG-MVC | SB26-014 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.9 | 5.6747 | 500 |
| 114 | Q26-00230 | 2026-03-09 | 14:05 | LOD | ALG-MVC | SB24-118 | STB-2404 15M 25/60 |   |   |   |   |   |   |   |   |
| 117 | Q26-00233 | 2026-03-10 | 11:22 | VISC | ALG-MVC | SB24-118 | STB-2404 15M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.5 | 5.7147 | 500 |
| 155 | Q26-00271 | 2026-03-30 | 16:21 | LOD | ALG-MVC | SB26-019 | Release |   |   |   |   |   |   |   |   |
| 158 | Q26-00274 | 2026-03-31 | 13:31 | VISC | ALG-MVC | SB26-019 | Release | TB-02 | 25 | VM-1 | S62 | 60 | 12.4 | 5.7086 | 500 |
| 194 | Q26-00310 | 2026-04-20 | 13:18 | LOD | ALG-MVC | SB25-007 | STB-2404 15M 25/60 |   |   |   |   |   |   |   |   |
| 197 | Q26-00313 | 2026-04-21 | 14:01 | VISC | ALG-MVC | SB25-007 | STB-2404 15M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.3 | 5.7018 | 500 |
| 198 | Q26-00314 | 2026-04-21 | 15:21 | LOD | ALG-MVC | SB26-025 | Release |   |   |   |   |   |   |   |   |
| 202 | Q26-00318 | 2026-04-22 | 15:23 | VISC | ALG-MVC | SB26-025 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.4 | 5.6421 | 500 |
| 248 | Q26-00364 | 2026-05-13 | 14:02 | LOD | ALG-MVC | SB26-033 | Release |   |   |   |   |   |   |   |   |
| 251 | Q26-00367 | 2026-05-14 | 12:51 | VISC | ALG-MVC | SB26-033 | Release | TB-02 | 25 | VM-1 | S62 | 60 | 12 | 5.6824 | 500 |
| 254 | Q26-00370 | 2026-05-15 | 13:27 | LOD | ALG-MVC | SB25-015 | STB-2404 15M 25/60 |   |   |   |   |   |   |   |   |
| 258 | Q26-00374 | 2026-05-18 | 10:04 | VISC | ALG-MVC | SB25-015 | STB-2404 15M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.2 | 5.6943 | 500 |
| 284 | Q26-00400 | 2026-06-02 | 15:20 | LOD | ALG-MVC | SB26-037 | Release |   |   |   |   |   |   |   |   |
| 288 | Q26-00404 | 2026-06-03 | 13:27 | VISC | ALG-MVC | SB26-037 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.7 | 5.6623 | 500 |
| 298 | Q26-00414 | 2026-06-09 | 14:18 | LOD | ALG-MVC | SB24-118 | STB-2404 18M 25/60 |   |   |   |   |   |   |   |   |
| 303 | Q26-00419 | 2026-06-10 | 10:57 | VISC | ALG-MVC | SB24-118 | STB-2404 18M 25/60 | TB-02 | 25 | VM-1 | S62 | 60 | 12.4 | 5.708 | 500 |
| 332 | Q26-00448 | 2026-06-23 | 14:59 | LOD | ALG-MVC | SB26-046 | Release |   |   |   |   |   |   |   |   |
| 335 | Q26-00451 | 2026-06-24 | 13:54 | VISC | ALG-MVC | SB26-046 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 12.2 | 5.694 | 500 |
| 369 | Q26-00485 | 2026-07-14 | 13:29 | LOD | ALG-MVC | SB26-050 | Release |   |   |   |   |   |   |   |   |
| 372 | Q26-00488 | 2026-07-15 | 11:07 | VISC | ALG-MVC | SB26-050 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.5 | 5.6489 | 500 |
| 383 | Q26-00499 | 2026-07-20 | 14:26 | LOD | ALG-MVC | SB25-007 | STB-2404 18M 25/60 |   |   |   |   |   |   |   |   |
| 385 | Q26-00501 | 2026-07-21 | 14:24 | VISC | ALG-MVC | SB25-007 | STB-2404 18M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.2 | 5.6926 | 500 |
| 410 | Q26-00526 | 2026-08-04 | 16:35 | LOD | ALG-MVC | SB26-055 | Release |   |   |   |   |   |   |   |   |
| 413 | Q26-00529 | 2026-08-05 | 11:50 | VISC | ALG-MVC | SB26-055 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 12.3 | 5.7003 | 500 |
| 435 | Q26-00551 | 2026-08-17 | 14:36 | LOD | ALG-MVC | SB25-015 | STB-2404 18M 25/60 |   |   |   |   |   |   |   |   |
| 438 | Q26-00554 | 2026-08-18 | 11:48 | VISC | ALG-MVC | SB25-015 | STB-2404 18M 25/60 | TB-03 | 25 | VM-2 | S62 | 60 | 12.3 | 5.7028 | 500 |
| 456 | Q26-00572 | 2026-08-25 | 13:58 | LOD | ALG-MVC | SB26-062 | Release |   |   |   |   |   |   |   |   |
| 459 | Q26-00575 | 2026-08-26 | 12:01 | VISC | ALG-MVC | SB26-062 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.8 | 5.6676 | 500 |
| 489 | Q26-00605 | 2026-09-15 | 15:30 | LOD | ALG-MVC | SB26-065 | Release |   |   |   |   |   |   |   |   |
| 492 | Q26-00608 | 2026-09-16 | 10:56 | VISC | ALG-MVC | SB26-065 | Release | TB-02 | 25 | VM-1 | S62 | 60 | 12.5 | 5.714 | 500 |
| 540 | Q26-00656 | 2026-10-13 | 14:33 | LOD | ALG-MVC | SB26-073 | Release |   |   |   |   |   |   |   |   |
| 543 | Q26-00659 | 2026-10-14 | 14:59 | VISC | ALG-MVC | SB26-073 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 11.9 | 5.6738 | 500 |
| 578 | Q26-00694 | 2026-11-04 | 15:04 | LOD | ALG-MVC | SB26-076 | Release |   |   |   |   |   |   |   |   |
| 581 | Q26-00697 | 2026-11-05 | 11:41 | VISC | ALG-MVC | SB26-076 | Release | TB-03 | 25 | VM-2 | S62 | 60 | 12.1 | 5.6885 | 500 |
| 611 | Q26-00727 | 2026-11-25 | 08:05 | LOD | ALG-MVC | SB26-025 | Retain |   |   |   |   |   |   |   |   |
| 612 | Q26-00728 | 2026-11-25 | 08:13 | LOD | ALG-MVC | SB26-005 | Retain |   |   |   |   |   |   |   |   |
| 613 | Q26-00729 | 2026-11-25 | 08:26 | LOD | ALG-MVC | SB26-007 | Retain |   |   |   |   |   |   |   |   |
| 615 | Q26-00731 | 2026-11-25 | 08:39 | LOD | ALG-MVC | SB26-014 | Retain |   |   |   |   |   |   |   |   |
| 616 | Q26-00732 | 2026-11-25 | 08:52 | LOD | ALG-MVC | SB26-019 | Retain |   |   |   |   |   |   |   |   |
| 617 | Q26-00733 | 2026-11-25 | 09:10 | LOD | ALG-MVC | SB26-055 | Retain |   |   |   |   |   |   |   |   |
| 618 | Q26-00734 | 2026-11-25 | 09:18 | LOD | ALG-MVC | SB26-033 | Retain |   |   |   |   |   |   |   |   |
| 619 | Q26-00735 | 2026-11-25 | 09:23 | LOD | ALG-MVC | SB26-062 | Retain |   |   |   |   |   |   |   |   |
| 620 | Q26-00736 | 2026-11-25 | 09:31 | LOD | ALG-MVC | SB26-037 | Retain |   |   |   |   |   |   |   |   |
| 621 | Q26-00737 | 2026-11-25 | 09:44 | LOD | ALG-MVC | SB26-046 | Retain |   |   |   |   |   |   |   |   |
| 622 | Q26-00738 | 2026-11-25 | 09:57 | LOD | ALG-MVC | SB26-050 | Retain |   |   |   |   |   |   |   |   |
| 623 | Q26-00739 | 2026-11-25 | 10:02 | LOD | ALG-MVC | SB26-076 | Retain |   |   |   |   |   |   |   |   |
| 624 | Q26-00740 | 2026-11-25 | 10:36 | LOD | ALG-MVC | SB26-065 | Retain |   |   |   |   |   |   |   |   |

… (1 more rows and more columns in the original file)

… (5 more sheets in the original file: Src\_Std\_Checks, Src\_Method\_Certs, Src\_Register, Src\_Corvane, Src\_Retain)

## DEV-26-118\_Final\_Investigation\_Report.docx

[Open the file](output/DEV-26-118_Final_Investigation_Report.docx) · Word document, 473 KB

Final investigation report for the Corvane Material Review Board, 17 December 2026. Complaint CC-26-019, received 19 November 2026. Report dated 12 December 2026.

**Recommendation. Of the 8,100 kg you hold, use 2,925 kg (five lots), hold 675 kg (one lot) and reject 4,500 kg (seven lots).** SB26-005 is used up. Three of the rejected lots, SB26-050, -062 and -073, were already below 300 mPa·s when we released them. Our certificates said otherwise, and they were wrong.

| **Lot**      | **Certificate** | **True value at release** | **Your result, Nov 2026** | **17 Dec 2026** | **You hold, kg** | **Action** | **Use by**  | **Note**                       |
|--------------|-----------------|---------------------------|---------------------------|-----------------|------------------|------------|-------------|--------------------------------|
| **SB26-005** | 343             | 343.2                     | 312.0                     | **309.2**       | 0                | **–**      | –           | All used                       |
| **SB26-007** | 347             | 347.0                     | 321.0                     | **318.1**       | 225              | **Use**    | 3 Feb 2027  |                                |
| **SB26-014** | 338             | 337.8                     | 312.5                     | **309.6**       | 450              | **Use**    | 29 Jan 2027 | Use first                      |
| **SB26-019** | 341             | 341.2                     | 320.5                     | **317.6**       | 675              | **Use**    | 27 Mar 2027 |                                |
| **SB26-025** | 340             | 331.2                     | 291.0                     | **≤ 288.3**     | 675              | **Reject** | –           | Passed at release; stored warm |
| **SB26-033** | 322             | 322.0                     | 305.5                     | **302.8**       | 675              | **Hold**   | –           | Near 300; retest by 23 Dec     |
| **SB26-037** | 312             | 304.0                     | 288.5                     | **286.0**       | 225              | **Reject** | –           | Below 300 since July           |
| **SB26-046** | 335             | 326.4                     | 314.0                     | **311.2**       | 675              | **Use**    | 15 Feb 2027 |                                |
| **SB26-050** | 310             | 294.2                     | 282.5                     | **280.0**       | 450              | **Reject** | –           | Failed at release              |
| **SB26-055** | 335             | 318.0                     | 295.0                     | **≤ 292.4**     | 900              | **Reject** | –           | Passed at release; stored warm |
| **SB26-062** | 313             | 297.1                     | 290.5                     | **288.0**       | 450              | **Reject** | –           | Failed at release              |
| **SB26-065** | 309             | 309.2                     | 302.5                     | **299.9**       | 900              | **Reject** | –           | At 300 now, and falling        |
| **SB26-073** | 305             | 289.5                     | 286.0                     | **283.6**       | 900              | **Reject** | –           | Failed at release              |
| **SB26-076** | 333             | 333.0                     | 333.0                     | **330.2**       | 900              | **Use**    | 30 Aug 2027 |                                |

mPa·s, 1.0 % w/v dried basis, 25.0 °C. Limits 300 to 400. Tinted figures are below 300. Use-by dates assume sealed drums at or below 25 °C.

**Why the certificates, your results and our retains disagree**

- **A cold test bath.** Bath TB-03 ran 0.95 °C cold from 14 April 2026, and 1.90 °C cold from 6 July to 20 October, while its display read 25.0. Cold solution reads thick. Seven certificates are 8 to 17 mPa·s too high.

- **Real loss in storage.** Every lot loses 0.90 % a month at 25 °C, about 10 % a year. This is the largest cause. On average your results are 23.5 mPa·s below our certificates: 14.8 is storage loss, 6.4 the bath and 2.4 warm storage.

- **Warm storage.** SB26-025 and -055, kept in your Otay Mesa store, lost 20 and 13 mPa·s more than 25 °C explains.

- **A moisture error in our retain test.** The retains we reported on 25 November read 6 to 20 mPa·s too low. Please disregard those figures. Corrected, they match the release values.

With these four applied, no lot in your main warehouse is more than 1.7 mPa·s from its expected value.

**Retest date.** The 24-month date on SB26-065, -073 and -076 does not stand. The agreed twelve months is safe only for lots released at 341 or more; three of the fourteen were. For the stock you hold, the use-by dates above apply instead.

**Your batches.** Six issues were below 300 on the day they went into the batch: GR26-067, -071, -075, -079, -085 and -089. Two were at the limit: GR26-061 and -083. Your sheet shows all but -085 and -089 as released.

**Still open.** After correction, nine lots made from April to October averaged 310 at release against a blend target of 340. The records do not show why (section 7).

**What we are changing.** No bath returns to use without an independent temperature reading. The daily check tightens from ±5 % to ±1.5 %, which would have caught this on 14 April. Failed calibrations go to QA the same day. Lots need a higher viscosity at release to earn a twelve-month date (section 6).

#### 1. What went wrong

Two separate faults on one bath, TB-03, made seven release results and four stability results too high. The stability error then led us to lengthen the retest date. Separately, the product itself was starting lower and losing viscosity faster than the certificates implied.

##### 1.1 Sequence

Table 1. Events from the bath logbook, calibration certificates and lot register

| **Date, 2026** | **What happened**                                                                                                                                      | **Effect**                                                                |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| 5 Jan          | TB-03 reads 25.01 °C on thermometer DT-07. Last calibration, October 2025, passed as found.                                                            | Bath correct                                                              |
| 14 Apr, 11:15  | Temperature sensor replaced after the display began to jump. Bath returned to use with no DT-07 check, which QC-TM-014 section 5.2 requires.           | **Error begins.** Sensor reads 0.95 °C high, so the bath runs at 24.05 °C |
| May            | Quarterly maintenance not done. It would have found the error.                                                                                         | Two more lots tested cold (SB26-037, -046)                                |
| 6 Jul, 13:00   | Late maintenance finds 24.05 °C. An offset of +0.95 is entered. It should have been −0.95. No reading taken after the change, and no deviation raised. | **Error doubles.** Bath runs at 23.10 °C                                  |
| 14 Sep         | Retest date extended from 12 to 24 months on STB-2404 Interim Report 3. Your approval not sought.                                                      | Three certificates carry 2028 dates                                       |
| 20 Oct, 13:30  | Annual calibration finds 23.10 °C at display 25.0: fail. Supplier sets the offset to −0.95.                                                            | **Error ends.** Bath at 25.01 °C                                          |
| 21 to 29 Oct   | Failed certificate is filed and not passed on. SB26-073, tested cold on 14 October, is released on the 23rd and shipped on the 29th.                   | A lot at 289.5 is certified at 305                                        |
| 1 Dec          | QA finds the certificate during this investigation.                                                                                                    | Bath failure recognised                                                   |

##### 1.2 How we know the bath temperature

Four independent readings agree. DT-07 read 24.05 °C on 6 July. Mesa Ridge read 23.10 °C on 20 October, which is what a 0.95 °C sensor error plus a 0.95 °C wrong-way offset must give. The silicone standard is a thermometer in its own right: its certified change with temperature puts the bath at 24.05 °C in the first period and 23.11 °C in the second. The fourth is the product itself: lots corrected this way agree with your results as closely as lots tested in the good bath.

(picture: Chart of true bath temperature by day. TB-02 stays at 25.0. TB-03 drops to 24.05 on 14 April and to 23.10 on 6 July, and returns to 25.0 on 20 October.)

Figure 1. Bath temperature implied by each daily standard check (428 checks, one rejected for an air bubble). Band: 25.0 ± 0.10 °C tolerance.

The display read 25.0 in every LIMS record throughout. It shows only what the faulty sensor reports, so it is not evidence that the bath was right.

##### 1.3 Size of the error on your product

Our 2025 validation measured ALG-MVC from 23 to 27 °C. Viscosity rises 2.75 % for each degree of cooling. Results were therefore high by 2.6 % in the first period and 5.4 % in the second. Two shorter corrections were proposed during the investigation. We used neither:

- **Take 1.9 °C off every TB-03 result since October 2025.** The bath was right until 14 April and 0.95 °C cold until 6 July. This would put SB26-005 and -014 about 17 mPa·s too low and wrongly fail SB26-037 at release.

- **Take off the error seen on the silicone standard, 1.8 to 3.7 %.** Silicone changes 1.90 % per degree, alginate 2.75 %. This would under-correct, and would wrongly pass SB26-062 at 302.

##### 1.4 Why it was not caught

- **Nothing stopped an unchecked bath going back into use.** The check in section 5.2 was missed on 14 April and again on 6 July.

- **The daily check was too loose to find it.** The ±5 % limit lets a bath drift 2.6 °C, which is 7 % on alginate. All 123 checks in the cold period read high and all 123 passed. The first, at 11:40 on 14 April, had jumped from 100.1 to 102.1 %. (It was read 25 minutes after restart, not the required hour, but later checks sit at the same level.) The file shows no trend chart.

- **A failed calibration had no route to QA.** We found no step that required anyone to raise a deviation or hold lots.

You should also have been told sooner. QA-CDH-07 section 6.1 allows two business days. We received the failed certificate on 21 October and QA recognised it on 1 December. The file holds no notice to you.

##### 1.5 Causes ruled out

Table 2. Other causes considered

| **Cause**                                              | **Evidence**                                                                                                                                                                                                | **Finding**                  |
|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| **New analyst, started 13 April**                      | The same experienced analyst took the checks on either side of the sensor change: 487.5, then 497.0. In both cold periods the two analysts agree within 0.1 % on TB-03. Both read 99.9 to 100.0 % on TB-02. | Ruled out                    |
| **Viscometer**                                         | VM-1 and VM-2 changed baths from 31 August to 14 September. VM-1 then read 103.7 % on TB-03 and VM-2 read 99.9 % on TB-02. The error stayed with the bath.                                                  | Ruled out                    |
| **Silicone standard**                                  | A new bottle, lot SF500-2319, was opened on 10 August. Its certified value is 478.4, not 487.0. Against its own certificate TB-03 read 103.6 %, and 103.7 % before. TB-02 read 100.0 % on both.             | Ruled out                    |
| **Solution not warmed for 1 h**                        | Error is a fixed step that starts and stops with work on the bath. DT-07 and Mesa Ridge measured the bath itself.                                                                                           | Ruled out                    |
| **Sample mass, moisture, spindle or speed at release** | All fourteen solutions were 1.00 % w/v on a moisture result one day old. All used S62 at 60 rpm, with torque in range.                                                                                      | Ruled out                    |
| **Drums gaining moisture in transit or store**         | Your November moisture results are within 0.2 % of ours at release, in both stores.                                                                                                                         | Ruled out                    |
| **Corvane’s test**                                     | Seven lots needed no bath correction. Your results match all seven within 1.7 mPa·s.                                                                                                                        | Ruled out                    |
| **Raw material or blending**                           | Production reports no change after January. But corrected release values fell from April.                                                                                                                   | **Not ruled out;** section 7 |

#### 2. The three viscosities, lot by lot

Table 3 walks from each certificate to your result. Storage loss is the 0.90 % a month measured in STB-2404 (section 5). It was not adjusted to fit your data: your own CB-1 stock gives 0.92 %.

Table 3. From certificate to Corvane November result, mPa·s

| **Lot**  | **Certificate** | **Cold bath** | **True value at release** | **Storage loss at 25 °C** | **Warm store (OM-2)** | **Not explained** | **Corvane result** |
|----------|-----------------|---------------|---------------------------|---------------------------|-----------------------|-------------------|--------------------|
| SB26-005 | 343             | 0             | 343.2                     | −29.6                     | 0                     | −1.6              | 312.0              |
| SB26-007 | 347             | 0             | 347.0                     | −27.5                     | 0                     | +1.5              | 321.0              |
| SB26-014 | 338             | 0             | 337.8                     | −24.6                     | 0                     | −0.7              | 312.5              |
| SB26-019 | 341             | 0             | 341.2                     | −22.4                     | 0                     | +1.7              | 320.5              |
| SB26-025 | 340             | −8.8          | 331.2                     | −19.8                     | −20.5                 | in store          | 291.0              |
| SB26-033 | 322             | 0             | 322.0                     | −17.3                     | 0                     | +0.8              | 305.5              |
| SB26-037 | 312             | −8.0          | 304.0                     | −14.6                     | 0                     | −0.8              | 288.5              |
| SB26-046 | 335             | −8.6          | 326.4                     | −13.8                     | 0                     | +1.4              | 314.0              |
| SB26-050 | 310             | −15.8         | 294.2                     | −10.7                     | 0                     | −1.1              | 282.5              |
| SB26-055 | 335             | −17.0         | 318.0                     | −9.6                      | −13.3                 | in store          | 295.0              |
| SB26-062 | 313             | −15.9         | 297.1                     | −7.3                      | 0                     | +0.7              | 290.5              |
| SB26-065 | 309             | 0             | 309.2                     | −5.7                      | 0                     | −1.0              | 302.5              |
| SB26-073 | 305             | −15.5         | 289.5                     | −3.0                      | 0                     | −0.5              | 286.0              |
| SB26-076 | 333             | 0             | 333.0                     | −1.3                      | 0                     | +1.3              | 333.0              |
| **Mean** | **327.4**       | **−6.4**      | **321.0**                 | **−14.8**                 | **−2.4**              | **+0.1**          | **303.9**          |

Certificates are whole numbers; rounding of up to 0.2 is not shown. For the two OM-2 lots the unexplained part cannot be separated from the warm-store loss.

(picture: Fourteen small charts, one per lot, showing certificate, corrected release value, expected decline at 25 C, Corvane result and retain results against the 300 limit.)

Figure 2. Each lot in 2026. Where the red ring stands above the green dot, the certificate was wrong.

##### Our November retains

The retain jars are not heat sealed, and they had gained 0.6 to 2.1 % moisture. The test used the old certificate moisture, so the solutions were 0.7 to 2.4 % too weak. QC-TM-014 section 3.2 does not allow this. The measured moisture was added on 25 November as “info only” and was not applied. Viscosity changes with concentration to the power 2.70 (validation data), which gives the correction in Table 4.

Table 4. Retain results corrected for moisture, mPa·s

| **Lot**  | **As reported** | **Moisture used, %** | **Moisture found, %** | **True strength, % w/v** | **Corrected** | **Expected from release** | **Difference** |
|----------|-----------------|----------------------|-----------------------|--------------------------|---------------|---------------------------|----------------|
| SB26-005 | 294.3           | 11.6                 | 13.7                  | 0.976                    | 314.2         | 313.0                     | +1.3           |
| SB26-007 | 298.3           | 12.1                 | 14.1                  | 0.977                    | 317.2         | 318.9                     | −1.6           |
| SB26-014 | 293.8           | 11.9                 | 14.0                  | 0.976                    | 313.6         | 312.5                     | +1.1           |
| SB26-019 | 299.3           | 12.4                 | 14.3                  | 0.978                    | 317.4         | 318.1                     | −0.7           |
| SB26-025 | 293.3           | 11.4                 | 13.4                  | 0.977                    | 312.2         | 310.8                     | +1.4           |
| SB26-033 | 286.3           | 12.0                 | 13.8                  | 0.979                    | 302.8         | 304.1                     | −1.3           |
| SB26-037 | 273.5           | 11.7                 | 13.5                  | 0.979                    | 289.4         | 288.8                     | +0.6           |
| SB26-046 | 295.3           | 12.2                 | 13.9                  | 0.981                    | 311.1         | 311.9                     | −0.8           |
| SB26-050 | 268.8           | 11.5                 | 13.2                  | 0.981                    | 283.3         | 283.0                     | +0.3           |
| SB26-055 | 292.0           | 12.3                 | 13.8                  | 0.982                    | 306.4         | 307.7                     | −1.3           |
| SB26-062 | 275.5           | 11.8                 | 13.3                  | 0.983                    | 288.5         | 289.3                     | −0.8           |
| SB26-065 | 292.5           | 12.5                 | 13.8                  | 0.985                    | 304.5         | 303.0                     | +1.5           |
| SB26-073 | 277.3           | 11.9                 | 13.0                  | 0.987                    | 287.1         | 286.0                     | +1.1           |
| SB26-076 | 324.5           | 12.1                 | 12.7                  | 0.993                    | 330.5         | 331.1                     | −0.7           |

We told you 13 of 14 retains were below 300. Corrected, four are: SB26-037, -050, -062 and -073. The retains of SB26-025 and -055 stand at 312.2 and 306.4, against 291 and 295 in your drums. That is why we attribute their extra loss to the store, not to the product.

#### 3. Stock you hold: 17 December 2026

The 17 December value is your own November result carried forward at 0.90 % a month. The release value carried forward is an independent check. The lower limit allows for the uncertainty of one result (1.1 % RSD, 95 % one-sided). The rule is the same for every lot:

- **Use** if the lower limit is at or above 300. Use by the day the lower limit reaches 300, or twelve months from manufacture if that comes first.

- **Hold** if the best estimate is above 300 but the lower limit is below. **Reject** if the best estimate is below 300.

Table 5. Viscosity on 17 December and recommendation, mPa·s

| **Lot**      | **Store** | **kg** | **17 Dec, best estimate** | **17 Dec, lower limit** | **Check from release** | **Best estimate reaches 300** | **Action** | **Use by**  |
|--------------|-----------|--------|---------------------------|-------------------------|------------------------|-------------------------------|------------|-------------|
| **SB26-007** | CB-1      | 225    | **318.1**                 | 312.3                   | 316.6                  | 2 Jul 2027                    | **Use**    | 3 Feb 2027  |
| **SB26-014** | CB-1      | 450    | **309.6**                 | 304.0                   | 310.3                  | 3 Apr 2027                    | **Use**    | 29 Jan 2027 |
| **SB26-019** | CB-1      | 675    | **317.6**                 | 311.8                   | 315.9                  | 27 Jun 2027                   | **Use**    | 27 Mar 2027 |
| **SB26-025** | OM-2      | 675    | **≤ 288.3**               | 283.1                   | n/a                    | passed                        | **Reject** | –           |
| **SB26-033** | CB-1      | 675    | **302.8**                 | 297.3                   | 302.0                  | 17 Jan 2027                   | **Hold**   | –           |
| **SB26-037** | CB-1      | 225    | **286.0**                 | 280.7                   | 286.8                  | passed                        | **Reject** | –           |
| **SB26-046** | CB-1      | 675    | **311.2**                 | 305.5                   | 309.8                  | 20 Apr 2027                   | **Use**    | 15 Feb 2027 |
| **SB26-050** | CB-1      | 450    | **280.0**                 | 274.9                   | 281.1                  | passed                        | **Reject** | –           |
| **SB26-055** | OM-2      | 900    | **≤ 292.4**               | 287.0                   | n/a                    | passed                        | **Reject** | –           |
| **SB26-062** | CB-1      | 450    | **288.0**                 | 282.8                   | 287.3                  | passed                        | **Reject** | –           |
| **SB26-065** | CB-1      | 900    | **299.9**                 | 294.4                   | 300.9                  | 16 Dec 2026                   | **Reject** | –           |
| **SB26-073** | CB-1      | 900    | **283.6**                 | 278.4                   | 284.1                  | passed                        | **Reject** | –           |
| **SB26-076** | CB-1      | 900    | **330.2**                 | 324.1                   | 328.9                  | 5 Nov 2027                    | **Use**    | 30 Aug 2027 |

- **Order of use: SB26-014, -007, -046, -019, -076.** At your recent pace of about one 225 kg batch every 12 days, a start on 17 December puts the third batch of SB26-046 on its last day, 15 February. Any later start leaves part of that lot unused unless you speed up.

- **SB26-033, hold.** Sample every drum by 18 December and test three fresh preparations with same-day moisture. Release only if the mean is 303.2 or more, with a use-by date set by the rule above. We expect about 302, so it is more likely to fail than pass. If not cleared by 23 December, reject it.

- **SB26-065, reject.** It was a true 309.2 at release. The three measurements put it at 300 between 16 December and 13 January. 900 kg is four batches, and there is no time to use them.

- **SB26-025 and -055, reject.** They met specification at release and the retains still do. The figures above assume 25 °C since November. If the warm store loss has continued, they are near 285 and 288.

- **All “use” lots.** The drum you sampled in November has been opened. Use it first, with a new moisture result.

We hold no unshipped ALG-MVC, so the rejected 4,500 kg cannot be replaced from stock. Please keep hold and reject stock segregated until we have agreed its disposition (QA-CDH-07, 8.2).

#### 4. Viscosity on the day of each issue

Each value is the true release value less storage loss to the issue date. The check column works back from your November result. For CB-1 lots the two never differ by more than 1.8 mPa·s. One result carries an uncertainty of about ± 7 mPa·s (95 %).

Table 6. Consumption sheet: alginate viscosity at issue, mPa·s

| **Batch**    | **Lot**  | **Issued, 2026** | **From** | **At issue** | **Check from Nov** | **Against 300** | **Your batch status** |
|--------------|----------|------------------|----------|--------------|--------------------|-----------------|-----------------------|
| **GR26-019** | SB26-005 | 17 Feb           | CB-1     | **339.9**    | 338.1              | Met             | Released              |
| **GR26-023** | SB26-005 | 3 Mar            | CB-1     | **338.5**    | 336.7              | Met             | Released              |
| **GR26-029** | SB26-005 | 24 Mar           | CB-1     | **336.4**    | 334.6              | Met             | Released              |
| **GR26-033** | SB26-005 | 7 Apr            | CB-1     | **335.0**    | 333.3              | Met             | Released              |
| **GR26-037** | SB26-007 | 21 Apr           | CB-1     | **339.9**    | 341.5              | Met             | Released              |
| **GR26-041** | SB26-007 | 5 May            | CB-1     | **338.5**    | 340.1              | Met             | Released              |
| **GR26-045** | SB26-007 | 19 May           | CB-1     | **337.1**    | 338.6              | Met             | Released              |
| **GR26-051** | SB26-014 | 9 Jun            | CB-1     | **328.3**    | 327.6              | Met             | Released              |
| **GR26-055** | SB26-014 | 23 Jun           | CB-1     | **327.0**    | 326.3              | Met             | Released              |
| **GR26-059** | SB26-019 | 7 Jul            | CB-1     | **331.5**    | 333.3              | Met             | Released              |
| **GR26-061** | SB26-037 | 14 Jul           | CB-1     | **300.3**    | 299.5              | At the limit    | Released              |
| **GR26-067** | SB26-037 | 4 Aug            | CB-1     | **298.4**    | 297.6              | Below 300       | Released              |
| **GR26-071** | SB26-037 | 18 Aug           | CB-1     | **297.2**    | 296.4              | Below 300       | Released              |
| **GR26-075** | SB26-050 | 1 Sep            | CB-1     | **290.1**    | 289.0              | Below 300       | Released              |
| **GR26-079** | SB26-050 | 15 Sep           | CB-1     | **288.9**    | 287.8              | Below 300       | Released              |
| **GR26-083** | SB26-025 | 29 Sep           | OM-2     | **300.1**    | 295.2              | At the limit    | Released              |
| **GR26-085** | SB26-062 | 6 Oct            | CB-1     | **293.5**    | 294.2              | Below 300       | On hold               |
| **GR26-089** | SB26-062 | 20 Oct           | CB-1     | **292.3**    | 293.0              | Below 300       | On hold               |
| **GR26-091** | SB26-033 | 27 Oct           | CB-1     | **306.6**    | 307.4              | Met             | On hold               |
| **GR26-093** | SB26-046 | 3 Nov            | CB-1     | **313.9**    | 315.3              | Met             | On hold               |

- **The four batches in your complaint** used SB26-050 and -062, both below 300 from the day of release.

- **GR26-067 and -071 were not in the complaint.** They used SB26-037, released at a true 304.0 and below 300 from mid-July. They sit within measurement uncertainty of 300, as does GR26-061.

- **GR26-083 came from the warm store.** At a steady rate of loss the alginate was at 300. It lies between 295 and 302, depending on when the store was hottest. The OM-2 temperature log would narrow this.

- **For your attention:** GR26-061, -067, -071, -075, -079 and -083 are shown as released. Raft strength on your batch retains would settle their standing.

#### 5. Retest date

**The 24-month date does not stand.** It fails on the data, and it was not ours to change: QA-CDH-07 section 6.2 requires your written approval first. We withdraw it from SB26-065, -073 and -076.

- **The levelling after 12 months was the cold bath.** Four late results, SB25-007 and SB25-015 at 15 and 18 months, were read in TB-03 while it was cold. The error, +2.6 % and then +5.4 %, almost exactly hid the loss.

- **The result that was left out was right.** SB24-118 at 18 months (321.2) was read in the good bath, TB-02. It was called atypical with no investigation. It lies within 0.2 % of the corrected line.

- **Corrected, the same calculation fails.** The mean at 24 months falls from 307.9 to 297.0 and its lower bound from 301.3 to 291.9.

- **The study lots were made to a higher target.** They began near 370. Since January 2026 the target has been 340. A lot starting at 340 would be near 305 at 12 months and 274 at 24.

(picture: Two charts of stability study STB-2404. As reported, viscosity appears to level off after 12 months. Corrected, all three lots keep falling in a straight line and reach about 300 at 24 months.)

Figure 3. STB-2404 as reported and as corrected.

**What does stand.** Twelve months from manufacture remains the maximum (section 4.4), and only if the lot starts high enough. Corrected release values would leave four of the fourteen lots at or above 300 at twelve months, and none at 24.

Table 7. Release viscosity needed for the lot to stay at or above 300

| **Retest period from release** | **6 months** | **9 months** | **12 months** | **18 months** | **24 months** |
|--------------------------------|--------------|--------------|---------------|---------------|---------------|
| Best estimate                  | 317          | 325          | 334           | 353           | 372           |
| With 95 % allowance            | 323          | 332          | 341           | 361           | 381           |

For new lots we propose twelve months with a release minimum of 341, or a shorter date for any lot below that. For the lots you hold, use the dates in section 3.

#### 6. Corrective and preventive actions

Owners and dates are proposed. Each owner should confirm before QA signs. Changes to QC-TM-014 (P2, P3) need your written approval under section 6.2, and we ask for it with this report.

Table 8. Actions

| **No.** | **Action**                                                                                                                                                    | **Owner**                    | **Due**     | **How we will know it worked**                                                                                                                                          |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C1**  | Withdraw nine certificates. Reissue those for SB26-025, -037, -046, -055, -065 and -076 with true values and dates. SB26-050, -062 and -073 are not reissued. | Samir Gordon, QA             | 18 Dec 2026 | Corvane confirms receipt. Every value matches the workbook.                                                                                                             |
| **C2**  | Open out-of-specification records (QA-012) for SB26-050, -062, -073 and the November retains. Retest all retains with same-day moisture.                      | Joshua Harris, QC            | 8 Jan 2027  | Each retest is within 2.2 % of its expected value in the workbook.                                                                                                      |
| **C3**  | Review every other result read in TB-03 from 14 April to 20 October and tell those affected.                                                                  | Samir Gordon, QA             | 18 Dec 2026 | Each TB-03 sample number in LIMS for the period has a signed outcome.                                                                                                   |
| **C4**  | Withdraw Interim Report 3. Reissue with four corrected results and SB24-118 at 18 months restored.                                                            | Thuy Butler, Stability       | 15 Jan 2027 | 24-month pulls land within 2.2 % of 304.8 (SB24-118), 295.0 (SB25-007) and 298.9 (SB25-015).                                                                            |
| **C5**  | Bench-test the sensor fitted in April, fit a correct one, return the offset to 0.00 and recalibrate. Until then, DT-07 reading before every use.              | Liam McCoy, Metrology        | 15 Jan 2027 | As found within 0.10 °C at 20, 25 and 30 °C, offset 0.00, and again after three months.                                                                                 |
| **C6**  | Find why lots from April ran below the 340 blend target: blend records and at-line viscometer calibration.                                                    | Timothy Sullivan, Production | 15 Jan 2027 | Cause shown in data. Next six lots within 10 mPa·s of target in QC.                                                                                                     |
| **P1**  | Lock a bath in LIMS after any repair, adjustment or overdue maintenance. Unlock only on a DT-07 reading taken after the work and checked by a second person.  | Liam McCoy, Metrology        | 29 Jan 2027 | Challenge: an unverified bath cannot be selected. Quarterly audit: no test between work and unlock.                                                                     |
| **P2**  | Tighten the daily check to 98.5 to 101.5 %, with the mean of the last five within 99.5 to 100.5 %. Plot it.                                                   | Joshua Harris, QC            | 15 Jan 2027 | On 2026 data it alarms at 11:40 on 14 April, with no false alarm in the 304 checks in a sound bath. Quarterly blind test: a 0.5 °C offset is caught within five checks. |
| **P3**  | Fit the viscometer temperature probe and record true sample temperature with each result.                                                                     | Joshua Harris, QC            | 26 Feb 2027 | Every result carries a temperature within 25.0 ± 0.1 °C. Monthly review for six months.                                                                                 |
| **P4**  | Send any failed calibration to QA the same day, with a deviation, a lot hold and the two-day customer notice.                                                 | Samir Gordon, QA             | 15 Jan 2027 | Every certificate in the next year reviewed within one business day. One mock failure run by March.                                                                     |
| **P5**  | Set a 341 release minimum for a 12-month date, and a blend target that meets it. Agree both with Corvane.                                                     | Timothy Sullivan, Production | 29 Jan 2027 | Every lot tested at 6 and 12 months is at or above 300.                                                                                                                 |
| **P6**  | No stability result left out without an investigation. No retest date changed without checking customer agreements.                                           | Thuy Butler, Stability       | 29 Jan 2027 | QA review of the next two interim reports: no exclusion or date change without a record.                                                                                |
| **P7**  | Heat-seal retains. LIMS rejects a moisture result over 7 days old or from another container.                                                                  | Thuy Butler, Stability       | 26 Feb 2027 | Retain moisture rises less than 0.3 % in six months. Challenge: LIMS refuses an old result.                                                                             |

We also ask Corvane to move all ALG-MVC out of OM-2, and to send us its temperature log.

#### 7. What the records cannot tell us

Table 9. Open questions

| **Not known**                                                                                                                                                                                                                | **What would settle it**                                                                                               | **Who, and by when**          |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| **Why lots from April ran low.** The first four lots averaged 342.3 at release. The next nine averaged 310.2, range 289.5 to 331.2. Two of the nine were read in the good bath. The bath hid this fall; it did not cause it. | At-line blend results for these lots, and the calibration record of the Building 4 viscometer. Neither is in the file. | T. Sullivan, 15 Jan 2027 (C6) |
| **Why the new sensor read 0.95 °C high.** The error is the same at 20, 25 and 30 °C, which points to an offset such as a wrong part or wiring, not a worn sensor.                                                            | Bench test of the sensor. Part number 8160-1147 and work order WO-26-0388 checked against the bath manual.             | L. McCoy, 15 Jan 2027 (C5)    |
| **How warm OM-2 became,** and the value of GR26-083.                                                                                                                                                                         | OM-2 temperature log from 4 May. Viscosity on two more drums of each lot. We have one drum per lot.                    | Corvane                       |

… (the rest is in the original file)
