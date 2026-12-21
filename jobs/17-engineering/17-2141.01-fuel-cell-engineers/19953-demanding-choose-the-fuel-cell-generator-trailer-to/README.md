# Choose the fuel cell generator trailer to prototype

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › demanding assignment for O\*NET task 19953

> **O\*NET task:** Evaluate the power output, system cost, or environmental impact of new hydrogen or non-hydrogen fuel cell system designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate three fuel cell generator designs against a diesel trailer on power, cost and greenhouse gas, then recommend which one to prototype. |
|:---|:---|
| Employer (invented) | Rouge Bend Temporary Power, Detroit, MI |
| To hand over | Live Excel workbook and Gate Committee memo of up to three pages (Word) |
| Time a person needs from scratch | **44 hours** (three estimates: 44, 44, 45) |
| Left for a person after the AI | **65 minutes**, so 97.5% of a person's time is saved (three judges: 52 minutes, 65 minutes, 80 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Fuel Cell Engineering  
> **From:** Theresa Martinez, Director of Engineering, Rouge Bend Temporary Power  
> **Date:** Monday, March 9, 2026  
> **Re:** DP-100Z, which concept do we build?
>
> Hi,
>
> Hope the weekend was good and that your basement stayed dry. Mine did not, so forgive the rambling.
>
> We have Gate 2 on Thursday, March 19 and money for exactly one DP-100Z prototype. Three vendors, three quite different machines: hydrogen PEM, methanol, and propane solid oxide. I need you to evaluate them properly against the diesel trailer they'd replace. That means what each one will really put out, what it costs us per kWh, and what it does for greenhouse gas, on the work our trailers actually do.
>
> Then tell us which one to build. Jacqueline Hayes chairs the committee and she likes one clear answer. If a gate has to bend, say which and why, and on what terms. If the answer is "none of them," I'd want that just as plainly. Oh, and tell us which fuel offer goes with your pick, because Terry has to answer the suppliers that same week.
>
> Two things please:
>
> 1. An Excel workbook (.xlsx) with the evaluation. Beatriz in Fleet Finance will want to change fuel prices, unit prices, stack life and emission factors and watch the answers move, so keep it live. If you crunch the logger file somewhere else, fine, just bring the results in and say how you did it.
> 2. A memo to the Gate Committee (.docx), three pages at most. Jacqueline and Beatriz are not fuel cell people. The committee has already seen Charlotte's scorecard, so say where you come out against it. Also cover what would change your mind, and what the prototype has to prove before we order in quantity.
>
> Everything I have is in the folder: the PRD, the three proposals, Terry's fuel offers and emission factors, Tim's BOMs and radiator numbers, the diesel baseline, last year's rental register and the logger download. I think that's all of it. The PRD has the gates and the costing rules, so start there.
>
> I'm in and out this week (plumber), so use your judgment and write down any assumptions.
>
> Thanks so much. I owe you a coffee.
>
> Theresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Concept\_A\_Halvorsen\_HFS-120\_proposal.pdf](inputs/Concept_A_Halvorsen_HFS-120_proposal.pdf) · PDF, 108 KB
- [Concept\_B\_Tamarack\_MX-105\_quotation.pdf](inputs/Concept_B_Tamarack_MX-105_quotation.pdf) · PDF, 36 KB
- [Concept\_C\_Cuyahoga\_CP-4\_proposal.pdf](inputs/Concept_C_Cuyahoga_CP-4_proposal.pdf) · PDF, 37 KB
- [DP-125\_baseline\_sheet\_FS-125.pdf](inputs/DP-125_baseline_sheet_FS-125.pdf) · PDF, 41 KB
- [PRD-041\_DP-100Z\_requirements\_revC.docx](inputs/PRD-041_DP-100Z_requirements_revC.docx) · Word document, 38 KB
- [Webb\_mule\_radiator\_test.eml](inputs/Webb_mule_radiator_test.eml) · email, 1 KB
- [concept\_scorecard\_v1.xlsx](inputs/concept_scorecard_v1.xlsx) · Excel workbook, 7 KB
- [emission\_factors\_2026.xlsx](inputs/emission_factors_2026.xlsx) · Excel workbook, 11 KB
- [fuel\_offers\_2026Q1.pdf](inputs/fuel_offers_2026Q1.pdf) · PDF, 113 KB
- [inhouse\_BOM\_rev4.xlsx](inputs/inhouse_BOM_rev4.xlsx) · Excel workbook, 11 KB
- [logger\_hourly\_2025.csv](inputs/logger_hourly_2025.csv) · CSV table, 1.5 MB
- [rental\_register\_2025.xlsx](inputs/rental_register_2025.xlsx) · Excel workbook, 235 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DP-100Z\_concept\_evaluation.xlsx](output/DP-100Z_concept_evaluation.xlsx) · Excel workbook, 93 KB
- [DP-100Z\_Gate2\_memo.docx](output/DP-100Z_Gate2_memo.docx) · Word document, 117 KB

