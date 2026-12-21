# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L2\_November\_2026\_Control\_Charts\_and\_Capability.xlsx

[Open the file](output/L2_November_2026_Control_Charts_and_Capability.xlsx) · Excel workbook, 96 KB

**Sheet: Summary**

| Line 2 finish tests, November 2026 |   |   |   |
|---|---|---|---|
| Control charts and capability behind the December 11 write-up. Numbers on this sheet are linked to the working sheets. |   |   |   |
| Result | 1st shift | 2nd shift | Where it is worked out |
| Average film, mils | 2.9952 | 2.986 | Flow changes |
| Average at the top spots (TL, TT) | 3.3179 | 3.3137 | Capability A |
| Average at the bottom spots (BL, BT) | 2.6089 | 2.5957 | Capability A |
| Panels pulled for a spot under 2.0 | 1 | 3 | Film sheets. All four were light only at the bottom |
| Panel averages outside chart limits | 1 | 11 | Flow changes, Film charts |
| Flow changes made between checks | 0 | 54 | Flow changes |
| Spread of averages, all checks, mils | 0.1329 | 0.2517 | Flow changes |
| Spread of averages with flow at 52%, mils | 0.1329 | 0.1218 | Flow changes |
| Lowest Ppk of the five positions, today (need 1.33) | 1.048 | 0.6625 | Capability A. Bottom trailing on both shifts |
| Lowest Ppk at the new target (2.7) | 0.5021 | 0.2995 | Capability A |
| Estimated lowest Ppk after both fixes, target 3.0 | 1.5227 | 1.5302 | Capability C. Estimate only; the booth trial replaces it |
| Cure | Result |   | Where it is worked out |
| First gloss point past the chart limit | L2-261112-2 |   | Lab panels. Nov 12, 2nd shift. Panel still met the 80 to 90 requirement |
| First failed lab panel | L2-261116-2 |   | Lab panels. Nov 16, 2nd shift |
| Lowest gusset time at 375 °F, minutes (need 10) | 7 |   | Oven. Nov 17, Zone 1 burner dropping out |
| Gusset time after repair, minutes | 14.6 |   | Oven. Nov 19 |
| Panels passed since the repair, of 12 | 12 |   | Lab panels, Nov 19 to 30 |
| How it was done, and what was assumed |   |   |   |
| Limits, signals and the capability method are those in QCP-214 Rev F. Limits were not recalculated from November data. |   |   |   |
| All 190 film checks are used, including the four pulled panels. No reading was corrected or left out; Capability B shows the effect of setting check 83 aside. |   |   |   |
| The 2.7 case lowers every reading by 0.30 mil and keeps the spread seen in November. |   |   |   |
| Capability C (after retrimming the guns) is an estimate. No trim trial was run in November. |   |   |   |
| Records in the folder end November 30; the last oven profile is November 24. |   |   |   |
| Blue numbers are typed from the source files. Black numbers are formulas. Change the targets or trims on the Limits sheet and everything follows. |   |   |   |

**Sheet: Limits**

| Limits and settings used by every other sheet |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in from the source named at right. Everything else in this workbook is a live formula. |   |   |   |   |
| Chart limits (posted) | Lower | Center | Upper | Source |
| Film, panel average, mils | 2.62 | 3 | 3.38 | QCP-214 Rev F, section 2. Sept-Oct baseline, fixed until January |
| Film, panel range, mils | none | 0.86 | 1.82 | QCP-214 Rev F, section 2. Sept-Oct baseline, fixed until January |
| Gloss, 60° units | 81 | 84 | 87 | QCP-214 Rev F, section 2. Sept-Oct baseline, fixed until January |
| Requirements and settings | Value |   |   | Source |
| Film minimum at any position, mils | 2 |   |   | QCP-214 section 1 |
| Film maximum at any position, mils | 4.5 |   |   | QCP-214 section 1 |
| Film target today, mils | 3 |   |   | QCP-214 section 1 |
| Film target asked about, mils | 2.7 |   |   | Vernon's question, Dec 8 notes. Change this to try another target |
| Capability (Ppk) the plant expects | 1.33 |   |   | QCP-214 section 3 |
| Recipe P-1010 total flow, % | 52 |   |   | QCP-214 section 4 |
| Film change per 1 point of total flow, mils | 0.06 |   |   | QCP-214 section 4 (good from 42 to 62%) |
| Gloss requirement, low | 80 |   |   | QCP-214 section 1 |
| Gloss requirement, high | 90 |   |   | QCP-214 section 1 |
| Solvent rub (MEK) minimum rating | 4 |   |   | QCP-214 section 1 |
| Direct impact minimum, in-lb | 80 |   |   | QCP-214 section 1 |
| Minutes at or above 375 °F, minimum | 10 |   |   | QCP-214 section 1 |
| Minutes at or above 375 °F, maximum | 25 |   |   | QCP-214 section 1 |
| Peak metal temperature maximum, °F | 420 |   |   | QCP-214 section 1 |
| Gauge check allowance, mils (+/-) | 0.1 |   |   | Film log, Gauge checks sheet |
| Low shim, mils | 1.98 |   |   | Shim set KS-11, cert 03/2026 |
| High shim, mils | 4.95 |   |   | Shim set KS-11, cert 03/2026 |
| Trial trim, guns 1-3 (top) | 0.9 |   |   | Proposed start point for the trial. Change to test others (80 to 120% allowed) |
| Trial trim, guns 4-5 (center) | 1 |   |   | Proposed start point |
| Trial trim, guns 6-8 (bottom) | 1.15 |   |   | Proposed start point |

**Sheet: Film 1st shift**

