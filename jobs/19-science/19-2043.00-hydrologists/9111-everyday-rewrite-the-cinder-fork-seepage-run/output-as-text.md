# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HS-14\_Rev1\_Supporting\_Calculations.xlsx

[Open the file](output/HS-14_Rev1_Supporting_Calculations.xlsx) · Excel workbook, 244 KB

**Sheet: Summary**

| Cinder Fork seepage run: supporting calculations for HS-14 Rev. 1 |   |   |   |   |   |
|---|---|---|---|---|---|
| All figures on this page are live links. Net change: positive = gain, negative = loss. Uncertainties are 95 percent. |   |   |   |   |   |
| 1. 2025 run, reworked to a common 48.0 cfs release |   |   |   |   |   |
| Reach | River miles | Creek inflow, cfs | Net change, cfs | 95% uncertainty, cfs | Does it hold up? |
| Upper | 9.4 to 7.7 | 0.9 | 1.8 | 7.683 | No: zero is inside the bounds |
| Lava | 7.7 to 5.6 | - | -3.5667 | 7.1918 | No: zero is inside the bounds |
| Springs | 5.6 to 4.4 | 1.9 | 2.1667 | 6.7384 | No: zero is inside the bounds |
| Lower | 4.4 to 0.6 | 3.1 | 1.1667 | 7.3694 | No: zero is inside the bounds |
| None of the four nets can be told apart from zero. The 10.6 cfs lava loss reported in September 2025 included about 7 cfs of release change. What does hold up: with 48 cfs released, the Lava Toe carried more than 40 cfs on both days we measured it. |   |   |   |   |   |
| Lava Toe at 48 cfs | Measurements | Flow, cfs | 95% uncertainty, cfs | Lower bound, cfs | Above 40 cfs? |
| 2025-08-20 | 1 | 46.3 | 4.551 | 41.749 | Yes |
| 2025-10-08 | 5 | 45.1 | 1.0918 | 44.0082 | Yes |
| October test: CF-5 carried 3.1 cfs less than CF-1, ±1.5, before Alder Creek inflow is counted. That is a real loss somewhere in the Upper and Lava reaches together. It does not say which. |   |   |   |   |   |
| 2. Plan for 2026 |   |   |   |   |   |
| Site | Name | Repeats, total | Per visit | Site flow 95% uncertainty, cfs | Expected flow, cfs |
| CF-1 | Below Diversion Dam | 4 | 2 | 1.2613 | 48 |
| CF-3 | Lava Head | 4 | 2 | 1.3168 | 49.8667 |
| CF-5 | Lava Toe | 6 | 3 | 1.0441 | 46.3 |
| CF-6 | Below Cold Springs | 6 | 3 | 1.1564 | 50.3667 |
| CF-8 | Above Powerhouse | 6 | 3 | 1.3721 | 54.6333 |
| ALD | Alder Creek | 2 | 1 | 0.086 | 0.9 |
| DLK | Deer Lick Creek | 2 | 1 | 0.1698 | 1.9 |
| HUC | Huckleberry Creek | 2 | 1 | 0.2627 | 3.1 |
| Reach | River miles | Expected 95% uncertainty, cfs | Committee limit, cfs | Meets it? | 2025 uncertainty, cfs |
| Upper | 9.4 to 7.7 | 1.8255 | 2 | Yes | 7.683 |
| Lava | 7.7 to 5.6 | 1.6805 | 2 | Yes | 7.1918 |
| Springs | 5.6 to 4.4 | 1.5672 | 2 | Yes | 6.7384 |
| Lower | 4.4 to 0.6 | 1.8135 | 2 | Yes | 7.3694 |
| 3. Release hold, window 1 |   |   |   |   |   |
| Settling time at the farthest site, h | 12 |   |   |   |   |
| Hold starts | 2026-08-10 12:00 |   |   |   |   |
| First measurement at CF-8 | 2026-08-11 07:37 |   |   |   |   |
| Time allowed to settle, h | 19.6167 |   |   |   |   |
| Last measurement ends | 2026-08-12 16:29 |   |   |   |   |
| Hold ends | 2026-08-12 18:00 |   |   |   |   |
| Hold length, h (limit 60) | 54 |   |   |   |   |
| Least spare time, Tuesday or Wednesday, min | 39 |   |   |   |   |
| Sheets |   |   |   |   |   |
| Inputs | Limits, times, travel matrix and assumptions, each with its source |   |   |   |   |
| Oct\_repeats | October test data, scatter for 20 and 30 verticals |   |   |   |   |
| Rework\_2025 | 2025 flows adjusted to 48.0 cfs; four reaches and seven sub-reaches with bounds |   |   |   |   |
| Repeats\_2026 | Number of repeats, expected uncertainty, alternatives, fit to the day |   |   |   |   |
| Settling | Three release changes and one storm at CFPH; hold check; travel lags |   |   |   |   |
| Schedule | Crew-days minute by minute |   |   |   |   |
| Daily\_pattern | Daily rise and fall at CFPH |   |   |   |   |
| Gage\_Aug2025 | 15-minute record and working columns |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed input with its source. Everything else in the workbook is calculated from these cells and the data sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Travel times, minutes (CF\_site\_list\_and\_travel.xlsx, W. Garza, October 2025) |   |   |   |   |   |   |   |   |   |   |   |
| Input | Value | Unit | Source or reason | From \\ To | YARD | CF-1 | CF-2 | ALD | CF-3 | CF-4 | CF-5 | DLK | CF-6 | CF-7 | HUC |
| Two-sided confidence level | 0.95 |   | Committee letter, 19 March 2026 | YARD | 0 | 22 | 21 | 15 | 16 | 21 | 10 | 9 | 13 | 22 | 18 |
| Largest acceptable reach uncertainty, 95 percent | 2 | cfs | Committee letter | CF-1 | 22 | 0 | 13 | 13 | 17 | 33 | 31 | 31 | 38 | 50 | 48 |
| Release during the 2026 hold | 48 | cfs | G. Moreno, 8 April 2026 | CF-2 | 21 | 13 | 0 | 10 | 14 | 30 | 28 | 28 | 35 | 47 | 45 |
| Hold tolerance at CFDD | 0.5 | cfs | G. Moreno | ALD | 15 | 13 | 10 | 0 | 6 | 22 | 20 | 20 | 27 | 39 | 37 |
| Longest hold | 60 | h | G. Moreno | CF-3 | 16 | 17 | 14 | 6 | 0 | 22 | 20 | 20 | 27 | 39 | 37 |
| Hold start, window 1 | 2026-08-10 12:00 | PDT | Earliest start Operations allows on the Monday | CF-4 | 21 | 33 | 30 | 22 | 22 | 0 | 22 | 22 | 29 | 41 | 39 |
| Hold end, window 1 | 2026-08-12 18:00 | PDT | Set here: after both crews are due back at 17:30 on Wednesday | CF-5 | 10 | 31 | 28 | 20 | 20 | 22 | 0 | 8 | 15 | 27 | 25 |
| "Settled" tolerance on the CFPH hourly mean | 0.5 | cfs | Set here: same as the hold tolerance, one quarter of the 2.0 cfs limit | DLK | 9 | 31 | 28 | 20 | 20 | 22 | 8 | 0 | 9 | 21 | 19 |
| Meter time, one 30-vertical measurement | 50 | min | October test: 43 to 48 min. Rounded up | CF-6 | 13 | 38 | 35 | 27 | 27 | 29 | 15 | 9 | 0 | 18 | 16 |
| Re-string tagline between repeats | 10 | min | October test: 6 to 11 min. 50 + 10 covers the longest cycle (48 + 11) | CF-7 | 22 | 50 | 47 | 39 | 39 | 41 | 27 | 21 | 18 | 0 | 14 |
| Tagline and rigging, per main-stem visit | 15 | min | W. Garza, 9 April 2026 | HUC | 18 | 48 | 45 | 37 | 37 | 39 | 25 | 19 | 16 | 14 | 0 |
| Creek measurement, all in | 25 | min | W. Garza | CF-8 | 22 | 54 | 51 | 43 | 43 | 45 | 31 | 25 | 22 | 20 | 8 |
| Lunch | 30 | min | W. Garza |   |   |   |   |   |   |   |   |   |   |   |   |
| Leave yard | 07:00 |   | W. Garza |   |   |   |   |   |   |   |   |   |   |   |   |
| Back at yard, latest | 17:30 |   | W. Garza |   |   |   |   |   |   |   |   |   |   |   |   |
| Pull one logger, Wednesday | 10 | min | Assumed here |   |   |   |   |   |   |   |   |   |   |   |   |
| Gear checks at the yard, Monday from 13:00 | 60 | min | Assumed here |   |   |   |   |   |   |   |   |   |   |   |   |
| Set one logger, Monday | 20 | min | Assumed here |   |   |   |   |   |   |   |   |   |   |   |   |
| Walk and clear one main-stem section, Monday | 20 | min | Assumed here |   |   |   |   |   |   |   |   |   |   |   |   |
| At yard, Monday | 13:00 |   | W. Garza |   |   |   |   |   |   |   |   |   |   |   |   |
| Gage-reading standard uncertainty in the release adjustment | 0.1 | cfs | Assumed here: CFDD scatter during the Aug 2025 hold was 0.09 cfs (1 sigma) |   |   |   |   |   |   |   |   |   |   |   |   |
| Possible calibration difference of one meter (1 sigma) | 0.01 | of Q | Assumed here, about the accuracy usually quoted for this type of meter. Used only for the "different meters" comparison on Repeats\_2026 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Oct\_repeats**