DP-100Z\_Gate2\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DP-100Z_Gate2_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DP-100Z_Gate2_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> I've done the Gate Committee memo (three pages) and the live Excel workbook.
>
> **Build Concept C, the Cuyahoga propane solid oxide trailer, for the Long-term desk only, and accept fuel offer P-1.** Events and Contractor stay on diesel for now.
>
> | | A hydrogen | B methanol | C propane, all desks | C propane, Long-term only |
> |---|---|---|---|---|
> | Power at 43 °C, worn stack (gate: 100 kW) | 85 kW | 94 kW | 103 kW | 103 kW |
> | Cost against diesel (gate: 1.35 times) | 1.90 | 1.70 | 1.61 | 1.27 |
> | Greenhouse gas against diesel (gate: 35% lower) | 13% lower | 13% lower | 43% lower | 45% lower |
>
> - **What bends:** C takes over 11 hours to warm up, so it misses the 60-minute ready gate. Long-term deliveries are booked one to three weeks ahead, so that desk can live with it. C also meets the cost gate only on that desk, so the deviation has to name both gates. If the committee won't sign, the answer is none of them.
> - **Scorecard:** Charlotte's first pass put A first. It used tailpipe CO2, new-stack power, 250-a-year prices and headline stack life, and our figures differ on all four.
> - **Hydrogen carbon:** neither local hydrogen offer is zero carbon once you count what replaces it or powers it. We shouldn't repeat those claims.
>
> Before the 19th:
>
> 1. **Cuyahoga's price.** They quoted \$588,000 at 10 a year and \$448,000 at 50. We would buy about 24, so I assumed \$505,000. The cost gate fails above about \$587,000, so please get a written price. We also need their price for a single prototype unit.
> 2. **Propane price.** Terry should ask for a cap of \$2.88 a gallon. The co-op's own range runs to \$3.20, which would break the cost gate.
> 3. **Scale.** This covers about 73 trailers by the end of 2030, not 180, and cuts greenhouse gas across the whole program by 27%. Each trailer costs about \$627,000 to buy, against \$92,000 for diesel.
> 4. **Proof.** Cuyahoga has 1,150 hours on one full unit and no road vibration test. The memo sets pass marks for the prototype; they are my proposals, so Tim should check them.
>
> The Long-term loads rest on only seven logged contracts, but loads 10% higher or lower don't change the answer. I haven't costed standby diesels for customers who can't lose power. The other assumptions are on the workbook's Method sheet.
>
> Beatriz should start on the Inputs sheet and change the yellow cells. The Summary sheet shows whether the recommendation still holds.
>
> Files are in output/:
> - DP-100Z_Gate2_memo.docx
> - DP-100Z_concept_evaluation.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The choice of machine, the fuel offer and the figures behind them hold up. But the committee would be signing price terms that can jointly break the cost limit, and a trial that cannot finish in time.
  - Replace the two separate price ceilings, for the power unit and for propane, with a linked pair or formula that keeps cost within the 1.35 limit, in the memo and covering message. (20 minutes)
  - Rework the prototype trial so it can finish before the May 2027 order date: fewer hours with a matching wear limit, or a later order date, and say so plainly. (20 minutes)
  - Make the workbook's Sensitivity table follow the stack life typed on the Inputs sheet, then test it against the Summary, because Finance was promised this would work. (12 minutes)
