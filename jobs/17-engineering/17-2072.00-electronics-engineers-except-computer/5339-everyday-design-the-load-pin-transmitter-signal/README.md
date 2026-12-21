# Design the load pin transmitter signal channel

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 5339

> **O\*NET task:** Design electronic components, software, products, or systems for commercial, industrial, medical, military, or scientific applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the signal circuit of a crane load-measuring board and hand over its schematic, parts list and design calculations for an independent check. |
|:---|:---|
| Employer (invented) | Campostella Weighing & Controls, Inc., Norfolk, VA |
| To hand over | Schematic sheet (PDF), full-board bill of materials (Excel) and calculation note (PDF) |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Logan Spencer, Electronics Engineering  
> **From:** Joshua Drummond  
> **Date:** Thursday, May 14, 2026  
> **Re:** LPT-40 load pin transmitter, handover of the signal channel design
>
> Logan,
>
> Rebecca Miller has reassigned me to the LPT-60 from tomorrow, and the LPT-40 passes to you. The power block (sheet 2) is drawn and the bill of materials is started. The signal channel (sheet 1) has not been designed, and I should be grateful if you would complete it.
>
> Please design the circuit from the load pin terminals to the 4-20 mA output, to ES-1184 Rev B, using the block diagram we agreed at the May 8 review. The choice of parts and values is yours, within the Preferred Parts List.
>
> Three items are due with Samantha Lane by Wednesday, May 20, for her independent check:
>
> 1. Schematic SCH-40-1184, sheet 1 of 2, as a PDF. Juan Perez will lay out the board from it, so it should be complete to pin numbers and values.
> 2. Bill of materials BOM-40-1184 for the whole board, as an Excel workbook, continued from my draft.
> 3. Calculation note CN-40-1184, as a PDF.
>
> The minutes record how the review asked for each of these to be set out.
>
> The following files are in the project folder:
>
> - ES-1184_LPT-40_requirements_RevB.pdf
> - DRM-0417_design_review_minutes.docx
> - HS-LP50_load_pin_data_sheet.pdf
> - PPL-2026-04_preferred_parts.xlsx
> - CDS-031_component_data_summary.pdf
> - SCH-40-1184_sheet2_power_RevA.pdf
> - BOM-40-1184_RevA_draft.xlsx
>
> Please take the part limits in CDS-031 as the figures to design to. Samantha will check against the same document.
>
> Thank you for taking this on.
>
> Joshua Drummond  
> Senior Electronics Engineer  
> Campostella Weighing & Controls, Inc.  
> j.drummond@campostellaweighing.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BOM-40-1184\_RevA\_draft.xlsx](inputs/BOM-40-1184_RevA_draft.xlsx) · Excel workbook, 7 KB
- [CDS-031\_component\_data\_summary.pdf](inputs/CDS-031_component_data_summary.pdf) · PDF, 49 KB
- [DRM-0417\_design\_review\_minutes.docx](inputs/DRM-0417_design_review_minutes.docx) · Word document, 37 KB
- [ES-1184\_LPT-40\_requirements\_RevB.pdf](inputs/ES-1184_LPT-40_requirements_RevB.pdf) · PDF, 46 KB
- [HS-LP50\_load\_pin\_data\_sheet.pdf](inputs/HS-LP50_load_pin_data_sheet.pdf) · PDF, 45 KB
- [PPL-2026-04\_preferred\_parts.xlsx](inputs/PPL-2026-04_preferred_parts.xlsx) · Excel workbook, 15 KB
- [SCH-40-1184\_sheet2\_power\_RevA.pdf](inputs/SCH-40-1184_sheet2_power_RevA.pdf) · PDF, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BOM-40-1184\_RevA.xlsx](output/BOM-40-1184_RevA.xlsx) · Excel workbook, 13 KB
- [CN-40-1184\_RevA.pdf](output/CN-40-1184_RevA.pdf) · PDF, 171 KB
- [SCH-40-1184\_sheet1\_signal\_RevA.pdf](output/SCH-40-1184_sheet1_signal_RevA.pdf) · PDF, 54 KB

CN-40-1184\_RevA.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CN-40-1184_RevA.pdf, page 1" width="300"></a>

