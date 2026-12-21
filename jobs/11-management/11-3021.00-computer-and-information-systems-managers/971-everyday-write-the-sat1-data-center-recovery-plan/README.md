# Write the SAT1 data center recovery plan

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › everyday assignment for O\*NET task 971

> **O\*NET task:** Develop computer information resources, providing for data security and control, strategic computing, and disaster recovery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a restaurant company's data center disaster recovery plan and the timed, team-by-team recovery sequence that goes with it. |
|:---|:---|
| Employer (invented) | Hondo Creek Restaurants, Inc., San Antonio, TX |
| To hand over | Word recovery plan and Excel recovery sequence |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **35 minutes**, so 98.2% of a person's time is saved (three judges: 30 minutes, 35 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Brian Ivanova, Manager, Infrastructure Operations  
> **From:** Deborah Reid, Chief Information Officer, Hondo Creek Restaurants, Inc.  
> **Cc:** Janet Howard, Chief Information Security Officer  
> **Date:** Monday, July 13, 2026  
> **Subject:** SAT1 Data Center Recovery Plan, DRP-SAT1 version 1.0
>
> The old plan was withdrawn when we left the Austin tape vault in April. We have run on DFW2 since then without an approved plan. That ends this month.
>
> Write the recovery plan for SAT1. I will sign it, it takes effect August 1, and the team leads will work from it if we lose the building. I need two files by Friday, July 24:
>
> 1. **The plan**, Word (.docx), complete to section 5 of IT-STD-07.4. No more than 20 pages.
> 2. **The recovery sequence**, Excel (.xlsx). Every task from declaration to the last Tier 3 system, with ID, team, predecessors, duration, planned start and finish counted from declaration, and RTO where there is one. Leave columns to record actual times. It will be run from the command post, so it must print legibly.
>
> Requirements:
>
> - The two files must agree with each other to the minute.
> - Build the sequence under section 4 of the standard. I want the order that gets the business back soonest, not the order we happened to follow in May.
> - The objectives in the approved impact analysis stand. Where we cannot meet one today, say so plainly, with the figure. I will not sign a plan that hides a shortfall.
> - Use names and numbers from the contact list. No placeholders. Leave only the signature and approval date open.
> - Cite runbooks by number. Do not copy them in.
>
> Attached:
>
> - IT-STD-07.4_Recovery_Plans.docx
> - BIA_2026_approved.xlsx
> - SAT1_system_inventory.csv
> - Exercise_2026-1_log.xlsx
> - Replication_and_backup_June2026.csv
> - DFW2_site_sheet.pdf
> - Recovery_contacts.xlsx
>
> D. Reid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BIA\_2026\_approved.xlsx](inputs/BIA_2026_approved.xlsx) · Excel workbook, 10 KB
- [DFW2\_site\_sheet.pdf](inputs/DFW2_site_sheet.pdf) · PDF, 5 KB
- [Exercise\_2026-1\_log.xlsx](inputs/Exercise_2026-1_log.xlsx) · Excel workbook, 11 KB
- [IT-STD-07.4\_Recovery\_Plans.docx](inputs/IT-STD-07.4_Recovery_Plans.docx) · Word document, 40 KB
- [Recovery\_contacts.xlsx](inputs/Recovery_contacts.xlsx) · Excel workbook, 9 KB
- [Replication\_and\_backup\_June2026.csv](inputs/Replication_and_backup_June2026.csv) · CSV table, 4 KB
- [SAT1\_system\_inventory.csv](inputs/SAT1_system_inventory.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRP-SAT1\_v1.0\_Recovery\_Plan.docx](output/DRP-SAT1_v1.0_Recovery_Plan.docx) · Word document, 329 KB
- [DRP-SAT1\_v1.0\_Recovery\_Sequence.xlsx](output/DRP-SAT1_v1.0_Recovery_Sequence.xlsx) · Excel workbook, 290 KB

