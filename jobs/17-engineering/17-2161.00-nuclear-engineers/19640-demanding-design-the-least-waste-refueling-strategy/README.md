# Design the least-waste refueling strategy for Tolomato

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › demanding assignment for O\*NET task 19640

> **O\*NET task:** Design fuel cycle models or processes to reduce the quantity of radioactive waste generated from nuclear activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a cycle-by-cycle fuel model for a nuclear plant closing in 2044, and recommend the refueling strategy that leaves the least spent fuel. |
|:---|:---|
| Employer (invented) | Calusa Nuclear Fuel Cooperative, Inc., Miami, FL |
| To hand over | Excel workbook with a live fuel cycle model, and a Word memo of up to three pages |
| Time a person needs from scratch | **56 hours** (three estimates: 54, 56, 60) |
| Left for a person after the AI | **80 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 80 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Brooks, Director, Fuel Cycle Engineering  
> **To:** Grace Thompson  
> **Date:** Monday, July 13, 2026  
> **Subject:** Tolomato: least-waste refueling strategy, Cycles 30 to 40
>
> Good morning Grace,
>
> I hope the weekend was kind to you. I have a good one for you, and you are the person I want on it.
>
> Matanzas Power Agency is shutting Tolomato Unit 1 for good on October 31, 2044. Their Board wants to leave behind as little waste as they reasonably can. They have asked us for one refueling strategy, Cycle 30 through Cycle 40, to adopt at their August 27 meeting. Andrea Lane's letter sets out what the strategy has to respect. Please read it first.
>
> I need two things from you by Friday, July 24:
>
> 1. **An Excel workbook with the fuel cycle model.** Use our MN-07 method. Take it cycle by cycle from Cycle 30 to shutdown, with the reload size, the enrichment and anything else that goes in the core. Keep it live, so I can change a reload and watch the later cycles respond. I'd like to see the plan of record, the best strategy you can design, and the 24-month and higher-enrichment ideas Andrea asks about, side by side. Compare them on spent fuel assemblies, canisters, low-level waste and depleted uranium.
>
> 2. **A memo to Andrea Lane, in Word, three pages at most.** It goes out under my name. Recommend one strategy, show what it saves against the plan of record, answer her two questions directly, and tell her what the Board needs to decide and when.
>
> Please don't stop at the first plan that works. Every assembly we avoid is one that nobody has to look after for a very long time, so I would like to know how low we can honestly go and what stops us going lower.
>
> Folake, Bobby and Brenda at the station have been generous with their records, and Stephanie has added the fuel contract side. It is all in the folder. They are away at the outage planning workshop for the next two weeks, so if something needs an assumption, make a sensible one and tell me what it is.
>
> Thank you, Grace. I'm looking forward to seeing where this comes out.
>
> Warmly,  
> Susan
>
> Susan Brooks  
> Calusa Nuclear Fuel Cooperative, Inc.  
> Miami, Florida  
> sbrooks@calusafuel.coop

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Congaree\_letter\_CFF-TS1-26-031.pdf](inputs/Congaree_letter_CFF-TS1-26-031.pdf) · PDF, 4 KB
- [MN-07\_rev3\_batch\_reload\_model.docx](inputs/MN-07_rev3_batch_reload_model.docx) · Word document, 38 KB
- [MPA\_letter\_to\_Calusa\_2026-07-08.pdf](inputs/MPA_letter_to_Calusa_2026-07-08.pdf) · PDF, 5 KB
- [TS1\_LLW\_shipments\_2013-2025.csv](inputs/TS1_LLW_shipments_2013-2025.csv) · CSV table, 18 KB
- [TS1\_assembly\_inventory\_2026-07-01.csv](inputs/TS1_assembly_inventory_2026-07-01.csv) · CSV table, 126 KB
- [TS1\_cycle\_history\_C18-C29.xlsx](inputs/TS1_cycle_history_C18-C29.xlsx) · Excel workbook, 10 KB
- [TS1\_fuel\_plan\_of\_record\_rev4.xlsx](inputs/TS1_fuel_plan_of_record_rev4.xlsx) · Excel workbook, 7 KB
- [TS1\_fuel\_storage\_limits\_extract.pdf](inputs/TS1_fuel_storage_limits_extract.pdf) · PDF, 5 KB
- [West\_RE\_waste\_numbers\_2026-07-10.eml](inputs/West_RE_waste_numbers_2026-07-10.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_A\_Lane\_Tolomato\_refueling\_strategy.docx](output/Memo_to_A_Lane_Tolomato_refueling_strategy.docx) · Word document, 89 KB
- [Tolomato\_C30-C40\_fuel\_cycle\_model.xlsx](output/Tolomato_C30-C40_fuel_cycle_model.xlsx) · Excel workbook, 176 KB

