# Size the seasonal credit line for margin calls

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15997

> **O\*NET task:** Apply mathematical or statistical techniques to address practical issues in finance, such as derivative valuation, securities trading, risk management, or financial market regulation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what credit a grain cooperative needs to survive margin calls in a price rally, then write the model, committee memo and bank request. |
|:---|:---|
| Employer (invented) | Osage Plains Grain Cooperative, Kansas City, MO |
| To hand over | Excel model (with any simulation code), Word memo of up to three pages, one-page Word letter to the bank |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **2 hours 55 minutes**, so 92.7% of a person's time is saved (three judges: 1 hour 45 minutes, 2 hours 55 minutes, 3 hours 25 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 55 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Reyes <creyes@osageplainsgrain.com>  
> **Date:** Monday, October 19, 2026, 11:52 AM  
> **Subject:** FW: Seasonal line renewal
>
> Between meetings, so quick. Kevin's note is below and everything he and I have is in the folder.
>
> Finance Committee meets Thursday, and Tallgrass wants our request Friday. I need to know what we should ask the bank for so we can keep meeting margin calls through next August at the standard in our policy. I also need to know what it costs, and what we have to do on our own side, if anything. If Kevin's number is right, say so and show me why. If it isn't, tell me what is.
>
> Please send me three things by Wednesday night:
>
> 1. The model, in Excel. Kayla has to be able to follow it and change the main assumptions. If you run the simulation somewhere else, put the inputs, the results and enough of the workings in the workbook, and send the code too.
> 2. A memo to the Finance Committee, in Word, three pages at most. Folake and the producer directors know grain. They don't know statistics. They need a decision they can vote on.
> 3. A one-page letter to Terrence Taylor at Tallgrass with our request, in Word, for my signature.
>
> Use Friday's settlements and the plans as they stand. Don't wait on me for questions. Make the call and tell me what you assumed.
>
> Carmen
>
> ---
>
> **From:** Kevin Marshall <kmarshall@osageplainsgrain.com>  
> **To:** Carmen Reyes  
> **Date:** Monday, October 19, 2026, 9:20 AM  
> **Subject:** Seasonal line renewal
>
> Carmen,
>
> Tallgrass sent indicative terms last week (in the folder). The line runs out November 30.
>
> I think we go for Option A and take the commitment to the full \$165 million. I ran peak borrowings with a 1-in-100 price move on top of the cash plan and the loan tops out around \$152 million. Add the letters of credit and the \$5 million we have to keep open and that is a little over \$160 million, so \$165 covers it. It's also the simplest one to explain, and the fee is small.
>
> B and C look to me like paying extra for complications. I'd leave them alone unless somebody sees a reason.
>
> Homer's new crop program is a lot bigger this year and Jack is fully behind it, so I'd like this settled before the contracts start coming in.
>
> Kevin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FIN-07\_Liquidity\_and\_Hedge\_Policy\_rev6.docx](inputs/FIN-07_Liquidity_and_Hedge_Policy_rev6.docx) · Word document, 37 KB
- [FY27\_position\_plan\_v4.xlsx](inputs/FY27_position_plan_v4.xlsx) · Excel workbook, 25 KB
- [FY27\_seasonal\_cash\_plan.xlsx](inputs/FY27_seasonal_cash_plan.xlsx) · Excel workbook, 21 KB
- [Kelly\_new\_crop\_program\_20261013.eml](inputs/Kelly_new_crop_program_20261013.eml) · email, 2 KB
- [Lawson\_margin\_notes\_20261016.eml](inputs/Lawson_margin_notes_20261016.eml) · email, 2 KB
- [Pershing\_Road\_hedge\_statement\_20261016.pdf](inputs/Pershing_Road_hedge_statement_20261016.pdf) · PDF, 4 KB
- [Tallgrass\_Seasonal\_Credit\_Agreement\_extract.pdf](inputs/Tallgrass_Seasonal_Credit_Agreement_extract.pdf) · PDF, 13 KB
- [Tallgrass\_indicative\_terms\_20261014.pdf](inputs/Tallgrass_indicative_terms_20261014.pdf) · PDF, 4 KB
- [futures\_nearby\_history.csv](inputs/futures_nearby_history.csv) · CSV table, 24 KB
- [open\_contracts\_20261016.csv](inputs/open_contracts_20261016.csv) · CSV table, 96 KB
- [settlements\_20261016.csv](inputs/settlements_20261016.csv) · CSV table, 66 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/build\_workbook.py](output/code/build_workbook.py) · Python code, 53 KB
- [code/liquidity.py](output/code/liquidity.py) · Python code, 14 KB
- [code/make\_sample.py](output/code/make_sample.py) · Python code, 8 KB
- [code/price\_model.py](output/code/price_model.py) · Python code, 11 KB
- [code/README.txt](output/code/README.txt) · text, 1 KB
- [code/results/live.json](output/code/results/live.json) · JSON data, 1 KB
- [code/results/results.json](output/code/results/results.json) · JSON data, 71 KB
- [code/results/scenarios.json](output/code/results/scenarios.json) · JSON data, 99 KB
- [code/results/smile\_fit.csv](output/code/results/smile_fit.csv) · CSV table, 6 KB
- [code/run\_all.py](output/code/run_all.py) · Python code, 7 KB
- [code/scenarios.py](output/code/scenarios.py) · Python code, 5 KB
- [Finance\_Committee\_Memo\_Seasonal\_Line.docx](output/Finance_Committee_Memo_Seasonal_Line.docx) · Word document, 95 KB
- [Seasonal\_Line\_Model.xlsx](output/Seasonal_Line_Model.xlsx) · Excel workbook, 7.2 MB
- [Tallgrass\_Request\_Letter.docx](output/Tallgrass_Request_Letter.docx) · Word document, 37 KB

