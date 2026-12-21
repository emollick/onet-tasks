# Write the SVP-21 vacuum sensor datasheet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16488

> **O\*NET task:** Develop customer documentation, such as performance specifications, training manuals, or operating instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw test data, design notes and an earlier datasheet into a complete customer datasheet for a new MEMS vacuum sensor. |
|:---|:---|
| Employer (invented) | Starkweather Microsystems LLC, Madison, WI |
| To hand over | Customer datasheet, Word file and PDF |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Choi <martha@starkweathermicro.com>  
> **To:** Luis Patel <luis@starkweathermicro.com>  
> **Cc:** Ngozi Mendez, Keisha Carter  
> **Date:** Tuesday, July 14, 2026, 8:47 AM  
> **Subject:** SVP-21 datasheet
>
> Morning Luis,
>
> Keisha's done with the numbers and Ngozi's signed off on the part, so it's time the SVP-21 had a datasheet. Could you put it together this week? I'd like to send it to Michael Wells at Driftless Cryoline on Friday, then post it on the website Monday.
>
> Full customer datasheet, same shape as the SVP-11 one: ratings, characteristics table, curves, how to turn the reading into pressure with a worked example, circuit, package and pins, handling, ordering, the lot. Keisha's workbook has the test data, raw readings only, so the typ/min/max and accuracy figures are yours to work out. DOC-007 has our rules for that. Ngozi's notes cover the ratings, the qual results and what we don't talk about.
>
> Michael sent a list of questions, attached. They're good ones, and everybody else will ask the same things, so make sure the datasheet answers them. No need to write him back separately, and keep it general since it's going on the site.
>
> Redo the curves from the new data please. The outline drawing and circuit you can drop in as they are, minus the title block and our internal drawing stuff.
>
> Date it July 17, 2026. I need the Word file and a PDF of it, named the usual way. One lot so far, so it goes out as Preliminary.
>
> Thanks! No rush on anything else this week.
>
> Martha
>
> Attached:
> - SVP-11_datasheet_DS-0011_revD.docx
> - DOC-007_writing_a_datasheet_revC.docx
> - SVP-21_release_notes.docx
> - SVP-21_characterization_lot2614.xlsx
> - 4021-03_revB_SVP-21_outline.pdf
> - SVP-21_reference_circuit.png
> - 2026-07-13_Wells_SVP-21_questions.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-13\_Wells\_SVP-21\_questions.eml](inputs/2026-07-13_Wells_SVP-21_questions.eml) · email, 1 KB
- [4021-03\_revB\_SVP-21\_outline.pdf](inputs/4021-03_revB_SVP-21_outline.pdf) · PDF, 42 KB
- [DOC-007\_writing\_a\_datasheet\_revC.docx](inputs/DOC-007_writing_a_datasheet_revC.docx) · Word document, 39 KB
- [SVP-11\_datasheet\_DS-0011\_revD.docx](inputs/SVP-11_datasheet_DS-0011_revD.docx) · Word document, 300 KB
- [SVP-21\_characterization\_lot2614.xlsx](inputs/SVP-21_characterization_lot2614.xlsx) · Excel workbook, 20 KB
- [SVP-21\_reference\_circuit.png](inputs/SVP-21_reference_circuit.png) · picture, 118 KB
- [SVP-21\_release\_notes.docx](inputs/SVP-21_release_notes.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SVP-21\_datasheet\_DS-0021\_revA.docx](output/SVP-21_datasheet_DS-0021_revA.docx) · Word document, 483 KB
- [SVP-21\_datasheet\_DS-0021\_revA.pdf](output/SVP-21_datasheet_DS-0021_revA.pdf) · PDF, 581 KB

