# Resolve probe input failures for board Rev C

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22000

> **O\*NET task:** Interpret test information to resolve design-related problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from lab test data why a freezer control board misreads temperature, and write the change request that fixes it. |
|:---|:---|
| Employer (invented) | Kessler-Rowe Foodservice Equipment, Frozen Products Engineering, Rockford, IL |
| To hand over | Engineering change request (Word form) and supporting Excel analysis workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ENGINEERING LAB REQUEST ELR-26-0412**  
> **Opened:** Tue 17 March 2026, 8:14 AM  
> **From:** Delia Whitfield, Controls Engineering, Rockford  
> **Assigned to:** Lars Gutierrez, Engineering Lab  
> **Subject:** MCB-4410 Rev B probe inputs failed DVT, need an ECR for Rev C  
> **Needed by:** Wed 18 March, noon
>
> Hi Lars,
>
> Happy almost-spring! Willie finished tests 4.2 and 4.3 on the freezer main board last week and the temperature inputs don't pass. His data and bench notes are attached, along with the schematic page, Kwame's layout detail, the requirements section and the BOM.
>
> Could you work out what's going wrong and what we change on Rev C to fix it? Please write it up on the ECR form (Word) so it's ready for Judith's change board Thursday. Kwame starts the Rev C layout straight from section 3, so he needs ref des, part numbers and what connects where. Also send the Excel workbook with your analysis behind it, plots included, since Robert always asks to see the numbers.
>
> Oh, and Brandon wondered if we could just drop the probe pull-ups to 4.99k, since it's already on the BOM. Would that do it? Please answer that in the alternatives section, because he'll be in the room.
>
> A few other things, in no particular order:
>
> - Piotr's firmware 2.3 is locked for the agency submittal, so the fix has to be on the board.
> - Harnesses are already on order. Connectors and pinouts stay as they are.
> - Robert pulled the clamp parts we're approved to use. They're on the second tab of the BOM file.
> - If any of this turns out to be one bad board and not the design, say so and tell Willie what to do with it.
> - Willie has the chamber from Monday and is happy to cut and jumper a board, so put whatever you want him to prove in the verification section.
>
> Leave the ECR number and the approvals blank. Judith fills those in.
>
> Thanks so much!  
> Delia  
> delia.whitfield@kesslerrowe.com, ext. 4417

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4410-100\_RevB\_BOM\_and\_clamp\_parts.xlsx](inputs/4410-100_RevB_BOM_and_clamp_parts.xlsx) · Excel workbook, 8 KB
- [4410-SCH\_RevB\_sht4\_and\_PCB\_detail.pdf](inputs/4410-SCH_RevB_sht4_and_PCB_detail.pdf) · PDF, 49 KB
- [DVT\_4.2\_static\_accuracy.csv](inputs/DVT_4.2_static_accuracy.csv) · CSV table, 44 KB
- [DVT\_4.3\_load\_interaction.csv](inputs/DVT_4.3_load_interaction.csv) · CSV table, 12 KB
- [DVT\_bench\_notes\_probe\_inputs.docx](inputs/DVT_bench_notes_probe_inputs.docx) · Word document, 38 KB
- [ERS-4410\_Rev4\_sec6.3\_probe\_inputs.pdf](inputs/ERS-4410_Rev4_sec6.3_probe_inputs.pdf) · PDF, 44 KB
- [F-ENG-118\_ECR\_form.docx](inputs/F-ENG-118_ECR_form.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ECR\_MCB-4410\_RevB\_to\_RevC\_probe\_inputs.docx](output/ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx) · Word document, 543 KB
- [MCB-4410\_RevC\_probe\_input\_analysis.xlsx](output/MCB-4410_RevC_probe_input_analysis.xlsx) · Excel workbook, 157 KB

