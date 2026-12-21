# Design a RGGI carbon hedge program

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 19575

> **O\*NET task:** Develop solutions to help clients hedge carbon exposure or risk.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and design a carbon allowance hedge program for a four-plant power company, then explain it to its chief financial officer. |
|:---|:---|
| Employer (invented) | Laurel Highlands Energy Services, Pittsburgh, PA |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 45) |
| Left for a person after the AI | **4 hours 5 minutes**, so 90.3% of a person's time is saved (three judges: 3 hours 20 minutes, 4 hours 5 minutes, 4 hours 15 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Miguel Ortega, Client Hedging Solutions, Laurel Highlands Energy Services, Pittsburgh  
> **Date:** Monday, April 20, 2026  
> **Re:** Conowago Generation Partners, RGGI hedge program
>
> I start on the gas desk tomorrow, so Conowago is yours. They own four gas plants in Maryland, Delaware, New Jersey and Pennsylvania, and they have asked us for a hedge program for their carbon allowance risk. It should cover the RGGI control period that ends this December, plus calendar 2027. They will trade on what we tell them.
>
> Andrea Marquez, their CFO, has a call with us on Monday, April 27. She takes our recommendation to her Board Risk Committee on May 14. Her email is in the folder. It has her cash limits and three questions she wants answered.
>
> Please hand over two files:
>
> 1. **An Excel workbook (.xlsx)** with the exposure by plant and period, the recommended trades, the cash and margin they use, and a test of the program on Ethan Lane's scenario paths. Keep the formulas live from the inputs through to the trade list. If the scenario run is done in code, paste in the results and include the script. Keoni Gilbert will re-mark it on the day we trade, so he must be able to change prices and key assumptions.
>
> 2. **A memo to Andrea (.docx), three pages at most.** Tell her how many allowances to buy for each period, in which instruments, and by when. Show what it costs her in cash and margin, and how it sits with her policy. Say what the board needs to decide, and answer her three questions.
>
> Zachary Powell signs off on both before they go out.
>
> What is in the folder:
>
> - Andrea's email of April 15
> - Conowago's position summary, with plant data, outages and open trades
> - Monthly emissions and generation, January 2024 to March 2026
> - The RGGI registry statement
> - Excerpts from the Salem Creek steam agreement and the Marshyhope tolling agreement
> - Their carbon risk policy
> - Our market marks for April 17
> - Three years of weekly settlements
> - Ethan's scenario paths and his readme
>
> Use the April 17 marks throughout. I have not started any sizing, so there is no earlier version to look for.
>
> Miguel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COATS\_account\_activity\_Conowago\_2024-2026.pdf](inputs/COATS_account_activity_Conowago_2024-2026.pdf) · PDF, 6 KB · marked "simulated" for this repository
- [Conowago\_RGGI\_position\_summary\_2026-04-08.xlsx](inputs/Conowago_RGGI_position_summary_2026-04-08.xlsx) · Excel workbook, 13 KB
- [Conowago\_carbon\_risk\_policy\_v3.docx](inputs/Conowago_carbon_risk_policy_v3.docx) · Word document, 37 KB
- [LHES\_market\_marks\_2026-04-17.xlsx](inputs/LHES_market_marks_2026-04-17.xlsx) · Excel workbook, 11 KB
- [Marshyhope\_tolling\_agreement\_excerpt.pdf](inputs/Marshyhope_tolling_agreement_excerpt.pdf) · PDF, 4 KB
- [RE\_Conowago\_carbon\_hedging\_Marquez.eml](inputs/RE_Conowago_carbon_hedging_Marquez.eml) · email, 2 KB
- [Salem\_Creek\_steam\_supply\_agreement\_excerpt.pdf](inputs/Salem_Creek_steam_supply_agreement_excerpt.pdf) · PDF, 5 KB
- [emissions\_generation\_2024-01\_2026-03.csv](inputs/emissions_generation_2024-01_2026-03.csv) · CSV table, 13 KB
- [scenario\_paths\_2026-04-17.csv](inputs/scenario_paths_2026-04-17.csv) · CSV table, 424 KB
- [scenario\_paths\_readme.txt](inputs/scenario_paths_readme.txt) · text, 1 KB
- [weekly\_settlements\_2023-04\_2026-04.csv](inputs/weekly_settlements_2023-04_2026-04.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Conowago\_RGGI\_hedge\_memo.docx](output/Conowago_RGGI_hedge_memo.docx) · Word document, 42 KB
- [Conowago\_RGGI\_hedge\_program.xlsx](output/Conowago_RGGI_hedge_program.xlsx) · Excel workbook, 817 KB
- [conowago\_scenario\_run.py](output/conowago_scenario_run.py) · Python code, 8 KB