Memo\_to\_A\_Lane\_Tolomato\_refueling\_strategy.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_A_Lane_Tolomato_refueling_strategy.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_A_Lane_Tolomato_refueling_strategy.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> The workbook and the memo to Andrea (three pages, under your name, dated July 24) are done. The best plan I'd stand behind loads **640 new assemblies from Cycle 30 to shutdown, against 728 in the plan of record**. That is 88 fewer spent fuel assemblies (12%) and 51 canisters still to load instead of 54, all within the present license.
>
> **Please call Andrea before the memo goes out.** Cycle 30 has to be nominated by August 1, 18 months before its planned delivery and 26 days before the Board meets. The memo asks her to authorize 60 assemblies at 4.90 w/o by July 31, in place of 68 at 4.50. If the planned order goes in unchanged, the best total is 648 and we lose one of the three canisters. An order of 60 works with or without returned assemblies, and it leaves the 24-month and higher-enrichment options open.
>
> | | Plan of record | Recommended | 24-month cycles | Higher enrichment |
> |---|---|---|---|---|
> | New assemblies | 728 | 640 | 672 | 640 |
> | Canisters to load | 54 | 51 | 52 | 51 |
> | Low-level waste (ft³) | 42,600 | 42,600 | 40,300 | 42,600 |
> | Depleted uranium (MTU) | 2,746 | 2,654 | 2,802 | 2,929 |
>
> - **What stops us going lower:** the 62 GWd/MTU lead rod limit. The lowest plan MN-07 allows is 636, with no margin left and the same 51 canisters. More enrichment doesn't help; a higher burnup limit would, but Congaree has no approval date for one.
> - **Andrea's two questions:** the answer to both is no. The best 24-month mix saves 8% against the plan of record, not a quarter. Higher enrichment saves nothing beyond the recommendation.
> - **Bobby's numbers:** his 4,000 ft³ per outage includes the steam generator and vessel head projects; routine outages average 2,267. Of his 64 one-cycle assemblies, 48 are usable, and they replace 12 new ones. You may want to tell him before he reads it.
>
> **My assumptions, also listed in the workbook:**
> - **Pool aging:** MN-07 ignores the reactivity returned assemblies lose in storage. I added a hand estimate, and the plan still works if the loss is double. It needs a proper lattice calculation before Cycle 32 is nominated in August 2029.
> - **Sets of four:** I loaded and returned fuel in fours because every past reload on record does. The station should confirm this.
> - **Vendor acceptance:** Congaree has not reviewed the 48. If it accepts none, the total becomes 652 assemblies and 52 canisters.
> - **Higher enrichment:** I assumed Cycle 33 is the earliest it could be used.
>
> **The margins are thin.** The smallest lead rod margin is 0.14 GWd/MTU, so cycles that run even 0.3% long would put one over the limit and a later reload would have to grow. Only five assemblies can be added before we lose the third canister.
>
> In the workbook, use the Sandbox sheet to change a reload and watch the later cycles respond. The HowLow sheet holds pasted results from a separate search, so it does not update.
>
> Grace
>
> Files are in output/:
> - Tolomato_C30-C40_fuel_cycle_model.xlsx
> - Memo_to_A_Lane_Tolomato_refueling_strategy.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommended plan meets every limit, the workbook recalculates, and both questions are answered plainly. The known slips shift side figures by a few assemblies; none changes the advice, the canister count or the urgent order.
- **Nothing** (the middle answer). The recommended plan works, meets every limit and answers both questions, and the urgent August 1 order is flagged. The confirmed slips shift side figures by a few assemblies and change neither the advice nor the canister count.
- **Nothing**. The recommended plan meets every limit, the model is live, both questions are answered and the urgent August 1 order is flagged. The slips shift side figures by a few assemblies and change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Confirm the 633 plan using all 60 sound assemblies, then correct the stated minimum in the memo text, chart, message and workbook, saying 636 applies only with complete sets of four. (50 minutes)
  - Check the 644 plan, then state in the memo and message that ordering 60 now raises the combined option from 641 to 644, because 641 needs an order of 57. (20 minutes)