ECR\_MCB-4410\_RevB\_to\_RevC\_probe\_inputs.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Delia,
>
> I've filled in the ECR on the form and built the analysis workbook with plots. There are two design faults, plus one bad resistor on one board. Both design faults can be fixed on the board, with no change to firmware 2.3, connectors or harnesses.
>
> **What's wrong**
> 1. **Clamp leakage, all channels.** The clamps on the probe inputs (410-20518) leak when the control box is hot, so cold readings come out warm. At 60 °C box air, the error at -20 °C is +1.7 to +2.3 °C against a ±0.5 °C limit. When Willie lifted one clamp, that channel dropped to -0.05 °C.
> 2. **Barrel probe ground, CH3 and CH4.** These returns share copper with the 24 V load return. With all four loads on, the barrels read 1.2 to 1.4 °C low at 66 °C, against ±0.8 °C.
> 3. **One bad board, 0104 CH2.** R21 was hand-replaced from the lab drawer and works out to about 10.33 kΩ. Willie should measure it, fit the correct part and retest. The steps are in section 7.
>
> **What changes on Rev C**
> - D11, D21, D31 and D41 become 410-20771. The package is smaller, so Kwame needs a new land pattern.
> - J6-2 and J6-4 move from PGND to AGND on their own copper run.
> - Worst-case error is then 0.44 °C against 0.5, and 0.53 °C against 0.8. Parts cost drops about \$0.26 per board.
>
> **Brandon's 4.99k idea:** no. It barely changes the leakage error (2.0 to 1.9 °C). With firmware 2.3 locked, every reading would be at least 11 °C low. It also breaks the self-heating limit.
>
> **Before Thursday**
> - **Hold the board order.** The change board meets before Willie's chamber time on Monday 23 March. I wrote the ECR so layout starts on approval, but the Rev C boards aren't ordered until his cut-and-jumper tests and the layout review pass. A sketch for him is included.
> - **Hot with loads on was never tested.** I calculated that case for Rev B and added it to Willie's tests.
> - **Door switch inputs D51 and D52 use the same leaky clamp.** I didn't have sheet 5, so I left them unchanged and listed them as an open item. Someone should check them.
>
> I put Lars as originator and 18 March as the submission date; change these if they're wrong. The ECR number and approvals are blank for Judith.
>
> Files are in output/:
> - ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx
> - MCB-4410_RevC_probe_input_analysis.xlsx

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

- **Nothing**. Both design faults, the one bad board and the fixes are right and specific enough to build from. The sketch slip sits on copper marked "no change", and the loose wording about Brandon's idea doesn't alter the answer.
- **Nothing** (counts). Both design faults and the one bad board are correctly identified, and the parts and connections are clear. The sketch slip sits on copper marked "no change", and the loose wording about the resistor swap doesn't alter the right answer.
- **Nothing**. Both design faults and the one bad board are correctly identified, and the parts and connections are exact. The sketch slip sits on copper marked "no change", and the loose pull-up wording leaves the answer right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Figures 2 and 3 draw the wide ground copper touching hopper connector pin 3, a signal pin, which would short that probe input. The original layout uses narrow stubs that clear it. The copper is marked "no change", so the existing layout should stand. *(layout or craft)*
2. The form says the clamp leakage error depends on the probe, "not the pull-up", and the workbook says it "barely moves". That holds only at the cold end; its own table shows a 42% drop at 66 °C. Rejecting 4.99 kΩ is still right. *(reasoning or advice)*

The verdict: The change request correctly finds both design faults and the one bad board, and gives layout exact, workable fixes backed by sound calculations. Its only flaws are a carelessly drawn ground trace in two figures and one overstated sentence about the pull-ups.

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
| What it does best | It separates two design faults from one bad resistor, proves each from the test data, and gives layout exact parts and connections. | It separates two design faults from one bad resistor, proves each from the test data, and gives layout exact parts, pins and copper to change. | It separates two design faults from one bad resistor, proves each from the test data, and gives layout exact parts and connections. |
| What holds it back | The copper sketches show ground touching a hopper signal pin, and the pull-up explanation is worded more broadly than its own numbers support. | Figures 2 and 3 redraw unchanged hopper ground copper touching signal pin 3, which could mislead a layout person who copied the picture. | Figures 2 and 3 carelessly draw existing ground copper touching a hopper signal pin, and one pull-up explanation is overstated. |
| Why this grade | It finds both real causes, picks the only approved part that meets every rule, answers Brandon's question with numbers, and gives layout and test staff usable instructions. The remaining slips are small and would not mislead anyone. | It finds every fault, picks the only approved part that meets the rules, proves the fix on paper with live calculations, and answers Brandon clearly. The slips are a careless sketch detail and one overstated sentence. | It finds both real design faults, picks the only approved part that qualifies, answers Brandon's question with numbers, and gives layout and test staff clear instructions. The drawing slip concerns copper marked unchanged, so it does little harm. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The causes, replacement part, wiring changes and error figures all hold up against the test data and requirements. The sketch slip is on copper marked "no change", which the layout designer drew himself, so nobody would act differently.
- **Nothing** (counts). It finds both design faults and the one bad board, and gives layout exact parts and connections. It also answers Brandon correctly. The sketch slip is on copper marked "no change", and the overstated figure doesn't alter the answer.
- **Nothing**. It finds both design faults and the one bad board, gives layout exact parts and connections, and backs them with sound calculations. The sketch slip is on copper marked "no change", so nobody would act on it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Figures 2 and 3 draw the existing hopper ground copper touching connector J5 pin 3, a signal pin, which would short that channel. The real board has a gap there. The copper is marked "no change", so the layout should not be affected. *(layout or craft)*
2. The message says that with 4.99 kΩ resistors every reading would be at least 11 °C low. In a hot control box, clamp leakage offsets part of this, so at -20 °C it would be about 9.8 °C low. The idea still fails. *(fact or figure)*

