# Propose a damped crash-test accelerometer design

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16495

> **O\*NET task:** Propose product designs involving microelectromechanical systems (MEMS) technology, considering market data or customer requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a gas-damped 2000 g MEMS accelerometer to a crash-dummy maker's requirements, then write the customer proposal and the sizing workbook behind it. |
|:---|:---|
| Employer (invented) | Stillwater Impact Instruments, Dayton, OH |
| To hand over | Customer proposal (Word) and design sizing workbook (Excel) |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **60 minutes**, so 96.7% of a person's time is saved (three judges: 60 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ostrander-damped** · Tuesday, December 8, 2026
>
> **Wayne Whitfield** 9:14 AM  
> Morning Floyd. Ostrander's spec for the damped 2000 g part is in the folder with Ashley's call notes. Want to take the proposal?
>
> **Wayne Whitfield** 9:16 AM  
> It'd be a new die on PR2 in the housing we already have. Pick the beams, mass, gaps and implant, work out what it'll do, and write it up for Susan and Gregory at Ostrander. Should look like something they'd say yes to, with a decent sketch of the die. Word, on our template, six to eight pages.
>
> **Wayne Whitfield** 9:17 AM  
> Also send me the Excel sizing workbook behind it, live formulas please so I can poke at it. Run the tolerance corners in there too, not just nominal. Hand-calc level is fine, no FEA yet.
>
> **Ashley Ramos** 9:21 AM  
> Two from me 🙂 I put competitor parts and my lab survey in the folder. I'd love this to be a catalog part later, so can you pick a design that suits those labs too? Put how many labs and units a year it would cover in the workbook. That's just for us.
>
> **Ashley Ramos** 9:22 AM  
> And keep our costs, margin, yields and the other labs out of the Word doc. Prices and NRE are fine.
>
> **Wayne Whitfield** 9:24 AM  
> Vikram's cost sheet is current, use that. If we miss one of their targets just say so, no biggie. Musts are musts.
>
> **Wayne Whitfield** 9:25 AM  
> Monday the 14th works for me, then Ashley has the week to get it out by the 18th. Thanks man

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DG-022\_RevF\_PR2\_design\_guide.docx](inputs/DG-022_RevF_PR2_design_guide.docx) · Word document, 80 KB
- [F-031\_proposal\_template.docx](inputs/F-031_proposal_template.docx) · Word document, 38 KB
- [OSS-TR-0417\_RevB\_damped\_accelerometer.pdf](inputs/OSS-TR-0417_RevB_damped_accelerometer.pdf) · PDF, 84 KB
- [Ostrander\_call\_notes\_2026-12-03.eml](inputs/Ostrander_call_notes_2026-12-03.eml) · email, 2 KB
- [SI-64U\_characterization\_CH-2611.xlsx](inputs/SI-64U_characterization_CH-2611.xlsx) · Excel workbook, 11 KB
- [damped\_2000g\_market\_notes.xlsx](inputs/damped_2000g_market_notes.xlsx) · Excel workbook, 8 KB
- [new\_die\_cost\_basis\_Nov2026.xlsx](inputs/new_die_cost_basis_Nov2026.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SII-P-2658\_Ostrander\_damped\_2000g\_proposal.docx](output/SII-P-2658_Ostrander_damped_2000g_proposal.docx) · Word document, 684 KB
- [SII-P-2658\_sizing\_workbook\_INTERNAL.xlsx](output/SII-P-2658_sizing_workbook_INTERNAL.xlsx) · Excel workbook, 145 KB

