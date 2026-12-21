# Redesign a nanocellulose process to cut waste

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › demanding assignment for O\*NET task 19670

> **O\*NET task:** Design nano-based manufacturing processes to minimize water, chemical, or energy use, as well as to reduce waste production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a lower-water, lower-acid, lower-caustic process for a nanocellulose slurry from plant records, and deliver a report and live balance to the customer. |
|:---|:---|
| Employer (invented) | Creamery Street Colloids LLC, Kettle Ford, IA |
| To hand over | Word design report of up to 10 pages and live Excel mass-balance workbook |
| Time a person needs from scratch | **56 hours** (three estimates: 54, 56, 60) |
| Left for a person after the AI | **2 hours 25 minutes**, so 95.7% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 25 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Moore, Director of Supply, Loess Ridge Seed Finishing, Inc.  
> **To:** Process engineering, Creamery Street Colloids LLC, Kettle Ford, Iowa  
> **Cc:** Frances Hill  
> **Date:** Monday, 9 March 2026  
> **Subject:** CNC-Na process redesign, due Friday 20 March
>
> Frances says you run process design, so this comes straight to you.
>
> We want to keep buying your nanocrystal slurry. We can't keep buying it made the way it is made now. Design me a new process for it. Here is what I told my board, all per kg of dry CNC shipped:
>
> - City water off the meter: 120 L or less
> - Purchased sulfuric, 100% basis: half of what you used in the second half of 2025
> - Purchased caustic, 100% basis: 0.5 kg or less
> - Electricity: no higher than second half of 2025
> - Nothing hauled off as waste
>
> PS-031 does not change. Two batches a week, same shifts. Running by 1 July. We will put in up to \$75,000 for equipment in place, and not a dollar over.
>
> Send me two things:
>
> 1. **A design report in Word, 10 pages at most.** Give me the process you recommend, with a flow diagram and the amounts in every stream per batch. Include how the crew runs it, what we buy, today against the new process against my numbers, what you turned down and why, and what has to be proven before I release money. My board will read page one and nothing else, so make that page stand alone.
> 2. **An Excel workbook with the balance behind it.** Keep it live. Natalie will want to change cake solids, quench strength or number of washes and see the answer move.
>
> If one of my numbers can't be met, say so and give me the one you would put your name to. I have had enough brochures.
>
> Frances has put your plant records, the bench work, the quotes and the letters in one folder. Work from that. I'm traveling and won't be answering questions.
>
> Teresa Moore

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CSC-PFD-114-01\_current\_flow.pdf](inputs/CSC-PFD-114-01_current_flow.pdf) · PDF, 32 KB
- [City\_sulfate\_limit\_notice\_2026-02-11.pdf](inputs/City_sulfate_limit_notice_2026-02-11.pdf) · PDF, 35 KB
- [Fwd\_dilute\_sulfuric\_Upper\_Volga.eml](inputs/Fwd_dilute_sulfuric_Upper_Volga.eml) · email, 2 KB
- [PS-031\_CNC-Na\_specification.pdf](inputs/PS-031_CNC-Na_specification.pdf) · PDF, 35 KB
- [TP-114\_revC\_CNC-Na\_batch\_procedure.docx](inputs/TP-114_revC_CNC-Na_batch_procedure.docx) · Word document, 39 KB
- [batch\_log\_LR\_2025H2.xlsx](inputs/batch_log_LR_2025H2.xlsx) · Excel workbook, 21 KB
- [bench\_study\_NB-27.xlsx](inputs/bench_study_NB-27.xlsx) · Excel workbook, 11 KB
- [equipment\_quotes\_2026-02.pdf](inputs/equipment_quotes_2026-02.pdf) · PDF, 39 KB
- [equipment\_register\_2026-01.xlsx](inputs/equipment_register_2026-01.xlsx) · Excel workbook, 7 KB
- [floor\_notes\_2026-02.txt](inputs/floor_notes_2026-02.txt) · text, 2 KB
- [materials\_and\_utilities\_2026.csv](inputs/materials_and_utilities_2026.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CNC-Na\_process\_balance.xlsx](output/CNC-Na_process_balance.xlsx) · Excel workbook, 173 KB
- [CNC-Na\_process\_redesign\_report.docx](output/CNC-Na_process_redesign_report.docx) · Word document, 508 KB

