# Model FY27 diesel and toll scenarios

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 20003

> **O\*NET task:** Create models or scenarios to predict the impact of changing circumstances, such as fuel costs, road pricing, energy taxes, or carbon emissions legislation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel model showing how four diesel price cases and three toll cases would change next year's net fuel and toll cost for a building-products distributor's Florida/Georgia region. |
|:---|:---|
| Employer (invented) | Tidewell Building Products, Tampa, FL |
| To hand over | Excel scenario model with one-page front tab |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **20 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#fy27-transpo-budget**, Wednesday, August 19, 2026
>
> **Melissa Moretti** 9:52 AM  
> hey, need the FY27 fuel + toll scenario model for FL/GA. Gerald Wang has budget review Monday and the first thing he asks will be what happens to us if diesel runs
>
> **Melissa Moretti** 9:54 AM  
> one Excel workbook. Chris's four diesel cases x his three toll cases, by month Oct-Sep, split by own fleet fuel, Kestrel FSC, flatbed FSC, LTL FSC, tolls, less what we bill back to customers. show net and the gap to Base. inputs on their own tab so I can change a price or a growth % and it all moves
>
> **Christopher Ross** 9:58 AM  
> my diesel numbers are U.S. average. for Lower Atlantic just carry the spread from the tracker, it's been steady. monthly average price is fine for the FSC tables, no need to go weekly. volumes = last 12 mo actuals x my growth %
>
> **Melissa Moretti** 10:03 AM  
> front tab = one page I can put up on screen for Gerald. he'll want
> - FY total for each case
> - what 10 cents a gallon is worth to us net, up or down from Base
> - how much more per billed delivery we'd need to charge in High to land back at Base net
>
> **Melissa Moretti** 10:04 AM  
> run it against the last 12 mo actuals too and show that in there, so nobody argues with me about whether it's right
>
> **Melissa Moretti** 10:06 AM  
> fuel and tolls only, not linehaul or Kestrel's fixed/mileage. Leticia's tractor swap is in her email, Kestrel's amendment is in the carrier pdf. walking into another mtg. everything's in the folder, need it by noon Friday. thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FY27\_budget\_assumptions\_rev3.xlsx](inputs/FY27_budget_assumptions_rev3.xlsx) · Excel workbook, 8 KB
- [Perry\_fuel\_file\_and\_tractor\_swap.eml](inputs/Perry_fuel_file_and_tractor_swap.eml) · email, 2 KB
- [bulletin\_25-31\_delivery\_fuel\_surcharge.pdf](inputs/bulletin_25-31_delivery_fuel_surcharge.pdf) · PDF, 3 KB
- [carrier\_fuel\_surcharge\_exhibits.pdf](inputs/carrier_fuel_surcharge_exhibits.pdf) · PDF, 9 KB
- [diesel\_price\_tracker.xlsx](inputs/diesel_price_tracker.xlsx) · Excel workbook, 8 KB
- [fleet\_fuel\_by\_unit\_Aug25-Jul26.csv](inputs/fleet_fuel_by_unit_Aug25-Jul26.csv) · CSV table, 153 KB
- [freight\_pay\_Aug25-Jul26.xlsx](inputs/freight_pay_Aug25-Jul26.xlsx) · Excel workbook, 26 KB
- [tolls\_and\_deliveries\_Aug25-Jul26.xlsx](inputs/tolls_and_deliveries_Aug25-Jul26.xlsx) · Excel workbook, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FY27\_Fuel\_Toll\_Scenario\_Model\_FLGA.xlsx](output/FY27_Fuel_Toll_Scenario_Model_FLGA.xlsx) · Excel workbook, 267 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Melissa, the FY27 fuel and toll workbook is ready. If diesel runs to Chris's High case, we net **\$1.06M more than Base (+18%)**. Customers cover about 34 cents of each extra dollar.
>
> **FY27 net, \$K**
>
> | Diesel case | Current tolls | Indexed (+3.2%) | Truck increase (+9%, rebate ends) | Gap to Base at current tolls |
> |---|---|---|---|---|
> | Low | 5,122 | 5,135 | 5,178 | -612 |
> | **Base** | **5,734** | 5,747 | 5,789 | n/a |
> | High | 6,791 | 6,804 | 6,846 | +1,057 |
> | Storm | 6,235 | 6,248 | 6,290 | +501 |
>
> **10 cents a gallon**
> - Up 10 cents from Base costs us \$187K net; down 10 cents saves \$148K.
> - They differ because our delivery surcharge only moves every 25 cents, so a small rise brings back very little.
> - Over the whole move to High it averages **\$134K per 10 cents**. If Gerald starts multiplying, use that one.
>
> **Charge to get High back to Base**
> - It takes **\$10.66 more per billed delivery**, all year from October. If it starts in January, it's \$14.01.
> - That is on top of the \$15.24 average the surcharge table already bills in High. It assumes we lose no billed deliveries.
> - Pricing would have to issue a new bulletin, because the table stops at \$18.
>
> **Against last year's actuals**
> - The model gives \$5,658K net against \$5,655K actual, or 0.1% high. The worst single month is off 0.5%.
> - The carrier surcharges and customer billing are the real proof. Own-fleet fuel uses a discount set from those same 12 months, and tolls tie by design.
> - This shows the rates and tables are right. It doesn't test Chris's prices or growth.
>
> **What I assumed**
> - **Lower Atlantic price:** 8.0 cents under U.S. average, from the tracker.
> - **Own-fleet fuel price:** 18.6 cents under Lower Atlantic, tank and card blended.
> - **Tractor swap:** all 14 new tractors start February 1. The swap saves \$104K in Base.
> - **Kestrel:** the amendment starts January 1 and saves \$75K in Base.
> - **Gadsden freight:** all on Ironwood's fuel table, as the freight file says.
>
> Prices, growth, tolls, swap and surcharge terms are all on the Inputs tab. I changed a batch of them and the results matched a separate calculation. The Notes tab has the other assumptions and the tie-out checks.
>
> Files are in output/:
> - FY27_Fuel_Toll_Scenario_Model_FLGA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt all twelve yearly totals from the source files and they match. Changed inputs carry through, and last year's check lands within 0.1%. The stray dot in one heading misleads nobody.
- **Nothing** (counts). It answers every question asked on one clear page, follows the contracts and planning figures, and matches last year's actual costs within 0.1%. The stray dot in one heading misleads nobody and changes no number.
- **Nothing**. It answers every question asked, follows the contracts and planning figures, and matches last year's actual cost within 0.1%. The only flaw is a stray dot in one heading, which misleads nobody and changes no number.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the front page, the heading over the 10-cent figures will read "What 10. cents a gallon is worth" in Excel, with a stray decimal point. It should read "10 cents". The figures beneath it are correct. *(layout or craft)*

