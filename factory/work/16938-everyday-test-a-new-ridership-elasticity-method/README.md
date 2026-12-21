# Test a new ridership elasticity method: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-3099.01-transportation-planners/16938-everyday-test-a-new-ridership-elasticity-method/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-3099.01-transportation-planners/16938-everyday-test-a-new-ridership-elasticity-method/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [SP-07\_elasticity\_test.xlsx](output/SP-07_elasticity_test.xlsx) · Excel workbook, 155 KB
- [SP-07\_technical\_note.docx](output/SP-07_technical_note.docx) · Word document, 99 KB

## The covering note the AI wrote with it

Julia,

The test is done. The workbook and the note to Curtis (three pages) are attached.

**Result: replace Section 4, using three headway groups (Candidate 2).** It met every criterion. The single value (Candidate 1) failed two: it beat SP-07 by 1.8 points where 2.0 were needed, and it did worse than SP-07 on routes over 40 minutes.

| 13 test cases | SP-07 | One value | Three groups |
|---|---|---|---|
| Average error | 6.6% | 4.8% | **2.7%** |
| Bias | +5.7% | −0.1% | **+0.9%** |

Of the 68 log entries, 36 were usable: 23 to set the values and 13 to test them.

**August forecasts, checked by hand**

| Route | Base | SP-07 | New |
|---|---|---|---|
| 30 | 2,100 | 2,360 | **2,240** |
| 34 | 2,515 | 2,830 | **2,690** |
| 42 | 610 | 760 | **700** |
| 16 | 1,318 | 1,150 | **1,190** |
| 51 | 400 | 500 | **500** |
| 60 | 812 | 1,020 | **1,010** |

**Before these go in the board package and Title VI file**
1. **Routes 30 and 34 are uncertain either way.** The new method gives both a 6.8% gain. Routes 1 and 22 made the same step from 15 minutes and gained more, 13.0% and 9.6%. But Routes 30 and 34 responded weakly to their own last increases, which started from 20 minutes. That evidence puts Route 30 between about 2,190 and 2,320, and Route 34 between about 2,630 and 2,780. I kept the plan's numbers. Please mark both as uncertain in the board package and Title VI file.
2. **Gerald Smith approves SP-07.** The new method needs his sign-off as Rev. 3 before we use it for August.
3. **Earlier SP-07 figures may be in circulation.** Please check whether any went into the Route 34 grant application or to Council District 7 for Route 51.

**Are three groups worth having?** Yes, over one value. Nearly all the gain comes from separating routes over 40 minutes, though. The split at 20 minutes is not proven.

**The one plan rule I think is wrong** is the low and high range. Plus or minus 2.7% is the average miss, not a limit, and 4 of the 13 tests missed by more. I left it as written.

**Choices I made**
- The new values carry three decimals, so a hand calculation matches the calculator.
- The replacement wording also covers SP-07 Section 5, because its example uses +0.50.
- The wording also has a paragraph on limits (4.7). It says to mark an estimate as uncertain if the route already runs every 15 minutes or better, or if the change is outside the range of our cases. The calculator's CHECK column flags the same things.
- The Side checks tab is outside the plan and feeds nothing.

Kai

Files are in output/:
- SP-07_elasticity_test.xlsx
- SP-07_technical_note.docx
