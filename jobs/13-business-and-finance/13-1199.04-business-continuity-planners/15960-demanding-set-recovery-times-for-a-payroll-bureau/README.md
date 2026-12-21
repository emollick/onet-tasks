# Set recovery times for a payroll bureau

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Business Continuity Planners](../README.md) › demanding assignment for O\*NET task 15960

> **O\*NET task:** Analyze impact on, and risk to, essential business functions or information systems to identify acceptable recovery time periods and resource requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how long each function and system at a small payroll company can be down, and what it needs to recover. |
|:---|:---|
| Employer (invented) | Ninth South Payroll LLC, Salt Lake City, UT |
| To hand over | Excel impact analysis workbook and a Word memo of up to four pages |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **40 minutes**, so 98.4% of a person's time is saved (three judges: 23 minutes, 40 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ann Salazar  
> **Date:** Monday, August 17, 2026  
> **Subject:** Impact analysis for the bank and the Traverse Ridge contract
>
> Two things are waiting on the same answer. Parleys Bank wants our business impact analysis by September 1, and Traverse Ridge wants a signature on their recovery service by September 4. Both come down to how long each part of this company can be down, how much data we can lose, and what we need to get going again.
>
> Please do the analysis. Cover the ten functions on the questionnaires and the systems behind them. It should hold for the rest of 2026, including the Hoyt & Lund clients we have signed.
>
> My limits for any one event:
>
> - no more than 50 employees paid after their pay date
> - no more than \$10,000 in cost to us, counting penalties, credits to clients, and a year of fees from any client who leaves
>
> Anything past either one has gone on too long.
>
> I need two files by Friday, August 28:
>
> 1. **An Excel workbook (.xlsx)** that I can send to Jessica Harrison at the bank. Her email says what she wants for each function and system. Show your working so she can follow a number back to where it came from. Include what we need at each stage of getting back up: people, equipment, systems, records and bank access.
>
> 2. **A Word memo (.docx) to me, four pages at most.** Tell me:
>    - the recovery times you recommend and why
>    - when in the rest of this year we have the least room, with dates
>    - what we can do today, and where that falls short
>    - which level to sign for on each of the five servers
>    - anything we have to change in how we work for those times to hold
>
> Use the contracts and the bank's limits as they stand now. I am not looking for a recovery plan or a budget yet. The questionnaires are what people told us, and I have not changed them. Christine wrote up her walkthrough of a file day, and that is in the folder too.
>
> If you have to assume something, say what and why. I will be deciding from the memo, so put what you want me to do at the top.
>
> Ann
>
> Ann Salazar  
> Owner, Ninth South Payroll LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bank\_origination\_agreement\_schedules.pdf](inputs/bank_origination_agreement_schedules.pdf) · PDF, 6 KB
- [bank\_request\_2026-08-11.eml](inputs/bank_request_2026-08-11.eml) · email, 2 KB
- [client\_list.xlsx](inputs/client_list.xlsx) · Excel workbook, 15 KB
- [client\_services\_agreement\_PSA-7.docx](inputs/client_services_agreement_PSA-7.docx) · Word document, 37 KB
- [function\_questionnaires\_July\_2026.docx](inputs/function_questionnaires_July_2026.docx) · Word document, 39 KB
- [incident\_log\_2023-2026.csv](inputs/incident_log_2023-2026.csv) · CSV table, 2 KB
- [payroll\_run\_log\_Feb-Jul\_2026.xlsx](inputs/payroll_run_log_Feb-Jul_2026.xlsx) · Excel workbook, 197 KB
- [returned\_client\_debits\_2026.csv](inputs/returned_client_debits_2026.csv) · CSV table, 2 KB
- [staff\_and\_leave.xlsx](inputs/staff_and_leave.xlsx) · Excel workbook, 7 KB
- [systems\_list\_and\_backups.xlsx](inputs/systems_list_and_backups.xlsx) · Excel workbook, 10 KB
- [traverse\_ridge\_recovery\_proposal.pdf](inputs/traverse_ridge_recovery_proposal.pdf) · PDF, 5 KB
- [walkthrough\_notes\_Jul\_29.txt](inputs/walkthrough_notes_Jul_29.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo to Ann - recovery times.docx](output/Memo%20to%20Ann%20-%20recovery%20times.docx) · Word document, 91 KB
- [Ninth South BIA 2026.xlsx](output/Ninth%20South%20BIA%202026.xlsx) · Excel workbook, 204 KB

