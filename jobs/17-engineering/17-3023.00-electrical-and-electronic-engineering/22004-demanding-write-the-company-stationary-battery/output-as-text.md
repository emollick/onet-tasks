# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CLM-EMS-214\_Battery\_Workbook.xlsx

[Open the file](output/CLM-EMS-214_Battery_Workbook.xlsx) · Excel workbook, 73 KB

**Sheet: Start here**

| CLM-EMS-214 Stationary Batteries: companion workbook |   |
|---|---|
| Issued with Rev 0A of the standard, for review. Positions as of 1 March 2026. Limits, results and dates are live formulas from the data sheets. |   |
| Main results |   |
| Level 1 now | Stonewall cannot carry its 8 h load. Mansfield has lost 31% of its conductance and has two domed blocks. Both need action today, not when the standard is issued. |
| Overdue tests | 6 batteries are past due on 1 March 2026 under the new intervals. |
| Capital | 26-C-117 moves from Keatchie B2 to Stonewall: 60 x TLC-21. |
| Still short | \$12,300 for new Mansfield blocks. |
| Hours | North 302 of 310. South 303 of 310. |
| No 2026 test week | Benson. Healthy, and inside grace to March 21, 2027. |
| Sheets |   |
| Status 1 March | Each battery: level, capacity against need, what we do |
| String limits | Limits for each string and how they are made |
| Next test due | Interval rule, due date, days overdue, 2027 look-ahead |
| Test weeks | The eight weeks, reasons, what moves if a week is lost, other plans looked at |
| Field hours | Month by month for each area |
| Money | Three budget lines, the shortfall, written basis for the capital change |
| Actions 2026 | Dated list, with the deviations that are needed |
| Requests answered | Darnell, Marisol, Christina and the insurer |
| Clause check | IEEE citations for Douglas to verify |
| Duty calc, Capacity tests, Ohmic, Room temps, Ratings | Workings and source data |
| Assumptions |   |
| Coldest cell | Lowest 2025 room reading, but never warmer than 70 F. |
| Load | 2025 clamp survey. It matches the load list for all 14 batteries. |
| Grace | Company decision: 6 months on five-year tests, 3 months on one- and two-year tests. |
| Hours already used | North's February round (31.5 h) is counted as spent. South is counted as none. Please correct if you know better. |
| Hours marked estimate | Not on the Operations sheet. Our own figures for replacement, equalize and trailer moves. |
| Colours |   |
| Blue text | Entered from a source file |
| Black text | Calculated, or a judgement |

**Sheet: Status 1 March**

| Where each battery stands on 1 March 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Levels are from ADM-010. Readings are from the November 2025 round (August to November for the load survey). Capacity and need are linked to the calculation sheets. |   |   |   |   |   |   |   |   |   |   |
| Battery | Site | Level | Capacity at last valid test, 77 F | Capacity its load needs | Margin, points | Ohmic change since new | Test due | Days over | What we found | What we do |
| SHV-B1 | Shreveport Gas Control | OK | 1.0367 | 0.6288 | 40.7855 | -0.01 | 2027-04-08 | 0 | Healthy. Area plan had next test in 2030. | Normal rounds. Test April 2027. Check that charger temperature compensation is working. |
| KEA-B1 | Keatchie CS, Bus A | OK | 1.0101 | 0.3928 | 61.7335 | 0.0171 | 2026-05-18 | 0 | Healthy. Cells flagged in November are the instrument change, not the battery. | Test Week 6. |
| KEA-B2 | Keatchie CS, Bus B | Level 2 | 0.9889 | 0.4032 | 58.5723 | 0.0271 | 2027-05-10 | 0 | 59 cells healthy. Cell 37: 2.122 V (limit 2.13), gravity 1.199 at 77 F, resistance up 35%, getting worse each quarter. | Do not replace the string. Replace cell 37 (\$1,450) in the week of May 11 on the bus tie. Read it monthly until then. Deviation needed because that is past 30 days. |
| STN-B1 | Stonewall Treating Plant | Level 1 | 0.8607 | 0.9055 | -4.4744 | 0.1492 | 2026-10-14 | 0 | Cannot carry its design load for 8 h. Load has grown from 27 A to 38 A; capacity is 86.1%, not 91.7%. At 70 F it lasts about 7 1/2 h and may then not trip the 13.8 kV breaker. Single string, no tie. | Now: work-light inverter off (5.5 A). Need drops to 79.1%. Keep room at or below 80 F. Order 60 x TLC-21, last order date April 20. Install Sep 21, test Sep 28. |
| FRI-B1 | Frierson CS | Level 2 | 1.0041 | 0.6839 | 32.0122 | 0.0133 | 2023-02-06 | 1119 | No valid capacity test since February 2018. Cell readings are healthy. | Test Week 2, full run to 105 V. Deviation until then. |
| KIN-B1 | Kingston Dehy | OK | 1.0071 | 0.6112 | 39.595 | 0.0164 | 2029-04-23 | 0 | Healthy. | Normal rounds. Not staffed daily, so technician visits monthly. Test April 2029. |
| GLO-B1 | Gloster CS | Level 2 | 0.9494 | 0.7152 | 23.4234 | 0.085 | 2024-10-17 | 500 | Room averages 92 F. Battery is at 92% of its heat-adjusted life. Capacity 94.9% corrected, plate growth seen in 2023, load up 2 A. Test overdue. | Test Week 1. Repair A/C compressor 2 now (\$3,150). |
| GRC-B1 | Grand Cane CS | Level 3 | 0.93 | 0.6811 | 24.8854 | not used | 2027-04-19 | 0 | Electrolyte density 1.172 at 68 F, down from 1.188 in November 2022. Change-out point is 1.160. In nickel-cadmium, density does not show charge. It falls with age, carbonate, and added water. Capacity loss is normal, 0.8 point a year. | Do not equalize, do not replace. Sample for carbonate (limit 75 g/l) and for acid contamination from the shared hydrometer. At the present rate it reaches 1.160 around early 2028. Budget an electrolyte change for 2027. |
| LOG-B1 | Logansport CS | Level 2 | 0.8778 | 0.7684 | 10.9346 | -0.1002 | 2025-03-12 | 354 | Float is 2.18 V per cell. Lead-selenium needs at least 2.20. All 60 gravities are under 1.230. Capacity fell 13.9 points to 87.8%. Yearly test is overdue. | Raise float to 135.0 V in March. Equalize off line Oct 5 to 8, rest 72 h, test Week 8 (Oct 12). Testing before that would measure the undercharge, not the battery. |
| BEN-B1 | Benson CS | OK | 1.04 | 0.7128 | 32.722 | not used | 2026-09-21 | 0 | Healthy. Tested 104% in 2021. Density steady at 1.19. Room heat is hard on people and chargers, much less on these cells. | No early test, no replacement. Test by March 21, 2027. |
| HOL-B1 | Holly CS | OK | 1.0195 | 0.6528 | 36.6707 | -0.1069 | 2026-06-11 | 0 | Healthy at 17 years: 101.9% corrected, no fall since 2019. | Test Week 5, then every two years. |
| COU-B1 | Coushatta CS | Level 2 | none | 0.6417 | unknown | -0.006 | 2024-06-07 | 632 | Never tested since installed in June 2022. First test was due June 2024. Readings look like new cells. | Test Week 3. That result becomes its baseline. Deviation until then. |
| LNG-B1 | Longstreet Meter &amp; Comm | Level 2 | 0.982 | 0.6758 | 30.6203 | -0.0118 | 2025-06-20 | 254 | Last test June 2023. Two-year test is overdue. Readings healthy. | Test Week 4. Deviation until then. Check charger temperature compensation. |
| MAN-B1 | Mansfield Treating Plant | Level 1 | 0.9172 | 0.6624 | 25.4791 | -0.3135 | 2025-06-18 | 256 | Conductance down 31%, speeding up. Two blocks domed. Float too high for a cabinet at 88 F. At 94% of heat-adjusted life. We cannot show it will carry its 2 h duty, and domed blocks can go into thermal runaway. | Now: float down to 134.4 V, check blocks daily, TB-1 alongside when it is not testing. Replace all 10 blocks in Week 6 (\$14,600, not yet funded). |
| Margin is against the load found in the 2025 survey, before any load is shed. "OK" means no open limit and no overdue test. |   |   |   |   |   |   |   |   |   |   |

**Sheet: String limits**

| Limits for each string, as printed in Appendix A of the standard |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas show how each number is made. Float limits = maker volts per cell x cells. Ohmic limits = baseline for today's instrument +/- 20% and 30%. "Float now" is the January 2026 setting. All voltages at the battery terminals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Type | Cells | Float now, V | Float set to, V | Set, V per cell | Level 3 outside, low V | Level 3 outside, high V | Level 2 outside, low V (maker) | Level 2 outside, high V (maker) | Level 1 at or below, V | Charger amps limit, A | Room low, F | Room high L3, F | Room high L2, F | Cell V, L2 at or below |
| SHV-B1 | VRLA | 24 | 54.6 | 54.6 | 2.275 | by temp | by temp | 53.5 | 56 | 50.4 | 18 | 69 | 85 | 90 | 13.30 blk |
| KEA-B1 | VLA | 60 | 133.2 | 133.2 | 2.22 | 132.6 | 133.8 | 130.2 | 135.6 | 126 | 15.5 | 70 | 85 | 90 | 2.13 |
| KEA-B2 | VLA | 60 | 133.2 | 133.2 | 2.22 | 132.6 | 133.8 | 130.2 | 135.6 | 126 | 16 | 70 | 85 | 90 | 2.13 |
| STN-B1 | VLA | 60 | 133.2 | 133.2 | 2.22 | 132.6 | 133.8 | 130.2 | 135.6 | 126 | 33 | 70 | 85 | 90 | 2.13 |
| FRI-B1 | VLA | 60 | 132.6 | 132.6 | 2.21 | 132 | 133.2 | 130.2 | 135.6 | 126 | 15.5 | 68 | 85 | 90 | 2.13 |
| KIN-B1 | VLA | 60 | 133.2 | 133.2 | 2.22 | 132.6 | 133.8 | 130.2 | 135.6 | 126 | 14.5 | 70 | 85 | 90 | 2.13 |
| GLO-B1 | VLA | 60 | 133.2 | 133.2 | 2.22 | 132.6 | 133.8 | 130.2 | 135.6 | 126 | 16 | 70 | 85 | 90 | 2.13 |
| GRC-B1 | NiCd | 92 | 130.6 | 130.6 | 1.4196 | 130 | 131.2 | 128.8 | 133.4 | 124.2 | 13.5 | 66 | 105 | 115 | 1.35 |
| LOG-B1 | VLA | 60 | 130.8 | 135 | 2.25 | 134.4 | 135.6 | 132 | 136.2 | 126 | 24 | 60 | 85 | 90 | 2.15 |
| BEN-B1 | NiCd | 92 | 130.6 | 130.6 | 1.4196 | 130 | 131.2 | 128.8 | 133.4 | 124.2 | 13.5 | 70 | 105 | 115 | 1.35 |
| HOL-B1 | VLA | 60 | 130.8 | 130.8 | 2.18 | 130.2 | 131.4 | 130.2 | 135.6 | 126 | 15.5 | 70 | 85 | 90 | 2.13 |
| COU-B1 | VLA | 60 | 130.8 | 130.8 | 2.18 | 130.2 | 131.4 | 130.2 | 135.6 | 126 | 15 | 68 | 85 | 90 | 2.13 |
| LNG-B1 | VRLA | 24 | 54.5 | 54.5 | 2.2708 | by temp | by temp | 53.5 | 56 | 50.4 | 9.5 | 68 | 85 | 90 | 13.30 blk |
| MAN-B1 | VRLA | 60 | 137.4 | 134.4 | 2.24 | 133.8 | 135 | 132.6 | 135.6 | 126 | 24 | 70 | 85 | 90 | 13.14 blk |
| Why each float setting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KEA, STN, KIN, GLO |   | Stay at 133.2 V (2.22 V per cell). Inside the maker range, cells are even. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FRI |   | Stays at 132.6 V. It is inside the range, gravities and voltages are normal. No reason to touch it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HOL, COU |   | Stay at 130.8 V (2.18). Inside the lead-calcium range of 2.17 to 2.26, every cell above 2.15 V, full gravity. The low float does save water here. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOG |   | Raise from 130.8 to 135.0 V (2.25). Lead-selenium needs 2.20 to 2.27; it has had 2.18. Gravity has slipped from 1.236 to 1.223 as a result. 135.0 V is under the 140 V limit of the connected equipment. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GRC, BEN |   | Stay at 130.6 V (1.42). Middle of the maker range of 1.40 to 1.45. 133.2 V would be at the top of it and use more water. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MAN |   | Lower from 137.4 to 134.4 V (2.24). 2.25 to 2.30 is for 77 F. The maker takes off 2.8 mV per cell per F. At 88 F the range is 133.2 to 136.2 V, at 97 F it is 131.6 to 134.6 V. 134.4 V fits from about 80 to 98 F. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SHV, LNG |   | Charger is listed as temperature compensated, so the limit is a table by temperature (standard, table A4). Recorded float has not moved between 69 and 77 F at either site. Check the sensor at the next visit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOG equalize |   | Maker equalize is 141.6 to 145.2 V. Relays, ESD panels and lamps are rated 140 V (some 145 or 150). Equalize only with those loads off the battery. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Next test due**

