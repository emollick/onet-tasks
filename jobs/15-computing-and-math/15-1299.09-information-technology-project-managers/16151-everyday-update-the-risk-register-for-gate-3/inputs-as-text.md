# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brightwell\_Maintenance\_Letter\_2026-02-20.pdf

[Open the file](inputs/Brightwell_Maintenance_Letter_2026-02-20.pdf) · PDF, 3 KB

```
BR-4471
Page 1
Brightwell Systems Group
2200 Canal Road, Suite 410, Dayton, Ohio
February 20, 2026
Sven Guzman
Stones Ferry Utility District
Nashville, Tennessee
Agreement BR-4471: end of maintenance for UtilityMaster 6
Dear Mr. Guzman,
As we wrote last year, we are ending maintenance for UtilityMaster 6. Your agreement ends on August 31, 2026
and will not renew. We know you are moving to another system and want to set out what is available if you need
more time.
Extension. You may extend maintenance by one block of three months, September 1 to November 30, 2026, at
$8,200 per month, $24,600 in all. We sell it only as a full block. We need written notice by July 2, 2026. We cannot
accept later notice because we will have released the support team.
Withdrawal. If you give notice and then find you do not need the extension, you may withdraw in writing up to
August 21, 2026. The fee is 10% of the block, $2,460. After that date the full block is payable.
Without maintenance. If your agreement has ended and is not extended, we will help where we have people
available, at $310 per hour. We cannot promise a response time.
Data specialist. Our data specialist for UtilityMaster is available for remote work at $145 per hour through
November 2026. Please allow 15 working days to book.
Thank you for nineteen years as a customer.
Contract Services
Brightwell Systems Group
```

## Mock1\_Reconciliation\_2026-03-09.xlsx

[Open the file](inputs/Mock1_Reconciliation_2026-03-09.xlsx) · Excel workbook, 11 KB

**Sheet: By cause**

| Mock conversion 1: balance reconciliation |   |   |   |
|---|---|---|---|
| Run Feb 23 to Mar 6, 2026. Prepared by Ebony Cook, Mar 9, 2026. Exit criterion at Mock 3 is 99.8% of accounts in balance. |   |   |   |
| Measure | Accounts |   |   |
| Accounts converted | 38400 |   |   |
| In balance with legacy CIS | 36902 |   |   |
| Out of balance | 1498 |   |   |
| Percent in balance | 0.961 |   |   |
| Cause | Accounts | Origin | How it gets fixed |
| Deposits still held on closed accounts | 412 | Source data | Account by account in legacy |
| Duplicate customer records | 287 | Source data | Merge by hand; needs a person to judge |
| Unapplied credits older than 24 months | 236 | Source data | Apply or refund, Billing to confirm each |
| Service address missing or not matched | 171 | Source data | Look up in GIS and key |
| Sewer-only flat rate mapped to wrong class | 214 | Conversion mapping | Fixed Mar 11, proves out in Mock 2 |
| Budget-billing true-up rounding | 121 | Conversion mapping | With Northlake |
| Winter-average sewer cap not carried over | 57 | Conversion mapping | With Northlake |
| Total | 1498 |   |   |

**Sheet: By cycle**

| Mock conversion 1: by billing cycle |   |   |   |
|---|---|---|---|
| One cycle bills each working day, 20 cycles to the month. |   |   |   |
| Cycle | Accounts | Out of balance | Percent in balance |
| 1 | 1802 | 78 | 0.9567 |
| 2 | 2046 | 50 | 0.9756 |
| 3 | 1841 | 40 | 0.9783 |
| 4 | 2041 | 50 | 0.9755 |
| 5 | 1882 | 76 | 0.9596 |
| 6 | 1981 | 64 | 0.9677 |
| 7 | 1957 | 90 | 0.954 |
| 8 | 2050 | 96 | 0.9532 |
| 9 | 1928 | 66 | 0.9658 |
| 10 | 1855 | 42 | 0.9774 |
| 11 | 1913 | 90 | 0.953 |
| 12 | 1835 | 92 | 0.9499 |
| 13 | 1913 | 65 | 0.966 |
| 14 | 1990 | 85 | 0.9573 |
| 15 | 1947 | 57 | 0.9707 |
| 16 | 1917 | 104 | 0.9457 |
| 17 | 1835 | 98 | 0.9466 |
| 18 | 1946 | 95 | 0.9512 |
| 19 | 1939 | 107 | 0.9448 |
| 20 | 1782 | 53 | 0.9703 |
| Total | 38400 | 1498 | 0.961 |

