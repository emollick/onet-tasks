# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PoolLine\_memo.docx

[Open the file](output/PoolLine_memo.docx) · Word document, 90 KB

**To:** Svetlana Boudreaux, Blacklog Dairy Systems **From:** Ethan Ross, Tuscarora Test Bench **Cc:** Linda Hernandez  
**Covers:** September 1, 2025 to the night of November 15, 2026. Run and build numbers are in the workbook.

#### The short version

**PoolLine is worse than it was a year ago.** Every night our bench installs the newest PoolLine and runs it through a set of checks. On the same 128 checks, PoolLine averaged about two failures every five nights from September to January. Since July it has averaged six every night.

**Fix three things in 7.2: the deductions cap, the 1099 totals, and a lab value that comes in blank.** No co-op has any of them today. 7.2 as it stands would give them all three.

**After that, 7.2 still carries five faults co-ops already have, and a fix for a sixth that is not yet proven.** One needs a notice before November 30: settlements posted on the last evening of a month go into the next month's pool.

**Three co-ops that were turned away were probably right.** Co-ops 06 and 07 were told the mistake was theirs. Co-op 15 was told it could not be reproduced. Each described a fault that is in our record.

#### Is it getting better or worse?

**PoolLine failures per night, same 128 checks, first try.** Under each month is the pass rate we reported at the time.

(picture: Bar chart of PoolLine failures per night by month, rising from about 0.4 last fall to about 6 since July 2026)

\*November is the first 15 days. From February 19 the bars include two rounding checks that pass only because their answers were changed (below).

The rise came between February and May, and the largest step was one build on April 13. Our reports went from 98.6 to 100 percent over the same months. The difference is in how we counted:

- Tests that kept failing were "parked" and left out of the count. In October that hid 131 failures, 125 of them PoolLine's.

- Since April a failed test is tried up to twice more, and any pass counts. In October that hid nine more.

- In February the expected answers for two rounding checks were replaced with whatever PoolLine produced. They have passed ever since.

- We added 54 checks that only ask whether a screen opens. They almost never fail, so they lift the percentage.

Last fall's lower scores were mostly our own tests and a full disk. In all, 39 tests failed on three or more nights: 17 were PoolLine, 9 were the test, 13 were our bench. The 17 come down to 15 separate faults. Eight are open, six are fixed and have stayed fixed, and one has a fix that is not proven.

#### The three fixes for December 7

[TABLE]

All three fail on every run, so one run of the corrected 7.2 shows whether each is fixed. **Next in line is the month-end pool fault.** I put it fourth because a notice avoids it and because the repair sits close to the bank file. If you want it in 7.2, the one to give up is the 1099 fix, and then no co-op should print 1099s from 7.2 until a January patch.

#### What you would be living with

| **Fault**                                                                                                                                                 | **Came in**                    | **Who has it**                                                                 | **Until it is fixed**                                                                             |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|--------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| **Month-end pool.** A settlement posted after 7 pm Eastern (8 pm in summer) on the last day of a month goes to the next month. Failed 10 times out of 10. | November 2025                  | All 21 co-ops. Fits Co-op 07's complaint of 31 settlements in the wrong month. | Before November 30, tell every co-op to finish posting by 7 pm Eastern. December 31 matters most. |
| **Lender balance.** The balance on a milk assignment is sometimes wrong after a settlement, about 1 run in 8. June's fix made no difference.              | January or early February 2026 | 20 co-ops. Fits Co-op 08's call from a lender.                                 | Check lender balances against payments after each settlement.                                     |
| **A cent on statements.** Half cents no longer round up, as your statement rule 4 says they should.                                                       | February 10, 2026              | 20 co-ops. Fits Co-op 06's complaint about 14 farms.                           | Do not tell a co-op its spreadsheet is wrong.                                                     |
| **Component averages** come out wrong on the newest database server, SQL Server 2022.                                                                     | April 13, 2026                 | Co-ops 02, 07 and 08: 406 producers.                                           | Check averages by hand. Move no one else to that server.                                          |
| **Driver hours** are an hour out when the clocks change.                                                                                                  | Before November 2025           | All 21. Fits Co-op 15's ticket.                                                | Correct by hand. Next is the night of March 13, 2027.                                             |
| **Same tank posted twice** from two handhelds, about 1 run in 7. 7.2 carries a fix.                                                                       | March 2026                     | 20 co-ops, until they have 7.2. Co-op 14 reported it.                          | Watch for twin tickets. The fix has 12 clean runs; I want 30.                                     |

#### What went out in each release

● in the release. ○ 6.8.0: probably there, not provable. 7.2: fix is in, not proven. Three other faults were caught and fixed before any release. Eighteen co-ops have the no-lab-result fault until they install 7.2. Co-ops 09, 17 and 21, on older releases, still have the two-person edit fault.

| **Fault**                                           | **6.8.0** | **6.9.0** | **7.0.0** | **7.1.0** | **7.1.1** | **7.2 now** |
|-----------------------------------------------------|-----------|-----------|-----------|-----------|-----------|-------------|
| Metric scale tickets 1 lb light in 500              | ●         |           |           |           |           |             |
| Driver hours at clock change                        | ○         | ●         | ●         | ●         | ●         | ●           |
| Month-end pool                                      |           | ●         | ●         | ●         | ●         | ●           |
| Two people edit one ticket, second save not refused |           | ●         | ●         |           |           |             |
| Lender balance                                      |           |           | ●         | ●         | ●         | ●           |
| A cent on statements                                |           |           | ●         | ●         | ●         | ●           |
| Same tank posted twice                              |           |           | ●         | ●         | ●         | ○           |
| Component averages, SQL Server 2022                 |           |           |           | ●         | ●         | ●           |
| Pickup with no lab result stops the settlement      |           |           |           | ●         | ●         |             |
| Deductions cap                                      |           |           |           | ●         |           | ●           |
| 1099 totals                                         |           |           |           |           |           | ●           |
| Blank lab value                                     |           |           |           |           |           | ●           |
| **Certain faults**                                  | **1**     | **3**     | **6**     | **8**     | **7**     | **8**       |

#### Closed defects the record does not back up

Of 18 defects closed against nightly tests, the record backs eight, backs three in part, and does not back seven.

- **Reopen as PoolLine faults:** BD-211 (month-end pool, closed as flaky), BD-206 (driver hours, closed as a one-off), BD-221 (lender balance), BD-224 (the cent) and BD-277 (blank lab value, closed as our equipment).

- **Reopen until proven:** BD-236 (same tank twice). It was closed on 17 clean nights, but nine of those ran a build without the fix.

- **Right only in part:** BD-263 (deductions cap, fixed in 7.1.1 but not 7.2), BD-251 (nine tests blamed on our new bench; four were PoolLine and one is still open) and BD-225 (the new premium bands were never checked against the change request).

- **Ours, not yours:** BD-253. Two of our tests share a ticket number.

#### Not failed yet, but heading that way

**Closing the month.** The test closes a month for 312 producers and has a 10-minute limit. It has slowed in four steps, each tied to a PoolLine change. Our faster bench, in use since April, hides it: the test now takes 8 minutes there, and I estimate 14 on the older kind of server most co-ops run, twice what it took last September. Co-op 04 has 312 producers, an older server, and an open complaint about this (BD-275).

#### What I cannot tell you

- **How large any error is.** Our system did not keep the figures, so I cannot put dollars on anything here.

- **Whether 7.1 or 7.2 is sound on older servers.** Fourteen co-ops run SQL Server 2016, and we have tested nothing on it since April 26. Four run SQL Server 2019, which we never tested.

- **Whether the wrong component averages reach anyone's pay,** or which lab file type loses its value. Dmitri can settle both.

- **Whether the driver hours fault is PoolLine or our test,** on the test runs alone. Co-op 15's ticket points to PoolLine.

- **That the co-op complaints were caused by these faults.** They match on symptom and date. That is not proof.

**What I propose on our side before December 7, none of it needing Dmitri:** run 7.2 on the old bench with SQL Server 2016; run it on the evening of November 30; put the rounding answers back; repeat the double-posting test until it has 30 clean runs; and report first tries and every parked test from now on.

## PoolLine\_test\_evidence.xlsx

[Open the file](output/PoolLine_test_evidence.xlsx) · Excel workbook, 269 KB

**Sheet: Read me**