SII-P-2658\_Ostrander\_damped\_2000g\_proposal.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SII-P-2658_Ostrander_damped_2000g_proposal.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SII-P-2658_Ostrander_damped_2000g_proposal.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wayne, the proposal (7 pages, on F-031) and the sizing workbook are ready. On hand calculation the design meets every must with every tolerance at its limit. Lines 5 and 6 (damping) depend on a fit method that Ostrander still has to accept.
>
> **Design:** 25 µm device layer, four 370 × 80 µm beams, a 1035 µm square mass, 5.0 µm gaps top and bottom, and implant B. The die is 2.48 × 2.14 mm and goes in HS-64.
>
> | | Ostrander asked for | Nominal | Worst case |
> |---|---|---|---|
> | Sensitivity, mV/V/g | 0.015 (target 0.020) | 0.0217 | 0.0201 |
> | Natural frequency, kHz | 18 min | 19.2 | 18.2 |
> | Damping ratio, 0 to 50 °C | 0.3 to 0.8 | 0.49 to 0.55 | 0.40 to 0.69 |
> | Peak stress at 10,000 g, MPa | our limit, 500 | 425 | 465 |
> | Price at 1,500 a year | \$420 target | \$400 | |
> | NRE | \$200,000 budget | \$181,000 | |
> | 12 prototypes | 30 Sep 2027 | 23 Aug 2027 | |
> | Production release | 31 Mar 2028 | 10 Jan 2028 | |
>
> **Misses:**
> - **Tempco:** it runs −0.13 %/°C against a ±0.10 target. The on-die fix costs 30% of the output, which would break the sensitivity must.
> - **Transverse:** the 2% target is met on most units, not all.
>
> **Susan's question:** no, we can't just close the gaps on the SI-64U. No gap gives both the right damping and safe stress at 10,000 g. The proposal shows the table.
>
> **Ashley's labs:** the part suits 14 of the 16, or 2,087 units a year on top of Ostrander's 1,500. Two of those (115 units) would take any damping. The 5 V labs only just clear, at 0.1005 mV/g worst case against the 0.1 they need.
>
> **Please check before it goes out:**
> 1. **Damping fit.** Ostrander's spec doesn't say whether natural frequency is held during the fit. We hold it. If they leave it free, our most damped units read above 0.8 and miss the must. The proposal asks them to accept our method and offers a 5.5 µm bottom gap as the fallback.
> 2. **Side-shock stress.** This is the thinnest stress margin, so it should be the first FEA job.
> 3. **Damping checks in production.** Vikram's sheet has no time for a frequency sweep on each unit, so I offered samples from every wafer. My guess of 5 minutes a unit for a full sweep would make the price \$410.
> 4. **My commitments.** I put the 12 prototypes inside the NRE, and promised that part of lot 1 will be built at the 5.5 µm gap.
> 5. **Catalog rights.** The proposal says nothing about exclusivity. If Ostrander pays the NRE and Ashley wants a catalog part, settle that before the order.
>
> The proposal is dated 18 December, so the 60-day price covers a 1 February order. The workbook has our costs, yields and the lab names in it, so please keep it in-house.
>
> Files are in output/:
> - SII-P-2658_Ostrander_damped_2000g_proposal.docx
> - SII-P-2658_sizing_workbook_INTERNAL.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 5 | 1 |
| Without it | 43 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The design, prices, dates and workbook are sound and answer the request. But the customer will check the numbers, and two statements about mandatory limits promise more than the workbook supports. Both are short wording fixes.
  - Correct the backup design offer: admit its response at 5 kHz may slightly exceed the customer's 5% limit on one model, and that damping could slightly pass 0.8. (20 minutes)
  - Say in the summary and on lines 5 and 6 that damping meets the requirement only if the customer accepts our fitting method, and give the roughly 1.02 worst reading otherwise. (12 minutes)
- **43 minutes** (counts). The design, prices, dates, drawings and workbook are sound. But the customer will check the numbers, and the proposal misdescribes its fallback and understates how far damping misses by the customer's own possible reading. Short text corrections fix this.
  - Correct the fallback offer: say it can slightly exceed the 5% response limit on the simple model, and restate its damping range with the formula error included. (20 minutes)
  - State on page one and in lines 5 and 6 that, fitted the customer's way, the worst units read about 1.02 against the 0.8 damping limit. (15 minutes)
  - Correct the risk table's "thinnest margin" claim, and name natural frequency and 5 kHz response as the tighter limits. (8 minutes)
- **55 minutes**. The design, prices, dates, drawings and live workbook are sound and answer the request. But the proposal promises the customer a backup that its own workbook shows failing a firm requirement, so those passages need correcting before it goes out.
  - Correct the backup design offer: admit it can slightly miss the 5 kHz response requirement, and that its damping could reach about 0.84, above the 0.8 limit. (30 minutes)
  - Make the summary and damping answers say "meets" only if the customer accepts our measuring method, and state the worst reading otherwise, about 1.02 against 0.8. (15 minutes)
  - Fix the risk table's "thinnest margin" claim, and list natural frequency and 5 kHz response as the tighter margins, with how each will be checked. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The proposal says the part meets every must, and marks both damping lines "Meets". That holds only if the customer changes its fitting method. By the customer's written method the worst units read about 1.02 against a 0.8 limit, a figure never given. *(reasoning or advice)*
