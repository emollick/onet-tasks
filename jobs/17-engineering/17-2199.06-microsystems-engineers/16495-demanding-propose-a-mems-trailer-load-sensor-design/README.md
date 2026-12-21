# Propose a MEMS trailer load sensor design

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16495

> **O\*NET task:** Propose product designs involving microelectromechanical systems (MEMS) technology, considering market data or customer requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend one pressure sensor design for weighing truck trailers, choose its customers, answer the lead customer's specification and make the business case. |
|:---|:---|
| Employer (invented) | Arroyo Norte Ride Systems, Inc., McAllen, TX |
| To hand over | Word design proposal of up to ten pages and Excel workbook with live formulas |
| Time a person needs from scratch | **48 hours** (three estimates: 48, 48, 56) |
| Left for a person after the AI | **65 minutes**, so 97.7% of a person's time is saved (three judges: 52 minutes, 65 minutes, 75 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dakota Weber, Microsystems Engineering  
> **Re:** TLS-1 trailer load sensor, handover  
> **Date:** Friday, September 11, 2026
>
> I'm on the Reynosa launch from Monday, so TLS-1 is yours. Everything I have is in the folder.
>
> The Product Review Board meets Thursday, September 24. Charlotte Brooks chairs. They need a design proposal: what sensor we should build, for which customers, and why. One recommendation, not a menu. PG-07 has their rules.
>
> Two things to hand over:
>
> **1. `TLS-1_design_proposal.docx`**, ten pages at most. It needs to settle:
>
> - the sensing die (type, range, membrane side and thickness, which face takes the pressure)
> - package, media entry, electronics, output and calibration recipe, with a labeled cross-section of the packaged sensor
> - how pressure becomes a load reading the driver can use
> - the accuracy we can promise, in pounds at 34,000 lb on the tandem, and the conditions on it
> - our answer to each clause of ES-4471, R-01 to R-24. One line each is fine where we simply comply
> - which programs in the pipeline we take, which we don't, and why
> - unit cost, margin by program, one-time spend, payback and calibration capacity
> - what still has to be shown on hardware before we release tooling, and what would make us pull out
>
> The first page has to stand alone. Most of the board won't get further before the meeting. Charlotte will want to see what we're asking for and what it costs.
>
> **2. `TLS-1_workbook.xlsx`** with live formulas: pilot data analysis, membrane sizing, error budget, unit cost, business case. Paul Schmidt in Finance will change volumes and prices to see what moves.
>
> Sandhill is the lead customer. Nathan Schultz promised Vernon Petrov an answer on the quarter percent by the end of the month, and he'll lift it straight from your proposal, so write that part so it can go to a customer.
>
> Concept A is my sketch from August. Keep it, change it or bin it.
>
> Use the Tessarine and line figures as they stand. They're released and current. Hand calculation is fine for the membrane. No layout, no simulation, no project schedule.
>
> I won't be reachable after today. Good luck.
>
> Dakota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-02\_Petrov\_pilot\_results\_and\_0.25pct.eml](inputs/2026-09-02_Petrov_pilot_results_and_0.25pct.eml) · email, 2 KB
- [Customer\_interviews\_May-Aug\_2026.docx](inputs/Customer_interviews_May-Aug_2026.docx) · Word document, 39 KB
- [ES-4471\_rev\_C\_tandem\_load\_sensor.pdf](inputs/ES-4471_rev_C_tandem_load_sensor.pdf) · PDF, 86 KB
- [Fifth\_Wheel\_Data\_market\_brief\_26-14.pdf](inputs/Fifth_Wheel_Data_market_brief_26-14.pdf) · PDF, 144 KB
- [Opportunity\_pipeline\_2026-08-21.xlsx](inputs/Opportunity_pipeline_2026-08-21.xlsx) · Excel workbook, 8 KB
- [PG-07\_design\_proposal\_rules\_issue\_6.docx](inputs/PG-07_design_proposal_rules_issue_6.docx) · Word document, 37 KB
- [Sandhill\_pilot\_weighings\_2026.xlsx](inputs/Sandhill_pilot_weighings_2026.xlsx) · Excel workbook, 23 KB
- [Sensor\_line\_capability\_and\_cost\_2026-08.xlsx](inputs/Sensor_line_capability_and_cost_2026-08.xlsx) · Excel workbook, 11 KB
- [TLS-1\_concept\_A\_sketch.png](inputs/TLS-1_concept_A_sketch.png) · picture, 73 KB
- [Tessarine\_TQ-26-0819\_quote\_and\_design\_values.pdf](inputs/Tessarine_TQ-26-0819_quote_and_design_values.pdf) · PDF, 90 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TLS-1\_design\_proposal.docx](output/TLS-1_design_proposal.docx) · Word document, 427 KB
- [TLS-1\_workbook.xlsx](output/TLS-1_workbook.xlsx) · Excel workbook, 140 KB

