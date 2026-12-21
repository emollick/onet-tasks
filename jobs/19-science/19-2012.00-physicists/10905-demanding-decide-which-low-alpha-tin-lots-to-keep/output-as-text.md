# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Job\_26-114\_tin\_calculation.xlsx

[Open the file](output/Job_26-114_tin_calculation.xlsx) · Excel workbook, 797 KB

**Sheet: Read me**

- Job 26-114: tin lots for Berryessa Interconnect. Calculation behind the letter report
- Follow a number back: Letter numbers &gt; lot sheet &gt; Results &gt; Runs &gt; Events. Every step is a live formula. The Events sheet is the C-2 export, unchanged.
- Sheets
- Letter numbers: each figure printed in the letter with its live value and cell.
- Inputs: counter constants, dates, weights, half-lives.
- Runs: kept hours, live time and counts for each run. Change a kept-hours cell and everything follows.
- Background: chamber and tray, and why the tray only counts where it shows.
- Results: emissivity and uncertainty for each tin run, next to the SOP-07 calculation that gave the 12 June numbers.
- NQ-5107, NQ-5089, NQ-4988, NQ-5163: what each lot is doing and forecasts.
- Checks: the weld-bay dust (26-003), the compressor noise (26-018), the radon (26-020), each with a second method.
- Spectra: net spectrum of each lot.
- Where this departs from SOP-07 Rev D
- 1. Background. SOP-07 subtracts the whole bare-tray rate. The tin covers part of the steel, so we subtract the chamber rate plus only the uncovered share of the tray.
- 2. Background runs. All three bare-tray and all three silicon runs are pooled, not just the latest one.
- 3. Run 26-003: first 96 h dropped, not 24 h. SOP-07 section 4 allows this when the log explains it.
- 4. Run 26-020: counted from 1.5 to 5.5 MeV only, to leave out radon. This assumes the tin itself gives nothing above 5.5 MeV, as with the other two newer lots.
- Assumptions
- Pb-210, Bi-210 and Po-210 follow the standard decay chain. Distillation removes Bi-210 and nearly all Po-210 but not all Pb-210. Day 0 is the distillation date on the certificate.
- The steel tray is equally active all over (effect if not: Results row 20).
- Uncertainties are k = 1 unless marked U, which is k = 2. U covers sample counts, background counts and efficiency.

**Sheet: Letter numbers**

| Our numbers in the letter, and where each comes from |   |   |   |   |
|---|---|---|---|---|
| Column C is live: it reads the cell named in column D. |   |   |   |   |
| Where in the letter | Printed | Live value | Cell | Note |
| Table 2, 26-003, NQ-5107 | 0.0006 | 0.0006 | Results!K5 |   |
| Table 2, 26-003, U | 0.0002 | 0.0002 | Results!O5 |   |
| Table 2, 26-003, emailed | 0.0005 | 0.0005 | Results!T5 |   |
| Table 2, 26-007, NQ-5107 | 0.0009 | 0.0009 | Results!K6 |   |
| Table 2, 26-007, U | 0.0002 | 0.0002 | Results!O6 |   |
| Table 2, 26-007, emailed | 0.0001 | 0.0001 | Results!T6 |   |
| Table 2, 26-012, NQ-5107 | 0.0013 | 0.0013 | Results!K7 |   |
| Table 2, 26-012, U | 0.0002 | 0.0002 | Results!O7 |   |
| Table 2, 26-012, emailed | 0.0007 | 0.0007 | Results!T7 |   |
| Table 2, 26-017, NQ-5107 | 0.0015 | 0.0015 | Results!K8 |   |
| Table 2, 26-017, U | 0.0002 | 0.0002 | Results!O8 |   |
| Table 2, 26-017, emailed | 0.0007 | 0.0007 | Results!T8 |   |
| Table 2, 26-004, NQ-5089 | 0.0041 | 0.0041 | Results!K9 |   |
| Table 2, 26-004, U | 0.0004 | 0.0004 | Results!O9 |   |
| Table 2, 26-004, emailed | 0.0033 | 0.0033 | Results!T9 |   |
| Table 2, 26-008, NQ-5089 | 0.0038 | 0.0038 | Results!K10 |   |
| Table 2, 26-008, U | 0.0004 | 0.0004 | Results!O10 |   |
| Table 2, 26-008, emailed | 0.0030 | 0.003 | Results!T10 |   |
| Table 2, 26-013, NQ-5089 | 0.0032 | 0.0032 | Results!K11 |   |
| Table 2, 26-013, U | 0.0003 | 0.0003 | Results!O11 |   |
| Table 2, 26-013, emailed | 0.0026 | 0.0026 | Results!T11 |   |
| Table 2, 26-018, NQ-5089 | 0.0027 | 0.0027 | Results!K12 |   |
| Table 2, 26-018, U | 0.0003 | 0.0003 | Results!O12 |   |
| Table 2, 26-018, emailed | 0.0023 | 0.0023 | Results!T12 |   |
| Table 2, 26-005, NQ-4988 | 0.0027 | 0.0027 | Results!K13 |   |
| Table 2, 26-005, U | 0.0004 | 0.0004 | Results!O13 |   |
| Table 2, 26-005, emailed | 0.0018 | 0.0018 | Results!T13 |   |
| Table 2, 26-011, NQ-4988 | 0.0025 | 0.0025 | Results!K14 |   |
| Table 2, 26-011, U | 0.0004 | 0.0004 | Results!O14 |   |
| Table 2, 26-011, emailed | 0.0019 | 0.0019 | Results!T14 |   |
| Table 2, 26-016, NQ-4988 | 0.0026 | 0.0026 | Results!K15 |   |
| Table 2, 26-016, U | 0.0004 | 0.0004 | Results!O15 |   |
| Table 2, 26-016, emailed | 0.0017 | 0.0017 | Results!T15 |   |
| Table 2, 26-020, NQ-5163 | 0.0008 | 0.0008 | Results!K16 |   |
| Table 2, 26-020, U | 0.0002 | 0.0002 | Results!O16 |   |
| Table 2, 26-020, emailed | 0.0006 | 0.0006 | Results!T16 |   |
| Why our numbers differ: tray reading | 0.0008 | 0.0008 | Background!B19 |   |
| NQ-5107, 14 Sept forecast | 0.0023 | 0.0023 | NQ-5107!E29 |   |
| U | 0.0004 | 0.0004 | NQ-5107!F29 |   |
| NQ-5107, January 2027 | 0.0026 | 0.0026 | NQ-5107!E30 |   |
| U | 0.0005 | 0.0005 | NQ-5107!F30 |   |
| NQ-5107, highest (early 2028) | 0.0029 | 0.0029 | NQ-5107!E31 |   |
| U | 0.0006 | 0.0006 | NQ-5107!F31 |   |
| NQ-5107, chance over limit 14 Sept | about 9 in 10 | 0.9041 | NQ-5107!G29 |   |
| NQ-5107, chance over limit January | over 99 % | 0.9922 | NQ-5107!G30 |   |
| NQ-5107, in 2034 | over the limit for the whole 7 years | 0.0025 | NQ-5107!E33 |   |
| NQ-5107, lead-210 needed (ppm) | about 0.0000000001 ppm | 0 | NQ-5107!D36 |   |
| NQ-5089, half-life of the peak | 156 days | 156.3 | NQ-5089!B32 |   |
| its u (k = 1), doubled in the letter | 44 at k = 2 | 21.7704 | NQ-5089!C32 |   |
| NQ-5089, inside the metal | 0.0005 | 0.0005 | NQ-5089!B14 |   |
| U | 0.0001 | 0.0001 | NQ-5089!E14 |   |
| NQ-5089, highest the inside can get | 0.0006 | 0.0006 | NQ-5089!B21 |   |
| the same + 2u | 0.0007 at the outside | 0.0007 | NQ-5089!E21 |   |
| surface layer once melted in | about 0.00001 | 0 | NQ-5089!B45 |   |
| NQ-5089 sheet, 14 Sept | 0.0018 | 0.0018 | NQ-5089!C40 |   |
| NQ-5089 sheet, January | 0.0012 | 0.0012 | NQ-5089!C41 |   |
| July recast count, expected U | 0.0002 | 0.0002 | NQ-5089!E51 |   |

