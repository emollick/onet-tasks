# Design a higher-efficiency barn light engine

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 19664

> **O\*NET task:** Design photonics products, such as light sources, displays, or photovoltaics, to achieve increased energy efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose LEDs, driver and circuit for a dairy barn light that gives the same light for less power, then draw the LED board. |
|:---|:---|
| Employer (invented) | Rita Blanca Livestock Systems, Inc., Dalhart, TX |
| To hand over | Excel design workbook and LED board drawing (DXF and PDF) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Henry, Director of Product Engineering  
> **To:** Gregory Le, Photonics Engineer  
> **Date:** Monday, September 14, 2026, 8:12 AM  
> **Subject:** FW: BL-24 Gen 2 light engine
>
> Gregory,
>
> Please see the request below from Jesse Peterson. I have approved the hours, and I would ask that you take the design through to release for prototype. Please send me the following by the end of Thursday, September 17:
>
> 1. The light engine design workbook (.xlsx), with live calculations. It should show the comparison of the candidate LEDs and drivers, the operating point of the selected design, its standing against each requirement in PRS-0417, and the costed bill of materials.
> 2. The LED placement drawing for the board, BLD-20431 Rev A, as a DXF together with a PDF print.
>
> Theresa Salazar will begin copper layout from your drawing on Friday morning.
>
> Respectfully,  
> Christine Henry  
> c.henry@ritablancalivestock.com
>
> ---------- Forwarded message ----------  
> **From:** Jesse Peterson, Product Manager, Lighting & Controls  
> **To:** Christine Henry  
> **Cc:** Theresa Salazar, Beatriz Diaz  
> **Date:** Friday, September 11, 2026, 4:47 PM  
> **Subject:** BL-24 Gen 2 light engine
>
> Christine,
>
> I request engineering time to design the new light engine for the BL-24 barn high bay. The electric cooperatives that serve most of our dairy customers will require 170 lm/W for their 2027 rebates, and the present product measures 134 lm/W. The housing, tray and cover are to remain as they are. The LEDs, the boards and the driver are open, within the shortlist attached.
>
> The requirements are in PRS-0417, Revision C. Within the cost target, we would like the lowest input power that can be achieved, as our customers run these lights 16 to 18 hours a day.
>
> Attached are the LED and driver data, the Gen 1 photometric report, Logan Mendoza's housing thermal test, Beatriz's current pricing and the board outline.
>
> Thank you for your consideration.
>
> Jesse Peterson  
> j.peterson@ritablancalivestock.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BL24\_Gen2\_component\_pricing.xlsx](inputs/BL24_Gen2_component_pricing.xlsx) · Excel workbook, 8 KB
- [BLD-20417\_board\_outline\_revB.dxf](inputs/BLD-20417_board_outline_revB.dxf) · CAD drawing (DXF), 62 KB
- [Driver\_catalog\_TRP-C-26.pdf](inputs/Driver_catalog_TRP-C-26.pdf) · PDF, 83 KB
- [LED\_shortlist\_data\_extracts.pdf](inputs/LED_shortlist_data_extracts.pdf) · PDF, 223 KB
- [PRS-0417\_RevC\_BL24\_Gen2\_light\_engine.docx](inputs/PRS-0417_RevC_BL24_Gen2_light_engine.docx) · Word document, 38 KB
- [PTL-26-0318\_BL24\_Gen1\_photometric\_report.pdf](inputs/PTL-26-0318_BL24_Gen1_photometric_report.pdf) · PDF, 4 KB
- [TH-26-044\_BL24\_housing\_thermal.xlsx](inputs/TH-26-044_BL24_housing_thermal.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BL24\_Gen2\_light\_engine\_design.xlsx](output/BL24_Gen2_light_engine_design.xlsx) · Excel workbook, 1.7 MB
- [BLD-20431\_RevA\_LED\_placement.dxf](output/BLD-20431_RevA_LED_placement.dxf) · CAD drawing (DXF), 201 KB
- [BLD-20431\_RevA\_LED\_placement.pdf](output/BLD-20431_RevA_LED_placement.pdf) · PDF, 308 KB

BLD-20431\_RevA\_LED\_placement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BLD-20431_RevA_LED_placement.dxf, page 1" width="420"></a>