The verdict: The workbook answers every question asked: all twelve cases by month, the 10-cent value, the extra delivery charge and a check within 0.1% of last year's actual cost. The figures hold up; the only flaw is a stray decimal point in one front-page heading.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | A live, correct model that answers all of Gerald's questions on one screen and matches last year's actual spend within 0.1 percent. | All twelve cases run live from one inputs tab, and the model reproduces last year's actual net cost to within 0.1%. | Live formulas apply every carrier and customer surcharge rule correctly, and the model lands within 0.1% of last year's actual net cost. |
| What holds it back | The front page is dense for projecting, and one heading shows a stray decimal point in Excel. | The front page is dense for a screen, and one heading will show a stray decimal point in Excel. | The front tab is crowded with small text for an on-screen page, and one heading shows a stray decimal point. |
| Why this grade | Every contract rule, the tractor swap and all twelve cases are handled correctly, and changing an input updates everything. It also warns that the 10-cent figure is lumpy, which most would miss. The only flaw is cosmetic. | It answers every question the budget reviewer will ask and handles each carrier's rules and the contract changes correctly. It also warns that the 10-cent figure is uneven, which many professionals would miss. The only confirmed slip is cosmetic. | It answers all the boss's questions on one page, with correct figures that update when inputs change. It also proves itself against last year and warns that the 10-cent figure is uneven. Only cosmetic flaws were found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every figure requested is on the front page, follows the source files, and matches last year within 0.1%. The last-year check only breaks if someone changes the customer surcharge table or fuel discount, and the workbook's headline is worded correctly.
- **Nothing** (the middle answer). I rebuilt all four diesel cases from the source files and they matched to the dollar. The front page answers every question asked. The two known faults don't affect these figures or changes to prices or growth.
- **Nothing**. I recalculated all four diesel cases and the 10-cent test from the source files and they matched. The front page is clear and correct. The shared surcharge table only matters if someone retypes it, and the message's wording slip misleads nobody.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Store last year's customer surcharge table and fuel discount separately as fixed values, point the last-year check at them, label both sets, then test that changing FY27 terms leaves it unchanged.
- **20 minutes** (counts). Store last year's customer surcharge table and fuel discount in separate fixed cells, point the last-year check at them, then confirm that changing FY27 terms leaves it unchanged.
- **25 minutes**. Add a separate, labelled copy of last year's customer surcharge table and fuel discount, point the last-year check at it, then change the FY27 terms to confirm the check holds.

