# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RampBook\_6.0\_log\_entry\_analysis.xlsx

[Open the file](output/RampBook_6.0_log_entry_analysis.xlsx) · Excel workbook, 4.0 MB

**Sheet: Read me**

| RampBook 6.0 log entry: analysis workbook |   |
|---|---|
| Purpose | Holds the working behind the QA report of November 19, 2026. Start at Figures: every bracketed number in the report is listed there, with a link to the cell and the source file. |
| Live and pasted | Counts, sums, values and medians are formulas over the data sheets at the back. The few results worked outside Excel (bootstrap and Wilson intervals, Fisher test, the gap and declared-list counts, the percent round trip) are pasted and say so beside them. |
| Figures | Index of figures in the report |
| Check summary | Check scale by version and reason, uncertainty, what each fault costs, and how many loads would pass if each were fixed |
| Deduct | Board feet keyed as percent: pattern of numbers keyed, and share of gross taken off |
| E-214 events | All 68, with what was keyed and what was saved |
| Species | Wrong species by ramp, picking time, cost of turning carry-forward off |
| Voids | All 293, with the time to the next Save |
| Speed | Median seconds per log by week and by scaler |
| Close load | Time on the close screen; short loads |
| Sessions | Task 4 outcome for each person |
| Hours | Window, build list, combinations tried |
| Contrast | 6.0, P4 and proposed colors |
| January gate | Size and pass marks of the check proposed for January 4 to 15 |
| Review list | Logs to look at first for settlement |
| Check loads, Check logs | L. Sorensen's workbook with the RampBook record set beside each log. Columns headed REC are from RampBook |
| Logs, Loads, UI events, Pond values | The source files as received, with helper columns at the right of Logs |
| Data checks | No duplicate rows. All 95 check loads are in the export; 2,755 of 2,758 check-scaled logs have a SAVED row and the other 3 are lost voids. Net recomputes from gross and deduct on every row. Every load is on one version only. |
| Rules used | Value = net bf x pond value / 1,000. Wrong deduct = gross less net differs from the check scaler's deduct by more than 10 bf. Wrong species = record and check scaler differ. Scalers hired this fall: S13, S14, S15. |

**Sheet: Figures**

| Figures used in the report, and where each comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| The number in square brackets in the report is the No. column here. Values are live links to the sheet named. |   |   |   |   |   |
| No. | Report section | What the figure is | Value | Taken from (sheet in this workbook) | Source file and rule |
| 1 | Section 1, 7 | Loads outside 2.0 percent, routine, 6.0 | 14 | Check summary D12 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only. Reason R only. Value is net x pond value |
| 1 | Section 1, 7 | of routine loads | 40 | Check summary D7 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 1 | Section 1, 7 | share | 0.35 | Check summary D14 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 1 | Section 1, 7 | share, low and high 95% | 0.2213 | Check summary C43 | Wilson interval |
| 1 | Section 1, 7 |   | 0.5049 | Check summary D43 |   |
| 1 | Section 1, 7 | Loads outside 2.0 percent, routine, 5.4 | 2 | Check summary B12 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 1 | Section 1, 7 | chance of a gap this wide by luck (Fisher exact) | 0.0015 | Check summary B44 |   |
| 1 | Section 1, 7 | All loads outside on 6.0, if the routine share holds for 1,900 | 665 | Check summary B49 | RB-REF-21 section 4 for 1,900 |
| 1 | Section 1, 7 | low end | 420.556 | Check summary C49 |   |
| 1 | Section 1, 7 | high end | 959.388 | Check summary D49 |   |
| 2 | Section 1 | Recorded against check scale, routine, 6.0 | -0.0135 | Check summary D10 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 2 | Section 1 | low 95% | -0.0263 | Check summary C41 | Bootstrap by load |
| 2 | Section 1 | high 95% | -0.0007 | Check summary D41 |   |
| 2 | Section 1 | Same, 5.4 | -0.0002 | Check summary B10 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 2 | Section 1 | Value not recorded on 1,900 loads, \$ | -115214 | Check summary B48 | Average per routine load x 1,900 |
| 2 | Section 1 | low end | -6154.04 | Check summary D48 |   |
| 2 | Section 1 | high end | -228540 | Check summary C48 |   |
| 3 | Section 2 | Memo figure, all 53 loads on 6.0 | -0.0183 | Check summary G10 | Includes 13 queried loads |
| 3 | Section 2 | The 13 queried loads alone | -0.0296 | Check summary E10 | Reason Q |
| 3 | Section 2 | of those, outside 2.0 percent | 11 | Check summary E12 |   |
| 4 | Section 2 | Logs with a wrong species, wrong deduct or missing, per 1,000, 6.0 | 54.0541 | Check summary D28 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only, reason R |
| 4 | Section 2 | Same, 5.4 | 1.7301 | Check summary B28 |   |
| 4 | Section 2 | Length and diameter refusals, 5.4 | 65 | UI events, columns E and G | ui\_events\_export.csv, E-120 and E-130. E-101 left out since 6.0 cannot raise it |
| 4 | Section 2 | Length and diameter refusals, 6.0 | 69 | UI events, columns E and G | ui\_events\_export.csv |
| 5 | Section 2, 7 | Deducts on routine loads, 6.0 | 259 | Check summary D22 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 5 | Section 2, 7 | wrong by more than 10 bf | 22 | Check summary D23 |   |
| 5 | Section 2, 7 | by scalers hired this fall | 57 | Check summary D24 |   |
| 5 | Section 2, 7 | of those, wrong | 0 | Check summary D25 |   |
| 5 | Section 2, 7 | Deducts on routine loads, 5.4 | 258 | Check summary B22 |   |
| 5 | Section 2, 7 | wrong by more than 10 bf | 0 | Check summary B23 |   |
| 5 | Section 2, 7 | Deducts by fall hires on queried loads | 8 | Check summary E24 |   |
| 5 | Section 2, 7 | of those, wrong | 0 | Check summary E25 |   |
| 6 | Section 1, 2 | Share of 6.0 deducts keyed as board feet, scalers who used 5.4 | 0.331 | Deduct D10 | log\_entries\_export.csv, SAVED rows. Excess of multiples of ten over 5.4 |
| 6 | Section 1, 2 | multiples of ten, 5.4 converted | 0.1795 | Deduct D7 |   |
| 6 | Section 1, 2 | multiples of ten, 6.0 | 0.451 | Deduct D8 |   |
| 6 | Section 1, 2 | multiples of ten, fall hires | 0.1577 | Deduct D9 |   |
| 6 | Section 1, 2 | week 1 | 0.4194 | Deduct D13 |   |
| 6 | Section 1, 2 | week 10 | 0.5034 | Deduct D22 |   |
| 7 | Section 2, 8 | Share of gross taken off, 5.4 | 0.0394 | Deduct D25 | log\_entries\_export.csv, SAVED rows |
| 7 | Section 2, 8 | Share of gross taken off, 6.0 | 0.0533 | Deduct D26 | log\_entries\_export.csv, SAVED rows |
| 7 | Section 2, 8 | Value lost to deducts on 1,900 loads by this route, \$ | 122961 | Deduct D33 | Second estimate. Not added to \[2\] |
| 7 | Section 2, 8 | Effect of deduct errors on routine check loads | -0.0062 | Check summary D29 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 8 | Section 2, 3 | E-214 events | 68 | E-214 events J76 | ui\_events\_export.csv |
| 8 | Section 2, 3 | board feet | 52 | E-214 events J77 | Multiple of ten, no larger than gross |
| 8 | Section 2, 3 | then saved as the right percent | 52 | E-214 events J78 |   |
| 8 | Section 2, 3 | typing slips | 16 | E-214 events J79 |   |
| 8 | Section 2, 3 | value those 68 logs carry, \$ | 20145.9 | E-214 events J80 | All of it lost under P1 |
| 8 | Section 2, 3 | share of 6.0 value in the export | 0.0143 | E-214 events J81 |   |
| 9 | Section 2 | Logs saved on 6.0 with a net of zero | 10 | Deduct B41 | log\_entries\_export.csv, SAVED rows |
| 9 | Section 2 | Same on 5.4 | 0 | Deduct B40 |   |
| 9 | Section 2 | Largest deduct on 5.4, percent of gross | 67 | Deduct B42 |   |
| 10 | Section 1, 2, 7 | Wrong species, routine, 6.0 | 40 | Check summary D17 | check\_scale\_2026.xlsx matched to log\_entries\_export.csv on load and log number, SAVED rows only |
| 10 | Section 1, 2, 7 | of logs on mixed loads | 425 | Check summary D18 |   |
| 10 | Section 1, 2, 7 | on one-species loads | 0 | Check summary D20 |   |
| 10 | Section 1, 2, 7 | of logs on one-species loads | 719 | Check summary D19 |   |
| 10 | Section 1, 2, 7 | Wrong species, routine, 5.4 | 2 | Check summary B17 |   |
| 10 | Section 1, 2, 7 | of logs on mixed loads | 511 | Check summary B18 |   |

