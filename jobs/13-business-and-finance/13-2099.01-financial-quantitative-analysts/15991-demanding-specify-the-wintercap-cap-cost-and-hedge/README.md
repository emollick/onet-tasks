# Specify the WinterCap cap cost and hedge model

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15991

> **O\*NET task:** Define or recommend model specifications or data collection methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the design for a model that prices and hedges a heating-oil price cap program, with starting estimates, tests and a data collection plan. |
|:---|:---|
| Employer (invented) | Meduxnekeag Energy Company, Houlton, ME (heating oil and kerosene dealer) |
| To hand over | Word model specification of no more than 12 pages, with a supporting Excel workbook |
| Time a person needs from scratch | **70 hours** (three estimates: 70, 70, 75) |
| Left for a person after the AI | **2 hours 3 minutes**, so 97.1% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 3 minutes, 2 hours 40 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 42 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Dana Vargas  
> **From:** Charles Lawrence, Treasury Analytics  
> **Date:** Thursday, 5 March 2026  
> **Re:** WinterCap model specification, handover
>
> Dear Dana,
>
> As you know, I move to the propane division on Monday, and the WinterCap model passes to you. I regret leaving it at this stage. The Model Risk Committee is to approve the specification on 26 March, and Noah Okafor will then build the model from it in April and May, in time for the 15 June announcement.
>
> I should be grateful if you would prepare the following for the Committee, which Wanda Williams chairs:
>
> 1. The model specification, including the plan for the data we should begin to collect, as a Word document. It must meet MS-07, and Noah must be able to build from it without coming back to either of us.
> 2. A supporting workbook in Excel containing the estimates and comparisons on which the specification relies.
>
> The model will set the cap premium and enrolment fee, direct Albert Brown's hedge purchases, and produce the 1-in-20 figure that Wanda signs for the Board. Her message of 2 March sets out those uses. No fee or hedge quantity for 2026-27 is wanted at this stage. What is wanted is the form of the model, its inputs, starting parameter values with the evidence for them, the tests it must pass, and a ranked decision on every data request, with the spending it implies.
>
> In the folder you will find:
>
> - my working draft, v0.3
> - the program terms and the MS-07 standard
> - messages from Wanda (with Amanda Cooper's note) and from Sergio Montgomery
> - the data requests received, with the approved budget
> - program history, including weekly enrolment and field notes for all the data files
> - delivery tickets, futures settlements, rack and posted prices, and branch weather
> - Penhallow's option indications as of 27 February
>
> The draft represents my thinking in February. You are free to keep, amend or replace any part of it. Where you depart from it, please say so and give the reason, since several Committee members have read it.
>
> Papers close at noon on Friday, 20 March. I am sorry that I shall not be reachable once I have moved, and I have tried to leave everything you need in the folder.
>
> With thanks and good wishes,
>
> Charles Lawrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-02\_Williams\_WinterCap\_model\_use.eml](inputs/2026-03-02_Williams_WinterCap_model_use.eml) · email, 3 KB
- [2026-03-03\_Montgomery\_data\_extracts.eml](inputs/2026-03-03_Montgomery_data_extracts.eml) · email, 2 KB
- [MS-07\_Model\_Specification\_Standard.pdf](inputs/MS-07_Model_Specification_Standard.pdf) · PDF, 4 KB
- [WC-TERMS\_rev9\_WinterCap\_program\_terms.pdf](inputs/WC-TERMS_rev9_WinterCap_program_terms.pdf) · PDF, 6 KB
- [WinterCap\_model\_spec\_draft\_v0.3.docx](inputs/WinterCap_model_spec_draft_v0.3.docx) · Word document, 37 KB
- [branch\_weather\_daily.csv](inputs/branch_weather_daily.csv) · CSV table, 212 KB
- [broker\_option\_indications\_20260227.xlsx](inputs/broker_option_indications_20260227.xlsx) · Excel workbook, 6 KB
- [data\_requests\_project\_26-114.xlsx](inputs/data_requests_project_26-114.xlsx) · Excel workbook, 7 KB
- [delivery\_tickets\_sample.csv](inputs/delivery_tickets_sample.csv) · CSV table, 1.5 MB
- [ho\_futures\_settlements.csv](inputs/ho_futures_settlements.csv) · CSV table, 950 KB
- [rack\_and\_posted\_prices.xlsx](inputs/rack_and_posted_prices.xlsx) · Excel workbook, 272 KB
- [wintercap\_program\_history.xlsx](inputs/wintercap_program_history.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WinterCap\_Model\_Specification\_v1.0.docx](output/WinterCap_Model_Specification_v1.0.docx) · Word document, 521 KB
- [WinterCap\_Model\_Supporting\_Workbook.xlsx](output/WinterCap_Model_Supporting_Workbook.xlsx) · Excel workbook, 828 KB

