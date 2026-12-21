# Recompensate pressure sensor board for new die

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 5351

> **O\*NET task:** Plan or develop applications or modifications for electronic properties used in components, products, or systems to improve technical performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose new temperature-compensation and gain resistors for a pressure transmitter board from chamber data, then complete the calculation workbook and engineering change request. |
|:---|:---|
| Employer (invented) | Kamargo Instrument Company, Watertown, NY |
| To hand over | Excel calculation workbook with select-resistor table, and completed engineering change request (Word) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **45 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 45 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket ENG-30418**  
> **Opened by:** Michelle Okafor, Product Engineering  
> **Queue:** Electronics Engineering  
> **Opened:** Fri 11 Dec 2026  
> **Subject:** 2150 sensor board, re-do the temp compensation for the new die
>
> Hi! So the rev C pressure die is here, and the 2150 sensor board is still compensated for the old one. We also want to sell this thing outdoors now (Hector has two Quebec mills waiting), so it has to hold from -40 to +85. Limits are in the new ES-2150-07. Oh, and Justin says the bench runs out of span trim with the new modules on a Rev D board, so the gain needs a look too.
>
> What I'm after is the resistor change that gets us there: a new R7, a new R12, and R8A or R8B for each of the 12 pilot units. R7 and R12 have to be one value for everybody. The R8 pads are already there, we've just never used them. No new layout please!
>
> Justin's chamber data is attached, plus the schematic sheet, BOM, approved resistors and the supplier's change notice.
>
> Please send back:
>
> 1. An Excel workbook with your calculations and a table by serial number of what to solder in R8A/R8B, with the before and after errors. Justin will build the pilots straight from that table. Live formulas if you can, so he can check it.
> 2. The ECR, filled in, in Word. I started the form (ECR-26-0187). Leave the approvals blank.
>
> Wei also needs a rule in the ECR for picking R8 on production units from the three-temperature fixture data.
>
> Other bits: there are 340 bare-tested Rev D boards in stores, and I'd like to rework those, not scrap them. No rev B modules left, we used the last in October. Chamber 2 is booked for the pilots the week of January 11. New board would be Rev E. Jorge will do the drawing and BOM markups from your ECR.
>
> Change board is Thursday the 17th, and Christine likes the package two days ahead, so Tuesday would be great. Thanks!!
>
> Michelle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2150-0310\_RevD\_BOM.xlsx](inputs/2150-0310_RevD_BOM.xlsx) · Excel workbook, 7 KB
- [2150-0312\_RevD\_sht2\_schematic.pdf](inputs/2150-0312_RevD_sht2_schematic.pdf) · PDF, 52 KB
- [CH2-26-118\_2150\_RevC\_die\_data.xlsx](inputs/CH2-26-118_2150_RevC_die_data.xlsx) · Excel workbook, 13 KB
- [ECR-26-0187\_form\_QF-418.docx](inputs/ECR-26-0187_form_QF-418.docx) · Word document, 38 KB
- [ES-2150-07\_RevE\_thermal\_spec.pdf](inputs/ES-2150-07_RevE_thermal_spec.pdf) · PDF, 5 KB
- [Tamsen\_PCN-2026-014\_PX33\_revC.pdf](inputs/Tamsen_PCN-2026-014_PX33_revC.pdf) · PDF, 4 KB
- [approved\_resistors\_0603.csv](inputs/approved_resistors_0603.csv) · CSV table, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2150\_RevE\_compensation.xlsx](output/2150_RevE_compensation.xlsx) · Excel workbook, 230 KB
- [ECR-26-0187\_2150\_RevE\_compensation.docx](output/ECR-26-0187_2150_RevE_compensation.docx) · Word document, 42 KB