CNC-Na\_process\_redesign\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CNC-Na_process_redesign_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CNC-Na_process_redesign_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Teresa,
>
> The design report (8 pages, page one stands alone for your board) and the live workbook are done. I recommend \$75,000 for a lined centrifuge, tanks and pumps, so the plant reuses acid and wash water it now sends to the sewer. That includes \$4,040 held back for surprises.
>
> | Per kg of dry CNC shipped | Your number | Second half 2025 | I will sign |
> |---|---|---|---|
> | City water off the meter, L | 120 | 1,299 | **150** on 1 July, then 120 |
> | Sulfuric bought, kg | 5.7 | 11.4 | **7.0** |
> | Caustic bought, kg | 0.5 | 9.6 | **0.15** |
> | Electricity, kWh | 12.1 | 12.1 | **7** |
> | Hauled off as waste | None | None | **None**, with a condition |
>
> - **Acid misses your number.** Reused acid comes back at 25% and the reaction needs 64%, so fresh acid must make up the difference. The only equipment quoted that closes that gap costs \$162,200 and arrives in late August.
> - **Water starts high.** The process needs 106 L/kg. The meter also shows about 940 L between batches that no log explains. We get to 120 once most of that is found and stopped.
> - **Waste depends on one company.** Upper Volga Renewable Fuels has offered to take our surplus acid free, but nothing is signed. Don't release money without their letter.
>
> **Three things you didn't ask about**
> - The City limits our sulfate to 1,000 mg/L from 1 July. We discharge about 8,600 now, so the present process must stop on 30 June. The new one is calculated at about 690.
> - Free sulfate in your slurry rises from under 0.05% to about 0.4%. Your limit is 0.50%, so your coating trials should look at it.
> - Half-ester is the tightest property: about 240 expected, against your minimum of 230.
>
> **What I need from you:** release \$21,480 by Friday 27 March, if the three checks in section 9 of the report pass that week. That date meets 1 July, including your four-week coating trials, with no days to spare.
>
> The new-process figures are calculated from bench, trial and plant data. The full loop has not been run yet. My main assumptions are in section 10 of the report. Upper Volga freight has no quote yet; we would pay it, and it is outside the \$75,000.
>
> Natalie can change cake solids, quench strength and number of washes on the workbook's first sheet. It flags any limit she breaks.
>
> Files are in /work/output:
> - CNC-Na_process_redesign_report.docx
> - CNC-Na_process_balance.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The design, costs and honest answers on missed targets are sound. But the one-day schedule leaves out pumping time, the water promise depends on a step nobody is told to do, and one crew instruction could pass bad product.
  - Rework the batch-day timetable to include pumping between tanks, show whether it fits the shift or needs a split day, and correct the workbook's day-length check and affected text. (75 minutes)
  - Tell the crew to collect the last, cleanest filter water separately and give it a container, or raise the water figures and the 120 promise everywhere they appear. (35 minutes)
  - Change the morning filter instruction so crews keep filtering whenever sulfate is above 200 mg/L, not 250, because the higher figure could let out-of-limit product be packed. (5 minutes)
- **2 hours 25 minutes** (counts). The design, costs and honest answers on each target are sound and usable. But the crew's day overruns the shift once pumping is counted, and a few operating instructions would miss the promised water figure or product limit.
  - Rework the batch-day timetable and its workbook check to include pumping between tanks, then overlap steps or move some to next morning so the day fits the shift. (1 hour 30 minutes)
  - Tell the crew to keep the cleanest filter water in its own container, and show it on the diagram and purchase list, so the 106 and 120 litre figures hold. (40 minutes)
  - Change the crew's morning filter trigger from 250 to 200 mg/L sulfate, so no batch is packed over the customer's free-sulfate limit. (5 minutes)
  - Raise the centrifuge acceptance mark, and the matching crew instruction, from 11.8% to about 12% solids, so a machine that passes can finish in three loads. (10 minutes)
