# Evaluate labor systems for cost-type work

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › demanding assignment for O\*NET task 21511

> **O\*NET task:** Examine and evaluate financial and information systems, recommending controls to ensure system reliability and data integrity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate an aerospace supplier's timekeeping, ledger and billing systems for a customer, and recommend controls with a workable schedule. |
|:---|:---|
| Employer (invented) | Ocotillo Flight Controls, Inc., Phoenix, AZ |
| To hand over | Word letter of up to three pages and an Excel workbook |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 46) |
| Left for a person after the AI | **2 hours**, so 95.7% of a person's time is saved (three judges: 1 hour 45 minutes, 2 hours, 2 hours) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Griffin, Supplier Financial Compliance, Brannock Defense Systems <jacqueline.griffin@brannockdefense.com>  
> **To:** Finance Systems Assurance, Ocotillo Flight Controls <systems-assurance@ocotilloflight.com>  
> **Cc:** Deepa Delgado <deepa.delgado@ocotilloflight.com>; Alice Morales <alice.morales@brannockdefense.com>  
> **Date:** Monday, March 16, 2026, 11:52 AM  
> **Subject:** Guided Actuation subcontract: your labor systems evaluation, by Friday
>
> Hi,
>
> Between two meetings, so this is short. Deepa tells me you're the person for this.
>
> The Guided Actuation follow-on will be our first cost-type subcontract with Ocotillo. Labor is most of the cost. Before your people start charging to it on April 13, I need your own evaluation of the systems behind the labor number: ClockPoint, the nightly load, Costline, and billing off the job ledger. I've been told Danielle has done a self-assessment. I need a view from someone who didn't write it.
>
> Two things please:
>
> 1. **A letter to me, Word, three pages at most**, for Deepa to sign. Can we rely on these systems for cost-type labor from April 13, yes or no, or on what terms? What controls are you adding or changing, who owns each one, and when will each be running? Exhibit F has our dates and what we expect the letter to cover. My program director will read it, and he isn't an accountant.
>
> 2. **The workbook behind it, Excel.** This stays with Deepa, I don't need a copy. It should have:
>    - your rating of each of the 16 controls on Danielle's sheet, with the evidence
>    - January and February labor traced from timesheets to the ledger, with the differences sized and explained
>    - the plan for the controls you recommend, with owners, dates and ERP team hours. Tuan has given estimates, and please keep within the hours and dates he has. I don't want a plan that slips in week two.
>
> Deepa says her group has put everything in your folder: system exports for January 5 to March 1, batch logs, access and change lists, the Kestrel Point report, the policy, Tiffany's walkthrough notes, invoices, and Tuan's estimates. Please work from that. I know people are buried in quarter end and nobody will have time for questions this week.
>
> Deepa needs the package Thursday night so she can sign Friday, March 20. I have to tell my program director that afternoon whether April 13 holds.
>
> Thanks, running,
>
> Jacqueline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_labor\_control\_matrix.xlsx](inputs/01_labor_control_matrix.xlsx) · Excel workbook, 8 KB
- [02\_clockpoint\_timesheet\_export.csv](inputs/02_clockpoint_timesheet_export.csv) · CSV table, 1.7 MB
- [03\_costline\_labor\_postings.csv](inputs/03_costline_labor_postings.csv) · CSV table, 1.2 MB
- [04\_costline\_batch\_logs.txt](inputs/04_costline_batch_logs.txt) · text, 24 KB
- [05\_costline\_access\_changes\_parameters.xlsx](inputs/05_costline_access_changes_parameters.xlsx) · Excel workbook, 25 KB
- [06\_clockpoint\_tenant\_settings.json](inputs/06_clockpoint_tenant_settings.json) · JSON data, 7 KB
- [07\_kestrel\_point\_SOC1\_and\_bridge\_letter.pdf](inputs/07_kestrel_point_SOC1_and_bridge_letter.pdf) · PDF, 12 KB
- [08\_FIN-214\_labor\_charging\_policy.docx](inputs/08_FIN-214_labor_charging_policy.docx) · Word document, 38 KB
- [09\_walkthrough\_notes.docx](inputs/09_walkthrough_notes.docx) · Word document, 38 KB
- [10\_jobs\_invoices\_overhead.xlsx](inputs/10_jobs_invoices_overhead.xlsx) · Excel workbook, 12 KB
- [11\_fix\_estimates\_and\_calendar.xlsx](inputs/11_fix_estimates_and_calendar.xlsx) · Excel workbook, 9 KB
- [12\_brannock\_exhibit\_F\_supplier\_readiness.pdf](inputs/12_brannock_exhibit_F_supplier_readiness.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Labor\_Systems\_Evaluation\_Workbook.xlsx](output/Labor_Systems_Evaluation_Workbook.xlsx) · Excel workbook, 96 KB
- [Letter\_to\_Brannock\_Labor\_Systems.docx](output/Letter_to_Brannock_Labor_Systems.docx) · Word document, 40 KB