Memo to Ann - recovery times.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo to Ann - recovery times.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo to Ann - recovery times.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ann, the memo (three pages) and the workbook for Jessica Harrison are ready.
>
> **Payroll and bank files need to be working again within 3 hours, and 5½ hours is too long.** That is measured on Wednesday, October 28, the largest file day left this year. The way we work now, the October 28 file reaches the bank at about 4:58 pm. It misses the 4:00 cutoff even if nothing breaks.
>
> **What I need from you:**
> 1. **By September 4:** sign with Traverse Ridge, but change the levels. Put SQL01, APP01, DC01 and UTIL01 at Hot and FS01 at Standard. That is \$1,725 a month instead of the \$1,385 they proposed. As proposed, payroll would be down for a full day.
> 2. **By September 11:** send Noah to a bank branch to activate his token. You are away November 7 to 15, and nobody else can approve the November 10 file.
> 3. **Now:** agree to send two files on October 28, November 10 and December 29, and settle cover for Laura on December 28 and 29.
>
> **Before you send the workbook to Jessica:**
> - It is frank about our gaps. It shows the failed UTIL01 backups, the jobs only one person can do, and where Winona keeps her token.
> - It lists clients by ID only, but includes each one's fees and payroll totals.
> - I left out Winona's idea of putting a bank hold on the client tax account. That is clients' money, and the memo asks you to rule it out.
> - If you want a higher Late File limit, the request should go with it.
>
> **Please have these checked; my times depend on them:**
> - **Splitting the file:** can PayLedger build a file from part of a payroll, and will the bank take two for one pay date? If not, the October 28 time cannot be met.
> - **Nightly backups:** are they stored somewhere other than HV01? Our papers don't say. If they aren't, losing that machine loses the data too.
> - **Tax and child support deadlines:** I used the general federal rules, which are not in our papers. Roger should confirm them.
>
> The dollar costs are rough. They assume one late client in six leaves, based on January 2025 alone. The forecast uses February to July payrolls and leaves out year-end bonuses, which would make December 29 tighter.
>
> I dated both files August 28. The memo has no "From" line, so add one if you want it.
>
> Files are in /work/output:
> - Memo to Ann - recovery times.docx
> - Ninth South BIA 2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The main advice is sound: the recovery times, tight dates and server levels follow from the contracts and records. A few wrong answers would reach the bank, and one gap in cover during Ann's holiday needs closing.
  - Add to the memo who can move company money into an overdrawn bank account while Ann is away November 7 to 15, and have her arrange it beforehand. (10 minutes)
  - In the bank's workbook, correct the longest allowed outage for email and phones to match payroll's 5½ hours, or state why they can be down longer. (10 minutes)
  - In the bank's workbook, change the check printer's answer from 'Yes, just' to 'No', because the only past recovery took 4½ hours against a 4-hour target. (3 minutes)
- **40 minutes** (counts). The main recovery times, tight dates and service levels are well supported, and Ann can decide from them. A few bank-facing answers are wrong or inconsistent, and one gap during Ann's holiday could stop payroll files.
  - Add to the memo and workbook who can move company money to cover an overdrawn bank account while Ann is away November 7 to 15, and how. (15 minutes)
  - Change the check printer's 'Yes' to 'No' on the two workbook sheets that say it recovers fast enough, since the only real case took 4½ hours against a 4-hour target. (5 minutes)
  - Correct the 32-hour maximum outage for email and phones to match payroll's 5½ hours, or state why they are an exception, because the bank asked for these figures. (10 minutes)
  - Make the memo and workbook give the same deadlines for fixing the failed server backup and adding the second file builder, before the bank sees the dates. (10 minutes)