**Sheet: Run times**

| Cutover plan hours, from Mock 1 run times |   |   |
|---|---|---|
| Window is 62 hours. |   |   |
| Step | Hours | Note |
| Close legacy CIS, back up | 5 |   |
| Extract | 9 | Ebony's jobs, run one after another |
| Transform | 8 |   |
| Load: customers, accounts, meters | 11 |   |
| Load: billing and payment history | 14 | Seven years. Closed periods do not change after month end |
| Reconcile | 7 |   |
| Smoke test and sign-off | 4 |   |
| Total | 58 |   |

## Northlake\_SOW\_Extract\_NL-SF-2025-11.pdf

[Open the file](inputs/Northlake_SOW_Extract_NL-SF-2025-11.pdf) · PDF, 3 KB

```
NL-SF-2025-11 extract
Page 1
Statement of Work NL-SF-2025-11: extract
Between Northlake Utility Software, Inc. and Stones Ferry Utility District, Nashville, Tennessee. Signed December
18, 2025. Clauses 4, 5, 6, 8 and 9 only.
4. Data conversion
4.1 Northlake will convert all active and closed accounts and seven years of billing and payment history from the
legacy CIS, using extracts prepared by the District.
4.2 The District is responsible for the accuracy of its source data and for correcting it.
4.3 Three mock conversions are included. Further mock conversions are $18,500 each and take 10 working days.
4.4 Conversion is complete when 99.8% of accounts at Mock 3 carry a balance equal to the legacy balance.
Go-live will not be scheduled until this is met.
5. Hosting
5.1 Northlake hosts all production and non-production environments. The District supplies no servers.
6. Go-live and people
6.1 Go-live takes place in one of three windows: July 31 to August 3, September 4 to 8, or October 2 to 5, 2026.
6.2 The District may name up to three Northlake staff as key personnel by written notice. After notice, Northlake
will not reassign a named person before go-live without the District's written consent. If a named person leaves for
any other reason, Northlake will supply a replacement of equal experience and bear the cost of handover.
8. Charges
8.3 If go-live moves to a later window for any reason other than Northlake's default, the District will pay $10,400
per week to hold the project team from the missed window to the next one.
8.4 Work outside this Statement of Work is charged at $170 per hour.
9. Data in non-production environments
9.1 The District decides what data is loaded to non-production environments and is responsible for any notification
duty that arises from it.
9.2 Northlake offers a masking tool, which replaces names, identification numbers and bank details on load, at a
fixed price of $7,500. Installation takes two weeks from order.
```

## P-2519\_Rates\_and\_Quotes.xlsx

[Open the file](inputs/P-2519_Rates_and_Quotes.xlsx) · Excel workbook, 10 KB

**Sheet: Rates and quotes**