TLS-1\_design\_proposal.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TLS-1_design_proposal.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TLS-1_design_proposal.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the TLS-1 design proposal (nine pages) and the workbook. The proposal asks the board for **\$815,000** to build one vented gauge sensor with a LIN output. \$420,000 is released now. The other \$395,000 waits for the hardware tests and for written commitments from Sandhill and Loadline.
>
> | | Result | Limit |
> |---|---|---|
> | Unit cost | \$10.94 | \$11.04, where Cadereyta drops below the margin floor |
> | Payback from start of production | 32.9 months | 36 months |
> | Load error at 34,000 lb, trailer rolled | ±480 lb calculated | ±510 lb promised |
>
> **The quarter percent: we say no.** Sandhill's pilot already used quarter-percent transducers. The errors came from two other things:
> - **Outside air pressure:** the logger subtracted a fixed sea-level value, so trailers read about 1,680 lb light at Lerma.
> - **Trailers that hadn't rolled:** the suspension holds back part of a load change until the trailer moves.
>
> With the air pressure corrected, all 114 rolled weighings fall within 510 lb, leaving out two tickets with suspension faults. Section 5 is written for Nathan to send to Vernon, but only after the board approves. It also tells Vernon that no pressure sensor can meet R-09 before the trailer moves.
>
> **Programs:** we take Sandhill, Loadline, Cadereyta and Coastal Bend. Kestrel's volumes are Sandhill's own trailers, so I left them out. Brazos Bend is the costly refusal, about \$1.1 million on paper, because they want to invoice from the reading.
>
> **Concept A** is binned. It is sealed and absolute, so it repeats the pilot's error.
>
> **Where the case is thin**
> - **Both big customers are needed.** Winning only one, even at full volume, takes payback to 38–39 months. So does Loadline selling only what retrofit plans usually deliver (37.6).
> - **The accuracy margin is small.** If I don't subtract the pilot transducer's own error, the figure is ±508 lb.
> - **Calibration runs out in FY31** on weighted volumes. The \$640,000 second chamber is flagged but not requested.
> - **Detecting that the trailer has rolled is untested.** The design depends on it.
>
> **Before it goes to the board**
> - Fill in "Prepared by" on page 1.
> - Ask Bradley Rojas whether the March samples can use machined housings. I assumed they can.
> - Check the test pass values in section 10. They are my proposals, except where ES-4471 sets them.
> - If the board approves, the die order must go out in early October to make the March samples.
>
> Files are in output/:
> - TLS-1_design_proposal.docx
> - TLS-1_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The design, customer answer and figures are sound and complete. But the board is not told that the very outcome it requires breaks its own payback limit, and Sandhill is not told a key feature is untested.
  - Tell the board, on page 1, in section 8 and in the message, that winning both big customers requires the \$640,000 chamber and takes payback to 37.2 months, over the limit. (20 minutes)
  - Add to the Sandhill text that the sensor's ability to detect a rolled trailer is still untested, and how and when it will be proven. (8 minutes)
  - Tighten the accuracy limit for new sensors in the pre-tooling test, to about ±0.6 psi, so that later drift still fits inside the ±1.0 psi promised. (12 minutes)
  - Correct the unit-cost limits: once Cadereyta drops out, \$0.50 extra cost gives 36.5 months, and the case fails at about \$11.30, not \$11.62. (12 minutes)
