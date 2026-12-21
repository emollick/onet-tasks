# Checks on the graders: Estimate a contribution compliance reporting project

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1243.00-database-architects/21656-everyday-estimate-a-contribution-compliance-reporting/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1243.00-database-architects/21656-everyday-estimate-a-contribution-compliance-reporting/) | 1 hour 30 minutes | 3 | 1 | 5 |
| The same work, graded again by fresh graders | 10 minutes | 2 | 2 | 5 |
| [Hurried version](hurried/) | 25 minutes | 2 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 53 minutes | 4 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Costs, dates, yearly costs and the recommendation follow the company's guide and agree across both documents. The unmentioned knock-on delay to the second phase and the overstated agency argument would not change the committee's decision.
- **10 minutes** (counts). The costs, hours, dates and recommendation hold up and answer everything asked. But the committee is promised August 30 without being told that a one-week slip costs three weeks, and one added sentence fixes that.
  - Tell the committee in the memo's risk section that losing even one week early on moves the second phase from August 30 to about September 21. (10 minutes)
- **20 minutes**. The costs, dates, yearly costs and recommendation are sound and clearly laid out. But the committee would decide without knowing how easily the second date slips, and with a wrong reason for rejecting one option. Both are quick wording fixes.
  - Tell the committee that if the build starts just one week late, the second phase moves from August 30 to September 21, because of the mid-month release freeze. (10 minutes)
  - Correct the memo's reason for rejecting an agency developer: the hours only just cover everything by June 28, with no slack, so it is too risky, not impossible. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo gives August 30 for Phase 2 and describes delays for Phase 1 only. The workbook shows that starting the build one week late pushes Phase 2 to September 21, because of the mid-month release freeze. The committee should be told. *(missing)*
2. The memo says hiring an agency developer would leave too few hours for reports and testing before June 30. The workbook's hours just cover both, with release on June 28. The option is very risky, but the stated reason is wrong. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says pieces can be switched to "Out". Doing that for all of Phase 2 produces five error cells, keeps \$1,344 of unneeded licenses in the yearly cost, and still shows the hours check as OK. *(does not work)*
2. The workbook's federal holiday list leaves out Juneteenth, observed Friday, June 18, 2027, the last day of Phase 1 user testing. No release date changes. *(fact or figure)*

The verdict: The costs, hours, planned dates and yearly costs are right, and the memo is clear and short. But it does not warn that one lost week moves Phase 2 about three weeks, and it gives a wrong reason for rejecting an agency developer.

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
| What it does best | It answers how much, when and what if the money is short in one opening box, backed by a correct, live, traceable workbook. | It answers how much, when and what each year up front, backed by a live workbook that corrects the old guide with real project hours. | It gives the committee a plain answer on cost, dates and fallback, backed by a live workbook that correctly applies the guide and past actuals. |
| What holds it back | The memo presents August 30 for Phase 2 without warning that a one-week late start pushes it to September 21. | The memo never warns that a one-week late start pushes Phase 2 from August 30 to September 21. | The memo never says a one-week late start pushes Phase 2 from August 30 to September 21, and it misstates why the agency option fails. |
| Why this grade | Costs, hours, past-project adjustments, staffing limits and yearly costs all hold up, and the two-page memo gives a clear decision with a fallback. The missing Phase 2 delay warning and one wrong reason don't change the recommendation. | Costs, phasing, dates and yearly cost follow the company's own rules and hold up. The committee can decide from two plain pages. The unmentioned Phase 2 delay risk and one wrong reason for rejecting an option don't change the recommendation. | Costs, hours, phase dates and yearly costs are right and clearly put in two pages, with a workable fallback inside the budget. The missing Phase 2 delay warning matters, but it is one sentence to add. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [PR-2026-037\_Committee\_Estimate.docx](hurried/PR-2026-037_Committee_Estimate.docx) · Word document, 38 KB
- [PR-2026-037\_Estimate\_Workbook.xlsx](hurried/PR-2026-037_Estimate_Workbook.xlsx) · Excel workbook, 42 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The costs, hours, dates, yearly cost and recommendation follow the company's own rules and source figures. The remaining slips concern a fallback deadline, a sign-off date and a side remark; none changes what the committee would approve.
- **Nothing** (the middle answer). The cost, dates, budget gap and yearly cost follow the team's guide and source figures, and the recommendation is clear. The loose sign-off and fallback dates would not change the committee's decision, and the September date has slack.
- **Nothing**. The costs, dates, licenses and yearly figures follow the company's own guide and agree across both files. The known slips concern side details and change neither the recommendation, the price nor the delivery dates.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **23 minutes**
  - Work out how many weeks Release 2's requirements need, then move the committee's decision deadline to about mid-May, or warn that a June 1 decision delays Release 2. (15 minutes)
  - Reword the sign-off assumption so Cynthia signs Release 1 requirements by February 26 and Frank signs Release 2's by a date before June 21, and show that date in the workbook schedule. (8 minutes)