| PoolLine nightly test history: the evidence |   |
|---|---|
| Record: 1 September 2025 to 15 November 2026. Written for Dmitri Chapman, behind the memo to Svetlana Boudreaux. |   |
| Where to look |   |
| Tests 3+ nights | The 39 tests that failed on three or more nights: whose fault, build, status, and the runs that show it. |
| Faults and releases | The 15 PoolLine faults behind 17 of those tests, and which releases carried each. |
| Closures | Every defect closed against a nightly test, and six co-op tickets that match a fault. |
| 7.2 plan | The three fixes, what is left, and how to prove each one. |
| Monthly | One measure all the way through, beside the monthly reports. |
| Heading for failure | Month close timing, and dates on which something is due to fail. |
| Cannot tell | What the record does not settle, and what would settle it. |
| All tests | All 188 tests that have been in the suite, with nights failed and longest time against limit. |
| Run grid | One line per run, one column per test of the 39. Filter by build to check any claim. |
| Failures | One line per test per run that did not pass first time. The counts elsewhere are formulas on this sheet. |
| How things are counted |   |
| Failed | The first try did not pass. Bench B tries a failed test again up to twice; bench A never did. Only first tries compare across both. |
| Night | A nightly run on main. Both benches ran 13 to 26 April 2026; a test failing on both that night is one night. |
| Whose fault | Set from the error signature (the sig code), then checked against what else changed: same build with a changed test, same build on the other bench, or a new build with the same test. |
| Same measure | The 128 tests present on the first and last night and able to run on both benches. First tries. Parked tests included. Bench A to 26 April 2026, bench B from 27 April, as in the monthly reports. |
| Passes wrongly | PRC-013 and PRC-018 have passed since 19 February 2026 only because their expected answers were changed to match PoolLine. They are added back as a separate column so you can take them out. |
| Came in: exact or range | For a fault that fails every run, the build is the first failing one if the one before was clean. For an intermittent fault the range goes back far enough that so many clean nights in a row would be less than a 5 percent chance (14 nights for TK-030, 19 for SYN-012, 21 for DED-007). |
| Build log points to | The change in that range that touches the same thing. It is a pointer, not proof. |
| Codes in Run grid | P passed first try. F failed check. E could not finish. FP failed then passed on retry. FFP passed on third. FFF or EEE failed all three. S skipped. Blank: not in the suite or run aborted. |
| Old test numbers | Pay tests were renumbered on 2 March 2026. Results before then are shown under the new number. The former number is in Tests 3+ nights. |
| What is not in the record |   |
| Amounts | The harness replaces numbers with # in error messages and the raw messages were not kept. Nothing here can say how far out a figure was. |
| Builds never run | 4377, 4378 and 4379 were never tested. The bench could not fetch from 28 October to 5 November and ran 4376 each night. |
| SQL Server 2016 | Nothing has run on SQL Server 2016 since 26 April 2026 (build 4262). No 7.1, 7.1.1 or 7.2 build has been tested on it. SQL Server 2019 was never tested in this record. |
| RPT-012 | Label printing has been skipped on every bench B run. Last tested 26 April 2026. |
| Check on the arithmetic | Counting the old way (final try, parked tests left out) reproduces all 14 monthly reports exactly. |

**Sheet: Tests 3+ nights**

