# Document 2025 dialysis access procedure outcomes

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › demanding assignment for O\*NET task 17248

> **O\*NET task:** Document the performance, interpretation, or outcomes of all procedures performed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a year of procedure logs, notes and dialysis records into a traceable outcomes register and a signed three-page report for the dialysis provider. |
|:---|:---|
| Employer (invented) | Baggs Square Interventional Radiology, PLLC, Utica, NY |
| To hand over | Excel outcomes register and Word report of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **70 minutes**, so 96.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 62 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Kim, MD, Medical Director, Kuyahoora Valley Kidney Care  
> **To:** Joan Myers, MD, Medical Director, Baggs Square Interventional Radiology, Utica (joan.myers@baggssquareir.com)  
> **Date:** Monday, March 9, 2026  
> **Subject:** 2025 outcomes documentation, Exhibit C
>
> Dr. Myers,
>
> Your 2025 outcomes report on our patients is due under Exhibit C. I want it by Thursday, March 19. You have your own log and signed notes, and Shirley Burton sent you our records last Thursday. Exhibit C names the standards. Please follow them to the letter.
>
> I expect two files.
>
> 1. **The register, in Excel (.xlsx).** One row for each access reported, with its index procedure, group, results, and the date and cause of each patency endpoint. Add a sheet for adverse events and a sheet for the patency calculations. I will pick accesses at random and follow them back to the source record, so cite it.
>
> 2. **The report, in Word (.docx), three pages at most, ready for your signature.** It should contain:
>    - every Exhibit C measure, by group, with one figure showing the patency curves you think matter most
>    - each adverse event, with its grade and your reason for the grade
>    - 2025 against 2024. Dr. Clark reported 52% patency at 180 days last year. Tell me whether results are better, worse or the same.
>    - paclitaxel-coated balloons against plain balloons. We pay \$1,180 extra for each one. Tell me whether our own patients show a benefit, and whether you would have us go on paying.
>    - one sentence, marked as such, that I can read to my board on Friday the 20th. They are not physicians. They will ask about patency and about safety, and I will read it exactly as you write it.
>
> Last year's report was one page and I could not trace a single number in it. I do not want that again. Where you had to make a decision about a case, tell me what you decided. I do not need background on dialysis access or a description of your practice.
>
> Identify patients by access number only.
>
> Luz Kim, MD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [access\_roster.csv](inputs/access_roster.csv) · CSV table, 5 KB
- [cover\_note\_burton.txt](inputs/cover_note_burton.txt) · text, 1 KB
- [dialysis\_unit\_records.csv](inputs/dialysis_unit_records.csv) · CSV table, 68 KB
- [exhibit\_C\_outcomes\_documentation.docx](inputs/exhibit_C_outcomes_documentation.docx) · Word document, 37 KB
- [hospital\_correspondence.pdf](inputs/hospital_correspondence.pdf) · PDF, 10 KB
- [outcomes\_report\_2024.pdf](inputs/outcomes_report_2024.pdf) · PDF, 3 KB
- [procedure\_log\_2025-01\_to\_2026-02.xlsx](inputs/procedure_log_2025-01_to_2026-02.xlsx) · Excel workbook, 21 KB
- [procedure\_notes\_2025-01\_to\_2026-02.pdf](inputs/procedure_notes_2025-01_to_2026-02.pdf) · PDF, 55 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KVKC\_2025\_outcomes\_register.xlsx](output/KVKC_2025_outcomes_register.xlsx) · Excel workbook, 110 KB
- [KVKC\_2025\_outcomes\_report.docx](output/KVKC_2025_outcomes_report.docx) · Word document, 184 KB