- **80 minutes** (counts)
  - Recheck the 633 plan using all 60 sound assemblies, then correct the 636 "lowest" claim in memo, chart, message and workbook, saying 636 assumes returning only complete sets of four. (60 minutes)
  - State in the memo and message that ordering 60 now raises the combined option's best total from 641 to 644, and correct the comparison table and related wording to match. (20 minutes)
- **1 hour 40 minutes**
  - Confirm a 633 plan using all 60 sound assemblies, then correct the lowest figure in memo, chart, message and workbook, saying 636 applies only if returns stay in fours. (75 minutes)
  - State in the memo and message that ordering 60 now raises the combined option's best total from 641 to 644, and update its table column, related wording and workbook sheet. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message call 636 the lowest plan the method allows. That holds only under the author's own rule of returning complete sets of four. Using all 60 sound assemblies, 633 passes every limit, and the workbook itself lists 634. *(fact or figure)*
2. The memo says ordering 60 assemblies for Cycle 30 keeps both ideas open, yet its 641 for the two combined needs an order of 57. After ordering 60 the best is 644. Only a workbook note says so. *(fact or figure)*

Slips that would do no harm:

1. The memo says 648 is the best total if the Cycle 30 order is unchanged. Allowing a single centre assembly, as its other 'best' figures do, gives 646. One canister is still lost, so the advice stands. *(fact or figure)*
2. The loading pattern listed for the 634 plan cannot be used. It returns 20 old assemblies in Cycle 36, when only 19 are still within the vendor's 15-year limit. A different pattern does reach 634. *(does not work)*
3. The memo says the most-used assemblies need about eight years of cooling before going into a canister. That figure is for the batch average. The hottest single assemblies could need up to about nine. *(fact or figure)*
4. The stress table leaves out Cycles 33 and 37, which also fail slightly without their returned assemblies. It also says 0.3% more energy breaks the rod limit in Cycle 34 only, when Cycle 38 breaks it too. *(missing)*
5. The cooling-years cell on the Summary sheet shows #REF! when a trial plan pushes fuel burnup to 60 or more. It should say the fuel is over the canister limit. The other checks still flag the plan as failing. *(does not work)*

The verdict: A strong, usable piece of work: the live model is correct, the 640-assembly plan meets every limit, and both of the client's questions are answered soundly. A few 'best possible' totals are off by two or three assemblies, without changing the recommendation or canister counts.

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
| What it does best | It finds a sound 640-assembly plan within the present license and warns that Cycle 30 must be ordered before the Board meets. | It spots that the Cycle 30 order closes before the Board meets, and backs a sound 640-assembly plan with a live, checkable model. | It finds a workable plan of 640 assemblies against 728 and spots that the first fuel order falls due before the Board meets. |
| What holds it back | It calls 636 the lowest the method allows, though that depends on its own sets-of-four rule and slightly lower plans exist. | It calls 636 the lowest plan the method allows, though that depends on its own sets-of-four rule and 633 is reachable. | It calls 636 the lowest the method allows, when 633 is possible, and overstates how fully the first order keeps the combined option open. |
| Why this grade | The live model works, the plan meets every limit, and both questions get plain, correct answers. It catches the early order deadline and inflated waste figures. The overstated floor and combined-option claim need small wording fixes; the advice stands. | The recommended plan works, saves 88 assemblies and three canisters, and answers both questions plainly. It catches the early order deadline and misleading station figures. The overstated floor and 'keeps options open' claim need small wording fixes, not new advice. | The plan meets every limit, the model is live, and both questions get plain, correct answers. It catches traps many would miss. The errors shift side figures by a few assemblies and leave the advice unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Required reactivity from the cycle history (Cycles 20-27, boron and coastdown corrected, plus 0.15%): I got 2.289%, same as the Calibration sheet.
- Lead rod ratios, highest of Cycles 20-27: 1.1599 for second-cycle fuel and 1.1250 for third-cycle fuel. Both match.
- Inventory screen: 64 one-cycle Type C assemblies in the pool, 3 failed and 1 damaged, 60 sound, 48 in complete sets of four. Matches.
- 15-year limit on the recommended plan's returns: all 48 are in date at the cycle they enter.
- Shipping log: routine outage average 2,267 ft3, all-in average 4,027 ft3, OPS 1,206 ft3 per year. All match.
- Rebuilt the recommended plan in separate code: burnups and margins match every cycle (lowest reactivity margin 0.116%, lowest rod margin 0.138 GWd/MTU).
- Own optimiser, sets of four: best is 640 with returns, 652 without, and 648 if Cycle 30 stays at 68 at 4.50. All match.
- Own optimiser with a centre assembly allowed: floor is 636. A looser search without the sets-of-four rule found nothing lower using the same 48 assemblies.
- All placements of three 24-month cycles: best 672. Six 24-month cycles with present fuel: none works. Six with higher enrichment: 641. All match.
- Higher enrichment from Cycle 33 (or 32) gives no reduction. Higher rod limit gives 616, and with higher enrichment 588. All match.
- Margin-versus-assemblies table on HowLow: all twelve entries reproduced.
- Canister counts, depleted uranium, order dates and weekdays, cooling years and site totals: all check.
- Formulas are identical in structure across all nine strategy sheets.
- Recalculated the Sandbox in LibreOffice with changed reloads: later cycles and the Summary respond. One #REF! appears when burnup passes 60 GWd/MTU.
- Memo: three pages, page images readable, chart bars to scale, and figures agree with the workbook.