WinterCap\_Model\_Specification\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WinterCap_Model_Specification_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WinterCap_Model_Specification_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've prepared the model specification for the Committee (Word, 9 pages against the MS-07 limit of 12) and the supporting workbook (Excel). Neither gives a fee or hedge quantity for 2026-27. Dollar figures marked "test season" only compare designs.
>
> **What changes from v0.3**
> - **Run dates:** the model runs on 15 June, weekly to 30 September, then monthly. The draft ran on 1 October, after the fee and cap were fixed.
> - **Hedge ratio:** 1.00, not 0.755. The rack file's date changed meaning in September 2020, from the day a price took effect to the day it was published. With the dates aligned, rack prices follow HO futures one for one.
> - **Enrolment:** it is now tied to price. More customers enrol when futures rise after June, and ignoring that understates average credits by about a quarter.
> - **Gallons:** about half of automatic-delivery homes now burn oil mainly in cold weather, most likely because of heat pumps. The new equation misses next-season gallons by 4.3%, against 9.9% for the draft.
> - **Parameters:** 11, against a limit of 12. The draft had 20.
>
> **Decisions for the Committee**
> 1. **Does the Board also want a limit on all-in cost?** The \$1.5 million limit leaves out what the options cost. In the test season's 1-in-20 winter, a full October purchase shows \$0.7 million on the Board's measure but \$7.3 million all-in. The proposed weekly rule, starting in June, brings the all-in figure to \$3.5 million. It has a cost: over past seasons it would have totalled about \$2.5 million more than buying in October.
> 2. **Can the closed-account extract (DR-10) start right after 26 March?** The Cardinal system is switched off on 30 June and its backups are then destroyed.
> 3. **Is the data plan approved?** It funds five requests for \$53,000 and 33 developer days, leaving \$62,000 unspent. Tank monitors are not funded: credits are paid on gallons delivered, and perfect gallons data would move the Board figure by only about \$1,000. The specification answers Amanda's note directly.
>
> **Check before filing**
> - **The 1-in-20 figure:** eleven seasons cannot prove it. The specification says how far Wanda can lean on it.
> - **Past hedges:** strikes and premiums are not on file, so the replays assume strikes at the cap and today's volatility. Albert may have the real ones.
> - **Premium and fee:** the premium has always been \$0.25, so its effect on enrolment can't be estimated, and the fee's effect can't be separated out either.
> - **My assumptions:** Noah's build time sits outside the 45 developer days. The July 2018 jump in the No. 2 rack price reflects the change to low-sulfur oil.
> - **Not yet independently checked:** the simulation results come from my prototype. The workbook has a worked case and target totals for Noah to match.
>
> Files are in output/:
> - WinterCap_Model_Specification_v1.0.docx
> - WinterCap_Model_Supporting_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The model design, evidence and tests are strong and can go forward. But one claim to the CFO misleads, a one-time data rescue has an unworkable check, and the buyer and builder lack a few rules.
  - Fix the closed-account acceptance check, which cannot work without full active-account records; fund that \$6,000 extract too and update the totals everywhere, including the message. (25 minutes)
  - Correct the claim that perfect gallons data moves the Board figure only \$1,000; state the roughly \$195,000 effect of a gallons-level error and reword the reply to Amanda. (20 minutes)
  - Add a minimum trade size or batching rule to Albert's weekly hedge purchases, since the broker normally trades 25 to 100 lots, and state the pricing risk on small trades. (25 minutes)
  - State which day replaces a Friday run when the exchange is closed, as on 19 June and 3 July 2026. (5 minutes)
  - Limit the break-even fee printout to premiums of \$0.20 to \$0.30, or make the model mark results outside that range as unreliable. (10 minutes)
  - Add the missing past-season results behind the hedge comparison table to the workbook, or remove those figures from the table, because company rules require them to be traceable. (30 minutes)
