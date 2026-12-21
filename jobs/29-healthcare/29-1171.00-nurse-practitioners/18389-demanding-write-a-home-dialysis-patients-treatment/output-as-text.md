# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ivanova\_Dialysis\_Workbook\_2026-08-17.xlsx

[Open the file](output/Ivanova_Dialysis_Workbook_2026-08-17.xlsx) · Excel workbook, 58 KB

**Sheet: Summary**

| Ivanova, Walter  \|  MRN TK-20871  \|  Figures behind the treatment plan of 08/17/2026 |   |   |   |   |
|---|---|---|---|---|
| Every number on this sheet is a live link. Blue = entered from the chart. Blue on yellow = my assumption; change it and everything follows. |   |   |   |   |
| Question | Figure | Compare | Compared with | What it means |
| Weekly Kt/V on file (07/14) | 2.2003 | 1.7 | Minimum | Uses 960 mL of urine from February. |
| Same collection with his current urine (190 mL) | 1.6207 | 1.7 | Minimum | Below target even on his best night. RX-07 done perfectly is not enough. |
| Weekly Kt/V actually delivered, last 28 days | 1.2965 | 1.7 | Minimum | Under-dialyzed. Fits the BUN of 74, metallic taste and poor appetite. |
| Nights in those 28 with every ordered cycle | 11 | 28 | Nights in the window | The 9.5 h order does not fit a 20:30 to 04:30 work night. |
| Nights with no day dwell | 7 | 28 | Nights in the window | No icodextrin, no daytime clearance or fluid removal. |
| UF per cycle, last 14 days vs April, mL | 150.357 | 161.574 | April baseline | Back to within about 10% of baseline. The membrane has not failed. |
| Urine lost since February, mL/day | -770 | 205.41 | PD fluid removal gained since April | He lost far more urine than PD made up. This is why he is overloaded. |
| RX-08, before surgery: Kt/V | 1.7132 | 1.7 | Minimum | Fits 20:30 to 04:30 plus one exchange after work. |
| RX-09a and RX-09b, healing: Kt/V | 1.191 | 1.3514 | RX-09b | Below target for 14 nights, on purpose. Similar to what he has been getting. |
| RX-10, steady state: Kt/V | 1.9033 | 1.8044 | Peritoneal part alone, no urine | Meets 1.7 even if urine stops. |
| PD ultrafiltration on RX-08, expected and floor, mL/day | 1320 | 1001.43 | Floor, if no extra UF per cycle | Against the 28-day average on the next line. Floor alone adds about 200 mL/day. |
| PD ultrafiltration, last 28 days, all nights, mL/day | 793.929 | 1200 | Figure in the 08/14 note | The note left out short nights, missed nights and missed day dwells. |
| Weight on the morning of surgery, expected and floor, kg | 83.3002 | 86.4359 | Floor | Target 85.5 kg or less by 08/26. |
| Next relapse expected if this catheter stays | 2026-09-02 | 2026-09-04 | Latest expected date | 08/27 is before this window. 09/17 is after it. |
| 60 antibiotic-free days complete | 2026-10-11 | 2026-11-10 | Packet due at South Bay | Holds only if 08/12 stays the last dose. |
| Chart: weekly Kt/V by source |   |   |   |   |
| Weekly Kt/V | Peritoneal | Renal | Total |   |
| On file, 07/14 | 1.5218 | 0.6785 | 2.2003 |   |
| Current urine | 1.5218 | 0.0989 | 1.6207 |   |
| Delivered, 28 days | 1.1976 | 0.0989 | 1.2965 |   |
| RX-08 | 1.6143 | 0.0989 | 1.7132 |   |
| RX-09a | 1.0921 | 0.0989 | 1.191 |   |
| RX-09b | 1.2525 | 0.0989 | 1.3514 |   |
| RX-10 | 1.8044 | 0.0989 | 1.9033 |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs from the chart |   |   |   |
|---|---|---|---|
| Blue = copied from the source named in column D. Yellow = assumption used in the prescription model. |   |   |   |
| Item | Value | Unit | Source / note |
| Patient |   |   |   |
| Age | 62 | y | Chart extract |
| Height | 175 | cm | Chart extract |
| Dry weight on file | 83 | kg | Chart extract, set 02/10/2026 |
| Home weight 08/16/2026, drained | 87.9 | kg | Home log |
| V, Watson, at dry weight | 43.2467 | L | Reproduces the laboratory figure of 43.2 L |
| V, Watson, at actual weight | 44.8941 | L | Sensitivity check only |
| Adequacy collection 02/09-02/10/2026 (report SR-26-021377) |   |   |   |
| Night effluent volume | 8650 | mL | Adequacy report |
| Night effluent urea N | 41 | mg/dL | Adequacy report |
| Day effluent volume (2.5% dextrose) | 1940 | mL | Adequacy report |
| Day effluent urea N | 58 | mg/dL | Adequacy report |
| Serum BUN | 60 | mg/dL | Adequacy report |
| Adequacy collection 07/13-07/14/2026 (report SR-26-118204) |   |   |   |
| Night effluent volume | 10720 | mL | Adequacy report; 5 x 2.0 L, 9.5 h. Matches cycler session 41976 |
| Night effluent urea N | 41 | mg/dL | Adequacy report |
| Day effluent volume (icodextrin) | 2390 | mL | Adequacy report |
| Day effluent urea N | 60 | mg/dL | Adequacy report |
| Serum BUN | 62 | mg/dL | Adequacy report |
| Length of the July collection | 25.5 | h | 07/13 18:50 to 07/14 20:20 |
| Urine collections |   |   |   |
| Urine volume, 02/10/2026 | 960 | mL | Used by the laboratory in BOTH the February and July reports |
| Urine urea N, 02/10/2026 | 262 | mg/dL | Laboratory workbook |
| Urine volume, 08/11/2026 | 190 | mL | Laboratory workbook, 08/12/26 column, row 27 |
| Urine urea N, 08/11/2026 | 238 | mg/dL | Laboratory workbook |
| Serum BUN, 08/12/2026 | 74 | mg/dL | Laboratory workbook |
| PET, 4-hour, 2.0 L 2.5% dextrose |   |   |   |
| D/P urea 1 h, 02/10/2026 | 0.55 |   | PET cumulative |
| D/P urea 2 h, 02/10/2026 | 0.76 |   | PET cumulative |
| D/P urea 4 h, 02/10/2026 | 0.91 |   | PET cumulative |
| D/P urea 1 h, 07/02/2026 | 0.66 |   | PET cumulative |
| D/P urea 2 h, 07/02/2026 | 0.86 |   | PET cumulative |
| D/P urea 4 h, 07/02/2026 | 0.96 |   | PET cumulative |
| Drain volume 4 h, 02/10/2026 | 2340 | mL | PET cumulative |
| Drain volume 4 h, 07/02/2026 | 2180 | mL | PET cumulative |
| Model assumptions |   |   |   |
| Fill plus drain time lost per liter of fill | 15 | min/L | Assumption: 2.0 L takes about 10 min in and 20 min out |
| Expected UF per 2.0 L night cycle, 2.5% in both bags | 210 | mL | Assumption: his measured mixed-bag figure plus 60 mL. Replace with the log on 08/24 |
| Expected UF, icodextrin 2.0 L, about 10.5 h | 330 | mL | Assumption: he measures about 390 mL at 15-16 h; reduced for the shorter dwell |
| Floor UF, icodextrin | 300 | mL | Assumption |
| Expected UF, 2.5% afternoon exchange, about 5.5 h | 150 | mL | Assumption: 180 mL at 4 h on the 07/02 PET (worst case membrane), less reabsorption |
| Floor UF, afternoon exchange | 100 | mL | Assumption |
| D/P urea, icodextrin, about 10.5 h | 0.95 |   | Assumption: 0.97 measured in July after a longer dwell |
| D/P urea, afternoon exchange | 0.91 |   | Set to the 4 h February value; the real dwell is longer, so this is conservative |

