# Lay out a laser power receiver die

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 19665

> **O\*NET task:** Design solar energy photonics or other materials or devices to generate energy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the front metal grid of a small photovoltaic chip that turns laser light from a fiber into electricity, and draw its mask file. |
|:---|:---|
| Employer (invented) | Embudo Instruments, Inc., Albuquerque, NM |
| To hand over | DXF die layout, one-page PDF check plot and Excel grid calculation |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Elliott <ielliott@embudoinstruments.com>  
> **Sent:** Tuesday, August 18, 2026 11:52 AM  
> **Subject:** FW: GaAs PV mask set, closing Friday
>
> Between meetings, so quickly. Rio Salado's mask set closes Friday and I want PPC-07 on it. Can you take the front-side layout from start to finish? I need it by noon Thursday, so Andrew and I can look before it goes to Josiah.
>
> PPC-07 is the new receiver die for the FCS-4 sensor head: twice the light of PPC-05, on a bigger die. Don't just stretch the PPC-05 grid. Work out the aperture, metal stack, finger width and pitch for this spot and this epi lot, then draw it. Thomas's requirements are in REQ-0387. The PPC-05 file is there so you can see how we draw them.
>
> Please send me:
>
> 1. PPC-07A.dxf, the full die, ready for Rio Salado to take as it is
> 2. The one-page check plot they ask for (PDF)
> 3. The grid calculation (.xlsx) with the formulas live: both metal stacks, loss breakdown against pitch, and maximum power and voltage at 25 and 85 °C for the grid you drew. Thomas will change the optical power and wants to see it update.
>
> No write-up needed. Two lines in the email on what you picked is plenty.
>
> Ingrid
>
> ---------- Forwarded message ----------  
> **From:** Josiah Howard <jhoward@riosaladocompound.com>  
> **Sent:** Monday, August 17, 2026 4:07 PM  
> **To:** Ingrid Elliott  
> **Subject:** GaAs PV mask set, closing Friday
>
> Hi Ingrid,
>
> The shared PV mask set closes Friday, August 21 at 5 PM. I'm holding one die slot for you. The next set is in November.
>
> Design rules are DR-07 rev D. The short-loop report for your epi lot, E2631, is attached. W02, W04 and W05 are waiting for this mask.
>
> Josiah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E2631\_PCM\_report.xlsx](inputs/E2631_PCM_report.xlsx) · Excel workbook, 10 KB
- [PPC-05\_revB.dxf](inputs/PPC-05_revB.dxf) · CAD drawing (DXF), 32 KB
- [REQ-0387\_PPC-07\_die\_requirements.docx](inputs/REQ-0387_PPC-07_die_requirements.docx) · Word document, 89 KB
- [RSCD\_DR-07\_revD\_design\_rules.pdf](inputs/RSCD_DR-07_revD_design_rules.pdf) · PDF, 44 KB
- [SS-0412\_spot\_scan.csv](inputs/SS-0412_spot_scan.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PPC-07A.dxf](output/PPC-07A.dxf) · CAD drawing (DXF), 34 KB
- [PPC-07A\_check\_plot.pdf](output/PPC-07A_check_plot.pdf) · PDF, 57 KB
- [PPC-07A\_grid\_calculation.xlsx](output/PPC-07A_grid_calculation.xlsx) · Excel workbook, 157 KB

PPC-07A.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PPC-07A.dxf, page 1" width="300"></a>