| 1st shift film checks, November 2026, in time order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings in blue are copied from the booth film log; check numbers match the log. Mils. TL/TT = top leading/trailing, C = center, BL/BT = bottom leading/trailing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limits is judged on the unrounded average. Run = points in a row on the same side of center; 8 or more is a signal. A point exactly on center restarts the count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Date | Time | Part | TL | TT | C | BL | BT | Flow at check, % | Flow left at, % | Gauge | Init | Panel average | Panel range | Flow change, points |
| 1 | 2026-11-02 | 06:15 | 11-4427 rear pnl | 3.22 | 3.41 | 3.1 | 2.68 | 2.4 | 52 | 52 | DFT-03 | LH | 2.962 | 1.01 | 0 |
| 2 | 2026-11-02 | 08:00 | 11-4427 rear pnl | 3.44 | 3.37 | 3.2 | 2.79 | 2.92 | 52 | 52 | DFT-03 | LH | 3.144 | 0.65 | 0 |
| 3 | 2026-11-02 | 10:00 | 11-4410 door skin | 3.16 | 3.05 | 3 | 2.26 | 2.28 | 52 | 52 | DFT-03 | LH | 2.75 | 0.9 | 0 |
| 4 | 2026-11-02 | 12:00 | 11-4410 door skin | 3.14 | 3.04 | 3.09 | 2.42 | 2.44 | 52 | 52 | DFT-03 | LH | 2.826 | 0.72 | 0 |
| 5 | 2026-11-02 | 14:00 | 11-4427 rear pnl | 3.51 | 3.46 | 3.25 | 3.14 | 2.79 | 52 | 52 | DFT-03 | LH | 3.23 | 0.72 | 0 |
| 11 | 2026-11-03 | 06:15 | 11-4410 door skin | 3.28 | 3.49 | 3.11 | 2.92 | 2.61 | 52 | 52 | DFT-03 | DM | 3.082 | 0.88 | 0 |
| 12 | 2026-11-03 | 08:00 | 11-4410 door skin | 3.3 | 3.19 | 3.08 | 2.53 | 2.66 | 52 | 52 | DFT-03 | DM | 2.952 | 0.77 | 0 |
| 13 | 2026-11-03 | 10:00 | 11-4410 door skin | 3.26 | 3.34 | 3.14 | 2.46 | 2.5 | 52 | 52 | DFT-03 | DM | 2.94 | 0.88 | 0 |
| 14 | 2026-11-03 | 12:00 | 11-4403 side RH | 3.39 | 3.17 | 2.94 | 2.76 | 2.52 | 52 | 52 | DFT-03 | DM | 2.956 | 0.87 | 0 |
| 15 | 2026-11-03 | 14:00 | 11-4410 door skin | 3.32 | 3.27 | 3.28 | 2.8 | 2.65 | 52 | 52 | DFT-03 | DM | 3.064 | 0.67 | 0 |
| 21 | 2026-11-04 | 06:15 | 11-4427 rear pnl | 3.17 | 3.22 | 3.23 | 2.5 | 2.49 | 52 | 52 | DFT-03 | LH | 2.922 | 0.74 | 0 |
| 22 | 2026-11-04 | 08:00 | 11-4403 side RH | 3.22 | 3.35 | 3.14 | 2.76 | 2.74 | 52 | 52 | DFT-03 | LH | 3.042 | 0.61 | 0 |
| 23 | 2026-11-04 | 10:00 | 11-4427 rear pnl | 2.93 | 2.86 | 2.8 | 2.3 | 2.28 | 52 | 52 | DFT-03 | LH | 2.634 | 0.65 | 0 |
| 24 | 2026-11-04 | 12:00 | 11-4402 side LH | 3.49 | 3.38 | 3.04 | 2.57 | 2.71 | 52 | 52 | DFT-03 | LH | 3.038 | 0.92 | 0 |
| 25 | 2026-11-04 | 14:00 | 11-4403 side RH | 3.56 | 3.47 | 3.04 | 2.97 | 2.67 | 52 | 52 | DFT-03 | LH | 3.142 | 0.89 | 0 |
| 31 | 2026-11-05 | 06:15 | 11-4410 door skin | 2.99 | 3.09 | 2.95 | 2.15 | 2.3 | 52 | 52 | DFT-03 | DM | 2.696 | 0.94 | 0 |
| 32 | 2026-11-05 | 08:00 | 11-4410 door skin | 3.43 | 3.49 | 3.2 | 2.56 | 2.69 | 52 | 52 | DFT-03 | DM | 3.074 | 0.93 | 0 |
| 33 | 2026-11-05 | 10:00 | 11-4410 door skin | 3.49 | 3.52 | 3.3 | 3.14 | 2.81 | 52 | 52 | DFT-03 | DM | 3.252 | 0.71 | 0 |
| 34 | 2026-11-05 | 12:00 | 11-4403 side RH | 3.15 | 3.4 | 3.06 | 2.69 | 2.4 | 52 | 52 | DFT-03 | DM | 2.94 | 1 | 0 |
| 35 | 2026-11-05 | 14:00 | 11-4402 side LH | 3.32 | 3.33 | 3.26 | 2.84 | 2.76 | 52 | 52 | DFT-03 | DM | 3.102 | 0.57 | 0 |
| 41 | 2026-11-06 | 06:15 | 11-4410 door skin | 3.03 | 3.37 | 2.86 | 2.53 | 2.58 | 52 | 52 | DFT-03 | DM | 2.874 | 0.84 | 0 |
| 42 | 2026-11-06 | 08:00 | 11-4410 door skin | 3.34 | 3.48 | 3.21 | 2.54 | 2.65 | 52 | 52 | DFT-03 | DM | 3.044 | 0.94 | 0 |
| 43 | 2026-11-06 | 10:00 | 11-4427 rear pnl | 3.39 | 3.27 | 3 | 2.69 | 2.55 | 52 | 52 | DFT-03 | DM | 2.98 | 0.84 | 0 |
| 44 | 2026-11-06 | 12:00 | 11-4410 door skin | 3.09 | 3.25 | 3.02 | 2.55 | 2.39 | 52 | 52 | DFT-03 | DM | 2.86 | 0.86 | 0 |
| 45 | 2026-11-06 | 14:00 | 11-4410 door skin | 3.32 | 3.39 | 3.16 | 2.7 | 2.51 | 52 | 52 | DFT-03 | DM | 3.016 | 0.88 | 0 |
| 51 | 2026-11-09 | 06:15 | 11-4427 rear pnl | 3.21 | 3.21 | 3.05 | 2.7 | 2.41 | 52 | 52 | DFT-03 | DM | 2.916 | 0.8 | 0 |
| 52 | 2026-11-09 | 08:00 | 11-4403 side RH | 3.5 | 3.28 | 3.34 | 2.74 | 2.97 | 52 | 52 | DFT-03 | DM | 3.166 | 0.76 | 0 |
| 53 | 2026-11-09 | 10:00 | 11-4410 door skin | 3.1 | 2.96 | 3 | 2.5 | 2.52 | 52 | 52 | DFT-03 | DM | 2.816 | 0.6 | 0 |
| 54 | 2026-11-09 | 12:00 | 11-4402 side LH | 3.26 | 3.51 | 3.16 | 2.56 | 2.42 | 52 | 52 | DFT-03 | DM | 2.982 | 1.09 | 0 |
| 55 | 2026-11-09 | 14:00 | 11-4410 door skin | 3.31 | 3.36 | 3.21 | 2.87 | 2.79 | 52 | 52 | DFT-03 | DM | 3.108 | 0.57 | 0 |
| 61 | 2026-11-10 | 06:15 | 11-4410 door skin | 3.36 | 3.19 | 3.2 | 2.58 | 2.62 | 52 | 52 | DFT-03 | DM | 2.99 | 0.78 | 0 |
| 62 | 2026-11-10 | 08:00 | 11-4410 door skin | 3.17 | 3.41 | 3.11 | 2.72 | 2.64 | 52 | 52 | DFT-03 | DM | 3.01 | 0.77 | 0 |
| 63 | 2026-11-10 | 10:00 | 11-4427 rear pnl | 3.36 | 3.42 | 2.8 | 2.61 | 2.47 | 52 | 52 | DFT-03 | DM | 2.932 | 0.95 | 0 |
| 64 | 2026-11-10 | 12:00 | 11-4427 rear pnl | 3.62 | 3.31 | 3.27 | 2.94 | 2.74 | 52 | 52 | DFT-03 | DM | 3.176 | 0.88 | 0 |
| 65 | 2026-11-10 | 14:00 | 11-4402 side LH | 3.42 | 3.34 | 3.18 | 2.56 | 2.52 | 52 | 52 | DFT-03 | DM | 3.004 | 0.9 | 0 |
| 71 | 2026-11-11 | 06:15 | 11-4402 side LH | 3.48 | 3.33 | 3.3 | 2.71 | 2.71 | 52 | 52 | DFT-03 | DM | 3.106 | 0.77 | 0 |
| 72 | 2026-11-11 | 08:00 | 11-4403 side RH | 3.13 | 3.14 | 3.04 | 2.43 | 2.3 | 52 | 52 | DFT-03 | DM | 2.808 | 0.84 | 0 |
| 73 | 2026-11-11 | 10:00 | 11-4410 door skin | 3.32 | 3.38 | 3.15 | 2.63 | 2.62 | 52 | 52 | DFT-03 | DM | 3.02 | 0.76 | 0 |
| 74 | 2026-11-11 | 12:00 | 11-4403 side RH | 3.33 | 3.32 | 3.15 | 2.69 | 2.66 | 52 | 52 | DFT-03 | DM | 3.03 | 0.67 | 0 |
| 75 | 2026-11-11 | 14:00 | 11-4410 door skin | 3.54 | 3.56 | 3.31 | 2.7 | 2.58 | 52 | 52 | DFT-03 | DM | 3.138 | 0.98 | 0 |
| 81 | 2026-11-12 | 06:15 | 11-4427 rear pnl | 3.36 | 3.35 | 3.09 | 2.68 | 2.51 | 52 | 52 | DFT-03 | LH | 2.998 | 0.85 | 0 |
| 82 | 2026-11-12 | 08:00 | 11-4410 door skin | 3.28 | 3.35 | 3.36 | 2.72 | 2.67 | 52 | 52 | DFT-03 | LH | 3.076 | 0.69 | 0 |
| 83 | 2026-11-12 | 10:00 | 11-4410 door skin | 3.09 | 3.15 | 2.79 | 1.92 | 1.89 | 52 | 52 | DFT-03 | LH | 2.568 | 1.26 | 0 |
| 84 | 2026-11-12 | 12:00 | 11-4402 side LH | 3.23 | 3.43 | 3.06 | 2.61 | 2.72 | 52 | 52 | DFT-03 | LH | 3.01 | 0.82 | 0 |
| 85 | 2026-11-12 | 14:00 | 11-4410 door skin | 3.12 | 3.29 | 2.93 | 2.53 | 2.62 | 52 | 52 | DFT-03 | LH | 2.898 | 0.76 | 0 |
| 91 | 2026-11-13 | 06:15 | 11-4410 door skin | 3.15 | 3.24 | 3.06 | 2.61 | 2.26 | 52 | 52 | DFT-03 | DM | 2.864 | 0.98 | 0 |
| 92 | 2026-11-13 | 08:00 | 11-4403 side RH | 3.44 | 3.33 | 3.01 | 2.66 | 2.53 | 52 | 52 | DFT-03 | DM | 2.994 | 0.91 | 0 |
| 93 | 2026-11-13 | 10:00 | 11-4403 side RH | 3.39 | 3.35 | 3.1 | 2.77 | 2.53 | 52 | 52 | DFT-03 | DM | 3.028 | 0.86 | 0 |
| 94 | 2026-11-13 | 12:00 | 11-4402 side LH | 3.22 | 3.51 | 3.27 | 2.81 | 2.42 | 52 | 52 | DFT-03 | DM | 3.046 | 1.09 | 0 |
| 95 | 2026-11-13 | 14:00 | 11-4403 side RH | 3.16 | 3.31 | 3.25 | 2.44 | 2.42 | 52 | 52 | DFT-03 | DM | 2.916 | 0.89 | 0 |
| 101 | 2026-11-16 | 06:15 | 11-4427 rear pnl | 3.34 | 3.38 | 3.25 | 2.88 | 2.67 | 52 | 52 | DFT-03 | LH | 3.104 | 0.71 | 0 |
| 102 | 2026-11-16 | 08:00 | 11-4410 door skin | 3.16 | 3.4 | 3.01 | 2.68 | 2.56 | 52 | 52 | DFT-03 | LH | 2.962 | 0.84 | 0 |
| 103 | 2026-11-16 | 10:00 | 11-4402 side LH | 3.13 | 3.41 | 3.11 | 2.71 | 2.33 | 52 | 52 | DFT-03 | LH | 2.938 | 1.08 | 0 |
| 104 | 2026-11-16 | 12:00 | 11-4427 rear pnl | 3.42 | 3.41 | 3.3 | 2.72 | 2.58 | 52 | 52 | DFT-03 | LH | 3.086 | 0.84 | 0 |
| 105 | 2026-11-16 | 14:00 | 11-4410 door skin | 3.6 | 3.38 | 3.21 | 2.65 | 2.35 | 52 | 52 | DFT-03 | LH | 3.038 | 1.25 | 0 |
| 111 | 2026-11-17 | 06:15 | 11-4410 door skin | 3.33 | 3.03 | 3.13 | 2.6 | 2.8 | 52 | 52 | DFT-03 | DM | 2.978 | 0.73 | 0 |