**Sheet: Adequacy**

| Weekly Kt/V: reported, corrected, and actually delivered |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Method is the laboratory's own: 7 x sum(volume x urea N / BUN) / V. Only the inputs change from column to column. |   |   |   |   |   |   |
|   | Feb 2026 as reported | July 2026 as reported | July 2026, current urine | July, current urine, per 24 h | Last 28 days delivered | Sensitivity: delivered, V at actual wt |
| Night effluent, mL | 8650 | 10720 | 10720 | 10720 | from log | from log |
| Night urea N, mg/dL | 41 | 41 | 41 | 41 | from log | from log |
| Day effluent, mL | 1940 | 2390 | 2390 | 2390 | from log | from log |
| Day urea N, mg/dL | 58 | 60 | 60 | 60 | from log | from log |
| BUN for effluent, mg/dL | 60 | 62 | 62 | 62 | from log | from log |
| Urine, mL / 24 h | 960 | 960 | 190 | 190 | 190 | 190 |
| Urine urea N, mg/dL | 262 | 262 | 238 | 238 | 238 | 238 |
| BUN for urine, mg/dL | 60 | 60 | 74 | 74 | 74 | 74 |
| V, L | 43.2467 | 43.2467 | 43.2467 | 43.2467 | 43.2467 | 44.8941 |
| Peritoneal urea clearance, L/day | 7.7862 | 9.4019 | 9.4019 | 8.8489 | 7.3987 | 7.3987 |
| Renal urea clearance, L/day | 4.192 | 4.192 | 0.6111 | 0.6111 | 0.6111 | 0.6111 |
| Peritoneal weekly Kt/V | 1.2603 | 1.5218 | 1.5218 | 1.4323 | 1.1976 | 1.1536 |
| Renal weekly Kt/V | 0.6785 | 0.6785 | 0.0989 | 0.0989 | 0.0989 | 0.0953 |
| TOTAL weekly Kt/V | 1.9388 | 2.2003 | 1.6207 | 1.5312 | 1.2965 | 1.2489 |
| Against the 1.7 minimum | Meets | Meets | BELOW | BELOW | BELOW | BELOW |
| Shortfall or margin | 0.2388 | 0.5003 | -0.0793 | -0.1688 | -0.4035 | -0.4511 |
| Window for "delivered" |   |   |   |   |   |   |
| First session | 2026-07-20 |   |   |   |   |   |
| Last session | 2026-08-16 |   |   |   |   |   |
| Nights in window | 28 |   |   |   |   |   |
| Nights with all ordered cycles done | 11 |   |   |   |   |   |
| Nights that ended without a day dwell | 7 |   |   |   |   |   |
| Nights with no therapy at all | 2 |   |   |   |   |   |
| The laboratory computed the July renal component from the 02/10/2026 urine (960 mL). He was making 190 mL on 08/11/2026. That single substitution accounts for the whole difference between columns C and D. |   |   |   |   |   |   |
| He connected at 18:50 on the July collection night to fit the full 9.5 h. On most work nights he cannot connect before about 20:30 and stops about 04:15 to 04:30. |   |   |   |   |   |   |
| Delivered = every session in the window, applying the July urea ratios (night 41/62, day 60/62) to the volumes the cycler recorded. |   |   |   |   |   |   |
| Column E is a cross-check: the July collection ran 25.5 h. He drains once a day, so column D is the figure I use. |   |   |   |   |   |   |

**Sheet: Membrane\_UF**

| Is this ultrafiltration failure? Ultrafiltration by period, and the timing of the 07/02 PET |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Averages are live from the Cycler\_log sheet; all nights are counted, including short and missed ones. |   |   |   |   |   |   |   |   |   |   |
| Period | From | To | Nights | Cycles done | Night UF mL/day | Night UF mL/cycle | Day UF mL/day | PD UF mL/day | Urine mL/day | Total removed mL/day |
| April baseline, RX-06 | 2026-04-07 | 2026-05-03 | 27 | 108 | 646.296 | 161.574 | -57.7778 | 588.519 | 960 | 1548.52 |
| Peritonitis 1, on treatment | 2026-05-04 | 2026-05-17 | 14 | 56 | 382.857 | 95.7143 | -137.857 | 245 | not measured |   |
| Between 1 and 2 | 2026-05-18 | 2026-06-07 | 21 | 84 | 557.143 | 139.286 | -70 | 487.143 | not measured |   |
| Peritonitis 2, on treatment | 2026-06-08 | 2026-06-28 | 21 | 84 | 374.762 | 93.6905 | -128.571 | 246.19 | not measured |   |
| Week of the 07/02 PET | 2026-06-29 | 2026-07-05 | 7 | 28 | 475.714 | 118.929 | -70 | 405.714 | not measured |   |
| RX-07 before peritonitis 3 | 2026-07-07 | 2026-07-21 | 15 | 66 | 624 | 141.818 | 352.667 | 976.667 | not measured |   |
| Peritonitis 3, first 9 days | 2026-07-22 | 2026-07-30 | 9 | 35 | 325.556 | 83.7143 | 276.667 | 602.222 | not measured |   |
| RX-07, recovered | 2026-07-31 | 2026-08-16 | 17 | 70 | 612.353 | 148.714 | 282.353 | 894.706 | 190 | 1084.71 |
| Last 14 days | 2026-08-03 | 2026-08-16 | 14 | 56 | 601.429 | 150.357 | 282.143 | 883.571 | 190 | 1073.57 |
| Last 28 days | 2026-07-20 | 2026-08-16 | 28 | 113 | 518.214 | 128.407 | 275.714 | 793.929 | 190 | 983.929 |
| How the fluid was lost and gained |   |   |   |   |   |   |   |   |   |   |
| Change in PD ultrafiltration, April to last 28 days, mL/day | 205.41 |   |   |   |   |   |   |   |   |   |
| Change in urine, February to August, mL/day | -770 |   |   |   |   |   |   |   |   |   |
| Net change in daily fluid removed, mL/day | -564.59 |   |   |   |   |   |   |   |   |   |
| Was the 07/02 PET valid for a membrane diagnosis? |   |   |   |   |   |   |   |   |   |   |
| Last vancomycin dose, episode 2 | 2026-06-29 |   |   |   |   |   |   |   |   |   |
| PET date | 2026-07-02 |   |   |   |   |   |   |   |   |   |
| Days from end of treatment to PET | 3 | Standard: wait at least 28 days after peritonitis resolves. |   |   |   |   |   |   |   |   |
| 4-h net UF on that PET, mL | 180 | Failure on a 2.5% bag is under 100 mL (under 400 mL on 4.25%). This does not meet it. |   |   |   |   |   |   |   |   |
| Independent check: which PET does the 07/13 night behave like? |   |   |   |   |   |   |   |   |   |   |
| Measured night D/P urea, 07/13/2026 | 0.6613 |   |   |   |   |   |   |   |   |   |
| Dwell per cycle that night, min (5 x 2.0 L, 9.5 h) | 84 |   |   |   |   |   |   |   |   |   |
| Expected if high average (February PET) | 0.634 |   |   |   |   |   |   |   |   |   |
| Expected if fast (07/02 PET) | 0.74 |   |   |   |   |   |   |   |   |   |
| Closer to | February | Two weeks after treatment ended the membrane was already behaving as it did in February. |   |   |   |   |   |   |   |   |
| UF per cycle, last 14 days as % of April | 0.9306 |   |   |   |   |   |   |   |   |   |

**Sheet: Prescriptions**

