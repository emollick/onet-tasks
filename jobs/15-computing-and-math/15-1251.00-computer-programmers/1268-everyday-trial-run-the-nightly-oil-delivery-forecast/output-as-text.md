# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DLVFCST\_trial\_run\_log.xlsx

[Open the file](output/DLVFCST_trial_run_log.xlsx) · Excel workbook, 25 KB

**Sheet: Cover**

| Trial Run Log |   |
|---|---|
| Kingsland Avenue Fuel &amp; Burner Service, Information Systems   Form IS-07 |   |
| Program | DLVFCST, nightly delivery forecast (dlvfcst.py) |
| Version | 0.9 |
| Specification and revision | DLVFCST Program Specification, rev 1.3, 30 November 2026 |
| Programmer | Brian Carter |
| Trial run by |   |
| Date(s) of trial run | 11 December 2026. Run date used: 2026-12-09 |
| Where it was run | Linux test machine, Python 3.13, in a separate test folder. Not yet tried on the PC operations will use. |
| Test files used | 29 tests in DLVFCST\_trial\_run\_pack.zip. Test 01 is the 63 real accounts and 13 tickets pulled 9 December, unchanged. The rest are made-up accounts (90001 and up), except 14a, 14b and 14g, which repeat the real run. |
| Conditions tested | 111, covering all 21 rules |
| Passed | 90 |
| Failed | 21, under rules 2, 4, 5, 6, 8, 9, 15, 16, 17, 19, 21 |
| Not run (say why) | 1. The 11 pm master update is not hooked up yet; checked only that its file is there. |
| Defects open, by severity | 11 open: 7 critical, 2 serious, 2 minor |
| Run sheet steps to correct | 4 of 10: steps 3, 5, 7, 10 |
| Recommendation | Not ready |
| Reason for recommendation | On the real accounts the program listed 13 stops where the spec calls for 19. The six missing tanks are exactly 3 days from reserve, and nothing in the output says they were left out (defect 1).<br>Also critical: class X accounts on credit hold drop off the list (2); a second ticket on the same day … |
| Severity |   |
| 1 Critical | Program stops, or output would cause a missed delivery, wrong billing or damaged master data |
| 2 Serious | Wrong result, but someone would notice or there is a way round it |
| 3 Minor | Report layout, wording, or a total that can be worked out by hand |

**Sheet: Conditions**