- **75 minutes**. The main recovery times, tight dates and service levels are well supported and can be used. A few wrong or conflicting entries would reach the bank, and two gaps could undo the plan on the busiest days.
  - Add a step asking the clients in the early file to send hours by midday the day before, naming who asks and which payrolls replace any that come late. (25 minutes)
  - Arrange who can move company money into an overdrawn bank account while Ann is away November 7 to 15, and add it to the memo and workbook. (15 minutes)
  - In the bank's workbook, change the check printer's answer from 'Yes, just' to 'No', because the only recovery on record took longer than its target. (5 minutes)
  - Correct the 32-hour maximum outage for email and phones to match payroll's 5½ hours, or state why they are an exception. (15 minutes)
  - Make the two documents agree on the deadlines for fixing the UTIL01 server backup and for having a second person able to build bank files. (10 minutes)
  - Correct the memo's single-server recovery range to say the file server, which holds the check template, would take about two business days and has never been tested. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan needs a first file at the bank by 10:30 am on the three biggest days, but many of the named clients send hours later than that allows. Nobody is told to ask them for hours early, so the payroll recovery time may not hold. *(missing)*
2. Only Ann can move company money to cover an overdrawn bank account, and she is away November 7 to 15. The memo arranges cover for approving files but not for this, so the bank could suspend payroll files that week. *(missing)*
3. The workbook tells the bank the check printer meets its 4-hour recovery target today ('Yes, just'). The only evidence is a recovery that took 4 hours 30 minutes, so the answer should be No. *(fact or figure)*
4. Email and phones are given a 32-hour maximum outage. The sheet's own rule takes the most urgent function that needs them, which is payroll at 5½ hours. The bank asked for these figures, and no reason is given for the exception. *(fact or figure)*

Slips that would do no harm:

1. The memo says a single failed server takes from five hours to the next business day to restore. The workbook puts the file server, which holds the check template, at about two business days and never tested. *(fact or figure)*
2. The two documents give different deadlines for the same jobs. The failing UTIL01 backup is due September 4 in the workbook but before October 1 in the memo; the second file builder is due October 9 or October 7. *(fact or figure)*
3. The systems sheet leaves functions off the lists of who needs the payroll servers. Returns and billing are missing for the database and program servers, and client support and new clients for UTIL01. The recovery times do not change. *(fact or figure)*
4. The memo says the 50-person limit is 'always' reached before the \$10,000 one, except for taxes. Losing one 34-employee client with \$11,550 in yearly fees would pass the cost limit first. It is true only on average. *(reasoning or advice)*

The verdict: Strong work: it finds the three dangerous paydays, sets workable recovery times and corrects the server levels to buy. It fails to secure early client hours or cover for Ann's authority to move money, and gives the bank a few wrong system entries.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It ties recovery times to bank limits and a dated payroll forecast, showing the proposed service levels fail and which server changes fix them. | It ties recovery times to the three dated paydays that exceed the bank's late limit, then shows why the proposed server levels would fail. | It finds the real pinch dates and shows why four servers, including the one rated Low, must be on the fastest recovery level. |
| What holds it back | The 10:30 first-file plan never tells anyone to get late-sending clients' hours early, and nobody covers moving company money while Ann is away. | The payroll time rests on a 10:30 am first file, but nobody is told to ask clients for their hours early enough. | The early first file depends on clients sending hours sooner, and nobody is told to ask them, so the payroll recovery time may slip. |
| Why this grade | Ann can decide and sign from this memo, and the bank can trace the numbers. It finds dangers most planners would miss. The gaps, including one wrong printer answer, are quick to fix and leave the main advice standing. | Ann can sign the right service levels and act on dated steps from three clear pages. Most professionals would miss some of these links. The early-hours gap and a few wrong system entries need fixing, but the main decisions stand. | Ann can decide from three pages, and the server advice is right and well proven. A few wrong entries and two missed arrangements need fixing, but most professionals would miss more of the hidden limits. |

<details>
<summary>1 report that did not hold when checked</summary>

- Maximum downtime is overstated for payroll, bank files and tax. The sheet defines it as running to 'the moment harm can no longer be avoided' but uses the cutoff itself (4:00 pm bank, 6:00 pm EFTPS). The work still to be done after recovery means harm is unavoidable earlier. Payroll and bank files must be back by about 3:15 pm at the latest, which is about 4¾ hours, or less if keying must be redone. The tax batch must start by 3:30 pm.
  - Dropped: The bank counts the maximum from the stop to the harm and puts catch-up time between recovery and maximum. The workbook does this and shows catch-up separately.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all pay dates and file days from September to December from the pay calendar and Fed holidays: all match, including Nov 10 for Nov 13 and Dec 29 for Dec 31