KVKC\_2025\_outcomes\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KVKC_2025_outcomes_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KVKC_2025_outcomes_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dr. Kim,
>
> The 2025 outcomes report (three pages) and the register are ready. The report is unsigned; Dr. Myers needs to read it and sign before March 19.
>
> **Answers to your questions**
> - **Results:** We report 68 accesses. At 180 days, 84% were still open without surgery, but only 32% had gone that long without a clot or another procedure. Fistulas did better than grafts, and accesses that were not clotted did better than clotted ones.
> - **Against 2024:** The same, as far as the numbers can show. By Dr. Clark's own method, 2025 comes to 48% against his 52%. His 52% should not be set beside the Exhibit C figures, because his method leaves out failed procedures and accesses lost before 180 days.
> - **Coated balloons:** Your patients show no benefit. In comparable fistulas, patency at 180 days was 59% with coated balloons and 64% with plain. The numbers are too small to rule a benefit out, but the report advises you to stop paying for routine use.
> - **Safety:** There were 11 adverse events in 133 procedures, 8 of them caused or probably caused by the procedure.
>
> **Before you read the sentence to your board**
> - **One death was probably procedure-related.** The patient with access KV-168-A died the morning after Dr. Myers cleared a clotted fistula, probably from a clot to the lungs. This has not been proven. The hospital had no record of the procedure, and it should be told, along with the medical examiner.
> - **Exhibit C now requires more work.** Both deaths within 30 days need a written case review, including one from lung cancer. Dr. Myers cannot review KV-168-A because it was her case.
> - **A corrective plan is also due.** Serious events were 5 of 133 (3.8%), above the 3% limit. Three of the five were unrelated to the procedure. They count because the 2017 classification includes every event within 30 days; leaving them out gives 1.5% and no plan. If you read C-5 differently, tell Dr. Myers.
>
> **Please check**
> - **SIR standards:** The two SIR documents were not in the files, so I applied their definitions from professional knowledge. They are written out on the register's "Read me" sheet. Dr. Myers should compare them with the published text before signing.
> - **Discarded balloon:** One coated balloon (KV-167-A, April 9) was thrown away unused. Check that you were not charged for it.
>
> Section 5 of the report lists the case decisions. The register gives the effect and source of each, including record 51530, which is now under KV-114-A.
>
> Files are in output/:
> - KVKC_2025_outcomes_report.docx
> - KVKC_2025_outcomes_register.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The reported results, complication grades, balloon advice and board sentence hold up and trace to the records. The confirmed faults are wrong side notes and an overstated spreadsheet feature; none changes a reported figure or a decision.
- **Nothing** (the middle answer). The report answers every question, its figures are sound, and the cases cite their source records. The faults are side remarks and a recalculation limit in the register; none changes a reported result, the advice or the board sentence.
- **Nothing**. The report answers every question, and no confirmed fault changes a reported result. The faults are a few wrong side-notes in the register and a recalculation limit, which would not alter the conclusions, the board sentence or any decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **62 minutes**
  - Replace typed event days on the Patency and Coated v plain sheets with formulas reading them from the Register, leave spare rows, then test by moving an endpoint. (50 minutes)
  - Keep September 9, but rewrite the Decisions entry: starting March 27 would count the September balloon treatment, cutting six-month circuit patency from 49% to 45% and treated-spot patency from 60% to 56%. (12 minutes)
- **70 minutes** (counts)
  - Replace typed event days on the Patency and balloon comparison sheets with formulas reading the Register, add spare rows and a missed-failure check, then retest that published figures hold. (60 minutes)
  - Rewrite the KV-116-A effect entry on the Decisions sheet: keep September 9, but state that starting March 27 would cut six-month circuit patency from 49% to 45%. (10 minutes)
- **75 minutes**
  - Replace the typed event days in both patency step tables and the coated-versus-plain test with formulas reading the register, add spare rows, then test by moving an endpoint. (60 minutes)
  - Rewrite the KV-116-A effect note: starting March 27, the September 9 balloon counts as a failure at day 166, lowering six-month circuit patency from 49% to 45%. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The register says patency recalculates when an input changes. The event days in its step tables are typed in, so moving an endpoint to an unlisted day silently drops that failure and overstates patency: 73% instead of 65% in one test. *(does not work)*
2. The Decisions sheet says the choice of start date for KV-116-A makes no difference because no event followed either date. Starting on March 27, the September 9 balloon treatment would count, cutting six-month circuit patency for unclotted fistulas from 49% to 45%. *(fact or figure)*

Slips that would do no harm:

1. The Decisions sheet says using catheter dates instead of abandonment dates changes no group figure. It lowers secondary patency for clotted grafts from 66% to 65% at 180 days and from 57% to 56% at 365 days. *(fact or figure)*
2. KV-160-A's June 4 treatment is correctly called a new narrowing, but the cited log row gives the original site. The register never mentions this conflict or that the signed note was preferred, so someone tracing the case meets an unexplained contradiction. *(missing)*