ECR-26-0187\_2150\_RevE\_compensation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ECR-26-0187_2150_RevE_compensation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ECR-26-0187_2150_RevE_compensation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> I've done the Excel workbook and filled in the ECR. The resistor change works with no new layout: all 12 pilots calculate inside ES-2150-07 from -40 to +85 °C. This is calculated from Justin's bare-module data. No Rev E board has been built yet, so the January chamber run is the proof.
>
> **The change**
> - **R7:** 8.25k to **14.3k**, P/N 61-1434. Watch out for 61-1433, which is 1.43k.
> - **R12:** 681 to **634 ohm**, P/N 61-6342.
> - **R8:** seven pilots get R8A, four get R8B, and 26-11410 gets neither. Justin can build from the first sheet, Build table.
>
> | Worst of 12 pilots | Limit | Rev D board | Rev E board |
> |---|---|---|---|
> | Span error | ±1.0 % | +2.34 % | +0.79 % |
> | Zero error | ±0.30 % FS | +1.28 % | -0.12 % |
> | Span trim needed | ×0.90 to ×1.10 | ×1.16 to ×1.28 | ×0.95 to ×1.05 |
>
> Justin was right about the span trim: every new module is out of range on a Rev D board.
>
> **340 boards:** these can be reworked by swapping R7 and R12 and retesting, and there are enough parts on hand. I assumed the 12 pilot boards come from this lot. I recommend holding the other 328 until the pilots pass.
>
> **Wei's rule:** it is in section 6 of the ECR, and the workbook has a calculator for it. On the pilots, the three fixture temperatures pick the same R8 as all seven chamber temperatures.
>
> **Before the board meets**
> 1. **Some production modules won't compensate.** Tamsen's limits are wider than what the pilots showed, and a module at those limits would reach about 1.8 % span error. Wei's rule holds these modules; my rough guess is a few per hundred. Purchasing should ask Tamsen for the actual spread.
> 2. **Span margin is thin.** With resistor drift stacked against us, the worst pilot goes from 0.79 % to 0.98 %.
> 3. **The outdoor rating needs one more check.** Amplifier and reference drift are covered by ES-2150-08, which I don't have. Please confirm it covers -40 to +85 °C before Hector promises anything to the mills.
>
> **Questions for you**
> - Can Rev E keep part number 2150-0310? Rev D and Rev E boards are not interchangeable. I kept the number, as you asked, and flagged it for the board.
> - Are Wei and Quality happy with hold limits of 0.25 % FS zero and 0.90 % span? Those are my proposals, set a little inside the spec.
> - Can Wei fill in the document numbers and revs for the final cal instruction and the bare-board test limits? I marked them in section 1.
>
> I dated the ECR today, so change that if you log it Tuesday. Approvals are blank.
>
> Files are in output/:
> - 2150_RevE_compensation.xlsx
> - ECR-26-0187_2150_RevE_compensation.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation gave the same resistor choices and results for all 12 units. One background risk note names the wrong direction, but the figure and the production rule that catches those parts are right, so nobody acts differently.
- **Nothing** (counts). The resistor choices, build table and production rule are sound and meet every limit. One risk note describes the wrong direction of drift, but its figure and the rule that catches those modules are right, so nobody would act differently.
- **Nothing**. An independent recalculation matched the solder table for all 12 units, and all meet the limits. One risk note names the wrong direction of drift, but its figure and the hold rule are right, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The change request says modules whose zero offset and temperature drift go the same way may run out of zero adjustment. It is those where they go opposite ways. Two workbook row labels are swapped too. The 8.9 mV figure and hold rule are right. *(reasoning or advice)*

The verdict: The resistor choices, pilot build table, production selection rule and change request are correct against the chamber data and ready to use. The one slip is a risk note that describes the wrong group of modules, though the hold rule still catches the right ones.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Correct R7, R12 and per-unit R8 values, in a live build table Justin can solder from, with a worked production rule. | Gives correct, in-stock resistor values and a clear solder-by-serial-number table, backed by live formulas and a production rule with a worked example. | Correct resistor values worked out on the real board circuit, shown in a build table the technician can solder from and check with live formulas. |
| What holds it back | The change request is dense, and one risk note states the wrong direction for zero offset and drift, though the hold rule still works. | One risk note states the zero-trim problem direction backwards, and section 6 of the change request is dense for shop-floor use. | One risk note says the zero offset and drift problem arises in the same direction when it is the opposite, and the form is dense. |
| Why this grade | The resistor choices are right, every pilot passes on paper, and the form is ready for the board. It also covers rework, test limits, supplier spread and thin margins, which many engineers would miss. The slips are harmless. | All the resistor choices are right and every pilot unit meets the limits. The form is complete, with rework, test and risk details many engineers would omit. The only slip is a wording error that changes no decision. | The parts chosen meet every limit on all 12 units, the production rule works with a worked example, and rework, testing and risks are covered. The only slips are wording that changes no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The resistor values and build table check out against the chamber data, and the form is complete. The span hold limit is loose, but it is offered as a proposal for Quality to confirm, and pilots are tested before release.
- **Nothing** (the middle answer). The resistor choices, build table and stock figures check out, and the form is complete. The slips are in side notes and a hold limit already marked as a proposal for Quality to confirm; January's chamber test precedes release.
- **Nothing**. The resistor choices, pilot build table and change form are sound and complete. The production hold limit is openly a proposal for Quality to confirm, and the remaining slips in explanation change nothing anyone will build or decide.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Lower the span acceptance limit to about 0.80 %, so drift still fits under 1.0 %, in the workbook, change request and message, then recheck that all twelve pilots pass. (20 minutes)
  - Add R1 and R2 drift to the workbook's tolerance calculation, then state the 1.22 % result, and which specification covers those two resistors, in the message and change request. (25 minutes)