| How well our measurements repeat: October 2025 test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Five repeats of each layout at three sites, release held at 48 cfs. Columns A to J copied from CF\_repeat\_measurement\_test\_Oct2025.xlsx. |   |   |   |   |   |   |   |   |   |   |   |
| Msmt no. | Site | Date | Start | End | Layout | Meter S/N | Discharge, cfs | Meter-reported std. uncert., % | Gage Q, cfs | Meter time, min | Gap to next, min |
| 1 | CF-1 | 2025-10-07 | 08:20 | 08:51 | 20-vertical | FT2-1187 | 47.8 | 4.5 | 48.1 | 31 | 10 |
| 2 | CF-1 | 2025-10-07 | 09:01 | 09:49 | 30-vertical | FT2-1187 | 48 | 2.6 | 48.1 | 48 | 11 |
| 3 | CF-1 | 2025-10-07 | 10:00 | 10:48 | 30-vertical | FT2-1187 | 49.1 | 2.6 | 48 | 48 | 8 |
| 4 | CF-1 | 2025-10-07 | 10:56 | 11:28 | 20-vertical | FT2-1187 | 46.1 | 4.7 | 47.9 | 32 | 8 |
| 5 | CF-1 | 2025-10-07 | 11:36 | 12:10 | 20-vertical | FT2-1187 | 49.2 | 4.8 | 48 | 34 | 11 |
| 6 | CF-1 | 2025-10-07 | 12:21 | 13:04 | 30-vertical | FT2-1187 | 49.5 | 2.6 | 47.9 | 43 | 7 |
| 7 | CF-1 | 2025-10-07 | 13:11 | 13:54 | 30-vertical | FT2-1187 | 46.8 | 2.5 | 48 | 43 | 6 |
| 8 | CF-1 | 2025-10-07 | 14:00 | 14:34 | 20-vertical | FT2-1187 | 51.2 | 4.7 | 48 | 34 | 10 |
| 9 | CF-1 | 2025-10-07 | 14:44 | 15:18 | 20-vertical | FT2-1187 | 46.7 | 4.4 | 48.1 | 34 | 6 |
| 10 | CF-1 | 2025-10-07 | 15:24 | 16:07 | 30-vertical | FT2-1187 | 47.6 | 2.7 | 47.9 | 43 |   |
| 11 | CF-5 | 2025-10-08 | 08:20 | 08:52 | 20-vertical | FT2-1187 | 42.3 | 4.5 |   | 32 | 9 |
| 12 | CF-5 | 2025-10-08 | 09:01 | 09:47 | 30-vertical | FT2-1187 | 44.4 | 2.7 |   | 46 | 6 |
| 13 | CF-5 | 2025-10-08 | 09:53 | 10:40 | 30-vertical | FT2-1187 | 45.9 | 2.6 |   | 47 | 7 |
| 14 | CF-5 | 2025-10-08 | 10:47 | 11:21 | 20-vertical | FT2-1187 | 47.4 | 4.6 |   | 34 | 10 |
| 15 | CF-5 | 2025-10-08 | 11:31 | 12:01 | 20-vertical | FT2-1187 | 44 | 4.6 |   | 30 | 11 |
| 16 | CF-5 | 2025-10-08 | 12:12 | 12:55 | 30-vertical | FT2-1187 | 45.1 | 2.6 |   | 43 | 7 |
| 17 | CF-5 | 2025-10-08 | 13:02 | 13:50 | 30-vertical | FT2-1187 | 46.4 | 2.5 |   | 48 | 7 |
| 18 | CF-5 | 2025-10-08 | 13:57 | 14:30 | 20-vertical | FT2-1187 | 46.5 | 4.3 |   | 33 | 10 |
| 19 | CF-5 | 2025-10-08 | 14:40 | 15:13 | 20-vertical | FT2-1187 | 45.3 | 4.7 |   | 33 | 10 |
| 20 | CF-5 | 2025-10-08 | 15:23 | 16:08 | 30-vertical | FT2-1187 | 43.7 | 2.7 |   | 45 |   |
| 21 | CF-8 | 2025-10-09 | 08:20 | 08:54 | 20-vertical | FT2-1204 | 53.4 | 4.7 | 53.9 | 34 | 9 |
| 22 | CF-8 | 2025-10-09 | 09:03 | 09:50 | 30-vertical | FT2-1204 | 54.7 | 2.4 | 53.8 | 47 | 6 |
| 23 | CF-8 | 2025-10-09 | 09:56 | 10:42 | 30-vertical | FT2-1204 | 53.4 | 2.8 | 53.9 | 46 | 9 |
| 24 | CF-8 | 2025-10-09 | 10:51 | 11:23 | 20-vertical | FT2-1204 | 55.2 | 4.6 | 53.9 | 32 | 11 |
| 25 | CF-8 | 2025-10-09 | 11:34 | 12:06 | 20-vertical | FT2-1204 | 54.2 | 4.7 | 53.9 | 32 | 10 |
| 26 | CF-8 | 2025-10-09 | 12:16 | 12:59 | 30-vertical | FT2-1204 | 52.4 | 2.5 | 53.9 | 43 | 7 |
| 27 | CF-8 | 2025-10-09 | 13:06 | 13:49 | 30-vertical | FT2-1204 | 55.9 | 2.7 | 53.8 | 43 | 6 |
| 28 | CF-8 | 2025-10-09 | 13:55 | 14:27 | 20-vertical | FT2-1204 | 57.1 | 4.2 | 53.9 | 32 | 8 |
| 29 | CF-8 | 2025-10-09 | 14:35 | 15:05 | 20-vertical | FT2-1204 | 50.2 | 4.6 | 53.9 | 30 | 6 |
| 30 | CF-8 | 2025-10-09 | 15:11 | 15:57 | 30-vertical | FT2-1204 | 53.7 | 2.5 | 53.8 | 46 |   |
| Scatter of repeats (1 sigma, one measurement) |   |   |   |   |   |   |   |   |   |   |   |
| Site |   | 20-vert mean, cfs | 20-vert SD, cfs | 20-vert SD, % of Q | 30-vert mean, cfs | 30-vert SD, cfs | 30-vert SD, % of Q | Meter | Mean gage Q, cfs |   |   |
| CF-1 |   | 48.2 | 2.0506 | 0.0425 | 48.2 | 1.1023 | 0.0229 | FT2-1187 | 48 |   |   |
| CF-5 |   | 45.1 | 2.0211 | 0.0448 | 45.1 | 1.0932 | 0.0242 | FT2-1187 | no gage |   |   |
| CF-8 |   | 54.02 | 2.544 | 0.0471 | 54.02 | 1.333 | 0.0247 | FT2-1204 | 53.87 |   |   |
| Pooled, 12 degrees of freedom |   |   | 2.2183 | 0.0449 |   | 1.1814 | 0.0239 |   |   |   |   |
| Degrees of freedom |   | 12 |   |   |   |   |   |   |   |   |   |
| t, two-sided 95 percent |   | 2.1788 |   |   |   |   |   |   |   |   |   |
| Mean of meter-reported uncertainty, % |   |   |   | 0.0457 |   |   | 0.026 |   |   |   |   |
| Meter time, average and longest, min |   |   | 32.4667 | 34 |   | 45.2667 | 48 |   |   |   |   |
| Gap between repeats, average and longest, min |   |   |   |   |   | 8.3704 | 11 |   |   |   |   |
| Reading: SD is close to a fixed percentage of flow at all three sites, so the percentage is carried to other sites and flows. Going from 20 to 30 verticals roughly halves the scatter for about 13 more minutes of meter time. The uncertainty the meter reports (1 sigma) agrees with the observed … |   |   |   |   |   |   |   |   |   |   |   |
| Cross-check: October net change, CF-1 to CF-5 (30-vertical results, both days at 48 cfs) |   |   |   |   |   |   |   |   |   |   |   |
| Net change, cfs (Alder Creek not measured, so not removed) |   |   |   | -3.1 |   |   |   |   |   |   |   |
| 95 percent uncertainty, cfs |   |   |   | 1.5398 |   |   |   |   |   |   |   |
| Result |   |   |   | Loss |   |   |   |   |   |   |   |
| This spans the Upper and Lava reaches together. Alder Creek adds water between the two sites, so the loss to ground would be larger than the figure shown by whatever the creek was carrying. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rework\_2025**