- **2 hours 45 minutes**. The design, costs and frank answers on missed targets are sound. But the working day overruns once pumping is counted, the promised water figure rests on an unwritten step, and two pass marks are too loose.
  - Rebuild the batch-day timetable with pumping time between tanks, then show how the day fits the shift or say it doesn't, in both report and workbook. (1 hour 30 minutes)
  - Give the cleanest filter water its own tank and crew instruction, or else restate water use as about 112 litres per kilo and withdraw the promised 120. (60 minutes)
  - Change the crew's instruction so filtering continues whenever sulfate is above 200 mg/L, not 250, because a batch just under 250 could break the customer's limit. (5 minutes)
  - Raise the centrifuge's acceptance mark from 11.8% to about 12% solids, and the matching crew instruction, so a machine that passes can finish within the shift. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The batch-day timetable gives each wash only its mixing and spinning time, with none for pumping about 940 L between tanks. At the workbook's own pump rate that adds about 80 minutes, so the claimed 35 minutes spare disappears and the day overruns the shift. *(reasoning or advice)*
2. The water figure assumes the cleanest filter water is kept apart for reuse, but the design sends it all to one tank and never tells the crew to split it. Mixed, the process needs about 112 L/kg, not 106, and the promised 120 is missed. *(reasoning or advice)*
3. Crews are told to keep filtering only if sulfate in the filter water is above 250 mg/L. A batch just under that would be packed at about 0.51% free sulfate, over the customer's 0.50% limit. The trigger should be the 200 mg/L stop point. *(reasoning or advice)*

Slips that would do no harm:

1. The centrifuge passes its acceptance test at 11.8% cake solids, but at exactly 11.8% the workbook needs a fourth load per spin and fails the one-shift check. The pass mark should sit slightly higher, around 12%. *(fact or figure)*
2. The report says every vessel balance closes to zero in the workbook. The workbook has no such check for the permeate tank, hold tank, water purifier or cleaning step, and the listed streams there are about 7 kg out. *(fact or figure)*
3. In the workbook's what-if sheet, the row labelled as the reported design should stay fixed. Its half-ester figure shifts when the user changes quench strength, for example from 239.9 to 237.4 at 30%. *(does not work)*

The verdict: A strong, candid redesign with a working spreadsheet and a clear front page that admits which targets are missed. But the one-shift schedule omits pumping time, the water promise relies on an unexplained tank split, and one crew instruction could let off-spec product ship.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives a buildable process within \$75,000, says plainly which targets fail, and flags the July sewer limit that shuts the present process down. | It tells the buyer plainly which targets fail, gives figures to sign for, and flags the City sulfate limit that forces the old process to stop. | It gives an honest, buildable process within the \$75,000 ceiling, says which targets fail, and backs every figure with a live workbook. |
| What holds it back | The batch-day timetable leaves out about 80 minutes of pumping between tanks, so the promised single-shift operation does not fit as written. | The batch-day timetable leaves out about 80 minutes of pumping between tanks, so the promised one-shift day does not actually fit. | The batch-day timetable leaves out pumping time between tanks, so the day it says fits the shift would actually overrun. |
| Why this grade | Honest numbers, a clear board page, a live workbook and staged tests before spending beat most professional work. The timetable, water promise and filter trigger need correcting, but the recommended design still stands. | A sound, affordable process with an honest first page, full stream table, live workbook and staged spending. The shift timing, water figure and one filter trigger need correcting, but these are fixable and most professionals would miss more. | It finds the real constraints, admits the missed acid and water targets, and stages the spending behind tests. The timetable, water split and filter trigger need correcting, but those are fixes to a sound design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed second-half 2025 baselines from the batch log (water 1,299 L/kg, acid 11.44, caustic 9.58, power 12.1, 44 started / 43 shipped): all agree
- Checked acid, water, sugar, CNC and sulfate balances behind Table 2: the listed closures hold and the figures match the flow diagram
- Recalculated the workbook in LibreOffice with changed cake solids, quench strength, washes, stop point and caustic renewal: live, no errors, and the sensitivity rows I re-ran match the report
- Checked capital and stage payments against the quotes: \$70,960 + \$4,040 = \$75,000; stages of \$21,480, \$17,260 and \$32,220 are right
- Checked dates, delivery weeks, quote expiry, City notice, Upper Volga terms and PS-031 limits against inputs: they agree
- Tested the 250 mg/L morning action level in the workbook: free sulfate 0.507%, spec check FAILS
- Tested the 11.8% cake pass mark in the workbook: 4 loads per spin, day-length check FAILS
- Traced the batch-day timetable and its formula: no time is allowed for slurry transfer before each wash
- Traced the saved-permeate loop: the two cuts are assumed separate but share one tank
- Looked at report pages 1 to 3 and 8, the full-size flow diagram and the Control sheet image: legible, no overlaps