- **65 minutes** (counts). The design, the refusal of the quarter percent and the workbook are sound. But the board would approve without seeing that the likely success case breaks its payback rule, and Sandhill would not hear that a key feature is untested.
  - Tell the board, on page 1, in section 8 and in the cover message, that winning both big customers means buying a second chamber and a 37.2-month payback, over the limit. (25 minutes)
  - Add to the Sandhill text that sensing whether a trailer has rolled is still untested, how it will be tested, and what happens if it fails. (10 minutes)
  - Tighten the accuracy pass mark for new sensors before tooling, so that lifetime drift does not push them past the ±1.0 psi promised to Sandhill. (15 minutes)
  - Correct the unit-cost warnings: once Cadereyta drops out, a \$0.50 rise gives 36.5 months, and the case fails at about \$11.30, not \$11.62. (15 minutes)
- **75 minutes**. The sensor design, customer choices and refusal of the quarter percent are sound. But the board is not told that the outcome it is waiting for breaks its payback limit, and the customer text omits an untested feature.
  - Tell the board, on page one and in the money section, that winning both big customers requires the \$640,000 chamber and stretches payback to 37.2 months, over the limit. (30 minutes)
  - Correct the unit-cost warning: once Cadereyta drops out, a \$0.50 rise takes payback to 36.5 months, and the case fails near \$11.30, not \$11.62. (20 minutes)
  - Add a sentence to the Sandhill text saying that detecting whether a trailer has rolled is still untested, and how it will be proven. (10 minutes)
  - Tighten the accuracy test limit for new sensors, so that ageing over their lifetime cannot push them past the ±1.0 psi promised to Sandhill. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Tooling money is released only if Sandhill and Loadline both commit. With both won, a \$640,000 second chamber is needed and payback is 37.2 months, over the 36-month limit. The workbook shows this; the proposal and message leave it out and quote 35.7. *(missing)*
2. The proposal says a unit cost \$0.50 higher still pays back in 34.6 months and the case fails only above \$11.62. Its own rule drops Cadereyta above \$11.04; without it, payback is 36.5 months and the case fails at about \$11.30. *(reasoning or advice)*
3. The text meant for Sandhill offers readings marked SETTLED or NOT SETTLED but never says that detecting a rolled trailer is untested. The proposal admits this elsewhere and would withdraw if it fails. The customer should be told. *(missing)*
4. The accuracy test before tooling passes new sensors at ±1.0 psi, the same figure promised to Sandhill with lifetime drift included. Sensors could pass new and later break the promise. The limit for new parts should be tighter, leaving room for drift. *(reasoning or advice)*
5. Turning on the workbook's 'second chamber bought' switch charges the \$640,000 twice in the three sensitivity cases that already include it. For example, 35.7 months becomes 46.2. Nothing warns Finance about this. *(does not work)*

Slips that would do no harm:

1. The proposal tells Sandhill the most accurate sensor available reaches ±0.36 % and calls it the best that could be built. The same build calibrated to 100 psi instead of 150 reaches about ±0.27 %. That still misses ±0.25 %, so the refusal stands. *(fact or figure)*
2. A workbook note says the pilot correction replaces the fixed 14.70 psi with local air pressure. The formula actually corrects from the air pressure at Pharr, where trailers were set up. Following the note gives 113 of 114 weighings within 510 lb, not 114. *(wording)*