Finance\_Committee\_Memo\_Seasonal\_Line.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Finance_Committee_Memo_Seasonal_Line.docx, page 1" width="300"></a>

Tallgrass\_Request\_Letter.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Tallgrass_Request_Letter.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> Kevin's number isn't the right request. Ask Tallgrass for a **\$155 million commitment, Option B, and Option C at \$10 million**, and cap Homer's new-crop wheat. The Excel model, the code, the Committee memo and the Tallgrass letter are done.
>
> **Kevin's number.** I can reproduce his \$152 million peak loan, but he tested it only against the size of the line. In spring the limit is the Borrowing Base, which gives no value to wheat on contract but not yet delivered. Option A doesn't change that.
>
> | | Chance of falling below the \$5 million minimum by August 31 | Cost over a plain renewal |
> |---|---|---|
> | Policy limit | 1% | |
> | Renew at \$130 million | 37% | none |
> | Kevin: Option A to \$165 million | 35% | \$132,000 |
> | Everything the bank offers, nothing on our side | 9% | \$287,000 |
> | **Recommended: bank package plus our own steps** | **0.6%** | **\$1,023,000** |
>
> **Our own steps:**
> 1. Sell 2.5 million bushels of new-crop wheat forward now.
> 2. Limit new-crop wheat contracts to 8.0 million bushels. The plan is 11.0 million; last year was 6.4 million.
> 3. Stop writing new wheat contracts on any day Excess Availability is under \$25 million. Expect this to happen at some point in about half the price paths.
> 4. Spend up to \$400,000 on July wheat calls. We can skip these if Tallgrass counts a margin wire the morning we send it, which brings the cost down to about \$625,000.
>
> **How firm is 0.6%?** The ranking of the packages is solid; the exact figure is not. If price moves are 10% bigger than options were pricing on October 16, it is 1.4%. If extreme rallies come as often as option prices imply, it is about 5%. The memo says so.
>
> **Before you use these:**
> - **Talk to Jack before Thursday.** He backs Homer's full program, and under policy 4.2 he has to set the wheat limit jointly with you.
> - **Hold the letter until the vote.** It is dated Friday and says the Committee approved the request. I left your title off.
> - **Get one point from Terrence in writing.** I assumed the hedge account still counts in the Borrowing Base alongside Option C. If it doesn't, the chance is about 4%, over policy.
> - **The current line carries some risk too.** There is about a 0.8% chance of a shortfall before November 30.
>
> **Main assumptions:**
> - Prices have no trend, and basis holds at plan.
> - SOFR is 3.6%; it wasn't in the folder.
> - The forward sales are signed by October 30.
> - Calls are priced at Friday's settlement.
>
> The rest are on the Notes sheet.
>
> **For Kayla:** start on the Inputs sheet. The workbook recalculates on a 500-path sample and shows 0.8% for the recommended package. Use it to test changes, and quote the full 100,000-path run on the Results sheet.
>
> Files are in /work/output:
> - Seasonal_Line_Model.xlsx
> - Finance_Committee_Memo_Seasonal_Line.docx
> - Tallgrass_Request_Letter.docx
> - code/ (start with README.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The recommendation is sound and well supported. But the bank letter promises a repayment the model does not show, directors are told an uncertain sale is certain, and some workbook inputs give wrong answers.
  - Repair the workbook's margin-rate inputs so raising any grain's margin raises the risk; now wheat moves it the wrong way and corn and soybeans do nothing. (50 minutes)
  - Correct the bank letter's repayment paragraph: about \$7.5 million of the margin facility is still drawn on August 31, so say how that gets cleared. (25 minutes)
  - In the memo, change the two buyers 'will sign' to 'up to' 2.5 million bushels, and say that selling only half puts the risk at 1.6%, over policy. (15 minutes)
  - Mark on the Plan sheet that changing corn and soybean contracts there does not change the live risk result, and that a new plan goes in the source files. (15 minutes)
- **2 hours 55 minutes** (counts). The recommendation and main figures are sound and clearly explained. But directors would vote on a sale that is not certain, the bank's repayment question is only partly answered, and some workbook inputs give falsely reassuring results.
  - In the memo, say the two buyers may take up to 2.5 million bushels, show that selling only half breaks the 1% policy, and state the fallback. (30 minutes)
  - In the bank letter, explain how the margin loan still owed on August 31 gets cleared, since most of the new wheat will be unsold then. (40 minutes)
  - Repair the workbook's margin-rate inputs so higher wheat, corn or soybean margins raise the live risk figure, then check the results again. (1 hour 30 minutes)
  - On the workbook's plan sheet, mark the corn and soybean contract columns as not changing the live risk figure until the full simulation is rerun. (15 minutes)
- **3 hours 25 minutes**. The recommendation and main figures hold up. But the bank letter misstates repayment, directors are told an uncertain sale is certain, and the workbook gives false comfort when staff change margin rates, which Carmen asked them to be able to do.
  - Repair the workbook so raising the wheat, corn or soybean margin rates raises the live risk figure, then test it against the full simulation. (2 hours)
  - Correct the letter's repayment paragraph: about \$7.5 million of the margin facility may still be drawn on August 31, so say how it will be cleared. (40 minutes)
  - Tell directors the two buyers may take up to 2.5 million bushels, and that selling only half puts the risk at 1.6%, over policy. (20 minutes)
  - Make the corn and soybean contract figures on the Plan sheet drive the live result, or mark clearly there and beside the result that they do not. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook offers margin rates as changeable inputs, but the live risk figure mishandles them. Doubling the wheat margin makes the package look safer, and changing corn or soybean margins does nothing. Higher margins should raise the risk. *(does not work)*
2. The memo tells directors two buyers 'will sign' for 2.5 million bushels. The grain manager said 'up to' that amount. The model's own run shows that if only half is sold the chance is 1.6%, over the 1% policy, and the memo omits this. *(reasoning or advice)*
3. The letter tells the bank the \$10 million margin facility is repaid as new wheat is sold and collected. The model has about \$7.5 million still drawn when the facility ends on August 31, with most wheat unsold. The letter does not say how that is cleared. *(reasoning or advice)*
4. The Plan sheet invites changes to the corn and soybean contract figures, but the live risk result ignores them. Tripling those contracts still shows 0.8% and 'Meets the policy', with no warning. *(does not work)*
5. The memo says to expect the stop on new wheat contracts to be used in about half the price paths. Buying is already full by mid April, so the rule actually turns bushels away in only about a quarter. *(fact or figure)*

Slips that would do no harm:

1. The memo says a \$1.85 (30%) wheat rise by early June would use up the spare room. That holds only if the rise comes after most contracts are written in spring. A steady rise from October would need to be about 50%. *(reasoning or advice)*
2. A note on the Path sheet says the nightly results are a little harsher than that sheet. For the winter rally it is the reverse: the sheet shows \$13.6 million of room and the results show \$15.3 million. *(fact or figure)*
3. The code instructions say to load 'the eight input files' without naming them. The folder has eleven and the code reads five. *(wording)*

The verdict: The work correctly shows why a bigger credit line alone fails and makes a sound, costed request with its uncertainty disclosed. But some workbook inputs do not drive the live risk figure, and the memo and letter overstate the forward sale and how margin borrowing is repaid.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows why Kevin's bigger line fails in spring and gives a costed bank-plus-own-steps package that directors can vote on. | It shows why a bigger line fails in spring and gives directors a costed package, with a motion they can vote on. | It shows that borrowing value, not line size, runs out in spring, and turns that into a costed package directors can vote on. |
| What holds it back | Some workbook inputs, including margin rates and corn and soybean contracts, give wrong or unchanged risk figures without warning Kayla. | Some workbook inputs Kayla is invited to change, notably margin rates, move the live risk figure the wrong way or not at all. | Some workbook inputs mislead when changed, and the memo treats the forward wheat sale as certain when half-filling it would breach policy. |
| Why this grade | It gets the hard question right, tests the alternatives and gives a clear motion and a usable letter. The faulty workbook inputs and overstated buyer certainty need fixing, but they don't overturn the recommendation. | It finds the real limit Kevin missed, tests many packages and gives a clear, usable recommendation. Faulty workbook inputs and an overstated buyer commitment need fixing, but the main advice stands and beats most professionals' work. | It correctly overturns Kevin's number, explains why in plain words, and gives a votable motion and a usable bank letter. Faulty workbook inputs and an overconfident sales claim need fixing, but the recommendation stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says the recommended package leaves a 0.6 in 100 chance and so meets the 1% policy. It says this uses 'what the options market was pricing on October 16'. The central model takes only the at-the-money volatility from those options. It gets the shape of moves from three quiet years, so it leaves out the large upside rallies that Friday's call settlements price. On the model that does fit those settlements, the package fails the policy at about 5%. The memo gives the 5% as a late caveat, but still presents 0.6% as the market-based answer and asks for a vote on a package that meets the standard.
  - Dropped: Figures reproduce, but at-the-money volatility with historical move shapes is a sound central choice. The 5% result is disclosed in memo, message and Answer sheet.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the submitted Python engine on 20,000 paths: renewal 36.96%, Option A 35.24%, all-bank package 9.23%, recommended 0.60%. This matches the Results sheet and the memo.
- Checked plan figures at flat prices: tightest room \$21.98M on May 7, loan about \$83.1M in late November and on January 8, 10.8M bushels on contract by June 11. All agree with the memo and letter.
- Recomputed costs of \$132k, \$287k, \$736k and \$1,023k from the bank terms and Homer's note. All correct.
- Checked the three severe-scenario rows and Kevin's \$152M against scenarios.json and the Kevin check sheet. They agree.
- Priced listed wheat calls with the central price model and compared them with the October 16 settlements. The central model badly underprices the high strikes; the submission's own smile-fitted model matches them closely.
- Recalculated the workbook in LibreOffice with 13 input sets. Limit, calls, presale, Option C and price-size inputs respond sensibly. The margin-rate inputs do not.
- Measured how often the \$25M stop rule actually refuses a contract: 23% of paths, not half.
- Solved for the wheat rise that exhausts room by June 4 under a plain renewal, for several start dates.
- Tested raising the wheat limit bushel for bushel with further presales: 0.39% to 0.59%, so that claim holds.
- Tested flooring hedge-account value at zero: no material change.
- Viewed the memo (3 pages) and letter (1 page) images: legible, within the length limits, names and dates correct.

Inspector 2:

- Reran run\_all.py at 20,000 paths: renewal 37.0%, Option A 35.2%, all-bank 9.2%, recommended 0.60%. The memo and Results sheet agree within sampling error.
- The sensitivities also reproduce: moves 10% bigger 1.4%, full option smile 5.2%, hedge account out of the base 4.3%.
- Checked loan, Borrowing Base, Option A/B/C and wire-timing logic against the credit agreement, the term sheet and Lawson's notes: consistent.
- Rechecked costs (\$132k, \$287k, \$736k, \$1,023k, about \$625k without calls): arithmetic agrees with the terms and with Homer's figures.
- make\_sample.py ran cleanly and scenarios.py wrote its results; the spring-spike scenario matches the memo. The memo's 30% / \$1.85 rise by early June does use up the room when run through the code.
- build\_workbook.py was not run, so whether it rebuilds the workbook from a fresh run is untested.
- Recalculated the workbook in LibreOffice with inputs changed one at a time. Package, letters of credit and price-size inputs move the live result sensibly.
- The same recalculation with margin-rate and corn/soybean plan inputs changed: the live result does not move, or moves the wrong way.
- Ran the recommended package at flat prices and over 20,000 paths to see how much of Option C is still drawn on August 31, 2027.
- Checked the memo (3 pages) and letter (1 page) images, names, dates and policy references: no layout problems or misquotes found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE CASH WORKS. The cooperative is fully hedged, so a rally causes no overall loss, but short futures are settled in cash each night while the gain on grain is not cash until the grain is sold. At any date: seasonal loan = grain at market + receivables + hedge account + gain on undelivered purchase contracts - gain on undelivered fixed-price sales - producer payables - working capital. The borrowing base = 85% grain + 80% receivables + 90% hedge account - producer payables. So each \$1.00 of price rise on owned grain costs 15 cents of room, and each \$1.00 on undelivered contracts costs the full dollar.
   - The work **agrees**
2. PLAN, FLAT PRICES (check figures from the cash plan). Room above the \$5.0 million minimum, with \$3.5 million letters of credit counted: \$26.3m on December 4, \$27.0m on January 8, \$18.1m on April 2, \$17.0m on May 7 (the low), \$18.6m on June 11, \$17.7m on July 16. June 11: loan \$15.6m, borrowing base \$42.7m. Wheat new crop contracts open: 2.14 million bushels now, 10.8 million on June 11.
   - The work **agrees**
3. REFERENCE MODEL. 20,000 daily price paths, October 16, 2026 to August 31, 2027; no drift; volatility from at-the-money options (wheat 30-32.5%, corn 25.5-27%, soybeans 18%); correlations from the history (wheat/corn 0.62, wheat/soybeans 0.36, corn/soybeans 0.58); contracts layered at the price when written; margin deposits rising with price; Option B per the term sheet. Checked by a second model built separately from the files with weekly steps, which gave close results (A 17.5%; B + C + \$155m 2.0%; with 2.0m mill sales 0.8%).
   - The work **agrees**
4. CHANCE OF AT LEAST ONE DAY BELOW THE MINIMUM, DECEMBER 1 TO AUGUST 31 (and 1-in-100 worst room in \$ million):<br>- Renew at \$130m: 22% (-34)<br>- A, \$165m: 19% (-27). An unlimited commitment is still 19%.<br>- B with \$130m: 14% (-31)<br>- C with \$130m: 8% (-24)<br>- B with \$155m: 10% (-17)<br>- C with \$155m: 7% (-17)<br>- B + C with \$130m: 4.8% (-21)<br>- B + C with \$150m: 2.4% (-9)<br>- B + C with \$155m: 2.2% (-7)<br>- B + C with \$155m + 2.0m bushels of mill sales: 0.8% (+1)<br>- Same with 2.5m bushels: 0.7% (+3)<br>- B + C with \$150m + 2.0m mill sales: 1.0% (0)<br>- A + 2.0m mill sales: 12%<br>Peak loan at 1-in-100: about \$152m. With letters of credit and the minimum: \$160m, matching Kevin. Under A, 95% of failures happen with less than \$130m needed. Typical usage at failure is about \$77m, so about \$88m of a \$165m commitment is unused.
   - The work **differs, and the work is right**: Same ranking. Higher mainly because it follows the agreement's prior-day hedge balance; its engine matches without that.
5. SENSITIVITY. Volatility 15% higher (in line with high-strike calls): A 24%; B + C + \$155m 5.0%; with 2.0m mill sales 2.3%; with 2.5m 1.9%. Volatility from history: A 9.8%; B + C + \$155m 0.3%. Farmers writing 1.7m extra bushels in a rally: A 21%; B + C + \$155m 3.5%; with 2.0m mill sales 1.5%. Margin deposits held flat: A 18.6%; B + C + \$155m 2.0%. Weekly instead of daily steps lowers A to about 17%. Because results move this much, mark the ranking and reasoning first and the exact figures second. A worker whose sound model puts the final package at 1-2% and says so, with triggers, should not lose marks for that.
   - The work **differs, and the work is right**: Same direction and similar spread. Levels are higher for the same bank-timing reason, and the uncertainty is disclosed.
6. COST FOR THE TERM (about 274 days). A: upfront 0.15% x \$35m = \$52,500 plus unused fee 0.30% x \$35m = about \$80,000; total about \$132,000. Step-up to \$155m: about \$95,000. B: \$40,000 plus 0.125% on an average loan of about \$52m = about \$50,000; total about \$90,000. C: \$25,000 upfront plus about \$38,000 unused fee = \$63,000. Package: about \$248,000. Mill sales of 2.0m bushels at 4.5 cents: \$90,000. All in: about \$338,000. The 0.05% rise in the unused fee on the existing \$130m applies to every choice and may be shown separately.
   - The work **differs, and the work is right**: Option A matches. Package is \$287,000 because it costs Option C as mostly drawn, not idle.
7. OTHER WAYS TO CLOSE THE LAST GAP. July \$7.00 calls settle at 34.75 cents. 2.0m bushels cost about \$695,000, over the \$400,000 limit, and reach about 1.0%. Within the limit, 1.15m bushels of \$7.00 calls leave 1.5% and 2.0m bushels of \$8.00 calls (19.875 cents, \$397,500) leave 1.3%. Cutting the wheat program works but must go to below about 8 million bushels to reach 1%, at 11 cents lost per bushel turned away. Moving the \$5.5m Sibley payments off the seasonal line reaches about 1.3% alone and 0.5% with mill sales, but the bank has not offered it and Homer needs the project for harvest. Mixtures of these are acceptable if tested and costed.
   - The work **agrees**
8. STRESS REFERENCE (room above the minimum). Wheat +50%, corn +20%, soybeans +8% in three weeks from April 26: A -\$16m; B + C + \$155m -\$3m; with mill sales +\$3m, or +\$1m if farmers also sell 1.7m extra bushels. Wheat +90%, corn and soybeans +45% from November to March: A -\$18m; B + C + \$155m +\$3m; with mill sales +\$9m. Wheat-led rally in April-May with corn rising 40% as much: A fails near \$7.70 July wheat, B + C + \$155m near \$9.00-9.40, and with mill sales near \$9.50-10.00. A sensible trigger is therefore somewhere near \$7.25-8.25 July wheat, or room falling to about \$10m. Any reasoned level is acceptable.
   - The work **agrees**
9. BEST ANSWER. Request a \$155m commitment, Option B and Option C (\$165m in total). Sell 2.0-2.5m bushels of new crop wheat to Corliss and Twin Forks now. Hold new crop contracts to plan with a price or availability trigger that the President and CFO can act on. Tell the Committee that no line covers every rally, and what would be done beyond it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Right sum, wrong question. Kevin's \$152 million peak loan and \$160 million need are correct (brief), but the credit agreement lends against the LESSER of commitment and borrowing base. The peak loan falls in December-January or July, when grain and the base are large. The danger is April to mid June, when the base is small. A professional tests both limits on every day.
- Gains on undelivered contracts have no borrowing value (credit agreement Schedule 1, note 1), while the new crop wheat book climbs to 10.8 million bushels by June 11 (position plan). Margin on those bushels is paid in cash with nothing added to the base. The file facts must be joined to see it.
- Most of those contracts are not yet written. Position plan notes say each is written at the market that week. Giving the whole book a gain from October overstates the 1-in-100 gap at about \$52 million instead of about \$27 million.
- The price history is calm. It gives about 25% for wheat; July options imply about 32.5%, more for high strikes. With history alone, Option A shows about 9-10% and the B + C package seems to pass with no further action. Professional knowledge of 2007-08, 2012 and 2022 says that is unsafe.
- The policy counts any single day in the term (policy 3.2). Checking the 99% level separately date by date makes B + C + \$155 million look adequate, about \$2 million to spare on the worst date. Over whole paths it fails about 2% of the time.
- The bank's best package does not quite reach 1%, and total hold is capped at \$165 million. Calls within the \$400,000 premium limit leave about 1.3-1.5%. The cheap fix is in Homer's email: two mills want up to 2.5 million bushels of fixed-price new crop. Homer passed it over for 4-5 cents of basis. Policy 4.3 lets him do it without further approval.
- Option B's value is fixed at each month-end, capped, and limited to delivery within 180 days, so it gives no help on new crop wheat before about January and lags in a fast rally. Option C works the same day.
- The new crop book grows when prices jump (Homer's email), margin deposits are raised without notice (Hiroshi's email), and producers cannot be called for margin. These all hit together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Rejects Option A alone because the borrowing base, not the commitment, runs out first in the spring. | States plainly that a \$165 million commitment does not meet the 1% standard, AND shows why: from about April to mid June inventory is low, so the borrowing base is only about \$43-75 million at plan prices. A rally raises the loan faster than the base. The line is refused with a large part of the commitment unused (typically \$60-95 million). Shows that raising the commitment from \$130 to \$165 million barely changes the spring shortfall. |
| c2 | 9 | Gives the chance of a shortfall under Option A over the whole term, using forward-looking volatility. | About 19% (accept 14% to 26%), against a 1% standard. It must be the chance of at least one bad day between December 1, 2026 and August 31, 2027. |
| c3 | 8 | Sizes the 1-in-100 borrowing base gap in dollars and dates it to spring. | With no Option B or C, the 1-in-100 worst shortfall below the \$5 million minimum is about \$27 million (accept \$20-36 million), falling mainly in April to mid June. Also confirms or closely matches Kevin's peak loan of about \$152 million (accept \$140-170 million), so shows his sum was right but answered a different question. |
| c4 | 8 | New crop contracts gain or lose only from the price on the day each is written. | The model tracks contracts in layers (or an equivalent running average price), so the 8.9 million bushels of wheat not yet written carry no gain from the October price. Only the 2.14 million already signed do, at an average of about \$5.94. Can be seen in formulas, code or the stated method. |
| c5 | 8 | Cash effect counts rising grain value and margin losses together, without double counting or leaving one out. | Either tracks every cash flow, or uses the balance: loan = grain at market + receivables + hedge account + gain on forward contracts - gain on forward sales - producer payables - working capital. Margin paid on stored grain comes with a higher inventory value and so 85% more borrowing base; margin paid on undelivered contracts brings none. Margin deposits also rise in a rally instead of staying at \$1,815/\$1,155/\$2,310. |
| c6 | 8 | Chooses volatility from current option prices, not the three-year history alone, and explains the choice. | Derives implied volatility from the July 2027 wheat options (about 32-33% at the money; higher, about 37-39%, for \$8-9 calls) and new crop corn (about 25-26%), compares with history (wheat about 25%, corn 21%, soybeans 16%), and says the history supplied holds no major rally. Shows how the answer changes with volatility. |
| c7 | 12 | Recommends B and C together, with a commitment step-up that stays inside the bank's \$165 million total. | Asks for Option B, Option C (\$10 million) and a commitment of \$150-155 million (total no more than \$165 million). Explains that B and C close the spring gap while the step-up covers December-January and July, when a \$130 million commitment could run out (about 4% chance with B and C but no step-up). |
| c8 | 9 | Finds that the full bank package still misses 1%, and closes the gap with a practical in-house step. | Reports that B + C + \$155 million leaves about 2% (accept 1.2% to 5%), then adds an action and re-tests. Best is selling 2.0-2.5 million bushels of new crop wheat to the two mills now, costing about 4-5 cents a bushel (\$80,000-\$125,000), which brings it to about 0.8% (accept 0.3% to 2.3%, depending on volatility). Accept another measure from the files if tested, costed and within policy. |
| c9 | 5 | Models Option B's limits: 60%, \$12 million cap, 180-day delivery window and month-end value held for a month. | All four limits are in the model, and the memo or workbook notes that in a fast rally the month-end value lags. B alone with \$155 million leaves about 10% (accept 5% to 16%). |
| c10 | 6 | Warns that farmers sell more when prices jump, and proposes a volume limit or price trigger. | Links Homer's 1.7 million extra bushels in spring 2022 to this risk and tests it (reference: B + C + \$155 million plus 2.0 million mill sales goes from about 0.8% to about 1.5%). Proposes a pre-agreed trigger with a stated price or availability level, an action (hold contracts to plan, offer basis contracts, buy calls) and a named decision-maker (President and CFO can set limits). |
| c11 | 4 | Runs at least two severe, believable rallies and says what happens and what management would do. | Uses rallies of a size these markets have seen (such as 2007-08, 2012 or spring 2022: wheat up roughly 40% to 100%), gives dollar headroom for Option A and for the recommended package, and says where the package itself runs out. Reference: a fast spring rally breaks A at about \$7.70 July wheat and the recommended package at about \$9.50-10.00. |
| c12 | 3 | Costs the recommended package and compares it with Option A. | For the term: Option A at \$165 million about \$130,000; \$155 million + B + C about \$250,000 (accept \$200,000-\$300,000), plus about \$90,000 for 2.0 million bushels of mill sales. Interest on any margin drawn may be shown separately. |
| c13 | 3 | Memo lets grain farmers understand the problem and vote. | Recommendation, amounts and cost come first. The cause is told in plain terms: cash goes out on hedges now and returns when grain is delivered and sold, so it is a cash shortage and not a trading loss. Any statistical term is explained. A clear motion or list of decisions, in three pages or fewer. |
| c14 | 3 | Letter gives the bank's credit committee what it asked for and is ready to sign. | One page. States exact amount and structure for the December 1 to August 31 term, why it is needed, and how margin advances repay themselves as margin returns or grain is delivered, sold and collected. Keeps internal doubts and shortfall odds that would alarm a lender out, or frames them carefully, and does not ask for items the bank ruled out. |

Fatal mistakes:

- Recommends the \$165 million commitment (Option A) alone as meeting the 1% standard.
- Treats margin calls on the short hedges as relief when prices rise, or otherwise gets the direction of the risk backwards.
- Recommends lifting hedges to save cash, or a bank package the term sheet rules out, as the main solution.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