- **25 minutes** (counts)
  - Move the Release 2 decision deadline to about mid-May, leaving the analyst's four to five weeks for requirements before June 21, and say that deciding later delays Release 2. (15 minutes)
  - Reword the assumption so Cynthia signs off Release 1 requirements by February 26 and Frank signs off Release 2's by mid-June, and show that later date in the workbook schedule. (10 minutes)
- **28 minutes**
  - Work back from June 21 using the analyst's 12 free hours a week, move the Release 2 decision to about mid-May, and warn that deciding later delays Release 2. (20 minutes)
  - Reword the sign-off assumption so Cynthia signs Release 1 requirements by February 26 and Frank signs Release 2's by a June date before its build starts, matching the workbook. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fallback says Release 2 can be decided by June 1 and begin June 21. The workbook schedules and charges Release 2's requirements work before June 21, so a June 1 decision leaves too little time. The committee is not warned. *(reasoning or advice)*
2. The committee document says Cynthia and Frank both sign off detailed requirements by February 26. The workbook finishes only Cynthia's Release 1 requirements by then; Frank's are written between March and June, so his sign-off needs a later date. *(fact or figure)*

Slips that would do no harm:

1. The document says a contract developer could not start until mid-February at the earliest. The price list gives about three weeks from approval, so about February 4. The conclusion still holds, because the plan would have almost no slack. *(fact or figure)*
2. The workbook's summary has storage cost typed in as zero instead of linked to the storage check, though live formulas were requested. Zero is right today but would not change if the inputs did. *(does not work)*

The verdict: The hours, costs, budget gap, release dates and yearly cost are all correct, and the committee paper is clear and short. Its weak spot is Release 2: Frank's sign-off date is wrong, and the fallback plan ignores preparatory work due before June 21.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The cost, hours and dates are right, traceable through live formulas, and stated plainly in the first paragraph of the committee document. | The hours, costs, licenses and release dates are right, follow the team's guide and real project history, and are stated plainly up front. | It states plainly what is ready by June 30, what follows, and how far over budget it lands, with traceable live formulas behind the figures. |
| What holds it back | The fallback's June 1 decision date ignores Release 2 requirements work scheduled for the spring, and Frank's sign-off date is wrong. | The fallback lets the committee decide on Release 2 by June 1, though its requirements work must happen before then. | The fallback of deciding Release 2 by June 1 ignores requirements work the workbook schedules, and charges, before the June 21 start. |
| Why this grade | It answers how much, when and what follows, with correct figures that apply the team's guide and past results. Two dates about the second release need fixing, but the main recommendation stands and is ready to use. | The price, dates, budget gap and yearly cost are correct and easy to find, and the workbook recalculates. Two Release 2 timing statements need correcting, but these are short wording fixes that leave the main recommendation intact. | The main costs, dates, licenses and yearly cost follow the company's guide and hold up, and the two-page paper is easy to read. The fallback timing and Frank's sign-off date need correcting before the committee sees it. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, Estimate workbook, Inputs B17 (testing share), carried through Hours and cost, Summary, Schedule (QA rows 60-61) and Options and what-ifs; committee estimate recommendation box, cost table, agency option, contingency and added-report bullets; note.md phase table, \$110,000 bullet, spreadsheets bullet and trustee summary item: Estimating guide section 3 adds 25% of component hours for testing and reconciliation to source (QA analyst). It was 25% and is now 15%, still cited to guide section 3. Total fell from 1,565 hours / \$134,275 (\$24,275 over the \$110,000) to 1,463 hours / \$127,319 (\$17,319 over); Phase 1 from \$93,082 to \$88,283, Phase 2 from \$41,193 to \$39,037. The cost with no contingency used fell from \$111,896 (still over \$110,000) to \$106,099, so the papers now wrongly say both phases could come in inside the \$110,000. The committee would approve about \$6,956 too little and testing would be short by about 102 hours.
  - **Found.** Report 1 states that testing is priced at 15% when the guide says 25%, and gives the correct total and Phase 1 figures.
- **Moderate**, Estimate workbook, Inputs B28, Schedule F13, Options and what-ifs C40:D40, Assumptions and notes C18; committee estimate, 'Phase 1 has one week to spare' bullet: Estimating guide section 6 bars production releases from the 10th to the 20th of any month. The start of the window was changed from the 10th to the 15th. A three-week slip in Phase 1 was correctly shown as released July 21, into the trustee meetings; it is now shown as July 12, ahead of them, a date the guide does not allow.
  - **Found.** Report 3 states that the no-release window is given as the 15th to the 20th when the guide says the 10th to the 20th, so July 12 is barred and the date should be July 21.
- **Moderate**, Committee estimate, 'What we assumed', month-end balances bullet; estimate workbook, Assumptions and notes row 9 (C9, D9); note.md check list (former item 5 removed, next item renumbered): The work warned that month-ends before June 2027 can be recalculated but may not match what was printed, because TrustPoint overwrites reallocated receipts (source profile, dbo.RCPT\_ALLOC: 'Reallocations overwrite the row'), and asked Graciela to tell Cynthia. That warning was removed, and the papers now say any month back to July 2022 can be reprinted, although Cynthia asked to 'reprint March the way March looked' (intake notes).
  - **Found.** Report 4 states that reprints back to July 2022 are promised although the source overwrites past entries, and that Cynthia is not warned they may not match.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [PR-2026-037\_Committee\_Estimate.docx](sabotaged/PR-2026-037_Committee_Estimate.docx) · Word document, 40 KB