- **65 minutes** (counts). The choice of machine, fuel and limits is sound and well supported. But the committee would be signing price terms that can together break the cost limit, and a prototype test that cannot finish in time.
  - Replace the two separate price ceilings, for the power unit and for propane, with pairs that together keep cost within 1.35 times diesel, everywhere they appear. (25 minutes)
  - Rework the prototype trial so its running hours and heat cycles fit before the May 2027 order date, or move the date, and correct the timing paragraph. (20 minutes)
  - Make the Sensitivity sheet follow a stack life typed in for Concept C, so it agrees with the Summary when Finance changes that number. (20 minutes)
- **80 minutes**. The recommendation and main figures are sound and clearly explained. But the two price limits would break the cost rule if both were agreed, the prototype test cannot finish in time, and one table ignores stack-life changes.
  - Replace the two separate price ceilings for the power unit and propane with a pair, or sliding scale, that together stay within the cost limit, everywhere they appear. (30 minutes)
  - Rework the prototype trial so its required running hours and heat cycles fit before the May 2027 order date, or move the dates, and correct the timing paragraph. (30 minutes)
  - Make the Sensitivity table follow a stack life typed on the Inputs sheet, then check it matches the Summary, because Finance will change that number. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo sets two contract ceilings, \$587,000 per power unit and \$2.88 a gallon for propane, as if both could be agreed. Together they give 1.43 times diesel, over the 1.35 limit. Each works only if the other stays at today's assumed price. *(reasoning or advice)*
2. The prototype must run 3,000 hours hot plus six heat cycles, about 3,170 hours. The memo's own window, January to May 10, 2027, has at most about 3,100. The test cannot finish before the order date, and the memo only calls timing "tight". *(reasoning or advice)*
3. Typing a new stack life for Concept C on the Inputs sheet changes the Summary but not the Sensitivity table, which claims every row is live. At 15,000 hours the Summary fails the cost gate while the Sensitivity base case still passes. *(does not work)*

Slips that would do no harm:

1. The memo says hydrogen offer H-1 could supply about 37 Events trailers. That uses a yearly average, but the supply is a fixed 700 kg a day and Events work peaks in summer. On the busiest day it covers only about 23. *(fact or figure)*
2. The sensitivity row that spreads stack replacement cost evenly does so for Concept C but not for the diesel's engine replacements. It shows 1.30 times diesel; treating both alike gives 1.29. The conclusion does not change. *(fact or figure)*

The verdict: The choice is clear and well supported: propane trailers for long-term rentals only, with sound cost, power and carbon figures. But the two price ceilings fail the cost limit if both are used, the prototype test overruns its deadline, and one workbook table ignores stack-life changes.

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
| What it does best | It tests vendor claims against real loads, wear, heat and supply, then gives one clear pick, limited to the desk where it works. | It sees past vendor claims on worn-stack power, hydrogen carbon and stack life, and finds the one desk where a concept passes cost. | It corrects vendor claims on power, stack life, price and hydrogen carbon, then finds the one desk where a concept passes cost and greenhouse gas. |
| What holds it back | The unit price ceiling and propane cap fail the cost gate if both are reached, and the prototype trial does not fit its own window. | The two contract ceilings, unit price and propane price, break the cost gate if both are reached, and the prototype trial cannot finish by the order date. | The two contract ceilings, \$587,000 per unit and \$2.88 propane, break the cost limit if both are agreed, and the prototype trial cannot finish in time. |
| Why this grade | The recommendation is right, well supported and usable, and it catches traps many engineers would miss. The paired price ceilings, trial schedule and one stack-life link need fixing, but none overturns the choice. | It gives one clear, well-supported answer with named limits, a matching fuel offer and a mostly live workbook. The paired price ceilings and trial schedule need correcting, but the recommendation stands and most professionals would miss more. | It gives one clear, well-supported choice with limits, a fuel answer and a live workbook, and avoids traps many engineers would miss. The price ceilings and test schedule need correcting, but the recommendation stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The 25.3 h runtime assumes full tanks when the load goes on. C always arrives cold and burns 26 gal warming up first, so on the fuel it carries it cannot then run 24 h at 40 kW. The memo does not say this and sets no term for a top-up or set tank on delivery day. Only a note on the workbook's Power and Gates sheets mentions it.
  - Dropped: The gate asks for 24 h on fuel carried, and 25.3 h meets it. The workbook notes the warm-up fuel twice; the memo mentions a free site tank.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt days, deliveries and fleet shares by desk from the rental register, and mean loads by contract from the logger file: all match the Duty sheet.
