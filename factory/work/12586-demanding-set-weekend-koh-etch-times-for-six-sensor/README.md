# Set weekend KOH etch times for six sensor lots: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/12586-demanding-set-weekend-koh-etch-times-for-six-sensor/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/51-production/51-9141.00-semiconductor-processing-technicians/12586-demanding-set-weekend-koh-etch-times-for-six-sensor/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [F-417\_run\_sheets\_weekend\_WK43.docx](output/F-417_run_sheets_weekend_WK43.docx) · Word document, 69 KB
- [KOH\_etch\_calc\_WK43.xlsx](output/KOH_etch_calc_WK43.xlsx) · Excel workbook, 131 KB
- [Note\_to\_Rosemary\_weekend\_KOH.docx](output/Note_to_Rosemary_weekend_KOH.docx) · Word document, 38 KB

## The covering note the AI wrote with it

Rosemary,

The workbook, Floyd's run sheets and your one-page note are done. Plan on **108 wafers from five lots** at dicing Monday, not 136 from six.

| Order | Going to dicing | Needed |
|---|---|---|
| Lakeshore (0379) | 23 | 20 |
| Portage Valley (0386 and 0387) | 42 | 40 |
| P15 stock (0381 and 0384) | 43 | 40 |

These are counts before Op 130. Nobody can measure the diaphragm on nights, so pass or fail is not known until Metrology inspects.

**I need five things from you before noon Friday**
1. **K2 on the Facilities board at 60 C.** I have not done that. K1 stays at 80. If K2 is missed, Lakeshore starts Saturday and is only dry Monday about 03:00.
2. **A signature.** "Set by" is blank on all five run sheets. Please sign, or name who does, before they go to Floyd.
3. **A relief person for Floyd.** Two people must be in the bay on Friday from 18:30 to 04:45 without a gap, and there are only two on the shift.
4. **Two requests to Olga.**
   - Saturday, days: someone to measure the back oxide on 0379.
   - Sunday, days: someone for Op 130. Otherwise it is 108 wafers in the 90 minutes before dicing, with the strip still to do.
5. **Hold or run Lakeshore if that oxide reads below 0.70 um.** Tick it on WK43-5 (page 13). I suggest hold. With no tick Floyd holds, and then there is no Lakeshore on Monday. If nobody measures, he goes on as planned.

**What you need to know**
- **Lakeshore is planned, not safe to confirm.** Please have Helen wait for Op 130 before she promises it.
  - Its oxide mask would not survive 80 C, so it runs at 60 C over Friday and Saturday nights. I expect about 0.24 um of the 1.65 um mask to be left.
  - That rests on one test coupon and a published figure. If the oxide goes about 18% faster than I assumed, the mask is gone, possibly on the whole lot.
  - The front coat is also an unknown. This lot gets about 16.5 hours in KOH, and the longest run in the log is about 5. Floyd checks the coat before each step and holds any wafer where it lifts.
- **0390 cannot run.** On the 425 um wafers, reaching the right thickness leaves the diaphragm about 965 um wide, and Rev D needs 980. More time does not fix it. Hold all 24 for Sanjay on Tuesday.
- **Four more wafers are held.** 0381-06, 0381-21, 0384-11 and 0387-08 are too uneven for all nine sites to pass.
- **Each boat goes in more than once.** One timed run scatters by about 3 um, and Rev D allows 2.5 on P15. Floyd etches short, measures, and reads the last time from a table. If a finished boat still reads short, its sheet gives one more short dip, by Sunday night at the latest.
- **Sunday has little room.** If 0381 misses its Saturday start, 0384 does not run and the stock order gets 22 wafers, not 43.

**For Betty and Paul**
- K2 read 0.9 C high from 08/05 to 10/14, so I kept those runs out of the rate and used them only as a check.
- My assumptions are on the Summary and Inputs sheets. The main one is that a boat loses the same 2.5 minutes each time it goes back in. The first boat tests that before any P15 wafer depends on it.
- The limits for the extra dip on a short boat are my judgment. They are on Inputs from row 52, and the times are on Tables from row 60.
- The steps for using the workbook on another weekend are at the bottom of the Summary sheet.
- I made up the run numbers, WK43-1 to WK43-5. Change them if you use another system.

Files are in output/:
- KOH_etch_calc_WK43.xlsx
- F-417_run_sheets_weekend_WK43.docx
- Note_to_Rosemary_weekend_KOH.docx