BLD-20431\_RevA\_LED\_placement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="BLD-20431_RevA_LED_placement.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Christine,
>
> The Gen 2 light engine meets all of PRS-0417 by calculation, at 133.7 W against 180.9 W for Gen 1. The design workbook and the LED placement drawing (DXF and PDF) are attached. The drawing's CHECKED box is blank and needs a signature before release.
>
> **Selected design**
> - **LEDs:** 648 Halvorsen HO-3030G, 324 on each of two identical boards.
> - **Circuit:** 12 strings of 54 LEDs, six strings per board.
> - **Driver:** Tennant Ridge TR-150-C105, set to 0.85 A.
>
> | At 25 °C, lowest-flux LEDs in the bin | Gen 2, calculated | Requirement |
> |---|---|---|
> | Delivered flux | 24,063 lm | 24,000 to 25,500 lm |
> | Efficacy at 277 V | 180.0 lm/W | 170 lm/W |
> | Efficacy at 120 V | 175.9 lm/W | 165 lm/W |
> | Cost | \$84.02 | \$85.00 |
>
> **Why this design:** it has the lowest input power of the 168 arrangements that meet every requirement.
> - **Sunmere SM28-L2:** it would use about 6 W less at a similar cost, but it keeps only 81.5 % of its flux in the hydrogen sulfide test; 95 % is required.
> - **TRX drivers:** they are more efficient, but their extra \$9.15 leaves money for fewer LEDs, and the result is at least 1.7 W worse.
>
> **Where the margin is thin**
> - **Flux:** it is only 63 lm above the minimum, because we asked for the lowest power. If the prototype measures low, each 10 mA step on the driver adds about 270 lm and 1.6 W.
> - **Life:** L90 calculates to about 99,900 h, but with 10,000 h of test data we may claim only 60,000 h, exactly the requirement.
> - **Cost:** \$0.98 remains. The total leaves out the wiring from the driver to the two boards and assembly scrap, because R10 does not name them.
>
> **For Theresa, before copper release**
> - Please check the LED's cathode corner and pad polarity against the full Halvorsen data sheet. Our extract does not say which corner is notched.
> - Take the connector pad positions from the part 41226 land pattern. The drawing shows polarity only.
> - The + and - bus runs on the STRING layer are a guide for single-layer copper, not finished routing.
>
> **For the prototype:** please have flux, input power and driver case temperature measured. The driver has the longest lead time, 12 weeks. The LED and driver quotes both expire December 31.
>
> Gregory
>
> Files are in output/:
> - BL24_Gen2_light_engine_design.xlsx
> - BLD-20431_RevA_LED_placement.dxf
> - BLD-20431_RevA_LED_placement.pdf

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

- **Nothing**. A separate recalculation gave the same best design, which meets every requirement and the cost target. The drawing matches it, with all lights correctly placed and clear of the screws. Board layout can start from it.
- **Nothing** (counts). An independent recalculation gave the same lowest-power design, cost and light output. The design meets every requirement, the board outline is unchanged, all 324 lights per board clear the screws and edges, and layout can start.
- **Nothing**. An independent recalculation gave the same best design, power, light output and cost. Every requirement is met, and the drawing keeps the fixed board outline, clears all keepouts and shows the wiring order the layout group needs.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook finds the lowest-power design that meets every requirement: 648 LEDs, 133.7 W, 180 lm/W and \$84.02. A separate recalculation gave the same result. The board drawing matches the workbook and clears all keepouts. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds the lowest-power design that meets every requirement within the cost limit, and proves it with a live search of 1,461 arrangements. | It finds the lowest-power arrangement that meets every requirement within cost, and proves it with a live search of 1,461 arrangements. | It searches 1,461 arrangements with live formulas and finds the true lowest-power design, 133.7 W, that meets every requirement within the cost target. |
| What holds it back | Flux sits only 63 lm above the minimum and cost 98 cents under target, leaving little room for prototype variation, though this is disclosed. | Flux sits only 63 lm above the minimum, so normal measurement spread could fail the prototype, and no firmer fallback setting is recommended. | The chosen point sits only 63 lumens above the minimum, so a slightly low prototype would need its current raised; the workbook does say so. |
| Why this grade | My independent recalculation gave the same best design, 133.7 W at \$84.02. All ten requirements pass, traps such as the corrosion test are caught, and the board drawing is clean enough to start copper layout. | My own recalculation reached the same LED, driver, circuit and 133.7 W. All ten requirements pass, cost is \$84.02, and the board drawing has correct positions, polarity and string order for copper layout to start. | My own recalculation gave the same best design, power and cost. Every requirement is checked with its margin, and the board drawing has positions, polarity and wiring order ready for layout on Friday. Most engineers would search less thoroughly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation found the same best design, power, light output and cost. The drawing's 324 LEDs per board clear every restricted area. The stale spacing check matters only if someone tries another arrangement, and the workbook warns positions don't follow.
- **Nothing** (counts). The chosen design meets every requirement, its figures trace to the supplied data, and the drawing matches it. The faulty check matters only if someone tries a different LED count, and the Layout sheet already flags that.
- **Nothing**. An independent recalculation gave the same best design, light output, power and cost. The drawing matches the workbook and respects the board's no-go areas. The faulty overall check only matters if someone tries a different LED layout.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook invites users to try other LED arrangements, but its spacing checks keep testing the original board grid. A changed LED count can still show "PASS, 26 of 26" while the Layout sheet says FAIL. That check should feed the overall result. *(does not work)*