… (57 more rows in the original file)

**Sheet: Check summary**

| Check scale results by version and reason |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Built from the Check loads and Check logs sheets. Reason R is the routine every-eighth load; Q is a load held because a mill or landowner queried it. |   |   |   |   |   |   |   |
| Only the R columns may be used to speak for all loads. Q loads were picked because somebody already doubted them. |   |   |   |   |   |   |   |
|   | 5.4.2 R | 5.4.2 Q | 6.0.1 R | 6.0.1 Q | 5.4.2 all | 6.0.1 all | How |
| Loads check-scaled | 40 | 2 | 40 | 13 | 42 | 53 |   |
| Check scale value \$ | 182494 | 10826.8 | 180215 | 78120.8 | 193321 | 258336 | Net x pond value |
| Recorded value \$ | 182455 | 10769.3 | 177789 | 75808.7 | 193225 | 253598 | Saved logs only |
| Recorded against check scale, all loads together | -0.0002 | -0.0053 | -0.0135 | -0.0296 | -0.0005 | -0.0183 | 6.0.1 all is the 1.8 percent in the memo |
| Average difference per load \$ | -0.9675 | -28.75 | -60.6387 | -177.854 | -2.2905 | -89.3896 |   |
| Loads outside 2.0 percent | 2 | 0 | 14 | 11 | 2 | 25 | Section 4.2 applies to each load |
| of which under | 0 | 0 | 11 | 11 | 0 | 22 |   |
| Share outside | 0.05 | 0 | 0.35 | 0.8462 | 0.0476 | 0.4717 |   |
| Logs on the ground | 1156 | 66 | 1147 | 389 | 1222 | 1536 |   |
| Logs missing from the record | 0 | 0 | 3 | 0 | 0 | 3 | Tag on the ground, no SAVED row |
| Logs with wrong species | 2 | 2 | 40 | 12 | 4 | 52 |   |
| logs on mixed loads that were recorded | 511 | 35 | 425 | 146 | 546 | 571 | Load ticket declares two or more species |
| logs on one-species loads | 645 | 31 | 719 | 243 | 676 | 962 |   |
| wrong species on one-species loads | 0 | 0 | 0 | 0 | 0 | 0 |   |
| wrong species, carried forward | 0 | 0 | 39 | 12 | 0 | 51 |   |
| Logs with a deduct on the check scale | 258 | 14 | 259 | 84 | 272 | 343 |   |
| recorded deduct wrong by more than 10 bf | 0 | 0 | 22 | 16 | 0 | 38 | 10 bf is L. Sorensen's limit for agreement between scalers |
| deducts by scalers hired this fall | 0 | 0 | 57 | 8 | 0 | 65 |   |
| wrong deducts by scalers hired this fall | 0 | 0 | 0 | 0 | 0 | 0 |   |
| number keyed equals the board feet and the record is off | 0 | 0 | 42 | 22 | 0 | 64 | Any size of error |
| Logs with any of the three faults | 2 | 2 | 62 | 27 | 4 | 89 | Missing, wrong species or wrong deduct; a log with two counts once |
| per thousand logs on the ground | 1.7301 | 30.303 | 54.0541 | 69.4087 | 3.2733 | 57.9427 |   |
| Effect of deduct errors, % of check value | 0.0002 | -0.0005 | -0.0062 | -0.033 | 0.0002 | -0.0143 | Recorded value less value with the check scaler's deduct |
| Effect of species errors, % of check value | 0.0002 | -0.0135 | -0.0012 | 0 | -0.0006 | -0.0008 | Net of overs and unders |
| Species errors, sum of overs and unders ignoring sign, \$ | 27.4 | 146.4 | 2675.65 | 1068.4 | 173.8 | 3744.05 |   |
| Effect of missing logs, % of check value | 0 | 0 | -0.0048 | 0 | 0 | -0.0033 |   |
| Loads outside 2.0 percent if species had been right | 2 | 0 | 7 | 9 | 2 | 16 |   |
| Loads outside if deducts had been right | 2 | 0 | 13 | 3 | 2 | 16 |   |
| Loads outside if missing logs were restored | 2 | 0 | 13 | 11 | 2 | 24 |   |
| Loads outside if all three were right | 2 | 0 | 4 | 0 | 2 | 4 | What is left is ordinary difference between two scalers |
| Uncertainty (routine loads, 6.0.1) |   |   |   |   |   |   |   |
| These intervals are computed outside the workbook and pasted as values: load-level bootstrap, 20,000 resamples of the 40 routine loads; Wilson interval for shares; Fisher exact test. |   |   |   |   |   |   |   |
| Quantity | Estimate | Low 95% | High 95% |   |   |   |   |
| Recorded against check scale | -0.0135 | -0.0263 | -0.0007 |   |   |   |   |
| Average difference per load \$ | -60.6387 | -120.284 | -3.239 |   |   |   |   |
| Share of loads outside 2.0 percent | 0.35 | 0.2213 | 0.5049 |   |   |   |   |
| Fisher exact test, 14 of 40 against 2 of 40, two-sided p | 0.0015 |   |   |   |   |   |   |
| Carried to all loads scaled September 8 to November 13 |   |   |   |   |   |   |   |
| All loads (RB-REF-21 section 4) | 1900 |   |   |   |   |   |   |
| Recorded value against check scale, \$ | -115214 | -228540 | -6154.04 |   |   |   | Columns C and D are the 95 percent range |
| Loads outside 2.0 percent | 665 | 420.556 | 959.388 |   |   |   |   |

**Sheet: Deduct**

| Deduct: board feet keyed into a percent field |   |   |   |   |
|---|---|---|---|---|
| Two independent looks: the check scale (Check logs sheet) and the pattern of numbers keyed in all 320 loads exported on 6.0.1. |   |   |   |   |
| A true percent lands on a multiple of ten about 18 times in 100. Board feet are always keyed in tens. Extra multiples of ten on 6.0.1 are therefore board feet. |   |   |   |   |
| Share of deducts that are a multiple of ten percent | Deducts | Multiples of 10 | Share |   |
| 5.4.2, converted to percent | 2056 | 369 | 0.1795 |   |
| 6.0.1, scalers who used 5.4 | 1869 | 843 | 0.451 |   |
| 6.0.1, hired this fall | 222 | 35 | 0.1577 |   |
| Estimated share keyed in board feet, scalers who used 5.4 |   |   | 0.331 | (6.0 share less 5.4 share) / (1 less 5.4 share) |
| By week on 6.0.1, scalers who used 5.4 | Deducts | Multiples of 10 | Share |   |
| 1 | 217 | 91 | 0.4194 |   |
| 2 | 203 | 87 | 0.4286 |   |
| 3 | 208 | 88 | 0.4231 |   |
| 4 | 187 | 83 | 0.4439 |   |
| 5 | 191 | 88 | 0.4607 |   |
| 6 | 191 | 93 | 0.4869 |   |
| 7 | 160 | 72 | 0.45 |   |
| 8 | 198 | 96 | 0.4848 |   |
| 9 | 167 | 71 | 0.4251 |   |
| 10 | 147 | 74 | 0.5034 | No decline. They are not growing out of it. |
| Share of gross volume taken off | Gross bf | Deducted bf | Share |   |
| 5.4.2, all | 2048220 | 80680 | 0.0394 |   |
| 6.0.1, all | 2017070 | 107480 | 0.0533 |   |
| 6.0.1, scalers who used 5.4 | 1789890 | 99420 | 0.0555 |   |
| 6.0.1, hired this fall | 227180 | 8060 | 0.0355 |   |
| Extra taken off on 6.0.1, points of gross |   |   | 0.0139 | 95% range 0.94 to 1.83 points, bootstrap by load, pasted from outside the workbook |
| Same as a share of net |   |   | 0.0145 |   |
| Saved value on 6.0.1 export, \$ |   |   | 1,410,995.95 |   |
| Value not recorded, per load, \$ |   |   | 64.7161 |   |
| Carried to 1,900 loads, \$ |   |   | 122961 | Assumes logs had the same defect in summer and fall. On routine check loads the check scalers took off 4.2% of gross on 5.4.2 loads and 3.6% on 6.0.1 loads, so there is no sign of more defect in the fall. |
| Check scalers' own deducts, routine loads | Gross bf | Deduct bf | Share |   |
| 5.4.2 | 247740 | 10500 | 0.0424 |   |
| 6.0.1 | 251770 | 9080 | 0.0361 |   |
| Logs saved with a net of zero | Count |   |   |   |
| 5.4.2 | 0 |   |   |   |
| 6.0.1 (all keyed 100) | 10 |   |   |   |
| Largest deduct on 5.4.2, % of gross | 67 |   |   |   |
| Does a whole percent carry board feet faithfully? (item E02) |   |   |   |   |
| 5.4.2 deducts run through the host formula | 2056 |   |   |   |
| net differs from gross less deduct | 3 |   |   | All three by 10 bf, on logs of 1,100 bf or more. Computed outside the workbook, pasted. |

