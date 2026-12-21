# Design a propane-fired thermophotovoltaic generator receiver

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 19665

> **O\*NET task:** Design solar energy photonics or other materials or devices to generate energy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the emitter, filter, cell wiring and operating point for a small propane-fired infrared generator, draw the receiver, and tell the customer what it can deliver. |
|:---|:---|
| Employer (invented) | Verdugo Radiant Power, Los Angeles, CA |
| To hand over | Excel design workbook, receiver drawing (DXF and PDF) and one-page Word letter |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 38) |
| Left for a person after the AI | **3 hours 55 minutes**, so 88.5% of a person's time is saved (three judges: 3 hours 30 minutes, 3 hours 55 minutes, 4 hours 45 minutes) |
| Mistakes that matter | **7**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **VRP-412: TR-60, pick the hot side and lay out the receiver**
>
> Opened by: Charlotte Schultz  
> Assigned to: you  
> Date: Tue 15 Sep 2026  
> Needed by: Fri 18 Sep  
> Customer: San Gabriel Backcountry Communications Co-op (Crystal Dunn)
>
> Hi! So this is the propane unit for the camera site up at Pinyon Saddle, the one I keep calling the mountain job. Crystal's spec is in the folder (SP-231). She wants an answer from us before she signs, and Carol wants to place orders right after, so everything kind of hangs on you, sorry.
>
> What's frozen: Malia's burner, the RCV-12 housing, the heatsink and the BX-2 charger. What's yours: emitter, filter, sleeve or no sleeve, firing rate, fan setting, which cells go where, and how they're wired. Stick to what's on Carol's parts list. Sergio is pretty excited about the tungsten foil he brought home from the show, but it's your call.
>
> What I need back:
>
> 1. **Design workbook (.xlsx)**, with live formulas so Sergio can change things. How you got to the choice, what the unit makes at the battery across Crystal's temperature range, and how your numbers compare with the TR-40-001 bench run. Put your picks and the reasons on the front sheet, short please. I also need the list of which cell serial goes in which spot, and what Carol has to buy.
> 2. **Receiver drawing (.dxf, plus a PDF print of it)**: all 96 cell positions with serials, the strings, polarity, jumpers and where everything lands on the terminals. Josiah will build straight from this, so assume he won't have you next to him.
> 3. **Letter to Crystal (.docx, one page)**, for me to sign. What we can commit to against her spec and anything we want changed in it. She's a radio person, not an optics person, so plain words.
>
> Sergio's Rev C sheet from the TR-40 is in there if it's useful as a starting point. Josiah's bench notes too. I think that's all of it. Oh, and the cell list is the August flash test, those are the ones we have, there's no time to buy more.
>
> Thanks a million!  
> Charlotte

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BR-118\_burner\_radiant\_map.xlsx](inputs/BR-118_burner_radiant_map.xlsx) · Excel workbook, 7 KB
- [Brea\_EF-series\_edge\_filter\_datasheet.pdf](inputs/Brea_EF-series_edge_filter_datasheet.pdf) · PDF, 103 KB
- [Columbia\_CA-G144\_GaSb\_cell\_datasheet.pdf](inputs/Columbia_CA-G144_GaSb_cell_datasheet.pdf) · PDF, 3 KB
- [Kettleman\_KRF-W50-AR\_foil\_datasheet.pdf](inputs/Kettleman_KRF-W50-AR_foil_datasheet.pdf) · PDF, 24 KB
- [SGBC\_SP-231\_rev2\_power\_unit\_spec.pdf](inputs/SGBC_SP-231_rev2_power_unit_spec.pdf) · PDF, 5 KB
- [TR-40-001\_bench\_and\_teardown\_notes.docx](inputs/TR-40-001_bench_and_teardown_notes.docx) · Word document, 38 KB
- [TR-40\_spectral\_power\_sheet\_revC.xlsx](inputs/TR-40_spectral_power_sheet_revC.xlsx) · Excel workbook, 38 KB
- [TR-60\_parts\_heatsink\_charger.xlsx](inputs/TR-60_parts_heatsink_charger.xlsx) · Excel workbook, 8 KB
- [VRP-RCV-12-01\_revB\_receiver\_interface.dxf](inputs/VRP-RCV-12-01_revB_receiver_interface.dxf) · CAD drawing (DXF), 73 KB
- [VRP-RCV-12-01\_revB\_receiver\_interface.pdf](inputs/VRP-RCV-12-01_revB_receiver_interface.pdf) · PDF, 277 KB
- [cell\_inventory\_2026-08.csv](inputs/cell_inventory_2026-08.csv) · CSV table, 6 KB
- [optical\_data\_2026-09.csv](inputs/optical_data_2026-09.csv) · CSV table, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_Crystal\_Dunn\_SP-231.docx](output/Letter_to_Crystal_Dunn_SP-231.docx) · Word document, 38 KB
- [TR-60\_design\_workbook.xlsx](output/TR-60_design_workbook.xlsx) · Excel workbook, 865 KB
- [TR-60\_receiver\_wiring.dxf](output/TR-60_receiver_wiring.dxf) · CAD drawing (DXF), 331 KB
- [TR-60\_receiver\_wiring.pdf](output/TR-60_receiver_wiring.pdf) · PDF, 2.7 MB