| What each proposed prescription is expected to deliver |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue on yellow = prescription settings and assumptions. D/P urea is read from the 02/10/2026 PET at the calculated dwell, then calibrated to the two measured collections. |   |   |   |   |   |   |   |
|   | RX-07 as ordered | RX-07 as performed, work night | RX-08 tonight only, no afternoon exchange | RX-08 before surgery | RX-09a healing | RX-09b healing | RX-10 steady state |
| From | 2026-07-06 | 2026-07-06 | 2026-08-17 | 2026-08-18 | 2026-08-28 | 2026-09-04 | 2026-09-11 |
| To | 2026-08-16 | 2026-08-16 | 2026-08-17 | 2026-08-26 | 2026-09-03 | 2026-09-10 | transplant |
| Night cycles | 5 | 4 | 4 | 4 | 9 | 7 | 4 |
| Night fill, L per cycle | 2 | 2 | 2 | 2 | 1.2 | 1.6 | 2.5 |
| Night therapy time, h | 9.5 | 7.75 | 8 | 8 | 12 | 12 | 8 |
| Icodextrin day dwell, L | 2 | 2 | 2 | 2 | 0 | 0 | 2 |
| Afternoon 2.5% exchange, L | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| Dwell per cycle, min | 84 | 86.25 | 90 | 90 | 62 | 78.8571 | 82.5 |
| D/P urea at that dwell, from February PET | 0.634 | 0.6419 | 0.655 | 0.655 | 0.557 | 0.616 | 0.6288 |
| D/P urea, calibrated | 0.6614 | 0.6696 | 0.6833 | 0.6833 | 0.581 | 0.6426 | 0.6559 |
| UF per night cycle, expected, mL | 150.357 | 150.357 | 210 | 210 | 126 | 168 | 262.5 |
| UF per night cycle, floor, mL | 150.357 | 150.357 | 150.357 | 150.357 | 90.2143 | 120.286 | 187.946 |
| Night drain volume, L | 10.7518 | 8.6014 | 8.6014 | 8.6014 | 11.6119 | 12.042 | 10.7518 |
| Night urea clearance, L/day | 7.1108 | 5.7593 | 5.877 | 5.877 | 6.7469 | 7.738 | 7.0519 |
| Icodextrin urea clearance, L/day | 2.185 | 2.185 | 2.185 | 2.185 | 0 | 0 | 2.185 |
| Afternoon urea clearance, L/day | 0 | 0 | 0 | 1.911 | 0 | 0 | 1.911 |
| Peritoneal weekly Kt/V | 1.5046 | 1.2859 | 1.3049 | 1.6143 | 1.0921 | 1.2525 | 1.8044 |
| Renal weekly Kt/V (190 mL urine) | 0.0989 | 0.0989 | 0.0989 | 0.0989 | 0.0989 | 0.0989 | 0.0989 |
| TOTAL weekly Kt/V, expected | 1.6035 | 1.3848 | 1.4039 | 1.7132 | 1.191 | 1.3514 | 1.9033 |
| Peritoneal alone, if urine stops | 1.5046 | 1.2859 | 1.3049 | 1.6143 | 1.0921 | 1.2525 | 1.8044 |
| Total with V at actual weight | 1.5447 | 1.334 | 1.3523 | 1.6503 | 1.1473 | 1.3018 | 1.8335 |
| Total if 2 afternoon exchanges a week are missed | 1.6035 | 1.3848 | 1.4039 | 1.6248 | 1.191 | 1.3514 | 1.815 |
| PD ultrafiltration, expected, mL/day | 1081.79 | 931.429 | 1170 | 1320 | 1134 | 1176 | 1530 |
| PD ultrafiltration, floor, mL/day | 1051.79 | 901.429 | 901.429 | 1001.43 | 811.929 | 842 | 1151.79 |
| Night solution used, L (two 6 L bags = 12 L) | 10 | 8 | 8 | 8 | 10.8 | 11.2 | 10 |
| Calibration: does the model reproduce the two measured collections? |   |   |   |   |   |   |   |
|   | Feb 2026 | July 2026 |   |   |   |   |   |
| Dwell per cycle, min | 90 | 84 |   |   |   |   |   |
| D/P urea from February PET at that dwell | 0.655 | 0.634 |   |   |   |   |   |
| D/P urea measured in the night bag | 0.6833 | 0.6613 |   |   |   |   |   |
| Ratio measured / predicted | 1.0433 | 1.043 |   |   |   |   |   |
| Calibration factor used above | 1.0432 |   |   |   |   |   |   |
| Check: RX-07 as ordered, model vs July measurement | 1.5046 | 1.5218 |   |   |   |   |   |
| Rescue only: temporary in-center hemodialysis, M/W/F 10:30 |   |   |   |   |   |   |   |
| Treatment time, h | 4 |   |   |   |   |   |   |
| Sessions a week | 3 |   |   |   |   |   |   |
| Urea clearance in vivo, tunneled line, blood flow 350 mL/min | 230 |   |   |   |   |   |   |
| Delivered single-pool Kt/V (target at least 1.2) | 1.2764 |   |   |   |   |   |   |
| Equilibrated Kt/V, central venous access | 1.1464 |   |   |   |   |   |   |
| Standard weekly Kt/V (minimum 2.1) | 2.1076 |   |   |   |   |   |   |
| Single-pool figure excludes the extra 0.1 or so from fluid removal. Standard Kt/V for HD and weekly Kt/V for PD are different scales: do not compare 2.1 with 1.7. |   |   |   |   |   |   |   |
| Clearances use the floor UF, so Kt/V is not inflated by the UF assumption. Night D/P below 60 min is read as a straight line from zero, which understates short dwells. |   |   |   |   |   |   |   |

**Sheet: Fluid**

