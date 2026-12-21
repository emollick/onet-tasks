# Redesign an overheating press hydraulic circuit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 1421

> **O\*NET task:** Recommend design modifications to eliminate machine or system malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a rubber molding press keeps tripping on hot oil and recommend a hydraulic design change, with calculations, revised schematic, parts list and settings. |
|:---|:---|
| Employer (invented) | Almeda Fluid Power, Inc., Houston, TX |
| To hand over | PDF engineering recommendation with calculations, revised hydraulic schematic, parts list and settings |
| Time a person needs from scratch | **30 hours** (three estimates: 29, 30, 36) |
| Left for a person after the AI | **45 minutes**, so 97.5% of a person's time is saved (three judges: 35 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Ivanova, Plant Engineering Manager, Clinton Drive Rubber & Seal  
> **To:** tariq.montgomery@almedafluidpower.com  
> **Cc:** larry.jordan@almedafluidpower.com  
> **Date:** Tuesday, August 11, 2026  
> **Subject:** Press P-4 hydraulic unit, oil temperature trips
>
> Tariq,
>
> Your company built the hydraulic unit on our P-4 press (job 11-0437). It now trips on high oil temperature most summer afternoons, and it is on its fourth relief cartridge since last July. Each trip costs us a mold load and about 50 minutes.
>
> I want your recommended design modification, one that removes the cause. Another shop has offered a fan cooler and nothing else. Tell me whether that would meet our requirements, with the numbers.
>
> Send me one PDF containing:
>
> 1. The cause of the trips and of the relief valve wear, shown from our log and test data.
> 2. The modification you recommend, the alternatives you rejected and why, and the calculations. Include the expected oil temperature at 102 °F ambient for both packer elements.
> 3. The hydraulic schematic, 11-0437-H1, redrawn as proposed Rev D.
> 4. The parts list, by part number and quantity, from Larry's stock list.
> 5. Pressure settings, nitrogen precharge if you use an accumulator, and the revised step sequence. Darnell Romero will program from it.
> 6. The checks we run before P-4 goes back into production.
>
> Requirements and site conditions are in Reggie Dean's site record. They are not negotiable. I do not need pricing. Larry will quote from your parts list.
>
> I need the PDF by Wednesday, August 19. Our purchase order goes out Monday, August 24, and every part must be on our dock by Thursday, September 3, for the Labor Day weekend outage.
>
> Where you assume a value, say so and give it. I will check the arithmetic.
>
> Attached: your schematic and data sheet, our three-day log, work orders, the site record, and Larry's stock list.
>
> Opal Ivanova  
> Plant Engineering Manager  
> Clinton Drive Rubber & Seal, Houston

Files that came with it ([all of them as text](inputs-as-text.md)):

- [11-0437-DS\_revB\_HPU\_data\_sheet.pdf](inputs/11-0437-DS_revB_HPU_data_sheet.pdf) · PDF, 4 KB
- [11-0437-H1\_revC\_P-4\_hydraulic\_schematic.pdf](inputs/11-0437-H1_revC_P-4_hydraulic_schematic.pdf) · PDF, 35 KB
- [AFP\_press\_parts\_stock\_list\_2026-08-07.xlsx](inputs/AFP_press_parts_stock_list_2026-08-07.xlsx) · Excel workbook, 8 KB
- [P-4\_HPU\_log\_2026-08-04\_to\_2026-08-06.csv](inputs/P-4_HPU_log_2026-08-04_to_2026-08-06.csv) · CSV table, 190 KB
- [P-4\_site\_record\_2026-08-07.docx](inputs/P-4_site_record_2026-08-07.docx) · Word document, 38 KB
- [P-4\_work\_orders\_2025-2026.xlsx](inputs/P-4_work_orders_2025-2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P-4\_HPU\_Rev\_D\_modification\_11-0437.pdf](output/P-4_HPU_Rev_D_modification_11-0437.pdf) · PDF, 399 KB

