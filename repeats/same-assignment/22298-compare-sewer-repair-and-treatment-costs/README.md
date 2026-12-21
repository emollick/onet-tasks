# Compare sewer repair and treatment costs

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 22298 of [Hydrologic Technicians](../../../jobs/19-science/19-4044.00-hydrologic-technicians/README.md)

> **O\*NET task:** Estimate the costs and benefits of municipal projects, such as hydroelectric power plants, irrigation systems, and wastewater treatment facilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/19-science/19-4044.00-hydrologic-technicians/22298-everyday-compare-sewer-repair-and-treatment-costs/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Work out, for eight areas of a Virginia town, where fixing leaky sewers costs less than pumping and treating the extra water, and deliver the results workbook. |
|:---|:---|
| Employer (invented) | Fall Line Sewer Services, Inc., Richmond, VA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [Marlbrook\_Task\_4\_Cost\_Effectiveness.xlsx](output/Marlbrook_Task_4_Cost_Effectiveness.xlsx) · Excel workbook, 112 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Jacqueline, the Task 4 workbook is done and ready for Vikram. It has all four tables with live formulas, and it opens on Table 4-4, which prints on one page.
>
> **Result:** 11 of the 16 packages are cost-effective. Together they cost \$2.77 million and avoid \$6.71 million over 20 years.
>
> | Sub-basin | Infiltration work (ratio) | Inflow work (ratio) |
> |---|---|---|
> | SB-01 Mill Street | Yes (1.32) | Yes (6.49) |
> | SB-02 Carver Heights | No (0.56) | Yes (3.49) |
> | SB-03 Depot | Yes (1.16) | Yes (5.07) |
> | SB-04 Quarry Hill | No (0.69) | No (0.89) |
> | SB-05 Creekside | Yes (1.71) | Yes (5.10) |
> | SB-06 School Street | No (0.72) | Yes (6.88) |
> | SB-07 Westover Farms | No (0.69) | Yes (1.66) |
> | SB-08 Tannery Branch | Yes (1.48) | Yes (7.73) |
>
> **Before it goes to Edward**
> - **Most of the savings depend on WW-14.** \$5.68 million of the \$6.71 million is avoided plant capacity, priced the way the scope directs. The Town only saves it if WW-14 is built smaller. The work removes 2.16 of the project's 3.0 MGD, so WW-14 shrinks but doesn't go away. I put a one-line footnote on the council page saying this; please confirm you're comfortable with it there.
> - **Two answers are close.** Depot infiltration drops out if its cost rises about 17%. Quarry Hill inflow qualifies if its cost falls about 11%, and sump pumps are most of that cost.
> - **The discount rate barely matters.** Nothing flips anywhere from 0 to 9%. Edward will see the dollars move but not the answers. The ranking, the dividing line and the council sentences all update when he changes an input.
>
> **Judgment calls** (listed on the "Basis and notes" sheet)
> - **Storm 3:** it is left out for SB-05 and also SB-03, because SB-03's net flow subtracts FM-05. The other six sub-basins use all nine storms.
> - **Dry days:** I dropped March 10 and 11 for those same two sub-basins. Keeping the good hours of March 10 would move groundwater infiltration by less than 0.2%.
> - **Cleanouts marked DONE:** the eight are not priced. They were fixed after metering ended, so their small share of inflow is still in the measured flows.
> - **Design peaks:** the 3.3 in storm is beyond the largest one we measured (2.28 in), so those peaks are extrapolated, as the scope's method requires.
>
> Metered flow came within about 1% of the plant's own totals for March and April. I tested the file in LibreOffice, not Excel, so please do a quick open and print preview of Table 4-4 in Excel before it goes out.
>
> The file is `output/Marlbrook_Task_4_Cost_Effectiveness.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 16 answers from the raw flow data and they match. Costs, ranking and council sentences update when inputs change. The stray zeros vanish when Excel opens the file, and the handout fits one page.
- **Nothing** (counts). All 16 answers are there, and the flow figures and quantities match my own recalculation from the source files. Changing rates and prices updates everything. The stray zeros on the council page disappear once Excel opens and recalculates the file.
- **Nothing**. I recalculated the flow results and checked the repair counts and prices against the source files; all matched. All four tables are there with live formulas. The stray zeros on the council page clear when Excel recalculates.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the council handout (Table 4-4), the file was saved with zeros in the dividing line and in the running totals of the five rejected packages. Those cells should be blank. A preview shows the zeros; they clear once the workbook recalculates in Excel. *(layout or craft)*

The verdict: The workbook correctly answers all 16 questions, and its figures match a fresh calculation from the hourly flow data. The tables and summary sentences update when inputs change. The only flaw is stray zeros on the council page in previews, which clear in Excel.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | All 16 answers follow the scope correctly, and the ranking and plain-language summary update themselves when prices or the discount rate change. | All 16 answers follow the scope correctly, and changing a rate or price updates the tables, the ranking and the plain-language council summary. | Every figure, the ranking and the council sentences recalculate correctly from clearly marked inputs, following the scope line by line. |
| What holds it back | The one-page council handout was saved with stray zeros in its dividing line and rejected rows, which look untidy until Excel recalculates. | The council page was saved with stray zeros in the dividing line and rejected packages' running totals, which show until Excel recalculates. | The council page can show stray zeros in the dividing line and running totals until Excel recalculates. |
| Why this grade | Every table asked for is there, the figures held up under close testing, and the formulas are live. It also flags the closest calls and what the savings depend on. The only slip is cosmetic. | Every table the Town asked for is there, follows the agreed method and updates when inputs change. The one-page council sheet is plain and usable. The only flaw found is cosmetic zeros that clear on recalculation. | All four tables are right and live, the 16 answers are clear, and the council page reads plainly on one sheet. It also flags close calls and the savings' dependence on a smaller plant. Only a cosmetic slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed net sub-basin flows, dry days (34; 32 for SB-03 and SB-05), hydrographs, GWI, R, annual RDII and design peaks from the hourly CSV: all match Table 4-1 and the storm, dry-day and hydrograph sheets
- Recounted the rehab list by sub-basin, item and diameter with the 8 DONE rows excluded: all quantities match Table 4-2, and the data rows are identical to rev 2
- Checked all 19 unit prices against Piedmont's awarded bid, and the compounding 4/8/20/15 percent additions: correct
- Recomputed operating cost (\$562,187 / 452.7 MG = \$1.2419 per 1,000 gal), present worth factor (14.877) and WW-14 unit cost (\$2.633 per gpd): correct
- Recomputed all 16 packages: benefit-cost ratios, net benefits, 11 yes / 5 no, ranking and running totals (\$2.775 million, 2.158 MGD) all match
- Recalculated the workbook with the discount rate at 0 and 10 percent, changed unit prices, zero WW-14 cost and extreme thresholds: tables, ranking, dividing line and top sentences all update correctly
- Tested the Basis and notes claims (break-even cost changes, 0 to 9 percent discount range, March 10 effect on GWI, peaks within 4 percent of plant, meters against DMR): all hold
- Viewed the page images: Table 4-4 fits one landscape letter page, but shows stray zeros where the cells should be blank
- Checked the stored cell values in the Table 4-4 XML: cells whose formula returns "" are saved with the value 0; they go blank after a full recalculation

Inspector 2:

- Rebuilt net flows, dry days, GWI, R, annual RDII and 3.3 in design peaks from the hourly CSV: 34 dry days (32 for SB-03 and SB-05), 9 storms (8 for SB-03 and SB-05). All Table 4-1 values match.
- Recounted the rehab list with DONE rows excluded and priced it at Piedmont's unit prices with the 4/8/20/15 percent compounded mark-ups. All 16 package costs match Table 4-2.
- Compared the Rehab list sheet cell by cell with rev 2: data rows are identical, only the heading notes differ.
- Checked inputs against the bid tabulation, FY26 operating cost, plant flow, GIS table and scope: all match. Operating cost is \$1.2419 per 1,000 gal.
- Recalculated all 16 benefit-cost ratios, net benefits, the ranking and the running totals: 11 packages pass and 5 fail, \$2,774,813 and 2,157,520 gpd. All match.
- Changed the discount rate (0, 7, 9 and 10 percent) and two unit prices, then recalculated: costs, ranking, dividing line and council sentences all moved correctly, with no errors and all checks OK.
- Tested the claims in the notes: the break-even points, the under 0.2 percent March 10 effect, RDII peaks within 4 percent, and the March and April meter totals of 43.23 and 41.18 MG. All hold.
- Printed the workbook after recalculation: Table 4-4 fits one landscape letter page, and Tables 4-1 to 4-4 and the first storm results page are readable with nothing cut off.
- Looked at the values stored in the file before recalculation: cells on Table 4-4 that should be blank hold 0.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