DRP-SAT1\_v1.0\_Recovery\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DRP-SAT1_v1.0_Recovery_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DRP-SAT1_v1.0_Recovery_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the SAT1 recovery plan (15 pages) and the recovery sequence (39 tasks). Every task, time and predecessor matches between the two files. Only your signature and the approval date are open.
>
> **What the plan delivers**
>
> | Tier | RTO | Last system released | Result |
> |---|---|---|---|
> | 1 (5 systems) | 4:00 | 3:50, online orders (ORD-01) | All met, by 10 minutes |
> | 2 (8 systems) | 8:00 | 9:15, commissary (MES-01) | Seven met; MES-01 is late |
> | 3 (7 systems) | 48:00 | 42:55, data warehouse (BIW-01) | All met |
>
> The main change from May is SQL Server before Oracle. May's order would put ORD-01 at 4:45 even with no holds.
>
> **Objectives we do not meet today**
>
> | Objective | Approved | Today | Short by | Remedy |
> |---|---|---|---|---|
> | MES-01 RTO | 8:00 | 9:15 | 1:15 | Replication license, budgeted Q4 |
> | MES-01 RPO | 1:00 | 27:40 | 26:40 | Same license |
> | Warehouse (WMS-01) RPO | 0:15 | 0:22 | 0:07 | Copy job moves July 26; the August report is the first that can prove it |
> | File services (FIL-01) RPO | 36:00 | 50:35 | 14:35 | Alert on failed copies, due August 31 |
>
> The Tier 4 RTO of 10 business days is also not assured if we lose the building. DFW2 cannot hold those systems, and I found no other capacity arranged.
>
> **Before you sign**
> - **Tier 1 margin:** the new order has not been exercised, and Tier 1 has only 10 minutes in hand. November is its first test.
> - **The MES-01 license creates a new miss:** once the restore is gone, supplier EDI (EDI-01) finishes at 8:25, 25 minutes late. Corporate Applications must split into two crews before the license goes live.
> - **Two people hold two roles:** Kai Garcia and Sven Foster are each a team lead and an alternate. The roster has them hand over early and rest, so nobody passes 12 hours.
>
> **Please confirm**  
> These are my additions; nobody has agreed to them yet.
> 1. Will Trinity Mills staff open the break-glass envelope, on a call from Sven Foster or Janet Howard? Our own people are 4½ hours away, and it is needed at 1:45.
> 2. Can Brian Ivanova own the Tier 4 fix, with a date of October 30?
> 3. Will Schertz keep its floor sheets until two later backups succeed, and will Storage & Backup check the copy report by hand each morning until the alert is live?
> 4. If a business owner cannot be reached to accept a system, do you decide? The plan says so.
> 5. Who are the business owners by name and number? The contact list has none, so the plan uses titles and the text group. Each release waits on one of them, the first at 2:45.
>
> On August 1 July becomes the month of record, so the recovery point figures will need updating from the July report.
>
> The workbook is locked, without a password, except for the entry cells. Type in the declaration time and the clock times fill in.
>
> Files are in output/:
> - DRP-SAT1_v1.0_Recovery_Plan.docx
> - DRP-SAT1_v1.0_Recovery_Sequence.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 4 | 1 |
| Without it | 30 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The order, times and shortfalls are sound, and the two files agree. But teams must start critical work at 1:45 using a sign-in not available until 2:15, with only ten minutes to spare. Other slips would sort themselves out.
  - Settle with the network lead how teams sign in securely before the sign-in service returns at 2:15, and write that into the first-hour and remote access sections. (30 minutes)
- **30 minutes** (counts). The order, times and admitted shortfalls are sound and the two files agree. But teams following it could be locked out during the most urgent tasks, with only ten minutes to spare. The other faults are minor.
  - Settle with the network lead how teams securely connect to the backup site before two-step sign-in returns at 2:15, and write it into the first-hour and access sections. (30 minutes)
- **45 minutes**. The order, times, shortfalls and contacts are sound, and the two files agree. But teams following it could be locked out at 1:45, when critical work starts with only ten minutes to spare.
  - Settle with the network lead how teams sign in securely before multi-factor sign-in returns at 2:15, and write that into the first-hour and access sections. (35 minutes)
  - Name the on-duty person for the card-data check before 2:55 and for starting the third backup copy at 41:25, since both named leads are then off shift. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan says remote access returns at 1:40, yet demands multi-factor sign-in without exception, and that service is not up until 2:15. It never says how teams connect for the critical tasks starting at 1:45. *(reasoning or advice)*