Inspector 2:

- Second-half 2025 baselines recalculated from the batch log (1,299 L, 11.44 kg acid, 9.58 kg caustic, 12.1 kWh per kg, 940 L gap between batches): all agree. The log copy in the workbook matches the input cell for cell.
- Workbook recalculated in LibreOffice with cake 7, 10 and 20%, quench 20, 22, 30 and 35%, washes 1 to 5, and other inputs: it stays live, the loop converges, balances close and limits are flagged.
- What-if table in report section 5 checked against the workbook: figures agree.
- Stream table: totals, acid, sugar and sulfate balances, and 688 mg/L at the manhole recalculated. They close, but streams 15 and 19 cannot both come from one mixed tank.
- Batch-day timetable checked against pump rate, volumes and the 18 kW heater: no transfer time is allowed.
- Capital list and staged payments: \$70,960 + \$4,040 = \$75,000, and the stages add up. Prices match the quotes.
- Upper Volga terms, City notice, PS-031 limits and quote details and expiry checked against the inputs: correct.
- Bench averages (6:1 and 5:1), spin loss, sugar and colour figures checked against NB-27: correct.
- Turned-down options (evaporator 14 kWh/kg, gypsum 540 kg, 98% acid saving 0.1 kg/kg) recalculated: correct.
- All 8 report pages viewed: legible, no overlaps, page one fits on one page, under the 10-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are per batch of 60 kg dry pulp unless stated. They come from a steady-state balance; small differences from density or rounding are fine.
   - The work **agrees**
2. TODAY (batch log, 43 good batches; LR-25-041 was dumped and LR-25-056 has no closing meter reading): CNC shipped 27.5 kg; water 34,600 L, or 1,260 L/kg; purchased acid 307 kg (100%), or 11.2 kg/kg; caustic 253 kg plus 4 kg CIP, or 9.4 kg/kg; electricity 330 kWh, or 12.0 kWh/kg; sewer sulfate 8,310 to 8,890 mg/L. Targets: water 120, acid 5.6, caustic 0.5, electricity 12.0.
   - The work **differs, and the work is right**: Work gives 1,299, 11.4, 9.6 and 12.1 because it includes the lost batch and the whole meter run, as "used" implies.
3. RECOMMENDED DESIGN<br>1. Acid make-down: 360 kg of 64% acid from 206.5 kg of 93% and 153.5 kg of recovered 25% liquor. Check: 0.93 x 206.5 + 0.25 x 153.5 = 230.4 kg acid. Add the 93% slowly, cooled, because the liquor contains sugar.<br>2. Hydrolysis: 6:1, 45 °C, 90 min. CNC formed 29.5 kg (49.2%); about 30.5 kg of pulp dissolves as sugar.<br>3. Quench in R-101 with about 740 kg of wash-1 centrate from the previous batch, pre-chilled to about 5 °C, jacket on glycol. Liquor is 1,137 kg at 25%; with CNC about 990 L. Heat of dilution is about 42 MJ, a rise of about 11 °C. Without jacket cooling the mix settles at about 37 °C with 20 °C liquor and about 26 °C with 5 °C liquor.<br>4. First spin in the lined basket centrifuge: 246 kg cake at 12% (216 kg liquor). Strong liquor 920 kg: 153.5 kg to the next make-down and 767 kg to export, which holds about 191 kg acid in 650 L (172 gal). Two batches a week make about 343 gal, or two totes part filled. Three loads of 75 L per spin at 25 min each gives about 5 h for four spins, plus mixing.<br>5. Three countercurrent washes at 742 kg. Liquor strength after each: 7.2, 2.1 and 0.55 wt% (0.77, 0.21 and 0.057 mol/L). Acid left in the last cake about 1.2 kg.<br>6. Membrane washing in the acid form at 5% solids: disperse cake to 590 L with 344 L water, then about 2.2 diavolumes (1,290 L; 2.5 with margin is about 1,480 L). Starting acid 2.0 g/L; endpoint about 0.25 g/L sulfate. Sulfate passage from the run sheets is 0.95. Flux fits 24 x ln(7.5/c), about 10 L/m2/h at 5%, so 9 to 11 h, overnight. The first 742 L of permeate feeds wash 3. The cleaner tail, about 550 to 740 L at 0.3 to 0.4 g/L acid, dilutes the next cake or serves as a first rinse.<br>7. Add caustic only now, to pH 6.0 to 7.5: about 0.4 kg NaOH. CIP stays at 4 kg. Total about 4.5 kg, or 0.15 kg/kg. Do not store the product in the acid form.<br>8. Shipped CNC about 29 kg.
   - The work **agrees**