| No. | Spec rule | Condition | Test file and account | Expected result (from the spec) | Actual result | Result | Defect no. |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Half degrees kept | 07\_degree\_days\_one\_station\_missing<br>90501 | Degree days 11-30 to 12-09 at LGA: 0 + 0 + 19.5 + 0 + 25 + 20 + 0.5 + 60 = 125.0, K 1.000. 440 − 125 = 315.<br>On list: priority 2, 0 days, on hand 315, reserve 300, daily use 15.1, order 580. No exception. | On list: priority 2, 0 days, on hand 315, reserve 300, daily use 15.1, order 580. No exception.<br>(Dropping the half degrees would give 316.) | Pass |   |
| 2 | 1 | Day averaging over 65 counts as zero, not negative | 07\_degree\_days\_one\_station\_missing<br>90503 | 11-30 (average 65.5) and 12-01 (average 75) both count 0. 441 − 125 = 316.<br>On list: priority 2, 1 days, on hand 316, reserve 300, daily use 15.1, order 580. No exception. | On list: priority 2, 1 days, on hand 316, reserve 300, daily use 15.1, order 580. No exception. | Pass |   |
| 3 | 2 | Account uses its own station | 03\_forecast\_and\_list<br>90113, 90114 | Same account at LGA and at JFK, 10 days. LGA: 200 ÷ 4 + 12 = 62 used. JFK: 250 ÷ 4 + 12 = 74.5 used.<br>90113: On list: priority 2, 0 days, on hand 73, reserve 69, daily use 6.2, order 170. No exception.<br>90114: On list: priority 1, 0 days, on hand 61, reserve 69, daily use 7.5, order 180. No … | 90113: On list: priority 2, 0 days, on hand 73, reserve 69, daily use 6.2, order 170. No exception.<br>90114: On list: priority 1, 0 days, on hand 61, reserve 69, daily use 7.5, order 180. No exception. | Pass |   |
| 4 | 2 | LGA has no line for a day: JFK used | 07\_degree\_days\_one\_station\_missing<br>90501 | 12-04 missing at LGA; JFK 25.0 used, total 125.0.<br>On list: priority 2, 0 days, on hand 315, reserve 300, daily use 15.1, order 580. No exception. | On list: priority 2, 0 days, on hand 315, reserve 300, daily use 15.1, order 580. No exception. | Pass |   |
| 5 | 2 | JFK has no line for a day: LGA used | 07\_degree\_days\_one\_station\_missing<br>90502 | 12-05 missing at JFK; LGA 20.0 used. 9 × 25 + 20 = 245. 560 − 245 = 315.<br>On list: priority 2, 0 days, on hand 315, reserve 300, daily use 24.3, order 580. No exception. | On list: priority 2, 0 days, on hand 315, reserve 300, daily use 24.3, order 580. No exception. | Pass |   |
| 6 | 2 | W01 once per station and day however many accounts use it | 07\_degree\_days\_one\_station\_missing<br>all five accounts | 2 × W01: LGA 12-04 and JFK 12-05. | 2 × W01: LGA reading missing for 2026-12-04, used JFK; JFK reading missing for 2026-12-05, used LGA. | Pass |   |
| 7 | 2 | Real gap in the weather file | 01\_real\_accounts<br>JFK 2026-11-26 | One W01, LGA reading used. | One W01: "JFK reading missing for 2026-11-26, used LGA". | Pass |   |
| 8 | 2 | No line at either station | 08\_both\_stations\_missing | RC=8, reason on the line above, nothing written to out. | RC=8. "DLVFCST stopped: no weather for 2026-12-05 at either station". Nothing written to out. | Pass |   |
| 9 | 2 | Line is there for the day but high and low are blank | 09\_blank\_weather\_reading<br>90701, LGA 2026-12-05 | Treated as no reading: JFK used, W01, run carries on. (The spec does not mention blanks; a blank is read here as "no reading".) | Traceback, "could not convert string to float". No output, no RC line. | Fail | 7 |
| 10 | 3 | W and C skipped and not checked, even with no K-factor, tank, station or date | 03\_forecast\_and\_list<br>90134 (W), 90135 (C) | WILL-CALL / CLOSED 2. No exceptions for either. | WILL-CALL / CLOSED 2. No exceptions for either. | Pass |   |
| 11 | 3 | Real will-call and closed accounts | 01\_real\_accounts<br>13687, 14848, 24410, 24931, 26703, 33305, 33364 | WILL-CALL / CLOSED 7. None on the list or in exceptions. | WILL-CALL / CLOSED 7. None on the list or in exceptions. | Pass |   |
| 12 | 3 | Ticket for a will-call account counted, not applied | 01\_real\_accounts<br>24410 (T418821) | Tickets for will-call or closed 1. No K-factor line. | TICKETS WILL-CALL / CLOSED 1. No K-factor line. | Pass |   |
| 13 | 4 | E01: K-factor blank, zero, negative | 05\_edit\_checks<br>90301, 90302, 90303 | E01 for each, not forecast. | E01 for each. Not on list. | Pass |   |
| 14 | 4 | E02: tank quantity blank or zero, size blank or zero | 05\_edit\_checks<br>90304, 90305, 90306, 90307 | E02 for each, not forecast. | E02 for each. Not on list. | Pass |   |
| 15 | 4 | E03: last delivery date blank (new account) | 06\_new\_account\_no\_date<br>90402 | E03 for 90402. 90401 and 90403 forecast as usual. RC=4. | Traceback, "time data '' does not match format". Nothing written for any account, no RC line. | Fail | 5 |
| 16 | 4 | E03: last delivery date later than the run date | 05\_edit\_checks<br>90308 | E03, not forecast. | E03. Not on list. | Pass |   |
| 17 | 4 | Last delivery date equal to the run date is accepted | 03\_forecast\_and\_list<br>90115 | No days to count. (80 − 69) ÷ 5.0 = 2 days.<br>On list: priority 3, 2 days, on hand 80, reserve 69, daily use 5.0, order 160. No exception. | On list: priority 3, 2 days, on hand 80, reserve 69, daily use 5.0, order 160. No exception. | Pass |   |
| 18 | 4 | E04: station not LGA or JFK, or blank | 05\_edit\_checks<br>90309, 90310 | E04 for each, not forecast. | E04 for each. Not on list. | Pass |   |
| 19 | 4 | Account failing several checks gets only the first code | 05\_edit\_checks<br>90311, 90312, 90313 | 90311 E01, 90312 E02, 90313 E03. | 90311 E01, 90312 E02, 90313 E03. | Pass |   |
| 20 | 4 | Good account after 13 bad ones is still forecast | 05\_edit\_checks<br>90314 | 74 − 5 = 69, at reserve.<br>On list: priority 1, 0 days, on hand 69, reserve 69, daily use 5.0, order 170. No exception. | On list: priority 1, 0 days, on hand 69, reserve 69, daily use 5.0, order 170. No exception. | Pass |   |
| 21 | 5 | Ticket for an account not on file | 04\_tickets<br>99901<br>01\_real\_accounts<br>24771 (T418823) | E05, rejected. | 99901 E05. 24771 E05. No K-factor lines. | Pass |   |
| 22 | 5 | Ticket dated the day before, and the day after | 04\_tickets<br>90221, 90222 | 90221: No K-factor line. Exception E06.<br>90222: No K-factor line. Exception E06. | 90221: No K-factor line. Exception E06.<br>90222: No K-factor line. Exception E06. | Pass |   |
| 23 | 5 | Real ticket dated the day before | 01\_real\_accounts<br>11187 | T418796 is dated 2026-12-08.<br>No K-factor line. Exception E06. | No K-factor line. Exception E06. | Pass |   |
| 24 | 5 | Ticket with no date | 10\_ticket\_no\_date<br>90801 | Not dated the run date, so E06. 90802 posted as usual. RC=4. | Traceback, "time data '' does not match format". Nothing written for any account, no RC line. | Fail | 6 |
| 25 | 6 | Partial, then full, same day | 04\_tickets<br>90216 | 22.0 + 30.0 = 52.0, full. 200 ÷ 52 = 3.846; 0.7 × 4 + 0.3 × 3.846 = 3.954.<br>New K 3.954 (actual 3.846), old K 4.000, oh\_after 247. | New K 4.800 (actual 6.667), old K 4.000, oh\_after 247.<br>Only the 30.0 was used. | Fail | 3 |
| 26 | 6 | Full, then partial, same day | 04\_tickets<br>90217 | 30.0 + 22.0 = 52.0, full, as above.<br>New K 3.954 (actual 3.846), old K 4.000, oh\_after 247. | New K 4.000, old K 4.000, oh\_after 219, note PARTIAL.<br>Only the 22.0 partial was used. | Fail | 3 |
| 27 | 6 | Two partials, same day | 04\_tickets<br>90218 | 100 − 50 + 40.0 + 30.5 = 120.5, halves up.<br>New K 4.000, old K 4.000, oh\_after 121, note PARTIAL. | New K 4.000, old K 4.000, oh\_after 81, note PARTIAL.<br>Only the 30.5 was used. | Fail | 3 |
| 28 | 6 | Real account with two tickets on the run date | 01\_real\_accounts<br>31988 | 2,723.0 F + 2,900.0 P = 5,623.0, full. Heating 6,750 + 5,623 − 6,750 − 40 × 32 = 4,343. 535.5 ÷ 4,343 = 0.123.<br>New K 0.126 (actual 0.123), old K 0.127, oh\_after 6,750. | New K 0.127, old K 0.127, oh\_after 4,153, note PARTIAL.<br>The 2,723.0 gal full ticket was dropped. | Fail | 3 |
| 29 | 6 | Two tickets, one rejected for its date | 04\_tickets<br>90225 | Yesterday's ticket E06. Today's 20.0 partial: 200 − 50 + 20 = 170.<br>New K 4.000, old K 4.000, oh\_after 170, note PARTIAL. Exception E06. | New K 4.000, old K 4.000, oh\_after 170, note PARTIAL. Exception E06. | Pass |   |
| 30 | 7 | Full fill, tank full last time, no hot water | 04\_tickets<br>90201 | Heating 52.0. 200 ÷ 52 = 3.846. 2.8 + 1.154 = 3.954.<br>New K 3.954 (actual 3.846), old K 4.000, oh\_after 247. | New K 3.954 (actual 3.846), old K 4.000, oh\_after 247. | Pass |   |
| 31 | 7 | Full fill after an earlier partial (oh\_after under usable) | 04\_tickets<br>90202 | Heating 200 + 97 − 247 = 50. 200 ÷ 50 = 4.000.<br>New K 4.000 (actual 4.000), old K 4.000, oh\_after 247. | New K 4.000 (actual 4.000), old K 4.000, oh\_after 247. | Pass |   |
| 32 | 7 | Full fill with hot water | 04\_tickets<br>90203 | Heating 60 − 1.2 × 10 = 48. 200 ÷ 48 = 4.167. 2.8 + 1.25 = 4.050.<br>New K 4.050 (actual 4.167), old K 4.000, oh\_after 247. | New K 4.050 (actual 4.167), old K 4.000, oh\_after 247. | Pass |   |
| 33 | 7 | Worked example, filled tonight | 02\_worked\_example<br>90002 | Spec: heating 142.0, actual K 4.930, new K 5.119.<br>New K 5.119 (actual 4.930), old K 5.200, oh\_after 247. | New K 5.119 (actual 4.930), old K 5.200, oh\_after 247. | Pass |   |
| 34 | 7 | Real full fills | 01\_real\_accounts<br>10220, 13598, 22478, 24563, 26211 | Recalculated from the rules:<br>10220: New K 0.398 (actual 0.380), old K 0.405, oh\_after 2,700.<br>13598: New K 4.640 (actual 4.826), old K 4.560, oh\_after 247.<br>22478: New K 0.201 (actual 0.194), old K 0.204, oh\_after 4,500.<br>24563: New K 4.398 (actual 4.387), old K 4.403, oh\_after … | 10220: New K 0.398 (actual 0.380), old K 0.405, oh\_after 2,700.<br>13598: New K 4.640 (actual 4.826), old K 4.560, oh\_after 247.<br>22478: New K 0.201 (actual 0.194), old K 0.204, oh\_after 4,500.<br>24563: New K 4.398 (actual 4.387), old K 4.403, oh\_after 247.<br>26211: New K 5.500 (actual 5.584), … | Pass |   |
| 35 | 8 | New K over the upper limit | 04\_tickets<br>90204 | 200 ÷ 20 = 10.000; 2.8 + 3 = 5.8, over 4.8.<br>New K 4.800 (actual 10.000), old K 4.000, oh\_after 247, note LIMIT. | New K 4.800 (actual 10.000), old K 4.000, oh\_after 247, note LIMIT. | Pass |   |
| 36 | 8 | New K under the lower limit | 04\_tickets<br>90205 | 200 ÷ 200 = 1.000; 2.8 + 0.3 = 3.1, under 3.2.<br>New K 3.200 (actual 1.000), old K 4.000, oh\_after 247, note LIMIT. | New K 3.100 (actual 1.000), old K 4.000, oh\_after 247. | Fail | 4 |
| 37 | 8 | Low actual K, new K still inside the limit | 04\_tickets<br>90206 | 200 ÷ 133.3 = 1.500; 2.8 + 0.45 = 3.250, above 3.2.<br>New K 3.250 (actual 1.500), old K 4.000, oh\_after 247. | New K 3.250 (actual 1.500), old K 4.000, oh\_after 247. | Pass |   |
| 38 | 8 | Real fill over the upper limit | 01\_real\_accounts<br>16512 | 731.0 ÷ 74.0 = 9.878; new K 6.42 is over 4.941 × 1.2 = 5.929.<br>New K 5.929 (actual 9.878), old K 4.941, oh\_after 247, note LIMIT. | New K 5.929 (actual 9.878), old K 4.941, oh\_after 247, note LIMIT. | Pass |   |
| 39 | 9 | Under 150 degree days | 04\_tickets<br>90207 | 7 days × 20 = 140.0.<br>New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03. | New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03. | Pass |   |
| 40 | 9 | 149.5 degree days | 07\_degree\_days\_one\_station\_missing<br>90505 | 24.5 + 125.0 = 149.5.<br>New K 1.000, old K 1.000, oh\_after 900, note NOT RECALC. Exception W03. | New K 1.000, old K 1.000, oh\_after 900, note NOT RECALC. Exception W03. | Pass |   |
| 41 | 9 | Exactly 150 degree days | 04\_tickets<br>90208 | 6 days × 25 = 150.0, not fewer than 150. 150 ÷ 40 = 3.750.<br>New K 3.925 (actual 3.750), old K 4.000, oh\_after 247. | New K 3.925 (actual 3.750), old K 4.000, oh\_after 247. | Pass |   |
| 42 | 9 | Real fill under 150 degree days | 01\_real\_accounts<br>26628 | 84.5 degree days.<br>New K 0.515, old K 0.515, oh\_after 2,700, note NOT RECALC. Exception W03. | New K 0.515, old K 0.515, oh\_after 2,700, note NOT RECALC. Exception W03. | Pass |   |
| 43 | 9 | Heating gallons zero, and below zero | 04\_tickets<br>90209, 90210 | 200 + 47 − 247 = 0. 200 + 40 − 247 = −7.<br>90209: New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03.<br>90210: New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03. | 90209: New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03.<br>90210: New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03. | Pass |   |
| 44 | 9 | Heating gallons exactly zero when hot water has decimals | 04\_tickets<br>90211 | 247 + 33.6 − 247 − 1.2 × 28 = 0.<br>New K 4.000, old K 4.000, oh\_after 247, note NOT RECALC. Exception W03. | New K 4.800 (actual 26270997826327892.000), old K 4.000, oh\_after 247, note LIMIT. | Fail | 8 |
| 45 | 10 | Partial, rounded to the nearest gallon, halves up | 04\_tickets<br>90212, 90213 | 100 − 50 + 60.4 = 110.4. 100 − 50 + 60.5 = 110.5.<br>90212: New K 4.000, old K 4.000, oh\_after 110, note PARTIAL.<br>90213: New K 4.000, old K 4.000, oh\_after 111, note PARTIAL. | 90212: New K 4.000, old K 4.000, oh\_after 110, note PARTIAL.<br>90213: New K 4.000, old K 4.000, oh\_after 111, note PARTIAL. | Pass |   |
| 46 | 10 | Partial that would go over usable capacity | 04\_tickets<br>90214 | 247 − 50 + 100 = 297, capped at 247.<br>New K 4.000, old K 4.000, oh\_after 247, note PARTIAL. | New K 4.000, old K 4.000, oh\_after 247, note PARTIAL. | Pass |   |
| 47 | 10 | Partial when the estimate is below zero | 04\_tickets<br>90215 | 30 − 50 is below zero, so 0 + 60 = 60.<br>New K 4.000, old K 4.000, oh\_after 60, note PARTIAL. | New K 4.000, old K 4.000, oh\_after 60, note PARTIAL. | Pass |   |
| 48 | 10 | Real partial | 01\_real\_accounts<br>16350 | Recalculated from the rules:<br>New K 0.133, old K 0.133, oh\_after 5,366, note PARTIAL. | New K 0.133, old K 0.133, oh\_after 5,366, note PARTIAL. | Pass |   |
| 49 | 11 | Degree days and hot water counted from the day after the last delivery through the run date | 03\_forecast\_and\_list<br>90113 | 10 days: 200 ÷ 4 + 1.2 × 10 = 62. 135 − 62 = 73.<br>On list: priority 2, 0 days, on hand 73, reserve 69, daily use 6.2, order 170. No exception. | On list: priority 2, 0 days, on hand 73, reserve 69, daily use 6.2, order 170. No exception. | Pass |   |
| 50 | 11 | Last delivery 2026-08-31 (season start) | 03\_forecast\_and\_list<br>90116 | 100 days × 20 ÷ 10 = 200. 247 − 200 = 47.<br>On list: priority 1, 0 days, on hand 47, reserve 69, daily use 2.0, order 200. No exception. | On list: priority 1, 0 days, on hand 47, reserve 69, daily use 2.0, order 200. No exception. | Pass |   |
| 51 | 11 | Worked example, forecast | 02\_worked\_example<br>90001 | Spec: on hand 84, reserve 69, daily use 5.7, 2 days, priority 3, order 160.<br>On list: priority 3, 2 days, on hand 84, reserve 69, daily use 5.7, order 160. No exception. | On list: priority 3, 2 days, on hand 84, reserve 69, daily use 5.7, order 160. No exception. | Pass |   |
| 52 | 11 | K recalculated tonight is used in tonight's forecast | 12\_storm\_week\_lead\_6<br>91005 | New K 0.235: 20 ÷ 0.235 = 85.1 a day, 600 ÷ 85.1 = 7 days, not due at lead 6. (Old K 0.196 would give 5 days and W05.) | New K 0.235 (actual 0.400), old K 0.196, oh\_after 900, note LIMIT. Not on list. No exception. | Pass |   |
| 53 | 12 | Single tank: usable rounded down, reserve rounded up | 03\_forecast\_and\_list<br>90117 | 330 gal: usable 297, reserve 82.5 → 83. Order 297 − 83 = 214 → 210.<br>On list: priority 1, 0 days, on hand 83, reserve 83, daily use 5.0, order 210. No exception. | On list: priority 1, 0 days, on hand 83, reserve 83, daily use 5.0, order 210. No exception. | Pass |   |
| 54 | 12 | Two tanks treated as one | 03\_forecast\_and\_list<br>90118 | 550 gal: usable 495, reserve 137.5 → 138. Order 357 → 350.<br>On list: priority 1, 0 days, on hand 138, reserve 138, daily use 5.0, order 350. No exception. | On list: priority 1, 0 days, on hand 138, reserve 138, daily use 5.0, order 350. No exception. | Pass |   |
| 55 | 12 | Reserve by class M and X | 03\_forecast\_and\_list<br>90119, 90120, 90121 | 275 M: 82.5 → 83. 275 X: 96.25 → 97. 2,000 X: 700.<br>90119: On list: priority 1, 0 days, on hand 83, reserve 83, daily use 5.0, order 160. No exception.<br>90120: On list: priority 1, 0 days, on hand 97, reserve 97, daily use 5.0, order 150. No exception.<br>90121: On list: priority 1, 0 days, on … | 90119: On list: priority 1, 0 days, on hand 83, reserve 83, daily use 5.0, order 160. No exception.<br>90120: On list: priority 1, 0 days, on hand 97, reserve 97, daily use 5.0, order 150. No exception.<br>90121: On list: priority 1, 0 days, on hand 700, reserve 700, daily use 40.0, order 1100. No … | Pass |   |
| 56 | 13 | Half a gallon rounds up | 03\_forecast\_and\_list<br>90108 | 75 − 5.5 = 69.5 → 70, so above reserve.<br>On list: priority 2, 0 days, on hand 70, reserve 69, daily use 5.5, order 170. No exception. | On list: priority 2, 0 days, on hand 70, reserve 69, daily use 5.5, order 170. No exception. | Pass |   |
| 57 | 13 | On hand exactly zero | 03\_forecast\_and\_list<br>90109 | On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.0, order 240. Exception W04. | On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.0, order 240. Exception W04. | Pass |   |
| 58 | 13 | On hand below zero shown as 0 | 03\_forecast\_and\_list<br>90110 | On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.0, order 240. Exception W04. | On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.0, order 240. Exception W04. | Pass |   |
| 59 | 13 | 0.5 rounds to 1 (no W04); 0.4 rounds to 0 (W04) | 03\_forecast\_and\_list<br>90111, 90112 | 90111: On list: priority 1, 0 days, on hand 1, reserve 69, daily use 5.5, order 240. No exception.<br>90112: On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.6, order 240. Exception W04. | 90111: On list: priority 1, 0 days, on hand 1, reserve 69, daily use 5.5, order 240. No exception.<br>90112: On list: priority 1, 0 days, on hand 0, reserve 69, daily use 5.6, order 240. Exception W04. | Pass |   |