| Every test that failed on three or more nights |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 39 tests: 17 PoolLine, 9 the test, 13 the bench. LAB-006 counts as PoolLine; its first four nights were the bench. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Former ID (to 1 Mar 2026) | What it checks | Whose fault | Nights: PoolLine | Nights: test | Nights: bench | Nights: one-off | Nights failed in all | What goes wrong | Last clean run before | First failing run | Came in: what the runs support | Build log points to | Last failing nightly run | Fixed in |
| SET-009 | PAY-014 | Settlement goes to current pool: Post a settlement at run time; pool period is that of the run date | PoolLine | 10 | 0 | 0 | 0 | 10 | A settlement posted after midnight UTC (7 pm Eastern in winter, 8 pm in summer) on the last day of a month lands in next month's pool. | A0405, 2025-11-29, build 4173 | A0406, 2025-11-30, build 4173 | 4160 to 4173. Only a month-end evening can show it: 31 Oct 2025 passed on 4159, 30 Nov failed on 4173. | 4167: posting time now stored in UTC, bank file needs it | B0215, 2026-10-31, build 4376 | Not fixed |
| DED-012 | PAY-033 | Deductions over gross pay: Advance taken first, then deductions capped at what is left | PoolLine | 139 | 0 | 0 | 0 | 139 | Deductions are taken past what is left after the advance. | B0076, 2026-06-23, build 4296 | B0077, 2026-06-24, build 4298 | 4298 exactly | 4298: gross pay cap moved ahead of the advance | B0233, 2026-11-15, build 4389 | 4346 on the 7.1 branch only. Never carried to main. |
| RPT-008 |   | 1099 totals by payee: Each payee total equals 12 months of ledger | PoolLine | 122 | 0 | 0 | 0 | 122 | 1099 totals by payee do not match 12 months of ledger. | B0093, 2026-07-10, build 4306 | B0098, 2026-07-15, build 4311 | 4309 to 4311. The bench was down 11 to 14 July. 4307 is clear because the 7.1 branch was cut from it and passes. | 4309: 1099 and year totals read from the new ledger view | B0233, 2026-11-15, build 4389 | Not fixed |
| LAB-006 |   | Component file, all layouts: Every layout version loads, solids-not-fat filled | PoolLine | 72 | 0 | 4 | 0 | 76 | Solids-not-fat is left blank when at least one lab file layout is loaded. | B0152, 2026-09-02, build 4341 | B0153, 2026-09-03, build 4342 | 4342 exactly | 4342: version 4 file layout added | B0233, 2026-11-15, build 4389 | Not fixed |
| LAB-010 |   | Component averages, weighted by pounds: Weighted average from SQL view | PoolLine | 211 | 0 | 0 | 0 | 211 | Component averages weighted by pounds come out wrong on SQL Server 2022. | Bench B: B0001, 2026-04-12, build 4193. Bench A: passes throughout, last A0564 on 4262 | B0002, 2026-04-13, build 4258 | 4258 exactly, and only on SQL Server 2022 | 4258: new SQL driver, saved queries moved to views | B0233, 2026-11-15, build 4389 | Not fixed |
| DED-007 | PAY-029 | Milk assignment to lender: Paid to lender, balance reduced | PoolLine | 36 | 0 | 0 | 0 | 36 | Lender assignment balance is sometimes wrong after a settlement. | A0477, 2026-02-02, build 4211 | A0478, 2026-02-03, build 4212 | 4191 to 4212. Intermittent (about 1 run in 8), so the start is a range. | 4201: balance recalculated by a background job | B0190, 2026-10-06, build 4367 | 4291 was meant to fix it and did not |
| PRC-013 |   | Butterfat value per producer: Each producer line rounded half up to the cent (statement rule 4) | PoolLine | 9 | 0 | 0 | 0 | 9 | Half cents on producer value lines round to the even cent, not up. Statement rule 4 says half up. | A0484, 2026-02-09, build 4216 | A0485, 2026-02-10, build 4217 | 4217 exactly | 4217: our own money routines dropped for the shared decimal library | A0493, 2026-02-18, build 4222 | Not fixed |
| PRC-018 |   | Protein and other solids value, whole pool: Producer lines rounded half up, pool total is sum of lines | PoolLine | 9 | 0 | 1 | 0 | 10 | Same rounding fault as PRC-013, across the whole pool. | A0484, 2026-02-09, build 4216 | A0485, 2026-02-10, build 4217 | 4217 exactly | 4217: our own money routines dropped for the shared decimal library | A0493, 2026-02-18, build 4222 | Not fixed |
| TK-021 |   | Overnight haul, elapsed minutes: Depart 22:00 evening before run date, arrive 05:30; elapsed minutes for driver hours | PoolLine | 3 | 0 | 1 | 0 | 4 | Driver minutes on an overnight haul are an hour out when the clocks change. | A0377, 2025-11-01, build 4159 | A0378, 2025-11-02, build 4159 | 4159 or earlier. No clock change fell between the start of the record and 2 Nov 2025, so the start cannot be seen. | Not in this record | B0216, 2026-11-01, build 4376 | Not fixed |
| SYN-012 |   | Two handhelds post same tank: One ticket row kept, second device told | PoolLine | 36 | 0 | 1 | 0 | 37 | Two handhelds can post the same tank, leaving two tickets for one pickup. | A0532, 2026-03-29, build 4244 | A0533, 2026-03-30, build 4245 | 4233 to 4245. Intermittent (about 1 run in 7), so the start is a range. | 4243: ticket upload runs on two threads | B0200, 2026-10-16, build 4374 | 4377, not yet proven |
| SET-015 | PAY-017 | Pickup with no component row: Blank component row settles at estimate | PoolLine | 123 | 0 | 0 | 0 | 123 | Settlement of a pickup that has no component row stops with a database error instead of settling at estimate. | A0550, 2026-04-12, build 4257 | A0551, 2026-04-13, build 4258 | 4258 exactly | 4258: new SQL driver, saved queries moved to views | B0136, 2026-08-17, build 4329 | 4330 |
| TK-030 |   | Concurrent edit, office and route desk: Second save refused, first kept | PoolLine | 33 | 0 | 1 | 0 | 34 | When two people edit the same ticket, the second save is not always refused. | A0415, 2025-12-09, build 4180 | A0416, 2025-12-10, build 4181 | 4173 to 4181. Intermittent (about 1 run in 5), so a run of clean nights before the first failure does not clear those builds. See Read me. | 4179: edit lock moved from page to session | B0032, 2026-05-10, build 4270 | 4271 |
| DED-003 | PAY-022 | Deduction with blank end date: Null end date runs on | PoolLine | 50 | 0 | 0 | 0 | 50 | A deduction with a blank end date stops with a database error. | A0550, 2026-04-12, build 4257 | A0551, 2026-04-13, build 4258 | 4258 exactly | 4258: new SQL driver, saved queries moved to views | B0054, 2026-06-01, build 4283 | 4284 |
| WT-006 |   | Blank second weigh: Null second weigh treated as open ticket | PoolLine | 50 | 0 | 1 | 0 | 51 | A ticket with a blank second weigh stops with a database error. | A0550, 2026-04-12, build 4257 | A0551, 2026-04-13, build 4258 | 4258 exactly | 4258: new SQL driver, saved queries moved to views | B0054, 2026-06-01, build 4283 | 4284 |
| WT-003 |   | Metric scale ticket: Kilograms converted, 2.20462 | PoolLine | 38 | 0 | 1 | 0 | 39 | Kilogram tickets converted at 2.2 instead of 2.20462, so weights come out about 1 lb light in every 500. | None in the record | A0312, 2025-09-01, build 4118 | 4118 or earlier. Already failing on the first night of the record; BD-201 was opened 2025-08-20. | Not in this record | A0353, 2025-10-08, build 4146 | 4147 |
| SYN-007 |   | Route change pushed to handheld: New stop on device | PoolLine | 10 | 0 | 2 | 0 | 12 | Last stop missing on the handheld after a route push. | A0379, 2025-11-03, build 4160 | A0380, 2025-11-04, build 4161 | 4161 exactly | 4161: route push sends all stops in one packet | A0389, 2025-11-13, build 4167 | 4168 |
| PRC-010 |   | Price correction, prior month: Correction shown as own line | PoolLine | 10 | 0 | 0 | 0 | 10 | A price correction shows twice. | B0026, 2026-05-04, build 4266 | B0027, 2026-05-05, build 4267 | 4267 exactly | 4267: correction screen saves in one step | B0036, 2026-05-14, build 4273 | 4274 |
| PRC-002 |   | Skim price from components: Skim value per cwt from protein, other solids | Test | 0 | 3 | 0 | 0 | 3 | Expected price was out of date after the 1 December federal order change. | A0406, 2025-11-30, build 4173 | A0407, 2025-12-01, build 4175 | Test out of date from 4175 (CR-109) | 4175: composition factors changed on purpose | A0409, 2025-12-03, build 4176 | Test, 2025-12-04 (r622) |
| PRC-003 |   | Producer component value, standard milk: Value per cwt at standard composition | Test | 0 | 3 | 0 | 0 | 3 | As PRC-002. | A0406, 2025-11-30, build 4173 | A0407, 2025-12-01, build 4175 | Test out of date from 4175 (CR-109) | 4175: composition factors changed on purpose | A0409, 2025-12-03, build 4176 | Test, 2025-12-04 (r622) |
| PRC-006 |   | Quality premium by SCC band: Premium per cwt for each band | Test | 0 | 7 | 0 | 0 | 7 | Expected premium was out of date after the 2026 quality bands went in. | A0486, 2026-02-11, build 4217 | A0487, 2026-02-12, build 4218 | Test out of date from 4218 (CR-118) | 4218: 2026 quality premium bands, changed on purpose | A0493, 2026-02-18, build 4222 | Test, 2026-02-19 (r628) |
| PRC-007 |   | Quality premium, plate count and SCC: Combined premium | Test | 0 | 7 | 0 | 0 | 7 | As PRC-006. | A0486, 2026-02-11, build 4217 | A0487, 2026-02-12, build 4218 | Test out of date from 4218 (CR-118) | 4218: 2026 quality premium bands, changed on purpose | A0493, 2026-02-18, build 4222 | Test, 2026-02-19 (r628) |
| RPT-006 |   | Year-to-date pay summary: Year heading and totals | Test | 0 | 5 | 0 | 0 | 5 | The year 2025 was typed into the test. | A0441, 2025-12-31, build 4190 | A0442, 2026-01-01, build 4190 | Test wrong from 1 Jan 2026 | No build | A0446, 2026-01-05, build 4191 | Test, 2026-01-06 (r624) |
| SYN-004 |   | Upload with weak signal: Upload resumes, done banner shown | Test | 0 | 33 | 1 | 0 | 34 | Fixed pause too short on slow nights. | A0320, 2025-09-09, build 4124 | A0321, 2025-09-10, build 4125 | Test, from before the record | No build | A0457, 2026-01-13, build 4197 | Test, 2026-01-16 (r625) |
| TK-014 |   | Reopen posted ticket and reweigh: Ticket reopened, net recalculated, reposted | Test | 0 | 32 | 1 | 0 | 33 | The test shares ticket T-90417 with WT-008. If WT-008 has already run on the same worker, the ticket is in the way. | B0016, 2026-04-24, build 4262 | B0017, 2026-04-25, build 4262 | Test, from harness 4 and shuffled order (r634, bench B). First seen 2026-04-25 on 4262. | No build | B0222, 2026-11-07, build 4381 | Not fixed |
| UI-002 |   | Ticket grid paging: Page 4 shows rows 151-200 | Test | 0 | 41 | 1 | 0 | 42 | Fixed pause too short on slow nights. | A0313, 2025-09-02, build 4118 | A0314, 2025-09-03, build 4119 | Test, from before the record | No build | A0459, 2026-01-15, build 4198 | Test, 2026-01-16 (r625) |
| UI-005 |   | Live load board refresh: New load appears | Test | 0 | 27 | 1 | 0 | 28 | Fixed pause too short on slow nights. | A0314, 2025-09-03, build 4119 | A0315, 2025-09-04, build 4121 | Test, from before the record | No build | A0455, 2026-01-11, build 4191 | Test, 2026-01-16 (r625) |
| LAB-001 |   | Daily component file, one farm: Fat, protein, other solids, SCC stored | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-002 |   | Component file, 60 farms: 60 rows in, none rejected | Bench | 0 | 0 | 4 | 1 | 5 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-003 |   | Late sample replaces estimate: Estimate overwritten, flag set | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-004 |   | Missing sample uses prior average: Average of last three | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-005 |   | SCC over 750,000: Producer flagged | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-007 |   | Duplicate sample number: Second refused | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-008 |   | Lab file resent: No double load | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| LAB-009 |   | Lab poll after midnight: File picked up once | Bench | 0 | 0 | 4 | 0 | 4 | The security certificate on our lab stub ran out. | B0123, 2026-08-04, build 4321 | B0124, 2026-08-05, build 4323 | Bench, 2026-08-05 to 08-08 | No build | B0127, 2026-08-08, build 4324 | Bench, new certificate 2026-08-09 |
| RPT-003 |   | Producer statement PDF: Page image matches reference | Bench | 0 | 0 | 37 | 0 | 37 | Bench B lacked the Arial and Consolas fonts the reference pages were made with. | Bench A: passes throughout. Never passed on bench B before the fonts | B0001, 2026-04-12, build 4193 (control run) | Bench, from the first run on bench B (2026-04-12) | No build | B0041, 2026-05-19, build 4277 | Bench, fonts loaded 2026-05-20 |
| RPT-005 |   | Cheque stub PDF: Page image matches reference | Bench | 0 | 0 | 37 | 0 | 37 | Bench B lacked the Arial and Consolas fonts the reference pages were made with. | Bench A: passes throughout. Never passed on bench B before the fonts | B0001, 2026-04-12, build 4193 (control run) | Bench, from the first run on bench B (2026-04-12) | No build | B0041, 2026-05-19, build 4277 | Bench, fonts loaded 2026-05-20 |
| RPT-009 |   | Assignment remittance PDF: Page image matches reference | Bench | 0 | 0 | 37 | 0 | 37 | Bench B lacked the Arial and Consolas fonts the reference pages were made with. | Bench A: passes throughout. Never passed on bench B before the fonts | B0001, 2026-04-12, build 4193 (control run) | Bench, from the first run on bench B (2026-04-12) | No build | B0041, 2026-05-19, build 4277 | Bench, fonts loaded 2026-05-20 |
| RPT-010 |   | Route sheet PDF: Page image matches reference | Bench | 0 | 0 | 37 | 0 | 37 | Bench B lacked the Arial and Consolas fonts the reference pages were made with. | Bench A: passes throughout. Never passed on bench B before the fonts | B0001, 2026-04-12, build 4193 (control run) | Bench, from the first run on bench B (2026-04-12) | No build | B0041, 2026-05-19, build 4277 | Bench, fonts loaded 2026-05-20 |
| RPT-011 |   | Pool summary PDF: Page image matches reference | Bench | 0 | 0 | 37 | 0 | 37 | Bench B lacked the Arial and Consolas fonts the reference pages were made with. | Bench A: passes throughout. Never passed on bench B before the fonts | B0001, 2026-04-12, build 4193 (control run) | Bench, from the first run on bench B (2026-04-12) | No build | B0041, 2026-05-19, build 4277 | Bench, fonts loaded 2026-05-20 |