| When each battery is due for a capacity test |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Intervals: vented lead-acid 5 years; valve-regulated 2 years; nickel-cadmium 5 years; first test within 2 years of service. Yearly once degraded (fell more than 10 points, or below 90%) or past 85% of heat-adjusted life. Two-yearly past 85% of life if still at 100% with no degradation. … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As of | 2026-03-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Type | In service | Last valid test | Corrected capacity | Change, points | Age % of life | Degraded? | Interval, yr | Due | Grace, months | Latest with grace | Days overdue on 1 Mar 2026 | Next step |
| SHV-B1 | VRLA | 2024-05-14 | 2025-04-08 | 1.0367 | one test | 0.1796 | No | 2 | 2027-04-08 | 3 | 2027-07-08 | 0 | April 2027. Not 2030: valve-regulated cells get two years, not five. |
| KEA-B1 | VLA | 2014-06-10 | 2021-05-18 | 1.0101 | -2.2447 | 0.5862 | No | 5 | 2026-05-18 | 6 | 2026-11-18 | 0 | Week 6 (Sep 14), inside grace. B2 must have its new cell first, because B2 carries both buses that week. |
| KEA-B2 | VLA | 2014-06-10 | 2022-05-10 | 0.9889 | -3.8047 | 0.5862 | No | 5 | 2027-05-10 | 6 | 2027-11-10 | 0 | May 2027. |
| STN-B1 | VLA | 2015-02-24 | 2025-10-14 | 0.8607 | -13.5449 | 0.7104 | Yes | 1 | 2026-10-14 | 3 | 2027-01-14 | 0 | Week 7 (Sep 28): acceptance test of the new battery. If it has not arrived, test the old one that week. |
| FRI-B1 | VLA | 2016-04-19 | 2018-02-06 | 1.0041 | one test | 0.5771 | No | 5 | 2023-02-06 | 6 | 2023-08-06 | 1119 | Week 2 (Mar 30). The 2024 job was not a capacity test. |
| KIN-B1 | VLA | 2019-03-12 | 2024-04-23 | 1.0071 | -2.3812 | 0.352 | No | 5 | 2029-04-23 | 6 | 2029-10-23 | 0 | April 2029. |
| GLO-B1 | VLA | 2017-03-21 | 2023-10-17 | 0.9494 | -7.6241 | 0.9213 | No | 1 | 2024-10-17 | 3 | 2025-01-17 | 500 | Week 1 (Mar 16). Only Weeks 1 and 2 are open to it, and nothing again until March 2027. Yearly rule has applied since it passed 85% of its life in mid-2025. |
| GRC-B1 | NiCd | 2008-09-16 | 2022-04-19 | 0.93 | -4 | 0.7523 | No | 5 | 2027-04-19 | 6 | 2027-10-19 | 0 | April 2027. |
| LOG-B1 | VLA | 2016-11-15 | 2024-03-12 | 0.8778 | -13.8889 | 0.5388 | Yes | 1 | 2025-03-12 | 3 | 2025-06-12 | 354 | Week 8 (Oct 12), after an equalize. Cannot be done in Week 3: the trailer battery is too small for its load. |
| BEN-B1 | NiCd | 2019-08-20 | 2021-09-21 | 1.04 | one test | 0.3066 | No | 5 | 2026-09-21 | 6 | 2027-03-21 | 0 | No 2026 week. Needs a week by Mar 21, 2027, inside grace. |
| HOL-B1 | VLA | 2008-07-22 | 2024-06-11 | 1.0195 | -0.1851 | 0.8804 | No | 2 | 2026-06-11 | 3 | 2026-09-11 | 0 | Week 5 (May 11), a month early. Two-yearly, not yearly: at full capacity with no degradation. |
| COU-B1 | VLA | 2022-06-07 | never | none | - | 0.1978 | unknown | 2 | 2024-06-07 | 3 | 2024-09-07 | 632 | Week 3 (Apr 13). First test was due June 2024. |
| LNG-B1 | VRLA | 2021-06-15 | 2023-06-20 | 0.982 | one test | 0.4709 | No | 2 | 2025-06-20 | 3 | 2025-09-20 | 254 | Week 4 (Apr 27). Two years, not five. |
| MAN-B1 | VRLA | 2020-08-18 | 2024-06-18 | 0.9172 | -7.2227 | 0.9406 | No | 1 | 2025-06-18 | 3 | 2025-09-18 | 256 | Replace in Week 6 (Sep 14) instead of testing. New set is then due Sep 2028. |
| 6 batteries are past due on 1 March 2026 under the new intervals. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027 look-ahead: test weeks to ask Operations and Sabine for now |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery |   | By | Why |   |   |   |   |   |   |   |   |   |   |
| GLO-B1 |   | 2027-03-16 | Yearly, by heat-adjusted age |   |   |   |   |   |   |   |   |   |   |
| BEN-B1 |   | 2027-03-21 | 2026 test inside grace. March is the first month isolation is allowed |   |   |   |   |   |   |   |   |   |   |
| SHV-B1 |   | 2027-04-08 | Two-yearly |   |   |   |   |   |   |   |   |   |   |
| GRC-B1 |   | 2027-04-19 | Five-yearly |   |   |   |   |   |   |   |   |   |   |
| KEA-B2 |   | 2027-05-10 | Five-yearly |   |   |   |   |   |   |   |   |   |   |
| LOG-B1 |   | 2027-10-12 | Yearly until it shows two results without degradation |   |   |   |   |   |   |   |   |   |   |
| TB-1 |   | 2026-11-18 | Trailer battery, yearly (87.5%). No 2026 week; do it in March 2027 under a deviation, before the trailer is next used |   |   |   |   |   |   |   |   |   |   |

**Sheet: Test weeks**

| 2026 test weeks: who gets which, and why |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Eight weeks, one battery a week. Ten batteries want one: the eight below plus Mansfield and Benson. Dark blue = contractor test. Orange = area work, no contractor. DOWN, RUN, TIE, TEMP and dash are from the Operations sheet of 2026-02-04. |   |   |   |   |   |   |   |   |   |
| Battery | Wk 1<br>Mar 16 | Wk 2<br>Mar 30 | Wk 3<br>Apr 13 | Wk 4<br>Apr 27 | Wk 5<br>May 11 | Wk 6<br>Sep 14 | Wk 7<br>Sep 28 | Wk 8<br>Oct 12 | Reason |
| SHV-B1 | - | TEMP | - | - | TEMP | - | - | - | Not due until April 2027. |
| KEA-B1 | - | - | - | - | TIE | TEST (TIE) | - | - | Due May 18. September is inside six months of grace. B2 carries both buses, so cell 37 goes first, in Week 5. |
| KEA-B2 | - | - | - | - | CELL 37 (TIE) | TIE | - | - | Area crew changes cell 37 in Week 5 on the tie. No contractor week used. |
| STN-B1 | DOWN | - | - | - | - | - | TEST (DOWN) | - | Plant is down Sep 21 to Oct 2. New battery goes in the first week, contractor tests it the second. |
| FRI-B1 | - | TEST (RUN) | - | RUN | - | - | - | - | Eight years since a real test. Week 2 leaves Week 4 as a spare. |
| KIN-B1 | - | - | RUN | - | - | RUN | - | - | Not due until April 2029. |
| GLO-B1 | TEST (RUN) | RUN | - | - | - | - | - | - | Only Weeks 1 and 2 are open, then nothing until 2027. Overdue and ageing at twice the normal rate. |
| GRC-B1 | - | - | - | RUN | - | - | - | - | Not due until April 2027. |
| LOG-B1 | - | - | RUN | - | - | - | - | TEST (DOWN) | Station down Oct 5 to 16. That allows the equalize (loads off, above 140 V) and 72 h rest before the test. In Week 3 the trailer would have to carry 23 A and it cannot. |
| BEN-B1 | - | - | RUN | - | - | RUN | - | - | Waits. Healthy, and the only one whose grace (to Mar 21, 2027) reaches into the next test season. |
| HOL-B1 | - | - | RUN | - | TEST (RUN) | - | - | - | Due June. Week 5 is the latest week open to it before then. |
| COU-B1 | - | - | TEST (RUN) | - | - | RUN | - | - | Never tested. Week 3 leaves Week 6 as a spare. |
| LNG-B1 | - | - | - | TEST (TEMP) | TEMP | - | - | - | Overdue. Week 4 leaves Week 5 as a spare. Contractor brings a 48 V set. |
| MAN-B1 | RUN | - | RUN | - | - | REPLACE (RUN) | - | - | REPLACED, not tested, in Week 6. Trailer is free that week because Keatchie uses the bus tie. |
| TB-1 trailer | Gloster | Frierson | Coushatta | Mansfield standby | Holly | Mansfield | - | - | Trailer stands by at Mansfield until Mar 13 and from May 18 to Sep 13, then carries Mansfield during the change-out. |
| If a week is lost |   |   |   |   |   |   |   |   |   |
| Lost |   | What moves |   |   |   |   |   |   |   |
| Wk 1 (Gloster) |   | Gloster to Wk 2, Frierson to Wk 4, Longstreet to Wk 5. Holly waits. |   |   |   |   |   |   |   |
| Wk 2 (Frierson) |   | Frierson to Wk 4, Longstreet to Wk 5. Holly waits. |   |   |   |   |   |   |   |
| Wk 3 (Coushatta) |   | Coushatta to Wk 6, Keatchie B1 to Wk 5 (change cell 37 first, same week). Holly waits. |   |   |   |   |   |   |   |
| Wk 4 (Longstreet) |   | Longstreet to Wk 5. Holly waits. |   |   |   |   |   |   |   |
| Wk 5 (Holly) |   | Holly waits. |   |   |   |   |   |   |   |
| Wk 6 (Keatchie B1) |   | Deviation for Keatchie B1 to spring 2027. Mansfield change-out still needs the isolation. |   |   |   |   |   |   |   |
| Wk 7 (Stonewall) |   | No other isolation for Stonewall in 2026. Inverter stays off and the old battery stays in. Report to the insurer. |   |   |   |   |   |   |   |
| Wk 8 (Logansport) |   | Deviation to spring 2027. Keep float at 135.0 V and read all gravities each quarter. |   |   |   |   |   |   |   |
| Why Holly is the one that waits |   |   |   |   |   |   |   |   |   |
| Battery |   | Reason |   |   |   |   |   |   |   |
| Holly |   | Best corrected capacity of the overdue or nearly due batteries (101.9%), no fall in five years, a cool room (74 F), needs only 65% of rating. Grace runs to Sep 11. Past that it needs a deviation to spring 2027. |   |   |   |   |   |   |   |
| Other ways to share the weeks that were looked at |   |   |   |   |   |   |   |   |   |
| Plan | What it does |   |   |   |   | Verdict |   |   |   |
| A (chosen) | Replace Mansfield without a test. Benson waits, inside grace. |   |   |   |   | Leaves one battery out, and that one is healthy and in grace. |   |   |   |
| B | Test Mansfield in Wk 6, Keatchie B1 in Wk 5, Holly waits. |   |   |   |   | Spends \$7,300 to confirm what conductance and domed blocks already show. This is the fallback if the replacement money is refused by April 24. |   |   |   |
| C | Replace Mansfield in Wk 3 and move Coushatta to Wk 6, Keatchie B1 to Wk 5, Holly waits. |   |   |   |   | Better for Mansfield, but the order would have to be placed by March 2 with money we do not have, and there is no slack in a six-week delivery. |   |   |   |
| D | Logansport in Wk 3 (South request). |   |   |   |   | Not possible. Trailer has 175 Ah, Logansport needs 249 Ah at 50 F, and it has not had its equalize. |   |   |   |
| E | Skip Gloster (North request). |   |   |   |   | Next chance would be March 2027, 41 months after its last test, at twice the normal ageing rate. |   |   |   |