| 2025 seepage run reworked with 95 percent uncertainty |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flows adjusted to a common 48.0 cfs release. Measured values copied from CF\_seepage\_run\_Aug2025.xlsx. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Adjust each main-stem measurement to 48.0 cfs at the dam |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Date | Start | End | Section | Verticals | Measured Q, cfs | Meter-reported std. uncert. | Travel lag from CFDD, h | CFDD at that lag, cfs | Adjusted Q at 48.0, cfs | Scatter used, 1 sigma | Daily-pattern term, cfs | Std. uncert. of Q, cfs | 95% uncert. of Q, cfs | Basis and notes |
| CF-1 | 2025-08-19 | 08:10 | 08:44 | Good | 20 | 54.1 | 0.044 | 0 | 54.9333 | 47.1667 | 0.0449 | 0 | 2.4288 | 5.2918 | October 20-vertical scatter. Release was 55 cfs. |
| CF-2 | 2025-08-19 | 09:35 | 10:08 | Fair | 19 | 56.4 | 0.051 | 0.7424 | 54.925 | 49.475 | 0.051 | 0.0419 | 2.8784 | 6.2716 | Uneven section, so the meter-reported value. Release was 55 cfs. |
| ALD | 2025-08-19 | 10:45 | 11:02 | Fair | 12 | 0.9 | 0.062 | - | - | 0.9 | 0.062 | - | 0.0558 | 0.1216 | Creek: meter-reported value. |
| CF-3 | 2025-08-19 | 11:35 | 12:09 | Good | 20 | 56.9 | 0.046 | 1.5777 | 55.0333 | 49.8667 | 0.0449 | 0.0891 | 2.5558 | 5.5686 | October 20-vertical scatter. Still at the 55 cfs release. |
| CF-4 | 2025-08-19 | 14:05 | 14:43 | Poor | 18 | 50.2 | 0.069 | 2.3201 | 52.475 | Not usable | 0.069 | 0.1311 | 3.4677 | 7.5555 | Measured while the release change was passing. See step 2. |
| CF-5 | 2025-08-20 | 08:20 | 08:53 | Good | 20 | 46.3 | 0.045 | 3.5265 | 48 | 46.3 | 0.0449 | 0.1993 | 2.0888 | 4.551 | October 20-vertical scatter. Release was 48 cfs. |
| DLK | 2025-08-20 | 09:30 | 09:49 | Fair | 13 | 1.9 | 0.058 | - | - | 1.9 | 0.058 | - | 0.1102 | 0.2401 | Creek: meter-reported value. |
| CF-6 | 2025-08-20 | 10:20 | 10:54 | Good | 20 | 50.4 | 0.045 | 4.6402 | 48.0333 | 50.3667 | 0.0449 | 0.2622 | 2.2781 | 4.9635 | October 20-vertical scatter. Release was 48 cfs. |
| CF-7 | 2025-08-20 | 12:40 | 13:22 | Poor | 19 | 53.9 | 0.072 | 6.125 | 48.025 | 53.875 | 0.072 | 0.3461 | 3.8975 | 8.4919 | Poor section, so the meter-reported value. Side channel (1.5 cfs) was estimated, not measured. |
| HUC | 2025-08-20 | 13:55 | 14:15 | Fair | 14 | 3.1 | 0.055 | - | - | 3.1 | 0.055 | - | 0.1705 | 0.3715 | Creek: meter-reported value. |
| CF-8 | 2025-08-20 | 15:10 | 15:45 | Good | 20 | 54.6 | 0.047 | 8.1667 | 47.9667 | 54.6333 | 0.0449 | 0.4614 | 2.4942 | 5.4345 | October 20-vertical scatter. Release was 48 cfs. |
| Step 2. Why the CF-4 measurement cannot be used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release change at CFDD |   |   |   |   |   | 2025-08-19 12:15 |   |   |   |   |   |   |   |   |   |
| First sign of it expected at CF-4 |   |   |   |   |   | 2025-08-19 14:14 |   |   |   |   |   |   |   |   |   |
| Settled at CF-4 |   |   |   |   |   | 2025-08-19 15:31 |   |   |   |   |   |   |   |   |   |
| CF-4 measured, start |   |   |   |   |   | 2025-08-19 14:05 |   |   |   |   |   |   |   |   |   |
| CF-4 measured, end |   |   |   |   |   | 2025-08-19 14:43 |   |   |   |   |   |   |   |   |   |
| The flow at CF-4 was falling from one release level to the other while the crew was in the river (stage fell 0.04 ft). It cannot be tied to 55 or to 48 cfs, so the two sub-reaches that meet at CF-4 have no usable result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3. The Committee's four reaches, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach | From | To | RM from | RM to | Creek | Creek inflow, cfs | Creek 95% uncert., cfs | Upstream Q at 48.0, cfs | Downstream Q at 48.0, cfs | Net change, cfs | 95% uncert., cfs | Lower bound, cfs | Upper bound, cfs | Does it hold up? | Net before release adjustment, cfs |
| Upper | CF-1 | CF-3 | 9.4 | 7.7 | ALD | 0.9 | 0.1216 | 47.1667 | 49.8667 | 1.8 | 7.683 | -5.883 | 9.483 | No: zero is inside the bounds | 1.9 |
| Lava | CF-3 | CF-5 | 7.7 | 5.6 | - | 0 | - | 49.8667 | 46.3 | -3.5667 | 7.1918 | -10.7584 | 3.6251 | No: zero is inside the bounds | -10.6 |
| Springs | CF-5 | CF-6 | 5.6 | 4.4 | DLK | 1.9 | 0.2401 | 46.3 | 50.3667 | 2.1667 | 6.7384 | -4.5717 | 8.9051 | No: zero is inside the bounds | 2.2 |
| Lower | CF-6 | CF-8 | 4.4 | 0.6 | HUC | 3.1 | 0.3715 | 50.3667 | 54.6333 | 1.1667 | 7.3694 | -6.2027 | 8.5361 | No: zero is inside the bounds | 1.1 |
| The lava figure reported in September 2025 (10.6 cfs loss) compared a flow measured at a 55 cfs release with one measured at 48 cfs. About 7 cfs of it is the release change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4. The seven sub-reaches in the September 2025 summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach | From | To | RM from | RM to | Creek | Creek inflow, cfs | Creek 95% uncert., cfs | Upstream Q at 48.0, cfs | Downstream Q at 48.0, cfs | Net change, cfs | 95% uncert., cfs | Lower bound, cfs | Upper bound, cfs | Does it hold up? | Net before release adjustment, cfs |
| 1 | CF-1 | CF-2 | 9.4 | 8.6 | - | 0 | - | 47.1667 | 49.475 | 2.3083 | 8.2059 | -5.8975 | 10.5142 | No: zero is inside the bounds | 2.3 |
| 2 | CF-2 | CF-3 | 8.6 | 7.7 | ALD | 0.9 | 0.1216 | 49.475 | 49.8667 | -0.5083 | 8.3879 | -8.8963 | 7.8796 | No: zero is inside the bounds | -0.4 |
| 3 | CF-3 | CF-4 | 7.7 | 6.9 | - | 0 | - | 49.8667 | Not usable | - | - | - | - | No usable result | -6.7 |
| 4 | CF-4 | CF-5 | 6.9 | 5.6 | - | 0 | - | Not usable | 46.3 | - | - | - | - | No usable result | -3.9 |
| 5 | CF-5 | CF-6 | 5.6 | 4.4 | DLK | 1.9 | 0.2401 | 46.3 | 50.3667 | 2.1667 | 6.7384 | -4.5717 | 8.9051 | No: zero is inside the bounds | 2.2 |
| 6 | CF-6 | CF-7 | 4.4 | 2.8 | - | 0 | - | 50.3667 | 53.875 | 3.5083 | 9.8361 | -6.3278 | 13.3444 | No: zero is inside the bounds | 3.5 |
| 7 | CF-7 | CF-8 | 2.8 | 0.6 | HUC | 3.1 | 0.3715 | 53.875 | 54.6333 | -2.3417 | 10.0888 | -12.4304 | 7.7471 | No: zero is inside the bounds | -2.4 |
| Step 5. Flow at the Lava Toe (CF-5) with 48 cfs released |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date |   |   | No. of msmts |   |   | Mean Q, cfs |   | 95% uncert., cfs | Lower bound, cfs |   | Above 40 cfs? |   |   |   |   |
| 2025-08-20 |   |   | 1 |   |   | 46.3 |   | 4.551 | 41.749 |   | Yes |   |   |   |   |
| 2025-10-08 |   |   | 5 |   |   | 45.1 |   | 1.0918 | 44.0082 |   | Yes |   |   |   |   |
| October line uses the five 30-vertical repeats. Both results apply to 48 cfs released, at the time measured, at the Lava Toe only. They do not show the lowest flow inside the lava reach. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95 percent uncertainty = t (12 degrees of freedom, October test) x root-sum-square of the standard uncertainties. All 2025 measurements used one meter, so a calibration error largely cancels in a net change and is not added. Adjusted Q = measured Q - (CFDD at the travel lag - 48.0). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Repeats\_2026**