… (more columns in the original file)

**Sheet: Faults and releases**

| The 15 PoolLine faults and the releases that carried them |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns C and D are the build log's most likely builds. Where the runs only give a range it is in Tests 3+ nights. TK-021 and WT-003 were there at or before the build shown. "-" means the fault was not in that code. |   |   |   |   |   |   |   |   |   |   |   |
| Fault | In plain words | In main from | Fixed in main | Tests | 6.8.0 (4142) | 6.9.0 (4193) | 7.0.0 (4261) | 7.1.0 (4320) | 7.1.1 (4354) | 7.2 candidate (4387) | What shows it |
| SET-009 | Month-end evening settlements go to next month's pool | 4167 | Open | SET-009 | - | Yes | Yes | Yes | Yes | Yes | 4167 is in every cut from 4183 on. Release runs start at midday and cannot show it. Nightly month-ends: A0406 (4173) to B0215 (4376). |
| DED-012 | Deductions taken past the cap | 4298 | Open | DED-012 | - | - | - | Yes | Fixed (4346) | Yes | 7.1.0: B0099 to B0118 fail (5 of 5). 7.1.1: B0161, B0166, B0169, B0171 pass. 7.2: B0225, B0228, B0230 fail. |
| RPT-008 | 1099 totals wrong | 4309 | Open | RPT-008 | - | - | - | - | - | Yes | All nine 7.1 release runs pass. 7.2: B0225, B0228, B0230 fail. |
| LAB-006 | Solids-not-fat left blank on lab import | 4342 | Open | LAB-006 | - | - | - | - | - | Yes | All nine 7.1 release runs pass. 7.2: B0225, B0228, B0230 fail. |
| LAB-010 | Weighted component averages wrong on SQL Server 2022 | 4258 | Open | LAB-010 | - | - | - | Yes, SQL 2022 | Yes, SQL 2022 | Yes, SQL 2022 | 7.0 release runs pass on bench B (B0003, B0006, B0008). All nine 7.1 runs and all three 7.2 runs fail. |
| DED-007 | Lender assignment balance sometimes wrong | 4201 | Open | DED-007 | - | - | Yes | Yes | Yes | Yes | 7.0.0: B0003 (4260) failed first try. 7.1.0: B0105 (4314) failed twice, passed third. 7.1.1: no failure in 4 runs, and no further fix in the log. 7.2: B0225 (4385) failed first try. |
| PRC-013/018 | Half cents not rounded up on producer lines | 4217 | Open | PRC-013, PRC-018 | - | - | Yes | Yes | Yes | Yes | The rewritten test passes on every 7.0, 7.1 and 7.2 release run, and can only pass with the new rounding: it fails on 6.9.0 (B0001). |
| TK-021 | Driver minutes an hour out at clock change | 4159 | Open | TK-021 | Probable | Yes | Yes | Yes | Yes | Yes | Seen on main 4159 (A0378), 4229 (A0511), 4376 (B0216). No release run fell on a clock change. 6.8 was cut from 4132, before the first sighting; no change to haul minutes is logged between the two. |
| SYN-012 | Same tank posted twice from two handhelds | 4243 | 4377 | SYN-012 | - | - | Yes, by code | Yes | Yes | Fix in, not proven | 7.0 was cut from 4245, the build that first failed (A0533). Its 7 release runs were clean, about a 1 in 3 chance with the fault present. 7.1.0: B0105, B0118. 7.1.1: B0169. 7.2 carries 4377; three clean release runs. |
| SET-015 | Pickup with no component row stops settlement | 4258 | 4330 | SET-015 | - | - | - | Yes | Yes | Fixed | All nine 7.1 release runs fail, including shipped 4320 (B0115, B0118) and 4354 (B0169, B0171). 7.2 passes all three. |
| TK-030 | Second save not refused when two people edit a ticket | 4179 | 4271 | TK-030 | - | Yes | Yes | Fixed | Fixed | Fixed | 6.9: A0422 (4185), A0440 (4187). 7.0: A0543 (4254). 7.1 was cut from 4307, after the fix. |
| DED-003/WT-006 | Blank end date or blank second weigh stops with an error | 4258 | 4284 | DED-003, WT-006 | - | - | - | Fixed | Fixed | Fixed | 7.0 was cut before 4258 and 7.1 after 4284. |
| WT-003 | Kilogram tickets 1 lb light in 500 | 4118 | 4147 | WT-003 | Yes | Fixed | Fixed | Fixed | Fixed | Fixed | 6.8: A0334, A0337, A0342, A0346 all fail; A0346 is shipped build 4142. |
| SYN-007 | Last stop missing after route push | 4161 | 4168 | SYN-007 | - | Fixed | Fixed | Fixed | Fixed | Fixed | 6.8 was cut before 4161 and 6.9 after 4168. |
| PRC-010 | Price correction shows twice | 4267 | 4274 | PRC-010 | - | - | - | Fixed | Fixed | Fixed | 7.0 was cut before 4267 and 7.1 after 4274. |
| Faults carried | Certain (Yes) |   |   |   | 1 | 3 | 6 | 8 | 7 | 8 | Plus one probable in 6.8.0 and one fix not yet proven in 7.2. |
| Month close has also slowed in four steps, at 4171 (6.9.0), 4223 (7.0.0), 4287 (7.1.0) and 4348 (7.2). It has not failed. See Heading for failure. |   |   |   |   |   |   |   |   |   |   |   |
| Which co-ops have what today |   |   |   |   |   |   |   |   |   |   |   |
| Site | Faults on that release | SQL Server | Producers | Release |   |   |   |   |   |   |   |
| Co-op 01 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 172 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 02 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015, LAB-010 | 2022 | 147 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 03 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 51 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 04 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 312 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 05 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 171 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 06 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 177 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 07 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015, LAB-010 | 2022 | 137 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 08 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015, LAB-010 | 2022 | 122 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 09 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, TK-030 | 2019 | 196 | 7.0.0 |   |   |   |   |   |   |   |
| Co-op 10 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2019 | 186 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 11 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 228 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 12 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 82 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 14 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 210 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 15 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2019 | 236 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 16 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 297 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 17 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, TK-030 | 2016 | 165 | 7.0.0 |   |   |   |   |   |   |   |
| Co-op 18 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2019 | 129 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 20 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 164 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 21 | SET-009, TK-021, TK-030 | 2016 | 280 | 6.9.0 |   |   |   |   |   |   |   |
| Co-op 22 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 181 | 7.1.1 |   |   |   |   |   |   |   |
| Co-op 23 | SET-009, DED-007, PRC-013/018, TK-021, SYN-012, SET-015 | 2016 | 83 | 7.1.1 |   |   |   |   |   |   |   |

**Sheet: Closures**