**Sheet: Field hours**

| 2026 technician hours, March to December |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Visit hours from the Operations sheet: 2.5 monthly-type, 4.5 quarterly-type, 9 annual-type, 20 per contractor test week. Operators do the monthly round at the 11 strings on sites staffed daily. Technicians do it at Kingston, Coushatta and Longstreet. Blue = entered. |   |   |   |   |   |   |   |   |   |   |   |   |
| North |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery or job | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Total | Note |
| SHV-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| KEA-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| KEA-B2 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| STN-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| FRI-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| KIN-B1 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 9 | 2.5 | 35.5 | Not staffed daily: monthly technician visits |
| GLO-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| STN: shed, then check | 4 | 2.5 |   | 2.5 | 2.5 |   |   |   |   |   | 11.5 | Inverter off and clamp check in March, then a monthly look, pilot cell and load check |
| KEA-B2 cell 37 | 2.5 | 2.5 | 10 |   |   |   |   |   |   |   | 15 | Monthly reading, then change the cell (two people, bus tie) |
| STN replacement |   |   |   |   |   |   | 20 |   |   |   | 20 | With installer, Sep 21 to 25. Estimate |
| Contractor test weeks | 20 | 20 |   |   |   |   | 40 |   |   |   | 80 |   |
| January-February |   |   |   |   |   |   |   |   |   |   | 31.5 | North February round, 7 strings at 4.5 h, taken as already spent (assumed) |
| Total | 29 | 27.5 | 41.5 | 5 | 5 | 31.5 | 62.5 | 2.5 | 63 | 2.5 | 301.5 |   |
| Available |   |   |   |   |   |   |   |   |   |   | 310 |   |
| Left |   |   |   |   |   |   |   |   |   |   | 8.5 |   |
| South |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery or job | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Total | Note |
| GRC-B1 |   |   | 4.5 |   |   | 2.5 |   |   | 9 |   | 16 | Nickel-cadmium: May all cells, August look, November annual |
| LOG-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| BEN-B1 |   |   | 4.5 |   |   | 2.5 |   |   | 9 |   | 16 | Nickel-cadmium: May all cells, August look, November annual |
| HOL-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| COU-B1 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 9 | 2.5 | 35.5 | Not staffed daily: monthly technician visits |
| LNG-B1 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 4.5 | 2.5 | 2.5 | 9 | 2.5 | 35.5 | Not staffed daily: monthly technician visits |
| MAN-B1 |   |   | 4.5 |   |   | 4.5 |   |   | 9 |   | 18 |   |
| MAN: float and watch | 2.5 | 2.5 |   | 2.5 | 2.5 |   |   |   |   |   | 10 | Lower float in March, then conductance of 10 blocks monthly until replaced |
| TB-1 to and from MAN | 4 |   | 4 |   |   |   |   |   |   |   | 8 | Estimate |
| MAN replacement |   |   |   |   |   |   | 20 |   |   |   | 20 | With installer, Week 6. Falls away if money is refused |
| LOG: float and watch | 2.5 | 2.5 |   | 2.5 | 2.5 |   |   |   |   |   | 10 | Raise float in March, then pilot cells monthly |
| LOG equalize |   |   |   |   |   |   |   | 16 |   |   | 16 | Oct 5 to 8, loads off. Estimate |
| GRC sample |   |   | 2 |   |   |   |   |   |   |   | 2 | Electrolyte sample, added to the May visit |
| Contractor test weeks |   | 40 | 20 |   |   |   |   | 20 |   |   | 80 |   |
| January-February |   |   |   |   |   |   |   |   |   |   | 0 | South did no rounds in January or February (assumed) |
| Total | 14 | 50 | 57.5 | 10 | 10 | 27.5 | 25 | 41 | 63 | 5 | 303 |   |
| Available |   |   |   |   |   |   |   |   |   |   | 310 |   |
| Left |   |   |   |   |   |   |   |   |   |   | 7 |   |
| Why operators take the monthly round |   |   |   |   |   |   |   |   |   |   |   |   |
| One full standard year | North | South |   |   |   |   |   |   |   |   |   |   |
| Technicians do all | 297.5 | 297.5 |   |   |   |   |   |   |   |   |   |   |
| With operator rounds | 177.5 | 189.5 |   |   |   |   |   |   |   |   |   |   |
| Four test weeks | 80 | 80 |   |   |   |   |   |   |   |   |   |   |
| Total, technicians do all | 377.5 | 377.5 |   |   |   |   |   |   |   |   |   |   |
| Total, with operators | 257.5 | 269.5 |   |   |   |   |   |   |   |   |   |   |
| Available | 310 | 310 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Money**

| 2026 battery money |   |   |   |   |
|---|---|---|---|---|
| Approved figures and quotes are from the Operations money sheet. Blue = entered. |   |   |   |   |
| Line and use | Approved, \$ | Use, \$ | Left, \$ | Basis |
| Expense 6310-22: eight contractor test weeks | 58400 | 58400 | 0 | Committed under PO 4500081326. All eight are used. |
| Capital 26-C-117: 60 x TLC-21 for Stonewall, installed | 92000 | 89700 | 2300 | Approved for a Keatchie B2 replacement. Purpose changed to Stonewall before any PO; written basis below. Keatchie B2 does not need it. |
| Expense 6310-30: total | 5000 | 4600 | 400 | Small repairs and consumables |
| Keatchie B2 cell 37, one charged TLC-17 cell |   | 1450 |   | Fitted by area crew. Order by April 20 for May 11 (3 weeks). |
| Gloster A/C compressor 2, parts |   | 3150 |   | WO 25-4390. A new Gloster battery is \$51,300. Two years of cooling is worth more than the repair. |
| Approved total | 155400 | 152700 | 2700 |   |
| Not covered |   |   |   |   |
| Need | Price, \$ | Available, \$ | Short, \$ | What we ask |
| Mansfield: 10 x VX-100 block set, installed | 14600 | 2300 | 12300 | Add to 26-C-117. Decide by April 24, so the fallback still works. Last order date is August 3 (6 weeks before Sep 14). |
| Nickel-cadmium kit, acid-free hydrometer and filler, two alkali spill kits, carbonate test, micro-ohmmeter loan or hire | no quote | 400 |   | Get prices. \$400 is left in 6310-30. Spill kits are with HSE. A micro-ohmmeter is needed for link readings and none is in the instrument register; Sabine may be able to take the first set. |
| Written basis for changing the purpose of 26-C-117 |   |   |   |   |
| 1. Keatchie B2 does not need replacing. The readings behind WO 25-4471 compared a new instrument with an old baseline. On the correct baseline the string is up 3% and one cell is bad. It tested at 98.9% in 2022. One cell costs \$1,450. |   |   |   |   |
| 2. Stonewall cannot carry its design load. It needs 90.5% of rated capacity with a 70 F room. It has 86.1%. It is a single string and the only tripping source for the 13.8 kV main breaker. |   |   |   |   |
| 3. A like-for-like TLC-17 (\$78,400) is too small for the 38 A load: 453 Ah is needed with the ageing allowance and it has 400. TLC-21 has 500 Ah. The quote includes the rack, and floor space at Stonewall has been checked. |   |   |   |   |
| 4. Delivery is 22 weeks. The plant is down Sep 21 to Oct 2 and there is no other isolation. The last order date is April 20. Ordering by March 13 gives five weeks in hand. |   |   |   |   |
| 5. Cheaper way looked at: a TLC-17 at Stonewall (\$78,400) and the Mansfield blocks (\$14,600) come to \$93,000. That is \$1,000 over the line, and leaves Stonewall with a battery that only works if the inverter stays off for good and no load is ever added. |   |   |   |   |

**Sheet: Actions 2026**