**Sheet: E-214 events**

| The 68 E-214 "Invalid value" events and what was saved next |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Board feet: a multiple of ten no larger than the gross. All of these were then saved as the matching percent. |   |   |   |   |   |   |   |   |   |   |   |
| Last column: value the log would have lost if 6.0 had capped the entry at 100 (P1), since a 100 percent deduct leaves a net of zero. |   |   |   |   |   |   |   |   |   |   |   |
| event\_at | load\_id | log\_no | scaler\_id | keyed | gross bf | keyed / gross % | saved % | within 1 point | reads as | net bf saved | value saved \$ |
| 2026-09-08 06:59 | NOT-26-03661 | 22 | S03 | 130 | 360 | 36.1111 | 36 | 1 | board feet | 230 | 179.4 |
| 2026-09-08 07:49 | NOT-26-03665 | 15 | S01 | 110 | 310 | 35.4839 | 35 | 1 | board feet | 200 | 156 |
| 2026-09-10 08:02 | MAP-26-05772 | 26 | S04 | 148 | 140 | 105.714 | 14 | 0 | typing slip | 120 | 86.4 |
| 2026-09-15 06:36 | CRS-26-02655 | 32 | S09 | 331 | 210 | 157.619 | 33 | 0 | typing slip | 140 | 109.2 |
| 2026-09-15 07:27 | CRS-26-02656 | 30 | S07 | 140 | 760 | 18.4211 | 18 | 1 | board feet | 620 | 483.6 |
| 2026-09-15 07:54 | CRS-26-02660 | 3 | S08 | 310 | 610 | 50.8197 | 51 | 1 | board feet | 300 | 234 |
| 2026-09-16 07:17 | NOT-26-03703 | 20 | S01 | 570 | 1400 | 40.7143 | 41 | 1 | board feet | 830 | 99.6 |
| 2026-09-17 07:16 | MAP-26-05820 | 6 | S06 | 140 | 550 | 25.4545 | 25 | 1 | board feet | 410 | 319.8 |
| 2026-09-17 07:29 | MAP-26-05821 | 13 | S04 | 120 | 840 | 14.2857 | 14 | 1 | board feet | 720 | 561.6 |
| 2026-09-17 07:48 | MAP-26-05823 | 21 | S06 | 147 | 70 | 210 | 14 | 0 | typing slip | 60 | 30.6 |
| 2026-09-17 07:51 | MAP-26-05824 | 10 | S04 | 105 | 220 | 47.7273 | 5 | 0 | typing slip | 210 | 113.4 |
| 2026-09-18 07:28 | GOS-26-04985 | 15 | S11 | 160 | 740 | 21.6216 | 22 | 1 | board feet | 580 | 452.4 |
| 2026-09-18 07:42 | GOS-26-04986 | 7 | S10 | 150 | 540 | 27.7778 | 28 | 1 | board feet | 390 | 304.2 |
| 2026-09-18 07:47 | GOS-26-04986 | 23 | S10 | 186 | 170 | 109.412 | 18 | 0 | typing slip | 140 | 100.8 |
| 2026-09-18 07:48 | GOS-26-04986 | 24 | S10 | 150 | 380 | 39.4737 | 39 | 1 | board feet | 230 | 179.4 |
| 2026-09-23 07:02 | MAP-26-05871 | 21 | S05 | 110 | 220 | 50 | 50 | 1 | board feet | 110 | 59.4 |
| 2026-09-23 07:23 | MAP-26-05876 | 16 | S06 | 108 | 260 | 41.5385 | 8 | 0 | typing slip | 240 | 187.2 |
| 2026-09-24 06:30 | NOT-26-03750 | 2 | S02 | 260 | 920 | 28.2609 | 28 | 1 | board feet | 660 | 369.6 |
| 2026-09-24 06:31 | NOT-26-03749 | 18 | S03 | 107 | 140 | 76.4286 | 7 | 0 | typing slip | 130 | 93.6 |
| 2026-09-24 06:37 | NOT-26-03750 | 28 | S02 | 240 | 480 | 50 | 50 | 1 | board feet | 240 | 134.4 |
| 2026-09-24 06:52 | NOT-26-03752 | 22 | S03 | 253 | 80 | 316.25 | 25 | 0 | typing slip | 60 | 43.2 |
| 2026-09-30 06:56 | CRS-26-02755 | 3 | S09 | 190 | 1010 | 18.8119 | 19 | 1 | board feet | 820 | 1074.2 |
| 2026-09-30 07:03 | CRS-26-02755 | 25 | S09 | 170 | 330 | 51.5152 | 52 | 1 | board feet | 160 | 124.8 |
| 2026-09-30 07:14 | CRS-26-02757 | 29 | S07 | 320 | 740 | 43.2432 | 43 | 1 | board feet | 420 | 550.2 |
| 2026-10-01 06:38 | GOS-26-05089 | 14 | S10 | 130 | 290 | 44.8276 | 45 | 1 | board feet | 160 | 140.8 |
| 2026-10-01 06:47 | MAP-26-05926 | 10 | S05 | 260 | 610 | 42.623 | 43 | 1 | board feet | 350 | 206.5 |
| 2026-10-01 07:07 | MAP-26-05927 | 3 | S04 | 140 | 610 | 22.9508 | 23 | 1 | board feet | 470 | 366.6 |
| 2026-10-01 07:32 | MAP-26-05928 | 9 | S06 | 210 | 670 | 31.3433 | 31 | 1 | board feet | 460 | 358.8 |
| 2026-10-01 07:53 | GOS-26-05093 | 8 | S12 | 210 | 420 | 50 | 50 | 1 | board feet | 210 | 113.4 |
| 2026-10-08 06:56 | GOS-26-05138 | 32 | S11 | 120 | 610 | 19.6721 | 20 | 1 | board feet | 490 | 274.4 |
| 2026-10-08 07:06 | GOS-26-05135 | 11 | S10 | 210 | 760 | 27.6316 | 28 | 1 | board feet | 550 | 429 |
| 2026-10-08 07:36 | CRS-26-02807 | 15 | S09 | 202 | 50 | 404 | 20 | 0 | typing slip | 40 | 21.2 |
| 2026-10-09 07:13 | MAP-26-05973 | 6 | S05 | 140 | 270 | 51.8519 | 52 | 1 | board feet | 130 | 114.4 |
| 2026-10-09 07:14 | NOT-26-03847 | 11 | S02 | 110 | 260 | 42.3077 | 42 | 1 | board feet | 150 | 81 |
| 2026-10-09 07:27 | NOT-26-03852 | 5 | S01 | 130 | 260 | 50 | 50 | 1 | board feet | 130 | 101.4 |
| 2026-10-09 07:29 | MAP-26-05970 | 24 | S04 | 107 | 140 | 76.4286 | 7 | 0 | typing slip | 130 | 163.8 |
| 2026-10-12 06:50 | GOS-26-05187 | 23 | S11 | 120 | 260 | 46.1538 | 46 | 1 | board feet | 140 | 109.2 |
| 2026-10-12 07:15 | NOT-26-03906 | 29 | S03 | 460 | 920 | 50 | 50 | 1 | board feet | 460 | 257.6 |
| 2026-10-12 07:18 | NOT-26-03901 | 2 | S02 | 140 | 1200 | 11.6667 | 12 | 1 | board feet | 1060 | 826.8 |
| 2026-10-12 07:22 | NOT-26-03908 | 23 | S01 | 150 | 840 | 17.8571 | 18 | 1 | board feet | 690 | 538.2 |
| 2026-10-12 07:29 | GOS-26-05194 | 17 | S12 | 150 | 680 | 22.0588 | 22 | 1 | board feet | 530 | 413.4 |
| 2026-10-13 07:12 | CRS-26-02853 | 2 | S07 | 140 | 1100 | 12.7273 | 13 | 1 | board feet | 960 | 537.6 |
| 2026-10-13 07:21 | CRS-26-02848 | 16 | S08 | 150 | 420 | 35.7143 | 36 | 1 | board feet | 270 | 210.6 |
| 2026-10-13 07:22 | CRS-26-02847 | 14 | S09 | 170 | 610 | 27.8689 | 28 | 1 | board feet | 440 | 343.2 |
| 2026-10-20 07:07 | NOT-26-03955 | 24 | S02 | 120 | 920 | 13.0435 | 13 | 1 | board feet | 800 | 704 |
| 2026-10-21 06:59 | MAP-26-06067 | 1 | S05 | 120 | 400 | 30 | 30 | 1 | board feet | 280 | 246.4 |
| 2026-10-21 07:03 | MAP-26-06067 | 14 | S05 | 120 | 480 | 25 | 25 | 1 | board feet | 360 | 280.8 |
| 2026-10-21 07:03 | MAP-26-06069 | 10 | S13 | 107 | 140 | 76.4286 | 7 | 0 | typing slip | 130 | 68.9 |
| 2026-10-23 07:05 | CRS-26-02900 | 25 | S15 | 170 | 120 | 141.667 | 17 | 0 | typing slip | 100 | 53 |
| 2026-10-29 06:41 | GOS-26-05284 | 4 | S10 | 150 | 580 | 25.8621 | 26 | 1 | board feet | 430 | 378.4 |
| 2026-10-29 06:52 | MAP-26-06115 | 1 | S04 | 310 | 990 | 31.3131 | 31 | 1 | board feet | 680 | 380.8 |
| 2026-10-29 07:20 | CRS-26-02946 | 17 | S08 | 130 | 360 | 36.1111 | 36 | 1 | board feet | 230 | 301.3 |
| 2026-10-29 07:28 | CRS-26-02949 | 8 | S07 | 160 | 1400 | 11.4286 | 11 | 1 | board feet | 1250 | 975 |
| 2026-10-29 07:28 | MAP-26-06117 | 6 | S06 | 208 | 50 | 416 | 20 | 0 | typing slip | 40 | 28.8 |
| 2026-10-29 07:34 | GOS-26-05290 | 21 | S11 | 331 | 30 | 1103.33 | 33 | 0 | typing slip | 20 | 14.4 |
| 2026-11-02 06:45 | NOT-26-04054 | 23 | S01 | 140 | 400 | 35 | 35 | 1 | board feet | 260 | 202.8 |