PPC-07A\_check\_plot.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PPC-07A_check_plot.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ingrid,
>
> The PPC-07A layout, check plot and grid calculation are ready for you and Andrew to look at. I checked the DXF against the DR-07 rev D layout and file rules and found no violations.
>
> **What I picked:** M20 metal, 4 µm fingers (drawn) at 70 µm pitch, and a 2.00 mm aperture. That gives 0.565 W at 0.89 V at 85 °C, and 0.638 W at 0.99 V at 25 °C, at 1.20 W optical.
>
> M40 comes out about 11 mW lower at its best pitch, because its 8 µm minimum line shades more than the thicker metal saves. With the spot 0.12 mm off center, the aperture still captures 99.4 % of the light and the die makes 0.562 W at 85 °C.
>
> **Please look at these before it goes to Josiah:**
> - **The mesa is not square like PPC-05.** It follows the bus and pads to cut dark current, which DR-07 allows. It is worth about 5 to 10 mW at 85 °C. A square mesa still makes 0.55 W, and only that one shape would change.
> - **The fingers are at the M20 minimum line.** Rev D lowered it from 5 to 4 µm in March. Going to 5 µm, at about 80 µm pitch, would cost about 4 mW.
>
> **For Thomas:** the yellow cell at the top of the Summary sheet is the optical power, and everything follows from it.
> - **Not included:** power is at the die pads. I estimate the bond wires take another 4 mW or so.
> - **Assumption:** emitter and contact resistance were only measured at 25 °C, so I held them constant to 85 °C.
> - **Short links (1.50 W):** the most loaded wire carries about 0.18 A against its 0.30 A rating.
>
> Files are in output/:
> - PPC-07A.dxf
> - PPC-07A_check_plot.pdf
> - PPC-07A_grid_calculation.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing meets the foundry's layout and file rules, the plot matches it, and the spreadsheet updates correctly when the optical power changes. The chosen grid beats both power minimums and the wires stay within rating.
- **Nothing** (counts). The drawing meets the foundry's rules, the check plot matches it, and the spreadsheet updates correctly. Independent checks agreed on the light captured and the choice of metal. Power and voltage meet the requirements with margin.
- **Nothing**. The drawing follows the foundry's layout and file rules, the check plot matches it, and the spreadsheet updates when the light power changes. The chosen grid captures enough light and beats both power minimums.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The chip layout, check plot and calculation are sound and agree with each other. The drawing meets the foundry's rules, the predicted power clears both minimums, and the spreadsheet updates correctly when the optical power is changed. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The drawing meets the foundry's rules, and a live calculation using the measured spot and wafer-lot data justifies the metal, finger width and pitch. | The die drawing passes every foundry rule I checked, and its grid comes from the measured spot and the actual wafer lot data. | The drawn die obeys every foundry rule checked and is backed by a live loss model using the measured spot and this lot's data. |
| What holds it back | Bus resistance and wire current share are typed in from an outside simulation that is not supplied, and the short covering note is absent. | The two-line email note is missing, and a few values, such as bus resistance and the second check, are typed in from calculations not supplied. | The spreadsheet is dense, and a few inputs, such as bus resistance and the second 2D check, are typed values the reader cannot trace. |
| Why this grade | The mask file passed my checks against the foundry's main rules and could go out as it is. The design beats its power targets with margin, the spreadsheet updates with optical power, and no significant mistake was found. | The drawing can go to the foundry as it is. The design meets its power, voltage and light-capture limits with margin, the spreadsheet updates with optical power, and trimming the junction area gains extra output. | The layout can go to the foundry as it is, meets the power and voltage limits with margin, and the spreadsheet updates when optical power changes. It also trims unused junction area, which many engineers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The chip drawing passes the foundry's layout and file rules, and power and voltage meet the requirements. The spreadsheet updates correctly. At higher light power, two charts clip only bars far from the chosen design; the tables stay right.
- **Nothing** (counts). The drawing follows the factory's rules, the calculation updates when the light level changes, and every power and voltage target is met. Some chart bars are cut off at higher light, but the tables stay right.
- **Nothing**. The drawing meets the foundry's rules, and my own recalculation matched its power figures and design choice. At higher light levels two charts clip their tallest bars, but the tables stay right and no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The two stacked loss charts on the Pitch sweep sheet have a vertical axis fixed at 160 mW. When the optical power is raised to 1.5 W, the tallest bars are cut off. The axis should scale itself; the tables underneath stay correct. *(layout or craft)*