- **2 hours 3 minutes** (counts). The model design is sound, well evidenced and nearly ready to build. But one claim to the finance chief misleads, a one-chance data check cannot work as written, and the buying rule leaves practical gaps.
  - Make the closed-account data check workable before the old system is destroyed: fund the full active-account extract too, and update costs, days and tables throughout. (35 minutes)
  - Correct the claim that perfect gallons data moves the Board figure only \$1,000; state the roughly \$195,000 effect of a level error and reword the tank-monitor answer. (25 minutes)
  - Add a minimum size or batching rule for weekly hedge top-ups, since the broker's typical trades are 25 to 100 lots, and note the pricing risk. (25 minutes)
  - Put the missing past-season results for the draft rule and two alternative hedge rules into the workbook, so the comparison table can be traced. (25 minutes)
  - Limit the printed break-even fees to premiums of \$0.20 to \$0.30, or mark those outside that range as unreliable. (8 minutes)
  - State which day to use when a Friday run falls on an exchange holiday, such as 19 June or 3 July 2026. (5 minutes)
- **2 hours 40 minutes**. The model design is sound, well evidenced and nearly ready to build from. But the Committee would be misled on one key number, one irreversible data check cannot work, and the buying rule leaves practical gaps.
  - Fund the \$6,000 active-account extract, or replace the 1% ledger check with one closed accounts alone can meet; update cost and day totals throughout both files. (30 minutes)
  - Add a minimum trade size or batching rule for Albert's weekly hedge top-ups, reflecting the broker's usual 25 to 100 lots, and state the pricing risk on small trades. (45 minutes)
  - Correct the claim that perfect gallons data moves the Board figure only \$1,000; disclose the \$195,000 effect of a normal error in gallons level, and reword the tank-monitor reasoning. (25 minutes)
  - Put the season-by-season replay results behind the \$5.6, \$4.2 and \$4.7 million figures into the workbook, or remove those figures from the hedge comparison table. (40 minutes)
  - Limit the printed break-even fees to premiums of \$0.20 to \$0.30, or have the model clearly flag results outside that range as unreliable. (10 minutes)
  - State which day to run and buy when a Friday is an exchange holiday, as on 19 June and 3 July 2026. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. It tells the CFO and Amanda that perfect gallons data would move the Board figure only about \$1,000. That test removes just one random error. Its own workbook shows a normal-sized error in the gallons level moves the figure by about \$195,000, more than any other estimate. *(reasoning or advice)*
2. The closed-account extract is accepted only if gallons match the ledger within 1%. The ledger also covers active accounts, whose full tickets are not being collected. The check cannot be done before the old system is destroyed; the \$6,000 active extract should be funded too. *(does not work)*
3. The hedge rule has Albert top up weekly by month, usually just a few lots. The broker's sheet says typical trades are 25 to 100 lots. The specification never mentions this, sets no minimum or batching rule, and assumes small trades get the model price. *(reasoning or advice)*
4. The model is told to print a break-even fee for premiums from \$0.15 to \$0.50, yet the limitations section says to use it only between \$0.20 and \$0.30. Five of the eight results would be outside the valid range, with no warning to the CFO. *(reasoning or advice)*
5. Weekly runs and purchases are set for Fridays including 19 June and 3 July 2026, when the exchange is closed. No rule says which day to use instead, so the builder and buyer would have to ask, which the brief ruled out. *(missing)*
6. Several past-season results in the main hedge comparison table, such as \$5.6 million for the draft rule and \$4.2 and \$4.7 million for two alternatives, appear nowhere in the workbook. The company standard requires every reported figure to be traceable there. *(missing)*

Slips that would do no harm:

1. It says the gallons back-tests use only data available on 15 June of each year. In fact the base-load and second-heat figures were fitted on later seasons, so the 4.3% error is slightly flattering. The test would probably still pass its 6% mark. *(fact or figure)*