… (18 more rows in the original file)

**Sheet: Species**

| Species carried forward |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Check loads, both reasons, 6.0.1. A wrong species is a log where the check scaler and the record disagree. |   |   |   |   |   |   |   |
| Ramp | Wrong | Logs recorded | Share of logs | Mixed logs | Share of mixed | Mixed loads of 80 in export |   |
| Creswell | 0 | 350 | 0 | 0 | 0 | 7 |   |
| Goshen | 17 | 465 | 0.0366 | 141 | 0.1206 | 21 |   |
| Mapleton | 24 | 316 | 0.0759 | 261 | 0.092 | 60 |   |
| Noti | 11 | 402 | 0.0274 | 169 | 0.0651 | 35 |   |
| Total | 52 | 1533 | 0.0339 | 571 | 0.0911 | 123 |   |
| How the 6.0.1 error arose (all check loads) | Count |   |   |   |   |   |   |
| Carried forward from the log before | 51 |   |   |   |   |   |   |
| Picked from the list | 1 |   |   |   |   |   |   |
| Recorded species was on the declared list, so the dot was green | 51 |   |   |   |   |   | Counted outside the workbook from Check logs and Loads, pasted |
| by scalers hired this fall | 8 |   |   |   |   |   |   |
| Is the declared list good enough to build keys from? | Saved logs | Not on list | Share |   |   |   |   |
| 5.4.2 | 9299 | 7 | 0.0008 |   |   |   |   |
| 6.0.1 | 9285 | 9 | 0.001 |   |   |   | Pasted counts |
| Time to choose a species, saved logs | Logs | Median sec |   |   |   |   |   |
| 5.4.2, species key | 9299 | 1 |   |   |   |   |   |
| 6.0.1, picked from the list | 1406 | 3.4065 |   |   |   |   |   |
| Cost of turning carry-forward off before 6.1 | Logs per load | Picked now | Extra sec per load |   |   |   |   |
| Goshen | 29.1875 | 3.4375 | 87.7174 |   |   |   |   |
| Mapleton | 28.7875 | 7.5625 | 72.303 |   |   |   |   |
| Noti | 29 | 4.75 | 82.6076 |   |   |   |   |
| Creswell | 29.0875 | 1.825 | 92.8697 |   |   |   | Every log not already picked would take the median picking time |

**Sheet: Voids**