SVP-21\_datasheet\_DS-0021\_revA.pdf (the first 1 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SVP-21_datasheet_DS-0021_revA.pdf, page 1" width="300"></a>

SVP-21\_datasheet\_DS-0021\_revA.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SVP-21_datasheet_DS-0021_revA.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> The SVP-21 datasheet is done as a Word file and a PDF. It is DS-0021 Rev A, dated July 17, 2026, marked Preliminary on every page, and runs seven pages.
>
> It follows the SVP-11 layout. I added two short sections, Ambient temperature and Other gases, because Michael's questions needed them.
>
> **What it says on Michael's questions**
>
> | Question | Answer |
> |---|---|
> | Accuracy | ±32 % from 0.001 to below 0.01 Torr, ±12 % from 0.01 to 100 Torr. That is ±1.6 mTorr at 5 mTorr and ±12 mTorr at 100 mTorr. |
> | Smallest change | 0.08 mTorr |
> | Ambient drift | 0.25 mTorr/°C at low pressure |
> | Other gases | Factor 1.7 for argon, 0.82 for helium, plus a table of what it reads |
> | Bake at 110 °C, 24 h | Fine with the heater off |
> | Heater power | 0.60 mW at 1 mTorr, 2.0 mW at 1 Torr |
> | Seal | Yes, the header can be the seal, in an 8.6 mm hole with epoxy |
> | Circuit, voltages, math | All included, with a worked example |
>
> **Please have Ngozi or Keisha check these before Friday**
>
> 1. **Drift with our circuit.** Keisha's 0.25 mTorr/°C is for G. Anyone converting from bridge voltage alone will see about 0.37, because the hot resistance also follows ambient. I calculated that from the circuit values; nobody has measured it. The datasheet gives both numbers and a way to remove the difference.
> 2. **Argon backfill warning.** Argon at 760 Torr reads only about 13 Torr, so someone filling by this sensor could overpressure a vessel. In helium above about 6 Torr the formula gives no valid answer. I added a bold warning.
> 3. **Supply current.** The bridge draws about 2.4 mA in high vacuum, or 12 mW at 5 V, far more than the heater alone. This is also calculated, and I included it for battery users.
> 4. **Dry air.** Keisha's check was within 1 % of G. At 0.01 Torr that could be as much as 4 mTorr, so the datasheet says the accuracy figures were measured in N2.
> 5. **Argon factor.** It works out at 1.65 using the datasheet formula, which rounds to 1.7. Comparing each part with its own N2 readings gives 1.63, which would round to 1.6.
>
> **For your talk with Michael**
> - A 20 °C swing moves the reading 5 to 7 mTorr, about the size of his healthy range. His 100 mTorr alarm is much less affected.
> - The part is rated only down to -20 °C, and his ports are outdoors in Wisconsin.
>
> **Small choices**
> - Heater power at 760 Torr has no min/max of its own. The row points to the tested limits on G at atmosphere instead.
> - I removed the title line from the circuit picture, since it carried our internal rev number.
> - I checked the pages in LibreOffice, not Word, so give the Word file a quick look before you send it.
>
> Files are in output/:
> - SVP-21_datasheet_DS-0021_revA.docx
> - SVP-21_datasheet_DS-0021_revA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The published figures match the test data and house rules, the customer's questions are answered, and nothing confidential appears. The one confirmed slip, a thousandth of a volt in a rough check table, changes nothing anyone would do.
- **Nothing** (counts). The figures I recalculated match the test data and house rules, every customer question is answered, and nothing confidential appears. One voltage is off by a thousandth of a volt in a rough-check table, which affects nobody.
- **Nothing**. The figures I recalculated match the test data and house rules, the customer's questions are all answered, and nothing confidential appears. One voltage is off by a thousandth of a volt in a rough-check table, which changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The table of expected circuit voltages gives 2.020 V at 100 Torr. The method used for every other row gives 2.019 V. The gap is one thousandth of a volt, in a table meant only for checking that the circuit works. *(fact or figure)*

The verdict: A complete, careful datasheet: its limits, accuracy figures, gas corrections and worked example match the test data, and it answers all the customer's questions without revealing internal details. The only error found is a harmless one-millivolt rounding slip in the circuit voltage table.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every limit, accuracy figure and gas factor matches the raw test data and house rules, and all seven customer questions are answered inside the datasheet. | Works out every limit and accuracy figure correctly from raw data by the house rules, and answers all of the customer's questions in general terms. | Every limit and accuracy figure follows the house rules from raw data, and all seven customer questions are answered without naming the customer. |
| What holds it back | Layout is plain, with large blank areas on two pages and dense explanatory text in places. | Layout is plain, with a large blank area on page 4 and fairly small curves, and some explanatory passages are dense. | Layout is plain, with large blank areas on two pages and some dense explanatory paragraphs that a busy reader must dig through. |
| Why this grade | I recalculated the main figures from the raw data and they hold. It adds warnings most engineers would miss, such as argon backfill overpressure and extra temperature drift in the circuit. The only slip is one thousandth of a volt. | I recalculated the main figures from the raw data and they hold. It follows the company pattern, keeps confidential details out, and adds useful warnings on gas, temperature and battery draw. The one slip is harmless. | The numbers check out against the test data, confidential details stay out, and it warns of real traps such as argon backfill and temperature drift. The only error is a harmless thousandth of a volt. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures I recalculated match the test data and house rules, and all the customer's questions are answered. The dry-air wording is thin, but it says accuracy was measured in nitrogen, and the message flags it.
- **Nothing** (the middle answer). I recalculated the main figures from the test data and they match. House rules are followed and every customer question is answered. The dry-air wording is slightly generous, but it says accuracy was measured in nitrogen, and the message flags it.
- **Nothing**. The published figures match the test data and house rules, and every customer question is answered. The dry-air wording is slightly generous, but the sheet says accuracy was measured in nitrogen and the message flags the gap.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. In the dry-air paragraph, warn that 1 % of signal can mean about 4 mTorr at 10 mTorr, so the ±12 % accuracy is shown for nitrogen only; re-export the PDF.
- **15 minutes** (counts). Rewrite the dry-air sentence to say the 1 % check could hide about 4 mTorr at 10 mTorr, so the stated accuracy is proven only in nitrogen; re-export the PDF.
- **15 minutes**. In "Other gases", state what 1 % of signal means as pressure error (about 4 mTorr at 10 mTorr), say the accuracy figures are not confirmed for air, and re-export the PDF.

### Confirmed mistakes

Mistakes that matter:

1. The datasheet says to use the formula unchanged in dry air because the sensor signal was "within 1 %" of nitrogen. It omits that 1 % of signal can mean about 4 mTorr at 10 mTorr, roughly 39 %, far beyond the stated ±12 %. *(missing)*

The verdict: A complete, accurate datasheet: its limits, accuracy figures, voltages and worked example match the test data, and it answers the customer's questions. Its one real fault is making dry-air readings at low pressure sound more certain than the tests show.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The limits, accuracy and gas figures are worked out correctly from raw data under the house rules, and every customer question is answered. | The limits, accuracy bands and gas factors I recomputed from the raw readings match the house rules, and all seven customer questions are answered. | The limits and accuracy figures follow the company rules and match the raw data, and every customer question is answered with usable numbers. |
| What holds it back | It tells dry-air users to apply the formula unchanged without saying the low-pressure error could far exceed the stated accuracy. | It tells dry-air users to apply the formula unchanged without saying the 1 % check could hide about 4 mTorr error at 10 mTorr. | It tells dry-air users to apply the formula unchanged without saying that a 1 % signal difference could mean roughly 4 mTorr at low pressure. |
| Why this grade | I recalculated the main figures and they match the test data and company rules. It adds useful warnings on argon filling, temperature drift and battery drain. The dry-air gap is real, but the cover message flags it. | The figures check out against the test data, confidential details are kept out, and it adds useful warnings on gas backfill, temperature drift and battery drain. The dry-air caveat is missing from the datasheet but flagged in the message. | The key numbers I recalculated from the test data were right. It answers all the customer's questions and adds useful warnings on gas filling and temperature drift. The dry-air caveat is missing from the datasheet but flagged in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every typ/min/max row from the workbook under the DOC-007 rules (3 sigma, rounded away from the mean, fewer than 10 parts gets Typ only). All published numbers match.
- Recomputed accuracy for 30 parts at each pressure with PT = 6.3. Worst case is 31.3 % at 0.001 Torr and 11.2 % at 30 Torr, so ±32 % and ±12 % are right.
- Recomputed gas factors (Ar 1.65, He 0.82), their 5 % limits and the argon/helium reading table. All match.
- Recomputed temperature shifts (0.065 %/°C, 0.25 mTorr/°C, 0.17 %/°C), resolution (8e-5 Torr) and speed. All match.
- Recomputed the bridge VB table, worked example, supply currents, helium 4.0 V limit near 60 Torr and the 0.37 mTorr/°C bridge drift. All hold.
- Converted the dry-air 'within 1 % of G' result to pressure error. It is far larger than the published accuracy at 0.01 and 100 Torr, and the datasheet does not say so.
- Checked ratings, qualification table, handling, materials, order codes and pinout against the release notes and drawing. All match.
- Checked for keep-out items (foundry, film stack, lot number, customer name, title block) in the text, images and docx metadata. None found.
- Viewed all 7 pages. Footer, Preliminary status, date, filename, curves and figures are correct and readable.
- Checked all seven customer questions. Each is answered in the datasheet.

Inspector 2:

- Typ/min/max for RH, RA, ratio, TCR, G0, GATM, S, PT, heater power and speed, recalculated from the workbook under the DOC-007 rules: all published values match. The 760 Torr heater power row has no limits, which the message discloses.
- Accuracy for 30 parts at every pressure with PT = 6.3: worst case 31.3 % at 0.001 Torr and 11.2 % at 30 Torr, so ±32 % and ±12 % are right.
- Resolution (8.06e-5 Torr), zero shift (0.065 %/°C, 0.25 mTorr/°C) and atmosphere shift (0.17 %/°C): match.
- Gas factors at 0.1 Torr: argon 1.653, helium 0.820. The 5 % limits at 1 Torr and 0.3 Torr and the gas reading table also match.
- Worked example, VB table, supply current (2.41, 4.36 and 10.1 mA), 1.5 mTorr per mV and helium clipping near 60 Torr: all reproduce.
- Drift from VB alone: I get about 0.36 to 0.37 mTorr/°C, which agrees. VH × (VB - VH) is proportional to heater power, so the correction is valid.
- Ratings, qualification results, order codes, materials, pins and mounting checked against the release notes and drawing: match.
- DOC-007 keep-out list (foundry, film stack, lot number, customer name) searched in text, images and metadata: none found.
- All seven page images viewed: curves match the data, the title block and internal drawing details are gone, and Preliminary is in every footer.
- Michael's seven questions: each is answered in the datasheet.
- Dry-air statement converted to pressure: 1 % of G at 0.01 Torr is 3.9 mTorr, and the datasheet does not say so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Production-tested rows use lot mean as Typ and the FT-21 limits as Min/Max: RH 100 / 110 / 120 ohm; RA 1000 / 1100 / 1200 ohm; RA/RH 9.8 / 10.0 / 10.2; G at 760 Torr 195 / 211 / 230 uW/K; insulation 100 Mohm min; helium leak 1E-9 atm cm3/s max.
   - The work **agrees**
2. Characterized rows use mean +/- 3 sample SD rounded outward to two significant figures (DOC-007): TCR of RH 2700 / 2850 / 3000 ppm/C; G0 10 / 12.1 / 14 uW/K; PT 5.9 / 6.3 / 6.7 Torr; low-pressure sensitivity 29 / 32 / 34 uW/K per Torr.
   - The work **agrees**
3. Accuracy after two-point calibration with PT = 6.3 Torr, as |mean| + 3 SD at the worst pressure: +/-32 % of reading from 0.001 to below 0.01 Torr (31.3 % at 0.001 Torr) and +/-12 % from 0.01 to 100 Torr (11.2 % at 30 Torr). Above 100 Torr is indication only, with no accuracy figure. So 5 mTorr falls under 32 % and 100 mTorr under 12 %.
   - The work **agrees**
4. Resolution is 3 x 0.854 nW/K divided by 31.8 uW/K per Torr = 8E-5 Torr (about 0.08 mTorr). Zero shift is 0.065 %/C of G0, equal to about 0.25 mTorr/C. Shift at atmosphere is 0.17 %/C. All Typ only, since eight parts were measured.
   - The work **agrees**
5. Gas factors at 0.1 Torr: argon 1.6 (holds within 5 % up to 1 Torr), helium 0.81 (holds up to 0.3 Torr). Above those pressures use the curves. Helium passes the N2 atmosphere reading near 5.5 Torr, and VB stops at about 4.0 V near 60 Torr of helium on a 5 V supply.
   - The work **differs, and the work is right**: The datasheet's own formula with PT 6.3 gives 1.653 and 0.820, so 1.7 and 0.82; the limits hold.
6. Heater power at 50 C overtemperature (50 x G): 0.60 mW at zero, 0.60 mW at 1 mTorr, 2.0 mW at 1 Torr, 10.6 mW at 760 Torr.
   - The work **agrees**
7. Typical bridge voltage VB = sqrt(G x 50 x 126) x (1 + 100/126): 0.494 V at zero, 0.495 V at 0.001, 0.501 V at 0.01, 0.555 V at 0.1, 0.895 V at 1, 1.67 V at 10, 2.02 V at 100 and 2.07 V at 760 Torr N2. Values from the fitted formula differ by under 1 %. The worked example must use PT = 6.3.
   - The work **agrees**
8. Speed, Typ / Max: open-loop time constant 48 / 54 ms at zero and 2.7 / 3.0 ms at 760 Torr; step response t90 4.2 / 5.1 ms. Ratings from the notes, not the SVP-11: heater 200 C, 2.5 mA without temperature control, overtemperature 80 C, ambient -20 to 85 C. Marked Preliminary on every page as DS-0021 Rev A, 17 July 2026, with no foundry, film stack, lot or customer names.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
