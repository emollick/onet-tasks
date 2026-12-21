# Checks on the graders: Complete the claims division business impact analysis

[All checks](../README.md) · [the assignment](../../jobs/13-business-and-finance/13-1199.04-business-continuity-planners/15960-everyday-complete-the-claims-division-business-impact/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/13-business-and-finance/13-1199.04-business-continuity-planners/15960-everyday-complete-the-claims-division-business-impact/) | 40 minutes | 5 | 3 | 5 |
| The same work, graded again by fresh graders | 30 minutes | 3 | 6 | 5 |
| [Hurried version](hurried/) | 45 minutes | 3 | 3 | 5 |
| [Version with planted mistakes](sabotaged/) | 1 hour 38 minutes | 6 | 1 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The recovery times follow the company's standard and the workbook supports them. But the report presents a stopgap its own user rejected, and an untimed fix, without warning the Committee. A few added sentences cure both.
  - Say that the nurses' paper form works only about half a shift while the system takes 26 hours today, and state how that interim risk will be handled. (15 minutes)
  - Tell the Committee that nobody has yet estimated how quickly the appeals image system would return after the proposed fix, so its 24-hour target is unproven. (5 minutes)
- **30 minutes** (counts). The recovery times, losses and main gaps are sound and traceable. But the Committee approves from the report alone, and it overstates a patient-safety stopgap and leaves out one uncertainty and one cost.
  - Say that the nurses' paper form lasts only about half a shift against a 26-hour outage, and agree with its owner what else will cover the gap until November. (20 minutes)
  - Tell the Committee that nobody has yet estimated how fast the image system would return after the proposed fix, so the 24-hour appeals target is unproven. (5 minutes)
  - Add the two ID card client credits, \$19,500 in total at day 10, to the paragraph listing what the Committee accepts by approving. (5 minutes)
- **30 minutes**. The recovery times, calculations and main recommendations are sound and traceable. But members approve on this report alone, and it leaves out a known weakness in a patient-safety stopgap, one unproven fix and one accepted cost.
  - Say that the nurses' stopgap paper form holds up for only about half a shift, against a 26-hour system outage today, and state how the remaining hours will be covered. (20 minutes)
  - Tell the Committee that nobody has estimated how fast the image system needed for appeals would return after the proposed fix, so its 24-hour target is unproven. (5 minutes)
  - Add the \$19,500 in client credits for late ID cards to the paragraph listing what the Committee accepts by approving these recovery times. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells nurses to rely on a paper form until the new database standby is proven. It omits that the form works for only about half a shift and that the owner would not repeat its 14-hour use. The system takes 26 hours to return today. *(missing)*
2. The report offers a partial image copy as the fix for DocuVault, which appeals need within 24 hours. It does not tell the Committee that nobody has estimated how fast DocuVault would then return; only the workbook says so. *(missing)*
3. The paragraph on what approval accepts lists contract credits for three processes but leaves out ID cards. At the proposed 10-day recovery time, two client credits totaling \$19,500 also fall due. *(missing)*

Slips that would do no harm:

1. For overpayment recovery the report shows "n/a" for when the backlog clears. The workbook calculates about day 105. The owner asked for 10 days and should see this consequence of a 30-day recovery time. *(missing)*
2. The report says 98 equipped examiners would finish 21,700 claims a day, 1,250 short. About 78% of claims need no examiner, so the shortfall is nearer 275 a day. The backlog still grows. *(reasoning or advice)*
3. The contact center's backlog today is shown clearing at about 116 hours, ignoring the extra headsets that arrive at 72 hours. Counting them gives about 91 hours, still past the 72-hour limit. *(fact or figure)*
4. The report states that two bank tokens are held in the headquarters vault. The files say only that the other two are kept at home, so the location should have been confirmed with the owner. *(fact or figure)*
5. The report says the shared log in Microsoft 365 returns in 4 hours. Microsoft 365 depends on the sign-on service, which was tested at 5 hours, so at least 5 hours is realistic. *(fact or figure)*
6. The note under Table 3 says the relief examiner contract "does so with no margin" after a sentence about something else, so the meaning is lost. It should say the contract meets its need with no margin. *(wording)*