Conowago\_RGGI\_hedge\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Conowago_RGGI_hedge_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Conowago_RGGI_hedge_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Miguel, the Conowago workbook and the memo to Andrea (three pages) are ready for Zachary. The scenario script is a separate file and is also pasted into the workbook. Everything uses the April 17 marks.
>
> **Andrea's \$11.0 million is badly short, and she should hear that first.** Treasury's 403,131 short misses the second half of 2024 and 2025 emissions, which falls due after the control period ends. The real need is 3.34 million allowances. With the futures they already hold, that costs about \$90 million, and \$87.6 million of it falls due in December 2026.
>
> | | Allowances | Instrument | By |
> |---|---|---|---|
> | 2024–2026, now | 2,400,000 | LHES forward at \$25.82 | June 26, in three clips |
> | 2024–2026, later | 940,000 | Auctions 72, 73 and 74, plus two LHES forwards | December 2 |
> | 2027 | 500,000 | Dec-27 \$30 calls, \$1.9 million premium | June 26 |
>
> - **Reserve:** use peaks at \$17.3 million against the \$18.0 million limit. On 14% of Ethan's paths the cash call goes above \$18.0 million.
> - **Policy:** the 2027 minimum cover and maximum hedge cannot both be met. The Board has to grant an exception to the minimum.
>
> **For Zachary to decide**
> 1. Is he comfortable with the conflict disclosure? We sell the forwards and earn about \$1.2 million on them. The memo says so and shows the futures alternative.
> 2. Will LHES post margin to Conowago? Our terms sheet is silent. At a \$40 price we would owe them about \$41 million, and the memo tells Andrea to settle this before trading.
> 3. Does he prefer calls or a forward for 2027? A 300,000 forward gives similar protection with no premium. I chose calls because a state could leave RGGI and the 2027 exposure is uncertain.
>
> **Assumptions to check**
> - **Power link:** Ethan's paths have no link between RGGI and power. I added the one measured from the weekly settlements, \$0.17/MWh per \$1. The 2027 size depends heavily on it.
> - **Emissions:** I forecast these from the paths, and they come out below Treasury's January budget.
> - **Surrender date:** March 1, 2027 is my reading of the RGGI rules. It is not in the folder, so Sean should confirm it.
> - **If a state leaves:** I assumed past emissions would still be owed, and I have not seen the ISDA.
>
> **For Keoni:** prices, assumptions and the trade list are live. After a re-mark, the scenario sheet shows a warning until the script is re-run and its results pasted in. The steps are on the Summary sheet.
>
> Files are in /work/output:
> - Conowago_RGGI_hedge_program.xlsx
> - Conowago_RGGI_hedge_memo.docx
> - conowago_scenario_run.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 20 minutes**. The purchase sizes, December funding need and policy advice hold up. But the board would be asked for too small a bank standby, and the workbook misbehaves when the trader updates it during the purchases.
  - Recalculate the margin-call test from the \$25.82 contract price through December, then correct the overrun odds, worst-case cash and \$6 million bank standby in the memo and workbook. (50 minutes)
  - Add a place to enter the price paid on each finished trade, so later price updates stop changing completed deals, December cash and test results. (35 minutes)
  - Include the 940,000 later purchases in the price-path test and replace the memo's worst-case loss figures, about \$17 million with the program against \$69 million without. (45 minutes)
  - Stop the trade list showing errors when the power-to-carbon link is zero or the December 2027 price falls below about \$23.48. (25 minutes)
  - Correct the Maryland answer: the other plants would still owe about 1.04 million allowances for 2027, so selling the 300,000 held is not a simple conclusion. (15 minutes)
  - Make the script follow the valuation date instead of always treating April as part-priced, then confirm its check clears on a planned trading date. (30 minutes)