| Every defect closed against a nightly test |   |   |   |   |   |
|---|---|---|---|---|---|
| 18 closures: 8 backed, 3 partly, 7 not backed. Below them, co-op tickets that match a fault in the record. |   |   |   |   |   |
| Defect | Test | Closed as | Does the record back it? | Why | What I would do |
| BD-201 | WT-003 | Fixed, 4147 | Backed | Failed every night to 4146 (A0353), passed every night from 4147 (A0354). | None |
| BD-206 | TK-021 | Bench, one-off | Not backed | It failed again at both clock changes since: A0511 (2026-03-08) and B0216 (2026-11-01). Three out of three. It passed "the next four nights" because the clocks did not change on them. | Reopen against PoolLine. Link BD-230. |
| BD-207 | SYN-007 | Fixed, 4168 | Backed | A0380 to A0389 fail, clean from A0390 (4168). | None |
| BD-209 | Whole night | Bench | Backed | 57 tests failed in A0395 with "no space left on device" from part way through. Same build 4168 was clean the night before. | None |
| BD-211 | SET-009 | Cannot reproduce, flaky | Not backed | It reproduces every time a settlement is posted after midnight UTC on the last day of a month: 10 out of 10. The desk checks were in working hours, when it cannot fail. | Reopen against PoolLine. Link BD-219. |
| BD-214 | TK-030 | Fixed, 4271 | Backed | 33 of 167 runs failed before the fix, none of 182 since. | None |
| BD-216 | RPT-006 | Test corrected | Backed | Build 4191 failed on 5 Jan and passed on 6 Jan with only the test changed. | None |
| BD-221 | DED-007 | Fixed, 4291 | Not backed | First-try failures ran at 20 of 147 before the fix and 16 of 147 after. The note "no failure in the monthly count since" held when written because passes on a retry were counted as passes; B0087 on 4 July then failed all three tries and is in our July report. | Reopen. Link BD-282. |
| BD-224 | PRC-013 PRC-018 | Fixed, 4222 | Not backed | Nothing was fixed. Build 4222 fails on 18 Feb and passes on 19 Feb because we overwrote the expected values from PoolLine's own output (r628). 4222 changed handheld vibration only. | Reopen against PoolLine. Put the old expected values back. Link BD-255. |
| BD-225 | PRC-006 PRC-007 | Test corrected | Partly backed | The premium did change on purpose (CR-118, 4218). But the new expected values were copied from PoolLine, so nothing has checked the bands against CR-118. | Work the expected values out from CR-118 by hand. |
| BD-236 | SYN-012 | Fixed, 4377 | Not backed yet | "17 nights since" 28 October: nine were on build 4376, without the fix (B0212 to B0220), one aborted (B0223), seven had it. The test also ran clean for 20 nights before the fix was installed. | Reopen until the fix has 30 clean first tries in a row, and a run on 4376 shows the fault still appears without it. |
| BD-251 | Nine tests | Bench | Partly backed: 5 of 9 | Right for the five PDF tests (fonts). Wrong for DED-003, WT-006, SET-015 and LAB-010: those came in with build 4258 on the same night. The first three failed on the old bench too. Build log entries 4284 and 4330 are PoolLine fixes under this number. | Reopen for LAB-010. Record SET-015 as shipped in 7.1.0 and 7.1.1. |
| BD-253 | TK-014 | Cannot reproduce | Not backed, but not PoolLine | It reproduces every time WT-008 has run first on the same worker: 34 of 34. Run alone it always passes, which is what was seen. | Change to a test fault. Give TK-014 its own ticket number. |
| BD-258 | PRC-010 | Fixed, 4274 | Backed | B0027 to B0036 fail, clean from B0037 (4274). | None |
| BD-260 | Five PDF tests | Bench | Backed | Build 4277 failed on 19 May and passed on 20 May after the fonts were loaded. | None |
| BD-263 | DED-012 | Fixed, 4346 | Partly backed | True for 7.1.1 (4 of 4 release runs pass). Not true for main or 7.2, which still fail every run. | Reopen for 7.2. |
| BD-272 | LAB-001 to LAB-009 | Bench | Backed | Certificate error on all nine, B0124 to B0127, clean from B0128. | None |
| BD-277 | LAB-006 | Bench, same as BD-272 | Not backed | Different message, one test not nine, and the certificate is good to August 2028. Began with 4342 (B0153) and has failed every main run since. | Reopen against PoolLine. |
| Co-op tickets that match |   |   |   |   |   |
| Defect | Co-op | Standing as | Matches | Why | What I would do |
| BD-219 | Co-op 07 | User error | SET-009 | Saturday 31 January was a month-end evening, and Co-op 07 could have had 6.9.0 since 12 January. 31 settlements in February is what the fault does. | Go back to Co-op 07. |
| BD-230 | Co-op 15 | Cannot reproduce | TK-021 | The Saturday night was 7 to 8 March 2026, when the clocks went forward. An hour over is what wall-clock arithmetic gives. | Go back to Co-op 15. |
| BD-255 | Co-op 06 | User error | PRC-013 PRC-018 | Raised ten days after 7.0.0 shipped with the new rounding. A cent under on some farms is what the fault does. Their spreadsheet was probably right. | Go back to Co-op 06. |
| BD-279 | Co-op 14 | Duplicate of BD-236 | SYN-012 | Right to link. But BD-236 is closed and the fix is not in any release Co-op 14 can have before 7.2. | Keep open until 7.2 is installed there. |
| BD-282 | Co-op 08 | Open | DED-007 | Balance off by one settlement is the fault BD-221 was closed on. | Link to BD-221, reopened. |
| BD-275 | Co-op 04 | Open | SET-018 | 312 producers on SQL Server 2016, the size our close test uses. The test "passes well inside its limit" only on the faster new bench. | See Heading for failure. |
| These are matches of symptom, date and release. The tickets hold too little to prove any one of them. |   |   |   |   |   |

**Sheet: 7.2 plan**

| Three fixes before 7 December, and what is left |   |   |   |   |   |
|---|---|---|---|---|---|
| The three are the faults 7.2 would add to what co-ops have today. All three fail every run, so the next run of the candidate shows whether a fix worked. |   |   |   |   |   |
| Order | Fault | What to change | Why it is here | What proves it | Until it is fixed |
| 1 | DED-012 | Carry the 4346 fix from the 7.1 branch to main and 7.2. | 7.1.1 gave 18 co-ops this fix in September. 7.2 as it stands takes it away. The fix exists and has passed 4 of 4 release runs. | DED-012 passes on the next 7.2 candidate and on main. | Do not ship 7.2 without it. |
| 2 | RPT-008 | Correct the new ledger view (4309), or point the 1099 report back at the old read. | 7.2 is what co-ops will have installed when they print 1099s in January. Fails every run. | RPT-008 passes on the candidate. Also compare a few payees by hand with the ledger. | If it slips: tell co-ops not to print 1099s from 7.2 until a patch. |
| 3 | LAB-006 | Correct the file layout change (4342), or take it out of 7.2. | Lab files come in all the time, the blank is silent, and nothing a co-op does avoids it. A layout that loaded before 3 September no longer does. | LAB-006 passes on the candidate. Find which layouts co-ops' labs send. | If it slips: take 4342 out of 7.2. |
| Next | SET-009 | Work out the pool month from local time. Leave the stored UTC time alone; the bank file needs it. | At every co-op. Fourth because it bites one evening a month and a clear notice avoids it, and because the change sits close to the bank file. | Set the bench clock to 8:30 pm on the last day of a month and run it. The run on 30 November will show the fault as it is. | Before 30 November: tell all 21 co-ops to finish posting by 7 pm Eastern on the last day of the month (6 pm Central). 31 December matters most. |
| Left | DED-007 | Cause not known. Waiting for the post did not cure it. | 20 co-ops. About 1 run in 8. | 30 clean first tries in a row, with a known bad build (4285) failing in the same loop. | Check lender balances against payments after each settlement. |
| Left | PRC-013/018 | Round half up on producer lines, as statement rule 4 says. First put the old expected values back, so the test can see it. | 20 co-ops. One cent on a line, when the sum lands on a half cent. | PRC-013 and PRC-018 pass with the pre-19 February expected values. | Do not tell a co-op its spreadsheet is wrong about a cent. |
| Left | LAB-010 | Correct the averages view on SQL Server 2022. | Co-ops 02, 07 and 08: 406 producers. | LAB-010 passes on bench B. | Those three should check weighted averages by hand. Do not move another co-op to SQL Server 2022. |
| Left | SYN-012 | Nothing more if 4377 holds. | 20 co-ops have the fault now. 7.2 carries the fix. | 30 clean first tries in a row (12 so far), with 4376 failing in the same loop. | Look for twin tickets until 7.2 is installed. |
| Left | TK-021 | Take haul minutes from actual elapsed time, not clock time. | Two nights a year. Next is the night of 13 to 14 March 2027. | Set the bench clock to a change Sunday and run it. | Correct by hand that weekend. |
| Left | SET-018 | Look at the four per-pickup and per-producer reads and writes added to the close. | Not a failure yet. Slowest on older servers. See Heading for failure. | Time the 7.2 candidate on bench A. | Find out how long Co-op 04's close takes. |
| On the bench, none of it needing Dmitri (proposed) |   |   |   |   |   |
|   | Unbox bench A and run the 7.2 candidate on SQL Server 2016. 14 of 21 co-ops use it and no 7.1 or 7.2 build has been tested on it. |   |   |   |   |
|   | Put back the PRC-013 and PRC-018 expected values from before r628. |   |   |   |   |
|   | Loop SYN-012 and DED-007 in the daytime against a known bad build and the candidate. |   |   |   |   |
|   | Give TK-014 its own ticket number. Work out PRC-006 and PRC-007 expected values from CR-118. |   |   |   |   |
|   | Report first tries, and list every parked test with the reason and date, on page one each month. |   |   |   |   |
|   | Run the 7.2 candidate on the evening of 30 November, not at midday. |   |   |   |   |
|   | Keep the raw error messages. |   |   |   |   |
|   | Get label printing (RPT-012) running again. |   |   |   |   |

**Sheet: Monthly**

