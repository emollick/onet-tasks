# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Scorecard\_RC2\_Acceptance\_Test.xlsx

[Open the file](output/Scorecard_RC2_Acceptance_Test.xlsx) · Excel workbook, 4.5 MB

**Sheet: Summary**

| Acceptance test of the Reliability Scorecard, release candidate 2 |   |   |   |   |
|---|---|---|---|---|
| BI-REQ-014 v2.1  \|  Build 2026.06.04.2  \|  Data through May 31, 2026  \|  OMS extract June 5, 2026 04:30 |   |   |   |   |
| RESULT: NOT ACCEPTED. Six S1 and four S2 defects are open; section 5 allows no S1 and two S2. No page may be released ahead of the others. |   |   |   |   |
| Results |   |   |   |   |
| Needs | Met | Not met | Not tested | Remark |
| Number of needs (of 16) | 3 | 10 | 3 | N-05, N-07 and N-16 are met. N-05 is met only because the Annual Report has the same error. |
| Defects | S1 | S2 | S3 | Remark |
| Number open | 6 | 4 | 2 | All inferred from the pages; confirmed by reproducing RC2 (sheet Cause evidence). |
| Figures that decide something |   |   |   |   |
| Figure | RC2 | Right | Defects | Consequence |
| SAIDI to May against 60.0, excl. MED | 58.56 | 61.9594 | D-01, D-02 | Over the limit by 1.96. The \$640,000 goes to the trimming contractor; it does not return to general funds. |
| District with the largest increase | Florence +11.26 | Puckett +11.43 | D-03, D-01, D-02 | Crew to Puckett under the rule as written. Florence improved by 10.82. One planned job decides it: P4 Districts, block E. |
| Right feeders in the RC2 top ten | 6 | 10 | D-04, D-05, D-01 | Out: 51-1, 21-4, 43-1, 51-2. In: 31-2, 42-3, 41-6, 22-1. |
| System MAIFI | 0.071 | not available | D-06 | Page 7 not to be used, in the newsletter or for the recloser study. |
| Calendar 2025 SAIDI excl. MED | 126.94 | 118.232 | D-01 | The adopted report (126.77) has the same error. On the right figure the 2025 limit of 122.0 was met. |
| May a page be released ahead? (section 5: only if every need it serves is met) |   |   |   |   |
| Page | Release? | Needs not met | Not tested | Reason |
| 1 Summary | No | N-01, N-02, N-03, N-11 | N-14, N-15 | Wrong status |
| 2 System | No | N-02, N-03 | N-13 to N-15 | 110 of 160 figures out |
| 3 Major event days | No | N-03, N-04 | N-14, N-15 | 2026 days wrong or missing; every SAIDI and threshold out |
| 4 Districts | No | N-03, N-06 | N-13 to N-15 | Wrong ranking |
| 5 Causes | No | N-03, N-08 | N-14, N-15 | Vegetation share wrong by 14 and 17 points |
| 6 Feeder priority | No | N-03, N-09 | N-14, N-15 | Four of ten feeders wrong |
| 7 Momentary | No | N-03, N-10 | N-14, N-15 | Wrong source; withdraw |
| 8 Activity | No | N-03, N-12 | N-14, N-15 | 51 of 102 counts out; members served right |
| Sheets |   |   |   |   |
| Results by need | One row for each of N-01 to N-16 |   |   |   |
| Test cases | 67 figures: expected, RC2, difference, result |   |   |   |
| Defect log | For Mr. Gonzales: cause, effect, severity, correction, retest values |   |   |   |
| Cause evidence | RC2 reproduced, then one rule changed at a time |   |   |   |
| Change requests | CR-08 and CR-09 |   |   |   |
| Self-test review | Why ST-01 to ST-12 passed |   |   |   |
| Board statement | One letter page to replace scorecard pages 1 to 3 on June 25, after a second person has checked it |   |   |   |
| Cover note draft | For Ms. Dean, on the changed 2025 figures |   |   |   |
| Rules | Switches, cause groups, daylight time and all assumptions |   |   |   |
| P1 to P8 | My calculation for each page beside the RC2 figures |   |   |   |
| 2025 report | The Annual Report reproduced and corrected |   |   |   |
| Daily, Events, Steps, Meters, Feeder ref | Source data and event-level formulas |   |   |   |
| How to follow the calculation: Steps (minutes of each stage) &gt; Events (Jackson time, class, district, cause group, member-minutes) &gt; Daily (SAIDI by day) &gt; P3 MED (threshold and days) &gt; P1 to P8. Every figure is a formula. Blue = source or RC2 value as given; black = calculated. Rules … |   |   |   |   |
| OK |   |   |   |   |
| The calculation was made twice, in these formulas and in a separate Python script. The two agree on all 392 figures compared. No second person has checked it. |   |   |   |   |

**Sheet: Results by need**

| Result for each need |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Expected = my own calculation from the source extracts. RC2 = the figure printed on the page. Result is Met, Not met or Not tested (section 5 of the needs statement). |   |   |   |   |   |   |   |   |
| Need | For | What is needed | What was tested and how | Expected | RC2 shows | Result | Defects | Remark |
| N-01 | Board | System SAIDI to date, excl. MED, against the cumulative limit, with status | Recalculated from events, stages and meters; compared with Appendix A | 61.96 against 60.0: OVER LIMIT by 1.96 | 58.56 against 60.0: WITHIN LIMIT by 1.44 | Not met | D-01, D-02 | Wrong status. The right status holds without the unverified events, if May 21 is not a major event day, and on the old member-minute method (60.39). It would not hold if planned work were left out: one job on April 29 is 4.49 minutes. |
| N-02 | Board, E. Dean | SAIDI, SAIFI, CAIDI by month, to date, last year, calendar 2025, with and without MED | All 160 figures on page 2 and the 8 on page 1 recalculated | 2026 to May excl. MED: 61.96 / 0.772 / 80.3. 2025 to May: 57.79 / 0.732 / 78.9. Trend: worse | 58.56 / 0.731 / 80.4. 62.85 / 0.754 / 84.2. Trend: better | Not met | D-01, D-02, D-08, D-09 | 110 of the 160 figures on page 2 are out of tolerance. The trend runs the other way. |
| N-03 | All | IEEE 1366 and Appendix B | Stage restoration, clock, boundary, threshold, divisors and MERGED treatment each tested by reproducing RC2 with and without the rule | Thresholds 7.941, 7.543, 7.357, 6.717 (2023-2026) | 8.098, 7.911, 7.092, 7.177 | Not met | D-01, D-02, D-07, D-08 | Divisors, treatment of MERGED and CANCELLED, all-cause basis and exclusion of major event days from every page follow the rules. |
| N-04 | D. Novak | Log of major event days from 2023 | Every day since 2023 tested against its own threshold | 16 days. 2026: January 25, May 1, May 21 | 17 days. 2026: January 25, March 11, April 18, April 30 | Not met | D-01, D-02, D-07 | The 13 dates for 2023 to 2025 are right; their SAIDI figures are not. Two 2026 days do not belong, one has the wrong date, one is missing. |
| N-05 | Board | 2025 SAIDI within 1.0% of the Annual Report | RC2 against the adopted report, then both against the source | 225.37 incl. and 126.77 excl. MED (as adopted) | 225.55 and 126.94 | Met |   | Met as written, but DO NOT RELY ON IT. The report and RC2 share defect D-01. The right figures are 195.92 and 118.23. After D-01 is corrected N-05 fails until the report is restated. See sheet 2025 report. |
| N-06 | District managers, E. Dean | District SAIDI and SAIFI, ranked by increase, each district as operated at the time | Recalculated with the district in force on the day of each outage | 1 Puckett +11.43; 2 Crystal Springs +8.39; 3 Raleigh -1.67; 4 Mendenhall -3.72; 5 Florence -10.82 | 1 Florence +11.26; 2 Raleigh +4.52; 3 Crystal Springs -1.37; 4 Mendenhall -32.74; 5 Puckett -36.86 | Not met | D-01, D-02, D-03, D-11 | RC2 ranks first the district that improved most. Puckett's first place depends on one planned job (P4 Districts, block E). |
| N-07 | Board, E. Dean | District figures reconcile to the system | Member-weighted average of the five districts against the system line | 58.56 (RC2 system line); 61.96 on right figures | 58.56 | Met | D-12 | They reconcile as a weighted average. They are not meant to add. CR-08 rests on a misunderstanding. |
| N-08 | E. Dean | Share of member-minutes by dictionary cause group | Recalculated with the dictionary groups | Vegetation 36.7% (2026), 32.1% (2025) | 23.0%, 15.4% | Not met | D-04, D-01, D-02 | Unknown / other should be 3.7% and 6.4%, not 13.5% and 22.2%. |
| N-09 | E. Dean | Ten feeders with the most vegetation member-minutes, 36 months, by physical line | Recalculated by line\_id, June 2023 to May 2026; number in use today | 42-2, 31-4, 53-3, 31-2, 42-3, 42-1, 41-6, 22-1, 31-1, 21-2 | 31-4, 42-2, 31-1, 51-1, 42-1, 21-4, 21-2, 13-4, 43-1, 51-2 | Not met | D-01, D-02, D-04, D-05 | Four of ten feeders are wrong, no rank is right, and 13-4 is a retired number (now 53-3). |
| N-10 | K. Black | MAIFI by district and system, 12 months | Source checked against the data dictionary; RC2 count reproduced from the OMS | Cannot be calculated from this package: needs the SCADA historian | 0.071 | Not met | D-06, D-08, D-03 | The OMS does not receive trip and reclose operations. 0.071 must not be published. |
| N-11 | Board, D. Novak | As-of date and number of unverified events, page 1 | Page inspected; status counted in the extract | May 31, 2026; 11 events | May 31, 2026; no count | Not met | D-10 | The as-of date is present. |
| N-12 | All | Sustained events and members served by month and district | All 102 counts and 102 member figures checked | April 2026: 156. May 2026: 236 | 220. 175 | Not met | D-02, D-03, D-08 | Members served are right in all 17 months. 51 of 102 event counts are out of tolerance. |
| N-13 | E. Dean | Open the list of events behind a figure | Not in the package (print of the pages) | - | - | Not tested |   | ST-12 reports it seen working in Development June 2. That is the developer's own statement. |
| N-14 | All | Refresh by 6:00 a.m. on the third working day, no manual steps | Not in the package | - | Generated Friday, June 5, 05:12 | Not tested |   | June 5 was the fifth working day. This may only reflect the release build. To be observed over one month-end. |
| N-15 | District managers | Page security by role | Not in the package | - | - | Not tested |   | Needs test accounts for a district manager and a Director. |
| N-16 | M. Hayes | One letter sheet for each page | RC2 workbook converted to PDF: page size and count read | 8 sheets, letter | 8 sheets, letter, landscape | Met |   | Tested on the workbook print, not on the live pages. |