… (39 more rows and more columns in the original file)

**Sheet: Film 2nd shift**

| 2nd shift film checks, November 2026, in time order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings in blue are copied from the booth film log; check numbers match the log. Mils. TL/TT = top leading/trailing, C = center, BL/BT = bottom leading/trailing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside limits is judged on the unrounded average. Run = points in a row on the same side of center; 8 or more is a signal. A point exactly on center restarts the count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Date | Time | Part | TL | TT | C | BL | BT | Flow at check, % | Flow left at, % | Gauge | Init | Panel average | Panel range | Flow change, points |
| 6 | 2026-11-02 | 15:00 | 11-4427 rear pnl | 3.49 | 3.27 | 3.04 | 2.98 | 2.45 | 52 | 52 | DFT-07 | TV | 3.046 | 1.04 | 0 |
| 7 | 2026-11-02 | 17:00 | 11-4427 rear pnl | 3.4 | 3.41 | 3.19 | 2.65 | 2.73 | 52 | 50 | DFT-07 | TV | 3.076 | 0.76 | -2 |
| 8 | 2026-11-02 | 19:00 | 11-4402 side LH | 3.09 | 3.31 | 3.13 | 2.64 | 2.46 | 50 | 52 | DFT-07 | TV | 2.926 | 0.85 | 2 |
| 9 | 2026-11-02 | 21:00 | 11-4403 side RH | 3.33 | 3.33 | 3.02 | 2.55 | 2.57 | 52 | 52 | DFT-07 | TV | 2.96 | 0.78 | 0 |
| 10 | 2026-11-02 | 23:00 | 11-4410 door skin | 3.6 | 3.55 | 3.1 | 2.99 | 2.84 | 52 | 52 | DFT-07 | TV | 3.216 | 0.76 | 0 |
| 16 | 2026-11-03 | 15:00 | 11-4410 door skin | 3.2 | 3.24 | 3.08 | 2.54 | 2.48 | 52 | 54 | DFT-07 | TV | 2.908 | 0.76 | 2 |
| 17 | 2026-11-03 | 17:00 | 11-4427 rear pnl | 3.33 | 3.11 | 3.09 | 2.67 | 2.45 | 54 | 54 | DFT-07 | TV | 2.93 | 0.88 | 0 |
| 18 | 2026-11-03 | 19:00 | 11-4410 door skin | 3.57 | 3.67 | 3.25 | 2.88 | 2.67 | 54 | 49 | DFT-07 | TV | 3.208 | 1 | -5 |
| 19 | 2026-11-03 | 21:00 | 11-4403 side RH | 3.03 | 3.11 | 2.95 | 2.57 | 2.33 | 49 | 54 | DFT-07 | TV | 2.798 | 0.78 | 5 |
| 20 | 2026-11-03 | 23:00 | 11-4402 side LH | 3.23 | 3.36 | 3 | 2.64 | 2.71 | 54 | 54 | DFT-07 | TV | 2.988 | 0.72 | 0 |
| 26 | 2026-11-04 | 15:00 | 11-4427 rear pnl | 3.08 | 3.13 | 2.95 | 2.52 | 2.55 | 52 | 56 | DFT-07 | TV | 2.846 | 0.61 | 4 |
| 27 | 2026-11-04 | 17:00 | 11-4402 side LH | 3.66 | 3.44 | 3.34 | 2.87 | 2.88 | 56 | 50 | DFT-07 | TV | 3.238 | 0.79 | -6 |
| 28 | 2026-11-04 | 19:00 | 11-4410 door skin | 3.15 | 3.16 | 2.7 | 2.53 | 2.76 | 50 | 54 | DFT-07 | TV | 2.86 | 0.63 | 4 |
| 29 | 2026-11-04 | 21:00 | 11-4410 door skin | 3.64 | 3.6 | 3.37 | 2.95 | 2.81 | 54 | 47 | DFT-07 | TV | 3.274 | 0.83 | -7 |
| 30 | 2026-11-04 | 23:00 | 11-4410 door skin | 2.99 | 2.9 | 2.83 | 2.48 | 2.34 | 47 | 47 | DFT-07 | TV | 2.708 | 0.65 | 0 |
| 36 | 2026-11-05 | 15:00 | 11-4410 door skin | 3.13 | 2.86 | 2.91 | 2.36 | 2.37 | 52 | 59 | DFT-07 | RS | 2.726 | 0.77 | 7 |
| 37 | 2026-11-05 | 17:00 | 11-4410 door skin | 3.61 | 3.63 | 3.44 | 3.13 | 2.79 | 59 | 51 | DFT-07 | RS | 3.32 | 0.84 | -8 |
| 38 | 2026-11-05 | 19:00 | 11-4410 door skin | 3.15 | 3.12 | 2.89 | 2.29 | 2.41 | 51 | 57 | DFT-07 | RS | 2.772 | 0.86 | 6 |
| 39 | 2026-11-05 | 21:00 | 11-4402 side LH | 3.48 | 3.69 | 3.4 | 2.92 | 3.04 | 57 | 49 | DFT-07 | RS | 3.306 | 0.77 | -8 |
| 40 | 2026-11-05 | 23:00 | 11-4410 door skin | 2.91 | 2.95 | 2.63 | 2.49 | 2.31 | 49 | 49 | DFT-07 | RS | 2.658 | 0.64 | 0 |
| 46 | 2026-11-06 | 15:00 | 11-4403 side RH | 3.39 | 3.49 | 3.22 | 2.73 | 2.6 | 52 | 50 | DFT-07 | TV | 3.086 | 0.89 | -2 |
| 47 | 2026-11-06 | 17:00 | 11-4402 side LH | 3.12 | 3.12 | 2.97 | 2.33 | 2.42 | 50 | 55 | DFT-07 | TV | 2.792 | 0.79 | 5 |
| 48 | 2026-11-06 | 19:00 | 11-4410 door skin | 3.5 | 3.56 | 3.13 | 2.72 | 2.8 | 55 | 51 | DFT-07 | TV | 3.142 | 0.84 | -4 |
| 49 | 2026-11-06 | 21:00 | 11-4427 rear pnl | 3.17 | 3.22 | 2.97 | 2.7 | 2.51 | 51 | 53 | DFT-07 | TV | 2.914 | 0.71 | 2 |
| 50 | 2026-11-06 | 23:00 | 11-4427 rear pnl | 3.58 | 3.55 | 3.6 | 2.86 | 2.77 | 53 | 53 | DFT-07 | TV | 3.272 | 0.83 | 0 |
| 56 | 2026-11-09 | 15:00 | 11-4402 side LH | 3.33 | 3.29 | 2.99 | 2.62 | 2.43 | 52 | 52 | DFT-07 | RS | 2.932 | 0.9 | 0 |
| 57 | 2026-11-09 | 17:00 | 11-4403 side RH | 3.64 | 3.3 | 3.3 | 2.67 | 2.66 | 52 | 49 | DFT-07 | RS | 3.114 | 0.98 | -3 |
| 58 | 2026-11-09 | 19:00 | 11-4410 door skin | 3.26 | 3.16 | 2.93 | 2.65 | 2.34 | 49 | 52 | DFT-07 | RS | 2.868 | 0.92 | 3 |
| 59 | 2026-11-09 | 21:00 | 11-4403 side RH | 3.15 | 3.09 | 2.89 | 2.34 | 2.25 | 52 | 58 | DFT-07 | RS | 2.744 | 0.9 | 6 |
| 60 | 2026-11-09 | 23:00 | 11-4410 door skin | 3.69 | 3.61 | 3.54 | 3.22 | 3.03 | 58 | 58 | DFT-07 | RS | 3.418 | 0.66 | 0 |
| 66 | 2026-11-10 | 15:00 | 11-4403 side RH | 3.57 | 3.33 | 3.15 | 2.67 | 2.48 | 52 | 52 | DFT-07 | RS | 3.04 | 1.09 | 0 |
| 67 | 2026-11-10 | 17:00 | 11-4427 rear pnl | 3.29 | 3.33 | 3.07 | 2.83 | 2.37 | 52 | 52 | DFT-07 | RS | 2.978 | 0.96 | 0 |
| 68 | 2026-11-10 | 19:00 | 11-4410 door skin | 3.32 | 3.11 | 3.2 | 2.51 | 2.58 | 52 | 52 | DFT-07 | RS | 2.944 | 0.81 | 0 |
| 69 | 2026-11-10 | 21:00 | 11-4410 door skin | 3.26 | 3.1 | 3.01 | 2.52 | 2.22 | 52 | 56 | DFT-07 | RS | 2.822 | 1.04 | 4 |
| 70 | 2026-11-10 | 23:00 | 11-4403 side RH | 3.58 | 3.56 | 3.47 | 2.78 | 2.63 | 56 | 56 | DFT-07 | RS | 3.204 | 0.95 | 0 |
| 76 | 2026-11-11 | 15:00 | 11-4410 door skin | 3.34 | 3.42 | 3.33 | 2.58 | 2.79 | 52 | 50 | DFT-07 | RS | 3.092 | 0.84 | -2 |
| 77 | 2026-11-11 | 17:00 | 11-4403 side RH | 3.11 | 3.2 | 2.95 | 2.48 | 2.46 | 50 | 54 | DFT-07 | RS | 2.84 | 0.74 | 4 |
| 78 | 2026-11-11 | 19:00 | 11-4402 side LH | 3.29 | 3.11 | 2.99 | 2.57 | 2.57 | 54 | 56 | DFT-07 | RS | 2.906 | 0.72 | 2 |
| 79 | 2026-11-11 | 21:00 | 11-4410 door skin | 3.69 | 3.67 | 3.47 | 2.99 | 2.75 | 56 | 48 | DFT-07 | RS | 3.314 | 0.94 | -8 |
| 80 | 2026-11-11 | 23:00 | 11-4410 door skin | 3.16 | 3.03 | 2.58 | 2.51 | 2.4 | 48 | 48 | DFT-07 | RS | 2.736 | 0.76 | 0 |
| 86 | 2026-11-12 | 15:00 | 11-4410 door skin | 3.36 | 3.32 | 3.11 | 2.73 | 2.55 | 52 | 52 | DFT-07 | RS | 3.014 | 0.81 | 0 |
| 87 | 2026-11-12 | 17:00 | 11-4427 rear pnl | 3.48 | 3.45 | 3.26 | 2.89 | 2.83 | 52 | 47 | DFT-07 | RS | 3.182 | 0.65 | -5 |
| 88 | 2026-11-12 | 19:00 | 11-4402 side LH | 2.87 | 2.72 | 2.78 | 2.29 | 2.2 | 47 | 58 | DFT-07 | RS | 2.572 | 0.67 | 11 |
| 89 | 2026-11-12 | 21:00 | 11-4402 side LH | 3.64 | 3.83 | 3.68 | 3 | 2.79 | 58 | 48 | DFT-07 | RS | 3.388 | 1.04 | -10 |
| 90 | 2026-11-12 | 23:00 | 11-4410 door skin | 3.1 | 3.02 | 3.06 | 2.48 | 2.18 | 48 | 48 | DFT-07 | RS | 2.768 | 0.92 | 0 |
| 96 | 2026-11-13 | 15:00 | 11-4410 door skin | 3.56 | 3.22 | 3.2 | 2.45 | 2.61 | 52 | 52 | DFT-07 | RS | 3.008 | 1.11 | 0 |
| 97 | 2026-11-13 | 17:00 | 11-4410 door skin | 3.31 | 3.33 | 3.09 | 2.73 | 2.5 | 52 | 52 | DFT-07 | RS | 2.992 | 0.83 | 0 |
| 98 | 2026-11-13 | 19:00 | 11-4410 door skin | 3.26 | 3.23 | 2.95 | 2.51 | 2.48 | 52 | 55 | DFT-07 | RS | 2.886 | 0.78 | 3 |
| 99 | 2026-11-13 | 21:00 | 11-4403 side RH | 3.4 | 3.46 | 3.1 | 2.86 | 2.73 | 55 | 52 | DFT-07 | RS | 3.11 | 0.73 | -3 |
| 100 | 2026-11-13 | 23:00 | 11-4403 side RH | 3.27 | 3 | 3.03 | 2.56 | 2.33 | 52 | 52 | DFT-07 | RS | 2.838 | 0.94 | 0 |
| 106 | 2026-11-16 | 15:00 | 11-4427 rear pnl | 3.43 | 3.22 | 2.98 | 2.66 | 2.65 | 52 | 52 | DFT-07 | RS | 2.988 | 0.78 | 0 |
| 107 | 2026-11-16 | 17:00 | 11-4427 rear pnl | 3.24 | 3.14 | 3.06 | 2.79 | 2.63 | 52 | 52 | DFT-07 | RS | 2.972 | 0.61 | 0 |
| 108 | 2026-11-16 | 19:00 | 11-4403 side RH | 3.35 | 3.34 | 3.19 | 2.47 | 2.67 | 52 | 52 | DFT-07 | RS | 3.004 | 0.88 | 0 |
| 109 | 2026-11-16 | 21:00 | 11-4402 side LH | 3.13 | 3.26 | 2.83 | 2.7 | 2.54 | 52 | 55 | DFT-07 | RS | 2.892 | 0.72 | 3 |
| 110 | 2026-11-16 | 23:00 | 11-4402 side LH | 3.07 | 3.39 | 2.97 | 2.46 | 2.48 | 55 | 55 | DFT-07 | RS | 2.874 | 0.93 | 0 |
| 116 | 2026-11-17 | 15:00 | 11-4427 rear pnl | 3.37 | 3.59 | 3.37 | 2.92 | 2.88 | 52 | 46 | DFT-07 | TV | 3.226 | 0.71 | -6 |