| Month by month on one measure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns F to N use the same 128 tests, first tries, parked tests included, all the way through. Columns R to T are why the reports read higher. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Nights completed | Report: results counted | Report: not passed | Report: passed | Same measure: first tries | Not passed first try | PoolLine | Test | Bench | One-off | Same measure: passed | Passes wrongly (PRC-013, PRC-018) | PoolLine failures a night | Of which LAB-010 (only bench B can show it) | Last build of the month |
| 2025-09 | 30 | 4020 | 56 | 0.9861 | 3840 | 56 | 30 | 25 | 0 | 1 | 0.9854 | 0 | 1 | 0 | 4139 |
| 2025-10 | 30 | 4020 | 31 | 0.9923 | 3840 | 31 | 8 | 23 | 0 | 0 | 0.9919 | 0 | 0.2667 | 0 | 4159 |
| 2025-11 | 30 | 4020 | 94 | 0.9766 | 3840 | 90 | 12 | 21 | 53 | 4 | 0.9766 | 0 | 0.4 | 0 | 4173 |
| 2025-12 | 31 | 4154 | 36 | 0.9913 | 3968 | 36 | 6 | 29 | 0 | 1 | 0.9909 | 0 | 0.1935 | 0 | 4190 |
| 2026-01 | 29 | 3886 | 21 | 0.9946 | 3712 | 21 | 6 | 14 | 0 | 1 | 0.9943 | 0 | 0.2069 | 0 | 4210 |
| 2026-02 | 28 | 4272 | 43 | 0.9899 | 3584 | 43 | 29 | 14 | 0 | 0 | 0.988 | 20 | 1.75 | 0 | 4225 |
| 2026-03 | 31 | 4944 | 17 | 0.9966 | 3968 | 17 | 15 | 0 | 0 | 2 | 0.9957 | 62 | 2.4839 | 0 | 4245 |
| 2026-04 | 30 | 4589 | 16 | 0.9965 | 3840 | 93 | 72 | 0 | 20 | 1 | 0.9758 | 60 | 4.4 | 0.1333 | 4263 |
| 2026-05 | 31 | 4631 | 15 | 0.9968 | 3968 | 251 | 150 | 5 | 95 | 1 | 0.9367 | 62 | 6.8387 | 1 | 4282 |
| 2026-06 | 30 | 4560 | 21 | 0.9954 | 3840 | 94 | 74 | 5 | 11 | 4 | 0.9755 | 59 | 4.4333 | 1 | 4300 |
| 2026-07 | 27 | 4377 | 6 | 0.9986 | 3456 | 115 | 108 | 6 | 0 | 1 | 0.9667 | 54 | 6 | 1 | 4319 |
| 2026-08 | 31 | 5467 | 37 | 0.9932 | 3968 | 167 | 124 | 5 | 36 | 2 | 0.9579 | 62 | 6 | 1 | 4339 |
| 2026-09 | 29 | 5111 | 5 | 0.999 | 3712 | 125 | 122 | 3 | 0 | 0 | 0.9663 | 58 | 6.2069 | 1 | 4361 |
| 2026-10 | 31 | 5456 | 0 | 1 | 3968 | 137 | 129 | 6 | 0 | 2 | 0.9655 | 62 | 6.1613 | 1 | 4376 |
| 2026-11 | 14 | No report yet |   |   | 1792 | 59 | 57 | 1 | 0 | 1 | 0.9671 | 28 | 6.0714 | 1 | 4389 |
| November 2026 is 14 completed nights, to the 15th. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the report and this measure differ. To March 2026 they agree within 0.2 points. From 14 April 2026 the report leaves out parked tests (column S) and counts a retry as a pass (column R). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The reports' early lows were mostly not PoolLine: three tests with fixed pauses (September to January) and a full disk (19 November). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| April to May is a real jump. Build 4258 brought in four failing tests on 13 April. One of them, LAB-010, shows only on bench B; column O lets you take it out and the answer does not change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May's test and bench columns: PDF fonts on bench B until 20 May. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column Q uses the build log's most likely builds. September leaves out TK-021, which was probably there but not yet seen. November leaves out SYN-012, whose fix is in but not proven. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Heading for failure**

| Not failed yet, but on the way |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SET-018 closes a full month for 312 producers. Its limit is 600 seconds. It has passed every run. No other test is drifting toward its limit (see All tests). |   |   |   |   |   |   |   |
| Bench | From build | To build | Nightly runs | Average, seconds | Longest, seconds | Step up | What went in at that build |
| A | 4118 | 4170 | 83 | 409.718 | 443.5 |   | Start of the record |
| A | 4171 | 4222 | 89 | 448.758 | 484 | 39.0404 | 4171: pickup detail lines read back and checked during close. In 6.9.0. |
| A | 4223 | 4262 | 63 | 520.005 | 563.3 | 71.2463 | 4223: audit row written for every ledger line. In 7.0.0. |
| B | 4258 | 4286 | 57 | 300.126 | 321.8 |   | Same code, faster bench. The slowing is hidden from here. |
| B | 4287 | 4347 | 93 | 373.855 | 411.7 | 73.7285 | 4287: over-order premium worked out per producer during close. In 7.1.0. |
| B | 4348 | 4389 | 61 | 485.813 | 543.6 | 111.958 | 4348: assignments read again for each producer during close. In 7.2 only. |
| What it would be on the old bench |   |   |   |   |   |   |   |
| A to B |   |   |   | 1.72 |   |   | Old bench time divided by new bench time, 13 to 26 April, same builds both benches each night |
| 7.1 code |   |   |   | 643.03 |   |   | Estimate, seconds. Over the 600 limit. Co-op 04 says close has been slower again since 7.1 (BD-275). |
| 7.2 code |   |   |   | 835.599 |   |   | Estimate, seconds. About twice September 2025. 14 of 21 co-ops run SQL Server 2016, as the old bench did. |
| It is an estimate until the candidate is run on bench A. The 600 seconds is our test limit, not a PoolLine limit: past it a co-op sees a slow close, not an error. |   |   |   |   |   |   |   |
| Dates on which something is due to fail |   |   |   |   |   |   |   |
| 30 Nov 2026 | SET-009, if any settlement is posted after 7 pm Eastern. Again 31 December and every month-end. |   |   |   |   |   |   |
| January 2027 | RPT-008, when co-ops on 7.2 print 1099s. |   |   |   |   |   |   |
| 14 Mar 2027 | TK-021, clocks go forward. Hauls on the night of the 13th. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Cannot tell**

| What the record does not settle |   |   |
|---|---|---|
| Question | Why not | What would settle it |
| How far out any figure was | The harness replaces numbers with # and the raw messages were not kept. | Rerun each failing test by hand on 4387 and write the figures down. |
| Whether the SQL Server 2022 averages reach anyone's pay | The settlement and price tests pass on the same bench, but they use their own data. | Dmitri to say where PoolLine uses the averages view. Compare one settlement at Co-op 02, 07 or 08 by hand. |
| Which lab file layout loses solids-not-fat | LAB-006 loads every layout in one test and reports one failure. | Load each layout alone on 4387. |
| Whether the double-post fix works | 12 clean runs. The fault failed only about 1 run in 7. | 30 clean first tries, with 4376 failing in the same loop. |
| Why the lender balance still goes wrong | Failures look the same before and after 4291. | Dmitri, with a loop that fails. |
| When the driver minutes fault came in | No clock change between 1 September and 2 November 2025. It is in 4159 and may be years old. | Run the test on 4142 with the clock set to a change Sunday. |
| Whether the driver minutes fault is PoolLine or the test | Figures not kept. BD-230 points at PoolLine. | Same run, read by hand. Real elapsed time that March night was 6.5 hours, not 7.5. |
| Whether the 2026 quality premium bands are right | The expected answers for PRC-006 and PRC-007 were copied from PoolLine. | Work them out from CR-118. |
| Whether 7.1, 7.1.1 or 7.2 works on SQL Server 2016 or 2019 | Bench A (2016) last ran on 26 April with 4262. 2019 was never tested in this record. | Run 7.2 on bench A. Find a 2019 machine. |
| Anything that broke only in 4377, 4378 or 4379 | Never run. | Nothing needed unless a later build raises a question; their changes are in 4381 and later. |
| Whether labels print | RPT-012 skipped since 26 April. Co-op 22 has a label printer ticket open (BD-284), with nothing in the record to link it. | Connect the label printer to bench B. |
| Whether co-ops still on 6.8.0 had the right 1 December factors | CR-109 took effect 1 December; the first release carrying it, 6.9.0, shipped 12 January. How co-ops were covered in between is not in the files. | Blacklog to confirm. |
| Whether any co-op ticket was caused by the fault it matches | Symptom, date and release fit. The tickets hold little else. | A database copy from each co-op. |

**Sheet: All tests**