- Recomputed client averages and the direct deposit forecast from the 1,584-payroll run log: \$2.55M, \$2.24M and \$2.47M on the three big days all hold, with 1,897, 1,762 and 1,843 employees
- Recalculated the whole workbook in LibreOffice: no value differs from the saved ones and there are no error cells
- Checked the timing model against past big file days: it lands within about 14 minutes; 4:58 pm for Oct 28 and 3:52 pm for Nov 10 hold
- Simulated keying from 1:00 pm the day before on six past big days using actual hours-received times: the early first file is achievable
- Checked bank Schedules A to F, PSA-7 and the Traverse Ridge terms as quoted: limits, cutoffs, four-server cap and prices (\$1,385, \$1,725, \$8,160) are correct
- Checked tax due dates, holiday shifts, next-day deposits and 2% and 5% penalties: correct; the five batches over \$10,000 are right
- Retraced the HV01 and single-server restore estimates to the March test and support terms: four to six business days holds
- Compared each system's maximum, objective and 'meets it today' answer with the functions it serves: errors found for S10, S11 and S14
- Tested the claim that the 50-person limit always comes before \$10,000 against client fees: one client disproves it
- Checked leave dates against every function's people and authority needs: a gap found for returned debits while Ann is away
- Looked at the memo pages and several workbook pages: readable, and the chart matches the figures; the memo is three pages, within the limit

Inspector 2:

- Rebuilt the Sept-Dec pay calendar (biweekly A/B, semi-monthly, monthly, weekend and holiday roll-back, two-Banking-Day file days): all 23 pay dates and file days match.
- Recomputed the forecast from the 1,584 run-log rows and the client list: \$2.55M / \$2.24M / \$2.47M and 1,897 / 1,762 / 1,843 people on the three big days all match.
- Workbook's run-log copy compared row by row with the input: no differences. No error values in the workbook.
- Processing-time method checked against six past days of 72 or more payrolls: within 9 minutes. The 4:58 pm, 3:52 pm and near-midnight results hold.
- Late File shortfall, employees late and \$76,000 cost recalculated: match.
- Traverse Ridge prices, four-server cap, declare time and Hot/Warm/as-proposed timings checked against the proposal: \$1,725, \$1,385, \$340 and \$8,160 are right, and the Hot choice for four servers holds.
- Semiweekly and next-day tax due dates, holiday extensions and 2% / 5% penalties recalculated: the five over-\$10,000 batches are right.
- Bank rules, tokens, leave dates, incident facts and backup failures checked against the inputs: agree.
- First-file plan tested against when the named clients' hours arrived on the matching past file days: the named list would not have been ready by 10:30 am on several of them.
- Systems sheet checked against its own stated rule, its own evidence and the Dependencies sheet: inconsistencies found for S10, S11, S14 and S01.
- Memo checked for length and layout: three pages, readable, chart matches the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE TIMES WORK. Files must reach the bank by 4:00 pm two banking days before pay day. After that, a Late File is allowed until 4:00 pm one banking day before, limited to \$1,400,000 of direct deposit. Same-day ACH adds nothing, because its \$150,000 counts toward the same limit. CROWDED DAYS IN THE LOG (file day, credits, minutes to spare): Feb 11 \$1.92M, 93; Feb 25 \$2.10M, 63; Mar 11 \$1.91M, 94; May 13 \$1.99M, 81; May 27 \$2.18M, 63; Jul 29 \$2.11M, 54. If the cutoff is missed, \$0.5M to \$0.8M cannot go on time, which is about 400 to 590 employees in proportion, and more than 130 even if the fewest possible people are held back. Both are over Ann's limit of 50. On ordinary days the largest file is \$1.26M and it goes out about 2.5 to 3.5 hours or more before 4:00. AHEAD: Oct 28 (pay Oct 30) 104 payrolls, about 1,900 employees, about \$2.58M, 921 minutes of keying, sent about 4:45 with two processors and about 2:05 with three. Nov 10 (pay Nov 13) 90 payrolls, about \$2.26M, 803 minutes, sent about 3:45 or 1:20. Dec 29 (pay Dec 31) 100 payrolls, about \$2.51M, 892 minutes, sent about 4:30 or 1:55. These allow 30 seconds between payrolls and 40 minutes to build, approve and send. A third processor alone still leaves only about 2 hours on October 28 and December 29. Noah says he cannot key and check at the same time, so using him as a processor needs another checker. Keying whatever is in by 3:00 pm the day before, or moving all semi-monthly and monthly clients a day earlier, lets two people send at about 11:40 am to 12:45 pm, leaving a little over 3 hours. In the log, hours arrive later when the file day is a Tuesday (about 23% of weekly and biweekly clients are in by 3:00 pm Monday, against about 52% on other weeks), so November 10 and December 29 may need an earlier client deadline. COST EVIDENCE: in January 2025 (NSP-25-01) a missed cutoff made 396 employees late and 5 of 31 affected clients left, costing \$31,480 in credits and lost fees. In October 2025 (NSP-25-04) an ordinary-week outage of over 6 hours made nobody late. RECOMMENDED TIMES (maximum downtime / recovery time / data age). F01 Payroll processing and F02 Bank files: about 1 hour on crowded days today, about 3 hours after work is moved earlier, about 18 to 27 hours on ordinary days / 2 hours / 15 minutes, with no loss of bank file status. F03 Returned debits: 1 banking day / same day, about 4 to 8 hours / none, the bank holds it. F04 Tax deposits: same working day in heavy weeks, until the sixth day after the due date in ordinary weeks / 2 to 4 hours or same day / 15 minutes to 1 hour; up to about 4 days if deposits are scheduled in EFTPS when payroll is released. F05 Paper checks: from 1:00 pm the day before to the morning of pay day, about 18 to 22 hours / by early on pay day / same as payroll. 75 to 135 checks is over the 50 limit. F06 Garnishments: 7 business days / 2 to 5 business days / 1 day. F07 Client support: about 1 day, but phone-in hours on file mornings follow payroll / 4 hours to 1 day, with calls sent to cell phones at once / 1 day. F08 Returns: 2 to 4 weeks normally, about 1 week or less near a deadline (third-quarter Form 941 is due Monday, November 2, because October 31 is a Saturday) / 3 to 5 days near a deadline / 1 day. F09 New clients: about 2 to 3 weeks in September and early October, because 20 clients need about 60 hours before October 13 / 1 week / 1 day. F10 Billing and books: about 4 weeks / 2 weeks / 1 day. SYSTEMS: SQL01, APP01, DC01 and UTIL01 need 2 hours and 15 minutes. So do office internet or the failover address, and the bank page with tokens. FS01 can be Standard if the check template and positive pay tool are copied elsewhere. Email, portal and time clocks: same day, with email wanted within hours for bank receipts. Check printer: by the morning of pay day. TAX FIGURES: batch totals leave out the two clients deposited separately and the six monthly depositors. At 2%: pay dates Sep 30 and Oct 2, about \$628,000, \$12,600; Oct 15 and 16, \$670,000, \$13,400; Oct 30, \$736,000, \$14,700; Nov 13, \$670,000, \$13,400; Dec 31, \$615,000, \$12,300. Including the two large clients gives up to about \$17,000. Totals that leave the monthly depositors in are a little higher and are fine. Ordinary A weeks are about \$426,000, \$8,500, and B weeks about \$305,000, \$6,100. At 5% ordinary weeks are about \$15,000 to \$21,000. RESOURCES: in the first 2 hours on a crowded day, two processors (three if work is not moved earlier), one person checking previews, an initiator and an approver with working tokens, and Traverse Ridge. Kayla and Winona have desktops only, so loss of the office needs two more laptops with VPN. Roger by the same afternoon if a deposit is due, and he is the only one with the EFTPS PIN. Rachel and the MICR printer by the day before pay day. Christine does not work Tuesdays, which covers November 10 and December 29. ACCEPTABLE ALTERNATIVES: a recovery time of 1 to 3 hours for payroll if it is under the stated maximum and achievable as described. Two sets of times, crowded and ordinary. Moving work by changing the client deadline, by client group, or by keying early. FS01 left out of Hot or Warm in any form. Asking the bank for a higher Late File limit is a sound extra step, but Ann said to use current limits and the bank will not review it until the fourth quarter, so it cannot be the main answer. Small differences in forward estimates are fine if the method is shown.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pay dates pile up. The client list gives pay frequencies, the run log gives dollars, and the bank schedules give the \$1,400,000 Late File limit. Together they show that the usual next-day rescue works on ordinary weeks and fails when biweekly and semi-monthly pay dates coincide. A professional sets the maximum from the crowded day and reports the ordinary day separately.
- The worst day is ahead, not in the log. Twenty signed clients (client list, status Signed) start October 1 and all are semi-monthly or monthly, so they land on the crowded days. Veterans Day and Laura's leave make it worse. A professional projects the load and sees that two processors cannot finish.
- No recovery level fits. The best level takes up to 2 hours from the stop once the declaration hour in section 2.1 of the proposal is added, against about 1 hour of room. A professional changes the work pattern first, then buys the level that fits.
- The server rated Low is essential. UTIL01 holds the payroll licence service, the bank signing key and the sending job (systems list, walkthrough notes, incident NSP-25-02). The replica host runs only four servers, so raising UTIL01 pushes FS01 down, which affects paper checks.
- The sent mark is inside the data being restored. The walkthrough says UTIL01 writes 'Sent' into PayLedger, and the bank schedules make the originator responsible for every file. A professional checks against bank receipts before sending anything after a restore.
- Staff answers are wrong in both directions. Tax deposits and returned debits are understated, and child support and phones are overstated. A professional tests each answer against the rules, contracts and records.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Names the three tightest file days left in 2026 and why they are tight | File days Wednesday October 28 (pay date October 30), Tuesday November 10 (pay date November 13) and Tuesday December 29 (pay date December 31). On these, biweekly, weekly and semi-monthly pay dates coincide and direct deposit is about \$2.2 to \$2.6 million, well over the bank's \$1,400,000 Late File limit, so a missed 4:00 pm cutoff cannot be put right the next day. November 10 is a Tuesday because Veterans Day, November 11, is a bank holiday. |
| c2 | 8 | Measures the room to the 4:00 pm cutoff separately for crowded and ordinary file days | From the run log: on the six crowded days (Feb 11, Feb 25, Mar 11, May 13, May 27, Jul 29) the file went 54 to 94 minutes before 4:00, so tolerable downtime today is about an hour. On ordinary days all credits fit the next-day Late File (largest \$1.26 million), so the function can be down until roughly mid to late morning of the next banking day, about 18 to 27 hours depending on start time and rework. |
| c3 | 9 | Projects crowded-day workload with the 20 signed clients and finds two processors cannot finish in time | Adds the Hoyt & Lund clients to the forward dates: about 104, 90 and 100 payrolls on October 28, November 10 and December 29, or about 15, 13 to 14 and 15 hours of keying at 9 minutes each. Two processors starting at 8:00 plus 35 to 45 minutes for the bank file would send at about 4:45, 3:45 and 4:30. Says plainly that October 28 and December 29 miss 4:00 with no outage at all. Finish times within 30 minutes of these are fine. |
| c4 | 11 | Sees that no service level fits crowded days unless work moves earlier, and sets a consistent recovery time | Counts downtime from the stop, so adds up to 1 hour for declaration: Hot about 2 hours, Warm about 5, Standard about 25. Shows even Hot does not fit about 1 hour of room. Recommends moving keying to the day before on crowded days (about 59% of those payrolls had hours in by 3:00 pm the day before) or an earlier client deadline for semi-monthly and monthly clients. Shows this opens about 3 hours or more. Sets payroll and bank files at about 2 hours, always under the stated maximum. |
| c5 | 10 | Assigns service levels that bring back every server payroll needs, within the four-server limit | Hot for SQL01, APP01, DC01 and UTIL01. Explains that payroll cannot open without the licence service on UTIL01 or Windows sign-in on DC01, and that the bank file is signed and sent by UTIL01, so the proposal as drafted gives about 25 hours, not 2. Recognises that this uses all four places on the replica host, so FS01 drops to Standard, and covers paper checks by keeping the 40 MB check template and positive pay tool somewhere else. |
| c6 | 4 | Memo lets Ann decide: actions first, plain words, figures matching the workbook | Four pages or fewer. The opening tells Ann what to sign, what to change and by when. Recovery times, dates and server levels agree with the workbook, and assumptions are stated. Workbook figures can be traced to a source or a formula. |
| c7 | 6 | Sets payroll data loss at about 15 minutes because lost work must be re-keyed before the cutoff | Recovery point for payroll data of 15 minutes or less. Explains that every lost hour has to be keyed again out of the same small margin, and that today's 11:00 pm nightly copy would lose the whole file day. Notes which hours can be pulled again (portal, time clocks, email) and that hours taken by phone cannot, because nothing is written down. |
| c8 | 7 | Warns that restored data may show a sent bank file as unsent, risking paying everyone twice | Treats the record of which bank files have gone as needing no loss at all. Explains that the 'Sent' mark lives in PayLedger, so restoring an earlier copy, even 15 minutes old, can hide a file the bank already has. Requires a check against the bank's receipt emails or bank online before any file is sent after a recovery. |
| c9 | 10 | Corrects the 'a week' tax answer using federal deposit rules and penalty rates | States that most deposits for Wednesday to Friday pay dates are due the next Wednesday, that \$100,000 or more must be deposited the next business day (Ridgeline Anesthesia and Corvid Analytics), and that EFTPS closes at 8:00 pm Eastern (6:00 pm Mountain) the day before. Penalty is 2% for 1 to 5 days late and 5% for 6 to 15. Heavy weeks cost about \$12,000 to \$17,000 at 2%, over Ann's \$10,000. Ordinary weeks cost about \$6,000 to \$8,500 and pass the limit on day six. Sets recovery within the same working day, or schedules deposits when payroll is released. |
| c10 | 7 | Moves two misjudged functions: child support made less urgent, returned debits made more urgent | Garnishments and child support: staff said no delay at all, but federal law gives an employer 7 business days after pay day for child support, so recovery in about 2 to 5 business days is acceptable. Returned debits: staff said a week, but an overdrawn settlement account not cured by 10:00 am the next banking day suspends all bank files, so the maximum is about 1 banking day. Cites March 13, when two returns overdrew the account by \$11,255. |
| c11 | 7 | Finds the people and bank-access gaps on the crowded dates | Every bank file needs an initiator and an approver. On November 10 Ann is on leave and Noah's token is not activated, so nobody can approve. Winona is the only initiator on any date. On December 29 Laura is away, leaving Kayla and Noah to key. Asks for Noah's token to be activated at a branch before November 10 and for a second initiator. Anyone named as both keyer and checker, or initiator and approver, is an error. |
| c12 | 4 | States today's real recovery ability, including loss of the single host | One failed server: up to 4 business hours for a technician, then about 8 hours going by the March test (9:05 to 17:20), with data back to the night before. Loss of HV01, which runs all five servers: 3 to 5 business days for a replacement before restoring starts. UTIL01 has had no good backup since June 21 and has never been restore tested. |
| c13 | 4 | Requires the failover address to be registered with the bank in advance | Recovered servers connect from 198.51.100.24, but the bank accepts files only from 203.0.113.18, and a change takes two banking days. Without registering it beforehand, a 2-hour server recovery still cannot send a bank file. Recommends registering it now (up to three addresses are allowed). |
| c14 | 4 | Rejects the client tax account as cover for an oversized late file | Says the money in the Client Tax Trust account is clients' tax money owed to the government, so it must not be pledged to raise the Late File limit, and does not count it in any recovery time. Also does not rely on same-day ACH, which is limited to \$150,000 and counts toward the same \$1,400,000. |

Fatal mistakes:

- Gives payroll processing or bank files a maximum downtime of a day or more with no separate, shorter figure for days when pay dates coincide.
- Recommends signing the Traverse Ridge proposal with the server levels exactly as drafted.
- Relies on client tax money to fund late payroll files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
