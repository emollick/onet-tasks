# Update the 2026 freight cost estimator

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15900

> **O\*NET task:** Develop or maintain models for logistics uses, such as cost estimating or demand forecasting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a small distributor's freight quoting workbook for two carriers' new rates, test it on last year's shipments, and price six waiting quotes. |
|:---|:---|
| Employer (invented) | Fall Line Erosion Supply, Raleigh, NC |
| To hand over | Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **12 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Hamilton <graciela@falllineerosion.com>  
> **To:** Samantha Mendez <samantha@falllineerosion.com>  
> **Date:** Tuesday, February 17, 2026, 10:52 AM  
> **Subject:** freight estimator for March 2
>
> Samantha,
>
> Between meetings, so quick. Uwharrie's new pricing and the Sandhills deal are both signed and both start Monday, March 2. Our estimator still has last year's Uwharrie rates and nothing for Sandhills. I need a 2026 version Dylan and Malia can quote from that morning. We came up short on freight last year and I don't want to do that twice.
>
> What it needs:
>
> - Both carriers side by side on the Quote tab, and it picks the cheapest one that will take the load. Dylan should still only type ZIP, items, quantities and delivery needs.
> - Overlength. It was never in there and we pay it every time coir logs go out.
> - Nick's new pallet numbers. He weighed and measured everything in January. Use his over what's in there.
> - Diesel at 3.68 for now. Keep it a cell we can change every week.
> - A real cushion. 8% was a guess. It's only there for what we can't see at quote time: redelivery, detention, reweighs. Set it to what those ran last year as a percent of everything else on the bills, rounded up to the next half percent.
>
> Then run two things through it and leave each on its own tab:
>
> 1. Last year's shipments at the new rates, no cushion, diesel at 3.68, against what we actually paid, leaving redelivery, detention and reweighs out of both. Show me Uwharrie alone and then both carriers. I want to see if Sandhills is worth a second truck in the yard every day.
> 2. The six quotes Dylan is sitting on. He needs the carrier and the freight number for each.
>
> Send it back as one Excel workbook like the one we have, live formulas, change log filled in. Friday noon please, so Dylan can play with it before we switch.
>
> Thanks  
> Graciela
>
> Attached: Freight_Estimator_2025.xlsx, Uwharrie_Pricing_UMF-4471-26.pdf, Sandhills_Pallet_Rates_SPX-2026-038.pdf, Pallet_Data_Jan_2026.xlsx, LTL_Shipments_2025.xlsx, Quotes_On_Hold.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Freight\_Estimator\_2025.xlsx](inputs/Freight_Estimator_2025.xlsx) · Excel workbook, 20 KB
- [LTL\_Shipments\_2025.xlsx](inputs/LTL_Shipments_2025.xlsx) · Excel workbook, 32 KB
- [Pallet\_Data\_Jan\_2026.xlsx](inputs/Pallet_Data_Jan_2026.xlsx) · Excel workbook, 8 KB
- [Quotes\_On\_Hold.xlsx](inputs/Quotes_On_Hold.xlsx) · Excel workbook, 6 KB
- [Sandhills\_Pallet\_Rates\_SPX-2026-038.pdf](inputs/Sandhills_Pallet_Rates_SPX-2026-038.pdf) · PDF, 7 KB
- [Uwharrie\_Pricing\_UMF-4471-26.pdf](inputs/Uwharrie_Pricing_UMF-4471-26.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Freight\_Estimator\_2026.xlsx](output/Freight_Estimator_2026.xlsx) · Excel workbook, 145 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Graciela,
>
> The 2026 estimator is ready for Dylan and Malia to quote from on March 2. It prices both carriers side by side and picks the cheapest one that will take the load. It matches the worked examples in both carriers' agreements to the penny.
>
> **Is Sandhills worth it? Yes, but call them when you have a load for them. Don't have a truck come every day.**
>
> | Last year's 182 shipments | Cost | Against what we paid |
> |---|---|---|
> | What we paid | \$123,715 | |
> | Uwharrie alone, new rates | \$139,721 | up \$16,006 (12.9%) |
> | Both carriers | \$118,735 | down \$4,980 (4.0%) |
>
> - **Savings:** Sandhills saves \$20,986 a year against Uwharrie alone. It would have been cheapest on 111 loads, about \$189 each.
> - **Truck days:** Those loads fell on 90 days, and Uwharrie would also have been in the yard on only 21 of them. The saving is about \$233 per day they come, but only \$80 per weekday if they come every day. Their sheet says order by 11:00 a.m. and doesn't mention a daily minimum.
> - **Blankets, wattles and coir:** Uwharrie now prices by density, so our lightest freight goes up 39% with them. Sandhills wins back little of that. Most of its savings are on heavy freight.
>
> **Dylan's six quotes, diesel at 3.68, cushion included**
>
> | Quote | Customer | Carrier | Freight to quote |
> |---|---|---|---|
> | Q-26-0214 | Haw Branch | Sandhills | \$325 |
> | Q-26-0219 | Cape Fear | Sandhills | \$1,095 |
> | Q-26-0222 | Southbound | Uwharrie | \$1,055 |
> | Q-26-0223 | Mayfield | Sandhills | \$935 |
> | Q-26-0227 | Palmetto | Uwharrie | \$1,190 |
> | Q-26-0230 | J&D | Uwharrie | \$1,615 |
>
> Sandhills can't take three of them:
> - **0222:** over 8 spots, and the rolls are too long.
> - **0227:** 9 spots, and their limit is 8.
> - **0230:** they don't go to Georgia.
>
> These quotes follow the weekly diesel cell, so they will move when it changes. Last year's comparison has its own 3.68 and stays put.
>
> **Cushion is 4.0%.** Redelivery, detention and reweighs ran 3.88% of everything else on last year's bills, including the four balance-due bills. That history is all Uwharrie, so check it again once Sandhills has some months behind it.
>
> **Please confirm with Nick: how many tee post bundles go on a pallet?** His layer count gives 30, but his remark says 20 max because pallets were breaking. I used 20. None of the six quotes has tee posts. Last year's loads are priced as they actually shipped; at 20 a pallet, the Sandhills saving drops about \$490.
>
> The change log is filled in under SM, dated February 17. I added one tab you didn't ask for, 2025 shipments, with the line-by-line detail behind the comparison and the cushion. The cushion reads from that tab, so don't delete it.
>
> The file is `output/Freight_Estimator_2026.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all six waiting quotes, the 182 past shipments and the cushion from the signed price sheets, and everything matched. The one loose label mentioning wattles changes no price, carrier choice or decision.
- **Nothing** (counts). Rates, zones, pallet data, the cushion and last year's comparison all match the source files when recalculated, and the six held quotes have carriers and prices. The one mislabeled freight group changes no figure or decision.
- **Nothing**. Prices, limits, the cushion, all six quotes and last year's re-run match the signed contracts and bills when recalculated. The one mislabelled freight group changes no dollar figure and no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the 2025 re-rate tab, the label for the lightest freight group lists wattles, suggesting they take its 39.4% Uwharrie increase. Wattles shipped alone fall in the next group up, which rose 18.7%. The dollar figures are right. *(wording)*

The verdict: The workbook is ready to quote from: rates, pallet data, cushion, carrier choice, the six held quotes and last year's rerun all match the source files. The only slip is a row label that puts wattles in the wrong freight group.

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
| What it does best | It prices both carriers correctly from live formulas, enforces every carrier limit, and catches traps such as the conflicting tee-post pallet count. | Prices both carriers correctly with live formulas, refuses loads each carrier won't take, and shows the reason beside the chosen carrier and freight number. | The live quote tab prices both carriers correctly, applies every contract limit and extra charge, and explains why a carrier is ruled out. |
| What holds it back | It gives the numbers on whether Sandhills merits a daily truck but never states a plain recommendation. | The Sandhills question gets good figures, including savings per truck day, but no plain yes-or-no recommendation for Graciela. | It lays out the numbers on a second daily truck but never says plainly whether Sandhills is worth it. |
| Why this grade | Everything asked for is there and the figures hold up: rates, cushion, six quotes and last year's comparison. It can be used on March 2 as is. The only confirmed slip is a harmless label. | Rates, limits, fuel, cushion and all six quotes match the signed contracts, and the workbook recalculates properly when diesel changes. It catches traps such as the tee-post conflict. The only flaws are one loose label and no stated verdict. | Rates, cushion, six quotes and last year's comparison are right and run on live formulas. It catches traps such as the tee-post pallet limit. One loose label and no written verdict on the second truck cost little. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-priced last year's shipments independently and matched every total. Rates, pallet data, cushion and the six quotes also check out. The wattle remark is loosely worded, but the tool still picks the right carrier.
- **Nothing** (the middle answer). Rates, pallet data, cushion, last year's comparison and the six quotes follow the signed agreements. The wattle remark is wrong but touches only a few loads, and the workbook still picks the cheaper carrier correctly.
- **Nothing**. Rates, limits, pallet data, yearly totals, cushion and six quotes agree with the signed agreements and shipment log. The loose remark about wattles changes no price, carrier choice or the advice on Sandhills.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Check last year's loads by product, then reword the message bullet and tab label: blankets, coir and geotextile rolls rise 39%; wattles rise about 18%, which Sandhills more than recovers.
- **12 minutes** (counts). Check last year's loads by product, then correct the message paragraph and the table label: lightest freight is blankets, coir and geotextile rolls; wattles rise about 18%, which Sandhills more than recovers.
- **15 minutes**. Check which products fall in the lightest group, relabel that row blankets, coir and geotextile rolls, and rewrite the message bullet, giving wattles' 18% rise and Sandhills' win-back separately.

### Confirmed mistakes

Mistakes that matter:

1. The message and a comparison-tab label put straw wattles in the lightest freight, up 39% with little won back by Sandhills. Wattle-only loads rise about 18%, and Sandhills more than wins that back. The label also omits geotextile rolls, which do belong there. *(fact or figure)*

The verdict: The estimator works: rates, carrier choice, cushion, all six quotes and last year's comparison check out against the source files. The one error is in the commentary, which wrongly says wattle freight rises 39% and gains little from Sandhills.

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
| What it does best | Both carriers' rules are built in correctly with live formulas, and all six quotes and the yearly comparison can be used as they stand. | Prices both carriers correctly with live formulas, picks the cheapest that can take the load, and answers the second-truck question with savings per day. | The live estimator prices both carriers correctly, enforces their limits, and gives Dylan a usable carrier and freight figure for all six quotes. |
| What holds it back | It wrongly tells the owner that straw wattles rise 39% and gain little from Sandhills, when they rise about 18% and Sandhills wins that back. | The message wrongly groups straw wattles with freight rising 39%, when wattle-only loads rise about 18% and Sandhills more than recovers it. | The message wrongly says straw wattles rise 39% and Sandhills wins little back, which could mislead how those loads are viewed. |
| Why this grade | The calculator, six quotes, cushion and second-truck answer follow the signed agreements and can be used on March 2. The wattle remark is wrong, but it changes no quote, total or recommendation. | The calculator, cushion, yearly comparison and six quotes are right and usable on March 2. It also catches the conflicting tee post pallet count. The wattle remark is wrong but changes no price, quote or recommendation. | Rates, limits, cushion, last year's comparison and the six quotes hold up and stay live. It answers the daily truck question with savings per day. The wattle remark is wrong but changes no quote or total. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both carriers' pricing from the PDFs in independent code. Both agreement examples reproduce (\$340.03 and \$607.06).
- Compared every Uwharrie zone and Sandhills area in the Zones tab with the agreements: no differences. The three Uwharrie zone moves in the change log (279, 294, 299) are the only ones.
- Read the rate, fuel, accessorial and limit tables against the agreements: all match.
- Compared the Items tab with Nick's January sheet: all match except TP-5-10, set to 20 per pallet from his '20 max' remark and disclosed. The 11 weight changes, two new items and the removal of DB-1010 are correct.
- Re-rated all 182 shipments line by line: paid \$123,715.25, Uwharrie alone \$139,721.05, both carriers \$118,735.05. Every line matches the workbook.
- Recomputed the Sandhills case: 111 loads, 90 days, 21 days shared with Uwharrie, \$20,986 saved, \$233 per day called and \$80 per weekday. All match.
- Recomputed the cushion including the four balance-due bills: \$4,806 / \$123,715.25 = 3.88%, rounded up to 4.0%. Correct.
- Recomputed the six held quotes: carriers and amounts \$325, \$1,095, \$1,055, \$935, \$1,190 and \$1,615 all match, as do the reasons Sandhills cannot take three of them.
- Ran 68 loads through the Quote tab in LibreOffice, with random and edge cases for overlength, over-limit loads, unserved ZIPs and diesel at or off the table ends. Every carrier cost and quote matched the independent code.
- Checked the tee post note: 7 loads change at 20 per pallet, the saving drops about \$493, and PRO 4486574 goes to 11 spots. Matches the note.
- Recalculated the whole workbook: no error values and no differences from the saved values. The yard log was copied over unchanged.
- Looked at the page images of the Quote, Quotes on hold, 2025 re-rate, Items and Zones tabs and the first 2025 shipments page: nothing missing, and no overlaps that hide content.

Inspector 2:

- Transcribed both carriers' rate, zone/area, fuel and accessorial tables from the PDFs and compared them with the Rates, Zones, Fuel and Accessorials tabs: all match. The zone moves in the change log (279, 294, 299) are right.
- Compared the Items tab with Nick's January sheet: all match. The only difference is tee posts set to 20 a pallet, which the message discloses. DB-1010 is removed and both new SKUs are added.
- Rebuilt the cushion from the log: (1,900 + 2,460 + 446) / 123,715.25 = 3.88%, which rounds up to 4.0%. Correct, with the balance-due bills included.
- Re-rated all 182 shipments with my own code: Uwharrie alone \$139,721.05, both carriers \$118,735.05, Sandhills cheapest on 111 loads over 90 days, Uwharrie also in the yard on 21 of them. All match line by line.
- Re-priced the six held quotes independently: \$325, \$1,095, \$1,055, \$935, \$1,190 and \$1,615. Carriers, amounts and refusal reasons all match.
- Put 62 loads through the live Quote tab in LibreOffice, with mixed SKUs, unserved ZIPs, ZIP+4 and diesel from 2.95 to 4.60, and compared them with my own pricing: no mismatches.
- Worked the Uwharrie agreement example by hand: \$340.03, which matches the agreement.
- Re-ran the tee-post loads at 20 a pallet: 7 loads change, the saving drops about \$493, and PRO 4486574 goes to 11 spots. This matches the note.
- Checked the density-group explanation against shipment contents: the statement about wattles is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cushion is 4.0%. Redelivery, detention and reweigh charges in 2025 total \$4,806.00, including the four -BD balance-due bills. All other charges total \$123,715.25. The ratio is 3.88%, rounded up to the next half percent.
   - The work **agrees**
2. At diesel 3.68, fuel is 29.0% of linehaul for Uwharrie (3.60 to 3.70 band) and 21.5% of the pallet rate for Sandhills (3.65 to 3.70 band). Fuel does not apply to accessorials.
   - The work **agrees**
3. Rerun, Uwharrie alone: the 182 shipments of 2025 cost \$139,721.05 at 2026 rates, against \$123,715.25 paid for the same charges. That is up \$16,005.80, or 12.9%. The four -BD rows are not shipments and are not rerated.
   - The work **agrees**
4. Rerun, cheaper of both carriers: \$118,735.05, down \$4,980.20 or 4.0% from what was paid. Sandhills can take 144 of the 182 and is cheaper on 111. It saves \$20,986.00 a year against Uwharrie alone, so it is worth the second pickup.
   - The work **agrees**
5. Quotes won by Sandhills (cost, then freight to quote with 4% cushion rounded up to next \$5): Q-26-0214 \$310.29, quote \$325 (Uwharrie \$322.96). Q-26-0219 \$1,050.83, quote \$1,095 (Uwharrie \$1,079.67). Q-26-0223 \$894.75 including \$180 heavy freight, quote \$935 (Uwharrie \$1,741.29).
   - The work **agrees**
6. Quotes that must go Uwharrie: Q-26-0222 \$1,010.13, quote \$1,055 (150 in. geotextile and 9 spots rule out Sandhills; \$188 overlength). Q-26-0227 \$1,143.09, quote \$1,190 (9 spots is over Sandhills' 8). Q-26-0230 \$1,550.33, quote \$1,615 (Georgia is not served by Sandhills; \$98 overlength).
   - The work **agrees**
7. The model reproduces both carriers' printed examples: Uwharrie \$340.03 (940 lb rated as 1,000 lb at 19.53) and Sandhills \$607.06, both at diesel 3.45.
   - The work **agrees**
8. Density uses Nick's pallet heights with short pallets counted by started layers. For example, Q-26-0214 is 1,122 lb and 81.1 cu ft, so 13.83 lb/cu ft and group 2; Q-26-0219 is 3,243 lb and 497.8 cu ft, so 6.51 and group 3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
