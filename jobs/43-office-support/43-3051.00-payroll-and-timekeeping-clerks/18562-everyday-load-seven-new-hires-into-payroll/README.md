# Load seven new hires into payroll

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › everyday assignment for O\*NET task 18562

> **O\*NET task:** Process paperwork for new employees and enter employee information into the payroll system.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The people in this assignment and their Social Security numbers are invented.

| What was asked | Turn seven onboarding packets into a complete payroll load workbook covering employee, tax, bank, deduction and state new hire data, plus a list of open items for HR. |
|:---|:---|
| Employer (invented) | Kissena Mobility Services, Inc. (paratransit operator), New York, NY |
| To hand over | Excel payroll load workbook |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **PAYROLL SERVICE QUEUE**  
> **Ticket:** PAY-26-2291  
> **Opened:** Tue 11/17/2026, 9:12 AM  
> **From:** Janet Turner, Payroll Supervisor  
> **Assigned to:** Payroll Clerk, New Hire Desk  
> **Subject:** Class 26-22 new hire load  
> **Due:** Thu 11/19/2026, noon
>
> Morning! Randy in HR Onboarding just dropped off the packets for Class 26-22. Seven people this time. Six started yesterday, and Nathan Contreras starts tomorrow (he's a rehire, so his old record is in with his packet).
>
> Can you get them all into the load file? Use the attached template and fill in every tab: Employee, Tax, DirectDeposit, Deductions, NYS_NewHire and FollowUp, plus the control totals on the Batch tab. First check for everybody is 11/27, and I'm uploading Thursday right after lunch, so it needs to be ready to go as is. Please don't move or rename any columns or the upload chokes.
>
> I flipped through the packets and a couple of things aren't quite right, which is pretty normal for a class this size. Nobody gets held back over paperwork. Load them the way the setup guide says and put whatever's still open on the FollowUp tab. I'll send that tab straight to Randy so he can chase people down.
>
> Save it as `NewHireLoad_26-22.xlsx` and attach it to this ticket. That one workbook is all I need.
>
> Thanks a bunch!  
> Janet
>
> **Attachments**
> - `Class_26-22_onboarding_packets.pdf` (50 pages, bookmarked by person)
> - `Class_26-22_roster.xlsx`
> - `NewHireLoad_TEMPLATE.xlsx`
> - `PR-07_New_Hire_Setup_Guide.docx`
> - `Local_318_agreement_extract.pdf`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Class\_26-22\_onboarding\_packets.pdf](inputs/Class_26-22_onboarding_packets.pdf) · PDF, 419 KB
- [Class\_26-22\_roster.xlsx](inputs/Class_26-22_roster.xlsx) · Excel workbook, 6 KB
- [Local\_318\_agreement\_extract.pdf](inputs/Local_318_agreement_extract.pdf) · PDF, 6 KB
- [NewHireLoad\_TEMPLATE.xlsx](inputs/NewHireLoad_TEMPLATE.xlsx) · Excel workbook, 28 KB
- [PR-07\_New\_Hire\_Setup\_Guide.docx](inputs/PR-07_New_Hire_Setup_Guide.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NewHireLoad\_26-22.xlsx](output/NewHireLoad_26-22.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Hi Janet,
>
> The load file for Class 26-22 is done. All seven people are in, nobody was held back, and the columns are as they were in the template. The Batch tab totals match the tabs.
>
> **Before you upload:** fill in "Prepared by" on the Batch tab. I left it blank because the ticket doesn't give a name. I used the ticket date, 11/17/2026, as "Date prepared", so change that if you want a different date.
>
> **Open items:** there are four on the FollowUp tab, all due Friday 11/20, ahead of Monday's payroll run.
>
> | Employee | What's wrong | Loaded for now |
> |---|---|---|
> | Nathan Contreras | His Hire Notice and wage notice show \$31.85, the old rate. The rate since 11/1/2026 is \$32.81. | \$32.81. HR needs to reissue both notices. |
> | Ebony Stephens | Her W-4 isn't signed or dated. | Federal default: Single, nothing claimed. Her New York form is fine and loaded as filed. |
> | Austin Schmidt | No voided check with his direct deposit form. | Paper check, no bank account loaded. |
> | Pedro Boudreaux | The roster has his SSN ending 6591, but his packet says 6519. | 6519. HR needs to fix its records. |
>
> **First checks:** everyone gets a paper check on 11/27. For everyone except Austin, direct deposit starts 12/04 for weekly people and 12/11 for biweekly.
>
> **A few entries that may look odd but are right:**
> - **Ama Fields** has the Yonkers nonresident tax because she works at Yonkers Depot. She also has New York City resident tax because she lives in the Bronx.
> - **Nathan** starts union dues with his 11/27 check and owes no initiation fee. He is back within 24 months and listed a withdrawal card number. The other three Local 318 people start dues on 12/18.
> - **Pedro** is due to move to Step 1 on Monday 12/07, when his three weeks of training are done.
> - **Anna Okafor** is exempt from federal income tax only. Social Security, Medicare and New York tax still come out. If she stays past 1/15, her exemption needs a new W-4 by mid-February, and her Paid Family Leave waiver should be rechecked.
>
> If you change any rows before uploading, update the Batch totals too. I typed them in as numbers, so they won't recalculate.
>
> The file is `/work/output/NewHireLoad_26-22.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven people are loaded correctly from their paperwork, the control totals match, and the four open problems are clearly listed for HR. The blank "Prepared by" box does not affect the upload or anyone's pay.
- **Nothing** (counts). All seven people's pay, tax, bank and deduction entries match their paperwork and the rules, the totals agree, and the four open problems are clearly listed. The blank "Prepared by" box does not affect the upload or anyone's pay.
- **Nothing**. All seven people are loaded correctly from their paperwork, the control totals match, and the four open problems are clearly listed for HR. The blank "Prepared by" box does not affect the upload or anyone's pay.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" box on the Batch tab is empty and nothing points out the gap. It should name the clerk or the New Hire Desk. The upload checks only the control totals, which match, so this does not stop the load. *(missing)*

The verdict: The load file is accurate and ready to upload: pay, taxes, bank details, deductions, state reporting and totals all match the packets and rules, and the four open problems are clearly explained for HR. The only slip is a blank \"Prepared by\" box.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every pay rate, tax code, bank line and deduction start date follows the packets, setup guide and union agreement, including the easily missed ones. | Every pay, tax, bank and deduction entry I checked matches the packets and rules, including the tricky start dates and the outdated rehire rate. | Every pay rate, tax code, bank line and deduction date I checked matches the packets, setup guide and union agreement, including the tricky cases. |
| What holds it back | The "Prepared by" box on the Batch tab was left blank and nobody was told. | The "Prepared by" box on the Batch tab was left blank, and nothing tells the supervisor it needs filling in. | The "Prepared by" box on the Batch tab is blank and nobody is told, so the supervisor must fill it in. |
| Why this grade | All seven people are loaded correctly, control totals match, and the four open problems are explained so HR can act. Most clerks would slip on at least one date, tax code or rate; here only a name box is blank. | All seven people are loaded correctly and all four paperwork problems are caught, with clear instructions for HR. Most clerks would slip on at least one date, tax code or rate here. The only gap is a blank name box. | The file can be uploaded as it stands. It catches all four paperwork problems, loads each the way the guide says, and tells HR exactly what to collect. Most clerks would miss at least one date or code. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven people are loaded correctly from their paperwork and the setup guide, the totals match, the columns are unchanged, and the four open problems are clearly listed for HR. Only the preparer's name is blank, and the message says so.
- **Nothing** (counts). All seven people's pay, tax, bank, deduction and state report entries match their paperwork and the company's rules. Totals agree and the four open problems are clearly listed. Only the preparer's name is blank, and the message says so.
- **Nothing**. All seven people are loaded correctly from their paperwork, the pay rates, taxes, bank details and dates check out, totals match, and the four open problems are clearly listed for HR. Only a preparer's name is blank.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All seven people are loaded correctly, with pay, taxes, bank details, deductions and dates matching their paperwork and the company's rules. The four open paperwork problems are clearly listed for HR. No mistakes were found; only the preparer's name is left to fill in.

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
| What it does best | Every rate, tax code, bank line and deduction start date matches the packets, guide and union agreement, including all the easily missed traps. | Every pay rate, tax code, bank account and deduction date I checked matches the packets, setup guide and union agreement. | Every rate, tax code, bank number and deduction start date I checked follows the guide and union agreement, and all four paperwork problems are caught. |
| What holds it back | "Prepared by" on the Batch tab is blank, so the supervisor must fill one cell before a file meant to be ready to go. | "Prepared by" on the Batch tab is blank, so Janet must fill one field before a file meant to be ready as is. | "Prepared by" on the Batch tab is blank, so Janet must fill it in before a file she wanted ready as is. |
| Why this grade | Hundreds of entries checked against the paperwork with no error found. All four problems were caught, loaded by the rules and written so HR can act. Most clerks would slip on at least one date or code. | Seven people's records are loaded correctly, including the easily missed pay rate, unsigned tax form, missing check and mismatched Social Security number. HR can act on the follow-up list directly. Most clerks would slip somewhere. | Seven people are loaded correctly across hundreds of fields with several easy traps. The follow-up list tells HR exactly what to fix. Most experienced clerks would slip on at least one date, rate or tax code. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Identity fields (names, SSNs, birth dates, addresses, phones, emails) checked against all seven information sheets: all match, including Boudreaux 6519 over the roster's 6591.
- Job, location, cost center, FLSA, WC class, hours, pay group and shift codes checked against Hire Notices, Codes tab and Article 14.6: all correct.
- Pay rates checked against the 11/1/2026 wage schedule: Contreras correctly 32.81 rather than 31.85; Schmidt differential 1.10; Webb 84,500/26 = 3,250.00.
- Next step dates worked out: 12/07/2026, 11/16/2027, 11/18/2027 and 05/16/2027, all as loaded.
- W-4 and IT-2104 checkboxes, amounts and signatures read from the page images: Tax tab matches for all seven. Stephens' unsigned W-4 is at the federal default and her valid IT-2104 is used.
- NYC and Yonkers codes: Fields NYC resident plus Yonkers N, Contreras R, others 0. Okafor federal exempt only, FICA Y, and her PFL waiver qualifies.
- Direct deposit routing and account numbers checked against voided checks and bank letters: all match, leading zeros kept, routing checksums pass, live dates 12/04 weekly and 12/11 biweekly are right. Schmidt is correctly left out with PayMethod C.
- Deductions recalculated: dues, initiation and COPE start 12/18 (day 30 is 12/15); Contreras dues start 11/27 with no initiation fee; transit 130 and 33; 401(k) starts 02/05/2027. All correct.
- NYS new hire tab: health dates 02/01/2027 and 03/01/2027, N for the temp, due dates 12/06 and 12/08. All correct.
- Batch control totals recounted and summed (7/4/1/1/1, 7, 8, 12, 7, 152.04, 3,250.00, 4): all match the tabs.
- Workbook compared with the template: same tabs, headers, number formats and drop-down lists; IDs, SSNs, zips and accounts stored as text.
- FollowUp tab: all four open items in the packets are there, with correct loaded values, corrected overtime rate 49.215, and need-by date of Friday 11/20.
- Message claims checked against the workbook and sources: all hold. Prepared by is blank, and the message says so openly because no name was given.

Inspector 2:

- Read all 50 packet pages, using page images to confirm tick boxes and signatures, plus the roster, PR-07 guide, Local 318 extract and template, then compared each loaded row with them: no differences found.
- Employee tab: names, SSNs, birth dates, addresses, phones, emails, job, location and cost center codes, shift codes and wage notice dates match the packets and the Codes tab.
- Pay: union rates of 21.10, 27.55, 32.81 and 19.83 plus 1.10 differential match the 11/1/2026 schedule. 84,500 / 26 = 3,250.
- Next step dates of 12/07/2026, 11/16/2027, 11/18/2027 and 05/16/2027 follow Article 14 and Appendix A.
- Tax tab: W-4 and IT-2104 tick boxes and amounts match for all seven. Ebony's unsigned W-4 is on the federal default, Anna is exempt from federal tax only, and her PFL waiver qualifies.
- Yonkers codes: R for Nathan (lives there), N for Ama (works at Yonkers Depot, lives in the Bronx), 0 for the rest. Correct.
- Direct deposit: routing and account numbers match the voided checks and bank letters, all routing numbers pass the ABA check digit test, and the NET line is last. Live dates are 12/04 weekly and 12/11 biweekly. Austin is left out for lack of proof.
- Deductions: the 30th day is 12/15, so dues, initiation and COPE start 12/18. Nathan's dues start 11/27 with no initiation fee. Transit is 130 x 2 and 33 x 4. 401(k) starts 02/05/2027. All correct.
- State new hire tab: due dates of 12/06 and 12/08 and insurance dates of 02/01/2027 and 03/01/2027 recomputed and correct. Anna is N with no date.
- Batch totals recomputed: 7 employees (4/1/1/1), 7 tax, 8 deposit, 12 deduction, 7 state and 4 follow-up rows, hourly sum 152.04, salaried sum 3,250. All match.
- FollowUp: the four real discrepancies are all listed with what was loaded, what clears them and who brings it. The 11/20 due date fits the guide. I found no other open item in the packets.
- Template check: sheet order, headers, dropdowns, number formats, FieldGuide and Codes are unchanged. IDs, SSNs, zips and account numbers are stored as text with leading zeros kept.
- Message: its statements agree with the workbook and the source files. It openly says 'Prepared by' was left blank because no name was given.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control totals: 7 Employee rows (WKU 4, WKN 1, BWH 1, BWS 1), 7 Tax, 8 DirectDeposit, 12 Deductions, 7 NYS\_NewHire; hourly BaseRate sum 152.04, salaried BaseRate sum 3,250.00 (84,500 / 26).
   - The work **agrees**
2. Union pay from the 11/1/2026 column: Boudreaux 21.10 Training (next step 12/07/2026), Fields 27.55 Step 3 (11/16/2027), Contreras 32.81 Step 3 (11/18/2027), not the 31.85 on his Hire Notice and LS 54, Schmidt 19.83 Step 1 plus 1.10 overnight differential (05/16/2027). Contreras is a REH under old number 104127, original hire date 02/06/2023.
   - The work **agrees**
3. Stephens' W-4 is unsigned, so federal loads as default: Single, Step 2 N, Steps 3 and 4 all zero (not head of household with 2,200). Her signed IT-2104 is valid: S, 2 State and 2 City allowances, NYC resident.
   - The work **agrees**
4. Local and state tax: Boudreaux, Fields, Stephens and Okafor are NYC residents; Fields also gets Yonkers N (works at Yonkers Depot, lives in the Bronx); Contreras is Yonkers R and not NYC; Schmidt (NJ) and Webb (Mineola) have NY State only. Okafor is exempt from federal income tax only; FICA, NY State and NYC still apply, and her PFL waiver is valid (W).
   - The work **agrees**
5. Direct deposit: Schmidt has no voided check, so no account and PayMethod C. Other accounts prenote and go live on the second pay date: 12/04/2026 for weekly staff, 12/11/2026 for biweekly (Webb, Okafor). Fields is 75.00 fixed to savings then net to checking; Webb is 20% to savings then net to checking.
   - The work **agrees**
6. Union deductions: Boudreaux and Fields dues 14.75 and initiation 20.00 a week to a 200.00 goal; Schmidt 11.25 and 12.00 to a 120.00 goal; all start 12/18/2026, the first pay date after day 30 (12/15). Boudreaux also has COPE 2.00 from 12/18. Contreras pays dues 17.50 from 11/27/2026 and no initiation fee.
   - The work **agrees**
7. Benefit deductions: transit is Webb 130.00 from 12/11/2026 (260 / 2) and Stephens 33.00 from 12/04/2026 (132 / 4). 401(k) is Webb 6% pre-tax and Stephens 4% Roth, both from 02/05/2027, the first pay date on or after eligibility on 02/01/2027.
   - The work **agrees**
8. State new hire report is due 12/06/2026 for the 11/16 starts and 12/08/2026 for Contreras; dependent health dates are 03/01/2027 for Local 318, 02/01/2027 for Webb and Stephens, none for Okafor. FollowUp carries four items: Stephens' unsigned W-4, Schmidt's missing check, Contreras' wrong rate on Hire Notice and LS 54, and Boudreaux's SSN on the roster (6591, should be 6519).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