… (53 more rows in the original file)

**Sheet: Defects**

| Defect no. | Spec rule | Severity | What is wrong | How to repeat it | Expected | Actual | Effect in production | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | 15 | 1 Critical | Tanks at exactly the lead days are left off the list. The test is days &gt;= lead\_days (line 247), so only 0, 1 and 2 days count as due. | Copy dlvfcst.py into tests/03\_forecast\_and\_list/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look for 90105: 275 gal house, K 4.000, 84 on hand, 5.0 a day.<br>Also tests 01 (seven real accounts) and 12 (91003, lead days 6). | 90105 is 3 days: on list, priority 3, 160 gal.<br>Test 01: 19 stops, 26,110 gal. | 90105 not on list, no exception.<br>Test 01: 13 stops, 21,230 gal. | On the real accounts 6 of 19 stops are missing for 9 December (12958, 13785, 16992, 25231, 26577, 32868; 4,880 gal) and 23632 gets no W05. Nothing tells dispatch. They get a day less to deliver than they asked for, storm weeks included. | Open |
| 2 | 16 | 1 Critical | Class X accounts on credit hold are kept off the delivery list like any other held account (lines 257 to 260). Rev 1.2 of the spec says they stay on. | Copy dlvfcst.py into tests/03\_forecast\_and\_list/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look for 90128 (660 on hand, reserve 700) and 90129 (790 on hand, 2 days). | Both on the list (1,140 and 1,010 gal), W02 as well. | Neither on the list. W02 only. Report counts them as HELD FOR CREDIT. | A nursing home, clinic or child care center on hold gets no delivery. The only sign is a W02 line, and the run sheet sends those to the credit desk, not dispatch. None of the five real class X accounts is on hold today. | Open |
| 3 | 6 | 1 Critical | When an account has more than one ticket for the day, only the last one in the file is used. Each ticket overwrites the one before (line 149). | Copy dlvfcst.py into tests/04\_tickets/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look for 90216 (P 22.0 then F 30.0), 90217 (F then P) and 90218 (P and P) in kfactor\_20261209.csv.<br>Also test 01, 31988: T418812 2,723.0 F and T418811 2,900.0 P. | 90216 new K 3.954.<br>90217 new K 3.954, oh\_after 247.<br>90218 oh\_after 121.<br>31988 new K 0.126, oh\_after 6,750. | 90216 new K 4.800.<br>90217 K 4.000, oh\_after 219, PARTIAL.<br>90218 oh\_after 81.<br>31988 K 0.127, oh\_after 4,153, PARTIAL. | Wrong K-factor or gallons go to the master at 11 pm. With the full ticket last, K comes out too high, the tank looks fuller than it is and the house can run out. With a partial last, trucks go too early. It is in the real data: 31988 is 2,597 gal short on the file. | Open |
| 4 | 8 | 1 Critical | Only the upper K-factor limit is applied. There is no check for 20% below (lines 186 to 189). | Copy dlvfcst.py into tests/04\_tickets/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look for 90205 in kfactor\_20261209.csv: old K 4.000, 200.0 degree days, 200.0 gal, full. | New K 3.200, note LIMIT. | New K 3.100, note blank. | One bad ticket can pull K down by more than 20% in the master. The tank then looks emptier than it is and trucks are sent too early. The missing LIMIT note means nobody is told. | Open |
| 5 | 4 | 1 Critical | A blank last delivery date on an active account stops the whole run with a Python error instead of giving E03 (parse\_date, line 159). | Copy dlvfcst.py into tests/06\_new\_account\_no\_date/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>90402 has no last delivery date. | 90402 E03, 90401 and 90403 on the list, RC=4. | Traceback: ValueError, time data '' does not match format. No files, no RC line. | The first new account set up stops the forecast for every account that night: no delivery list, no K-factor file. | Open |
| 6 | 5 | 1 Critical | A ticket with a blank date stops the whole run the same way (line 144). | Copy dlvfcst.py into tests/10\_ticket\_no\_date/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>The ticket for 90801 has no date. | 90801 E06, 90802 posted (new K 3.954), RC=4. | Traceback: ValueError, time data '' does not match format. No files, no RC line. | One ticket keyed without a date and there is no delivery list that night. | Open |
| 7 | 2 | 1 Critical | A weather line with blank high and low stops the run instead of using the other station (line 78). The spec does not mention blanks; a blank is treated here as "no reading". Brian and Ingrid to confirm. | Copy dlvfcst.py into tests/09\_blank\_weather\_reading/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>The LGA line for 2026-12-05 has no high or low. JFK has both. | JFK used for that day, W01, list written, RC=4. | Traceback: ValueError, could not convert string to float. No files, no RC line. | One blank reading at one station and there is no delivery list that night. | Open |
| 8 | 9 | 2 Serious | Heating gallons of exactly zero can come out as a tiny amount above zero when hot water has decimals, so the &lt;= 0 test (line 179) misses it. The K-factor is then recalculated from almost nothing. | Copy dlvfcst.py into tests/04\_tickets/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look for 90211: oh\_after 247, hot water 1.2, 28 days, 33.6 gal, full. | K stays 4.000, NOT RECALC, W03. | New K 4.800, LIMIT. actual\_k in the file is 26270997826327892.000. No W03. | K in the master goes up 20% when it should not change. Rated 2, not 1, because it needs an exact match to the tenth of a gallon, the limit caps it, and actual\_k is plainly wrong to anyone who looks. | Open |
| 9 | 21 | 2 Serious | Any error the program does not expect, and any mistyped command, ends without the DLVFCST ended RC=n line. Only RunError is caught (line 383). | Tests 16a\_mistyped\_command (python3 dlvfcst.py --date 2026-12-09) and 16b\_unknown\_class (91302 has no class). Copy dlvfcst.py into the input folder and run the line in command.txt. Defects 5, 6 and 7 show it too. | RC=8 on the last line, reason on the line above. | Usage message or Python traceback, no RC line. | Thuy is told to wait for a line that never comes. Fixing 5, 6 and 7 one by one will not cover the next bad value. | Open |
| 10 | 19 | 3 Minor | The last zone on the list never gets its subtotal on the run report. A list with one zone gets none at all (lines 297 to 304). | Copy dlvfcst.py into tests/01\_real\_accounts/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look at DELIVERY LIST BY ZONE in dlvfcst\_20261209.txt. Test 05 has one zone only. | Line for QN2 (3 stops, 2,080 gal on the list as written). | Lines for BK1, BK2, BX1 and QN1 only. | Zone lines do not add to ALL ZONES, which is right. Can be worked out from the delivery list. | Open |
| 11 | 19 | 3 Minor | Tickets are counted once per account, not once per ticket, so the ticket counts do not add up when an account has two (lines 209, 216 and 227). The report does not say so. | Copy dlvfcst.py into tests/01\_real\_accounts/input, open a command window there and run: python3 dlvfcst.py --run-date 2026-12-09<br>Look at DELIVERY TICKETS. Also test 04, which has a will-call account (90219) with two tickets. | Test 01: 13 read = 10 + 1 + 2.<br>Test 04: 31 read = 23 + 3 + 5. | Test 01: 13 read, 9 + 1 + 2 = 12.<br>Test 04: 31 read, 20 + 2 + 5 = 27. | Totals do not tie out and nobody can tell from the report that a ticket was lost. May go away with defect 3, but check the will-call and rejected counts as well. | Open |