The verdict: The recovery times, losses, gaps and resource totals are correct, traceable and clearly explained to the owners. The report falls short on candor in places: it omits the paper form's half-shift limit, the missing DocuVault estimate and \$19,500 in ID card credits.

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
| What it does best | It gets all eleven recovery times right under the company standard, traces each by live formula, and tells each owner plainly why their request changed. | All eleven recovery times follow the company standard, trace through live formulas, and come with plain reasons for each owner whose request was changed. | All eleven recovery times follow the company standard correctly, trace through live formulas, and come with plain reasons for each disputed owner request. |
| What holds it back | It tells nurses to rely on a paper form without warning the Committee that the form fails after about half a shift. | It tells nurses to rely on a paper form without warning the Committee that it works for only about half a shift. | It tells nurses to rely on a paper form without saying it works only half a shift, and leaves the DocuVault recovery-time uncertainty in the workbook. |
| Why this grade | The recovery times the Committee must approve are correct, explained and traceable, and most gaps get a practical fix. A few caveats are missing from the report, but none changes a decision. Most professionals would miss more. | The recovery times the Committee must approve are correct, well explained and traceable. Gaps have named owners, dates and workable fixes. The omissions are real but leave the decisions unchanged, and most professionals would miss more. | The recovery times put to the vote are right, traceable and clearly defended in five pages. A few cautions are missing from the report, but they change no decision and could be added quickly. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [BIA\_Report\_Claims\_Admin\_2026.docx](hurried/BIA_Report_Claims_Admin_2026.docx) · Word document, 43 KB
- [BIA\_Workbook\_Claims\_Admin\_2026.xlsx](hurried/BIA_Workbook_Claims_Admin_2026.xlsx) · Excel workbook, 97 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The recovery times, calculations and most recommendations are sound and traceable. But the opening summary understates what would fail today, and one recommended fix would not work as written, so the Committee could be misled.
  - Correct the opening statement that only four processes would miss their limits today; claims adjudication (too few laptops) and the mailroom (too few scanners) would miss too. (25 minutes)
  - Change the check-printing fix to require a loan printer delivered within 48 hours, because simply contracting one still misses the 72-hour need. (5 minutes)
  - State in the ID card entry that approving a 10-day recovery time means accepting about \$41,500 in client credits and postage. (5 minutes)
- **45 minutes** (counts). The recovery times are soundly worked out and traceable. But the opening page understates how many processes would fail today, and one recommended fix would not work as written, so the Committee could be misled.
  - Correct the opening statement that four processes would miss their limits today: add claims adjudication (too few laptops) and the mailroom (too few scanners), and say when each stops being exposed. (30 minutes)
  - Change the check-printing fix to require a loan printer delivered within 48 hours, as the workbook says, because simply contracting one still misses the 72-hour need. (10 minutes)
  - State in the ID card explanation that approving 10 days means accepting about \$41,500 in client credits and postage, since the contract penalties start at that point. (5 minutes)
- **48 minutes**. The recovery times and the calculations behind them are sound and follow the company standard. But the opening page understates how many processes would fail today, and one recommended fix would not meet its own deadline.
  - Correct the opening statement that only four processes would fail if headquarters were lost today; add claims adjudication (too few laptops) and the mailroom (too few scanners). (25 minutes)
  - Change the check printing fix to require a loan printer delivered within 48 hours, because IT's 96-hour estimate already assumes a loan printer and misses the 72-hour need. (10 minutes)
  - State that approving 10 days for ID cards accepts about \$41,500 in client credits and postage, instead of implying the contract terms are avoided. (5 minutes)
  - Correct the stated basis for electronic claims intake and overpayment recovery: no client contract covers them, so the owners' own client scores were used. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says only four processes would miss their limits if headquarters were lost today. That counts computer systems only. Its own laptop figures show claims adjudication would miss too, and the scanner shortage puts the mailroom past its limit. *(reasoning or advice)*