| What has to happen, in date order |   |   |   |   |   |
|---|---|---|---|---|---|
| Owners are the roles that would normally do the job; please confirm. "DEV" = a deviation is needed under ADM-010 section 5 and the area lead raises it. Nothing here has been done yet. |   |   |   |   |   |
| No. | By | Battery | Action | Owner | Deviation: risk and cover |
| 1 | Today | STN-B1 | Level 1. Tell Operations and Reliability this shift. Open the work-light inverter breaker (STN-DC-06) and tag it. Clamp the battery load and confirm 32.5 A or less. Set the A/C to hold 80 F or below and have operators read the room every shift. | North area lead, Operations | Egress lights are self-contained, so the inverter is safe to lose. Next step if AC fails for over 1 h: open the HMI and workstation breaker (4 A). |
| 2 | Today | MAN-B1 | Level 1. Tell Operations and Reliability this shift. Lower float from 137.4 to 134.4 V at the battery. Operators look at all 10 blocks every day: any new swelling, heat or smell, call at once. | South area lead, Operations | Cover: lower float, daily look, TB-1 on standby. |
| 3 | Feb 27 | MAN-B1 | Corrective plan on file (7-day rule). Move TB-1 from Keatchie to Mansfield, on charge and cabled ready, until Mar 13. | South area lead | Needs Operations to agree the parking and cable route. |
| 4 | Feb 27 | FRI, COU, LNG, GLO, LOG, MAN | Raise deviations for overdue tests (they are past due the day the standard takes effect). | Area leads | DEV. Expiry = end of each test week on the Test weeks sheet. Cover: quarterly cell readings. |
| 5 | Mar 13 | STN-B1 | Release 26-C-117 for Stonewall and place the TLC-21 order. Last possible date is April 20. | Reliability | DEV until Oct 2. Cover: load shed, monthly checks. |
| 6 | Mar 13 | All | Reply to the insurer. | Insurance and Risk |   |
| 7 | Mar 13 | KEA-B2 | Order one TLC-17 cell. | North area lead | DEV to May 15 (past 30 days). Risk: cell fails open. Cover: monthly reading, bus tie. If it reaches 2.07 V, treat as Level 1 and close the tie. |
| 8 | Mar 16 | GLO-B1 | Week 1 test. Order A/C parts the same week. | North area lead | Room above 90 F is Level 2 until the A/C is back. |
| 9 | Mar 20 | LOG-B1 | Raise float from 130.8 to 135.0 V. Check panel lamps and relays for heat the next day. | South area lead | DEV for the equalize, to Oct 16. Cover: higher float, monthly pilot cells. |
| 10 | Mar 20 | GRC, BEN | Mark HYD-S1 "ACID ONLY". Buy a separate hydrometer, filler and bottle marked "ALKALINE ONLY". No more shared gear. | South area lead | Until the new kit arrives, do not take gravities or add water at these two. |
| 11 | Mar 31 | All | Issue CLM-EMS-214 after review. | Engineering | Insurer date. |
| 12 | Apr 10 | HYD-N1, HYD-S1 | Calibrate. HYD-N1 was last done 2025-04-11. HYD-S1 has no calibration on record. | Area leads |   |
| 13 | Apr 24 | MAN-B1 | Decide the extra \$12,300. If no, switch to plan B on the Test weeks sheet. | Reliability |   |
| 14 | May 15 | KEA-B2 | Change cell 37 on the bus tie. | North area lead |   |
| 15 | May 29 | GRC-B1 | Electrolyte sample: carbonate and sulphate. | South area lead |   |
| 16 | Aug 3 | MAN-B1 | Last date to order the block set. | Reliability | DEV to Sep 18. |
| 17 | Sep 14 | KEA-B1, MAN-B1 | Week 6: test Keatchie B1 on the tie. Replace Mansfield blocks on TB-1. | Both area leads |   |
| 18 | Sep 21 | STN-B1 | Install TLC-21, charge, test Sep 28. Set new limits and baselines before it goes in service. | North area lead |   |
| 19 | Oct 5 | LOG-B1 | Loads off, equalize 35 to 70 h at 141.6 to 145.2 V, float 72 h, test Oct 12. Confirm beforehand that the charger can reach 141.6 V. | South area lead |   |
| 20 | Nov 30 | BEN-B1 | Book a week by Mar 21, 2027. If none is offered, raise a deviation before that date. | South area lead |   |
| 21 | 2026 | All flooded | Engineering items: (a) ESD panels need 105 V, the same as battery end voltage, so cable drop is not covered in CLM-ENG-031. (b) Re-run sizing wherever an MOC added load before January 2025. Done here for all 14; only Stonewall fails. | Engineering |   |

**Sheet: Requests answered**

| What was asked for, what was decided, and why |   |   |   |
|---|---|---|---|
| For Darnell, Marisol and Christina. |   |   |   |
| From | Asked or said | Decision | Reason |
| Darnell | Replace Keatchie B2 | No | 26 of the 27 flagged cells are the change from IZ-01 to IR-02, which reads 27% higher on the same cell. B1 jumped the same week. On the right baseline B2 is up 3%. Cell 37 is bad and gets replaced. |
| Darnell | Stonewall passed at 91.7%, good until 2030 | No | The A/C was off and the cells were at 92 F. At 77 F it is 86.1%, down 13.5 points. The load has gone from 27 to 38 A. It does not cover 8 hours. It gets the capital money. |
| Darnell | Frierson passed in 2024, good until 2029 | No | It was stopped at 30 minutes of 180 because a unit was starting. That is not a capacity test. The last one was February 2018. |
| Darnell | Push Gloster if weeks are short | No | The 101% was at 92 F; at 77 F it is 94.9%. The room averages 92 F, so nine years there is about 92% of its life. It has only Weeks 1 and 2 this year. |
| Darnell | Keatchie B1 in May | September | It is healthy and inside grace in September. May goes to Holly, which has no later week. B2 also gets its new cell first, since it carries both buses during the B1 test. |
| Darnell | 133.2 V everywhere, fix Frierson | No | Right for five of the seven North strings, and Frierson is fine at 132.6. It is wrong for nickel-cadmium (top of range) and valve-regulated (too low at 77 F). Each string has its own number on its form. |
| Darnell | 30% over baseline | Kept | Good rule. It stays at 30%, with a 20% early warning, on a baseline from the same instrument. |
| Darnell | No hours to be everywhere monthly | Agreed | Operators do the monthly round at staffed sites. Technicians go monthly only to Kingston, Coushatta and Longstreet. |
| Marisol | 10% of the string average rule | No | It finds one odd cell. It cannot see a whole string sinking. Mansfield is within 5% of its own average and down 31%. The form prints the limit next to the space, so no old paperwork is needed on site. |
| Marisol | Mansfield is in good shape, 2029 | No | See above. Two blocks are domed. Lower the float now, replace in September. |
| Marisol | First early week to Benson | No | Nickel-cadmium stands heat much better than lead-acid. 104% in 2021, density and voltage steady. Not due until September and it has grace to March 2027. |
| Marisol | Grand Cane: equalize or replace | Neither | Density in nickel-cadmium does not show charge, so equalizing will not bring it back. Conductance scatter is normal for pocket plates. Capacity is 93%, losing 0.8 point a year. Sample it and plan an electrolyte change. |
| Marisol | Retest Logansport in April | October | It has been undercharged for years at 2.18 V per cell. Fix the float, equalize, then test. April also needs the trailer, which is too small for the 23 A load. |
| Marisol | Coushatta: nothing for years | No | It has never been tested. A new battery should be proven within two years. The April test also becomes its baseline. |
| Marisol | Holly every year | Every 2 years | Past 85% of its life, but at 101.9% with no fall. Two years is the published interval for that case. It goes yearly at the first sign of decline. |
| Marisol | Longstreet five-year test | Every 2 years | Valve-regulated cells fail faster and cannot be looked into. |
| Marisol | Keep 130.8 V to save water | Mostly | Yes at Holly and Coushatta. No at Logansport, which is a different alloy and needs more. |
| Marisol | One hydrometer and bottle, rinsed | No | Traces of acid damage nickel-cadmium cells for good. Two kits, marked. |
| Marisol | One set of forms | By type | The three types need different readings. One sheet each for vented lead-acid, nickel-cadmium and valve-regulated, already filled in with that string's limits. |
| Christina | One wording for all rooms; 25 lb of baking soda in all 13 | By room type | Baking soda neutralizes acid. Nickel-cadmium electrolyte is potassium hydroxide, a strong base, and soda does nothing for it. So: 8 acid kits (baking soda), 2 alkali kits with boric acid (Grand Cane, Benson), and a small soda-and-pads pack for the 3 valve-regulated rooms. Please hold the order … |
| Christina | Face shield, goggles, gloves, apron, insulated tools, no flame, fan, eyewash | Yes | Kept as written for vented cells. Valve-regulated rooms have no eyewash confirmed, so a portable bottle is carried there. |
| Insurer | (a) written standard by Mar 31 | Yes | CLM-EMS-214. |
| Insurer | (b) full load test of every battery every year | Alternative | Published intervals by type, yearly where a battery shows decline. Yearly deep discharge of healthy cells uses up life, and 14 tests do not fit in the isolation Operations can give. Replacement at 80%, or sooner if the load needs more. |
| Insurer | (c) overdue list with dates | Yes | In the memo. |

**Sheet: Clause check**

| For Douglas: what rests on IEEE documents cited from memory |   |   |   |   |
|---|---|---|---|---|
| We do not have the IEEE documents. Clause numbers are from memory and need checking against your copies, with the edition you hold. Last column is for you. |   |   |   |   |
| Used in the standard for | Cited | What it was taken to say | How sure | Checked |
| Monthly, quarterly, yearly tasks, vented lead-acid | IEEE 450, clause 5 | Monthly general look, float, charger, levels, pilot cell. Quarterly every cell voltage, gravity of a sample. Yearly all gravities, connection resistance, rack. | Content: high. Numbering: medium |   |
| Capacity test intervals, vented lead-acid | IEEE 450, clause 6 | First test within 2 years. Then not more than 25% of expected life. Yearly when degraded or at 85% of life; 2 years if at 85% but at 100% capacity with no degradation. | High |   |
| Degraded: 10 points or under 90% | IEEE 450, clause 6 | Drop of more than 10% of rated from the previous test, or below 90% of rating. | High |   |
| Temperature correction of capacity | IEEE 450, clause 7 | Time-adjusted method for tests of 1 h or more: run time / (rated time x factor). The factor used here is the maker's table T-4. | High |   |
| Replace at 80% | IEEE 450, IEEE 1188, IEEE 1106, replacement clause | Replace when capacity falls below 80% of rating, or sooner if the load needs more. | High |   |
| Valve-regulated tasks | IEEE 1188, clause 5 | Monthly float, look, temperature, float current. Quarterly ohmic, block voltage and temperature. Yearly connection resistance. | Medium |   |
| Valve-regulated test interval | IEEE 1188, clause 6 | Not more than 25% of expected life or 2 years, whichever is less. Yearly when degraded or at 85% of life. A 2014 amendment exists; please check it did not change this. | Medium |   |
| Ohmic 30% limit | IEEE 1188, annex | Change of about 30% from baseline calls for a capacity test or replacement. The baseline must be from the same instrument. The 20% warning is our own. | Medium |   |
| Nickel-cadmium tasks and test interval | IEEE 1106, clauses 5 and 6 | Quarterly look, twice-yearly cell voltages, yearly connections. Test within 2 years, then every 5 years. Yearly if loss averages more than 1.5% of rating a year. | Medium |   |
| Sizing check | IEEE 485 and IEEE 1115 | Section method, temperature factor, 1.25 ageing factor. | High |   |
| Heat and life | IEEE 450 and IEEE 1188, informative text | 15 F above 77 F halves lead-acid life. | High |   |
| Nickel-cadmium and heat | Industry figure | About 20% of life lost per 18 F. Not in the maker pages. Used only to rank Benson, not to set a limit. | Medium |   |
| Eyewash and protective equipment | 29 CFR 1910.151(c), NFPA 70E article 320 | Eyewash where corrosives are handled. Shock and arc protection at batteries. | High; HSE to confirm |   |
| Gravity correction, lead-acid | Industry figure | 0.001 for each 3 F. | High |   |
| Density correction, potassium hydroxide | Industry figure | 0.0003 for each F from 68 F. | Medium |   |
| Cell volts Level 1 (2.07 lead-calcium, 2.09 lead-selenium) and nickel-cadmium 1.35, 1.38 | Company decision | At or below open-circuit voltage, a lead-acid cell is not being charged. Nickel-cadmium limits come from four years of our readings (lowest 1.396). | For your review |   |

