# Predict river salinity at an industrial intake: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-2021.00-atmospheric-and-space-scientists/19759-demanding-predict-river-salinity-at-an-industrial/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-2021.00-atmospheric-and-space-scientists/19759-demanding-predict-river-salinity-at-an-industrial/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [outlook\_26-11.docx](output/outlook_26-11.docx) · Word document, 176 KB
- [outlook\_26-11.xlsx](output/outlook_26-11.xlsx) · Excel workbook, 993 KB

## The covering note the AI wrote with it

I've prepared Outlook 26-11 for Mr. Graham (three pages) and the workbook behind it for Ms. Hughes.

**What it tells him**
- **Fill the basin to 48 MG now.** Monday night's front should put the river below +0.2 ft for about 27 hours on 20 and 21 October. At 34 MG there is about a 3 in 10 chance of running dry. Filled, the risk is under 1 in 100 counted hour by hour, or about 1 in 5 on Schedule B's whole-day count.
- **Plan to give the county notice by noon Thursday 22 October, for delivery on the 27th.** Nineteen of 31 ensemble runs bring a Gulf low ashore west of Mobile. That would put the upper gate over the limit for about three days, 28 to 30 October, and a full basin covers two. Friday noon is the last useful notice.
- **Sample the upper gate tap.** He samples through Monday night, then from 26 October until you send a written all-clear.
- **Rain is more likely than not, but would come too late.** The ensemble averages about 2 inches for 26 to 29 October, with a wide spread. It would not reach the intake until about 1 to 3 November. It would freshen the upper gate but not clear the lower one.

**Before you send it**
1. **Are you content with 9 western runs as Thursday's test for buying the block?** The purchase is final and costs $180,000. It also uses the Board's only block until 1 October 2027, and without rain salt is still rising on 6 November. My break-even leaves that out.
   - On the whole-day count the block pays from about 9 runs.
   - Hour by hour, which is nearer to actual credits, it needs about 15 to 18, so today's 19 clears it only narrowly. At 9 runs it saves about $100,000.
   - I kept 9 as insurance against uncapped credits, and the outlook tells him all of this. If you would rather keep the block for later, raise Thursday's test to 15 or more and Friday's to 17.
2. **It commits you to an update by 09:00 Thursday, and to another by 09:00 Friday if he has not given notice.** If he has not heard from you by 11:00 on Thursday, he is told to give it. On Friday, silence means Thursday's advice stands. Friday's test is 11 runs, because delivery a day later prevents less shortfall.
3. **It is dated Saturday, as he was promised.** Filling starts the midnight after he receives it, so sending it tonight fills the basin by 18:00 Sunday instead of Monday. The chance of running short barely changes. On the whole-day count the expected shortfall falls from 3.8 to 2.6 MG; hour by hour it makes no real difference. To send it tonight, make these changes:
   - Issue line: Friday 16 October.
   - First action row: "On receipt, Friday 16 October", "Start at 00:00 Saturday" and "ends about 18:00 Sunday".
   - Day-by-day table: Saturday "Upper gate, filling", 42; Sunday "Upper gate, filling", 48; Monday "Upper gate", 48.
   - Workbook: set Storage B5 to 17 October 2026, and the Outlook and Storage sheets follow. The charts need no change.
4. **It corrects Outlook 26-10 on two points.** That outlook said a strong front should clear the lower gate and that soaking rain would soon end the season. The record does not support either at this river flow.
5. **The upper gate sonde reads about 14% low.** It was last cleaned on 24 September. I worked from the lower sonde instead. A cleaning before Monday would help, as the visit is booked for the 22nd.
6. **No forecaster is named.** The "From" line says only "Carver Bluff desk".

**Where it is weakest**
- The late October chances are rough. Only one past event, in October 2023, put salt over the limit at the upper gate's depth, and that was before the gate was built.
- The file held no winds for the individual ensemble runs, so I rebuilt them from the storm tracks. Their average is within about 2 knots of the supplied mean overall, but 5.5 knots out on 28 October, with too much south wind. The western salt figures may therefore lean high: removing the difference lowers the typical peak from about 730 to 610 mg/L. It also accounts for the upper end of the 15 to 18 run break-even.
- The check against past seasons used observed winds, so it tests the method, not the weather forecast.

**For Ms. Hughes's review:** the probabilities, ranges and expected shortfalls are fixed values from a Python simulation and do not recalculate. The Code sheet holds a script that repeats the simulation. The Rerun sheet compares the two, and the daily chances of passing the limit agree within 3 percentage points. It also shows how the break-even moves with a later delivery and with the wind difference removed. The past-season forecasts are also fixed values, and the script does not cover them.

Files are in output/:
- outlook_26-11.docx
- outlook_26-11.xlsx