| Every test that has been in the suite |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nights failed on first try, by whose fault. Longest is the longest passing time on either bench. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Area | Title | Catalogue status | Nights run | Nights: PoolLine | Nights: test | Nights: bench | Nights: one-off | Last run | First try of last run | Longest, seconds | Limit, seconds | Longest as share of limit |
| DED-001 | Deductions | Flat deduction | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 94.7 | 120 | 0.7892 |
| DED-002 | Deductions | Per-cwt promotion deduction | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 65.2 | 120 | 0.5433 |
| DED-003 | Deductions | Deduction with blank end date | Active | 432 | 50 | 0 | 0 | 0 | B0233 | Passed | 85 | 120 | 0.7083 |
| DED-004 | Deductions | Deduction starts mid-period | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 58 | 120 | 0.4833 |
| DED-005 | Deductions | Co-op dues and capital retain | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 49.8 | 120 | 0.415 |
| DED-006 | Deductions | Deduction order | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 41.4 | 120 | 0.345 |
| DED-007 | Deductions | Milk assignment to lender | Active | 432 | 36 | 0 | 0 | 0 | B0233 | Passed | 84.4 | 180 | 0.4689 |
| DED-008 | Deductions | Two assignments one producer | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 34.7 | 180 | 0.1928 |
| DED-009 | Deductions | Assignment paid off | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 29.2 | 180 | 0.1622 |
| DED-010 | Deductions | Insurance deduction, monthly | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 80.3 | 120 | 0.6692 |
| DED-011 | Deductions | Garnishment | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 78.1 | 180 | 0.4339 |
| DED-012 | Deductions | Deductions over gross pay | Known issue | 432 | 139 | 0 | 0 | 0 | B0233 | Failed | 58 | 180 | 0.3222 |
| DED-013 | Deductions | Supplies charged from co-op store | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 82.5 | 120 | 0.6875 |
| DED-014 | Deductions | Deduction history | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 28.4 | 120 | 0.2367 |
| LAB-001 | Lab import | Daily component file, one farm | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 77.4 | 120 | 0.645 |
| LAB-002 | Lab import | Component file, 60 farms | Active | 432 | 0 | 0 | 4 | 1 | B0233 | Passed | 38.3 | 180 | 0.2128 |
| LAB-003 | Lab import | Late sample replaces estimate | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 92.5 | 120 | 0.7708 |
| LAB-004 | Lab import | Missing sample uses prior average | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 84.8 | 120 | 0.7067 |
| LAB-005 | Lab import | SCC over 750,000 | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 77.3 | 120 | 0.6442 |
| LAB-006 | Lab import | Component file, all layouts | Quarantine | 432 | 72 | 0 | 4 | 0 | B0233 | Failed | 76.4 | 180 | 0.4244 |
| LAB-007 | Lab import | Duplicate sample number | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 63.8 | 120 | 0.5317 |
| LAB-008 | Lab import | Lab file resent | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 73.1 | 120 | 0.6092 |
| LAB-009 | Lab import | Lab poll after midnight | Active | 432 | 0 | 0 | 4 | 0 | B0233 | Passed | 32.1 | 180 | 0.1783 |
| LAB-010 | Lab import | Component averages, weighted by pounds | Quarantine | 432 | 211 | 0 | 0 | 0 | B0233 | Failed | 56.2 | 180 | 0.3122 |
| LAB-011 | Lab import | Manual component entry | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 81.4 | 120 | 0.6783 |
| LAB-012 | Lab import | Freeze point added-water test | Active | 432 | 0 | 0 | 1 | 0 | B0233 | Passed | 37.5 | 120 | 0.3125 |
| PRC-001 | Prices and pool | Class price table load | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 87.4 | 120 | 0.7283 |
| PRC-002 | Prices and pool | Skim price from components | Active | 432 | 0 | 3 | 0 | 0 | B0233 | Passed | 85.8 | 120 | 0.715 |
| PRC-003 | Prices and pool | Producer component value, standard milk | Active | 432 | 0 | 3 | 0 | 0 | B0233 | Passed | 53 | 120 | 0.4417 |
| PRC-004 | Prices and pool | Butterfat price entry | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 51.1 | 120 | 0.4258 |
| PRC-005 | Prices and pool | Producer price differential by county | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 55.2 | 120 | 0.46 |
| PRC-006 | Prices and pool | Quality premium by SCC band | Active | 432 | 0 | 7 | 0 | 0 | B0233 | Passed | 52.1 | 120 | 0.4342 |
| PRC-007 | Prices and pool | Quality premium, plate count and SCC | Active | 432 | 0 | 7 | 0 | 0 | B0233 | Passed | 91.9 | 120 | 0.7658 |
| PRC-008 | Prices and pool | Volume premium tiers | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 53.1 | 120 | 0.4425 |
| PRC-009 | Prices and pool | Over-order premium spread | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 26.2 | 120 | 0.2183 |
| PRC-010 | Prices and pool | Price correction, prior month | Active | 432 | 10 | 0 | 0 | 0 | B0233 | Passed | 31.2 | 120 | 0.26 |
| PRC-011 | Prices and pool | Negative differential month | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 73.8 | 120 | 0.615 |
| PRC-012 | Prices and pool | Hauling subsidy rate | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 92.7 | 120 | 0.7725 |
| PRC-013 | Prices and pool | Butterfat value per producer | Active | 432 | 9 | 0 | 0 | 0 | B0233 | Passed | 59.3 | 180 | 0.3294 |
| PRC-014 | Prices and pool | Protein value per producer | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 59 | 180 | 0.3278 |
| PRC-015 | Prices and pool | Pool value equals sum of classes | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 62 | 180 | 0.3444 |
| PRC-016 | Prices and pool | Handler blend, two handlers | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 76.7 | 180 | 0.4261 |
| PRC-017 | Prices and pool | Price table locked after close | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 39.3 | 120 | 0.3275 |
| PRC-018 | Prices and pool | Protein and other solids value, whole pool | Active | 432 | 9 | 0 | 1 | 0 | B0233 | Passed | 143.7 | 240 | 0.5988 |
| RPT-001 | Reports | Daily receiving report | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 42.1 | 180 | 0.2339 |
| RPT-002 | Reports | Shrink report | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 44.1 | 180 | 0.245 |
| RPT-003 | Reports | Producer statement PDF | Active | 432 | 0 | 0 | 37 | 0 | B0233 | Passed | 52.7 | 180 | 0.2928 |
| RPT-004 | Reports | Component trend by producer | Retired | 264 | 0 | 0 | 0 | 0 | B0047 | Passed | 35.8 |   |   |
| RPT-005 | Reports | Cheque stub PDF | Active | 432 | 0 | 0 | 37 | 0 | B0233 | Passed | 29 | 180 | 0.1611 |
| RPT-006 | Reports | Year-to-date pay summary | Active | 432 | 0 | 5 | 0 | 0 | B0233 | Passed | 46.9 | 180 | 0.2606 |
| RPT-007 | Reports | Hauler pay report | Active | 432 | 0 | 0 | 0 | 1 | B0233 | Passed | 86.2 | 180 | 0.4789 |
| RPT-008 | Reports | 1099 totals by payee | Known issue | 432 | 122 | 0 | 0 | 0 | B0233 | Failed | 167.9 | 240 | 0.6996 |
| RPT-009 | Reports | Assignment remittance PDF | Active | 432 | 0 | 0 | 37 | 0 | B0233 | Passed | 77.6 | 180 | 0.4311 |
| RPT-010 | Reports | Route sheet PDF | Active | 432 | 0 | 0 | 37 | 0 | B0233 | Passed | 57.5 | 180 | 0.3194 |
| RPT-011 | Reports | Pool summary PDF | Active | 432 | 0 | 0 | 37 | 0 | B0233 | Passed | 42.8 | 180 | 0.2378 |
| RPT-012 | Reports | Label print, sample bottles | Active | 235 | 0 | 0 | 0 | 0 | A0564 | Passed | 92.7 | 120 | 0.7725 |
| SET-001 | Settlement | Advance settlement | Active | 432 | 0 | 0 | 0 | 0 | B0233 | Passed | 135.6 | 240 | 0.565 |

… (131 more rows in the original file)

**Sheet: Run grid**