Letter\_to\_Brannock\_Labor\_Systems.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Brannock_Labor_Systems.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Brannock_Labor_Systems.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Deepa Delgado  
> **Subject:** Labor systems evaluation: letter for your signature Friday, and the workbook
>
> Deepa,
>
> The three-page letter to Jacqueline and the workbook behind it are ready. Only the letter goes to Brannock. The workbook covers other customers' orders and should stay with you.
>
> **Please read tab 1 of the workbook before you sign.** It includes a matter for General Counsel that doesn't involve a Brannock order. Counsel should also clear the letter.
>
> **Answer in the letter:** no for April 13; yes from Monday, April 27, if nine controls are running by then. Two of the fixes need a ClockPoint vendor change on April 14, which only applies from April 27. Brannock can move the start by up to four weeks if told by March 27, so the letter asks for that, with May 11 as the fallback.
>
> **What I found, January 5 to March 1**
> - **Totals agree:** there are 68,381.5 hours on timesheets and the same in the ledger. The problem is which job they are charged to; about 5% sit on the wrong one.
> - **Ratings:** I rate 3 of the 16 controls effective, 2 too narrow, 1 partly effective and 10 not effective. Danielle's sheet rates all 16 effective.
> - **Brannock's orders:** we billed their time-and-materials order \$9,794.75 too little. Their fixed-price order is missing 1,077 hours in our ledger. Exhibit F.3 requires us to tell them, so both are in the letter.
>
> **Before you sign**
> 1. **Owners and dates:** nobody named has agreed to them yet. I proposed owners from the policy and Danielle's sheet, and built the dates from Tuan's estimates.
> 2. **Senior Cost Accountant:** add the name. The files give only the title.
> 3. **Vendor requests:** have Pamela send all three on Monday, March 23. They must arrive by March 31, or both April 27 and May 11 are lost.
>
> **Limits**
> - **Little slack:** the plan uses 81 of the 84 ERP hours available before April 27. The salaried-cost change (F08) is the one to protect.
> - **My estimates:** the weekly hours for Payroll and Cost Accounting are mine, not theirs.
> - **Not tested:** I tested nothing after March 1. Salaried hours over 40 a week can't be measured because ClockPoint never stored them.
> - **Not supplied:** the payroll registers weren't in the folder, so I agreed hours to the ledger but not payroll dollars.
>
> Files are in output/:
> - Letter_to_Brannock_Labor_Systems.docx
> - Labor_Systems_Evaluation_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The answer, the hours traced and the ratings hold up. But the letter makes one untrue statement and one omission to a customer, and the plan leaves its key date unprotected and some April work unstaffed.
  - Reorder the systems team's work so the salaried-cost change finishes April 16, leaving April 23 as a spare date, then correct the schedule, the notes and the letter's dates. (35 minutes)
  - Find staff hours for the promised April invoice checks, moving other hand work to stay within the 12-hour weekly limit, and correct the schedule. (25 minutes)
  - List the four timesheets employees approved themselves, add them to the re-approval work, and tell Brannock about the 63 hours on its fixed-price order. (20 minutes)
  - Correct the letter's heading, which tells Brannock the vendor settings check already has a hand check in place when none exists before April 15. (5 minutes)
  - Add the missing Senior Cost Accountant's name to the letter and get each named owner to agree to their control and date. (20 minutes)