The verdict: A strong, well-evidenced specification that finds the draft's date error, links enrolment to price and funds sensible data. Before approval it needs fixes: a misleading \$1,000 claim about gallons, an uncheckable data test, and gaps in the hedge-buying and premium rules.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | It finds and proves the draft's hidden faults, especially the rack-date mismatch behind the 0.755 hedge ratio, and rebuilds a testable model within the standard's limits. | It finds the draft's hidden data errors, including the rack-date switch behind the wrong 0.755 hedge ratio, and proves each correction with numbers. | It finds and fixes the draft's hidden errors in rack dates, hedge ratio, contract month, heat-pump homes and price-linked enrolment, with tested evidence. |
| What holds it back | It overstates how little gallons data matters, and its weekly hedge rule ignores the broker's typical trade size and exchange holidays. | It tells the CFO perfect gallons data barely matters, though its own workbook shows a normal error in gallons level moves the Board figure about \$195,000. | It tells the CFO perfect gallons data would move the Board figure only about \$1,000, though its own workbook shows gallons-level error matters far more. |
| Why this grade | It catches data traps most analysts would miss, backs them with a largely traceable workbook, and gives the Committee clear decisions. The gaps in trading detail and one overstated claim can be fixed without redesigning the model. | It catches the traps in the old draft, meets the company standard and gives a buildable, tested design. The overstated gallons claim, holiday dates and small-lot trading need fixing, but those are short edits. | It corrects serious faults in the old draft, meets the company standard and gives a nearly buildable design. The overstated gallons claim, holiday gaps and missing trade-size rule need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the enrolment regression from the raw files: -4.409 / 1.366 / 1.311, clustered errors 0.038 / 0.042 / 0.151, left-out-season error 9.1%. All match.
- Checked Equation 1 against all 33 announced caps: largest gap \$0.0137, as stated.
- Rebuilt the 40,000-path test season from the specification and the workbook inputs. Mean credits \$1.79M, Board figure \$0.53M, all-in \$3.56M, October purchase \$0.75M / \$7.28M. All within the Known\_answer tolerances.
- Re-ran the second-heat classification on the tickets: 208 of 430 accounts against 205 reported. Close enough.
- Recomputed season gallons and the one-season-ahead forecasts. They roughly reproduce, but the 2018-19 forecast uses parameters estimated on later data.
- Checked request costs, developer days, dates and deadlines against the request list and the Montgomery email: \$53,000 and 33 days are correct.
- Traced Table 3 to the workbook: the simulation columns trace, several replay figures do not.
- Tested the effect of gallons uncertainty on the Board figure and its upper bound: large, unlike the \$1,000 quoted.
- Checked the Run B calendar against the workbook's own exchange holiday list: two run Fridays are holidays.
- Checked length (9 pages), parameter count (11) and first-page approvals against MS-07: met.

Inspector 2:

- Rebuilt the rack/HO join from source: slope 1.0026, R-sq 0.962, b2 0.0590 (pre-2018 -0.0523), dS -0.0179, b\_K 0.5413, gamma\_K 0.0509. All match.
- Re-ran the enrolment regression with season-clustered errors and leave-one-season-out: -4.409 / 1.366 / 1.311, SEs and 9.1% RMSE all match.
- Recomputed cap credits from tickets and posted prices for every season: match the workbook and, on the method in force each year, the ledger.
- Rebuilt the second-heat classification from tickets: 206 of 430 accounts above 16 (205 reported; the workbook allows 206). OK.
- Coded the simulation from the specification alone (40,000 paths): mean enrolled 16,222, mean credits \$1.77-1.78M, Board figure \$0.53M, all-in 1-in-20 \$3.50-3.53M. All within the Known\_answer tolerances.
- Re-ran the 200-draw upper bound: \$1.07M against \$1.10M reported. Then re-ran it with the gallons or enrolment parameters held exact, to see what drives it.
- Re-ran the one-season-ahead gallons test with only the data available each June: about 4.6-4.7% RMSE. The conclusion holds but the hold-out claim does not.
- Checked data-request costs, days and totals: \$53,000 / 33 days / \$62,000 / \$131,000 are right.
- Traced Table 3 to the workbook: simulation columns trace, several replay figures do not.
- Simulated the size of the weekly hedge top-ups against the broker's stated clip size.
- Viewed all nine specification pages: legible, within the 12-page limit, approval request on page 1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The draft is a starting point, not the answer. Numbers below come from the supplied files; small differences from other sound methods are fine.
   - The work **agrees**
2. PRICE. Posted price = rack in effect + zone margin. Rack = HO futures for the month after delivery + basis. Rack dates: effective date through 31 August 2020, publication date from 1 September 2020. Check: rack plus zone margin equals posted retail on the same date in every row before the switch, and on the next business day in every row after it. Same-date daily slope of Bangor No. 2 on front-month HO: 0.755 for all years (the draft), about -0.01 before the switch, about 0.99 after. With a one-day lag, the earlier period gives about 0.98. Monthly (21-day) changes give about 0.99 overall even without correction. Fully aligned daily slope is 1.00, standard error 0.004. The hedge ratio can be fixed at 1.0, which saves a parameter.
   - The work **agrees**