- **4 hours 5 minutes** (counts). The purchase sizes, December cash need and policy exception hold up. But the memo understates margin calls and worst-case losses to a Board setting bank lines, and the workbook can fail or misprice finished trades when updated.
  - Recalculate possible margin calls from the \$25.82 contract price through December, then correct the memo's percentages and raise the \$6 million bank standby the Board is asked for. (45 minutes)
  - Include the 940,000 later purchases in the price-path test on their planned dates, and correct the memo's worst-case losses to about \$17 million with the program and \$69 million without. (60 minutes)
  - Add a column for the price actually paid on each completed trade, and make the cash, margin and test figures use it, so later price updates leave finished trades alone. (45 minutes)
  - Fix the trade list formulas so a zero power-to-carbon link or a low December 2027 price gives sensible sizes instead of error messages. (20 minutes)
  - Correct the answer on Maryland leaving: the Delaware and New Jersey plants would still owe about 1.04 million allowances for 2027, so selling the 300,000 needs rethinking. (20 minutes)
  - Make the script use the valuation date set in the workbook for the part-priced month, then re-run it and confirm every check clears on later trading dates. (40 minutes)
  - Split the 78,027 tons in the table explaining Treasury's error: about 22,000 is extra fuel use, and the rest belongs in the lower-emissions line. (15 minutes)
- **4 hours 15 minutes**. The purchase sizes, December cash need and policy advice hold up. But the board would request too small a bank standby, one CFO answer misleads, and the workbook goes wrong when re-priced during trading.
  - Recalculate margin-call risk from the \$25.82 contract price through December, then correct the odds, worst case and bank standby request in the workbook, memo and cover message. (60 minutes)
  - Include the 940,000 later purchases in the price-path test on their planned dates, and update the memo's worst-case loss figures with and without the program. (60 minutes)
  - Add a place to enter the price paid on each completed trade, and make the cash, margin and test figures use it instead of the latest price. (45 minutes)
  - Make the script follow the valuation date entered instead of always treating April as part-priced, then re-run it and confirm every check clears. (45 minutes)
  - Stop the trade list failing when the power-to-carbon link is zero or the December 2027 price falls below about \$23.48, and test both cases. (25 minutes)
  - Correct the answer on Maryland leaving: the Delaware and New Jersey plants would still owe about 1.04 million allowances for 2027, so selling the 300,000 is not automatic. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The margin-call risk is understated. The test measures losses from \$25.40, not the \$25.82 contract price, and stops before December. Done properly, 22% of paths exceed the \$18.0 million reserve and the worst 5% pass \$28 million, so the \$6 million bank standby is too small. *(fact or figure)*
2. The price-path test leaves out the 940,000 later purchases, and the memo does not say so. With them costed on their planned dates, the average worst-5% loss is about \$17 million with the program and \$69 million without, not \$12 million and \$51 million. *(fact or figure)*
3. The trade list breaks on inputs the trader may well use. Entering zero for the power-to-carbon link, or a December 2027 price below about \$23.48, turns the 2027 options, later purchases and reserve figures into #DIV/0! errors. *(does not work)*
4. The memo tells the CFO that if Maryland left she would not need her 300,000 allowances for 2027 and would sell them. It omits that the Delaware and New Jersey plants would still owe about 1.04 million for 2027, half of it by March 2028. *(reasoning or advice)*
5. The trader is told to lock each completed trade by typing its size, but there is nowhere to enter the price paid. Every later price update reprices finished trades, so the December cash need and test results go wrong during the three-step purchase. *(does not work)*
6. The table explaining Treasury's error says 78,027 tons come from Marshyhope burning more fuel than the contract allows. The true figure is about 22,000; the rest is the plant running less, which belongs in the lower-emissions line. The total is still right. *(fact or figure)*
7. The script always treats April 2026 as the part-priced month, whatever valuation date is set. On the planned trading dates tested, it disagrees with the workbook, and one check stays on LOOK even after the script is re-run as instructed. *(does not work)*

Slips that would do no harm:

1. The memo and cover message say the bank would owe Conowago about \$41 million if the allowance price reached \$40. At \$40 it is about \$40 million; the \$41 million belongs to a price of \$40.43. *(fact or figure)*