| Number of repeats and expected 2026 uncertainty |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every reach must come in at or under 2.0 cfs at 95 percent confidence. |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Scatter alone: same number of repeats at both ends of a reach |   |   |   |   |   |   |   |   |   |   |   |
| t, 95 percent | 2.1788 | 30-vert scatter | 0.0239 | 20-vert scatter | 0.0449 |   |   |   |   |   |   |
| Repeats per site | Upper, cfs | Lava, cfs | Springs, cfs | Lower, cfs | All four at or under 2.0? | 20-vert, worst reach, cfs |   |   |   |   |   |
| 1 | 3.6104 | 3.5494 | 3.5686 | 3.876 | No | 7.2623 |   |   |   |   |   |
| 2 | 2.5529 | 2.5098 | 2.5234 | 2.7407 | No | 5.1352 |   |   |   |   |   |
| 3 | 2.0844 | 2.0493 | 2.0603 | 2.2378 | No | 4.1929 |   |   |   |   |   |
| 4 | 1.8052 | 1.7747 | 1.7843 | 1.938 | Yes | 3.6311 |   |   |   |   |   |
| 5 | 1.6146 | 1.5874 | 1.5959 | 1.7334 | Yes | 3.2478 |   |   |   |   |   |
| 6 | 1.4739 | 1.4491 | 1.4569 | 1.5824 | Yes | 2.9648 |   |   |   |   |   |
| Repeats needed, 20-vert |   |   |   |   |   | 14 |   |   |   |   |   |
| Step 2. The plan, site by site |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | Expected Q at 48.0, cfs | Repeats per visit | Visits (one per crew) | Repeats in all | Scatter of site mean, cfs | Daily-pattern term, cfs | Gage-adjustment term, cfs | Std. uncert. of site mean, cfs | 95% uncert. of site flow, cfs | Site allowance p in HS-14 7.6, cfs |
| CF-1 | Below Diversion Dam | 48 | 2 | 2 | 4 | 0.5746 | 0 | 0.0707 | 0.5789 | 1.2613 | 0.0707 |
| CF-3 | Lava Head | 49.8667 | 2 | 2 | 4 | 0.5969 | 0.063 | 0.0707 | 0.6044 | 1.3168 | 0.0947 |
| CF-5 | Lava Toe | 46.3 | 3 | 2 | 6 | 0.4525 | 0.1409 | 0.0707 | 0.4792 | 1.0441 | 0.1576 |
| CF-6 | Below Cold Springs | 50.3667 | 3 | 2 | 6 | 0.4923 | 0.1854 | 0.0707 | 0.5307 | 1.1564 | 0.1984 |
| CF-8 | Above Powerhouse | 54.6333 | 3 | 2 | 6 | 0.534 | 0.3263 | 0.0707 | 0.6297 | 1.3721 | 0.3339 |
| ALD | Alder Creek | 0.9 | 1 | 2 | 2 | 0.0395 | - | - | 0.0395 | 0.086 |   |
| DLK | Deer Lick Creek | 1.9 | 1 | 2 | 2 | 0.0779 | - | - | 0.0779 | 0.1698 |   |
| HUC | Huckleberry Creek | 3.1 | 1 | 2 | 2 | 0.1206 | - | - | 0.1206 | 0.2627 |   |
| Step 3. Expected uncertainty in each reach, 95 percent |   |   |   |   |   |   |   |   |   |   |   |
| Reach | Limits | Expected, cfs | At or under 2.0? | If 4 repeats at every site, cfs | If the two ends had different meters, cfs | If 20 verticals, same repeats, cfs | 2025 run, cfs | 2025 net at 48.0, cfs | Chance of missing 2.0 if scatter is as in October | Chance if scatter is 20% higher |   |
| Upper | CF-1 to CF-3 | 1.8255 | Yes | 1.8255 | 2.3678 | 3.3932 | 7.683 | 1.8 | 0.0506 | 0.3106 |   |
| Lava | CF-3 to CF-5 | 1.6805 | Yes | 1.8194 | 2.241 | 3.084 | 7.1918 | -3.5667 | 0.0056 | 0.1003 |   |
| Springs | CF-5 to CF-6 | 1.5672 | Yes | 1.8755 | 2.1629 | 2.7901 | 6.7384 | 2.1667 | 0.0003 | 0.0176 |   |
| Lower | CF-6 to CF-8 | 1.8135 | Yes | 2.1309 | 2.4311 | 3.0944 | 7.3694 | 1.1667 | 0.0189 | 0.1898 |   |
| Step 4. Using the 2026 repeats themselves |   |   |   |   |   |   |   |   |   |   |   |
| Main-stem measurements, 2026 | 26 |   |   |   |   |   |   |   |   |   |   |
| Degrees of freedom from 2026 visits | 16 |   |   |   |   |   |   |   |   |   |   |
| Degrees of freedom, October + 2026 | 28 |   |   |   |   |   |   |   |   |   |   |
| t for the combined scatter | 2.0484 |   |   |   |   |   |   |   |   |   |   |
| 2026 scatter is "larger than October" above | 0.0386 |   |   |   |   |   |   |   |   |   |   |
| Spread of 3 repeats exceeded about 1 time in 20, cfs | 3.9965 |   |   |   |   |   |   |   |   |   |   |
| Range factor 3.31 is the standard table value for three repeats. The two chance columns count the final calculation in HS-14 section 7, which combines October and 2026 scatter. They are the odds that chance alone pushes a reach past 2.0 cfs. |   |   |   |   |   |   |   |   |   |   |   |
| Step 5. Does it fit the day? Minutes per crew-day against 600 available (07:00 to 17:30 less lunch) |   |   |   |   |   |   |   |   |   |   |   |
| Crew-day | Travel | Creeks | Loggers (Wed) | 2 repeats a visit | 3 repeats a visit | As planned | Spare as planned |   |   |   |   |
| Upstream half: CF-1, ALD, CF-3, CF-5 | 71 | 25 | 30 | 501 | 681 | 561 | 39 |   |   |   |   |
| Downstream half: CF-8, HUC, CF-6, DLK | 64 | 50 | 30 | 394 | 514 | 514 | 86 |   |   |   |   |
| Four repeats is the least that works on scatter alone (step 1). Once the daily rise and fall is counted, four at every site puts the Lower reach over 2.0 cfs (step 3). Six everywhere does not fit the upstream day. The plan is four at CF-1 and CF-3 and six at CF-5, CF-6 and CF-8. An even number per … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Settling**

| Time for the release to settle at CFPH |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Worked from three release changes in August 2025. CFPH is the farthest site from the dam, so it settles last. The daily pattern is removed first. |   |   |   |   |   |   |
| Release change | 5 Aug, step down | 19 Aug, step down | 27 Aug, step up | Planning value | How the planning value is set |   |
| Time of change at CFDD | 2025-08-05 08:15 | 2025-08-19 12:15 | 2025-08-27 10:15 |   |   |   |
| CFDD before, cfs (24 h average) | 61.9635 | 54.9604 | 47.9677 |   |   |   |
| CFDD after, cfs (24 to 48 h later) | 54.9594 | 48.0094 | 52.9781 |   |   |   |
| CFPH before, cfs | 69.4062 | 62.0354 | 55.0104 |   |   |   |
| CFPH after, cfs (24 to 48 h later) | 62.2833 | 54.9542 | 59.9677 |   |   |   |
| CFPH change per cfs of release change | 1.017 | 1.0187 | 0.9894 | 1.0084 | Average. A release change passes through to RM 0.6 one for one, so 2025 flows can be adjusted to a common release. |   |
| First sign of the change at CFPH, h | 7 | 7 | 7 | 7 | Shortest |   |
| Half the change has arrived, h | 8.25 | 8.25 | 8 | 8.1667 | Average. Used for site lags below. |   |
| CFPH settled, h | 11 | 11.5 | 10.5 | 12 | Longest of the three, rounded up. This is the settling time used in HS-14. |   |
| Settled = the last time the hourly mean at CFPH was more than 0.5 cfs (Inputs) from its final level. |   |   |   |   |   |   |
| Is the hold long enough? |   |   |   |   |   |   |
| Hold start, window 1 | 2026-08-10 12:00 |   |   |   |   |   |
| First measurement at CF-8 (Schedule) | 2026-08-11 07:37 |   |   |   |   |   |
| Time available to settle, h | 19.6167 |   |   |   |   |   |
| Settling time needed, h | 12 |   |   |   |   |   |
| Margin, h | 7.6167 |   |   |   |   |   |
| Latest hold start that still settles before the first CF-8 measurement | 2026-08-10 19:37 |   |   |   |   |   |
| Last measurement ends (Schedule) | 2026-08-12 16:29 |   |   |   |   |   |
| Hold end, window 1 | 2026-08-12 18:00 |   |   |   |   | Lower line: CFDD (RM 9.4) |
| Hold length, h | 54 |   |   |   |   | Upper line: CFPH (RM 0.6), daily pattern removed |
| Within the longest hold Operations allows? | Yes, 6 h spare |   |   |   |   |   |
| Travel of a release change to each site (scaled by distance from CFPH, 8.8 miles) |   |   |   |   |   |   |
| Site | River mile | Miles below CFDD | First sign, h | Half arrived, h | Settled, h |   |
| CF-1 | 9.4 | 0 | 0 | 0 | 0 |   |
| CF-2 | 8.6 | 0.8 | 0.6364 | 0.7424 | 1.0455 |   |
| CF-3 | 7.7 | 1.7 | 1.3523 | 1.5777 | 2.2216 |   |
| CF-4 | 6.9 | 2.5 | 1.9886 | 2.3201 | 3.267 |   |
| CF-5 | 5.6 | 3.8 | 3.0227 | 3.5265 | 4.9659 |   |
| CF-6 | 4.4 | 5 | 3.9773 | 4.6402 | 6.5341 |   |
| CF-7 | 2.8 | 6.6 | 5.25 | 6.125 | 8.625 |   |
| CF-8 | 0.6 | 8.8 | 7 | 8.1667 | 11.5 |   |
| Rain, 9 to 10 August 2025 (0.62 in at the yard, release steady at 55 cfs) |   |   |   |   |   |   |
| CFPH before the rain, cfs | 62.174 |   |   |   |   |   |
| Highest CFPH hourly mean, cfs | 68.6646 |   |   |   |   |   |
| Rise begins (hourly mean 0.5 cfs above before) | 2025-08-09 21:30 |   |   |   |   |   |
| Back within 0.5 cfs for good | 2025-08-11 01:15 |   |   |   |   |   |
| Duration, h | 27.75 |   |   |   |   |   |
| One storm only. HS-14 uses it as the upper end of what we have seen recover in time. Anything wetter, or 0.1 in or more forecast during the hold, moves the run to window 2. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Schedule**