| All 293 voids, what happened next |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mis-hit: the next Save came within 2 seconds of the void, so the thumb was on its way to SAVE. Correction: the log was keyed again with something changed. |   |   |   |   |   |   |   |   |   |   |   |
| The two tests agree on every one of the 293 rows. "Changed when keyed again" compares species, length, diameter, deduct and grade with the voided row. |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 5.4.2 | 6.0.1 | 6.0.1 within 2 sec of Save | \$ value 6.0.1 |   |   |   |   |   |   |
| Corrections |   | 62 | 65 | 0 | 9416 |   |   |   |   |   |   |
| Mis-hits, keyed again |   | 0 | 146 | 146 | 20617.9 |   |   |   |   |   |   |
| Mis-hits, log lost |   | 0 | 20 | 20 | 4365 |   |   |   |   |   |   |
| All voids |   | 62 | 231 |   |   |   |   |   |   |   |   |
| Mis-hits in all |   |   | 166 | lost per load | 0.0625 |   |   |   |   |   |   |
| Lost logs carried to 1,900 loads |   |   | 118.75 | value of those | 25917.2 |   |   |   |   |   |   |
| Mis-hits per 1,000 saved logs: Sep / Oct / Nov |   |   | 21.3115 | 15.1755 | 18.6813 |   |   |   |   |   |   |
| Length and diameter refusals per 1,000 saved logs: Sep / Oct / Nov |   |   | 9.5082 | 6.5685 | 6.044 |   |   |   |   |   |   |
| load\_id | log\_no | version | scaler\_id | saved\_at | voided at | next Save at | sec to next Save | month | changed when keyed again | class | value \$ |
| CRS-26-02119 | 12 | 5.4.2 | S08 | 2026-06-22 06:48 | 2026-06-22 06:48 | 2026-06-22 06:49 | 9 | 6 | grade | correction | 46.8 |
| CRS-26-02170 | 19 | 5.4.2 | S09 | 2026-07-02 06:51 | 2026-07-02 06:51 | 2026-07-02 06:51 | 13 | 7 | grade | correction | 109.2 |
| CRS-26-02171 | 27 | 5.4.2 | S08 | 2026-07-02 07:45 | 2026-07-02 07:45 | 2026-07-02 07:45 | 11 | 7 | length\_ft | correction | 56 |
| CRS-26-02226 | 22 | 5.4.2 | S07 | 2026-07-09 07:10 | 2026-07-09 07:10 | 2026-07-09 07:11 | 9 | 7 | length\_ft | correction | 58.3 |
| CRS-26-02229 | 20 | 5.4.2 | S07 | 2026-07-09 07:33 | 2026-07-09 07:33 | 2026-07-09 07:33 | 12 | 7 | length\_ft | correction | 156 |
| CRS-26-02328 | 10 | 5.4.2 | S09 | 2026-07-24 06:43 | 2026-07-24 06:43 | 2026-07-24 06:43 | 12 | 7 | length\_ft | correction | 85.8 |
| CRS-26-02425 | 12 | 5.4.2 | S08 | 2026-08-06 07:31 | 2026-08-06 07:31 | 2026-08-06 07:32 | 13 | 8 | diam\_in | correction | 7.2 |
| CRS-26-02426 | 6 | 5.4.2 | S07 | 2026-08-06 08:04 | 2026-08-06 08:04 | 2026-08-06 08:05 | 8 | 8 | grade | correction | 23.4 |
| CRS-26-02463 | 9 | 5.4.2 | S08 | 2026-08-10 06:32 | 2026-08-10 06:32 | 2026-08-10 06:32 | 6 | 8 | length\_ft | correction | 50.4 |
| CRS-26-02469 | 3 | 5.4.2 | S08 | 2026-08-10 07:03 | 2026-08-10 07:04 | 2026-08-10 07:04 | 10 | 8 | grade | correction | 151.2 |
| CRS-26-02510 | 21 | 5.4.2 | S09 | 2026-08-20 07:12 | 2026-08-20 07:12 | 2026-08-20 07:13 | 8 | 8 | length\_ft | correction | 64.8 |
| CRS-26-02510 | 23 | 5.4.2 | S09 | 2026-08-20 07:13 | 2026-08-20 07:13 | 2026-08-20 07:14 | 8 | 8 | grade | correction | 31.2 |
| CRS-26-02512 | 1 | 5.4.2 | S08 | 2026-08-20 07:11 | 2026-08-20 07:11 | 2026-08-20 07:11 | 8 | 8 | diam\_in | correction | 21.6 |
| CRS-26-02608 | 14 | 6.0.1 | S07 | 2026-09-08 06:56 | 2026-09-08 06:56 | 2026-09-08 06:56 | 12 | 9 | length\_ft | correction | 132 |
| CRS-26-02608 | 22 | 6.0.1 | S07 | 2026-09-08 06:59 | 2026-09-08 06:59 | 2026-09-08 06:59 | 1 | 9 | nothing | mis-hit, keyed again | 100.8 |
| CRS-26-02610 | 13 | 6.0.1 | S09 | 2026-09-08 06:58 | 2026-09-08 06:58 | 2026-09-08 06:58 | 1 | 9 | not keyed again | lost | 655.2 |
| CRS-26-02610 | 18 | 6.0.1 | S09 | 2026-09-08 07:00 | 2026-09-08 07:00 | 2026-09-08 07:00 | 1 | 9 | nothing | mis-hit, keyed again | 72 |
| CRS-26-02610 | 18 | 6.0.1 | S09 | 2026-09-08 07:00 | 2026-09-08 07:01 | 2026-09-08 07:01 | 1 | 9 | nothing | mis-hit, keyed again | 72 |
| CRS-26-02612 | 11 | 6.0.1 | S08 | 2026-09-08 07:53 | 2026-09-08 07:54 | 2026-09-08 07:54 | 1 | 9 | nothing | mis-hit, keyed again | 101.4 |
| CRS-26-02613 | 5 | 6.0.1 | S09 | 2026-09-08 07:16 | 2026-09-08 07:17 | 2026-09-08 07:17 | 1 | 9 | nothing | mis-hit, keyed again | 58.3 |
| CRS-26-02613 | 19 | 6.0.1 | S09 | 2026-09-08 07:22 | 2026-09-08 07:22 | 2026-09-08 07:23 | 21 | 9 | grade | correction | 148.4 |
| CRS-26-02654 | 27 | 6.0.1 | S08 | 2026-09-15 07:18 | 2026-09-15 07:19 | 2026-09-15 07:19 | 1 | 9 | nothing | mis-hit, keyed again | 72 |
| CRS-26-02655 | 26 | 6.0.1 | S09 | 2026-09-15 06:34 | 2026-09-15 06:34 | 2026-09-15 06:34 | 13 | 9 | diam\_in | correction | 93.6 |
| CRS-26-02656 | 3 | 6.0.1 | S07 | 2026-09-15 07:18 | 2026-09-15 07:19 | 2026-09-15 07:19 | 1 | 9 | nothing | mis-hit, keyed again | 507 |
| CRS-26-02657 | 26 | 6.0.1 | S08 | 2026-09-15 07:40 | 2026-09-15 07:41 | 2026-09-15 07:41 | 1 | 9 | nothing | mis-hit, keyed again | 50.4 |
| CRS-26-02658 | 12 | 6.0.1 | S09 | 2026-09-15 06:56 | 2026-09-15 06:56 | 2026-09-15 06:57 | 11 | 9 | length\_ft | correction | 64.8 |
| CRS-26-02659 | 1 | 6.0.1 | S07 | 2026-09-15 07:36 | 2026-09-15 07:36 | 2026-09-15 07:36 | 1 | 9 | nothing | mis-hit, keyed again | 57.6 |
| CRS-26-02711 | 11 | 6.0.1 | S08 | 2026-09-22 07:23 | 2026-09-22 07:23 | 2026-09-22 07:23 | 1 | 9 | nothing | mis-hit, keyed again | 36 |
| CRS-26-02713 | 2 | 6.0.1 | S09 | 2026-09-22 07:33 | 2026-09-22 07:33 | 2026-09-22 07:33 | 1 | 9 | not keyed again | lost | 74.2 |
| CRS-26-02713 | 3 | 6.0.1 | S09 | 2026-09-22 07:33 | 2026-09-22 07:34 | 2026-09-22 07:34 | 1 | 9 | nothing | mis-hit, keyed again | 21.2 |
| CRS-26-02713 | 19 | 6.0.1 | S09 | 2026-09-22 07:39 | 2026-09-22 07:39 | 2026-09-22 07:39 | 7 | 9 | grade | correction | 164.3 |
| CRS-26-02755 | 10 | 6.0.1 | S09 | 2026-09-30 06:58 | 2026-09-30 06:58 | 2026-09-30 06:58 | 10 | 9 | grade | correction | 352.8 |
| CRS-26-02755 | 12 | 6.0.1 | S09 | 2026-09-30 06:59 | 2026-09-30 06:59 | 2026-09-30 06:59 | 1 | 9 | nothing | mis-hit, keyed again | 327.5 |
| CRS-26-02757 | 23 | 6.0.1 | S07 | 2026-09-30 07:13 | 2026-09-30 07:13 | 2026-09-30 07:13 | 7 | 9 | length\_ft | correction | 406.1 |
| CRS-26-02758 | 4 | 6.0.1 | S09 | 2026-09-30 07:14 | 2026-09-30 07:14 | 2026-09-30 07:14 | 1 | 9 | nothing | mis-hit, keyed again | 148.2 |
| CRS-26-02759 | 24 | 6.0.1 | S08 | 2026-09-30 07:39 | 2026-09-30 07:39 | 2026-09-30 07:39 | 1 | 9 | not keyed again | lost | 79.2 |
| CRS-26-02760 | 25 | 6.0.1 | S07 | 2026-09-30 07:34 | 2026-09-30 07:34 | 2026-09-30 07:34 | 1 | 9 | not keyed again | lost | 226.2 |
| CRS-26-02761 | 10 | 6.0.1 | S09 | 2026-09-30 07:46 | 2026-09-30 07:46 | 2026-09-30 07:46 | 1 | 9 | nothing | mis-hit, keyed again | 101.4 |
| CRS-26-02761 | 12 | 6.0.1 | S09 | 2026-09-30 07:46 | 2026-09-30 07:47 | 2026-09-30 07:47 | 12 | 9 | length\_ft | correction | 36 |
| CRS-26-02762 | 18 | 6.0.1 | S08 | 2026-09-30 07:56 | 2026-09-30 07:56 | 2026-09-30 07:56 | 10 | 9 | grade | correction | 7.2 |
| CRS-26-02803 | 16 | 6.0.1 | S08 | 2026-10-08 07:04 | 2026-10-08 07:05 | 2026-10-08 07:05 | 1 | 10 | nothing | mis-hit, keyed again | 936 |
| CRS-26-02804 | 31 | 6.0.1 | S09 | 2026-10-08 07:16 | 2026-10-08 07:16 | 2026-10-08 07:16 | 1 | 10 | nothing | mis-hit, keyed again | 156.8 |
| CRS-26-02809 | 20 | 6.0.1 | S08 | 2026-10-08 07:46 | 2026-10-08 07:46 | 2026-10-08 07:47 | 12 | 10 | grade | correction | 151.2 |
| CRS-26-02846 | 1 | 6.0.1 | S15 | 2026-10-13 07:05 | 2026-10-13 07:05 | 2026-10-13 07:05 | 1 | 10 | nothing | mis-hit, keyed again | 21.6 |
| CRS-26-02847 | 20 | 6.0.1 | S09 | 2026-10-13 07:24 | 2026-10-13 07:24 | 2026-10-13 07:24 | 8 | 10 | length\_ft | correction | 158.4 |
| CRS-26-02849 | 21 | 6.0.1 | S07 | 2026-10-13 06:57 | 2026-10-13 06:58 | 2026-10-13 06:58 | 1 | 10 | nothing | mis-hit, keyed again | 163.8 |
| CRS-26-02850 | 17 | 6.0.1 | S15 | 2026-10-13 07:30 | 2026-10-13 07:30 | 2026-10-13 07:30 | 1 | 10 | nothing | mis-hit, keyed again | 571.2 |

… (246 more rows in the original file)

**Sheet: Speed**

| Median seconds per saved log |   |   |   |
|---|---|---|---|
| entry\_sec, first touch to Save, saved logs. Medians are array formulas over the Logs sheet. |   |   |   |
| Scalers who used 5.4, by week | 5.4.2 | 6.0.1 |   |
| 1 | 9.7 | 13.8 |   |
| 2 | 9.5 | 11.3 |   |
| 3 | 9.6 | 10.2 |   |
| 4 | 9.6 | 9.7 |   |
| 5 | 9.7 | 9.3 |   |
| 6 | 9.7 | 8.8 |   |
| 7 | 9.7 | 8.7 |   |
| 8 | 9.8 | 9.1 |   |
| 9 | 9.6 | 8.5 |   |
| 10 | 9.7 | 8.6 |   |
| Overall | 5.4.2 | 6.0.1 |   |
| All scalers (memo figures) | 9.7 | 10.1 |   |
| Scalers who used 5.4 | 9.7 | 9.8 |   |
| Hired this fall |   | 12.4 |   |
| By scaler | 5.4.2 | 6.0.1 weeks 1-3 | 6.0.1 weeks 7-10 |
| S01 | 9.2 | 10.6 | 8 |
| S02 | 8.8 | 10.9 | 7.7 |
| S03 | 10.6 | 12.8 | 9.4 |
| S04 | 9.8 | 12.2 | 9.8 |
| S05 | 9.3 | 11.75 | 8.5 |
| S06 | 11 | 13.55 | 10.4 |
| S07 | 8.5 | 9.45 | 7.4 |
| S08 | 9.7 | 11.4 | 9 |
| S09 | 10.5 | 12.7 | 9.1 |
| S10 | 9.5 | 10.9 | 8.25 |
| S11 | 10.1 | 11.8 | 9.4 |
| S12 | 9.8 | 12.2 | 8.6 |
| All twelve | 9.7 | 11.7 | 8.7 |
| Scalers who used 5.4, weeks 7-10 | 5.4.2 | 6.0.1 weeks 7-10 |   |
| Mixed loads | 9.8 | 9.7 |   |
| One-species loads | 9.6 | 8.3 |   |