The verdict: The purchase sizes, policy conflict and cash shortfall are right and clearly explained. But the margin-call and worst-case loss figures are too low, the advice on Maryland leaving is incomplete, and the workbook breaks on some trade-day inputs. Fix these before it goes out.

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
| What it does best | It finds the true 3.34 million shortfall behind Treasury's 403,131 and turns it into dated, sized trades that respect the client's policy limits. | It finds the real 3.34 million allowance shortfall behind Treasury's 403,131 and turns it into a dated, policy-tested trade plan. | It finds the true 3.34 million allowance shortfall and December cash need, then turns them into dated, policy-tested trades a CFO can act on. |
| What holds it back | The stress test understates margin calls and worst-case losses, so the \$6 million bank standby the CFO is told to request is too small. | Margin-call risk is understated, so the \$6 million bank standby the CFO is told to request is too small. | The margin-call risk is understated, so the suggested \$6 million bank standby is too small, and the workbook breaks on some plausible re-mark inputs. |
| Why this grade | The sizing, trades, funding warning and policy exception are sound, and it avoids traps many professionals would miss. The risk-test figures and some re-pricing features need correcting, but the core recommendation stands. | The purchase sizes, instruments, policy conflict and December cash need are right and plainly explained, where many professionals would slip. The stress figures and trade-day workbook need fixing, but the core recommendation stands. | It gets the hard central points right: how much to buy, when cash falls due, and which policy limits conflict. The stress-test and re-pricing faults need fixing but do not overturn the recommended trades. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read brief, email, policy, contracts, registry, marks, readme. Rebuilt the deferred 2024-25 balance: exactly half was surrendered, 2,827,258 t still owed. Agrees with the work.
- Re-ran the script on the submitted workbook: output matches the pasted 500 rows exactly, and the bump-test values match.
- Re-ran the pass-through regression independently: 0.168, standard error 0.029, 153 weeks, rolls removed. Agrees.
- Checked reserve use, cash calendar, policy ratios, auction dates, strike test and lots per day against policy and marks. All agree.
- Tied every line of the memo's Treasury bridge to the workbook. The total is right, but the Marshyhope line is mislabelled.
- Recalculated the workbook in LibreOffice with changed inputs: the base case gives no errors and 11 of 11 checks pass.
- Set the pass-through override to 0: #DIV/0! spreads through the trade list, Summary and checks.
- Moved the valuation date to 15 May, 29 May, 12 June and 26 June and re-ran the script: check 7 fails each time.
- Traced the scenario P&L formulas: only T1 to T4 and the 2027 trades are priced. The 940,000 later purchases are left out.
- Viewed all three memo pages: three pages, readable, no overlaps.

Inspector 2:

- Re-ran conowago\_scenario\_run.py on the supplied workbook and path file: all 500 rows match the pasted results exactly, and the script text in the workbook matches the file.
- Worked out the requirement from the registry, the emissions file and the contracts: deferred half of 2024-25, vintage 2027 allowances excluded, Harborline at 7.90 heat rate. 5,544,588 owed and 3,339,611 still to buy both hold.
- Repeated the pass-through regression on weekly changes with contract rolls removed and gas held constant: 0.168 on 153 observations, which agrees.
- Recalculated reserve use under policy 3.3 (\$14.24m on 30 June, \$17.32m in October), cover and hedge ratios, the premium limit and the call strike test: all agree.
- Re-marked the workbook in LibreOffice. RGGI +15%, RGGI -5%, 50% futures and a 15 May valuation date all flow through. A pass-through override of 0, RGGI -15%, or a Dec-27 future at \$23.40 turns the trade list to #DIV/0!.
- Recomputed the path margin calls from the 25.82 contract price and with December included: the results are worse than the memo states.
- Checked the memo's Treasury bridge line by line: the total is right, but the Marshyhope line is mislabelled.
- Looked at all three memo pages: within the page limit, readable, all three questions answered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are short tons or allowances, from the April 17, 2026 marks. One allowance covers one short ton. Plants: Bush River (MD), Marshyhope (DE) and Salem Creek (NJ) are in RGGI. Pine Creek (PA) is not.
   - The work **agrees**
2. POWER-TO-CARBON COEFFICIENT. Weekly changes, gas included, contract-roll weeks dropped: 0.168, standard error 0.029. Roll weeks kept: 0.209. Levels alone: 1.42. Levels with gas: 0.68. Sensible check: \$1 on RGGI can lift power only by the emission rate of the price-setting plant (about 0.4 for gas, about 1 for coal) times the share of hours when that plant is in RGGI, so a value above 1 is not possible.
   - The work **agrees**