| Field schedule, window 1, worked in minutes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every duration is a live link to Inputs. Repeats per visit come from Repeats\_2026. Times PDT. |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Crew | Stop | Activity | Minutes | Start | End | Crew-day | Crew | Working min | Back at yard | Spare min | Back by 17:30? |
| Mon 10 Aug | Crew 1 (Davis, Medina) | YARD | Gear checks | 60 | 13:00 | 14:00 | Mon 10 Aug | Crew 1 (Davis, Medina) | 251 | 17:11 | 19 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-1 | Drive and walk from YARD | 22 | 14:00 | 14:22 | Mon 10 Aug | Crew 2 (Garza, seasonal) | 226 | 16:46 | 44 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-1 | Walk and clear the section | 20 | 14:22 | 14:42 | Tue 11 Aug | Crew 1 (Davis, Medina) | 531 | 16:21 | 69 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | ALD | Drive and walk from CF-1 | 13 | 14:42 | 14:55 | Tue 11 Aug | Crew 2 (Garza, seasonal) | 484 | 15:34 | 116 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | ALD | Set logger | 20 | 14:55 | 15:15 | Wed 12 Aug | Crew 1 (Davis, Medina) | 514 | 16:04 | 86 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-3 | Drive and walk from ALD | 6 | 15:15 | 15:21 | Wed 12 Aug | Crew 2 (Garza, seasonal) | 561 | 16:51 | 39 | Yes |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-3 | Walk and clear the section | 20 | 15:21 | 15:41 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-3 | Set logger | 20 | 15:41 | 16:01 | Meters: Crew 1 carries S/N 1187, Crew 2 carries S/N 1204, both days. |   |   |   |   |   |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-5 | Drive and walk from CF-3 | 20 | 16:01 | 16:21 | The crews swap ends on Wednesday, so each main-stem site gets half its repeats from each meter. |   |   |   |   |   |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-5 | Walk and clear the section | 20 | 16:21 | 16:41 | The end sites of each half are seen early one day and late the other, which averages out much of the daily pattern. |   |   |   |   |   |
| Mon 10 Aug | Crew 1 (Davis, Medina) | CF-5 | Set logger | 20 | 16:41 | 17:01 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 1 (Davis, Medina) | YARD | Drive and walk from CF-5 | 10 | 17:01 | 17:11 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | YARD | Gear checks | 60 | 13:00 | 14:00 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | HUC | Drive and walk from YARD | 18 | 14:00 | 14:18 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | HUC | Set logger | 20 | 14:18 | 14:38 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | CF-8 | Drive and walk from HUC | 8 | 14:38 | 14:46 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | CF-8 | Walk and clear the section | 20 | 14:46 | 15:06 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | CF-6 | Drive and walk from CF-8 | 22 | 15:06 | 15:28 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | CF-6 | Walk and clear the section | 20 | 15:28 | 15:48 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | CF-6 | Set logger | 20 | 15:48 | 16:08 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | DLK | Drive and walk from CF-6 | 9 | 16:08 | 16:17 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | DLK | Set logger | 20 | 16:17 | 16:37 |   |   |   |   |   |   |
| Mon 10 Aug | Crew 2 (Garza, seasonal) | YARD | Drive and walk from DLK | 9 | 16:37 | 16:46 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-1 | Drive and walk from YARD | 22 | 07:00 | 07:22 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-1 | Tagline and rigging | 15 | 07:22 | 07:37 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-1 | Measurement 1 | 50 | 07:37 | 08:27 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-1 | Re-string tagline 5 to 20 ft away | 10 | 08:27 | 08:37 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-1 | Measurement 2 | 50 | 08:37 | 09:27 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | ALD | Drive and walk from CF-1 | 13 | 09:27 | 09:40 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | ALD | Creek measurement, all in | 25 | 09:40 | 10:05 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Drive and walk from ALD | 6 | 10:05 | 10:11 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Tagline and rigging | 15 | 10:11 | 10:26 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Measurement 1 | 50 | 10:26 | 11:16 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Re-string tagline 5 to 20 ft away | 10 | 11:16 | 11:26 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Measurement 2 | 50 | 11:26 | 12:16 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-3 | Lunch | 30 | 12:16 | 12:46 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Drive and walk from CF-3 | 20 | 12:46 | 13:06 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Tagline and rigging | 15 | 13:06 | 13:21 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Measurement 1 | 50 | 13:21 | 14:11 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Re-string tagline 5 to 20 ft away | 10 | 14:11 | 14:21 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Measurement 2 | 50 | 14:21 | 15:11 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Re-string tagline 5 to 20 ft away | 10 | 15:11 | 15:21 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | CF-5 | Measurement 3 | 50 | 15:21 | 16:11 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 1 (Davis, Medina) | YARD | Drive and walk from CF-5 | 10 | 16:11 | 16:21 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Drive and walk from YARD | 22 | 07:00 | 07:22 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Tagline and rigging | 15 | 07:22 | 07:37 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Measurement 1 | 50 | 07:37 | 08:27 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Re-string tagline 5 to 20 ft away | 10 | 08:27 | 08:37 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Measurement 2 | 50 | 08:37 | 09:27 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Re-string tagline 5 to 20 ft away | 10 | 09:27 | 09:37 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-8 | Measurement 3 | 50 | 09:37 | 10:27 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | HUC | Drive and walk from CF-8 | 8 | 10:27 | 10:35 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | HUC | Creek measurement, all in | 25 | 10:35 | 11:00 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-6 | Drive and walk from HUC | 16 | 11:00 | 11:16 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-6 | Lunch | 30 | 11:16 | 11:46 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-6 | Tagline and rigging | 15 | 11:46 | 12:01 |   |   |   |   |   |   |
| Tue 11 Aug | Crew 2 (Garza, seasonal) | CF-6 | Measurement 1 | 50 | 12:01 | 12:51 |   |   |   |   |   |   |

… (54 more rows in the original file)

**Sheet: Daily\_pattern**

| Daily rise and fall at CFPH during the settled 48 cfs release |   |   |   |   |   |
|---|---|---|---|---|---|
| Average CFPH flow at each clock time, less the all-day average. CFDD shows no such pattern. |   |   |   |   |   |
| First day used | 2025-08-21 | Last day used | 2025-08-26 |   |   |
| CFPH average, cfs | 55.0021 | CFDD average, cfs | 47.9937 |   |   |
| Slot | Clock time | CFPH average, cfs | Departure from all-day average, cfs | Highest, cfs | 0.8646 |
| 1 | 00:00 | 54.85 | -0.1521 | Lowest, cfs | -0.6187 |
| 2 | 00:15 | 54.85 | -0.1521 | Working day, 1 sigma, cfs | 0.4614 |
| 3 | 00:30 | 54.9 | -0.1021 | 07:00 to 17:30 |   |
| 4 | 00:45 | 54.8833 | -0.1187 |   |   |
| 5 | 01:00 | 54.9833 | -0.0188 |   |   |
| 6 | 01:15 | 55.0167 | 0.0146 |   |   |
| 7 | 01:30 | 55.0833 | 0.0813 |   |   |
| 8 | 01:45 | 55.0667 | 0.0646 |   |   |
| 9 | 02:00 | 55.1 | 0.0979 |   |   |
| 10 | 02:15 | 55.1833 | 0.1813 |   |   |
| 11 | 02:30 | 55.3 | 0.2979 |   |   |
| 12 | 02:45 | 55.3667 | 0.3646 |   |   |
| 13 | 03:00 | 55.4167 | 0.4146 |   |   |
| 14 | 03:15 | 55.45 | 0.4479 |   |   |
| 15 | 03:30 | 55.4833 | 0.4812 |   |   |
| 16 | 03:45 | 55.5333 | 0.5312 |   |   |
| 17 | 04:00 | 55.5333 | 0.5312 |   |   |
| 18 | 04:15 | 55.6167 | 0.6146 |   |   |
| 19 | 04:30 | 55.65 | 0.6479 |   |   |
| 20 | 04:45 | 55.7167 | 0.7146 |   |   |
| 21 | 05:00 | 55.75 | 0.7479 |   |   |
| 22 | 05:15 | 55.7833 | 0.7812 |   |   |
| 23 | 05:30 | 55.7833 | 0.7812 |   |   |
| 24 | 05:45 | 55.8667 | 0.8646 |   |   |
| 25 | 06:00 | 55.85 | 0.8479 |   |   |
| 26 | 06:15 | 55.8667 | 0.8646 |   |   |
| 27 | 06:30 | 55.8667 | 0.8646 |   |   |
| 28 | 06:45 | 55.7833 | 0.7812 |   |   |
| 29 | 07:00 | 55.7333 | 0.7312 |   |   |
| 30 | 07:15 | 55.7167 | 0.7146 |   |   |
| 31 | 07:30 | 55.7333 | 0.7312 |   |   |
| 32 | 07:45 | 55.7333 | 0.7312 |   |   |
| 33 | 08:00 | 55.6833 | 0.6813 |   |   |
| 34 | 08:15 | 55.6167 | 0.6146 |   |   |
| 35 | 08:30 | 55.5667 | 0.5646 |   |   |
| 36 | 08:45 | 55.5667 | 0.5646 |   |   |
| 37 | 09:00 | 55.5667 | 0.5646 |   |   |
| 38 | 09:15 | 55.55 | 0.5479 |   |   |
| 39 | 09:30 | 55.4667 | 0.4646 |   |   |
| 40 | 09:45 | 55.45 | 0.4479 |   |   |
| 41 | 10:00 | 55.4333 | 0.4313 |   |   |
| 42 | 10:15 | 55.35 | 0.3479 |   |   |
| 43 | 10:30 | 55.2667 | 0.2646 |   |   |
| 44 | 10:45 | 55.2333 | 0.2312 |   |   |
| 45 | 11:00 | 55.1833 | 0.1813 |   |   |
| 46 | 11:15 | 55.1 | 0.0979 |   |   |
| 47 | 11:30 | 55.0833 | 0.0813 |   |   |
| 48 | 11:45 | 55.0333 | 0.0312 |   |   |
| 49 | 12:00 | 54.9333 | -0.0687 |   |   |
| 50 | 12:15 | 54.85 | -0.1521 |   |   |
| 51 | 12:30 | 54.8333 | -0.1687 |   |   |
| 52 | 12:45 | 54.7667 | -0.2354 |   |   |
| 53 | 13:00 | 54.75 | -0.2521 |   |   |
| 54 | 13:15 | 54.8 | -0.2021 |   |   |
| 55 | 13:30 | 54.8 | -0.2021 |   |   |