**Sheet: Close load**

| The close-load screen |   |   |   |
|---|---|---|---|
| From the LOAD\_SUMMARY rows on the UI events sheet. "Short" compares logs saved with pieces on the ticket. |   |   |   |
|   | 5.4.2 | 6.0.1 |   |
| Median time on the screen, sec | 0.8625 | 0.8195 |   |
| Loads closed | 320 | 320 |   |
| BACK pressed | 4 | 1 |   |
| Loads with a gap in the log numbers | 0 | 20 |   |
| closed as they stood | 0 | 20 |   |
| Loads with count off and no log missing (driver miscount) | 7 | 6 | Last three rows counted outside the workbook, pasted |

**Sheet: Sessions**

| October sessions, task 4 (mixed load) read from the transcripts |   |   |   |   |   |
|---|---|---|---|---|---|
| Minh's rule: a task is complete when the person reaches the end of it. Here: was the load right, and did the person get there without the moderator? |   |   |   |   |   |
| Person | Role | Scaler | Outcome of task 4 | From the notes | Right unaided 1/0 |
| P1 | Scaler, new | Yes | Prompted twice | 04:41 "And what is log three on the card?"; 05:38 "Species?" | 0 |
| P2 | Mill office clerk | No | Finished wrong, not noticed | 05:10 Log 5 is in the load as WH | 0 |
| P3 | Scaler, 11 years | Yes | Saved wrong; moderator asked; voided and keyed again | 03:42 "Was that fir?" 03:45 "No. Shoot. Void." | 0 |
| P4 | Scaler, new | Yes | Right | 03:50 sets species first every time | 1 |
| P5 | Dispatch clerk | No | Saved wrong, prompted | 05:27 "Have another look at the card" | 0 |
| P6 | Scaler, 8 years | Yes | Finished wrong, not noticed | 03:18 Log 3 is in the load as DF; 03:53 "A hundred percent" sure | 0 |
| P7 | Scaler, new | Yes | Right | 03:55 | 1 |
| P8 | Scaler, 6 years | Yes | Prompted before Save | 03:01 "Check your species before you save" | 0 |
| P9 | Yard office clerk | No | Right | 04:15 checks each line against the card | 1 |
|   |   |   |   | Right unaided | 3 |
| Task 3 read "Enter a 10 percent deduction" to everyone. It gave the scaler the percent, so it could not show what happens when a scaler has board feet in mind. |   |   |   |   |   |
| Only three of the nine had used 5.4 (P3, P6, P8). Three do not scale. The SUS average of 82.5 is added up correctly; P6 scored 92.5 with a wrong load. |   |   |   |   |   |

**Sheet: Hours**

| Hours in the 6.1 window and the build list |   |   |   |   |   |
|---|---|---|---|---|---|
| Hours and set-asides from 6.1\_estimates.xlsx. Formulas repeat the Time 6.1 sheet. |   |   |   |   |   |
|   | Developer | Days | Away | Hrs/day | Hours |
|   | H. Olson | 15 | 0 | 2 | 30 |
|   | J. Garrett | 15 | 2 | 6 | 78 |
|   | P. Chavez | 15 | 5 | 6 | 60 |
|   | Total |   |   |   | 168 |
|   | less Support rotation |   |   |   | -18 |
|   | less Release build and regression fixes |   |   |   | -36 |
|   | less Code review |   |   |   | -12 |
|   | Left for items |   |   |   | 102 |
| Item | Build in 6.1, in this order | Est. hours | Running total | Needs | Remarks |
| E03 | Deduct label and unit outside the field | 5 | 5 |   | First, because E02 needs it |
| E02 | Deduct in board feet, converted on the handheld; net shown before Save | 26 | 31 | E03 | As 5.4 did it. No change to the host record |
| E07 | Carry species only when the load declares one species; otherwise blank, and Save refuses blank | 14 | 45 |   | E07 goes before E06: alone it stops the wrong species, at the cost of the list |
| E06 | Species keys from the declared list, plus OTHER | 24 | 69 |   | Makes E07 quick enough to live with |
| E14 | Void moved to the last-log strip, with UNDO | 14 | 83 |   | One change to the estimate sheet: UNDO must outlast the next Save |
| E11 | Color tokens; text on the species control | 8 | 91 |   | Counted once; E10 not built |
|   | Total | 91 |   |   |   |
|   | Held back, not assigned | 11 |   |   |   |
|   | Other combinations tried | Hours | Fits? |   | Why not |
|   | Memo: P1, P2, P4, P5, P6, P7 | 97 | yes |   | Leaves all three causes in place for anyone not on the 5.4 screen |
|   | Build list plus E16 | 107 | no |   | Five hours or so over. First item for 6.2 |
|   | Build list with E16 in place of E11 | 99 | yes |   | Fits, with 3 hours spare, but leaves the last-log strip unreadable in sun, where UNDO now lives |
|   | Build list without E06, plus E16 | 83 | yes |   | Fits, but every log on a mixed load goes through the list |

**Sheet: Contrast**

| Contrast of text and buttons |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WCAG 2.1 formula. 4.5 to 1 is the usual floor for text this size indoors; for a ramp in sun QA asks for 7 to 1 on text (6.5 for the red). |   |   |   |   |   |   |
| Pair | Text | Behind | Lum. text | Lum. behind | Ratio | Where |
| 6.0 gray print (textSecondary) | #9E9E9E | #FFFFFF | 0.3419 | 1 | 2.6792 | Load band, field labels |
| 6.0 gray print on last-log strip | #9E9E9E | #F5F5F5 | 0.3419 | 0.9131 | 2.4574 | Last log |
| 6.0 hint "% of gross" | #BDBDBD | #FFFFFF | 0.5089 | 1 | 1.8788 | Deduct field |
| 6.0 Save | #FFFFFF | #43A047 | 1 | 0.2679 | 3.3029 |   |
| 6.0 Void | #FFFFFF | #E53935 | 1 | 0.1984 | 4.2268 |   |
| P4: white on orange | #FFFFFF | #F58220 | 1 | 0.3548 | 2.5937 | Proposed Save and OK |
| 6.1 text and labels | #212121 | #FFFFFF | 0.0152 | 1 | 16.1022 | textPrimary, textSecondary |
| 6.1 text on strip | #212121 | #ECEFF1 | 0.0152 | 0.8592 | 13.9425 | Last log, GROSS, NET, keys |
| 6.1 Save | #FFFFFF | #1B5E20 | 1 | 0.0834 | 7.8695 | save |
| 6.1 Void and refusals | #B71C1C | #FFFFFF | 0.1098 | 1 | 6.57 | void |
| 6.1 chosen species key | #FFFFFF | #263238 | 1 | 0.0298 | 13.1599 |   |
| 6.1 field border | #616161 | #FFFFFF | 0.1195 | 1 | 6.1933 | fieldBorder |

… (8 more sheets in the original file: January gate, Review list, Check loads, Check logs, Logs, Loads, UI events, Pond values)

## RampBook\_6.1\_log\_entry\_mockup.png

[Open the file](output/RampBook_6.1_log_entry_mockup.png) · picture, 108 KB

Picture, 720 x 1280 pixels (108 KB).

## RampBook\_6.1\_log\_entry\_QA\_report.docx

[Open the file](output/RampBook_6.1_log_entry_QA_report.docx) · Word document, 369 KB

**To:** Hiroshi Olson, Jack Garrett, Peter Chavez **Cc:** Deborah Kaplan  
**From:** Eric Flores **Date:** November 19, 2026, for the planning meeting on November 20

#### 1. Summary

RampBook is the handheld program a scaler uses to record each log as a truck is unloaded. Its record sets what the mill pays and what the landowner is paid. Version 6.0 went to four of our fifteen ramps on September 8. Version 6.1 is due at those four on January 4 and at the other eleven on January 18.

