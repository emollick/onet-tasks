# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Saleroom\_5.0\_steering\_memo.docx

[Open the file](output/Saleroom_5.0_steering_memo.docx) · Word document, 39 KB

**To:** Release 5.0 steering committee **From:** QA lead **Date:** Friday, September 11, 2026

**You were told all ten packages would be live before the November sales. They will not be.** I recommend four on Sunday, October 25, three on Sunday, November 22, and three on Sunday, January 10. The four in October are the ones the November sales depend on: the new bidding engine and the new premium, each with the package it cannot run without.

All ten would need 750.5 tester hours by October 21. Three analysts have 401.5. The capacity check in the scope register showed a fit because it counted 7.5 testing hours a day (timesheets show 5.5), no leave or saleroom days, and no retesting, load tests, acceptance or rehearsal. More people would not fix it. Card payments and registration need an outside penetration test, and the first slot ends on October 23, the day after the go or no-go meeting.

#### What goes live, and when

| **Date**        | **Packages**                                                                          | **Why then**                                                                                                                                                                                                                                                                                                                          |
|-----------------|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sun, Oct 25** | Bidding engine 5 (P01), bid book (P10), premium tiers (P02), invoice service (P03)    | The only date that lets engine 5 complete a timed sale before the \$31.0 million evening sale on November 10, as policy requires. The new premium applies to lots closing from November 1. The register has P03 and P10 as “Could”, but P02 does not work without P03, and phone and absentee bids do not reach engine 5 without P10. |
| **Sun, Nov 22** | Card payments to Tessaly (P04), registration and ID check (P05), Lotbridge feed (P06) | Penetration test November 2 to 6, Lotbridge certification November 16 and 17. Meets the November 30 Corvane closure and the year-end promise to our bank. This is the last open Sunday of the year.                                                                                                                                   |
| **Sun, Jan 10** | Phone app 5.0 (P07), catalogue and search (P08), consignor statements (P09)           | In time for the January 15 statement run. Marketing does not want the catalogue before January 4. The app has no date, and today’s app will be tested against engine 5 in October.                                                                                                                                                    |

#### What the later dates cost

- **\$18,000 lost.** Lotbridge pays its launch credit only if the feed is live on November 10. The feed needs 62.5 hours from the one tester who can do it, and he has about 19 before their October 9 deadline.

- **\$6,500 to Corvane,** to keep the old card account open to January 31. We need this even with the switch on November 22: instalments on the November sales run to December 18, and Corvane refuses them after November 30.

- **\$17,820 for one contract tester,** October 13 to November 18. Without one, registration is 16.5 hours short of being ready for the penetration test.

- The last two come to \$24,320 of the \$30,000, leaving \$5,680. The three January packages cost us nothing by waiting.

#### What would stop a release, and what we do then

[TABLE]

**4.8.3 is on nobody’s plan today and has to be.** If 5.0 stopped without it, we would bill the old premium on four sales with low estimates of \$51.8 million: up to \$518,000 short at those estimates (one point on the first \$5 million of each lot).

**Two risks to know about.** The first live sale on engine 5 will be the November 10 evening sale, because no other live sale falls between October 25 and that night. And every tester hour from September 14 to October 9 is assigned. A lost day comes out of October 13 and 14, which I am holding for a third load test. On Friday, October 2, I will tell Susan whether the first pass is finished and engine 5 has passed at 3,000.

#### What I need from you

|     | **Decision**                                                                                                                                                                                         | **Who**                         | **By**                        |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|-------------------------------|
| 1   | Accept the three dates, and correct what the board and the business have been told                                                                                                                   | Steering                        | Today                         |
| 2   | Have 4.8.3 built, for QA by September 30. It takes 26 tester hours, already in the schedule                                                                                                          | Steering, Matthew Foster        | Today                         |
| 3   | Give up the \$18,000 and move the Lotbridge slot to November 16 and 17. Moving it after October 2 costs \$2,500                                                                                      | Steering, Kelly Dixon           | Today; moved by Oct 2         |
| 4   | Spend \$17,820 on the contract tester                                                                                                                                                                | Susan Hughes                    | Signed Sep 18 (latest Sep 25) |
| 5   | Spend \$6,500 on the Corvane extension. They accept no form after that date                                                                                                                          | Susan Hughes, Frances King      | Form in by Oct 30             |
| 6   | Confirm that engine 5 failing its first timed sale counts as a failed service under policy 7.1, so that we may go back. If the answer is no and it fails, the November 10 sale has no online bidding | Director of Technology Delivery | Oct 22, 2:00 (go or no-go)    |
| 7   | Confirm November 2 to 6 with Greywall for the penetration test. After that date they release all three slots                                                                                         | Timothy Stevens                 | Oct 9                         |
| 8   | Confirm the acceptance testers. Clerks: October 5–6, November 5–6. Client Accounting: October 6–8, October 13–15, November 9–11                                                                      | Jorge Khoury, Frances King      | Sep 18                        |

## Saleroom\_5.0\_test\_schedule.xlsx

[Open the file](output/Saleroom_5.0_test_schedule.xlsx) · Excel workbook, 95 KB

**Sheet: Summary**

| Saleroom 5.0 test schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| From Monday 14 September to the release on Sunday 22 November 2026. Draft of Friday 11 September 2026 for Susan Hughes. |   |   |   |   |   |
| It does not all fit. Four of the ten packages go live before the November sales, three on 22 November and three on 10 January. |   |   |   |   |   |
| Package | Goes live | Needed by | Register says | Why that date | What it costs us |
| P01 Bidding engine 5 | 2026-10-25 | 10 Nov | Must | 25 Oct is the only deployment Sunday that lets the engine complete a timed sale (27 Oct to 4 Nov) before the \$31.0m evening sale, as policy 5.1 requires. | Nothing. Promise to the board is kept. |
| P02 Premium tiers | 2026-10-25 | 1 Nov, not 10 Nov | Must | The new rates apply to lots closing online from 1 Nov. Works on Paper closes on 4 Nov. | Nothing |
| P03 Invoice service | 2026-10-25 | With P02 | Could | P02 only works through the new invoice service. It has no switch, so it ships in any 5.0 build. | Nothing. The register should say Must. |
| P10 Bid book | 2026-10-25 | With P01 | Could | The old bid book writes to a table engine 5 does not read. Without P10, phone and absentee bids never reach the engine. | Nothing. The register should say Must. Clerks need training before 10 Nov. |
| P04 Card payments | 2026-11-22 | 30 Nov | Must | Needs a penetration test. The first slot that ends in time for a go or no-go is 2 to 6 Nov. | \$6,500 to keep Corvane open to 31 Jan. Needed in any case: instalments on November sales run to 18 Dec. |
| P05 Registration, ID check | 2026-11-22 | 31 Dec | Should | Same penetration test as P04. | Nothing. Promise to the bank is kept. |
| P06 Lotbridge feed | 2026-11-22 | 10 Nov | Must | October certification needs a finished test summary by noon on 9 Oct. The feed needs 62.5 hours from Juan alone, and at most 19 are there. | \$18,000 launch credit lost. No move fee if we move the slot by 2 Oct. |
| P07 Phone app 5.0 | 2027-01-10 | No date | Should | 83 hours that October and November do not have. App 4.x keeps working through the compatibility layer, tested in October. | Nothing |
| P08 Catalogue and search | 2027-01-10 | January | Could | Marketing will not have it before 4 Jan. | Nothing |
| P09 Consignor statements | 2027-01-10 | 15 Jan | Could | The first run is 15 Jan. The code is in production from 25 Oct but does nothing until a statement run is scheduled. | Nothing |
| Money: the \$30,000 contingency |   |   |   |   |   |
| Item | Amount |   |   | How |   |
| Contractor, 13 Oct to 18 Nov | 17820 |   |   | One tester, 27 working days at 7.5 hours and \$88. The agency minimum is 20 days. |   |
| Corvane extension | 6500 |   |   | Single fee, form due Friday 30 October. |   |
| Left | 5680 |   |   | Covers the \$2,500 fee if the November Lotbridge slot has to move. |   |
| January, in one line |   |   |   |   |   |
| Sunday 10 January 2027: P07, P08 and P09. 214.5 hours left to do after 20 November, 335.5 available from 23 November to 23 December. Go or no-go Thursday 7 January, Susan Hughes. |   |   |   |   |   |
| What is in this workbook |   |   |   |   |   |
| Pick a date | Choose a day and see who is on what, what is on Staging and QA1, and which gates fall due. |   |   |   |   |
| Schedule | Every working day on one sheet, one column for each person. |   |   |   |   |
| Assignments | The list behind it. Change hours or tasks here and the other sheets follow. |   |   |   |   |
| Staging and QA1 | One use a day for Staging, and the build in each QA1 slot. |   |   |   |   |
| Gates | 34 gates, each with one owner. |   |   |   |   |
| Hours | How the hours were worked out from releases 4.6 to 4.8. |   |   |   |   |
| Does it fit | All ten packages by October against the plan proposed here. |   |   |   |   |
| Deployment Sundays | Each Sunday checked against policy section 2. |   |   |   |   |
| Checks | Nobody double booked, skills, arrivals, hours needed against hours planned. |   |   |   |   |
| Assumptions | What I had to assume, and what each one changes. |   |   |   |   |