… (39 more rows and more columns in the original file)

**Sheet: Film charts**

- Film control charts by shift (QCP-214 section 2)
- Limits are the posted ones, not recalculated from November. Red points are outside a limit. On the 2nd shift average chart, orange points were taken with flow off the 52% recipe.

(4 charts on this sheet)

**Sheet: Capability**

| Film capability by position and shift |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ppk = room from the average to the nearer limit, divided by 3 sample standard deviations. All logged November readings, as QCP-214 section 3 requires. |   |   |   |   |   |   |   |   |   |   |   |
| A. Today, and at the new target |   |   |   |   |   |   |   |   |   |   |   |
| Position | 1st TL | 1st TT | 1st C | 1st BL | 1st BT | 2nd TL | 2nd TT | 2nd C | 2nd BL | 2nd BT |   |
| Readings | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 95 |   |
| Average, mils | 3.3077 | 3.3281 | 3.1226 | 2.6419 | 2.5759 | 3.3202 | 3.3072 | 3.1112 | 2.644 | 2.5475 |   |
| Standard deviation, mils | 0.1625 | 0.1455 | 0.1596 | 0.1802 | 0.1832 | 0.2566 | 0.27 | 0.2742 | 0.2782 | 0.2755 |   |
| Lowest reading | 2.93 | 2.86 | 2.77 | 1.92 | 1.89 | 2.48 | 2.45 | 2.27 | 1.74 | 1.55 |   |
| Highest reading | 3.7 | 3.61 | 3.54 | 3.14 | 2.97 | 4.16 | 4.21 | 4.02 | 3.53 | 3.55 |   |
| Readings under 2.0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 3 |   |
| Room below, average to 2.0 (Ppl) | 2.683 | 3.0424 | 2.3452 | 1.1872 | 1.048 | 1.7149 | 1.6138 | 1.3509 | 0.7717 | 0.6625 | The three target rows follow the new target on the Limits sheet (2.7). |
| Room above, average to 4.5 (Ppu) | 2.4463 | 2.6846 | 2.8774 | 3.4367 | 3.5013 | 1.5325 | 1.4727 | 1.6885 | 2.2241 | 2.3627 |   |
| Ppk today | 2.4463 | 2.6846 | 2.3452 | 1.1872 | 1.048 | 1.5325 | 1.4727 | 1.3509 | 0.7717 | 0.6625 |   |
| Makes 1.33 today? | yes | yes | yes | NO | NO | yes | yes | yes | NO | NO |   |
| Average if target moves to the new target | 3.0077 | 3.0281 | 2.8226 | 2.3419 | 2.2759 | 3.0202 | 3.0072 | 2.8112 | 2.344 | 2.2475 |   |
| Ppk at the new target | 2.0675 | 2.3552 | 1.7185 | 0.6324 | 0.5021 | 1.3252 | 1.2434 | 0.9862 | 0.4122 | 0.2995 |   |
| Makes 1.33 at the new target? | yes | yes | yes | NO | NO | NO | NO | NO | NO | NO |   |
| Lowest average that still makes 1.33 | 2.6482 | 2.5806 | 2.6367 | 2.7191 | 2.7309 | 3.0239 | 3.0773 | 3.094 | 3.1099 | 3.0991 |   |
| Expected share under 2.0 today (normal curve) | 0 | 0 | 0 | 0.0002 | 0.0008 | 0 | 0 | 0 | 0.0103 | 0.0234 |   |
| Expected share under 2.0 at the new target | 0 | 0 | 0 | 0.0289 | 0.066 | 0 | 0.0001 | 0.0015 | 0.1081 | 0.1845 |   |
| Panels with any spot under 2.0: today, of 190 | 4 |   |   |   |   |   |   |   |   |   |   |
| Same panels if every reading dropped to the new target | 22 |   |   |   |   |   |   |   |   |   |   |
| B. Would it change if odd readings were set aside? |   |   |   |   |   |   |   |   |   |   |   |
| Position | 1st TL | 1st TT | 1st C | 1st BL | 1st BT | 2nd TL | 2nd TT | 2nd C | 2nd BL | 2nd BT |   |
| Ppk, all readings (from A) | 2.4463 | 2.6846 | 2.3452 | 1.1872 | 1.048 | 1.5325 | 1.4727 | 1.3509 | 0.7717 | 0.6625 |   |
| Ppk without check 83 (plugged gun 7) | 2.4523 | 2.6877 | 2.3967 | 1.3137 | 1.1454 | - | - | - | - | - |   |
| Average with flow changes backed out | 3.3077 | 3.3281 | 3.1226 | 2.6419 | 2.5759 | 3.3215 | 3.3084 | 3.1124 | 2.6453 | 2.5487 |   |
| Standard deviation with flow changes backed out | 0.1625 | 0.1455 | 0.1596 | 0.1802 | 0.1832 | 0.1489 | 0.1618 | 0.1774 | 0.1714 | 0.1764 |   |
| Ppk with flow changes backed out | 2.4463 | 2.6846 | 2.3452 | 1.1872 | 1.048 | 2.6385 | 2.4554 | 2.0907 | 1.2546 | 1.0372 |   |
| Steady flow alone does not bring the bottom up to 1.33, and neither does setting check 83 aside. The low bottom average is what holds it down. |   |   |   |   |   |   |   |   |   |   |   |
| C. Estimate after both fixes: flow held at 52% and guns retrimmed (trim values on Limits sheet) |   |   |   |   |   |   |   |   |   |   |   |
| Position | 1st TL | 1st TT | 1st C | 1st BL | 1st BT | 2nd TL | 2nd TT | 2nd C | 2nd BL | 2nd BT |   |
| Gun trim for this position | 0.9 | 0.9 | 1 | 1.15 | 1.15 | 0.9 | 0.9 | 1 | 1.15 | 1.15 |   |
| Estimated average at today's flow | 2.9769 | 2.9953 | 3.1226 | 3.0382 | 2.9623 | 2.9893 | 2.9776 | 3.1124 | 3.0421 | 2.931 |   |
| Estimated standard deviation | 0.1462 | 0.131 | 0.1596 | 0.2073 | 0.2107 | 0.134 | 0.1456 | 0.1774 | 0.1972 | 0.2028 |   |
| Estimated Ppk at 3.0 target | 2.2271 | 2.5334 | 2.3452 | 1.6697 | 1.5227 | 2.461 | 2.2383 | 2.0907 | 1.7618 | 1.5302 |   |
| Estimated Ppk, all spots lowered by 0.1 (2.9) | 1.9991 | 2.2788 | 2.1363 | 1.5089 | 1.3644 | 2.2122 | 2.0093 | 1.9028 | 1.5928 | 1.3659 |   |
| Estimated Ppk, all spots lowered by 0.2 (2.8) | 1.7711 | 2.0243 | 1.9274 | 1.3481 | 1.2062 | 1.9635 | 1.7804 | 1.7148 | 1.4237 | 1.2015 |   |
| Estimated Ppk, all spots lowered by 0.3 (2.7) | 1.5432 | 1.7698 | 1.7185 | 1.1872 | 1.048 | 1.7147 | 1.5514 | 1.5269 | 1.2546 | 1.0372 |   |
| 2.7 again, if spread does not grow with trim | 1.3889 | 1.5928 | 1.7185 | 1.3653 | 1.2052 | 1.5433 | 1.3963 | 1.5269 | 1.4428 | 1.1927 |   |
| Estimated panel average, mils | 3.0191 |   |   |   |   | 3.0105 |   |   |   |   |   |
| Estimated total powder against today (8 guns) | 1.0188 |   |   |   |   |   |   |   |   |   |   |
| This is an estimate, not a test result. It assumes film at a position follows its guns' trim in proportion (QCP-214: 52% flow x 0.06 mil = about 3.1 mils, so film is close to proportional to powder) and that spread grows with it. The booth trial replaces it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Flow changes**

