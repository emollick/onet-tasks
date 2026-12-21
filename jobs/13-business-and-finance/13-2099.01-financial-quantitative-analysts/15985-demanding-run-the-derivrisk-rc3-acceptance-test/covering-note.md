Maxine,

I have finished the RC3 acceptance test. The report is four pages, and the workbook has the detail you asked for.

**Two funds need your attention today, before the board meets:**
- **Managed Futures Strategy was over its value-at-risk limit on September 30, at 15.55% against 15%.** RC3 (13.40%) and Corvid (12.55%) both show it within the limit. Please recalculate it on current positions and for each day since September 30. Silvia and counsel need to decide when the Form N-RN deadlines started.
- **Core Bond was at 11.09% against its 10% derivatives limit, if Rule 18f-4 is applied.** The specification gives 8.71%, but it leaves out a credit hedge that the rule does not allow to be left out.

**My recommendations for the board**
- **Can we rely on DerivRisk?** No, not RC3, for any fund. I found eight defects, all Severity 1.
- **Which parts, and from when?** None of the five modules is accepted. The earliest date is January 5, 2027, for all five together, if the corrected release passes its retest and parallel running.
- **What about Corvid?** Extend it for three months, to February 28, 2027, for USD 124,500. One month falls one business day short. Two months covers the plan but not a failed retest. Corvid must receive written notice by Friday, October 30, the day after the board meets. Corvid uses only one year of history, so check its figures daily against an independent calculation.

**Also due October 30:** decisions on the change requests. Three are needed because the requirements themselves fall short of the rule.

**Please check or confirm:**
1. What did Equity Premium hold from September 2 to 9? RC3 shows a breach that may be false, and its Form N-RN alert on September 9 was not due.
2. Did Danielle have authority to approve change requests CR-06 and CR-07? I treated both as approved.
3. Will counsel confirm the points on Rule 18f-4 and Form N-RN? Their text was not in the folder, so I relied on my own knowledge.

I graded the holiday-counting defect (DEF-06) Severity 1 because, without the code, I can't rule out a missed alert. Olga may be able to show it is Severity 2, but Module B would still not be accepted.

Edward

Files are in output/:
- DerivRisk_RC3_Acceptance_Report.docx
- DerivRisk_RC3_Acceptance_Workbook.xlsx
