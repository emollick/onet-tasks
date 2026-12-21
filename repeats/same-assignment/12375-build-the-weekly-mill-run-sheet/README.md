# Build the weekly mill run sheet

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 12375 of [Crushing, Grinding, and Polishing Machine Setters, Operators, and Tenders](../../../jobs/51-production/51-9021.00-crushing-grinding-and-polishing-machine/README.md)

> **O\*NET task:** Read work orders to determine production specifications and information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/51-production/51-9021.00-crushing-grinding-and-polishing-machine/12375-everyday-build-the-weekly-mill-run-sheet/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Read fifteen flour-mill work orders and turn them into a week's run sheet with machine setups, a grain tempering sheet and a grain pull list. |
|:---|:---|
| Employer (invented) | Eckington Bread & Milling Co., Washington, DC |
| To hand over | Excel workbook with run sheet, temper sheet and grain pull list |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Collins <lcollins@eckingtonbread.com>  
> **To:** Andrew Oliver <aoliver@eckingtonbread.com>  
> **Date:** Thursday, April 9, 2026, 11:52 AM  
> **Subject:** mill run sheet for next week
>
> Andrew,
>
> Between meetings, so quick. Barbara released next week's mill work orders yesterday, 15 of them, all in the one PDF. I need you to read through them and turn them into the run sheet for the week of April 13.
>
> We're closed Thursday the 16th for Emancipation Day. The bakery still bakes Friday morning, so watch the ready-by times. Hector has Mill 1 all week. Hannah has Mill 2 but she's at gluten-free auditor training all day Wednesday, and nobody is covering for her. I'm not approving overtime.
>
> One Excel workbook, please, with three things in it:
>
> 1. Run sheet, by day and by mill, in running order. For each run: the work order number(s), product, bags and pounds, grain lot, pounds to pull, start and stop, full mill and sifter setup, the sieve spec they're checking against, lot code, and anything special off the work order. Leave them space to write in actuals.
> 2. Temper sheet for Hector: what goes in which bin, when, how much grain, how much water.
> 3. Grain pull list for Mark, by day and lot, with what's left in each lot after the week.
>
> It has to print on letter landscape and be readable standing at the mill. Hector and Hannah will run straight from it, so please don't make them go back to the work orders for settings.
>
> Attached: the work orders, the settings book, Mark's grain on hand, and MR-04. Mark wants to stage Monday's grain tomorrow afternoon, so I need this by 10 tomorrow morning.
>
> Thanks,  
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Grain\_On\_Hand\_2026-04-10.xlsx](inputs/Grain_On_Hand_2026-04-10.xlsx) · Excel workbook, 7 KB
- [MR-04\_Mill\_Room\_Scheduling\_and\_Setup.docx](inputs/MR-04_Mill_Room_Scheduling_and_Setup.docx) · Word document, 39 KB
- [Mill\_Settings\_Book.xlsx](inputs/Mill_Settings_Book.xlsx) · Excel workbook, 9 KB
- [Mill\_WOs\_wk\_2026-04-13.pdf](inputs/Mill_WOs_wk_2026-04-13.pdf) · PDF, 33 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mill\_Run\_Sheet\_wk\_2026-04-13.xlsx](output/Mill_Run_Sheet_wk_2026-04-13.xlsx) · Excel workbook, 36 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Lauren,
>
> The run sheet workbook for the week of April 13 is ready. All 15 work orders fit, every ready-by time is met, and there's no overtime. It prints on 17 letter landscape pages: a week overview, one page per run with write-in space, the temper sheet, and two pages for Mark.
>
> | | Mill 1, Hector | Mill 2, Hannah |
> |---|---|---|
> | Mon | Organic spelt, whole wheat (0431), cracked wheat. Done 12:30. | Yellow cornmeal. Done 10:45. |
> | Tue | Pastry flour, then high-extraction (0433 and 0440 together). Done 1:25. | White grits. Done 8:55. |
> | Wed | Bolted flour with the bran (0437 and 0444), medium rye, rye chops. Done 12:55. | Down |
> | Thu | Closed | Closed |
> | Fri | Organic pastry, whole wheat (0442). Done 12:05. | Buckwheat. Done 8:35. |
>
> **For Mark tomorrow afternoon**
> - **Mill 1:** 1,080 lb SPL-25-03-ORG, 2,830 lb HRS-25-07 and 560 lb HRW-25-11.
> - **Mill 2:** 1,070 lb YDC-25-10.
> - **Monday's temper bins:** 2,850 lb HRW-25-11 and 1,490 lb SWW-25-05, needed by 2:00 PM Monday.
>
> **Where the week is tight**
> - **Nothing tempered can run Friday.** Grain loaded Wednesday would be past the 24-hour limit. That's why the Brookland order (0440) runs Tuesday with 0433.
> - **Tuesday, Mill 1 has 35 minutes of slack,** and both runs are due Wednesday at 4:00 AM. I put cracked wheat on Monday to protect that. It costs one extra 40 lb flush.
> - **Tuesday's temper bin must be loaded by 2:30 PM.** Wednesday's bolted flour starts at exactly the 16-hour minimum rest.
>
> **Please line up**
> - **Quality:**
>   - Release the cornmeal by end of day Tuesday.
>   - Release the grits by end of day Wednesday; they ship Friday at 9:00 AM.
>   - Release the buckwheat before the crew leaves Friday.
>   - Have the COA for 0440 ready by Friday at 9:00 AM.
>   - Check finished moisture on the bolted flour and bran. We temper to 15.0% and the work orders cap both at 14.5%.
> - **Packaging:** Fill the 5 lb grits bags Tuesday 8:55 to 10:55 AM, and the organic pastry bags Friday 7:40 to 9:40 AM.
>
> **What I assumed**
> - Water is figured at 8.34 lb per gallon from Mark's April 8 moisture readings. The temper sheet shows how to adjust if Hector retests.
> - Mark stages the rest of the week's mill grain the afternoon before. Friday's gets staged Wednesday because of the holiday.
>
> The workbook is `output/Mill_Run_Sheet_wk_2026-04-13.xlsx`.
>
> Andrew

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 15 orders are scheduled on time and within hours. Grain, water, run times, machine settings and lot codes match the source documents when recalculated, and every page prints clearly on letter landscape.
- **Nothing** (counts). All 15 orders are scheduled on time, within hours and with the right grain. I recalculated weights, run times, water and stock left, and they match. Each run prints on one clear page with settings and write-in space.
- **Nothing**. All 15 orders are scheduled in time, around the holiday and Hannah's absence. Grain, water, times, settings and lot codes match the source documents when recalculated, and the pages print large and clear enough to run from.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook can be used as it stands. All 15 orders fit around the holiday, the training day and the no-overtime rule, and the settings, grain weights, water and leftover stock all check out. It prints clearly, one page per run.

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
| What it does best | Gives each run its own large-print page with settings, sieve limits, lot, times and timed write-in boxes, so operators never need the work orders. | Every run gets one large-type page with correct grain lot, weight, times, settings, sieve limits and timed spaces for actual readings. | Each run gets one large-print page with correct settings, weights, times, limits and timed check boxes, so operators never need the work orders. |
| What holds it back | Wednesday's bolted flour flush falls before 6:30, slightly short of the 16-hour rest, and the sheet never flags that to anyone. | Run weights and times are typed in without showing the calculation, and the operators must handle a 17-page printout. | Seventeen printed pages is a lot of paper, and tight points such as the zero-slack Wednesday start are not summarised for Lauren. |
| Why this grade | All 15 orders are scheduled on time around the holiday and Hannah's absence, with correct grain lots, weights, water and settings. It prints cleanly and can go straight to the mill floor; most professionals would leave more slips. | The schedule, grain lots, weights, water and lot codes I checked all follow the plant's rules, including the closure and training day. Operators can work straight from the pages, which most professionals would not lay out this well. | I recalculated the grain weights, run times and water amounts and they hold. The schedule respects the closure, training day, organic and resting rules, and the pages print clearly enough to run from directly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pull weights for all 13 runs reworked from order lb, yield and flush, rounded up to 10 lb: all match (1,080 / 2,830 / 560 / 1,070 / 1,490 / 2,850 / 730 / 2,780 / 970 / 410 / 830 / 3,550 / 390)
- Run times, changeovers, and start and stop times reworked from feed rates and MR-04: all match, and all stones stop before 2:00 PM
- Ready-by and mill-no-earlier-than dates, Thursday closure, Mill 2 down Wednesday, and two-hour packaging time for 5 lb bags: all met
- Grain lots checked for oldest released lot meeting protein, falling number, organic and GF needs and covering the whole run: all correct, including HRS-25-09 for 26-0437 and 26-0442
- Run order checked (organic first, sifted before whole, wheat before rye, flour before cracked): correct
- Gap, rpm, feed, decks and max stock temp compared with the settings book for every setup code: all match, and the retired HE-80 is not used
- Sieve spec, finished moisture, bags, pounds, item numbers, delivery points and special notes compared with all 15 work orders: all match
- Temper water recalculated: 10.0, 4.8 and 12.5 gal; bin capacity, 16 h and 10 h rest, and 24 h limit all met
- Lot codes (days 103, 104, 105, 107) and best-by dates (10/11/2026 and 8/15/2026) recalculated: correct
- Bran expected from 26-0437: 12% of 2,740 lb is about 329 lb, which covers the 250 lb order
- Pull list formulas, day totals and lot balances traced and recalculated: correct, total left 40,710 lb
- Printed to PDF: 17 letter landscape pages, one run per page, no clipped or overlapping text, and write-in space present