- **45 minutes** (counts)
  - Lower the span hold limit to about 0.80 % or less so drift still fits inside 1.0 %, recheck the pilots and expected rejects, and update workbook, change request and message. (25 minutes)
  - Calculate the drift including R1 and R2 in the workbook, then state the 1.22 % figure, and which specification covers those two parts, in the message and change request. (20 minutes)
- **65 minutes**
  - Lower the 0.90 % span cut-off to about 0.80 % or less, allowing for drift and fixture error, in the workbook, change request and message, then recheck which pilots pass. (25 minutes)
  - Add R1 and R2 to the workbook's drift calculation, then correct the message and change request to say the worst pilot could reach about 1.22 %, over the limit. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The production rule accepts modules up to 0.90 % span error, saying this leaves room for resistor drift and fixture error. The work's own drift figure is 0.19 %, so an accepted module could reach about 1.09 %, over the 1.0 % limit. *(reasoning or advice)*
2. The message says resistor drift takes the worst pilot only to 0.98 %, inside the limit. That leaves out R1 and R2, which set the bridge current; including them gives about 1.22 %. Only workbook notes disclose the omission, not the message or change request. *(reasoning or advice)*

Slips that would do no harm:

1. The change request says zero trim runs out when a module's offset and temperature drift go in the same direction. It is the opposite: 8.9 mV arises when they have opposite signs. Two workbook labels are swapped too, though the hold rule still works. *(fact or figure)*

The verdict: The resistor values, pilot build table and production selection rule are correct, and the change request is complete and usable. The safety margin is overstated: the production span limit is too loose for resistor drift, and the quoted worst case omits two resistors.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It picks correct, in-stock R7, R12 and per-unit R8 values from the board circuit, in a live build table Justin can solder from. | The resistor choices are right: an independent recalculation gave the same R7, the same R8 for all 12 pilots and the same errors. | Every resistor choice, including all 12 per-unit picks, matches an independent circuit calculation, in a table the technician can build from directly. |
| What holds it back | The 0.90 % production span hold limit leaves too little room for the resistor drift it calculates, and the drift figure quietly omits R1 and R2. | It overstates span margin: the drift figure omits R1 and R2, and the 0.90 % production hold limit is too loose to cover drift. | The proposed 0.90 % production span cutoff leaves too little room for resistor drift, and the message leaves R1 and R2 drift out. |
| Why this grade | My own recalculation confirmed the resistor choices and all 12 pilot results. The form is complete and gives a usable production rule. The overly loose hold limit is labelled a proposal and can be tightened before production. | The parts to solder are correct for every pilot, the live workbook and change form are ready to use, and key risks are raised. The optimistic drift margin needs correcting, but it doesn't change the pilot build. | The resistor values are right and the best available, the workbook is live, and the change form is complete and usable. The production cutoff is slightly loose, but it is labelled a proposal and is easily tightened. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Solved the U1 / R7 / bridge / R8 network independently in code for all 12 modules at 7 temperatures. Rev D and Rev E span, zero, EXC+ and trim figures all match the workbook.
- Swept every approved R7, R12 and SK-7 value. 14.3k, 634 ohm and all 12 R8 picks come out best or equal best.
- Compared the copied chamber data and resistor list with inputs/. There are no differences; the VOID row is excluded and P/Ns and stock figures are correct.
- Worked the ECR section 6 rule by hand for 26-11402 and read the calculator formulas. The constants, signs, units and 12 picks are right.
- Recomputed the bare-board EXC+ readings (3.94 V and 3.62 V), U3 gains and common-mode figures. All correct.
- Interpolated the data to the exact set points. The worst errors move by less than 0.01 %, as claimed.
- Recomputed the resistor drift stack. R5 + R7 gives 0.98 % as stated. Adding R1/R2 at their 25 ppm/°C gives 1.23 %, and 9 of 12 pilots go over 1.0 %.
- Checked the 0.90 % span hold limit against the workbook's own drift stack. It does not leave enough room.
- Recomputed the PCN zero-trim corner cases with all four sign combinations. The same-sign and opposite-sign descriptions are swapped.
- Looked at the ECR pages, build table and charts. They are legible, approvals are blank and all form sections are filled.

Inspector 2:

- Rebuilt the bridge, R7, R8 and current source as an independent nodal model for all 12 units at seven temperatures. Span error, zero error, trim and EXC+ match the Build table before and after.
- Swept R7 over 11k to 20k from the approved list: 14.3k gives the smallest worst-case span error and is in stock. Swept the R12 values: 634 ohm centers the lot best (mean trim 0.995).
- Tried every SK-7 value in R8A, in R8B and open for each pilot: all 12 picks are the lowest-error choice, in the correct position, with the correct P/N.
- Compared the workbook chamber data with the source file: all 97 rows match, and the VOID row for 26-11407 is excluded. Spot-checked the part numbers and stock figures quoted: correct.
- Checked the production R8 rule constants, the worked example for 26-11402 and the workbook calculator, including new rows typed in and recalculated: the arithmetic is right and there are no error cells.
- Recomputed the bare-board EXC+ values (3.94 V and 3.62 V), gains, hysteresis and U3 common mode: correct.
- Recomputed the R5/R7 TCR stack: 26-11415 goes from 0.79 % to 0.98 % as stated. Applied the same stack to the 0.90 % hold limit: it exceeds the ±1.0 % spec.
- Recomputed the PCN-limit zero-trim cases for all four sign combinations: 8.9 mV occurs only when zero and drift have opposite signs, the reverse of what the ECR says.
- Checked the ECR against the original form: all sections are filled in and the approvals are left blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. R7 = 14.3k (61-1434, 3,120 on hand). With I = 5.000\*10.0/(30.1+10.0)/1.24k = 1.0056 mA and raw span scaled by I\*R7/(R7+Rb(T)), the worst thermal span error over 12 units and 7 temperatures is 0.79 %, the lowest of any E96 value. Any value from 13.3k to 15.4k meets the +/-1.0 % limit. The first-order typical formula gives about 13.2k, which fails slightly (13.0k = 1.02 %, 13.3k = 0.96 %).
   - The work **agrees**
2. As released (R7 = 8.25k) the rev C die fails ES-2150-07 Rev E: worst span error 2.34 % (26-11412 and 26-11415), worst thermal zero error 1.28 % FS (26-11412) with R8 open. Every one of the 12 units is over 1.0 % on span.
   - The work **agrees**
3. R12 = 634 ohm (61-6342, G = 78.9). Compensated spans at 25 C are 48.3 to 53.3 mV, so the trim needed is x0.951 to x1.049, centered on 1.00. 619 and 649 also stay inside x0.90-1.10 but are off center. The Rev D board needs about x1.16 to x1.28, which confirms the bench running out of span trim.
   - The work **agrees**
4. R8 for least thermal zero error with R7 = 14.3k: 11402 R8A 1.8M; 11403 R8B 2.4M; 11405 R8A 1.2M; 11406 R8A 2.4M; 11407 R8B 1.3M; 11409 R8A 2.0M; 11410 both open; 11411 R8B 3.0M (2.7M equivalent); 11412 R8A 1.3M (1.2M equivalent); 11414 R8B 2.2M; 11415 R8A 2.7M; 11416 R8A 4.3M. Neighboring E24 values also pass. Position must be right: zero rising with temperature takes R8A, falling takes R8B.
   - The work **agrees**
5. After R8, worst thermal zero error is about 0.12 % FS (26-11412) against the 0.30 % FS limit. Bridge zero at 25 C after R8 runs from -3.1 to +3.1 mV, inside the +/-8 mV zero trim.
   - The work **agrees**
6. U1 output worst case at 85 C is 1.247 V + 3.16 V = 4.41 V with R7 = 14.3k, under the 4.70 V limit (3.97 V as released).
   - The work **agrees**
7. Production R8 rule: scale raw zero to the board, Z(T) = Vout0(T)\*1.0056\*14300/(14300+Rb(T)), take D = Z(85) - Z(-40) in mV, then R8 = about 1.39 Mohm / |D| (per-unit constant 1.32 to 1.46), nearest E24 value; D positive fits R8A, D negative fits R8B, and above about 10M leave both open. Equivalent forms are fine. It reproduces the pilot table to within one E24 step.
   - The work **agrees**
8. ECR content: 2150-0310 and 2150-0312 go Rev D to Rev E, PCB 2150-0311 stays Rev C. R7 61-8253 to 61-1434, R12 61-6812 to 61-6342, R8A/R8B from DNP to select at test. Rework the 340 Rev D boards (R7 and R12 swap). Rev E is for die rev C only. Verify all 12 pilots in chamber 2 the week of 11 January 2027. Approvals blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
