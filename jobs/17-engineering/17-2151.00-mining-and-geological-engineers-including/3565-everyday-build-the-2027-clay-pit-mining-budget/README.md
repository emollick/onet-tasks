# Build the 2027 clay pit mining budget

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › everyday assignment for O\*NET task 3565

> **O\*NET task:** Prepare schedules, reports, and estimates of the costs involved in developing and operating mines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule one crew across four North Carolina shale and clay pits for 2027 and estimate the monthly cost, by pit and by ton, for the budget. |
|:---|:---|
| Employer (invented) | Reedy Fork Brick Company, Greensboro, NC |
| To hand over | Excel workbook with schedule, stockpile balances, cost estimate, budget form and basis tab |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Laura Kim, Mining Engineer  
> **From:** Randy Gardner, Manager of Mining and Raw Materials  
> **cc:** Janice Freeman, Finance  
> **Date:** Monday, October 12, 2026  
> **Re:** 2027 mining schedule and budget, NC pits
>
> Laura,
>
> It's that time of year again. I need the 2027 schedule and cost estimate for our four North Carolina pits (Mayo, Wolf Island, Bear Creek, Cumnock). Bryan Simpson has the Virginia and South Carolina pits, so don't worry about those.
>
> Please put it all in one Excel workbook:
>
> - **Schedule.** Month by month, where the crew is, shifts, overburden yards, tons dug and moves. A simple bar chart across the year would be nice, since I'll tape it up in the Mayo shop.
> - **Piles.** Month-end dry tons for each material at Eden and Gulf. Hassan Espinoza and Isabella Stewart will go straight to this one.
> - **Cost estimate.** The build-up by month and by pit, with cost per dry ton to the plant pile for each pit, each plant and overall.
> - **Janice's form.** Dept 410, filled in, as its own tab with her layout left alone.
> - **Basis.** A short tab with the rates and assumptions you used, so I can answer questions without calling you.
>
> Keep the formulas live. Fuel will change at least once before this is approved and I'd like to just type in the new price.
>
> Everything should be in the folder: your cut volumes, Delia Dunn's plant needs, our planning standards, this year's crew log, the haulage and blasting quotes, and the Finance form. We're taking both quotes as they stand.
>
> I'd like it by Wednesday the 21st so I can read it over before it goes to Janice on Friday the 23rd. No cover letter needed, just the workbook.
>
> Thanks, and go easy on yourself with the formatting. It has to print readable, that's all.
>
> Randy  
> rgardner@reedyforkbrick.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_crew\_log\_Mar-Oct.csv](inputs/2026_crew_log_Mar-Oct.csv) · CSV table, 7 KB
- [2027\_plant\_raw\_material\_needs.xlsx](inputs/2027_plant_raw_material_needs.xlsx) · Excel workbook, 7 KB
- [Dept\_410\_planning\_standards\_2027.xlsx](inputs/Dept_410_planning_standards_2027.xlsx) · Excel workbook, 13 KB
- [Finance\_2027\_budget\_form\_410.xlsx](inputs/Finance_2027_budget_form_410.xlsx) · Excel workbook, 8 KB
- [Hawfields\_haulage\_quote\_2027.pdf](inputs/Hawfields_haulage_quote_2027.pdf) · PDF, 3 KB
- [NC\_pit\_cut\_volumes.xlsx](inputs/NC_pit_cut_volumes.xlsx) · Excel workbook, 7 KB
- [Uwharrie\_drill\_blast\_quote\_2027.pdf](inputs/Uwharrie_drill_blast_quote_2027.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2027\_NC\_pits\_schedule\_and\_budget.xlsx](output/2027_NC_pits_schedule_and_budget.xlsx) · Excel workbook, 89 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Randy,
>
> The 2027 workbook is ready. Operating cost comes to **\$2,121,161** for 266,100 dry tons, or **\$7.97 per dry ton** to the plant piles, before depreciation.
>
> | | Dry tons | Cost | \$ per dry ton |
> |---|---|---|---|
> | Mayo | 97,750 | \$531,218 | 5.43 |
> | Wolf Island | 48,750 | \$675,534 | 13.86 |
> | **Eden** | 146,500 | \$1,206,752 | **8.24** |
> | Bear Creek | 90,200 | \$533,658 | 5.92 |
> | Cumnock | 29,400 | \$380,751 | 12.95 |
> | **Gulf** | 119,600 | \$914,409 | **7.65** |
>
> **Schedule**
> - **Order:** The crew works Mayo, Bear Creek, Cumnock, Wolf Island, then back to Mayo, with four moves. Digging should finish about October 19.
> - **Why Mayo is dug twice:** Its whole year's tonnage in spring would overfill the Eden yard.
> - **Piles:** Every pile stays within its limits and ends the year at its target. The lowest point in tons is Cumnock at the end of June, with 5,178 dry tons against a floor of 2,500.
> - **Open shifts:** There are 23.5, including all 14 in November. Your rule is to strip only cuts we dig in 2027, so nothing can be stripped that month. October has about 7 open shifts to absorb bad weather.
>
> **Watch for**
> - **Hawfields quote:** Their prices hold only if you accept by December 1, 2026, which may come before the budget is approved. Haulage is \$435,001, our biggest cost after labor.
> - **Cumnock royalty:** It falls short of the \$18,000 minimum, so \$3,774 is added in December.
> - **Cut M-14:** I used the 9,800 bank yards on the survey sheet, which assumes this October's digging finishes as planned.
>
> **Changing fuel:** Type new prices in the yellow cells at the top of the Basis tab. There are two rows:
> - **Off-road diesel:** this is for our machines. Ten cents moves the year about \$5,400.
> - **On-highway diesel:** this drives the Hawfields surcharge. Ten cents moves the year about \$4,200, in 5-cent steps.
>
> If you change tons or rates, look at the checks at the bottom of Basis. They show CHECK if a pile or season limit breaks.
>
> I added a Shop Chart tab, a one-page week-by-week bar chart for the Mayo shop; a simpler monthly one is on Schedule. The four gray tabs at the back hold the supporting figures. On Janice's form I put Laura Kim as preparer and left the date blank.
>
> The workbook is `output/2027_NC_pits_schedule_and_budget.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five requested parts are there, the figures match the source files, and new fuel prices flow through to every total. The blank date on the Finance form changes no number or decision and is normally filled at sign-off.
- **Nothing** (counts). All five requested parts are there, figures follow the supplied rates and rules, stockpiles stay within limits, and totals agree. Fuel prices can simply be retyped. The blank date on the finance form changes nothing and can be written in when sent.
- **Nothing**. The schedule, stockpiles and costs follow the source files and agree with each other, and new fuel prices carry through correctly. The blank date on the Finance form changes nothing and can be filled in when it is sent.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Finance form names who prepared it but leaves the 'Date' line blank, and nothing says it was left for later. The memo asked for the form filled in, so it should carry the preparation date. *(missing)*

The verdict: The schedule meets every planning rule, the stockpiles stay within limits, and the \$2.12 million budget (\$7.97 per dry ton) is right and updates when fuel prices change. The only fault found is a blank date on the Finance form.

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
| What it does best | A workable one-crew schedule drives piles, costs and the Finance form through live formulas, so a new fuel price updates everything correctly. | A fully live workbook: typing a new fuel price updates every cost tab and the Finance form, and the schedule obeys every pit rule. | A fully live model that obeys every pit rule, hits all four year-end pile targets, and updates every tab when a fuel price is typed in. |
| What holds it back | The date on the Finance form is blank, and the back-up tabs push the full printout to 24 pages. | The Date line on the Finance form is blank, and the many supporting tabs make it a long print. | The Finance form's date line is blank, and the workbook runs to ten tabs, more than the manager needs to read. |
| Why this grade | Every requested tab is there, the costs I checked match the source files, and the plan obeys the pit rules. It adds a week-by-week shop chart, notice dates and live checks. The only slip is a blank date. | Everything requested is there and the figures hold up. The crew plan is workable, stockpiles stay within limits, and fuel changes carry through correctly. Week-by-week chart, call dates and live checks exceed usual practice; only a blank date is missing. | Everything requested is there and the figures hold together. The schedule works within the season, yard and move limits, fuel changes flow through correctly, and extras like call-ahead dates and built-in checks help. Only a blank date is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Costs, tonnages and schedule agree with the supplied files and planning rules. New fuel prices carry through to the finance form. The misplaced headings on the Basis tab are explained by row labels and change no figure.
- **Nothing** (counts). The schedule follows the planning rules, piles stay within limits, costs match the quotes and standards, and new fuel prices carry through to Finance's form. A few rates sit under odd headings, but their labels explain them.
- **Nothing**. The schedule follows the planning rules, the piles stay within limits, costs match the quotes and standards, and typing in new fuel prices updates everything correctly. The misplaced headings on the Basis tab are explained by their row labels.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Basis tab, some rates sit under the wrong pit headings. Cumnock's blasting prices (\$2.15 and \$3,400) appear under Mayo and Wolf Island, and the crew's after-raise rate appears under Wolf Island. The row labels explain them, and no cost is affected. *(layout or craft)*

The verdict: The workbook gives a schedule that meets every planning rule and a correct budget of about \$2.12 million, or \$7.97 per dry ton. New fuel prices carry through properly. The only flaw is a few rates placed under the wrong pit headings on the assumptions tab.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | A correct, fully live schedule and budget that obeys every pit, pile and season rule, and updates everywhere when a fuel price is typed in. | A workable one-crew schedule drives piles, costs and the Finance form through live formulas, so changing the fuel price updates everything. | A workable crew sequence respects every pit, yard and season rule and feeds a live cost model that ties exactly to Finance's form. |
| What holds it back | The Basis tab puts some rates under the wrong pit headings, so a reader answering questions from it could pause or misread. | The Basis tab puts some blasting and labor rates under the wrong pit headings, and the full workbook prints to 24 pages. | The Basis tab puts some Cumnock and crew rates under the wrong pit headings, and the workbook prints to 24 pages. |
| Why this grade | Every requested tab is there, the figures hold up, and new fuel prices carry through correctly. It also flags the quote deadline and the royalty shortfall. Most professionals would slip on at least one of the many planning rules. | Everything requested is there, and the totals agree across tabs. The schedule respects the season, pile and move rules. It also warns about the haulage quote deadline and the royalty shortfall. Only harmless labeling slips were found. | The schedule works, the costs check out, and fuel prices can be changed in one place. It handles traps such as yard overflow, minimum royalty and blast limits, and adds a useful shop chart. Only harmless labeling slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Plant use, pile change and dry tons needed by pit, worked from Dunn's file: 97,750 / 48,750 / 90,200 / 29,400, total 266,100. Matches.
- Bank yards to dig, using density, recovery and moisture: 55,157 / 38,482 / 52,749 / 15,642. Matches.
- Crew log loads per operating hour, recomputed from the raw CSV for all 8 pit and activity pairs. All match.
- Schedule order, season limits, Wolf Island after June 1, whole-cut stripping, move costs and shifts lost, and shifts available by month. All follow the planning standards.
- Month-end piles checked against floors, yard limits and year-end targets. All are within limits and end on target.
- The stated reasons (no-digging floor months, about 97,000 tons if Mayo is all dug in spring, four moves) were recomputed and hold.
- Labor: straight time, holidays, overtime, April 1 raise and 38% burden on gross wages. Matches.
- Diesel, repair, tires/undercarriage/GET, trucks parked on contract haul, 3% Hawfields surcharge, two Uwharrie shots, and the Cumnock royalty minimum of \$3,774. All match.
- Shared cost spread on working shifts, and cost per dry ton by pit, plant and overall. Matches, including \$7.97 overall.
- Recalculated in LibreOffice: the total stays at \$2,121,161, all nine checks show OK, and there are no formula errors.
- Fuel price tests: off-road +\$0.10 adds \$5,431. On-highway at 3.50, 3.89, 3.95 and 4.00 steps the surcharge correctly, and the Finance form follows.
- Raised Gulf production and the Wolf Island pile target: the checks turn to CHECK as the message says.
- Dept 410 form compared cell by cell with the original: labels, formulas, styles and column widths are unchanged, and depreciation is left blank.
- Page images of the Schedule, bar chart, Shop Chart, Piles, Cost Estimate, Finance form and Basis tabs are readable, with no overlaps that hide figures.
- Figures in the message compared with the workbook. All agree.

Inspector 2:

- Crew log: rebuilt loads per operating hour for all four pits and both activities from the CSV. All eight rates match, and the log copy matches row for row.
- Tonnage: recalculated plant use, target pile changes, dry tons and bank yards by pit. The 266,100 dry tons and 162,029 bcy match.
- Schedule rules: checked cut order, strip before dig, no stripping of cuts not dug in 2027, no Wolf Island before June 1, digging April to October only, move shifts, and start and finish at Mayo. All are met.
- Piles: checked month-end balances against floors, yard limits and year-end targets. All are within limits and end on target.
- Reasons for digging Mayo twice and for the pit order: the 97,000-ton spring pile and the months each pile would break its floor are both correct.
- Labor: checked straight, holiday and overtime hours, the April 1 raise, and 38% burden on gross wages. All are correct.
- Equipment: checked gallons, repair and tire rates per operating hour, with trucks parked when digging Cumnock and Wolf Island. They match the standards, and 54,307 gallons is confirmed.
- Hawfields haulage: 3% surcharge at \$3.90, wet-ton basis, loads per day under 125, and two-week notice dates. All are correct.
- Blasting: two shots, 15,642 bcy and \$40,431, booked in July. The three drilling days before the first shot are allowed for on the Shop Chart.
- Royalties: Wolf Island is above its minimum, and the Cumnock shortfall of \$3,774 is booked in December. Correct.
- Other cost items: accounts, months and amounts match the standards. Shared cost is spread on working shifts with move days left out, as the rule says.
- Finance form: compared cell by cell with the original. Layout, accounts, formulas and number formats are unchanged, depreciation is blank, and the total ties to the cost estimate at \$2,121,161.
- Full recalculation in LibreOffice: no value differences and no errors.
- Fuel test: 10 cents on off-road adds \$5,431 and 10 cents on on-highway adds \$4,223. The surcharge moves in full 5-cent steps and is zero at \$3.50.
- Stress tests: higher plant needs and more lost shifts correctly turn the Basis checks and the Schedule warning to CHECK.
- Page images viewed (Schedule, bar chart, Shop Chart, Piles, Cost Estimate, form, Basis, first Inputs page): readable and consistent with the figures.
- Message: its figures, dates and warnings agree with the workbook and the source files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The workbook is complete and internally consistent: schedule, piles, cost build-up, Dept 410 form and basis reconcile to the source data. The misplaced Basis rates are clearly labelled, cosmetic, and affect no cost.
- **Muse Ember (Meta): nothing**. Basis headings are misaligned for three non-pit rates, but row labels identify them clearly, formulas and totals are unaffected, and every other tab matches the request, so it can be used as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tons to dig in 2027 = plant usage + year-end target - opening pile, then dry to wet by /(1 - moisture). Dry / wet tons: Mayo 97,750 / 107,418; Bear Creek 90,200 / 100,222; Cumnock 29,400 / 31,613; Wolf Island 48,750 / 60,185. Total 266,100 dry, about 299,438 wet.
   - The work **agrees**
2. In-place yards needed = wet tons / (density x recovery): Mayo 55,157 bcy; Bear Creek 52,749; Cumnock 15,642; Wolf Island 38,482. Cuts used: M-14 to part of M-16, B-7 to part of B-9, part of C-4, W-11 to part of W-13. Whole-cut stripping is 32,600 + 24,600 + 13,100 + 12,200 = 82,500 bcy.
   - The work **agrees**
3. 2026 log averages (total loads / total operating hours), stripping and digging: Mayo 12.97 and 11.35; Bear Creek 11.70 and 10.29; Cumnock 12.99 and 12.78; Wolf Island 11.26 and 12.96 loads/hour. At 9 hours a shift: about 119.5 working shifts (Mayo 38.3, Bear Creek 37.7, Cumnock 16.5, Wolf Island 27.0) plus 6 move shifts, against 149 available, leaving about 23.5 open. Rounding up to half or whole shifts is fine.
   - The work **agrees**
4. A schedule that meets every rule: strip Mayo in March, dig part of Mayo in April, Bear Creek late April to early July, Cumnock July to early August, Wolf Island August to September, back to Mayo to finish in September and October. Mayo has to be split because its pile yard holds 75,000 dry tons. Four moves cost \$43,200 (14,800 + 6,900 + 13,900 + 7,600). All month-end piles stay between floor and maximum and finish at or above 42,000 / 48,000 / 20,000 / 36,500. Other schedules are acceptable if they meet the rules.
   - The work **agrees**
5. Crew labor for the year: straight time and holidays about \$554,639, overtime \$152,788, burden at 38% \$268,822, total about \$976,249. This does not depend on the pit schedule.
   - The work **agrees**
6. Contract haulage with a 3.0% fuel surcharge (six full \$0.05 steps from \$3.60 to \$3.90): Wolf Island about \$316,153 and Cumnock about \$118,848, total about \$435,001. Blasting: 15,642 bcy x \$2.15 + 2 shots x \$3,400 = about \$40,431.
   - The work **agrees**
7. Royalties: Wolf Island 60,185 t x \$0.55 = about \$33,102 (over its minimum). Cumnock 31,613 t x \$0.45 = \$14,226, under the \$18,000 minimum, so \$3,774 more is booked in December. Total about \$51,102.
   - The work **agrees**
8. Total 2027 operating cost before depreciation is about \$2.12 million (\$2,121,000, plus or minus 2% for rounding and timing), or about \$7.97 per dry ton. By pit, with shared cost spread on working shifts: Mayo about \$5.44, Bear Creek \$5.92, Cumnock \$12.95, Wolf Island \$13.86 per dry ton. Eden about \$1,206,800 or \$8.24 per dry ton; Gulf about \$914,300 or \$7.64. Diesel is about \$169,300.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