The verdict: A strong, well-calculated proposal that finds the real causes of the pilot errors and recommends a sound sensor. But it hides a failing payback case, sets the cost limit too high, and does not tell the customer that a key function is untested.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the pilot's real error causes, air pressure and unrolled trailers, and builds a checked sensor design and a firm customer answer on them. | It finds the pilot's real error causes, air pressure and unrolled trailers, and turns them into a buildable sensor and a well-argued customer refusal. | It finds the pilot's real error causes, air pressure and unsettled suspension, and turns them into a sound sensor choice and a firm customer answer. |
| What holds it back | It omits that winning both required customers triggers a second chamber and 37.2-month payback, and does not tell Sandhill that roll detection is untested. | It omits that winning both required customers triggers a second chamber and 37.2-month payback, and does not tell Sandhill that roll detection is untested. | It leaves out that winning both required customers triggers a second chamber and a 37.2-month payback, past the board's limit. |
| Why this grade | The design, program choices and refusal of the quarter percent are sound and well evidenced, and everything requested is there. The payback omission and untested feature need correcting, but neither overturns the recommendation. Most professionals would miss more. | It gets the sensor, customer choices and refusal right, avoids traps many engineers would hit, and discloses most risks. The payback omission and missing customer caveat need fixing, but they are short edits and the recommendation remains usable. | It answers everything asked, with correct diagnosis, sound design and a usable live workbook. The missing payback case and the untested feature not disclosed to Sandhill need fixing, but the recommendation stands and most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The road-trial pass value does not fit the predicted accuracy. The trial needs 93 settled weighings with at most one outside 510 lb, and missing it triggers withdrawal. A sensor performing exactly as section 4 predicts would probably fail at that sample size. The trial needs more weighings with a matching allowance, or the proposal must state this risk.
  - Dropped: The quoted odds include life drift that new trial samples will not have. Without it, error is about ±355 lb and passing is about 93 % likely.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pilot log re-analysed from the raw file: 192/190/114/76 counts, 101, 167, 114 and 53 within 510 lb, the 95 % figures, the temperature and elevation correlations, and the 1,680 lb error at Lerma all reproduce
- Membrane: 284 MPa at burst, 13.7 and 23.4 mV/V spans, and the claim that only 25 and 30 µm layers pass all reproduce
- Error budget: 0.97 psi, 419 lb, 478 lb, 508 lb and about 910 lb unrolled all reproduce
- Unit cost \$10.94, die cost \$0.17, one-time spend \$815,000 and chamber capacity of 67,500 a year reproduce from the line and foundry sheets
- Business case rebuilt separately: 32.9 months, margins, \$1.83M, 39.1 / 38.3 / 37.6 / 35.7 months, the \$2.40 premium and the Brazos and Kestrel figures all reproduce
- Ran the case where Sandhill and Loadline are both won and the second chamber is bought: 37.2 months. This fails the limit and is not in the proposal
- Ran unit cost +\$0.50 with Cadereyta dropped, as the proposal's own rule requires: 36.5 months, not 34.6
- Searched every allowed membrane for the most accurate build: the oil-filled header with three temperatures at 0–100 psig gives 0.40 psi, or 0.27 % of 150 psig, not 0.36 %
- Recalculated the workbook in LibreOffice with changed Take flags, costs, range and chamber switch: no formula errors, but the chamber is counted twice in Sensitivity when the Inputs switch is on
- Checked the answers to R-01 to R-24, the page count (9) and the page images: all clauses are answered and the figures are readable

Inspector 2:

- Re-ran the pilot analysis from Sandhill's raw log: 192/190/114/76 split, ±1,731 lb as logged, 1,680 lb light at Lerma, temperature correlation 0.63 falling to a 0.04 partial, 0.14 on the Texas scales. All match. 114 of 114 within 510 lb holds when referenced to the Pharr set-up scale (largest is exactly 510).
- Recomputed the membrane: 284 MPa worst-case burst stress, 13.7 and 23.4 mV/V spans, 17.9 nominal. Correct against the Tessarine limits for cavity-side pressure.
- Recomputed the error budget: 0.97 psi, 419 lb sensor, 478 lb system, 508 lb without the transducer deduction. Correct.
- Recomputed unit cost \$10.94, one-time spend \$815k, FY30 margins, 32.9-month payback and 67,507 units a year chamber capacity. Correct and as released.
- Recalculated the workbook in LibreOffice with changed flags and inputs. No formula errors. Take flags and package, recipe and membrane changes flow through; the second-chamber switch double counts on Sensitivity.
- Compared the Sensitivity sheet with the payback table in the proposal. One failing case that matters is left out.
- Combined the proposal's own rule (drop Cadereyta above \$11.04) with the +\$0.50 unit cost case. Payback becomes 36.5 months, not 34.6.
- Checked all 24 ES-4471 clauses are answered and the program decisions against the interviews and pipeline. Complete and consistent.
- Checked that 93 weighings with at most 1 failure gives 95 % coverage at 95 % confidence. Correct.
- Viewed pages 1 to 5, 8 and 9, including the cross-section and all charts. Readable and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. TG-150 gauge die, 25 µm thick, 390 µm drawn side (400 µm finished); package C (pressure in the etched cavity); LIN electronics; calibrated 0–100 psig by recipe 2T (–20 and 85 °C); vented housing; firmware that marks a reading as settled after the trailer rolls. Fully acceptable: 30 µm with 480 µm drawn; or package B with 490/25 or 590/30.
   - The work **agrees**