**Sheet: Pick a date**

| Who is on what, on any date |   |   |   |   |
|---|---|---|---|---|
| Change the yellow cell. Any day from 14 September to 22 November 2026. |   |   |   |   |
| Date | 2026-10-19 | Working day |   |   |
| Person | Release | Work | Where | Hours |
| Juan Rogers | 4.8.3 standby | Rehearsal: deploy and way back | Staging | 4 |
|   | October release | Regression: full pack | QA1 (release slot) | 0.5 |
|   | November release | P06: tests written | Desk | 1 |
|   |   | Meetings, support, admin | - | 2 |
|   |   | Total |   | 7.5 |
| Isabella Cox | November release | P04: tests written | Desk | 5.5 |
|   |   | Meetings, support, admin | - | 2 |
|   |   | Total |   | 7.5 |
| Tuan Haddad | October release | Regression: full pack | QA1 (release slot) | 5.5 |
|   |   | Meetings, support, admin | - | 2 |
|   |   | Total |   | 7.5 |
| Contractor | October release | Regression: full pack | QA1 (release slot) | 5.5 |
|   |   | Meetings, support, admin | - | 2 |
|   |   | Total |   | 7.5 |
| Environment | Booked by | Use | Build |   |
| Staging | QA | 4.8.3 rehearsal: 4.8 to 4.8.3 and back, connection cap on and off | 4.8, then 4.8.3, then 4.8 |   |
| QA1 release slot |   | Functional testing, acceptance, regression | October release build, cut 14 Oct. P04 to P07 on for test accounts only |   |
| QA1 production slot |   |   | 4.8.3 standby |   |
| Sale that day |   |   |   |   |
| Fine Wine Online (timed, open) |   |   |   |   |
| Gate owner | By | Gate | If it is not met |   |
| Timothy Stevens | 17:00 | 4.8.3 rehearsed | One repeat on Wed 21 Oct. Without it 5.0 has no fallback. |   |
| QA lead | 17:00 | October regression passed | 20 and 21 Oct give 40 hours for fixes and a second run. November work on those days waits. |   |

**Sheet: Schedule**

| Schedule by working day and person |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hours are testing hours. Each working day also carries 2.0 hours of meetings, support and admin, so every day adds up to 7.5. A saleroom floor day is 7.5 hours with nothing else. |   |   |   |   |   |   |
| Orange: saleroom floor.  Blue: on Staging.  Green: whole day in reserve.  Grey: away, closed or not contracted.  Red: deployment Sunday. |   |   |   |   |   |   |
| Date | Juan Rogers | Isabella Cox | Tuan Haddad | Contractor (Varick Street) | Staging | Gates |
| 2026-09-14 | P01 tests written · 5.5 h | P03 tests written · 5.5 h | P01 tests written · 5.5 h | Not started | Free |   |
| 2026-09-15 | P01 tests written · 3.5 h<br>P02 tests written · 2.0 h | P03 tests written · 4.5 h<br>P03 first pass · 1.0 h | P01 tests written · 3.5 h<br>Load test: scripts · 2.0 h | Not started | Free |   |
| 2026-09-16 | P02 tests written · 4.0 h<br>P03 first pass · 1.5 h | P03 first pass · 5.5 h | Load test: scripts · 5.5 h | Not started | Free |   |
| 2026-09-17 | P03 first pass · 5.5 h | P03 first pass · 5.5 h | Load test: scripts · 0.5 h<br>P10 tests written · 5.0 h | Not started | Free |   |
| 2026-09-18 | P01 first pass · 5.5 h | P03 first pass · 5.5 h | P10 tests written · 1.0 h<br>P01 first pass · 4.5 h | Not started | Free | Contractor quote signed, vendor dates sent |
| 2026-09-21 | P01 first pass · 5.5 h | Away | P01 first pass · 5.5 h | Not started | Infrastructure installs trunk with engine 5 |   |
| 2026-09-22 | P01 first pass · 5.5 h | Away | Load test: run 1 · 5.5 h | Not started | October load run 1 |   |
| 2026-09-23 | P01 first pass · 5.5 h | Saleroom floor: Prints and Multiples · 7.5 h | Load test: run 1 · 5.5 h | Not started | October load run 1 |   |
| 2026-09-24 | P01 first pass · 5.5 h | P03 first pass · 5.5 h | P01 first pass · 5.5 h | Not started | Load fixes tried by Development |   |
| 2026-09-25 | P01 first pass · 5.5 h | P03 first pass · 4.5 h<br>P02 first pass · 1.0 h | P10 first pass · 5.5 h | Not started | Load fixes tried by Development |   |
| 2026-09-28 | P01 first pass · 5.5 h | P02 first pass · 5.5 h | P10 first pass · 5.5 h | Not started | Disaster recovery exercise. Nothing else can run |   |
| 2026-09-29 | P01 first pass · 5.5 h | P02 first pass · 5.5 h | P10 first pass · 5.5 h | Not started | Disaster recovery exercise. Nothing else can run |   |
| 2026-09-30 | P01 first pass · 3.0 h<br>P01 retest · 2.5 h | P02 first pass · 5.5 h | P10 first pass · 5.5 h | Not started | Disaster recovery exercise. Nothing else can run | Load fix in trunk, 4.8.3 in QA1 |
| 2026-10-01 | Away | P02 first pass · 3.5 h<br>4.8.3: tests written · 2.0 h | Load test: run 2 · 5.5 h | Not started | October load run 2 |   |
| 2026-10-02 | Away | 4.8.3: first pass · 5.5 h | Load test: run 2 · 5.5 h | Not started | October load run 2 | Lotbridge moved, last free day<br>First pass done on October packages<br>October load run 2 passed |
| 2026-10-05 | P01 retest · 5.5 h | 4.8.3: first pass · 1.5 h<br>P03 retest · 4.0 h | Acceptance: with Sale Operations · 3.0 h<br>P10 first pass · 0.5 h<br>P10 retest · 2.0 h | Not started | Infrastructure installs trunk with the P05 database change, and times it |   |
| 2026-10-06 | P05 database change: login and paddle check · 5.5 h | Acceptance: with Client Accounting · 3.0 h<br>P03 retest · 2.5 h | Acceptance: with Sale Operations · 3.0 h<br>P10 retest · 2.5 h | Not started | Login and paddle approval check after the P05 database change |   |
| 2026-10-07 | P01 retest · 5.5 h | Acceptance: with Client Accounting · 3.0 h<br>P03 retest · 2.5 h | P10 retest · 2.0 h<br>P01 retest · 0.5 h<br>App 4.x: compatibility · 3.0 h | Not started | Free |   |
| 2026-10-08 | Saleroom floor: Photographs · 7.5 h | Acceptance: with Client Accounting · 3.0 h<br>P03 retest · 2.5 h | App 4.x: compatibility · 5.5 h | Not started | Free |   |
| 2026-10-09 | P01 retest · 5.5 h | 4.8.3: retest · 2.5 h<br>P03 retest · 1.0 h<br>P02 retest · 2.0 h | Away | Not started | Free | Greywall slot confirmed |
| 2026-10-12 | Office closed | Office closed | Office closed | Office closed | Free |   |
| 2026-10-13 | P01 retest · 5.5 h | Acceptance: with Client Accounting · 1.5 h<br>P02 retest · 4.0 h | Reserve: held for load run 3 · 5.5 h | App 4.x: compatibility · 3.5 h<br>P05 tests written · 2.0 h | Held for October load run 3, used only if run 2 fails |   |
| 2026-10-14 | P06 tests written · 5.5 h | Acceptance: with Client Accounting · 1.5 h<br>P02 retest · 1.5 h<br>P10 retest · 2.5 h | Reserve: held for load run 3 · 5.5 h | P05 tests written · 5.5 h | Held for October load run 3, used only if run 2 fails | Last date for the October load pass<br>P01 and P10 accepted<br>P02 and P03 accepted<br>October build cut |
| 2026-10-15 | Regression: full pack · 5.5 h | Acceptance: with Client Accounting · 1.5 h<br>4.8.3: invoicing regression · 4.0 h | Saleroom floor: Modern Design · 7.5 h | Regression: full pack · 5.5 h | Free | 4.8.3 accepted |
| 2026-10-16 | Regression: full pack · 5.5 h | 4.8.3: invoicing regression · 2.0 h<br>Regression: full pack · 3.0 h<br>P04 tests written · 0.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Infrastructure installs 4.8, as in production |   |
| 2026-10-19 | Rehearsal: deploy and way back · 4.0 h<br>Regression: full pack · 0.5 h<br>P06 tests written · 1.0 h | P04 tests written · 5.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | 4.8.3 rehearsal: 4.8 to 4.8.3 and back, connection cap on and off | 4.8.3 rehearsed<br>October regression passed |
| 2026-10-20 | Rehearsal: deploy and way back · 4.0 h<br>P06 tests written · 1.5 h | P04 tests written · 5.5 h | Reserve · 5.5 h | P05 tests written · 2.5 h<br>P05 first pass · 3.0 h | October release rehearsal: 4.8 to 5.0, then back to 4.8.3 with sale data loaded | October release rehearsed |
| 2026-10-21 | P06 tests written · 2.0 h<br>P06 first pass · 3.5 h | P04 tests written · 2.5 h<br>P04 first pass · 3.0 h | Reserve · 5.5 h | P05 first pass · 5.5 h | Held for a second rehearsal, used only if the first fails | October test summary sent |
| 2026-10-22 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | Load test: scripts · 5.5 h | P05 first pass · 5.5 h | Free | October go or no-go |
| 2026-10-23 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | Load test: scripts · 2.5 h<br>Reserve · 3.0 h | P05 first pass · 5.5 h | Free |   |
| 2026-10-25 |   |   |   |   | Free | OCTOBER RELEASE |
| 2026-10-26 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | Reserve · 5.5 h | P05 first pass · 5.5 h | Infrastructure installs trunk with P04, P05 and P06 switched on |   |
| 2026-10-27 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | First timed sale: opening · 2.0 h<br>Reserve · 3.5 h | P05 first pass · 5.5 h | Infrastructure installs trunk with P04, P05 and P06 switched on |   |
| 2026-10-28 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | Load test: run 1 · 5.5 h | P05 first pass · 4.5 h<br>P05 retest · 1.0 h | November load run 1 |   |
| 2026-10-29 | P06 first pass · 5.5 h | P04 first pass · 5.5 h | Load test: run 1 · 5.5 h | P05 retest · 5.5 h | November load run 1 |   |
| 2026-10-30 | P06 first pass · 1.0 h<br>P04 first pass · 4.5 h | P04 first pass · 5.5 h | Reserve · 5.5 h | P05 retest · 5.5 h | P04 and P05 set up for the penetration test, end-to-end proof | Corvane extension form in<br>P04 and P05 ready for Greywall |
| 2026-11-02 | P06 retest · 3.0 h<br>Reserve · 2.5 h | P04 retest · 5.5 h | First timed sale: closing times after clock change · 1.0 h<br>Reserve · 4.5 h | P05 retest · 2.0 h<br>P07 tests written · 3.5 h | Penetration test. Nobody else on Staging |   |
| 2026-11-03 | P06 retest · 5.5 h | P04 retest · 5.5 h | Reserve · 5.5 h | P07 tests written · 5.5 h | Penetration test. Nobody else on Staging |   |
| 2026-11-04 | P06 retest · 3.0 h<br>Reserve · 2.5 h | P04 retest · 2.5 h<br>Reserve · 3.0 h | First timed sale: closing, 212 lots · 5.5 h | P07 tests written · 3.0 h<br>P07 first pass · 2.5 h | Penetration test. Nobody else on Staging |   |
| 2026-11-05 | Acceptance: with Sale Operations · 3.0 h<br>P06 retest · 2.5 h | P04 retest · 3.0 h<br>Reserve · 2.5 h | Reserve · 5.5 h | P07 first pass · 5.5 h | Penetration test. Nobody else on Staging | Engine 5 has completed a timed sale |
| 2026-11-06 | Acceptance: with Sale Operations · 3.0 h<br>P06 retest · 1.0 h<br>Reserve · 1.5 h | Reserve · 5.5 h | Away | P07 first pass · 5.5 h | Penetration test. Nobody else on Staging | P05 accepted |
| 2026-11-09 | Reserve · 5.5 h | Acceptance: with Client Accounting · 3.0 h<br>Penetration test: fixes retested · 2.5 h | Reserve · 5.5 h | Penetration test: fixes retested · 5.5 h | Infrastructure installs trunk with load and security fixes |   |
| 2026-11-10 | Saleroom floor: Modern and Contemporary, Evening · 7.5 h | Acceptance: with Client Accounting · 3.0 h<br>Penetration test: fixes retested · 2.5 h | Saleroom floor: Modern and Contemporary, Evening · 7.5 h | P07 first pass · 5.5 h | Infrastructure installs trunk with load and security fixes | Greywall report |
| 2026-11-11 | Reserve · 5.5 h | Acceptance: with Client Accounting · 3.0 h<br>Penetration test: fixes retested · 0.5 h<br>Reserve · 2.0 h | Load test: run 2 · 5.5 h | P07 first pass · 5.5 h | November load run 2 | P04 accepted |
| 2026-11-12 | Reserve · 5.5 h | Saleroom floor: Modern and Contemporary, Day · 7.5 h | Load test: run 2 · 5.5 h | P07 first pass · 5.5 h | November load run 2 | November load run 2 passed<br>November build cut |
| 2026-11-13 | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Infrastructure installs the November release build | Feed test summary with Lotbridge<br>Greywall retest passed |
| 2026-11-16 | P06 Lotbridge certification · 5.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Regression: full pack · 5.5 h | Lotbridge certification. Nobody else on Staging |   |
| 2026-11-17 | P06 Lotbridge certification · 5.5 h | Reserve · 5.5 h | Reserve · 5.5 h | Regression: full pack · 3.5 h<br>Reserve · 2.0 h | Lotbridge certification. Nobody else on Staging | Lotbridge certified, P06 accepted<br>November regression passed |
| 2026-11-18 | Rehearsal: deploy and way back · 4.0 h<br>Reserve · 1.5 h | Reserve · 5.5 h | Saleroom floor: American Art · 7.5 h | Reserve · 5.5 h | November release rehearsal: October release to November release and back | November release rehearsed<br>November test summary sent |
| 2026-11-19 | P08 tests written · 5.5 h | P09 tests written · 5.5 h | P07 first pass · 5.5 h | Contract ended | Free | November go or no-go |
| 2026-11-20 | P08 tests written · 4.5 h<br>P08 first pass · 1.0 h | P09 tests written · 0.5 h<br>P09 first pass · 5.0 h | P07 first pass · 5.5 h | Contract ended | Free |   |
| 2026-11-22 |   |   |   |   | Free | NOVEMBER RELEASE |

