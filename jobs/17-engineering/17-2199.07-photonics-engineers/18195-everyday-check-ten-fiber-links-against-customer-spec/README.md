# Check ten fiber links against customer spec

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 18195

> **O\*NET task:** Analyze system performance or operational requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out whether a small company's standard radio-over-fiber links meet a satellite teleport's requirements on ten fiber routes, and complete the customer's compliance form. |
|:---|:---|
| Employer (invented) | Jones Falls Lightwave, LLC, Baltimore, MD |
| To hand over | Excel link analysis workbook and completed Excel compliance form |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **20 minutes**, so 97% of a person's time is saved (three judges: 20 minutes, 20 minutes, 22 minutes) |
| Judges from other companies say | Muse Ember: 33 minutes; GPT-6.1 Terra: 60 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Shaw <sshaw@jonesfallslightwave.com>  
> **To:** Minh Cruz <mcruz@jonesfallslightwave.com>  
> **Date:** Tuesday, October 13, 2026, 11:52 AM  
> **Subject:** Monocacy RFQ, link numbers and compliance form
>
> Minh,
>
> Between calls, so quick. Monocacy Teleport (Teresa Kelley) wants ten of our JFL-1210 links, five antennas with a primary and a diverse fiber route each. Before I price it I need to know whether the standard pair meets their spec on every path, as is. No specials, no redesign.
>
> Two things please, both Excel:
>
> 1. The link analysis workbook, all ten paths, done per ENG-014. For each path I want the attenuator settings, a pad if it needs one, gain, G/T hit, C/IM3, SFDR and received power, worst case against their limits. Live formulas, because Jack Pena's crew may retest some fibers and I'll want to drop new losses in.
>
> 2. Their compliance form, both sheets filled in, ready to go to Teresa. Every line gets a C or an E. Where we take an exception, say what we're offering instead, in words she can act on.
>
> If a path can't make both noise and intermod, hold the intermod and take the exception on G/T. Show me how far over we are.
>
> Use Keith's lot 2607 data, that's what would ship. Their fiber results and antenna levels are in the attachments.
>
> It's due to them Friday at 5. I'd like both by end of day Wednesday so I can read them Thursday on the train.
>
> Thanks  
> Sandra
>
> Attached:
> - MT-26-041_LBand_IFL_Specification.pdf
> - MT-26-041_Compliance_Form.xlsx
> - TFS-2291_Fiber_Test_Results.xlsx
> - JFL-1210_Data_Sheet_RevE.pdf
> - JFL-1210_Lot2607_ATP_Data.xlsx
> - ENG-014_Link_Analysis_Ground_Rules_RevC.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENG-014\_Link\_Analysis\_Ground\_Rules\_RevC.docx](inputs/ENG-014_Link_Analysis_Ground_Rules_RevC.docx) · Word document, 38 KB
- [JFL-1210\_Data\_Sheet\_RevE.pdf](inputs/JFL-1210_Data_Sheet_RevE.pdf) · PDF, 90 KB
- [JFL-1210\_Lot2607\_ATP\_Data.xlsx](inputs/JFL-1210_Lot2607_ATP_Data.xlsx) · Excel workbook, 16 KB
- [MT-26-041\_Compliance\_Form.xlsx](inputs/MT-26-041_Compliance_Form.xlsx) · Excel workbook, 7 KB
- [MT-26-041\_LBand\_IFL\_Specification.pdf](inputs/MT-26-041_LBand_IFL_Specification.pdf) · PDF, 47 KB
- [TFS-2291\_Fiber\_Test\_Results.xlsx](inputs/TFS-2291_Fiber_Test_Results.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MT-26-041\_Compliance\_Form.xlsx](output/MT-26-041_Compliance_Form.xlsx) · Excel workbook, 10 KB
- [MT-26-041\_JFL-1210\_Link\_Analysis.xlsx](output/MT-26-041_JFL-1210_Link_Analysis.xlsx) · Excel workbook, 146 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Sandra,
>
> The link workbook and the Monocacy compliance form are done. The standard pair meets spec on eight of the ten paths as is. The form takes exceptions on two clauses: 3.5 (G/T, on A2-D and A3-D) and 3.14 (monitoring).
>
> | Exception | Where we are | What the form offers |
> |---|---|---|
> | **A2-D, G/T** | 0.057 dB against 0.050, so 0.007 over. Intermod is held at 61.9 dBc. | 0.06 dB maximum on this path. If Teresa won't take that, she can cut the fiber loss from 7.18 to 6.6 dB, or cap A2 at -13.6 dBm. |
> | **A3-D, G/T** | 0.061 dB as found, so 0.011 over. Optical return loss is 35.8 dB and our laser noise rating needs 45, so even 0.061 isn't assured. | 0.05 dB once they change the HE-4 row C panel from SC/UPC to SC/APC. I forecast 0.048 dB after that, assuming the new panel loses 0.36 dB. |
> | **SNMPv3 monitoring** | The JFL-1210 only does v1/v2c, which their network blocks. | The summary alarm relay on each module. It doesn't give separate bias, launch and receive alarms. |
>
> **For pricing:** three paths need a 3 dB pad: A1-P, A2-P and A5-P. A2-P is the tightest path that passes, at 0.047 dB.
>
> **Before it goes to Teresa**
> 1. **Where do the other four pairs come from?** Lot 2607 is only six pairs, and the form's numbers are based on that lot.
>    - A1-D, A2-P, A2-D and A3-D need lot 2607 pairs at these settings.
>    - The other six paths still meet spec with any pair that passes our data sheet, but their Table B numbers could change.
> 2. **Are you comfortable committing to 0.06 dB on A2-D?** It holds only with a lot 2607 pair. One at data sheet limits would give 0.068 dB.
> 3. **Who signs the form?** I left "Prepared by / date" blank.
>
> **Flatness:** we only have sweeps at +25 °C. The form says so and marks it C at 2.07 dB against 3.0. We have no swept data at the temperature extremes.
>
> **Retests:** type new losses and return loss into the blue cells on the Inputs sheet, and the pads, settings and results update. The form holds typed values, so any change has to be copied across. Keep the workbook in house, because it shows our lot data and margins.
>
> Files are in output/:
> - MT-26-041_JFL-1210_Link_Analysis.xlsx
> - MT-26-041_Compliance_Form.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The calculations follow the house rules and the pass and exception calls hold up. The customer form needs three short fixes: which paths need tested units, one missing setting change, and a name and date.
  - State in the summary and customer form that paths A1-D, A2-P, A2-D and repaired A3-D must get pairs from the tested lot, which has only six pairs. (12 minutes)
  - Correct both fallback options for path A2-D on the customer form to say the receiver attenuator moves from 8 to 9 dB, keeping gain within limits. (5 minutes)
  - Fill in the blank "Prepared by / date" line on the customer's form before it is sent. (1 minute)