P-4\_HPU\_Rev\_D\_modification\_11-0437.pdf (the first 2 of 12 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="P-4_HPU_Rev_D_modification_11-0437.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="P-4_HPU_Rev_D_modification_11-0437.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Opal,
>
> The PDF you asked for is ready. It has 12 pages, all six items, and Rev D as a 17 x 11 sheet.
>
> **Cause.** Through every cure, pump P-2 pushes 3 GPM across relief valve RV-1 at about 2,800 psi. That puts 4.9 HP of heat into the oil and cuts the valve seat. It was tolerable at 4-minute cures. At 14 and 18 minutes it makes 60% of the heat, and the tank cannot shed it.
>
> **Recommendation.** Hold cure pressure with a 5-gallon accumulator behind a zero-leak check valve, and send both pumps to tank during the cure.
>
> | Steady oil temperature at 102 °F ambient (limit 135 °F) | CD-7714 | CD-7720 |
> |---|---|---|
> | Today, if TS-1 did not trip | 166 °F | 169 °F |
> | With the fan cooler offered | 141 °F | 143 °F |
> | Rev D | 127 °F | 127 °F |
>
> **Fan cooler.** It does not meet your requirements. It would stop the trips, but the oil would still run 6 to 8 °F over your limit. RV-1 would keep wearing out.
>
> **Delivery.** Every part is in stock or two working days out. All of it can be on your dock by August 27.
>
> **I need three things from you:**
> 1. **Nitrogen, in writing before you order.** At lockout, all oil pressure goes to zero by the steps in section 2.6. The accumulator's nitrogen charge, about 2,400 psi, stays sealed in its shell. I read your "no stored pressure" rule as covering the oil. If it also covers the gas, this design does not comply.
> 2. **A site visit by Friday, August 21,** to measure for the shop-bent tube.
> 3. **Three full nitrogen bottles on site by September 4.** Otherwise, add our rental booster to the order.
>
> **Two warnings for your crew:**
> - **Old program:** Darnell must load the new program before RV-1 is raised to 2,950 psi. The old one would hold the ram 100 psi over your cure limit.
> - **Shutdown:** Open the press before stopping the motor. Your log shows two shutdowns mid-cure, and after Rev D the ram would stay pressurized.
>
> **Still open:**
> - My assumed values are in the appendix. The main ones are the oil stiffness behind the leakage figures and the size of the TP-1 port.
> - Larry needs to confirm the tube sets include the reducing adapters, because the stock list does not say.
> - The engineer, drawn-by and checked-by lines are blank for signature.
>
> Files are in output/:
> - P-4_HPU_Rev_D_modification_11-0437.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 2 |
| Without it | 35 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The diagnosis, design, calculations and program are sound and answer everything asked. Two short corrections come first: a lockout instruction that could leave a pipe under pressure, and a connecting part missing from the order list.
  - Add the valve's manual override step to the drawing's lockout note and lockout check 8, because one pipe section can stay pressurized while all three gauges read zero. (12 minutes)
  - Add the manifold or pipe tee that joins the new ram gauge, sensor, bleed block and accumulator feed to the parts list, or flag it for Larry to source. (15 minutes)
- **35 minutes** (counts). The diagnosis, design, calculations and settings are sound and answer every request. But the lockout instructions could leave one pipe under pressure, and a needed connecting part is missing from the order list.
  - Add the manual valve override step to the drawing's lockout note and to lockout check 8, because the three gauges miss one pipe that can stay pressurized. (15 minutes)
  - Add the connecting manifold or pipe tee at the ram to the parts list, or flag it for Larry to source, so it arrives before the outage. (20 minutes)
- **45 minutes**. The diagnosis, design, calculations and program are sound and answer the request. But one connecting part is missing from the order list, and the lockout instructions on the drawing skip a safety step given elsewhere in the document.
  - Add the manifold or pipe tee that the new ram gauge, sensor, bleed block and accumulator feed connect to, with its size and source, to the parts list. (30 minutes)
  - Add the step of pressing the directional valve's manual override to the drawing's lockout note and to lockout check 8, because no gauge shows pressure trapped in that pipe. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The lockout note on the drawing and lockout check 8 rely on three gauges reading zero. None reads the pipe between the directional valve and new check valve, which can hold pressure. The manual override step given in section 2.6 should be included. *(missing)*
2. The new ram gauge, pressure sensor, bleed block and accumulator feed all connect through a manifold or added pipe tee. Neither is in the parts list or flagged for sourcing, so the quote and order could miss it before the outage. *(missing)*

Slips that would do no harm:

1. The final heat run says to expect oil about 24 °F above room temperature. It runs overnight while the room cools, so a healthy unit would read about 26 to 28 °F, right at the 28 °F pass limit. *(fact or figure)*
2. The document rejects the float-center valve because both pumps would be blocked with nowhere to flow. In fact one would unload and the other would go over the relief valve, repeating today's heating. Rejecting it is still right. *(reasoning or advice)*

The verdict: The work proves the cause from the log and gives a sound, well-calculated fix that keeps the oil near 127 °F. Before use, the lockout steps must cover one unmonitored pipe section, and the parts list needs the missing ram connection manifold or tee.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It proves the cause from the plant's own log, then gives a workable accumulator design with checkable arithmetic, a proper schematic and a programmable sequence. | It proves the cause from the plant's own log, then designs a fix that removes it, with checkable arithmetic and a programmable step sequence. | It proves the cause from the plant's own log, then gives a complete workable fix with checkable calculations, drawing, program steps and fault responses. |
| What holds it back | The lockout note and check 8 skip one pipe section that can hold pressure, and a needed manifold is missing from the parts list. | The lockout note and check 8 miss one pipe section that can hold pressure, and the connecting manifold is absent from the parts list. | The drawing's lockout note and check 8 miss a pipe section that can hold pressure, and the connecting manifold or tee is not on the parts list. |
| Why this grade | All six requested items are delivered with sound numbers, and the cooler question is answered fairly. The lockout omission matters, but section 2.6 gives the fix. The missing manifold is mentioned in the appendix. Both are quick corrections. | All six requested items are delivered, the fix works within the site limits, and the cooler is rejected with numbers. The lockout and manifold gaps need correcting, but the document mentions both elsewhere and each is quickly fixed. | All six requested items are there, the fix removes the cause, and the numbers hold up. The lockout step and missing fitting need correcting, but both are quick fixes, and most professionals would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The diagnosis, design, temperatures, drawing and program steps are sound and usable. But one needed connecting part is missing from the order list, and its delivery is unconfirmed, which could upset the single holiday-weekend installation.
  - Specify the connection block or tee that joins the new gauge, sensor, bleed and accumulator feed to the ram line, add it to the parts list, and confirm its delivery date. (35 minutes)
- **45 minutes** (counts). The diagnosis, design, settings and checks are sound and can be used. But the order will be placed from a parts list that lacks a needed connecting part, which could stall the only outage.
  - Choose the manifold or tee that joins the new gauge, sensor, bleed and accumulator feed to the ram line, add it to the parts list, and confirm its delivery date. (45 minutes)
- **45 minutes**. The diagnosis, design, drawing, settings and checks are sound and answer the request. But the order will be placed from the parts list, and it omits a connecting piece without which the new equipment cannot be fitted during the outage.
  - Choose the manifold or tee that joins the new gauge, sensor, bleed and accumulator feed to the ram line, confirm its delivery date, then correct the parts list and delivery statement. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new gauge, sensor, bleed and accumulator feed join the ram line through a manifold or added tee, mentioned only in the appendix. It is missing from the parts list, so the claim that every part is in stock or two days out is unsupported. *(missing)*

Slips that would do no harm:

1. The report says the accumulator needs a recharge every 16 minutes, or 9 at the design leak. Rapid recharging heats the gas, so less oil goes in; about 12 and 7 minutes is realistic. The oil temperature result still holds. *(reasoning or advice)*
2. The parts list says any orifice plug from 0.073 to 0.080 inch will work. By the report's own formula, 0.073 gives about 806 psi, just over its 800 psi acceptance limit. The specified 0.078 inch plug is fine. *(fact or figure)*

The verdict: The work proves the cause from the plant's data, shows the fan cooler falls short, and gives a sound redesign that meets the temperature limit. Its main fault is a needed ram-line connection fitting left off the parts list, which undermines the delivery promise.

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
| What it does best | It proves the cause from the customer's own log, then gives a complete, checkable redesign that removes the heat source and holds cure pressure. | It proves the heat source from the plant's own log, then gives a workable accumulator circuit with checkable numbers, a programmable sequence and acceptance tests. | It proves the cause from the plant's own log, then gives a workable circuit that meets temperature, pressure, E-stop and space limits with checkable arithmetic. |
| What holds it back | The manifold or tee joining new parts to the ram line is missing from the parts list, so the delivery promise is not fully supported. | The manifold or tee joining the new parts to the ram line is missing from the parts list, so the delivery promise is not fully supported. | The manifold or tee joining new parts to the ram line is missing from the parts list, so the delivery promise is not fully supported. |
| Why this grade | All six requested items are there, the arithmetic can be followed, and the cooler question is answered with numbers. One connecting fitting is missing from the order list, but a site visit before ordering should catch it. | It answers all six requests, removes the real cause, fairly shows the fan cooler falls short, and flags the nitrogen question openly. One missing fitting needs adding before ordering, but most engineers would leave larger gaps. | All six items are delivered, with sound numbers, a clear verdict on the cooler and a design that handles safety traps many would miss. One omitted fitting needs adding before ordering, but the site visit should catch it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Log re-analysed: step averages for kW and psi, six trips at 93 to 99 °F ambient, and the two 22:00 mid-cure shutdowns all match the report
- UA from the 08/04 overnight cooldown: I get 236, 241 and 238 BTU/hr-°F, against 238 used
- Heat balance simulated over the 3-day log: mean error +1.2 °F and worst about 3.2 °F, against 1.2 and 3.0 stated
- Steady oil temperatures at 102 °F recalculated: today 166/169, fan cooler 141.5/142.9, Rev D 127.2/126.7 °F. All match
- AOC-25 result and the cooler ratings needed to reach 135 °F recalculated: match
- Leak-down volume and leakage (2,432 in³, 1.9 and 9.1 in³/min at the stated bulk modulus) recalculated: match
- Accumulator isothermal volumes, precharge temperature table, nitrogen bottle equalising and 5/64 in. orifice drop (615 psi) recalculated: match
- Accumulator recharge checked as a fast (adiabatic) compression: recharge interval is shorter than stated
- Work orders counted: 19 trips, 19 loads scrapped, 7 more on relief valve jobs. Calendar days and weekdays between cartridges match
- Parts list checked against the stock list: part numbers, on-hand quantities, leads and ratings agree. Height is 43 in. against 60 in. clear, and the dates work
- Rev D schematic traced: check valve directions, DV-1 boxes, normally open and normally closed valve positions, orifice and pilot line are correct, and the sequence table agrees with section 5.3
- PLC points: 2 relay outputs, 2 discrete inputs and 1 analog input used, equal to the spares in the site record
- Page images 1, 3, 5 and 7 to 11 viewed: no overlaps or unreadable parts

Inspector 2:

- Motor kW to shaft HP by step, recomputed from the log (cure mean 6.09 kW gives 7.14 HP; idle 2.15 kW gives 2.07 HP): matches
- UA from the overnight and trip cooldowns: I get 236 to 241 BTU/hr-°F, about 238 overall: matches
- Full three-day simulation at UA 238 from motor kW: averages 1.2 °F high, worst 3.0 °F: matches Figure 1
- Steady oil temperature at 102 °F for today (166/169), fan cooler (141/143), Rev D (127/127) and AOC-25 (133.4/134.5): all reproduce
- Work-order counts: 19 trips, 19 loads scrapped on trips, 7 loads on relief jobs, and the cartridge intervals: match
- Leak-down rates, accumulator volumes, recharge intervals, precharge temperature table, nitrogen bottle equalizing: all reproduce
- Rev D schematic traced for every step, E-stop, lockout and pilot venting: consistent with the sequence table and valve types
- PLC points: 2 relay outputs, 2 discrete inputs and 1 analog input used, equal to the spares in the site record
- Parts list checked against the stock list for part numbers, on-hand, leads, height and footprint: listed items match, but the ram-side manifold or tee is missing
- OR-1 pressure drop across the stated acceptable plug range: 558 psi at 0.080 in., 806 psi at 0.073 in.
- All 12 pages viewed: legible, no overlaps, all six requested items present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cause: pump P-2 holds cure pressure by passing 3.0 GPM over RV-1 at 2,800 psi for the whole cure. That is 4.9 hydraulic HP (5.8 shaft HP at 0.85), plus 1.5 HP for P-1 unloaded: about 7.2 to 7.3 HP or 18,300 to 18,500 BTU/hr during cure, against about 2.1 HP or 5,300 BTU/hr with both pumps unloaded. Log power agrees: about 6.1 kW in cure, 2.15 kW idle. Cures went from 4 min (2011 basis, 8.5 min cycle) to 14 and 18 min in 2025. The same continuous relieving wears the RV-1 cartridge, a direct acting valve not meant for it.
   - The work **agrees**
2. Cycle-average heat is about 15,200 BTU/hr at 14 min cure (19 min cycle) and 15,800 at 18 min (23 min cycle). Heat rejection from the log is about 250 BTU/hr-F running (240 from cool-down, using about 455 BTU/F for oil and tank). Unmodified steady oil temperature at 102 F ambient is about 163 F and 165 F, above the 155 F trip. Reasonable range for rejection is 230 to 270.
   - The work **agrees**
3. The 150 BTU/hr-F cooler alone gives about 140 F (14 min) and 141 to 142 F (18 min) at 102 F ambient. It stops the trips but misses the 135 F limit and leaves the relief valve wear. A cooler alone would need about 210 to 230 BTU/hr-F. AOC-25 would meet temperature only.
   - The work **agrees**
4. Leak on the ram side: trapped volume about 2,430 in3 and about 160 psi/min at 2,800 psi. With bulk modulus 200,000 psi that is about 2 in3/min (up to about 2.5 with other fair assumptions), or 28 in3 over 14 min and 36 in3 over 18 min. Without an accumulator pressure falls 150 psi in about 1 minute, so a check valve alone needs frequent pump top-ups.
   - The work **agrees**
5. Expected modification: hold cure pressure with a pilot-operated check in the ram line and an accumulator on the ram side, with both pumps unloaded through the DV-1 center during cure. Pressure sensing must move or be added on the ram side of the check (PTX-5K on the spare analog input). The B port tank connection is removed so B can supply the check valve pilot, or another pilot source is shown. Equivalent circuits that unload P-2 and meet every requirement are acceptable.
   - The work **agrees**
6. Accumulator: 5 gal (ACC-05-30) at about 2,400 psi precharge gives about 56 in3 from 2,800 to 2,650 psi (isothermal), enough for the 18 min cure with no top-up. Filling it takes about 164 in3 or 14 s at 3 GPM, inside the 30 s allowance. 2.5 gal gives about 28 in3 and needs a top-up. 10 gal is about 65 in. tall with stand and safety block and does not fit under 60 in. The 5 gal is about 43 in.
   - The work **agrees**
7. After the change, average heat is about 5,900 to 6,700 BTU/hr and oil is about 125 to 129 F at 102 F ambient for both parts, under 135 F.
   - The work **agrees**
8. Settings and limits: unload near 2,800 psi, reload near 2,700 psi, alarm above 2,650 psi. RV-1 must be raised above the unload point, to about 2,900 to 3,000 psi, no higher than the 3,000 psi accumulator rating. E-stop must not drop the platen, so a normally open bleed directly on a ram-side accumulator conflicts unless the accumulator is isolated. A manual bleed and gauge (ASB-20-M) in the lockout steps meets both rules. Parts must have a lead of 8 working days or less, which rules out PCP-03 (60), RVP-12-35V (12), AOC-40 (10) and ACC-15-30 (15).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