The verdict: The layout meets the foundry's drawing rules, the grid choice is sound, and the predicted power clears both minimums with live formulas. The only fault is small: two loss charts cut off their tallest bars when the optical power is raised.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The grid is worked out from the measured spot and lot data, then drawn as a rule-clean file that beats both power minimums. | The grid is properly optimized for this spot and wafer lot, and the mask file follows every foundry rule, so it could go out as is. | The layout file passes the foundry's rules and is backed by a live calculation that justifies metal, finger width, pitch and aperture. |
| What holds it back | The loss charts have a fixed axis that cuts off bars at 1.5 W, and the email runs past the two lines requested. | The loss charts have a fixed axis that clips the tallest bars when Thomas raises optical power to 1.5 W. | The email runs well past the two lines requested, and the loss charts cut off tall bars when optical power is raised. |
| Why this grade | The layout can go to the foundry as it is, the power targets are met with margin, and the spreadsheet updates live. It also trims the junction area and flags the real decisions. Only a chart axis slips. | All three files are usable immediately. The design beats its power targets, the drawing meets the foundry's rules, and the spreadsheet updates live. It also trims the junction area for extra power and flags that choice for review. | The drawing could go to the foundry as it is, beats both power minimums, and trims the junction shape to gain power. The spreadsheet updates from one cell. Only a fixed chart axis and a longish email detract. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- DXF file rules: R2000 ASCII, \$INSUNITS 13, centered on 0,0, only closed straight LWPOLYLINEs, 0.1 grid, at most 165 vertices, same layer table as PPC-05. All pass
- DXF layout rules, measured: mesa to die edge 50, metal inside mesa 19.8 min, pad opening inside metal 20, pad to aperture 70, finger overlap about 15 min, lettering stroke 22 and height 110. All pass
- DXF geometry: 28 fingers 4 wide at 70 pitch, all joined to one bus and pad shape. Mesa area 4.4137 mm², as stated
- REQ-0387: die 2.80 mm, three 240 x 240 openings per side (room for a bond and a rebond), PPC-07A marking outside the aperture. Met
- Spot scan re-integrated in 2D about its own center: capture at R 1.00 mm is 99.9 % centered and 99.4 % at 0.12 mm off; smallest radius about 0.98 mm. Matches the workbook
- PCM data refitted: emitter sheet 120.14 ohm/sq, contact, transfer length, EQE 0.9047, n = 1.10 and J0 at 25 and 85 °C. All match
- Effective lit area 2.21 mm² and finger factor 0.158 recalculated independently. Match the workbook (2.214 and 0.157)
- My own 2D network of the DXF at 1.20 W: 0.573 W at 85 °C, 0.570 W off center, 0.645 W at 25 °C, 0.570 W with a square mesa. Agrees with the workbook note to about 2 mW
- Same network: M40 at 110 µm pitch gives 0.558 W, about 15 mW below M20, so the stack choice holds. 5 µm fingers are also lower
- Bus resistance and highest wire share: I get 0.235 squares and 0.219, against 0.227 and 0.217. About 0.18 A per wire at 1.50 W, under the 0.30 A rating
- Workbook recalculated at 0.3, 0.6, 1.0, 1.5 and 2.0 W, at 25 °C sweep temperature, and with M40 drawn: all results update, no errors
- Check plot: dimensions, finger detail, stack statement and table compared with the DXF. They match and are readable
- Message figures (power, voltage, M40 gap, 5 µm penalty, wire loss, wire current) checked against the workbook and my own results. Supported

Inspector 2:

- Spot scan re-integrated in 2D: 99.89 % captured centered, 99.35 % at 0.12 mm off, smallest diameter about 1.96 mm. Agrees with the workbook.
- Lot data checked against the PCM report (vdP, TLM, EQE, Jsc-Voc) and the fits redone: agrees. W01 and W03 are correctly left out.
- Independent grid model: 0.5645 W / 0.887 V at 85 °C and 0.6382 W / 0.993 V at 25 °C. Matches the workbook.
- Pitch and stack optimum: M20 4 µm peaks at 70 µm. M40 8 µm peaks at 105 to 110 µm and is about 11 mW lower. M20 at 5 µm costs about 4 mW. All as stated.
- Distributed finger model as a check on the non-live 2D claims: 0.574 W at 85 °C, 0.570 W with a square mesa, 0.647 W at 25 °C. All three agree.
- 2D sheet solution of the drawn bus: 0.20 to 0.22 squares and a largest wire share of 0.21 to 0.225. Supports the typed 0.227 and 0.217.
- DXF file rules: AC1015, INSUNITS 13, model space only, 60 closed straight LWPOLYLINEs, 0.1 grid, at most 165 vertices, chord error about 0.2 µm. All pass.
- DXF layout rules: mesa to die edge 50, metal inside mesa at least 19.8, pad opening inside metal 20, pad to aperture at least 70, finger overlap 15, line 4, lettering 22/110. All pass.
- Mesa area measured from the DXF is 4.4137 mm², as typed in the workbook.
- Check plot dimensions, table and Detail A compared with the DXF: all match and all readable.
- Workbook recalculated at 0.1, 0.6, 1.5 and 3 W, at 25 and 55 °C, and with M40 selected: the tables update with no errors.
- Charts viewed at 1.5 W: the two stacked loss charts are cut off at 160 mW.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Aperture: from scan SS-0412, 99 % of the light at 0.12 mm decentering needs a radius of about 0.975 mm, so the active aperture diameter is at least about 1.95 mm. 2.0 to 2.1 mm is a sound choice (99.4 % at 2.0 mm).
   - The work **agrees**
2. Lot values: emitter about 120 ohm/sq (vdP mean 120.4, TLM slopes 118 to 122); contact resistivity about 8E-6 ohm cm2 from the TLM fits; EQE at 808 nm 0.905, so 0.59 A/W before shadow; diode ideality about 1.10, with J01 about 4.4E-17 A/cm2 at 25 C and 5E-13 A/cm2 at 85 C (fits of the Jsc-Voc table).
   - The work **agrees**
3. Metal and finger: M20 at its 4 um minimum line (4.4 um finished) is best. Optimum pitch about 68 um at 85 C, and anything from about 56 to 86 um is within 0.5 % of the best power. That is about 24 to 34 fingers; at 70 um pitch, 28. Simple uniform-spot formulas give about 70 um.
   - The work **agrees**
4. M40 at its 8 um minimum line (8.8 um finished) is best near 105 um pitch and gives about 2 % less power (0.542 W against 0.553 W at 85 C), because the extra shadow outweighs the lower finger resistance.
   - The work **agrees**
5. Losses at 70 um pitch, M20, 1.20 W: shadow about 6.3 %, emitter about 9 mW, fingers about 18 to 19 mW at 85 C (metal +18 %), contact about 3 mW; substrate and back contact about 4 mW.
   - The work **agrees**
6. Predicted output at 1.20 W: photocurrent about 0.66 A; about 0.55 W at 0.87 V at 85 C (0.53 W required) and about 0.63 W at 0.98 V at 25 C (0.60 W required). Dark current is taken over the whole mesa, about 2.7 x 2.7 mm. Simpler models may land 1 to 3 % higher. Both voltages are inside 0.80 to 1.30 V.
   - The work **agrees**
7. The PPC-05 grid (M20, 8 um at 150 um) carried over would give about 0.52 W at 85 C and 0.598 W at 25 C, missing both minimums.
   - The work **does not give this**: The request did not ask for the old grid's output on the new die.
8. Layout: die 2800 x 2800 um centered on 0,0; mesa no larger than 2700 x 2700; metal at least 15 um inside the mesa; pad openings at left and right with room for six 100 x 100 um bond sites on each side (three wires plus three rebonds); ring bus drawn in pieces so that the aperture stays open; PPC-07A in metal with strokes of at least 4 um; closed LWPOLYLINEs only, \$INSUNITS 13, only the DR-07 layers. At 1.50 W the current is about 0.83 A, or 0.14 A per wire against the 0.30 A rating.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