| P-2519 rates and quotes |   |   |   |   |   |
|---|---|---|---|---|---|
| Collected by M. Abebe and S. Guzman for the risk workshop follow-up. Last updated Mar 13, 2026. |   |   |   |   |   |
| Ref | Item | Price (\$) | Unit | Source | Note |
| Q-01 | Northlake project team hold if go-live moves | 10400 | per week | SOW clause 8.3 | Runs from the missed window to the next one |
| Q-02 | Backfill for two billing clerks on the project | 4200 | per week | Finance, 2026 rates | Continues for as long as the project does |
| Q-03 | Legacy CIS maintenance extension, one three-month block | 24600 | per block | Brightwell letter, Feb 20, 2026 | Sold only as a full block |
| Q-04 | Withdrawal fee if extension notice is withdrawn in time | 2460 | one time | Brightwell letter, Feb 20, 2026 | 10% of the block |
| Q-05 | Legacy CIS support with no maintenance in force | 310 | per hour | Brightwell letter, Feb 20, 2026 | No response time promised |
| Q-06 | Brightwell data specialist | 145 | per hour | Brightwell letter, Feb 20, 2026 | Remote. 15 working days to book |
| Q-07 | Additional mock conversion (a fourth) | 18500 | each | SOW clause 4.3 | 10 working days; would follow Mock 3 |
| Q-08 | Temporary data clerk | 31 | per hour | Fenwick Staffing, Mar 12, 2026 | 40-hour week. Five working days to start |
| Q-09 | Temporary customer service representative | 24 | per hour | Fenwick Staffing, Mar 12, 2026 | 40-hour week. Four days of induction |
| Q-10 | Contract interface developer | 130 | per hour | Existing call-off, PO 26-0188 |   |
| Q-11 | Northlake: configure standard flat-file meter import | 6400 | fixed | Northlake email, K. Fox, Mar 13, 2026 | Four weeks from order |
| Q-12 | Northlake: take the whole Tallis interface at a fixed price | 14000 | fixed | Northlake email, K. Fox, Mar 13, 2026 | Northlake would carry any overrun |
| Q-13 | Northlake consultant, time and materials | 170 | per hour | SOW clause 8.4 |   |
| Q-14 | Northlake: load closed history ahead of cutover weekend | 5600 | fixed | Northlake email, K. Fox, Mar 13, 2026 | Needs to be tried in Mock 3 |
| Q-15 | Northlake: masking tool for non-production data | 7500 | fixed | SOW clause 9.2 | Two weeks from order |
| Q-16 | Processor pre-certification review | 4800 | fixed | Halyard Payments, Mar 11, 2026 | Lets us submit on May 18 instead of June 8. Book by April 10 |
| Q-17 | Parallel bill run, old and new systems, two full cycles | 9600 | fixed | B. Moreno estimate, Mar 12, 2026 | Clerk overtime and Northlake time. Fits inside UAT |
| Q-18 | Bill insert, printed and stuffed | 0.1 | per account | Parthenon Mail, Mar 12, 2026 | Copy due May 15 for the June bills |
| Q-19 | Overflow call center, firm booking | 2150 | per week | Ridgetop Contact, Mar 12, 2026 | Eight-week minimum, paid whether used or not |
| Q-20 | Overflow call center, standby retainer | 2400 | one time | Ridgetop Contact, Mar 12, 2026 | Agents on within three working days. Sign by June 30 |
| Q-21 | Overflow call center, standby agents when called | 2350 | per week used | Ridgetop Contact, Mar 12, 2026 |   |
| Q-22 | Refresher training lab | 2800 | fixed | A. Lee estimate, Mar 12, 2026 | Week of July 27 |

**Sheet: Contingency**

| P-2519 project contingency ledger |   |   |   |
|---|---|---|---|
| Finance ledger extract, Mar 13, 2026. Approved project budget \$1,684,000; contingency \$168,400 is held on top of it. |   |   |   |
| Date | Entry | Amount (\$) | Balance (\$) |
| 2025-12-11 | Contingency approved by Board with the project budget | 168400 | 168400 |
| 2026-01-22 | Change order 1: address standardization module | -8700 | 159700 |
| 2026-02-12 | Change order 2: second test environment | -6000 | 153700 |
| 2026-03-05 | Change order 3: accessibility changes to customer portal | -8200 | 145500 |
| Nothing else is committed against contingency at this date. |   |   |   |

## P-2519\_Risk\_Register\_v1\_Nov2025.xlsx

[Open the file](inputs/P-2519_Risk_Register_v1_Nov2025.xlsx) · Excel workbook, 7 KB

**Sheet: Risk register**

| P-2519 Northlake CIS Replacement: risk register |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Version 1, prepared for Gate 1, Nov 14, 2025. Format: PM-07 rev 3. |   |   |   |   |   |   |   |   |
| ID | Status | Category | Description | Owner | P | I | Score | Response |
| R-01 | Open | Commercial | Northlake contract negotiation may run past year end and delay the start. | M. Abebe | 3 | 3 | 9 | Weekly call with Northlake legal. |
| R-02 | Open | Data | Legacy account data may be poor and balances may not convert. | E. Cook | 3 | 4 | 12 | Three mock conversions in plan. |
| R-03 | Open | People | Ebony is the only person who knows the legacy files. | S. Guzman | 2 | 4 | 8 | Cross-train. |
| R-04 | Open | Funding | Board may not approve the full budget in December. | R. Dubois | 2 | 5 | 10 | Pre-brief commissioners. |
| R-05 | Open | Technical | Tallis meter interface may be late. | S. Guzman | 3 | 3 | 9 | Chase Tallis. |
| R-06 | Open | People | Staff may forget training before go-live. | A. Lee | 2 | 2 | 4 | Train close to go-live. |
| R-07 | Open | Technical | Server hardware may be on back order. | S. Guzman | 3 | 3 | 9 | Order early. |
| R-08 | Open | Customer | Call volume may jump after go-live. | A. Lee | 3 | 4 | 12 | Overtime. |
| R-09 | Open | People | Customer service may not be able to release UAT testers. | A. Lee | 3 | 2 | 6 | Agree rota. |
| R-10 | Open | Security | Customer bank details in test systems could be exposed. | S. Guzman | 2 | 5 | 10 | TBC |
| No pricing of exposure was done at Gate 1. Next review due before Gate 3. |   |   |   |   |   |   |   |   |