| Why 2nd shift film moves around more |   |   |   |
|---|---|---|---|
| Measure | 1st shift | 2nd shift | What it tells us |
| Checks | 95 | 95 |   |
| Mean of panel averages, mils | 2.9952 | 2.986 | Same center on both shifts |
| Spread of panel averages (standard deviation), mils | 0.1329 | 0.2517 | 2nd shift is nearly twice as wide |
| Times flow was changed after a check | 0 | 54 | 1st shift left the recipe alone all month |
| of those, made when the average was inside its limits | 0 | 47 | No average-chart limit signal, so nothing to correct |
| Changes in the right direction (up when light, down when heavy) | 0 | 54 | The crew was reading the number correctly |
| Average size of a change, points of flow | 0 | 5.6296 |   |
| Average size the recipe figure would call for, points | 0 | 3.7784 | Changes ran larger than even a needed correction would be |
| Averages outside limits | 1 | 11 | 1st shift: check 83, plugged gun 7. 2nd shift: includes check 158, 2.616, which rounds to the limit |
| of those, with flow at 52% at the time | 1 | 0 | On 2nd shift, every one came with flow off the recipe |
| Checks made with flow at 52% | 95 | 44 |   |
| Spread of averages when flow was at 52% | 0.1329 | 0.1218 | At the recipe setting, 2nd shift is as steady as 1st |
| Spread of averages when flow was off 52% | none | 0.3251 |   |
| Spread with the flow changes backed out at 0.06 mil per point | 0.1329 | 0.1341 | Take the flow changes out and the two shifts match |
| Longest run on one side of center, average chart | 7 | 3 | 8 would be a signal. None |
| Longest run on one side of center, range chart | 5 | 9 | 2nd shift: checks 19 to 37, Nov 3-5, ran below center. A signal under QCP-214, in the good direction (smaller gap). No cause in the log; it ended on its own |
| Gauge swap and hands-off evenings (2nd shift) |   |   |   |
| Evening | Spread | Flow changes | Panel averages |
| Nov 20: 2nd shift used 1st shift's gauge, DFT-03 | 0.2112 | 4 | 3.12,  2.83,  3.19,  2.70,  3.11 |
| Nov 18: own gauge, DFT-07, flow never touched | 0.0496 | 0 | 2.94,  3.06,  2.95,  2.95,  2.98 |
| Nov 30: own gauge, largest flow changes of the month | 0.6751 | 3 | 2.93,  3.15,  2.54,  3.89,  2.10 |
| Changing gauges did not settle the numbers. Leaving the flow alone did. |   |   |   |