| Every run, and how each of the 39 tests did in it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P passed first try. F failed, E could not finish. Second and third letters are retries on bench B. Last three columns feed the chart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Bench | Run | Started | Branch | Build | Suite | Status | In monthly count | Trigger | SET-009 | DED-012 | RPT-008 | LAB-006 | LAB-010 | DED-007 |
| 2025-09 | A | A0312 | 2025-09-01 20:47 | main | 4118 | r611 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0313 | 2025-09-02 20:46 | main | 4118 | r611 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0314 | 2025-09-03 20:46 | main | 4119 | r611 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0315 | 2025-09-04 20:45 | main | 4121 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0316 | 2025-09-05 20:45 | main | 4121 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0317 | 2025-09-06 20:44 | main | 4121 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0318 | 2025-09-07 20:46 | main | 4121 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0319 | 2025-09-08 20:47 | main | 4123 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0320 | 2025-09-09 20:44 | main | 4124 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0321 | 2025-09-10 20:46 | main | 4125 | r612 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0322 | 2025-09-11 20:44 | main | 4127 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0323 | 2025-09-12 20:47 | main | 4128 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0324 | 2025-09-13 20:45 | main | 4128 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0325 | 2025-09-14 20:47 | main | 4128 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0326 | 2025-09-15 20:47 | main | 4129 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0327 | 2025-09-16 20:45 | main | 4130 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0328 | 2025-09-17 20:45 | main | 4130 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0329 | 2025-09-18 20:45 | main | 4131 | r613 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0330 | 2025-09-19 20:44 | main | 4131 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0331 | 2025-09-20 20:44 | main | 4131 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0332 | 2025-09-21 20:45 | main | 4131 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0333 | 2025-09-22 20:44 | main | 4132 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0334 | 2025-09-23 13:03 | rel/6.8 | 4134 | r614 | complete | N | release | P | P | P | P | P | P |
| 2025-09 | A | A0335 | 2025-09-23 20:44 | main | 4133 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0336 | 2025-09-24 20:46 | main | 4133 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0337 | 2025-09-25 12:41 | rel/6.8 | 4134 | r614 | complete | N | release | P | P | P | P | P | P |
| 2025-09 | A | A0338 | 2025-09-25 20:45 | main | 4135 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0339 | 2025-09-26 20:47 | main | 4135 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0340 | 2025-09-27 20:44 | main | 4135 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0341 | 2025-09-28 20:46 | main | 4135 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0342 | 2025-09-29 12:41 | rel/6.8 | 4138 | r614 | complete | N | release | P | P | P | P | P | P |
| 2025-09 | A | A0343 | 2025-09-29 20:47 | main | 4137 | r614 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-09 | A | A0344 | 2025-09-30 20:46 | main | 4139 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0345 | 2025-10-01 20:46 | main | 4140 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0346 | 2025-10-02 12:34 | rel/6.8 | 4142 | r615 | complete | N | release | P | P | P | P | P | P |
| 2025-10 | A | A0347 | 2025-10-02 20:45 | main | 4140 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0348 | 2025-10-03 20:44 | main | 4143 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0349 | 2025-10-04 20:47 | main | 4143 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0350 | 2025-10-05 20:44 | main | 4143 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0351 | 2025-10-06 20:47 | main | 4144 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0352 | 2025-10-07 20:47 | main | 4145 | r615 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0353 | 2025-10-08 20:45 | main | 4146 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0354 | 2025-10-09 20:44 | main | 4147 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0355 | 2025-10-10 20:45 | main | 4148 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0356 | 2025-10-11 20:47 | main | 4148 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0357 | 2025-10-12 20:44 | main | 4148 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0358 | 2025-10-13 20:44 | main | 4149 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0359 | 2025-10-14 20:44 | main | 4150 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0360 | 2025-10-15 20:45 | main | 4150 | r616 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0361 | 2025-10-16 20:45 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0362 | 2025-10-17 20:46 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0363 | 2025-10-18 20:44 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0364 | 2025-10-19 20:44 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0365 | 2025-10-20 20:45 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0366 | 2025-10-21 20:44 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |
| 2025-10 | A | A0367 | 2025-10-22 20:44 | main | 4152 | r617 | aborted | Y | nightly |   |   |   |   |   |   |
| 2025-10 | A | A0368 | 2025-10-23 20:47 | main | 4152 | r617 | complete | Y | nightly | P | P | P | P | P | P |

… (429 more rows and more columns in the original file)

**Sheet: Failures**

| Every test that did not pass first time, run by run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight from the two results files. "Counts as a night" is 1 once per test per night, nightly runs only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Run | Bench | Started | Trigger | Branch | Build | Suite | Test | ID in the export | Tries | Sig | Message | Whose fault | Parked at the time | In the 128 |
| 2025-09 | A0312 | A | 2025-09-01 20:47 | nightly | main | 4118 | r611 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0313 | A | 2025-09-02 20:46 | nightly | main | 4118 | r611 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0314 | A | 2025-09-03 20:46 | nightly | main | 4119 | r611 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0314 | A | 2025-09-03 20:46 | nightly | main | 4119 | r611 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0315 | A | 2025-09-04 20:45 | nightly | main | 4121 | r612 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0315 | A | 2025-09-04 20:45 | nightly | main | 4121 | r612 | UI-005 | UI-005 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0315 | A | 2025-09-04 20:45 | nightly | main | 4121 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0316 | A | 2025-09-05 20:45 | nightly | main | 4121 | r612 | UI-005 | UI-005 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0316 | A | 2025-09-05 20:45 | nightly | main | 4121 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0317 | A | 2025-09-06 20:44 | nightly | main | 4121 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0318 | A | 2025-09-07 20:46 | nightly | main | 4121 | r612 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0318 | A | 2025-09-07 20:46 | nightly | main | 4121 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0319 | A | 2025-09-08 20:47 | nightly | main | 4123 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0320 | A | 2025-09-09 20:44 | nightly | main | 4124 | r612 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0320 | A | 2025-09-09 20:44 | nightly | main | 4124 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0321 | A | 2025-09-10 20:46 | nightly | main | 4125 | r612 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0321 | A | 2025-09-10 20:46 | nightly | main | 4125 | r612 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0322 | A | 2025-09-11 20:44 | nightly | main | 4127 | r613 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0322 | A | 2025-09-11 20:44 | nightly | main | 4127 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0323 | A | 2025-09-12 20:47 | nightly | main | 4128 | r613 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0323 | A | 2025-09-12 20:47 | nightly | main | 4128 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0324 | A | 2025-09-13 20:45 | nightly | main | 4128 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0325 | A | 2025-09-14 20:47 | nightly | main | 4128 | r613 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0325 | A | 2025-09-14 20:47 | nightly | main | 4128 | r613 | UI-005 | UI-005 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0325 | A | 2025-09-14 20:47 | nightly | main | 4128 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0326 | A | 2025-09-15 20:47 | nightly | main | 4129 | r613 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0326 | A | 2025-09-15 20:47 | nightly | main | 4129 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0327 | A | 2025-09-16 20:45 | nightly | main | 4130 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0328 | A | 2025-09-17 20:45 | nightly | main | 4130 | r613 | UI-005 | UI-005 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0328 | A | 2025-09-17 20:45 | nightly | main | 4130 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0329 | A | 2025-09-18 20:45 | nightly | main | 4131 | r613 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0329 | A | 2025-09-18 20:45 | nightly | main | 4131 | r613 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0329 | A | 2025-09-18 20:45 | nightly | main | 4131 | r613 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0330 | A | 2025-09-19 20:44 | nightly | main | 4131 | r614 | WT-001 | WT-001 | E | S002 | ConnectionResetError: app server closed connection | One-off | N | Y |
| 2025-09 | A0330 | A | 2025-09-19 20:44 | nightly | main | 4131 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0331 | A | 2025-09-20 20:44 | nightly | main | 4131 | r614 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0331 | A | 2025-09-20 20:44 | nightly | main | 4131 | r614 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0331 | A | 2025-09-20 20:44 | nightly | main | 4131 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0332 | A | 2025-09-21 20:45 | nightly | main | 4131 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0333 | A | 2025-09-22 20:44 | nightly | main | 4132 | r614 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0333 | A | 2025-09-22 20:44 | nightly | main | 4132 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0334 | A | 2025-09-23 13:03 | release | rel/6.8 | 4134 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | - | Y |
| 2025-09 | A0335 | A | 2025-09-23 20:44 | nightly | main | 4133 | r614 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0335 | A | 2025-09-23 20:44 | nightly | main | 4133 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0336 | A | 2025-09-24 20:46 | nightly | main | 4133 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0337 | A | 2025-09-25 12:41 | release | rel/6.8 | 4134 | r614 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | - | Y |
| 2025-09 | A0337 | A | 2025-09-25 12:41 | release | rel/6.8 | 4134 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | - | Y |
| 2025-09 | A0338 | A | 2025-09-25 20:45 | nightly | main | 4135 | r614 | SYN-004 | SYN-004 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0338 | A | 2025-09-25 20:45 | nightly | main | 4135 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0339 | A | 2025-09-26 20:47 | nightly | main | 4135 | r614 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0339 | A | 2025-09-26 20:47 | nightly | main | 4135 | r614 | UI-005 | UI-005 | E | S001 | TimeoutError: element "#" not visible after # ms | Test | N | Y |
| 2025-09 | A0339 | A | 2025-09-26 20:47 | nightly | main | 4135 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0340 | A | 2025-09-27 20:44 | nightly | main | 4135 | r614 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0340 | A | 2025-09-27 20:44 | nightly | main | 4135 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0341 | A | 2025-09-28 20:46 | nightly | main | 4135 | r614 | UI-002 | UI-002 | E | S032 | TimeoutError: grid row "#" not found after # ms | Test | N | Y |
| 2025-09 | A0341 | A | 2025-09-28 20:46 | nightly | main | 4135 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | N | Y |
| 2025-09 | A0342 | A | 2025-09-29 12:41 | release | rel/6.8 | 4138 | r614 | WT-003 | WT-003 | F | S010 | AssertionError: net\_lbs expected # was # | PoolLine | - | Y |

… (1,510 more rows and more columns in the original file)