**Sheet: Duty calc**

| What each battery has to carry, and how much capacity that takes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method: continuous load for the whole backup time, plus the breaker trip load in the last minute (IEEE 485 for lead-acid, IEEE 1115 for nickel-cadmium). Required Ah at 77 F = load x (Ah / rate for the backup time) + trip x (Ah / 1-min rate). Multiply by KC for the coldest cell. Coldest cell = … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery | Model | Rated Ah | Backup h | Load in original calc, A | Load, 2025 survey, A | Trip load, last min, A | Ah per A, backup rate | Ah per A, 1 min | Ah needed at 77 F | Coldest cell, F | KC | Ah needed, cold | % of rated needed | Ah to buy (x 1.25 ageing) | Big enough as new? |
| SHV-B1 | VX-100 | 200 | 8 | 15 | 15 | 0 | 8 | 0.3846 | 120 | 69 | 1.048 | 125.76 | 0.6288 | 157.2 | Yes |
| KEA-B1 | TLC-17 | 400 | 8 | 12.5 | 12.5 | 60 | 8 | 0.8511 | 151.064 | 70 | 1.04 | 157.106 | 0.3928 | 196.383 | Yes |
| KEA-B2 | TLC-17 | 400 | 8 | 13 | 13 | 60 | 8 | 0.8511 | 155.064 | 70 | 1.04 | 161.266 | 0.4032 | 201.583 | Yes |
| STN-B1 | TLC-17 | 400 | 8 | 27 | 38 | 52 | 8 | 0.8511 | 348.255 | 70 | 1.04 | 362.185 | 0.9055 | 452.732 | NO |
| FRI-B1 | TLC-9 | 200 | 8 | 13 | 13 | 30 | 8 | 0.8511 | 129.532 | 68 | 1.056 | 136.786 | 0.6839 | 170.982 | Yes |
| KIN-B1 | TLC-9 | 200 | 8 | 11.5 | 11.5 | 30 | 8 | 0.8511 | 117.532 | 70 | 1.04 | 122.233 | 0.6112 | 152.792 | Yes |
| GLO-B1 | TLC-9 | 200 | 8 | 12 | 14 | 30 | 8 | 0.8511 | 137.532 | 70 | 1.04 | 143.033 | 0.7152 | 178.792 | Yes |
| GRC-B1 | KPM-185 | 185 | 8 | 11 | 11 | 30 | 9.0244 | 0.6167 | 117.768 | 66 | 1.07 | 126.012 | 0.6811 | 157.515 | Yes |
| LOG-B1 | TLS-7 | 300 | 8 | 22 | 23 | 30 | 8 | 0.7895 | 207.684 | 60 | 1.11 | 230.53 | 0.7684 | 288.162 | Yes |
| BEN-B1 | KPM-185 | 185 | 8 | 12 | 12 | 30 | 9.0244 | 0.6167 | 126.793 | 70 | 1.04 | 131.864 | 0.7128 | 164.831 | Yes |
| HOL-B1 | TLC-9 | 200 | 8 | 12.5 | 12.5 | 30 | 8 | 0.8511 | 125.532 | 70 | 1.04 | 130.553 | 0.6528 | 163.191 | Yes |
| COU-B1 | TLC-9 | 200 | 8 | 12 | 12 | 30 | 8 | 0.8511 | 121.532 | 68 | 1.056 | 128.338 | 0.6417 | 160.422 | Yes |
| LNG-B1 | VX-100 | 100 | 8 | 8 | 8 | 0 | 8 | 0.3846 | 64 | 68 | 1.056 | 67.584 | 0.6758 | 84.48 | Yes |
| MAN-B1 | VX-100 | 100 | 2 | 21 | 21 | 20 | 2.6667 | 0.3846 | 63.6923 | 70 | 1.04 | 66.24 | 0.6624 | 82.8 | Yes |
| Stonewall cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STN, inverter off | TLC-17 | 400 | 8 | 27 | 32.5 | 52 | 8 | 0.8511 | 304.255 | 70 | 1.04 | 316.425 | 0.7911 | 395.532 | Yes |
| STN, inverter and HMI off | TLC-17 | 400 | 8 | 27 | 28.5 | 52 | 8 | 0.8511 | 272.255 | 70 | 1.04 | 283.146 | 0.7079 | 353.932 | Yes |
| STN on new TLC-21 | TLC-21 | 500 | 8 | 27 | 38 | 52 | 8 | 0.8503 | 348.218 | 70 | 1.04 | 362.146 | 0.7243 | 452.683 | Yes |
| STN on new TLC-17 | TLC-17 | 400 | 8 | 27 | 38 | 52 | 8 | 0.8511 | 348.255 | 70 | 1.04 | 362.185 | 0.9055 | 452.732 | NO |
| Stonewall: 11 A was added by MOC after the sizing calc (27 A to 38 A). The sizing was never re-run. It now needs 90.5% of rated capacity with a 70 F room, and 87.1% at 77 F. The corrected October 2025 result is 86.1%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Taking the work-light inverter (5.5 A, class C) off brings the need down to 79.1%. A like-for-like TLC-17 would be too small for 38 A from the day it was installed (453 Ah to buy, 400 Ah supplied). TLC-21 (500 Ah) is the right size. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shreveport: figures are for both strings together. One string alone carries 15 A for about 6 1/2 h at 77 F, not 8 h. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The charger-amps limit is the normal load plus 3 A, or the load the battery can carry at 80% capacity if that is lower, to the nearest 0.5 A. Normal load at Stonewall is taken with the inverter off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The DC load list shows ESD panels need 105 V at the device, and the battery end voltage is also 105 V. That leaves nothing for cable drop. It affects CLM-ENG-031, not this standard, and is listed for Engineering on the Actions sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test trailer TB-1 (60 x TLC-9, 200 Ah). Can it carry the station during a test? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery carried | TB-1 Ah available (Nov 2025, 87.5%) | Ah needed on TLC-9 at 50 F outdoors | Margin, Ah | Verdict | Used in 2026? |   |   |   |   |   |   |   |   |   |   |
| GLO-B1 | 175 | 163.663 | 11.337 | Can carry | Wk 1 |   |   |   |   |   |   |   |   |   |   |
| FRI-B1 | 175 | 154.143 | 20.857 | Can carry | Wk 2 |   |   |   |   |   |   |   |   |   |   |
| COU-B1 | 175 | 144.623 | 30.377 | Can carry | Wk 3 |   |   |   |   |   |   |   |   |   |   |
| HOL-B1 | 175 | 149.383 | 25.617 | Can carry | Wk 5 |   |   |   |   |   |   |   |   |   |   |
| BEN-B1 | 175 | 144.623 | 30.377 | Can carry | No |   |   |   |   |   |   |   |   |   |   |
| MAN-B1 | 175 | 92.6901 | 82.3099 | Can carry | Standby, and Wk 6 |   |   |   |   |   |   |   |   |   |   |
| KIN-B1 | 175 | 139.863 | 35.137 | Can carry | No |   |   |   |   |   |   |   |   |   |   |
| GRC-B1 | 175 | 135.103 | 39.897 | Can carry | No |   |   |   |   |   |   |   |   |   |   |
| LOG-B1 | 175 | 249.343 | -74.343 | CANNOT CARRY | No |   |   |   |   |   |   |   |   |   |   |
| STN-B1 | 175 | 414.424 | -239.424 | CANNOT CARRY | No |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Capacity tests**

| Capacity test results put on a common 77 F basis |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Contractor reports divide run time by published time and do not correct for temperature. A warm battery runs longer, so a hot test flatters it. Corrected capacity = run time / (published time x KT). Lead-acid KT from maker table T-4. Nickel-cadmium needs no correction between 68 and 86 F. |   |   |   |   |   |   |   |   |   |   |
| Battery | Test date | Run, min | Published, min | Cell temp, F | KT | As reported | Corrected to 77 F | Change from last test, points | Loss, points per yr | Reading of the result |
| SHV-B1 | 2025-04-08 | 181 | 180 | 72 | 0.97 | 1.0056 | 1.0367 | first |   | String A shown. String B was within 1 minute. |
| KEA-B1 | 2016-04-12 | 184 | 180 | 75 | 0.99 | 1.0222 | 1.0325 | first |   |   |
| KEA-B1 | 2021-05-18 | 180 | 180 | 75 | 0.99 | 1 | 1.0101 | -2.2447 | 0.4403 | Healthy. |
| KEA-B2 | 2016-04-14 | 183 | 180 | 75 | 0.99 | 1.0167 | 1.0269 | first |   |   |
| KEA-B2 | 2022-05-10 | 178 | 180 | 77 | 1 | 0.9889 | 0.9889 | -3.8047 | 0.6268 | Healthy. The string is not the problem. One cell is (see Ohmic). |
| STN-B1 | 2016-11-08 | 184 | 180 | 80 | 1.015 | 1.0222 | 1.0071 | first |   |   |
| STN-B1 | 2020-10-27 | 182 | 180 | 80 | 1.015 | 1.0111 | 0.9962 | -1.0947 | 0.2759 |   |
| STN-B1 | 2025-10-14 | 165 | 180 | 92 | 1.065 | 0.9167 | 0.8607 | -13.5449 | 2.7288 | Looked like 91.7% because the A/C was off and the cells were at 92 F. True figure 86.1%, down 13.5 points. Degraded. Below the 90.5% its load needs. |
| FRI-B1 | 2018-02-06 | 173.5 | 180 | 70 | 0.96 | 0.9639 | 1.0041 | first |   | Last real capacity test. The Oct 2024 job was stopped at 30 minutes of 180 and gives no capacity figure, so it is not counted. |
| KIN-B1 | 2020-12-08 | 180 | 180 | 72 | 0.97 | 1 | 1.0309 | first |   |   |
| KIN-B1 | 2024-04-23 | 184 | 180 | 80 | 1.015 | 1.0222 | 1.0071 | -2.3812 | 0.706 | Healthy. |
| GLO-B1 | 2019-02-12 | 192 | 180 | 85 | 1.04 | 1.0667 | 1.0256 | first |   |   |
| GLO-B1 | 2023-10-17 | 182 | 180 | 92 | 1.065 | 1.0111 | 0.9494 | -7.6241 | 1.6304 | The 101% was measured at 92 F. True figure 94.9%. Contractor also noted plate growth on cells 22 and 41. |
| GRC-B1 | 2017-04-25 | 291 | 300 | 77 | 1 | 0.97 | 0.97 | first |   |   |
| GRC-B1 | 2022-04-19 | 279 | 300 | 77 | 1 | 0.93 | 0.93 | -4 | 0.8027 | 0.8 point per year. Normal for its age. Well under the 1.5 points per year that calls for yearly tests. |
| LOG-B1 | 2018-10-16 | 183 | 180 | 77 | 1 | 1.0167 | 1.0167 | first |   |   |
| LOG-B1 | 2024-03-12 | 158 | 180 | 77 | 1 | 0.8778 | 0.8778 | -13.8889 | 2.5699 | Down 13.9 points and below 90%. Degraded. Float is below the maker minimum, so some of this may be recoverable undercharge. |
| BEN-B1 | 2021-09-21 | 312 | 300 | 77 | 1 | 1.04 | 1.04 | first |   | Above rating. Heat is not eating this battery. |
| HOL-B1 | 2019-05-14 | 182 | 180 | 75 | 0.99 | 1.0111 | 1.0213 | first |   |   |
| HOL-B1 | 2024-06-11 | 178 | 180 | 72 | 0.97 | 0.9889 | 1.0195 | -0.1851 | 0.0365 | Full capacity at 16 years. No sign of degradation. |
| LNG-B1 | 2023-06-20 | 175 | 180 | 75 | 0.99 | 0.9722 | 0.982 | first |   | Healthy at the time, but VRLA needs a test every two years. |
| MAN-B1 | 2022-06-14 | 187 | 180 | 88 | 1.05 | 1.0389 | 0.9894 | first |   |   |
| MAN-B1 | 2024-06-18 | 175 | 180 | 90 | 1.06 | 0.9722 | 0.9172 | -7.2227 | 3.5893 | True figure 91.7%. Conductance has fallen a further 16% since this test. |
| TB-1 | 2025-11-18 | 157.5 | 180 | 77 | 1 | 0.875 | 0.875 | first |   | Trailer battery is below 90%, so it goes to yearly testing too. |
| Not listed: Coushatta has never been tested. Frierson 2024-10-08 (report SDC-24-2995) is a 30-minute load check, not a capacity test: at that point even a battery at 60% capacity would still have been above 105 V. |   |   |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Ohmic, Room temps, Ratings)

