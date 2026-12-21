# Roll the Parking Dashboard into 2026

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16139

> **O\*NET task:** Maintain or update business intelligence tools, databases, dashboards, systems, or methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a parking operator's Excel performance dashboard for January 2026 with new actuals, budget, territories, garages, flag levels and a same-store revenue measure. |
|:---|:---|
| Employer (invented) | Tilden Parking Corporation, New York, NY |
| To hand over | Updated Excel dashboard workbook |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Dashboard catch-up, Tuesday, February 10, 2026**  
> In the room: Debra Ruiz, Sven Murray, Yuki Delgado, me
>
> Thanks, everyone, for a good half hour. Yuki, the action item is yours, and I've put it all down here so you don't have to hunt for it.
>
> **Yuki: roll the Portfolio Dashboard into 2026**
>
> - Load January from the PARCS extract. Debra reopened December for three garages, and those corrected rows are in the same file.
> - Load the 2026 budget.
> - Bring the garage list up to date from Sven's January 15 memo: the five territories, the openings, the closing, the stall counts and the new name. Show past months on the new territories too, so year over year is like for like.
> - Vernon Boulevard should be on the Scorecard now, ready for March.
> - New flag floors, as we agreed: Green down to 2% under budget, Amber down to 7% under, Red below that. They apply to every month.
> - Add same-store net revenue to the Dashboard: this year, last year and the % change, for the portfolio and for each territory. Month only, no YTD. A garage is same-store if it was open for the whole calendar month in both years.
>
> Debra's general ledger totals for net revenue, to tie to:
> - January 2026: \$4,133,614.50
> - December 2025, as corrected: \$4,940,553.01
>
> Please leave it set to January. The month picker should still work for the older months, since Sven likes to flip back. Keep the layout people know, and update the Read Me and Change Log as you usually do.
>
> **To hand back:** the updated workbook, Tilden_Portfolio_Dashboard_2026-01.xlsx, by end of day Tuesday, February 17. It goes up on the screen at the leadership meeting on Thursday the 19th.
>
> Files are in the folder: the December workbook, the PARCS extract, the final 2026 budget and Sven's memo.
>
> Thank you, Yuki. This one makes everybody's month easier.
>
> Rosa Lindqvist  
> VP Finance, Tilden Parking Corporation

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Budget\_2026\_Net\_Revenue\_FINAL.xlsx](inputs/Budget_2026_Net_Revenue_FINAL.xlsx) · Excel workbook, 11 KB
- [Ops\_Memo\_Garage\_Territory\_Changes\_Q1-2026.docx](inputs/Ops_Memo_Garage_Territory_Changes_Q1-2026.docx) · Word document, 37 KB
- [PARCS\_MonthEnd\_202601.csv](inputs/PARCS_MonthEnd_202601.csv) · CSV table, 4 KB
- [Tilden\_Portfolio\_Dashboard\_2025-12.xlsx](inputs/Tilden_Portfolio_Dashboard_2025-12.xlsx) · Excel workbook, 126 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Tilden\_Portfolio\_Dashboard\_2026-01.xlsx](output/Tilden_Portfolio_Dashboard_2026-01.xlsx) · Excel workbook, 146 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosa, the January dashboard is ready: **Tilden_Portfolio_Dashboard_2026-01.xlsx**, set to January. January and corrected December tie to Debra's GL totals to the cent, and everything on Checks reads OK. I tried the picker on all 25 months and it works. I tested in LibreOffice, not Excel, so please open it once in Excel before Thursday.
>
> **January 2026**
>
> | | Actual | vs budget | Flag | vs last year | Same-store |
> |---|---|---|---|---|---|
> | Downtown | \$893,716 | (2.4%) | Amber | 1.9% | 1.9% |
> | Midtown | \$1,244,318 | (2.9%) | Amber | 3.1% | 3.7% |
> | Uptown | \$842,370 | (5.4%) | Amber | (0.6%) | (0.6%) |
> | Brooklyn | \$653,019 | 0.4% | Green | 22.7% | 3.3% |
> | Queens & Bronx | \$500,192 | (2.2%) | Amber | 0.7% | 0.7% |
> | **Portfolio** | **\$4,133,615** | **(2.7%)** | **Amber** | **4.4%** | **1.9%** |
>
> **Likely questions on Thursday**
> - **East 86th is Red, 26% (\$42,198) under budget.** It was budgeted at 240 stalls but has 168 until about the end of April, so expect more of this. Without it, Uptown would be 0.8% under and the portfolio 1.8% under, both Green. I left the approved budget alone.
> - **Past flags have changed.** With the new floors on every month, 230 of 819 past garage flags differ from what people saw at the time. December's portfolio flag goes from Amber to Green.
> - **Same-store covers 32 of the 35 garages with January revenue.** West 35th is out because it opened January 20 last year. Water Street and Fourth Avenue are out because they opened later. East 86th stays in because it never closed.
>
> **What looks different**
> - Same-store sits to the right of the territory table. It shows dashes for 2024 months because 2023 isn't loaded.
> - A new column on Dim_Garage shows which garages count as same-store for the month picked.
> - Vernon Boulevard is on the Scorecard with dashes until it opens, and its budget starts in March.
> - West 31st is off the Scorecard. Its past months are in the Closed garages line.
>
> The Read Me and Change Log are updated. I dated the new entries February 10 with Yuki's initials; change those if needed.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. January and corrected December match the ledger to the cent. The budget, territories, garage changes, color flags and same-store figures are right, older months still work, and the screen layout is clean.
- **Nothing** (counts). January and corrected December match the ledger to the cent. The new budget, territories, warning colours and like-for-like comparison are right, and older months still work. It can go on screen as it is.
- **Nothing**. January, the corrected December and the 2026 budget match the source files and the ledger totals. Territories, garage changes, flags and the same-store comparison follow the request, and the month picker works for the older months tried.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The dashboard is ready to show. January and corrected December match the ledger to the cent, every budget, territory, flag and same-store figure checks out, and the month picker still works for the older months tested. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | January and corrected December both tie to the ledger to the cent, and same-store figures recalculate correctly for every older month tested. | Both months tie to the ledger to the cent, and same-store correctly excludes garages open only part of either month, whichever month is picked. | Every requested change works live, ties to the ledger to the cent, and still holds when the picker is flipped to older months. |
| What holds it back | It never tells leaders that East 86th's deep Red flag compares a garage with 168 stalls against a budget built on 240. | Nothing warns leaders that East 86th's large red miss reflects a budget set at full stalls before the roof closure. | It never notes that East 86th's large red variance is against a budget built on the full 240 stalls. |
| Why this grade | Every item requested is done, the totals match Finance's ledger, and flipping to older months still works. Most professionals would slip somewhere in so many linked changes; only a helpful budget caveat is missing. | Every requested change is in and correct, totals match the accounts exactly, older months still work, and the familiar layout is kept. Most professionals would slip somewhere among this many linked updates. | Both ledger totals match exactly, territories, flags and same-store figures are right in every month tested, and the familiar layout is kept. Most professionals would slip somewhere; this only leaves one useful explanation unsaid. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The dashboard matches the ledger, budget, garage memo and new flag rules, and older months I tried work. The only slip is a count in the cover message, off by one, which changes nothing on screen.
- **Nothing** (counts). January and corrected December match the ledger, the budget and garage changes are loaded correctly, and the new same-store table works. The one slip, 230 instead of 231 in the cover message, changes nothing anyone would do.
- **Nothing**. January and corrected December match the accounting totals to the cent. The budget, garage changes, flags, same-store figures and month picker all work. The one slip, 230 instead of 231 in the cover message, changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says 230 of 819 past garage flags differ from what people saw at the time. The right count is 231: it misses Steinway in December 2025, which was shown Amber and is now Green after its revenue was corrected. *(fact or figure)*