## P-2519\_Risk\_Workshop\_Notes\_2026-03-11.docx

[Open the file](inputs/P-2519_Risk_Workshop_Notes_2026-03-11.docx) · Word document, 39 KB

#### P-2519 Northlake CIS: risk workshop notes

Wednesday March 11, 2026, 1:00 to 3:30 pm, Operations Center conference room. Notes: Sven Guzman.

Present: Malia Abebe (project manager, running it), Gabriel Barnes (finance director, project sponsor), Amber Lee (customer service manager), Bonnie Moreno (billing supervisor), Ebony Cook (data analyst), Paul Willis (metering and field services manager), Sven Guzman (systems lead), Kelly Fox (project manager at Northlake, by video).

Probability numbers are the 1 to 5 scale in PM-07, as the group settled them. We did not score impact or work out totals in the room. Malia to do that. Some of the cost figures got filled in on Thursday and Friday from quotes. Unless it says otherwise below, the cost if a risk happens is the same after the response as before it.

##### Old register

Went down the November list. R-01, R-04 and R-07 can all close. The contract is signed (December 18), the Board passed the full budget on December 11, and there is no server to buy because Northlake hosts it. The other seven are still live.

Missing August: everyone agreed to price it the same way whatever causes it. Five weeks of Northlake hold and our backfill, plus the legacy extension block, because any go-live after August runs past the end of maintenance.

##### Data conversion

Mock 1 came out at 96.1%. Ebony: most of what is wrong is wrong in the legacy system, so converting it again does not fix it. If we are not at 99.8% at Mock 3 we do not go in August. Group says 4 as things stand.

Two temp data clerks for eight weeks from April 6, working Ebony's lists, would get it to a 2. Kelly offered a fourth mock after Mock 3. Ebony thinks that alone gets it to a 3, and doing both is still a 2. If the number is still short on June 18 there is no clever fix, we take September. Ebony to own.

Ebony is still one deep. Nobody else can run or change the extract jobs. If she were out for more than two weeks between now and Mock 3 we would miss August. Probability 2. Sven would own it. Option: have Brightwell's data specialist shadow her for 60 hours and write the jobs up. It would not make it less likely, but then someone could step in: about 100 hours of the specialist at the same rate, and a week lost on the conversion path. She can be booked ahead for that.

Cutover weekend. The plan adds up to 58 hours in a 62-hour window, so one bad step and we are rolling back to legacy on Sunday night and waiting for September. Probability 3. Sven owns. Kelly can load the closed history the week before, which takes that step out of the weekend. Group says 1 after that. Sven wants a rollback decision point at Sunday 6 pm either way.

##### Interfaces

Tallis still have not sent the meter interface specification. It was due February 20. They now say March 27. Malia to chase as an issue. The risk is what comes next: once we have it the build could still overrun. If it does, about 240 hours more of the contract developer. Integration testing would slip past its float, but Paul can pull reads by hand so bills stay right and August holds. Probability 3.

Options on that. Kelly can set up the standard flat-file import so we go live on that and finish the proper interface later. Same probability, but the cost if it happens drops to about \$11,000 and the slip stays inside float. Or Northlake takes the whole thing at a fixed price and any overrun is theirs, though it would be just as late. Sven to own, Paul to help test.

Payments. Halyard Payments have to certify the new gateway and their queue is six weeks. We submit June 8, answer July 20, go/no-go is July 23. One failed item and we are back in the queue and out of August. Probability 3. With their pre-certification review we could submit May 18. Group says 2 then. No certificate, no go-live, Gabriel was firm on that. Sven owns.

Amber raised cards not working on day one. Agreed it is the same thing as the certification.

Bill print. Parthenon Mail need to accept our new file. If they reject it late, two billing cycles go out late, so about 3,840 accounts, and about \$14,000 in rush print and postage. Probability 2. Bonnie will send a test file out of Mock 2, by May 22, instead of waiting for June. No charge. Makes it a 1. If it still fails, Parthenon can print from PDFs for a week. Bonnie owns.