**Sheet: Staging and QA1**

| Staging and QA1, every calendar day |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Staging holds one build at a time, so there is one line a day. "To request" means the booking still has to go through Infrastructure. |   |   |   |   |   |   |   |   |
| Date | Staging: use | Staging: build | Who works on it | Booked by | Status | QA1 release slot | QA1 production slot | Sale that day |
| 2026-09-14 | Free |   |   |   |   | Trunk with P03, P08 | 4.8 (in production) |   |
| 2026-09-15 | Free |   |   |   |   | Trunk with P03, P08 | 4.8 (in production) |   |
| 2026-09-16 | Free |   |   |   |   | Trunk with P03, P08 | 4.8 (in production) |   |
| 2026-09-17 | Free |   |   |   |   | Trunk with P03, P08 | 4.8 (in production) |   |
| 2026-09-18 | Free |   |   |   |   | Trunk with P01, P03, P08 | 4.8 (in production) |   |
| 2026-09-19 | Free |   |   |   |   | Trunk with P01, P02, P03, P08 | 4.8 (in production) |   |
| 2026-09-20 | Free |   |   |   |   | Patching (Sunday) | Patching (Sunday) |   |
| 2026-09-21 | Infrastructure installs trunk with engine 5 | Trunk | Infrastructure | Infrastructure | To request from Infrastructure | Trunk with P01, P02, P03, P08 | 4.8 (in production) |   |
| 2026-09-22 | October load run 1 | Trunk | Tuan Haddad | QA | To request from Infrastructure | Trunk with P01, P02, P03, P08 | 4.8 (in production) |   |
| 2026-09-23 | October load run 1 | Trunk | Tuan Haddad | QA | To request from Infrastructure | Trunk with P01, P02, P03, P08 | 4.8 (in production) | Prints and Multiples (live, 700 online) |
| 2026-09-24 | Load fixes tried by Development | Trunk | Development | Development | To request from Infrastructure | Trunk with P01, P02, P03, P08 | 4.8 (in production) |   |
| 2026-09-25 | Load fixes tried by Development | Trunk | Development | Development | To request from Infrastructure | Trunk with P01, P02, P03, P08, P10 | 4.8 (in production) |   |
| 2026-09-26 | Free |   |   |   |   | Trunk with P01, P02, P03, P08, P10 | 4.8 (in production) |   |
| 2026-09-27 | Free |   |   |   |   | Trunk with P01, P02, P03, P08, P10 | 4.8 (in production) |   |
| 2026-09-28 | Disaster recovery exercise. Nothing else can run | Trunk when it comes back | Infrastructure | Infrastructure | Confirmed | Trunk with P01, P02, P03, P08, P10 | 4.8 (in production) |   |
| 2026-09-29 | Disaster recovery exercise. Nothing else can run | Trunk when it comes back | Infrastructure | Infrastructure | Confirmed | Trunk with P01, P02, P03, P08, P09, P10 | 4.8 (in production) |   |
| 2026-09-30 | Disaster recovery exercise. Nothing else can run | Trunk when it comes back | Infrastructure | Infrastructure | Confirmed | Trunk with P01, P02, P03, P08, P09, P10 | 4.8 (in production) |   |
| 2026-10-01 | October load run 2 | Trunk with load fixes | Tuan Haddad | QA | To request from Infrastructure | Trunk with P01, P02, P03, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-02 | October load run 2 | Trunk with load fixes | Tuan Haddad | QA | To request from Infrastructure | Trunk with P01, P02, P03, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-03 | Free |   |   |   |   | Trunk with P01, P02, P03, P05, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-04 | Free |   |   |   |   | Trunk with P01, P02, P03, P05, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-05 | Infrastructure installs trunk with the P05 database change, and times it | Trunk with P05 merged | Infrastructure | Infrastructure | To request from Infrastructure | Trunk with P01, P02, P03, P05, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-06 | Login and paddle approval check after the P05 database change | Trunk with P05 merged | Juan Rogers | QA | To request from Infrastructure | Trunk with P01, P02, P03, P05, P06, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-07 | Free |   |   |   |   | Trunk with P01, P02, P03, P05, P06, P07, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-08 | Free |   |   |   |   | Trunk with P01, P02, P03, P05, P06, P07, P08, P09, P10 | 4.8.3 standby | Photographs (live, 650 online) |
| 2026-10-09 | Free |   |   |   |   | Trunk with P01, P02, P03, P05, P06, P07, P08, P09, P10 | 4.8.3 standby |   |
| 2026-10-10 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-11 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-12 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-13 | Held for October load run 3, used only if run 2 fails | Trunk with load fixes | Tuan Haddad | QA | Transfer from Kelly Dixon once Lotbridge is moved | Trunk, all ten packages | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-14 | Held for October load run 3, used only if run 2 fails | Trunk with load fixes | Tuan Haddad | QA | Transfer from Kelly Dixon once Lotbridge is moved | Trunk, all ten packages | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-15 | Free |   |   |   |   | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open); Modern Design (live, 800 online) |
| 2026-10-16 | Infrastructure installs 4.8, as in production | 4.8 | Infrastructure | Infrastructure | To request from Infrastructure | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-17 | Free |   |   |   |   | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-18 | Free |   |   |   |   | Patching (Sunday) | Patching (Sunday) | Fine Wine Online (timed, open) |
| 2026-10-19 | 4.8.3 rehearsal: 4.8 to 4.8.3 and back, connection cap on and off | 4.8, then 4.8.3, then 4.8 | Juan Rogers, Infrastructure | QA | To request from Infrastructure | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-20 | October release rehearsal: 4.8 to 5.0, then back to 4.8.3 with sale data loaded | 4.8, then 5.0, then 4.8.3 | Juan Rogers, Infrastructure | QA | To request from Infrastructure | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-21 | Held for a second rehearsal, used only if the first fails | October release build | Juan Rogers, Infrastructure | QA | To request from Infrastructure | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby | Fine Wine Online (timed, open) |
| 2026-10-22 | Free |   |   |   |   | October release build, cut 14 Oct. P04 to P07 on for test accounts only | 4.8.3 standby |   |
| 2026-10-23 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-24 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-25 | Free |   |   |   |   | Trunk, all ten packages | 4.8.3 standby |   |
| 2026-10-26 | Infrastructure installs trunk with P04, P05 and P06 switched on | Trunk | Infrastructure | Infrastructure | To request from Infrastructure | Trunk, all ten packages | October release (in production) |   |
| 2026-10-27 | Infrastructure installs trunk with P04, P05 and P06 switched on | Trunk | Infrastructure | Infrastructure | To request from Infrastructure | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-10-28 | November load run 1 | Trunk | Tuan Haddad | QA | To request from Infrastructure | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-10-29 | November load run 1 | Trunk | Tuan Haddad | QA | To request from Infrastructure | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-10-30 | P04 and P05 set up for the penetration test, end-to-end proof | Trunk | Development | QA | To request from Infrastructure | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-10-31 | Free |   |   |   |   | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-11-01 | Free |   |   |   |   | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-11-02 | Penetration test. Nobody else on Staging | Trunk, P04 and P05 switched on | Greywall | Infrastructure | To confirm with Greywall by 9 October | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-11-03 | Penetration test. Nobody else on Staging | Trunk, P04 and P05 switched on | Greywall | Infrastructure | To confirm with Greywall by 9 October | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-11-04 | Penetration test. Nobody else on Staging | Trunk, P04 and P05 switched on | Greywall | Infrastructure | To confirm with Greywall by 9 October | Trunk, all ten packages | October release (in production) | Works on Paper Online (timed, open) |
| 2026-11-05 | Penetration test. Nobody else on Staging | Trunk, P04 and P05 switched on | Greywall | Infrastructure | To confirm with Greywall by 9 October | Trunk, all ten packages | October release (in production) |   |
| 2026-11-06 | Penetration test. Nobody else on Staging | Trunk, P04 and P05 switched on | Greywall | Infrastructure | To confirm with Greywall by 9 October | Trunk, all ten packages | October release (in production) |   |
| 2026-11-07 | Free |   |   |   |   | Trunk, all ten packages | October release (in production) |   |
| 2026-11-08 | Free |   |   |   |   | Trunk, all ten packages | October release (in production) |   |
| 2026-11-09 | Infrastructure installs trunk with load and security fixes | Trunk | Infrastructure | Infrastructure | To request from Infrastructure | Trunk, all ten packages | October release (in production) |   |