Inspector 2:

- Worked out pounds to pull and run minutes for all 13 runs from order lb, yield, flush and feed rate (MR-04 rounding): every figure matches the sheet
- Built the schedule myself from ready-by times, the no-earlier-than dates, the Thursday closure, Hannah out Wednesday, and the 6:30 AM to 2:00 PM stone window: all 15 work orders are covered, on time, with no overtime
- Checked run order and changeovers (organic first, sifted before whole, wheat before rye, flour before cracked; 30 min or 10 min; flush 40, 20 or none): correct
- Checked lot choice against protein, falling number, organic, GF and release status, and the oldest-lot-that-covers-the-run rule: correct, including HRS-25-09 for 26-0437 and 26-0442
- Compared gap, rpm, feed, decks and max stock temp on every run page with the settings book: all match current codes
- Compared sieve specs, finished moisture, bags, delivery points, ready-by times and special notes with the 15 work orders: all match, including 26-0433 Rev B at 1,800 lb
- Recalculated temper water: 9.99, 4.75 and 12.55 gal against 10.0, 4.8 and 12.5 on the sheet. Bin loads are under 3,000 lb, the 16 h, 10 h and 24 h rest limits are met, and the per-0.1% adjustments are right
- Checked lot codes (Apr 13 = day 103) and best-by dates (10/11/2026 and 8/15/2026): correct
- Checked bran for 26-0444: 12% of 2,740 lb is about 329 lb, which covers the 250 lb order
- Traced the pull list links, SUMIF ranges, day totals and lot balances: they tie out to 19,540 lb pulled and 40,710 lb left
- Printed the workbook to PDF: 17 letter-landscape pages, one run per page, with nothing clipped or overlapping and space for actuals

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 15 work orders become 13 mill runs: 26-0433 and 26-0440 share one HE-85 run (1,800 + 500 = 2,300 lb, bagged and tagged separately), and 26-0444 bran is bagged off the top deck of 26-0437 (2,740 lb x 12% = about 329 lb available against 250 lb ordered).
   - The work **agrees**