## CLM-EMS-214\_Stationary\_Batteries\_Rev\_0A.docx

[Open the file](output/CLM-EMS-214_Stationary_Batteries_Rev_0A.docx) · Word document, 94 KB

#### Stationary Batteries

| Document   | CLM-EMS-214                                     | Revision | 0A (draft)                      |
|------------|-------------------------------------------------|----------|---------------------------------|
| Owner      | Electrical & Controls Reliability               | Approved | Pending. Engineering to approve |
| Applies to | Every string in the stationary battery register | Review   | Every 5 years                   |

**In the field:** find your battery in Appendix A, take its forms from Appendix B, do the work in section 9, and use section 8 for any reading outside its limit.

##### 1. Purpose

1.1 This standard tells technicians and operators how to look after, inspect and test the company's stationary batteries, and what to do about a bad reading.

1.2 These batteries trip breakers, run shutdown systems and keep control and communications alive when AC power fails. A battery can look healthy on its charger and still fail when it is needed. The tasks here are chosen to find that out first.

##### 2. Scope

2.1 This standard covers the 14 strings below.

[TABLE]

2.2 It also covers a trailer battery used to carry a station's DC load. A trailer of 60 TLC-9 cells shall be kept to the KIN-B1 cell limits and tested at the same intervals as a vented lead-acid string.

2.3 It does not cover engine starting batteries, batteries inside packaged UPS units or egress lights, or repair of chargers.

##### 3. References

| **Document**                                           | **Used for**                                                       |
|--------------------------------------------------------|--------------------------------------------------------------------|
| IEEE 450                                               | Maintenance, testing and replacement of vented lead-acid batteries |
| IEEE 1188                                              | The same for valve-regulated lead-acid                             |
| IEEE 1106                                              | The same for vented nickel-cadmium                                 |
| IEEE 485, IEEE 1115                                    | Sizing, lead-acid and nickel-cadmium                               |
| NFPA 70E, 29 CFR 1910.151(c)                           | Electrical safety at batteries. Eyewash                            |
| Tarrant TSB-58-L, Veritor VP-AGM-12, Norrland NA-KPM-E | Maker's limits and discharge ratings                               |
| CLM-ADM-010                                            | Form of this standard, response levels, deviations                 |
| CLM-ENG-031                                            | Backup time and end voltage                                        |

3.1 IEEE clauses are cited from general knowledge. Engineering confirms clause and edition before approval.

##### 4. Definitions

| **Term**             | **Meaning**                                                                                                                                                       |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| String               | Cells connected in series to make one battery. SHV-B1 is two strings side by side, A (blocks 1 to 4) and B (blocks 5 to 8).                                       |
| Float                | The steady voltage the charger holds on a full battery.                                                                                                           |
| Level 1, 2, 3        | How serious a reading is and how fast to act (section 8.1).                                                                                                       |
| As read              | What the instrument shows, with no correction. All limits in this standard are as read.                                                                           |
| Gravity              | Specific gravity of the electrolyte. In lead-acid it shows charge. In nickel-cadmium it does **not** show charge; it shows the age and purity of the electrolyte. |
| Ohmic reading        | Cell resistance (micro-ohm, rises with age) or conductance (siemens, falls with age). Different instruments read the same cell differently.                       |
| Baseline             | The string's ohmic value when new, for one named instrument.                                                                                                      |
| Capacity             | Run time in a full discharge test against the maker's time, put on a 77 F basis. A battery is at end of life at 80%.                                              |
| Degraded (lead-acid) | Capacity down more than 10 points since the last test, or below 90%.                                                                                              |
| Heat-adjusted life   | Maker's catalogue life, cut for a hot room. For lead-acid, every 15 F above 77 F halves it.                                                                       |
| Pilot cells          | VLA: 4, 14, 24, 34, 44, 54. NiCd: the same plus 64, 74, 84. Add any cell at Level 2.                                                                              |

##### 5. Responsibilities

[TABLE]

##### 6. Safety

6.1 A battery cannot be switched off. Its terminals are live at all times.

6.2 These rules shall be followed in every battery room.

- Check the room type in table 6.3 before you start.

- Wear eye protection in the room at all times.

- Wear rubber gloves rated for the battery voltage when touching terminals or links.

- Use insulated tools only.

- Take off rings, watches and metal chains.

- Bring no flame, spark or hot work into the room.

- Run the vent fan where one is fitted.

- Do not lift a link, terminal or fuse unless the string is isolated and Operations has agreed.

- Get a second person on site for any work with electrolyte or on links.

6.3 The rest depends on the battery type. **The wrong neutralizer does nothing, and the wrong filler bottle ruins cells.**

|                                  | **Vented lead-acid (8 rooms)**                                                   | **Nickel-cadmium (GRC, BEN)**                              | **Valve-regulated (SHV, LNG, MAN)**                          |
|----------------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------|--------------------------------------------------------------|
| **Electrolyte**                  | Sulfuric **acid**                                                                | Potassium hydroxide, a strong **alkali**                   | Acid held in the mat. None free unless a case fails          |
| **Wear for electrolyte work**    | Goggles, face shield, rubber gloves, apron                                       | Goggles, face shield, rubber gloves, apron                 | Same, if a block is swollen, cracked or leaking              |
| **Eyewash**                      | Check it runs before the job                                                     | Check it runs before the job                               | Carry a portable bottle unless HSE has confirmed a fixed one |
| **Spill kit**                    | 25 lb baking soda                                                                | Boric acid neutralizer. **Baking soda does not work here** | 5 lb baking soda and pads                                    |
| **Skin or eyes**                 | Flush with water 15 minutes. Get medical help. Never put neutralizer on a person | Same. Alkali goes deeper than acid, so do not stop early   | Same                                                         |
| **Tools that touch electrolyte** | Marked ACID ONLY                                                                 | Marked ALKALINE ONLY                                       | None needed                                                  |
| **Extra care**                   | Hydrogen gas, most when equalizing                                               | Hydrogen gas. White powder on links is caustic             | Heat and swelling come before a fire. See 6.5                |

6.4 A hydrometer, thermometer, funnel or filler that has been used on one electrolyte shall never be used on the other. Rinsing is not enough.

6.5 Stop, leave the room and call Operations if a VRLA block is hot to the touch, hissing, or smells of rotten eggs.

6.6 Do not start, or stop and make safe, if the eyewash does not run, the vent fan is dead in a vented-cell room, or you are alone on electrolyte work.

##### 7. Required tasks and intervals

7.1 Tasks shall be done at the intervals in table 7.2. A larger task takes in the smaller ones due the same month. Basis: P = published practice, M = maker's data, C = company decision. Section 12 explains.

**Table 7.2 Inspections**

[TABLE]

**Table 7.3 Capacity tests (Form F5)**

| **When**                                       | **VLA**                                                                                     | **NiCd**       | **VRLA**                   | **Grace**                                                    | **Basis**  |
|------------------------------------------------|---------------------------------------------------------------------------------------------|----------------|----------------------------|--------------------------------------------------------------|------------|
| First test after going into service            | Within 2 years                                                                              | Within 2 years | Within 2 years             | 3 months                                                     | P; grace C |
| Normal interval                                | Every 5 years                                                                               | Every 5 years  | Every 2 years              | 6 months on a 5-year interval, 3 months on a 2-year interval | P; grace C |
| Degraded                                       | Every year                                                                                  | \-             | Every year                 | 3 months                                                     | P; grace C |
| Past 85% of heat-adjusted life                 | Every year. Every 2 years if the last test was 100% or more and the battery is not degraded | \-             | Every year                 | 3 months                                                     | P; grace C |
| Losing more than 1.5 points of capacity a year | \-                                                                                          | Every year     | \-                         | 3 months                                                     | P; grace C |
| Any ohmic average at Level 1                   | Within 90 days, or replace                                                                  | \-             | Within 90 days, or replace | None                                                         | C          |

7.4 A discharge stopped before end voltage is not a capacity test and does not reset the date. The exception is a test that has already run longer than the maker's time.

7.5 A new battery shall have an acceptance test before or at the first full outage after installation, and within 2 years in any case.

7.6 A test past its date plus grace, with no approved deviation, is a Level 2 condition.

##### 8. Acceptance limits and response

8.1 Every limit carries a response level.

| **Level** | **Meaning**                                     | **What you do, and how fast**                                                                                      |
|-----------|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| 1         | Battery may not do its job                      | Tell Operations and Reliability the same shift. Interim protection within 24 hours. Corrective plan within 7 days. |
| 2         | Works, but is getting worse or is out of limits | Corrective work order, complete within 30 days, or a deviation.                                                    |
| 3         | Early change, or housekeeping                   | Correct at or before the next scheduled task.                                                                      |

8.2 Limits that differ by battery are in Appendix A and are already printed on that battery's forms. The table below tells you what to do when a reading is outside its limit.

8.3 The actions in table 8.6 shall be taken in the time the level allows.

8.4 Take a bad reading again before acting on it. Check the leads, the instrument and the cell number.

8.5 If ten percent or more of the cells in a string are at Level 3 for the same reading, treat the string as Level 2.

**Table 8.6 What to do about a bad reading**