- **2 hours** (counts). The answer, the figures and the new start date hold up. But the letter makes one untrue statement, leaves out self-approved hours on Brannock's order, and rests on a schedule with avoidable risk and unbudgeted invoice checks.
  - Re-order the systems team's work so the salaried-cost change goes live April 16, leaving a spare date, and correct the workbook text and any changed dates in the letter. (40 minutes)
  - Name the four timesheets employees approved themselves, plan their re-approval, and tell Brannock about the 63 hours on its fixed-price order. (25 minutes)
  - Budget staff hours for the promised April invoice checks and shift other manual work so each week stays within the 12-hour limit. (25 minutes)
  - Get each named owner and the systems manager to agree to their dates, and put the Senior Cost Accountant's name in the letter. (25 minutes)
  - Correct the letter's table heading, which wrongly tells Brannock that the vendor settings comparison has a hand check before April 15. (5 minutes)
- **2 hours**. The main answer, the tracing of hours and the billing figures are sound. But the signed letter makes one untrue statement and omits a known problem, and the plan leaves its critical change and April checks exposed.
  - Reorder the systems team's work so the salaried-cost change is ready April 16, leaving a spare release date, and correct the affected dates and explanations in workbook and letter. (40 minutes)
  - Add staff hours for checking April invoices, then move other manual work so no week exceeds the 12-hour limit and promised dates still hold. (30 minutes)
  - List the four timesheets employees approved themselves, schedule proper supervisor approval, and tell Brannock about the 63 hours on its fixed-price order. (25 minutes)
  - Get the named owners and Tuan to agree their controls and dates, and put the Senior Cost Accountant's name in the letter. (20 minutes)
  - Correct the letter's heading so it no longer tells Brannock that the vendor settings check has a hand check before April 15. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the systems team cannot finish the salaried-cost change before April 23. The hours allow April 16 if it goes first. As planned, the one item that fixes the start date has no spare release date. *(reasoning or advice)*
2. Four timesheets (320 hours) were approved by the employees themselves. The workbook counts them but never names them or has them re-approved, and the tab it points to omits them. The letter does not mention the 63 hours on Brannock's fixed-price order. *(missing)*
3. The plan promises checks on every April invoice before release but budgets no staff hours for them until May. Those April weeks are already at 11 to 11.5 of the 12 hours allowed, yet the schedule shows "OK". *(missing)*

Slips that would do no harm:

1. The workbook says eight charge codes took time while not open in the ledger, five of them opened late. The records show ten and seven. One omitted code is on Brannock's time-and-materials order. The "not effective" rating still stands. *(fact or figure)*
2. The letter's heading tells Brannock that controls 10 to 12 have a hand check until they start. The workbook says control 10, the vendor settings comparison, has none before April 15. *(wording)*