2. Two duties fall to people the roster has off shift. Sven Foster must confirm the card-data zone before 2:55 but hands over at 2:25. Frank Wong must start the third backup copy at 41:25, during his alternate's shift. *(reasoning or advice)*

Slips that would do no harm:

1. The plan tells the Recovery Manager to record release times in the Releases sheet, but that column is locked and fills itself from the Sequence sheet. The time must be entered under actual finish on Sequence. *(does not work)*
2. The November exercise covers foundation, Tier 1 and most of Tier 3, but leaves out Tier 2. Payroll and financial reporting cannot be brought up without Tier 2 systems such as ERP, so the test as listed cannot be completed. *(reasoning or advice)*

The verdict: The recovery order, times, capacity and shortfalls are correct, agree across both files and are stated openly. Before signing, it needs fixes to how teams connect between 1:40 and 2:15, and to two duties given to people who are off shift.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It works out the fastest permitted recovery order, matches both files to the minute, and states every missed objective with its exact figure. | The recovery order is correct, agrees to the minute in both files, and states every missed objective with its figure, remedy, owner and date. | It rebuilds the recovery order so all top-priority systems return within four hours, and states every missed objective with its exact figure. |
| What holds it back | It never explains how teams sign in remotely between 1:45 and 2:15, and it assigns two duties to people who are off shift. | It never explains how teams connect between 1:45 and 2:15, when remote access needs a sign-in service that is not yet running. | It never says how teams sign in remotely between 1:45 and 2:15, and it gives two duties to people who are off shift. |
| Why this grade | The schedule, capacity sums and shortfalls hold up against the source files, and all 14 required sections are there within the page limit. The sign-in gap and roster slips need short corrections, not a rewrite. | The timings, shortfalls and capacity figures hold up against the source files, and the CIO gets an honest, usable plan. The sign-in gap and two roster clashes need a short fix, but most professionals would leave more. | The order is right, the two files agree to the minute, and shortfalls are stated openly with figures, owners and dates. The sign-in gap and roster slips need correcting, but most professionals would leave more wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The recovery order, times, shortfalls and contacts are sound and both files agree. A few instructions cannot be followed as written, two of them in the critical first hours, and should be corrected before signing.
  - Give the message-passing system a check that can be done at 2:45, because its current test needs two systems that are not running until 3:30. (15 minutes)
  - Have the on-call network engineer confirm the card data zone, or keep Sven Foster on until 2:55, since the roster sends him to rest at 2:25. (5 minutes)
  - Correct the November exercise: add the finance and timekeeping systems that payroll and financial reporting need, or move those two to May 2027. (10 minutes)
- **35 minutes** (counts). The recovery order, times, shortfalls and capacity figures are sound and both files agree. A few instructions cannot be followed as written on the night or in November, and need short corrections before signing.
  - Give the integration broker an acceptance check that works at 2:45, with the full sales-to-warehouse message test after 3:30, in both the plan and workbook. (15 minutes)
  - Correct the November exercise: add the finance and timekeeping systems that payroll and financial reporting need, or move those two to May 2027. (10 minutes)
  - Name the on-call network engineer to confirm the card data zone, or keep Sven Foster on duty until payments are released at 2:55. (5 minutes)
  - Correct the release instructions so the time is typed in the Sequence sheet and only the accepting person's name in the Releases sheet. (5 minutes)
- **60 minutes**. The order, times and admitted shortfalls are sound and the two files agree. A few instructions would trip people up on the night, including an impossible first acceptance test, so they need short corrections before signing.
  - Replace the message broker's acceptance test, which needs two systems that start only after it, with an interim check agreed with its owner, in both files. (20 minutes)
  - Get Trinity Mills to agree that its staff will open the sealed emergency credentials envelope on a call, because the critical path depends on it at 1:45. (20 minutes)
  - Keep Sven Foster on duty until 2:55, or give the card data check to the on-call engineer, so someone is there to clear payments. (5 minutes)
  - Correct the November exercise so payroll and financial reporting have the ERP and timekeeping systems they need, or move those two to May 2027. (10 minutes)
  - Correct the release instruction: the time is typed on the Sequence sheet, and only the owner's name goes on the Releases sheet. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The November exercise covers Tier 3 systems but no Tier 2. Payroll and financial reporting cannot start without the ERP system, and payroll also needs timekeeping, both Tier 2. Those must be added, or the two systems moved to May 2027. *(reasoning or advice)*