### Confirmed mistakes

Mistakes that matter:

1. The check against last year uses the same editable customer surcharge table and fuel discount as the FY27 forecast. Entering a new FY27 surcharge table rewrites last year's modeled billing, so the front page wrongly shows a mismatch. Last year's terms should be held separately. *(does not work)*

Slips that would do no harm:

1. The message opens by saying that in the High case "we net \$1.06M more than Base", which reads as a gain. It should say net cost is \$1.06M higher, as the workbook does. *(wording)*

The verdict: The workbook answers every question asked, its figures hold up, and it matches last year's actual cost within 0.1%. Its one real weakness is that entering a new customer surcharge table also changes last year's comparison, making a sound model look wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It applies every carrier, customer and toll rule correctly by month, and proves the rates against last year's bills to within 0.1%. | All four diesel cases matched an independent rebuild from the source files to the dollar, with every contract and timing detail handled correctly. | All twelve cases run by month on live formulas with the contract rules read correctly, and last year's actuals are matched within 0.1%. |
| What holds it back | Last year's check shares the editable customer surcharge table, so entering a new FY27 table makes the front page show a false mismatch. | Changing the FY27 customer surcharge table also rewrites last year's check, so the front page would then show a false mismatch. | The check against last year shares the editable FY27 surcharge table and fuel discount, so changing those makes the proof falsely show a mismatch. |
| Why this grade | All three of Gerald's questions are answered on one page from a live model that handles the traps most people miss. The shared surcharge table only causes trouble if someone edits it, and the delivered figures hold. | The numbers are right, all her questions are answered on one page, and the model updates from one inputs tab. The flaw in last year's check appears only if the surcharge table is edited. | It answers every question the budget reviewer will ask, catches the traps in the source files, and proves itself against last year. The one real flaw appears only when surcharge terms are edited, and delivered figures are unaffected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 12 cases independently from the raw inputs: every line and net figure matched the workbook to the dollar (Base 5,733,721; High 6,790,771; Low 5,122,212; Storm 6,234,668 at T0).
- 10-cent test: up \$186,962, down \$147,964, average across the move to High \$133,663. All match my own run.
- Add-on per billed delivery: \$10.66 all year and \$14.01 from January, on 99,164 billed deliveries. Both match.
- Tractor swap worth \$103,759 and Kestrel amendment worth \$74,604 in Base. Both match.
- Lower Atlantic spread (-0.0797 simple average of months) and own-fleet discount (-0.18606, gallon-weighted) recomputed. The -0.080 and -0.186 inputs are sound.
- Carrier rates and the prior-month customer surcharge, including exact step boundaries such as \$3.750: correct.
- Backtest: \$5,658K model against \$5,655K actual. The worst month is 0.49% off, as the message says.
- Data tabs compared with the input files: contract freight, Kestrel, tolls, deliveries and diesel are identical. The fuel tab has the same row count and its gallon and cost totals tie.
- Recalculated in LibreOffice with changed prices, growth, swap, toll, flex, spread and add-on start inputs. Results flowed through, and the changed-price run matched my own model.
- Changed the customer surcharge table on Inputs: FY27 moved correctly, but last year's backtest moved too and one check failed.
- Sensitivity claims in Notes (half a cent of spread under \$8,000, blended discount under \$2,000, about \$14,000 at the \$3.75 step): all hold.
- Summary page rendered: fits one page, readable, with a working chart and no error values.

Inspector 2:

- Rebuilt all 12 cases from inputs/ in separate code: every case total matched within about \$85 (the rounding of the own-fuel discount to -\$0.186).
- Own fuel: ULSD only (845,845 gal, \$2,978,377). REG and DYED excluded, all 14 swap units found at 5.72 mpg, 7.4 mpg from Feb-27. Correct.
- Kestrel 6.0/6.5 divisor, Ironwood, Cobb and Piedmont tables, prior-month customer table and \$18 cap: all agree with the exhibits and the bulletin.
- Toll cases: T1 and T2 start Jan-27, rebate handling correct, growth split PVT 2.5% / DED 4%. Matched.
- 10-cent test: +\$186,962 / -\$147,964, and \$133.7K average to High. All reproduced.
- Break-even charge: \$1,057,050 / 99,164 billed deliveries = \$10.66. The January start figure of \$14.01 follows from the workbook's formula.
- Backtest: \$5,658,277 model vs \$5,655,389 actual. Totals, worst month of 0.5% and the weekly-straddle explanation hold up.
- Swap saving (\$104K), Kestrel amendment saving (\$75K), and the notes on spread sensitivity and blended discount: recalculated and correct.
- Changed 12 inputs (price, growth, spread, swap date, mpg and units, toll case), recalculated in LibreOffice: Base net matched my separate calculation to the cent and all checks stayed OK.
- Rendered the Summary tab: it fits one page, is readable, and the chart matches the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FY27 net fuel and toll cost at current tolls (T0): Low about \$5.12M, Base about \$5.73M, High about \$6.79M, Storm about \$6.23M. Gap to Base: Low -\$612K, High +\$1,057K, Storm +\$501K. Uses same-month Aug-25 to Jul-26 volumes x growth, Lower Atlantic = U.S. average minus about \$0.08, and own-fleet price about \$0.186 under Lower Atlantic. Allow roughly 1% for averaging choices.
   - The work **agrees**
2. Base at T0 by stream: own fleet fuel about \$3.06M, Kestrel FSC about \$1.213M, flatbed FSC about \$1.586M, LTL FSC about \$319K, net tolls about \$533K, customer surcharge billed about -\$976K. High: \$3.72M, \$1.582M, \$2.075M, \$389K, \$533K, -\$1.511M.
   - The work **agrees**
3. Toll cases add the same amount in every diesel case: T1 about +\$13K, T2 about +\$55K (9% on gross plus loss of the Turnpike and CFX rebate from Jan 1, 2027). Base is about \$5.747M under T1 and \$5.789M under T2. Tolls are small next to diesel.
   - The work **agrees**
4. 10 cents a gallon from Base: up costs about \$187K net, down saves about \$148K net, averaging about \$167K (gross about \$200K). The two differ because the surcharge tables move in steps. Over wider moves of 25 to 50 cents, where the \$0.25-step customer surcharge responds, it averages about \$115K to \$126K per 10 cents.
   - The work **agrees**
5. High needs about \$10.66 more per billed delivery for the full year to return to Base net: \$1,057K / 99,164 billed deliveries (FY27). It comes on top of a High-case surcharge that already averages about \$15 and reaches the \$18 top row of Bulletin 25-31 from June to September, so Pricing would need to issue a new table.
   - The work **agrees**
6. Back-check on Aug-25 to Jul-26: model about \$5.658M net against \$5.655M actual, within 0.1% overall and about 0.3% or better on each stream. Actuals: own fleet ULSD \$2,978K, Kestrel \$1,177K, flatbed \$1,484K (including Redfern at flat 22%), LTL \$324K, tolls \$517K, customer surcharge -\$825K. Gas and dyed diesel are excluded.
   - The work **agrees**
7. The month timing of the customer surcharge matters: it is set from the prior month's Lower Atlantic average. In Storm, rates from October to March run \$10, \$14, \$18, \$18, \$16, \$12, and the gap to Base peaks in November at about \$202K.
   - The work **agrees**
8. Two dated changes are in the model: the Kestrel FSC divisor goes from 6.0 to 6.5 on January 1, 2027, and 14 tractors averaging about 5.72 mpg move to 7.4 mpg from February 2027. The swap saves about 28,300 gallons, or about \$104K, in Base. Former Redfern lanes run on the Ironwood table.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