3. BASIS. Bangor No. 2 less the matched contract: about -\$0.049 before July 2018 and +\$0.055 since. The draft's all-years average is about +\$0.024. In December to March since 2018, No. 2 basis rises about 0.6 cents, and the K-1 spread about 2.6 cents, per degree F that the trailing 10-day average temperature is below normal (zero when warmer). Other cold measures give other slopes; sign and rough size matter. K-1 spread averages about \$0.50 across the year since 2018, \$0.47 in ordinary winter weather, \$0.73 in the coldest tenth of winter days, and peaks near \$0.93. Futures moves show no useful link with local weather.
   - The work **agrees**
4. GALLONS. Best unit is the interval between two automatic fills, since each fill replaces what was burned. Capped accounts, July 2023 on: about 0.24 gallons a day, plus 0.070 per degree day (65 F), plus 0.07 per degree day below 15 F (0.11 using all accounts). Before 2018 the last term is zero or slightly negative. A straight-line fit understates use at 0 F by about 14%. Capped use per enrolled account fell from about 660 to 760 gallons in the early seasons to about 480 to 525 in 2022-23 to 2024-25, so pooling all years without a trend overstates volume. Capped customers use roughly 4% to 12% more than standard customers. Product mix weighted to enrolment, 2021-22 on: about 75% No. 2, 15% blend, 10% K-1.
   - The work **agrees**
5. ENROLMENT. Log of weekly enrolment rate on log change in the winter strip since announcement, with level terms for the first three and last weeks: slope about 2.8, standard error about 0.2, 173 weeks, 11 seasons. With a separate term for each week it is about 2.7. Per remaining eligible account it is about 3.1. Any of these is fine. Separate weekly dummies use up the 12-parameter limit and must be counted. Strip moves from June to 1 October: 2023-24 +\$0.78; 2017-18 +\$0.18; 2019-20 +\$0.16; 2021-22 +\$0.14; 2024-25 -\$0.47.
   - The work **agrees**
6. ONE SET OF 12 THAT WORKS. Basis: No. 2 level, No. 2 cold slope, K-1 level, K-1 cold slope, residual spread (5). Gallons: daily base, degree-day slope, cold slope (3). Enrolment: base rate, early factor, late factor, price response (4). The futures ratio is fixed at 1.0, and volatilities and futures are quoted. Other selections are acceptable if counted honestly and the omitted effects are sized.
   - The work **agrees**
7. SIZE OF EFFECTS. An illustrative run for 2026-27 (unhedged, quoted volatility near 31%) gave expected credits of about \$1.7 million and a 1-in-20 figure near \$9 million. Removing the enrolment response cut expected credits by about 23%. Removing the cold effect on prices cut them by about 5%. Replacing the curved gallons response with a straight line changed them by less than 1%. So a worker who leaves out the cold-gallons term to save a parameter, and says so with its size, is right to do so. If the cap is already in the money, cold widening of basis and K-1 spread adds about \$0.2 million in an average winter and \$0.4 to \$0.6 million in the coldest, which matters against a \$1.5 million net limit. These figures are for context and are not required.
   - The work **agrees**
8. INSTRUMENT. Average price calls (AT) for the delivery month are the closest match. OH calls on the next month's contract are acceptable if the worker notes they expire three business days before the futures, leaving the last few days uncovered. A good answer adds that the program pays on each day's price, which is worth somewhat more than a call on the monthly average. The 2023-24 sample credits are about 18% lower if computed on monthly averages. Credits recorded up to 2018-19 used the monthly average, so they should be recomputed on current terms before any comparison.
   - The work **agrees**
9. TESTING. With 11 seasons and a correct 1-in-20 model, the chance of no exceedance is 57% and of none or one is 90%. If the true rate is 15%, none or one still occurs 49% of the time; at 20%, 32%. Seasons with credits above \$0.5 million: 2017-18 (\$1.88 million), 2020-21 (\$2.07 million), 2021-22 (\$7.03 million), 2023-24 (\$0.84 million), out of \$11.9 million in total. Holding out random months mixes months of one season between fitting and testing, so whole seasons should be held out.
   - The work **agrees**
