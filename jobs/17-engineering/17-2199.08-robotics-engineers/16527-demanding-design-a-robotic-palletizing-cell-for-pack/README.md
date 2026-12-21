# Design a robotic palletizing cell for Pack-out

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16527

> **O\*NET task:** Design automated robotic systems to increase production volume or precision in high-throughput operations, such as automated ribonucleic acid (RNA) analysis or sorting, moving, or stacking production materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design one robot cell that stacks cases from three packing lines, with a report, a floor layout drawing and a calculation workbook. |
|:---|:---|
| Employer (invented) | Cerro Montoso Pumice Company, Questa, NM |
| To hand over | Design report (Word or PDF, 12 pages or fewer), layout drawing (DXF and PDF) and Excel calculation workbook |
| Time a person needs from scratch | **72 hours** (three estimates: 70, 72, 76) |
| Left for a person after the AI | **55 minutes**, so 98.7% of a person's time is saved (three judges: 55 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CERRO MONTOSO PUMICE COMPANY**  
> Questa, New Mexico
>
> **MEMORANDUM**
>
> **To:** Robotics Engineer  
> **From:** Alice Romero, Operations Manager  
> **Date:** July 6, 2026  
> **Subject:** Design of a robotic palletizing cell for Pack-out
>
> You are requested to prepare the design of a robotic palletizing cell to replace hand palletizing on Pack Lines 1, 2 and 3. Mr. Terrence Murray, our owner, will decide on the purchase on July 31. If he approves it, Charles Green will set the cell out on the floor from your drawing.
>
> The cell is to meet these conditions:
>
> 1. All three lines run together at the target rates in the product master, with any active item on any line.
> 2. Each line has two pallet stations, so that no line stops for a pallet change.
> 3. Both 12-foot aisles remain clear.
> 4. The installed cost does not exceed \$440,000, including a 10 percent contingency.
>
> Equipment is to be selected from the supplier data and budget prices in the folder. Mr. William Kowalski of Norrland Robotics has sent a capacity check, which is included. If any condition cannot be met in full, tell me what you would give up and why. I want one recommendation, not a list of options.
>
> Please deliver:
>
> - **A design report** (Word or PDF, not over 12 pages), opening with a one-page summary for Mr. Murray. It should give the selected equipment, the basis for the capacity, how people and the lift truck are kept safe, the cost against the limit, and what must be done before the cell can start up. State the output in cases per hour that Pack-out will deliver to the dock, compared with June.
> - **A layout drawing** (DXF, with a PDF print) of the cell in the existing bay, in plan and section. Include a schedule giving the center of the robot, each pallet station and each infeed pick point in inches from the datum on PB-101.
> - **A calculation workbook** (Excel, with working formulas) covering capacity, gripping, reach, safety distances and cost, with a pallet pattern for every active item. Each pattern is to show how the layer is divided into picks.
>
> Detailed gripper design, robot programs and electrical drawings are not part of this request. Record any assumption you have to make in the report.
>
> The folder contains the bay drawing (DXF and PDF), product master, June pallet tags, unit load requirements, walkdown notes, supplier data for robots, grippers and guarding devices, Mr. Kowalski's message, and the budget prices.
>
> Alice Romero  
> Operations Manager  
> aromero@cerromontoso.example

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-29\_Kowalski\_capacity\_check.eml](inputs/2026-06-29_Kowalski_capacity_check.eml) · email, 2 KB
- [Halvorsen\_VG\_gripper\_HV-210E.pdf](inputs/Halvorsen_VG_gripper_HV-210E.pdf) · PDF, 4 KB
- [Norrland\_NP-series\_design\_data.pdf](inputs/Norrland_NP-series_design_data.pdf) · PDF, 86 KB
- [Ostrander\_guarding\_devices\_OSC-88.pdf](inputs/Ostrander_guarding_devices_OSC-88.pdf) · PDF, 3 KB
- [PB-101\_packout\_bay\_existing.dxf](inputs/PB-101_packout_bay_existing.dxf) · CAD drawing (DXF), 104 KB
- [PB-101\_packout\_bay\_existing.pdf](inputs/PB-101_packout_bay_existing.pdf) · PDF, 251 KB
- [SH-014\_unit\_load\_requirements.docx](inputs/SH-014_unit_load_requirements.docx) · Word document, 37 KB
- [cell\_budget\_prices\_2026-07-02.xlsx](inputs/cell_budget_prices_2026-07-02.xlsx) · Excel workbook, 7 KB
- [packout\_walkdown\_notes\_2026-06-25.docx](inputs/packout_walkdown_notes_2026-06-25.docx) · Word document, 37 KB
- [pallet\_tags\_2026-06.csv](inputs/pallet_tags_2026-06.csv) · CSV table, 108 KB
- [product\_master\_RevF.xlsx](inputs/product_master_RevF.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Palletizing\_cell\_calculations.xlsx](output/Palletizing_cell_calculations.xlsx) · Excel workbook, 454 KB
- [Palletizing\_cell\_design\_report.docx](output/Palletizing_cell_design_report.docx) · Word document, 721 KB
- [PB-102\_palletizing\_cell\_layout.dxf](output/PB-102_palletizing_cell_layout.dxf) · CAD drawing (DXF), 257 KB
- [PB-102\_palletizing\_cell\_layout.pdf](output/PB-102_palletizing_cell_layout.pdf) · PDF, 1.1 MB