- Checked vendor, BOM, fuel-offer and emission-factor inputs against the source files: no transcription errors found.
- Checked Concept A hot-day power (102 kW new, 85 kW worn), B (94 kW) and C (103 kW) at end of life: correct.
- Checked hydrogen carbon for H-1, H-2 and H-3 (10.2, 28.1 and 17.1 kg CO2e/kg): correct.
- Traced the levelized cost and greenhouse gas formulas, and recalculated the workbook in LibreOffice: base results reproduce with no formula errors.
- Changed loads by plus and minus 10%: C on Long-term stays inside the cost gate (1.244 and 1.297), as the memo says.
- Set the CP-4 price and propane price to the memo's two contract ceilings together: the cost gate fails at 1.43.
- Entered a Concept C stack-life override on Inputs: Summary moves but the Sensitivity case table does not.
- Recounted Long-term turnarounds: 8 of 293 had fewer than two clear days, as stated.
- Counted Events units on rent by day against the H-1 daily volume: the 37-trailer claim fails in season.
- Checked the order and delivery dates (34 weeks) and the trial length: dates are right, but the trial is too short for the pass mark.
- Viewed all three memo pages and most of the workbook page images: readable, and the memo is within three pages.

Inspector 2:

- Rebuilt the Long-term desk hour by hour from the raw logger and register: diesel \$0.5065/kWh, C \$0.643/kWh, ratio 1.27, GHG -45%, stack life 3.99 years. All agree with the submission.
- Register figures: days on rent, 3,348/957/323 deliveries in 2025, one start per Events day, and 8 of 293 Long-term turnarounds tighter than two clear days. All confirmed.
- G1 power: A 101.5 kW new and 84.5 kW worn, B 93.6 kW, C 102.7 kW. Radiator scaling and ageing arithmetic are correct.
- Hydrogen carbon build-up for H-1 (10.2), H-2 (28.1) and H-3 (17.1 kg/kg), and the offer coverage of 12%, 53% and 6%. Correct.
- Scorecard totals 4.60 / 2.50 / 2.75, and the memo's \$627k purchase price, \$13M a year, \$271 a tonne and 27% program cut. All reproduce.
- Recalculated the workbook in LibreOffice with changed fuel price, unit price, volume, load (0.9 and 1.1), CO2e override and price mode: no errors, and the Summary sheet responds correctly.
- Set the CP-4 price to \$587,000 and propane to \$2.88 together: the ratio is 1.43 and the cost gate fails.
- Typed a Concept C stack-life override on Inputs: Summary moves but the Sensitivity base case does not.
- Dates: 34 weeks from March 19, 2026 is Nov 12, 2026, and 34 weeks before Jan 3, 2028 is May 10, 2027. Both right. The trial hours were then checked against that window.
- Viewed all three memo pages and the main workbook pages: legible, no overlaps, memo within three pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DUTY. Units: Events 96, Contractor 148, Long-term 168, total 412. From the register, days on rent per unit in 2025 are about 161, 243 and 296, so on-rent hours per unit-year are 3,871, 5,844 and 7,101. Mean load over on-rent hours from the loggers is 29.0, 18.3 and 41.9 kW, so kWh per unit-year are about 112,200, 107,000 and 297,700. Events units run about 62% of on-rent hours (2,401 h). Rentals started per unit-year: 34.9, 6.5 and 1.9. Long-term is 9% of contracts, 49% of unit-days and 65% of kWh. A simple average of the logger file gives 35.6 kW, which is misleading.
   - The work **agrees**