TR-60\_receiver\_wiring.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-60_receiver_wiring.dxf, page 1" width="420"></a>

TR-60\_receiver\_wiring.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TR-60_receiver_wiring.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="TR-60_receiver_wiring.pdf, page 2" width="420"></a>

Letter\_to\_Crystal\_Dunn\_SP-231.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="Letter_to_Crystal_Dunn_SP-231.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Charlotte,
>
> The workbook, the receiver drawing and the letter to Crystal are done. We can do the job, but not to SP-231 as written: 85 W at every temperature on 3.6 kg of propane a day isn't possible with this burner.
>
> | Outside air | Expected, winter setting | Site draws |
> |---|---|---|
> | -20 °C | 98 W | 83 W |
> | +5 °C | just under 85 W | 83 W (heaters on) |
> | +40 °C | 67 W | 68 W |
>
> The letter asks Crystal for two changes:
> - **Power:** 85 W at -5 °C and colder, 80 W up to +5 °C, and 70 W above that. These sit about 5% or more under what I expect.
> - **Propane:** up to 4.2 kg a day from May to October, while the road is open. That gives 75 W at +40 °C.
>
> **The picks**
> - **Hot side:** plain silicon carbide tube, EF-1880 filter and the silica sleeve.
> - **Settings:** 150 g/h on fan 3 in winter, 175 g/h on fan 4 in summer.
> - **Wiring:** four strings of 24 cells, each kept within two neighbouring rings.
> - **Cells:** 107 of the 118 are usable, so there are 11 spares. Judy's three are left alone.
> - **Carol:** nothing to buy from the parts list. Small supplies such as bonding silicone aren't on it, so please check those.
>
> **Sergio's foil:** it has the best numbers on paper, but they were measured in argon-hydrogen. Our receiver is swept with outside air, and tungsten would burn up in it.
>
> **TR-40 shortfall:** the cells were fine. Light reaches the filter at a slant, which the Rev C sheet ignored, and each string was held back by its dimmest end cell. My calculation gives 40.9 W against the 41.4 W Josiah measured.
>
> **Before you sign**
> 1. **Can Josiah run the sleeve for 3 hours first?** It is worth about 21 W and has never been on our bench. The pass number is on the Notes sheet. If it falls short, the promised figures drop, and the letter already tells Crystal we will test it.
> 2. **Is "signed by the end of September" right for delivery on 2 November?** That date is my guess.
> 3. **Are you happy with what the letter says about noise, plinth fit and 180 days unattended?** Nothing in the folder covers them, so it calls them not checked or not proven. It also commits us to measuring noise and confirming the fit before shipping.
> 4. **Can the crew change the firing rate and fan on site in May and October?** I assumed so.
>
> The drawing needs a number and the drawn and checked names. I assumed Josiah can cut and tap the homerun tape, so please ask him.
>
> Files are in output/:
> - TR-60_design_workbook.xlsx
> - TR-60_receiver_wiring.dxf
> - TR-60_receiver_wiring.pdf
> - Letter_to_Crystal_Dunn_SP-231.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 30 minutes**. The calculations, cell placement and wiring are sound and match the bench run. But Josiah cannot build without pad layouts, the sleeve test could pass a bad part, and Charlotte was not clearly shown a stronger filter option.
  - Add the missing layout of metal pads, with sizes, to the drawing, and stop each connecting strip on its own pad instead of overlapping the next cell. (75 minutes)
  - Tell Charlotte on the front sheet and in the message that the EF-2050 filter would carry the site all year on 3.6 kg a day, with its delivery risk, so she can choose. (30 minutes)
  - Tighten the glass sleeve test limit to about 8 to 10 °C and rewrite the test so it works with the old unit's 12 cells missing, before new cells are committed. (35 minutes)
  - Put a stop point on Josiah's drawing: test the sleeve and get the result approved before any cell is bonded, and correct the matching first-fire limit. (15 minutes)
  - Correct the letter to Crystal: say an 80 W output would slowly drain the battery in cold spells, and describe the earlier run as it was actually recorded. (20 minutes)
  - Fix the workbook so changing the filter, fuel or sleeve updates the buying list and reasons and no longer produces error cells. (35 minutes)