**Sheet: Run sheet**

| Step | What the run sheet says | What happened when followed | Result | What it should say |
|---|---|---|---|---|
| 1 | Check that customers.csv, deliveries.csv and weather.csv are in the dlvfcst folder, along with dlvfcst.py and dlvfcst.ini. | All five files there. | OK |   |
| 2 | Open dlvfcst.ini and check that lead\_days is 3, unless dispatch has asked for a different number for a storm week. Close the file. | lead\_days = 3. Closed without changes. | OK |   |
| 3 | Open a command window in the dlvfcst folder and type the line below, with tonight's date:<br>python3 dlvfcst.py --date 2026-12-09 | Did not run. "error: the following arguments are required: --run-date". Nothing written. Typed again with --run-date and it ran. | Correct it | Open a command window in the dlvfcst folder and type the line below, with tonight's date:<br>python3 dlvfcst.py --run-date 2026-12-09 |
| 4 | Wait for the line DLVFCST ended RC=n. Write the number in the operations log. | With step 3 as printed, the line never came. With step 3 corrected: DLVFCST ended RC=4, in about a second. | OK |   |
| 5 | Check the number:<br>RC=0  finished, go to step 6<br>RC=4  did not finish, do not use the output, call the on-call programmer<br>RC=8  stopped, read the line above it and call the on-call programmer | Number was 4, so the sheet says to stop here and call. That is wrong: the spec says RC=4 output is good to use. It will come up most nights, since any exception gives it. Carried on to step 6. The sheet also has nothing for when no RC line appears (defect 9). | Correct it | Check the number:<br>RC=0 finished, no exceptions, go to step 6<br>RC=4 finished, with exceptions to review. The output is good to use, go to step 6<br>RC=8 stopped, no output written. Read the line above it and call the on-call programmer, ext. 214<br>If the command ends and there is no RC line, … |
| 6 | Go to the out folder and open dlvfcst\_YYYYMMDD.txt. Under CUSTOMER RECORDS it must say IN BALANCE. If it says OUT OF BALANCE, call the on-call programmer. | dlvfcst\_20261209.txt opened. Says IN BALANCE under CUSTOMER RECORDS. | OK |   |
| 7 | Open the delivery list, dlvlist\_MMDDYY.csv (for 9 December, dlvlist\_120926.csv). Print it for the dispatch tray. | No file called dlvlist\_120926.csv. The list is dlvlist\_20261209.csv: opened, 13 stops. Printing not tried, no printer on the test machine. | Correct it | Open the delivery list, dlvlist\_YYYYMMDD.csv (for 9 December, dlvlist\_20261209.csv). Print it for the dispatch tray. |
| 8 | Open except\_YYYYMMDD.csv and print it. W02 lines go to the credit desk, everything else to dispatch. | except\_20261209.csv opened, 5 lines: one W02 (17606) for the credit desk, four for dispatch. Printing not tried. | OK |   |
| 9 | Leave kfactor\_YYYYMMDD.csv in the out folder. The master update picks it up at 11:00 pm. | kfactor\_20261209.csv is in the out folder, 9 lines. Update not hooked up yet, so nothing else checked. | OK |   |
| 10 | If dispatch sends a corrected ticket file before 11:00 pm, copy it over deliveries.csv and repeat from step 3 with the same command. The new output replaces the old. | Copied a corrected ticket file over deliveries.csv (made up: T418796 redated to 2026-12-09). Same command gave RC=8, "output for 2026-12-09 already exists, use --rerun". Old output not replaced. With --rerun: RC=4, output replaced, 11187 now posted. | Correct it | If dispatch sends a corrected ticket file before 11:00 pm, copy it over deliveries.csv and repeat from step 3, adding --rerun to the command:<br>python3 dlvfcst.py --run-date 2026-12-09 --rerun<br>The new output replaces the old. Throw away the first printouts. If this run ends with RC=8 or no RC … |