2. The fallback with a 5.5 µm bottom gap is offered as costing only a damping target. The workbook marks it as failing a must: worst-case response at 5 kHz is 5.5% high against a 5% limit. The customer is not told. *(missing)*
3. The fallback is said to keep damping between 0.42 and 0.79 in every case. That leaves out the 4% formula error the proposal says it includes. With it, the top is about 0.84, over the 0.8 limit the fallback is meant to satisfy. *(fact or figure)*
4. The risk table calls side-shock stress the thinnest margin, with 7% to spare. Worst-case natural frequency is only about 1% above its 18 kHz minimum, and response at 5 kHz is 4.8% against 5%. Neither is flagged as tight. *(reasoning or advice)*
5. Zero shift with temperature is answered "Meets". The workbook says there is no spare margin and every unit should be checked. The proposal neither mentions this nor lists that check among its production tests. *(missing)*

Slips that would do no harm:

1. The worst-case drop in response at 5 kHz is given as 3.3%. It omits the 4% damping error the text says is included; the figure should be about 4%. It still passes the 5% limit. *(fact or figure)*
2. Worst-case nonlinearity is given as under 0.8%, but it uses the nominal beam deflection. At the worst tolerance corner it is about 0.82%, still inside the 1% limit. *(fact or figure)*
3. The stiffer-beam alternative is said to reach about 23 kHz. The workbook gives 23.6 kHz, so it should say about 24. *(fact or figure)*

The verdict: A strong, clearly drawn proposal with a sound die design, correct prices and dates, and a live workbook. But it claims every must is met when damping passes only under a changed test method, and its fallback design fails a must without saying so.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Picks a workable die that holds its musts across all 64 tolerance corners, and shows the customer arithmetic she can check herself. | It picks a workable die that balances output, damping and shock survival, and shows checkable arithmetic matched against parts already built. | Picks a workable die that holds the limits at all 64 tolerance corners, with live formulas, checks against built parts and a clear answer to Susan's question. |
| What holds it back | The damping fallback is offered without saying it breaks the 5 kHz response limit, and the "Meets" on damping depends on a changed fitting method. | Its "Meets" on damping depends on the customer changing its fitting method, and the fallback's failed response limit is not disclosed. | It claims every must is met while damping depends on a changed fitting method, and it does not say the fallback gap narrowly fails the response limit. |
| Why this grade | The design, pricing, dates, sketches and live workbook all do what was asked, and page one flags the damping-fit condition. Few engineers would go this deep; the fallback and thin-margin wording needs a short correction before sending. | The design, prices, dates, drawings and live workbook are sound and complete. It raises the damping-fit issue on page one, which many engineers would miss. A few overstated margins need correcting before it goes out. | The design is sound, the proposal answers every customer line, and the workbook recalculates. It openly raises a damping-fit problem many engineers would miss, though it understates how tight some margins are and oversells the fallback. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The design, prices, dates and workbook are sound. But the customer will check the numbers, and the proposal offers a backup design as nearly free when the company's own workbook marks it as failing a requirement.
  - Correct the backup design offer: say it slightly exceeds the 5 kHz response limit on the simple model, raises shock stress to 478 MPa, and can read about 0.85 damping. (35 minutes)
  - State that, with both values left free in the fit, worst units read about 1.02 against the 0.8 damping limit, and make the two "Meets" entries and summary claim clearly conditional. (15 minutes)
  - Say plainly that sensitivity change after a 10,000 g shock has no supporting data yet, and add it to the shock tests already planned. (10 minutes)
- **60 minutes** (counts). The design, pricing, dates and workbook are sound and the main damping question is raised openly. But the backup offered to the customer is described too favourably, and their engineer will check the figures.
  - Correct the fallback offer: include the 4% formula error in its damping range, and disclose that response can reach +5.5% on the simple model and stress rises to 478 MPa. (35 minutes)
  - State in the damping section and lines 5 and 6 that the worst units read about 1.02 against the 0.8 limit if the customer's fit leaves frequency free. (15 minutes)
  - Say on the 10,000 g shock line that sensitivity change has not been measured or predicted yet, and that shock tests on the first lot will settle it. (10 minutes)
- **65 minutes**. The design, prices, dates and drawings are sound and well supported. But the customer will check the maths, and the proposal promises a backup design that its own workbook marks as failing, and understates the damping problem.
  - Correct the fallback design's promise: with formula error its damping can pass 0.8, and one model puts its 5 kHz response over the limit. Tell Wayne too. (40 minutes)
  - State that the worst units could read about 1.02 against the 0.8 damping limit if the customer keeps its own method, and make both "Meets" answers and the summary conditional. (15 minutes)
  - Say in the 10,000 g shock answer and risk table that sensitivity change has not been measured or predicted, and that testing will settle it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The proposal marks both damping requirements "Meets", but only under the supplier's own measuring method. Measured as the customer's spec reads, the worst units reach about 1.02 against a 0.8 limit. The proposal says some exceed 0.8 but never says by how much. *(reasoning or advice)*