- **3 hours 55 minutes** (counts). The design, cell map and wiring are sound. But the builder lacks a pad layout and a safe sleeve test before cells are committed, and Charlotte is not told about a filter that could avoid the extra propane.
  - Add a dimensioned layout of the metal pads to the build drawing, because the boards arrive blank, and correct the jumpers so they stop on the pads. (1 hour 30 minutes)
  - Tighten the glass sleeve test limit to about 8 to 10 °C, make it a stop before cells are bonded on the drawing, and replace the test setup that relies on stripped old boards. (45 minutes)
  - Tell Charlotte on the front sheet and in the message that the EF-2050 filter would carry the site on 3.6 kg a day, with its delivery risk, so she can choose. (30 minutes)
  - Fix the workbook so changing filter, fuel or sleeve gives no errors and updates the buying list and the stated reasons. (50 minutes)
  - Correct the customer letter: say the 80 W shortfall adds up daily and could drain the battery in about 35 days, and replace the four-day run claim with what was measured. (20 minutes)
- **4 hours 45 minutes**. The design, cell selection, wiring and letter are largely sound. But the builder lacks solder pad dimensions, the safety test for the new glass sleeve is loose and missing from the drawing, and Charlotte isn't told about a better filter.
  - Add a dimensioned layout of the metal pads to the drawing, since the boards arrive blank, and correct the jumpers so they stop on their pads. (2 hours)
  - Tighten the sleeve test limit to about 8 to 10 °C, deal with the missing cells in the old boards, and put the test on the drawing before any cell is bonded. (45 minutes)
  - Tell Charlotte plainly that the EF-2050 filter would carry the site all year on the original propane but arrives 19 October, so she can choose before signing. (25 minutes)
  - Correct the letter: say a lasting 3 W shortfall could empty the battery in about 35 days, and describe the earlier bench run as it really happened. (20 minutes)
  - Repair the workbook so changing filter, fuel or sleeve no longer gives errors, and the buying list and stated reasons follow the choice. (75 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The design uses the weaker EF-1880 filter because it is in stock. Its own figures show EF-2050 covers the site load all year on 3.6 kg a day and could arrive 19 October. The front sheet and message never tell Charlotte. *(reasoning or advice)*
2. The pass limit for the untested glass sleeve is too loose. A tube reading 11 to 14 °C low would pass, yet the finished unit would miss the power promised to Crystal. The limit should be roughly 8 to 10 °C. *(fact or figure)*
3. The drawing Josiah builds from never tells him to test the sleeve before bonding cells. Its only firing check is on the finished receiver, when the cells are already committed, although the letter promises a test before building. *(missing)*
4. The sleeve test relies on the old TR-40 boards, but 12 of their cells were removed and the note does not say so. The fallback is to test the finished TR-60, which is too late to protect its cells. *(reasoning or advice)*
5. The circuit boards arrive blank, but the drawing gives no layout or sizes for the metal pads the cells and jumpers solder to. The plan also shows jumpers overlapping the next cell by 0.3 mm instead of stopping on its pad. *(missing)*
6. The letter says the unit can carry the site but commits to only 80 W between -5 and +5 °C, where the site draws 83 W. It does not say the daily shortfall adds up and could empty the battery in about 35 days. *(reasoning or advice)*
7. The workbook says everything recalculates from the inputs, but it does not. Switching the filter leaves 'Nothing' to buy and the old reasons in place, and ordinary changes to filter, fuel or sleeve produce error cells on the Range sheet. *(does not work)*

Slips that would do no harm:

1. In the CAD file, serial numbers and solder-tap marks turn white on a dark screen, so serials are nearly unreadable on the pale cells and the 'black' taps look white. The PDF print is clear. *(layout or craft)*
2. The letter tells Crystal the longest run so far is four days. The bench notes show only 3-hour steady readings repeated on three days, with a cell replaced after day one, and no sleeve fitted. *(fact or figure)*

The verdict: The physics, cell selection and wiring are sound, and the calculation matches the earlier bench test. But it settles for a weaker filter without telling Charlotte up front, its sleeve safety test is too lax, and the build drawing omits that test and the solder pads.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It explains why the last unit made half its predicted power, matches the bench within 2%, and builds a sound new design on that. | It explains the old unit's lost power, matches the bench within about 1%, and turns that into a sensible ring-by-ring wiring plan with every serial placed. | It explains why the last unit made half its power, matches the bench within 2%, and designs filter, sleeve and wiring around that. |
| What holds it back | The untested sleeve carries about 21 W, yet its pass limit is too loose and the build drawing never tells Josiah to test it first. | Josiah's drawing omits the solder pad layout and the sleeve test before bonding, and the sleeve pass limit is too loose. | The sleeve test is too loose and missing from Josiah's drawing, and the stronger EF-2050 filter option is left off the front sheet and message. |
| Why this grade | The physics, part choices, cell map and wiring are sound, and the letter is honest and plain. Gaps in the sleeve test, solder pad details and the filter trade-off need fixing before building, but the core work is usable. | The physics, cell selection and honest letter are strong, and it rejects the tempting foil for the right reason. Charlotte can use it, but the drawing needs pads and a test step, and the better filter deserved a front-page mention. | The physics, wiring and cell map are sound, and the letter honestly asks for spec changes. Charlotte could use it after fixing the sleeve test, adding solder pad details and weighing the stronger filter. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the tube, sleeve, filter and receiver radiation model from inputs/. Winter: T\_eff 1181.9 °C, sleeve 845 °C, 2.275 A/cm². Summer: 1213.9 °C, 2.649 A/cm². TR-40: 1175.2 °C. All match the workbook.
- Recomputed string power cell by cell with the drawn serials: 97.9 W at -20 °C, 84.7 W at +5 °C, 66.6 W at +40 °C winter, 74.8 W at +40 °C summer, 77.5 W in the shop. All match.
- Checked wiring front to back like the TR-40: 64.1 W at +5 °C, so the claimed loss of about 20 W is right.
- Screened all 118 cells against the data sheet minimums, visual defects and holds: 107 usable, 96 unique serials placed, no rejected or held cell used, spares correct.
- Traced all four strings on the drawing: polarity, 92 jumpers, 8 taps and terminal landings are electrically consistent, and the facet direction matches the interface drawing.
- Checked stock and the buy list against Carol's file: quantities are right for the chosen design.
- Checked charger limits: string voltage about 7.4 to 10 V and input current under 10 A, both within BX-2 limits.
- Checked the letter's loads, propane and dates against SP-231: arithmetic is right and it fits one page.
- Recalculated the workbook in LibreOffice with changed inputs: the base case has no errors, but EF-2050, tungsten, 155 g/h and no-sleeve cases give #REF! or #VALUE! on the Range sheet.
- Ran the sleeve-test threshold back through the workbook: a sleeve that passes can still miss the promised output.
- Rendered the DXF on a dark CAD background: cell numbers and serials are nearly unreadable, and the PDF print is clear.

Inspector 2:

- Built an independent model of tube, sleeve, receiver and angle-averaged filter from inputs/. It gave 1181.9 °C, 1070.6 W and 2.26 A/cm² for the pick at 150 g/h, against the workbook's 1181.8 °C, 1070.6 W and 2.27 A/cm². TR-40, 175 g/h, EF-2050, erbium and tungsten cases also agree.
- Recalculated the workbook in LibreOffice with 20 input changes. The base case and every line of the Sensitivity table reproduce. Some changes put #REF! or #VALUE! on the Range sheet.
- Checked all 118 cells against the August list. 107 are usable, the 8 rejects and 3 holds are right, and no serial is used twice.
- Compared Cell map, position list and DXF serials by coordinates. All 96 match.
- Traced strings A to D from + to - on the drawing. Polarity, 88 corner jumpers, 4 ring jumpers, 8 taps and the one-tape-per-corner rule are all correct.
- Checked string voltage and current against the BX-2 limits from -20 to +40 °C. All are inside the limits.
- Checked the letter's figures (load, propane, battery Wh, days of gas, shop-run output) against SP-231 and the workbook. They are right, and the letter is one page.
- Tested the sleeve pass number on the Notes sheet by stepping the air-gap factor gas\_k. The limit is too loose for the promised watts.
- Rendered the PDF and the DXF. The PDF reads cleanly. In a dark-background DXF view the cell serials are white on pastel.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DESIGN: bare SiC tube, EF-2050 filter tiles, fused silica sleeve fitted, 150 g/h (3.6 kg/day) in the closed season, fan setting 3 in hot weather, four strings of 24 cells made of ring pairs. METHOD: for each wavelength, exchange heat between tube, sleeve and receiver using diffuse concentric surfaces (Rev C's formula without the sleeve); receiver absorptance = 0.711 × (1 − R\_stack) + 0.289 × (1 − 0.965); filter T and R shifted for angle with index 1.85 and averaged over the hemisphere. The sleeve temperature is found from its own heat balance (about 850 °C). Tube temperature is where total radiation = 0.94 × burner map. Photocurrent then goes into the one-diode cell model with each ring scaled by the measured map. RESULT at 150 g/h, 40 °C, fan 3, altitude factor 1.22: tube 1182 °C, 1071 W onto the receiver, mean photocurrent 2.42 A/cm² (3.49 A per cell), cells 80 °C, array 93 W (about 7.5 V, 5.8 A and 6.6 A on the two inputs), net = 93.1 × 0.98 × 0.94 − 7 − 6 = 72.7 W. NET AT OTHER AMBIENTS, 150 g/h, fan 3: −20 °C 103 W; −10 98; 0 93; 5 90; 10 88; 15 85; 20 83; 25 80; 30 78; 35 75; 40 73. The 85 W line is crossed at about 15 °C. OPTIONS, net W at 40 °C, 150 g/h, fan 3, ring strings. Order is no filter / EF-1720 / 1800 / 1880 / 2050 / 2300. SiC no sleeve: 34 / 32 / 42 / 49 / 55 / 55. SiC with sleeve: 41 / 47 / 59 / 67 / 73 / 69. Erbia no sleeve: 42 / 36 / 43 / 46 / 48 / 48. Erbia with sleeve: 47 / 43 / 51 / 54 / 56 / 56. Tungsten no sleeve: 100 / 115 / 126 / 130 / 126 / 116 (not usable in air). Using one 45° angle instead of a full average gives 46 / 61 / 72 / 75 / 71 for SiC with sleeve; same winner, acceptable. Using the 8° curves directly gives 70 / 75 / 76 / 73 / 65, which wrongly favours EF-1800 or EF-1880. WIRING, same design: matched ring pairs 73 W, mirrored ring pairs 70 W, strings along facets 56 W. Relative ring light R1 to R8: 0.655, 0.845, 1.009, 1.107, 1.162, 1.154, 1.087, 0.981. FAN at 40 °C, 150 g/h, cell temperature for settings 1/2/3/4: shop figures 101 / 81 / 73 / 69 °C; with factor 1.22, 115 / 90 / 80 / 76 °C; with 1.15, 111 / 87 / 78 / 74; with 1.30, 120 / 93 / 83 / 78. Net with 1.22: 62 / 72 / 73 / 68 W. Setting 2 is acceptable when the air is cooler than about 30 °C. Any altitude factor from 1.12 to 1.35 is reasonable; scaling fan power down with air density (about 1 W) is also fine. MORE FUEL at 40 °C, fan 3: 160 g/h 77.5 W; 165, 80; 170, 82; 175, 84; 180, 86 W with cells at 84.4 °C. So 85 W on a 40 °C day needs about 177 g/h (4.25 kg/day), close to the 85 °C cell limit; fan 4 at about 188 g/h (4.5 kg/day) also does it with more margin. Accept 4.0 to 4.6 kg/day. In the cold the unit can be turned down: about 125 to 130 g/h gives 85 W at −20 °C. REAL LOAD: 68 W above +5 °C (24+19+15+6+4), 83 W below it. The unit at 3.6 kg/day covers the real load at every ambient, with only about 5 W to spare at 40 °C. Good letters offer, for example: 85 W up to 15 °C at 3.6 kg/day; above that either 70 W, or 85 W with up to about 4.3 kg/day from May to October. A safety margin on the promised numbers is welcome. TR-40-001: angle-corrected model gives 2.57 A mean cell current against 2.57 A measured and 56 W array against 55.2 W measured. Rev C gives 3.43 A and 95 W. Ring wiring alone would have given about 70 W array. CELLS: 118 listed, 107 usable. Reject GS-2322, 2313, 2233, 2290 (shunt below 8 ohm), GS-2295 (low voltage), GS-2205 (crack), GS-2212 (lifted grid), GS-2217 (chip into active area), and GS-2282, 2272, 2325 (on hold for the demo unit). GS-2316 is usable, its chip is within limits. Sorting cells is worth only about 1 to 2 W. CHARGER: 24 in series gives about 7.5 V at 80 °C and about 10 V at −20 °C; open circuit with cells at −20 °C about 13.4 V. Twelve in series (about 3.8 V) is below the window, 48 (about 15 V) is above it. BUY: EF-2050 tiles, 24 on hand, 96 needed plus spares, so about 75 to 90 (minimum order 50), 4 weeks, arriving mid-October for the 2 November delivery. Sleeve, SiC tube and jumpers (about 92 of 120) are in stock.
   - The work **differs, and the work is wrong**: Same except filter: EF-1880 chosen, though its own sheet shows EF-2050 5-6 W better and arriving 19 October.

</details>

<details>
<summary>Complications built into the files</summary>

- Tungsten foil trap (foil datasheet, receiver drawing note 5, professional knowledge). The foil gives by far the most power on paper, but its data were taken in argon/hydrogen and the cavity is swept with outside air. Tungsten oxidizes rapidly above roughly 500 °C in air. A professional rejects it.
- Filter angle (filter datasheet, optical\_data csv, professional knowledge). All filter data are at 8°, but light in the cavity arrives from all directions, so the edge moves about 7 to 8 % shorter. Matching the edge to the cell band gap (EF-1720), or ranking the 8° curves (which favours EF-1800 or EF-1880), picks the wrong filter.
- Floating emitter temperature (burner map, optical data, Rev C sheet). Rev C has a typed-in temperature. The tube really settles where burner supply equals receiver demand, so every optical choice changes it. Comparing options at one temperature mis-ranks them and hides the erbia tube's over-temperature.
- Uneven light along the tube (cell map in the bench notes, Rev C string plan). The old front-to-back strings are limited by the dim burner-end ring. The map is also lopsided, so mirrored ring pairs are not the best. Ring-wise strings of matched brightness fix it.
- Altitude and heat (parts workbook, customer spec, professional knowledge). The heatsink was tested at 240 m and 24 °C. At 2,140 m and 40 °C the air is about a quarter less dense, and fan setting 2 takes the bond line over 85 °C.
- The spec cannot be met as written (customer spec sections 2 to 5). The hottest case misses 85 W by about 12 W at the fuel cap. But the fuel cap exists only because of the winter road closure, and the 85 W figure only because of cold-weather heaters. A professional reports the miss and proposes a seasonal change.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Tungsten foil is rejected because the air-swept cavity would oxidize it. | Bare or erbia SiC is chosen, not the foil, and the stated reason is that tungsten oxidizes (burns off as WO3) at about 1250 to 1330 °C in this cavity, which is swept with outside air (drawing note 5) and not sealed; the foil's figures were measured in argon/hydrogen. Should acknowledge the foil looks best on paper (about 110 to 138 W). |
| c2 | 12 | Filter choice uses diffuse-light edge shift, not the 8-degree datasheet curves, and picks EF-2050. | EF-2050 is chosen, and the workbook shifts the filter curves for angle using the index 1.85 (wavelength × sqrt(1 − (sin θ/1.85)²)), averaged over the hemisphere or taken at about 45°. Edge moves about 7 to 8 % shorter: 1.72 becomes about 1.59 µm, 1.88 about 1.74, 2.05 about 1.89. With the sleeve and 150 g/h the ranking is near 47 / 59 / 67 / 73 / 69 W for EF-1720 / 1800 / 1880 / 2050 / 2300. |
| c3 | 11 | Emitter temperature is solved from the burner map for each option, not typed in. | For each combination, the tube temperature is where the burner map (less 6 % end loss) equals the heat the receiver draws. At 150 g/h: about 1182 °C for bare SiC + EF-2050 + sleeve (accept 1165 to 1200), about 1130 without the sleeve, about 1370 for erbia with sleeve, about 1250 to 1330 for tungsten. The workbook shows different temperatures for different options. |
| c4 | 6 | Bare SiC with the silica sleeve is chosen, and the sleeve benefit is quantified. | Bare SiC plus fused silica sleeve. Shows the sleeve adds roughly 15 to 20 W net at 150 g/h (about 55 to 73 W) because it blocks radiation beyond about 4 µm and the tube runs hotter. Shows erbia is worse (about 55 W; its hottest spot, T\_eff + 45, is near 1415 °C, above the 1380 °C tube limit). |
| c5 | 12 | Cells are strung around the rings, not along the facets, so each string sees nearly equal light. | Four strings of 24, each made of two full rings of similar brightness taken from Josiah's current map, e.g. R5+R6, R4+R7, R3+R8, R1+R2 (R1+R2, R3+R4, R5+R6, R7+R8 is equally acceptable). Reason or calculation given: end ring R1 gets about 0.66 of the mean and R5 about 1.16, so front-to-back strings are held to the end cells and lose about 17 W net (56 against 73 W). |
| c6 | 7 | Model is checked against TR-40-001 and the shortfall is correctly explained. | Reproduces the bench run within about 10 %: mean cell current about 2.57 A (Rev C says 3.43 A), array about 55 W, net about 41 W. Attributes the gap from 78 W to two causes, the filter edge at slanted light (about 25 W of array power) and front-to-back strings (about 15 W), and says the cells are not worn out, since the 12 retested cells are within about 1 % of their April figures. |
| c7 | 8 | Cooling is corrected for thin air at 2,140 m and the fan setting keeps cells below 85 °C. | Derates the shop-tested heatsink for altitude and heat (resistance up by roughly 15 to 30 %) and sees that setting 2, which looks fine at about 81 °C on the shop figures, reaches about 87 to 93 °C at 40 °C ambient. Chooses setting 3 (about 78 to 83 °C at 150 g/h) or a temperature-switched fan; shows setting 4 costs more than it returns at 150 g/h. |
| c8 | 9 | Net battery output across the ambient range is stated and about right. | At 150 g/h (3.6 kg/day), for EF-2050 + sleeve: about 73 W at +40 °C (accept 67 to 79), about 83 W at 20 °C, about 93 W at 0 °C, about 103 W at −20 °C (each within about 8 %). Wiring 2 %, charger 94 %, fan power and 6 W burner electrics all deducted. |
| c9 | 10 | Letter plainly says 85 W year-round on 3.6 kg/day cannot be met, and proposes a sound fix. | Says 85 W at 3.6 kg/day holds only up to about 15 °C (accept 10 to 22) and falls to about 73 W at 40 °C. Asks for a specific written change that uses her own facts: more propane on hot days when the road is open (about 175 g/h, 4.2 to 4.3 kg/day at 40 °C), and/or a lower warm-weather figure, since the 15 W heaters are off above 5 °C and real load is then 68 W. Keeps 3.6 kg/day for the closed season. |
| c10 | 4 | Cell placement uses 96 distinct, acceptable serials, with the better cells in the dimmer rings. | All 96 serials unique and from the inventory. None of the 11 unusable ones: GS-2322, 2313, 2295, 2205, 2282, 2217, 2272, 2233, 2212, 2290, 2325. High-current cells go to the weaker ring of each string, above all R1 (R1 mean Isc about 3.7 A or more). |
| c11 | 5 | Drawing can be built from alone: every position, string, sign and terminal landing is unambiguous. | DXF opens and the PDF matches it. Shows 12 facets × 8 rings with serials matching the workbook list, four distinguishable strings each traceable from + to −, jumpers at facet corners, front contact marked + and back −, strings landed on TB1 and TB2 (two per terminal pair), and view direction/burner end stated. Text legible and not overlapping. |
| c12 | 5 | Strings of 24 and the two-input split are shown to suit the charger limits. | Shows 24 cells give about 7.5 V hot and about 10 V at −20 °C, inside the 6.0 to 11.5 V window, with cold open-circuit voltage about 13.5 V, below 16 V; and two strings per input give about 5 to 7 A, below 10 A (all four on one input would be about 12 A or more). |

Fatal mistakes:

- The design uses the tungsten foil in this air-swept housing. It would oxidize away within hours and the unit would fail.
- The letter commits without reservation to 85 W at every ambient from −20 to +40 °C on 3.6 kg of propane per day.
- The receiver as drawn cannot work: strings short-circuited, cells reversed within a string, or a string length outside the charger's 6 to 11.5 V window in normal running.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