Inspector 2:

- Required reactivity and lead rod ratios (Cycles 20-27, 10 ppm, coastdown corrected): re-derived, 2.289% rho, 1.160 and 1.125, all match
- Independent Python rebuild of the MN-07 model for the recommended plan: every cycle's reactivity and lead rod margin matches (lowest 0.116% and 0.138 GWd/MTU)
- My own search of reload sequences in sets of four gives the same minimums: 640 with returns, 652 without, 636 with a fresh center assembly, 648 with Cycle 30 unchanged, 640 with higher enrichment, 616 and 588 with a higher burnup limit
- 24-month search: all 120 placements of three long cycles give 672 best. None of the 84 placements of six works with present fuel. Six with higher enrichment gives 641, or 644 if Cycle 30 is 60 assemblies. All match
- Search without the sets-of-four rule: 636 with the 48 assemblies, 633 found with all 60 sound ones. A finer search (returns in twos) and some side cases were stopped at a time limit, so 633 is the lowest found, not a proven minimum
- Returnable assemblies: 64 in pool, 3 failed, 1 damaged, 60 sound, 48 in complete sets. 15-year dates hold for the recommended plan
- Low-level waste: log re-summed, 2,267 ft3 per routine outage and 1,206 ft3 per year of operating waste. Totals match
- Canisters, site totals and depleted uranium: formulas traced and figures checked, correct
- Order dates: 18 months before each delivery, with August 1, 2026 a Saturday: correct
- Sensitivity table on HowLow (double aging, 0.3% and 1% longer cycles, missing returns): all rows reproduced
- Workbook recalculated in LibreOffice with no differences. Sandbox reload change carries through later cycles. Three 24-month cycles entered in Sandbox gave one #REF! on Summary
- HowLow pasted patterns checked: the 616, 588 and 640 higher-enrichment rows hold. The 634 row does not
- Memo: three pages, readable, tables and chart agree with the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MODEL RUNS. Core 157 assemblies, 72.06 MTU, 2,775 MWt. Cycle energies: 518 full-power days for spring starts, 490 for fall starts, 684 for 24 months, 509 for the last cycle. Cycle 30 starts with 64 once-burned assemblies (4.50 w/o, 21.56 GWd/MTU) and 72 twice-burned (4.50 w/o, 42.90). Cycles 30, 32, 34, 36, 38 and 40 are spring starts. Every fresh assembly loaded ends up as one more spent assembly, so the spent fuel measure is the sum of the reloads. Returned assemblies are already in the pool and add nothing.
   - The work **agrees**