… (13 more rows in the original file)

**Sheet: Gates**

| Gates and owners |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One owner each. Policy references are to REL-POL-03 version 2.2. Red lines are the go or no-go meetings and the deployments. |   |   |   |   |   |   |   |
| No. | Date | By | Gate | Owner | What must be true | If it is not | Key |
| 1 | 2026-09-11 | 14:00 | Steering approves the plan | Susan Hughes | Three release dates, the money, the 4.8.3 standby and the Lotbridge move are agreed. | Work starts Monday on the October packages in any case. 4.8.3 and the contractor wait for a yes. | 46276\|1 |
| 2 | 2026-09-18 | 17:00 | Contractor quote signed, vendor dates sent | Susan Hughes | Varick Street quote signed. Kelly has moved Lotbridge, Timothy has confirmed Greywall, Jorge and Frances have confirmed their people. | Last possible date for the contractor is Fri 25 Sep: ten full business days then end on 9 Oct. Last dates for the vendors are gates 4 and 6. | 46283\|1 |
| 3 | 2026-09-30 | 17:00 | Load fix in trunk, 4.8.3 in QA1 | Matthew Foster | The fix for whatever load run 1 finds is in the trunk build that comes back on Staging. 4.8.3 is in the production slot of QA1. | Load run 2 moves to 13 and 14 Oct and there is no third run. | 46295\|1 |
| 4 | 2026-10-02 | 17:00 | Lotbridge moved, last free day | Kelly Dixon | The October slot is exchanged for Mon 16 and Tue 17 Nov. | A move after today costs \$2,500. | 46297\|1 |
| 5 | 2026-10-02 | 17:00 | First pass done on October packages | QA lead | P01, P02 and P03 have been run through once. P10 has half an hour left. | If more than 11 hours are left, Tuan's 13 and 14 Oct cannot absorb it. QA lead tells Susan the same day. | 46297\|2 |
| 6 | 2026-10-02 | 17:00 | October load run 2 passed | QA lead | Engine 5 holds 3,000 connections with no bid dropped. | Five working days to fix, then run 3 on 13 and 14 Oct. | 46297\|3 |
| 7 | 2026-10-09 | 17:00 | Greywall slot confirmed | Timothy Stevens | Mon 2 to Fri 6 Nov confirmed in writing. | Greywall releases all three slots. P04 and P05 cannot go on 22 Nov. | 46304\|1 |
| 8 | 2026-10-14 | 17:00 | Last date for the October load pass | QA lead | Engine 5 has held 3,000 connections with no bid dropped, in run 2 or run 3. | 5.0 stops here for October. 4.8.3 goes on 25 Oct. | 46309\|1 |
| 9 | 2026-10-14 | 17:00 | P01 and P10 accepted | Jorge Khoury | Clerks have worked with them on 5 and 6 Oct. What they found is fixed and retested. | 5.0 stops here for October. 4.8.3 goes on 25 Oct. | 46309\|2 |
| 10 | 2026-10-14 | 17:00 | P02 and P03 accepted | Frances King | Client Accounting has worked with them from 6 to 8 Oct. What they found is fixed and retested. | 5.0 stops here for October. 4.8.3 goes on 25 Oct. | 46309\|3 |
| 11 | 2026-10-14 | 17:00 | October build cut | Matthew Foster | One build, nothing merged to it afterwards. | A merge after this means a second regression run: 42 hours. | 46309\|4 |
| 12 | 2026-10-15 | 17:00 | 4.8.3 accepted | Frances King | Client Accounting signs 4.8.3 after three days, 13 to 15 Oct. | 5.0 has no fallback. Susan is told the same day. | 46310\|1 |
| 13 | 2026-10-19 | 17:00 | 4.8.3 rehearsed | Timothy Stevens | 4.8 to 4.8.3 and back, with the 1,800 connection cap switched on and off. | One repeat on Wed 21 Oct. Without it 5.0 has no fallback. | 46314\|1 |
| 14 | 2026-10-19 | 17:00 | October regression passed | QA lead | All 42 hours run on the cut build and passed. | 20 and 21 Oct give 40 hours for fixes and a second run. November work on those days waits. | 46314\|2 |
| 15 | 2026-10-20 | 17:00 | October release rehearsed | Timothy Stevens | Deployment and way back to 4.8.3 done inside eight hours, with the P05 database change and sale data loaded. | One repeat on Wed 21 Oct. | 46315\|1 |
| 16 | 2026-10-21 | 17:00 | October test summary sent | QA lead | Covers 5.0 and 4.8.3. No severity 1 or 2 open. | Anything that finishes later is not considered (policy 3.2). | 46316\|1 |
| 17 | 2026-10-22 | 14:00 | October go or no-go | Susan Hughes | Policy section 4 met in full for 5.0. | No-go for 5.0 means go for 4.8.3. | 46317\|1 |
| 18 | 2026-10-25 | 06:00 | OCTOBER RELEASE | Timothy Stevens | Live by 14:00. | Way back is 4.8.3, inside the same window. | 46320\|1 |
| 19 | 2026-10-30 | 12:00 | Corvane extension form in | Frances King | Signed form and \$6,500 with Corvane. | They do not accept it later. Instalments and refunds on Corvane payments stop on 30 Nov. | 46325\|1 |
| 20 | 2026-10-30 | 17:00 | P04 and P05 ready for Greywall | Matthew Foster | Both switched on in Staging and working end to end. | The slot is lost. P04 and P05 move to 10 Jan. | 46325\|2 |
| 21 | 2026-11-05 | 12:00 | Engine 5 has completed a timed sale | Jorge Khoury | Works on Paper: all 212 lots closed at the right time, winners right, invoices right on the morning of 5 Nov (policy 5.1). | Engine 5 may not be used on 10 or 12 Nov. Back to 4.8.3 under policy 7.1. | 46331\|1 |
| 22 | 2026-11-06 | 17:00 | P05 accepted | Jorge Khoury | Clerks have worked with P05 on 5 and 6 Nov. | P05 switch stays off. | 46332\|1 |
| 23 | 2026-11-10 | 17:00 | Greywall report | Timothy Stevens | Nothing critical or high left open, or fixes named for retest on 13 Nov. | The switch for the affected package stays off. | 46336\|1 |
| 24 | 2026-11-11 | 17:00 | P04 accepted | Frances King | Client Accounting signs after three days, 9 to 11 Nov. | P04 switch stays off. Corvane carries on to 31 Jan. | 46337\|1 |
| 25 | 2026-11-12 | 17:00 | November load run 2 passed | QA lead | 3,000 connections with the Lotbridge feed and registration switched on, no bid dropped. | P06 switch stays off. | 46338\|1 |
| 26 | 2026-11-12 | 17:00 | November build cut | Matthew Foster | One build, nothing merged to it afterwards. | A merge after this means a second regression run: 42 hours. There are 25.5. | 46338\|2 |
| 27 | 2026-11-13 | 12:00 | Feed test summary with Lotbridge | QA lead | P06 fixes retested, nothing open at severity 1 or 2. Kelly sends the summary. | The slot is lost. The next is 1 and 2 Dec, when Finance has Staging. P06 moves to 10 Jan. | 46339\|1 |
| 28 | 2026-11-13 | 17:00 | Greywall retest passed | Timothy Stevens | Fixes for anything critical or high are confirmed closed. | The switch for the affected package stays off. | 46339\|2 |
| 29 | 2026-11-17 | 17:00 | Lotbridge certified, P06 accepted | Kelly Dixon | Both certification days passed. Kelly signs P06. | P06 switch stays off. | 46343\|1 |
| 30 | 2026-11-17 | 17:00 | November regression passed | QA lead | All 42 hours run on the cut build and passed. | 18 Nov is used for fixes. The October release stays if it is not passed by 17:00 that day. | 46343\|2 |
| 31 | 2026-11-18 | 17:00 | November release rehearsed | Timothy Stevens | October release to November release and back, inside eight hours. | No-go on 19 Nov. | 46344\|1 |
| 32 | 2026-11-18 | 17:00 | November test summary sent | QA lead | No severity 1 or 2 open in anything that is to be switched on. | Anything that finishes later is not considered (policy 3.2). | 46344\|2 |
| 33 | 2026-11-19 | 14:00 | November go or no-go | Susan Hughes | Policy section 4 met for P04, P05 and P06, each on its own switch. | The October release stays in production. | 46345\|1 |
| 34 | 2026-11-22 | 06:00 | NOVEMBER RELEASE | Timothy Stevens | Live by 14:00. | Way back is the October release. Switches can be turned off at any time. | 46348\|1 |