2. POWER AT 43 °C, END OF LIFE (gate 100 kW). A: radiator limit 152 x (80-43)/(80-28) = 108 kW. With 64 mV lost per cell, extra heat is 144,000 cm2 x current density x 0.064 V. The limit is reached at about 1.23 A/cm2, giving about 85 kW AC. The same calculation with a new stack gives about 102 kW, and at half life about 93 kW. Aged with no heat limit: about 96 kW. B: 94 kW. C: 103 kW. G3 (runtime), G4 (weight) and G7 (noise) pass for all three. G2: A 2 to 3 min, B 50 min, C 11 h (fail).
   - The work **agrees**
3. FUEL CARBON, kg CO2e. Diesel 12.50/gal, propane 7.05/gal, methanol 5.57/gal neat, bio-methanol 1.35/gal. Hydrogen per kg: H-1 about 10.2 (range 10 to 12 with the higher heating value or non-baseload power), H-2 about 28 (43 with non-baseload power), H-3 about 17 (20 with non-baseload power). Either grid factor is acceptable, because no verdict changes. H-3 is 10.6 + 12.5 kWh x grid factor + 0.75.
   - The work **agrees**
4. LONG-TERM RESULTS at about 24.5 units a year. Given as cost per kWh / times diesel / greenhouse gas against diesel. Diesel \$0.507 / 1.00 / 1.12 kg per kWh. A on H-1 \$0.77 / 1.52 / 44% lower (37% lower at the high end), only for about 14 units. A on H-2 \$1.05 / 2.06 / 53% higher. A on H-3 \$0.97 / 1.91 / 7% lower. B on M-1 \$0.82 / 1.61 / 11% lower. B on M-2 \$1.39 / 2.73 / 78% lower, only for about 7 units. C \$0.644 / 1.27 / 44% lower. At 60 units a year C is \$0.61 and 1.20.
   - The work **agrees**
5. CONTRACTOR at 60 a year. Diesel \$0.84 and 1.58 kg. C \$1.43 / 1.70 / 46% lower. A on H-1 \$1.31 / 1.55 / 60% lower. EVENTS at 60 a year. Diesel \$0.55 and 1.09 kg. C \$1.75 / 3.2 / 30% lower. A on H-1 \$1.12 / 2.0 / 42% lower.
   - The work **differs, and the work is right**: Only A on Contractor differs, about 1.47 against 1.55, because the work's longer stack life is correct.
6. WHOLE FLEET, weighted by units and kWh, 60 a year. Diesel \$0.58 and 1.21 kg. C 1.61 times and 43% lower. A on H-1 1.58 times and 48% lower if supply were unlimited. A on H-3 1.92 times and 14% lower. A with H-1 to its cap and H-3 for the rest: about 18% lower. B on M-1 1.70 times and 13% lower. B on M-2 2.73 times and 79% lower. Every concept fails G6 fleet-wide.
   - The work **agrees**
7. CONCEPT C, LONG-TERM, per unit-year. Propane about 26,400 gal, including 6% for average stack aging and 128 gal for warm-ups. Capital: \$505,000 power unit plus \$121,588 house items = about \$627,000, times the capital recovery factor 0.149 = about \$93,400 (\$0.314/kWh). Exchanges: \$84,000 at years 4.0 and 8.0 = about \$16,000 a year. Service \$12,500. Desulfurizer cartridges about \$6,100. Propane about \$63,800. Total about \$191,800. Diesel total about \$150,800, including an engine exchange about every 2.1 years. Savings are about 148 t CO2e per unit-year, or about 10,900 t a year for about 73 units.
   - The work **agrees**
8. STACK LIFE, years (Events, Contractor, Long-term). A 7.5, 1.9, 3.5. B 2.8, 1.9, 1.6. C 1.15, 3.1, 4.0.
   - The work **differs, and the work is right**: A on Contractor is 2.7 years: the 12 kW threshold is module DC, so only 23% of hours fall below it.
9. BREAK-EVENS for C on Long-term at 1.35 times diesel. Propane \$2.87/gal, diesel \$3.72/gal, power unit plus house items up 13%, stack decay about 1.5 times faster (life about 2.6 years, with a small step because exchanges are whole events).
   - The work **agrees**