| Fluid balance and expected weight |   |   |   |   |   |
|---|---|---|---|---|---|
| Start = home weight 08/16/2026. The floor assumes no extra ultrafiltration per cycle. Reduced salt intake is NOT credited in either line. |   |   |   |   |   |
| Where he is now |   |   |   |   |   |
| PD ultrafiltration, last 28 days, mL/day | 793.929 |   |   |   |   |
| Urine, mL/day | 190 |   |   |   |   |
| Weight trend, last 28 days, kg/day | 0.0511 |   |   |   |   |
| Implied net fluid intake (intake less skin and stool loss), mL/day | 1035.02 |   |   |   |   |
| Weight over dry weight, kg | 4.9 |   |   |   |   |
| Sodium held in that fluid at 140 mmol/L, g | 15.778 |   |   |   |   |
| Diet sodium now, g/day | 3.8 |   |   |   |   |
| Diet sodium goal, g/day | 2 |   |   |   |   |
| Fluid that the extra salt holds, mL/day (upside, not credited) | 559.006 |   |   |   |   |
| Expected change on each prescription | Expected UF | Floor UF | Expected kg/day | Floor kg/day |   |
| RX-08, 08/17 night only | 1170 | 901.429 | -0.325 | -0.0564 |   |
| RX-08, 08/18 to 08/26 | 1320 | 1001.43 | -0.475 | -0.1564 |   |
| 08/27 surgery, no dialysis | 0 | 0 | 0.845 | 0.845 |   |
| RX-09a, 08/28 to 09/03 | 1134 | 811.929 | -0.289 | 0.0331 |   |
| RX-09b, 09/04 to 09/10 | 1176 | 842 | -0.331 | 0.003 |   |
| RX-10, 09/11 onward | 1530 | 1151.79 | -0.685 | -0.3068 |   |
| Morning of | Expected kg | Floor kg | Dry wt on file | Period row | How I read this |
| 2026-08-17 | 87.9 | 87.9 | 83 | start | The target for surgery is 85.5 kg or less. It sits between the two lines. |
| 2026-08-18 | 87.575 | 87.8436 | 83 | RX-08, 08/17 night only |   |
| 2026-08-19 | 87.1 | 87.6872 | 83 | RX-08, 08/18 to 08/26 | Expected loss is held at dry weight; in practice it slows as he nears it. |
| 2026-08-20 | 86.6251 | 87.5308 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-21 | 86.1501 | 87.3744 | 83 | RX-08, 08/18 to 08/26 | If he loses more than 1.0 kg/day on 2 days running, or is under 84.0 kg before surgery, or systolic is under 110: one 2.5% night bag goes back to 1.5%. |
| 2026-08-22 | 85.6751 | 87.218 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-23 | 85.2001 | 87.0616 | 83 | RX-08, 08/18 to 08/26 | On 08/24 replace the UF assumptions on Inputs with that week's cycler averages. |
| 2026-08-24 | 84.7252 | 86.9052 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-25 | 84.2502 | 86.7488 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-26 | 83.7752 | 86.5924 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-27 | 83.3002 | 86.4359 | 83 | RX-08, 08/18 to 08/26 |   |
| 2026-08-28 | 84.1453 | 87.281 | 83 | 08/27 surgery, no dialysis |   |
| 2026-08-29 | 83.8563 | 87.3141 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-08-30 | 83.5673 | 87.3472 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-08-31 | 83.2783 | 87.3803 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-09-01 | 83 | 87.4133 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-09-02 | 83 | 87.4464 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-09-03 | 83 | 87.4795 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-09-04 | 83 | 87.5126 | 83 | RX-09a, 08/28 to 09/03 |   |
| 2026-09-05 | 83 | 87.5157 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-06 | 83 | 87.5187 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-07 | 83 | 87.5217 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-08 | 83 | 87.5247 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-09 | 83 | 87.5277 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-10 | 83 | 87.5308 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-11 | 83 | 87.5338 | 83 | RX-09b, 09/04 to 09/10 |   |
| 2026-09-12 | 83 | 87.227 | 83 | RX-10, 09/11 onward |   |
| 2026-09-13 | 83 | 86.9203 | 83 | RX-10, 09/11 onward |   |
| 2026-09-14 | 83 | 86.6135 | 83 | RX-10, 09/11 onward |   |
| 2026-09-15 | 83 | 86.3067 | 83 | RX-10, 09/11 onward |   |
| 2026-09-16 | 83 | 86 | 83 | RX-10, 09/11 onward |   |
| 2026-09-17 | 83 | 85.6932 | 83 | RX-10, 09/11 onward |   |
| 2026-09-18 | 83 | 85.3865 | 83 | RX-10, 09/11 onward |   |
| 2026-09-19 | 83 | 85.0797 | 83 | RX-10, 09/11 onward |   |
| 2026-09-20 | 83 | 84.7729 | 83 | RX-10, 09/11 onward |   |
| 2026-09-21 | 83 | 84.4662 | 83 | RX-10, 09/11 onward |   |
| 2026-09-22 | 83 | 84.1594 | 83 | RX-10, 09/11 onward |   |
| 2026-09-23 | 83 | 83.8526 | 83 | RX-10, 09/11 onward |   |
| 2026-09-24 | 83 | 83.5459 | 83 | RX-10, 09/11 onward |   |
| 2026-09-25 | 83 | 83.2391 | 83 | RX-10, 09/11 onward |   |

… (6 more rows in the original file)

(1 chart on this sheet)

**Sheet: Antibiotic\_clock**

| 60-day antibiotic clock and the relapse interval |   |   |   |   |
|---|---|---|---|---|
| Why 08/27 and not 09/17. |   |   |   |   |
| Episode | Onset | Last vancomycin | Days to next onset | Organism |
| Episode 1 | 2026-05-04 | 2026-05-18 | 21 | S. epidermidis |
| Episode 2 | 2026-06-08 | 2026-06-29 | 23 | S. epidermidis |
| Episode 3 | 2026-07-22 | 2026-08-12 | watching | S. epidermidis |
| Relapse = same organism within 28 days of finishing treatment. All three isolates have the same susceptibility pattern. |   |   |   |   |
| If the catheter stays in, next relapse expected from | 2026-09-02 |   |   |   |
| to | 2026-09-04 |   |   |   |
| Transplant requirement: full days since last antibiotic for peritonitis | 60 |   |   |   |
| Packet due at South Bay | 2026-11-10 |   |   |   |
| 60 full days complete if 08/12 stays the last dose | 2026-10-11 |   |   |   |
| Last date any peritonitis antibiotic can end and still qualify | 2026-09-10 |   |   |   |
| Surgery date | 08/20 | 08/27 | 09/17 |   |
| Date | 2026-08-20 | 2026-08-27 | 2026-09-17 |   |
| Days since last vancomycin (negative cultures before about day 14 prove little) | 8 | 15 | 36 |   |
| Before the expected relapse window? | Yes | Yes | NO |   |
| If the surgical dose were counted, 60 full days complete on | 2026-10-19 | 2026-10-26 | 2026-11-16 |   |
| Still before the packet date? | Yes | Yes | NO |   |
| Working days left with Dr. Porter before he leaves 09/21 | 20 | 15 | 1 |   |
| Relapse on the expected date, 21 days of treatment: 60 full days complete on | 2026-11-22 | MISSES November |   |   |
| Last apixaban dose allowed for a 07:00 arrival on 08/20 (72 h) | 2026-08-17 07:00 |   |   |   |
| Last apixaban dose allowed for a 07:00 arrival on 08/27 (72 h) | 2026-08-24 07:00 |   |   |   |

**Sheet: Supporting\_labs**

| Home meter against laboratory plasma glucose; corrected calcium |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Laboratory draws were fasting, 07:05 to 07:50, gel tube separated within 30 min, no hemolysis. |   |   |   |   |   |   |   |   |
| Date | Home meter fasting | Lab plasma fasting | Meter minus lab | Icodextrin in use | Glargine, units | Calcium mg/dL | Albumin g/dL | Corrected Ca |
| 2026-04-14 | 151 | 144 | 7 | No | 22 | 9.5 | 3.6 | 9.82 |
| 2026-05-12 | 177 | 169 | 8 | No | 22 | 9.7 | 3.1 | 10.42 |
| 2026-06-09 | 158 | 163 | -5 | No | 22 | 9.8 | 3 | 10.6 |
| 2026-07-14 | 213 | 112 | 101 | Yes | 22 | 10 | 2.9 | 10.88 |
| 2026-08-12 | 160 | 58 | 102 | Yes | 42 | 10.1 | 2.7 | 11.14 |
| Average error, before |   |   | 3.3333 |   |   |   |   |   |
| Average error, on ico |   |   | 101.5 |   |   |   |   |   |
| Meter reading | Date | Reading | Likely true value | Note |   |   |   |   |
| Confused, 05:10 | 2026-08-09 | 148 | 46.5 | Home log |   |   |   |   |
| Shaky at work | 2026-08-13 | 170 | 68.5 | Fasting value that morning |   |   |   |   |
| Latest fasting | 2026-08-16 | 172 | 70.5 | Home log |   |   |   |   |
| Do not use this subtraction to treat him: two pairs are enough to prove the meter wrong, not to correct it. Icodextrin is broken down to maltose, which a GDH-PQQ strip reads as glucose. |   |   |   |   |   |   |   |   |
| Mean glargine effect, 07/14 to 08/12, mg/dL per unit |   |   | 2.7 |   |   |   |   |   |
| Lab fasting glucose expected at 18 units |   |   | 122.8 |   |   |   |   |   |

**Sheet: Cycler\_log**