**Sheet: Hours**

| How I got to the hours |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Estimates are from the release history and the scope register. Actual hours are from the timesheet export. Grey figures are calculated. |   |   |   |   |   |   |   |   |
| 1. What earlier releases took against their estimates |   |   |   |   |   |   |   |   |
| Item | Type | Est. writing | Actual writing | Est. first pass | Actual first pass | Actual retest | Used | Note |
| R46-01 Autobid ceilings | Real-time | 10 | 11 | 28 | 55 | 17 | No | QA1 was down six days and waiting time was booked to packages |
| R46-02 Invoice PDF rebuild | Finance | 6 | 7 | 20 | 36 | 10 | No | QA1 was down six days and waiting time was booked to packages |
| R46-03 Courier label API | Integration | 6 | 6 | 18 | 33 | 11 | No | QA1 was down six days and waiting time was booked to packages |
| R46-04 Home page and banners | Screens | 8 | 8 | 24 | 37 | 7 | No | QA1 was down six days and waiting time was booked to packages |
| R47-01 Increment table rework | Real-time | 8 | 8 | 24 | 30.5 | 12 | Yes |   |
| R47-02 VAT on overseas lots | Finance | 6 | 6.5 | 22 | 25 | 9 | Yes |   |
| R47-03 Shipping quotes API | Integration | 8 | 8 | 26 | 32 | 13 | Yes |   |
| R47-04 Artist pages | Screens | 8 | 7.5 | 30 | 31 | 6.5 | Yes |   |
| R47-05 Watchlist | Screens | 4 | 4 | 18 | 19.5 | 3.5 | Yes |   |
| R48-01 Video and bid sync | Real-time | 10 | 10.5 | 30 | 37 | 14.5 | Yes |   |
| R48-02 Deposit holds | Finance | 8 | 8 | 28 | 32.5 | 11.5 | Yes |   |
| R48-03 Condition report feed | Integration | 6 | 6 | 20 | 25.5 | 10 | Yes |   |
| R48-04 Account dashboard | Screens | 8 | 8.5 | 28 | 29 | 6 | Yes |   |
| R48-05 Refund routing | Finance | 4 | 4 | 14 | 16 | 5.5 | Yes |   |
| 2. Rates by type of work, from 4.7 and 4.8 only |   |   |   |   |   |   |   |   |
| Type | Writing ÷ estimate | First pass ÷ estimate | Retest ÷ estimated first pass |   |   |   |   |   |
| Real-time | 1.0278 | 1.25 | 0.4907 | Writing tests came in on estimate, so register figures are used as they stand. |   |   |   |   |
| Finance | 1.0278 | 1.1484 | 0.4062 | First pass ran over and retesting was never estimated. Both are added below. |   |   |   |   |
| Integration | 1 | 1.25 | 0.5 | With 4.6 left in, first pass would read about 1.79 times estimate for that release: an outage, not a rate. |   |   |   |   |
| Screens | 1 | 1.0461 | 0.2105 |   |   |   |   |   |
| 3. Testing hours in a working day |   |   |   |   |   |   |   |   |
| Release | Hours booked | Meetings | Production support | Training | Admin and mail | Testing h in a 7.5 h day |   |   |
| 4.6 | 502.5 | 67 | 25 | 27 | 15.5 | 5.4925 |   |   |
| 4.7 | 427.5 | 57 | 26 | 19.5 | 10 | 5.5263 |   |   |
| 4.8 | 435 | 57.5 | 31.5 | 16 | 13.5 | 5.4569 |   |   |
| Used | 1365 | 181.5 | 82.5 | 62.5 | 39 | 5.5 |   |   |
| 4. Packages |   |   |   |   |   |   |   |   |
| Package | Type | Est. writing | Est. first pass | Writing | First pass | Retest | Total | Release |
| P01 Bidding engine 5 | Real-time | 18 | 50 | 18 | 62.5 | 25 | 105.5 | October release |
| P02 Premium tiers | Finance | 6 | 18 | 6 | 21 | 7.5 | 34.5 | October release |
| P03 Invoice service | Finance | 10 | 30 | 10 | 34.5 | 12.5 | 57 | October release |
| P10 Bid book | Integration | 6 | 18 | 6 | 22.5 | 9 | 37.5 | October release |
| 4.8.3 premium rates | Finance | 2 | 6 | 2 | 7 | 2.5 | 11.5 | 4.8.3 standby |
| P04 Card payments | Finance | 14 | 40 | 14 | 46 | 16.5 | 76.5 | November release |
| P05 Registration, ID check | Integration | 10 | 28 | 10 | 35 | 14 | 59 | November release |
| P06 Lotbridge feed | Integration | 10 | 30 | 10 | 37.5 | 15 | 62.5 | November release |
| P07 Phone app 5.0 | Screens | 12 | 56 | 12 | 59 | 12 | 83 | January release |
| P08 Catalogue and search | Screens | 10 | 46 | 10 | 48.5 | 10 | 68.5 | January release |
| P09 Consignor statements | Finance | 6 | 26 | 6 | 30 | 11 | 47 | January release |
| 4.8.3: Matthew guesses 6 hours for the first pass. The 2 hours of writing are my assumption, in the proportion of P02. |   |   |   |   |   |   |   |   |
| 5. Work that was never estimated |   |   |   |   |   |   |   |   |
| Work | 4.6 | 4.7 | 4.8 | October | 4.8.3 standby | November | January | Basis |
| Load test: scripts | 8 | 8 | 8 | 8 | 0 | 8 | 8 | Same every time |
| Load test: run 1 | 11 | 11 | 11 | 11 | 0 | 11 | 11 | Two days, one person. Run 1 failed in all three releases |
| Load test: run 2 | 11 | 11 | 11 | 11 | 0 | 11 | 11 | Always needed so far, five working days after run 1 |
| Regression | 84 | 41 | 43 | 42 | 6 | 42 | 42 | One full run. 4.6 ran it twice after late merges. 4.8.3: policy 4.5 |
| Acceptance support | 12 | 12 | 15 | 15 | 4.5 | 15 | 15 | 4.8 figure, the highest. 4.8.3: 1.5 hours a day, assumed |
| Rehearsal | 4 | 4 | 4 | 4 | 4 | 4 | 4 | Same every time |
| App 4.x compatibility |   | 12 |   | 12 | 0 | 0 | 0 | 4.7, the same kind of layer |
| P05 database change check |   |   |   | 5.5 | 0 | 0 | 0 | No history. One day, assumed |
| First timed sale on engine 5 |   |   |   | 0 | 0 | 8.5 | 0 | No history. Opening, clock change and closing, assumed |
| Penetration test fixes |   |   |   | 0 | 0 | 11 | 0 | No history. Two days, assumed |
| Lotbridge certification |   |   |   | 0 | 0 | 11 | 0 | Two days with Juan on the call |
| 6. Total by release |   |   |   |   |   |   |   |   |
| Release | Packages | Other work | Total |   |   |   |   |   |
| October release | 234.5 | 108.5 | 343 |   |   |   |   |   |

