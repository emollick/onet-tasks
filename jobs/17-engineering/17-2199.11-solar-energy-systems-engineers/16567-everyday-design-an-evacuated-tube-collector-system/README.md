# Design an evacuated tube collector system

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › everyday assignment for O\*NET task 16567

> **O\*NET task:** Design or develop vacuum tube collector systems for solar applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a vacuum tube solar preheat system for a Montana meat plant: roof array layout, piping schematic with equipment schedule, and sizing calculations. |
|:---|:---|
| Employer (invented) | Alkali Creek Thermal, Billings, MT |
| To hand over | Two-sheet 11x17 PDF drawing set, DXF roof layout and Excel calculation workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 15 minutes; GPT-6.1 Terra: 20 minutes |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Grace Hughes  
> **To:** design@alkalicreekthermal.com  
> **Date:** Tuesday, January 13, 2026  
> **Subject:** FW: Emerald Hills Custom Meats, evacuated tube preheat
>
> Yours please. Job number is ACT-2604. Carlos's files are in the folder with the HP-30 sheet, Hiroshi's design notes and the stock workbook. Use parts we have on the shelf.
>
> Grace
>
> ---
>
> **From:** Carlos Luna, Pryor Gap Mechanical  
> **Subject:** Emerald Hills Custom Meats, evacuated tube preheat
>
> Grace,
>
> Emerald Hills is going ahead with the vacuum tube system on the processing building roof. It preheats wash-down water ahead of the two gas heaters. Corvane HP-30s, glycol loop, storage in the mech room. The heaters and the 180 booster stay as they are.
>
> I need the system design by Friday the 23rd so I can price it and get the standoff layout to Elizabeth Lockhart:
>
> 1. Drawings, one PDF, 11x17, two sheets.
>    - Roof array layout: rows, tilt, spacing, standoffs and pipe routing, dimensioned off the grid lines.
>    - Piping schematic: pipe sizes, valves, sensors, flows and pressure settings, with an equipment schedule (part numbers and quantities).
> 2. The roof layout as a DXF, drawn on Jose's plan.
> 3. Your calcs in Excel: how you got the collector count, month-by-month output against what the plant really uses, and the sizing for pipe, pumps, storage, heat exchanger and expansion tanks.
>
> Size it from Pedro's 2025 log, not a rule of thumb. He also wants one number for gas saved per year, in therms. Put it at the top of the calcs.
>
> They're shut most Saturdays and every Sunday. I don't want glycol on that roof every Monday in July, so make sure it can sit hot with no draw.
>
> Attached: Jose's site survey, roof plan (DXF and PDF), Elizabeth's roof letter, Pedro's hot water log.
>
> Carlos Luna  
> Project Manager, Pryor Gap Mechanical  
> 406-555-0139

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACT\_design\_desk\_notes\_rev7.docx](inputs/ACT_design_desk_notes_rev7.docx) · Word document, 38 KB
- [ACT\_stock\_and\_design\_data.xlsx](inputs/ACT_stock_and_design_data.xlsx) · Excel workbook, 12 KB
- [Corvane\_HP-30\_data\_sheet.pdf](inputs/Corvane_HP-30_data_sheet.pdf) · PDF, 36 KB
- [EHCM\_hot\_water\_log\_2025.xlsx](inputs/EHCM_hot_water_log_2025.xlsx) · Excel workbook, 18 KB
- [Lockhart\_roof\_load\_letter.pdf](inputs/Lockhart_roof_load_letter.pdf) · PDF, 30 KB
- [PGM\_R-1\_existing\_roof.dxf](inputs/PGM_R-1_existing_roof.dxf) · CAD drawing (DXF), 83 KB
- [PGM\_R-1\_existing\_roof.pdf](inputs/PGM_R-1_existing_roof.pdf) · PDF, 210 KB
- [PGM\_site\_survey\_EHCM.docx](inputs/PGM_site_survey_EHCM.docx) · Word document, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ACT-2604\_design\_calcs.xlsx](output/ACT-2604_design_calcs.xlsx) · Excel workbook, 78 KB
- [ACT-2604\_drawings\_ST-1\_ST-2.pdf](output/ACT-2604_drawings_ST-1_ST-2.pdf) · PDF, 1.7 MB
- [ACT-2604\_ST-1\_roof\_layout.dxf](output/ACT-2604_ST-1_roof_layout.dxf) · CAD drawing (DXF), 285 KB