… (10 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed in from the source named in column D. Everything else in this workbook is calculated. |   |   |   |
| Quantity | Value | Unit | Source |
| Counting efficiency | 0.92 |   | Counter sheet 2026 |
| Standard uncertainty of efficiency (k=1) | 0.02 |   | Counter sheet 2026 |
| Counting area of tray | 1800 | cm2 | Counter sheet 2026 |
| Energy threshold | 1.5 | MeV | SOP-07 section 4 |
| Start-of-run discard | 24 | h | SOP-07 section 4 |
| Upper edge of Po-210 window | 5.5 | MeV | Analysis choice: Po-210 is 5.304 MeV, counter FWHM 0.16 MeV |
| Upper edge of "below the peak" window | 4.9 | MeV | Analysis choice: 0.4 MeV (about 6 sigma) below the Po-210 line |
| MS-114 emissivity limit | 0.002 | per cm2 per h | MS-114 Rev B section 3 |
| Half-life Po-210 | 138.376 | days | Standard nuclear data value |
| Half-life Bi-210 | 5.012 | days | Standard nuclear data value |
| Half-life Pb-210 | 8145.07 | days | 22.3 years, standard nuclear data value |
| Decay constant Po-210 | 0.005 | per day | calculated |
| Decay constant Bi-210 | 0.1383 | per day | calculated |
| Decay constant Pb-210 | 0.0001 | per day | calculated |
| NQ-5107 distilled | 2026-01-12 |   | Certificate CA-5107 |
| NQ-5089 distilled | 2025-02-20 |   | Certificate CA-5089 |
| NQ-4988 distilled | 2024-11-06 |   | Certificate CA-4988 |
| NQ-5163 distilled | 2026-05-11 |   | Certificate CA-5163 |
| NQ-5089 cast to ingot | 2025-12-18 |   | Certificate CA-5089 (used only to test another start date) |
| NQ-5107 weight | 120 | kg | R. Tidwell email 10 June 2026 |
| NQ-5089 weight | 200 | kg | R. Tidwell email 10 June 2026 |
| NQ-4988 weight | 90 | kg | R. Tidwell email 10 June 2026 |
| NQ-5163 weight | 150 | kg | R. Tidwell email 10 June 2026 |
| Tin needed for the build | 180 | kg | MS-114 section 2 |
| Sheet thickness | 0.3 | cm | Run log, Material sheet |
| Density of tin | 7.29 | g/cm3 | Handbook value |
| Supply check (kg) |   |   |   |
| NQ-5089 kept, less tin needed | 20 |   |   |
| The lots in the 12 June plan (NQ-5107 + NQ-4988 + NQ-5163) | 360 |   |   |
| NQ-5163 alone, less tin needed | -30 |   |   |

**Sheet: Runs**

| Runs: live time and counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are live COUNTIFS on the Events sheet: S events, E at or above 1.5 MeV, inside the kept hours. Blue = from the run log or an analysis choice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Type | Lot | Area on tray (cm2) | Start | Clock h (log) | Live h (log) | Dead h inside run | SOP counts, after 24 h | SOP live h, after 24 h | Keep 1 from (h) | Keep 1 to (h) | Keep 2 from (h) | Keep 2 to (h) | Kept live h | Counts 1.5 MeV and up |
| 26-001 | Bare tray | - | 0 | 2026-01-22 10:10 | 166.5 | 166.5 | 0 | 292 | 142.5 | 24 | 166.5 |   |   | 142.5 | 292 |
| 26-002 | Silicon | - | 1800 | 2026-01-29 09:35 | 166.92 | 166.92 | 0 | 101 | 142.92 | 24 | 166.92 |   |   | 142.92 | 101 |
| 26-003 | Sample | NQ-5107 | 1470 | 2026-02-05 09:40 | 166.75 | 166.75 | 0 | 394 | 142.75 | 96 | 166.75 |   |   | 70.75 | 123 |
| 26-004 | Sample | NQ-5089 | 1323 | 2026-02-12 10:05 | 166.5 | 166.5 | 0 | 856 | 142.5 | 24 | 166.5 |   |   | 142.5 | 856 |
| 26-005 | Sample | NQ-4988 | 980 | 2026-02-19 09:50 | 166.42 | 166.42 | 0 | 524 | 142.42 | 24 | 166.42 |   |   | 142.42 | 524 |
| 26-007 | Sample | NQ-5107 | 1470 | 2026-03-05 10:00 | 166.75 | 166.75 | 0 | 304 | 142.75 | 24 | 166.75 |   |   | 142.75 | 304 |
| 26-008 | Sample | NQ-5089 | 1323 | 2026-03-12 10:20 | 166.17 | 166.17 | 0 | 809 | 142.17 | 24 | 166.17 |   |   | 142.17 | 809 |
| 26-009 | Bare tray | - | 0 | 2026-03-19 09:25 | 166.92 | 166.92 | 0 | 255 | 142.92 | 24 | 166.92 |   |   | 142.92 | 255 |
| 26-010 | Silicon | - | 1800 | 2026-03-26 09:30 | 167.08 | 167.08 | 0 | 97 | 143.08 | 24 | 167.08 |   |   | 143.08 | 97 |
| 26-011 | Sample | NQ-4988 | 980 | 2026-04-02 09:55 | 166.58 | 155.28 | 11.3 | 461 | 131.28 | 24 | 166.58 |   |   | 131.28 | 461 |
| 26-012 | Sample | NQ-5107 | 1421 | 2026-04-09 10:15 | 166.42 | 166.42 | 0 | 383 | 142.42 | 24 | 166.42 |   |   | 142.42 | 383 |
| 26-013 | Sample | NQ-5089 | 1323 | 2026-04-16 09:45 | 166.58 | 166.58 | 0 | 701 | 142.58 | 24 | 166.58 |   |   | 142.58 | 701 |
| 26-015 | Bare tray | - | 0 | 2026-04-30 11:05 | 165.42 | 165.42 | 0 | 289 | 141.42 | 24 | 165.42 |   |   | 141.42 | 289 |
| 26-016 | Sample | NQ-4988 | 980 | 2026-05-07 09:40 | 166.75 | 166.75 | 0 | 511 | 142.75 | 24 | 166.75 |   |   | 142.75 | 511 |
| 26-017 | Sample | NQ-5107 | 1421 | 2026-05-14 09:50 | 166.75 | 166.75 | 0 | 421 | 142.75 | 24 | 166.75 |   |   | 142.75 | 421 |
| 26-018 | Sample | NQ-5089 | 1323 | 2026-05-21 10:00 | 166.5 | 166.5 | 0 | 687 | 142.5 | 24 | 50 | 56 | 166.5 | 136.5 | 591 |
| 26-019 | Silicon | - | 1800 | 2026-05-28 09:35 | 167.17 | 167.17 | 0 | 87 | 143.17 | 24 | 167.17 |   |   | 143.17 | 87 |
| 26-020 | Sample | NQ-5163 | 1176 | 2026-06-04 11:20 | 165.5 | 165.5 | 0 | 381 | 141.5 | 24 | 165.5 |   |   | 141.5 | 381 |
| Runs 26-006 and 26-014 (other customers, tray T-1) are not in the export and not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Background**

| Background: chamber plus the part of the tray that the tin leaves uncovered |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Silicon runs = chamber alone. Bare-tray runs = chamber + whole tray. With tin on the tray, only (1 - area/1800) of the steel still shows. |   |   |   |   |   |   |   |   |
| Run | Type | Live h | Counts 1.5 up | Counts 1.5-5.5 | Counts 1.5-4.9 | Rate 1.5 up (per h) | u (k=1) | (rate - pooled)2/u2 |
| 26-001 | Bare tray | 142.5 | 292 | 256 | 226 | 2.0491 | 0.1199 | 0.5701 |
| 26-009 | Bare tray | 142.92 | 255 | 223 | 202 | 1.7842 | 0.1117 | 2.4353 |
| 26-015 | Bare tray | 141.42 | 289 | 248 | 206 | 2.0436 | 0.1202 | 0.4997 |
| sum, 2 degrees of freedom |   |   |   |   |   |   |   | 3.5052 |
| 26-002 | Silicon | 142.92 | 101 | 57 | 49 | 0.7067 | 0.0703 | 0.3673 |
| 26-010 | Silicon | 143.08 | 97 | 68 | 61 | 0.6779 | 0.0688 | 0.0406 |
| 26-019 | Silicon | 143.17 | 87 | 58 | 44 | 0.6077 | 0.0651 | 0.7495 |
| sum, 2 degrees of freedom |   |   |   |   |   |   |   | 1.1574 |
| Pooled rates (per h) | 1.5 MeV up | u | 1.5-5.5 MeV | u | 1.5-4.9 MeV | u |   |   |
| Bare tray (chamber + tray) | 1.9586 | 0.0677 | 1.7032 | 0.0632 | 1.4853 | 0.059 |   |   |
| Silicon (chamber) | 0.6641 | 0.0393 | 0.4264 | 0.0315 | 0.3588 | 0.0289 |   |   |
| Tray alone (bare tray - silicon) | 1.2945 | 0.0783 | 1.2768 | 0.0706 | 1.1265 | 0.0657 |   |   |
| Emissivity of the steel tray itself (per cm2 per h) | 0.0008 | 0 |   |   |   |   |   |   |
| This is also how far the SOP-07 section 5 subtraction pulls every result down, whatever the sample area: it removes (area/1800) of a tray signal that the sample has covered up. |   |   |   |   |   |   |   |   |
| Chamber and tray rates are steady from January to June (the sums in column I are under 6.0, the 95 % point for 2 degrees of freedom), so all three runs of each kind are pooled. |   |   |   |   |   |   |   |   |

**Sheet: Results**

| Results for every tin run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E = (sample rate - background) / (Eff x area), alphas of 1.5 MeV and up, per cm2 per hour. Uncertainties k = 1 except column O. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Lot | Area (cm2) | Share of tray covered | Middle of count | Days since distilled | Kept live h | Counts used | Rate (per h) | Background (per h) | E (per cm2 per h) | u counting | u background | u efficiency | U (k = 2) | E + U |
| 26-003 | NQ-5107 | 1470 | 0.8167 | 2026-02-10 21:02 | 29.8767 | 70.75 | 123 | 1.7385 | 0.9014 | 0.0006 | 0.0001 | 0 | 0 | 0.0002 | 0.0009 |
| 26-007 | NQ-5107 | 1470 | 0.8167 | 2026-03-09 09:22 | 56.3906 | 142.75 | 304 | 2.1296 | 0.9014 | 0.0009 | 0.0001 | 0 | 0 | 0.0002 | 0.0011 |
| 26-012 | NQ-5107 | 1421 | 0.7894 | 2026-04-13 09:27 | 91.3942 | 142.42 | 383 | 2.6892 | 0.9366 | 0.0013 | 0.0001 | 0 | 0 | 0.0002 | 0.0016 |
| 26-017 | NQ-5107 | 1421 | 0.7894 | 2026-05-18 09:12 | 126.384 | 142.75 | 421 | 2.9492 | 0.9366 | 0.0015 | 0.0001 | 0 | 0 | 0.0002 | 0.0018 |
| 26-004 | NQ-5089 | 1323 | 0.735 | 2026-02-16 09:20 | 361.389 | 142.5 | 856 | 6.007 | 1.0071 | 0.0041 | 0.0002 | 0 | 0.0001 | 0.0004 | 0.0045 |
| 26-008 | NQ-5089 | 1323 | 0.735 | 2026-03-16 09:25 | 389.392 | 142.17 | 809 | 5.6904 | 1.0071 | 0.0038 | 0.0002 | 0 | 0.0001 | 0.0004 | 0.0042 |
| 26-013 | NQ-5089 | 1323 | 0.735 | 2026-04-20 09:02 | 424.377 | 142.58 | 701 | 4.9165 | 1.0071 | 0.0032 | 0.0002 | 0 | 0.0001 | 0.0003 | 0.0036 |
| 26-018 | NQ-5089 | 1323 | 0.735 | 2026-05-25 11:06 | 459.463 | 136.5 | 591 | 4.3297 | 1.0071 | 0.0027 | 0.0001 | 0 | 0.0001 | 0.0003 | 0.0031 |
| 26-005 | NQ-4988 | 980 | 0.5444 | 2026-02-23 09:02 | 474.377 | 142.42 | 524 | 3.6793 | 1.2538 | 0.0027 | 0.0002 | 0 | 0.0001 | 0.0004 | 0.0031 |
| 26-011 | NQ-4988 | 980 | 0.5444 | 2026-04-06 09:12 | 516.384 | 131.28 | 461 | 3.5116 | 1.2538 | 0.0025 | 0.0002 | 0 | 0.0001 | 0.0004 | 0.0029 |
| 26-016 | NQ-4988 | 980 | 0.5444 | 2026-05-11 09:02 | 551.377 | 142.75 | 511 | 3.5797 | 1.2538 | 0.0026 | 0.0002 | 0 | 0.0001 | 0.0004 | 0.003 |
| 26-020 | NQ-5163 | 1176 | 0.6533 | 2026-06-08 10:05 | 28.4201 | 141.5 | 249 | 1.7597 | 0.869 | 0.0008 | 0.0001 | 0 | 0 | 0.0002 | 0.001 |
| Column S repeats the SOP-07 method (24 h discard, most recent bare-tray run, whole bare-tray rate subtracted). It matches the 12 emailed numbers to the last digit, so the difference in column U is method, not arithmetic. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blank silicon gives off under 0.00005 per cm2 per h (SOP-07). If it were right at that figure, every E here would be low by that amount. It is not included in U. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumes the steel is equally active all over. If the uncovered steel were 20 % more active than average, NQ-4988 (smallest sample) would drop by: |   |   |   |   |   |   |   |   |   | 0.0001 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: NQ-5107**

| NQ-5107: Po-210 growing in from Pb-210 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Model: E(t) = P x g(t) + Q x exp(-lPo t). t = days since distillation. g = share of full Po-210 growth. P = level at full growth, Q = Po-210 left over on day 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | t (days) | E | u counting | g(t) | exp(-lPo t) | weight 1/u2 | Fit | (E-fit)/u | Fit with Q = 0 | (E-fit)/u | (E-mean)/u | Date | Fit with Q | Fit with Q = 0 |
| 26-003 | 29.8767 | 0.0006 | 0.0001 | 0.1071 | 0.861 | 74,431,727.91 | 0.0006 | 0.0049 | 0.0004 | 1.8471 | -4.1222 | 2026-02-01 | 0.0005 | 0.0002 |
| 26-007 | 56.3906 | 0.0009 | 0.0001 | 0.2173 | 0.7539 | 122,599,577.75 | 0.0009 | -0.2281 | 0.0008 | 0.9628 | -2.0885 | 2026-02-02 | 0.0005 | 0.0003 |
| 26-012 | 91.3942 | 0.0013 | 0.0001 | 0.3422 | 0.6327 | 90,512,174.66 | 0.0013 | 0.5682 | 0.0013 | 0.4484 | 2.3196 | 2026-02-03 | 0.0005 | 0.0003 |
| 26-017 | 126.384 | 0.0015 | 0.0001 | 0.4466 | 0.531 | 82,724,461.46 | 0.0016 | -0.3215 | 0.0017 | -1.3499 | 4.0263 | 2026-02-04 | 0.0005 | 0.0003 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-02-05 | 0.0005 | 0.0003 |
| Weighted least squares |   | u (k=1) | chi-squared | degrees of freedom |   |   |   |   |   |   |   | 2026-02-06 | 0.0006 | 0.0003 |
| Sum w g2 | 33,741,845.27 |   |   |   |   |   |   |   |   |   |   | 2026-02-07 | 0.0006 | 0.0003 |
| Sum w g x | 66,161,709.32 |   |   |   |   |   |   |   |   |   |   | 2026-02-08 | 0.0006 | 0.0004 |
| Sum w x2 | 184,413,696.49 |   |   |   |   |   |   |   |   |   |   | 2026-02-09 | 0.0006 | 0.0004 |
| Sum w g E | 127528 |   |   |   |   |   |   |   |   |   |   | 2026-02-10 | 0.0006 | 0.0004 |
| Sum w x E | 267996 |   |   |   |   |   |   |   |   |   |   | 2026-02-11 | 0.0006 | 0.0004 |
| Determinant | 1845086633417320 |   |   |   |   |   |   |   |   |   |   | 2026-02-12 | 0.0006 | 0.0004 |
| P, level at full growth | 0.0031 | 0.0003 | 0.4782 | 2 |   |   |   |   |   |   |   | 2026-02-13 | 0.0006 | 0.0004 |
| Q, left over on day 0 | 0.0003 | 0.0001 |   |   |   |   |   |   |   |   |   | 2026-02-14 | 0.0007 | 0.0005 |
| covariance P,Q | -0 |   |   |   |   |   |   |   |   |   |   | 2026-02-15 | 0.0007 | 0.0005 |
| P if Q is forced to 0 | 0.0038 | 0.0002 | 6.3621 | 3 |   |   |   |   |   |   |   | 2026-02-16 | 0.0007 | 0.0005 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-02-17 | 0.0007 | 0.0005 |
| Mean, if the lot were not changing | 0.0011 | 0.0001 | 42.9457 | 3 | 0 | probability of this much scatter from a steady lot |   |   |   |   |   | 2026-02-18 | 0.0007 | 0.0005 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-02-19 | 0.0007 | 0.0005 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-02-20 | 0.0007 | 0.0006 |
| Forecast for | t (days) | g(t) | exp(-lPo t) | E forecast | U (k = 2) | Chance it is over 0.0020 | E if Q = 0 | U (k = 2) |   |   |   | 2026-02-21 | 0.0007 | 0.0006 |
| 2026-06-30 | 169 | 0.5507 | 0.4289 | 0.0019 | 0.0003 | 0.169 | 0.0021 | 0.0002 |   |   |   | 2026-02-22 | 0.0008 | 0.0006 |
| 2026-07-12 20:00 | 181.833 | 0.5778 | 0.4022 | 0.0019 | 0.0003 | 0.3532 | 0.0022 | 0.0002 |   |   |   | 2026-02-23 | 0.0008 | 0.0006 |
| 2026-08-16 20:00 | 216.833 | 0.643 | 0.3375 | 0.0021 | 0.0004 | 0.7668 | 0.0024 | 0.0003 |   |   |   | 2026-02-24 | 0.0008 | 0.0006 |
| 2026-09-14 | 245 | 0.6875 | 0.2931 | 0.0023 | 0.0004 | 0.9041 | 0.0026 | 0.0003 |   |   |   | 2026-02-25 | 0.0008 | 0.0006 |
| 2027-01-01 | 354 | 0.8085 | 0.1698 | 0.0026 | 0.0005 | 0.9922 | 0.0031 | 0.0003 |   |   |   | 2026-02-26 | 0.0008 | 0.0006 |
| 2028-01-01 | 719 | 0.9287 | 0.0273 | 0.0029 | 0.0006 | 0.999 | 0.0035 | 0.0004 |   |   |   | 2026-02-27 | 0.0008 | 0.0007 |
| 2030-01-01 | 1450 | 0.899 | 0.0007 | 0.0028 | 0.0006 | 0.9975 | 0.0034 | 0.0003 |   |   |   | 2026-02-28 | 0.0008 | 0.0007 |
| 2034-01-01 | 2911 | 0.7946 | 0 | 0.0025 | 0.0005 | 0.9716 | 0.003 | 0.0003 |   |   |   | 2026-03-01 | 0.0008 | 0.0007 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-02 | 0.0008 | 0.0007 |
| The fit with Q is used in the letter. It is the gentler of the two. With Q = 0 the lot crosses the limit sooner and ends higher. |   |   |   |   |   |   |   |   |   |   |   | 2026-03-03 | 0.0009 | 0.0007 |
| Pb-210 needed to support P (g per g of tin) | 0 | that is, in ppm: | 0 | Certificate total lead, ppm | 0.04 | ratio | 381,480,347.17 |   |   |   |   | 2026-03-04 | 0.0009 | 0.0007 |
| Uses alpha ranges from the Bragg-Kleeman rule (NQ-4988 sheet) and 2.83E12 Bq per g of Pb-210. Order of magnitude only. |   |   |   |   |   |   |   |   |   |   |   | 2026-03-05 | 0.0009 | 0.0008 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-06 | 0.0009 | 0.0008 |
| Day the fitted line reaches the limit (found by step through the table at right, 1-day steps) |   |   |   |   |   |   |   |   |   |   |   | 2026-03-07 | 0.0009 | 0.0008 |
| Fit with Q | 2026-07-23 |   |   |   |   |   |   |   |   |   |   | 2026-03-08 | 0.0009 | 0.0008 |
| Fit with Q = 0 | 2026-06-21 |   |   |   |   |   |   |   |   |   |   | 2026-03-09 | 0.0009 | 0.0008 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-10 | 0.0009 | 0.0008 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-11 | 0.0009 | 0.0008 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-12 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-13 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-14 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-15 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-16 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-17 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-18 | 0.001 | 0.0009 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-19 | 0.001 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-20 | 0.001 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-21 | 0.0011 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-22 | 0.0011 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-23 | 0.0011 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-24 | 0.0011 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-25 | 0.0011 | 0.001 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-26 | 0.0011 | 0.0011 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-27 | 0.0011 | 0.0011 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-28 | 0.0011 | 0.0011 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2026-03-29 | 0.0011 | 0.0011 |

… (543 more rows in the original file)

**Sheet: NQ-5089**

| NQ-5089: Po-210 on the surface, very little inside |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts below 4.9 MeV come from inside the metal. The peak at 5.3 MeV is Po-210 sitting on the surface. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Days from 15 June 2026 | E, all | u counting | E below 4.9 MeV | u counting | Surface part = all - inside | exp(-lPo t) | Surface fit | (all-fit)/u | g since distilled | g since cast | inside: (E-mean)/u | inside: (E-P g)/u, distilled | inside: (E-P g)/u, cast |
| 26-004 | -118.611 | 0.0041 | 0.0002 | 0.0004 | 0.0001 | 0.0036 | 1.8115 | 0.0037 | -0.5845 | 0.8144 | 0.2327 | 0.011 | 0.2394 | 2.6927 |
| 26-008 | -90.6076 | 0.0038 | 0.0002 | 0.0005 | 0.0001 | 0.0034 | 1.5744 | 0.0032 | 0.7762 | 0.8346 | 0.3324 | 0.8554 | 0.9398 | 2.1148 |
| 26-013 | -55.6233 | 0.0032 | 0.0002 | 0.0005 | 0.0001 | 0.0027 | 1.3213 | 0.0027 | 0.0718 | 0.8558 | 0.4383 | 0.306 | 0.2463 | 0.1435 |
| 26-018 | -20.5372 | 0.0027 | 0.0001 | 0.0004 | 0.0001 | 0.0022 | 1.1084 | 0.0023 | -0.2349 | 0.8732 | 0.527 | -1.1155 | -1.3011 | -2.539 |
|   |   | u (k=1) | chi-squared, 3 d.f. |   |   |   |   |   |   |   |   |   |   |   |
| Mean of E below 4.9 MeV | 0.0004 | 0 | 2.0698 |   |   |   |   |   |   |   |   |   |   |   |
| Share of a Po-210-in-bulk spectrum that falls below 4.9 MeV (from NQ-5107) | 0.9071 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inside the metal, all energies | 0.0005 | 0.0001 | U (k = 2) | 0.0001 |   |   |   |   |   |   |   |   |   |   |
| Surface part on 15 June 2026 | 0.0021 | 0.0001 | 1.0045 |   |   |   |   |   |   |   |   |   |   |   |
| Could the inside part still be growing? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P (full-growth level below 4.9 MeV), clock from distillation, Feb 2025 | 0.0005 | 0 | 2.694 | fits |   |   |   |   |   |   |   |   |   |   |
| P, clock from casting, Dec 2025 | 0.001 | 0.0001 | 18.1899 | 0.0004 | probability: ruled out |   |   |   |   |   |   |   |   |   |
| Highest the inside part can get (P, all energies) | 0.0006 | 0 | P + 2u | 0.0007 |   |   |   |   |   |   |   |   |   |   |
| Free half-life fit to the peak alone: E(4.9-5.5) = A exp(-k t). Log-linear weighted fit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | E, 4.9-5.5 MeV | u counting | ln E | weight | t (days) |   |   |   |   |   |   |   |   |   |
| 26-004 | 0.0037 | 0.0001 | -5.6042 | 623.748 | -118.611 |   |   |   |   |   |   |   |   |   |
| 26-008 | 0.0033 | 0.0001 | -5.7091 | 558.857 | -90.6076 |   |   |   |   |   |   |   |   |   |
| 26-013 | 0.0028 | 0.0001 | -5.8827 | 468.843 | -55.6233 |   |   |   |   |   |   |   |   |   |
| 26-018 | 0.0024 | 0.0001 | -6.0333 | 384.199 | -20.5372 |   |   |   |   |   |   |   |   |   |
| weighted mean t | -77.906 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| k (per day) | 0.0044 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Half-life of the peak (days) | 156.3 | 21.7704 | u (k=1). Po-210 is 138 days. |   |   |   |   |   |   |   |   |   |   |   |
| Forecast for | Days from 15 June 2026 | Sheet as received: E | U (k = 2) | Sheet: inside part only |   |   |   |   |   |   |   |   |   |   |
| 2026-06-15 | 0 | 0.0025 | 0.0002 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-30 | 15 | 0.0024 | 0.0002 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-12 20:00 | 27.8333 | 0.0023 | 0.0002 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-16 20:00 | 62.8333 | 0.002 | 0.0001 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-14 | 91 | 0.0018 | 0.0001 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| 2027-01-01 | 200 | 0.0012 | 0.0001 | 0.0005 |   |   |   |   |   |   |   |   |   |   |
| If the surface layer is melted into 3 mm of metal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of the surface reading that remains | 0.0054 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It adds to the melted metal (15 June level) | 0 | per cm2 per h: too small to matter |   |   |   |   |   |   |   |   |   |   |   |   |
| Surface Po-210 on both faces = 4 x surface emissivity (half goes up, two faces). Spread through thickness x density, seen through (R - r)/4. Assumes both faces alike. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| July gap: what to expect from melted and recast plates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate area (cm2) | Expected E | Expected rate (per h) | Counts in 143 h | U (k = 2) |   |   |   |   |   |   |   |   |   |   |
| 900 | 0.0005 | 1.7266 | 246.908 | 0.0003 |   |   |   |   |   |   |   |   |   |   |
| 1300 | 0.0005 | 1.6235 | 232.167 | 0.0002 |   |   |   |   |   |   |   |   |   |   |

**Sheet: NQ-4988**

| NQ-4988: steady, alphas up to almost 9 MeV |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run | E | u counting | (E-mean)/u | E above 5.5 MeV | u counting | Days since distilled |
| 26-005 | 0.0027 | 0.0002 | 0.5493 | 0.0004 | 0.0001 | 474.377 |
| 26-011 | 0.0025 | 0.0002 | -0.4854 | 0.0004 | 0.0001 | 516.384 |
| 26-016 | 0.0026 | 0.0002 | -0.0712 | 0.0003 | 0.0001 | 551.377 |
| Weighted mean | 0.0026 |   |   |   |   |   |
| U (k = 2), with background and efficiency | 0.0002 |   |   |   |   |   |
| Mean - U | 0.0023 |   |   |   |   |   |
| chi-squared for no change, 2 d.f. | 0.5424 |   |   |   |   |   |
| Above 5.5 MeV, mean | 0.0004 | 0 | u (k=1), counting. Po-210 cannot do this: it stops at 5.3 MeV. |   |   |   |
| What could it be? Could the certificate have seen it? |   |   |   |   |   |   |
| Alpha range in tin, g/cm2: R = 3.2E-4 x sqrt(118.7) x R\_air, R\_air(cm) = 0.325 E^1.5 (Bragg-Kleeman, good to about 15 %) |   |   |   |   |   |   |
| Line (MeV) | Range (g/cm2) | Alphas per decay, thorium series | Alphas per decay, uranium series |   |   |   |
| 1.5 | 0.0021 | 0 | 0 |   |   |   |
| 3.95 | 0.0089 | 1 | 0 |   |   |   |
| 4.19 | 0.0097 | 0 | 1 |   |   |   |
| 4.68 | 0.0115 | 0 | 1 |   |   |   |
| 4.78 | 0.0118 | 0 | 2 |   |   |   |
| 5.3 | 0.0138 | 0 | 1 |   |   |   |
| 5.4 | 0.0142 | 1 | 0 |   |   |   |
| 5.49 | 0.0146 | 0 | 1 |   |   |   |
| 5.68 | 0.0153 | 1 | 0 |   |   |   |
| 6 | 0.0167 | 0 | 1 |   |   |   |
| 6.07 | 0.0169 | 0.36 | 0 |   |   |   |
| 6.29 | 0.0179 | 1 | 0 |   |   |   |
| 6.78 | 0.02 | 1 | 0 |   |   |   |
| 7.69 | 0.0242 | 0 | 1 |   |   |   |
| 8.78 | 0.0295 | 0.64 | 0 |   |   |   |
| Emissivity from 0.005 ppm (the certificate "less than" figure), whole series in balance |   |   |   |   |   |   |
| Thorium (4060 Bq/g) | 0.0016 |   |   |   |   |   |
| Uranium-238 (12400 Bq/g) | 0.0054 |   |   |   |   |   |
| So a few thousandths of a ppm is enough to give what we measure, and "&lt;0.005 ppm" on the certificate does not rule it out. |   |   |   |   |   |   |

**Sheet: NQ-5163**

| NQ-5163: one count, 28 days after distillation |   |   |   |   |   |
|---|---|---|---|---|---|
| One count cannot show whether it is steady or growing. This sheet works out what August has to show. |   |   |   |   |   |
| June result (1.5-5.5 MeV, radon excluded) | 0.0008 | U (k = 2) | 0.0002 |   |   |
| u counting | 0.0001 |   |   |   |   |
| Days since distilled | 28.4201 |   |   |   |   |
| NQ-5107 fit at the same age | 0.0006 |   |   |   |   |
| Ratio NQ-5163 / NQ-5107 | 1.3711 |   |   |   |   |
| Middle of count / date | Days since distilled | g(t) | exp(-lPo t) | If it grows like NQ-5107 | If it stays flat |
| 2026-07-12 20:00 | 62.8333 | 0.242 | 0.73 | 0.0014 | 0.0008 |
| 2026-08-16 20:00 | 97.8333 | 0.3629 | 0.6126 | 0.0018 | 0.0008 |
| 2026-09-14 | 126 | 0.4455 | 0.532 | 0.0022 | 0.0008 |
| 2027-01-01 | 235 | 0.6725 | 0.3082 | 0.003 | 0.0008 |
| 2028-01-01 | 600 | 0.915 | 0.0495 | 0.004 | 0.0008 |
| What August has to show for the lot to be kept |   |   |   |   |   |
| June: g, exp | 0.1007 | 0.8673 |   |   |   |
| August: g, exp | 0.3629 | 0.6126 |   |   |   |
| Highest g over the life of the part (2.3 years) | 0.932 |   |   |   |   |
| D = g(Aug) - g(Jun) x exp(Aug)/exp(Jun) | 0.2917 |   |   |   |   |
| u of the full-growth level P, two counts (August u taken equal to June) | 0.0004 |   |   |   |   |
| Largest P with peak + U (k = 2) at or below the limit | 0.0013 |   |   |   |   |
| Largest August result that still passes | 0.001 | rounded to 0.0009 in the letter |   |   |   |
| Is a July count of this lot worth a gap? |   |   |   |   |   |
| Counts used | Sum g2 | Sum g x | Sum x2 | u of P |   |
| June + August | 0.1418 | 0.3097 | 1.1275 | 0.0004 |   |
| June + July + August | 0.2004 | 0.4863 | 1.6604 | 0.0004 |   |
| July adds almost nothing once August is in hand, so the July gap is better spent on NQ-5089. |   |   |   |   |   |

**Sheet: Checks**

| Checks on the three disturbed runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are live COUNTIFS, S events, in 12-hour steps unless noted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Run 26-003: thorium-series dust from the weld bay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours from start | 0-12 | 12-24 | 24-36 | 36-48 | 48-60 | 60-72 | 72-84 | 84-96 | 96-108 | 108-120 | 120-132 | 132-144 | 144-156 | 156-168 |
| 8.2-9.1 MeV (Po-212, 8.78) | 260 | 124 | 62 | 23 | 14 | 4 | 3 | 2 | 1 | 0 | 0 | 0 | 2 | 0 |
| 5.7-6.4 MeV (Bi-212, 6.05) | 123 | 52 | 22 | 8 | 8 | 5 | 3 | 2 | 0 | 1 | 0 | 0 | 6 | 0 |
| 8.2-9.1 MeV, expected from 10.64 h half-life | 267.372 | 122.351 | 55.9887 | 25.6208 | 11.7243 | 5.3651 | 2.4551 | 1.1235 | 0.5141 | 0.2353 | 0.1077 | 0.0493 | 0.0225 | 0.0103 |
| First hours dropped | Live h | Counts | E | U, counting only (k = 2) |   |   |   |   |   |   |   |   |   |   |
| 24 | 142.75 | 394 | 0.0014 | 0.0002 | 24 h leaves about a fifth of the dust in. From 72 h on the answer stops moving. 96 h (9 half-lives) is used. |   |   |   |   |   |   |   |   |   |
| 48 | 118.75 | 230 | 0.0008 | 0.0002 |   |   |   |   |   |   |   |   |   |   |
| 72 | 94.75 | 156 | 0.0006 | 0.0002 |   |   |   |   |   |   |   |   |   |   |
| 96 | 70.75 | 123 | 0.0006 | 0.0002 |   |   |   |   |   |   |   |   |   |   |
| 120 | 46.75 | 80 | 0.0006 | 0.0003 |   |   |   |   |   |   |   |   |   |   |
| Same run, all hours after 24 h, 1.5-5.5 MeV only |   |   | 0.0006 |   | Second method, by energy instead of time. Agrees. |   |   |   |   |   |   |   |   |   |
| B. Run 26-018: noise burst on Saturday 23 May (hour 50 = 12:00) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours from start | 46-47 | 47-48 | 48-49 | 49-50 | 50-51 | 51-52 | 52-53 | 53-54 | 54-55 | 55-56 | 56-57 | 57-58 | 58-59 | 59-60 |
| 1.2-3 MeV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47 | 38 | 20 | 2 | 0 | 1 | 0 |
| Dropped hours 50 to 56 = noon to 6 pm, "Sat afternoon" in the log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E with the burst left in |   |   | 0.0031 |   |   |   |   |   |   |   |   |   |   |   |
| E used |   |   | 0.0027 |   |   |   |   |   |   |   |   |   |   |   |
| C. Run 26-020: radon from argon bottle AR-2266 (received 3 June, on 4 June) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours from start | 0-12 | 12-24 | 24-36 | 36-48 | 48-60 | 60-72 | 72-84 | 84-96 | 96-108 | 108-120 | 120-132 | 132-144 | 144-156 | 156-168 |
| G events (tracks starting in the gas) | 34 | 29 | 37 | 40 | 34 | 31 | 19 | 22 | 24 | 20 | 18 | 23 | 12 | 18 |
| 7.3-7.95 MeV (Po-214, 7.69) | 78 | 10 | 3 | 4 | 12 | 5 | 4 | 9 | 5 | 5 | 2 | 4 | 4 | 3 |
| 5.7-6.3 MeV (Po-218, 6.00) | 6 | 15 | 5 | 7 | 7 | 5 | 6 | 3 | 2 | 2 | 2 | 8 | 3 | 2 |
| G events per live hour, this run |   |   | 2.1813 |   |   |   |   |   |   |   |   |   |   |   |
| G events per live hour, the other 17 runs |   |   | 0.2095 |   |   |   |   |   |   |   |   |   |   |   |
| E, 1.5 MeV up, radon left in |   |   | 0.0015 |   |   |   |   |   |   |   |   |   |   |   |
| E, 1.5-5.5 MeV (used) |   |   | 0.0008 |   |   |   |   |   |   |   |   |   |   |   |
| E, all energies but with the two radon peaks cut out |   |   | 0.0008 |   | Second method. Agrees. |   |   |   |   |   |   |   |   |   |
| Radon products leave almost nothing below 5.5 MeV: the first 12 h of the three silicon runs hold 125 counts in the 7.69 peak and 24 below 5.5 MeV, where background alone gives about 15. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Energy scale (Am-241, 5.486 MeV) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Peak (MeV) | Difference (keV) |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-22 | 5.479 | -7 | Within 10 keV all year. No correction. |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-19 | 5.484 | -2 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-19 | 5.496 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-16 | 5.481 | -5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-14 | 5.493 | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-06-11 | 5.488 | 2 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Spectra**

| Spectra by lot: emissivity per 0.25 MeV bin, background removed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same kept hours and background model as Results. Units 0.00001 per cm2 per hour per bin. Behind Figure 1 of the letter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From (MeV) | To (MeV) | Counts 26-001 | Counts 26-002 | Counts 26-003 | Counts 26-004 | Counts 26-005 | Counts 26-007 | Counts 26-008 | Counts 26-009 | Counts 26-010 | Counts 26-011 | Counts 26-012 | Counts 26-013 | Counts 26-015 | Counts 26-016 |
| 1.5 | 1.75 | 12 | 3 | 4 | 9 | 26 | 9 | 10 | 7 | 1 | 20 | 19 | 8 | 8 | 15 |
| 1.75 | 2 | 12 | 1 | 2 | 11 | 18 | 14 | 16 | 12 | 1 | 21 | 15 | 17 | 10 | 16 |
| 2 | 2.25 | 19 | 2 | 7 | 10 | 26 | 11 | 14 | 18 | 3 | 16 | 21 | 10 | 9 | 29 |
| 2.25 | 2.5 | 12 | 3 | 9 | 13 | 26 | 18 | 9 | 16 | 8 | 21 | 26 | 6 | 15 | 29 |
| 2.5 | 2.75 | 11 | 2 | 4 | 10 | 28 | 22 | 11 | 9 | 4 | 21 | 19 | 8 | 12 | 26 |
| 2.75 | 3 | 14 | 2 | 11 | 11 | 28 | 15 | 10 | 14 | 3 | 26 | 17 | 15 | 18 | 24 |
| 3 | 3.25 | 17 | 2 | 4 | 11 | 16 | 21 | 21 | 19 | 8 | 22 | 15 | 17 | 18 | 35 |
| 3.25 | 3.5 | 24 | 6 | 11 | 7 | 36 | 17 | 17 | 15 | 4 | 28 | 33 | 13 | 16 | 30 |
| 3.5 | 3.75 | 19 | 8 | 9 | 19 | 31 | 26 | 11 | 24 | 5 | 27 | 27 | 14 | 18 | 34 |
| 3.75 | 4 | 15 | 6 | 13 | 18 | 31 | 19 | 13 | 21 | 6 | 26 | 29 | 13 | 14 | 25 |
| 4 | 4.25 | 11 | 2 | 5 | 13 | 33 | 20 | 17 | 10 | 7 | 27 | 33 | 15 | 18 | 39 |
| 4.25 | 4.5 | 24 | 6 | 4 | 14 | 35 | 18 | 12 | 16 | 4 | 33 | 27 | 11 | 13 | 38 |
| 4.5 | 4.75 | 23 | 4 | 7 | 17 | 30 | 17 | 17 | 12 | 5 | 25 | 21 | 15 | 25 | 34 |
| 4.75 | 5 | 22 | 5 | 6 | 17 | 34 | 19 | 18 | 11 | 3 | 29 | 25 | 25 | 26 | 17 |
| 5 | 5.25 | 16 | 2 | 7 | 308 | 22 | 25 | 272 | 11 | 4 | 29 | 25 | 218 | 18 | 25 |
| 5.25 | 5.5 | 5 | 3 | 2 | 337 | 12 | 6 | 303 | 8 | 2 | 11 | 14 | 269 | 10 | 15 |
| 5.5 | 5.75 | 4 | 2 | 1 | 3 | 18 | 4 | 4 | 3 | 1 | 14 | 4 | 0 | 4 | 11 |
| 5.75 | 6 | 5 | 3 | 2 | 3 | 12 | 2 | 7 | 5 | 3 | 16 | 0 | 3 | 3 | 10 |
| 6 | 6.25 | 2 | 1 | 2 | 1 | 11 | 1 | 4 | 3 | 2 | 9 | 0 | 3 | 4 | 11 |
| 6.25 | 6.5 | 5 | 6 | 2 | 2 | 10 | 3 | 3 | 2 | 5 | 8 | 0 | 2 | 3 | 8 |
| 6.5 | 6.75 | 4 | 2 | 1 | 3 | 8 | 1 | 4 | 1 | 6 | 4 | 0 | 5 | 3 | 5 |
| 6.75 | 7 | 3 | 2 | 3 | 1 | 9 | 1 | 1 | 1 | 3 | 5 | 1 | 3 | 1 | 5 |
| 7 | 7.25 | 2 | 4 | 1 | 3 | 6 | 3 | 3 | 2 | 2 | 2 | 6 | 1 | 2 | 6 |
| 7.25 | 7.5 | 1 | 5 | 0 | 2 | 6 | 1 | 2 | 1 | 1 | 6 | 0 | 2 | 5 | 5 |
| 7.5 | 7.75 | 4 | 3 | 2 | 2 | 4 | 1 | 3 | 2 | 1 | 3 | 3 | 1 | 4 | 3 |
| 7.75 | 8 | 2 | 2 | 0 | 2 | 3 | 4 | 2 | 5 | 0 | 1 | 0 | 1 | 2 | 4 |
| 8 | 8.25 | 0 | 6 | 1 | 3 | 3 | 0 | 1 | 3 | 2 | 3 | 1 | 1 | 3 | 2 |
| 8.25 | 8.5 | 1 | 3 | 1 | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 1 | 4 | 2 | 6 |
| 8.5 | 8.75 | 1 | 3 | 1 | 3 | 1 | 1 | 2 | 1 | 1 | 4 | 0 | 0 | 1 | 3 |
| 8.75 | 9 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 2 | 1 | 2 | 1 | 1 | 3 | 1 |
| Sum |   | 291 | 101 | 123 | 856 | 524 | 304 | 809 | 255 | 97 | 461 | 383 | 701 | 288 | 511 |

… (more columns in the original file)

… (1 more sheets in the original file: Events)

## Letter\_report\_Job\_26-114.docx

[Open the file](output/Letter_report_Job_26-114.docx) · Word document, 309 KB

**Coyote Creek Counting Laboratory**

San Jose, California

June 19, 2026

Tuan Gibson  
Berryessa Interconnect, Inc.  
San Jose, California

**Job 26-114: which tin to keep (lots NQ-5107, NQ-5089, NQ-4988 and NQ-5163)**

Dear Tuan,

We recommend close to the reverse of your plan. **Keep NQ-5089. Send back NQ-5107 and NQ-4988. Wait on NQ-5163** until we have counted it again in August. The numbers in this letter replace the list we sent you on June 12, which read too low.

**Table 1. Results and recommendations**

[TABLE]

Alphas per cm² per hour leaving the sheet at 1.5 MeV and above. The ± is the expanded uncertainty (k = 2). Your limit is 0.0020 with the ± included (MS-114, 4.2).

NQ-5089 is the only lot we expect to be under your limit on build day and to stay there. Its 200 kg covers the 180 kg you need, with 20 kg to spare for melt losses. If Dana cannot accept it, none of these lots covers the build, and Norquist will not promise replacement metal before mid-October.

##### Why these numbers differ from the June 12 list

The steel tray under your sheets gives off about 0.0008 of its own. The weekly numbers subtracted all of it, including the part your tin was covering, so they came out about 0.0008 too low. We now subtract only the part of the tray that was showing. We also corrected three runs that were disturbed:

- **26-003 (NQ-5107):** the sheets spent a night in our weld bay and picked up short-lived radioactive dust. That raised the first count, hid most of the tray error and made the lot look steady. We used only the hours after the dust had died away.

- **26-018 (NQ-5089):** a burst of noise on May 23, while roofers ran a compressor against our wall. We left out that afternoon.

- **26-020 (NQ-5163):** a fresh argon bottle brought in radon. We left out the energies where radon shows.

**Table 2. Every run, per cm² per hour**

| **Lot**     | **Run** | **Started** | **June 12** | **Corrected**   | **Lot**     | **Run** | **Started** | **June 12** | **Corrected**   |
|-------------|---------|-------------|-------------|-----------------|-------------|---------|-------------|-------------|-----------------|
| **NQ-5107** | 26-003  | Feb 5       | 0.0005      | 0.0006 ± 0.0002 | **NQ-5089** | 26-004  | Feb 12      | 0.0033      | 0.0041 ± 0.0004 |
|             | 26-007  | Mar 5       | 0.0001      | 0.0009 ± 0.0002 |             | 26-008  | Mar 12      | 0.0030      | 0.0038 ± 0.0004 |
|             | 26-012  | Apr 9       | 0.0007      | 0.0013 ± 0.0002 |             | 26-013  | Apr 16      | 0.0026      | 0.0032 ± 0.0003 |
|             | 26-017  | May 14      | 0.0007      | 0.0015 ± 0.0002 |             | 26-018  | May 21      | 0.0023      | 0.0027 ± 0.0003 |
| **NQ-4988** | 26-005  | Feb 19      | 0.0018      | 0.0027 ± 0.0004 | **NQ-5163** | 26-020  | Jun 4       | 0.0006      | 0.0008 ± 0.0002 |
|             | 26-011  | Apr 2       | 0.0019      | 0.0025 ± 0.0004 |             |         |             |             |                 |
|             | 26-016  | May 7       | 0.0017      | 0.0026 ± 0.0004 |             |         |             |             |                 |

##### NQ-5107: send it back

This lot has read 0.0006, 0.0009, 0.0013 and 0.0015 since February. Its alphas stop at 5.3 MeV (Figure 1), which marks them as polonium-210. Distilling on January 12 took out nearly all the polonium but left a trace of lead-210, and that makes new polonium for about two years. Norquist counted the ingot eleven days after distilling, when it was at its cleanest.

**How sure we are:** certain that it is rising. There is about a 9 in 10 chance it is over 0.0020 on September 14, and better than 99 in 100 by January, when it should read 0.0026 ± 0.0005. It levels off near 0.0029 ± 0.0006 in early 2028 and we expect it to stay over the limit for the seven-year field life. On May’s count alone it would still pass MS-114, so we are advising you on where it is going. Storing or melting it will not help.

Roy’s point about lead does not change this. The 0.04 ppm on the certificate is ordinary lead. About 0.0000000001 ppm of lead-210 is enough to do what we see, and that test cannot find it.

(picture: Net alpha energy spectra of the four lots. NQ-5107 stops at 5.3 MeV, NQ-5089 has a tall peak at 5.3 MeV, NQ-4988 continues to almost 9 MeV, NQ-5163 resembles NQ-5107.)

**Figure 1.** Energies of the alphas from each lot, all runs combined, background removed. Thin lines are one standard uncertainty (counting).

##### NQ-5089: keep it, and melt it before use

This lot reads highest today, but for a reason that melting removes. Most of its alphas arrive at the full 5.3 MeV, so they start at the surface; alphas from deeper down lose energy on the way out. The likely cause is the 160 °C stress relief in January, which can bring polonium to the surface. No other lot had one. The peak is dying away with a half-life of 156 ± 44 days, which fits polonium-210 (138 days) with nothing feeding it.

The metal underneath gives 0.0005 ± 0.0001, in line with Norquist’s ingot (0.0006 ± 0.0003). It was distilled in February 2025, so most of its growth is behind it: we expect it to reach 0.0006, and 0.0007 at the outside. Melted in, the surface layer adds only about 0.00001.

**How sure we are:** very sure what it is and that it is falling. The melted figure is a calculation. We have not counted melted metal, and you have to decide before we can. If melting somehow changed nothing, the sheet itself should still be down to about 0.0018 by September 14 and 0.0012 by January.

As sheet it fails MS-114 now, so you need Dana’s written deviation (4.3). We suggest two conditions: the tin is used only after melting, and the July count described below comes in at or under 0.0020 with its ± included.

##### NQ-4988: send it back

Three counts agree at 0.0026 ± 0.0002 and show no change. Its alphas run on to almost 9 MeV, which polonium-210 cannot do and the uranium and thorium families can. They come from inside the metal, so melting will not help, and we do not expect them to fade. The certificate’s “under 0.005 ppm” does not rule this out, because that much could give 0.0016 or more.

**How sure we are:** very. Even the low end of our result, 0.0023, is over your limit. Norquist’s own 0.0019 ± 0.0004 would not pass MS-114 either once the ± is added.

##### NQ-5163: wait for the August count

We have one count, taken 28 days after distilling: 0.0008 ± 0.0002. NQ-5107 was at about 0.0006 at that age. If this lot rises the same way it will read about 0.0018 in mid-August, 0.0022 at build start and 0.0030 in January. We think that is likely, because it came from the same still and has the same short history, but one count cannot show it. The good June number is not a reason to keep it, and it is not needed for September.

(picture: Measured emissivity and forecast for each lot from February 2026 to January 2028 against the 0.0020 limit.)

**Figure 2.** What we measured (dots, ± at k = 2) and what we expect next. Shaded bands are k = 2. The dashed lines for NQ-5163 are two possibilities, not forecasts.

##### What should go in the two counter gaps

**July 9 to 16: NQ-5089, melted.** Please collect the 27 sheets we hold, melt them as you would for solder but without the silver, and cast flat plates about 3 mm thick. We need at least 900 cm² in total; 1,300 cm² is better and the sheets hold enough metal for it. Do not bake the plates afterwards. Bag them in nitrogen and get them to us by July 8. We expect about 0.0005 ± 0.0002 and will report by July 20. Anything above 0.0010 would mean we have misread this lot, and Dana should look again before you melt the rest.

**August 13 to 20: NQ-5163, the same 24 sheets as they are.** We will report by August 24. Keep the lot if it reads 0.0009 or less. If it reads more, send it back by August 31. A higher reading may not prove the lot bad, but we could not show you in time that it will stay under the limit. An extra count in July would add almost nothing to this answer.

##### What we need you to do by June 30

1.  Tell Roy in writing that NQ-5107 and NQ-4988 are going back.

2.  Get Dana’s signed deviation for NQ-5089. After June 30 that metal is yours, whatever the July count shows. If she will not sign, the lot has to go back by the same date to earn the credit.

3.  Norquist takes whole lots only. We hold 29 sheets of NQ-5107 and 20 of NQ-4988, and you picked up one sheet of NQ-5107 in April. Ask Roy whether he needs them back.

We counted by SOP-07 Rev D on counter C-2, except for the background correction and the three runs described above. The results apply to the sheets we were sent. Please call me with any questions, and Dana is welcome to as well.

Sincerely,

Nancy Gomez  
Laboratory Director, Coyote Creek Counting Laboratory

cc: Dana Gilbert, Product Reliability, Berryessa Interconnect

## Note\_to\_Nancy\_Job\_26-114.docx

[Open the file](output/Note_to_Nancy_Job_26-114.docx) · Word document, 37 KB

**Job 26-114: before you sign the letter to Tuan**

To: Nancy Gomez \| June 2026

The letter tells Tuan to do nearly the opposite of what he plans: keep NQ-5089, send back NQ-5107 and NQ-4988, and wait on NQ-5163. It also goes against Norquist’s advice on two lots.

1.  **Our June 12 numbers were low, and the cause is SOP-07.** Judy’s arithmetic is right and I can reproduce all 12 of her results. Section 5 subtracts the whole bare tray even though the sample covers part of it. On tray T-3 that takes about 0.0008 off every result, whatever the sample size.

2.  **Other customers may be affected.** Any C-2 result worked out this way is low by whatever its tray gives off. This half that includes jobs 26-109 and 26-121, on tray T-1. I have no background runs for T-1, so I can’t say by how much. I suggest Gary corrects section 5, we run T-1 bare and covered, and we hold low-level C-2 reports until then. Who to tell, and when, is your decision.

3.  **NQ-5089 is the weakest point in the letter.** The low figure after melting is calculated, not counted, and Tuan loses his right to return the lot on June 30, before the July count. If you can free C-2 for even four days before then, a melted sample of this lot is the best use of it.

4.  **NQ-5107 would still pass his spec on May’s count.** We are advising against it on a forecast: about 9 in 10 that it is over the limit on build day, and better than 99 in 100 by January. Expect Roy to push back.

5.  **Check the argon now.** The bottle for the NQ-5163 run went on the day after it arrived, and radon swamped part of that count. Bottles last five to six weeks, so the current one will run out around July 9 to 16. For both gaps we need a bottle that has been here at least four weeks. The July one has to be in the building already, or nearly so.

6.  **Keep customer sheets out of the weld bay.** One night there spoiled the first four days of run 26-003.

7.  **The letter makes promises for you:** results by July 20 and August 24. I also took your title, Laboratory Director, from SOP-07, which says the lab director signs. Please check all three.