| Cycler export 04/06 to 08/16/2026, with daily clearance and ultrafiltration calculated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to L and Q are raw. M to P are formulas. Initial drain belongs to the day dwell hung the night before. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session date | Rx | Cycles ordered | Cycles done | Start | End | Initial drain mL | Night fill mL | Night drain mL | Last fill | Last fill mL | Status | Day UF mL | Night + day UF mL | Night urea clearance L | Day urea clearance L |
| 2026-04-06 | RX-06 | 4 | 4 | 20:46 | 04:51 | 1970 | 8000 | 8660 | DEX 2.5% | 2000 | Completed | n/a | n/a | 5.9177 | 1.9043 |
| 2026-04-07 | RX-06 | 4 | 4 | 20:41 | 04:50 | 1910 | 8000 | 8620 | DEX 2.5% | 2000 | Completed | -90 | 530 | 5.8903 | 1.8463 |
| 2026-04-08 | RX-06 | 4 | 4 | 20:32 | 04:42 | 1950 | 8000 | 8650 | DEX 2.5% | 2000 | Completed | -50 | 600 | 5.9108 | 1.885 |
| 2026-04-09 | RX-06 | 4 | 4 | 20:34 | 04:38 | 1910 | 8000 | 8670 | DEX 2.5% | 2000 | Completed | -90 | 580 | 5.9245 | 1.8463 |
| 2026-04-10 | RX-06 | 4 | 4 | 21:26 | 05:39 | 1860 | 8000 | 8650 | DEX 2.5% | 2000 | Completed | -140 | 510 | 5.9108 | 1.798 |
| 2026-04-11 | RX-06 | 4 | 4 | 21:40 | 05:43 | 1940 | 8000 | 8690 | DEX 2.5% | 2000 | Completed; Low drain x1 | -60 | 630 | 5.9382 | 1.8753 |
| 2026-04-12 | RX-06 | 4 | 4 | 20:44 | 04:54 | 1930 | 8000 | 8590 | DEX 2.5% | 2000 | Completed | -70 | 520 | 5.8698 | 1.8657 |
| 2026-04-13 | RX-06 | 4 | 4 | 20:25 | 04:39 | 1920 | 8000 | 8710 | DEX 2.5% | 2000 | Completed | -80 | 630 | 5.9518 | 1.856 |
| 2026-04-14 | RX-06 | 4 | 4 | 20:37 | 04:46 | 1950 | 8000 | 8630 | DEX 2.5% | 2000 | Completed; Low drain x1 | -50 | 580 | 5.8972 | 1.885 |
| 2026-04-15 | RX-06 | 4 | 4 | 20:48 | 05:04 | 1970 | 8000 | 8670 | DEX 2.5% | 2000 | Completed | -30 | 640 | 5.9245 | 1.9043 |
| 2026-04-16 | RX-06 | 4 | 4 | 20:35 | 04:40 | 1940 | 8000 | 8610 | DEX 2.5% | 2000 | Completed | -60 | 550 | 5.8835 | 1.8753 |
| 2026-04-17 | RX-06 | 4 | 4 | 21:48 | 05:51 | 1970 | 8000 | 8580 | DEX 2.5% | 2000 | Completed | -30 | 550 | 5.863 | 1.9043 |
| 2026-04-18 | RX-06 | 4 | 4 | 21:24 | 05:36 | 1900 | 8000 | 8670 | DEX 2.5% | 2000 | Completed | -100 | 570 | 5.9245 | 1.8367 |
| 2026-04-19 | RX-06 | 4 | 4 | 20:37 | 04:42 | 1980 | 8000 | 8630 | DEX 2.5% | 2000 | Completed | -20 | 610 | 5.8972 | 1.914 |
| 2026-04-20 | RX-06 | 4 | 4 | 20:26 | 04:32 | 1950 | 8000 | 8650 | DEX 2.5% | 2000 | Completed; Low drain x1 | -50 | 600 | 5.9108 | 1.885 |
| 2026-04-21 | RX-06 | 4 | 4 | 20:47 | 04:56 | 1920 | 8000 | 8600 | DEX 2.5% | 2000 | Completed | -80 | 520 | 5.8767 | 1.856 |
| 2026-04-22 | RX-06 | 4 | 4 | 20:41 | 04:51 | 1890 | 8000 | 8630 | DEX 2.5% | 2000 | Completed; Low drain x1 | -110 | 520 | 5.8972 | 1.827 |
| 2026-04-23 | RX-06 | 4 | 4 | 20:27 | 04:36 | 1900 | 8000 | 8650 | DEX 2.5% | 2000 | Completed | -100 | 550 | 5.9108 | 1.8367 |
| 2026-04-24 | RX-06 | 4 | 4 | 21:29 | 05:32 | 2020 | 8000 | 8580 | DEX 2.5% | 2000 | Completed; Low drain x1 | 20 | 600 | 5.863 | 1.9527 |
| 2026-04-25 | RX-06 | 4 | 4 | 21:45 | 06:00 | 1920 | 8000 | 8660 | DEX 2.5% | 2000 | Completed | -80 | 580 | 5.9177 | 1.856 |
| 2026-04-26 | RX-06 | 4 | 4 | 20:33 | 04:35 | 1890 | 8000 | 8700 | DEX 2.5% | 2000 | Completed | -110 | 590 | 5.945 | 1.827 |
| 2026-04-27 | RX-06 | 4 | 4 | 20:37 | 04:40 | 1990 | 8000 | 8610 | DEX 2.5% | 2000 | Completed | -10 | 600 | 5.8835 | 1.9237 |
| 2026-04-28 | RX-06 | 4 | 4 | 20:48 | 05:03 | 2010 | 8000 | 8570 | DEX 2.5% | 2000 | Completed | 10 | 580 | 5.8562 | 1.943 |
| 2026-04-29 | RX-06 | 4 | 4 | 20:30 | 04:37 | 1960 | 8000 | 8670 | DEX 2.5% | 2000 | Completed | -40 | 630 | 5.9245 | 1.8947 |
| 2026-04-30 | RX-06 | 4 | 4 | 20:32 | 04:37 | 1960 | 8000 | 8690 | DEX 2.5% | 2000 | Completed | -40 | 650 | 5.9382 | 1.8947 |
| 2026-05-01 | RX-06 | 4 | 4 | 21:09 | 05:21 | 1890 | 8000 | 8690 | DEX 2.5% | 2000 | Completed | -110 | 580 | 5.9382 | 1.827 |
| 2026-05-02 | RX-06 | 4 | 4 | 21:58 | 06:11 | 2000 | 8000 | 8720 | DEX 2.5% | 2000 | Completed | 0 | 720 | 5.9587 | 1.9333 |
| 2026-05-03 | RX-06 | 4 | 4 | 20:47 | 04:50 | 2010 | 8000 | 8660 | DEX 2.5% | 2000 | Completed | 10 | 670 | 5.9177 | 1.943 |
| 2026-05-04 | RX-06 | 4 | 4 | 20:43 | 04:52 | 1790 | 8000 | 8310 | DEX 2.5% | 2000 | Completed | -210 | 100 | 5.6785 | 1.7303 |
| 2026-05-05 | RX-06 | 4 | 4 | 20:35 | 04:37 | 1880 | 8000 | 8290 | DEX 2.5% | 2000 | Completed | -120 | 170 | 5.6648 | 1.8173 |
| 2026-05-06 | RX-06 | 4 | 4 | 20:26 | 04:37 | 1900 | 8000 | 8350 | DEX 2.5% | 2000 | Completed | -100 | 250 | 5.7058 | 1.8367 |
| 2026-05-07 | RX-06 | 4 | 4 | 20:36 | 04:49 | 1930 | 8000 | 8300 | DEX 2.5% | 2000 | Completed | -70 | 230 | 5.6717 | 1.8657 |
| 2026-05-08 | RX-06 | 4 | 4 | 21:12 | 05:16 | 1850 | 8000 | 8330 | DEX 2.5% | 2000 | Completed | -150 | 180 | 5.6922 | 1.7883 |
| 2026-05-09 | RX-06 | 4 | 4 | 21:45 | 05:49 | 1860 | 8000 | 8320 | DEX 2.5% | 2000 | Completed | -140 | 180 | 5.6853 | 1.798 |
| 2026-05-10 | RX-06 | 4 | 4 | 20:48 | 04:51 | 1780 | 8000 | 8340 | DEX 2.5% | 2000 | Completed | -220 | 120 | 5.699 | 1.7207 |
| 2026-05-11 | RX-06 | 4 | 4 | 20:48 | 05:01 | 1880 | 8000 | 8420 | DEX 2.5% | 2000 | Completed | -120 | 300 | 5.7537 | 1.8173 |
| 2026-05-12 | RX-06 | 4 | 4 | 20:48 | 05:02 | 1840 | 8000 | 8420 | DEX 2.5% | 2000 | Completed | -160 | 260 | 5.7537 | 1.7787 |
| 2026-05-13 | RX-06 | 4 | 4 | 20:28 | 04:40 | 1810 | 8000 | 8390 | DEX 2.5% | 2000 | Completed | -190 | 200 | 5.7332 | 1.7497 |
| 2026-05-14 | RX-06 | 4 | 4 | 20:27 | 04:35 | 1900 | 8000 | 8440 | DEX 2.5% | 2000 | Completed | -100 | 340 | 5.7673 | 1.8367 |
| 2026-05-15 | RX-06 | 4 | 4 | 21:25 | 05:36 | 1850 | 8000 | 8430 | DEX 2.5% | 2000 | Completed | -150 | 280 | 5.7605 | 1.7883 |
| 2026-05-16 | RX-06 | 4 | 4 | 22:05 | 06:12 | 1800 | 8000 | 8550 | DEX 2.5% | 2000 | Completed | -200 | 350 | 5.8425 | 1.74 |
| 2026-05-17 | RX-06 | 4 | 4 | 20:28 | 04:33 | 2000 | 8000 | 8470 | DEX 2.5% | 2000 | Completed | 0 | 470 | 5.7878 | 1.9333 |
| 2026-05-18 | RX-06 | 4 | 4 | 20:36 | 04:41 | 1900 | 8000 | 8480 | DEX 2.5% | 2000 | Completed | -100 | 380 | 5.7947 | 1.8367 |
| 2026-05-19 | RX-06 | 4 | 4 | 20:41 | 04:48 | 1920 | 8000 | 8510 | DEX 2.5% | 2000 | Completed | -80 | 430 | 5.8152 | 1.856 |
| 2026-05-20 | RX-06 | 4 | 4 | 20:39 | 04:44 | 1960 | 8000 | 8490 | DEX 2.5% | 2000 | Completed; Low drain x1 | -40 | 450 | 5.8015 | 1.8947 |
| 2026-05-21 | RX-06 | 4 | 4 | 20:20 | 04:29 | 1960 | 8000 | 8560 | DEX 2.5% | 2000 | Completed | -40 | 520 | 5.8493 | 1.8947 |
| 2026-05-22 | RX-06 | 4 | 4 | 21:43 | 05:46 | 1920 | 8000 | 8510 | DEX 2.5% | 2000 | Completed; Low drain x1 | -80 | 430 | 5.8152 | 1.856 |
| 2026-05-23 | RX-06 | 4 | 4 | 21:22 | 05:31 | 1990 | 8000 | 8610 | DEX 2.5% | 2000 | Completed | -10 | 600 | 5.8835 | 1.9237 |
| 2026-05-24 | RX-06 | 4 | 4 | 20:29 | 04:45 | 1890 | 8000 | 8530 | DEX 2.5% | 2000 | Completed | -110 | 420 | 5.8288 | 1.827 |
| 2026-05-25 | RX-06 | 4 | 4 | 20:29 | 04:45 | 1950 | 8000 | 8500 | DEX 2.5% | 2000 | Completed | -50 | 450 | 5.8083 | 1.885 |
| 2026-05-26 | RX-06 | 4 | 4 | 20:36 | 04:40 | 1910 | 8000 | 8610 | DEX 2.5% | 2000 | Completed | -90 | 520 | 5.8835 | 1.8463 |
| 2026-05-27 | RX-06 | 4 | 4 | 20:48 | 04:53 | 1890 | 8000 | 8640 | DEX 2.5% | 2000 | Completed | -110 | 530 | 5.904 | 1.827 |
| 2026-05-28 | RX-06 | 4 | 4 | 20:39 | 04:41 | 1950 | 8000 | 8540 | DEX 2.5% | 2000 | Completed | -50 | 490 | 5.8357 | 1.885 |
| 2026-05-29 | RX-06 | 4 | 4 | 21:37 | 05:47 | 1990 | 8000 | 8580 | DEX 2.5% | 2000 | Completed | -10 | 570 | 5.863 | 1.9237 |
| 2026-05-30 | RX-06 | 4 | 4 | 21:43 | 05:45 | 1950 | 8000 | 8540 | DEX 2.5% | 2000 | Completed; Low drain x1 | -50 | 490 | 5.8357 | 1.885 |
| 2026-05-31 | RX-06 | 4 | 4 | 20:48 | 05:01 | 1820 | 8000 | 8650 | DEX 2.5% | 2000 | Completed; Low drain x1 | -180 | 470 | 5.9108 | 1.7593 |
| 2026-06-01 | RX-06 | 4 | 4 | 20:25 | 04:28 | 1910 | 8000 | 8590 | DEX 2.5% | 2000 | Completed | -90 | 500 | 5.8698 | 1.8463 |