- **20 minutes** (counts). The calculations, settings and exceptions are sound and follow the house rules. But only six of ten pairs are tested, and the warning about which paths need them is buried. The customer form also needs two small fixes.
  - State in the summary and notes that four paths (A1-D, A2-P, A2-D, A3-D) must get pairs from the tested lot, and word the customer form to match. (15 minutes)
  - In the form's fallback option (b) for path A2-D, add that the receiver attenuator must go from 8 to 9 dB, so gain stays within the customer's limit. (4 minutes)
  - Fill in the blank "Prepared by / date" line on the customer's form. (1 minute)
- **25 minutes**. The calculations and exceptions are sound and follow the house rules. But the manager isn't told plainly that four paths need units from the tested lot, and one fallback offered to the customer would miss their gain limit.
  - State on the summary, and wherever the offer depends on it, that A1-D, A2-P, A2-D and A3-D must get pairs from tested lot 2607, which has only six of ten. (15 minutes)
  - In the form's fallback options for path A2-D, add that the receiver attenuator must go from 8 to 9 dB, after checking the resulting gain. (8 minutes)
  - Fill in the blank "Prepared by / date" line on the customer's form. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The job needs ten pairs but the tested lot has six. A back tab shows four paths could miss the promised limits with units from another lot. The summary, notes and customer form never say those paths must get tested-lot pairs. *(missing)*

Slips that would do no harm:

1. The "Prepared by / date" line on the customer's form is blank and nobody is told. The form was meant to be fully filled in and ready to send, so it needs a name and date. *(missing)*
2. The form's fallback options for path A2-D omit a needed receiver attenuator change from 8 to 9 dB. At the listed 8 dB, option (b) gives a gain of +1.18 dB, outside the customer's ±1.0 dB limit. *(missing)*

The verdict: The calculations are sound: settings, limits and both problem paths are right, and the exceptions are clearly worded. Its main fault is not warning up front that only six tested pairs exist for ten links, so four paths' promises depend on which units ship.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | better |
| What it does best | All ten paths are worked correctly to the house rules with live formulas, and each exception comes with specific, costed-in-decibels remedies the customer can act on. | All ten paths are worked correctly to the house rules with live formulas, and both fiber exceptions carry specific offers the customer can act on. | Every path's settings, pads and worst-case figures follow the house rules correctly in live formulas, with exceptions worded so the customer can act. |
| What holds it back | The warning that only six tested pairs exist for ten paths sits on a back tab and never reaches the summary or the form. | It never says up front that only six tested pairs exist for ten links, and that some paths must get those pairs. | Nothing up front says the job needs ten pairs while the tested lot has six, so some paths must be reserved for tested units. |
| Why this grade | The answer is right: eight paths pass, two miss on noise, with margins shown and practical fixes offered. Most engineers would miss some subtleties caught here. The buried stock shortage, blank signature line and one omitted setting are quickly fixed. | The numbers, settings and pads follow the rules, the workbook recalculates, and the bad connector panel is caught with a clear fix. The buried stock warning and blank signature line are quick to correct before sending. | The noise figures I recalculated matched, both problem paths are correctly called, and the form offers real remedies. The six-versus-ten unit shortage is buried in a back tab and the signature line is blank, but both are quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The main calculations, settings and exceptions are sound for the tested batch. But the advice on sourcing the four missing pairs is wrong for three paths, and the customer form leaves a setting out of its two alternative fixes.
  - Redo the check on units from other batches using maximum laser power, then correct the advice on which paths need the tested batch: A3-P, A5-P and A5-D do too. (15 minutes)
  - On the customer form, add to both A2-D fixes that the receiver attenuator must move from 8 to 9 dB, or gain falls outside the limit. (5 minutes)
- **20 minutes** (counts). The calculations, settings and exceptions hold up and the form is complete. One customer option lacks a needed setting, and the advice on which stock can ship is wrong for three paths. Both are quick corrections.
  - Correct the advice that six paths can use any data-sheet pair: A3-P, A5-P and A5-D also need lot 2607 or individually checked pairs, and A2-D could reach 0.076 dB. (15 minutes)
  - On the customer form, add that either A2-D fix also needs the receiver attenuator moved from 8 to 9 dB, otherwise the signal gain falls outside the allowed range. (5 minutes)
- **22 minutes**. The calculations follow the company's rules, and the main results and exceptions hold up. But the advice on using other units is too optimistic, and one customer offer leaves out a needed setting. Both are quick fixes.
  - Redo the check on pairs from other lots at the highest permitted laser power, and correct which paths need selected pairs before deciding where the four missing pairs come from. (15 minutes)
  - On the customer form, add that both fixes offered for path A2-D also need the receiver attenuator moved from 8 to 9 dB. (5 minutes)
  - Fill in the blank "Prepared by / date" line on the customer form before it is sent. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says six paths meet spec with any pair that passes the data sheet. The check used average laser power, not the permitted maximum. At maximum, A3-P, A5-P and A5-D miss the noise limit, and A2-D reaches 0.076 dB, not 0.068. *(reasoning or advice)*

Slips that would do no harm:

1. The form offers two ways to bring path A2-D within the noise limit but omits that the receiver attenuator must then go from 8 to 9 dB. Left at 8, gain is about 1.2 to 1.3 dB, outside the ±1.0 dB allowed. *(missing)*

