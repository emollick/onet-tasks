# Check a drill jig tool drawing: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-3027.00-mechanical-engineering-technologists-and/1483-everyday-check-a-drill-jig-tool-drawing/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-3027.00-mechanical-engineering-technologists-and/1483-everyday-check-a-drill-jig-tool-drawing/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [T-26118\_REVA\_CHECK\_PRINT.pdf](output/T-26118_REVA_CHECK_PRINT.pdf) · PDF, 744 KB
- [TDC-7\_T-26118\_check\_record.xlsx](output/TDC-7_T-26118_check_record.xlsx) · Excel workbook, 18 KB

## The covering note the AI wrote with it

Wanda, T-26118 Rev A comes back **RETURN FOR REVISION**. Please ask Otis to hold off, because a tool built from this drawing would scrap plates. The check record and the marked check print are ready for William Davis.

The record has 60 lines: 46 good, 2 comments and 12 to correct. Those 12 lines cover 11 problems:

| Item | What's wrong | What it should be |
|---|---|---|
| 3 | A3 is .0625 off in the DXF; the hole table is right | Move the geometry to Y -2.7500 |
| 6 | B2 is at X 2.7350 in both the table and the DXF | X 2.3750 per D-41207 Rev D |
| 7, 8 | C1 and C2 are called out to three places, which allows ±.005 | Four places, to hold our .001 |
| 24 | A1-A4 bushing holes are .0010 small, so the press is too tight | 1.3765/1.3760 |
| 28 | The plug reaches only .375 into the bore; the TDS wants .50 min | Plug 1.125 long below the shoulder, not .875 |
| 31 | The diamond pin is turned 90° the wrong way | Lands square to the line from D1 to E1 |
| 39 | B bushings are ordered with a .5156 bore; a 17/32 drill won't go in | P-56-16-.5312 |
| 43 | Plug hardness is 48-52 HRC | 58-62 HRC |
| 45 | Rest button shank length is missing, so it can't be bought from the B/M | Shank .50 to .58 long |
| 46 | Handle size and tapped depth are missing, the screw spec is wrong, and the screws have no balloon | .50 x 1.50 x 4.50, tapped .75 deep min; ASTM A574 screws; add balloon 9 |
| 56 | The stamping note leaves out the drill sizes | 25/32, 17/32 and 5/16 beside the bushings |

The diamond pin is the easiest to miss. As drawn, some good plates won't load, and clearances and tool tolerances alone could put an A hole about .016 out against ±.010. Turned the right way, that drops to about .008.

**One for you and Diane:** those two figures assume E1 is exactly on location in the plate. With E1 at its ±.003 limits, add about .005. The corrected jig could then put an A hole about .013 out at the very worst, before drill runout. That comes from the part tolerance and our TDS, not William's drawing, so I haven't asked him to change anything for it. Turning the pin is still right. If ±.010 has to hold at every extreme, the E1 tolerance or the TDS needs another look.

**Otis's stock:** the jig plate callout isn't changing. His bar is usable if it's 4140 prehard at 28-32 HRC, 1.00 thick, and will make 14.50 x 9.00. I only checked the drawing, not the bar. Nothing should be bored or ordered until Rev B has been rechecked; the record lists what to look at again.

**Before you send it:**
- **Date:** I dated both files 11/12/2026, the day they're due. Change it if they're signed another day.
- **Plug length:** 1.125 is my pick. Anything from 1.01 to 1.37 meets the TDS.
- **Supervisor review:** I left this blank for you.

The record is set to print on 11x17.

Files are in /work/output:
- TDC-7_T-26118_check_record.xlsx
- T-26118_REVA_CHECK_PRINT.pdf