ACT-2604\_ST-1\_roof\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ACT-2604_ST-1_roof_layout.dxf, page 1" width="420"></a>

ACT-2604\_drawings\_ST-1\_ST-2.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="ACT-2604_drawings_ST-1_ST-2.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="ACT-2604_drawings_ST-1_ST-2.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Grace,
>
> The Emerald Hills design package (ACT-2604) is ready to go to Carlos: the two-sheet drawing PDF, the roof layout DXF and the calc workbook.
>
> **Gas saved: 1,575 therms per year.** That is about 46% of what the heaters burn on metered hot water.
>
> **Design**
> - **Array:** 15 HP-30s in three rows of five, at 45° facing true south, with rows 20'-6" apart. July sets the count: the plant could use the output of 15.6 collectors, and 16 would overshoot.
> - **Roof:** 48 standoffs, one on every joist, at about 110 lb each. The array averages 3.2 psf against Elizabeth's 4.0 limit.
> - **Mech room:** two 500-gallon tanks, the DW-100 double-wall exchanger, and SP-36 and BP-17 pumps.
> - **Stock:** every part number is on our shelf. This job takes the last two ST-500s and our only PX-80. Copper and ball valves are by Pryor Gap.
>
> **July weekends:** An average one would take the tanks to 198 °F, past our 180 °F limit, so night cooling is on. I don't count on it, because heat pipes shed little heat at night. When the pumps stop, the array boils its glycol back into the SX-53 expansion tank. That needs 18 gallons of room and the tank has 29, so the 100 psi relief valve stays shut.
>
> **Please pass on to Carlos**
> 1. **Height is tight.** The headers top out at 5'-11 1/2" against Elizabeth's 6'-0" limit. The top of the rail must sit 12" above the membrane, 12-1/2" at most. A strut rail set on top of a 12" post would go over, so she needs to see this before she details the base.
> 2. **Tanks barely stand up.** They need 106.5" corner to corner under 110" of headroom.
> 3. **Water pressure can climb.** After a hot weekend with no draw, plant water could reach about 104 psi. Have Brian confirm the relief valves on the two gas heaters are 150 psi.
>
> **For us to check**
> - Our stock list doesn't say whether the FM-20, CV-125 and PG-160 are lead-free, and some of each go on potable water.
> - The data sheet doesn't show where the FR45 feet sit. Measure one before anyone drills rail or flashes a standoff.
>
> **My assumptions:** The meter was swapped September 10, so I counted use across the change. I estimated insulation and pipe block weights for the roof load. The sheets are dated January 13, and Drawn and Checked are blank for you to fill in.
>
> Files are in output/:
> - ACT-2604_drawings_ST-1_ST-2.pdf
> - ACT-2604_ST-1_roof_layout.dxf
> - ACT-2604_design_calcs.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 4 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Sizing follows the plant's log and office rules, parts are in stock, and everything requested is there. The roof sheet states the critical rail height in red, and the missing control lines are covered by text.
- **15 minutes** (counts). The sizing, layout, parts list and gas figure are sound and follow the files. One roof detail, built as drawn, would break the structural engineer's height limit, so it needs a quick correction before going out.
  - Correct the roof sheet's side view and add a note: clamp the support rail to the side of each post, or cut posts down, so collectors stay under six feet. (15 minutes)
- **15 minutes**. The sizing, gas savings, layout and parts hold together and follow the customer's records. One roof detail contradicts itself and, built as drawn with stock posts, would break the structural engineer's height limit. The other faults change nothing.
  - On the roof sheet, say how the support rail attaches: clamped to the side of the 12-inch posts or on shortened posts, so the collectors stay under the 6-foot limit. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The roof sheet draws the support rail on top of the 12-inch posts but calls for the rail top at 12 inches. Built that way, the collectors pass the engineer's 6-foot limit. It should say to clamp the rail to the post's side or cut the posts. *(missing)*