##### Billing

New rates start with bills from August 1, so the first bills out of the new system are also the first at the new rates. Bonnie: the 2019 rate change went in wrong and it took eleven billing days to catch. At 1,920 accounts a day that is a lot of wrong bills. She puts rebilling, credits and postage at \$58,000 this time. Probability 3.

Parallel bill run for two full cycles during UAT gets that to a 2, same damage if it still gets through. Gabriel asked what it costs to move the rate date instead. The next date the Board would take is October 1 and we give up about \$46,000 a month in between, though the risk would then be gone. If wrong bills are found: stop print, hold the cycle, correct, rebill. Bonnie owns.

##### Customers

Autopay cannot be carried over. 11,900 customers have to sign up again, and the account numbers change. Amber thinks calls go past what her 22 people can take for about six weeks. \$38,000 in overtime and credits if that happens. Probability 4.

Options. A bill insert to every account in June explaining it, which takes it to a 3. Overflow call center, either booked firm or on standby. Either way overflow does not stop the surge, but it holds the customers affected to under 4,000 and our own cost to about \$12,000. If standby is called we would use it for about the six weeks, on top of the \$12,000. The insert works with either one. Amber owns. Trigger she suggested: average wait over eight minutes two days running.

Bonnie brought up autopay customers calling Billing instead. Same risk, leave it with Amber.

##### People

UAT testers. June and July are the busy season for calls and Amber has promised eight testers she may not be able to spare. Probability 4. If it happens we lose four or five days of UAT and make it up with Saturdays, about \$16,000 of overtime. Four temps on the phones for three weeks would free the testers and make it a 2. Amber owns.

Training going stale before go-live: still a 2. About \$12,000 of extra floor support if it happens. A refresher lab would make it a 1. Amber owns.

Northlake people. Kelly said her lead consultant is being asked for on another job from May. If he goes, about 200 hours of Northlake time bringing someone up to speed, and we would pay for it. Maybe a week, inside float. Probability 2. The SOW lets us name key people and then they cannot be moved without our say, and Northlake bears the handover. We never sent the names in. Doing that makes it a 1, and if he still went it would cost us the week but no money. Kelly is happy to look after this one from her side.

##### Security and legacy

Test environments. Mock 1 was loaded with real names, Social Security numbers and bank details for all 38,400 accounts, and Mock 2 will be the same. If it got out we would have to notify everybody. Gabriel has \$185,000 from the insurance broker for that, notification and credit monitoring. Probability 2. Northlake's masking tool makes it a 1. Has to be in before Mock 2 loads on May 4, and the Mock 1 copy needs purging. Sven owns. If it happens: shut the environment, call the insurer and counsel, start notification.

Legacy maintenance ends August 31 (Brightwell letter). If we miss August and have not given notice for the extension, we are running billing on something nobody supports. A failure then stops billing for a week and a half and takes about 120 hours of Brightwell at their no-maintenance rate. Group says 2 for the two things together. With notice in, that cannot happen. Sven owns. The fee is only the withdrawal fee, if we go live in August and do not need the block.

##### Also mentioned

Second test environment ran out of disk on March 9. Sven is dealing with it, back by the 18th. Issue.

Server room air conditioning at the Operations Center. Paul has it on the facilities list, nothing to do with this project.

## P-2519\_Schedule\_Baseline\_v3.xlsx

[Open the file](inputs/P-2519_Schedule_Baseline_v3.xlsx) · Excel workbook, 10 KB

**Sheet: Schedule**

