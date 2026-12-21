# Forecast summer conference crew and stock

[All jobs](../../../README.md) › [Cleaning and grounds](../../README.md) › [First-Line Supervisors of Housekeeping and Janitorial Workers](../README.md) › everyday assignment for O\*NET task 9523

> **O\*NET task:** Forecast necessary levels of staffing and stock at different times to facilitate effective scheduling and ordering.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast daily housekeeping headcounts and weekly supply and linen needs for a university's eight-week summer conference season, with shortfalls, order quantities and order-by dates. |
|:---|:---|
| Employer (invented) | Georgia Tidewater University (Housing Operations), Savannah, GA |
| To hand over | Excel workbook with daily crew forecast and weekly stock and order forecast |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order HO-26-04417**  
> **Requested by:** Alan Yang, Housing Operations  
> **Assigned to:** Heather Wood, Conference Housekeeping  
> **Opened:** Mon 5/18/2026  
> **Needed by:** Thu 5/21/2026  
> **Subject:** Summer conference crew and stock forecast, June 1 to July 26
>
> Hey Heather,
>
> It's that time again. Jennifer sent over the summer bookings on Friday and Roy finished counting the stockroom, so we can work up the forecast for conference season.
>
> What I need is one Excel workbook with two parts:
>
> 1. **Crew, day by day, 6/1 through 7/26.** How many attendants and how many custodians to schedule each day, next to the core crew we have, and how many we're short or over. Rebecca builds the rosters off this and calls the temp agency for the short days, so just headcounts, no names or shifts.
> 2. **Stock, week by week.** What we'll go through, where each item stands at the end of each week, and for anything that runs low, how many cases to bring in, when it has to be on the shelf and the last day to order it. Linen too. Roy places the orders from this.
>
> Two groups are still tentative. Leave them out of the main crew numbers and show me what the day looks like if they sign. For stock, count them in. I'd rather have a few cases left over in July than run out.
>
> Use the planning standards (HO-114) for minutes, linen and all that, and last summer's numbers for how many people really show up, call-outs and how fast we burn through supplies.
>
> Please leave the formulas in. Jennifer's counts always move around in June and I'd like to change a group and see the numbers follow.
>
> Put the couple of weeks or days you'd worry about most somewhere near the top so nobody has to dig for them.
>
> Files are attached to the ticket. Thanks!
>
> Alan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HO-114\_planning\_standards.pdf](inputs/HO-114_planning_standards.pdf) · PDF, 6 KB
- [core\_crew\_available\_jun-jul\_2026.csv](inputs/core_crew_available_jun-jul_2026.csv) · CSV table, 2 KB
- [stockroom\_count\_2026-05-15.xlsx](inputs/stockroom_count_2026-05-15.xlsx) · Excel workbook, 7 KB
- [stockroom\_issues\_summer\_2025.csv](inputs/stockroom_issues_summer_2025.csv) · CSV table, 13 KB
- [summer\_2025\_actuals.xlsx](inputs/summer_2025_actuals.xlsx) · Excel workbook, 11 KB
- [summer\_2026\_bookings.xlsx](inputs/summer_2026_bookings.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Summer\_2026\_crew\_and\_stock\_forecast.xlsx](output/Summer_2026_crew_and_stock_forecast.xlsx) · Excel workbook, 136 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Alan,
>
> The crew and stock forecast for June 1 to July 26 is done, with formulas left in. I changed several test bookings and the crew, order and linen numbers followed correctly. Rebecca needs the Crew tab, Roy needs the Stock tab, and the Summary tab has the trouble spots at the top.
>
> **What I'd worry about most**
> - **Bar soap has to be ordered this Friday, 5/22.** We need four cases. The normal order date lands on Memorial Day, so it moves up.
> - **The week of 6/15 is the hardest.** We're short 11 attendant shifts and 4 custodian shifts.
>     - Sunday 6/21 is the worst day, with 12 attendants needed against a core of 6.
>     - Thursday 6/18 is also tight. Boys camp goes out and girls camp comes in the same day, and we're 3 attendants short.
> - **Towels run out on 6/18 without an order.** We need 1,153 sets and will have about 1,125 after normal losses. Four cases have to be ordered by Thursday 5/28.
> - **The week of 7/13 is short 11 attendant shifts and 1 custodian shift.** Saturday 7/18 is the worst day, 5 attendants short.
> - **July 3 to 5 is short 3 attendant shifts and 4 custodian shifts.** Rebecca should call the agency early for those.
>
> Over the whole season we're short 35 attendant shifts and 15 custodian shifts, spread over 23 days. Twelve items need an order, and the Summary lists them by last day to order.
>
> **If the tentative groups sign**
> - **Cheer Clinic:** Saturday 6/27 goes from 2 attendants short to 4, and Sunday 6/28 becomes 1 custodian short.
> - **Pastors Retreat:** Friday 7/10 goes from 1 attendant over to 2 short.
> - **Stock:** counting both groups in adds only one case each of four items.
>
> **Assumption to know about:** on same-day turnovers I counted every room the outgoing group leaves as due by 2:30. If you count only the rooms the new group needs, 7/17 needs one fewer attendant and no other day changes. The rest of my assumptions are on the Notes tab.
>
> **Questions for you**
> 1. Can we move some room work off 6/21, 7/4 and 7/18 to nearby days when we're over? It would save about 12 of the 35 attendant shifts, but it bends the HO-114 rule on which day work lands. It's not in the numbers; the details are on the Summary.
> 2. Can attendants cover common areas on days we're short custodians? That would fill 10 of the 15 custodian shifts. It's not in the numbers either.
>
> The "worry about most" and "Ways to cut the temp call" boxes on the Summary are typed text from the 5/15 bookings, so they won't change when you edit a group. The tables will.
>
> The file is `output/Summer_2026_crew_and_stock_forecast.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reworked the daily headcounts and peak linen needs from the source files and they match. Order amounts and dates follow the rules, changing a booking updates everything, and the worst days are at the top.
- **Nothing** (counts). I recalculated every day's crew numbers, the supply totals used last summer and the linen peaks, and all matched. Orders, deadlines, worst days and tentative groups are clearly shown, and the formulas are live.
- **Nothing**. Every daily headcount matched my own recalculation from the bookings and standards. The order dates I checked hold, the formulas follow when a group changes, and the worst days sit at the top.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The daily crew numbers, stock balances, order quantities and dates, and linen needs all match an independent recalculation. The formulas update correctly when a booking changes, and the worst days are at the top. Nothing wrong was found; it is ready to use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Daily headcounts and dated case orders follow the housing standards correctly, and live formulas mean changing one booking updates everything. | Every crew count and order follows the planning standards through live formulas, with the worst days and first order deadlines on the front page. | Crew and stock numbers follow the planning standards and stay live, with the worst days and dated orders listed right at the top. |
| What holds it back | The worry box at the top is typed text, so it goes stale when bookings change, and the workbook runs to many tabs. | The workbook is dense, with many tabs and long formulas, and its written worry box does not update when bookings change. | The written worry box at the top does not update when bookings change, and the workbook is large for a casual user. |
| Why this grade | Both parts are complete, correct and ready to use. It puts the worst days and Friday's soap order deadline first, shows tentative groups separately, and suggests practical ways to need fewer temps. Most supervisors would miss some of this. | It answers everything asked with no significant error found, handles easily missed details such as the renumbered liner and the holiday order date, and suggests practical ways to cut temp staffing. Few supervisors would deliver this much this reliably. | Everything requested is there, with no significant errors found. It catches the bar soap holiday deadline and the towel shortage, shows the tentative groups separately, and suggests practical ways to need fewer temps. Most supervisors would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The daily staffing and supply orders follow the housing office's own rules. The totals I checked against last summer's records match, and changing a group updates everything. Trouble spots sit at the top and assumptions are stated.
- **Nothing** (counts). I rebuilt the daily crew numbers and peak linen counts separately and they matched exactly. The order dates and case counts I checked follow the standards. Test booking changes carried through, and the trouble spots sit at the top.
- **Nothing**. I recalculated every day's crew numbers and the linen peaks independently and they all matched. Orders and dates follow the standards, formulas are live, trouble spots are at the top, and assumptions are stated.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook gives correct daily crew numbers, shortages, stock orders and order dates, and they update properly when a booking is changed. The worst days and most urgent orders are at the top, and nothing was found wrong.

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
| What it does best | Daily crew shortages and dated case orders follow the planning standards correctly, and the live formulas update when a booking changes. | Daily crew and weekly stock numbers follow the planning standards correctly, recalculate when bookings change, and put the urgent days and order dates first. | Crew and order numbers follow the planning standards exactly, stay live when bookings change, and put the worst days and first order deadlines up front. |
| What holds it back | The trouble-spot and temp-saving notes are typed text, so they go stale when bookings change, though the workbook says so. | The "worry about most" box is typed text, so it goes stale when bookings change, and the Stock tab is dense. | The worry box and temp-saving tips are typed text, so they go stale when bookings change, and the Stock tab is dense. |
| Why this grade | Everything asked for is there and no mistake that matters was found. It catches easily missed traps, such as the holiday order date for soap and the June 18 towel shortage, and suggests practical ways to need fewer temps. | No mistake that matters was found in a complicated calculation where most people would slip. Rebecca and Roy can act on it directly, the formulas stay live, and it offers sensible ways to need fewer temps. | Everything asked for is there and no mistake that matters was found. Rosters and orders can be worked straight from it, and it catches the holiday order deadline and suggests sensible ways to need fewer temps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own day-by-day crew model from HO-114, the bookings and the 2025 actuals. All 56 days match the Crew tab for attendants and custodians, both as booked and with the tentative groups signed.
- Show-up rates by group type, call-out rates (6.74% weekday, 13.82% weekend) and 2025 season volumes (12,889 / 2,141 / 1,142 / 151) all match. The 2025 weekly volumes also tie to the Groups tab.
- Supply use rates net of returns match, with 40-2015 slips rolled into 40-2016. Weekly balances, order cases, shelf dates and order-by dates match for all 14 supply items, including the Memorial Day move to 5/22 for bar soap.
- Linen tied up matches on all 56 days for sheets and towels. Peaks are 962 sheets on 6/23 and 1,153 towels on 6/18, and the 4 cases of towels due 6/18, ordered by 5/28, are right.
- Copied input tabs compared with the originals: bookings, 2025 groups and all 198 issue slips are identical. Core crew and stock count read through with no differences found.
- Recalculated in LibreOffice with changed guests, dates, floors and status, an added group, and tentatives declined or made definite. There were no formula errors. Crew numbers matched my model in the two cases I compared, changed bookings and tentatives made definite, and orders moved sensibly.
- Checked the bookings check column: it flagged a group with more rooms than its floor holds.
- Checked the Notes claims: without P0261877, 33 cases of tissue and 3 of cups are needed. Tentatives add one case each to four items and move three others a week sooner. All are right.
- Checked the message and Summary text: 35 and 15 shifts short over 23 days, weekly shorts, worst days, effects of the tentative groups, and 7/17 needing one fewer attendant on the other reading. All are right.
- Worked through the 'Ways to cut the temp call' suggestions for 6/21, 7/4 and 7/18 and the custodian cover. They save 12 attendant shifts and fill 10 custodian shifts, as stated.
- Looked at the page images for the Summary, Crew, Stock, Notes and input tabs, and at the chart. All are readable and agree with the cells.

Inspector 2:

- Built my own day-by-day crew model from HO-114, the bookings, the 2025 actuals and the core crew file: all 56 days match for attendants and custodians, booked and if signed. Season short is 35 attendant and 15 custodian shifts over 23 days.
- Recomputed 2025 show-up rates, call-out rates (6.74% weekday, 13.82% weekend), weekly volumes and linen loss rates: all match the Rates 2025 tab.
- Recomputed supply use net of returns, with 40-2015 counted toward 40-2016, plus weekly balances, cases, shelf dates and order-by dates for all 14 supply items: all match, including the Memorial Day move to 5/22 for bar soap.
- Recomputed linen day by day: sheets peak at 962 on 6/23 with no order needed. Towels peak at 1,153 on 6/18 against 1,125 usable, so 4 cases by 6/18, ordered by 5/28. Matches.
- Recalculated the workbook in LibreOffice with six sets of bookings (unchanged, tentatives declined, tentatives signed, changed counts and dates, added group, shifted and cancelled groups): no crew mismatches against my model and no formula errors. Orders and linen moved with the edits.
- Checked the claim about tentative groups and stock: one more case each of four items, and three other items needed a week sooner. True.
- Checked the 7/17 same-day turnover alternative (one fewer attendant, no other day changes): true.
- Checked the note on PO P0261877 not arriving (33 cases of tissue, 3 of cups): true.
- Checked the ideas for 6/21, 7/4 and 7/18 (about 12 shifts saved) and attendants covering 10 of 15 custodian shifts: the arithmetic holds, and the floors and receiving days are free.
- Checked every figure, date and weekday in the message and the Summary text boxes against the tables and inputs: consistent.
- Looked at the Summary, Crew and Stock page images: readable, with no overlaps that hide figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Expected counts: 2025 actual/contracted by type. Rooms/guests: Adult Conference 0.8815/0.8756, Sports Camp 0.9229/0.9232, Academic Camp 0.9528/0.9495, Orientation 0.9707/0.9687, Intern 1.000/0.976. Each 2026 group is rounded up (e.g. Boys Basketball 91 rooms/180 guests becomes 84/167).
   - The work **agrees**
2. Call-out rate from the 2025 crew log, attendants and custodians together: Mon-Fri 32/475 = 6.74%, Sat-Sun 17/123 = 13.82%.
   - The work **agrees**
3. Firm groups only, 6/1-7/26: 291 attendant shifts and 186 custodian shifts to schedule. Days short of core crew add up to 35 attendant and 15 custodian shifts. If both tentatives sign: 298 attendant shifts, 39 short; custodian shortage rises to 16.
   - The work **agrees**
4. Heaviest attendant days (schedule/core/short): Sun 6/21 12/6/6, Sat 7/18 10/5/5, Thu 6/18 11/8/3, Tue 7/14 12/9/3, Fri 7/17 12/9/3, Tue 6/23 11/9/2. By week, 6/15-6/21 and 7/13-7/19 are each 11 attendant shifts short. The 225-minute back-to-back window sets the number on 6/23 (2,082 min = 10 needed) and 7/17 (2,323 min = 11 needed). Tentatives change 6/27 from 7 to 9 and 7/10 from 6 to 9 attendants.
   - The work **agrees**
5. Season volume with tentatives: 15,982 guest-nights, 2,844 arrivals, 1,567 room turns, 187 open hall-days, against 12,889 / 2,141 / 1,142 / 151 in 2025.
   - The work **agrees**
6. Cases to bring in (on shelf / order by): toilet tissue 23 (6/29, 6/15); multifold towels 21 (6/22, 6/8); foam soap 32 (6/15, 6/1); bar soap 4 (6/15, Fri 5/22 because 5/25 is Memorial Day); cups 1 (7/13, 6/29); 24x33 liners 10 (6/15, 6/1; 2025 issues are under old no. 40-2015); 40x46 liners 9 (6/29, 6/15); disinfectant 4 (6/29, 6/22); bowl cleaner 4 (6/22, 6/15); floor cleaner 3 (7/6, 6/29); medium gloves 5 (6/22, 6/1).
   - The work **agrees**
7. No order needed for shampoo packets, glass cleaner or large gloves; all finish the season above minimum.
   - The work **agrees**
8. Linen: sheets 1,119 on hand less 4.75% loss = 1,066 usable, peak 962 on 6/23, fine with the 48-set minimum. Towels 1,218 less 7.59% = 1,126 usable, peak 1,153 on 6/18 plus 48 minimum, so about 76 sets short: 4 cases (96 sets) on the shelf by 6/18, order by 5/28.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