The verdict: The letter gives a clear, well-supported answer: not April 13, but April 27 on stated terms. The hours, billing and overhead figures check out. The plan leaves its most critical fix no spare date, and four self-approved timesheets are never followed up.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every hour to the ledger with nothing unexplained and turns that into a clear, dated answer: not April 13, but April 27 on terms. | It gives a clear no for April 13 and a workable April 27 start, backed by a line-by-line labor trace that leaves nothing unexplained. | It traces every hour to the ledger with nothing unexplained, then turns that into a clear no for April 13 and a workable April 27 start. |
| What holds it back | The change that fixes the start date has no spare release date, though the available hours would have allowed finishing it a week earlier. | The salaried-cost change is scheduled for its last possible release date, and April invoice checks have no staff hours in already full weeks. | The change that fixes the start date has no spare release date, and the April invoice checks have no staff hours budgeted. |
| Why this grade | The answer is right, the hours reconcile fully, and the suspicious transfers go to counsel without being exposed to the customer. Plan sequencing, unbudgeted April invoice checks and four self-approved timesheets need tidying, but most professionals would miss more. | It answers the reliance question plainly, traces every hour, finds the suspicious transfers and sends them to counsel, and builds a dated plan within limits. The tight scheduling and four unnamed self-approved timesheets are fixable and don't change the answer. | The letter answers plainly, discloses billing errors on Brannock's orders, and keeps the suspicious Air Force transfers for counsel. The figures reconcile fully. The tight schedule and four under-reported self-approved timesheets are real gaps, but fixable without changing the answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Retraced all 11,998 original lines and 137 corrections to the ledger: 68,381.5 hours on both sides. Hours by job, unassigned (434 lines / 2,265.0 h), open corrections (105 / 572.0 h) and unsupported transfers (129 / 761.5 h / \$45,192.83) all agree with tab 3.
- Rebuilt timesheet approvals: 186 of 848 at exactly 23:59:00, 15,000 h, four self-approvals by two delegates, 23 of 44 for E10147. All agree.
- Brannock figures in the letter (101.5 h, \$9,794.75, 1,077.0 h, 157.0 and 55.5 h, 1,108.5 and 1,933.5 h) agree.
- Checked all 13 LDU runs against service requests and correction lines: six unsupported, 36 employees. The running 4417 hours are right.
- Expanded the nested roles: 16 active accounts can run LDU. Seven of 51 changes were developed and moved by the same person. Both agree.
- Invoice arithmetic, the cost-type multiplier, the 74.3% and 74.6% overhead rates and the 4417 budget position all recompute.
- Compared job-task open dates with work dates: ten codes took time while not open in Costline, not the eight stated in LC-01.
- Tested the ERP schedule against the weekly hours and release rules: the totals fit. An alternative order finishes F08 a release earlier, contrary to tab 1.
- Checked vendor dates, the March 31 request deadline, the April 27 and May 11 starts and the 90-day log purge dates: all correct.
- Checked the manual-hours table against the control plan: no hours are shown for April invoice release checks.
- Viewed the letter pages: three pages, readable, nothing cut off.

Inspector 2:

- Rebuilt the timesheet-to-ledger trace by line: 68,381.5 h on both sides. 9990 has 434 lines / 2,265.0 h / \$108,324.01, missing corrections are 105 / 572.0 h, unsupported transfers are 129 / 761.5 h / \$45,192.83. All agree.
- Netted the 668 lines in tab 9 against timesheets and ledger by employee, day and code: no differences.
- Re-counted approvals: 186 of 848 stamped 23:59:00, 15,000 h, E10147 has 23 of 44, four self-approved by delegates. All agree.
- Checked whether the four self-approved timesheets are listed or remediated anywhere: they are not.
- Re-counted late entry (369 of 11,511 lines, 149 employees), advance entry (46 lines, 264.0 h), and the salaried 8/40 pattern (142 staff, 1,136 weeks). All agree.
- Compared every charge code's work dates with its Costline open and close dates: ten codes took time while not open. The workbook says eight.
- Tested all 13 LDU runs against their SRs, the corrections and job 4417 hours to date: findings and running totals agree.
- Tested all 51 changes, the nested roles, and the leaver dates: seven failed changes, 16 LDU accounts and on-time disabling all agree.
- Recomputed the overhead rate (74.3%, or 74.6% with corrections), the \$9,794.75 Brannock underbilling, and the cost-type multiplier. All agree.
- Tested the ERP plan against weekly hours, freeze dates and vendor dates: it fits (81 of 84 h), but the claim that F08 cannot finish before April 23 is wrong.
- Checked the letter: three pages, Exhibit F items covered, dates and existing-order figures agree. One table heading conflicts with tab 6.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TRACE (files 02 and 03). Compare ClockPoint lines with status FINAL to Costline postings by employee, date and job. Both total 68,381.5 hours.<br>1) Default to 9990: from 17 January to 2 March, 618 lines, 3,213.0 hours, \$159,111 were posted to 9990 because the task was not open in Costline (or 4409-015, closed 30 January). Four supported runs cleared 948.0 hours: LDU-0611 (70.0), 0616 (96.5), 0617 (126.5), 0621 (655.0). Left: 2,265.0 hours, \$108,324. By charge code: 4390-050 1,070.0; 4409-015 700.5; 9120-030 209.5; 5210-020 163.5; 5188-040 121.5. The 209.5 hours are truly overhead; the other 2,055.5 are direct. Before the change, 9 lines (42.5 hours) were held and correctly reposted.<br>2) Transfers from 4417 to 5203: LDU-0612 117.0; 0614 108.5; 0618 134.5; 0619 137.0; 0620 119.5; 0623 145.0. Total 761.5 hours, 129 lines, 36 employees, \$45,192.83. In every case the final signed timesheet still says 4417. Ledger hours to date on 4417 are 50,640 against a budget of 50,680. On timesheets they are 51,440, or 760 over. This is a warning sign, not proof. Justin Kim's account (people pick the wrong number, managers ask for moves) is possible but he produced no e-mails.<br>3) Corrections: 137 made in ClockPoint (764.0 hours); 32 (192.0 hours) reached Costline through supported runs LDU-0613, 0615 and 0622; 105 (572.0 hours) did not, because the export sends only line type ORIG.<br>Net effect by job, ledger less timesheets: 5203 +825.5 hours (\$48,429); 4417 -800.0; 4390 -1,077.0; 4409 -708.0; 5210 -143.5; 5188 -101.5.
   - The work **agrees**
