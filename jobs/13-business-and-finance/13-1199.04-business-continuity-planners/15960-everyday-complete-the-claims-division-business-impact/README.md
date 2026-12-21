# Complete the claims division business impact analysis

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Business Continuity Planners](../README.md) › everyday assignment for O\*NET task 15960

> **O\*NET task:** Analyze impact on, and risk to, essential business functions or information systems to identify acceptable recovery time periods and resource requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze eleven claims administration processes to set tolerable downtimes, recovery times and resource needs, and report the gaps to a steering committee. |
|:---|:---|
| Employer (invented) | Garnet Range Benefit Administrators, Inc., Missoula, MT |
| To hand over | Excel BIA workbook and four-to-six-page Word report |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 38) |
| Left for a person after the AI | **47 minutes**, so 97.6% of a person's time is saved (three judges: 33 minutes, 47 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **GARNET RANGE BENEFIT ADMINISTRATORS, INC.**  
> **MEMORANDUM**
>
> **TO:** Business Continuity Planner, Enterprise Risk Management  
> **FROM:** Kathleen Foster, Vice President, Enterprise Risk Management  
> **DATE:** July 8, 2026  
> **RE:** 2026 Business Impact Analysis, Claims Administration Division
>
> The returns and interviews for the Claims Administration division are complete. Please carry out the business impact analysis for its eleven processes in accordance with ERM-STD-014 and prepare it for approval by the Continuity Steering Committee, which meets on Thursday, July 23.
>
> The analysis should establish the maximum tolerable downtime and recovery time objective for each process, the recovery times and recovery points required of the systems and vendors that support them, and the people, places and equipment needed as recovery proceeds. The Committee will also wish to know where our present capability falls short of those requirements and what you recommend in each case.
>
> Please provide the following by Friday, July 17:
>
> 1. The BIA workbook (.xlsx), with working formulas, so that the process owners and Internal Audit can follow each figure to its source.
> 2. The BIA report to the Committee (.docx), four to six pages. The members will be asked to approve the recovery times on the strength of this document.
>
> The following files are enclosed:
>
> - ERM-STD-014, Business Impact Analysis Standard, rev. 4
> - Returns from the process owners, May 2026
> - Interview notes, June 2026 (Ryan Berry)
> - Client commitments register and loss factors (Claims Finance)
> - IT recovery capability, second quarter 2026 (Caleb Thomas)
> - Disruption log, 2021 to 2026
>
> Several owners have requested recovery times that differ from those the standard will produce. Where that is so, the report should state the reason plainly, as the owners will be present at the meeting.
>
> Kathleen Foster  
> kfoster@garnetrangeba.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BIA\_Interview\_Notes\_June\_2026.docx](inputs/BIA_Interview_Notes_June_2026.docx) · Word document, 40 KB
- [BIA\_Returns\_Claims\_Admin\_2026.xlsx](inputs/BIA_Returns_Claims_Admin_2026.xlsx) · Excel workbook, 22 KB
- [Client\_Commitments\_and\_Loss\_Factors.xlsx](inputs/Client_Commitments_and_Loss_Factors.xlsx) · Excel workbook, 11 KB
- [Disruption\_Log\_2021-2026.csv](inputs/Disruption_Log_2021-2026.csv) · CSV table, 2 KB
- [ERM-STD-014\_BIA\_Standard\_rev4.pdf](inputs/ERM-STD-014_BIA_Standard_rev4.pdf) · PDF, 36 KB
- [IT\_Recovery\_Capability\_2026Q2.xlsx](inputs/IT_Recovery_Capability_2026Q2.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BIA\_Report\_Claims\_Admin\_2026.docx](output/BIA_Report_Claims_Admin_2026.docx) · Word document, 150 KB
- [BIA\_Workbook\_Claims\_Admin\_2026.xlsx](output/BIA_Workbook_Claims_Admin_2026.xlsx) · Excel workbook, 138 KB