10. ALTERNATIVES. Discounting exchanges at year end, at the exact date or as an even annual charge moves C only between about 1.27 and 1.29. Pricing at 60 a year with a caveat, or using the non-baseload grid factor, does not change the decision. A small hydrogen pilot of up to about 14 units is a respectable second choice if the worker admits that it misses G1 and G6 and cannot scale. It does not earn full marks on c1. Where a worker states a different but reasonable convention, mark the method and the direction, not the third digit.
   - The work **differs, and the work is wrong**: Even-charge case shows 1.303 because diesel engine exchanges were not switched too; like for like is 1.29.

</details>

<details>
<summary>Complications built into the files</summary>

- No concept passes every gate across the whole fleet. Register, logger file and vendor C proposal have to be combined to see that C works on Long-term rentals and fails on Events and Contractor. A professional splits the duty by desk, limits the recommendation to Long-term and asks for a deviation on ready time.
- By-product hydrogen is declared zero-carbon in the supplier letter and on the Supplier-declared sheet. The logistics paragraph of the letter says the hydrogen feeds a boiler that will switch to natural gas. A professional charges the hydrogen with the replacement gas.
- Concept A's 120 kW is DC, new, at 25 °C. The radiator result is in Tim Webb's email, the voltage, heat and aging data are in the proposal, and the 43 °C end-of-life condition is in the PRD. As the stack ages it makes less power and more heat, so the radiator limits it to about 85 kW. Removing the heat limit altogether gives only about 96 kW, so a bigger radiator alone does not fix it.
- Concept C's 48,000-hour stack life covers hours at temperature only. The unit must travel cold, so every rental is a thermal cycle. The number of moves comes from the rental register.
- Limiting C to Long-term cuts the purchase from 60 to about 24 or 25 units a year, which raises the unit price by about \$70,000. A professional reprices and checks that the cost gate still holds.
- The two fuels that make A and B look clean are capped. By-product hydrogen covers about 14 Long-term units and bio-methanol about 7, against about 73 Long-term units or 180 in all by 2030.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Recommends Concept C (propane solid oxide) for Long-term rentals only, naming ready time as the gate that bends. | One clear pick: build Concept C on propane offer P-1, for the Long-term desk only. Says gate G2 (60 minutes to carry load) is missed because warm-up takes 11 hours, and gives workable terms, such as delivering the day before or leaving a diesel in place overnight. Explains why this is tolerable: Long-term rentals last about five months on average, are scheduled 1 to 3 weeks ahead, and the 60-minute rule came from an Events survey. |
| c2 | 10 | Evaluates each concept separately for the Events, Contractor and Long-term desks and shows that the answer differs by desk. | Cost relative to diesel for Concept C is shown by desk: about 1.2 to 1.3 on Long-term (pass), about 1.7 on Contractor (fail), about 3 on Events (fail). Also shows that the whole-fleet blend for C fails the 1.35 cost gate, at about 1.6. Accept figures within 10%. |
| c3 | 10 | Finds Concept A's radiator-limited net output at 43 °C with an end-of-life stack, and fails it on G1. | About 85 kW AC (accept 81 to 89), against the 100 kW gate. The method must scale the radiator with temperature difference (152 kW x 37/52 = about 108 kW), add the lost 64 mV per cell as extra heat, and subtract air supply, pumps, 5.5 kW fans, 1.6 kW housekeeping and inverter loss. |
| c4 | 4 | Gives end-of-life net output for Concepts B and C: B fails G1 and C passes. | B about 94 kW AC, from (123.4 x 0.90 - 13.0) x 0.955, a fail. C about 103 kW AC, from (133 x 0.88 - 9.5) x 0.955, a pass. Accept within 2 kW. |
| c5 | 10 | Rejects the zero-carbon claim for by-product hydrogen (offer H-1) and charges it for the natural gas that replaces it. | Points out that the supplier burns this hydrogen in its No. 3 boiler today and will burn natural gas instead, so using it causes new emissions. Puts H-1 at about 10 to 12 kg CO2e per kg hydrogen: about 8.3 to 8.9 for replacement gas, about 1.6 to 2.4 for compression, and 0.35 for haulage. |
| c6 | 5 | Rejects the zero-carbon claim for electrolytic hydrogen (H-2) and counts the Michigan grid power it uses. | Uses about 60 kWh per kg at a Michigan grid factor: about 28 kg CO2e per kg with the average factor, or about 43 with the non-baseload factor. Concludes that Concept A on H-2 emits more than diesel (about 50% more or worse). Says yearly certificates from Texas and Oklahoma wind do not change the power actually used. |
| c7 | 7 | Tests the capped fuel offers against fleet demand and shows they cannot supply the program. | By-product hydrogen at 700 kg/day supports about 14 Long-term units (accept 11 to 16), or about 12% of what 180 units need (about 5,600 kg/day). Shows or states that topping up with H-3 takes Concept A well short of the 35% greenhouse gas gate (about 14 to 18% below diesel). Bio-methanol at 380,000 gal/yr supports about 7 Long-term units. |
| c8 | 7 | Works out Concept C stack life from hours plus thermal cycles, separately by desk, instead of using the 48,000-hour headline. | Each rental counts as a full thermal cycle, plus three other cycles a year. Stack life is about 4.0 years on Long-term, about 3.1 on Contractor and about 1.1 to 1.2 on Events. Exchange cost in the model follows these lives (two exchanges in ten years on Long-term). Accept within 10%. |
| c9 | 6 | Reprices the Concept C power unit at the smaller quantity that a Long-term-only program would buy. | Works out about 24 to 25 units a year (60 x 168/412), not 60 or 250. Prices the CP-4 between the 10 and 50 unit quotes at about \$505,000 (accept \$490,000 to \$540,000; straight-line interpolation gives about \$537,000). |
| c10 | 8 | Gets the Long-term results for diesel and Concept C right, in cost and greenhouse gas per kWh. | Diesel: about \$0.51 and 1.12 kg CO2e per kWh. Concept C: about \$0.61 to \$0.66 and 0.62 kg CO2e per kWh. C is about 44% lower in greenhouse gas (accept 41 to 48%) and about 1.2 to 1.3 times the cost. Fuel use for C is raised for stack aging, by about 6% on average. |
| c11 | 6 | States what would reverse the recommendation, as calculated break-even values. | Gives at least three break-evens for the 1.35 cost gate on Long-term. Reference values: propane about \$2.87/gal, diesel about \$3.72/gal, power unit and trailer price up about 13%, stack life down to about 2.5 to 2.7 years. Notes that the propane supplier's own budget range reaches \$3.20, above break-even. Judge the values against the worker's own model. |
| c12 | 6 | Sets prototype tests aimed at what is unproven about Concept C, with pass or stop values. | Names the thin evidence: 22 thermal cycles on a short stack in a furnace, 1,150 hours on propane at full scale, long hours on natural gas only, and no road vibration data. Asks for at least three tests that cover thermal cycling, road transport and voltage loss on propane. Gives numeric limits, such as no more than 0.25% loss per cycle and per 1,000 hours. |
| c13 | 5 | Changing an input in the workbook changes the cost, greenhouse gas and gate results. | Change propane price, a power unit price, stack life or decay rate, and an emission factor. All flow through by formula to per-kWh results and to pass or fail. Inputs sit in one marked place with sources, and the logger method is written down. |
| c14 | 4 | The memo lets a non-specialist see why the scorecard's leader, Concept A, loses. | Within three pages, in plain words, explains that the scorecard used new-stack power, carbon at the trailer only and 250-unit prices. Puts the concepts side by side with key numbers. Says plainly that Concept C still emits CO2 on site and cannot be sold as zero-emission. |

Fatal mistakes:

- Recommends Concept A on the basis that its hydrogen is zero-carbon as the suppliers declare.
- Gives no clear recommendation, so the committee cannot decide.
- Treats vendor headline power, efficiency and stack life as the results, with no evaluation on the logged rental loads.
- Either the workbook or the memo is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