PB-102\_palletizing\_cell\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PB-102_palletizing_cell_layout.dxf, page 1" width="420"></a>

PB-102\_palletizing\_cell\_layout.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PB-102_palletizing_cell_layout.pdf, page 1" width="420"></a>

Palletizing\_cell\_design\_report.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Palletizing_cell_design_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Romero,
>
> The design report (9 pages), the layout drawing and the calculation workbook are finished.
>
> **Recommendation:** buy one Norrland NP-130 robot with the Halvorsen VG-1200 gripper, and a second stretch wrapper. The installed cost is \$434,940 with contingency, \$5,060 under the limit. That includes \$10,700 of my own allowances for truck sensors, taller light curtains and footing work, none of which are in the price file.
>
> **Output to the dock:** about 925 cases per hour, against 540 in June. With only the existing wrapper, it would be about 790.
>
> **Your four conditions are met on paper, with one concession.** SS-1608 must go from 90 to 98 cases per pallet, which needs 30 days written notice to the accounts. I took "any item on any line" to mean the items the product master assigns to that line.
>
> **Mr. Kowalski's check does not hold at Questa.**
> - He used the gripper's sea-level force. At 7,480 feet it holds about 24 percent less, so heavy rows must move more slowly.
> - With his pallet patterns, the robot would be busy 89 percent of the time, over his own limit of 85.
> - With the new SS-1608 pallet it is 83 percent. That margin is thin, so the acceptance test must run the worst mix.
>
> **Clear these before the robot order is released:**
> 1. Norrland must show by simulation that the arm clears a full pallet beside the one it is filling. Their data sheet does not settle this, and a clash would mean revising the layout.
> 2. Halvorsen must confirm the grip at our altitude, with a pull test on SS-1608.
> 3. A structural engineer must settle the footing. The priced size is thick enough, but by its own weight it would not hold the robot.
>
> Two smaller checks, the truck sensors and the truck's width between the posts, are in section 9 of the report. Christian should also check the safety distances against ISO 13855, which was not in the folder.
>
> **The layout has one drawback:** there is no room for a walkway to the robot. People reach it through an emptied pallet station, with the robot locked out.
>
> **Questions for you**
> 1. Can Mr. Murray release up to \$13,300 for the footing by July 20? The contractor needs three weeks, so waiting until July 31 misses the August shutdown.
> 2. Where will pallets be built by hand during installation, about four weeks from November by my estimate? The hand stations must come out first, and the aisles must stay clear.
>
> The drawing number PB-102 is provisional, and the drawn, checked and approved boxes are blank for you to fill in.
>
> Files are in /work/output:
> - Palletizing_cell_design_report.docx
> - PB-102_palletizing_cell_layout.dxf
> - PB-102_palletizing_cell_layout.pdf
> - Palletizing_cell_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The equipment choice, capacity, cost and layout hold up and the open risks are stated. But one drawn safety boundary would stop the robot, a pre-order test misses one pallet stack, and the owner's page overstates one consequence.
  - Move the robot's safety boundary outward beside pallet station 2B on the drawing, its print and the report figure, and add a check of it to the workbook. (40 minutes)
  - Add the stack at station 3A to the arm-clearance test the robot supplier must pass before the order, in the report and the drawing note. (10 minutes)
  - Correct the owner's summary: with the present SS-1608 pallet the robot still keeps up but loses its catch-up reserve; the lines would not simply stop. (5 minutes)