**Sheet: Gauge checks**

| Start-of-shift gauge checks on certified shims |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shim set KS-11, 1.98 and 4.95 mils. Allowed +/- 0.10 mil. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Gauge | Low shim reading | High shim reading | Init | Remarks | Low error | High error | OK? | Summary | DFT-03 | DFT-07 |
| 2026-11-02 | 1 | DFT-03 | 1.97 | 4.92 | LH |   | -0.01 | -0.03 | OK | Checks | 20 | 18 |
| 2026-11-02 | 2 | DFT-07 | 1.97 | 4.97 | TV |   | -0.01 | 0.02 | OK | Average error, low shim | 0.0085 | -0.01 |
| 2026-11-03 | 1 | DFT-03 | 2 | 4.95 | DM |   | 0.02 | 0 | OK | Average error, high shim | 0 | -0.0044 |
| 2026-11-03 | 2 | DFT-07 | 1.97 | 4.94 | TV |   | -0.01 | -0.01 | OK | Checks outside allowance | 0 | 0 |
| 2026-11-04 | 1 | DFT-03 | 2 | 4.99 | LH |   | 0.02 | 0.04 | OK | Largest error, either gauge | 0.04 |   |
| 2026-11-04 | 2 | DFT-07 | 1.98 | 4.93 | TV |   | 0 | -0.02 | OK |   |   |   |
| 2026-11-05 | 1 | DFT-03 | 1.97 | 4.99 | DM |   | -0.01 | 0.04 | OK |   |   |   |
| 2026-11-05 | 2 | DFT-07 | 1.98 | 4.92 | RS |   | 0 | -0.03 | OK |   |   |   |
| 2026-11-06 | 1 | DFT-03 | 1.98 | 4.92 | DM |   | 0 | -0.03 | OK |   |   |   |
| 2026-11-06 | 2 | DFT-07 | 1.96 | 4.95 | TV |   | -0.02 | 0 | OK |   |   |   |
| 2026-11-09 | 1 | DFT-03 | 1.97 | 4.96 | DM |   | -0.01 | 0.01 | OK |   |   |   |
| 2026-11-09 | 2 | DFT-07 | 1.97 | 4.95 | RS |   | -0.01 | 0 | OK |   |   |   |
| 2026-11-10 | 1 | DFT-03 | 1.99 | 4.97 | DM |   | 0.01 | 0.02 | OK |   |   |   |
| 2026-11-10 | 2 | DFT-07 | 1.95 | 4.95 | RS |   | -0.03 | 0 | OK |   |   |   |
| 2026-11-11 | 1 | DFT-03 | 1.97 | 4.95 | DM |   | -0.01 | 0 | OK |   |   |   |
| 2026-11-11 | 2 | DFT-07 | 1.95 | 4.96 | RS |   | -0.03 | 0.01 | OK |   |   |   |
| 2026-11-12 | 1 | DFT-03 | 1.98 | 4.94 | LH |   | 0 | -0.01 | OK |   |   |   |
| 2026-11-12 | 2 | DFT-07 | 1.96 | 4.95 | RS |   | -0.02 | 0 | OK |   |   |   |
| 2026-11-13 | 1 | DFT-03 | 1.97 | 4.92 | DM |   | -0.01 | -0.03 | OK |   |   |   |
| 2026-11-13 | 2 | DFT-07 | 1.98 | 4.93 | RS |   | 0 | -0.02 | OK |   |   |   |
| 2026-11-16 | 1 | DFT-03 | 2 | 4.97 | LH |   | 0.02 | 0.02 | OK |   |   |   |
| 2026-11-16 | 2 | DFT-07 | 1.94 | 4.97 | RS |   | -0.04 | 0.02 | OK |   |   |   |
| 2026-11-17 | 1 | DFT-03 | 1.97 | 4.95 | DM |   | -0.01 | 0 | OK |   |   |   |
| 2026-11-17 | 2 | DFT-07 | 1.98 | 4.91 | TV |   | 0 | -0.04 | OK |   |   |   |
| 2026-11-18 | 1 | DFT-03 | 1.98 | 4.94 | DM |   | 0 | -0.01 | OK |   |   |   |
| 2026-11-18 | 2 | DFT-07 | 1.99 | 4.93 | RS |   | 0.01 | -0.02 | OK |   |   |   |
| 2026-11-19 | 1 | DFT-03 | 2 | 4.92 | LH |   | 0.02 | -0.03 | OK |   |   |   |
| 2026-11-19 | 2 | DFT-07 | 1.97 | 4.94 | RS |   | -0.01 | -0.01 | OK |   |   |   |
| 2026-11-20 | 1 | DFT-03 | 2.01 | 4.96 | LH |   | 0.03 | 0.01 | OK |   |   |   |
| 2026-11-20 | 2 | DFT-03 | 2.02 | 4.97 | RS | DFT-07 battery dead, replaced 11/23 | 0.04 | 0.02 | OK |   |   |   |
| 2026-11-23 | 1 | DFT-03 | 2 | 4.97 | DM |   | 0.02 | 0.02 | OK |   |   |   |
| 2026-11-23 | 2 | DFT-07 | 1.97 | 4.96 | RS |   | -0.01 | 0.01 | OK |   |   |   |
| 2026-11-24 | 1 | DFT-03 | 2.01 | 4.94 | DM |   | 0.03 | -0.01 | OK |   |   |   |
| 2026-11-24 | 2 | DFT-07 | 1.98 | 4.96 | RS |   | 0 | 0.01 | OK |   |   |   |
| 2026-11-25 | 1 | DFT-03 | 1.99 | 4.94 | DM |   | 0.01 | -0.01 | OK |   |   |   |
| 2026-11-25 | 2 | DFT-07 | 1.97 | 4.97 | TV |   | -0.01 | 0.02 | OK |   |   |   |
| 2026-11-30 | 1 | DFT-03 | 1.99 | 4.93 | DM |   | 0.01 | -0.02 | OK |   |   |   |
| 2026-11-30 | 2 | DFT-07 | 1.99 | 4.93 | RS |   | 0.01 | -0.02 | OK |   |   |   |

**Sheet: Lab panels**