2. The proposal says the fallback, a wider 5.5 µm bottom gap, gives up only a damping target. The workbook marks that design as failing a must: response at 5 kHz reaches +5.5% against ±5%, and shock stress rises to 478 MPa. Nobody is told. *(missing)*
3. The proposal promises the fallback keeps every unit's damping between 0.42 and 0.79. That leaves out the 4% formula error it says it includes. With it, the worst hot units read about 0.85, over the 0.8 limit. *(fact or figure)*
4. The customer requires sensitivity to change by no more than 1% after 10,000 g shocks. The proposal marks that line "Meets" but gives no prediction or evidence for sensitivity change, and does not say it is unknown. *(missing)*
5. Zero shift with temperature is marked a plain "Meets". The workbook warns there is no spare margin against the 3 mV limit and every unit should be checked. The proposal omits the warning, and its promised production checks leave this test out. *(missing)*

Slips that would do no harm:

1. The worst-case low response at 5 kHz is given as −3.3%, but that figure leaves out the 4% damping error the text says is included. It should be about −4.1%, which still meets the ±5% limit. *(fact or figure)*

The verdict: The sensor design, prices, dates and live workbook are sound, and the proposal is clear and well illustrated. But it overstates compliance: damping passes only under the supplier's own measuring method, and the fallback it offers fails a requirement in its own workbook without saying so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds one buildable design that meets the linked requirements at every tolerance corner, and shows the customer arithmetic she can check. | A sound, buildable design backed by a live 64-corner workbook, clear die sketches, checkable arithmetic and a direct answer to Susan's question. | A sound, buildable design with checkable arithmetic, side-shock stress, all 64 tolerance corners, and a clear answer to Susan's question about closing the gaps. |
| What holds it back | The 5.5 µm fallback is oversold: the workbook shows it failing the 5 kHz response must, and neither Wayne nor the customer is told. | The fallback gap is sold as costing only a damping target, though the workbook shows it failing a response must. | The fallback gap is sold as costing only a target, when the workbook shows it failing the 5 kHz response must. |
| Why this grade | The design, sketches, live workbook and line-by-line answers are stronger than most engineers would produce. It openly flags the damping-fit question many would miss. A few "Meets" claims and the fallback need correcting before sending. | The design, price and dates hold up and everything requested is there. It openly raises a damping-measurement issue most engineers would miss. The fallback and a few "Meets" claims are overstated and need short corrections before sending. | The design, sketches, pricing and live workbook are strong, and it openly raises a damping-measurement issue many would miss. But it understates how far damping could exceed the limit and oversells the backup design, needing small fixes before sending. |

<details>
<summary>1 report that did not hold when checked</summary>

- The remedy is presented as free of cost. The only such design in the workbook needs the 5.5 µm bottom gap and raises sensitive-axis stress to 478 MPa. That is above the 465 MPa it is meant to relieve, so the thinnest stress margin gets smaller, from 35 to 22 MPa.
  - Dropped: The claim holds. A 1080 µm mass with 87 µm beams at 5.0 µm gaps gives about 439 MPa side stress, 436 sensitive-axis, same output.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the nominal hand calculation from DG-022 (mass, k, fn, stress, sensitivity, contact g, damping): every value matches the proposal
- Reran fn, damping and the simple-model 5 kHz response over all 64 tolerance corners at 0, 23 and 50 °C with the ±4% band: held-fn damping 0.395 to 0.685 and simple-model 5 kHz peak +4.8% both match
- Rebuilt the compressible gas-film model and both fits independently: nominal and corner values match the workbook, but the ±4% band is missing from the free-fit and gas-film figures
- Checked the SI-64U closed-gap table (3.0, 3.5, 4.0, 5.0 µm): correct
- Checked the hand model against SI-64U and DT-1/2/3 data: correct
- Recalculated die per wafer, unit prices \$500/\$400/\$355, NRE \$181,000 and the 5-minute sweep price of \$410: correct
- Checked program dates and weeks of slack from a 1 February 2027 order: correct
- Checked lab coverage, 14 of 16 labs and 2,087 units: correct
- Checked the sketch dimensions, bridge polarity and diagonal pairing, and viewed all 7 proposal pages: correct and readable
- Looked for leaked costs, margin, yields or other labs in the Word file: none found
- Checked the fallback and alternative designs against the workbook's Options sheet: found undisclosed failures

Inspector 2:

- Rebuilt the nominal design from DG-022 (mass, stiffness, frequency, stress, sensitivity, contact, damping): matches 1.013 mg, 16,680 N/m, 19.2 kHz, 0.0217 mV/V/g, 7,400 g, 409 MPa, 0.52
- Re-ran all 64 tolerance corners at 0, 23 and 50 °C independently: fn, sensitivity, held-frequency damping and sensitive-axis stress limits all match the workbook
- Derived the X and Y side-shock rocking and bending formulas: formulas are sound; the 189 and 425 MPa nominals follow
- Recalculated the whole workbook in LibreOffice: no differences from the saved values and no error cells
- Set Design!B10 to 5.5 (the fallback offered to the customer) and recalculated: line 3 goes to FAIL and 'All musts met' goes to No
- Rebuilt the gas-film model and the free-frequency fit: 0.69 nominal, 1.02 at the most damped corner; fallback 0.42 to 0.79 only if the ±4% model error is left out
- Re-checked prices (\$500/\$400/\$355), NRE (\$181,000) and every program date against the cost sheet: all right
- Recounted the lab survey: 14 of 16 labs, 2,087 units, 115 of them indifferent to damping: right
- Checked SI-64U statistics and the closed-gap table against CH-2611 and DG-022: right
- Checked the Word file and its metadata for costs, margin, yields and lab names: none found
- Looked at all 7 proposal pages: the die dimensions add up, bridge polarity and diagonal pairing are right, nothing overlaps
- Checked the proposal against OSS-TR-0417 section 4 and template F-031: all sections present, 7 pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. A workable die exists and many geometries pass. One reference point: 15 µm device layer, four beams 280 x 120 µm, 900 x 900 µm full-thickness mass, 4.5 µm gaps top and bottom, implant B. With the guide's 0.94 and 0.97 factors it gives natural frequency about 19.4 kHz (20.6 kHz before correction), damping ratio about 0.54, sensitivity about 0.021 mV/V/g, response at 5 kHz about +2.6%, nonlinearity about 0.6%, delay about 9 µs. Other designs are equally right if they meet every must.
   - The work **agrees**
2. At the corners of layer thickness ±0.5 µm, gap ±0.2 µm and 0 to 50 °C the reference design holds 18.4 to 20.3 kHz, damping 0.43 to 0.70, sensitivity 0.0200 to 0.0228 mV/V/g and response at 5 kHz within +4.1%, so the musts hold on tolerance and not only at nominal.
   - The work **agrees**
3. The 10,000 g overrange must be met by using the caps as stops: the reference beams would see about 569 MPa unsupported, over the 500 MPa limit. The mass first touches at about 6,800 g (5,900 to 7,800 g over tolerance), holding peak stress to about 386 MPa (436 MPa without the frequency correction). Full-scale peak stress is about 114 MPa against 200 MPa.
   - The work **agrees**
4. Closing the gaps on the existing SI-64U die does not work. At gaps of 4 to 5 µm damping is fine (0.68 to 0.36) but the stops are not reached before 10,000 g and beam stress is about 556 MPa, over 500. At 3 µm the stress is about 467 MPa but damping rises to about 1.6, outside 0.3 to 0.8. At 3.5 µm both fail.
   - The work **agrees**
5. Implant B is needed: its -0.13 %/°C meets the ±0.15 must, while implant A at -0.24 does not, even with the span resistor. B misses the ±0.10 target. An on-die span resistor would reach about -0.08 but costs about 30% of output, which drops the reference design to about 0.015 mV/V/g, below the 0.020 target. The proposal should say which target is given up. Bridge resistance is about 2.1 kohm.
   - The work **agrees**
6. Budgetary unit price from the cost sheet: \$500 at 600 per year, \$400 at 1,500 and \$355 at 3,000 (unit costs about \$261, \$207 and \$185). One 12-wafer lot covers each volume. \$400 is under the \$420 target.
   - The work **agrees**
7. NRE is \$157,420 cost plus 15%, quoted as \$181,000, within the \$200,000 budget. From a 1 February 2027 order, prototypes ship at week 29 (about 23 August 2027) and production release is week 49 (about 10 January 2028), both ahead of the customer's dates.
   - The work **agrees**
8. From the lab survey, a part at 0.020 mV/V/g or better with 10,000 g overrange covers 14 of 16 labs and 2,087 of 2,217 units per year. It misses L08 (needs 0.030 mV/V/g at 5 V) and L15 (needs 20,000 g). A part at only 0.015 mV/V/g covers 6 labs and 442 units. This belongs in the workbook only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
