# Compare sewer repair and treatment costs

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22298

> **O\*NET task:** Estimate the costs and benefits of municipal projects, such as hydroelectric power plants, irrigation systems, and wastewater treatment facilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out, for eight areas of a Virginia town, where fixing leaky sewers costs less than pumping and treating the extra water, and deliver the results workbook. |
|:---|:---|
| Employer (invented) | Fall Line Sewer Services, Inc., Richmond, VA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#marlbrook-ii** | Tuesday, September 22, 2026
>
> **Jacqueline McCoy** 10:52 AM  
> Gabriel, Marlbrook Task 4 is yours, the cost-effectiveness workbook. Sorry, typing this walking into the Henrico call
>
> **Jacqueline McCoy** 10:54 AM  
> Town wants to know, sub-basin by sub-basin, where it's cheaper to fix the sewers than keep pumping and treating the extra water. Infiltration work and inflow work judged separately, so 16 answers. Method and tables are in the Task 4 scope, stick to it, Edward Weaver will check us against it line by line
>
> **Bradley Wang** 11:03 AM  
> hourly flow file is final, I've been through it. FM-05 was down Mar 10-13 so there's no storm 3 for anything that needs that meter. Everything else is in the site log
>
> **Jacqueline McCoy** 11:40 AM  
> Back for 5 min. Timothy's rehab list is final too, rev 2. Rows marked DONE the Town crew already fixed, don't price them. Plant costs came from Selam at the Town, the flow shares are Lawrence's and he's good with them
>
> **Jacqueline McCoy** 11:42 AM  
> What I need: one Excel file (.xlsx), all four tables, formulas live. Edward will change the discount rate and unit prices and wants to see it move. You can crunch the hourly data however you like, just bring the storm-by-storm results in
>
> **Jacqueline McCoy** 11:43 AM  
> Table 4-4 has to print on one page, he's handing it to the council utilities committee. They're not sewer people, so put two or three plain sentences at the top: what to do, what it costs, what to leave alone
>
> **Jacqueline McCoy** 11:44 AM  
> Thursday noon please. Vikram reviews that afternoon and it goes to Edward Friday. Everything's in the project folder. Ok next meeting

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IFB\_25-07\_bid\_tabulation.pdf](inputs/IFB_25-07_bid_tabulation.pdf) · PDF, 5 KB
- [Marlbrook\_SSES\_rehab\_list\_rev2.xlsx](inputs/Marlbrook_SSES_rehab_list_rev2.xlsx) · Excel workbook, 64 KB
- [Marlbrook\_hourly\_flow\_rain\_2026.csv](inputs/Marlbrook_hourly_flow_rain_2026.csv) · CSV table, 142 KB
- [Marlbrook\_meter\_and\_basin\_data.xlsx](inputs/Marlbrook_meter_and_basin_data.xlsx) · Excel workbook, 10 KB
- [Marlbrook\_meter\_schematic.png](inputs/Marlbrook_meter_schematic.png) · picture, 85 KB
- [Stony\_Run\_FY26\_operating\_cost.xlsx](inputs/Stony_Run_FY26_operating_cost.xlsx) · Excel workbook, 7 KB
- [TO-07\_Exhibit\_A\_Task\_4\_scope.pdf](inputs/TO-07_Exhibit_A_Task_4_scope.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Marlbrook\_Task\_4\_cost\_effectiveness.xlsx](output/Marlbrook_Task_4_cost_effectiveness.xlsx) · Excel workbook, 159 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jacqueline, the Task 4 workbook is done. It has all four tables with live formulas, and Table 4-4 prints on one page.
>
> **Result:** 11 of the 16 packages are cost-effective. They cost \$2.77 million and avoid \$6.71 million over 20 years.
>
> | Work | Do it | Leave alone |
> |---|---|---|
> | Inflow | Every sub-basin except Quarry Hill | Quarry Hill (ratio 0.89) |
> | Infiltration | Mill Street, Depot, Creekside, Tannery Branch | Carver Heights, Quarry Hill, School Street, Westover Farms |
>
> **Before it goes to Edward**
> - **The answer depends on WW-14.** About 85% of the avoided cost is plant expansion, which the Town saves only if it builds WW-14 smaller. On pumping and treatment savings alone, no package pays back; the best reaches 0.74. I put a one-line note about this at the bottom of Table 4-4. Please confirm you want it on the council page.
> - **The closest calls are Depot infiltration (1.16) and Quarry Hill inflow (0.89).** Depot drops out if its cost rises about 17%, or if the discount rate goes above about 9%. No other answer changes at any rate from 0% to 12%. Quarry Hill would pass if its cost fell about 11%.
>
> **Where I had to make a call**
> - **Storm 3:** it is left out for Depot and Creekside only. Mill Street doesn't use FM-05, so it keeps all nine storms.
> - **Rows marked DONE:** there are eight, all cleanouts, and none are priced. The meters ran before the crew fixed them, so that water is still in the flows. They come to \$1,440 at bid price.
> - **Design storm:** the peak at 3.3 inches extends the line past our largest storm, 2.28 inches. The scope calls for this, but Vikram should know.
>
> **When Edward changes inputs:** the discount rate and unit prices are yellow cells on the Inputs sheet. The ranking, the cost-effective line and the sentences at the top of Table 4-4 all update. I tested this with several rates and prices in LibreOffice, not in Excel itself.
>
> The storm and dry-day results are brought in as numbers from the hourly file. Row-by-row pricing of the rehab list matches Table 4-2, and metered March flow is within about 1% of the plant's own report. "Prepared by" and "Reviewed by" are blank for you to fill in.
>
> The file is `output/Marlbrook_Task_4_cost_effectiveness.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw flow records matched its water quantities, and the repair pricing checks hold. Changing the inputs updates every table and the council page. The one misleading background note affects no figure or decision.
- **Nothing** (counts). All 16 answers follow the agreed method and match my recalculation from the raw flow records. The tables update when prices change, and the council page prints on one sheet. The one misstated background note affects no result.
- **Nothing**. Recalculating from the raw flow records and repair list gave the same quantities, savings and 16 answers. The tables update when prices change, and the council page fits one sheet. The one loose background note affects no figure or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A Read me note on adding up the sub-basins' peak extra water says the combined peak was 6% lower in the largest storm. That figure is for total flow, sewage included. For the storm water being added, the gap is about 0.5%. No table uses it. *(fact or figure)*

The verdict: The workbook reliably answers all 16 fix-or-leave questions. Its figures match the source data, its formulas update when inputs change, and the council page is clear and fits one sheet. The only error found is a harmless percentage in a background note.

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
| What it does best | All 16 answers follow the scope, and the rankings, cut-off line and council sentences update themselves when the discount rate or prices change. | All 16 answers follow the scope correctly with live formulas, and the one-page council table rewrites its own plain-language summary when inputs change. | All 16 answers follow the scope correctly, with live formulas and a one-page council table whose ranking and plain sentences update with the inputs. |
| What holds it back | A Read me note quotes a 6% peak-flow gap that applies to total flow, not the storm water being added. | A Read me note misstates how far combined storm peaks fall below the summed peaks, giving 6% where about 0.5% is right. | One Read me note gives the wrong gap between combined and separate storm peaks, and the council page stays slightly dense with small footnotes. |
| Why this grade | It gives correct, traceable answers for every sub-basin, recalculates fully when inputs change, and includes a plain one-page council table. The only confirmed slip is a side note no table uses. Most professionals would hand in something less complete. | Every table the scope asks for is there, correct and recalculates when prices or rates change. The council page is plain and fits one sheet. The only slip is a side note that affects no result. | It answers every question the Town asked, handles the broken meter and already-fixed items correctly, recalculates when inputs change, and warns that savings depend on shrinking the plant project. The only slip found affects no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the flows and costs from the source files and all 16 answers hold. The tables update when rates and prices change, and the council page is clear. The two known faults change no result or decision.
- **Nothing** (counts). I recalculated the flows, repair costs and savings from the source files, and they match. Changed inputs update the tables and council page correctly. The two known faults are a side note and an unlikely case; neither changes an answer.
- **Nothing**. Flow results recalculated from the raw data match, as do repair quantities and prices. All 16 answers follow the scope, inputs update the tables, and the council page is clear. The two known flaws change no result or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Read me note on peak totals says the combined peak in the largest storm was 6% below the sum of separate peaks. That figure is for all sewer flow, sewage included. For the storm water the tables actually add, the gap is about 0.5%. *(fact or figure)*
2. The note under Table 4-3 shows a divide-by-zero error if changed inputs leave no package cost-effective, for example when the plant expansion cost is set to zero. It should handle that case. It reads correctly with the delivered inputs. *(does not work)*

The verdict: The workbook follows the scope, its costs, ratios and ranking are right, the tables update when inputs change, and the council page is clear and fits one page. Only two small side notes are flawed: one misapplied percentage and one error in an extreme case.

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
| What it does best | It follows the scope step by step to 16 sound answers, with live tables and a council page whose ranking and sentences update themselves. | All 16 answers follow the scope's method correctly, with live formulas that re-rank the council page when prices or the discount rate change. | All 16 answers follow the scope correctly, with live formulas, and the one-page council table opens with plain sentences that update when inputs change. |
| What holds it back | A side note overstates the gap between combined and separate storm peaks, and one footnote shows an error if no package pays. | One Read me note misstates the peak-flow gap as 6% for storm water, and one table note breaks if no package qualifies. | A Read me note misstates the peak-flow gap as 6% for storm water, and one table note errors if no package passes. |
| Why this grade | All 16 answers follow the required method, inputs can be changed and the results move, and the council page is plain and fits one sheet. It also warns how much depends on the plant expansion. Remaining slips are harmless. | The numbers hold up, all four tables are there and update, and the council page is plain and fits one sheet. It also warns that most savings depend on shrinking the plant project. The remaining slips are harmless. | The numbers hold up, the traps in the files were handled properly, and the council page is ready to hand out. It also warns that the savings depend on shrinking the plant expansion. The remaining slips are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed net flows, 34 dry days (32 for SB-03 and SB-05), GWI, R, annual RDII volume and design peak RDII from the hourly file: every Table 4-1 value matches
- Recomputed all storm-by-storm RDII volumes and peaks, with storm 3 left out for SB-03 and SB-05 only: all match
- Compared all 759 rehab rows with the Rev 2 source: no differences. The eight DONE rows are excluded.
- Rebuilt quantities, Piedmont unit prices and compounded markups: all 16 package costs match (\$2,774,813 for the 11 that pass)
- Recomputed operating cost per 1,000 gal (\$1.2419), present worth factor (14.877), WW-14 unit cost, all 16 ratios, the ranking and the running totals: all match
- Recalculated in LibreOffice with discount rates of 0, 9, 10 and 12% and changed unit prices: ranking, line and top sentences all update correctly
- Set WW-14 cost to \$0: ranking still works, but the Table 4-3 note in A27 returns #DIV/0!
- Checked the message's claims (85% capacity share, best ratio 0.74 on operating savings alone, Depot and Quarry Hill break-evens, \$1,440 for DONE rows, March flow within about 1%): all hold
- Checked the Read me's 6% peak-timing figure: it holds for total flow only. For I/I the gap is 0.5%.
- Viewed the page images for Tables 4-1 to 4-4, the Read me, Inputs, and the storm, dry-weather and rehab pages: Table 4-4 fits on one page and nothing is cut off

Inspector 2:

- Recomputed net flows, 34 dry days, GWI, RDII volumes and peaks, R and the 3.3 in regression from the hourly CSV. Table 4-1 and the storm results agree. Small SB-03 and SB-05 differences come from the disclosed choice to drop March 10.
- Rebuilt all 19 bid-item quantities by sub-basin from the rehab list with the 8 DONE rows excluded. Every quantity and all 16 project costs in Table 4-2 match.
- Compared the copied rehab list with rev 2 cell by cell: 759 rows, no differences.
- Checked Piedmont unit prices, the 4% escalation, the 8/20/15% compounding and the A/B package split against the scope and bid tabulation: correct.
- Checked operating cost: \$562,186.70 over 452.7 MG gives \$1.242 per 1,000 gal, and the present worth factor is 14.877. Both correct.
- Recomputed all 16 benefit-cost ratios, the ranking and the running totals: 11 cost-effective, \$2.77M cost, \$6.71M avoided, 2.16 MGD. All match.
- Changed the discount rate (0, 7, 9.3 and 10%), unit prices, the WW-14 cost and the ratio threshold in LibreOffice. The ranking, dividing line and top sentences all updated correctly.
- Checked the message's claims: Depot drops out above about 9% or at about 17% more cost, Quarry Hill inflow passes at about 11% less cost, best operating-only ratio is 0.74, March flow is within about 1% of the DMR. All hold.
- Rendered the workbook to PDF: Table 4-4 prints on one landscape page and is readable, with the three plain sentences at the top.
- Tested the Read me note on peak totals against the hourly data: its 6% figure is for total sewer flow, not the I/I that the running totals add.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Seasonal-high GWI by sub-basin (88% of mean dry-day nightly minimum of net flow, 34 dry days), gpd: SB-01 118,700; SB-02 48,300; SB-03 87,200; SB-04 34,900; SB-05 95,400; SB-06 55,800; SB-07 33,900; SB-08 60,100. In gpd per inch-diameter-mile: 2,654; 1,565; 2,366; 815; 3,254; 1,648; 875; 2,496. Net flow is FM-01 less FM-02 and FM-03; FM-03 less FM-04 and FM-05; FM-06 less FM-07; others as metered. Small differences (about 1%) from handling of the FM-05 outage days are fine.
   - The work **agrees**
2. RDII coefficient R, percent: SB-01 3.02; SB-02 1.27; SB-03 1.88; SB-04 0.71; SB-05 1.63; SB-06 2.67; SB-07 0.49; SB-08 2.50. Design peak RDII at 3.3 in from the straight-line fit, MGD: 1.191; 0.355; 0.529; 0.324; 0.336; 0.975; 0.223; 0.550. SB-03 and SB-05 use 8 storms (no storm 3, FM-05 out); all others use 9.
   - The work **agrees**
3. Operating cost that moves with flow is \$562,187 over 452.7 MG, or \$1.24 per thousand gallons. The 20-year, 3% present worth factor is 14.877. Capacity is worth \$2.633 per gpd (\$7.9 million / 3.0 MGD).
   - The work **agrees**
4. Cost of removal (Piedmont unit prices x 1.04 x 1.08 x 1.20 x 1.15 = 1.550, DONE rows left out), Package A / Package B: SB-01 \$822,349 / \$174,346; SB-02 \$659,311 / \$97,101; SB-03 \$523,439 / \$99,829; SB-04 \$441,669 / \$347,576; SB-05 \$313,051 / \$63,310; SB-06 \$1,011,590 / \$134,138; SB-07 \$355,548 / \$127,752; SB-08 \$351,646 / \$67,852. All 16 packages total about \$5.59 million.
   - The work **agrees**
5. Benefit-cost ratios, Package A (infiltration) / Package B (inflow): SB-01 1.32 / 6.49; SB-02 0.56 / 3.49; SB-03 1.17 / 5.07; SB-04 0.69 / 0.89; SB-05 1.71 / 5.10; SB-06 0.72 / 6.88; SB-07 0.69 / 1.66; SB-08 1.48 / 7.73.
   - The work **agrees**
6. Eleven of 16 packages are cost-effective. Ranked: SB-08 B, SB-06 B, SB-01 B, SB-05 B, SB-03 B, SB-02 B, SB-05 A, SB-07 B, SB-08 A, SB-01 A, SB-03 A. Not cost-effective: SB-04 B, SB-06 A, SB-07 A, SB-04 A, SB-02 A.
   - The work **agrees**
7. The 11 cost-effective packages cost about \$2.77 million, avoid about \$6.71 million (net benefit about \$3.93 million) and remove about 2.16 MGD of peak I/I. The seven cost-effective inflow packages alone cost about \$764,000 and remove about 1.46 MGD.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [22298-everyday](../../../../grader-tests/22298-everyday/README.md).

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/22298-compare-sewer-repair-and-treatment-costs/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/22298-analyze-cost-effectiveness-of-talcott-sewer/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