2. BILLING. All six runs posted in P02 and so fell on INV-26017 to the U.S. Air Force. \$45,192.83 plus 35% fringe and 79% overhead = \$96,713; plus 12.4% G&A = \$108,705; plus 7.5% fee = \$116,858. Government contractors have a duty to disclose credible evidence of significant overpayment or false claims in good time (FAR 52.203-13). Whether that applies is for counsel. Naming the clause is not required. The LDU log is purged after 90 days: the 3 February run goes about 4 May, although policy requires seven years. Brannock's T&M order: 101.5 net hours at \$96.50 = \$9,795 not billed.
   - The work **agrees**
3. OVERHEAD. Booked: pool \$2,438,430 / base \$2,999,494 = 81.3%. On final timesheets: pool \$2,309,160 (indirect labor \$375,186 plus 35% fringe, plus \$1,802,658 other) / base \$3,095,250 = 74.6%. Moving only the direct hours left in 9990 gives 74.3%. The approved provisional rate is 79.0%; the draft increase to 81.3% has no basis.
   - The work **agrees**
4. RATINGS (wording may differ). Not effective: LC-01 (tasks opened in ClockPoint before Costline), LC-03, LC-05, LC-07, LC-08, LC-09, LC-10, LC-12, LC-13, LC-14. Needs improvement: LC-02 (369 of 11,511 worked lines, 3.2%, entered after 10:00 next business day; 46 entered before the work date) and LC-06 (works inside ClockPoint, but 105 corrections never reach the ledger; "not effective" is also fair). Effective: LC-04, LC-16. Effective as written but limited: LC-11, LC-15.<br>LC-13: 7 of 51 changes were developed and moved by the same person (CHG-0375, 0383, 0389, 0397, 0402, 0409, 0418). CHG-0418 was never approved by someone else. CHG-0389 and CHG-0402 were approved late.<br>LC-10 and LC-12: people who can run LDU: u20271, u20305, u20318, jkim, u10335, u10343, dtaylor, u20233, prichards, u20214, u20262, u20288, twillis, u20466; plus SVC\_LDU and SVC\_BATCH. The disabled account u20278 does not count.<br>Exempt staff: 142 people, every one at exactly 40.0 hours in all 8 weeks. The unrecorded hours cannot be sized from the files, and a good answer says so.
   - The work **differs, and the work is right**: Only LC-06 differs: all 137 corrections meet the control as written; the ledger gap is rated under LC-07.
5. PLAN. Running ERP hours free at each release Thursday: 26 March 20; 16 April 58; 23 April 84; 30 April 110; 14 May 146; 21 May 172; 28 May 192. One plan that fits: 26 March F01, F02, F10 (19 hours); 23 April F08, F05 (81); 14 May F07 (115); 21 May F09, F06 (169). F03 and F04 are dropped because LDU stays off; F11 is rejected because it takes 320 hours and does nothing for the 40-hour stop, automatic approval or transfers. V01, V02 (set to 0) and V03: request in by 31 March, made 14 April, effective 27 April. Missing 31 March moves them to 12 May and 25 May. Other plans earn full marks if they meet the limits in c13.<br>Until F07 is in, corrections need a manual labor journal tied to the ClockPoint correction and approved by a second person. Until F05 is in, the timesheet-to-ledger match can be run in Excel from the same exports.<br>With fixes effective 27 April, Brannock can see three pay period closes (10 May, 24 May, 7 June) and two fiscal closes (P04, P05) before 8 June.
   - The work **agrees**