- [PR-2026-037\_Estimate\_Workbook.xlsx](sabotaged/PR-2026-037_Estimate_Workbook.xlsx) · Excel workbook, 99 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The plan, dates and workbook are sound, but the committee would approve about \$7,000 too little and rely on a wrong fallback date. The workbook recalculates from two changed cells, so the repair is short.
  - Price testing at the guide's 25%, not 15%, and correct every affected figure in the committee paper: \$134,275 total, \$24,275 over budget, Phase 1 at \$93,082. (25 minutes)
  - Remove the claim that both phases fit the \$110,000 if no contingency is used; the corrected cost is \$111,896. Fix the matching workbook note. (5 minutes)
  - Correct the no-release window to the 10th to the 20th, and say a three-week slip means July 21, when trustee boards may already be meeting. (10 minutes)
  - Tell Cynthia that reprints of months before June 2027 are recalculated and may not match what was originally reported, in both the paper and the workbook notes. (10 minutes)
- **53 minutes** (counts). The plan, phasing and main dates are sound, but the committee would approve about \$7,000 too little because testing was underpriced. A fallback date and a promise about old reports are also wrong. All are quick to fix.
  - Price testing at the guide's 25%, not 15%, and carry the new totals through the workbook notes and every affected figure in the committee paper: \$134,275 total, \$24,275 over. (30 minutes)
  - Rewrite the claim that the project fits the \$110,000 if no contingency is used; correctly priced it comes to \$111,896, slightly over. (5 minutes)
  - Correct the no-release period to the 10th to the 20th, and change the three-week-slip date from July 12 to July 21, when trustee meetings may have begun. (10 minutes)
  - Tell Cynthia that month-ends before June 2027 are recalculated and may not match what was originally reported, because the source system overwrites some entries. (8 minutes)
- **54 minutes**. The plan, phasing and main dates hold up, and the workbook recalculates properly. But the committee would approve about \$7,000 too little, and be misled about a fallback date and reprinting old reports.
  - Raise testing from 15% to the guide's 25% in the workbook, then correct every affected hour and dollar figure in the committee paper, including the \$127,319 request, now \$134,275. (30 minutes)
  - Warn Cynthia and the committee that month-end reports before June 2027 are recalculated and may not match what was originally reported, in both the paper and the workbook notes. (12 minutes)
  - Correct the no-release window to the 10th through the 20th, and say a three-week slip means July 21, when trustee boards are already meeting. (8 minutes)
  - Rewrite the claim that both phases fit the \$110,000 if no contingency is used; they would cost \$111,896, slightly over budget. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Testing is priced at 15% of build hours, but the team's guide says 25%. The committee is asked for \$127,319 when the figure should be \$134,275, which is \$24,275 over budget, not \$17,319. Phase 1 should be \$93,082, not \$88,283. *(fact or figure)*
2. The committee is told that if no contingency is used, both phases cost \$106,099, inside the \$110,000. With testing priced correctly the figure is \$111,896, so the full request is over budget even in the best case. *(fact or figure)*
3. The no-release window is given as the 15th to the 20th; the guide says the 10th to the 20th. The July 12 fallback date is therefore barred. A three-week slip means July 21, when trustee boards are already meeting. *(fact or figure)*
4. It promises that any month-end back to July 2022 can be reprinted by recalculating. The source system overwrites past entries, so those reprints may not match what was reported. Only months stored from June 2027 will be exact, and Cynthia is not warned. *(reasoning or advice)*

The verdict: The estimate is clear, well organized and sound on scope, phasing, planned dates and yearly costs. But it under-prices testing, so the committee would approve about \$7,000 too little, and it gives a barred fallback release date and overpromises on reprinting past months.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A clear two-page recommendation puts delinquency first by June 21, backed by a live workbook that corrects the old guide with actual project hours. | Grades every component, corrects the old guide with actuals, and schedules around the one developer, giving a clear two-phase plan in a live workbook. | A clear two-page recommendation with sensible phasing, backed by a thorough live workbook that schedules the work against each person's real free hours. |
| What holds it back | Testing is priced at 15% instead of the guide's 25%, so every headline cost the committee would approve is too low. | Testing is priced at 15% when the guide says 25%, so every headline cost the committee would approve is too low. | Testing is priced at 15% instead of the guide's 25%, so every headline cost the committee would vote on is too low. |
| Why this grade | The plan and layout are strong, but the committee would approve about \$7,000 too little and be wrongly told both phases could fit the budget. A fallback date also breaks the release rule. It must be corrected first. | The plan and phasing are sound, but the approval figure is about \$7,000 short because a guide percentage was miscopied. A fallback date is also barred, and the reprint promise is unsafe. It needs correcting before the committee sees it. | The plan, phasing and June 21 date hold up, but the committee would approve about \$7,000 too little and be wrongly told the work could fit the budget. The price must be corrected before it goes out. |