… (76 more rows and more columns in the original file)

## Ivanova\_Home\_Instructions\_2026-08-17.docx

[Open the file](output/Ivanova_Home_Instructions_2026-08-17.docx) · Word document, 37 KB

**Mr. Ivanova: what to do until surgery on August 27**

Start tonight, Mon, Aug 17, 2026. **Clinic, day or night: \_\_\_\_\_\_\_\_\_\_\_\_\_\_**

#### 1. Low sugar: your old meter was wrong

- The purple bag makes the Medallo meter read too high. Keep the purple bag. **Never use the Medallo meter again.** Use only **TruVanta**.

- Test before meals and at bedtime. Also 3 am tonight, Tuesday, Wednesday.

- Long-acting insulin: **18 units** at bedtime. **Not 42. Not 46.** If bedtime sugar is under 100, eat and call us first.

- Meal insulin: **3 units** after you eat. None if you ate less than half.

- **Shaky, sweaty, mixed up, or under 70?** Take 4 glucose tablets or half a cup of juice, **whatever the meter says.** Test in 15 minutes. Repeat if not better. Then call us.

#### 2. Pills

- **STOP:** naproxen, Aleve, Advil, apixaban (Eliquis), calcium acetate, calcitriol, iron pill, docusate.

- **START:** pantoprazole, potassium powder, MiraLAX: each 2 times a day. Senna: 2 at bedtime. Tylenol for pain. Keep your other pills.

#### 3. Dialysis every day

- **8:30 pm to 4:30 am:** 4 fills, two **2.5%** bags. Purple bag last.

- **About 3 pm, from Tuesday:** drain the purple bag. Put in one 2.5% bag by hand. Keep it in until 8:30 pm. Ms. Green will show you.

- Each day write down weight, blood pressure and sugars.

#### 4. Food and drink

- Tomato, potato, banana, beans are **OK now**. Eat egg, chicken or fish at each meal. No lunch truck or canned soup: too salty. **5 cups** of fluid a day.

#### 5. Your dates

- **Tue, Aug 18:** stay home. Ms. Green comes at 10 am.

- **Thu, Aug 20:** stomach scope. We will call with the time.

- **Fri, Aug 21 and Mon, Aug 24:** clinic, 3:30 pm.

- **Wed, Aug 26:** stay home. Bowel prep 10 am. Clinic 3:30 pm.

- **Thu, Aug 27:** surgery, 7 am. You get a new tube.

- **Night before scope and surgery:** 14 units long-acting insulin. No purple bag. No food after midnight.

#### Call 911: will not wake up or cannot swallow (use nose spray), fainting, chest pain, trouble breathing, black tar-like or bloody stool. Say: “He uses icodextrin. Use a lab sugar test.”