BIA\_Report\_Claims\_Admin\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BIA_Report_Claims_Admin_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BIA_Report_Claims_Admin_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The BIA workbook and the five-page report to the Committee are ready. I recalculated the recovery times, losses and system requirements separately, and they agree with the workbook.
>
> **Recovery times, in hours unless noted**
>
> | Process | 2024 | Owner asked | Proposed |
> |---|---|---|---|
> | Precertification | 24 | 4 | **8** |
> | Contact center | 4 | 4 | **24** |
> | Eligibility | 48 | 24 | **24** |
> | Appeals | 72 | 72 | **24** |
> | Claims adjudication | 72 | 24 | **48** |
> | Claim funding | 48 | 24 | **48** |
> | Electronic intake | 24 | 24 | **72** |
> | Mailroom | 72 | 72 | **72** |
> | Stop-loss filing | 10 days | 10 days | **72** |
> | ID cards | 5 days | 72 | **10 days** |
> | Overpayment recovery | 10 days | 10 days | **30 days** |
>
> **Before the meeting**
> - **Present capability:** if headquarters were lost at peak, six of the eleven processes would overrun their maximum tolerable downtime.
>   - Precertification, appeals and stop-loss filing would overrun because their systems return too late.
>   - Claims adjudication, the contact center and the mailroom would overrun for want of laptops, headsets or scanners. This second group is my estimate; it assumes output falls in step with the shortage.
> - **Warm database standby (\$64,000 a year):** precertification cannot meet 8 hours without it. Caleb's estimates put precertification's system back at about 6 hours. That becomes 8 to 11 if his figure leaves out time to declare a disaster or restore sign-on. Please ask him which it is before July 23.
> - **Contact center:** at 24 hours, a breach notice from the Northern Rockies Carpenters trust already applies. The report says so and advises opening the phones on the first day. Alexis may raise it.
> - **Other prices:** the standby is the only item with a price on file. The report asks owners to bring the rest by August 31.
>
> **Please confirm**
> - The action owners and dates are my proposals; no one named has agreed to them.
> - Ravi has not been asked about running the mailroom in two shifts at Billings.
> - I used the score changes agreed at interview for eligibility and the mailroom, because the returns were not reissued.
> - I read "vendor commitment" for RecoverIQ and Microsoft 365 as a contract promise. The clauses should be checked.
>
> Files are in output/:
> - BIA_Workbook_Claims_Admin_2026.xlsx
> - BIA_Report_Claims_Admin_2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 5 | 2 |
| Without it | 40 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recovery times follow the company standard, the workbook traces them to source, and every real gap has a sensible fix, owner and date. The confirmed faults are missing caveats and small slips that would not change the Committee's decisions.
- **40 minutes** (counts). The recovery times, losses and recommendations are sound and traceable. But members approve on this report alone, and it makes three weak spots look safer than they are: the nurses' stopgap, paper checks and appeal files. A few sentences fix that.
  - Say that the paper form nurses would use until November lasts only about half a shift, that its owner rejects longer use, and what else will cover the gap. (15 minutes)
  - State in the summary and gaps section that paper checks, 22% of payments, would today catch up around hour 180, well past the five-day limit. (15 minutes)
  - Tell the Committee that nobody has yet estimated how fast copied appeal files could be restored, so the 24-hour appeals restart is unconfirmed; ask IT for a figure. (10 minutes)
- **45 minutes**. The recovery times put up for approval are correctly worked out and clearly explained. A few sentences make today's position look safer than it is, and the Committee should see those corrected before it votes.
  - Say in the report's opening, chart note and gaps section that paper checks, 22% of payments, would miss the five-day limit today, clearing around hour 180. (20 minutes)
  - Warn that the nurses' stopgap paper form works for only about half a shift, that its owner rejects long use, and agree with him what happens after that. (20 minutes)
  - State that nobody has yet estimated how fast copied appeal files could be reopened, so the 24-hour appeals recovery depends on the November test. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report says the late return of ClaimPoint, the core claims system, does not push the contact center or eligibility past their limits. It never says the same delay alone pushes precertification and appeals past theirs, so the gap looks harmless. *(missing)*
2. The report shows claim payments as safely inside their five-day limit, but that covers electronic payments only. Checks, 22% of payments, would not catch up until about hour 180 against a limit of 120. Only a chart caption hints at this. *(missing)*
3. Until the new database standby is proven, the report tells nurses to rely on a paper form. It leaves out that the form works for only about half a shift and that the process owner would not use it through a long outage again. *(missing)*
4. The report recommends copying open case files to the Billings office so appeals can restart in 24 hours. It does not tell the Committee that nobody has estimated how long that recovery would take, though the workbook says so. *(missing)*
5. The paragraph on what approval accepts lists client credits for three processes but omits ID cards. Approving a 10-day recovery there also accepts \$19,500 in credits, plus \$22,000 in postage, both due on day 10. *(missing)*

Slips that would do no harm:

1. The report marks only the recovery times of the stop-loss and check-printing systems as not proven. Their 24-hour data-loss figures are also estimates, and the company standard requires them to be reported as not proven too. *(missing)*
2. The workbook and chart show the contact center clearing its backlog at about hour 116 today. That ignores the extra headsets arriving at hour 72; counting them gives about hour 91. It still misses the 72-hour limit. *(fact or figure)*
3. The report states as fact that two bank approval tokens are held in the headquarters vault. The source files say only that two of the four are kept at home; the vault holds the token register. *(fact or figure)*

The verdict: The recovery times, losses, gaps and resource figures are correct and traceable, and the report explains plainly why owners' requests were changed. Its weakness is that it leaves out several warnings the Committee needs, notably on late checks, the core claims system and untested fixes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All eleven recovery times follow the company standard correctly, with live formulas tracing each to its source and a plain reason for every owner's refused request. | Recovery times follow the company standard exactly, trace through live formulas to source, and come with plain reasons for each owner whose request was changed. | All eleven recovery times follow the company standard, trace through live formulas to source, and come with plain reasons wherever owners asked for something different. |
| What holds it back | The report understates several present-day risks, including late checks, the weak paper fallback for nurses and the untimed recovery of appeal case files. | The report leaves out some bad news the Committee should hear, such as late check payments and the weak paper fallback for nurses. | The report softens or omits several warnings its own workbook holds, notably late checks, the ClaimPoint delay's effect on precertification and appeals, and the paper form's short life. |
| Why this grade | The recovery times the Committee must approve are right, traceable and well explained, and the fixes are practical. The omissions soften some warnings but change no decision, and most professionals would leave larger gaps. | The recovery times put to the vote are sound, traceable and clearly explained, and nearly every gap has an owner, date and fix. Several caveats are missing from the report, but none changes a recovery time or recommendation. | The recovery times the Committee must approve are sound, traceable and well explained, with a specific action for each gap. Some caveats are missing from the report, but none changes a recovery time or the main funding decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The recovery times are soundly worked out and can go forward. But the Committee could approve money believing it alone fixes precertification, and the report's stopgap for urgent patient requests leaves out a known warning from the owner.
  - State beside the \$64,000 request that the 6-hour recovery also needs an unpriced copy of the precertification system; the standby alone gives about 12 hours, which is too late. (12 minutes)
  - Rewrite the stopgap advice for nurses: the paper form lasts about half a shift, the owner would not repeat long use, and the shared log needs sign-on first. (15 minutes)
  - Tell the Committee that the 24-hour appeals restart depends on a partial copy of case images whose recovery time nobody has estimated, so it remains unproven until tested. (6 minutes)
- **47 minutes** (counts). The recovery times and analysis are sound and well supported. But the Committee would approve money and times without being told plainly what else precertification needs, how weak the stopgap is, or that appeals recovery is unproven.
  - State in the \$64,000 request that the 6-hour precertification recovery also needs an unpriced AuthTrack copy, and that the standby alone gives about 12 hours and misses the limit. (15 minutes)
  - Warn that the nurses' paper form works for only about half a shift, correct the shared log's return to 5 hours, and describe a workable stopgap or the remaining risk. (15 minutes)
  - Tell the Committee that appeals cannot restart in 24 hours without case images, and that nobody has yet estimated how quickly the proposed partial copy would return. (10 minutes)
  - Add the two ID card client credits, totaling \$19,500 at day 10, to the list of contract penalties the Committee accepts by approving the times. (7 minutes)
- **65 minutes**. The recovery times and analysis are sound and well presented. But the Committee would approve money, penalties and a patient-safety stopgap without being told key conditions, so a few passages need correcting first.
  - Rewrite the \$64,000 request to say the 6-hour precertification recovery also needs an unpriced AuthTrack copy, and that the standby alone gives about 12 hours and misses the limit. (20 minutes)
  - Add the owner's warning that the paper form works for only half a shift, propose a safer stopgap for nurses, and correct the shared log's return to 5 hours. (20 minutes)
  - Tell the Committee that restarting appeals in 24 hours depends on a partial copy of case images whose recovery time nobody has estimated, and ask IT for a figure. (10 minutes)
  - Add ID cards to the contract penalties the Committee accepts: two client credits totaling \$19,500 fall due by the proposed 10 days. (7 minutes)
  - Correct the note on the late claims system to say that this delay alone would push appeals to about 74 hours, past their 72-hour limit. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report seeks \$64,000 for a standby database and quotes a 6-hour recovery for precertification. That also needs an unpriced copy of the AuthTrack system. The standby alone gives about 12 hours, and the backlog would still overrun the 24-hour limit. *(reasoning or advice)*