The verdict: The dashboard is ready to use: January and corrected December match the ledger to the cent, and the budget, territories, flags, same-store figures and month picker all work. The only error is in the cover message, where a count of changed past flags is off by one.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | January and corrected December tie to the ledger to the cent, and territories, flags and same-store figures recalculate correctly for older months too. | Every requested change is live in the workbook, ties to the ledger to the cent, and works for all past months. | Every requested change is in, both months tie to the ledger to the cent, and the same-store figures follow the agreed rule for any month. |
| What holds it back | It was never opened in Excel before handover, and the message miscounts changed past flags by one. | The same-store block sits far right of the territory table, with no row labels of its own, so it could be missed on screen. | Same-store sits far right of the main table, where it may fall off a projected screen, and the file was not tested in Excel. |
| Why this grade | Every item requested is done and the totals match the ledger. The traps, such as partial-month openings and restated rows, are handled correctly. The message also prepares the boss for likely questions. The only slip is trivial. | Everything asked for is done and the totals match accounting's. The familiar layout is kept, and the message prepares the boss for likely meeting questions. The only confirmed error is a count off by one in the message. | Everything asked for is done and correct, the familiar layout is kept, and the message prepares the boss for likely questions. The only error found is a count off by one in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Data\_Actuals from the December file plus the PARCS extract (35 CUR rows, 3 RST replacements, gross less tax): all 854 rows match, no duplicates
- GL tie-out: January 2026 is \$4,133,614.50 and corrected December 2025 is \$4,940,553.01, both exact
- Compared the 2026 budget cell by cell with the Finance file (36 garages x 12 months, \$56,060,100): no differences, and 2024 and 2025 are unchanged
- Dim\_Garage against Sven's memo (territories, managers, openings, closing, stalls, rename, codes, addresses): all correct
- Set the picker to all 25 months, recalculated in LibreOffice, and recomputed territory and portfolio actual, budget, prior year, YTD and same-store independently: no differences; Checks reads ALL OK every month
- Same-store rule: January 2026 covers 32 of 35 garages, excluding West 35th, Water Street and Fourth Avenue; \$3,878,694.55 vs \$3,806,543.08, up 1.9%; correct
- Flag floors of -2% and -7% drive the Dashboard and Scorecard flags; territory and portfolio flags match my own for all 25 months
- Scorecard: formulas are consistent down the rows, Vernon Boulevard is listed with dashes, West 31st is in the Closed garages line, and the total agrees to the Dashboard
- Named ranges, picker list, conditional formats, print areas and chart ranges all extended to the new rows and the fifth territory
- Looked at the rendered Dashboard, Scorecard and Read Me: nothing clipped or overlapping
- Message figures: the territory table, East 86th at 26% (\$42,198) under, Uptown 0.8% and portfolio 1.8% under without it, and December Amber to Green are all correct; the count of changed past flags is off by one