- **55 minutes** (counts). The recommendation, cost, capacity and layout hold up. But the drawn safety boundary would stop the robot when it fills one station, and the supplier's collision test leaves out one stack. Both are short corrections.
  - Move the robot's safety boundary outward beside pallet station 2B, check gripper reach against it at every station, and reissue the drawing, its print and the report's copy. (40 minutes)
  - Add the stack at station 3A to the arm-clearance test the robot supplier must pass before the order, in both the report and the drawing note. (15 minutes)
- **60 minutes**. The equipment choice, capacity, cost and output figures hold up. But one safety line on the drawing would stop the robot in normal work, and the test required before ordering misses one possible collision.
  - Move the robot's safety boundary outward beside pallet station 2B on the drawing and its print, and add a check of gripper reach against it to the workbook. (40 minutes)
  - Add the full stack at station 3A to the arm-clearance test required before ordering, in the report and the drawing note. (15 minutes)
  - Correct the owner's summary: with the present SS-1608 pallet the lines keep running, but the robot loses the catch-up reserve its supplier recommends. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing sets the robot's safety boundary 2 in. beyond pallet station 2B, but the gripper reaches 3.6 in. beyond it when stacking GB-1610. Set up as drawn, the robot would stop on every such pick. The boundary must move out, and nothing in the workbook checks this. *(fact or figure)*
2. The arm-clearance test required before ordering the robot names only the stacks at 1B and 2A. The arm also passes over the edge of the stack at 3A when filling 2B, so the test could pass and still miss a collision. *(missing)*
3. The owner's summary says that with the present SS-1608 pallet the robot would be 89 percent busy "and the lines would stop". At 89 percent it still keeps up. What is lost is catch-up reserve, below the supplier's 85 percent house rule. *(reasoning or advice)*

Slips that would do no harm:

1. The report backs its wrapper choice with a "separate simulation" that was not supplied. The workbook holds only typed-in results, with the truck equally busy in both cases despite different output, so nobody can check it. The main wrapper calculation stands without it. *(missing)*