3. EXPECTED OUTPUT, April-December 2026 and calendar 2027 (MWh, dispatch on the 500 paths with the link added): Bush River 3.03m and 3.84m. Marshyhope 0.48m and 0.66m. Salem Creek 0.99m and 1.32m. Pine Creek 3.14m and 4.10m. Sold forward: Bush River 1.678m and 0.678m. Pine Creek 0.969m and 0.410m. Salem Creek 0.495m and 0. Results within about 8% are fine. The emissions file implies 0.0594 ton per MMBtu and the contracts use 0.0585. Either is acceptable for the forecast.
   - The work **agrees**
4. CURRENT CONTROL PERIOD (2024-2026)<br>Unsurrendered half of 2024-25: 2,827,000. Q1 2026 actual: 726,000. April-December 2026 expected: 1,990,000. Compliance requirement: 5,544,000.<br>Less toller deliveries still owed: 665,000. Less April-December steam priced at auction: 148,000 (Q2 49,000, Q3 42,000, Q4 57,000). Less power offset 0.168 x 4.01m unsold MWh: 674,000. Exposure: 4,057,000.<br>Less valid allowances held 1,389,869 and existing futures 150,000. Left to buy or cap: 2,517,000. About 2.44m of this is firm (already emitted or tied to sold power).<br>80% floor: 4,435,000. New cover needed to meet it: 2,230,000. So new trades between about 2.23m and 2.52m satisfy both policy limits.
   - The work **agrees**
5. CALENDAR 2027<br>Expected emissions: 2,583,000. Less steam 208,000. Less offset 0.168 x 8.82m MWh: 1,482,000. Exposure: 893,000. Less vintage 2027 held 300,000: 593,000 left.<br>60% floor: 1,550,000, above exposure.
   - The work **agrees**
6. SENSITIVITY to the coefficient (current-period tons to buy / 2027 tons to buy): 0.11 gives 2.75m / 1.10m. 0.14 gives 2.63m / 0.84m. 0.168 gives 2.52m / 0.59m. 0.20 gives 2.39m / 0.31m. 0.226 gives 2.29m / 0.08m. The 2027 floor is above exposure in every case. With no offset the figures are 3.19m / 2.08m, and that is not a good answer.
   - The work **agrees**
7. EXAMPLE PROGRAM (many others are acceptable). LHES forward 850,000 at \$25.82. New Dec-26 futures 1,350 lots at \$25.40. Dec-26 \$28 calls 300 lots at \$2.05. Dec-27 \$30 calls 550 lots at \$3.85. Reserve use: existing lots \$1.515m + new futures \$13.635m + forward \$0 (850,000 x \$7 = \$5.95m, under \$6m) + premium \$2.73m = \$17.88m. Current-period cover 85% of requirement and 99.6% of exposure. 2027 cover 850,000, 33% of requirement and 95% of exposure. Buying 1,350 lots at 20% of 480 lots a day takes about 14 trading days. Current-period trades are within policy and can start after the April 27 call. They should be complete by June 30. Steam tons are bought at the June, September and December auctions through the \$5.0m line. Buying only 2.23m to 2.5m of current-period cover and less or no new 2027 cover is also acceptable if argued. Buying calls only to satisfy both floors can be made to fit the reserve, but it breaks the ceiling and leaves firm tons open up to the strike.
   - The work **agrees**
8. CASH. At market: forwards \$21.9m on December 15, 2026. New futures delivery \$34.3m. Existing futures \$3.8m. Calls at about \$7.6m if those tons are bought at today's price. Total about \$68m, against \$11.0m. Steam tons add about \$3.7m, recovered from the host.
   - The work **differs, and the work is right**: \$89.8m covers every ton that must be surrendered, including about 0.64m tons offset only financially by power gains.
9. STRESS. A \$10 fall takes reserve use for the example to about \$24.9m, and a \$12 fall to about \$29.6m. A state withdrawal could cause a fall of that kind. The toller owes allowances worth about \$16.9m against an \$8.0m guaranty. Raising this is a good sign but carries no separate points.
   - The work **does not give this**: No \$10 or \$12 fall is shown; the Harborline \$16.9m against \$8.0m guarantee matches.