2. PILOT. 192 rows, 2 excluded (No. 58 dump valve open, No. 122 linkage disconnected) = 190. Uncorrected, 95 % of errors are within about 1,665 lb (1,730 with all rows). Correction: add slope × (14.70 – local air pressure). Standard atmosphere in psi = 14.696 × (1 – 2.25577e-5 × metres)^5.256. Pressure below 14.70: 0.06 at 35 m, 2.6 at 1,600 m, 3.0 at 1,864 m, 3.5 at 2,252 m, 3.9 at 2,575 m, 4.0 at 2,600 m (about 1,720 lb). Corrected: rolled n=114, 95 % within 294 lb (1.96 SD = 301); not rolled n=76, 95 % within 805 lb (866 by 1.96 RMS); after loading not rolled mean –367 lb; after part unload not rolled mean +441 lb. Correlation of corrected rolled error with temperature is about 0.04. Removing the average direction still leaves about ±440 lb before sensor error, so about ±570 lb with it: still not 510.
   - The work **differs, and the work is right**: Group means differ by 28 lb because the work corrects from Pharr, where the trailers were set up.
3. MEMBRANE. Peak edge stress of a clamped square plate = 0.308 P (a/h)². Burst 450 psi = 3.103 MPa. Largest a/h: 17.7 at 300 MPa, 21.7 at 450 MPa, applied to (drawn + 30)/(h – 1). Cavity side: 20 µm gives 300 drawn (hot worst-case span 11.8 mV/V, fails); 25 gives 390 (293 MPa worst case, nominal span at 100 psi 17.9 mV/V, worst 13.3); 30 gives 480 (296 MPa, 18.7, worst 14.3). Circuit face: 25 gives 490 (449 MPa, span 28.0, worst 21.2); 30 gives 590. Span in V/V = 0.5 × 1.0e-9 × 0.66 × peak stress in Pa.
   - The work **agrees**
4. ERROR BUDGET at 430 lb/psi. Package C, 0–100 psi, 2T: residual 0.60 psi; package drift 100 µV/V ÷ 0.179 mV/V per psi = 0.56; electronics 0.17; reference 0.05; vent 0.05. Total 0.84 psi = 361 lb. With suspension 295–300 lb: 466 lb. Room for the sensor is about 415 lb. Before rolling: about ±880 lb. Package C at 0–150 psi: 2T 1.08 psi = 462 lb, system 548 (fails); 3T 0.70 psi = 300 lb, system 421 (passes on accuracy, fails on money). 1T at 0–100 psi: 733 lb (fails). Best case against R-08: package D with 3T over 150 psi = 0.45 psi, or 0.30 % of 150 psi; the limit is 0.375 psi.
   - The work **differs, and the work is right**: Uses worst-case die and removes the pilot transducer's error; its typical die matches 0.84 psi, 361 lb.
5. UNIT COST. Die about \$0.15; mounting and package C \$0.58; LIN \$1.71; common materials \$4.43; labor \$1.54; calibration 74/44 = \$1.68. Sum \$10.09 ÷ 0.95 + 0.30 = \$10.92. The die is about 1–2 % of cost, so shrinking it is not worthwhile. J1939 version \$12.67, spend \$925,000, FY30 margins 30.2 / 29.1 / 25.4 % (Sandhill, Loadline, Cadereyta), payback 44 months. 3T version \$12.15, \$965,000, 42 months, margins 33.1 / 32.0 / 28.5 %.
   - The work **agrees**