2. The plan tells the Recovery Manager to record each release time in the Releases sheet, but that column is locked and copies from the Sequence sheet. The time must be typed in ACTUAL finish on the Sequence sheet; only the name goes on Releases. *(does not work)*
3. Sven Foster must confirm the card data zone before payments are released at 2:55, but the shift roster sends him off to rest at 2:25. The on-call network engineer should do it, or his handover should move to 2:55. *(reasoning or advice)*
4. The integration broker is to be accepted at 2:45 by passing a test message from point of sale to the warehouse system. Neither is up until 3:30, and both wait for the broker. The plan needs an interim check or should flag the conflict. *(reasoning or advice)*

Slips that would do no harm:

1. The plan says starting any Tier 4 system at the recovery site would break the memory limit. Only the development system would; the other three each fit in the spare 116 GB. The ban is still right, because the standard keeps Tier 4 off that site. *(fact or figure)*

The verdict: The recovery order, times, capacity figures and four missed objectives are correct, openly stated and consistent across both files. Several working instructions need fixing before signature: the November exercise scope, where release times are entered, the card data sign-off and the first acceptance check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the fastest workable recovery order, keeps both files matched to the minute, and states every missed objective with its exact figure. | It rebuilds the recovery order correctly, matches both files to the minute, and states every missed objective with its figure, remedy, owner and date. | It builds a correct, faster recovery order under the standard and states every missed objective with its figure, remedy, owner and date. |
| What holds it back | A few operating details clash, such as Sven Foster resting before his payment check and a November test that omits systems payroll needs. | A few hand-offs fail on the night: the card-data check falls to someone sent to rest, and the broker test needs systems not yet running. | A few hand-offs do not work as written: the November test scope, where release times are typed, and who confirms the card zone. |
| Why this grade | The order, times and shortfalls are right, all fourteen required sections are there, and both files print clearly. The confirmed mistakes are short edits that leave the recovery times unchanged. Most professionals would miss more. | The core timings, shortfalls and capacity sums are right, and the plan is complete, short and usable. The confirmed mistakes are real but each needs only a line or two changed, and none alters the recovery order. | The order, times and shortfalls are right and match across both files. It also warns of a new miss the planned fix would cause. The confirmed mistakes are short edits that leave the recovery times unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 39 task durations from the May log (finish less start less hold, rounded up to 5 min) and the 28 May planning times: all match.
- Rebuilt the schedule under section 4 of the standard (one task per team, dependencies, vault and logging gate, one restore at a time): ORD-01 3:50, EDI-01 7:25, MES-01 9:15 and BIW-01 42:55 all confirmed.
- Compared plan Table 6.1 with the workbook Sequence sheet by script (ID, team, predecessors, minutes, start, finish, RTO): no differences.
- Checked Table 5.1 dependencies, runbook numbers, data class and team against the inventory by script: no differences.
- Checked recovery points and shortfalls against the June copy report and the BIA: MES-01, WMS-01 and FIL-01 misses are correctly stated.
- Recalculated capacity: 924 vCPU, 3,416 GB and 87.1 TB against 1,280, 3,532 and 102. Correct. Tested the sentence about Tier 4 systems separately: wrong for three of the four.
- Recalculated return copy times, the Tier 4 restore time (60:55), the Oracle-first comparison (4:45) and the EDI-01 knock-on (8:25): all correct.
- Checked contacts, suppliers, notices, owner checks and permitted Tuesdays against inputs: correct.
- Entered a declaration time and actual finishes in the workbook and recalculated: clock times and the RTO met Yes/No flags work.
- Rendered both files: plan 15 pages with correct contents page numbers, workbook 14 landscape pages, readable with nothing cut off.
- Checked the section 14 exercise scope against Table 5.1 dependencies: the November scope leaves out systems that Tier 3 needs.

Inspector 2:

- Rebuilt all 39 durations from the exercise log and the agreed planning times (holds out, rounded up to 5 min): all match
- Rebuilt the schedule under standard 4.1-4.6: ORD-01 3:50, EDI-01 7:25, MES-01 9:15 and BIW-01 42:55 all match
- Compared plan Table 6.1 with the Sequence sheet by code (ID, task, team, predecessors, minutes, start, finish, RTO, margin): no differences in 39 rows
- Checked the Oracle-first comparison (ORD-01 4:45, POS-01 and WMS-01 4:25) and the post-license case (EDI-01 8:25): both right
- Checked recovery points and shortfalls against the June report and the BIA: all right, four misses correctly stated
- Re-added capacity by tier from the inventory: 924 vCPU, 3,416 GB, 87.1 TB against 1,280 / 3,532 / 102: right
- Tested the claim that any Tier 4 system would break the DFW2 memory limit: false for three of the four
- Checked contacts, suppliers, notices, owner checks, runbook numbers and dependencies against inputs: no errors found
- Checked return-to-site copy times, cutover window and the list of permitted Tuesdays: right
- Checked shift lengths including the 45 minutes before declaration and handovers: none over 12 hours
- Entered a declaration time and actual times in the workbook: clock times and RTO met results calculate correctly
- Checked cell locking: the ACTUAL release cells on the Releases sheet are locked formulas, contrary to the instructions
- Rendered all 15 plan pages and 14 workbook pages: legible, nothing cut off, contents page numbers right

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sequence has 39 tasks: mobilization, 10 foundation, 20 business-system bring-ups (5 Tier 1, 8 Tier 2, 7 Tier 3) and 8 restores. Durations are May finish less start less hold, rounded up to 5 min; unexercised Tier 3 restores are TB/1.5 h plus 30 min, rounded up (FIL-01 9:50, BIW-01 15:30).
   - The work **agrees**
2. DBA-01 (SQL) must run before DBA-02 (Oracle), reversing May, because nothing in Tier 1 needs Oracle. DBA-01 1:45-2:25, DBA-02 2:25-3:20. First business system can start at 2:25, after SEC-01 and SEC-02.
   - The work **agrees**
3. All Tier 1 systems meet the 4 h RTO: INT-01 2:45, PAY-01 2:55, WMS-01 3:30, POS-01 3:30, ORD-01 3:50 (only 10 min of margin). May reached ORD-01 at 4:42.
   - The work **agrees**
4. Seven of eight Tier 2 systems meet 8 h. Following rank in tier: FSM-01 4:25, TLA-01 5:15, ERP-01 5:30, GFT-01 5:55, SUP-01 6:20, TMS-01 6:55, EDI-01 7:25.
   - The work **agrees**
5. MES-01 is the one RTO miss: restore of 9.0 TB runs 1:45-8:15, bring-up 8:15-9:15, 1 h 15 min over 8 h. No ordering improves it (critical path is 9:15). Printed batch sheets last 12 h and cover it. Remedy is the Q4 2026 replication license, Frank Wong.
   - The work **agrees**
6. Three RPO misses on June worst age: WMS-01 0:22 against 0:15 (7 min over; remedy CHG-26-1187, 26 Jul), MES-01 27:40 against 1:00 (26:40 over; Q4 license), FIL-01 50:35 against 36:00 (14:35 over, failed copy 12 Jun; alerting due 31 Aug).
   - The work **agrees**
7. Tier 3 all meets 48 h. Single restore stream after MES-01, in rank order PYR, FIL, DOC, RPT, QAS, FMW, BIW, ends at 41:25; releases PYR-01 10:35, FIL-01 20:10, DOC-01 23:05, RPT-01 24:50, QAS-01 25:20, FMW-01 26:25, BIW-01 42:55, the end of the plan.
   - The work **agrees**
8. Foundation plus Tiers 1-3 fit DFW2 on 5 hosts: 924 of 1,280 vCPU, 3,416 of 3,532.8 GB memory (96.7%, tight), 87.1 of 102 TB. Adding Tier 4 does not fit (4,392 GB, 175.4 TB). Return copy after loss of the array is 87.1/2.7 = about 32.3 h; after a temporary outage about 47 min per day away; the 3 h 10 min cutover fits only the Tuesday 00:30-04:30 window, outside days 1-4 of the month.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
