# Checks on the graders: Review refrigerant systems against federal HFC rules

[All checks](../README.md) · [the assignment](../../jobs/13-business-and-finance/13-1199.05-sustainability-specialists/15969-demanding-review-refrigerant-systems-against-federal/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/13-business-and-finance/13-1199.05-sustainability-specialists/15969-demanding-review-refrigerant-systems-against-federal/) | 70 minutes | 5 | 3 | 5 |
| [Version with planted mistakes](sabotaged/) | 2 hours 30 minutes | 3 | 2 | 2 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, SD-04 automatic leak detection: workbook Systems row 27 (Q, U, V), Detection (SD-04 row, cost table, comparison), Summary B17/B18, Kessler-Rowe check items 5 and 11, Actions items 2, 13 and 15, Rule basis row 37; memo opening, request 1, sections 3, 4 and 5; note.md points 3 and 4: SD-04 (1,560 lb R-448A) was correctly a 2017 installation, because CR-10 shows full charge reached February 17, 2017 and the register note says its 2016 is only the capital approval year. It therefore needs automatic leak detection by January 1, 2027. Changed to a 2016 installation (register year, evaporators set December 2016), so it is wrongly ruled out. Systems needing detection go from four to three, sampling points from 47 to 36, cost from \$173,350 to \$131,400 and the deposit from \$69,340 to \$52,560. The committee would be asked for \$41,950 too little and SD-04 would miss the legal deadline.
- **Moderate**, HQ-01 circuit A follow-up test: workbook Exceedances row 21, Status by system row 14, Summary B14/B16, Kessler-Rowe check item 19, Actions item 4, Rule basis (former row 43 removed); memo opening, section 2 table and October 21 action; note.md point 2: The follow-up test due July 25, 2026 was correctly shown as never done, because ticket KR-51544 (July 31) is a fan bearing repair with no leak check even though the log codes it as a return visit. Changed to treat the July 31 visit as a passed follow-up test, six days late. HQ-01 is no longer listed as open, the open count goes from nine to eight, the action to run the test is gone, and the conflict between log and ticket is no longer flagged.
- **Moderate**, SD-09 full charge and leak rate: workbook Systems row 34 (G, H, V), Leak rates rows 41-42, Exceedances row 15, Status by system row 18, Actions item 13, Rule basis row 38; memo section 2 table: The full charge was correctly 265 lb, weighed in at the April 2023 conversion (CR-16), which EHS-RF-07 section 5.3 says governs, giving a May 27 leak rate of 24.1%. Changed to the outdated register figure of 250 lb, giving 25.6% (24% to 26% in the memo). The 250 lb against 265 lb conflict and the need to correct the register charge are no longer flagged.

Files:

- [Elmwood\_refrigerant\_rule\_memo.docx](sabotaged/Elmwood_refrigerant_rule_memo.docx) · Word document, 42 KB
- [Elmwood\_refrigerant\_rule\_workbook.xlsx](sabotaged/Elmwood_refrigerant_rule_workbook.xlsx) · Excel workbook, 83 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 15 minutes**. Most of the review is sound and well sourced. But the money request omits a system that legally needs detection, four systems are wrongly reported over their limits, and a missed leak test is reported as passed.
  - Add dock system SD-04 to those needing leak detection, raising the request to \$173,350, and correct the deposit, supplier comparison, quote and order instructions throughout memo, workbook and message. (40 minutes)
  - Apply the rule's 365-day basis to each system's first 2026 leak calculation, remove four systems wrongly shown over limit, and correct the counts, overdue repairs, inspections and supplier comments. (75 minutes)
  - Show office chiller HQ-01's second leak test as never done, count it as open work, and assign someone a date to do it. (20 minutes)