| Lab panels and gloss chart, both shifts in time order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orange gloss = outside the chart limit (81.0 to 87.0). Red = fails a QCP-214 requirement. Rebaked panels in the remarks were retested, passed and released. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Date | Shift | Hung | Film, mils | Gloss | Solvent rub (MEK) | Cross-hatch | Pencil | Impact, in-lb | Analyst | Gloss outside chart limit? | Gloss: run on one side | Panel result | What failed | Lower limit |
| L2-261102-1 | 2026-11-02 | 1 | 09:00 | 2.57 | 84.3 | 5 | 5B | 2H | 120 | VK |   | 1 | pass |   | 81 |
| L2-261102-2 | 2026-11-02 | 2 | 18:00 | 2.56 | 83.6 | 5 | 5B | 2H | 100 | JB |   | 1 | pass |   | 81 |
| L2-261103-1 | 2026-11-03 | 1 | 09:00 | 2.81 | 84.9 | 5 | 5B | H | 120 | VK |   | 1 | pass |   | 81 |
| L2-261103-2 | 2026-11-03 | 2 | 18:00 | 2.66 | 83.2 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261104-1 | 2026-11-04 | 1 | 09:00 | 2.59 | 83.8 | 5 | 5B | 2H | 100 | VK |   | 2 | pass |   | 81 |
| L2-261104-2 | 2026-11-04 | 2 | 18:00 | 2.58 | 85.1 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261105-1 | 2026-11-05 | 1 | 09:00 | 2.75 | 84.6 | 5 | 5B | H | 120 | VK |   | 2 | pass |   | 81 |
| L2-261105-2 | 2026-11-05 | 2 | 18:00 | 2.58 | 82.9 | 5 | 4B | 2H | 100 | JB |   | 1 | pass |   | 81 |
| L2-261106-1 | 2026-11-06 | 1 | 09:00 | 2.56 | 83.5 | 5 | 5B | 2H | 120 | VK |   | 2 | pass |   | 81 |
| L2-261106-2 | 2026-11-06 | 2 | 18:00 | 2.77 | 84.4 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261109-1 | 2026-11-09 | 1 | 09:00 | 2.57 | 85 | 5 | 5B | 2H | 100 | VK |   | 2 | pass |   | 81 |
| L2-261109-2 | 2026-11-09 | 2 | 18:00 | 2.66 | 83.7 | 5 | 5B | H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261110-1 | 2026-11-10 | 1 | 09:00 | 2.7 | 84.5 | 5 | 5B | 2H | 120 | VK |   | 1 | pass |   | 81 |
| L2-261110-2 | 2026-11-10 | 2 | 18:00 | 2.65 | 85.3 | 5 | 5B | 2H | 120 | JB |   | 2 | pass |   | 81 |
| L2-261111-1 | 2026-11-11 | 1 | 09:00 | 2.69 | 85.2 | 5 | 5B | 2H | 100 | VK |   | 3 | pass |   | 81 |
| L2-261111-2 | 2026-11-11 | 2 | 18:00 | 2.85 | 86 | 5 | 5B | 2H | 120 | JB |   | 4 | pass |   | 81 |
| L2-261112-1 | 2026-11-12 | 1 | 09:00 | 2.64 | 86.6 | 5 | 5B | H | 100 | VK |   | 5 | pass |   | 81 |
| L2-261112-2 | 2026-11-12 | 2 | 18:00 | 2.56 | 87.4 | 5 | 5B | 2H | 100 | JB | SIGNAL | 6 | pass |   | 81 |
| L2-261113-1 | 2026-11-13 | 1 | 09:00 | 2.5 | 87.9 | 4 | 5B | H | 100 | VK | SIGNAL | 7 | pass |   | 81 |
| L2-261113-2 | 2026-11-13 | 2 | 18:00 | 2.68 | 88.3 | 4 | 5B | H | 100 | JB | SIGNAL | 8 | pass |   | 81 |
| L2-261116-1 | 2026-11-16 | 1 | 09:00 | 2.66 | 88.8 | 4 | 5B | H | 80 | VK | SIGNAL | 9 | pass |   | 81 |
| L2-261116-2 | 2026-11-16 | 2 | 18:00 | 2.73 | 89.6 | 3 | 5B | H | 80 | JB | SIGNAL | 10 | FAIL | solvent | 81 |
| L2-261117-1 | 2026-11-17 | 1 | 09:00 | 2.65 | 91.2 | 3 | 5B | H | 60 | VK | SIGNAL | 11 | FAIL | gloss solvent impact | 81 |
| L2-261117-2 | 2026-11-17 | 2 | 18:00 | 2.65 | 91.7 | 3 | 5B | H | 60 | JB | SIGNAL | 12 | FAIL | gloss solvent impact | 81 |
| L2-261118-1 | 2026-11-18 | 1 | 09:00 | 2.62 | 92.4 | 2 | 5B | F | 40 | VK | SIGNAL | 13 | FAIL | gloss solvent pencil impact | 81 |
| L2-261118-2 | 2026-11-18 | 2 | 18:00 | 2.64 | 92 | 3 | 5B | F | 40 | JB | SIGNAL | 14 | FAIL | gloss solvent pencil impact | 81 |
| L2-261119-1 | 2026-11-19 | 1 | 09:00 | 2.72 | 84.1 | 5 | 5B | 2H | 120 | VK |   | 15 | pass |   | 81 |
| L2-261119-2 | 2026-11-19 | 2 | 18:00 | 2.66 | 83.5 | 5 | 5B | 2H | 100 | JB |   | 1 | pass |   | 81 |
| L2-261120-1 | 2026-11-20 | 1 | 09:00 | 2.71 | 84.8 | 5 | 5B | 2H | 120 | VK |   | 1 | pass |   | 81 |
| L2-261120-2 | 2026-11-20 | 2 | 18:00 | 2.91 | 84.2 | 5 | 5B | H | 120 | JB |   | 2 | pass |   | 81 |
| L2-261123-1 | 2026-11-23 | 1 | 09:00 | 2.75 | 83.1 | 5 | 5B | 2H | 100 | VK |   | 1 | pass |   | 81 |
| L2-261123-2 | 2026-11-23 | 2 | 18:00 | 2.53 | 84.6 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261124-1 | 2026-11-24 | 1 | 09:00 | 2.89 | 84.4 | 5 | 5B | 2H | 120 | VK |   | 2 | pass |   | 81 |
| L2-261124-2 | 2026-11-24 | 2 | 18:00 | 2.74 | 83.8 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261125-1 | 2026-11-25 | 1 | 09:00 | 2.6 | 85.2 | 5 | 5B | H | 100 | VK |   | 1 | pass |   | 81 |
| L2-261125-2 | 2026-11-25 | 2 | 18:00 | 2.8 | 83.4 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| L2-261130-1 | 2026-11-30 | 1 | 09:00 | 2.7 | 84.7 | 5 | 5B | 2H | 120 | VK |   | 1 | pass |   | 81 |
| L2-261130-2 | 2026-11-30 | 2 | 18:00 | 2.63 | 83.9 | 5 | 5B | 2H | 120 | JB |   | 1 | pass |   | 81 |
| First gloss signal |   | L2-261112-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First failed panel |   | L2-261116-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Warning, panels |   | 4 | lab panels between the first gloss signal and the first failure (one per shift) |   |   |   |   |   |   |   |   |   |   |   |   |
| After repair |   | 12 | of 12 panels from Nov 19 to Nov 30 passed |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Oven**

| Oven profiles, November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the profile reports. TC1-5 are on the door skin; TC6 is the 14 ga hinge gusset at the bottom, the slowest spot to heat. Set point 400 °F and 10.0 ft/min on every run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Time | Peak °F TC1 | Peak °F TC2 | Peak °F TC3 | Peak °F TC4 | Peak °F TC5 | Peak °F TC6 | Min ≥375 TC1 | Min ≥375 TC2 | Min ≥375 TC3 | Min ≥375 TC4 | Min ≥375 TC5 | Min ≥375 TC6 | Meets 10 to 25 min and 420 °F max? |
| L2-OV-26-44 | 2026-11-03 | 07:40 | 401 | 401 | 401 | 401 | 401 | 400 | 18.4 | 18.2 | 17.8 | 17.6 | 17.1 | 14.7 | yes |
| L2-OV-26-45 | 2026-11-10 | 07:35 | 399 | 399 | 398 | 398 | 398 | 397 | 13.2 | 13.1 | 13 | 12.8 | 12.7 | 11.2 | yes |
| L2-OV-26-46 | 2026-11-17 | 07:30 | 393 | 393 | 393 | 392 | 392 | 389 | 9.7 | 9.5 | 9.3 | 9.1 | 9 | 7 | NO |
| L2-OV-26-47 | 2026-11-19 | 05:20 | 400 | 400 | 400 | 400 | 400 | 399 | 18.4 | 18.2 | 17.8 | 17.5 | 17.4 | 14.6 | yes |
| L2-OV-26-48 | 2026-11-24 | 07:45 | 401 | 401 | 401 | 401 | 401 | 400 | 18.6 | 18.2 | 17.8 | 17.4 | 17.3 | 14.5 | yes |
| The folder had no profile after Nov 24. The runs due the weeks of Dec 1 and Dec 8 need to be checked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