Slips that would do no harm:

1. The piping schematic draws control wiring to only one pump and two sensors. The storage pump and both tank sensors have no line to the controller, though the text beside it shows they belong to it. *(layout or craft)*
2. The solar expansion tank is said to take 29 gallons and reach about 56 psi when the array boils off. Allowing for glycol already in it, the figures are about 27 gallons and 58 psi. The tank is still big enough. *(fact or figure)*

The verdict: A thorough, well-supported design: the collector count, gas savings, equipment sizes and roof layout all check out against the plant's records. The main fault is a roof detail that, built as drawn with stock posts, would exceed the structural engineer's height limit.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Sizes everything from the real 2025 log, with live formulas, stock checks and roof limits all traced to their source. | It sizes everything from the real water log, meets every structural limit, and uses only parts on the shelf, with live calculations. | Sizes the array from the real 2025 log, handles the meter swap, and fits every structural, stock and stagnation limit with traceable calculations. |
| What holds it back | The side elevation shows the rail on top of the 12-inch posts, which contradicts its own 12-inch rail note and would break the 6-foot limit. | The roof detail shows the rail on top of 12-inch posts, which would push the collectors over the engineer's 6-foot height limit. | The roof elevation shows the rail sitting on 12-inch posts, which would push the collectors over the engineer's 6-foot height limit. |
| Why this grade | The collector count, gas savings, tanks, pumps and no-draw weekend design are sound and ready to price. The rail detail needs one clarifying line, but a red note already states the critical height. Few professionals would be this thorough. | The collector count, gas savings, spacing, pumps and tanks are right and traceable, and the hot-weekend problem is properly solved. The rail detail needs correcting, but a red note beside it already states the height limit. | Everything requested is there and can be priced, and the sizing is sound. The rail detail needs correcting before building, but a red note already gives the right height limit. Most professionals would leave more to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design follows the plant's log, the engineer's roof limits and the stock list. The faults found are small and change no part, size, price or standoff position, so Carlos can price it and forward the layout.
- **Nothing** (counts). The design follows the customer's water log, roof limits and stock list, and the drawings and calculations agree. The known slips are small and change no part, size or price, so the contractor can price from it now.
- **Nothing**. The collector count, gas saving, roof layout and equipment follow the plant's log, the structural limits and the office rules. The known slips change no part, size or position, so the contractor can price from it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The work says the solar expansion tank can take 29 gallons and would read about 56 psi after a boil-off. It ignores 3.4 gallons already in the tank when cold. The right figures are about 27 gallons and 58 to 59 psi; the tank is still big enough. *(fact or figure)*
2. The list of drinking-water parts to confirm as lead-free names the flow meter, check valve and gauges. It leaves out the mixing valve, which carries all the preheated water, and the tank relief valves, though the stock list does not call those lead-free either. *(missing)*
3. The calculation summary gives 2.99 ft/s as the highest solar loop velocity, but it reads only one pipe size. The highest is 3.03 ft/s, in the 1-inch pipe serving two rows. Both are well under the 4 ft/s limit. *(fact or figure)*
4. The printed roof layout sheet has no north arrow, only a small footnote that plan north is true north. The contractor's base plan has an arrow, and a roof plan for south-facing collectors should show one. *(layout or craft)*