| Northlake CIS Replacement (P-2519): baseline schedule v3 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Stones Ferry Utility District. Baselined Feb 27, 2026, status updated Mar 13, 2026. Durations and float in working days. |   |   |   |   |   |   |   |   |
| ID | Task | Start | Finish | Duration | Predecessors | Total float | Task lead | Status / note |
| 1.1 | Steering committee Gate 3 (approve move into conversion and test) | 2026-03-26 | 2026-03-26 | 1 |   | 0 | M. Abebe |   |
| 2.1 | Mock conversion 1 | 2026-02-23 | 2026-03-06 | 10 |   |   | E. Cook | Complete |
| 2.2 | Defect fixes, round 1 | 2026-03-09 | 2026-05-01 | 40 | 2.1 | 6 | E. Cook | In progress |
| 2.3 | Mock conversion 2 | 2026-05-04 | 2026-05-15 | 10 | 2.2 | 6 | E. Cook |   |
| 2.4 | Defect fixes, round 2 | 2026-05-18 | 2026-06-05 | 14 | 2.3 | 6 | E. Cook |   |
| 2.5 | Mock conversion 3 and exit reading (99.8%) | 2026-06-08 | 2026-06-18 | 9 | 2.4 | 6 | E. Cook |   |
| 3.1 | Tallis meter interface: specification from Tallis | 2026-02-02 | 2026-03-27 | 40 |   | 15 | S. Guzman | Late. Baseline finish was Feb 20 |
| 3.2 | Tallis meter interface: build | 2026-03-30 | 2026-05-08 | 30 | 3.1 | 15 | S. Guzman |   |
| 3.3 | Payment gateway: build | 2026-03-23 | 2026-05-15 | 40 |   | 10 | S. Guzman |   |
| 3.4 | Payment gateway: submit to processor for certification | 2026-06-08 | 2026-06-08 | 1 | 3.3 | 2 | S. Guzman |   |
| 3.5 | Payment gateway: certification (six weeks in processor queue) | 2026-06-09 | 2026-07-20 | 28 | 3.4 | 2 | S. Guzman |   |
| 3.6 | Bill print: file specification and build with Parthenon Mail | 2026-04-06 | 2026-06-12 | 49 |   | 10 | B. Moreno |   |
| 3.7 | Integration test | 2026-05-18 | 2026-06-12 | 19 | 3.2, 3.3 | 10 | S. Guzman |   |
| 4.1 | Load and unit-test August 1 rate tables | 2026-05-04 | 2026-06-12 | 29 |   | 10 | B. Moreno |   |
| 4.2 | User acceptance test (UAT), 3 weeks | 2026-06-22 | 2026-07-10 | 14 | 2.5, 3.6, 3.7, 4.1 | 6 | A. Lee |   |
| 4.3 | Cutover rehearsal | 2026-07-13 | 2026-07-14 | 2 | 4.2 | 6 | S. Guzman |   |
| 5.1 | Staff training (four groups, two days each) | 2026-07-13 | 2026-07-22 | 8 | 4.2 | 6 | A. Lee |   |
| 6.1 | Go/no-go, steering committee | 2026-07-23 | 2026-07-23 | 1 | 3.5, 4.3 | 0 | M. Abebe | Fixed date |
| 6.2 | Cutover weekend, Fri 6 pm to Mon 8 am | 2026-07-31 | 2026-08-03 | Weekend | 5.1, 6.1 | 0 | S. Guzman | Fixed window |
| 6.3 | First bills from Northlake CIS | 2026-08-04 | 2026-08-04 | 1 | 6.2 | 0 | B. Moreno |   |
| 6.4 | Stabilization, two full billing months | 2026-08-04 | 2026-09-30 | 41 | 6.2 |   | M. Abebe |   |

**Sheet: Windows and calendar**

| Go-live windows and working calendar |   |   |   |
|---|---|---|---|
| Agreed with Northlake and Finance; see SOW clause 6.1 |   |   |   |
| Window | Opens | Closes | Note |
| August (baseline) | 2026-07-31 | 2026-08-03 | 62 hours, Friday 6 pm to Monday 8 am |
| September | 2026-09-04 | 2026-09-08 | Labor Day weekend. Five weeks after the August window |
| October | 2026-10-02 | 2026-10-05 | 62 hours. Last window before the year-end freeze |
| Go-live can only happen in one of these windows, because all 20 billing cycles must be closed. If one is missed, the project waits for the next. |   |   |   |
| District holiday | Date |   |   |
| Memorial Day | 2026-05-25 |   |   |
| Juneteenth | 2026-06-19 |   |   |
| Independence Day (observed) | 2026-07-03 |   |   |
| Labor Day | 2026-09-07 |   |   |

## PM-07\_Project\_Risk\_Management\_rev4.pdf