**Version 6.0 records more logs wrongly than the version it replaced, and the scaler usually has no sign of it.** Lawrence Sorensen’s check scalers re-measure one load in eight on a weekly check day, without seeing our record. Our service agreement allows each load to differ from theirs by 2.0 percent in value. On 6.0, 14 of 40 routine loads were outside that. On the old version, 5.4, it was 2 of 40. At that rate about 660 of the 1,900 loads scaled since September 8 would fail (the range is 420 to 960) \[1\]. Taken together the 6.0 loads are recorded about 1.3 percent low. Over the 1,900 loads that is about \$115,000 not credited to landowners; the sample is small, and the true figure could be anywhere from \$6,000 to \$229,000 \[2\].

(picture: Strip chart of load differences. 5.4 routine, 2 of 40 outside 2 percent. 6.0 routine, 14 of 40 outside. 6.0 queried, 11 of 13 outside.)

*Figure 1. Recorded value against check scale, one mark per load. Red diamonds are outside the 2.0 percent allowed. Queried loads were held because a mill or landowner asked about them. (Two queried on 5.4, both inside, are not drawn.)*

There are three causes, all on the log entry screen:

1.  **Deductions go in as the wrong unit.** Scalers work out rot and breakage in board feet, the unit of log volume. 5.4 took board feet; 6.0 wants a percent. About a third of the deductions keyed by scalers who learned on 5.4 are still board feet. Meaning to take 30 board feet off a log of 610, the scaler keys 30 and 6.0 takes off 30 percent, about 180.

2.  **The last log’s species stays in the box.** On trucks carrying more than one species, about one log in eleven is recorded as the wrong one. Cedar is worth more than twice what hemlock is.

3.  **VOID LAST sits against SAVE.** Of 231 voids on 6.0, 166 were a thumb missing Save. Twenty of those logs never got back into the record.

**What I recommend**

- **Build six items in 6.1, 91 of the 102 hours available:** deductions in board feet with the net shown before Save; species keys on the screen, left blank on mixed loads until the scaler chooses; Void moved away from Save with an Undo; and darker print. They apply to every scaler and need no change to the record we send the mills.

- **Do not build P1, P2, P4, P5, P6 or P7.** P1 does harm: it would have recorded 68 logs in our sample at no value at all. Hold P3 and P8 for 6.2, as the memo suggests.

- **Act at the pilot ramps now.** Peter can change three settings next week without a release. November loads should be reviewed before they settle on December 10, and September’s can be reopened only until January 8, four days after 6.1 arrives.

- **Hold the January 18 release until a check on January 15 passes.** The eleven ramps still on 5.4 do not have these faults today.

#### 2. What I found, and how sure I am

Numbers in square brackets refer to the Figures sheet of the analysis workbook, which leads back to the source files.

##### Why the memo’s figures look better than this

The memo’s arithmetic is right. Its measures cannot see these faults.

- **“Entry errors are down.”** The validation log counts only what the screen refuses. On 5.4, 153 of its 218 entries were “Species required”, which 6.0 cannot raise because it fills the species in. The two checks both versions share came up 65 times on 5.4 and 69 on 6.0. The check scale finds 2 logs in a thousand with a wrong species, wrong deduct or no record on 5.4, and 54 in a thousand on 6.0 \[4\].

- **“Value is inside tolerance.”** The tolerance applies to each load, not to the average of 53, where overs and unders cancel. Those 53 also include 13 loads held because a mill or landowner had already questioned them, so they cannot stand for all loads. Of the 13, 11 were outside: the callers were right \[3\].

- **“All nine finished all five tasks.”** A task counted as done when the person reached the end. On the mixed load, three of nine got the record right without help; four were prompted, and two finished with a wrong species and did not notice. One of those two was “a hundred percent” sure of the load and scored 92.5 on the SUS \[19\]. Task 3 told people to enter “10 percent”, so it could not show what a scaler does with 30 board feet in mind.

##### Deductions: board feet keyed into a percent field

On routine check loads, 22 of 259 deductions were wrong by more than 10 board feet, the limit Lawrence treats as agreement. On 5.4 none of 258 were. The memo puts wrong percents down to the new scalers. It is the reverse: the three hired this fall had none wrong in 57, and all 22 came from people with years on 5.4 \[5\]. Practice is not curing it. The share of round-ten entries, which is the mark of board feet, was 42 percent in week 1 and 50 percent in week 10, against 18 percent expected \[6\].

The screen gives them little chance. The hint “% of gross” disappears at the first digit, and gross is not shown, so nobody can work the percent from the screen. “Invalid value” appears only above 100. Of its 68 appearances, 52 were board feet, and all 52 were then keyed as the right percent \[8\]. Below 100 the entry is saved without comment. Ten logs were saved with a net of zero because 100 was keyed; on 5.4 no deduct ever passed 67 percent \[9\]. **How sure: very sure** of the cause. The cost rests on a few large logs, but a second method, the share of volume taken off across all 640 exported loads, gives a similar size \[7\].

##### Species: carried over from the log before

On mixed loads in the routine checks, 40 of 425 logs had the wrong species, against 2 of 511 on 5.4. On one-species loads, none of 719 did \[10\]. Over all check loads, 51 of the 52 wrong ones had been carried forward, and the dot was green on all 51 \[11\]. Green means only that the species is somewhere on the ticket. Care does not prevent it. One new scaler told Minh, “I do species first every time because they told me it sticks”; seven of the 52 are that scaler’s. **How sure: very sure** of the cause. The effect on total value is small because overs and unders cancel, but each error pays somebody wrongly, and this is the main reason loads fall outside tolerance. With species right, 7 of the 40 would be outside instead of 14; with all three faults right, 4 \[21\].

##### Voids: a thumb going for Save

Voids rose from 62 to 231. I matched each to what came next. Real corrections, where the log was keyed again with something changed, hardly moved: 62 on 5.4, 65 on 6.0. The other 166 were each followed by a Save about one second later, and where the log was keyed again nothing in it had changed \[12\]. In 20 cases it was never keyed again. That is about 120 logs over the 1,900 loads, two or three each working day \[13\]. The close-load screen showed the shortage each time and all 20 loads were closed regardless; the median look at that screen is 0.8 seconds \[14\]. One lost log of 840 board feet put its load 14 percent low. **How sure: very sure.** A check-scaled tag with no saved row turned up three times, and each was one of these voids.

##### Speed: no longer the weak point

Scalers who knew 5.4 took 13.8 seconds a log in week 1 on 6.0, matched their old 9.7 by week 4, and were at 8.6 in week 10. The memo’s 10.1 mixes in the first weeks and the three new scalers, who are at 12.4 \[15\]. Only mixed loads show no gain, most likely because of the 14-species list: choosing from it takes 3.4 seconds, against 1.0 for a species key on 5.4 \[17\]. **How sure: very sure.**

##### Reading the screen outdoors

The gray print has a contrast of 2.7 to 1 on white and the hint 1.9 \[18\]; 4.5 is the usual minimum indoors. Scalers say it washes out, and one cannot tell the red dot from the green. **How sure: sure** that it is hard to read, **not sure** how many errors it causes. Nothing in the folder measures that.

#### 3. Answers on P1 to P8

| **Proposal**                        | **Answer**            | **Reason**                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P1. Cap the deduct at 100**       | No, in any form       | A 100 percent deduct leaves a net of zero. All 68 logs that raised E-214 would have been saved at nothing, \$20,100 of recorded value in our sample, or 1.4 percent of it \[8\]. Sixteen of the 68 were typing slips, as you say; a cap ruins those too. The message is the one warning that works. It should say more, not go away.                                                                                                                                             |
| **P2. Species dialog on each Save** | No                    | It would appear about 29 times a load, on one-species loads as well, where there is nothing to catch. We know what happens to a screen that is always OK: 0.8 seconds, and all 20 short loads closed \[14\]. Take away the carried species and there is nothing to confirm. E07 and E06 do that.                                                                                                                                                                                 |
| **P3. Dark theme**                  | Not in 6.1            | Of the three scalers who give a reason, two say glare. A dark background does not help in sun; as one wrote, “In the sun nothing helps.” Darker print on white does, for 8 hours instead of 40. A dark theme is worth another look in 6.2 for the hours before daylight, which is a real need.                                                                                                                                                                                   |
| **P4. Orange Save and OK**          | No                    | White on \#F58220 is 2.6 to 1, worse than today’s green at 3.3 \[18\]. It stood out in the office, not in sun. Nor is Save being overlooked; it is being missed by a thumb’s width. Use dark green \#1B5E20, at 7.9.                                                                                                                                                                                                                                                             |
| **P5. 5.4 screen as a setting**     | No                    | All 15 tickets are from one scaler, whose time is now 7.4 seconds a log against 8.5 on 5.4 \[16\]. No one else has asked for the old screen. In fairness, the 5.4 screen would cure all three faults for anyone who chose it. But everyone else would keep them, and you would maintain two screens, for 44 hours. Four of those tickets ask for the species keys. Build the keys, for everyone.                                                                                 |
| **P6. Void dialog**                 | No; build E14 instead | You are right that voids must come down, and a dialog would probably stop some mis-hits. But the trouble is where the button is. A thumb on its way to Save will meet the dialog and may clear it unread. Moving the button removes the cause, and Undo repairs what is left. If E14 cannot be finished, P6 is worth its 5 hours as a stopgap.                                                                                                                                   |
| **P7. 72 dp keys**                  | No                    | A keypad on its own page hides the figures being keyed and adds a page change to every log. The number keys are 44 dp, the same as on 5.4, which these crews used through at least two winters. Length and diameter refusals fell from 9.5 per thousand logs in September to 6.0 in November \[24\]. The glove complaints are about Save against Void and the species list. Both are dealt with below. We have only two weeks of glove weather, so I will look again in January. |
| **P8. Edit a saved log in place**   | Agree: hold for 6.2   | A fair request. It needs E14 first, 42 hours together. Until then void and re-key still works for the last log, and Undo makes it safer.                                                                                                                                                                                                                                                                                                                                         |