2. Until the standby is proven, nurses are told to use a paper form. The report omits the owner's warning that it works for only about half a shift, while the system is out for 26 hours. The shared log also depends on sign-on, back at 5 hours, not 4. *(missing)*
3. Appeals cannot restart in 24 hours without case images from DocuVault. The report recommends a partial copy but does not tell the Committee that nobody has estimated how fast it would come back. Only the workbook says so. *(missing)*
4. The report says the late return of the claims system, ClaimPoint, does not push the contact center or eligibility past their limits. It omits that this delay alone would push appeals past theirs: about 74 hours against 72. *(missing)*
5. The list of contract penalties the Committee accepts by approving these times leaves out ID cards. At the proposed 10 days, two client credits totaling \$19,500 already fall due. *(missing)*

Slips that would do no harm:

1. The laptop shortage is said to make the claims backlog grow by 1,250 a day. About 78% of claims need no examiner, so growth is nearer 275 a day. The backlog still grows and the advice to buy laptops stands. *(fact or figure)*
2. The workbook and chart show the contact center clearing its backlog today at about 116 hours. That ignores the extra headsets arriving at 72 hours; with them it is about 91. It still misses the 72-hour limit. *(fact or figure)*

The verdict: The recovery times, losses, system gaps and resource totals are correct and traceable, and owners' requests are answered plainly. But the report does not make clear that the \$64,000 standby alone will not restore precertification in time, and it leaves out several other limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It sets all eleven recovery times correctly under the company standard, with traceable formulas and plain, owner-by-owner reasons for each difference. | It applies the company's standard correctly to all eleven processes, with live traceable formulas and plain reasons for every owner whose request was changed. | All eleven recovery times follow the company standard correctly, trace through live formulas, and come with plain reasons the process owners can hear. |
| What holds it back | The \$64,000 standby request does not say plainly that precertification also needs an unpriced AuthTrack copy, and the interim paper workaround is oversold. | The report undersells risks around precertification and appeals: the standby also needs an unpriced AuthTrack copy, and the paper-form stopgap lasts only half a shift. | The \$64,000 request does not say up front that precertification also needs an unpriced AuthTrack copy, and the interim paper-form advice omits its half-shift limit. |
| Why this grade | The recovery times the Committee must approve are sound, traceable and clearly explained in five pages. Some warnings about fixes and penalties are missing or buried, but a short correction before the meeting would cure them. | The recovery times the Committee must approve are sound, traceable and clearly explained, and most gaps get a specific fix. Several caveats are missing from the report, but a short edit would add them. | The recovery times the Committee must approve are right, well explained and traceable. Some warnings about fixes and penalties are missing or buried, but a short correction would cure them. Most professionals would leave more to repair. |

<details>
<summary>1 report that did not hold when checked</summary>

- Claim funding is shown as recovering inside its 5-day MTD today, and is left out of the processes that would overrun. That holds only because CheckWorks is forced to zero in the formula. Checks are 22% of payments, and their backlog would run well past the MTD. The report notes 'electronic payments only' and a 96 h against 72 h gap, but never says that checks would breach the MTD.
  - Dropped: Report states electronic payments only and flags checks at 96 h against 72 h. The 180 h assumes no spare crew capacity moves to checks; overrun not shown.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt losses, scores, MTD, stand-alone RTO and linked RTO for all 11 processes from inputs/: all match the workbook and Table 1
- Recomputed system and vendor required times and RPOs, including dependencies: all match sheets 7 and 8
- Recomputed resource running totals and equipment shortfalls: match sheets 10 and 11 and Table 4
- Compared the workbook's copied return, register, loss-factor and IT sheets with the originals: no value changed apart from an added source note in A3
- Recalculated the workbook in LibreOffice: no differences from stored values, no formula errors
- Checked report Table 2, fee totals (\$6.2m, \$9.7m), 2024 and owner comparisons, and log likelihood ratings: correct
- Checked the 'What approval accepts' credits against the register at each final RTO: ID cards left out
- Tested the effect of ClaimPoint at 28 h on each 24 h user: appeals clears at 74.4 h and precertification at 63.7 h, both past MTD
- Checked interim and post-fix claims against the interview notes and IT file: problems with the paper-form workaround, DocuVault and the examiner output estimate
- Viewed report pages 3 and 4, including Figure 1, and the workbook page images: readable and consistent with the figures

Inspector 2:

- Rebuilt scores, losses, MTDs, WRTs, own RTOs and linked RTOs from the returns, register, loss factors and interview changes: all eleven MTDs and RTOs agree
- Recalculated the workbook in LibreOffice: every value unchanged, no formula errors
- Compared every source sheet taken from the returns, client and IT workbooks with the original, cell by cell: no differences
- Checked Table 2 totals, client fees at risk (\$6.2M and \$9.7M) and the 'other six' row: correct
- Checked system, vendor, staff, laptop, headset and equipment needs against the returns and IT stock: totals correct
- Checked the likelihood ratings against the disruption log dates: correct
- Checked contract credits falling at or before each proposed RTO: one process is left out of the report
- Tested present capability for claim funding with checks included: the check backlog overruns the MTD and the report does not say so
- Tested the warm standby without the AuthTrack copy: precertification still overruns its MTD
- Viewed all five report pages: readable, five pages long, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MTD by process (first scale point with any score of 4 or two or more scores of 3, after register, calculated financial and agreed interview scores): CM-01 24 h; MS-01 72 h; EL-01 5 d; EL-02 30 d; DI-01 10 d; DI-02 10 d; CL-01 10 d; CL-02 72 h; CF-01 5 d; CF-02 10 d; CF-03 over 30 d.
   - The work **agrees**
2. Final RTO by process (longest standard value with RTO + WRT within MTD, then process links): CM-01 8 h; MS-01 24 h; EL-01 24 h; EL-02 10 d; DI-01 72 h; DI-02 72 h; CL-01 48 h; CL-02 24 h; CF-01 48 h; CF-02 72 h; CF-03 30 d. Two are brought forward by links: EL-01 from its own 48 h to 24 h by CM-01, and DI-01 from its own 5 d to 72 h by CL-01.
   - The work **agrees**
3. Changes from 2024: shorter for CM-01 (24 to 8 h), EL-01 (48 to 24 h), CL-01 (72 to 48 h), CL-02 (72 to 24 h), CF-02 (10 d to 72 h); longer for MS-01 (4 to 24 h), DI-01 (24 to 72 h), EL-02 (5 to 10 d), CF-03 (10 to 30 d); unchanged for DI-02 (72 h) and CF-01 (48 h). Owners asked for a shorter time than the result on CM-01 (4 h), MS-01 (4 h), EL-02 (72 h), DI-01 (24 h), CL-01 (24 h), CF-01 (24 h), CF-03 (10 d), and a longer one on CL-02 (72 h) and CF-02 (10 d).
   - The work **agrees**
4. Total financial loss with all processes down, credits plus loss factors, peaks together: 4 h \$18,000; 8 h \$67,000; 24 h \$134,833; 48 h \$247,333; 72 h \$421,833; 5 d \$1,020,233; 10 d \$2,543,233; 30 d \$6,271,233. CF-02 is the largest single item at 10 d (\$1,180,000); CL-01 is \$414,100 at 10 d.
   - The work **agrees**
5. System recovery time gaps (required / IT figure): SQL cluster 8 / 18 h; AuthTrack 8 / 26 h; ClaimPoint 24 / 28 h; DocuVault 24 / 52 h; AppealsLog 24 / 70 h; CheckWorks 72 / 96 h (untested estimate); StopLoss Manager 72 / 168 h (untested estimate). AuthTrack's 26 h is already past the 24 h MTD of CM-01. With catch-up time added, CL-02 (70 h against a 72 h MTD) and CF-02 (168 h against 10 d) would also pass their MTDs.
   - The work **agrees**
6. Recovery point gaps (required / IT figure): AuthTrack 1 / 24 h; FundTrak 1 / 4 h; AppealsLog 4 / 24 h; DocuVault 8 / 24 h. ClaimPoint needs 2 h and has 0.25 h, so it meets the need.
   - The work **agrees**
7. Vendor gaps: Cascade Physician Review needed in 24 h, contract 48 h; Helena Card & Mail needed in 10 d, contract 15 d. Northgate Independent Review and the Columbia Stop Loss portal have no stated time, so they are not proven.
   - The work **agrees**
8. Cumulative recovery resources: crew 44 at 8 h, 200 at 24 h, 356 at 48 h, 396 at 72 h, 404 at 10 d, 412 at 30 d (normal staff 543). On-site places 2 at 24 h, 8 at 48 h, 34 at 72 h, 37 at 10 d against 26 at Billings, so 8 short at 72 h and 11 at 10 d. Extra laptops 6, 56, 102, 105 at 8, 24, 48, 72 h against 60 in stock, so 42 short at 48 h and 45 at 72 h, with a 10-day order time. Headsets 46 at 24 h against 30. Scanners 4 against 1; no MICR check printer, folder-inserter or bank tokens at Billings.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [15960-everyday](../../../../grader-tests/15960-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