SCH-40-1184\_sheet1\_signal\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SCH-40-1184_sheet1_signal_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Joshua,
>
> The LPT-40 signal channel is designed. The schematic, the whole-board bill of materials and the calculation note are ready for Samantha. By calculation, the design meets every ES-1184 Rev B clause at the CDS-031 limits; nothing has been built or bench-tested.
>
> I checked the drawing's netlist for connection errors and compared its reference designators with the BOM.
>
> **The circuit**
> - **Excitation and amplifier:** a REF5050A with an OPA197 buffer supplies the pin. An INA333A amplifies the signal. The INA826A drifts too much to meet 3.5.2.
> - **Filter:** 10 Hz, near-Bessel. A Butterworth filter would overshoot about 4.3 % against the 1.5 % limit.
> - **Output:** an XTR111A drives an NTF2955. The BSS84 would overheat with the output shorted.
>
> **Results to note**
>
> | Item | Worst case | Limit |
> |---|---|---|
> | Drift at rated load | 0.36 % of span | 0.5 % |
> | Either signal lead open, or the whole cable off | 0.26 mA or less | 3.0 mA |
> | Output transistor, shorted at +70 °C | 144 °C | 150 °C |
> | Shunt calibration, nominal pin, no load (for Sven Perry) | 16.72 mA expected | – |
>
> **Points needing attention**
> 1. **Juan Perez:** the output transistor needs 1 in² of copper on its tab, not joined to 0VA. Without it the short-circuit requirement fails. This should go on the board outline due May 22.
> 2. **Martha Baker:** the output passes 23.0 mA at about 119 % of rated load, so the PLC will read a heavy overload as a broken wire. An open signal lead always reads low on this board, so the PLC could tell the two apart. The customer should be told.
> 3. **Samantha Lane:** a few values are not in CDS-031 or the parts list, so I assumed them. They are listed in section 5 of the note. The one with least room is the red LED's forward voltage, taken as 1.6 to 2.4 V. The trimmer and pushbutton pin numbers need checking against the makers' drawings before layout.
>
> **BOM:** I read "one line per part number" as covering the whole board. Five of your sheet 2 lines (items 3, 7, 8, 9 and 18) therefore now carry sheet 1 parts and higher quantities. New parts start at item 19. I also added a tab listing the sheet 1 parts by designator.
>
> The schematic and note are dated May 14 with L. Spencer as drawn and prepared. "Checked" is blank for Samantha.
>
> Files are in output/:
> - SCH-40-1184_sheet1_signal_RevA.pdf
> - BOM-40-1184_RevA.xlsx
> - CN-40-1184_RevA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The circuit, parts list and calculations agree with each other and meet the specification, so checking and board layout can start. The two known faults, a loose sentence about resistors and a repeated section number, mislead nobody.
- **Nothing** (counts). The circuit drawing, parts list and calculations are complete, agree with each other and meet the specification. The two slips, a loose remark about resistor families and a repeated section number, change nothing anyone would build, buy or check.
- **Nothing**. The drawing, parts list and calculations agree and cover every requirement, with the key sums holding up. The two known slips, a loose sentence about resistor families and a repeated section number, change nothing anyone would build, buy or check.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The calculation note says all fixed resistors come from the RB and RF families. Five of them (R101, R102, R105, R106, R116) are separately listed 21-xxxx parts. They are still approved parts, and the parts list gives the right numbers. *(fact or figure)*
2. The calculation note has two sections numbered 4: "Construction" on page 5 and "Setting order" on page 6. The second should have its own number so that references to section 4 are clear. *(layout or craft)*