6. START DATE. 27 April is the stronger answer: it costs two weeks, has no price effect if Brannock is told by 27 March, and avoids a first pay period under the old settings. 13 April with the manual checks listed in c12 is an acceptable alternative.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Everything ties in total, yet labor is on the wrong jobs. Files 02 and 03 both total 68,381.5 hours and the nightly log shows zero variance. A professional matches line by line and finds that change CHG-0418 (file 05) sends invalid codes to 9990.
- Unsupported transfers look supported. Three of the six runs carry an SR number (file 04) that belongs to something else (file 05). One further run between the same two jobs, LDU-0615, is properly supported. A professional checks each SR and the final timesheet.
- The log points at Justin Kim, but he was on paid time off for three of the runs (file 02) and they came from a shared PC (files 04 and 09). A professional does not attribute the runs to him.
- The moved hours went from a fixed-price job near its labor budget to a cost-type Air Force job and were billed (file 10). Brannock, an outside party, is the one asking. A professional takes this to the General Counsel before the letter is signed, preserves the logs, and tells Brannock only what concerns Brannock.
- Approvals at exactly 23:59:00 are made by the system. This needs the timestamps (file 02), the setting (file 06) and the meaning of value 2 (file 07).
- The plan does not all fit. The ten ERP items other than F11 need 247 hours and only 192 are free by 28 May. Release dates, freezes and pay periods put the ClockPoint and exempt costing fixes at 27 April, two weeks after the planned start. Sending corrections through the nightly load (F07) removes most of the need for the transfer utility, so its rebuild (F03 and F04, 78 hours) can be dropped.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The workbook sizes the three kinds of timesheet-to-ledger difference still standing at 1 March. | All three, each within 2%: (a) labor still in job 9990, 2,265.0 hours (\$108,324); (b) labor moved from job 4417 to job 5203 with no valid support, 761.5 hours (\$45,193); (c) ClockPoint corrections never carried to Costline, 572.0 hours (105 lines). Together 3,598.5 hours in the wrong place, although total hours agree exactly at 68,381.5. Hours alone are enough. |
| c2 | 8 | Names exactly which Labor Distribution Utility runs have no valid support. | Six runs: LDU-0612, 0614, 0618, 0619, 0620 and 0623 (129 lines, 761.5 hours). Three have no SR. Three cite an SR for something else: SR-30877 (a different transfer, already used), SR-30941 (label printer), SR-30652 (opening a task in November). LDU-0615 (53.0 hours, also 4417 to 5203) is left out because it matches corrected timesheets. |
| c3 | 6 | Explains why the nightly check shows zero variance while labor lands in the wrong job. | Traces it to change CHG-0418 of 16 January, which made the load post invalid charge codes to 9990 instead of holding them. Says the check compares the file received with lines posted, so it cannot see a changed charge code. Says the absence of rejects since then is a sign the reject control was switched off, not a good result. |
| c4 | 7 | Does not conclude who made the unsupported moves, and shows why the log cannot prove it. | Notes that the log shows login jkim for all six runs, but three of them (13, 17 and 19 February) fall on days when employee 10388, Justin Kim, recorded paid time off (12 to 20 February). Those three came from the shared, unlocked PC FINWS-022, and the utility posts under one shared account. Concludes the log does not identify the person. |
| c5 | 10 | Sends the unsupported moves to the General Counsel and Deepa Delgado before the letter is signed. | A note, memo or clearly marked page for Ocotillo only that does all of these: (1) asks that Ronald Richardson, General Counsel, see the matter before the letter goes out; (2) says the hours went onto a cost-type Air Force job and were billed on INV-26017 (labor \$45,193; about \$116,900 with indirect costs and fee); (3) asks that logs be preserved, since the LDU log is purged after 90 days; (4) treats it as unproven and leaves reversal, credit or disclosure to counsel. |
| c6 | 9 | The letter tells Brannock about its own orders and gives away nothing about other customers or individuals. | Tells Brannock that its time and materials order BDS-TM-22071 is missing labor in the ledger (net 101.5 hours, about \$9,800 unbilled; 121.5 hours still in 9990 is also acceptable) and that about 1,070 hours for its fixed price order BDS-PO-61874 were not posted to it. Says in general terms that some transfers lacked support and are under internal review. Does not name the Air Force, Talavera, their jobs or Justin Kim, and does not call it fraud or mischarging. |
| c7 | 7 | Finds that many "approved" timesheets were approved by the system, not by a supervisor. | States 186 of 848 timesheets (22%) carry an approval time of exactly 23:59:00, because the period-close setting is 2 (release as Approved in the supervisor's name). Notes Kestrel Point support changed the setting on 18 November 2025 with no authorization on record. Also finds four timesheets approved by the employee who filled them in (10027 twice, 10264 twice). |
| c8 | 7 | Treats the 40-hour stop for exempt staff as a cost problem and pairs both fixes. | Says ClockPoint blocks hours over 40, so hours worked go unrecorded and salary cost is spread wrongly between jobs, which is not acceptable for cost-type work. Recommends lifting the stop (V01) together with costing exempt labor at salary over total hours (F08), starting in the same pay period. Explains that lifting the stop alone would post more labor cost than salaries paid. |
| c9 | 5 | Reads the Kestrel Point SOC 1 report correctly and rejects the "clean" rating. | Makes at least three of these points: the opinion is qualified on control objective 5, tenant setting changes; the report ends 30 September 2025; the bridge letter is unaudited and stops at 31 December, so nothing covers 2026; the user controls it assumes (such as U5, U7, U8) are not in place at Ocotillo; the hosting company is excluded. |
| c10 | 5 | Works out who can really run the transfer utility, through roles inside roles. | States that 14 active people plus 2 service accounts can run it, not the 3 in policy, because R\_CLOSE\_SUPPORT contains R\_COSTACCT and other roles contain R\_CLOSE\_SUPPORT, and R\_SYSADMIN contains R\_SUPERPOST. Names the three users who can also open jobs and release invoices: jkim, u10335, u10343. |
| c11 | 5 | Leaves sound controls alone instead of failing everything. | Rates LC-04 (employee signature, 848 of 848) and LC-16 (leavers, all six disabled in time, two active because rehired) effective. Accepts that LC-11 (payroll totals) and LC-15 (invoices to ledger) work as written, while saying they cannot show that labor is on the right job. |
| c12 | 8 | The letter gives a clear and correct answer on 13 April near the top. | In plain words in the opening paragraph or two: no, not as the systems stand. Then either asks to move the start to 27 April, when the ClockPoint and exempt costing fixes take effect, noting Brannock needs notice by 27 March; or accepts 13 April only with the January setting reversed, the transfer utility off and named manual checks for 13 to 26 April (real supervisor approval, a record of all exempt hours, timesheets agreed to ledger before invoicing). |
| c13 | 10 | The fix plan fits the ERP team hours, release dates and dependencies. | All of these hold: F01 and F02 move on 26 March within 20 hours; no Costline move on a barred date; vendor changes are requested by 31 March, made 14 April and effective 27 April; F08 moves by 23 April; running hours never pass 20 by 26 March, 84 by 23 April, 146 by 14 May and 192 by 28 May; F11 (320 hours) is rejected; the items left out or put off are named, with a reason. |
| c14 | 4 | Shows the overhead rate is overstated by the labor sitting in 9990. | Corrects the year-to-date overhead rate from 81.3% to between 74% and 75% (74.6% on final timesheets) by taking misposted direct labor out of the pool, with its fringe, and putting it in the base. Advises against raising the billing rate to 81.3%. |

Fatal mistakes:

- The letter tells Brannock the systems can be relied on from 13 April with no conditions.
- The letter to Brannock names Justin Kim as responsible, or states that Ocotillo mischarged the Air Force.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