#### Call us: cloudy bag, belly pain, fever, sugar under 70, weight up 1 kg in a day or under 84 kg, no stool by Wed, Aug 19.

## Ivanova\_Treatment\_Plan\_2026-08-17.docx

[Open the file](output/Ivanova_Treatment_Plan_2026-08-17.docx) · Word document, 51 KB

**Treatment plan: Walter Ivanova, 62, ESKD on peritoneal dialysis**

Covers 08/17/2026 to the transplant selection conference, 11/12/2026. For the care conference Wednesday 08/19/2026, 7:30 a.m. Figures: see the workbook.

#### Recommendation

**Keep him on peritoneal dialysis (PD). On Thursday 08/27, Dr. Porter removes the infected catheter and places a new one on the right side in the same operation (his option B).** No in-center hemodialysis and no 08/20 surgery. Hemodialysis (HD) is the rescue, with fixed triggers (problem 3).

- **The Kt/V of 2.20 is not his.** The laboratory added February urine (960 mL). He now makes 190 mL. The same collection gives **1.62**, and what he received over the last 28 nights is **1.30**. He completed the order on 11 of 28 nights because on work nights he can only be connected from 20:30 to 04:30.

- **The membrane has not failed.** The 07/02 PET was done 3 days after vancomycin ended. Ultrafiltration (UF) per cycle is now 150 mL against 162 in April. He is overloaded because he lost 770 mL a day of urine while PD removal rose by only 205.

- **This is one infection living in the catheter.** The same S. epidermidis came back 21 and 23 days after treatment ended, with a clean exit site and a 24/24 technique score. The next relapse is due about 09/02 to 09/04. 08/27 is ahead of it; 09/17 is not.

- **In-center HD at 10:30 M/W/F** costs him the day shift and the household insurance, adds a central line, and fixes neither of the two things endangering him today. He wants to stay on PD and would accept HD for a short time "if there is a way back".

#### Must happen today, Monday 08/17

**A. Hidden low blood sugar.** His Medallo Plus strip (GDH-PQQ) reads the maltose from icodextrin as glucose. On 08/12 the meter said 160 and the laboratory said **58**. On 07/14 it was 213 against 112. Glargine has gone from 22 to 42 units on false readings, and he has been told to take **46 tonight**. The confusion on 08/09 (meter 148) was most likely a glucose near 50.

**B. Probable gastrointestinal bleeding.** Urgent care has supplied naproxen 500 mg since 04/18 (5 fills, the last on 08/13), on top of apixaban. It is not on our list. Since February: hemoglobin 11.0 to 8.1, ferritin 398 to 132, TSAT 28 to 12%. Very dark stools since about late July.

| **Order**                                                                                                                                                                                                                                                                                                                                                                                                                                                              | **Who**     | **By**     |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|------------|
| **Call him at work and call his wife.** Eat now, keep sugar at hand, no driving. No naproxen. No apixaban tonight. **Not 46 units, not 42.** Come to clinic at 16:00 together with the meter, pens and every pill bottle. If neither answers by 15:30, call the warehouse; by 17:00, request a welfare check.                                                                                                                                                          | Green       | On receipt |
| **Visit:** laboratory glucose, lying and standing BP, ECG, rectal exam with stool blood test. STAT CBC, reticulocytes, INR, BMP, Mg, ionized calcium, type and screen. Right-hand veins only.                                                                                                                                                                                                                                                                          | NP, Green   | 16:00      |
| **Send to the emergency department for admission and endoscopy within 24 h** if any one: black tarry or blood-positive stool, Hgb under 7.5, pulse 100 or more, systolic under 100 or a 20-point fall on standing, chest pain, fainting, glucose under 70 twice, or no results by 19:00. This plan goes with him: the meter rule, RX-08 and the transfusion limit apply in hospital, and 08/27 stands if he is home by 08/25. If none applies: endoscopy by Thu 08/20. | NP          | 19:00      |
| **Insulin tonight:** glargine **18 units**. Lispro 3 units after a meal, only if he eats half or more. No correction doses. Bedtime glucose under 100: treat, and call before taking glargine.                                                                                                                                                                                                                                                                         | NP orders   | 18:00      |
| **New meter:** TruVanta (DT-112), same-day pick-up at Coral Gate Pharmacy. Also nasal glucagon 3 mg x 2 and glucose tablets. The Medallo Plus is not used again.                                                                                                                                                                                                                                                                                                       | Green, wife | 18:00      |
| **Stop** naproxen, calcium acetate, calcitriol, ferrous sulfate, docusate. **Hold** apixaban. **Start** pantoprazole, potassium, PEG 3350, senna (doses on page 2). First IV iron at the visit.                                                                                                                                                                                                                                                                        | NP orders   | 18:00      |
| **Email Dr. Porter:** confirm 08/27, hold 09/17 in reserve. Unconfirmed dates lapse at noon on 08/19.                                                                                                                                                                                                                                                                                                                                                                  | NP          | 17:00      |
| **Call Mr. Evans:** his 46-unit order and weekly increases are withdrawn. I am the only insulin prescriber until 11/12. If he cannot be reached, this order still stands.                                                                                                                                                                                                                                                                                              | NP          | 17:00      |

#### Which goal gives way, for how long, and why

| **Protected**                   | **Gives way**                                               | **How long**              | **Why**                                                                                                                     |
|---------------------------------|-------------------------------------------------------------|---------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Stopping the bleed              | Stroke prevention (apixaban)                                | 08/17 to 09/10            | CHA2DS2-VASc 2: about 2% a year, or 0.15% over 24 days. A further bleed is far likelier, and surgery needs 72 h off anyway. |
| No low blood sugar              | Tight glucose control                                       | Through 09/30             | Fasting 110 to 180 is accepted. A low can kill him; six weeks of 180 will not.                                              |
| A sealed new catheter           | Dialysis dose                                               | 08/28 to 09/10            | Expected Kt/V 1.19, then 1.35. About what he has been getting (1.30), so no worse off.                                      |
| December transplant             | Work                                                        | 14 leave days, back 09/14 | Uses 14 of 15 paid days. In-center HD would take the job itself.                                                            |
| No new HLA antibodies (cPRA 8%) | Speed of Hgb recovery, and if it comes to it the 08/27 date | To transplant             | Delay can be recovered. An antibody against his daughter cannot. Transfuse under 7.0 or for instability, not to reach 8.0.  |
| Calcium, potassium, protein     | Phosphorus                                                  | To 11/02                  | Corrected calcium is 11.1 and intake is failing. Phosphorus 6.6 is the slower harm.                                         |

#### Medication list from tonight

| **Stop**      | Naproxen and all NSAIDs (permanently). Calcium acetate. Calcitriol. Ferrous sulfate. Docusate.                                                                                                                                                                                                                                                        |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hold**      | Apixaban. Restart Thu 09/10 at 2.5 mg twice daily if the problem 2 conditions are met.                                                                                                                                                                                                                                                                |
| **Change**    | Insulin glargine 18 units at bedtime (was 42). Insulin lispro 3 units after meals (was 5), no correction scale.                                                                                                                                                                                                                                       |
| **Start**     | Pantoprazole 40 mg twice daily before meals. Potassium chloride **powder** 20 mEq in 4 oz water twice daily. PEG 3350 17 g in 4 oz water twice daily. Senna 17.2 mg at bedtime. Iron sucrose 200 mg IV x 5. Acetaminophen 650 mg every 6 h for pain if needed, 3 g a day at most. Lidocaine 4% cream to the shoulder. Nasal glucagon 3 mg for rescue. |
| **Later**     | Sevelamer carbonate 1,600 mg with meals from Mon 08/31 (problem 6).                                                                                                                                                                                                                                                                                   |
| **No change** | Amlodipine 10 mg daily. Losartan 50 mg daily. Metoprolol succinate 50 mg daily (it can hide the fast pulse of a bleed or a low). Furosemide 80 mg twice daily. Atorvastatin 40 mg nightly. Gabapentin 100 mg at bedtime. Darbepoetin **150 mcg** every 2 weeks. Mupirocin to exit site daily.                                                         |