#### 4. What to build in 6.1, in order

The three of you have 168 hours in the window. Less support, the release build and code review, 102 are left \[20\]. Your six items, at 97, would fit too; the question is what they buy.

| **Order** | **Item**                                                                        | **Hours** | **Total** | **Why here**                                                                                                                                                        |
|-----------|---------------------------------------------------------------------------------|-----------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**     | E03 and E02. Deduct in board feet; label outside the field; gross and net shown | 31        | 31        | Most of the money, and nearly all in the same direction. 5.4 did this conversion on the handheld, so it can be done again with the mills’ record unchanged.         |
| **2**     | E07 and E06. Species left blank on mixed loads; species keys on the screen      | 38        | 69        | Brings most loads back inside tolerance. E07 stops the error. E06 makes it quick: without the keys, every log on a mixed load would go through the 14-species list. |
| **3**     | E14. Void moved to the last-log strip, with Undo                                | 14        | 83        | Stops the lost logs at their source.                                                                                                                                |
| **4**     | E11. Darker print; text in place of the dot                                     | 8         | 91        | Cheap, and Undo and the last-log line are of no use if they cannot be read.                                                                                         |

**The other 11 hours** I would not assign. Two things I ask for below may not be in your estimates: an Undo that outlasts the next Save, and an extra column in the export. Jack is the only one of you with full days in the week of November 30, when he has 30 hours; E03 and E02 come to 31, so start there. If time runs short, drop from the bottom of the list, but give the last-log strip its dark print even if the rest of E11 waits.

**Left out on purpose.** E16, the exceptions-only close screen, is a good item and five hours too many. E14 removes the main cause of short loads, and the daily list in section 6 covers the rest, so make it first in 6.2. Start it with gaps in log numbers, which were right every time; the driver’s piece count was wrong on six other loads \[14\]. E19 need not wait, because message text can be changed from the host today. E04, a switch between feet and percent, would keep today’s error alive in a new form. E08 puts every log through the list. E12 and E18 are too large for what they return.

#### 5. How the screen should behave

(picture: Mock-up of recommended log entry screen with species keys, deduct in board feet, gross and net, void on the last-log strip, and three states.)

*Figure 2. The recommended screen (A, also supplied as a full-size PNG) and three states. Log 18 has the same measurements as your 6.0 screen shot, where 30 keyed as a deduct takes off 180 board feet.*

**Layout.** Everything fits in the 568 dp between the system bars. PHOTO and COMMENT move to the menu, which makes the room; neither is required at any pilot ramp. Top to bottom in dp: app bar 24 to 68; last-log strip to 116; load lines and log number to 158; species keys 161 to 209; two rows of fields to 323; number keys 328 to 514, still 112 by 44; SAVE 527 to 586, full width. VOID has no button beside, above or below it.

[TABLE]

#### 6. At the ramps before January

The pilot ramps scale about 200 loads a week, so roughly 1,200 more will go through 6.0 before January 4.

| **What**                                                                                                                                                                                                                                                                                                                                                                  | **Who**                                                       | **When**                                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------|
| **Change two texts from the host.** Deduct label to “DEDUCT % GROSS” (14 characters, the limit). E-214 to “Deduct is % of gross, 0 to 100. Not board feet.” (47 of 48). Both reach the handhelds at the next login. The label will still be small and gray, so the crew talk below matters.                                                                               | Peter                                                         | Mon Nov 23                                                                     |
| **Turn carry-forward off at Mapleton, Noti and Goshen.** Leave it on at Creswell, where 7 of 80 loads were mixed. First try it on one handheld: the 6.0.1 message table has no “Species required”, and if a blank species can be saved, leave the setting alone and tell me. It costs the scaler 70 to 90 seconds a load \[23\], which I think is worth it for six weeks. | Peter                                                         | Test Nov 23. Mapleton Nov 24; Noti and Goshen Nov 30 if trucks are not held up |
| **Ten minutes with each crew.** The box is percent of gross. After any deduct, read the net on the last-log line. Before OK, compare logs saved with the ticket. VOID LAST is easy to hit. Bring a printed table of gross by length and diameter with percents, since the screen shows neither. This will help; it will not cure it.                                      | Minh Weber                                                    | By Nov 25                                                                      |
| **Daily list of logs voided and not keyed again, and of nets of zero.** Settle each with the scaler while the logs are still on the yard.                                                                                                                                                                                                                                 | Peter to set up; Lawrence Sorensen to follow up               | From Nov 24 until 6.1                                                          |
| **Review what is already recorded.** I have 320 of the 1,900 loads, so this needs the full export. Correct November before it settles on December 10. September can be reopened to January 8, October to February 8. The workbook’s Review list gives 114 logs to start with.                                                                                             | Peter: export. Lawrence: review. Deborah: decide on reopening | Export Nov 25. November done Dec 9                                             |
| **Treat landowner queries on 6.0 loads as probably right,** and reopen RB-2433, closed as “no fault found”.                                                                                                                                                                                                                                                               | Minh                                                          | Now                                                                            |

**One question for Friday.** Can the four ramps go back to 5.4 until January without losing loads? That would stop all three faults at once. The folder does not say, and three scalers have never used 5.4. Hiroshi should say whether it is possible before we settle for the steps above.

#### 7. How we will know it worked

| **Measure**                                                              | **5.4**         | **6.0**          | **Pass on January 15**                                                            |
|--------------------------------------------------------------------------|-----------------|------------------|-----------------------------------------------------------------------------------|
| **Deductions wrong by more than 10 bf, check scale (E02, E03)**          | 0 of 1,156 logs | 22 of 1,147 logs | No more than 2 in about 930 logs                                                  |
| **Wrong species, check scale (E07, E06)**                                | 2 of 1,156 logs | 40 of 1,147 logs | No more than 4 in about 930 logs                                                  |
| **Voided logs neither undone nor keyed again (E14)**                     | 0 in 320 loads  | 20 in 320 loads  | None in all loads exported. Also count UNDO events; few means the new place works |
| **Loads outside 2.0 percent, routine (all items)**                       | 2 of 40         | 14 of 40         | No more than 5 of 32                                                              |
| **Each scaler reads the load lines and last-log line in full sun (E11)** | Not tested      | Complaints       | All can, at each pilot ramp, first week                                           |
| **Seconds a log, scalers who used 5.4**                                  | 9.7             | 8.6 in week 10   | Not a test in January. By week 4, 9.7 or less                                     |

**The January 15 check needs help from Lawrence.** At one load in eight he would have eight loads in two weeks, too few to tell. I ask him for every second load on each ramp’s check day from January 4 to 15: 32 loads, or 16 a week in place of four. If nothing had improved, there is about a 1 percent chance that 5 or fewer would fall outside; if the faults are gone, about a 91 percent chance \[22\]. If any of the first four measures fails, the eleven ramps stay on 5.4 while we find out why.

**Before release,** I would like Minh to repeat the sessions between December 14 and 18 with at least six scalers, some from pilot ramps and some still on 5.4, and no clerks. The card should give rot in board feet and include a mixed load. A task passes only if the saved record is right and nobody prompted.

#### 8. What I could not establish

- This review was made from the files. The mock-up has not been on a handheld; try it outdoors and with gloves in the first week of the build, before the layout is fixed.

- The exports cover one day a week at each ramp. The dollar figure assumes that the 40 routine loads are typical and uses the pond values in Lawrence’s workbook. The second method in \[7\] also assumes the logs had as much rot in summer as in fall; the check scalers’ own deductions give no sign of more in the fall.

- The check scale is a second person’s judgment, not the truth. About 4 in 40 loads would fall outside 2.0 percent even with all three faults gone, so do not expect zero.

- I assumed the hours are as you estimated and can be moved among the three of you.