… (41 more rows in the original file)

(1 chart on this sheet)

**Sheet: Gage\_Aug2025**

| Gage record, August 2025, 15-minute |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Columns A to D copied from CF\_gages\_15min\_Aug2025.csv (time PDT, discharge cfs). Columns E to H are formulas. |   |   |   |   |   |   |   |
| Date and time | CFDD, cfs | CFPH, cfs | CFPH qualifier | 15-min slot of day | CFPH daily pattern, cfs | CFPH less daily pattern, cfs | Trailing 1-h mean of G, cfs |
| 2025-08-01 | 62.1 | 69.4 | A | 1 | -0.1521 | 69.5521 | 69.5521 |
| 2025-08-01 00:15 | 62.1 | 69.4 | A | 2 | -0.1521 | 69.5521 | 69.5521 |
| 2025-08-01 00:30 | 62.2 | 69.6 | A | 3 | -0.1021 | 69.7021 | 69.6021 |
| 2025-08-01 00:45 | 62.1 | 69.5 | A | 4 | -0.1187 | 69.6188 | 69.6063 |
| 2025-08-01 01:00 | 62 | 69.6 | A | 5 | -0.0188 | 69.6188 | 69.6229 |
| 2025-08-01 01:15 | 61.9 | 69.5 | A | 6 | 0.0146 | 69.4854 | 69.6063 |
| 2025-08-01 01:30 | 61.9 | 69.6 | A | 7 | 0.0813 | 69.5187 | 69.5604 |
| 2025-08-01 01:45 | 62 | 69.7 | A | 8 | 0.0646 | 69.6354 | 69.5646 |
| 2025-08-01 02:00 | 61.9 | 69.6 | A | 9 | 0.0979 | 69.5021 | 69.5354 |
| 2025-08-01 02:15 | 62 | 69.6 | A | 10 | 0.1813 | 69.4188 | 69.5187 |
| 2025-08-01 02:30 | 62.1 | 69.6 | A | 11 | 0.2979 | 69.3021 | 69.4646 |
| 2025-08-01 02:45 | 62 | 69.9 | A | 12 | 0.3646 | 69.5354 | 69.4396 |
| 2025-08-01 03:00 | 62.1 | 70 | A | 13 | 0.4146 | 69.5854 | 69.4604 |
| 2025-08-01 03:15 | 62.2 | 69.9 | A | 14 | 0.4479 | 69.4521 | 69.4688 |
| 2025-08-01 03:30 | 62.1 | 69.9 | A | 15 | 0.4812 | 69.4188 | 69.4979 |
| 2025-08-01 03:45 | 62.1 | 69.9 | A | 16 | 0.5312 | 69.3688 | 69.4562 |
| 2025-08-01 04:00 | 62.1 | 70.1 | A | 17 | 0.5312 | 69.5687 | 69.4521 |
| 2025-08-01 04:15 | 62.1 | 70.2 | A | 18 | 0.6146 | 69.5854 | 69.4854 |
| 2025-08-01 04:30 | 62.2 | 70.2 | A | 19 | 0.6479 | 69.5521 | 69.5187 |
| 2025-08-01 04:45 | 62.1 | 70.3 | A | 20 | 0.7146 | 69.5854 | 69.5729 |
| 2025-08-01 05:00 | 62 | 70.2 | A | 21 | 0.7479 | 69.4521 | 69.5438 |
| 2025-08-01 05:15 | 62 | 70.3 | A | 22 | 0.7812 | 69.5187 | 69.5271 |
| 2025-08-01 05:30 | 62 | 70.4 | A | 23 | 0.7812 | 69.6188 | 69.5438 |
| 2025-08-01 05:45 | 62 | 70.3 | A | 24 | 0.8646 | 69.4354 | 69.5062 |
| 2025-08-01 06:00 | 62 | 70.2 | A | 25 | 0.8479 | 69.3521 | 69.4813 |
| 2025-08-01 06:15 | 62 | 70.4 | A | 26 | 0.8646 | 69.5354 | 69.4854 |
| 2025-08-01 06:30 | 62.1 | 70.5 | A | 27 | 0.8646 | 69.6354 | 69.4896 |
| 2025-08-01 06:45 | 62 | 70.3 | A | 28 | 0.7812 | 69.5187 | 69.5104 |
| 2025-08-01 07:00 | 62 | 70.2 | A | 29 | 0.7312 | 69.4688 | 69.5396 |
| 2025-08-01 07:15 | 62 | 70.3 | A | 30 | 0.7146 | 69.5854 | 69.5521 |
| 2025-08-01 07:30 | 62 | 70.3 | A | 31 | 0.7312 | 69.5687 | 69.5354 |
| 2025-08-01 07:45 | 62 | 70.3 | A | 32 | 0.7312 | 69.5687 | 69.5479 |
| 2025-08-01 08:00 | 62.1 | 70.3 | A | 33 | 0.6813 | 69.6188 | 69.5854 |
| 2025-08-01 08:15 | 62 | 70.3 | A | 34 | 0.6146 | 69.6854 | 69.6104 |
| 2025-08-01 08:30 | 62.1 | 70.1 | A | 35 | 0.5646 | 69.5354 | 69.6021 |
| 2025-08-01 08:45 | 62.1 | 70 | A | 36 | 0.5646 | 69.4354 | 69.5687 |
| 2025-08-01 09:00 | 62.1 | 70.1 | A | 37 | 0.5646 | 69.5354 | 69.5479 |
| 2025-08-01 09:15 | 62.1 | 70 | A | 38 | 0.5479 | 69.4521 | 69.4896 |
| 2025-08-01 09:30 | 62.1 | 69.9 | A | 39 | 0.4646 | 69.4354 | 69.4646 |
| 2025-08-01 09:45 | 62.1 | 69.8 | A | 40 | 0.4479 | 69.3521 | 69.4437 |
| 2025-08-01 10:00 | 62 | 70 | A | 41 | 0.4313 | 69.5687 | 69.4521 |
| 2025-08-01 10:15 | 62 | 69.8 | A | 42 | 0.3479 | 69.4521 | 69.4521 |
| 2025-08-01 10:30 | 62 | 69.9 | A | 43 | 0.2646 | 69.6354 | 69.5021 |
| 2025-08-01 10:45 | 62 | 69.8 | A | 44 | 0.2312 | 69.5687 | 69.5563 |
| 2025-08-01 11:00 | 62 | 69.7 | A | 45 | 0.1813 | 69.5187 | 69.5438 |
| 2025-08-01 11:15 | 62 | 69.6 | A | 46 | 0.0979 | 69.5021 | 69.5563 |
| 2025-08-01 11:30 | 62.1 | 69.6 | A | 47 | 0.0813 | 69.5187 | 69.5271 |
| 2025-08-01 11:45 | 62 | 69.5 | A | 48 | 0.0312 | 69.4688 | 69.5021 |
| 2025-08-01 12:00 | 62.1 | 69.5 | A | 49 | -0.0687 | 69.5687 | 69.5146 |
| 2025-08-01 12:15 | 62.1 | 69.4 | A | 50 | -0.1521 | 69.5521 | 69.5271 |
| 2025-08-01 12:30 | 62.1 | 69.3 | A | 51 | -0.1687 | 69.4688 | 69.5146 |
| 2025-08-01 12:45 | 62 | 69.2 | A | 52 | -0.2354 | 69.4354 | 69.5062 |
| 2025-08-01 13:00 | 62 | 69.2 | A | 53 | -0.2521 | 69.4521 | 69.4771 |
| 2025-08-01 13:15 | 62 | 69.1 | A | 54 | -0.2021 | 69.3021 | 69.4146 |
| 2025-08-01 13:30 | 62.1 | 69.1 | A | 55 | -0.2021 | 69.3021 | 69.3729 |
| 2025-08-01 13:45 | 62.1 | 69 | A | 56 | -0.2521 | 69.2521 | 69.3271 |
| 2025-08-01 14:00 | 62.1 | 69.2 | A | 57 | -0.2854 | 69.4854 | 69.3354 |

… (2,919 more rows in the original file)

## HS-14\_Seepage\_Run\_Procedure\_Rev1.docx

[Open the file](output/HS-14_Seepage_Run_Procedure_Rev1.docx) · Word document, 47 KB

Cinder Fork Bypassed Reach, RM 9.4 to RM 0.6

| Rev. | Date          | Description                           | Prepared   | Approved |
|------|---------------|---------------------------------------|------------|----------|
| 0    | 28 July 2025  | First issue, for August 2025 run      | S. Hussain | K. Clark |
| 1    | 24 April 2026 | Full replacement, for August 2026 run | H. Burke   |          |

**Changes from Rev. 0**