The verdict: The link figures, settings, pads and exceptions are correct for the tested lot, and the customer form is clear and usable. The advice on where the four extra pairs can go is wrong: three paths called safe with any pair are not.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Applies the company's link rules correctly on all ten paths and turns each exception into a specific, usable offer for the customer. | All ten paths are worked by the house rules in a live workbook, and the form's exceptions give the customer specific, usable alternatives. | All ten paths are calculated correctly under the house rules, in a live workbook that resets pads and attenuators when new fiber losses are entered. |
| What holds it back | It wrongly assures the boss that six paths work with any data-sheet pair, because that check used average laser power rather than the maximum. | The message wrongly says six paths pass with any data-sheet pair; three could miss the noise limit, which matters when sourcing four more pairs. | The message wrongly says any data-sheet pair will pass on six paths; three of those could miss the noise limit at maximum laser power. |
| Why this grade | The numbers for the units that would ship are right, the workbook recalculates, and the customer form is nearly ready to send. The wrong claim concerns units from other lots, an extra most engineers would never raise. | Both files are right on the numbers requested, recalculate when fiber losses change, and are nearly ready to send. The main error is a side claim in the message about units outside the tested lot. | My recalculation matched every path figure, and the customer form gives exceptions she can act on. The wrong assurance about units from other lots is a real error, but it sits in the cover message, not the deliverables. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the link model from ENG-014 in Python: settings, pads, gain, G/T, C/IM3, SFDR and Rx power match the Summary and Table B on all ten paths and on the A3-D repaired forecast
- Compared inputs with the RFQ, TFS-2291, data sheet and lot 2607 ATP: losses, ORL, antenna levels, unit data, qual temperature changes and sweep values all match
- Recomputed flatness over all 36 TX/RX pairings: 2.07 dB full band and 0.33 dB in 40 MHz, both correct
- Changed losses and ORL on Inputs and recalculated in LibreOffice (11 cases): pads, attenuators, results and C/E flags updated correctly
- Summed OTDR events and sections against OLTS loss: agree within 0.01 dB on all paths, as the Notes sheet claims
- Checked the A2-D options: 6.6 dB fiber loss gives 0.049 dB; -13.6 dBm with TX ATT 1 gives 0.045 dB and 61.1 dBc. A3-D acceptance at 3.8 dB gives 0.0496 dB
- Ran option (b) with the Table B RX ATT of 8 dB: gain is +1.18 dB, outside 3.2
- Re-ran the 'Data sheet check' sheet with launch power at the data sheet maximum of 6.6 dBm: A3-P, A5-P and A5-D fail G/T
- Compliance form: all 15 clauses and ten paths filled in, customer text unchanged, typed values match the workbook, page images readable

Inspector 2:

- Rebuilt all ten paths plus A3-D repaired from the inputs in separate code per ENG-014 (gain, NF, G/T, C/IM3, SFDR, Rx power): every result matches the workbook and Table B to the rounding shown
- Worked no pad, 3 dB and 5 dB on every path: 3 dB on A1-P, A2-P and A5-P and none elsewhere is right, and the TX ATT settings are right
- Checked fiber losses, ORL, Table A-1, ATP, temperature and data sheet values against inputs/: no transcription errors found
- Recomputed flatness over all 36 TX/RX pairings: 2.07 dB full band and 0.33 dB worst 40 MHz, as stated
- Summed OTDR events against OLTS loss: agree within 0.01 dB, as the Notes sheet claims
- Recalculated the workbook with changed losses and ORL on A1-D, A2-D, A3-P, A3-D and A5-P: pads, settings and C/E followed, with no formula errors
- Checked the A2-D alternatives: 6.6 dB loss gives 0.049 dB, and -13.6 dBm with TX ATT 1 gives 0.045 dB with C/IM3 61.1 dBc. Both work on G/T and intermod
- Tested the claim that any data sheet pair works on six paths, with launch power at the 6.6 dBm data sheet maximum: fails on A3-P, A5-P and A5-D
- Viewed both compliance form sheets as page images: all lines filled except 'Prepared by / date', which the message flags. Text is readable

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 33 minutes**. Analysis is otherwise sound, live and traceable; faults are wording omissions, not recalculation. But as sent four paths could ship with untested units and the customer could follow a wrong fallback, so it cannot go out as-is.
  - State in Summary, Notes and customer form that A1-D, A2-P, A2-D and A3-D must get tested lot 2607 pairs. (25 minutes)
  - Fill in Prepared by / date on the customer compliance form with preparer's name and date. (3 minutes)
  - Correct A2-D fallback (b) in clause 3.5 to set receiver attenuator to 9 dB with TX attenuator at 1 dB. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 60 minutes**. The analysis is substantially complete, but the unit allocation and fallback settings affect promised performance, and the customer form is not ready to send.
  - Reserve tested-lot pairs for A1-D, A2-P, A2-D and A3-D; reconcile the other six pairs’ predictions and state the allocation in both workbooks. (45 minutes)
  - Correct the A2-D fallback instructions, including the receiver attenuator change to 9 dB for option (b), and check settings for option (a). (12 minutes)
  - Add the preparer’s name and date to the customer form. (3 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Settings (TX ATT / RX ATT / optical pad, dB) under ENG-014: A1-P 0/17/3; A1-D 0/20/0; A2-P 4/13/3; A2-D 2/8/0; A3-P 0/22/0; A3-D 0/14/0; A4-P 0/22/0; A4-D 0/17/0; A5-P 0/16/3; A5-D 0/16/0. Each comes from the lowest TX ATT giving C/IM3 of at least 61 dBc, then the RX ATT that brings lot-mean gain nearest 0 dB. Gain as set is within 0.5 dB of 0 on all ten (A1-P +0.44 is the largest error).
   - The work **agrees**
2. Worst-case G/T degradation (dB, limit 0.05): A1-P 0.020, A1-D 0.017, A2-P 0.047, A2-D 0.057, A3-P 0.038, A3-D 0.061, A4-P 0.018, A4-D 0.023, A5-P 0.040, A5-D 0.041. Eight paths comply. A2-D (0.007 over) and A3-D (0.011 over) are exceptions to 3.5. Based on noise case NF at TX ATT 0 of 27.9, 27.3, 28.1, 30.9, 26.8, 28.9, 26.9, 27.9, 28.3 and 28.4 dB in the same order.
   - The work **agrees**
3. Worst-case C/IM3 (dBc, limit 60): A1-P 64.4, A1-D 61.6, A2-P 62.1, A2-D 61.9, A3-P 62.5, A3-D 70.9, A4-P 68.1, A4-D 73.6, A5-P 62.7, A5-D 62.9, so 3.6 complies on all. SFDR runs from 103.3 (A3-P) to 104.7 dB·Hz^2/3, so 3.7 complies on all.
   - The work **agrees**
4. Three 3 dB pads are needed. A1-P: without one, maximum received power is +5.35 dBm against the +5 dBm receiver rating. A2-P and A5-P: without one the receiver sets the intermod, the TX ATT has to be 8 and 3 dB, and G/T degradation is 0.086 and 0.057 dB. With the pad both pass. A pad does not help A2-D or A3-D.
   - The work **agrees**
5. A3-D has a plant fault: HE-4 panel row C is SC/UPC in an SC/APC route, with 1.93 dB event loss, -34 dB reflectance and 35.8 dB path ORL against the 45 dB the transmitter needs for rated RIN. The spare fiber has the same fault. Changing it to SC/APC (about 0.3 to 0.35 dB) brings G/T degradation to about 0.047 to 0.048 dB, so A3-D can be offered as compliant once the work is done. This is the 3.15 entry.
   - The work **agrees**
6. A2-D (14.83 km, 7.18 dB average at 1310 nm) has no single fault to fix. Intermod is held with TX ATT 2, and 0.057 dB G/T degradation is offered against 0.05. At TX ATT 1 it would give 0.045 dB but C/IM3 of 59.9 dBc, just under the limit.
   - The work **agrees**
7. Received optical power, with pads, runs from +4.7 dBm maximum (A3-P) to -3.1 dBm minimum (A2-D). The window is -7 to +5 dBm and the 3 dB margin puts the floor at -4 dBm, so 3.8 complies. Worst lot pairing flatness is 2.07 dB p-p over the band and 0.33 dB in any 40 MHz. Gain stability is +0.9/-1.1 dB. 3.3 and 3.4 comply.
   - The work **agrees**
8. 3.14 is an exception: the JFL-1210 supports SNMP v1/v2c only and the customer requires v3 and blocks the others. The Form C summary alarm relay is the standard alternative. The clauses answered from the data sheet (3.1, 3.9 to 3.13) all comply.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