4. WATER: DI needed 1,630 L (2.2 diavolumes) to 1,820 L (2.5), divided by 0.75 for RO recovery, plus 1,600 L CIP. That is 129 to 138 L/kg before reuse. Using tail permeate to disperse the next cake gives 114 to 122, and using what is left for the first CIP rinse gives 107 to 109. So 120 is met only if something is reused or a similar step is taken. City hard water must not touch low-acid crystals because calcium bridges them.
   - The work **agrees**
5. ACID: 192 kg / 29.2 kg = 6.6 kg/kg, 41% down. The target would need 163 kg purchased, so 29% of the acid and its sugar would recycle; steady-state sugar is then 0.29/0.71 x 30.5 kg in 360 kg, about 35 g/kg, and colour fails. 98% acid gives about 6.45 but freezes at about 3 °C (37 °F) in unheated storage. At 90% recycle sugar passes 700 g/kg. The evaporator must remove about 560 kg water a batch, about 475 kWh or 16 kWh/kg. Dialysis gives weaker acid (21%), does not fit the budget with the centrifuge, and leaves a second waste acid stream.
   - The work **agrees**
6. ELECTRICITY: about 140 kWh a batch, or 4 to 6 kWh/kg, mostly because the membrane pump runs 10 h and not 32 h.
   - The work **agrees**
7. SEWER: RO reject, CIP and unused tail come to about 2 to 3 m3 at 100 to 400 mg/L sulfate, pH adjusted. About 8 L of strong liquor spilled to drain would break the limit, so a good report asks for containment. If export stops, 191 kg acid would need about 156 kg NaOH and gives about 188 kg sulfate, which has no lawful sewer route. Fallbacks: stop production, or haul at \$685 a tote, which breaks the no-waste target.
   - The work **differs, and the work is right**: Work's 688 mg/L in 1,962 L follows from a closed sulfate balance including cake acid, city water and cleaning acid.
8. COST: basket centrifuge \$46,800 + \$6,900 = \$53,700. Typical additions: two to four HDPE tanks, basins, PVDF pumps, CPVC kit, conductivity cell, scale, totes. Total about \$65,000 to \$70,000, leaving about \$5,000. T-203 and T-204 (316L, jacketed) may hold dilute wash liquors. Batchwise countercurrent washing needs a separate home for each of the three wash centrates and the permeate. Chemical, water and power savings are about \$500 to \$560 a batch before tote freight.
   - The work **agrees**