The verdict: The change request correctly finds both design faults and the one bad resistor, and gives layout a specific fix that meets the limits. The only flaws are a misdrawn stretch of unchanged copper and one slightly overstated figure, neither of which affects the decision.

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
| What it does best | It separates two design faults from one bad board, proves each with the test data, and gives layout exact parts, pins and copper changes. | It separates two design faults from one bad resistor, proves each from the test data, and gives layout exact parts, pins and copper changes. | It separates two design faults from one bad board and gives layout exact parts, nets and copper changes, backed by a worst-case calculation. |
| What holds it back | The layout sketches carelessly show existing ground copper touching a signal pin on the hopper connector. | The layout and rework sketches carelessly show existing ground copper touching a signal pin on J5, which the real board does not do. | The copper sketches show the hopper ground touching a signal pin, a drawing slip that a layout reader could briefly question. |
| Why this grade | Both faults are correctly found and fixed within every constraint, Brandon's idea is answered with numbers, and the tests and board-order hold are sensible. The only slips are a harmless sketch error and one slightly overstated figure. | Both design faults are correctly found and fixed within every constraint, with a worst-case calculation, a clear answer to Brandon and practical tests. The only errors are a small drawing slip and one slightly overstated figure. | It finds all three causes, picks the only approved part that meets the specification, answers Brandon's question with numbers, and gives layout and test staff clear instructions. The remaining slips would not change the board. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every t\_rpt from adc\_avg with the ERS 6.3.7 equation: matches the CSV within 0.005 °C. The workbook data tabs match both CSVs, 608 and 180 rows, with no differences.
- Test 4.2 ranges and fail counts for the 23 good channels: +1.67 to +2.26 °C at -20 °C, 10 fails at 0 °C, 1 at 4 °C, none at 5 or 25 °C box. All match the ECR.
- Test 4.3: barrel errors of -1.24 to -1.44 °C at L4, one L3 failure at -0.85 °C, hopper shift of 0.7 count at most. All match.
- Leakage worked back from the data gives 0.12, 0.44 and 3.7 µA at 5, 25 and 60 °C. The D31-lifted result of -0.05 °C matches the bench notes.
- PGND copper calculates to 13.7 mΩ at 25 °C and about 30 mV at 60 °C and 1.93 A. The data slope is about 13.7 mΩ. Both agree with the ECR.
- 0104 R21 works out to 10.33 kΩ. The other pull-ups are within about 0.6%.
- ERS 6.3.8 worst case for Rev C recomputed independently: 0.444 °C at -20 °C and 0.531 °C at 70 °C. Both match and meet the limits.
- Clamp choice checked against 6.3.5 and the approved list: 410-20771 is the only part that passes everything. Package, quantities and the -\$0.256 cost change are correct.
- 4.99 kΩ case: leakage error 2.0 to 1.9 °C, self-heating 0.18 °C and firmware error of -11.5 and -18.9 °C without leakage all confirmed. With hot-box leakage included, the -20 °C figure differs.
- Wider PGND alternative recomputed at about 16 mm: matches.
- Section 3 ref des, pins, nets and BOM lines checked against the schematic, Detail C and the BOM: correct. Figures 2 and 3 agree with the text and are readable.
- Form completeness: all sections are filled, ECR number and approvals are blank, Brandon's question is answered in section 4, and the plots are present.

Inspector 2:

- Compared all 608 rows of test 4.2 and 180 rows of test 4.3 in the workbook with the source CSVs: no differences
- Recalculated test 4.2 errors for 23 good channels: at 60 °C box, +1.67 to +2.26 at -20 °C and +0.64 to +1.03 at -7 °C; 10 fail at 0 °C and 1 at 4 °C; all pass at 5 and 25 °C. Matches the ECR
- Worked back clamp leakage: 0.12 / 0.44 / 3.72 µA mean at 5 / 25 / 60 °C. Matches
- Recalculated test 4.3: barrels -1.24 to -1.44 °C at 66 °C with all loads on, one failure (-0.85) at L3, hopper shift under 1 count. Matches
- Calculated copper resistance: 13.4 mΩ at 20 °C and 13.7 mΩ at 25 °C, against 13.6 mΩ from the data slope. Matches
- Worked back R21 on board 0104: about 10.33 kΩ, with the other 23 pull-ups within about 0.6%. Matches
- Rebuilt the ERS 6.3.8 worst case independently: 0.444 °C at -20 °C and 0.531 °C at +70 °C. Matches, and both meet the limits
- Checked the 4.99 kΩ answer: 2.0 to 1.9 °C leakage error, -11.5 and -18.9 °C with firmware 2.3, 0.18 °C self-heating, 1.5 to 0.9 °C offset. Matches
- Checked all four approved clamps against 6.3.5 and 6.3.8: 410-20771 is the only one that meets everything
- Checked ref des, pins, nets, part numbers, packages, BOM quantities and the -\$0.256 cost change against the schematic and BOM: correct
- Checked the cut-and-jumper sketch: the two cuts isolate J6-2 and J6-4 from PGND, and the jumper to J5-4 reaches AGND. It works
- Compared Figures 2 and 3 with PCB Detail C: the J5 copper is drawn differently from the source
- Checked the form: all sections filled, ECR number and approvals blank, Brandon's question answered in section 4, six plots in the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Test 4.2 result (32 NOT SOAKED rows excluded, 576 valid rows): 100 readings out of limit, 20 of them from DVT-B-0104 CH2. The other 80 are all at 60 °C chamber and all read warm at the cold end: mean about +2.0 °C at -20 °C (worst +2.26), +1.0 at -10, +0.8 at -7, +0.5 at 0. At 5 and 25 °C chamber every other channel passes (worst 0.34 °C).
   - The work **agrees**
2. Cause 1, all four channels: leakage of the 5 V TVS clamps 410-20518 (D11, D21, D31, D41) at high board temperature pulls the high-resistance probe node down. Node voltage drop between 5 and 60 °C divided by (probe R parallel 10k) gives about 3.6 µA at -20 °C (node about 3.0 V), 2.8 µA at -10, 2.5 µA at -7, 1.5 µA at 4 °C; about 0.3 µA at -20 °C with the chamber at 25 °C. Lifting D31 on 0103 at 60 °C brought CH3 to within 0.05 °C at every point.
   - The work **agrees**
3. Test 4.3 result: only CH3 and CH4 move with 24 V load current, reading cold. 7 of 180 readings fail, all at 66 °C: all six at L4 (1.93 A), mean -1.34 °C and worst -1.44 °C, plus one at L3 (0103, -0.85 °C). At -7 and 4 °C the shift stays inside the limit.
   - The work **agrees**
4. Cause 2: J6-2 and J6-4 probe returns are tied to PGND and share the 24 V load return to ST1. Shift referred to the return, dV x (R + 10k)/10k, over current gives about 13.6 mΩ (about 26 mV at 1.93 A). The 68 mm x 2.5 mm x 35 µm trace calculates to about 13.4 mΩ, which agrees.
   - The work **agrees**
5. DVT-B-0104 CH2 is a build fault, not design: reads +0.65 to +0.94 °C at 5 °C chamber and is off at all temperatures, which implies R21 about 10.35k (roughly 3 % to 3.5 % high) after a hand replacement from the lab drawer. Measure R21, replace with 420-10002 10.0k 1 %, rerun 4.2 on CH2. No Rev C change.
   - The work **agrees**
6. Rev C changes: D11, D21, D31, D41 from 410-20518 (SOD-123FL) to 410-20771 (SOD-323 footprint); J6-2 and J6-4 disconnected from PGND and run on their own AGND copper to the U1 AGND pour, carrying no load current, with PGND and AGND still joined only at ST1. D51 and D52 stay 410-20518, so BOM line 15 goes from 6 to 2 and a new line has quantity 4. Parts cost change 4 x (0.048 - 0.112) = -\$0.256 per board. Firmware, connectors and harness unchanged. 410-20533 fails the clamp limit (15.2 V against 12 V at 1 A); 410-20116 has no IEC 61000-4-2 rating.
   - The work **agrees**
7. 4.99k pull-ups do not solve it. With the same leakage current the -20 °C error falls only about 5 % (factor (97.0k+4.99k)/(97.0k+10k) = 0.95) and the higher node voltage raises the leakage, so it is no better. Load error at 66 °C falls from about -1.34 to about -0.79 °C, leaving no margin. Peak self-heating rises from 0.09 to 0.18 °C against a 0.1 °C limit, and the firmware constant of 10 000 Ω would have to change.
   - The work **agrees**
8. Worst-case Rev C error by the 6.3.8 method at 60 °C board: about 0.44 °C at -20 °C (1 % pull-up 0.17, drift 0.06, ADC 2 LSB 0.10, leakage 0.2 µA 0.11) against 0.5 °C; about 0.37 °C at 0 to 4 °C; about 0.51 °C at 66 °C against 0.8 °C. Ground offset is zero with the separate return. All pass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