… (16 more rows in the original file)

**Sheet: Does it fit**

| Does it fit? |   |   |   |
|---|---|---|---|
| All ten packages by 25 October, then the plan in this workbook. |   |   |   |
| 1. All ten packages on 25 October: no |   |   |   |
|   | Capacity check in the register | Corrected | What changed |
| Last day testing counts | 2026-10-23 | 2026-10-21 | The test summary is due at 17:00 on the Wednesday before (policy 3.2). |
| Working days from 14 September | 29 | 27 |   |
| Person-days, three analysts | 87 | 73 | Less 5 days of leave and 3 days on the saleroom floor. |
| Testing hours in a day | 7.5 | 5.5 | Timesheets: 2.0 hours a day go to meetings, support, training and admin. |
| Hours available | 652.5 | 401.5 |   |
| Writing tests | 102 | 102 |   |
| First pass | 342 | 396.5 | First pass ran 5% to 25% over estimate in 4.7 and 4.8. |
| Retesting fixes | 0 | 132.5 | The register says it is not in the estimates. |
| Regression pack | 42 | 42 |   |
| Load, acceptance, rehearsal, app 4.x, database change, certification | 0 | 77.5 | Left out of the register. |
| Hours needed | 486 | 750.5 |   |
| Spare (minus means short) | 166.5 | -349 |   |
| Money does not close that gap, and four packages are blocked whatever the hours |   |   |   |
| Two contractors, the most the agency offers | The agency needs ten full business days, so the earliest start is 29 September if the quote is signed on 14 September: 16 working days each to 21 October, 176 hours. They may not touch P01, P02, P03, P04, P06, P09 or P10. Two at the 20-day minimum cost \$26,400, which with Corvane is \$32,900. |   |   |
| P04 and P05 | Policy 4.4 needs a penetration test. The first slot ends Friday 23 October, the day after the go or no-go. |   |   |
| P06 | Lotbridge needs the finished summary by noon on Friday 9 October. The feed arrives 5 October. Juan is the only tester and has at most 3.5 days: 19 hours against 62.5. |   |   |
| P08 | Marketing will not have it before 4 January. |   |   |
| 2. The plan in this workbook: yes |   |   |   |
|   | 14 Sep to 21 Oct | 22 Oct to 18 Nov | Note |
| Testing hours available, after leave and saleroom floor | 440 | 412.5 | Contractor included from 13 October (7 days, then 20). |
| October release | 343 | 0 |   |
| 4.8.3 standby | 26 | 0 | The fallback for 25 October. |
| November release | 49 | 270.5 |   |
| January release, started early | 0 | 42 | First to be dropped if anything slips. |
| Reserve | 22 | 100 | All of the first figure is Tuan's: 13 and 14 October (held for load run 3) and 20 and 21 October. |
| Check: hours planned minus hours available | 0 | 0 | Must be zero. |
| There is no reserve at all from 14 September to 9 October. Every tester hour is assigned. A lost day in that stretch can only come out of 13 and 14 October. |   |   |   |
| 3. What the contractor buys |   |   |   |
| P05 in time for Greywall | P05 needs 45 hours of writing and first pass by 30 October. Without a contractor Tuan has 28.5 hours for it between 20 and 30 October, so it would be 16.5 short. |   |   |
| Second regression run in October | With four people, 20 and 21 October hold 40 hours if the pack has to run again, close to a full run. With three, 12.5 hours would be left. Release 4.6 needed a second run. |   |   |
| Second regression run in November | The pack finishes on Tuesday 17 November with 25.5 hours behind it. With three people it would finish on Wednesday 18 November, the day the summary is due. |   |   |
| Why not from 29 September | It would cost nine more days, \$5,940. With Corvane that makes \$30,260, which is \$260 over the budget. Before 13 October nearly all the work is on P01, P02, P03 and P10, which the contractor may not or cannot test. |   |   |

**Sheet: Deployment Sundays**