The verdict: The circuit meets every requirement on worst-case figures, and the drawing, parts list and calculations agree with one another. The only faults found are two harmless slips in the note: a loose statement about resistor families and a repeated section number.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every requirement is proved at worst-case limits with equation, parts, result and margin, and the drawing and parts list match those calculations. | Every specification clause is worked through with equation, parts, worst-case result and margin, and the schematic and parts list agree with it. | The calculation note takes the specification clause by clause, with equations, chosen parts, worst-case results and margins that the checker can follow directly. |
| What holds it back | Small document slips, such as two sections numbered 4 and a loose statement about resistor families, plus a few very thin margins. | Some margins are very thin, notably the loop-open LED current, which rests on an assumed forward voltage; the note also has minor labelling slips. | The calculation note is dense and has small slips: two sections numbered 4 and a loose statement about which resistor families were used. |
| Why this grade | The circuit meets every requirement on paper, avoids the traps in the part choices, and gives the checker and board designer what they need. The only confirmed faults are harmless wording and numbering slips. | The circuit meets every requirement on paper, avoids the traps in the parts data, and can go straight to checking and layout. It openly flags its assumptions and risks. The only confirmed faults are two harmless wording and numbering slips. | The circuit meets every requirement on worst-case figures and avoids the traps in the part data. The drawing is ready for board layout, the parts list is complete, and open risks are stated plainly. Only harmless wording slips remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing, parts list and calculations agree with each other and meet the specification on the company's own part limits. The two known slips in the note change no part, result or decision, so it can go to the checker.
- **Nothing** (counts). The circuit drawing, parts list and calculations agree with each other and meet the specification. The two confirmed slips are a loose sentence and a slightly overstated current; neither changes a part, a result or the planned independent check.
- **Nothing**. The drawing, parts list and calculations agree, cover every requirement and flag the real risks openly. The two known slips are a loose sentence and a harmless overestimate; neither changes a part, a result or the independent check.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The calculation note says all the fixed resistors come from two standard resistor families. Five of them (R101, R102, R105, R106, R116) are separately listed parts. All five are approved and the parts list is correct, so only the sentence is wrong. *(fact or figure)*
2. The note says pressing the calibration button draws an extra 0.07 mA from the sensor supply. The resistor sees only about half the supply voltage, so the true extra is about 0.02 mA. The error is on the safe side and changes no result. *(fact or figure)*

The verdict: The circuit, parts list and calculations agree with each other and meet every requirement on paper, with the heat and overload risks clearly flagged. The only errors are two harmless slips in the calculation note: a resistor description and a tiny current figure.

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
| What it does best | Every requirement is worked through with equation, parts, worst case and margin, and the circuit avoids the traps hidden in the parts data. | Every requirement is worked through to a worst-case figure and margin, and the hidden traps in part choice are all avoided. | The circuit meets every clause at worst-case limits, and the note shows equations, parts, results and margins so the checker can follow each one. |
| What holds it back | Some margins are very thin, notably the loop-open LED current, and rest on assumed values and unconfirmed trimmer and pushbutton pin numbers. | A few margins are very thin, notably the warning light current, which rests on an assumed voltage range the note openly flags. | A few margins are very thin, notably the red LED current, and rest on assumed values that still need confirming. |
| Why this grade | All three documents are complete, agree with each other and can be used for checking and layout. The circuit meets every requirement on paper, and the remaining slips are harmless. Most engineers would miss at least one worst-case limit. | The circuit meets every requirement on paper, the drawing is complete enough to lay out, and the parts list matches. It also warns colleagues about real risks. The two known slips change nothing. | All three documents are complete, agree with each other and are ready for checking. The design avoids the hidden traps in heat, drift, leakage and overshoot, and warns colleagues about real risks. The two known slips change nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the 10 Hz filter over all capacitor and resistor corners: -3 dB 9.31 to 10.67 Hz, 37.9 dB at 120 Hz, overshoot 0.87 %; matches the note and passes 3.4
- Recomputed span and zero trim ranges from the data sheet and CDS-031 limits: RG 208.5 to 262.2 ohm, VZERO 0.722 to 0.931 V; both inside the available trimmer ranges
- Recomputed the drift root sum square line by line: 0.349 to 0.356 % of span; matches, under the 0.5 % limit
- Checked loop compliance at 17.2 V: 647 ohm maximum at 21.6 mA, 3.17 V spare at 500 ohm; correct
- Checked output short-circuit heating: 144 C at 36 mA on 1 in2 copper; correct, and the copper is called up on the drawing
- Checked open signal lead polarity and levels with the 10 Mohm bias resistors and 10 nA leakage: output goes low, 0.26 mA; correct
- Checked shunt calibration: 1.1925 mV/V, 79.5 %, 16.72 mA; batch extremes 15.91 and 17.55 mA correct
- Modelled excitation buffer loop stability over 50 ohm to 1 kohm output resistance: about 64 degrees worst with the pin connected; agrees with the note
- Traced the schematic at high zoom: all IC, MOSFET, diode and trimmer pins agree with CDS-031, trimmer directions are right, no wrong or missing connections found
- Compared BOM with PPL and schematic: 76 parts, quantities match designators, all status A, part numbers match, no designator missing or extra
- Checked the message's claims against the files: results, limits and BOM item numbers agree

Inspector 2:

- Filter response recomputed over all capacitor and resistor corners: -3 dB at 9.31 to 10.67 Hz, 37.9 dB down at 120 Hz, 0.87 % overshoot. All agree with the note and meet 3.4.
- Drift to +70 °C modelled by perturbing every part in turn: 0.347 to 0.354 % of span RSS, against 0.349 to 0.356 % in the note. Limit is 0.5 %.
- Span trim, zero trim, open-lead bias, shunt calibration (79.5 %, 16.72 mA), loop headroom (647 Ω at 21.6 mA), Q101 junction temperature (144 °C) and LED current all recalculated. They agree with the note.
- Excitation buffer loop modelled for 9.5 to 16 nF and 50 Ω to 1 kΩ output resistance: worst phase margin about 64°. This supports the claim of at least 63°.
- Schematic traced pin by pin against CDS-031 for U101 to U105 and Q101. Pinouts, feedback polarity, diode directions, trimmer sense and net names are right.
- Every BOM line compared by code with the PPL and the draft BOM. CPNs, descriptions, maker's part numbers, status A and quantities match, and the total is 76.
- All sheet 1 designators on the schematic appear in the BOM and in its index tab.
- Suppressors, test points, decoupling, package sizes, and C0G and 0.1 % parts checked against ES-1184 and the DRM-0417 decisions. All present.
- Page images of the schematic and most note pages checked for unreadable or overlapping parts. None found that hinder use.
- Figures in the covering message compared with the note. They agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Gain: with XTR111 and RSET = 2.00 kΩ the amplifier output runs 0.8 V (4 mA) to 4.0 V (20 mA), so a nominal pin (1.5 mV/V x 5 V = 7.5 mV) needs G = 427. Pins at ±10 % need G = 388 to 474. With INA333, RG must trim over about 211 to 258 Ω, or about 210 to 260 Ω with board tolerances (e.g. 205 Ω plus 100 Ω trimmer). A different RSET scales the gain in proportion.
   - The work **agrees**
2. Instrumentation amplifier: INA333 (51-0142). INA826 offset drift alone, (2 + 10/G) µV/°C x 50 °C = 101 µV on 7.5 mV, is about 1.35 % of span and breaks the 0.5 % limit in 3.5.2. With INA333, 0.1 % resistors and REF5050A the RSS drift is about 0.31 to 0.33 % of span at rated load.
   - The work **agrees**
3. Excitation: 5 V / 345 Ω = 14.5 mA, or 18.1 mA with 25 % margin, above the REF5050's 10 mA limit, so the reference must be buffered (OPA197 family on +12VA, 30 mA).
   - The work **agrees**
4. Zero trim: 2 % zero balance plus INA333 offset plus XTR111 offset is about ±86 mV at the highest gain (±0.43 mA). Tolerance of the 0.8 V reference adds to this, as does the offset from opposed open-lead bias resistors (about 40 µV input with 22 MΩ, 88 µV with 10 MΩ). Range needed is therefore about ±0.5 to ±0.6 mA, ±100 to ±120 mV.
   - The work **agrees**
5. Filter: second order, close to Bessel (Q about 0.58, f0 about 12.7 Hz for −3 dB at 10 Hz), giving about 39 dB at 120 Hz and 0.4 % overshoot. Example unity-gain Sallen-Key: 374 kΩ, 88.7 kΩ, 100 nF, 47 nF C0G 5 %: −3 dB 9.95 Hz nominal, 9.3 to 10.6 Hz over tolerance, at least 38 dB at 120 Hz. Butterworth fails 3.4.3 with 4.3 % overshoot.
   - The work **agrees**
6. Shunt calibration: resistor across one 350 Ω arm (EXC+ to SIG+), R = 350/(4 x mV/V x 0.001) − 175. 75 % to 85 % needs 77.6 kΩ down to 68.5 kΩ. For example 73.2 kΩ gives 1.193 mV/V, 79.5 % of rated load, 16.72 mA.
   - The work **agrees**
7. Output headroom at lowest supply: drain limit 17.2 − 2 = 15.2 V; need 21.6 mA x 515 Ω + 0.9 V diode = 12.0 V, leaving about 3.2 V at 500 Ω loop.
   - The work **agrees**
8. MOSFET: NTF2955 (43-0134). Output shorted at 31.5 V and 25 mA is about 0.8 W; 65 °C/W on 1 in² copper gives about 121 °C at +70 °C ambient. On the minimum pad it reaches about 190 °C, so the copper area must be noted for layout. BSS84 at 500 °C/W is unusable.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