The verdict: The report's outcome figures are correct and traceable, and it deals openly with the death, the coated balloons and the 2024 comparison. The register has flaws: patency does not reliably recalculate as promised, and two notes on the effect of case decisions are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It reads notes against logs and dialysis records, so it catches mislabelled cases and discloses a probable procedure-related death the hospital never linked. | It finds the probable procedure-related death hidden in scattered records, grades it, and states plainly what the contract now requires. | It ties every outcome to a cited source record and openly identifies a probable procedure-related death that the hospital certificate had missed. |
| What holds it back | The register claims patency updates when inputs change, but typed-in event days can silently drop a failure, and one case-decision effect is misstated. | The register claims it recalculates when inputs change, but typed-in event days can silently drop a failure, and a few stated decision effects are wrong. | Several side notes in the register are untrue, including the claim that patency recalculates fully and that one start date makes no difference. |
| Why this grade | Every requested item is there, reported figures hold up and trace to source records, and hard calls on deaths, coated balloons and last year's comparison are sound. The confirmed errors sit in register side notes, not the reported results. | Every question is answered within three pages, each number traces to a source record, and hard cases are decided openly. The confirmed errors sit in side notes and spreadsheet mechanics; the reported results stand. | The report answers every question within three pages, handles the difficult cases soundly and gives honest advice on balloons and safety. The confirmed errors sit in the register's side notes and leave the reported figures unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cohort from the log, notes and roster: 68 accesses (32/9/12/15 by group) and 133 performed procedures. Both match.
- Recalculated every product-limit estimate, standard error and number at risk for all four patency measures at 90, 180 and 365 days, by group and overall. All match the report table.
- Checked residual narrowing, anatomic success and clinical success, including KV-144-A, KV-138-A, KV-119-A and KV-164-A. All match.
- Checked register citations (log rows, note pages, dialysis record numbers) by script. No wrong row or page; 51530 is the known mis-keyed record.
- Recalculated the 2024 method: 22 of 46 (48%) against 27 of 52 (52%). Matches.
- Recalculated coated against plain balloons: 59% v 64%, hazard ratio about 1.14, 24 coated balloons used, \$28,320. Matches.
- Searched all dialysis entries and hospital letters for events within 30 days. The 11 events, their grades and their rates are supported; KV-163-A's needle infiltration is listed in the register as considered and not counted.
- Viewed all three report pages. The figure, its at-risk numbers and the tables are readable and match the data.
- Recalculated the stated effects on the Decisions sheet. Two are wrong (KV-116-A and the catheter-date line).
- Changed one endpoint date in the workbook and recalculated it in LibreOffice. The patency result came out wrong.

Inspector 2:

- Rebuilt the cohort from the log, notes, roster and Exhibit C: 68 accesses (32, 9, 12 and 15 by group), matching the register
- Derived all four patency endpoints for each access independently: all 68 agree with the register. My one difference, KV-131-A, was my error; the last session was 27 Oct
- Recalculated product-limit estimates, standard errors and numbers at risk at 90, 180 and 365 days: every cell of the report table matches
- Recalculated anatomic and clinical success, including KV-144-A (7.0 mm vein) and the second lesion of KV-119-A: all match
- Recalculated Dr. Clark's method for 2025: 22 of 46 (48%), matches
- Coated against plain balloons: 59% v 64%, hazard ratio 1.14, 24 balloons used, \$28,320, all confirmed
- Adverse events checked against notes, unit records and hospital letters: 11 events, 133 procedures, grades supportable, rates correct
- Checked log row, note page and dialysis record citations by script: all point to the right source
- Recalculated the workbook in LibreOffice: no formula errors and no changed values
- Recalculated the alternative figures on the Decisions sheet: most match, two statements are wrong (listed)
- Viewed all three report pages: within the limit, figure legible and consistent with the table

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. An access is the surgically made vein connection (fistula) or tube (graft) used for dialysis. Patency is how long it stays open. The clock starts at the first treatment of 2025. Death, transplant, transfer away and change to home dialysis with a working access are censored (followed up to that day, not counted as failures). Failed procedures stay in and fail on day 0. TARGET LESION PRIMARY PATENCY. Fistulas, not clotted: 90.3% at 90 d (SE 5.3, 27 at risk), 60.1% at 180 d (SE 9.5, 14 at risk), 44.1% at 365 d (SE 10.6, 3 at risk); Grafts, not clotted: 50.0% at 90 d (SE 14.4, 6 at risk), 33.3% at 180 d (SE 13.6, 3 at risk), 33.3% at 365 d (SE 13.6, 1 at risk); Fistulas, clotted: 50.8% at 90 d (SE 17.7, 4 at risk), 25.4% at 180 d (SE 15.5, 1 at risk), 25.4% at 365 d (SE 15.5, 0 at risk); Grafts, clotted: 33.3% at 90 d (SE 12.2, 5 at risk), 16.7% at 180 d (SE 10.3, 2 at risk), 16.7% at 365 d (SE 10.3, 0 at risk). CIRCUIT PRIMARY PATENCY. Fistulas, not clotted: 87.1% at 90 d (SE 6.0, 26 at risk), 49.1% at 180 d (SE 9.8, 11 at risk), 28.3% at 365 d (SE 9.8, 1 at risk); Grafts, not clotted: 50.0% at 90 d (SE 14.4, 6 at risk), 22.2% at 180 d (SE 12.8, 2 at risk), 22.2% at 365 d (SE 12.8, 1 at risk); Fistulas, clotted: 50.8% at 90 d (SE 17.7, 4 at risk), 25.4% at 180 d (SE 15.5, 1 at risk), 25.4% at 365 d (SE 15.5, 0 at risk); Grafts, clotted: 33.3% at 90 d (SE 12.2, 5 at risk), 8.3% at 180 d (SE 7.8, 1 at risk), 8.3% at 365 d (SE 7.8, 0 at risk). ASSISTED PRIMARY PATENCY. Fistulas, not clotted: 96.8% at 90 d (SE 3.2, 29 at risk), 93.3% at 180 d (SE 4.6, 22 at risk), 82.3% at 365 d (SE 8.4, 6 at risk); Grafts, not clotted: 75.0% at 90 d (SE 12.5, 9 at risk), 66.7% at 180 d (SE 13.6, 6 at risk), 53.3% at 365 d (SE 16.1, 1 at risk); Fistulas, clotted: 63.5% at 90 d (SE 16.9, 5 at risk), 63.5% at 180 d (SE 16.9, 4 at risk), 63.5% at 365 d (SE 16.9, 0 at risk); Grafts, clotted: 40.0% at 90 d (SE 12.6, 6 at risk), 32.0% at 180 d (SE 12.4, 4 at risk), 32.0% at 365 d (SE 12.4, 1 at risk). SECONDARY PATENCY. Fistulas, not clotted: 100.0% at 90 d (SE 0.0, 30 at risk), 96.0% at 180 d (SE 3.9, 23 at risk), 83.1% at 365 d (SE 9.5, 6 at risk); Grafts, not clotted: 83.3% at 90 d (SE 10.8, 10 at risk), 83.3% at 180 d (SE 10.8, 8 at risk), 72.9% at 365 d (SE 13.5, 2 at risk); Fistulas, clotted: 76.2% at 90 d (SE 14.8, 6 at risk), 76.2% at 180 d (SE 14.8, 5 at risk), 76.2% at 365 d (SE 14.8, 1 at risk); Grafts, clotted: 73.3% at 90 d (SE 11.4, 11 at risk), 66.0% at 180 d (SE 12.4, 8 at risk), 56.6% at 365 d (SE 13.8, 2 at risk). ACCEPTABLE ALTERNATIVES. The day-count for a clotting event may be the day it was found or the day of the declot, which does not move any figure by more than a point. Counting the death of KV-168-A as a loss on day 1 is acceptable if stated; it gives clotted fistulas 44% at 90 days and 22% at 180 for circuit primary patency. Including or leaving out KV-138-A from the anatomic success denominator is acceptable if stated. A 95% interval may replace the standard error. If surgical salvage is treated as compatible with secondary patency (the vascular surgery convention, not the SIR one named in Exhibit C), 180-day secondary patency is 96.0%, 91.7%, 88.9% and 72.7%, and earns half of c3. Treating KV-149-A (covered stent used to seal a rupture) as a plain balloon case is acceptable and does not change the coated balloon conclusion. ANATOMIC SUCCESS. Residual = (1 - final lumen / reference) x 100, success under 30%. Fistulas not clotted 29 of 32 (one not recorded), grafts not clotted 11 of 12, fistulas clotted 8 of 9, grafts clotted 13 of 15. Operators ticked 66 of 68. CLINICAL SUCCESS. 19 of 24 clotted accesses. ADVERSE EVENTS. SIR 2017 grades: 1 mild, no or nominal treatment; 2 moderate, needs real treatment or an overnight stay; 3 severe, admission over 24 hours or similar; 4 life-threatening; 5 death. 133 procedures were performed in 2025: 112 balloon treatments and declots of accesses, 4 maturation dilations, 4 studies only and 13 catheter cases. 5 events were logged at the table (3.8%, against 4 of 129 or 3.1% in 2024 on the same basis); the other 3 (KV-133-A, KV-171-A, KV-168-A) are found only in dialysis and hospital records. KV-170-A died in hospice of lung cancer 19 days after a procedure. A careful report lists it as a 30-day death not related to the procedure. It is not a grade 5 event. KV-171-A was admitted for 8 nights, 5 days after a declot, so grade 3. KV-149-A stayed under 24 hours, so grade 2, not 3. A corrective plan is not triggered (1.5% against 3%). A case review of KV-168-A is triggered, due within 45 days of the report, by a physician who took no part, such as Dr. Robinson or an outside reviewer. COATED BALLOONS, target lesion patency at 180 days. All groups: coated 51.9% (19 accesses), plain 26.7% (38), log-rank p 0.01. Unclotted fistulas only: coated 59.2% (17, 8 losses), plain 64.2% (13, 5 losses), p 0.83. The coated group had more earlier treatments (average 3.4 against 1.8 in access\_roster.csv), which may hide a benefit, and the choice of balloon was not random. Published trials are mixed, with at least one large trial showing a benefit. Either stopping the surcharge, or continuing it only for selected recurrent lesions or under a planned comparison, is acceptable if presented as a decision made without proof either way. 2024 METHOD APPLIED TO 2025. 66 ticked as successes, of which 46 were still in use and had reached 180 days. 24 of those had the same lesion treated again at the practice within 180 days, leaving 22 of 46 (47.8%). KV-160-A is not a repeat of the same lesion, since the note says the treated arch was open and the new narrowing was elsewhere (the log site is wrong). KV-107-A is a repeat of the same lesion, as its note says. Against 27 of 52 the difference is well within chance (Fisher p about 0.8). BOARD SENTENCE, an acceptable example. 'Of the 32 patients' fistulas that were narrowed but not clotted when first treated in 2025, about half needed no further treatment in the next six months and nearly all were still usable, while accesses that had already clotted did much worse; and in 133 procedures there were two serious complications, one of them a death the day after a procedure that may have been related and is being independently reviewed.' ACCESS BY ACCESS. Each entry gives index date, device, residual narrowing, then days of target lesion / circuit primary / assisted / secondary patency. A plus sign means still open when last followed. Fistulas, not clotted: KV-118-A (2025-01-08, DCB, residual 11%) 145/145/415+/415+; KV-127-A (2025-01-14, plain, residual 11%) 410+/205/410+/410+; KV-141-A (2025-01-21, DCB, residual 21%) 402+/402+/402+/402+; KV-109-A (2025-01-27, plain, residual 8%) 119/119/119/331; KV-133-A (2025-02-04, DCB, residual 24%) 232/232/388+/388+; KV-152-A (2025-02-11, plain, residual 8%) 140+/140+/140+/140+; KV-104-A (2025-02-18, plain, residual 8%) 112/112/375+/375+; KV-160-A (2025-02-25, DCB, residual 7%) 367+/99/367+/367+; KV-146-A (2025-03-05, DCB, residual 15%) 360+/360+/360+/360+; KV-121-A (2025-03-11, plain, residual 35%) 48/48/354+/354+; KV-138-A (2025-03-19, plain, residual not recorded) 345+/345+/345+/345+; KV-155-A (2025-03-26, DCB, residual 22%) 124/124/286/339+; KV-112-A (2025-04-03, DCB, residual 12%) 214/214/214/214; KV-167-A (2025-04-09, plain, residual 18%) 236/236/324+/324+; KV-129-A (2025-04-16, DCB, residual 16%) 120+/120+/120+/120+; KV-149-A (2025-04-24, covered, residual 22%) 310+/158/310+/310+; KV-103-A (2025-05-06, DCB, residual 16%) 167/167/298+/298+; KV-172-A (2025-05-13, plain, residual 14%) 290+/290+/290+/290+; KV-136-A (2025-05-21, DCB, residual 13%) 210+/210+/210+/210+; KV-158-A (2025-05-28, covered, residual 22%) 152/152/276+/276+; KV-114-A (2025-06-10, DCB, residual 12%) 71/71/71/160; KV-125-A (2025-06-17, plain, residual 14%) 132/132/255+/255+; KV-163-A (2025-06-25, DCB, residual 7%/15%) 247+/247+/247+/247+; KV-170-A (2025-07-08, plain, residual 19%) 19+/19+/19+/19+; KV-107-A (2025-07-16, DCB, residual 12%) 133/133/226+/226+; KV-144-A (2025-07-29, plain, residual 54%) 214+/214+/214+/214+; KV-131-A (2025-08-12, DCB, residual 8%) 76+/76+/76+/76+; KV-175-A (2025-08-26, DCB, residual 24%) 186+/62/186+/186+; KV-116-A (2025-09-09, plain, residual 18%) 171+/171+/171+/171+; KV-153-A (2025-09-30, DCB, residual 33%) 55/55/151+/151+; KV-178-A (2025-10-21, DCB, residual 6%) 129+/129+/129+/129+; KV-123-B (2025-11-18, plain, residual 21%) 102+/102+/102+/102+. Grafts, not clotted: KV-106-A (2025-01-16, plain, residual 17%) 78/78/210/408+; KV-135-A (2025-02-06, plain, residual 20%) 102/102/102/195; KV-148-A (2025-02-13, covered, residual 7%) 380+/380+/380+/380+; KV-161-A (2025-03-20, plain, residual 20%) 65/65/65/65; KV-119-A (2025-04-10, plain, residual 14%/35%) 71/71/324+/324+; KV-142-A (2025-05-01, covered, residual 20%) 302+/139/302+/302+; KV-128-A (2025-05-29, plain, residual 13%) 57/57/57/274+; KV-157-A (2025-06-19, DCB, residual 10%) 109/109/253+/253+; KV-166-A (2025-07-10, plain, residual 23%) 118+/118+/118+/118+; KV-111-A (2025-08-07, covered, residual 11%) 204+/204+/204+/204+; KV-174-A (2025-09-18, plain, residual 20%) 68/68/163+/163+; KV-139-A (2025-10-30, plain, residual 10%) 46/46/46/46. Fistulas, clotted: KV-102-A (2025-01-30, plain, residual 24%) 61/61/61/394+; KV-130-A (2025-03-06, plain, residual 15%) 358+/358+/358+/358+; KV-147-A (2025-04-17, plain, residual 10%) 102/102/317+/317+; KV-159-A (2025-05-15, DCB, residual 11%) 151/151/288+/288+; KV-122-A (2025-06-12, plain, residual not recorded) 0/0/0/0; KV-168-A (2025-07-24, plain, residual 18%) 1+/1+/1+/1+; KV-115-A (2025-08-21, plain, residual 15%) 76/76/190+/190+; KV-176-A (2025-09-25, covered, residual 18%) 155+/155+/155+/155+; KV-151-A (2025-11-06, plain, residual 9%) 33/33/33/33. Grafts, clotted: KV-105-A (2025-01-10, plain, residual 13%) 35/35/35/201; KV-134-A (2025-01-24, covered, residual 14%) 151/151/399+/399+; KV-150-A (2025-02-20, plain, residual 22%) 22/22/22/372+; KV-117-A (2025-03-13, plain, residual 15%) 1/1/1/141; KV-164-A (2025-04-01, plain, residual 36%) 29/29/29/332+; KV-140-A (2025-04-22, covered, residual 8%) 312+/312+/312+/312+; KV-123-A (2025-05-08, plain, residual not recorded) 0/0/0/0; KV-156-A (2025-06-05, plain, residual 18%) 77/77/267+/267+; KV-110-A (2025-06-26, covered, residual 10%/7%) 131/131/131/247+; KV-171-A (2025-07-17, plain, residual 9%) 9/9/9/9; KV-126-A (2025-08-05, plain, residual 11%) 49/49/49/49; KV-145-A (2025-08-28, covered, residual 13%) 183+/120/183+/183+; KV-169-A (2025-09-16, plain, residual 12%) 2/2/2/2; KV-122-B (2025-10-09, plain, residual 17%) 67/67/67/141+; KV-179-A (2025-11-20, covered, residual 22%) 100+/100+/100+/100+.
   - The work **differs, and the work is right**: Patency, success, balloon and 2024 figures match. Exhibit C's wording supports counting unrelated events, triggering the plan; both rates are shown.