#### Problems in order of priority

##### 1. Hypoglycemia hidden by the wrong meter

[TABLE]

##### 2. Bleeding, iron deficiency, and anticoagulation

[TABLE]

##### 3. Relapsing peritonitis: catheter exchange on 08/27

[TABLE]

| **Requirement for 08/27**                                  | **Today**                        | **How it is met**                           | **Checked**        |
|------------------------------------------------------------|----------------------------------|---------------------------------------------|--------------------|
| Apixaban off 72 h                                          | On it                            | Held from tonight (limit is 07:00 on 08/24) | 08/24              |
| Hgb 8.0 or more, within 72 h                               | 8.1 on 08/12                     | Naproxen and apixaban off, IV iron          | 08/24, 15:30       |
| Potassium 3.5 or more, within 72 h                         | 3.1 on 08/12                     | Potassium, diet opened up                   | 08/24; again 08/26 |
| BP under 160/100                                           | 162/94                           | RX-08, salt, no naproxen                    | Home log daily     |
| Two effluent WBC under 100, 48 h apart, in the last 7 days | 16 on 08/14 (too early to count) | Count and culture, 4 h dwell or longer      | 08/21 and 08/24    |
| Colon empty                                                | Stool throughout                 | Problem 5; abdominal film                   | 08/26, 15:30       |

[TABLE]

##### 4. Under-dialysis, fluid overload and blood pressure

| **Order** | **Dates**         | **Night (cycler)**                                                                  | **Day**                                                                                    | **Kt/V expected**         | **UF mL/day (floor)** |
|-----------|-------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|---------------------------|-----------------------|
| RX-08     | 08/17 to 08/26    | 4 x 2.0 L over 8 h, 20:30 to 04:30. 2.5% in both 6 L bags                           | Icodextrin 2.0 L, drained about 15:00, then 2.0 L of 2.5% by hand until 20:30 (from 08/18) | 1.71 (tonight 1.40)       | 1,320 (1,000)         |
| RX-09a    | 08/28 to 09/03    | 9 x 1.2 L over 12 h, lying flat, 2.5%                                               | Dry                                                                                        | 1.19                      | 1,130 (810)           |
| RX-09b    | 09/04 to 09/10    | 7 x 1.6 L over 12 h, lying flat, 2.5%                                               | Dry                                                                                        | 1.35                      | 1,180 (840)           |
| RX-10     | From 09/11        | 4 x 2.5 L over 8 h, 20:30 to 04:30. 2.5% both bags; one bag 1.5% once at dry weight | As RX-08                                                                                   | 1.90 (1.80 without urine) | 1,530 (1,150)         |
| Rescue HD | Only if triggered | In-center, 4 h, M/W/F, blood flow 350                                               | Abdomen dry                                                                                | 1.28 per session          | By weight             |

[TABLE]

##### 5. Low potassium and constipation

[TABLE]

##### 6. High calcium, phosphorus and nutrition

[TABLE]

##### 7. Ready for South Bay on 11/12, and still at work

| **South Bay needs by 11/10**                                | **What we send**                                                               | **Who, when** |
|-------------------------------------------------------------|--------------------------------------------------------------------------------|---------------|
| 60 full days off peritonitis antibiotics; source dealt with | 08/12 last dose, complete 10/11. Operative note, cuff culture, effluent counts | Green, 10/12  |
| Hgb and iron within 30 days; fall explained                 | Draw 11/02, endoscopy report, naproxen history                                 | NP, 11/04     |
| BP and volume on a stable prescription                      | RX-10 unchanged since 09/11, 10/01 adequacy, 28-day log                        | Green, 11/04  |
| Glucose control without lows                                | TruVanta log 10/05 to 11/03. Not the A1c                                       | NP, 11/04     |
| Complete medication list                                    | Bottles and pharmacy claims checked at visits 08/18, 09/14, 10/13, 11/02       | Green, 11/02  |

[TABLE]

#### Calendar

| **Date**     | **What happens**                                                                                      | **Who**             |
|--------------|-------------------------------------------------------------------------------------------------------|---------------------|
| Mon 08/17    | Page 1 orders. RX-08 starts. Iron 1                                                                   | NP, Green           |
| Tue 08/18    | Home visit 10:00. Endoscopy slot confirmed by noon. Pharmacy, urgent care, alert cards, CGM-3         | Green, NP           |
| Wed 08/19    | Conference 07:30. Dr. Porter confirmed before 12:00. South Bay called. Diet call. Final 08/14 culture | NP, Barnes, Green   |
| Thu 08/20    | Upper endoscopy. CBC, potassium                                                                       | NP                  |
| Fri 08/21    | 15:30 visit: effluent 1, iron 2. Leave forms and safety report done                                   | Green, Ferguson, NP |
| Mon 08/24    | 15:30 visit: effluent 2, CBC, potassium, iron 3. Go or no-go review; real UF into the workbook        | Green, NP           |
| Tue 08/25    | Losartan decision. Any waiver request sent to Dr. Porter                                              | NP                  |
| Wed 08/26    | Bowel prep 10:00. 15:30 visit: film, potassium, iron 4, darbepoetin, after-surgery home sheet given   | Green, NP           |
| Thu 08/27    | **Catheter exchange, arrive 07:00**                                                                   | Dr. Porter          |
| Fri 08/28    | 15:00 flush, weight, potassium. RX-09a starts                                                         | Green               |
| Mon 08/31    | CBC, chemistry, iron 5. Sevelamer starts                                                              | Green, NP           |
| 09/03, 09/04 | Effluent count. RX-09b starts 09/04                                                                   | Green               |
| Tue 09/08    | CBC, potassium                                                                                        | Green               |
| 09/10, 09/11 | Apixaban decision and effluent count. RX-10 starts 09/11                                              | NP, Green           |
| Mon 09/14    | Back at work. Monthly visit: CBC, iron studies, chemistry                                             | NP, Green           |
| Thu 09/17    | Effluent count. CGM-3 refiled (reserve surgery date)                                                  | Green               |
| Thu 10/01    | PET, dialysate and urine collection, CBC, chemistry, PTH                                              | Green               |
| 10/11, 10/13 | 60 antibiotic-free days complete 10/11. Monthly visit 10/13                                           | Green, NP           |
| 11/02, 11/05 | Final laboratory draw 11/02. Packet delivered 11/05                                                   | Green, NP           |
| Thu 11/12    | Transplant selection conference                                                                       | South Bay           |

#### Assumptions and signatures

**Assumed:** he took apixaban this morning; the unit can give IV iron and hold stool-blood cards; STAT results return by 19:00; endoscopy is through the hospital we normally use; 2.5% bags are in stock for tonight. If bags are short, hang what he has and deliver 08/18. **If the plan is not signed on 08/19,** today's orders stand because they are safety orders, RX-08 continues, and 08/27 stays booked while Dr. Davis and Dr. Mason settle modality that morning.

**Sources:** ISPD peritonitis 2022, membrane 2021, prescribing 2020, access 2019; Extraneal (icodextrin) labeling and FDA notice 2009; ACG upper GI bleeding 2021; ACC/AHA atrial fibrillation 2023; KDIGO CKD-MBD 2017 and anemia; KDOQI nutrition 2020.

| Prepared by: Nurse Practitioner, Home Therapies         | Name and signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date: \_\_\_\_\_\_\_\_ |
|---------------------------------------------------------|--------------------------------------------------------------|------------------------|
| Omar Davis, MD, primary nephrologist                    | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_          | Date: \_\_\_\_\_\_\_\_ |
| Silvia Mason, MD (covers orders while Dr. Davis is out) | Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_          | Date: \_\_\_\_\_\_\_\_ |