| Section    | Change                                                                                                                | Reason                                                                                                          |
|------------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| 2          | Five main-stem sites, not eight. CF-2, CF-4 and CF-7 dropped. Creeks kept.                                            | The Committee needs four reach totals. CF-4 and CF-7 have no good section. The time is better spent on repeats. |
| 3          | Release held at 48 cfs, with start and end times, a 12-hour settling time, and go and stop rules.                     | In 2025 the release dropped 7 cfs partway through, and the drop was counted as lava loss.                       |
| 3          | Two crews for two days, with a timed schedule. The crews swap halves on day 2.                                        | Repeats take more hours. Swapping lets any difference between the two meters cancel.                            |
| 4          | Two meters. Level loggers at the six sites without a gage.                                                            | Shows whether the river was steady at sites with no gage.                                                       |
| 5.2        | 30 verticals, not 18.                                                                                                 | In the October 2025 test, 30 verticals had about half the scatter of 20 (2.4 against 4.5 percent).              |
| 5.4, 5.5   | Four or six measurements at each main-stem site, two at each creek, not one. Rules for keeping or rejecting a repeat. | One measurement per site cannot get a reach within 2.0 cfs.                                                     |
| 5.6        | Stop if stage changes 0.02 ft during a measurement.                                                                   | Stage fell 0.04 ft at CF-4 in 2025 and the measurement could not be used.                                       |
| 6          | Repeat number, tagline position and reason for any rejection added. Files checked the same evening.                   | Needed for the uncertainty calculation. Leaves a day to replace a bad file.                                     |
| 7.1 to 7.3 | Four reaches, not seven. Flows adjusted to a 48.0 cfs release and averaged before subtracting.                        | Matches the Committee's reaches. Puts 2025 and 2026 on the same footing.                                        |
| 7.4 to 7.6 | Uncertainty worked for each reach from repeat scatter, at 95 percent. The k = 2 rule for a single discharge removed.  | Rev. 0 gave no way to put bounds on a reach.                                                                    |
| 8          | Every net change reported with its bounds. Creeks and Lava Toe flow shown separately. 2025 shown beside 2026.         | Asked for in the Committee's letter of 19 March 2026.                                                           |
| 9          | Duties added for hold notice, the go decision and daily file checks.                                                  | These had no owner in Rev. 0.                                                                                   |

#### 1. Purpose

This procedure describes how Hydrology & Water Resources measures streamflow gains and losses in the bypassed reach of Cinder Fork between the Diversion Dam and the powerhouse. Results support reporting under License Article 412, which sets a minimum flow of 40 cfs at all points in the bypassed reach.

The Cinder Fork Aquatic Technical Committee has asked for the net gain or loss in four reaches, each with an uncertainty no greater than ±2.0 cfs at 95 percent confidence. This procedure is built to meet that limit. The numbers behind it are in the workbook HS-14_Rev1_Supporting_Calculations.xlsx.

#### 2. Sites

Measure at the five main-stem sites and three creeks below, in the order given in the field schedule (3.8).

**Sites and number of measurements**

| Site | Location                                  | RM  | Tue | Wed | Total | Release lag, h |
|------|-------------------------------------------|-----|-----|-----|-------|----------------|
| CF-1 | Below Diversion Dam, at release gage CFDD | 9.4 | 2   | 2   | 4     | 0.0            |
| ALD  | Alder Creek near mouth                    | 8.1 | 1   | 1   | 2     | \-             |
| CF-3 | Lava Head                                 | 7.7 | 2   | 2   | 4     | 1.6            |
| CF-5 | Lava Toe                                  | 5.6 | 3   | 3   | 6     | 3.5            |
| DLK  | Deer Lick Creek near mouth                | 5.0 | 1   | 1   | 2     | \-             |
| CF-6 | Below Cold Springs                        | 4.4 | 3   | 3   | 6     | 4.6            |
| HUC  | Huckleberry Creek near mouth              | 2.1 | 1   | 1   | 2     | \-             |
| CF-8 | Above Powerhouse, at gage CFPH            | 0.6 | 3   | 3   | 6     | 8.2            |

**Reaches**

| Reach   | Upper limit  | Lower limit  | Creek inside the reach  |
|---------|--------------|--------------|-------------------------|
| Upper   | CF-1, RM 9.4 | CF-3, RM 7.7 | Alder Creek (ALD)       |
| Lava    | CF-3, RM 7.7 | CF-5, RM 5.6 | None                    |
| Springs | CF-5, RM 5.6 | CF-6, RM 4.4 | Deer Lick Creek (DLK)   |
| Lower   | CF-6, RM 4.4 | CF-8, RM 0.6 | Huckleberry Creek (HUC) |

Release lag is the time a release change takes to reach the site. It is used in 7.1. Cold Springs is not measured on its own. Its inflow is part of the Springs net change.

CF-2 (Old ford), CF-4 (Trail 12) and CF-7 (Split Bar) are not measured. The run therefore gives the flow at the Lava Toe but does not show whether flow is lower somewhere inside the lava reach.

#### 3. Timing

> 3.1 Run in August, during low flow, with the Diversion Dam release held at 48 cfs, steady within 0.5 cfs at gage CFDD.
>
> 3.2 Hold times are below. Each hold is 54 hours, 6 hours under the limit set by Project Operations. Use window 2 only if weather knocks out window 1.

|                  | Window 1                           | Window 2 (backup)                  |
|------------------|------------------------------------|------------------------------------|
| Hold starts      | Monday 10 August 2026, 12:00       | Monday 24 August 2026, 12:00       |
| Hold ends        | Wednesday 12 August 2026, 18:00    | Wednesday 26 August 2026, 18:00    |
| Field days       | Tuesday 11 and Wednesday 12 August | Tuesday 25 and Wednesday 26 August |
| Go or scrub call | By 10:00 Monday 10 August          | By 10:00 Monday 24 August          |

> 3.3 Allow at least 12 hours from the start of the hold to the first measurement at CF-8. In August 2025 three release changes took 10.5 to 11.5 hours to settle there. The schedule gives 19.6 hours. The first CF-8 measurement still works if the hold starts as late as 19:30 on Monday.
>
> 3.4 The Hydrologist sends Project Operations the start and end times for **both** windows in writing by **Monday 27 July 2026**. That is 10 business days before window 1. Window 2 needs its own notice by 10 August, too late to wait for the result of window 1.
>
> 3.5 The Hydrologist makes the go or scrub call to Project Operations and both crews by 10:00 on the Monday. Go only if all three are true:
>
> • Rain at the yard since Saturday morning is 0.6 in or less, and it ended by midnight Sunday. A 0.62 in storm in August 2025 raised CFPH by 6.5 cfs and took 28 hours to pass.
>
> • Less than 0.1 in of rain is forecast from Monday noon to Wednesday 18:00.
>
> • Gages CFDD and CFPH are both working.
>
> 3.6 At 07:00 on Tuesday the Hydrologist checks the gages and phones both crews. CFDD must have stayed between 47.5 and 48.5 cfs since 13:00 Monday, and the CFPH hourly average must be within 0.5 cfs of its 05:00 value. If not, Crew 2 waits at CF-8 for up to one hour and checks again. If it still fails, the Hydrologist stops the run.
>
> 3.7 Do not measure during rain. Stop and call the Hydrologist if rain starts or CFDD leaves 47.5 to 48.5 cfs. If weather leaves any main-stem site with fewer than four good measurements, repeat the whole run in window 2. If the cause is something else, ask Project Operations first, because window 2 was offered for weather only. Do not mix measurements from the two windows. The Hydrologist confirms or releases window 2 with Project Operations by Friday 14 August.
>
> 3.8 Field schedule, window 1. For window 2, use the same times 14 days later. All times PDT.

|        | People              | Meter    | Tuesday         | Wednesday       |
|--------|---------------------|----------|-----------------|-----------------|
| Crew 1 | M. Davis, N. Medina | S/N 1187 | Upstream half   | Downstream half |
| Crew 2 | W. Garza, seasonal  | S/N 1204 | Downstream half | Upstream half   |

**Monday 10 August, Crew 1**

| Stop | Arrive | Work                                   | Leave |
|------|--------|----------------------------------------|-------|
| Yard | 13:00  | Gear checks, beam check                | 14:00 |
| CF-1 | 14:22  | Walk and clear the section             | 14:42 |
| ALD  | 14:55  | Set logger                             | 15:15 |
| CF-3 | 15:21  | Walk and clear the section, set logger | 16:01 |
| CF-5 | 16:21  | Walk and clear the section, set logger | 17:01 |
| Yard | 17:11  |                                        |       |

**Monday 10 August, Crew 2**

| Stop | Arrive | Work                                   | Leave |
|------|--------|----------------------------------------|-------|
| Yard | 13:00  | Gear checks, beam check                | 14:00 |
| HUC  | 14:18  | Set logger                             | 14:38 |
| CF-8 | 14:46  | Walk and clear the section             | 15:06 |
| CF-6 | 15:28  | Walk and clear the section, set logger | 16:08 |
| DLK  | 16:17  | Set logger                             | 16:37 |
| Yard | 16:46  |                                        |       |

**Tuesday 11 August, Crew 1, meter 1187: upstream half, working down**

| Stop  | Arrive | Measurement 1  | Measurement 2  | Measurement 3  | Leave |
|-------|--------|----------------|----------------|----------------|-------|
| CF-1  | 07:22  | 07:37 to 08:27 | 08:37 to 09:27 |                | 09:27 |
| ALD   | 09:40  | 09:40 to 10:05 |                |                | 10:05 |
| CF-3  | 10:11  | 10:26 to 11:16 | 11:26 to 12:16 |                | 12:16 |
| Lunch | 12:16  |                |                |                | 12:46 |
| CF-5  | 13:06  | 13:21 to 14:11 | 14:21 to 15:11 | 15:21 to 16:11 | 16:11 |
| Yard  | 16:21  |                |                |                |       |

**Tuesday 11 August, Crew 2, meter 1204: downstream half, working up**

| Stop  | Arrive         | Measurement 1  | Measurement 2  | Measurement 3  | Leave |
|-------|----------------|----------------|----------------|----------------|-------|
| CF-8  | 07:22          | 07:37 to 08:27 | 08:37 to 09:27 | 09:37 to 10:27 | 10:27 |
| HUC   | 10:35          | 10:35 to 11:00 |                |                | 11:00 |
| Lunch | 11:16          |                |                |                | 11:46 |
| CF-6  | 11:46 (set up) | 12:01 to 12:51 | 13:01 to 13:51 | 14:01 to 14:51 | 14:51 |
| DLK   | 15:00          | 15:00 to 15:25 |                |                | 15:25 |
| Yard  | 15:34          |                |                |                |       |