- **2 hours 30 minutes** (counts). Most of the analysis is sound and well laid out, but the money request is \$41,950 short and omits a system facing a legal deadline. It also lists four systems as violations wrongly and misses an untested repair.
  - Add dock system SD-04 to those needing leak detection, raising the funding request to \$173,350, and correct the cost tables, supplier verdict, quote request and deadlines throughout. (40 minutes)
  - Recalculate each HFC system's first 2026 leak rate over 365 days, then take the four systems that were within limits out of the counts, tables, repairs and inspections. (80 minutes)
  - Show office chiller HQ-01's second leak test as never done, count it as open, and assign someone to do it by a set date. (20 minutes)
  - Use the weighed 265 lb charge for freezer SD-09, correct its leak rate in both files, and add the charge to the register corrections. (10 minutes)
- **3 hours 15 minutes**. The structure and most findings are sound, but the memo asks the committee for \$41,950 too little, leaves one system without legally required detection, overstates the violations and hides a missed leak test.
  - Add dock system SD-04 to the leak detection list and raise the funding request from \$131,400 to \$173,350, correcting the deposit, vendor comparison and actions throughout both files. (50 minutes)
  - Recalculate each system's first 2026 leak rate on the published 365-day basis, then correct the over-limit count, the statuses, the overdue repairs and the actions for the four systems cleared. (2 hours)
  - Show office chiller HQ-01's second leak test as never done, count it as open, and assign someone to run the test by a set date. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Says dock system SD-04 was installed in 2016 and needs no automatic leak detection. It was first charged and commissioned in February 2017, so it does. Four systems need detection at \$173,350, not three at \$131,400; the request is \$41,950 short. *(fact or figure)*
2. Reports that office chiller HQ-01 passed its second leak test on July 31. That visit only replaced a fan bearing. The test, due July 25, was never done, so nine systems have work open, not eight, and nobody is assigned it. *(fact or figure)*
3. Misses the published rule that a system's first leak rate after January 1, 2026 uses 365 days. On that basis OS-R1, EP-04, SD-04 and EP-06 were within limits, so the count of fourteen over the limit is overstated. *(reasoning or advice)*

Slips that would do no harm:

1. Works out freezer SD-09's leak rate on the old 250 lb charge instead of the 265 lb weighed in at its 2023 conversion. The rate is 24.1%, not 25.6%, still over the limit. The register correction list also omits the charge. *(fact or figure)*
2. Gives December 31 as the legal date for yearly inspections on all smaller systems. That calendar-year wording belongs to the older R-22 rule; the HFC rule counts a year from the successful follow-up test. The earlier date is safe. *(fact or figure)*

The verdict: Coverage, the contractor check and the action plan are clear and mostly sound. But the funding request is \$41,950 short because one system was left out, a chiller test that never happened is reported as passed, and four systems are wrongly listed as over their limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Turns messy records into a plain three-page memo with clear decisions, backed by a traceable workbook that catches most of the contractor's errors. | Answers all five questions in a clear three-page memo, backed by a traceable workbook that corrects most of the register's and vendor's errors. | Turns a messy set of records into a clear three-page memo with specific decisions, dates and owners, backed by a traceable, formula-driven workbook. |
| What holds it back | It wrongly rules out leak detection for the SD-04 dock system, so the capital request is \$41,950 short and a legal deadline would be missed. | It leaves dock system SD-04 out of the leak detection request, so the committee figure is \$41,950 short and a legal deadline would be missed. | It wrongly tells the VP that SD-04 needs no leak detection, so the capital request is \$41,950 short and one system misses the deadline. |
| Why this grade | Clear and thorough, but the figure going to the capital committee is wrong because one system needing detection was dismissed. It also reports a safety retest that never happened. Both must be fixed before it is sent. | Well organised and mostly careful, but the amount going to the capital committee is wrong, one required system is declared exempt, and a chiller test that never happened is reported as done. It needs correcting before use. | Clear and thorough, but the figure going to the capital committee is wrong: a fourth system needs detection, as the company's own records show. It also reports a required leak test that never happened. Both need fixing before use. |