**Sheet: Test cases**

| Test cases: expected figure against RC2 figure |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Expected figures are live links to the calculation sheets. Tolerances from section 4: 1.0 percent; 1.0 percentage point for a share; exact for a date, rank, status, feeder number or district. |   |   |   |   |   |   |   |   |   |
| Test | Need | Page | What is tested | Expected | RC2 | RC2 vs expected | Tolerance | Result | Defects |
| T-01 | N-01 | 1 | System SAIDI 2026 through May, excl. MED | 61.9594 | 58.56 | -0.0549 | 1.0% | Out of tolerance | D-01, D-02 |
| T-02 | N-01 | 1 | Cumulative limit through May | 60 | 60 |   | exact | Within |   |
| T-03 | N-01 | 1 | Margin to limit | -1.9594 | 1.44 | -1.7349 | 1.0% | Out of tolerance | D-01, D-02 |
| T-04 | N-01 | 1 | Status | OVER LIMIT | WITHIN LIMIT |   | exact | Out of tolerance | D-01, D-02 |
| T-05 | N-02 | 1 | System SAIDI Jan-May 2025, excl. MED | 57.7861 | 62.85 | 0.0876 | 1.0% | Out of tolerance | D-01 |
| T-06 | N-02 | 1 | Change in SAIDI on last year (sign) | 4.1734 | -4.29 | -2.0279 | 1.0% | Out of tolerance | D-01, D-02 |
| T-07 | N-02 | 1 | Trend statement | worse | better |   | exact | Out of tolerance | D-01, D-02 |
| T-08 | N-02 | 1 | System SAIDI 2026 through May, incl. MED | 143.166 | 188.06 | 0.3136 | 1.0% | Out of tolerance | D-01 |
| T-09 | N-02 | 1 | System SAIDI Jan-May 2025, incl. MED | 106.03 | 128.02 | 0.2074 | 1.0% | Out of tolerance | D-01 |
| T-10 | N-02 | 1 | SAIFI 2026 through May, excl. MED | 0.7717 | 0.731 | -0.0528 | 1.0% | Out of tolerance | D-01, D-02, D-08 |
| T-11 | N-02 | 1 | SAIFI Jan-May 2025, excl. MED | 0.7322 | 0.754 | 0.0298 | 1.0% | Out of tolerance | D-08 |
| T-12 | N-02 | 1 | CAIDI 2026 through May, excl. MED | 80.2881 | 80.4 | 0.0014 | 1.0% | Within | D-09 (errors offset) |
| T-13 | N-02 | 1 | CAIDI Jan-May 2025, excl. MED | 78.9241 | 84.2 | 0.0668 | 1.0% | Out of tolerance | D-01, D-09 |
| T-14 | N-02 | 2 | April 2026 SAIDI incl. MED | 24.2647 | 51.58 | 1.1257 | 1.0% | Out of tolerance | D-01, D-02 |
| T-15 | N-02 | 2 | April 2026 SAIDI excl. MED | 24.2647 | 14.18 | -0.4156 | 1.0% | Out of tolerance | D-01, D-02 |
| T-16 | N-02 | 2 | May 2026 SAIDI incl. MED | 34.0204 | 21.24 | -0.3757 | 1.0% | Out of tolerance | D-01, D-02 |
| T-17 | N-02 | 2 | May 2026 SAIDI excl. MED | 9.4839 | 21.24 | 1.2396 | 1.0% | Out of tolerance | D-01, D-02 |
| T-18 | N-02 | 2 | Calendar 2025 SAIDI excl. MED | 118.232 | 126.94 | 0.0737 | 1.0% | Out of tolerance | D-01 |
| T-19 | N-02 | 2 | Calendar 2025 SAIDI incl. MED | 195.921 | 225.55 | 0.1512 | 1.0% | Out of tolerance | D-01 |
| T-20 | N-02 | 2 | Calendar 2025 SAIFI excl. MED | 1.4423 | 1.477 | 0.0241 | 1.0% | Out of tolerance | D-08 |
| T-21 | N-02 | 2 | Figures on page 2 out of tolerance (of 160) | 0 | 110 |   | none out | Out of tolerance | D-01, D-02, D-08, D-09 |
| T-22 | N-03 | 3 | Threshold 2023 | 7.9406 | 8.098 | 0.0198 | 1.0% | Out of tolerance | D-01, D-07 |
| T-23 | N-03 | 3 | Threshold 2024 | 7.5427 | 7.911 | 0.0488 | 1.0% | Out of tolerance | D-01, D-07 |
| T-24 | N-03 | 3 | Threshold 2025 | 7.3574 | 7.092 | -0.0361 | 1.0% | Out of tolerance | D-01, D-07 |
| T-25 | N-03 | 3 | Threshold 2026 | 6.7166 | 7.177 | 0.0686 | 1.0% | Out of tolerance | D-01, D-07 |
| T-26 | N-04 | 3 | Number of major event days in 2026 | 3 | 4 |   | exact | Out of tolerance | D-01, D-02 |
| T-27 | N-04 | 3 | March 11, 2026 is a major event day | No | Yes |   | exact | Out of tolerance | D-01 |
| T-28 | N-04 | 3 | April 18, 2026 is a major event day | No | Yes |   | exact | Out of tolerance | D-01 |
| T-29 | N-04 | 3 | April 30, 2026 is a major event day | No | Yes |   | exact | Out of tolerance | D-02 |
| T-30 | N-04 | 3 | May 1, 2026 is a major event day | Yes | No |   | exact | Out of tolerance | D-02 |
| T-31 | N-04 | 3 | May 21, 2026 is a major event day | Yes | No |   | exact | Out of tolerance | D-01 |
| T-32 | N-04 | 3 | SAIDI on January 25, 2026 | 56.6886 | 78.893 | 0.3917 | 1.0% | Out of tolerance | D-01 |
| T-33 | N-05 | 2 | 2025 SAIDI incl. MED against the Annual Report as adopted | 225.37 | 225.55 | 0.0008 | 1.0% | Within | Passes; both share D-01 |
| T-34 | N-05 | 2 | 2025 SAIDI excl. MED against the Annual Report as adopted | 126.77 | 126.94 | 0.0013 | 1.0% | Within | Passes; both share D-01 |
| T-35 | N-06 | 4 | Crystal Springs: change in SAIDI, minutes | 8.3909 | -1.37 | -1.1633 | 1.0% | Out of tolerance | D-01, D-02, D-03 |
| T-36 | N-06 | 4 | Florence: change in SAIDI, minutes | -10.8173 | 11.26 | -2.0409 | 1.0% | Out of tolerance | D-01, D-02, D-03 |
| T-37 | N-06 | 4 | Mendenhall: change in SAIDI, minutes | -3.7208 | -32.74 | 7.7992 | 1.0% | Out of tolerance | D-01, D-02, D-03 |
| T-38 | N-06 | 4 | Puckett: change in SAIDI, minutes | 11.4288 | -36.86 | -4.2252 | 1.0% | Out of tolerance | D-01, D-02, D-03 |
| T-39 | N-06 | 4 | Raleigh: change in SAIDI, minutes | -1.6721 | 4.52 | -3.7031 | 1.0% | Out of tolerance | D-01, D-02, D-03 |
| T-40 | N-06 | 4 | Crystal Springs: rank by increase | 2 | 3 |   | exact | Out of tolerance | D-01, D-02, D-03 |
| T-41 | N-06 | 4 | Florence: rank by increase | 5 | 1 |   | exact | Out of tolerance | D-01, D-02, D-03 |
| T-42 | N-06 | 4 | Mendenhall: rank by increase | 4 | 4 |   | exact | Within | D-01, D-02, D-03 |
| T-43 | N-06 | 4 | Puckett: rank by increase | 1 | 5 |   | exact | Out of tolerance | D-01, D-02, D-03 |
| T-44 | N-06 | 4 | Raleigh: rank by increase | 3 | 2 |   | exact | Out of tolerance | D-01, D-02, D-03 |
| T-45 | N-07 | 4 | Member-weighted district SAIDI equals the printed system SAIDI, 2026 | 58.5592 | 58.56 | 0 | 1.0% | Within |   |
| T-46 | N-08 | 5 | Vegetation share, 2026 Jan-May | 0.3667 | 0.2297 | -0.137 | 1.0 point | Out of tolerance | D-04, D-01, D-02 |
| T-47 | N-08 | 5 | Unknown / other share, 2026 Jan-May | 0.0368 | 0.1347 | 0.0979 | 1.0 point | Out of tolerance | D-04 |
| T-48 | N-08 | 5 | Vegetation share, 2025 | 0.3209 | 0.154 | -0.1669 | 1.0 point | Out of tolerance | D-04 |
| T-49 | N-08 | 5 | Unknown / other share, 2025 | 0.0638 | 0.2216 | 0.1578 | 1.0 point | Out of tolerance | D-04 |
| T-50 | N-09 | 6 | Feeder at rank 1 | 42-2 | 31-4 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-51 | N-09 | 6 | Feeder at rank 2 | 31-4 | 42-2 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-52 | N-09 | 6 | Feeder at rank 3 | 53-3 | 31-1 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-53 | N-09 | 6 | Feeder at rank 4 | 31-2 | 51-1 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-54 | N-09 | 6 | Feeder at rank 5 | 42-3 | 42-1 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-55 | N-09 | 6 | Feeder at rank 6 | 42-1 | 21-4 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-56 | N-09 | 6 | Feeder at rank 7 | 41-6 | 21-2 |   | exact | Out of tolerance | D-04, D-05, D-01 |
| T-57 | N-09 | 6 | Feeder at rank 8 | 22-1 | 13-4 |   | exact | Out of tolerance | D-04, D-05, D-01 |