9. SCHEDULE: order 30 March, delivery 18 May, hook-up one week, three lots from about 26 May to early June, four weeks of trials to about 1 to 3 July. The first lots make liquor before the outlet opens in mid June, about 170 gal each, so they need totes. The first batches also start without recycled liquor and take a few batches to settle.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES: 4% solids in the membrane step if reuse keeps water in target; two washes with more diavolumes; four washes with the recapture argument; quench in a separate HDPE or lined vessel with cooling shown; dilute washes 2 and 3 left on CF-201 if its 7% cake is used in the balance; neutralizing before membrane washing only if sodium-bearing permeate is kept out of the acid loop.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Saving water raises sulfate concentration. City notice, batch log and floor notes. Caustic and lime both fail the 1,000 mg/L limit, so the acid has to leave as a usable product or go back into the process.
- A small quench is hot and corrosive. Bench part 2, equipment register and quotes, plus expert knowledge of heat of dilution and 316L. A professional quenches in the glass-lined reactor with chilled liquor and buys the lined centrifuge. The 6:1 ratio is what makes the quench fit: at 8:1 it needs about 1,250 L and at 7:1 about 1,120 L.
- The stop point for membrane washing can never be reached. TFF run sheets, TP-114 and the specification. The plateau comes from the crystals' bound charge, not from salt. Permeate is the right measure.
- Washing too far in the centrifuge loses product. Centrates sheet, bench part 3 and floor notes. The changeover depends on acid strength, so it must be recalculated when wash flow or cake solids changes.
- The acid target cannot be met. Recovered acid can be reused only as the dilution water for 93% acid, about 17% of the charge. Bench part 4 blocks heavier reuse because sugar builds up batch after batch. The evaporator quote is based on clean acid and breaks the budget, the energy target and the schedule.
- The outlet and the date are both fragile. The ethanol plant email is unsigned, starts mid June at the earliest and refuses sodium. PS-031 note 4 needs three lots and four weeks. The centrifuge takes seven weeks. Together these leave almost no slack before 1 July.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Keeps strong acid liquor out of the sewer and proves neutralizing it cannot meet the 1 July limit | Shows that cutting water does not cut sulfate, so sulfate concentration rises. Today about 301 kg sulfate per batch goes out at about 8,600 mg/L against the new 1,000 mg/L limit. Sends no strong liquor to MH-1 and states an expected MH-1 sulfate for the new design below 1,000 mg/L (roughly 100 to 500). Also turns down lime for a chemical reason: gypsum dissolves to about 1,300 to 1,600 mg/L sulfate, so lime cannot reach 1,000, and it makes sludge to haul. |
| c2 | 8 | Picks 6:1 acid-to-pulp and a quench near 25 wt% acid, supported by every constraint that fixes them | Uses 6:1 at 45 °C for 90 min (yield about 49%). Rejects 5:1 because runs fail size, PDI, half-ester or colour, viscosity 5,200 cP exceeds the 4,000 cP agitator limit, or lower yield cancels the acid saving. Quenches to about 24 to 26 wt%: 30% loses over 3% half-ester and will not separate; the buyer needs 20% or more and stronger liquor allows more reuse. Checks the quench fits its vessel (about 990 L against 1,050 L in R-101, or another suitable vessel). |
| c3 | 7 | Recognizes that 316L stainless is unsuitable for the 25% acid liquor and keeps it out | States that 316L (T-201, CF-201, the \$11,900 upgrade, the cheap 316L pump) corrodes in sulfuric acid at roughly 10 to 75%, though it copes with today's 6%. Puts every 25% stream in glass, Halar, HDPE, PVDF or CPVC. Buys the Halar-lined basket centrifuge (\$53,700 in place) for this reason. 316L may hold the dilute wash liquors, about 7% cold or weaker. |
| c4 | 8 | Accounts for heat of dilution in the low-water quench and specifies cooling to 25 °C or below | Calculates that acid dilution releases about 35 to 50 MJ, a rise of about 10 to 15 °C on top of mixing. With 20 °C liquor the quench lands near 35 to 42 °C, where the bench shows about 6% half-ester loss at 35 °C. Specifies pre-chilled liquor (about 5 °C), jacket cooling or both, checks it against the 35 kW chiller or 4.6 m2 jacket, and doses at a controlled rate because water is going into strong acid. |
| c5 | 8 | Reuses recovered 25% acid in place of water when diluting purchased 93% acid to 64% | Next batch's 360 kg of 64% acid is made from about 206 kg of 93% and 154 kg of 25% liquor, with no evaporation. Purchased acid is about 192 kg (100% basis) per batch, down from 307. Checks sugar build-up at steady state: about 17 g/kg in the acid, under the bench limit of about 25 g/kg. Accept 15 to 20 g/kg. |
| c6 | 9 | Countercurrent wash balance closes and gives plausible amounts for every stream | Fresh water enters only at the clean end; permeate feeds the last wash and each centrate feeds the stage before, ending as quench liquor. With 3 washes and 12% cake: wash flow about 740 kg, entrained liquor about 216 kg, strengths about 25, 7.2, 2.1 and 0.55 wt%. Strong liquor about 920 kg, of which about 767 kg (190 kg acid, 170 gal) is exported. Accept within 10%, or other figures that balance for a different stated layout. Acid in equals acid out within 2%. |
| c7 | 6 | Switches from spinning to membrane washing on acid strength, citing crystal loss at low acid | Explains that flocs redisperse as acid falls: loss is about 1% at 0.05 mol/L and 9% at 0.015. Links this to today's milky third centrate, which loses about 2.7 kg CNC (9%) per batch. Stops spinning near 0.05 mol/L, which is 3 countercurrent washes. Two washes also pass if water stays within target. Four pass only if the report says the lost crystals return upstream and re-floc. |
| c8 | 9 | Ends membrane washing on permeate sulfate, after about 2 to 3 diavolumes at 4 to 5% solids | Explains that retentate conductivity levels off near 206 µS/cm because of the crystals' own counter-ions, so the 200 stop point can never be met, and would read about 700 at 5% solids. Today's batches met specification by about 1.5 diavolumes but run 8. Sets a permeate endpoint near 250 mg/L sulfate at 5% solids (200 at 4%), with IC check. Gives about 2.2 diavolumes calculated, 2 to 3 with margin, about 1,300 to 1,500 L. |
| c9 | 7 | Today-versus-new table has correct per-kg figures for water, caustic and electricity | Today: water about 1,260 L/kg, caustic about 9.4 (9.2 without CIP), electricity about 12.0 kWh, on about 27.5 kg CNC per batch. New: water 95 to 120, with the 25% RO reject and 1,600 L CIP counted and any reuse shown; caustic 0.05 to 0.3; electricity about 3 to 7. Including the dumped batch is fine if stated. |
| c10 | 8 | Says plainly the half-acid target is missed, gives the achievable figure and shows why | Today 11.2 kg/kg, target 5.6, design about 6.6 (accept 6.3 to 6.9), a cut of about 41%. Explains the limits: 93% acid can absorb only about 17% of its charge as 25% liquor, and 5:1 fails. Rejects the evaporator on numbers: \$162,200, 22 weeks, about 16 kWh/kg against 12 today, and sugar build-up (about 35 g/kg even at half acid, over the limit). Does not count exported acid as saved without saying so. |
| c11 | 6 | Treats the ethanol plant outlet as an unsigned condition and sets out what makes it lawful and acceptable | Says the design depends on it and that no sewer route exists without it. Names at least three: written agreement before money is released; mid-June earliest start; two-tote limit (about 340 gal a week fits); shutdown weeks and storage; sodium-free acid, so caustic is added only after membrane washing. Also covers the rules: corrosive, a co-product only if used as a substitute for bought acid (40 CFR 261.2(e)), shipped as UN2796, Class 8. |
| c12 | 5 | Gives a dated schedule that combines equipment delivery with the customer's own qualification period | Combines 7 weeks' delivery, hook-up, three qualification lots and four weeks of trials (PS-031 note 4). Finds 1 July holds only if the order goes in by about 30 March to early April, or says it will slip and offers stock built on the old process before 1 July. Includes the 1 May city plan and storage for liquor made before mid June. |
| c13 | 5 | Workbook recalculates correctly when cake solids, quench strength or number of washes changes | Formulas run from a clear input area, with no errors. Changing cake solids from 12 to 10% raises last-wash acid and diavolumes (by about 0.6). Changing quench from 25 to 20% raises vessel volume to about 1,225 L and shows it no longer fits. Changing washes from 3 to 2 raises diavolumes to about 3.5. Report figures match the workbook. |
| c14 | 5 | Page one stands alone, and the flow diagram lets a stranger trace every stream | Page one gives the recommendation, each target with met or missed, the equipment cost (about \$63,000 to \$75,000 in place, with a reserve), and the decision and conditions, in plain words. The diagram is drawn clearly, shows the recycle loops with amounts, and gives each held liquor a named tank of suitable material. |

Fatal mistakes:

- The 25% acid liquor is neutralized and sent to the city sewer after 1 July, or is left with no stated destination.
- The design cannot make product to PS-031, for example 5:1 acid ratio adopted despite failed runs, or free sulfate left above 0.50 wt%.
- The report claims the half-acid target is met through equipment over the \$75,000 cap or by arithmetic that does not balance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