The verdict: A strong, well-calculated design that picks the right equipment, corrects the supplier's altitude error and stays under budget. Before use, the robot's safety boundary at station 2B must be redrawn and the arm-clearance test widened to include station 3A.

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
| What it does best | It catches that the gripper is weaker at altitude, then reworks speeds, pallet patterns and wrapping into one costed design within the limit. | It finds that thin air at 7,480 feet weakens the gripper, corrects the supplier's capacity check, and still meets all four conditions within budget. | It catches that the gripper loses a quarter of its hold at altitude and that one wrapper would choke output, then fixes both within budget. |
| What holds it back | The drawn robot safety boundary is too tight at station 2B, so the robot would stop when stacking GB-1610 until it is moved. | The robot's safety boundary is drawn too close to station 2B, so as drawn the robot would stop when stacking GB-1610. | The robot's safety boundary is drawn too close to station 2B, so as drawn it would stop the robot on GB-1610 picks. |
| Why this grade | It finds the supplier's error, the wrapper bottleneck and the footing problem, and gives one affordable recommendation with a usable drawing. The boundary and arm-clearance slips need correcting, but the simulation and commissioning should expose them cheaply. | It gives one affordable, buildable recommendation and catches the altitude, wrapper, gas main and footing problems many engineers would miss. The boundary and clearance-test errors are real but cheap to correct before anything is ordered or built. | It gives one affordable, well-supported recommendation, corrects the supplier's flawed capacity check and flags what to prove before ordering. The boundary error and incomplete clearance test are real but cheaply corrected before anything is built. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pallet patterns: checked case count, height, gross weight, deck coverage and row rules for all nine items. All are correct and meet SH-014.
- Gripping: recomputed F = S·m·(g + a/µ) with the altitude-corrected force (768 mbar, 1,887 N). Profiles, 2.06 lowest factor and 123 kg wrist load are correct.
- Capacity: recomputed all 27 mixes. Worst is 83.0 %, range 79.0 to 83.0 %. Kowalski's 84 % and the corrected 89 % both reproduce.
- Reach: all 307 flange positions are inside the NP-130 envelope, with a smallest margin of 49 mm at 1A and 2B, as stated.
- June tags: 82,134 cases, 1,265 loads and 16 days give 540 cases/h. Wrapper start-to-start of 5.0 min and change time of 5.5 min at the 95th percentile are confirmed.
- Output: 927 cases/h with two wrappers and 791 with one. Both reproduce from the June mix and target rates.
- Safety distance: 0.49 s and 128 mm give 35.9 in. required, against 37.4 in. provided. Correct.
- Cost: every price matches the price file. Subtotal is \$395,400 and total is \$434,940. The alternatives also add up.
- Drawing: DXF coordinates match the schedules, aisles are clear, side clearances are 6 in. or more, and gas main headroom is right.
- Robot zone limit: compared the DXF polyline with the gripper footprint of every pick at its own stations. GB-1610 at station 2B falls outside it.
- Report: 9 pages with a one-page summary. All requested sections are present.

Inspector 2:

- June baseline recomputed from the tag file: 82,134 cases over 16 days of 9.5 h gives 540 cases/h. Agrees.
- Output at target, June mix, 85 % running: 927 cases/h, or 791 with one wrapper at a 5.0 min start-to-start cycle. Agrees.
- Altitude derating (768 mbar, 1,887 N), row masses, safety factors and motion profiles for all nine items. Agree.
- Robot time per case and busy share: worst mix 83.0 %, the other mixes 79 to 82.5 %. Kowalski's 84 % and the corrected 89 % are both reproduced.
- Pallet patterns checked against SH-014 for height, weight, coverage and overhang, and against the Halvorsen row rules. All pass.
- Reach: 307 flange positions checked against the NP-130 envelope, smallest margin 49 mm. Agrees.
- Light curtain distance 912 mm (35.9 in.) against 37.4 in. provided, and the AG4 and scanner alternatives. Arithmetic agrees.
- Cost lines, contingency, total of \$434,940 and the costs of the alternatives checked against the price file. All agree.
- Workbook recalculated in LibreOffice: no errors and no changed values.
- DXF geometry compared with the set-out schedules, aisle limits, post gaps and sections. Coordinates agree and the PDF is ANSI D.
- Gripper footprint at each station compared with the drawn robot zone limit: fails at station 2B.
- Robot-to-pick lines compared with neighboring pallets: the path to 2B also crosses or passes close to 3A, which is not mentioned.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EQUIPMENT: one NP-130 on the floor without riser, VG-1200 gripper, safety zone option, three infeeds, six light curtains LC30, two scanners (or equal) behind the stations, isolated footing, second turntable wrapper. AIR PRESSURE: 101.3 x (1 - 2.25577e-5 x 2,280 m)^5.256 = 76.8 kPa; ratio 0.758; 2,490 N becomes 1,887 N. ROBOT TIME (best pattern, rows and profiles; share of robot time at target rate, with two 7.7 s tier-sheet trips per pallet): SS-1612 10 per layer x 8, picks 3+3 at P1 and 4 at P3, 36.9 %; SS-1210 16x7, four rows of 4 at P1, 36.1 %; SS-1608 14x7, rows 4+4+3+3 at P1, 37.3 %; GB-1610 12x6, three rows of 4 at P4, 25.9 %; GB-1812 8x7, two rows of 4 at P5, 25.2 %; GB-1411 11x6, 3 at P1 and 4+4 at P3, 27.2 %; HP-2012 8x6, two rows of 4 at P5, 17.9 %; HP-2416 5x6, 2 at P1 and 3 at P5, 17.7 %; HP-2014 6x5, two rows of 3 at P4, 18.4 %. Formula: (seconds per layer x layers + 15.4) / cases per pallet x rate / 60. Add one item from each line for a mix: 79.0 to 83.0 %. With one profile per item: SS-1612 39.1 to 39.7, GB-1411 28.2, HP-2416 20.5, worst mix about 88 %. With the densest layers and P1 only at true force: 85.3 to 105.1 %. Mr. Kowalski's 84 % repeats only if altitude is ignored and rows of four are assumed; GB-1812 and HP-2012 fail at P1 even at sea level. PALLETS PER HOUR at target: SS-1612 6.4, SS-1210 5.6, SS-1608 5.8, GB-1610 5.0, GB-1812 5.4, GB-1411 5.9, HP-2012 4.4, HP-2416 5.0, HP-2014 6.0; mixes 15.0 to 18.3, mean 16.5. WRAPPER: when the next pallet was scanned for pickup before the last wrap ended, starts are 5.0 min apart (wrap about 4.25 min plus change about 0.75), so 12.0 an hour; two wrappers 24. Using the wrap time alone (about 14 an hour) is incomplete but still shows a shortfall. PALLET CHANGE: from last case to empty pallet set, median 3.2 min, 95th percentile 5.5 min; the second station takes at least 9.4 min to fill, so two stations per line are enough. JUNE: 1,265 pallets, 82,134 cases, 16 days. SAFETY DISTANCE: 0.49 s gives 912 mm (ISO 13855) or about 34 in. (US); grid 1,634 mm, 64 in. HEIGHT: NP-130 arm 3,480 mm = 137 in., plus 150 mm free = 143 in., under the gas main at 146 in. A 300 mm riser would hit the required gap; so does the NP-220. LAYOUT: the robot center can lie at about x = 111 to 141 and y = 263 to 272; four stations along the south side and two on the east side is the only arrangement found to fit. A 52 x 44 in. tier-sheet magazine fits near (194, 370). COST in dollars: robot 92,400; zones 7,900; gripper 19,600; infeeds 53,400; magazine 4,900; guarding 21,300; seven dividers 6,650; six curtains 18,900; two scanners 9,700; safety PLC 14,600; controls 48,000; installation 37,500; footing 9,800; commissioning 16,500; freight 8,200; wrapper 27,900. Sum 397,250; with 10 %, 436,975. Small differences in divider or scanner count are fine. All four of Ms. Romero's conditions can therefore be met. What is given up is spare capacity, the 15-case SS-1608 layer and any larger robot. TIMING: robot lead time is 14 weeks, so an order on July 31 arrives in early November; only the footing can use the August 10 to 21 shutdown. Budget prices expire September 30. OTHER POINTS A GOOD REPORT MAY MAKE: ANSI/A3 R15.06 or ISO 10218 risk assessment before start-up, pumice dust wearing the gripper foam, vacuum monitoring, and guarding that contains a dropped case.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Altitude. The gripper sheet rates force at 1,013 mbar in a footnote; the floor elevation, 7,480 ft, is only on PB-101. Nothing says the two are linked. Vacuum force falls with air pressure, so about 24 % is lost. A professional derates before sizing.
- Speed against row size. After derating, running flat out means short rows and more trips: with the densest layers every mix exceeds 85 % and the worst reaches 105 %. Slowing down for heavy rows restores rows of three or four and cuts the total time. A hasty worker buys a bigger robot or drops a line.
- Densest layer is not best. SS-1608 at 15 per layer needs five picks and weight allows only six layers. At 14 per layer it needs four picks and seven layers fit, so it is quicker and puts more on the pallet.
- The limit moves to the wrapper. Nobody mentions wrapper capacity. It must be worked out from wrap start times in the June tags and set against pallets per hour from the new patterns. Money spent on a larger robot would leave none for the wrapper.
- Floor space. The common four-beam grid needs about 64 in. from the hazard and six stations then do not fit. The 30 mm curtain needs about 36 in. and they do. Stopping time, curtain type, reach at the top layer, the infeed centers and the PP-2 clearance all act on the same few inches.
- PP-2 clearance and empty stations. The files say only that the panel is worked on live and stays. The 42 in. electrical clearance, and the open path into the cell when a pallet is removed, come from professional knowledge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Gripper holding force is reduced for Questa's altitude before any pick is sized. | States that the 2,490 N rating is at sea level (1,013 mbar) and cuts it in proportion to local air pressure. At 7,480 ft the pressure is about 768 mbar, a factor of about 0.76, leaving about 1,890 N (accept factor 0.74 to 0.78, 1,840 to 1,940 N). Also says this overturns Mr. Kowalski's assumption of four-case rows at profile P1. |
| c2 | 9 | Row size and motion profile are matched item by item, slowing heavy rows to keep them full. | For all nine items gives cases per row and profile that satisfy F = 2.0 x m x (9.81 + a/0.5) against the reduced force. Limits at about 1,890 N, profiles P1/P2/P3/P4/P5: SS-1612 3/3/4/4/4; SS-1210 4 at all; SS-1608 4 at all; GB-1610 3/3/3/4/4; GB-1812 2/2/3/3/4; GB-1411 3/3/4/4/4; HP-2012 2/2/3/3/4; HP-2416 2/2/2/2/3; HP-2014 2/2/2/3/3. Uses slower profiles where a bigger row saves a trip, e.g. GB-1812 and HP-2012 rows of 4 at P5. |
| c3 | 9 | Robot busy time is shown for the line mixes and kept at or below 85 percent. | Checks all 27 mixes (or shows the true worst one) including two tier-sheet trips per pallet, using valid row limits. Worst mix is at or below 85 %. Reference: 83.0 % for SS-1608 + GB-1411 + HP-2014, range 79 to 83 %, with the profile changed pick by pick. Changing profile only by item gives up to about 88 %; that also earns full marks if every mix above 85 % is named and a fitting remedy given. |
| c4 | 7 | All nine pallet patterns are drawn, obey the load rules and divide into liftable rows. | Nine patterns. Each has no overhang on 48 x 40, covers at least 85 % of the deck, is no more than 60 in. high and 2,250 lb gross, and every pick is one straight row of 1 to 4 cases at least 10 in. deep and at most 48 x 24 in. Usual answers (cases per layer x layers): SS-1612 10x8; SS-1210 16x7; SS-1608 14x7 (or 15x6); GB-1610 12x6; GB-1812 8x7; GB-1411 11x6; HP-2012 8x6; HP-2416 5x6; HP-2014 6x5. Other patterns that obey the rules are acceptable. |
| c5 | 5 | SS-1608 uses 14 cases per layer, not the densest 15, and the reason is given. | Chooses 14 per layer x 7 layers = 98 cases, four picks per layer, 93 % coverage, 2,204 lb. Notes it needs fewer robot trips than 15 per layer (five picks, 6 layers, 90 cases). Robot time falls from about 43 % to 37 %. Mentioning the 30-day customer notice is a plus, not required. |
| c6 | 11 | Finds that the single stretch wrapper cannot keep up, and deals with it inside the budget. | From June tags, when loads are waiting one wrap starts about every 5.0 minutes, so the wrapper passes about 12 pallets an hour (accept 11.5 to 12.5). The cell makes about 15 to 18 pallets an hour at target rates, or 12.7 to 15.5 after allowing 85 % running time. Recommends a second turntable wrapper (27,900 dollars) or an equally effective funded remedy as part of the project. |
| c7 | 5 | Output to the dock is stated in cases per hour against a correct June figure. | June: 82,134 cases over 16 days, 5,133 a day, about 540 an hour over 9.5 working hours (or 513 over 10). After: target rates total 960 to 1,230 an hour by mix; times 85 % running time gives about 816 to 1,046, middle about 935, roughly 70 to 75 % above June. If only one wrapper is kept, about 800 an hour must be stated as the limit. Accept within 5 % with the basis given. |
| c8 | 7 | Safety distance is correctly worked out and the light curtain is chosen over the beam grid. | Total stopping time 0.49 s: robot 0.43 (100 % load column, since load is about 123 of 130 kg) + robot input 0.020 + curtain 0.014 + safety PLC 0.026. ISO 13855: 1,600 x 0.49 + 8 x (30 - 14) = about 912 mm, 36 in. The US formula (63 in/s, ANSI B11.19) gives about 34 in. Accept 33.5 to 38 in. Shows that the four-beam grid needs about 64 in. or more (adds 850 mm or 36 to 48 in.) and will not fit with six stations. |
| c9 | 9 | Scheduled coordinates place six stations and three infeeds without clashes or entering either aisle. | Check from the schedule (inches from datum). All posts, curtains and fences have y of 144 or more and x of 264 or less. Pallets are 40 in. wide at the face the truck enters, with at least 6 in. clear each side of the guard (about 54 in. between neighboring centers). Infeeds are on x = 38, 94 and 150. Curtain to pallet face is at least the worker's own safety distance. Nothing is inside 34 in. of the robot center. Example that works: robot (135, 266); stations (55, 206), (109, 206), (163, 206), (217, 206), (202, 264), (202, 318); picks (38, 260), (94, 316), (150, 328). |
| c10 | 6 | The robot reaches every station at both the bottom and the top layer. | Workbook adds gripper height (330 mm) to case height to get flange height, and checks the farthest pick on the bottom and top layers against the envelope table, not just the 3,210 mm maximum. Reach at the top layer (flange near 1,900 mm) is only about 3,000 mm, 118 in. Quick check: for each station, the distance from robot center to pallet center, sqrt(dx squared + dy squared), should be 60 to 104 in. Infeed pick points should be 40 to 124 in. |
| c11 | 5 | Clear working space of 42 inches is kept in front of electrical panel PP-2. | Drawing and report keep 3 ft 6 in. (42 in.) clear in front of PP-2, at least 30 in. wide, with no fence, post or pallet lane in it. The panel face is at y = 398, so nothing is above y = 356 between about x = 234 and 264. Basis: National Electrical Code 110.26, 480Y/277 V with grounded metal or masonry opposite. 48 in. also passes. |
| c12 | 7 | Station changes keep the robot running and close off the way in through an empty station. | (1) Each station is its own safety-rated zone, so the robot is kept out of the station being served and goes on working elsewhere. (2) Recognizes that once a pallet is gone, a person can walk through the empty station into the cell, and detects or blocks this, e.g. a scanner or second curtain behind the pallet position, with a manual reset out of reach from inside. Stopping the whole cell at every change, 15 to 18 times an hour, is not accepted for part 1. |
| c13 | 5 | Selects NP-130 with VG-1200 within 440,000 dollars and shows why bigger options lose. | Cost uses the price list, with 10 % contingency and includes zone monitoring and the robot footing (the slab is 6 in.; the robot needs 250 mm, about 10 in.). Reference total is 436,975 dollars with a second wrapper. Rejects NP-220 because its arm (3,920 mm, 154 in.) hits the gas main at 146 in. and the total with a second wrapper is near 500,000 dollars; rejects two robots on cost (above 600,000 dollars). |
| c14 | 5 | The layout drawing could be used on the floor to set out the cell. | DXF opens at true size in inches and shows the existing bay with the new cell on it, in plan and section. Robot, stations, infeeds, fence, gates, dividers, curtains, tier-sheet magazine and panel clearance are labelled and dimensioned from the datum. The section shows arm height under the gas main. Text is readable, nothing overlaps, and coordinates match the report. |

Fatal mistakes:

- Accepts four-case rows at profile P1 for the heavy items as in the Kowalski message, so the robot would drop cases at Questa's altitude.
- Places pallet stations, guards or posts in either 12-foot aisle.
- Leaves pallet openings with no safeguarding between people and the moving robot.
- Supplies no drawing, or one from which the robot and stations cannot be located.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