| **Reading**                                      | **Limit**                                                             | **Level** | **Do this first**                                                        | **Then**                                                                                                                | **Basis** |
|--------------------------------------------------|-----------------------------------------------------------------------|-----------|--------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------|
| Battery volts low: discharging                   | At or below table A1, Level 1                                         | 1         | Check charger AC supply and DC breaker. Do not open the battery breaker. | Operations restores the charger or sheds load. Time left is limited.                                                    | C         |
| Battery volts off set point                      | Outside table A1                                                      | 2 or 3    | Confirm with a calibrated meter at the battery.                          | Adjust the charger (9.8). Read again after 24 h.                                                                        | M         |
| Charger amps high                                | Steady above table A1                                                 | 2         | Ask whether the battery has just been discharged.                        | If not, load has been added or cells are failing. Reliability finds which and checks battery size.                      | C         |
| Ground detector                                  | Alarm, or + and - readings differ by more than 20 V (130 V batteries) | 2         | Tell Operations. Do not work on trip circuits.                           | Trace the ground.                                                                                                       | C         |
| Room too hot or too cold                         | Outside table A1                                                      | 2 or 3    | Check A/C, heater, fan, doors.                                           | Level 2 if it lasts 2 days or shows on two rounds running. A hot lead-acid room takes years off the battery.            | C         |
| Cell or block volts low                          | Table A2, Level 2                                                     | 2         | Read gravity (vented) and ohmic. Check its links.                        | VLA: charge that cell alone (9.9), then read after 72 h on float. Replace it if it falls back. VRLA: replace the block. | M, C      |
| Cell or block volts very low                     | Table A2, Level 1                                                     | 1         | Feel for heat. Check neighbours.                                         | Plan to jumper or replace the cell under isolation.                                                                     | C         |
| Cell or block volts high                         | Table A2, Level 3                                                     | 3         | Read neighbours. One weak cell pushes others up.                         | Read again next quarter.                                                                                                | C         |
| Gravity low, lead-acid                           | Table A3                                                              | 2 or 3    | Check temperature, level, and when water was last added.                 | One cell: charge it alone. Most cells: float is too low. Check set point, then equalize (9.9).                          | M, C      |
| Density low, nickel-cadmium                      | Table A3                                                              | 2 or 3    | Do **not** equalize. It will not help.                                   | Level 3: take a carbonate sample. Level 2, or carbonate above 75 g/l: change the electrolyte.                           | M         |
| Ohmic, one cell                                  | Table A2, 20%                                                         | 3         | Clean the posts and read again.                                          | Read that cell monthly.                                                                                                 | C         |
| Ohmic, one cell                                  | Table A2, 30%                                                         | 2         | Read its volts and gravity.                                              | Replace the cell, or test the string.                                                                                   | P         |
| Ohmic, string average                            | Table A2, 20%                                                         | 2         | Confirm the instrument is the one in table A2.                           | Reliability brings the capacity test forward.                                                                           | C         |
| Ohmic, string average                            | Table A2, 30%                                                         | 1         | Confirm the instrument is the one in table A2.                           | Capacity is no longer known. Test or replace (table 7.3).                                                               | P, C      |
| VRLA block swollen, cracked, leaking or hot      | Any swelling or leak, or 20 F above room                              | 1         | Follow 6.5. If float is high, lower it to the bottom of its range.       | Replace. Swelling never reverses.                                                                                       | P         |
| VRLA block warm                                  | 10 F above room                                                       | 2         | Check float volts against temperature.                                   | Read daily until it is found.                                                                                           | P, C      |
| Level low                                        | Below the low line                                                    | 3         | Add water (9.10).                                                        | Plates showing: Level 2. Add water only to cover the plates, charge, then top up.                                       | M         |
| Jar cracked or weeping                           | Any                                                                   | 2         | Contain it. Use the right neutralizer.                                   | Replace the cell. If the level is falling, Level 1.                                                                     | C         |
| Link resistance                                  | At or above table A2                                                  | 2         | Check that the probe is on the post, not the bolt.                       | Isolate, clean, re-torque, measure again (9.6).                                                                         | P         |
| Corrosion on posts or links                      | Any                                                                   | 3         | Neutralize and wipe.                                                     | Look for a leaking post seal.                                                                                           | C         |
| Plate growth, sediment near plates, lifted cover | Any                                                                   | 3         | Photograph it with the cell number.                                      | Reliability decides on an early test.                                                                                   | P         |
| Vent fan dead, vented cells                      | Any                                                                   | 2         | Open doors. No charging above float.                                     | Repair.                                                                                                                 | C         |
| Capacity, corrected to 77 F                      | Lead-acid: 80% to 89%, or down more than 10 points                    | 3         | \-                                                                       | Test every year. NiCd goes by yearly loss, table 7.3.                                                                   | P         |
|                                                  | Below 80%                                                             | 2         | \-                                                                       | Order a replacement. A deviation covers the wait.                                                                       | P         |
|                                                  | Below what its load needs (table A5)                                  | 1         | Shed load that is not protection or shutdown.                            | Replace or resize.                                                                                                      | P         |

8.7 A technician shall not use "within 10% of today's average" as a pass. It finds one odd cell but cannot see a whole string going down together.

##### 9. Test and correction methods

Steps written below as instructions are requirements ("shall").

###### 9.1 Before you start

> 1\. Tell Operations you are in the battery room.
>
> 2\. Read section 6 for the room type.
>
> 3\. Take the form for that string from Appendix B. Check that the string number and model match the nameplate.
>
> 4\. Check that each instrument is in calibration and is the one named on the form.
>
> 5\. Look over the whole battery before you touch it.

###### 9.2 Volts

Set the meter to DC volts. Read the battery at its own end terminals, not at the charger. Put the probes on the posts for each cell, not on bolts or links. Cell 1 is at the positive end unless the labels say otherwise. The battery shall have been on float for 72 hours with no equalize or discharge. If it has not, note it and do not judge cell volts.

###### 9.3 Gravity and electrolyte temperature

Check the kit marking against the room: ACID ONLY or ALKALINE ONLY. Draw from the top third of the cell. Return every drop to the same cell. Read the temperature of the same cell. Write the gravity as read; **do no correction**. Turn off automatic temperature correction on a digital meter. Compare with the limit for that temperature, printed on the form. Do not read gravity within 72 hours of adding water.

###### 9.4 Ohmic readings

Use only the instrument named on the form. Put probes on the posts in the same place each time. Read at float. Do not take ohmic readings on nickel-cadmium cells. If the named instrument is out of service, skip the ohmic column and tell Reliability. **Do not compare readings from another instrument with these limits.**

When an instrument is replaced, both instruments shall read every cell of at least two strings on the same day. Reliability then issues new baselines and limits before the new instrument is used for a decision.

###### 9.5 Temperature of VRLA blocks

Read each block on its negative terminal or the case wall with a contact or infrared thermometer. Write down room temperature at the same time.

###### 9.6 Links and posts

Use a micro-ohmmeter, post to post. Re-torque only a link that is over its limit, and only with the string isolated. Over-tightening damages post seals. Torque: **vented lead-acid 125 in-lb, nickel-cadmium 180 in-lb, VRLA 65 in-lb.**

###### 9.7 Capacity test

Form F5 and tables A5 and A6 give the numbers for each string.

> 1\. Confirm how the station's DC load will be carried. Reliability shall confirm that the other battery or the trailer can carry it for the full backup time (table A5).
>
> 2\. Confirm the battery has been on float at least 7 days, and 72 hours since any equalize. Do not equalize just to improve a routine test.
>
> 3\. Read every cell: volts, gravity if vented. Read temperature of at least 6 cells. The average is the **start temperature**.
>
> 4\. If start temperature is below 65 F or above 95 F, call Reliability before going on. For nickel-cadmium the range is 68 to 86 F.
>
> 5\. Isolate the battery. Connect the load bank.
>
> 6\. Discharge at the constant current in table A5. Hold it within 1%.
>
> 7\. Log string volts, amps and every cell at the start, at 1, 5 and 15 minutes, and then every 15 minutes. Near the end, every 5 minutes.
>
> 8\. If one cell nears reversal (lead-acid 1.0 V, nickel-cadmium 0.5 V), pause once, for not more than 10% of the run or 6 minutes, whichever is less, jumper it and go on. Note it.
>
> 9\. Stop when the string reaches end voltage in table A5. Do not stop at a fixed time.
>
> 10\. Look up the run time and start temperature in table A6. It tells you pass, degraded or fail.
>
> 11\. Recharge. Return to service when charger amps are steady. Read every cell after 72 hours.
>
> 12\. Send the form to Reliability the same day.

Why temperature matters: warm cells run longer. A 180-minute test that ran 165 minutes at 92 F looks like 92%. The maker's factor at 92 F is 1.065, so the true figure is 165 / (180 x 1.065) = 86%.

###### 9.8 Setting float

Set float to the value in table A1, measured at the battery with a calibrated meter. SHV-B1 and LNG-B1 have chargers that follow temperature: use table A4. Change in steps of not more than 1 V and wait 10 minutes between steps. Check that no connected device is above its rated voltage. Read every cell after 72 hours.

###### 9.9 Equalizing and single-cell charging

Equalize a vented lead-acid string only when table 8.6 calls for it, or after a deep discharge that float has not recovered in 7 days.

**Most relays, shutdown panels and lamps are rated 140 V.** Loads rated below the equalize voltage shall be off the battery first: use the bus tie, a trailer or a station outage.

|                            | **Lead-calcium (TLC)**                         | **Lead-selenium (TLS)**                        | **Nickel-cadmium**                             | **VRLA**                     |
|----------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------|
| **Per cell**               | 2.33 to 2.38 V                                 | 2.36 to 2.42 V                                 | 1.50 to 1.60 V                                 | Never, unless the maker asks |
| **At the battery**         | 139.8 to 142.8 V                               | 141.6 to 145.2 V                               | 138.0 to 147.2 V                               | \-                           |
| **Time**                   | 35 to 70 h, until the lowest cell stops rising | 35 to 70 h, until the lowest cell stops rising | As Reliability directs, after a deep discharge | \-                           |
| **Loads off the battery?** | Yes                                            | Yes                                            | Not needed at 138.0 V. Yes above 140 V         | \-                           |

Run the vent fan and stay out except to read. Stop if any cell passes 110 F. Leave on float 72 hours before any test.

For one weak vented lead-acid cell, use an isolated single-cell charger across that cell at the per-cell equalize voltage. The string stays on float.

###### 9.10 Adding water

Use distilled or deionized water only, from a bottle marked for that room type. Fill to between the lines, never above. Fill when the battery is fully charged. Never add acid or alkali. Keep nickel-cadmium vent caps closed except while filling: air turns the electrolyte to carbonate.

###### 9.11 Replacing one cell

Isolate the string. Use a charged cell of the same model. Fit it, torque the links and measure them. Return to float and read it after 72 hours, then monthly for three months.

###### 9.12 New or replacement battery

Engineering shall check the size against a current load survey before the order is placed. Reliability shall issue its Appendix A lines and forms before it carries load. Take the first link readings on commissioning. Take the ohmic baseline after six months on float. Until then use the maker's new value or the same-model baseline in table A2.

##### 10. Records

10.1 Forms shall reach Reliability within 5 working days. Level 1 is by telephone the same shift.

10.2 Every reading shall carry the date, name, string, cell number and instrument number.

10.3 Reliability shall keep cell readings, test reports and baselines for the life of the battery plus one year.

10.4 Reliability shall enter a capacity test in the register only with start temperature, run time and corrected capacity.

##### 11. Deviations

11.1 When a task cannot be done inside its interval plus grace, or a Level 2 repair inside 30 days, the area lead shall raise a deviation before the date passes. Use Form F6.

11.2 It shall state the reason, the added risk, the compensating measure, the owner and an expiry date. Engineering approves.