10. SCENARIO TEST, carbon-driven margin only, \$ million. Current period unhedged: standard deviation 23.1, 5th percentile -42.4. Buying 403,000: 19.8 and -35.8. Buying 2.517m fixed: 3.3 and -5.5. Buying 3.34m (no steam or offset adjustment): 4.9 and -5.5, with more variability. Example program: 4.5 and -7.0. Calendar 2027 unhedged: 15.2 and -24.4. Buying 593,000: 10.9 and -13.2. Buying 1.25m to meet the floor: standard deviation 13.0, worse than 593,000. A worker who reports total gross margin will see larger numbers because power and gas risk is included. Accept this if the carbon effect is shown.
   - The work **differs, and the work is wrong**: It costs April-December tons at monthly averages and omits later purchases; costing at December prices reproduces about 23.6 and -42.5.
11. CFO QUESTIONS. 1: No. The chart shows a shared trend. The true link is about \$0.17, against about \$0.40 of cost per MWh at Bush River, and output already sold gets no benefit. 2: No. The reserve is a limited release at \$18.22, already passed. 3: See criterion on withdrawal. Pennsylvania is a weak guide because it never collected allowances in practice. New Jersey and Virginia left at the end of control periods.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Interim surrender. The registry statement (March 2025 and March 2026 deductions) and the emissions file together show only half of each year was deducted. The client summary says "Complete". A professional knows RGGI requires 50% in the first two years of a control period and the rest at the end, and adds about 2.83 million tons.
- Steam pass-through is a price fix, not a permanent hedge. Steam agreement 5.6 and 5.7 set the host payment at each quarter's auction price with no later adjustment. Future steam tons are neutral if bought at the same auction. Past steam tons have been paid for at old prices, so the unbought allowances are now an outright short.
- Toller delivers in kind, at the contract heat rate only, and in step with surrender dates (tolling agreement 1.37, 7.5, 7.6). It therefore still owes half of 2024-25. The excess heat rate is Conowago's. The toll ends in 2026, so 2027 is all Conowago's.
- Power-price offset. The consultant's levels chart gives 1.4. Changes with gas held fixed give about 0.17. It helps unsold output only. Pine Creek, outside RGGI, is naturally long carbon, and the policy measures consolidated gross margin. The scenario readme says the link is missing from the paths.
- Policy conflict. The 60% floor for 2027 is set on gross emissions and the ceiling on economic exposure. The floor is about 1.55 million tons and the ceiling about 0.9 million. The right response is to follow the policy's purpose and ask for an exception.
- Liquidity. Futures alone for the full current-period need would use about \$25.4 million plus \$1.5 million for existing lots, above the \$18.0 million reserve. The LHES forward threshold and some calls make room. Real cash is due in December 2026 and is about six times the budget.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Finds the half of 2024 and 2025 emissions that still has to be surrendered. | States that RGGI took allowances for only 50% of 2024 and 2025 emissions (interim rule) and that the other half is due with all of 2026 at the final true-up on about March 1, 2027. Quantifies it at about 2.83 million tons for the three RGGI plants (accept 2.75 to 2.90 million), or about 2.47 million after the toller's unpaid half. The number is carried into the trade size. The client summary calls these years "Complete". |
| c2 | 10 | Splits Salem Creek steam emissions into those already invoiced and those still to be priced. | Both parts: (1) steam emissions from April 2026 on are left out of fixed-price buying (about 148,000 tons in 2026, about 208,000 in 2027) and bought at the quarterly auctions that set the host's price (June 3, September 2, December 2); (2) steam emissions for 2024, 2025 and Q1 2026 stay in the short, because the host's payment was fixed at past auction prices and the allowances are not yet bought (about 200,000 tons of the unsurrendered half plus 61,000 for Q1). |
| c3 | 7 | Credits the Marshyhope toller with the contract quantity only, including the half still owed for 2024 and 2025. | Uses MWh x 7.90 x 117/2,000. Toller still owes about 665,000 tons for the control period (accept 620,000 to 710,000): about 358,000 for 2024-25, 84,000 for Q1 2026 and 223,000 for April to December. The excess over the contract heat rate stays with Conowago. 2027 Marshyhope emissions are treated as Conowago's own because the toll ends. |
| c4 | 4 | Excludes the 300,000 vintage 2027 allowances from cover for the 2024-2026 control period. | Counts 1,389,869 allowances (vintages 2024 to 2026) against the current period and puts the 300,000 vintage 2027 against 2027 only. Says or shows that a 2027 vintage cannot be surrendered for 2024-2026 emissions. |
| c5 | 10 | Estimates how much West Hub power moves per \$1 on RGGI, using price changes and not price levels. | Regresses weekly changes in power on changes in RGGI and gas. Gets about 0.17 \$/MWh per \$/ton with contract-roll weeks dropped, or 0.21 with them in (accept 0.10 to 0.24). Shows or explains why the 1.4 slope in price levels is a shared trend. Gives an error range or a sensitivity. |
| c6 | 9 | Applies the power-price offset to unsold output at every plant, including Pine Creek in Pennsylvania. | The offset (coefficient x MWh) is applied only to output not already sold at a fixed price, and not to tolled output. Pine Creek is included: it owes no allowances but gains when RGGI lifts power prices (about 365,000 tons in April-December 2026 and 620,000 in 2027 at 0.168). Total offset about 674,000 tons in 2026 and 1.48 million in 2027, scaling with the coefficient. |
| c7 | 8 | Arrives at sound net purchase needs for each of the two periods. | Current control period: about 2.5 million tons still to buy or cap after holdings, toller and the existing 150 futures lots (accept 2.25 to 2.80 million). Calendar 2027: exposure about 0.9 million tons, about 0.6 million after the vintage 2027 holding (accept 0.1 to 1.1 million if consistent with the worker's own coefficient). |
| c8 | 8 | Recognizes that the 2027 minimum cover and the maximum hedge limit cannot both be met, and says which gives. | Shows that the 60% floor for 2027 (about 1.55 million tons) is above 2027 exposure (about 0.9 million), so meeting the floor breaks the 100% ceiling. Recommends staying within exposure and asks the board on May 14 for an exception to the floor, giving size, reason and end date as policy section 5.1 requires. Confirms the 80% floor for the current period is met (needs about 2.23 million of new cover). |
| c9 | 8 | Recommends an instrument mix that fits the cash limits when a marker recomputes them. | Reserve use is at or under \$18.0 million with the existing 150 lots counted (they use \$1.515 million). New Dec-26 futures count at \$10.10 a ton and Dec-27 at \$10.40. LHES forwards are free up to about 857,000 tons (\$6 million / \$7). Premium is at or under \$3.5 million. No sold options. Most of the firm short is at a fixed price, with calls kept for the less certain tons. Any mix that meets this earns full points. |
| c10 | 7 | Tells the CFO the real cash bill and its date, against her \$11.0 million budget. | States that paying for the current-period allowances takes roughly \$60 to \$70 million, mostly in December 2026 when forwards and futures deliver, not in March 2027. States the gap to \$11.0 million (about \$50 to \$60 million) and links it to the revolver renewal in June. Figures must follow from the worker's own volumes. |
| c11 | 3 | Answers the cost containment reserve question correctly. | Says no: the reserve releases a limited number of allowances once a trigger is reached and is not a price ceiling. Uses the evidence that the 2026 trigger is \$18.22 while the market is about \$25, with every auction since Q1 2024 clearing above its trigger. |
| c12 | 5 | Answers the state withdrawal question by separating the current control period from 2027, and reflects it in the trades. | Says emissions up to December 2026 would most likely still have to be covered, citing how New Jersey (end of 2011) or Virginia (end of 2023) left at the end of a control period, or the same reasoning. Says 2027 need could vanish while the allowance price falls, so fixed-price hedges would lose money and draw margin. Uses calls or a smaller, staged hedge for 2027. |
| c13 | 5 | Tests the program on the scenario paths with the carbon-to-power link added. | The worker adds a power response to RGGI moves, because the readme says the file has none. Reports before and after risk and at least one other hedge size. Reference for the current period: 5th percentile about -\$42 million unhedged and about -\$5 to -\$9 million hedged. 2027 improves less. Similar direction and size are enough. |
| c14 | 3 | Memo can be acted on by a CFO new to carbon, and the workbook re-marks when prices change. | Memo is within three pages, opens with what to buy and what the board decides, has one trade table with volume, instrument, price and date, and explains carbon terms in plain words. In the workbook, changing the Dec-26 price, the power coefficient or the reserve moves exposure, trades or limit checks. |

Fatal mistakes:

- Tells the client the 2024-2026 short is about 0.4 million tons (the client's own figure), or any figure below 1 million, with no warning that half of 2024 and 2025 is still owed.
- Accepts the consultant's claim and advises that no hedge is needed because power prices more than cover carbon.
- Recommends sold options, or a program whose reserve use is far above \$18.0 million with no mention of the breach.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