The verdict: The design is sound: it finds the lowest-power arrangement that meets every requirement and the cost limit, and the board drawing matches it. The one flaw is that the workbook's overall pass mark ignores a board-layout mismatch if someone tries a different LED count.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the true lowest-power design that meets every requirement and cost limit, and backs it with a clean, buildable placement drawing. | It searches every LED, driver and string arrangement and proves the chosen one uses the least power within all limits and the cost target. | It finds the true lowest-power design within the cost limit, and shows live, checkable figures for every requirement. |
| What holds it back | If someone tries a different LED count, the spacing checks still test the old grid and can wrongly show an overall pass. | If someone tries another LED count, the spacing checks still test the original grid, so the summary can wrongly show a pass. | The spacing checks stay tied to the original board grid, so trying another LED count can still show a false overall pass. |
| Why this grade | My own recalculation reached the same best design, power and cost. The drawing follows the specification and clears all obstacles, thin margins are stated openly, and the one flaw does not affect the delivered design. | The design meets every requirement at the lowest power found, with live calculations and a drawing the board designer can use on Friday. It flags thin margins and open checks honestly; the one flaw doesn't affect the delivered design. | My independent search landed on the same design, power and cost. The drawing is complete enough to start copper layout, the thin margins are stated openly, and the one flaw does not touch the chosen design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own search over all LEDs, drivers, series counts, even string counts and 10 mA steps: the lowest-power compliant design is 54 x 12 HO-3030G on TR-150-C105 at 0.85 A, the same as submitted.
- Recomputed the operating point: 24,062.6 lm, 133.66 W, 180.0 lm/W at 277 V, 175.9 lm/W at 120 V, load 83.1 %, cold start 156.77 V. All match.
- Compared all 1,461 Search rows with my model: no input power or set current mismatch on the rows common to both, and the same 168 compliant arrangements.
- Checked the life case: solder point 62.0 °C, TM-21 Arrhenius L90 about 99,870 h, capped at 60,000 h. Correct.
- Checked the BOM against the pricing file, including the 5.44 million LED tier at \$0.0405: \$84.022. Correct.
- Checked the claims on Sunmere (about 6 W less, 81.5 % H2S), TRX (1.7 W worse), CV50-H (2 W worse) and the 10 mA step (270 lm, 1.6 W). All hold.
- Checked typed LED, driver, thermal and price data against inputs/: no transcription error found.
- Recalculated the workbook in LibreOffice as delivered and with four changed designs: no error cells. The R9 and overall status did not respond to a changed LED count.
- Measured the DXF: 324 bodies 3 x 3 mm, pitch 10 x 19.6 mm, cathode marks consistent, 6 strings of 54 in order, no LED missed or used twice.
- Measured DXF clearances: 1.78 mm to screw keepouts, 8.5 mm to edge keepout, 0.3 mm to connector zone. The outline, holes and keepouts are unchanged from BLD-20417.
- Checked the PDF print: ANSI D sheet, main view 1:1, details 4:1, notes and dimensions legible and consistent with the DXF.

Inspector 2:

- Rebuilt the operating point independently from the data sheets, the thermal tests and Gen 1 optical efficiency: 24,063 lm, 133.66 W, 180.0 lm/W at 277 V, 175.9 lm/W at 120 V, solder point 62.0 °C, 83.1 % load. All match the workbook.
- Ran my own search of all LED, driver, series, string and current combinations: 54 x 12 HO-3030G on TR-150-C105 at 0.85 A is the lowest-power design that meets R1 to R10. I also found 168 passing arrangements, with none missing from the Search sheet.
- Recomputed all 1,461 Search rows: flux agreed within 0.16 lm, power within 0.0005 W, and cost exactly.
- Checked the alternatives quoted in the message: the Sunmere design is about 6 W lower but fails R6 at 81.5 %, and the best TRX design is 1.68 W higher. Both are correct.
- Checked cold start voltage (156.8 V), hot minimum voltage (138.4 V), TM-21 L90 (99,868 h, capped at 60,000 h), power factor and THD. All are correct.
- Checked the BOM against the pricing file: 5,443,200 LEDs per year falls in the \$0.0405 tier and the total is \$84.022. No higher-quantity tier fits the cost target.
- Compared the typed LED, driver, thermal and price inputs I reviewed with the source files. No errors found.
- Fully recalculated the workbook in LibreOffice: no differences and no error cells. Changing the LED, set current and cost target made the pass/fail checks respond correctly.
- Measured the DXF: 324 LED bodies of 3.0 x 3.0 mm on a regular 10 x 19.6 mm grid. The smallest clearances are 1.78 mm to screw keepouts, 8.5 mm to the edge keepout and 0.3 mm to the connector zone.
- Checked DXF polarity and strings: all 324 cathode marks are on the +X side. The six strings run from + through 54 LEDs each to -, and the bus guides do not cross.
- Compared the DXF with BLD-20417 Rev B: outline, holes and keepouts are unchanged, and all the layers PRS-0417 asks for are present.
- Checked the PDF print: ANSI D sheet, main view at true 1:1, details at 4:1, dimensions and notes match the DXF, and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Optical efficiency of the retained cover and tray is 24,260 / 27,380 = 0.886 (PTL-26-0318), so the LEDs must emit about 27,090 lm hot to deliver 24,000 lm.
   - The work **agrees**
2. LED choice is HO-3030G-50-70-R6. SM28-L2 fails R6 (81.5 % against 95 % after the 15 ppm H2S test). CX35-C cannot meet the \$85.00 cost (at least \$107 in any arrangement, and it stays under 170 lm/W). CV50-H (5050) qualifies, but its best compliant design needs about 135.6 W (128 LEDs, 4 strings of 32, 0.73 A, \$83.97).
   - The work **agrees**
3. Driver choice is TR-150-C105. At the 25 C operating point it runs at about 83 % load, 93.2 % efficient at 277 V and 91.1 % at 120 V. TRX-150-C105 is more efficient but costs \$9.15 more; the LEDs given up to pay for it leave the best compliant design at about 135.3 W (472 LEDs, \$84.99).
   - The work **agrees**
4. Lowest-power compliant design found by full search: 648 LEDs (324 per board), 12 strings of 54, driver set to 0.85 A (70.8 mA per LED), 146.6 V, 124.6 W DC. Input is about 133.7 W at 277 V for about 24,060 lm, or 180 lm/W; at 120 V about 136.8 W, 176 lm/W. Neighbouring designs of about 590 to 665 LEDs in 10, 12 or 14 strings give 133.7 to 135 W and are equally sound; a modest flux margin adds 1 to 3 W.
   - The work **agrees**
5. Cost of the 648-LED design is \$84.02: LEDs 648 x \$0.0405 = \$26.24 (5.44 million per year, 3 million tier), placement \$3.89, boards and board items 2 x \$12.92 = \$25.84, driver \$27.60, programming \$0.45. The \$85.00 limit allows about 669 LEDs at this tier with this driver.
   - The work **agrees**
6. Thermal results for that design: LED heat about 39 W. At 25 C clean, solder point about 37 C and Tj about 38 C. At 45 C dust-loaded, solder point about 62 C, under the 85 C limit; TM-21 L90 calculates above 76,000 h even with the 85 C data and is reported as 60,000 h (6 x 10,000 h).
   - The work **agrees**
7. Cold start at -30 C with maximum bin VF: 54 x (2.732 + 0.10 + 55 x 0.0013) = about 157 V, inside the 72-214 V driver window and under the 250 V working limit. PF is about 0.96 at 277 V and THD about 9 %.
   - The work **agrees**
8. A compliant board layout exists for 324 LEDs: 6 rows of 54, one string per row, X pitch 10 mm from X = 15 to 545, Y pitch 19.4 mm from Y = 16.5 to 113.5. It clears the 13 mm screw keepouts, the 5 mm edge margin and the connector zone. Other regular grids are acceptable if they clear the same keepouts.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