11.3 A deviation shall not be used in place of interim protection for a Level 1 condition.

##### 12. Basis

12.1 Where each interval and limit comes from.

| **Requirement**                                                                             | **Basis**                     | **Source and reasoning**                                                                                                                                                                |
|---------------------------------------------------------------------------------------------|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Inspection intervals                                                                        | Published                     | IEEE 450, 1188 and 1106, clause 5 of each. Differences are in 12.2.                                                                                                                     |
| Every vented cell read each quarter                                                         | Published                     | Cell volts are published practice. Reading ohmic values as well is a company decision, because it is the only check on ageing between capacity tests.                                   |
| Capacity test intervals                                                                     | Published                     | IEEE 450, 1188 and 1106, clause 6 of each: first 2 years, 25% of expected life, 2 years for VRLA, yearly when degraded or past 85% of life.                                             |
| Grace periods                                                                               | Company                       | Sites can be isolated only in a few weeks of the year.                                                                                                                                  |
| 85% of **heat-adjusted** life                                                               | Published and company         | Published practice uses expected life. Expected life is lower in a hot room, so the age trigger uses the heat-adjusted figure, from a year of room temperatures.                        |
| Temperature correction of capacity                                                          | Published and maker           | IEEE 450 clause 7, time-adjusted method. Factors from TSB-58-L table T-4.                                                                                                               |
| Replace below 80%                                                                           | Published                     | IEEE 450, 1188 and 1106, clause 8 of each. Earlier if the load needs more (IEEE 485, 1115).                                                                                             |
| Float, equalize, cell volts Level 2 (VLA), gravity range, torque, water, electrolyte change | Maker                         | TSB-58-L, VP-AGM-12, NA-KPM-E.                                                                                                                                                          |
| Float set point per string                                                                  | Company, inside maker's range | A single company voltage does not fit three battery types. Each set point sits inside the maker's range for that type, at its temperature, and below the rating of connected equipment. |
| Ohmic 30% limit                                                                             | Published                     | IEEE 1188, informative annex. A shift of about 30% from baseline calls for a test or replacement. Valid only with a baseline from the same instrument.                                  |
| Ohmic 20% warning                                                                           | Company                       | Gives a quarter or more of notice.                                                                                                                                                      |
| VLA Level 1 cell volts (2.07, 2.09) and NiCd cell limits                                    | Company                       | At or below open-circuit voltage a lead-acid cell is not being charged. NiCd limits are set below four years of readings on both strings.                                               |
| Gravity limits by temperature                                                               | Maker and company             | Maker's range at 77 F, shifted 0.001 per 3 F for acid and 0.0003 per F from 68 F for alkali. Level 2 for acid is 0.010 below the maker's low limit.                                     |
| Link resistance                                                                             | Published                     | 20% above new. Maker's typical new value is used until a site value is taken.                                                                                                           |
| Charger amps                                                                                | Company                       | Normal load plus 3 A, or the load the battery can carry at 80% capacity if lower. Catches load added without a size check.                                                              |
| Room temperature                                                                            | Company                       | Low limit is the coldest cell used in sizing. At 90 F lead-acid life is cut nearly in half. Nickel-cadmium stands more heat.                                                            |
| Three-hour discharge (5 h for NiCd)                                                         | Company                       | Same rate as past tests, so results can be compared. The 8 h (or 2 h) duty is checked by calculation.                                                                                   |

12.2 **Where we do less than published practice, and why that is acceptable.**

| **What we do less of**                                                                                                                            | **Why it is acceptable**                                                                                                                                                                                                    |
|---------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| At staffed sites, pilot cell readings are quarterly, not monthly. The monthly round is by operators, who do not put leads on cells.               | Operators still look at every cell and read charger volts, amps, grounds and temperature monthly. Every cell is read each quarter, which is more than the published sample. Level 2 cells are read monthly by a technician. |
| VRLA float current is not measured on its own each month.                                                                                         | Charger amps are read against a limit each month. Block temperatures and ohmic values are read each quarter.                                                                                                                |
| Capacity tests carry a grace period. Published practice gives none.                                                                               | Grace is short against the interval, and any degraded battery is on a yearly test. Past grace, a deviation is needed.                                                                                                       |
| VLA tests stay at 5 years in rooms a little above 77 F. A strict 25% of heat-adjusted life would give about 4 years at FRI-B1, LOG-B1 and STN-B1. | Quarterly ohmic and gravity readings would show the change. Yearly tests start sooner there, because the 85% age trigger uses heat-adjusted life.                                                                           |
| No yearly full discharge of every battery, which is sometimes asked for.                                                                          | It is not published practice for healthy batteries. Each deep discharge uses up life and takes the station's battery out of service.                                                                                        |

##### Appendix A. Limits for each string

All voltages are at the battery terminals. All readings are as read. If the model on the nameplate does not match, stop and call Reliability.

**Table A1 Battery, charger and room**

| **String** | **Site**                 | **Type, model** | **Cells** | **Set float to, V** | **Level 3 if outside, V** | **Level 2 if outside, V** | **Level 1: at or below, V** | **Normal load, A** | **Level 2: charger amps above** | **Room, Level 3 below, F** | **Room, Level 3 above, F** | **Room, Level 2 above, F** |

… (the rest is in the original file)

## Memo\_Battery\_Standard\_CLM-EMS-214.docx

[Open the file](output/Memo_Battery_Standard_CLM-EMS-214.docx) · Word document, 39 KB

**Memo**

**To:** Douglas Allen, Rosa Wright **From:** Keoni Stewart **Copy:** Lisa Patterson **Date:** February 20, 2026

**Subject:** Battery standard CLM-EMS-214: what I decided and what cannot wait

The standard is ready for Douglas to review. Writing it turned up two batteries that need action today, before the standard is issued. I also need three decisions from you.

##### Do today: two Level 1 batteries

- **Stonewall cannot carry its load for 8 hours.** The October test read 91.7%, but the A/C was off and the cells were at 92 F. At 77 F it is 86.1%. Load has grown from 27 to 38 A since it was sized, and it now needs 90.5%. In a 70 F room it lasts about 7 1/2 hours and may then not trip the 13.8 kV main breaker. **Turn off the work-light inverter (5.5 A).** The egress lights are separate. That brings the need to 79.1%.

- **Mansfield is failing.** Conductance is down 31% on all ten blocks and two are domed. They match each other, which is why the 10% rule passed them. **Lower the float from 137.4 to 134.4 V, look at the blocks daily, and park the test trailer there** when it is not in use.

##### Decisions I need

| **Decision**                                                                                                                                                                                     | **From** | **By**                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------|
| Move capital 26-C-117 from Keatchie B2 to Stonewall: 60 x TLC-21, \$89,700 of \$92,000. Same-size TLC-17 is too small for the load. Delivery is 22 weeks and the only outage is Sep 21 to Oct 2. | Rosa     | Mar 13; last day Apr 20 |
| Find \$12,300 more for new Mansfield blocks (\$14,600, less \$2,300 left in the capital line).                                                                                                   | Rosa     | Apr 24                  |
| Approve the standard, including the places where we do less than published practice (section 12.2).                                                                                              | Douglas  | Mar 31                  |

##### What I decided, and why

- **Keatchie B2 stays.** North changed instruments in December 2023, and the new one reads 27% higher on the same cell. That explains 26 of the 27 flagged cells. Cell 37 is bad; a new one is \$1,450. B1 is fine.

- **Six batteries are overdue for a capacity test:** Frierson (the 2024 job stopped at 30 minutes, so the last real test was 2018), Coushatta (never tested), Gloster, Longstreet, Logansport and Mansfield.

- **Logansport is undercharged, so it is tested in October, not April.** Its cells need at least 2.20 V and have had 2.18. Raise the float to 135.0 V now, equalize in the October outage, then test. The trailer is also too small to carry it in April.

- **Gloster gets a week.** Its 101% was measured at 92 F; at 77 F it is 94.9%. The room averages 92 F, which ages the cells twice as fast, and only March is open to it. The A/C gets fixed as well.

- **Intervals go by type and condition.** Longstreet and the other sealed batteries go to two years, not five. Holly goes to two years, not one, because it is old but still at full capacity.

- **Benson and Grand Cane are nickel-cadmium.** Heat hurts Benson far less than Mansfield or Gloster. Falling gravity at Grand Cane is ageing electrolyte, not lost charge: sample it, do not equalize or replace. They need their own hydrometer, filler and spill kit. Baking soda does not neutralize their electrolyte.

- **No single float voltage and no 10% rule.** Each string has its own limits, printed on its own form. Darnell's 30% rule stays, on the right baseline. Every request from Darnell, Marisol and Christina is answered in the workbook.

##### The 2026 plan

| **Mar 16** | **Mar 30** | **Apr 13** | **Apr 27** | **May 11** | **Sep 14**  | **Sep 28**      | **Oct 12** |
|------------|------------|------------|------------|------------|-------------|-----------------|------------|
| Gloster    | Frierson   | Coushatta  | Longstreet | Holly      | Keatchie B1 | Stonewall (new) | Logansport |

Also: Keatchie cell 37 in the week of May 11, Mansfield blocks in the week of Sep 14. **Hours:** North 302 and South 303 of 310 each. That works only because operators take the monthly round at staffed sites. **Small repairs:** \$4,600 of \$5,000, for cell 37 and the Gloster A/C (\$3,150).

##### What gives

- **Benson** gets no week this year. It is healthy, and its grace runs to March 21, 2027. We need a week by then.

- **If the Mansfield money is refused,** we test Mansfield on Sep 14, Keatchie B1 moves to May 11, and Holly waits for spring 2027 under a deviation.

- **If we lose a spring week,** Holly waits. It made 101.9% at 77 F. **If Stonewall misses September,** there is no other outage this year: the inverter stays off and we tell the insurer.

##### For Lisa: passage for the insurer on 25-03 (reply due March 13)

> \[Send only after Operations confirms the Stonewall inverter is off and the Mansfield float is lowered, and after Rosa agrees the dates.\]
>
> \(a\) Cross Lake Midstream has written a company standard, CLM-EMS-214, for all 14 stationary batteries. It is in engineering review and is planned for issue by March 31, 2026.
>
> \(b\) We propose an alternative to a yearly load test of every battery. The standard sets intervals by battery type, based on IEEE 450, 1188 and 1106: five years for vented lead-acid and nickel-cadmium, two years for valve-regulated. Lead-acid goes to every year once it declines or nears the end of its expected life; nickel-cadmium goes to every year if it loses capacity quickly. Each interval has its basis stated. Batteries are replaced below 80% of rated capacity, or sooner if the load needs more.
>
> \(c\) Under the new intervals six batteries are overdue. Test weeks begin: Gloster March 16, Frierson March 30, Coushatta April 13, Longstreet April 27, Logansport October 12 (it needs a station outage). Mansfield is planned for replacement in the week of September 14, subject to funding.
>
> \(d\) One battery, at Stonewall Treating Plant, is known not to carry its full 8-hour design duty at its present load. It is the only tripping source for the 13.8 kV main breaker. Non-essential load has been removed, which brings the duty within its tested capacity. A larger battery is planned for the plant outage of September 21 to October 2. Mansfield has not been shown to fall short, but its readings are outside our limits. Its charging voltage has been lowered and it is checked daily until replaced.