## L2\_November\_2026\_Write-up\_and\_Booth\_Sheet.docx

[Open the file](output/L2_November_2026_Write-up_and_Booth_Sheet.docx) · Word document, 364 KB

**To:** Vernon Edwards, Finishing **Copy:** Kwame Tucker, 1st shift; Yolanda Price, 2nd shift  
**From:** Rachel Crawford, QC Systems **Date:** December 11, 2026

- **Thin panels:** the bottom of the panel gets about 0.7 mil less powder than the top. The 3.0 average hides it. The fix is in the gun trims.

- **2nd shift’s bounce:** the gauge is good. The extra movement comes from changing powder flow between checks. Please hold it at 52%.

- **2.7 mils in January:** the numbers don’t support it. The bottom of the panel is already too close to the minimum at 3.0.

- **Soft paint:** it was the oven burner, repaired the night of November 18. Every lab panel through November 30 has passed since. The gloss chart warned us on November 12, four days before the first soft panel.

#### Why we still pull panels when the average is 3.0

The average blends five spots, but the 2.0 minimum applies to each one. All 190 panels checked in November were lighter at the bottom than at the top, on both shifts, for every part, with both gauges.

(picture: Film readings at five positions by shift. Top positions average 3.3 mils, center 3.1, bottom 2.6, against a 2.0 minimum.)

So any dip reaches 2.0 at the bottom first. All four panels we pulled were light only at the bottom: one from a plugged gun 7 on 1st shift, and three on 2nd shift after flow had been cut to between 42 and 45%. More total flow won’t cure this, because it raises the top just as much. Guns 6, 7 and 8 feed the bottom, and each gun can be trimmed on its own.

#### Why 2nd shift sees more bouncing around

**It isn’t the gauge.** Both gauges read within 0.04 mil of the shims all month; 0.10 is allowed. On November 20, 2nd shift used 1st shift’s gauge and saw the same bounce.

(picture: Panel average charts. First shift stays inside limits except one point from a plugged gun. Second shift has eleven points outside limits, all with flow off 52 percent.)

**It’s the flow changes.** Panels vary a little even when nothing is wrong. 2nd shift turned flow up after a light panel and down after a heavy one. That’s a natural thing to do, and because the crew logged every change we can see what it did. But 47 of the 54 changes followed an average that was inside the chart limits, and the changes ran about half again too big, so each one set up the next. On November 30, flow went from 48 to 60 to 42%, and the average went from 2.5 to 3.9 to 2.1.

When flow was at 52%, 2nd shift ran as steady as 1st. All 11 of its averages outside the limits came with flow off 52%. (Its range chart had one signal, nine panels in a row slightly more even than usual on November 3 to 5. Nothing to fix there.)

#### Can we drop the target to 2.7 in January?

Not yet. The scores below compare the room between our usual film and the nearest limit with how much the film varies. We need 1.33 or better, and QCP-214 allows a lower target only if every spot would still make it. Red misses. (The workbook calls this score Ppk.)

| **Score by spot**         | **Top leading** | **Top trailing** | **Center** | **Bottom leading** | **Bottom trailing** |
|---------------------------|-----------------|------------------|------------|--------------------|---------------------|
| **1st shift, at 3.0 now** | 2.45            | 2.68             | 2.35       | **1.19**           | **1.05**            |
| **2nd shift, at 3.0 now** | 1.53            | 1.47             | 1.35       | **0.77**           | **0.66**            |
| **1st shift, at 2.7**     | 2.07            | 2.36             | 1.72       | **0.63**           | **0.50**            |
| **2nd shift, at 2.7**     | **1.325**       | **1.24**         | **0.99**   | **0.41**           | **0.30**            |

If every November reading had been 0.3 lower, 22 of the 190 checked panels would have been under 2.0 somewhere, not 4. With steady flow and retrimmed guns, I estimate every spot would pass at 3.0 and 2.9 might work, but 2.7 would still fall short. Let’s look again once we have a full month of January numbers.

#### The soft paint: is it behind us, and were we warned?

**Yes, as far as the records go.** The Zone 1 burner was dropping out, so parts weren’t hot long enough. The hinge gusset, the slowest spot to heat, needs 10 minutes at 375 °F. It got 14.7 on November 3, 11.2 on November 10 and 7.0 on November 17. Since the repair it has had 14.6 and 14.5, and all 12 lab panels have passed. Nothing either crew did at the booth caused it. My records stop at November 30, and the last oven run I have is November 24, so I’d like to see the December runs before Monday.

(picture: Gloss chart. Gloss crossed the 87 chart limit on November 12, the first soft panel was November 16, and gloss returned to about 84 after the burner repair on November 18.)

**And yes, we were warned.** Undercured paint comes out glossier. Gloss crossed its chart limit on November 12, 2nd shift. The panel still met the 80 to 90 requirement, so it passed, and the oven wasn’t checked until the regular run on November 17. A run on November 13 might well have found the burner before any panel failed. From now on, a gloss point outside 81 to 87 should mean an oven check that same shift.

#### What I’d like each of us to do

| **Who**                | **Please do**                                                                                                                                                                                                                                                                                       | **Leave alone**                         |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **1st shift, Kwame**   | Carry on as you are. On November 12 you found the plugged gun and fixed it without touching flow. That’s the pattern to follow.                                                                                                                                                                     | Flow at 52%, trims at 100%              |
| **2nd shift, Yolanda** | From Monday, start at 52% and stay there. If a chart signals, look for the cause first.                                                                                                                                                                                                             | Flow between checks; your gauge is fine |
| **Vernon, with me**    | Inspect guns 6 to 8, then run a trim trial at 52% flow before the January baseline. Suggested start: guns 6 to 8 at 115%, guns 1 to 3 at 90%, guns 4 and 5 at 100%. Measure 10 panels, then adjust. It should use about the same powder. I’ll clear the trial and any recipe change with D. Jensen. | Film target at 3.0                      |
| **Lab, Victoria**      | Call the shift lead and Maintenance on any gloss point outside 81 to 87. Send me the oven runs since November 24.                                                                                                                                                                                   | Posted chart limits, until January      |

**Vernon, two sets of racks to find by Monday, please.** These are separate from the held panels, which are settled. **(1)** Racks cured after the 18:00 lab panel on November 18, before the burner was repaired. That panel failed, and I can’t see a hold covering what ran after it. **(2)** Racks painted with flow at 45% or less: November 19, 17:00 to 19:00 and 21:00 to shift end, and November 30, 21:00 to shift end. The next panel checked was light each time, and the log shows only that panel recoated. If any racks are still here, let’s check them. If they’ve shipped, D. Jensen should decide.

Line 2 booth: hold it at 52%

For both shifts, from Monday, December 14, 2026. Read at shift start, then post at the booth.

##### What November’s tests told us

- **Thin panels come from how the guns are set, not from either crew.** The top gets about 3.3 mils and the bottom about 2.6. Vernon and Rachel are working on the guns.

- **The average moves a little even when nothing is wrong.** Chasing it with powder flow makes it move more.

- **Both gauges read true.**

- **The soft paint was an oven burner, not the booth.** It was repaired the night of November 18. Every lab panel from then through November 30 passed.

##### Every shift

1.  Start at **52% flow**, with **every gun trim at 100%**, until Vernon posts a new setting.

2.  Check your gauge on the shims.

3.  Do your five checks. Chart the average and the range.

4.  **Between checks, leave the flow and the trims alone.**

##### What you see, and what to do

[TABLE]

##### For each crew

**1st shift:** Keep doing what you’re doing. On November 12 a light panel led you to a plugged gun 7. You fixed the gun and left the flow alone. That’s just right.

**2nd shift:** Your gauge is good. When your flow was at 52%, your numbers were as steady as 1st shift’s. Set it at 52% and let it ride.

**Thank you, both crews, for logging every check and every change. That’s how we found this.**