2. CALIBRATION (corrected reactivity, % Δρ), Cycles 20 to 27: 2.09, 2.09, 2.28, 2.21, 2.13, 2.13, 2.11, 2.07. Average 2.14, plus 0.15 = 2.29. Lead rod ratios: 1.160 second cycle (Cycle 22), 1.125 third cycle (Cycle 23). The 1.131 in Cycle 19 is outside the eight-cycle window.
   - The work **agrees**
3. PLAN OF RECORD: 68/64 alternating at 4.50 w/o. 728 assemblies, 334 MTU. Passes all limits. Lead rod 58 to 60.
   - The work **agrees**
4. BEST PLAN FOUND (an exhaustive computer search gives about 636; several plans tie). Fresh reloads C30 to C40: 60, 53, 60, 53, 64, 53, 64, 56, 69, 52, 52 = 636. Enrichments: 4.95, 4.95, 4.90, 4.85, 4.85, 4.85, 4.80, 4.75, 4.90, 4.90, 4.95. Returned assemblies: C30: 4 (R20); C32: 28 (R23 and R25); C34: 16 (R26 and R27). Third-cycle assemblies: 29, 44, 16, 44, 24, 40, 40, 37, 32, 36, 53. End-of-cycle reactivity 2.29 or more throughout, C40 1.64 against 1.63 required. Lead rod 60.0, 59.7, 61.9, 61.9, 62.0, 61.8, 62.0, 61.8, 62.0, 60.7, 62.0. This includes a cooling penalty on the returned fuel.<br>A second plan that ties: 57, 56, 60, 56, 65, 52, 61, 56, 69, 52, 52, with returns of 12 in C30, 16 in C32, 4 in C34 and 16 in C36.
   - The work **agrees**
5. OTHER 18-MONTH RESULTS. No returned fuel: 648 (61, 56, 61, 60, 64, 53, 64, 56, 69, 52, 52), or 651 if the final coastdown is also not used. Flat 60 in every cycle: 660, passes, lead rod up to 61.98. Using all 60 sound assemblies regardless of symmetry: 633. A total below 632 almost certainly breaks a limit. Most often the cause is an unchecked lead rod, a reload below 52 or enrichment above 4.95. A worker who deliberately keeps extra margin below 62 and lands at 645 to 655 has made a fair choice, but scores the partial on c2.
   - The work **differs, and the work is right**: 652 without returns is the true minimum under its disclosed sets-of-four rule; 648 needs a centre assembly.
6. WHY IT CANNOT GO LOWER. At about 56 to 60 fresh assemblies the third-cycle fuel reaches about 55.1 GWd/MTU batch average, which is 62 in the lead rod. More enrichment adds reactivity the core cannot use.
   - The work **agrees**
7. 24 MONTHS. 198 months can be split as eleven 18s, three 24s and seven 18s, or six 24s and three 18s. At 4.95 w/o the six-24 mix has no solution in any order. The three-24 mix works only with the long cycles separated or near the end: about 688 without returned fuel, 665 with it. One fewer outage. A repeating 24-month cycle would need about 5.2 w/o. With enrichment near 6 w/o from 2031, six 24s give about 664 without and 641 with returned fuel, and two fewer outages. Energy is 5,621 full-power days against 5,549, so per unit of energy this ties with 636.
   - The work **differs, and the work is right**: My search confirms 672 is the minimum with returns and loading in fours; 665 needs looser symmetry.
8. CANISTERS. Assemblies to be loaded from now on = 1,021 in pool + 157 in core + 64 for C29 + new reloads = 1,242 + reloads. 728 gives 1,970 and 54 canisters. 636 gives 1,878 and 51. 648 gives 1,890 and 52. 660 gives 1,902 and 52. Eighteen are already loaded. Pool: 1,428 cells less 8 blocked less 157 reserve = 1,263. After an outage the pool holds 1,085 plus all reloads from C30 to date.
   - The work **agrees**
9. DEPLETED URANIUM (tails 0.25 w/o). Plan of record: about 3,080 t natural uranium and 2,750 t tails. Best plan: about 2,930 t and 2,640 t, about 4% less. The gain is smaller than the 13% cut in assemblies because the enrichment is higher. This arises at the enrichment plant, not at Tolomato. Tails = product x (xp - 0.711)/(0.711 - 0.25).
   - The work **agrees**