| Deployment Sundays |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each Sunday tested against policy section 2. Change a sale date and the answer changes. |   |   |   |   |   |   |   |
| Sale | Title | First day | Last day | Type | Low estimate \$m | Online bidders | No deployment because of this sale |
| PM2641 | Prints and Multiples | 2026-09-23 | 2026-09-23 | Live | 2.1 | 700 | 13 Sep to 25 Sep |
| PM2644 | Photographs | 2026-10-08 | 2026-10-08 | Live | 3 | 650 | 28 Sep to 10 Oct |
| PM2645W | Fine Wine Online | 2026-10-13 | 2026-10-21 | Timed | 0.9 | 400 | 13 Oct to 21 Oct |
| PM2647 | Modern Design | 2026-10-15 | 2026-10-15 | Live | 4.2 | 800 | 5 Oct to 17 Oct |
| PM2649W | Works on Paper Online | 2026-10-27 | 2026-11-04 | Timed | 1.6 | 550 | 27 Oct to 4 Nov |
| PM2650 | Modern and Contemporary, Evening | 2026-11-10 | 2026-11-10 | Live | 31 | 2600 | 31 Oct to 12 Nov |
| PM2651 | Modern and Contemporary, Day | 2026-11-12 | 2026-11-12 | Live | 12.4 | 1500 | 2 Nov to 14 Nov |
| PM2653 | American Art | 2026-11-18 | 2026-11-18 | Live | 6.8 | 900 | 8 Nov to 20 Nov |
| PM2655W | Holiday Jewels Online | 2026-11-24 | 2026-12-03 | Timed | 1.1 | 600 | 24 Nov to 3 Dec |
| PM2657 | Magnificent Jewels | 2026-12-08 | 2026-12-08 | Live | 14.5 | 1400 | 28 Nov to 10 Dec |
| PM2658 | Watches | 2026-12-10 | 2026-12-10 | Live | 5.9 | 1100 | 30 Nov to 12 Dec |
| PM2701 | Old Masters | 2027-01-21 | 2027-01-21 | Live | 8 | 900 | 11 Jan to 23 Jan |
| Sunday | Open? | Live sales in the way (2.2) | Timed sales open (2.3) | Year-end (2.4) |   |   | Used for |
| 2026-09-20 | Closed | 1 | 0 | 0 |   |   |   |
| 2026-09-27 | Open | 0 | 0 | 0 |   |   | Not used. Nothing with a date could be ready |
| 2026-10-04 | Closed | 1 | 0 | 0 |   |   |   |
| 2026-10-11 | Closed | 1 | 0 | 0 |   |   |   |
| 2026-10-18 | Closed | 0 | 1 | 0 |   |   |   |
| 2026-10-25 | Open | 0 | 0 | 0 |   |   | October release |
| 2026-11-01 | Closed | 1 | 1 | 0 |   |   |   |
| 2026-11-08 | Closed | 3 | 0 | 0 |   |   |   |
| 2026-11-15 | Closed | 1 | 0 | 0 |   |   |   |
| 2026-11-22 | Open | 0 | 0 | 0 |   |   | November release |
| 2026-11-29 | Closed | 1 | 1 | 0 |   |   |   |
| 2026-12-06 | Closed | 2 | 0 | 0 |   |   |   |
| 2026-12-13 | Closed | 0 | 0 | 1 |   |   |   |
| 2026-12-20 | Closed | 0 | 0 | 1 |   |   |   |
| 2026-12-27 | Closed | 0 | 0 | 1 |   |   |   |
| 2027-01-03 | Closed | 0 | 0 | 1 |   |   |   |
| 2027-01-10 | Open | 0 | 0 | 0 |   |   | January release |
| 2027-01-17 | Closed | 1 | 0 | 0 |   |   |   |
| 2027-01-24 | Open | 0 | 0 | 0 |   |   | Not used |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Everything here is calculated from the Assignments list. |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |
| Person-days that are not 7.5 or 0 hours, or two testers on Staging |   |   |   |   | 0 | OK |   |
| Differences between hours needed and planned |   |   |   |   | 0 | OK |   |
| Hours given to someone who may not do the work |   |   |   |   | 0 | OK |   |
| Tests before the package arrives |   |   |   |   | 0 | OK |   |
| Saleroom floor places not filled or overfilled |   |   |   |   | 0 | OK |   |
| Business sessions that break a rule |   |   |   |   | 0 | OK |   |
| Days with more than one use of Staging |   |   |   |   | 0 | OK |   |
| Release dates on a closed Sunday |   |   |   |   | 0 | OK |   |
| 1. Hours needed against hours planned |   |   |   |   |   |   |   |
| Work | Release | Needed | Planned | Difference |   |   |   |
| P01 tests written | October release | 18 | 18 | 0 |   |   |   |
| P01 first pass | October release | 62.5 | 62.5 | 0 |   |   |   |
| P01 retest | October release | 25 | 25 | 0 |   |   |   |
| P02 tests written | October release | 6 | 6 | 0 |   |   |   |
| P02 first pass | October release | 21 | 21 | 0 |   |   |   |
| P02 retest | October release | 7.5 | 7.5 | 0 |   |   |   |
| P03 tests written | October release | 10 | 10 | 0 |   |   |   |
| P03 first pass | October release | 34.5 | 34.5 | 0 |   |   |   |
| P03 retest | October release | 12.5 | 12.5 | 0 |   |   |   |
| P10 tests written | October release | 6 | 6 | 0 |   |   |   |
| P10 first pass | October release | 22.5 | 22.5 | 0 |   |   |   |
| P10 retest | October release | 9 | 9 | 0 |   |   |   |
| 4.8.3 tests written | 4.8.3 standby | 2 | 2 | 0 |   |   |   |
| 4.8.3 first pass | 4.8.3 standby | 7 | 7 | 0 |   |   |   |
| 4.8.3 retest | 4.8.3 standby | 2.5 | 2.5 | 0 |   |   |   |
| P04 tests written | November release | 14 | 14 | 0 |   |   |   |
| P04 first pass | November release | 46 | 46 | 0 |   |   |   |
| P04 retest | November release | 16.5 | 16.5 | 0 |   |   |   |
| P05 tests written | November release | 10 | 10 | 0 |   |   |   |
| P05 first pass | November release | 35 | 35 | 0 |   |   |   |
| P05 retest | November release | 14 | 14 | 0 |   |   |   |
| P06 tests written | November release | 10 | 10 | 0 |   |   |   |
| P06 first pass | November release | 37.5 | 37.5 | 0 |   |   |   |
| P06 retest | November release | 15 | 15 | 0 |   |   |   |
| Load scripts | October release | 8 | 8 | 0 |   |   |   |
| Load scripts | November release | 8 | 8 | 0 |   |   |   |
| Load run 1 | October release | 11 | 11 | 0 |   |   |   |
| Load run 1 | November release | 11 | 11 | 0 |   |   |   |
| Load run 2 | October release | 11 | 11 | 0 |   |   |   |
| Load run 2 | November release | 11 | 11 | 0 |   |   |   |
| Regression | October release | 42 | 42 | 0 |   |   |   |
| Regression | 4.8.3 standby | 6 | 6 | 0 |   |   |   |
| Regression | November release | 42 | 42 | 0 |   |   |   |
| Acceptance support | October release | 15 | 15 | 0 |   |   |   |
| Acceptance support | 4.8.3 standby | 4.5 | 4.5 | 0 |   |   |   |
| Acceptance support | November release | 15 | 15 | 0 |   |   |   |
| Rehearsal | October release | 4 | 4 | 0 |   |   |   |
| Rehearsal | 4.8.3 standby | 4 | 4 | 0 |   |   |   |
| Rehearsal | November release | 4 | 4 | 0 |   |   |   |
| App 4.x compatibility | October release | 12 | 12 | 0 |   |   |   |
| P05 database change | October release | 5.5 | 5.5 | 0 |   |   |   |
| First timed sale | November release | 8.5 | 8.5 | 0 |   |   |   |
| Penetration test fixes | November release | 11 | 11 | 0 |   |   |   |
| Lotbridge certification | November release | 11 | 11 | 0 |   |   |   |
| 2. Who may test what |   |   |   |   |   |   |   |
| Package | Juan Rogers | Isabella Cox | Tuan Haddad | Contractor |   | Not allowed h |   |
| P01 | 80.5 | 0 | 25 | 0 |   | 0 |   |

… (93 more rows in the original file)

**Sheet: Assignments**