The verdict: A sound, complete design: collector count, gas savings, roof layout, pump, tanks and pressures all follow from the plant's log and the site limits. The only faults are small slips in secondary figures and notes, and none changes a part or a safety margin.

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
| What it does best | Sizes everything from the plant's real water log and fits the roof, height, headroom and shelf-stock limits, with each check shown. | It sizes everything from the plant's real 2025 log and meets every roof, room and stock limit, with live calculations that match the drawings. | It sizes the whole system from the plant's own log, meets every roof and room limit, and warns about the tight spots. |
| What holds it back | Small slips remain, such as a slightly overstated expansion tank margin, an incomplete lead-free list and no north arrow on the printed roof plan. | Small slips remain: expansion tank spare room is slightly overstated, the lead-free check list is incomplete, and the roof sheet lacks a north arrow. | Small slips remain: expansion tank margin slightly overstated, mixing valve missing from the lead-free check, and no north arrow on the printed roof sheet. |
| Why this grade | The contractor can price and lay out the job from this. It handles the meter swap, tight roof height, tank access and hot weekends correctly, and warns about real risks. The slips change no equipment or safety outcome. | The contractor can price and lay out the job from this. The design respects the engineer's roof limits, handles hot idle weekends, and flags tight height and tank clearance. The few errors change no equipment choice. | Everything requested is there and usable for pricing and the structural engineer. The sizing holds up, traps in the files were caught, and the few slips change no equipment or safety decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load: rebuilt monthly use from Pedro's log, including the Sept 10 meter swap and the missed May 14 reading. Got 370,360 gal, matching every month.
- Output: recalculated efficiency, delivered heat and savings independently. Got 1,574.7 therms. July sets 15.57 collectors, so 3 banks of 5 is right.
- Copied data: log, stock counts, pipe tables, pump curves and climate table compared cell by cell with inputs. No differences.
- Roof: Dec 21 shading pitch 243.6 in against 246 in used, height 71.5 in, drift strip, hatch, EF-1, vents and bay limits all check.
- Dead load: 5,501 lb over 1,699 ft² is 3.24 psf. Standoffs stay under 300 lb even with point loads at the frame feet.
- DXF: every contractor entity is unchanged and the new work is on ST- layers. All 48 standoffs fall on joists, and dimensions match measured geometry.
- Solar loop: 11.7 gpm, pipe sizes, 26.8 ft head and SP-36 check against the desk notes.
- Pressure: 33 psi fill, 30 psi precharge, 100 psi relief, 17.7 gal acceptance and SX-53 check against the desk notes.
- Storage side: two ST-500, tip-up 106.5 in, DW-100 at 88,200 Btu/h, BP-17, PX-80 and MV-125 all check.
- Weekend: July 197.6 °F and August 197.7 °F, so night cooling on is right.
- ST-2: valve order, buffer and tank tee, relief path, bypass, recirc tie-in and schedule quantities traced. No shutoff between array, relief and tank.
- Brief: two-sheet 11x17 PDF, DXF and workbook with therms at the top are all present.

Inspector 2:

- Recounted the 2025 log across the September 10 meter swap: 370,360 gal. Matches.
- Reworked July efficiency, output per collector and collector count: 15.57 usable, so 3 banks of 5 = 15. Matches.
- Checked annual gas saved at 80% heater efficiency: 1,575 therms, 46% of the metered load. Matches.
- Checked December 21 shading: 17.6° profile angle, 243.6 in pitch needed, 246 in used. OK.
- Checked tilt and height, roof edge, hatch, drift strip, EF-1 and vent clearances against R-1 and the Lockhart letter. All pass.
- Checked roof dead load: 5,501 lb over 1,699 ft² = 3.24 psf, standoffs about 111 lb. Both under the limits.
- Compared the DXF with the contractor's R-1: all 192 original entities and layers unchanged. New work is on ST- layers.
- Measured DXF rows, rails, standoffs, pipe routes and dimensions. They match the workbook and ST-1, and standoffs sit on joists.
- Checked solar loop flow, head (26.8 ft) and SP-36 choice, and storage pump head and BP-17 choice. OK.
- Checked fill 33 psi, precharge 30, relief 100, acceptance 17.7 gal, tank volume 32.0 gal, SX-53. OK by the desk rules.
- Checked storage size, tank tip-up (106.5 in), door, DW-100 duty (88,217 Btu/h), PX-80 and MV-125. OK.
- Checked the July weekend temperature: 197.6 °F, with night cooling on and shown on the schematic. OK.
- Traced ST-2 flow paths, check valves, relief and expansion location, bypass and recirc tie-in. No isolating valve between array, RV-1 and ET-1.
- Compared equipment schedule quantities with the workbook and the January 5 stock count. All match and all are in stock.
- Checked drawing scales, title blocks and legibility at 300 dpi. OK.
- Checked the Summary sheet's cell links. One points to the wrong row (velocity).

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The design, sizing, bill of materials and layout are usable as they stand. The tank remains adequate and velocities are under limit; only the potable lead-free list and the missing north arrow need correcting, neither changing the design.
  - Add the 1-1/4-inch mixing valve (MV-1) and the two tank relief valves (TP-1, TP-2) to the lead-free confirmation list in the message, parts sheet and ST-2 note. (10 minutes)
  - Add a north arrow to the printed ST-1 roof layout and its PDF plot; the base plan already has one. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 20 minutes**. The unflagged parts contact drinking water and need the same compliance check as the other unidentified components. The other confirmed errors do not change the design decisions.
  - Add the mixing valve and tank relief valves to the drinking-water lead-free checks in the message, drawing and parts list. (20 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Load from the log: 2025 use is about 370,400 gal, adding the old meter's final reading to the new meter in September and applying the x10 register. July is the lowest load: 24,980 gal, 806 gal/day over 31 days, cold feed 63 °F, about 517,000 Btu/day.
   - The work **agrees**
2. Collector count: 15 HP-30 in 3 banks of 5 in series. July delivers about 33,200 Btu/day per collector at 45° tilt (efficiency 0.622), so load / output = 15.6; next tightest is August at 16.6. The series limit is 150 tubes (5 collectors) and banks must be equal.
   - The work **agrees**
3. Tilt 45° facing true south on HP-FR45 frames. Design notes need 45° or steeper, and at 60° the top is about 83 in above the membrane, over the 72 in limit. At 45° it is about 71.5 in with 12 in clearance.
   - The work **agrees**
4. Row spacing: December 21 at 10:00 and 2:00 gives altitude 15.6°, azimuth 28.4°, profile angle 17.6° (tangent 0.317). Clear gap at least about 14.7 to 15.6 ft, pitch about 19.4 to 20.3 ft depending on whether header depth is counted. Three 37'-2.5" rows fit between Grids 2 and 4, at least 6 ft north of Grid D, clear of EF-1 and the hatch and 12 ft off Grid A. Minimum 8 standoffs per rail, 16 per row, 48 total on the 5 ft joists (more is acceptable).
   - The work **agrees**
5. Annual result: about 126 million Btu delivered against 273 million Btu load, solar fraction about 46%, gas saved about 1,575 therms/yr at 80% heater efficiency. Monthly solar fraction runs from about 19% in December to 96% in July.
   - The work **agrees**
6. Solar loop: 4 gpm per bank (150 tubes x 0.1 L/min), 12 gpm total. 1-1/4 in mains (3.1 ft/s; 1 in would be 4.7 ft/s, over the 4 ft/s limit) and 3/4 in bank branches. Head with 10% added is about 28 to 33 ft depending on roof routing, so pump SP-36 (36 ft at 12 gpm).
   - The work **agrees**
7. Pressures and solar expansion: cold fill about 33 psi, relief 100 psi (RV-100S, below the 116 psi collector rating), Pmax 90 psi. Acceptance covers all collector and roof pipe volume, about 19 to 25 gal, giving 35 to 46 gal required, so SX-53 with SB-9 buffer vessel.
   - The work **differs, and the work is right**: Acceptance is 17.7 gal, tank need 32 gal, correct for its drawn pipe route. Same SX-53, SB-9 and pressures.
8. Storage side: 457 ft² aperture x 2.0 = 914 gal minimum, so two ST-500 (larger tanks do not fit the 4'-6" door or 9'-2" headroom). DW-100 double wall exchanger for an 88,000 Btu/h peak. BP-17 storage pump. PX-80 potable expansion tank (59 gal required). MV-125 mixing valve for 24 gpm at 140 °F. July weekend tank check reaches about 198 °F, over the 180 °F limit, so night cooling is turned on and the loop is built for stagnation.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