2. Tempered sifted flour can only be milled Tue 4/14 and Wed 4/15: no crew Sunday or the Thursday holiday to load bins, and grain must be milled within 24 h. Tue: 26-0434 pastry 6:30-8:35, then 26-0433/0440 9:05-1:25. Wed: 26-0437 6:30-10:45.
   - The work **agrees**
3. Mill 1 workable plan: Mon 26-0432 organic spelt 6:30-7:55, 26-0431 8:25-11:35, 26-0436 12:05-12:30; Tue as above; Wed 26-0437, 26-0438 rye 11:15-12:25, 26-0439 chops 12:35-12:55; Fri 26-0443 organic 6:30-7:40, 26-0442 8:10-12:05. All stop by 2:00 PM. Cracked wheat could instead follow HE-85 on Tue (stops exactly 2:00 PM), which also leaves room for the rye on Mon.
   - The work **agrees**
4. Mill 2 (no operator Wed): 26-0441 grits and 26-0435 cornmeal must run Mon or Tue, on one day or split; grits cannot wait for Fri because the run ends 8:55 and packaging needs 2 h before the 9:00 AM ready-by. 26-0445 buckwheat must run Fri 4/17 (not before 4/15), 6:30-8:35.
   - The work **agrees**
5. Grain pulls (order / yield + flush, rounded up to 10 lb): 0432 1,080; 0431 2,830; 0436 560; 0434 1,490; 0433/0440 2,850; 0437 2,780; 0438 970; 0439 410 (no flush, same grain); 0443 830; 0442 3,550; 0441 730; 0435 1,070; 0445 390. Moving a run so its flush changes alters these slightly.
   - The work **agrees**
6. Temper: load Mon 4/13 2:00-2:30 PM, SWW-25-05 1,490 lb from 11.2 to 13.5% = 39.6 lb water, 4.7 to 4.8 gal (4.75); HRW-25-11 2,850 lb from 12.0 to 14.5% = 83.3 lb, 10.0 gal, in the other bin. Load Tue 4/14, HRS-25-09 2,780 lb from 11.8 to 15.0% = 104.7 lb, 12.5 to 12.6 gal. Water = lb x (target - current)/(100 - target), 8.34 lb/gal.
   - The work **agrees**
7. Lots and balances: 0431 uses HRS-25-07 (2,370 lb left); 0437 (needs 14.0% protein) and 0442 (07 no longer covers it) use HRS-25-09 (8,270 left); both hard red winter runs use HRW-25-11 (690 left); SWW-25-05 4,810; SWW-25-06-ORG 2,320; SPL-25-03-ORG 1,620; RYE-25-08 3,020; YDC-25-10 2,730; WDC-25-12 1,220; BWG-26-01 710. Tempered grain is pulled the day before milling.
   - The work **agrees**
8. Lot codes use day-of-year 103 (Mon), 104 (Tue), 105 (Wed), 107 (Fri), e.g. HE-85 = M1-26104-2. Retail best-by dates: 26-0443 milled 4/17 = 8/15/2026; 26-0441 milled 4/13 = 10/10/2026 (10/11 if milled 4/14).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