| Assignments |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line for each person, day and task. Schedule, Pick a date and Checks all read this list. |   |   |   |   |   |   |   |   |   |
| Date | Person | Line | Release | Package or work | Task | Where | Hours | Shown as | Key |
| 2026-09-14 | Juan Rogers | 1 | October release | P01 | tests written | Desk | 5.5 | P01 tests written · 5.5 h | 46279\|Juan Rogers\|1 |
| 2026-09-14 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46279\|Juan Rogers\|4 |
| 2026-09-14 | Isabella Cox | 1 | October release | P03 | tests written | Desk | 5.5 | P03 tests written · 5.5 h | 46279\|Isabella Cox\|1 |
| 2026-09-14 | Isabella Cox | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46279\|Isabella Cox\|4 |
| 2026-09-14 | Tuan Haddad | 1 | October release | P01 | tests written | Desk | 5.5 | P01 tests written · 5.5 h | 46279\|Tuan Haddad\|1 |
| 2026-09-14 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46279\|Tuan Haddad\|4 |
| 2026-09-14 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46279\|Contractor\|1 |
| 2026-09-15 | Juan Rogers | 1 | October release | P01 | tests written | Desk | 3.5 | P01 tests written · 3.5 h | 46280\|Juan Rogers\|1 |
| 2026-09-15 | Juan Rogers | 2 | October release | P02 | tests written | Desk | 2 | P02 tests written · 2.0 h | 46280\|Juan Rogers\|2 |
| 2026-09-15 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46280\|Juan Rogers\|4 |
| 2026-09-15 | Isabella Cox | 1 | October release | P03 | tests written | Desk | 4.5 | P03 tests written · 4.5 h | 46280\|Isabella Cox\|1 |
| 2026-09-15 | Isabella Cox | 2 | October release | P03 | first pass | QA1 (release slot) | 1 | P03 first pass · 1.0 h | 46280\|Isabella Cox\|2 |
| 2026-09-15 | Isabella Cox | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46280\|Isabella Cox\|4 |
| 2026-09-15 | Tuan Haddad | 1 | October release | P01 | tests written | Desk | 3.5 | P01 tests written · 3.5 h | 46280\|Tuan Haddad\|1 |
| 2026-09-15 | Tuan Haddad | 2 | October release | Load test | scripts | Desk | 2 | Load test: scripts · 2.0 h | 46280\|Tuan Haddad\|2 |
| 2026-09-15 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46280\|Tuan Haddad\|4 |
| 2026-09-15 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46280\|Contractor\|1 |
| 2026-09-16 | Juan Rogers | 1 | October release | P02 | tests written | Desk | 4 | P02 tests written · 4.0 h | 46281\|Juan Rogers\|1 |
| 2026-09-16 | Juan Rogers | 2 | October release | P03 | first pass | QA1 (release slot) | 1.5 | P03 first pass · 1.5 h | 46281\|Juan Rogers\|2 |
| 2026-09-16 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46281\|Juan Rogers\|4 |
| 2026-09-16 | Isabella Cox | 1 | October release | P03 | first pass | QA1 (release slot) | 5.5 | P03 first pass · 5.5 h | 46281\|Isabella Cox\|1 |
| 2026-09-16 | Isabella Cox | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46281\|Isabella Cox\|4 |
| 2026-09-16 | Tuan Haddad | 1 | October release | Load test | scripts | Desk | 5.5 | Load test: scripts · 5.5 h | 46281\|Tuan Haddad\|1 |
| 2026-09-16 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46281\|Tuan Haddad\|4 |
| 2026-09-16 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46281\|Contractor\|1 |
| 2026-09-17 | Juan Rogers | 1 | October release | P03 | first pass | QA1 (release slot) | 5.5 | P03 first pass · 5.5 h | 46282\|Juan Rogers\|1 |
| 2026-09-17 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46282\|Juan Rogers\|4 |
| 2026-09-17 | Isabella Cox | 1 | October release | P03 | first pass | QA1 (release slot) | 5.5 | P03 first pass · 5.5 h | 46282\|Isabella Cox\|1 |
| 2026-09-17 | Isabella Cox | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46282\|Isabella Cox\|4 |
| 2026-09-17 | Tuan Haddad | 1 | October release | Load test | scripts | Desk | 0.5 | Load test: scripts · 0.5 h | 46282\|Tuan Haddad\|1 |
| 2026-09-17 | Tuan Haddad | 2 | October release | P10 | tests written | Desk | 5 | P10 tests written · 5.0 h | 46282\|Tuan Haddad\|2 |
| 2026-09-17 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46282\|Tuan Haddad\|4 |
| 2026-09-17 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46282\|Contractor\|1 |
| 2026-09-18 | Juan Rogers | 1 | October release | P01 | first pass | QA1 (release slot) | 5.5 | P01 first pass · 5.5 h | 46283\|Juan Rogers\|1 |
| 2026-09-18 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46283\|Juan Rogers\|4 |
| 2026-09-18 | Isabella Cox | 1 | October release | P03 | first pass | QA1 (release slot) | 5.5 | P03 first pass · 5.5 h | 46283\|Isabella Cox\|1 |
| 2026-09-18 | Isabella Cox | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46283\|Isabella Cox\|4 |
| 2026-09-18 | Tuan Haddad | 1 | October release | P10 | tests written | Desk | 1 | P10 tests written · 1.0 h | 46283\|Tuan Haddad\|1 |
| 2026-09-18 | Tuan Haddad | 2 | October release | P01 | first pass | QA1 (release slot) | 4.5 | P01 first pass · 4.5 h | 46283\|Tuan Haddad\|2 |
| 2026-09-18 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46283\|Tuan Haddad\|4 |
| 2026-09-18 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46283\|Contractor\|1 |
| 2026-09-21 | Juan Rogers | 1 | October release | P01 | first pass | QA1 (release slot) | 5.5 | P01 first pass · 5.5 h | 46286\|Juan Rogers\|1 |
| 2026-09-21 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46286\|Juan Rogers\|4 |
| 2026-09-21 | Isabella Cox | 1 |   | Away |   | - | 0 | Away | 46286\|Isabella Cox\|1 |
| 2026-09-21 | Tuan Haddad | 1 | October release | P01 | first pass | QA1 (release slot) | 5.5 | P01 first pass · 5.5 h | 46286\|Tuan Haddad\|1 |
| 2026-09-21 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46286\|Tuan Haddad\|4 |
| 2026-09-21 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46286\|Contractor\|1 |
| 2026-09-22 | Juan Rogers | 1 | October release | P01 | first pass | QA1 (release slot) | 5.5 | P01 first pass · 5.5 h | 46287\|Juan Rogers\|1 |
| 2026-09-22 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46287\|Juan Rogers\|4 |
| 2026-09-22 | Isabella Cox | 1 |   | Away |   | - | 0 | Away | 46287\|Isabella Cox\|1 |
| 2026-09-22 | Tuan Haddad | 1 | October release | Load test | run 1 | Staging | 5.5 | Load test: run 1 · 5.5 h | 46287\|Tuan Haddad\|1 |
| 2026-09-22 | Tuan Haddad | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46287\|Tuan Haddad\|4 |
| 2026-09-22 | Contractor | 1 |   | Not started |   | - | 0 | Not started | 46287\|Contractor\|1 |
| 2026-09-23 | Juan Rogers | 1 | October release | P01 | first pass | QA1 (release slot) | 5.5 | P01 first pass · 5.5 h | 46288\|Juan Rogers\|1 |
| 2026-09-23 | Juan Rogers | 4 |   | Meetings, support, admin |   | - | 2 | Meetings, support, admin · 2.0 h | 46288\|Juan Rogers\|4 |
| 2026-09-23 | Isabella Cox | 1 |   | Saleroom floor | Prints and Multiples | Saleroom floor | 7.5 | Saleroom floor: Prints and Multiples · 7.5 h | 46288\|Isabella Cox\|1 |
| 2026-09-23 | Tuan Haddad | 1 | October release | Load test | run 1 | Staging | 5.5 | Load test: run 1 · 5.5 h | 46288\|Tuan Haddad\|1 |

… (359 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and open points |   |   |   |
|---|---|---|---|
| Nobody was available to ask. If one of these is wrong, the third column says what moves. |   |   |   |
| No. | What I assumed | What it changes if wrong | Who can confirm |
| 1 | Matthew's arrival dates hold. Testing starts the next working day. | P01 a day late costs 10 hours of first pass in the first week. Nothing before 13 October can absorb more than that. | Matthew Foster |
| 2 | Load pass mark is 3,000 connections with no bid dropped: the 2,600 expected on 10 November plus 15%. The policy sets no figure. | A higher mark makes a third run more likely. Engine 4 dropped bids at about 1,900 on 12 May. | Susan Hughes |
| 3 | Load run 1 fails and needs five working days of redesign, as in 4.6, 4.7 and 4.8. | If it passes, Tuan gets 11 hours back in October and again in November. | Matthew Foster |
| 4 | The 13 and 14 October booking on Staging passes from Lotbridge to QA when Kelly moves the slot. | Without it there is no third load run. Load would then have to pass on 2 October. | Kelly Dixon, Timothy Stevens |
| 5 | Clock change on 1 November: the first timed sale on engine 5 opens on summer time and closes on winter time. Closing must read 10:00 New York, 15:00 London, 16:00 Paris and 23:00 Hong Kong on 4 November. These cases are part of the P01 first pass. | If they fail, 5.0 does not go on 25 October. | Jorge Khoury |
| 6 | The October build contains P04 to P08 switched off, P09 doing nothing, and the P05 database change to all 61,000 accounts. With P04 and P05 off, users see no change to cards or registration, so I read policy 4.4 as not asking for a penetration test in October. | If Timothy reads it differently, 5.0 cannot go on 25 October and 4.8.3 goes instead. | Timothy Stevens |
| 7 | Nobody schedules a P09 statement run before 10 January. | An untested statement would go to consignors. | Frances King |
| 8 | The October build is also used for P04, P05 and P06 testing from 15 to 22 October, switched on for test accounts. Their fixes wait until trunk is back in QA1 on 23 October. | None of the retests is planned in those days. | Matthew Foster |
| 9 | 4.8.3 applies the new rates by sale date, so an October invoice printed again still shows the old premium. Open October invoices also carry over to the new invoice service at the old rates. | Both are test cases. If they fail, refunds and corrections for Client Accounting. | Matthew Foster, Frances King |
| 10 | The way back from 5.0 is 4.8.3, not 4.8, because 4.8 would charge the old premium. Engine 5 has its own store, so lots and absentee bids already entered have to be put back in the old bid book. | Rehearsed on 20 October with sale data loaded. Sale Operations should keep a printed bid list until 12 November. | Jorge Khoury, Matthew Foster |
| 11 | If engine 5 fails its first timed sale, going back to 4.8.3 counts as restoring a failed service under policy 7.1. There is no normal deployment Sunday between 25 October and 22 November. | Without that reading we cannot use engine 5 on 10 November and cannot replace it. Online bidding would have to be switched off for the evening sale. | Director of Technology Delivery |
| 12 | Sale Operations lends four clerks on 5 and 6 October and on 5 and 6 November. Client Accounting lends three people on 6 to 8 and 13 to 15 October (two releases: 5.0 and 4.8.3) and 9 to 11 November. | The dates meet their stated rules. A package without acceptance stays off. | Jorge Khoury, Frances King |
| 13 | The contractor does 5.5 testing hours in a 7.5 hour day, like the team, and starts on 13 October. The quote has to be signed by 25 September at the latest; the plan asks for 18 September. | Each day of delay costs 5.5 hours. P05 is the package that suffers. | Susan Hughes |
| 14 | Deployment Sundays are staffed by Infrastructure and Development. The 2026 timesheets show no QA hours on a Sunday. | Any QA hours on a Sunday come on top. | Timothy Stevens |
| 15 | Greywall's included retest day is used on Friday 13 November, in QA1. | Their window for it runs two weeks from the report on 10 November. Later than 18 November is too late for this release. | Timothy Stevens |
| 16 | The QA lead plans and reports and has no testing hours in this schedule. |   | Susan Hughes |
| 17 | The Corvane fee is charged to the \$30,000, because the budget sheet covers vendor charges not already under contract. The penetration test is not charged there. |   | Susan Hughes |