10. DATA. Core items: DR-02 offer log (\$14,000, 11 days), DR-03 enrolment questions (\$9,500, 5), DR-04 rack time fields (\$3,000, 3), DR-06 winter wholesale quotes (\$18,000, 6), DR-10 closed accounts (\$8,500, 8). Total \$53,000 and 33 days. Each records something that cannot be recovered later, except DR-04, which is cheap and prevents the date fault from recurring. Adding DR-11 makes \$59,000 and 42 days; adding DR-05 instead makes \$75,000 and 37 days; adding DR-07 instead makes \$72,000 and 39 days. DR-05 and DR-11 together make 46 days and break the limit. Adding DR-01 to the core makes \$131,000 and breaks the budget. Declining DR-01 can be paired with a suggestion that Operations fund it for routing reasons.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Free option in the offer window. The program terms fix the cap from 15 June to 30 September; the weekly counts show enrolment jumps when futures rise; the draft starts on 1 October. A professional joins the three and treats gallons at risk as growing exactly when the cap becomes costly. By the size-of-effect run below this is the largest single effect in the design.
- Rack date convention. Sergio's email says only that the feed changed on 1 September 2020 and that dates are stored as sent. The terms say prices publish at 6 p.m. and take effect the next business day. Comparing Rack with Posted\_retail shows the date column switched from effective date to publication date. This is the main source of the 0.755 ratio. A professional splits the sample or checks lead and lag before trusting a daily slope.
- Contract month. The draft prices January gallons from the January contract, which last trades on 31 December. The data file shows this, and it is basic knowledge in fuel hedging. It also decides which option to buy.
- Sulfur rule. The July 2018 jump in basis has no explanation in the files. A professional in Maine heating oil knows the State went to 15 ppm on 1 July 2018. It is a permanent change, so earlier basis data are dropped, though earlier weather and enrolment data remain useful.
- Kerosene and cold. The terms set a fixed \$0.50 K-1 allowance, the rack data show the spread widening in cold, and the weather drives gallons at the same time. The draft converts K-1 at par. HO calls do not protect against this, so it stays in the net figure that counts against the \$1.5 million limit.
- Heat pumps and tank monitors. Use per degree day has collapsed in mild weather but not in deep cold, and Amanda's remark about full tanks in October fits. The files never name heat pumps. Her favored remedy, monitors for \$78,000, does not fit the budget beside all five items the model needs (\$131,000 against \$115,000), and it measures burn when the cap is paid on deliveries.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Enrolment is modeled as rising when futures rise during the offer window, with an estimate. | An equation makes weekly (or total) enrolment depend on the move in futures since the announcement, with an estimate from the 11 seasons of weekly counts. Expected size: in logs, about 2.8 (accept 2.2 to 3.6), so a winter strip 10% higher lifts weekly enrolment by about 30% (accept 20% to 45%). A season-level version (final take-up against the June to September move) gives about 1.4 (accept 0.9 to 1.9) and also earns full points. |
| c2 | 8 | The model runs from 15 June, with a staged hedge rule in place of the single October purchase. | States that the Company is exposed from the announcement because the cap is fixed and cannot be withdrawn, so the model must run on 15 June and be rerun through the window. Gives Albert a usable rule (for example, cover expected enrolment at announcement, then top up weekly as counts and prices move). Supports it with 2023-24: the winter strip rose about \$0.78 (32%) before 1 October, past the \$0.25 cushion, and 23,406 accounts enrolled against about 14,000 in an average other year. |
| c3 | 8 | Finds that rack price dates changed meaning on 1 September 2020 and gives a rule to align them. | States that rack dates are effective dates (the business day after publication) through August 2020 and publication dates from 1 September 2020. Gives a rule that pairs each rack price with the futures settlement of the day it was published. Evidence is either the match to posted retail price (same-day match before, one business day later after) or split-sample slopes: same-date daily slope about 0.0 before and about 0.99 after. |
| c4 | 7 | Replaces the draft's 0.755 hedge ratio with about 1.0 per gallon for the futures part of price. | Shows that aligned data give a slope of about 1.0 (accept 0.97 to 1.03) for No. 2 rack against HO, using daily changes with dates corrected or monthly changes. Sets the ratio at 1.0, or the estimate, and says 0.755 comes from mismatched dates and would leave about a quarter of capped gallons unhedged. |
| c5 | 8 | Deliveries in a month are matched to the next month's HO contract, with option expiry handled. | States that HO futures expire on the last business day of the month before delivery, so January gallons price off the February contract (HOG), not HOF as in the draft. Carries this into the hedge: January average price calls (AT), or February OH calls. Notes that a January OH call expires in late December, before any January delivery. Uses the same rule to roll the history without counting roll gaps as price changes. |
| c6 | 7 | Basis is estimated from 1 July 2018 onward, with the reason for the break. | Finds that the No. 2 rack less futures basis rose by about \$0.10 in July 2018, from about -\$0.05 to about +\$0.05 at Bangor (accept 1.5 cents either way). Attributes it to Maine's move to 15 ppm ultra-low sulfur heating oil on 1 July 2018, which matches the HO futures grade. Uses only later data for the basis while allowing a different window for other parts of the model. |
| c7 | 9 | K-1 and blend are modeled separately, with a K-1 spread that widens in cold weather. | Treats the K-1 spread over No. 2 as its own variable against the fixed \$0.50 allowance in the cap. Shows it widens in cold: about \$0.47 in ordinary winter weather, about \$0.73 on the coldest tenth of winter days, or roughly 2 to 3.5 cents per degree F of sustained cold. Draws price spread and gallons from the same weather, not as a product of averages. Says HO calls do not cover this part. K-1 and blend are about 25% of capped gallons. |
| c8 | 9 | Recognizes that second heat sources, mainly heat pumps, have changed how oil use responds to cold. | Shows that recent oil use per degree day has fallen far more in mild weather than in severe cold (in the same accounts, roughly 45% to 60% lower when averages are near 40 F, roughly 10% to 25% lower when they are in the teens). Names heat pumps or similar second heating as the likely cause, not insulation. Responds with a recent window plus a cold-weather term, or a recent window alone with the omitted effect sized. |
| c9 | 6 | Gallons are estimated on the right accounts, correcting for how the ticket sample was drawn. | Does at least three of these: uses capped deliveries only; uses automatic (fill-up) tickets only; reweights the equal 200-per-zone sample to the enrolled mix (about 20% Valley, 26% Houlton, 54% Penobscot); drops the draft's whole-book price response, or applies it only up to the cap, since capped customers do not face prices above it; notes the sample omits closed accounts and overstates early-season use (about 11% in 2015-16, near zero in 2025-26). |
| c10 | 9 | Tells Wanda honestly how far the 1-in-20 figure can be relied on and sets tests that can fail. | States that 11 seasons (about four with material credits, and 2021-22 alone about 59% of the total) cannot verify a 1-in-20 figure. Shows the draft's test of none or one exceedance is nearly powerless: a model wrong by a factor of three still passes about half the time. Replaces it with numerical tests on parts with more data (basis, gallons, weekly enrolment), holding out whole seasons, plus a stress or replay of 2021-22 and 2023-24. Presents the figure as a model result with a range. |
| c11 | 9 | Data requests are ranked within both limits, funding what can never be recovered later and declining tank monitors. | Funds DR-02, DR-03, DR-04, DR-06 and DR-10 (\$53,000, 33 developer days), with at most one or two later items that keep the total within \$115,000 and 45 days. Says closed accounts (DR-10) must be pulled before Cardinal is switched off on 30 June. Declines DR-01 because the cap is paid on gallons delivered on the delivery date, and fill-up tickets already show burn. Defers DR-05 and DR-07, whose archives can be bought at any time. All 11 requests are decided. |
| c12 | 7 | Noah could build the model from the document alone, within the 12-parameter limit. | Every equation is written out with symbols, units, sources and order of calculation from inputs to the three outputs (fee and premium, lots by month, 1-in-20 net credits). A parameter table lists value, standard error, window and number of observations, with an honest count of 12 or fewer. Figures match the workbook. Weekly or monthly dummies are counted if used. |
| c13 | 4 | Volatility comes from current option quotes for each contract and strike, not past front-month prices. | Specifies Penhallow's implied volatilities by contract month, read at the strike actually needed (the cap less margin and basis, about 10% above the futures), refreshed on each run date. Rejects the draft's single 33.3% front-month historical figure because later contracts move less and the market quote is what the hedge will cost. |

Fatal mistakes:

- The specification keeps both the draft's 0.755 hedge ratio and its single 1 October run date and purchase, so the Company would stay under-hedged and unprotected through the offer window.
- No usable model specification is handed over: it only criticizes the draft, or gives general advice without equations and starting parameter values.
- The data plan commits more than \$115,000 or more than 45 developer days and presents that as approved.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