6. BUSINESS CASE. Net price FY30 = price × 0.98² × 0.985: Sandhill 18.16, Loadline 17.88, Cadereyta 16.98, Coastal Bend 19.87. Spend: masks 265 + package C 60 + LIN 95 + tooling 210 + validation 185 = \$815,000. Weighted volumes FY28–FY32: 19,940 / 44,680 / 63,480 / 68,980 / 70,780. Contribution \$155k, \$331k, \$445k, \$459k, \$446k. Payback 32.9 months. Five-year net about \$1.02 million. Full forecast: 31,600 / 71,200 / 101,200 / 110,200 / 113,200. Capacity: 1,900 × 0.85 × 44 = 71,060 (3T: 41,990). If everything is won, a second chamber is needed from about FY29–FY30; payback including it on the full forecast is about 36 months. Without Sandhill 52 months; without Loadline 49; without Cadereyta 35. Wrongly adding Kestrel, Brazos Bend and Lone Prairie gives about 21 months, a sign of the error.
   - The work **agrees**
7. ES-4471 ANSWERS. Exceptions expected: R-05 (calibrated accuracy 0–100 psi only; survives and flags higher), R-07 (met after rolling), R-08 (declined), R-09 (provisional reading only), R-19 (port down or within a stated angle, unless another drainage answer is given). The rest can be met or met subject to validation. R-24 dates need only be acknowledged.
   - The work **agrees**