## DLVFCST\_trial\_run\_pack.zip

[Open the file](output/DLVFCST_trial_run_pack.zip) · ZIP archive, 179 KB

```
DLVFCST_trial_run_pack/README.txt  (4,948 bytes)
DLVFCST_trial_run_pack/rerun_all.py  (4,966 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/screen.txt  (3,880 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/deliveries_corrected.csv  (509 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_9/dlvfcst_20261209.txt  (962 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_9/dlvlist_20261209.csv  (777 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_9/except_20261209.csv  (262 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_9/kfactor_20261209.csv  (433 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_10/dlvfcst_20261209.txt  (962 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_10/dlvlist_20261209.csv  (777 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_10/except_20261209.csv  (205 bytes)
DLVFCST_trial_run_pack/run_sheet_walkthrough/out_after_step_10/kfactor_20261209.csv  (473 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/about.txt  (163 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/command.txt  (41 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/output_v0.9/screen.txt  (106 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/output_v0.9/dlvfcst_20261209.txt  (722 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/output_v0.9/dlvlist_20261209.csv  (139 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/output_v0.9/except_20261209.csv  (18 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/output_v0.9/kfactor_20261209.csv  (94 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/input/customers.csv  (229 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/input/deliveries.csv  (72 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/input/weather.csv  (4,222 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/expected_from_spec/dlvlist.csv  (139 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/expected_from_spec/rc.txt  (2 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/expected_from_spec/except_codes.csv  (10 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/expected_from_spec/kfactor.csv  (94 bytes)
DLVFCST_trial_run_pack/tests/02_worked_example/expected_from_spec/report_figures.txt  (291 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/about.txt  (37 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/command.txt  (41 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/output_v0.9/screen.txt  (162 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/input/customers.csv  (162 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/input/weather.csv  (4,222 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/expected_from_spec/out_folder.txt  (32 bytes)
DLVFCST_trial_run_pack/tests/15b_no_deliveries/expected_from_spec/rc.txt  (2 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/about.txt  (294 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/command.txt  (41 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/output_v0.9/screen.txt  (106 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/output_v0.9/dlvfcst_20261209.txt  (722 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/output_v0.9/dlvlist_20261209.csv  (184 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/output_v0.9/except_20261209.csv  (450 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/output_v0.9/kfactor_20261209.csv  (908 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/input/customers.csv  (1,654 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/input/deliveries.csv  (1,125 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/input/weather.csv  (4,222 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/expected_from_spec/dlvlist.csv  (139 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/expected_from_spec/rc.txt  (2 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/expected_from_spec/except_codes.csv  (100 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/expected_from_spec/kfactor.csv  (896 bytes)
DLVFCST_trial_run_pack/tests/04_tickets/expected_from_spec/report_figures.txt  (295 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/about.txt  (134 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/command.txt  (41 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/output_v0.9/screen.txt  (106 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/output_v0.9/dlvfcst_20261209.txt  (722 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/output_v0.9/dlvlist_20261209.csv  (139 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/output_v0.9/except_20261209.csv  (581 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/output_v0.9/kfactor_20261209.csv  (54 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/input/customers.csv  (927 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/input/deliveries.csv  (36 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/input/weather.csv  (4,222 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/expected_from_spec/dlvlist.csv  (139 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/expected_from_spec/rc.txt  (2 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/expected_from_spec/except_codes.csv  (140 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/expected_from_spec/kfactor.csv  (54 bytes)
DLVFCST_trial_run_pack/tests/05_edit_checks/expected_from_spec/report_figures.txt  (294 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/about.txt  (109 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/command.txt  (49 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/output_v0.9/screen.txt  (114 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/output_v0.9/dlvfcst_20261209.txt  (962 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/output_v0.9/dlvlist_20261209.csv  (777 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/output_v0.9/except_20261209.csv  (205 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/output_v0.9/kfactor_20261209.csv  (473 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/input/customers.csv  (4,263 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/input/deliveries.csv  (509 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/input/weather.csv  (4,201 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/before/dlvfcst_20261209.txt  (962 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/before/dlvlist_20261209.csv  (777 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/before/except_20261209.csv  (262 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/before/kfactor_20261209.csv  (433 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/expected_from_spec/dlvlist.csv  (1,071 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/expected_from_spec/rc.txt  (2 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/expected_from_spec/except_codes.csv  (55 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/expected_from_spec/kfactor.csv  (471 bytes)
DLVFCST_trial_run_pack/tests/14b_rerun_with_option/expected_from_spec/report_figures.txt  (384 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/about.txt  (77 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/command.txt  (41 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/output_v0.9/screen.txt  (1,266 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/input/customers.csv  (273 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/input/dlvfcst.ini  (305 bytes)
DLVFCST_trial_run_pack/tests/06_new_account_no_date/input/deliveries.csv  (36 bytes)

… (the rest is in the original file)
```