Inspector 2:

- Data\_Actuals: rebuilt all 854 rows from the December file plus PARCS (gross less tax). Every value matches, the 3 RST rows replaced the old ones, and there are no duplicates.
- GL ties: January 2026 is \$4,133,614.50 and December 2025 is \$4,940,553.01, both exact.
- Data\_Budget: all 1,256 rows match the old budgets plus the 2026 final file. The 2026 total is \$56,060,100.
- Dim\_Garage and Settings: five territories, managers, the three moved garages, openings, closing, stall counts and Flatbush Junction all match Sven's memo.
- Flag floors are -2% and -7% on Settings, and every flag formula uses them.
- Same-store: worked out separately from open and close dates. January is \$3,878,694.55 vs \$3,806,543.08, +1.9%, 32 of 35 garages. Portfolio and all territories match.
- Month picker: recalculated all 25 months in LibreOffice. Dashboard territory rows, flags and same-store match my own figures each month. Checks reads ALL OK each time.
- Scorecard: 36 budget garages in territory then ID order, Vernon Boulevard shown with dashes, West 31st in the Closed garages line. Totals agree to the Dashboard.
- Named ranges, filters, print areas, month list and both charts were extended correctly. The territory chart shows all five territories.
- Message: the January table and the figures without East 86th (Uptown -0.8%, portfolio -1.8%) recalculate correctly.
- Message: the count of changed past flags came out at 231, not 230.
- Page images: Dashboard and Scorecard are readable, with no overlaps or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. January 2026 net revenue is \$4,133,614.50 across 35 garages: gross less tax on the 35 CUR rows of the PARCS extract. It ties to the general ledger total in the request.
   - The work **agrees**
2. December 2025 net revenue moves from \$4,936,567.06 to \$4,940,553.01 when the three RST rows replace (not add to) the loaded rows: TP-007 \$285,997.60, TP-013 \$148,766.69, TP-036 \$80,859.39. It ties to the corrected ledger total.
   - The work **agrees**
3. The 2026 budget loads as 432 rows (36 garages x 12 months) totaling \$56,060,100. January budget is \$4,249,600, so January is \$115,985.50 or 2.7% under budget: Amber on the new floors. Net revenue is up 4.4% on January 2025 (\$3,959,834.01).
   - The work **agrees**
4. January by new territory, actual / budget / variance / flag: Downtown \$893,715.50 / \$915,500 / -2.4% / Amber; Midtown \$1,244,317.58 / \$1,281,700 / -2.9% / Amber; Uptown \$842,369.71 / \$890,500 / -5.4% / Amber; Brooklyn \$653,019.30 / \$650,600 / +0.4% / Green; Queens & Bronx \$500,192.41 / \$511,300 / -2.2% / Amber.
   - The work **agrees**
5. January 2025 restated to the new territories: Downtown \$877,165.95, Midtown \$1,206,554.74, Uptown \$847,166.98, Brooklyn \$532,407.71, Queens & Bronx \$496,538.63. Total is unchanged at \$3,959,834.01.
   - The work **agrees**
6. Portfolio same-store net revenue for January is \$3,878,694.55 against \$3,806,543.08, up 1.9%, on 32 garages. Left out: TP-024 (closed 12/31/2025), TP-038 (opened 1/20/2025), TP-039 (opened 6/9/2025), TP-040 (opened 1/8/2026). TP-016 stays in because it was open throughout.
   - The work **agrees**
7. Same-store change by territory: Downtown +1.9%, Midtown +3.7% (\$1,092,336.98 vs \$1,053,263.81), Uptown -0.6%, Brooklyn +3.3% (\$550,079.95 vs \$532,407.71), Queens & Bronx +0.7%.
   - The work **agrees**
8. The Scorecard lists 36 garages: TP-024 comes off, TP-040 and TP-041 go on. January flags on the new floors are 17 Green, 14 Amber and 4 Red (TP-005 -8.3%, TP-010 -9.9%, TP-016 -26.1%, TP-038 -10.2%). TP-041 has no budget or revenue until March, so it has no flag.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