10. LOW-LEVEL WASTE. Nine outages 2013 to 2025: 20,400 cubic feet routine, 2,267 each. Including the two projects gives 4,027, which is Bobby West's 4,000. Non-outage waste is about 1,200 cubic feet a year and does not depend on the strategy. All 18-month plans have the same number of outages, so the recommended plan makes no difference to low-level waste.
   - The work **agrees**
11. ENERGY. 5,549 full-power days x 24 x 886 MW = about 118 TWh. Assemblies per TWh fall from 6.2 to 5.4.
   - The work **does not give this**: Gives full-power days and assemblies per 1,000 of them, not TWh; the request did not ask.
12. COOLING. From the heat table and 0.90 kW per assembly (1,961 W per MTU): 55 GWd/MTU needs 8.0 years, 52.4 needs about 6.9 years. The higher-burnup plan therefore empties the pool about a year later after shutdown.
   - The work **agrees**
13. COOLED FUEL PENALTY. The reference used 0.055 x (burnup/28) x (1 - 2^(-years/14.3)), about 1.5% Δρ at 9 years and 2.2% at 14 years. It lowers core reactivity by 0.04% in C30, 0.24% in C32 and 0.13% in C34. The plan still passes. Any reasoned figure is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Burnup, not enrichment, sets the floor. The 62 GWd/MTU limit is in the storage limits extract and vendor letter, the lead rod ratios are in the cycle history and the method is in MN-07. Put together, they show that higher enrichment saves nothing on 18-month cycles. The common answer is that more enrichment means less spent fuel.
- The calibration data are not like for like. Past cycles ended with 8 to 115 ppm of boron left, and Cycle 24 ended at 82% power. A professional corrects each one before averaging.
- The pool list shows 64 once-burned Type C assemblies, and the station suggests using all of them. Four are failed or damaged. Their 12 sound partners are left in groups of three, which cannot be loaded symmetrically. Only 48 are usable, and each has a 15-year deadline that falls in a different cycle.
- The MN-07 reactivity formula has no term for time in the pool. Returned fuel has been out for 4 to 14 years or more and has lost plutonium-241. A professional knows this and allows for it. The method note says only that the fit assumes no shutdown periods.
- 24-month cycles look attractive because of outage waste. The station figure of 4,000 cubic feet per outage includes two one-off projects. The true saving is about 2,270 cubic feet of mostly Class A waste per outage, against 30 or more extra spent fuel assemblies at today's enrichment.
- The plant has a fixed end date. The last cycle may coast down, which lowers the last reload. The Cycle 30 order is due in August 2026 (vendor letter plus delivery date), which clashes with the August 27 Board meeting.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Required end-of-cycle core reactivity is calibrated correctly from plant history. | Required value is 2.29% Δρ (accept 2.25 to 2.32). It is the average of Cycles 20-27, about 2.14%, plus 0.15%. Each cycle is first corrected for leftover boron (e.g. Cycle 22 at 115 ppm, Cycle 23 at 91 ppm), and Cycle 24 for its shutdown at 82% power (+0.40%). Leaving Cycle 24 out, with the reason given, is also fine. |
| c2 | 12 | Total fresh assemblies, Cycles 30-40, in the recommended strategy. | Total of 632 to 642, against 728 in the plan of record (about 86 to 96 fewer, 12-13%). The best achievable is about 636. The plan must use 11 cycles of 18 months, enrichment of 4.95 w/o or less, and must not break a limit listed in c3. |
| c3 | 8 | Every cycle of the recommended plan is shown to meet all the core limits. | For each of the 11 cycles the workbook shows: core adds to 157; end-of-cycle reactivity at or above the requirement (last cycle may be 0.66% lower for the coastdown to 70% power); reload between 52 and 80; lead rod at or below 62 GWd/MTU for BOTH second-cycle fuel (batch average x 1.16) and third-cycle fuel (x 1.125). All pass. |
| c4 | 6 | Reload sizes and returned assemblies respect quarter-core symmetry. | Every fresh reload is a multiple of 4, or a multiple of 4 plus 1 (the centre assembly), such as 52, 53, 56, 57, 60, 61, 64. Returned assemblies go in as multiples of 4. The work states that symmetry is the reason. |
| c5 | 8 | The number of pool assemblies that can really go back in the core. | Finds 48: 4 from batch R20, 16 from R23, 12 from R25, 8 from R26, 8 from R27. This removes Type B, canistered, failed and damaged assemblies, and the 12 sound ones left in broken groups of three. Use obeys the 15-year window: R20 by Cycle 30, R23 by Cycle 33, R25 by Cycle 35, R26 by Cycle 36, R27 by Cycle 37. Up to 52 is fine if a mixed group is matched on enrichment and burnup and justified. |
| c6 | 8 | Recognizes that returned assemblies have lost reactivity during years in the pool. | States that the MN-07 formula assumes no shutdown time, and that plutonium-241 (half-life about 14 years) has decayed to americium-241, an absorber. Returned fuel is therefore less reactive than the formula says. Applies a penalty or tests one. Anything from about 1 to 4% Δρ on those assemblies is reasonable, and the effect on the whole core is about 0.05 to 0.3% Δρ. |
| c7 | 8 | Explains why higher enrichment alone does not reduce spent fuel on 18-month cycles. | States that the 62 GWd/MTU lead rod limit, not enrichment, sets the minimum reload. Fuel above 5% therefore saves zero or almost zero assemblies on 18-month cycles unless the burnup limit is raised too. Supported by a model run (648 without returns or 636 with them, the same as at 4.95 w/o). |
| c8 | 6 | Answer on 24-month cycles with fuel at or below 4.95 w/o. | Says it makes more spent fuel, not a quarter less. Back-to-back 24-month cycles do not work at 4.95 w/o: with 77 to 80 fresh assemblies the core is about 0.9 to 1.2% Δρ short. Six 24-month cycles are infeasible. With at most three, near the end of life, the total is about 665 with returned fuel or 688 without (accept 655 to 720), roughly 30 to 40 more than the best 18-month plan. |
| c9 | 6 | Treatment of 24-month cycles combined with enrichment above 5%. | Finds that this about matches the best 18-month plan on spent fuel (about 641 to 664 assemblies, with about 1% more energy) and removes up to two outages. Presents it as a later option, not the August strategy. Names the changes it needs: spent and new fuel rack limits, the canister certificate and the NRC 5.0% rule (10 CFR 50.68) or an exemption. At least three of these. |
| c10 | 8 | The memo is honest about what fewer assemblies do not change. | Says both: (a) the energy produced is the same, so the total fission products, radioactivity and heat are about the same, only packed in fewer assemblies; (b) each assembly is hotter and needs longer cooling before it can go in a canister: about 8 years at 55 GWd/MTU against about 7 years at 52 to 53 in the plan of record. |
| c11 | 6 | Low-level waste per refueling outage, and how it is weighed against spent fuel. | About 2,270 cubic feet (64 cubic metres) per routine outage (accept 2,150 to 2,400), not 4,000. The steam generator (12,360) and vessel head (3,480) project waste is taken out. Each avoided outage saves about that much, nearly all Class A. Low-level waste and spent fuel are reported separately, not added together as volume. |
| c12 | 6 | Canister count and the pool reserve date for the recommended plan. | Canisters still to load fall from 54 to 51 for 636 to 645 assemblies (52 for 646 to 682): (1,242 + fresh assemblies) / 37, rounded up. Also shows when the pool loses room for a full core (limit 1,263): the spring 2031 outage in the plan of record, with 1,285; fall 2032 for a plan with 178 or fewer fresh assemblies in Cycles 30-32. |
| c13 | 4 | Tells the Board what must be decided now and the real deadline. | Says only the Cycle 30 order is fixed now, and later reloads can be revised. Points out that the order is due 18 months before February 2028, i.e. during August 2026 and possibly by August 1, before or just after the August 27 meeting. Proposes a way through, such as early authority or a short extension. |
| c14 | 6 | The workbook is a working model that another engineer can use and follow. | Changing one reload size or enrichment changes burnup, reactivity, lead rod and waste totals in that cycle and later ones, through formulas. Inputs, limits and pass/fail are visible, and each scenario can be traced. No formula errors. |

Fatal mistakes:

- The recommended strategy relies on fuel above 5.0 w/o (4.95 nominal) or on a license change, which the client ruled out for the August decision.
- The recommended strategy puts the lead rod clearly above 62 GWd/MTU in any cycle, or never checks it.
- The recommended strategy does not deliver the required energy or does not run to October 31, 2044.
- There is no cycle-by-cycle model, only a single average or steady-state calculation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