… (10 more rows in the original file)

**Sheet: Defect log**

| Defect log for release candidate 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All defects are open. The code was not supplied: each cause is inferred, and confirmed by reproducing the RC2 pages with that error in place (sheet Cause evidence). |   |   |   |   |   |   |   |   |   |   |   |
| ID | Severity | Pages | Needs | Defect | Cause (inferred) | How it was established | Effect on the figures | Effect on the user or decision | Correction required | Retest: what RC3 must show (same June 5 extract) | Status, owner, target |
| D-01 | S1 | 1-6 | N-01, N-02, N-03, N-04, N-06, N-08, N-09 | Restoration in stages is ignored. Every member on an event is counted until the last one is back. | Member-minutes = members\_out x (time\_restored\_utc - time\_off\_utc). The file oms\_restoration\_steps is not read. | Release notes: "worked out event by event from the OMS members and times". All SAIDI figures on RC2 pages 1 to 6 are reproduced only when the step file is left out. 614 of the 18,288 events used have stage rows; 65 of them are in January to May 2026. | SAIDI too high wherever a large event was restored in stages. 2026 to May incl. MED: 188.06 against 143.17 (+31%). Calendar 2025: 225.55 against 195.92 incl., 126.94 against 118.23 excl. MED. March 11 and April 18, 2026 pass the threshold only because of this error (13.25 and 12.69 against 6.24 and … | Board limit: with D-02 it turns OVER LIMIT into WITHIN LIMIT (\$640,000). Crew: changes the size and order of the district changes. 2025 comparison is overstated. | For an event with rows in oms\_restoration\_steps: member-minutes = sum over stages of members\_restored x (stage time\_restored\_utc - time\_off\_utc). For an event with no rows: members\_out x (time\_restored\_utc - time\_off\_utc). Use this everywhere: daily SAIDI, threshold, system, district, cause, … | January 25, 2026 = 56.689. 2026 to May incl. MED = 143.17. March 11 and April 18 are not major event days. NOTE: self-test ST-05 will then fail against the 2025 Annual Report as adopted (-13.1% and -6.7%). That is expected. The Annual Report has the same error. Do not adjust RC3 to match it. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-02 | S1 | 1-6, 8 | N-01, N-02, N-03, N-04, N-06, N-12 | Local time is one hour early during daylight time. | UTC is converted with a fixed offset of six hours (CST) all year. Daylight time (UTC-5) is not applied. | RC2 dates the May 1 storm April 30. Month counts on pages 2 and 8 (April 220, May 175) are reproduced only with UTC-6. On the Jackson clock they are 156 and 236 (158 and 237 before D-08). | Events between midnight and 1:00 a.m. in daylight time fall on the day before. 196 used events change day and 67 change month (2020-2026). 62 of the 95 sustained events of May 1 move to April 30, and the major event day moves with them.  April incl. MED 51.58 against 24.26; May incl. MED 21.24 … | Board limit: correcting this alone gives 60.45, over the limit. Page 3 gives the Reliability Engineer a wrong date for the annual filing. | Convert with the time zone America/Chicago (or "Central Standard Time" with daylight rules in SQL Server), not a fixed offset. Assign day and month after conversion. Apply to both time fields. | April 2026 = 156 sustained events, May 2026 = 236. Event 26-01405 (2026-05-01 05:04 UTC) starts May 1, 12:04 a.m., not April 30, 11:04 p.m. The major event day is May 1, 2026 with 17.636, not April 30. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-03 | S1 | 4, 7, 8 | N-06, N-07, N-12 | Past outages are charged to today's district. | The district is taken from the current row of the feeder reference for the line, not the row in force on the day of the outage. Members served are still taken by the district of the day, so top and bottom of the fraction do not match. | RC2 page 4 is reproduced only when lines L110 to L113 (now 53-1 to 53-4) are counted in Puckett before October 1, 2025. Page 6 prints Steen Creek 13-4 with district Puckett. | January to May 2025: Florence 25.17 against 41.35; Puckett 110.85 against 68.95. Florence shows +11.26 and rank 1; the right figures are -10.82 and rank 5. Puckett shows -36.86 and rank 5; the right figures are +11.43 and rank 1. Calendar 2025 Florence 65.27 against 96.27, Puckett 193.08 against … | Crew: RC2 sends the July 6 crew to Florence, the district that improved most. CR-02, which asked for this treatment of history, was declined on March 24. | Join events to feeder\_reference on feeder\_id AND event date between effective\_from and effective\_to (blank = open). Take district from that row. Apply to pages 4, 7 and 8. | Page 4 changes: Puckett +11.43, Crystal Springs +8.39, Raleigh -1.67, Mendenhall -3.72, Florence -10.82, ranked 1 to 5 in that order. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-04 | S1 | 5, 6 | N-08, N-09 | Trees that fall into the line are not counted as vegetation. | The cause lookup came from the old spreadsheet and predates OMS version 7. It has no entry for VEG-F, which drops to Unknown / other. | Release notes: "a lookup table carried over from the old spreadsheet". RC2 shares and feeder totals are reproduced only with VEG-F in Unknown / other. 1,170 used events since November 13, 2023 carry the code. | 2026 to May: Vegetation 23.0% against 36.7%; Unknown / other 13.5% against 3.7%. Calendar 2025: Vegetation 15.4% against 32.1%; Unknown / other 22.2% against 6.4%. This error alone puts four wrong lines in the top ten. | Trimming contract (\$1.9 million): the list misses lines whose trouble is trees falling in. Vegetation is the largest cause group; on the 2025 figures RC2 makes it look like the fourth. | Load the cause table from section 4 of the OMS data dictionary 7.2 (13 codes, 8 groups). TREE, VEG-G and VEG-F = Vegetation. Make the load fail, not default to Unknown, when a code has no group. | Page 5 vegetation share: 36.7% (2026 to May), 32.1% (2025). Unknown / other: 3.7% and 6.4%. Only code UNK in that group. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-05 | S1 | 6 | N-09 | Feeder history is cut where a feeder was renumbered. | Member-minutes are added by feeder\_id, not line\_id, and the number printed is the one on the event, not the one in use today. | RC2 page 6 totals are reproduced by feeder number. Rank 8 is printed as 13-4, a number retired on September 30, 2025. Release note ST-08 checks "by feeder number". | Five lines are affected: L110 to L113 (13-2 to 13-5, now 53-1 to 53-4) and L132 (41-3, now 41-6). Line L112 belongs at rank 3 with 449,439 member-minutes; RC2 has rank 8 and 156,987. Line L132 belongs at rank 7 and is missing. | Trimming contract: with D-01 and D-04, four of the ten feeders are wrong. RC2 lists 51-1, 21-4, 43-1 and 51-2; it should list 31-2, 42-3, 41-6 and 22-1. A crew sent to "13-4" would look for a feeder that no longer has that number. | Join events to feeder\_reference on feeder\_id and date, sum by line\_id, then print the feeder\_id, substation and district of the row with blank effective\_to (CR-04). | Top ten in order: 42-2, 31-4, 53-3, 31-2, 42-3, 42-1, 41-6, 22-1, 31-1, 21-2. First 567,972; tenth 280,868. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-06 | S1 | 7 | N-10 | The momentary page does not measure momentary interruptions. | Page 7 counts short events in the OMS export. Trip and reclose operations that restore service on their own are in the SCADA historian and never reach the OMS. AMI meters report only after 180 seconds. | OMS data dictionary, section 1. ST-09 compared the page with the same OMS file, so it could not show the gap. | MAIFI of 0.071 has no meaning. It counts 32 events in a year for the whole system. The right figure cannot be calculated from this package. The page also leaves out events of exactly five minutes (46 against 32; see D-08) and uses today's districts (D-03). | Member Services would tell members they see a blink "once in fourteen years" (newsletter at the printer June 22) and would choose districts for the 2027 recloser study on 32 events. | Take page 7 out of the scorecard until breaker and recloser operations from the SCADA historian, with the members behind each device, are loaded. Then MAIFI = members on momentary operations / average members. State how multiple reclose shots within five minutes are counted (IEEE 1366 separates … | Page 7 withdrawn, or built on the historian and checked against a sample of breaker counters. 0.071 and 0.095 are both wrong answers. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-07 | S2 | 3 (feeds 1-6) | N-03, N-04 | The major event day threshold uses the wrong five years. | T\_MED for a year is taken from the sixty months ending with the latest data in that same year. The standard uses the five full years before the year, fixed for the year. | All four RC2 thresholds are reproduced to three decimals on that window (2026: June 1, 2021 to May 31, 2026). RC2 prints 7.092 for 2025; the Annual Report has 7.92. | 2023: 8.098 against 7.941. 2024: 7.911 against 7.543. 2025: 7.092 against 7.357. 2026: 7.177 against 6.717 (includes D-01). The 2026 threshold would change every month. | No decision turns on it today: with all else right, the same days qualify. It is close, though. May 21 is 6.900 against 6.717. | For year Y use daily SAIDI from January 1 of Y-5 to December 31 of Y-1, not earlier than January 1, 2020. Leave out days with zero SAIDI. T = exp(mean + 2.5 x sample standard deviation) of the natural logs. Hold T fixed for the whole of year Y. | 7.941 (2023), 7.543 (2024), 7.357 (2025), 6.717 (2026). Days used: 1,058, 1,416, 1,768, 1,761. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-08 | S2 | 1-8 | N-02, N-03, N-06, N-10, N-12 | Events of exactly five minutes are counted as sustained. | The test is "five minutes or longer". IEEE 1366 counts an interruption as sustained when it lasts longer than five minutes. | Month counts on page 2 are reproduced only with five-minute events included. 139 used events last exactly five minutes; 25 of them fall in January 2025 to May 2026. | SAIFI is too high: January to May 2025 0.754 against 0.732 (+3.0%); calendar 2025 1.477 against 1.442 (+2.4%). Left in alone, 2026 to May would be 0.783 against 0.772 (+1.5%). SAIDI moves by 0.1%. | No decision turns on it. SAIFI does not agree with the Annual Report (1.442). | Sustained: duration &gt; 5 minutes. Momentary: duration &lt;= 5 minutes. Times are to the minute. | Sustained events: 1,147 for January to May 2026; 1,291 for January to May 2025; 2,577 for calendar 2025. SAIFI 2025 excl. MED = 1.442, the same as the Annual Report. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-09 | S2 | 1, 2, 4 | N-02 | CAIDI for a period is the average of the monthly CAIDIs. | The year-to-date and year rows average the month rows. CAIDI for a period is its member-minutes divided by its members interrupted. | (73.3 + 67.9 + 87.1 + 89.8 + 83.7) / 5 = 80.4, as printed. On the same page SAIDI / SAIFI = 58.56 / 0.731 = 80.1. The same holds for all six period figures. ST-04 tested month rows only. | On RC2's own data: 2026 to May incl. 108.4 against 112.5; 2025 to May incl. 92.2 against 100.4; 2025 incl. 92.7 against 97.1; 2025 excl. 88.6 against 86.0. CAIDI 2026 excl. (80.4) is within tolerance only because errors offset. The five district rows on page 4 are calculated properly. | No decision turns on it. CAIDI does not equal SAIDI / SAIFI in the total rows, which a Director can see. | In period rows: CAIDI = sum of member-minutes / sum of members interrupted. Page 1, page 2 (three period rows) and the System row of page 4. | 2026 to May: 86.2 incl., 80.3 excl. 2025 to May: 84.6 and 78.9. Calendar 2025: 85.6 and 82.0. In every row CAIDI = SAIDI / SAIFI. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-10 | S2 | 1 | N-11 | The number of events not yet verified is missing. | Not built. CR-07 was approved May 5 and is in version 2.1. | Page 1 shows the as-of date and the extract time but no count. The release notes do not mention it. | The extract holds 11 UNVERIFIED events, all from May 21 to 31, 2026. They carry 0.34 minutes of the year to date. | Directors cannot see how provisional the figure is. With them left out the year to date is 61.62, still over the limit. | Add a line to page 1: "Events not yet verified by dispatch", the count of status UNVERIFIED in the extract. Suggested: also their share of year-to-date SAIDI. | 11. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-11 | S3 | 4 | N-06 | District changes are taken from rounded figures. | Change = rounded 2026 - rounded 2025. | Crystal Springs prints -1.37 (unrounded -1.36); Florence prints +11.26 (unrounded +11.25). | 0.01 minute. | None today. A tie in rank could be decided by rounding. | Calculate change and rank from unrounded figures; round for display only. | Puckett +11.43, Crystal Springs +8.39. | Open. N. Gonzales. RC3, not before June 29, 2026 |
| D-12 | S3 | 4 | N-07 | Page 4 does not say how the districts reconcile to the system. | Presentation. The figures do reconcile, but as a member-weighted average, not a sum. Nothing on the page says so. | Sum of district SAIDI x average members / system members = 58.56, as printed. KI-1 and CR-08 show that readers expect a sum. | None. | Readers take the plain sum (286.89) for an error. | Do NOT scale the districts (KI-1). Add one line: "The system figure is the average of the districts weighted by members served." If Ms. Hawkins approves, add the column "Minutes of the system figure" = district member-minutes / system average members. | If approved, 2026: 15.42 + 4.87 + 12.15 + 17.56 + 11.97 = 61.96 (rounded parts add to 61.97). | Open. N. Gonzales. RC3, not before June 29, 2026 |
| Notes for the developer |   |   |   |   |   |   |   |   |   |   |   |
| 1. Build and test RC3 first on the extract of June 5, 2026 04:30, so that the figures above can be compared. Then refresh. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Correct all S1 and S2 defects in one build. They interact: fixing one at a time changes which days are major event days. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Known item KI-1 (scale the districts) and KI-2 (add MERGED records) are NOT to be built unless Ms. Hawkins approves CR-08 or CR-09. The tester recommends declining both. |   |   |   |   |   |   |   |   |   |   |   |
| 4. ST-05 can no longer be the test of calendar 2025. Use 195.92 incl. and 118.23 excl. MED until the Annual Report is restated. |   |   |   |   |   |   |   |   |   |   |   |
| 5. Drill-through (N-13), refresh (N-14) and page security (N-15) were not in this package. Provide access to a working copy with RC3 so that they can be tested. The RC2 page was generated on the fifth working day of June, not the third. |   |   |   |   |   |   |   |   |   |   |   |
| Expected values for RC3 (live links to the calculation sheets) |   |   |   |   |   |   |   |   |   |   |   |
| Page |   |   |   | Figure | Expected | RC2 |   |   |   |   |   |
| 1 |   |   |   | SAIDI 2026 to May, excl. MED | 61.9594 | 58.56 |   |   |   |   |   |
| 1 |   |   |   | SAIDI 2025 to May, excl. MED | 57.7861 | 62.85 |   |   |   |   |   |
| 1 |   |   |   | SAIFI 2026 / 2025 to May, excl. MED | 0.772 / 0.732 | 0.731 / 0.754 |   |   |   |   |   |
| 1 |   |   |   | SAIDI 2026 / 2025 to May, incl. MED | 143.17 / 106.03 | 188.06 / 128.02 |   |   |   |   |   |
| 1 |   |   |   | Margin and status | -1.96, OVER LIMIT | 1.44, WITHIN LIMIT |   |   |   |   |   |
| 3 |   |   |   | Major event days 2026 | January 25 (56.689), May 1 (17.636), May 21 (6.900) | January 25, March 11, April 18, April 30 |   |   |   |   |   |
| 4 |   |   |   | Crystal Springs: SAIDI 2026, 2025, change, rank | 65.84, 57.45, +8.39, 2 | 57.94, 59.31, -1.37, 3 |   |   |   |   |   |
| 4 |   |   |   | Florence: SAIDI 2026, 2025, change, rank | 30.53, 41.35, -10.82, 5 | 36.43, 25.17, +11.26, 1 |   |   |   |   |   |
| 4 |   |   |   | Mendenhall: SAIDI 2026, 2025, change, rank | 63.13, 66.85, -3.72, 4 | 49.35, 82.09, -32.74, 4 |   |   |   |   |   |
| 4 |   |   |   | Puckett: SAIDI 2026, 2025, change, rank | 80.38, 68.95, +11.43, 1 | 73.99, 110.85, -36.86, 5 |   |   |   |   |   |
| 4 |   |   |   | Raleigh: SAIDI 2026, 2025, change, rank | 61.21, 62.88, -1.67, 3 | 69.18, 64.66, +4.52, 2 |   |   |   |   |   |
| 5 |   |   |   | Vegetation: share 2026 to May, 2025 | 36.7%, 32.1% | 23.0%, 15.4% |   |   |   |   |   |
| 5 |   |   |   | Weather: share 2026 to May, 2025 | 26.8%, 16.4% | 22.5%, 16.2% |   |   |   |   |   |
| 5 |   |   |   | Equipment: share 2026 to May, 2025 | 10.2%, 22.3% | 14.0%, 23.4% |   |   |   |   |   |
| 5 |   |   |   | Animal: share 2026 to May, 2025 | 9.7%, 12.1% | 13.3%, 12.6% |   |   |   |   |   |
| 5 |   |   |   | Planned: share 2026 to May, 2025 | 10.4%, 8.6% | 11.0%, 8.2% |   |   |   |   |   |
| 5 |   |   |   | Public / vehicle: share 2026 to May, 2025 | 1.8%, 1.3% | 1.9%, 1.2% |   |   |   |   |   |
| 5 |   |   |   | Power supplier: share 2026 to May, 2025 | 0.8%, 0.9% | 0.8%, 0.9% |   |   |   |   |   |
| 5 |   |   |   | Unknown / other: share 2026 to May, 2025 | 3.7%, 6.4% | 13.5%, 22.2% |   |   |   |   |   |
| 6 |   |   |   | Rank 1: feeder, member-minutes | 42-2, 567,972 | 31-4, 513,312 |   |   |   |   |   |
| 6 |   |   |   | Rank 2: feeder, member-minutes | 31-4, 532,726 | 42-2, 392,728 |   |   |   |   |   |
| 6 |   |   |   | Rank 3: feeder, member-minutes | 53-3, 449,439 | 31-1, 216,710 |   |   |   |   |   |
| 6 |   |   |   | Rank 4: feeder, member-minutes | 31-2, 436,609 | 51-1, 211,142 |   |   |   |   |   |
| 6 |   |   |   | Rank 5: feeder, member-minutes | 42-3, 358,524 | 42-1, 203,687 |   |   |   |   |   |
| 6 |   |   |   | Rank 6: feeder, member-minutes | 42-1, 338,265 | 21-4, 166,361 |   |   |   |   |   |
| 6 |   |   |   | Rank 7: feeder, member-minutes | 41-6, 299,482 | 21-2, 162,637 |   |   |   |   |   |
| 6 |   |   |   | Rank 8: feeder, member-minutes | 22-1, 292,816 | 13-4, 156,987 |   |   |   |   |   |
| 6 |   |   |   | Rank 9: feeder, member-minutes | 31-1, 281,384 | 43-1, 147,577 |   |   |   |   |   |
| 6 |   |   |   | Rank 10: feeder, member-minutes | 21-2, 280,868 | 51-2, 146,214 |   |   |   |   |   |
| Pages 2 and 8: every expected figure is on sheets P2 System (block A) and P8 Activity (block A). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cause evidence**

| How the causes were established |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| My calculation was re-run with the RC2 rules, then with one rule changed at a time. Set the switches on sheet Rules to repeat any run. |   |   |   |   |   |   |   |   |
| Run | 2026 threshold | 2026 major event days | SAIDI 2026 to May | SAIDI 2025 to May | Status | Largest increase, district | Vegetation share 2026 | Right lines in top ten |
| RC2 as delivered (all wrong rules together) | 7.1765 | 1/25, 3/11, 4/18, 4/30 | 58.5582 | 62.852 | within | Florence +11.25 | 0.2297 | 6 |
| Right rules | 6.7166 | 1/25, 5/1, 5/21 | 61.9594 | 57.7861 | OVER | Puckett +11.43 | 0.3667 | 10 |
| Right rules, but D-01 stage restoration as in RC2 | 7.2221 | 1/25, 3/11, 4/18, 5/1 | 60.3948 | 62.7292 | OVER | Crystal Springs +17.83 | 0.3236 | 10 |
| Right rules, but D-02 clock as in RC2 | 6.6831 | 1/25, 4/30, 5/21 | 61.1353 | 57.8012 | OVER | Puckett +14.88 | 0.3648 | 10 |
| Right rules, but D-03 district as in RC2 | 6.7166 | 1/25, 5/1, 5/21 | 61.9594 | 57.7861 | OVER | Crystal Springs +8.39 | 0.3667 | 10 |
| Right rules, but D-04 VEG-F as in RC2 | 6.7166 | 1/25, 5/1, 5/21 | 61.9594 | 57.7861 | OVER | Puckett +11.43 | 0.197 | 6 |
| Right rules, but D-05 line history as in RC2 | 6.7166 | 1/25, 5/1, 5/21 | 61.9594 | 57.7861 | OVER | Puckett +11.43 | 0.3667 | 9 |
| Right rules, but D-07 threshold window as in RC2 | 6.7411 | 1/25, 5/1, 5/21 | 61.9594 | 57.7861 | OVER | Puckett +11.43 | 0.3667 | 10 |
| Right rules, but D-08 five-minute boundary as in RC2 | 6.6315 | 1/25, 5/1, 5/21 | 62.0165 | 57.8937 | OVER | Puckett +11.19 | 0.3667 | 10 |
| RC2, with only D-01 stage restoration corrected | 6.621 | 1/25, 4/30, 5/21 | 61.1924 | 57.9089 | OVER | Florence +7.75 | 0.2221 | 5 |
| RC2, with only D-02 clock corrected | 7.228 | 1/25, 3/11, 4/18, 5/1 | 60.4518 | 62.8368 | OVER | Crystal Springs +17.74 | 0.1958 | 6 |
| RC2, with only D-03 district corrected | 7.1765 | 1/25, 3/11, 4/18, 4/30 | 58.5582 | 62.852 | within | Raleigh +4.52 | 0.2297 | 6 |
| RC2, with only D-04 VEG-F corrected | 7.1765 | 1/25, 3/11, 4/18, 4/30 | 58.5582 | 62.852 | within | Florence +11.25 | 0.3181 | 9 |
| RC2, with only D-05 line history corrected | 7.1765 | 1/25, 3/11, 4/18, 4/30 | 58.5582 | 62.852 | within | Florence +11.25 | 0.2297 | 7 |
| RC2, with only D-07 threshold window corrected | 7.0919 | 1/25, 3/11, 4/18, 4/30 | 58.5582 | 62.852 | within | Florence +11.25 | 0.2297 | 6 |
| RC2, with only D-08 five-minute boundary corrected | 7.2632 | 1/25, 3/11, 4/18, 4/30 | 58.5012 | 62.7444 | within | Florence +11.31 | 0.2298 | 6 |
| How to read this |   |   |   |   |   |   |   |   |
| 1. The first row reproduces RC2. With all seven errors in place my calculation returns every figure on pages 2 to 8 to the last printed digit, given also D-09 (average of monthly CAIDI) and page 7 limited to events under five minutes. |   |   |   |   |   |   |   |   |
| The only exceptions are two district changes on page 4 (-1.37 and +11.26), which RC2 takes from rounded figures (D-11). That is the evidence for the causes in the defect log. |   |   |   |   |   |   |   |   |
| 2. D-01 and D-02 together hide the breach of the limit. Correct either one alone and the year to date goes over 60.0. Leave either one in, with the rest right, and it is still over. |   |   |   |   |   |   |   |   |
| 3. D-03 puts Florence first. Correcting D-03 alone puts Raleigh first, which is still wrong. D-04 and D-05 account for the wrong feeders. |   |   |   |   |   |   |   |   |
| 4. Correcting one error at a time can make a page look worse or change who is ranked first. RC3 must carry all the corrections before any figure is used. |   |   |   |   |   |   |   |   |
| 5. These rows are stored results of separate runs. To repeat one, set the switches on sheet Rules and read P1 Summary, P3 MED, P4 Districts and P5 Causes. Put every switch back to 1. |   |   |   |   |   |   |   |   |

**Sheet: Change requests**

| Recommendation on the open change requests |   |   |   |   |
|---|---|---|---|---|
| CR-08 and CR-09. The decision rests with the Director of Business Intelligence and the sponsor. |   |   |   |   |
| CR | Request | Recommendation | Reason | What to do instead |
| CR-08 | Adjust the district SAIDI figures so that they add to the system figure (M. Hayes; KI-1) | DECLINE | Each district SAIDI is divided by that district's own members. Five averages do not add to the overall average, any more than five districts' average bills would. N-07 asks that they reconcile, and they do: weighted by members, RC2 gives 58.56. Scaling by 58.56 / 286.89 would print Puckett as 15.10 … | Add one line to page 4 that says how the figures reconcile (D-12). If Directors want parts that add, approve a new column, "Minutes of the system figure", shown below. This would be a new request. Directors see pages 1 to 3 only, so page 4 should not reach them in the packet. |
| CR-09 | Count MERGED outage records (J. Bishop; KI-2) | DECLINE | The members of a MERGED record are already in members\_out of the parent event (dictionary section 3). All 248 parents are in the extract, all CLOSED, and none has fewer members than its merged records together. Counting them would count 5,785 member interruptions twice (2020-2026). For January to … | Mr. Bishop's point is about work done, which is not what N-12 measures. If he needs it, he should raise a new request for a count of trouble calls handled by district, kept apart from the reliability indices. |
| CR-08: what scaling would print, and a column that does add (January to May 2026, excluding MED) |   |   |   |   |
|   | District | RC2 SAIDI | If scaled (KI-1), RC2 figures | Right SAIDI, and minutes of the system figure (these add) |
|   | Crystal Springs | 57.94 | 11.8267 | 65.84   and   15.42 |
|   | Florence | 36.43 | 7.4361 | 30.53   and   4.87 |
|   | Mendenhall | 49.35 | 10.0733 | 63.13   and   12.15 |
|   | Puckett | 73.99 | 15.1028 | 80.38   and   17.56 |
|   | Raleigh | 69.18 | 14.121 | 61.21   and   11.97 |
|   | System / sum | 286.89 | 58.56 | 61.96   and   61.96 |

**Sheet: Self-test review**

| Why the developer self-test did not find the defects |   |   |   |
|---|---|---|---|
| Release notes ST-01 to ST-12, re-performed where the package allows. |   |   |   |
| Test | Developer check | Re-performed? | What the result does and does not show |
| ST-01 | Events used equal CLOSED plus UNVERIFIED: 18,288 | Yes, agrees | Right. MERGED and CANCELLED are properly left out. |
| ST-02 | Every event has a feeder and a district | Yes, agrees | True, but it does not ask whether the district is the one in force that day. D-03 passes it. |
| ST-03 | District member-minutes add to the system | Yes, agrees | True with either district rule. Moving an outage from Florence to Puckett leaves the sum unchanged. D-03 passes it. |
| ST-04 | Month rows: CAIDI = SAIDI / SAIFI | Yes, agrees | Month rows only. The period rows fail the same test (D-09). |
| ST-05 | Calendar 2025 agrees with the Annual Report | Yes, agrees | Both leave out stage restoration. The test compares an error with the same error (D-01). |
| ST-06 | 2025 major event days are the three in the Annual Report | Yes, agrees | Dates agree. The thresholds do not: 7.092 on page 3, 7.92 in the report. This was not noted (D-07). No 2026 day was tested. |
| ST-07 | Cause shares add to 100%; no event without a group | Yes, agrees | A code with no entry goes to Unknown / other, so the test cannot fail. D-04 passes it. An Unknown share of 22% in 2025 was the signal. |
| ST-08 | Feeder page agrees with events by feeder number | Yes, agrees | It tests the rule N-09 and CR-04 replaced. D-05 passes it. |
| ST-09 | Momentary page agrees with the OMS: 32 and 32 | Yes, agrees | Compares the page with its own source. The source is the wrong one (D-06). |
| ST-10 | Members served agree with BL-220, 17 months | Yes, agrees | Right. |
| ST-11 | Pages fit one letter sheet each | Yes, agrees | Right. |
| ST-12 | Drill-through, refresh, security seen in Development | No | Not in the package. Not evidence for acceptance. |
| In short: the self-test compared RC2 with itself, or with a report that carries the same error. No test compared a figure with an independent calculation. |   |   |   |

**Sheet: Board statement**

| Reliability statement for the Board of Directors |   |   |   |
|---|---|---|---|
| Strong River Electric Power Association, Jackson, Mississippi. Meeting of June 25, 2026. |   |   |   |
| Data through May 31, 2026. DRAFT until checked by the Reliability Engineer. |   |   |   |
| 1. The year against the Board limit |   |   |   |
| January to May 2026 | Limit | Actual | Over by |
| SAIDI, minutes per member, excluding major event days | 60 | 61.9594 | 1.9594 |
| Status: OVER LIMIT |   |   |   |
| 2. Compared with last year |   |   |   |
|   | Jan-May 2026 | Jan-May 2025 | Year 2025\* |
| Excluding major event days |   |   |   |
| SAIDI (minutes per member) | 61.9594 | 57.7861 | 118.232 |
| SAIFI (interruptions per member) | 0.7717 | 0.7322 | 1.4423 |
| CAIDI (minutes per interruption) | 80.2881 | 78.9241 | 81.9767 |
| Including major event days |   |   |   |
| SAIDI (minutes per member) | 143.166 | 106.03 | 195.921 |
| SAIFI (interruptions per member) | 1.66 | 1.2535 | 2.2881 |
| CAIDI (minutes per interruption) | 86.247 | 84.5903 | 85.6277 |
| 3. 2026 by month |   |   |   |
| Month | SAIDI excl. major event days | SAIFI excl. major event days | SAIDI all days |
| January | 4.5565 | 0.0617 | 61.2451 |
| February | 12.4543 | 0.1991 | 12.4543 |
| March | 11.1905 | 0.1408 | 11.1905 |
| April | 24.2647 | 0.2431 | 24.2647 |
| May | 9.4839 | 0.1269 | 34.0204 |
| 4. Major event days since January 2025 |   |   |   |
| Day | SAIDI for the day | Threshold | Members interrupted |
| 2025-03-15 | 48.2558 | 7.3574 | 31234 |
| 2025-06-25 | 19.6198 | 7.3574 | 12009 |
| 2025-08-14 | 9.895 | 7.3574 | 7519 |
| 2026-01-25 | 56.6886 | 6.7166 | 39809 |
| 2026-05-01 | 17.6364 | 6.7166 | 8166 |
| 2026-05-21 | 6.9001 | 6.7166 | 5559 |
| \* The 2025 figures replace those adopted February 19, 2026 (225.37 and 126.77 minutes). That report counted every member on an outage until the last one was restored. These figures count each group to the time it was restored. SAIFI does not change. See the cover note. The 2025 limit was 122.0 … |   |   |   |
| SAIDI: minutes the average member was without power. SAIFI: sustained interruptions (longer than five minutes) for the average member. CAIDI: average length of an interruption. Major event days are set by IEEE Std 1366. |   |   |   |
| All causes count, planned work and loss of supply among them. One planned pole changeout, April 29, is 4.5 minutes of the 2026 figure. Dispatch has still to verify 11 events from late May; they are 0.3 minutes of it. |   |   |   |
| Monthly figures use members at the month-end and longer periods use the average, so months do not add exactly. |   |   |   |

**Sheet: Cover note draft**

- Draft cover note for the 2025 figures
- For Ms. Dean to edit and sign. Required by the bylaws because the Board statement changes figures adopted February 19, 2026.
- To the Board of Directors
- Change to the 2025 reliability figures
- On February 19, 2026 you adopted the 2025 Annual Reliability Report. It gave SAIDI for the year as 225.37 minutes per member, or 126.77 minutes without the three major event days, and said that the Board limit of 122.0 minutes was not met.
- The report counted every member on an outage until the last member was restored. When crews bring members back in stages, most are restored earlier. IEEE Std 1366 counts each group to its own restoration time, and our outage system records those times.
- On that basis 2025 SAIDI was 195.92 minutes, or 118.23 minutes without major event days. The limit of 122.0 minutes was met. The number of interruptions (SAIFI) and the three major event days do not change.
- The enclosed statement uses the corrected method for both years, so that 2026 and 2025 can be compared. The correction does not help 2026: the figure through May is 61.96 minutes against a limit of 60.0.
- The yearly figures were also carried to the 2025 Form 7 to the Rural Utilities Service. The Reliability Engineer is reviewing whether that filing must be corrected. \[Confirm before signing.\]
- \[Signature\]
- Evelyn Dean, Vice President, Engineering and Operations

**Sheet: Rules**

| Rules, switches and assumptions used in the calculation |   |   |   |   |
|---|---|---|---|---|
| Every switch at 1 gives the right figures. Setting a switch to 0 puts the RC2 behavior back. Leave all at 1 when finished. |   |   |   |   |
| Switches |   |   |   |   |
| Rule | Switch | 1 = right rule  /  0 = what RC2 does | Defect | Source |
| Member-minutes by stage | 1 | 1: each group of members counted to its own restoration time. 0: all members counted to the last restoration time. | D-01 | IEEE 1366; dictionary s.5 |
| Jackson clock | 1 | 1: UTC-5 in daylight time, UTC-6 otherwise. 0: UTC-6 all year. | D-02 | Appendix B item 1 |
| District as operated | 1 | 1: district of the feeder number at the time. 0: district of the line today. | D-03 | N-06, CR-02 |
| VEG-F is Vegetation | 1 | 1: Vegetation. 0: Unknown / other. | D-04 | Dictionary s.4 |
| Threshold window | 1 | 1: five full years before the year. 0: sixty months ending with the latest data in the year itself. | D-07 | IEEE 1366 (2.5 Beta) |
| Sustained boundary | 1 | 1: longer than five minutes. 0: five minutes or longer. | D-08 | IEEE 1366 |
| MERGED records left out | 1 | 1: left out. 0: counted, as CR-09 asks. | CR-09 | Dictionary s.3 |
| Check | OK | OK = all rules right. TEST = one or more RC2 rules in place; figures are not for use. |   |   |
| Daylight time in Jackson (UTC instants) |   |   |   |   |
| Year |   | Starts 2:00 a.m. CST = 08:00 UTC, second Sunday in March | Starts (UTC) | Ends (UTC) |
| 2020 |   | Ends 2:00 a.m. CDT = 07:00 UTC, first Sunday in November | 2020-03-08 08:00 | 2020-11-01 07:00 |
| 2021 |   |   | 2021-03-14 08:00 | 2021-11-07 07:00 |
| 2022 |   |   | 2022-03-13 08:00 | 2022-11-06 07:00 |
| 2023 |   |   | 2023-03-12 08:00 | 2023-11-05 07:00 |
| 2024 |   |   | 2024-03-10 08:00 | 2024-11-03 07:00 |
| 2025 |   |   | 2025-03-09 08:00 | 2025-11-02 07:00 |
| 2026 |   |   | 2026-03-08 08:00 | 2026-11-01 07:00 |
| Cause code to group |   |   |   |   |
| Cause code |   | Group |   |   |
| TREE |   | Vegetation |   |   |
| VEG-G |   | Vegetation |   |   |
| VEG-F |   | Vegetation |   |   |
| WIND |   | Weather |   |   |
| LTNG |   | Weather |   |   |
| EQUIP |   | Equipment |   |   |
| POLE |   | Equipment |   |   |
| OVLD |   | Equipment |   |   |
| ANIM |   | Animal |   |   |
| VEH |   | Public / vehicle |   |   |
| PLAN |   | Planned |   |   |
| PWRS |   | Power supplier |   |   |
| UNK |   | Unknown / other |   |   |
| Assumptions |   |   |   |   |
| A-1 | An interruption belongs wholly to the Jackson day on which it started, even if it ran past midnight (IEEE 1366 practice). |   |   |   |
| A-2 | Days with no sustained interruption are left out of the threshold calculation (the logarithm of zero does not exist). The Annual Report threshold of 7.92 is reproduced on the same basis. |   |   |   |
| A-3 | The standard deviation is the sample form (n-1). The population form gives 6.710 for 2026 in place of 6.717; no day changes. |   |   |   |
| A-4 | OMS history starts January 1, 2020, so the 2023 threshold rests on three years (2020-2022) and the 2024 threshold on four. From 2025 the full five years are available. |   |   |   |
| A-5 | UNVERIFIED events are used as they stand, as the release does. There are 11; one of them (26-01734, 5 minutes) is momentary. The other ten that count add 0.34 minutes to the 2026 figure outside major event days. |   |   |   |
| A-6 | An event with no rows in the step export was restored all at once (dictionary section 5). |   |   |   |
| A-7 | A time is exact to the minute, so "longer than five minutes" means six minutes or more. |   |   |   |
| A-8 | Feeder numbers are unique to a line and a period in the feeder reference. I checked that every event date falls inside the period of its feeder number; all 19,110 do. |   |   |   |
| A-9 | The RC2 workbook is taken as a faithful print of the pages. Nothing behind the pages could be examined. |   |   |   |

**Sheet: P1 Summary**

| Page 1: summary for the Board |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Right figures link to P2 System and P3 MED. |   |   |   |   |   |   |   |   |   |
| Year to date, January to May | Right 2026 | Right 2025 | Change | Change % | RC2 2026 | RC2 2025 | RC2 change | RC2 change % | Result |
| SAIDI excluding major event days | 61.9594 | 57.7861 | 4.1734 | 0.0722 | 58.56 | 62.85 | -4.29 | -0.0683 | Out: direction |
| SAIFI excluding major event days | 0.7717 | 0.7322 | 0.0395 | 0.054 | 0.731 | 0.754 | -0.023 | -0.0305 | Out: direction |
| CAIDI excluding major event days | 80.2881 | 78.9241 | 1.364 | 0.0173 | 80.4 | 84.2 | -3.8 | -0.0451 | Out: direction |
| SAIDI including major event days | 143.166 | 106.03 | 37.1357 | 0.3502 | 188.06 | 128.02 | 60.04 | 0.469 | Out |
| Limit and status | Right | RC2 | Result |   |   |   |   |   |   |
| 2026 cumulative limit through May (Appendix A) | 60 | 60 | Within |   |   |   |   |   |   |
| Actual through May, excluding major event days | 61.9594 | 58.56 | Out |   |   |   |   |   |   |
| Margin to limit (minus = over) | -1.9594 | 1.44 | Out |   |   |   |   |   |   |
| Status | OVER LIMIT | WITHIN LIMIT | Out |   |   |   |   |   |   |
| Major event days in 2026 to date | 3 | 4 | Out |   |   |   |   |   |   |
| Members served, May 31, 2026 | 60325 | 60325 | Within |   |   |   |   |   |   |
| Trend against same period of 2025 | worse | better | Out |   |   |   |   |   |   |
| Events not yet verified by dispatch | 11 | not shown | Out |   |   |   |   |   |   |
| As-of date of the data | May 31, 2026 | May 31, 2026 | Within |   |   |   |   |   |   |
| How firm is "over limit"? |   |   |   |   |   |   |   |   |   |
| Case | SAIDI 2026 | Against limit of 60.0 | Basis |   |   |   |   |   |   |
| Right figure | 61.9594 | Over by 1.96 | Rules as written |   |   |   |   |   |   |
| Leave out every UNVERIFIED event | 61.6151 | Over by 1.62 | Live |   |   |   |   |   |   |
| May 21 not a major event day | 68.8659 | Over by 8.87 | Live |   |   |   |   |   |   |
| Count all members to the last restoration (old method; its own threshold of 7.222) | 60.39 | Over by 0.39 | Run with sw\_stage = 0 |   |   |   |   |   |   |
| Leave out planned work, event 26-01372 only | 57.4697 | Within by 2.53 | Not allowed by Appendix B item 3; shown because one job is 4.49 minutes |   |   |   |   |   |   |

**Sheet: P2 System**

| Page 2: system indices by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAIDI = member-minutes / members served. SAIFI = members interrupted / members served. CAIDI = member-minutes / members interrupted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Right figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | From | To | Avg members | Sustained events | Members interrupted | Member-min incl MED | Member-min excl MED | Members int. excl MED | SAIDI incl | SAIFI incl | CAIDI incl | SAIDI excl | SAIFI excl | CAIDI excl |
| Jan 2025 | 2025-01-01 | 2025-01-01 | 59863 | 166 | 4601 | 410913 | 410913 | 4601 | 6.8642 | 0.0769 | 89.3095 | 6.8642 | 0.0769 | 89.3095 |
| Feb 2025 | 2025-02-01 | 2025-02-01 | 59891 | 142 | 7664 | 552241 | 552241 | 7664 | 9.2208 | 0.128 | 72.0565 | 9.2208 | 0.128 | 72.0565 |
| Mar 2025 | 2025-03-01 | 2025-03-01 | 59903 | 517 | 41257 | 3551537 | 660868 | 10023 | 59.2881 | 0.6887 | 86.0833 | 11.0323 | 0.1673 | 65.9351 |
| Apr 2025 | 2025-04-01 | 2025-04-01 | 59959 | 246 | 12165 | 972412 | 972412 | 12165 | 16.2179 | 0.2029 | 79.9352 | 16.2179 | 0.2029 | 79.9352 |
| May 2025 | 2025-05-01 | 2025-05-01 | 59972 | 220 | 9417 | 865968 | 865968 | 9417 | 14.4395 | 0.157 | 91.9579 | 14.4395 | 0.157 | 91.9579 |
| Jun 2025 | 2025-06-01 | 2025-06-01 | 60024 | 309 | 17047 | 1615169 | 437513 | 5038 | 26.9087 | 0.284 | 94.748 | 7.289 | 0.0839 | 86.8426 |
| Jul 2025 | 2025-07-01 | 2025-07-01 | 60032 | 231 | 8099 | 721568 | 721568 | 8099 | 12.0197 | 0.1349 | 89.0935 | 12.0197 | 0.1349 | 89.0935 |
| Aug 2025 | 2025-08-01 | 2025-08-01 | 60065 | 196 | 11971 | 1017213 | 422870 | 4452 | 16.9352 | 0.1993 | 84.9731 | 7.0402 | 0.0741 | 94.9843 |
| Sep 2025 | 2025-09-01 | 2025-09-01 | 60085 | 144 | 3353 | 358694 | 358694 | 3353 | 5.9698 | 0.0558 | 106.977 | 5.9698 | 0.0558 | 106.977 |
| Oct 2025 | 2025-10-01 | 2025-10-01 | 60128 | 127 | 4510 | 483844 | 483844 | 4510 | 8.0469 | 0.075 | 107.282 | 8.0469 | 0.075 | 107.282 |
| Nov 2025 | 2025-11-01 | 2025-11-01 | 60124 | 134 | 9247 | 680522 | 680522 | 9247 | 11.3186 | 0.1538 | 73.5938 | 11.3186 | 0.1538 | 73.5938 |
| Dec 2025 | 2025-12-01 | 2025-12-01 | 60163 | 145 | 7992 | 528574 | 528574 | 7992 | 8.7857 | 0.1328 | 66.1379 | 8.7857 | 0.1328 | 66.1379 |
| 2025 Jan - May | 2025-01-01 | 2025-05-01 | 59917.6 | 1291 | 75104 | 6353071 | 3462402 | 43870 | 106.03 | 1.2535 | 84.5903 | 57.7861 | 0.7322 | 78.9241 |
| 2025 year | 2025-01-01 | 2025-12-01 | 60017.4 | 2577 | 137323 | 11758655 | 7095987 | 86561 | 195.921 | 2.2881 | 85.6277 | 118.232 | 1.4423 | 81.9767 |
| Jan 2026 | 2026-01-01 | 2026-01-01 | 60226 | 494 | 43525 | 3688548 | 274419 | 3716 | 61.2451 | 0.7227 | 84.7455 | 4.5565 | 0.0617 | 73.848 |
| Feb 2026 | 2026-02-01 | 2026-02-01 | 60245 | 116 | 11997 | 750311 | 750311 | 11997 | 12.4543 | 0.1991 | 62.5416 | 12.4543 | 0.1991 | 62.5416 |
| Mar 2026 | 2026-03-01 | 2026-03-01 | 60252 | 145 | 8485 | 674251 | 674251 | 8485 | 11.1905 | 0.1408 | 79.4639 | 11.1905 | 0.1408 | 79.4639 |
| Apr 2026 | 2026-04-01 | 2026-04-01 | 60301 | 156 | 14660 | 1463186 | 1463186 | 14660 | 24.2647 | 0.2431 | 99.808 | 24.2647 | 0.2431 | 99.808 |
| May 2026 | 2026-05-01 | 2026-05-01 | 60325 | 236 | 21378 | 2052283 | 572115 | 7653 | 34.0204 | 0.3544 | 95.9998 | 9.4839 | 0.1269 | 74.757 |
| 2026 Jan - May | 2026-01-01 | 2026-05-01 | 60269.8 | 1147 | 100045 | 8628579 | 3734282 | 46511 | 143.166 | 1.66 | 86.247 | 61.9594 | 0.7717 | 80.2881 |
| B. RC2, as printed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | From | To | Avg members | Sustained events | Members interrupted | Member-min incl MED | Member-min excl MED | Members int. excl MED | SAIDI incl | SAIFI incl | CAIDI incl | SAIDI excl | SAIFI excl | CAIDI excl |
| Jan 2025 |   |   |   | 166 | 4601 |   |   |   | 7.17 | 0.077 | 93.3 | 7.17 | 0.077 | 93.3 |
| Feb 2025 |   |   |   | 144 | 7758 |   |   |   | 10.42 | 0.13 | 80.4 | 10.42 | 0.13 | 80.4 |
| Mar 2025 |   |   |   | 519 | 41624 |   |   |   | 77.66 | 0.695 | 111.8 | 12.47 | 0.173 | 71.9 |
| Apr 2025 |   |   |   | 249 | 12407 |   |   |   | 18.11 | 0.207 | 87.5 | 18.11 | 0.207 | 87.5 |
| May 2025 |   |   |   | 225 | 10011 |   |   |   | 14.67 | 0.167 | 87.9 | 14.67 | 0.167 | 87.9 |
| Jun 2025 |   |   |   | 309 | 17093 |   |   |   | 30.87 | 0.285 | 108.4 | 7.35 | 0.085 | 86.8 |
| Jul 2025 |   |   |   | 231 | 8099 |   |   |   | 12.15 | 0.135 | 90 | 12.15 | 0.135 | 90 |
| Aug 2025 |   |   |   | 198 | 12030 |   |   |   | 17.38 | 0.2 | 86.8 | 7.36 | 0.075 | 98.7 |
| Sep 2025 |   |   |   | 144 | 3353 |   |   |   | 6 | 0.056 | 107.6 | 6 | 0.056 | 107.6 |
| Oct 2025 |   |   |   | 129 | 4703 |   |   |   | 8.11 | 0.078 | 103.7 | 8.11 | 0.078 | 103.7 |
| Nov 2025 |   |   |   | 136 | 9417 |   |   |   | 13.94 | 0.157 | 89 | 13.94 | 0.157 | 89 |
| Dec 2025 |   |   |   | 146 | 8320 |   |   |   | 9.2 | 0.138 | 66.5 | 9.2 | 0.138 | 66.5 |
| 2025 Jan - May |   |   |   | 1303 | 76401 |   |   |   | 128.02 | 1.275 | 92.2 | 62.85 | 0.754 | 84.2 |
| 2025 year |   |   |   | 2596 | 139416 |   |   |   | 225.55 | 2.323 | 92.7 | 126.94 | 1.477 | 88.6 |
| Jan 2026 |   |   |   | 495 | 43554 |   |   |   | 83.45 | 0.723 | 115.4 | 4.56 | 0.062 | 73.3 |
| Feb 2026 |   |   |   | 117 | 12020 |   |   |   | 13.55 | 0.2 | 67.9 | 13.55 | 0.2 | 67.9 |
| Mar 2026 |   |   |   | 146 | 8523 |   |   |   | 18.27 | 0.141 | 129.1 | 5.01 | 0.058 | 87.1 |
| Apr 2026 |   |   |   | 220 | 21328 |   |   |   | 51.58 | 0.354 | 145.8 | 14.18 | 0.158 | 89.8 |
| May 2026 |   |   |   | 175 | 15308 |   |   |   | 21.24 | 0.254 | 83.7 | 21.24 | 0.254 | 83.7 |
| 2026 Jan - May |   |   |   | 1153 | 100733 |   |   |   | 188.06 | 1.671 | 108.4 | 58.56 | 0.731 | 80.4 |
| C. RC2 against the right figure (percent), and the number of figures out of tolerance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Out of 1% |   |   | Sustained events | Members interrupted |   |   |   | SAIDI incl | SAIFI incl | CAIDI incl | SAIDI excl | SAIFI excl | CAIDI excl |
| Jan 2025 | 4 |   |   | 0 | 0 |   |   |   | 0.0445 | 0.0018 | 0.0447 | 0.0445 | 0.0018 | 0.0447 |
| Feb 2025 | 8 |   |   | 0.0141 | 0.0123 |   |   |   | 0.1301 | 0.0159 | 0.1158 | 0.1301 | 0.0159 | 0.1158 |
| Mar 2025 | 5 |   |   | 0.0039 | 0.0089 |   |   |   | 0.3099 | 0.0091 | 0.2987 | 0.1303 | 0.0339 | 0.0905 |
| Apr 2025 | 8 |   |   | 0.0122 | 0.0199 |   |   |   | 0.1167 | 0.0203 | 0.0946 | 0.1167 | 0.0203 | 0.0946 |
| May 2025 | 8 |   |   | 0.0227 | 0.0631 |   |   |   | 0.016 | 0.0635 | -0.0441 | 0.016 | 0.0635 | -0.0441 |
| Jun 2025 | 3 |   |   | 0 | 0.0027 |   |   |   | 0.1472 | 0.0035 | 0.1441 | 0.0084 | 0.0127 | -0.0005 |
| Jul 2025 | 4 |   |   | 0 | 0 |   |   |   | 0.0108 | 0.0007 | 0.0102 | 0.0108 | 0.0007 | 0.0102 |
| Aug 2025 | 6 |   |   | 0.0102 | 0.0049 |   |   |   | 0.0263 | 0.0035 | 0.0215 | 0.0454 | 0.0119 | 0.0391 |
| Sep 2025 | 0 |   |   | 0 | 0 |   |   |   | 0.0051 | 0.0035 | 0.0058 | 0.0051 | 0.0035 | 0.0058 |
| Oct 2025 | 6 |   |   | 0.0157 | 0.0428 |   |   |   | 0.0078 | 0.0399 | -0.0334 | 0.0078 | 0.0399 | -0.0334 |
| Nov 2025 | 8 |   |   | 0.0149 | 0.0184 |   |   |   | 0.2316 | 0.0208 | 0.2093 | 0.2316 | 0.0208 | 0.2093 |
| Dec 2025 | 5 |   |   | 0.0069 | 0.041 |   |   |   | 0.0472 | 0.0389 | 0.0055 | 0.0472 | 0.0389 | 0.0055 |

… (9 more rows in the original file)

… (12 more sheets in the original file: P3 MED, P4 Districts, P5 Causes, P6 Feeders, P7 Momentary, P8 Activity, 2025 report, Daily, Events, Steps, Meters, Feeder ref)

## Scorecard\_RC2\_Memorandum.docx

[Open the file](output/Scorecard_RC2_Memorandum.docx) · Word document, 41 KB

**To:** Janice Hawkins, Director of Business Intelligence; Evelyn Dean, Vice President, Engineering and Operations

**From:** Madison Rodriguez, Senior Business Intelligence Analyst

**Date:** June 16, 2026

**Subject:** Reliability Scorecard release candidate 2: do not send to the Board on June 25

#### Recommendation

No page of the scorecard should go to the Board on June 25. Page 1 says we are within the May SAIDI limit. **We are over it: 61.96 minutes per member against a limit of 60.0.** Of the 16 needs, 10 are not met, 3 are met and 3 could not be tested. Six defects are serious enough to change a decision (S1); acceptance allows none.

Give the Board a one-page reliability statement instead. I have prepared it from the source extracts; its main figures are in Table 2. It needs Ms. Novak’s check and Ms. Dean’s cover note on 2025 before the packet closes at 4:00 p.m. on Thursday, June 18.

#### Decisions that rest on these figures

**Table 1.** SAIDI in minutes per member, January to May, excluding major event days.

| **Decision**                                     | **Scorecard**                                     | **Right figure**                                                                                             | **What to do**                                                                                                                                |
|--------------------------------------------------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Right-of-way contingency, \$640,000              | 58.56: within the limit by 1.44                   | 61.96: **over by 1.96**                                                                                      | The budget resolution sends the money to the trimming contractor in July. Ms. Bailey should withdraw her draft returning it to general funds. |
| Service crew from July 6                         | Florence, up 11.26                                | **Puckett, up 11.43.** Crystal Springs up 8.39; Raleigh down 1.67; Mendenhall down 3.72; Florence down 10.82 | Place the crew in Puckett. Florence improved more than any other district. Read the caution below first.                                      |
| Ten feeders, fiscal 2027 trimming, \$1.9 million | Four of the ten are wrong: 51‑1, 21‑4, 43‑1, 51‑2 | **42‑2, 31‑4, 53‑3, 31‑2, 42‑3, 42‑1, 41‑6, 22‑1, 31‑1, 21‑2** (highest first)                               | Use the list at left. The scorecard misses 31‑2, 42‑3, 41‑6 and 22‑1. Its 13‑4 is now numbered 53‑3.                                          |
| Blinking lights; 2027 recloser study             | 0.071 a year                                      | Cannot be calculated                                                                                         | Ms. Black should not print the figure (newsletter closes June 22) or choose study districts from it.                                          |

**Caution: one job decides the first two rows.** On April 29 a planned pole changeout on feeder 53‑2 put 1,495 members out for 181 minutes. It is 4.49 minutes of the system figure and 20.6 of Puckett’s. House conventions count planned work, so both results stand. Without that job the system would be at 57.47, within the limit, and Crystal Springs would rank first. Dispatch should confirm its times and member count by June 17. The limit status would change only if the record is overstated by more than 43 percent; the district ranking would change at 15 percent. Ms. Dean may also judge that an extra crew would not have shortened a planned job; choosing Crystal Springs for that reason would depart from the written rule.

The limit result is otherwise firm. It is still over without the 11 events dispatch has not verified (61.62), and under the old way of counting minutes (60.39).

#### Why the scorecard is wrong

- **Restoration in stages is ignored.** Every member is counted as out until the last one is back. This also makes March 11 and April 18 look like major event days, so their minutes drop out of the year.

- **The clock ignores daylight time.** The storm just after midnight on May 1 is dated April 30. This error and the first together hide the breach; correcting either one alone puts us over.

- **Past outages follow today’s district lines.** Florence’s early-2025 outages on the four Steen Creek lines are charged to Puckett, so Florence appears to have worsened.

- **Trees falling into the line are filed as “Unknown,”** and the history of renumbered feeders is cut. Vegetation is 36.7 percent of member-minutes this year, not 23.0.

- **Blinks are not in the outage system.** Recloser and breaker operations stay in the SCADA historian. The page counts 32 short events in a year for the whole system.

#### The 2025 Annual Report has the same first error

The report the Board adopted in February also counts every member until the last is restored. That is why the scorecard agrees with it; the agreement proves nothing. Counted by stage, 2025 was 118.23 minutes excluding major event days, not 126.77. **The report says the 2025 limit of 122.0 was missed; it was met.** The bylaws ask for a cover note from Ms. Dean when an adopted figure changes; Ms. Hawkins has a draft. Ms. Novak should determine whether the 2025 Form 7 needs correcting. I could not tell whether the 2026 limits were set from figures counted the old way. If they were, the Board may wish to review them later; the June result is over either way.

**Table 2.** Main figures for the Board statement, data through May 31, 2026.

|                                                            | **Jan–May 2026**      | **Jan–May 2025** | **Year 2025**             | **Year 2025 as adopted** |
|------------------------------------------------------------|-----------------------|------------------|---------------------------|--------------------------|
| SAIDI excluding major event days (limit through May: 60.0) | **61.96**             | 57.79            | 118.23                    | 126.77                   |
| SAIFI excluding major event days                           | 0.772                 | 0.732            | 1.442                     | 1.442                    |
| CAIDI excluding major event days                           | 80.3                  | 78.9             | 82.0                      | not stated               |
| SAIDI including major event days                           | 143.17                | 106.03           | 195.92                    | 225.37                   |
| Major event days                                           | Jan 25, May 1, May 21 | March 15         | March 15, June 25, Aug 14 | same three               |

#### What must happen first

| **By**             | **Who**      | **Action**                                                                                                                                                  |
|--------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| June 16            | Ms. Hawkins  | Agree the defect log with Mr. Gonzales. Tell Ms. Bailey and Ms. Black not to use the release candidate’s figures.                                           |
| June 17            | Dispatch     | Confirm the April 29 record (event 26‑01372) and verify the 11 open events. I will rerun the figures if any change.                                         |
| June 18, noon      | Ms. Novak    | Check the Board statement against her own records. No second person has yet checked my figures.                                                             |
| June 18, noon      | Ms. Dean     | Sign the cover note on 2025. If it is not ready, send the statement without its 2025 figures.                                                               |
| June 18, 4:00 p.m. | Ms. Hawkins  | Deliver the statement, the cover note and Ms. Bailey’s revised item to Ms. Hayes. Nothing can be exchanged afterwards.                                      |
| June 29 or later   | Mr. Gonzales | Deliver release candidate 3 (eight working days from June 16; office closed June 19). It then needs a new acceptance test, so it cannot serve this meeting. |

#### Open change requests

- **CR-08, make the districts add to the system: decline.** Each district’s SAIDI is an average over its own members, and averages do not add. Weighted by members they already reconcile. Scaling would print Puckett’s 73.99 minutes as 15.10. A line of explanation on page 4 is enough.

- **CR-09, count MERGED records: decline.** Their members are already in the parent event. Counting them again would add 1,020 member interruptions this year and make the districts look worse. If Mr. Bishop wants credit for work done, a separate count of calls handled would show it.

#### Limits of this test

I did not have the code. I inferred each cause, then confirmed it by reproducing the scorecard’s own figures with the error in place. Drill-through, the monthly refresh and page security were not in the package and are not tested. I assumed an outage belongs to the day it began. Outage history starts in 2020, so the 2023 and 2024 major event day thresholds rest on fewer than five years. The workbook holds the calculation, the other assumptions and the full defect log.