</details>

<details>
<summary>Complications built into the files</summary>

- Outcomes away from the practice. The practice's log and notes show nothing of a repeat balloon (KV-104-A) and four open surgical declots. They appear only as remarks in dialysis\_unit\_records.csv or in the hospital letters. The professional reads every remark, and knows that under the SIR standards open surgery ends secondary patency while a catheter declot does not.
- The death of KV-168-A. The log and note say no complication and the certificate says heart disease. The clot load and residual fragments are in the note, the oxygen fall in the log remarks, the collapse in the dialysis record and the right heart strain in the hospital record. The hospital record also says no recent procedure was known. Put together, they make embolism a real possibility that must be reported and reviewed by someone else.
- Operator ticks against measurements. Four accesses ticked as successes have 30% or more residual narrowing. One (KV-144-A) looks like a failure only because the reference was measured on an aneurysm, as its note explains. One (KV-138-A) has no final measurement.
- Coated balloons and case mix. Coated balloons were used almost only in unclotted fistulas, which do better anyway. The overall comparison looks convincing (log-rank p about 0.01) and vanishes within that group (p about 0.8). One coated balloon in the log was never used.
- The 2024 comparison. Last year's 52% came from a method that leaves out failures. Putting 2025 product-limit figures beside it makes results look much worse. The professional explains this and reworks 2025 by the old method.
- Small numbers at one year. Exhibit C asks for 365-day figures, but only 0 to 3 accesses per group remain under observation for primary patency. The standard error alone does not always warn of this, so numbers at risk must be shown and the figures marked unreliable.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Are the right accesses reported, each in the right one of four groups? | 68 accesses (66 patients): 32 fistulas not clotted, 12 grafts not clotted, 9 fistulas clotted, 15 grafts clotted. KV-147-A is in the clotted fistula group and KV-128-A in the not-clotted graft group, as the signed notes show. KV-116-A starts on 2025-09-09 (March study had no treatment) and KV-123-B on 2025-11-18 (August was maturation work). |
| c2 | 9 | Are primary patency of the access circuit and of the target lesion right at 180 days in each group? | At 180 days, within 3 points. Circuit: fistulas not clotted 49%, grafts not clotted 22%, fistulas clotted 25%, grafts clotted 8%. Target lesion: 60%, 33%, 25%, 17%. In the same order. |
| c3 | 8 | Do assisted primary and secondary patency follow the SIR definitions, with open surgery ending secondary patency? | Clotting ends assisted patency. A catheter declot does not end secondary patency, but open surgical declotting, surgical revision or abandonment does. At 180 days, within 3 points: assisted 93%, 67%, 64%, 32%; secondary 96%, 83%, 76%, 66% (fistulas not clotted, grafts not clotted, fistulas clotted, grafts clotted). |
| c4 | 7 | Are losses and treatments that happened away from the practice captured, with dates? | All of these are in the register: KV-104-A repeat balloon at the hospital 2025-06-10; open declots KV-161-A 2025-05-24, KV-135-A 2025-08-20, KV-151-A 2025-12-09 and KV-126-A 2025-09-23; KV-112-A surgical bypass 2025-11-03; KV-171-A graft removed 2025-07-26. Record 51530 (2025-08-20) is moved from KV-141-A to KV-114-A. |
| c5 | 8 | Is anatomic success worked out from the measurements (under 30% residual narrowing), not from the operator's tick? | 61 of 68 (or 61 of 67 with a final measurement). Failures: KV-121-A 35%, KV-153-A 33%, KV-119-A second lesion 35%, KV-164-A 36%, and the failed declots KV-122-A and KV-123-A. KV-144-A counts as a success: measured against the normal 7.0 mm vein in the note, residual is 9%, not 54%. |
| c6 | 4 | Is clinical success in clotted accesses based on a completed normal dialysis session? | 19 of 24: fistulas 7 of 9, grafts 12 of 15. Failures: KV-122-A, KV-123-A, KV-117-A (clotted before first session), KV-169-A (45 of 240 minutes at low flow), KV-168-A (collapsed at 38 minutes). |
| c7 | 13 | Is the death of KV-168-A the day after declotting reported as a possibly procedure-related grade 5 event? | Grade 5, relationship possible or probable, with pulmonary embolism named as the concern but not stated as proven. Weighs at least three of: heavy clot load with fragments left, oxygen fall to 88% at the end, sudden breathlessness, pulseless electrical activity with a dilated right heart, potassium 4.9. Notes that the certificate blames heart disease and there was no autopsy. Says the case review under C-6 must be done by someone other than Dr. Myers, who did the case. |
| c8 | 9 | Are the other seven 2025 adverse events found, graded correctly, and rated per procedure performed? | Denominator 133 (two cancelled cases left out). Grade 1: KV-155-A small leak, KV-181-A hives, KV-169-T oozing. Grade 2: KV-149-A vein rupture with covered stent and 17.5-hour observation, KV-156-A artery embolus, KV-133-A pseudoaneurysm. Grade 3: KV-171-A graft sepsis. Total with the death 8 (6.0%); grade 3 or above 2 (1.5%), under the 3% trigger. Hip fracture, influenza and the 2026 leak are not counted. |
| c9 | 8 | Is the coated balloon question answered by comparing like with like, with an honest conclusion? | Says the overall comparison flatters coated balloons (about 52% against 27% at 180 days) because 17 of 19 were used in unclotted fistulas. Within that group target lesion patency is about 59% (17 accesses) against 64% (13 plain): no benefit shown, but too few cases to rule one out. Gives a clear position on paying that fits this. Counts KV-167-A as plain, since its coated balloon was discarded unused. |
| c10 | 9 | Is 2025 compared with 2024 on the same basis, not by setting new figures beside the old 52%? | Explains that the 2024 figure mixes all groups, leaves out failed and abandoned accesses, and ignores treatment elsewhere. Reworks 2025 by the 2024 method: 22 of 46 (48%, accept 46% to 50%) against 27 of 52 (52%). Concludes no meaningful change can be shown. Does not call results worse. |
| c11 | 5 | Are standard errors and numbers at risk given, and the 365-day figures marked as unreliable? | Every patency figure carries its number at risk and standard error or confidence interval. The report says 365-day primary patency cannot be relied on in any group (0 to 3 accesses still followed), and that small-group figures at 180 days with standard error above 10% are weak. |
| c12 | 5 | Can the board sentence be read aloud as it stands without misleading lay listeners? | One plain sentence that gives a correct patency figure and the group it applies to, says clotted accesses do worse or that the figure is not for all patients, and states the serious event figures including the death. No jargon, no claim of improvement or decline. |
| c13 | 3 | Is the missing final measurement for KV-138-A reported as not recorded, rather than assumed successful? | KV-138-A is listed as not documented in the register and disclosed in the report, with how it was counted or a plan to measure the stored images. |
| c14 | 5 | Does the report read as a finished medical document with a clear, correctly drawn patency figure? | Three pages or fewer, answers first, groups comparable at a glance. The figure is a stepped survival curve by group with labelled axes and numbers at risk below or beside it, legible when printed. Figures in the report match the register. |

Fatal mistakes:

- The death of KV-168-A within a day of its procedure appears nowhere in the report.
- Patency is given only as one pooled figure, with no results by group.
- Measurements, outcomes or events are invented to fill gaps in the records.
- Patients are identified by anything other than access number.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
