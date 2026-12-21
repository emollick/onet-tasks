Virginia,

The problem report (Word) and the violation workbook (Excel) are done. Nobody should act on run 4471, and 6.4.3 should not go in as Chidi describes it.

**The run.** Of its 34 rows, 15 are right, 2 are real violations with the wrong start and minutes, and 17 should come off. It also missed 13 real violations, so the correct list has 30 rows. Seven faults in the calculation explain every difference. When I applied those faults to the log events, I got all 34 rows of the run back exactly. Five more problems are in the letters and screens.

**6.4.3.** It would give 31 rows, of which 13 are right.
- **Joliet change:** this is right, but on its own it puts false break violations on two more drivers, 3089 and 3160. It has to go in with the break fix.
- **Break change:** this does nothing, because 6.4.2 already counts on-duty time.
- **15-minute cutoff:** this hides three real violations.

**The twelve letters**

| Action | Drivers |
|---|---|
| Send as printed | 1093, 3316 |
| Correct and reissue | 1012, 1184, 1342, 1733, 2344, 3140 |
| Withdraw | 2155, 2409, 3108, and 1205 if Kimberly accepts his adverse driving claim |

**For Kimberly to decide or confirm**
- **Adverse driving claims:** I counted all five as accepted, as the spec says. Driver 1578's looks doubtful, because the remark says the backup was usual and expected. The workbook shows which rows change if she disallows any of them.
- **Office edits:** five are still waiting for the driver to accept, and I left them out. If 1237 and 2126 accept theirs, three rows come off the list.
- **Restart rule:** the fault behind 2409 is in the spec, not the code. Safety needs to approve the change before Chidi can fix it.
- **Suspensions:** the folder doesn't say which two drivers are one step away. She should check those two against the letter table first.
- **Regulation text:** Part 395 was not in the folder, so I worked from my knowledge of the current rule. Safety should confirm the paragraphs listed in section 7 of the report before any letter goes out.

I had no source code, so the "where to look" notes for developers are inferred from the release notes. Rows numbered 4471-A01 to A13 are my numbers and are not in RoadLedger.

Files are in output/:
- Run_4471_Problem_Report.docx
- Run_4471_Violation_Workbook.xlsx
