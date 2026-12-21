# Size and rank wave 2 delivery markets

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Market Research Analysts and Marketing Specialists](../README.md) › everyday assignment for O\*NET task 5433

> **O\*NET task:** Collect and analyze data on customer demographics, preferences, needs, and buying habits to identify potential markets and factors affecting product demand.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Profile which members adopted a farm retailer's feed delivery pilot, isolate what drives demand, and rank 24 candidate store markets to choose five. |
|:---|:---|
| Employer (invented) | Bruneau Ranch & Home Supply, Boise, ID |
| To hand over | Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 25 minutes, 27 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#barn-door-wave2** · Tuesday, September 8, 2026
>
> **Sharon Matthews** 8:12 AM  
> Kai, I need the demand analysis for Barn Door wave 2 by noon Friday. Gabriel, Earl and I choose stores on Monday. One Excel workbook. The five files are in the folder.
>
> **Sharon Matthews** 8:16 AM  
> It has to have:
> 1. Who adopted in the pilot. Adoption rate, member count and index to the pilot average, for every demographic and buying-habit field in the extract.
> 2. What actually drives it. Income, acreage, pounds and drive time all move together, so show me which ones still count with the others held constant. Fee goes in too.
> 3. What members told us they need, from the August survey. Keep users, people who tried it or signed up, and people who never signed up apart. For the last group, what's stopping them, and does it differ by fee?
> 4. All 24 candidate stores sized at \$9.95 and ranked: eligible members, expected adopters, orders a week, sales a week. Then the five you'd open.
>
> **Gabriel Stallworth** 8:21 AM  
> Definitions are in the program sheet. Use those, please, not your own. Rank on orders a week and mark which stores clear the route minimum. Keep Yakima and Elko in the ranking even though their yards aren't cleared. I want to see what we're giving up.
>
> **Priya Jimenez** 8:27 AM  
> Band pounds and drive time however the data tells you to, but keep the same bands on every tab. I'll be picking bag sizes off this.
>
> **Sharon Matthews** 8:33 AM  
> Front tab: the five stores, why those five, and how sure you are. It has to print on one page, because that's the page I'll hand round on Monday. Put the base count next to every rate, and don't draw anything from a group under 50 members. I will be asked how the store numbers were built, so leave the working in the workbook where I can follow it from pilot rate to store total.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [barn\_door\_program\_sheet.docx](inputs/barn_door_program_sheet.docx) · Word document, 38 KB
- [member\_extract\_20260830.csv](inputs/member_extract_20260830.csv) · CSV table, 1.6 MB
- [member\_extract\_layout.xlsx](inputs/member_extract_layout.xlsx) · Excel workbook, 7 KB
- [pilot\_member\_survey\_aug2026.xlsx](inputs/pilot_member_survey_aug2026.xlsx) · Excel workbook, 55 KB
- [wave2\_store\_list.xlsx](inputs/wave2_store_list.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Barn\_Door\_Wave2\_Demand\_Analysis.xlsx](output/Barn_Door_Wave2_Demand_Analysis.xlsx) · Excel workbook, 1.4 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sharon, the wave 2 demand workbook is done. I'd open Kalispell, Ellensburg, Missoula, Idaho Falls and Twin Falls. The front tab, Decision, prints on one page for Monday.
>
> | Store | Eligible members | Expected adopters | Orders a week (likely range) | Sales a week |
> |---|---|---|---|---|
> | Kalispell | 4,889 | 506 | 138 (110–172) | \$10,057 |
> | Ellensburg | 4,423 | 465 | 130 (104–164) | \$9,685 |
> | Missoula | 5,553 | 483 | 129 (104–160) | \$9,180 |
> | Idaho Falls | 6,138 | 473 | 126 (100–157) | \$8,949 |
> | Twin Falls | 5,732 | 464 | 122 (98–152) | \$8,622 |
>
> **How sure**
> - **Clearing 80 orders a week:** very sure for all five.
> - **Being the best five:** fairly sure. At least four of them held in about 9 of 10 simulated outcomes, and all five in about 4 of 10. Twin Falls is the least certain. Pocatello, at 99 orders, is the reserve.
> - **Early weeks:** these figures are the pace 30 weeks after opening. At the \$9.95 pilot stores, weeks 1 to 22 ran at about 80% of that pace.
>
> **Your questions**
> - **What drives adoption:** drive time, pounds and fee still count with the others held constant. Income and acreage drop out. The fee result rests on four stores against four.
> - **Why people never signed up:** 31% of 545 didn't know about delivery, about the same at both fees. The fee stopped 26% of 301 at \$9.95, against 13% of 244 at \$5.95.
>
> **Gabriel:** 14 stores clear the route minimum, 13 of them with cleared yards. Yakima would rank second at 137 orders, about 15 a week more than Twin Falls. Elko, at 77, falls just short.
>
> **Priya:** the bands are under 250, 250–1,099, and 1,100 lb and over, and 1–10, 11–20, 21–35 and 36–45 minutes. Pounds per order are my estimate from dollars, because the files have no bag or item data. Check them against order lines before you pick sizes.
>
> **Two things to know**
> - I added site or app use to the sizing because those members adopt at about twice the rate. The program sheet definitions are unchanged.
> - The data tabs hold individual member records without card numbers. The Notes tab says how to strip them before the file leaves the team.
>
> To show how a store number was built, pick the store on the "Working 3 One store" tab. It runs from pilot rate to store total.
>
> The workbook is `output/Barn_Door_Wave2_Demand_Analysis.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 4 |
| Without it | 12 minutes | 1 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every request, follows the company's definitions, and shows how each store total was built. The five stores hold up under several checks. The known slips are small wording or side-note errors that change no decision.
- **Nothing** (the middle answer). The five stores, ranking and order forecasts hold up, the working can be followed, and the front page prints on one sheet. The confirmed faults are loose labels and small side figures that change no decision.
- **10 minutes**. The five stores, their ranking and the working behind them hold up. But the page to be handed round overstates the evidence about fivefold, and Sharon specifically asked for true counts. The other slips change no decision.
  - On the front page, stop calling the scaled-up store totals the base, and show the number of member records actually counted beside each store's rate. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Rename the front-page column "Estimated eligible members", add a column beside it showing records actually counted (Kalispell 978) for all nine stores and the total, then recheck the one-page print.
- **12 minutes** (counts). On the front page, drop "(base)" from the store-total heading, add a column showing members actually counted per store (already on the ranking tab), and recheck it prints on one page.
- **12 minutes**. On the front page, rename that column "Eligible members (whole store)", add a column beside it with the records actually counted, from the ranking tab, and recheck the one-page print.

**Confirmed mistakes**

Mistakes that matter:

1. The front page heads its scaled-up store totals "Eligible members (base)". Kalispell shows 4,889, but only 978 member records were counted. Sharon asked for the base beside every rate, so the page makes the evidence look about five times larger than it is. *(wording)*

Slips that would do no harm:

1. The survey note compares people who replied with "those who did not reply" (19% aged 65 and over). That 19% covers every other member who never signed up, many never invited. The files do not show who was invited, so non-repliers cannot be identified. *(fact or figure)*
2. The How sure tab says using one adoption rate for every store would pick Meridian and Pocatello. Its own table puts Coeur d'Alene (110.2) just ahead of Pocatello (110.0), so the second store should be Coeur d'Alene. The recommended five do not change. *(fact or figure)*
3. The link between income and acreage is given as 0.23. That treats members of unknown income as if they were the highest earners; without them it is 0.28. The conclusion that neither drives adoption still holds. *(fact or figure)*
4. The Notes tab says 1,495 members live more than 45 minutes from their store. The extract shows 1,491. The store sizing uses the correct members, so no result changes. *(fact or figure)*
5. The store ranking chart says the dashed line marks the 80-order minimum, but an identical red dashed line also appears at 160, where it means nothing. *(layout or craft)*

The verdict: The store choice, ranking and sizing are sound, match the source files and can be traced step by step. The main fault is on the front page, where scaled-up member totals are labelled as the base; the other errors are small and change no decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It sizes each store from its own members' habits and lets Sharon follow any store step by step from pilot rate to weekly orders. | Sizes every store from its own mix of members, with live working that can be followed from pilot rate to store total. | It sizes each store from its own mix of members, tests the method on the pilot stores, and lets Sharon trace any store from rate to total. |
| What holds it back | The front page labels scaled-up store totals as the base, making the evidence look about five times larger than the members actually counted. | The front page labels scaled-up store totals as the base, making the evidence behind each store's rate look five times larger. | The front page labels scaled-up store totals as the "base", so the evidence looks about five times larger than the members actually counted. |
| Why this grade | The five stores held up when I recalculated them a simpler way. Every request is answered, confidence is tested honestly and the working is traceable. The mislabelled base needs a quick heading fix but changes no decision. | It answers every request, picks five well-supported stores, tests the forecast against real pilot results and shows its working. The mislabelled base on the front page needs a quick fix but changes no store choice. | Every request is answered, the five stores hold up under several methods, and the working can be followed. The mislabelled base on the front page needs a quick fix but changes no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The five stores, ranking and workings answer every request and can be traced step by step. The faults are small wording and labelling slips; the correct figures sit in the tables, and none changes which stores to open.
- **Nothing** (the middle answer). The five stores, ranking and order estimates follow the program's definitions and can be traced step by step. The faults are a loose column label and a few side remarks; the correct figures sit in the tables, and Monday's choice is unaffected.
- **Nothing**. The five stores, ranking and sizing hold up, follow the program definitions and can be traced step by step. The faults are labels and side notes; the true counts sit on the next tab, and no decision changes.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Relabel the front-page column as full-store estimates, add the real member-record count beside each rate from the ranking tab, match the message's table, and recheck the one-page print. (12 minutes)
  - Rewrite the survey headline, front-page survey line and message to include "I am in the store anyway" (108 of 545, level with the fee), with its share at each fee. (10 minutes)
- **25 minutes** (counts)
  - Rename the front-page column as estimated full-store members, add each store's true sampled-member count beside its rate, match the message table, and recheck the one-page print. (15 minutes)
  - Reword the survey headline, message and front-page survey line to add "I am in the store anyway" (20% of 545), noting it beats the fee at \$5.95 stores. (10 minutes)
- **27 minutes**
  - Rename the front-page column as full-store estimates, add a column with the actual member records behind each rate (Kalispell 978) for every store listed, and check it still prints on one page. (15 minutes)
  - Rewrite the survey headline, front-page survey line and message to include "I am in the store anyway" (108 of 545, 20% at both fees), noting it beats the fee at \$5.95 stores. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The front page labels a column "Eligible members (base)" but shows full-store estimates, about five times the member records behind each rate. Kalispell shows 4,889; its real base is 978. Sharon asked for the true base beside every rate. *(fact or figure)*
2. The survey headline and message name not knowing about delivery and the fee as what stops people signing up. They omit "I am in the store anyway", which ties with the fee at 108 of 545 and beats it at \$5.95 stores. *(missing)*

Slips that would do no harm:

1. A survey note compares the age of people who replied with "those who did not reply". The 19% figure actually covers everyone without a response, about half of whom were never sent the survey, so the files cannot support that comparison. *(reasoning or advice)*
2. The note on how income and acreage move together gives a correlation of 0.23. It treats "unknown income" as the highest income band; leaving unknowns out gives 0.28. The finding that income drops out still holds. *(fact or figure)*
3. The text on alternative methods says the simplest one would pick Meridian and Pocatello. Its own table puts Coeur d'Alene (110.2 orders) just ahead of Pocatello (110.0), so the second store should be Coeur d'Alene. *(fact or figure)*
4. The Notes tab says 1,495 members live more than 45 minutes from their store. The file gives 1,491. The store sizing uses the correct counts. *(fact or figure)*

The verdict: The five stores, the ranking and the order and sales estimates are sound, and the working can be followed. But the front page mislabels estimated store totals as sample bases, and the survey summary leaves out a barrier that ties with the fee.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It sizes all 24 stores from each store's own member mix, tests the method on the pilot stores, and says plainly how sure it is. | Sizes every store by its own member mix, tests the method on pilot stores, and lets the reader trace any store from pilot rate to total. | It sizes each store on its own member mix, tests the method against the pilot stores, and shows every step from pilot rate to store total. |
| What holds it back | The front page labels full-store estimates as the base, and the survey headline omits "in the store anyway", a reason tied with the fee. | The front page labels scaled-up full-store member estimates as the base, so the true sample behind each store's rate is not shown beside it. | The front page labels scaled-up store estimates as the base count, so the handout overstates the evidence behind each rate about fivefold. |
| Why this grade | Every question is answered, the five stores hold up under several methods, and the working can be traced. The mislabelled base column and incomplete survey headline are quick fixes that do not change the decision. | The five stores are well supported, the uncertainty is tested and stated plainly, and every request is answered. The mislabelled base column and incomplete survey headline need quick fixes but change no decision. | The five stores are well supported, definitions are followed, and confidence is tested and stated honestly. The mislabelled base column and incomplete survey headline need quick fixes but change no decision. Most professionals would test and explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt eligibility, adopters and pilot rates from the extract: 6,824 eligible, 689 adopters, 10.1%; 277 of 3,565 at \$9.95. All match, as do all eight pilot store rates.
- Refitted the sizing regression (fee, drive, pounds, site or app use): every coefficient on Working 1 matches.
- Re-sized all 24 stores: expected adopters match for all 24, and orders match to 0.1. Rank order, the five picks and the 14 and 13 stores over the minimum are right.
- Refitted the 14-field model: odds ratios and likelihood-ratio p-values match (income 0.28, acreage 0.66). Held-constant rates match for the fields checked: fee, drive, pounds, income, acreage and site use.
- Checked order rate and average order by pounds band, the 80% early-weeks pace and the 12 of 609 one-order figure: all match.
- Searched band cut points on my own grid: 10/20/35 minutes and 250/1,100 lb fit best.
- Repeated the leave-one-store-out test: same misses, 11% on average, Colville worst at -25%.
- Ran my own simulation: at least four of five in 80-89% of runs, all five in 24-39%. The stated 89% and 36% are within reach.
- Re-ran alternative sizings B, D, E and F, plus versions with income added and with site use dropped: the same five cleared stores lead each time.
- Recounted all survey questions by status, and Q2 by fee: all counts and fee-difference verdicts match.
- Changed the store picker on Working 3 to Elko and recalculated: the tab follows, all checks say Matches, no formula errors.
- Looked at most of the page images, including the front tab: it prints on one page and those viewed are readable.
- Checked yard status, dates, fees, delivery days and definitions against the store list and program sheet: correct.

Inspector 2:

- Rebuilt eligibility, adopters and adoption rates from the extract using the program sheet definitions: 6,824 eligible, 689 adopters, 7.8% at \$9.95 and 12.6% at \$5.95. All match.
- Refitted the sizing regression and the 14-field regression. Coefficients, odds ratios and luck figures match.
- Re-sized all 24 stores independently. Adopters, orders a week, sales a week and rank match for every store, and the five picks hold.
- Checked order rate and average order by pounds band at the \$9.95 stores (90, 287 and 220 orders; 61, 140 and 76 adopters). They match.
- Repeated the leave-one-store-out test. Predicted and actual orders match, including the 11% average miss and Colville at 25% under.
- Re-ran alternative methods B, C, E, F and H. The numbers match, but the sentence describing method H is wrong.
- Approximated the simulation using the pilot-store misses. The ranges and top-five odds are plausible.
- Re-tabulated the survey: all 941 records match the extract, and Q1 to Q4 counts and fee splits match. Two statements about the results do not hold.
- Compared the pilot and candidate data tabs with the CSV row by row: no mismatches.
- Found no error values in any tab. Ranking, count and store-trace formulas are live.
- Looked at the page images: the Decision tab prints on one portrait page and everything is readable.
- Recounted the figures on the Notes tab: the count of members over 45 minutes away is off by 4.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pilot base: 6,824 eligible sampled members (geocoded, 45 minutes or less) and 689 adopters (two or more delivered orders), a 10.1% adoption rate. By fee: 12.6% at \$5.95 (412 of 3,259) and 7.8% at \$9.95 (277 of 3,565).
   - The work **agrees**
2. Strongest profile gaps, index to the pilot average with the bands used here: drive 30 to 45 minutes 201 against under 10 minutes 49; 1,000 to 2,499 lb a year 210 against under 250 lb 56; 2,500 lb and over 180; horse owners 197; online users 137; 5 to 19.9 acres 144; 20 acres and over 172; income \$150,000 and over 144.
   - The work **agrees**
3. Factors that hold with the others constant (logistic regression odds ratios): drive time about 1.5, 3.2 and 4.6 against under 10 minutes; pounds about 1.9, 3.3 and 2.3 against under 250 lb; online use about 2.4; horses about 1.6; age 65 and over about 1.45 (weaker, p about 0.02); \$9.95 fee about 0.56. Income, acreage, home ownership, poultry, livestock, pet, trips and card tenure are not significant once these are in.
   - The work **agrees**
4. Order economics for adopters, last 8 weeks: 0.273 orders per adopter per week and an average order of \$72.69. Both rise with pounds bought: 0.19 orders a week under 250 lb to 0.43 at 2,500 lb and over.
   - The work **differs, and the work is right**: Uses only \$9.95 adopters (0.269 orders, \$71.58), which suits wave 2; the pooled figures also reproduce.
5. Five stores to open: Kalispell, Missoula, Ellensburg, Idaho Falls and Twin Falls. At \$9.95 they come to about 141, 132, 130, 127 and 124 orders a week and about \$10,400, \$9,600, \$9,700, \$9,200 and \$8,800 a week in sales. Order within the five depends on method; the set of five was the same under every method tried, with the next cleared store (Pocatello) near 100. Rates from the \$9.95 pilot stores, or a model with fee in it, are needed; pooled pilot rates overstate volume by about 25% to 30%.
   - The work **agrees**
6. Yakima would place in the top few at about 140 orders and \$10,200 a week but its yard is not cleared before October 2027, so it cannot be chosen. Elko is about 77 orders a week, near or just under the route minimum.
   - The work **agrees**
7. About 14 of the 24 stores reach the 80-order route minimum (13 of them with cleared yards, down to Walla Walla at about 85). Elko and Burley sit within a few orders of the line and can move with the method. Meridian has the largest active member base of the 24 but ranks about 12th, at about 88 orders.
   - The work **agrees**
8. Survey (941 completes: 317 users, 79 tried or signed up, 545 never signed up). Users care most about saving the drive (31%) and not lifting (27%); those who never signed up care most about lowest price (27%) and choosing in person (22%). Main barrier for those who never signed up is not knowing about the service (31%: 32% at \$5.95, 30% at \$9.95). The fee is named by 13% at \$5.95 (base 244) and 26% at \$9.95 (base 301). The tried group splits to 39 and 40 by fee, under the 50-member floor.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