[Open the file](inputs/PM-07_Project_Risk_Management_rev4.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PM-07 rev 4
Page 1
PM-07 Project Risk Management
Stones Ferry Utility District, Information Technology. Revision 4, effective January 5, 2026. Procedure owner: Ruth
Dubois, Director of Information Technology.
1. When it applies
Every project with an approved budget over $100,000. The project manager brings the risk register up to date
before each gate and takes it to the steering committee.
2. Risks and issues
A risk is something uncertain that would affect the project if it happened. Something that has already happened, or
is certain to, is an issue. Issues go to the issue log. The register keeps a short list of items raised as risks and
moved elsewhere, saying where each one went.
Risks keep the same ID for the life of the project. New risks take the next free number. Closed risks stay in the
register with the reason and date. Where two people raise the same risk, it is entered once.
3. Writing a risk
State the cause, the event and the effect: "Because of [fact], [event] may happen, which would [effect]." Each risk
has one named owner, who must be a District employee.
4. Scoring
Score is probability times impact, each from 1 to 5. Use the probability the workshop settled on.
Probability
Chance
Value used for pricing
1
Under 10%
5%
2
10% to 30%
20%
3
31% to 50%
40%
4
51% to 70%
60%
5
Over 70%
85%
Impact is the highest of the three measures below. Record which measure set it.
Impact
Cost if it happens
Schedule
Customers and data
1
Under $10,000
No milestone moves
Fewer than 100 accounts affected
2
$10,000 to under $30,000
A milestone moves, inside its float
100 to 999 accounts affected
3
$30,000 to under $75,000
A milestone moves beyond its float,
go-live window holds
1,000 to 4,999 accounts affected
4
$75,000 to under $150,000
One go-live window missed
5,000 to 19,999 accounts affected
5
$150,000 or more
Two or more go-live windows
missed
20,000 or more accounts affected, billing
stopped for more than five working days, or a
data breach that requires notification
Rating
Score
What it means
High
12 to 25
Needs an active response. Cannot be accepted without a steering committee decision.
Medium
6 to 11
Respond if it pays to. May be accepted by the owner with a trigger and a contingency plan.
Low
1 to 5
Accept and watch. Take no-cost actions where there are any.

--- page 2 of 2 ---
PM-07 rev 4
Page 2
5. Pricing exposure
Exposure is the pricing value for the probability times the cost if the risk happens. Price cost in full, including
everything it takes to reach the next go-live window if one is missed. Work out exposure before the response and
again after it, using the probability and cost that would then apply. Customer impact that has no price is covered by
the score, not the exposure.
6. Choosing a response
The strategies are avoid (remove the cause or the event), mitigate (make it less likely or less harmful), transfer
(give the cost to someone else by contract or insurance) and accept (do nothing in advance, hold reserve).
6.1 Net benefit is the fall in exposure less the cost of the response. Compare the options, and sensible
combinations of them, on net benefit.
6.2 Choose the option with the highest net benefit that can be carried out inside the schedule float. If no option has
a positive net benefit, accept the risk. If that leaves a High risk, take it to the steering committee.
6.3 Re-score the risk as it will stand once the response is in place. A risk that has been avoided is shown as
probability 1, impact 1, cost $0.
6.4 Every response has a strategy, specific actions, a person and a due date. Every risk still rated Medium or High
after the response also has a trigger, meaning something that can be observed, and a contingency plan for when it
is reached.
6.5 Record options that were considered and not taken, with the reason.
6.6 A single response costing more than $15,000 needs steering committee approval before money is committed.
7. Contingency
Response costs are paid from project contingency. The risk reserve is the sum of exposure after response for all
open risks. Two risks can lead to the same consequence, such as the same missed window, and adding them then
overstates the reserve somewhat. The District accepts this, but the overlap should be noted.
Contingency needed is response costs plus risk reserve. If it is more than the uncommitted contingency balance,
the project manager reports the shortfall to the steering committee.
8. What the register holds
For each open risk: ID, category, risk statement, owner; probability, impact and the measure that set it, score,
rating; cost if it happens, exposure; strategy, actions, person, due date, response cost; probability, impact, score,
rating, cost and exposure after response; trigger and contingency plan. The workbook also shows a probability and
impact grid before and after response, and the contingency calculation. Totals are formulas.
9. Steering committee paper
No more than two pages. It covers the risks rated High before response and what is being done about each, any
risk the committee should know will stay Medium or High, the contingency position, and the decisions wanted.
Revision history
Rev
Date
Change
2
Jun 12, 2023
Added go-live windows to the schedule measure
3
Mar 3, 2025
Issue log split from risk register
4
Jan 5, 2026
Exposure pricing and net benefit test added (sections 5 to 7)
```