**Wednesday 12 August, Crew 1, meter 1187: downstream half, working down**

| Stop    | Arrive | Measurement 1  | Measurement 2  | Measurement 3  | Leave |
|---------|--------|----------------|----------------|----------------|-------|
| DLK \*  | 07:09  | 07:09 to 07:34 |                |                | 07:44 |
| CF-6 \* | 07:53  | 08:08 to 08:58 | 09:08 to 09:58 | 10:08 to 10:58 | 11:08 |
| HUC \*  | 11:24  | 11:24 to 11:49 |                |                | 11:59 |
| Lunch   | 11:59  |                |                |                | 12:29 |
| CF-8    | 12:37  | 12:52 to 13:42 | 13:52 to 14:42 | 14:52 to 15:42 | 15:42 |
| Yard    | 16:04  |                |                |                |       |

**Wednesday 12 August, Crew 2, meter 1204: upstream half, working up**

| Stop    | Arrive | Measurement 1  | Measurement 2  | Measurement 3  | Leave |
|---------|--------|----------------|----------------|----------------|-------|
| CF-5 \* | 07:10  | 07:25 to 08:15 | 08:25 to 09:15 | 09:25 to 10:15 | 10:25 |
| CF-3 \* | 10:45  | 11:00 to 11:50 | 12:00 to 12:50 |                | 13:00 |
| Lunch   | 13:00  |                |                |                | 13:30 |
| ALD \*  | 13:36  | 13:36 to 14:01 |                |                | 14:11 |
| CF-1    | 14:24  | 14:39 to 15:29 | 15:39 to 16:29 |                | 16:29 |
| Yard    | 16:51  |                |                |                |       |

\* Pull the logger before leaving. Both crews leave the yard at 07:00 and must be back by 17:30. The times allow 15 minutes for tagline and rigging, 50 minutes a measurement, 10 minutes to re-string between repeats, 25 minutes a creek, and the drive and walk times in the site list. A creek stop is one measurement.

> 3.9 Spare time is 69 and 116 minutes on Tuesday (Crews 1 and 2) and 86 and 39 minutes on Wednesday. Use it to replace a rejected measurement. If a crew is late on Wednesday, leave the loggers in and pull them another day. If it is still late, call the Hydrologist before dropping any measurement.
>
> 3.10 Both crew leads tell Project Operations when they are out of the river on Wednesday. The release does not go up before 18:00 or before both calls are in.

#### 4. Equipment

> 4.1 Two SonTek FlowTracker2 meters with top-setting wading rods. Each crew keeps its own meter for the whole run. Run the beam check each morning and save the file.
>
> 4.2 Tagline, stakes, engineer's rule, spare batteries, field tablet. One set per crew.
>
> 4.3 Six Level TROLL 500 loggers, one each at CF-3, CF-5, CF-6, ALD, DLK and HUC, and one BaroTROLL at the yard. Record every 5 minutes. Set them deep enough to stay wet after the release drops on Monday afternoon. Tape down to the water at each when setting and pulling.
>
> 4.4 PFDs, wading boots, throw bag, satellite communicator.

#### 5. Discharge measurement

> 5.1 Choose a straight, uniform section with flow perpendicular to the tagline. Clear loose rock and weed on Monday or before starting, not during.
>
> 5.2 Use the velocity-area (mid-section) method. At main-stem sites set 30 verticals (29 is the least accepted), spaced so that none carries more than about 5 percent of the flow. At creeks set at least 12. Average each point for 40 seconds.
>
> 5.3 Measure at 0.6 depth where depth is 1.5 ft or less, and at 0.2 and 0.8 depth where it is greater.
>
> 5.4 Make the number of measurements in section 2: two per visit at CF-1 and CF-3, three per visit at CF-5, CF-6 and CF-8, one per visit at each creek. At main-stem sites take the tagline down between measurements, move it 5 to 20 ft along the channel, re-string it and set new verticals. Do not re-run the same line.
>
> 5.5 Keep every completed measurement. Reject one only for a fault you can name, such as a failed beam check, a slipped tagline or a stage change, never because it disagrees with the others. If the measurements in one visit differ by more than 4.0 cfs, check the setup and the meter file, and make one more if time allows. Keep them all.
>
> 5.6 Read the staff plate or gage at the start and end and record both. If stage changes by 0.02 ft or more during a measurement, stop and call the Hydrologist.
>
> 5.7 Do not wade where depth (ft) times velocity (ft/s) exceeds 8.

#### 6. Field records

Record site, date, start and end time, party, meter serial number, repeat number, tagline position, stage, number of verticals, largest percent of flow in one vertical, discharge, meter-reported uncertainty and rating (good, fair, poor). Record the reason for any rejected measurement and keep its file. Upload FlowTracker2 files to the project folder the same day. The Hydrologist checks Tuesday's files on Tuesday evening so that a faulty one can be replaced on Wednesday.

#### 7. Computation

> 7.1 Adjust each main-stem measurement to a release of 48.0 cfs. Read CFDD at the measurement time less the release lag in section 2.

Q_(adj) = Q_(measured) − (Q_(CFDD, lagged) − 48.0)

> 7.2 Average the adjusted measurements for each crew, then average the two crews, to get the site flow Q. Average the two measurements at each creek.
>
> 7.3 For each of the four reaches:

Net change = Q_(downstream) − Q_(upstream) − Q_(creek)

> 7.4 Work out the scatter s of one main-stem measurement, as a percent of flow. For 2026, take each measurement's percent difference from the average of its visit:

s₂₀₂₆ = √\[ sum of (percent difference)² ÷ 16 \] 16 = 26 measurements − 10 visits

> 7.5 Combine it with the October 2025 test (2.39 percent, 12 degrees of freedom):

s = √\[ (12 × 2.39² + 16 × s₂₀₂₆²) ÷ 28 \] t = 2.05

> If s₂₀₂₆ is more than 3.9 percent, it is larger than the October test can explain. Use it alone, with t = 2.12. If the number of measurements changes, change 16, 28 and t to match.
>
> 7.6 Standard uncertainty of each site flow, and 95 percent uncertainty of each net change:

u_(site) = √\[ (s × Q)² ÷ n + p² \]

U₉₅ = t × √\[ u_(upstream)² + u_(downstream)² + u_(creek)² \]

> Here n is the number of measurements at the site, and s is entered as a fraction. If the crews made different numbers, n = 4 ÷ (1/n for Crew 1 + 1/n for Crew 2). The term p allows for the daily rise and fall of flow and for gage reading, in cfs: 0.07 at CF-1, 0.09 at CF-3, 0.16 at CF-5, 0.20 at CF-6, 0.33 at CF-8. For a creek, u is the meter-reported uncertainty in cfs divided by √2.
>
> 7.7 A positive net change is a gain and a negative one is a loss. Call it a gain or a loss only if it is larger than its uncertainty. Otherwise write "not distinguishable from zero". Report to 0.1 cfs.
>
> 7.8 Expected uncertainty for this plan, if measurements repeat as they did in October 2025:

| Reach   | Expected 2026, cfs | Limit, cfs | 2025 run, cfs |
|---------|--------------------|------------|---------------|
| Upper   | ±1.8               | ±2.0       | ±7.7          |
| Lava    | ±1.7               | ±2.0       | ±7.2          |
| Springs | ±1.6               | ±2.0       | ±6.7          |
| Lower   | ±1.8               | ±2.0       | ±7.4          |

#### 8. Reporting

> 8.1 The Hydrologist sends the report to the Hydrology manager within three weeks of the run (2 September 2026 for window 1). License Compliance forwards it to the Cinder Fork Aquatic Technical Committee.
>
> 8.2 Report the four reaches in the table below. The 2025 figures are the 2025 run reworked by the method in section 7, using the October 2025 scatter for 20 verticals. They replace the September 2025 summary.

| Reach   | Creek inflow 2025, cfs | Net change 2025, cfs | Result 2025                   | Creek inflow 2026, cfs | Net change 2026, cfs | Result 2026 |
|---------|------------------------|----------------------|-------------------------------|------------------------|----------------------|-------------|
| Upper   | 0.9 ±0.1               | +1.8 ±7.7            | Not distinguishable from zero |                        |                      |             |
| Lava    | none                   | −3.6 ±7.2            | Not distinguishable from zero | none                   |                      |             |
| Springs | 1.9 ±0.2               | +2.2 ±6.7            | Not distinguishable from zero |                        |                      |             |
| Lower   | 3.1 ±0.4               | +1.2 ±7.4            | Not distinguishable from zero |                        |                      |             |

> 8.3 Also report:
>
> • Flow at the Lava Toe (CF-5) at the 48 cfs release, with its 95 percent uncertainty. State that it is above 40 cfs only if the lower bound is above 40.
>
> • Site flows with their uncertainties, and every measurement, including rejected ones and the reasons.
>
> • The CFDD and CFPH record and logger stages for the hold.
>
> • Any reach whose uncertainty came out above ±2.0 cfs, and why.
>
> 8.4 State that the results apply to a 48 cfs release under dry August conditions.

#### 9. Responsibilities

| Role               | Duty                                                                                                                                                            |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hydrologist        | Maintains this procedure. Sends the hold notice. Makes the go or scrub call and the Tuesday gage check. Checks files each evening. Computes and reports results |
| Field crew lead    | Runs the schedule, checks equipment, sets and pulls loggers, makes measurements, uploads files, confirms the crew is out of the river                           |
| Project Operations | Holds the release at 48 cfs within 0.5 cfs for the times in 3.2. Tells the Hydrologist at once if it moves                                                      |
| License Compliance | Transmits this procedure and the results to the Committee                                                                                                       |