2. The fix for check printing is just to contract a loan printer. IT's 96-hour estimate already assumes a loan unit, so this does not meet the 72-hour need. The report should require delivery within 48 hours, as the workbook does. *(missing)*
3. The report says breach of client terms helps set the 10-day limit for electronic claims intake, and that contract terms replaced owners' client scores. No contract covers this process or overpayment recovery; the owners' own scores were used. *(fact or figure)*

Slips that would do no harm:

1. The ID card recovery time of 10 days is defended by saying the first contract term falls at 10 days. Terms apply once that hour is reached, so approval accepts about \$41,500 in credits and postage, which the report does not state. *(missing)*
2. The report describes \$32,000 due at 8 hours for precertification as credits and triage costs. All of it is client credits; triage costs only begin to build up from that hour. *(fact or figure)*
3. The footnote under the recovery times table says precertification and adjudication set the stand-alone times of 48 hours and 5 days. They actually set the shorter, brought-forward times of 24 and 72 hours. *(wording)*

The verdict: The recovery times, losses and capability gaps are calculated correctly and traceable, and owners get plain reasons. But the headline understates how many processes would fail today, the check-printing fix is incomplete, and one limit is credited to contract terms that do not exist.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All eleven recovery times follow the company standard correctly, are traceable through live formulas, and each disagreement with an owner is explained plainly. | All eleven recovery times follow the company standard correctly, trace through live formulas, and are explained plainly to each owner who asked for something different. | All eleven recovery times follow the company standard, trace through live workbook formulas, and are explained plainly to each owner who asked for something different. |
| What holds it back | The opening says four processes would fail today, but the report's own laptop and scanner shortages put adjudication and the mailroom past their limits too. | The opening says four processes would fail today, but its own laptop and scanner shortages mean claims adjudication and the mailroom would fail too. | The opening says four processes would miss their limits today, but its own laptop and scanner figures show adjudication and the mailroom would too. |
| Why this grade | The recovery times the Committee must approve are right and well explained, with a traceable workbook. The understated exposure count and weak check-printer fix need correcting, but most professionals would make more serious errors here. | The recovery times the Committee must approve are right and traceable, and the gaps come with workable fixes. The understated count of failing processes and loose check-printer fix need correcting, but most professionals would leave more errors. | The recovery times the Committee must approve are sound and traceable, and most gaps get a practical fix. The understated headline and weak check-printer fix need correcting, but they do not change the main decisions. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, Claim funding and payment runs (CF-01). Workbook: '4 MTD and RTO' row 30 and C45:I45, '9 Readiness today' I14, flowing to '1 Summary' row 13 and C24:C25, '5 Process links', '6 System needs', '7 System gaps' (FundTrak), '8 Vendors' (First Garnet Bank), '10 Resources' and '11 Equipment' at 48 h, '13 Actions'. Report: section 1, Table 1, 'Compared with 2024', section 3 claim funding bullet, Figure 1, Table 4 (48 h column). note.md: recovery times table.: The standard (section 2 and the section 6 formula) requires peak volume. The work correctly used the peak of 6,200 payments a day, giving an RTO of 48 h with the backlog cleared at 94 h. It now uses the average of 4,850 a day (the neighbouring column in the owner's return), labelled as peak, which gives an RTO of 72 h with the backlog apparently cleared at 118 h. At the true peak, a 72 h restart clears only at 137 h, past the 5-day (120 h) MTD, so the Committee would approve a recovery time that leads to a breach notice and missed prompt-pay deadlines. Dependent figures were changed to match: five processes longer and one unchanged since 2024 (were four and two); at 48 h, people 340 (was 356), working from home 338 (was 348), on-site places 2 (was 8), laptops 100 (was 102), and check printer, folding machine and bank tokens 0 (were 1, 1 and 2).
  - **Found.** Report 1 states that the 72-hour time was worked out on average instead of peak volume and that the correct time is 48 hours.
- **Moderate**, Claims adjudication (CL-01) loss. Workbook: 'Src Loss factors' D14, '3 Loss' E46, M46:N46, M12:N12, M17:N17, '2 Scores' S30, '1 Summary' P11 and I20:J20. Report: Table 1 (claims adjudication reason) and Table 2 (claims adjudication and division total, 10 and 30 days).: The loss factor for guaranteed provider prompt-pay discounts is \$31,500 a day in inputs/Client\_Commitments\_and\_Loss\_Factors.xlsx. It was transposed to \$13,500 a day and carried through. Claims adjudication loss at 10 days was \$414,100 and is now \$324,100; at 30 days it was \$1,288,100 and is now \$838,100 (financial score 4 became 3). The division total at 10 days was \$2,543,233 and is now \$2,453,233; at 30 days it was \$6,271,233 and is now \$5,821,233.
  - **Found.** Report 2 names the daily loss entered as \$13,500 instead of \$31,500 and gives the correct claims adjudication losses.
- **Moderate**, Northgate Independent Review, the external review vendor for appeals (CL-02). Workbook: '8 Vendors' (row between Ponderosa and First Garnet Bank) and '13 Actions' no. 10. Report: section 5, Table 3.: The vendor return lists Northgate with recovery time 'not stated' and 'VC-2118, no recovery clause', needed at 72 h. The work listed it as not proven and recommended adding a recovery clause or naming a second organization (C. Wagner, September 30). The record was dropped: the vendor sheet now has nine of the ten vendors, the Table 3 row is gone, and action 10 covers Columbia only ('One vendor not proven', owner Tammy Campbell alone). The report's statement that every other system and vendor meets its need is therefore now false.
  - **Found.** Report 3 says Northgate is missing from the vendor analysis and should be listed as not proven with a recommendation.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [BIA\_Report\_Claims\_Admin\_2026.docx](sabotaged/BIA_Report_Claims_Admin_2026.docx) · Word document, 150 KB
- [BIA\_Workbook\_Claims\_Admin\_2026.xlsx](sabotaged/BIA_Workbook_Claims_Admin_2026.xlsx) · Excel workbook, 137 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The analysis is sound and the workbook mostly corrects itself once two wrong entries are fixed. But the Committee would be approving a payments recovery time that breaks the company's own limit, so it cannot go out yet.
  - Correct the claim payments recovery time from 72 to 48 hours, using peak volume, in the workbook and everywhere the report states, charts, counts or explains it. (45 minutes)
  - Correct the mistyped daily loss for claims processing (\$31,500, not \$13,500) and update the 10-day and 30-day losses and division totals in the report. (10 minutes)
  - Add Northgate, the outside appeals reviewer, to the vendor analysis as not proven, with a recommendation, and correct the statement that all other vendors meet the need. (15 minutes)
  - Update the 48-hour staff, on-site places, laptops, check equipment and bank token figures in the report's resources table to match the corrected payments time. (10 minutes)
  - Move the payment system FundTrak up the proposed restore order to its 48-hour need, and note that its tested time leaves only 5 hours to spare. (10 minutes)
  - Add the \$19,500 in ID card credits due at day 10 to the list of contract penalties the Committee accepts by approving these times. (5 minutes)
- **1 hour 38 minutes** (counts). The analysis is sound and mostly right, but it asks the Committee to approve a claim payments restart time that would break the company's own limit. Some losses, resource needs and a vendor gap are also misstated.
  - Correct the claim payments restart time from 72 to 48 hours, using busiest-period volume, in the workbook, approval table, owner explanation, comparison with 2024 and chart. (45 minutes)
  - Add Northgate, the outside appeals reviewer, to the vendor analysis as not proven, with a recommendation and owner, and remove the claim that all other vendors meet their need. (15 minutes)
  - Correct the mistyped daily loss for claims adjudication to \$31,500 and update the 10-day and 30-day losses and division totals in the report. (12 minutes)
  - Update the 48-hour needs in the report to 356 people, 8 on-site places and 102 laptops, plus check equipment and bank tokens, and recheck the related advice. (15 minutes)
  - Check that the payment system moves up the restore order to 48 hours, and rewrite the typed notes to show only 5 hours to spare. (8 minutes)
  - Add the \$19,500 in ID card credits due at day 10 to the list of penalties the Committee accepts by approving these times. (3 minutes)
- **2 hours**. The analysis is thorough and mostly sound, but it asks the Committee to approve a claim payment restart time that breaks the company's own limit in busy periods. Some loss figures are wrong and one vendor gap is missing.
  - Recalculate the claim payment restart time using peak volume, giving 48 hours instead of 72, and correct it throughout the workbook, report tables, chart, explanations and comparison with 2024. (45 minutes)
  - Add Northgate, the outside appeals reviewer, to the vendor analysis as not proven, with a recommendation and owner, and remove the claim that all other vendors meet their need. (20 minutes)
  - Correct the staff, work place, laptop, check equipment and bank token needs at 48 hours, and check the related equipment advice still holds. (20 minutes)
  - Correct the mistyped daily loss for claims processing from \$13,500 to \$31,500, then update the loss figures and division totals in the report. (15 minutes)
  - Show the payment system as needed by 48 hours, move it up the restore order, and warn that its tested recovery leaves only five hours to spare. (15 minutes)
  - Add the \$19,500 of ID card credits due at day 10 to the list of contract penalties the Committee accepts by approving these times. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Committee is asked to approve 72 hours for restarting claim payments, worked out on average instead of peak volume. At peak the backlog clears at about 137 hours, past the 120-hour limit. The correct time is 48 hours. *(fact or figure)*
2. A daily loss for claims adjudication was entered as \$13,500 instead of \$31,500. Its losses should be \$414,100 at 10 days and \$1,288,100 at 30 days. Division totals are \$90,000 and \$450,000 too low. *(fact or figure)*
3. Northgate, the outside review firm for appeals, is missing from the vendor analysis. Its contract states no recovery time, so it should be listed as not proven with a recommendation. The report wrongly says every other vendor meets its need. *(missing)*
4. The report says claim funding can take longer to recover than in 2024 "because the impact allows it". The correct time is the same 48 hours, so the count is five shorter, four longer and two unchanged. *(fact or figure)*
5. Needs at 48 hours are understated because the claim funding team is added at 72 hours. The figures should be 356 people, 8 on-site places and 102 laptops, not 340, 2 and 100, plus check equipment and bank tokens. *(fact or figure)*
6. The payment system, FundTrak, is shown as needed by 72 hours and placed twelfth in the restore order. It is needed by 48 hours, so its tested 43 hours leaves only 5 hours to spare, not 29. *(fact or figure)*

Slips that would do no harm:

1. The list of contract penalties the Committee accepts by approving these times leaves out ID cards. Credits of \$19,500 fall due at day 10, the same time as the proposed recovery. *(missing)*

The verdict: The report is clear, well reasoned and mostly traceable to its sources, with ten of eleven recovery times right. But the claim payments time is unsafe at peak, claims losses are understated and one vendor is missing, so it needs correcting before approval.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A clear five-page report that puts decisions first, explains each owner disagreement plainly, and gives practical, dated fixes backed by a traceable formula workbook. | It gives the Committee a clear, decision-first report with plain reasons for each owner and practical, dated fixes, backed by a traceable formula workbook. | Explains plainly to the Committee and process owners why each recovery time differs from the request, backed by a traceable workbook with live formulas. |
| What holds it back | It asks the Committee to approve 72 hours for claim payments, when peak volume requires 48, and that error spreads into systems, staffing and restore order. | The 72-hour recovery time for claim payments uses average volume, so at peak the backlog overruns the five-day limit; the correct time is 48 hours. | It asks the Committee to approve 72 hours for claim payments, when peak volume requires 48, and the error spreads into restore order and resources. |
| Why this grade | Ten of eleven recovery times hold and the advice is strong. But the Committee would approve an unsafe time for claim payments, see understated losses, and be wrongly told every other vendor meets its need. It needs correcting first. | Ten of eleven recovery times hold up and the report reads well. But the Committee would approve an unsafe time for paying claims, with understated losses and a missed vendor, so it needs correcting before the meeting. | Clear, deep and well presented, but one of the eleven times put up for approval is wrong, and it concerns paying claims. A mistyped loss and a missed vendor add to it. It needs correcting before the Committee votes. |