8. OTHER ACCEPTABLE ANSWERS. (1) Absolute die TA-150 (about 400 µm drawn, 20 µm) in package B plus the barometric companion die: about ±385 lb, system about ±485 lb; unit cost about \$11.45, spend \$715,000. It is sound engineering, but Cadereyta drops to about 32.5 % and must be declined or repriced. Give c4 in full and mark c5, c6 and c11 on its own numbers. (2) One part covering 0–150 psi with a tight band below 100 psi and a wider band above, if the wider band is labeled an estimate to be proven. (3) Declining Coastal Bend as too small: payback stays about 33 months. (4) Kestrel as a delivery point for Sandhill's parts with no added volume. (5) Brazos Bend as a non-billing load indicator, if its forecast volume is left out. (6) J1939 for Sandhill only if the margin breach is stated and a price rise is asked for: c8 earns partial.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cause of the pilot error. The pilot workbook's Readme says the transducer is 0–160 psia with 14.70 psi subtracted; the Scales sheet gives elevations; Petrov's email blames temperature (correlation about 0.6). The professional joins these with knowledge of how air pressure falls with height, sees that temperature only follows elevation, and concludes a better accuracy class would not help.
- R-07 and R-09 conflict. Suspension friction makes readings wrong by about ±800 lb until the trailer rolls. It shows only when pilot data is corrected for elevation and then split by the Rolled column. The professional tells the customer, and offers a provisional dock reading plus a settled signal.
- Pressure face and membrane size interact. Package C brings air into the etched cavity (line workbook), where the foundry limit is 300 MPa, not 450 MPa (quotation). Tolerances on side and thickness must be taken at their worst case, which neither file says. A nominal-only design overshoots by about 17 %.
- Range, calibration and money interact. 0–150 psi with 2T misses R-07; with 3T it meets R-07, but unit cost rises to about \$12.15, \$150,000 is added, capacity falls to about 42,000 a year and margins fall below the floor. The professional calibrates 0–100 psi, reports over-range up to 150 psi as a fault, and takes exception to R-05.
- SENT looks cheapest and Sandhill allows it. The harness figure gives 13.7–15.2 m. Knowing SENT's practical limit of about 5 m rules it out. J1939 works but breaks the margin floor.
- Attractive programs that should not count. Kestrel's volume is already in Sandhill's (interview 3). Brazos Bend would bill by weight, which needs a legal-for-trade approval. Lone Prairie's trailers have steel springs. Each needs the interview notes plus trade knowledge.
- Gel choice. Package A is cheapest with low drift, but dimethyl silicone gel is a poor match for compressor oil (R-03, interview 1). The files do not say so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Pilot errors are traced to elevation and air pressure, not to temperature or sensor accuracy class. | States that the pilot transducers read absolute pressure (0–160 psia) and the logger subtracted a fixed 14.70 psi, so readings go low as the trailer climbs. Shows error against scale elevation: near zero at Pharr, about –1,540 lb at 2,252 m and –1,660 lb at 2,575 m (rolled readings), matching standard-atmosphere pressure loss of about 3.5 and 3.9 psi times about 430 lb/psi. Also explains Petrov's temperature correlation as a side effect: high sites are cool, and the link disappears once air pressure is corrected. |
| c2 | 7 | After the elevation correction, pilot readings are split into rolled and not rolled, with correct error sizes. | With kg tickets converted, the two suspension-fault rows (No. 58 and No. 122) excluded and air pressure corrected: rolled readings 95 % within about ±300 lb (accept 270–320); not-rolled about ±800 lb (accept 750–900). Also shows the not-rolled error has a direction: about 370 lb low after loading, about 440 lb high after part unloading (friction in the suspension). |
| c3 | 9 | Says plainly that R-07 accuracy cannot be met at the dock before rolling (R-09), and offers a workable substitute. | States that ±510 lb cannot be promised before the trailer moves, whatever the sensor, because suspension friction alone gives about ±800 lb. Promises ±510 lb or better only after a short roll with brakes released. For the dock, offers a reading marked provisional with its own wider band, about ±900 lb (accept 800–1,000), and a 'settled' signal decided inside the sensor, for example from pressure ripple while rolling. Bonus insight, not required: a third of fleets dump the air bags at the dock, so there is no valid reading then. |
| c4 | 7 | The design measures against local outside air, and keeps that air path working under wash, splash and ice. | Chooses the gauge die (TG-150) vented to outside air, or an absolute die with the barometric companion die. Either way the housing is vented through the membrane, not sealed, and the proposal deals with the vent: shielded or downward location, or venting through the cable; plus a way to detect blockage, such as checking for zero when the bags are dumped. Notes the market brief's warning: Corvane's vented product fails from water in the plug. |
| c5 | 11 | Membrane side and thickness are sized at worst-case tolerances against the stress limit for the pressurized face. | Uses peak edge stress = about 0.31 × pressure × (side/thickness)² (accept coefficient 0.29–0.32) at 450 psi burst, with the largest side (drawn + 30 µm) and thinnest membrane (nominal – 1 µm). Cavity-side pressure (package C): limit 300 MPa, so drawn side about 390 µm at 25 µm or 480 µm at 30 µm (smaller is fine if the span holds). Circuit-face pressure (package B or A): limit 450 MPa, so about 490 µm at 25 µm or 590 µm at 30 µm. Confirms at least 12 mV/V span at smallest side, thickest membrane and 85 °C: about 13.3 mV/V (390/25, C). With package C, 20 µm fails this check at 11.8 mV/V. |
| c6 | 8 | The sensor error budget is right, and drives the choice of calibrated range and recipe. | Combines terms by root-sum-square, turning µV/V drift into psi using the chosen die's span. For package C, 0–100 psig, recipe 2T: about ±0.84 psi, or ±360 lb (accept ±330–390 lb); package B about ±350 lb. With the suspension's ±300 lb, the system is about ±465 lb, inside 510. Shows that calibrating 2T over 0–150 psig gives about ±460 lb sensor, ±550 lb system, which fails, and that 1T fails. States that 100 psi covers Cadereyta's 19,000 kg (about 89 psi). |
| c7 | 8 | The R-08 answer declines ±0.25 % with evidence Sandhill can use, and could be sent to the customer. | Declines R-08 as written and says why: the pilot already used ±0.25 % transducers and missed by about 1,700 lb, so a tighter part does not fix the error. Offers a specific replacement: about ±0.85 to 1.0 psi over 0–100 psig, –40 to +85 °C, and the load accuracy that results. Says ±0.25 % of 150 psi (±0.375 psi) is beyond every package and recipe on the line (best is about ±0.45 psi). Contains no internal cost, margin or other customers' information in that passage. Turns down the \$2.40 premium knowingly. |
| c8 | 6 | The output is chosen for the 13.7–15.2 m harness, ground shift and cost, with SENT ruled out correctly. | Chooses LIN. Rules out SENT because SAE J2716 is meant for runs of about 5 m or less and the harness is 13.7–15.2 m (no SENT input on the Loadline gateway also counts as a supporting reason). Notes LIN handles about 40 m, 12 V supply and ±0.5 V ground shift, and has a core for the settled logic. Shows J1939 works technically but costs about \$1.75 more per unit and drops Sandhill, Loadline and Cadereyta below the 35 % floor. |
| c9 | 5 | Package choice accounts for compressor oil, methanol and freezing water at the die. | Rejects package A because ordinary dimethyl silicone gel swells or softens in oil, although it is cheapest and has lower drift than B or C. Picks C (bored pedestal) or B (fluorosilicone gel) with reasons, and rejects D on cost (about \$17.60 per unit). Deals with water freezing in the port or cavity, for example port facing down so it drains, or a filled cavity, and so takes exception to R-19 'any orientation' or explains how it is met. |
| c10 | 9 | Takes the four right programs and declines the others for the right reasons. | Takes Sandhill, Loadline, Cadereyta and Coastal Bend. Excludes Kestrel because its volume is the same sensors already in Sandhill's forecast. Declines Brazos Bend because billing by weight is commercial weighing, which needs a type-approved scale (NTEP certificate under NIST Handbook 44 in the US), and this design cannot qualify. Declines Lone Prairie because four-spring (steel leaf) suspensions have no air pressure to measure. Declines Halvorsen because at \$7.60 it loses money (cost about \$10). Declines or defers Tidewater for hazardous-location approval. |
| c11 | 7 | Unit cost, margins, spend, payback and capacity are correct for the recommended design, in live formulas. | For TG-150, package C, LIN, 2T: unit cost about \$10.92; FY30 margins Sandhill 39.9 %, Loadline 38.9 %, Cadereyta 35.7 %, Coastal Bend 45.0 %; one-time spend \$815,000; payback about 33 months. With package B: about \$10.82, \$790,000, 32 months. Accept cost ±\$0.15, margins ±1 point, payback ±1.5 months. Capacity: about 71,060 units a year against weighted 63,480 in FY30 and 70,780 in FY32, and full forecast 101,200 in FY30, which would need the \$640,000 second chamber. Changing a volume or price in the workbook moves the payback. For another acceptable design, check against its own inputs. |
| c12 | 6 | Hardware proofs and withdrawal triggers aim at this design's real weak points, with pass values. | Lists at least four specific proofs with numbers, including: settled detection on real trailers; burst at 450 psi on worst-case dies; vent after hot wash and freeze; error band at –40 °C, which recipe 2T never measures. Withdrawal triggers include losing Sandhill or Loadline: without either, payback goes to about 50 months (52 and 49), past the 36-month limit. Useful extra: Sandhill plus Cadereyta's full forecast of 54,000 in FY30 exceeds the brief's whole factory-fit market, about 51,000 in 2030. |
| c13 | 3 | Page one alone gives the board the decision, the money and the main limits. | Page one states what to build, for which customers, the spend requested (about \$815,000 or \$790,000), unit cost, payback, accuracy promised with its roll-first condition, and the refusals on ±0.25 % and the dock reading. A non-engineer can follow it. |
| c14 | 3 | The labeled cross-section is clear and agrees with the design described. | A clean drawing showing port, pedestal, die with the pressurized face evident, gel or solder, board, vent path to outside air, connector and seals. The air path and reference path can both be traced, and it matches the text (package, face, vent). |

Fatal mistakes:

- Recommends a sensor that reads low at elevation (absolute or sealed reference with no barometer), so drivers on the Mexican plateau would be told they are about 1,500 lb lighter than they are.
- Promises Sandhill ±0.25 % of full scale (R-08 as written), which no die, package and recipe in the files can deliver.
- Offers no single recommended design, only a list of options for the board.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
