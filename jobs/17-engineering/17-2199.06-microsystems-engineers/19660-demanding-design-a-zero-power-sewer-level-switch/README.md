# Design a zero-power sewer level switch

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 19660

> **O\*NET task:** Design sensors or switches that require little or no power to operate for environmental monitoring or industrial metering applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a passive pressure switch that wakes a sewer monitor at pipe-full level, explain why the last version gave false alarms, and supply the calculations. |
|:---|:---|
| Employer (invented) | Jones Falls Instrument Company, Baltimore, MD |
| To hand over | PDF design report (ten pages at most) and Excel calculation workbook |
| Time a person needs from scratch | **48 hours** (three estimates: 45, 48, 50) |
| Left for a person after the AI | **65 minutes**, so 97.7% of a person's time is saved (three judges: 45 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Delgado <jdelgado@jonesfallsinstrument.com>  
> **To:** Duane Espinoza <despinoza@jonesfallsinstrument.com>  
> **Date:** Thursday, April 16, 2026, 11:52 AM  
> **Subject:** SW-100 Rev B, need the design by next Thursday
>
> Duane,
>
> I'm between two calls, so this is short. I need you to design the Rev B level switch. It's the passive MEMS pressure switch that sits low in the sewer and wakes the R3 node when the water gets to the crown of the pipe. Rev A spent the winter at three pilot sites telling us the pipe was full when it wasn't. Russell thinks the contacts are sticking. Harold at Middle Branch wants to know what went wrong and why Rev B will be different, and I'd like to give him a real answer.
>
> Doug's bench results, Russell's notes and the site logs are in the folder, along with the requirement, the Alder Point process guide and data, the housing drawing, Andrea's current budget and the email thread about the run. We get one mask spin this year, so the numbers on the form have to be right.
>
> Please send me two things:
>
> 1. A design report, PDF, ten pages at most. Put everything I need for the Alder Point form on page one: layer option, cavity depth, drawn diaphragm diameter, contact metal, vent yes or no. Add anything we have to change outside the die. After that, tell me what happened to Rev A, how you got to the Rev B design, and how it does against each must in JFI-REQ-0417 with numbers. Include a dimensioned section of the switch as it will be built and installed. I doubt we can have every want on the list. Tell me which ones you are giving up and why.
>
> 2. The calculation workbook, Excel, with live formulas, so Andrea can change an input and see what moves.
>
> Page one also goes to Harold, so he should be able to follow it. The rest is for me, Andrea and Olga.
>
> I need both by end of day Thursday the 23rd. The form is due to Olga on Friday and I want a night to read it. I'm at the Middle Branch site most of next week and won't be picking up, so if something isn't settled in the files, make the call and tell me you made it.
>
> Thanks,  
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-CSOI\_design\_guide\_rev4.2.pdf](inputs/AP-CSOI_design_guide_rev4.2.pdf) · PDF, 7 KB
- [APM\_TN-118\_contact\_options.xlsx](inputs/APM_TN-118_contact_options.xlsx) · Excel workbook, 10 KB
- [APM\_metrology\_extract\_2026-04-09.xlsx](inputs/APM_metrology_extract_2026-04-09.xlsx) · Excel workbook, 12 KB
- [Crawford\_pilot\_site\_notes.docx](inputs/Crawford_pilot_site_notes.docx) · Word document, 37 KB
- [FW\_run\_26-2\_form\_due\_24\_April.eml](inputs/FW_run_26-2_form_due_24_April.eml) · email, 3 KB
- [JFI-D-2208\_switch\_housing\_and\_bracket\_revC.pdf](inputs/JFI-D-2208_switch_housing_and_bracket_revC.pdf) · PDF, 5 KB
- [JFI-REQ-0417\_issue\_B.docx](inputs/JFI-REQ-0417_issue_B.docx) · Word document, 37 KB
- [R3\_node\_current\_budget\_rev7.xlsx](inputs/R3_node_current_budget_rev7.xlsx) · Excel workbook, 7 KB
- [SW-100\_RevA\_bench\_results.xlsx](inputs/SW-100_RevA_bench_results.xlsx) · Excel workbook, 12 KB
- [site\_HB-112\_2025-11-10\_2026-03-29.csv](inputs/site_HB-112_2025-11-10_2026-03-29.csv) · CSV table, 459 KB
- [site\_HB-127\_2025-11-10\_2026-03-29.csv](inputs/site_HB-127_2025-11-10_2026-03-29.csv) · CSV table, 459 KB
- [site\_HB-140\_2025-11-10\_2026-03-29.csv](inputs/site_HB-140_2025-11-10_2026-03-29.csv) · CSV table, 459 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SW-100\_RevB\_calculations.xlsx](output/SW-100_RevB_calculations.xlsx) · Excel workbook, 4.5 MB
- [SW-100\_RevB\_design\_report.pdf](output/SW-100_RevB_design_report.pdf) · PDF, 2.4 MB

SW-100\_RevB\_design\_report.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SW-100_RevB_design_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SW-100_RevB_design_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Joan,
>
> The design report (8 pages) and the calculation workbook are ready. Rev B meets six of the seven musts by calculation. M-6, the certificate, is my assumption until Andrea checks it.
>
> **For the form:** SOI25 on lot L2611, 3.5 µm cavity, 3540 µm drawn diaphragm, AuNi5 contacts, vent yes. Via and cavity positions are on page one. Please tell Olga AuNi5 in writing, because she enters gold if she hears nothing. If she moves us off L2611, stop: the diameter has to be worked out again.
>
> **What went wrong with Rev A:** It was mostly not the contacts. We sealed room-temperature air in the housing, the sewer cooled it, and the weather moved the pressure outside. The switch read the difference as water, 280 mm on average. That explanation matches the logged switch state on more than 99.6 % of readings at all three sites.
> - **Contacts:** Russell is right that they stick, and it gets worse with each flood. With perfect contacts, though, the switches would still have read full 83 to 95 % of the winter.
> - **Chip:** It also closed 67 to 92 mm early.
>
> **Outside the die:**
> - A vent tube runs from the housing cap to just under the rim, not into the node box.
> - Each housing carries a lasered slot setting.
> - The pull-up goes from 100 kΩ to 1.8 MΩ.
> - The leak check is done with the port open, after the closing pressure is read.
>
> **Wants given up:** the sealed housing (the two-core cable stays), one setting for every switch, and gold contacts.
>
> **Calls I made that you should know about:**
> 1. **Alarm level is tight.** Worst case is ±14.2 mm against ±15, and that leaves out fast water moving past the port, which nothing in the files measures. Please ask Harold to keep the ultrasonic heads in past June, until Rev B has seen a few storms.
> 2. **Certificate.** It isn't in the folder. I assumed the bigger resistor and an outside air tube don't reopen it. Andrea should check before boards are ordered.
> 3. **Sewer gas.** Alder Point has no AuNi5 data for hydrogen sulphide. Please ask Olga when you send the form.
> 4. **Die count.** Expect about 200 usable die. That covers September's 60 but not the 400 a year after.
>
> Page one is written so Harold can follow it. Section 6 lists every open item and who has it.
>
> Files are in output/:
> - SW-100_RevB_design_report.pdf
> - SW-100_RevB_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The order form values, diagnosis and design are sound and can go ahead. But the setting formula conflicts with how the gauge read earlier switches, and following it could put every switch about 21 mm off.
  - Settle where the test gauge reads zero, then correct or clearly flag the formula for each switch's setting number, its accept limits and the test steps, in report and workbook. (45 minutes)
- **65 minutes** (counts). The chip order values are sound and the failure explanation fits the site records. But the number lasered on each housing may be about 21 mm off, beyond the 15 mm limit, and page one overpromises to the customer.
  - Settle with Bernice where the test gauge reads zero, since past retests contradict the setting formula, then correct or flag the formula and test steps in report and workbook. (35 minutes)
  - On page one, stop promising Harold every alarm would come at exactly 460 mm; say within 15 mm, and give the busiest site's count as roughly 21 to 27. (10 minutes)
  - Move battery capacity, five-year life, radio message charges and gauge accuracy onto the workbook's Inputs sheet and link the formulas, so Andrea can change them. (20 minutes)
- **70 minutes**. The chip order values are sound and the failure explanation is convincing. But the number lasered on each switch rests on an unflagged gauge assumption that could set alarms 21 mm wrong, and page one overpromises to the customer.
  - Settle with Bernice how the test gauge reads, since last month's retests contradict the setting formula; then correct or caveat the formula, reject limits and test steps in both files. (40 minutes)
  - Reword the page-one promise to Harold: last winter's alarm counts assume a perfect switch, so give the busiest site as roughly 21 to 27 calls, within 15 mm of 460. (10 minutes)
  - Move battery capacity, five-year life, radio message charges and gauge accuracy onto the workbook's Inputs sheet and link the formulas, so Andrea can change them. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The setting formula assumes the test gauge reads 0.21 kPa above the pressure on the diaphragm. Rev A retests show no such offset, and the report never flags the conflict. If the gauge reads as before, switches would be set about 21 mm wrong, beyond the 15 mm limit. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says its Inputs sheet holds everything that can be changed. Battery capacity, five-year life, radio message charges and test gauge accuracy are instead typed inside unmarked formulas on other sheets, so Andrea would have to hunt for them. *(layout or craft)*
2. Page one tells Harold that Rev B would have called 1, 11 and 23 times last winter, 'each time with the water at 460 mm'. The replay simply assumes a perfect switch. Within the report's own 14 mm error, the busiest site's count runs from about 21 to 27. *(reasoning or advice)*
3. The report partly blames the 25 November false alarm on high air pressure of 1018.8 hPa. That was about the winter average and below the pressure sealed in the housing. Cooling of the trapped air caused all of the false reading. *(fact or figure)*

The verdict: A strong design: it correctly explains the false alarms and gives sound, well-supported entries for the chip order form. One serious gap: the pressure reference behind each switch's setting number conflicts with earlier test readings, and must be settled before any housing is marked.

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
| What it does best | It proves the sealed housing caused Rev A's false alarms and sizes the new chip from measured lot data, matching all 48 bench parts. | It proves from the site logs that sealed, cooling air caused the false alarms, then derives form entries sized to the actual silicon lot. | It proves from the site logs that cooled, sealed air caused the false alarms, then sizes the chip from measured parts and the actual lot. |
| What holds it back | The setting formula assumes a gauge offset the Rev A retests do not show, and the report never flags that conflict. | The setting formula assumes a 0.21 kPa gauge offset that Rev A tests contradict, so switches could be set about 21 mm wrong. | The setting formula assumes a 0.21 kPa gauge offset that Rev A retests do not show, and the report never flags the conflict. |
| Why this grade | The form values are sound and well backed, the failure is explained convincingly, and open risks are mostly stated. The gauge conflict matters, but it can be fixed in test before installation and does not affect the mask. | The form entries are sound, the failure is explained with evidence, and every requirement gets a number. The gauge conflict is serious but does not affect the mask and can be corrected before September's units are set. | The order-form numbers, which cannot be changed later, are sound and the failure is convincingly explained. The switch-setting formula needs a gauge check before September, but that is fixable. Most engineers would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the trip-pressure model (clamped plate, film stress, measured thickness and depth). It matches the 48 bench parts. The ideal diameter for L2611 at 3.5 um is 3543 um, so 3540 um is right.
- Checked heights and gel head from JFI-D-2208 (port at 88 mm, 22 mm gel). The target of 3.45 kPa across the diaphragm is right.
- Re-ran all three site logs independently. Percent closed, percent over 460 mm, 280 mm average and 625 to 640 mm peak false head, no-stick replay and Rev B closings (1, 11, 23) all agree with the report.
- Checked contact resistance and pull-off against TN-118 for all three metals. 2.5 ohm and 19 mm for AuNi5, and 102 mm for gold, are right.
- Checked loop current, open-line voltage, 2.4 Mohm ceiling, 6.3 Mohm insulation limit and node budget margin. All right.
- Checked layout against guide rules R1 to R6 and the via rules. 3.85 mm maximum, bond frames and via position are right.
- Summed the M-1 budget: 14.2 mm straight sum, 7.0 mm root sum of squares. Right for the items listed.
- Recalculated the workbook in LibreOffice with 11 changed-input cases (metal, layer, thickness, depth, pin height, resistor, vent and stick switches). Results follow the inputs and no error cells appear in the file.
- Compared the pressure reference used for the Rev A pot readings with the one used for the Rev B setting formula. They differ by the gel head, 0.21 kPa or 21 mm.
- Moved the Rev B alarm threshold across its own error band and recounted closings. HB-140 ranges from 21 to 26.
- Viewed every report page. It is 8 pages, page one carries all the form items, and the figures are readable.

Inspector 2:

- Recalculated the trip pressure from scratch (64·D·g/a⁴ with film stress and stretch, L2611 thickness, films and etch bias): 3.46 kPa across the diaphragm and 3540 µm on the 10 µm grid. Agrees with the report.
- Checked the 48 Rev A bench parts against the workbook model: measured/model is 0.998 (A1) and 0.995 (A2), as stated. The bench figures are therefore being treated as pressure across the diaphragm.
- Re-ran all three site logs independently. Closed fractions 84.5/90.1/96.3 %, time over 460 mm 0.4/3.3/17.1 %, false head average about 280 mm and peak 625 to 640 mm on 21 March, Rev B calls 1/11/23. All match.
- Contact metal: interpolated TN-118 for Au, AuNi5 and Ru. Got 0.5/2.5/200 ohm and 102/19/5 mm. All match, and AuNi5 is the only metal that passes both musts.
- Wake loop: 1.8 MΩ gives 0.75 µA and 2.75 V on the open line. The 2.4 MΩ ceiling, 6.3 MΩ insulation limit and 0.38 µA budget margin are all correct.
- M-1 table: the sum of 14.2 mm and RSS of 7.0 mm are correct. The sign of the slot setting agrees with the drawing (up on the scale raises the housing).
- Cell layout: bond frame 0.43/0.63/0.58 mm, via 0.35 mm from the contact, and 0.275 mm clearance in the header hole. All meet guide rules R1 to R6.
- Recalculated the workbook in LibreOffice with nine input sets (metal, layer, thickness, depth, alarm level, vented, no sticking). No errors, outputs move sensibly, and the pasted replay values reproduce.
- Compared the pressure-pot reading rule in section 2.5 with Bernice's 31 March pot retest of A2-03 and A2-07. They disagree by 0.21 kPa, about 21 mm.
- Viewed report pages 1, 2, 3, 5 and 6 as images. Drawings are legible and the dimensions agree with JFI-D-2208.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN: SOI25, 4.0 um cavity, 3700 um drawn diameter (3695 exact, 10 um grid), AuNi5, vent yes, RTV die attach, 1.5 Mohm pull-up, vented cable with a membrane-protected outlet, per-unit height setting. Cavities of 3.0, 3.5 and 4.5 um are equally acceptable with the matching diameter in c6.
   - The work **agrees**
2. HEAD: diaphragm height 150 - 62 + 22 = 110 mm. Head 460 - 110 = 350 mm. Pressure 1000 x 9.80 x 0.350 = 3430 Pa.
   - The work **agrees**
3. TRIP FORMULA for checking any design: p = g x (64 D / a^4) x [1 + N a^2 / (14.7 D)] x [1 + 0.49 (g/t)^2], with D = E' t^3 / 12. Use E' = 167.7 GPa, N = -140 N/m, t = 25.41 um. a = drawn diameter / 2 + 4 um. g = 1.01 x cavity depth - contact thickness (AuNi5 0.85, gold 0.80, ruthenium 0.73 um). Head in mm = p / 9.8. Using nominal cavity depth instead of the measured 1 % over-etch lowers the result about 4 to 5 mm and is acceptable. Some workers use 16 in place of 14.7; with N fitted to match (about -154) the answer is the same.<br>Wrong routes at a 4.0 um cavity: 183 GPa and 25.0 um gives 3875 um and a real trip near 285 mm; 170 GPa and 25.0 um gives 3801 um and 310 mm; scaling from A1 only gives 3757 um and 326 mm. Scaling from A2 only gives about 3696 um, which is right because A2 is close in size; give c6 in full and c5 partial.
   - The work **agrees**
4. REV A BENCH: A1 mean trip 8.33 kPa (design 10.0), A2 mean 2.69 kPa (design 3.43).
   - The work **agrees**
5. REV A FIELD: trapped air sealed near 21 °C. Pressure in it changes about 3.4 hPa per °C, or about 35 mm of water. Barometer ranged 995 to 1040 hPa, about 450 mm of water. A 5 to 28 °C water range is about 800 mm. No diaphragm size can absorb this. A vacuum reference removes the temperature effect but not the 450 mm. Time above 460 mm: HB-112 0.4 %, HB-127 3.3 %, HB-140 17.1 %. Time the Rev A switch was closed: 84.5, 90 and 96 %.
   - The work **agrees**
6. CONTACT: force = (pressure - trip pressure) x pi a^2 / 4. At a = 1.854 mm the area term is 2.70e-6 m^2, so 1 mm of water gives about 26 uN. AuNi5 reaches 10 ohm worst case at 200 uN, 7.6 mm. Ruthenium needs 700 uN, 26 mm. At 5 to 6 m of water the force is 120 to 146 mN with no floor support, or about 40 mN once the diaphragm rests on the floor. Reopening drop = pull-off / area: gold 67 to 141 mm or more, AuNi5 12 to 28 mm. Edge stress with the centre supported is about 120 MPa by simple hand methods and about 80 MPa with floor contact, under the 300 MPa limit.
   - The work **agrees**
7. ERROR BUDGET at a 4.0 um cavity, one sigma: thickness 7.5 mm, gap 6.1 mm, film stress 4.2 mm, total about 10.6 mm. At one fixed setting roughly 60 to 87 % of units would meet ±15 mm, depending on whether installation and temperature are counted. With per-unit setting: gauge 3 mm + bracket 5 mm + temperature about 4 mm (after centring the setting by about 2 mm) = 12 mm worst case, about 7 mm combined as root sum square. The ±20 mm slot covers about 94 % of units; the rest are rejected, easily affordable with 210 die for 60 nodes. Sorting without per-unit setting is acceptable for c9 in full only if the yield is calculated and enough units remain.
   - The work **agrees**
8. CURRENT: closed current = 3.6 V / R. Open current = (3.6 - V) / R, where V = (3.6/R - 0.2 uA) / (1/R + 1/10 Mohm). Averages at 17.1 % closed: 1.0 Mohm 1.04 uA; 1.2 Mohm 0.93 uA and 3.00 V; 1.5 Mohm 0.81 uA and 2.87 V; 2.2 Mohm 0.66 uA and 2.59 V. Above about 2.4 Mohm the open line falls below 2.52 V.
   - The work **agrees**
9. WANTS: W-1, W-2 and W-3 are given up. W-4 is kept apart from the gland and cable. W-5 is kept, because the pressure ramp is the one added step.
   - The work **agrees**
10. Extra points a worker may raise that are correct but not needed: electrostatic pull from the 3.6 V line in the last tenth of a micrometre (a few mm), wave chatter near the trip level and debounce in firmware, and a 60 kPa leak check that loads the contacts as hard as a deep surcharge.
   - The work **does not give this**: Optional extras the request did not need; only the 60 kPa leak-check loading is covered.

</details>

<details>
<summary>Complications built into the files</summary>

- The die in Rev A has a vent, which looks right, but drawing sheet 2 shows it opens into a capped, sealed housing. Only the drawing, the gas law and the site logs together show the fault. A professional tests closing level against barometer and temperature instead of accepting 'sticking'.
- The obvious cure, a vented cable to the node, fails if it ends in the node box. Russell's notes say the box stayed dry when submerged, so it is sealed, and drawing sheet 1 puts it at 4.65 m against a 5.1 m flood line. The vent needs its own membrane-protected outlet.
- Textbook silicon stiffness disagrees with the bench, and scaling from one size hides why. The design guide's oxide and nitride stresses and the two bench sizes together show a net compressive force that softens larger diaphragms more.
- The gap is the cavity depth less both contact thicknesses, which depend on the metal. The lot for this run, named only in Olga's email, averages 25.41 um, not 25.0. Ignoring this moves the trip about 19 mm. The etched cavity is also 8 um wider in diameter than drawn.
- Gold looks best in the foundry's table and is the default. Its pull-off grows with the highest load it has seen, and a 5 m surcharge loads the contact 40 times or more above its normal closing force. The flood height is in Russell's notes, not the logs, which read 9999.
- The musts and wants conflict. Process spread is about twice the ±15 mm allowance and Bernice cannot rework units. Her single ramp, the laser mark and the scribed bracket slot together solve it, at the cost of W-2.
- The current budget assumes the switch is closed 1 % of the time. The logs show 17 % at HB-140. Raising the resistor too far lets cable leakage hold the line low, so there is a window, about 1.1 to 2.4 Mohm.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Identifies the sealed air in the Rev A housing as the main cause of the false alarms, with numbers. | Says the capped housing traps air behind the diaphragm, so the switch compares water pressure with that trapped air instead of today's atmosphere. Alarm level therefore moves with barometer and water temperature. Gives both rates: about 10 mm per hPa of barometer (10.2 by calculation, 9 to 11 from the logs) and about 30 to 36 mm per °C (34 to 35 by calculation). Supports it from the logs, for example: switch closed 84 to 96 % of the time while the true level was above 460 mm only 0.4 to 17 %, or the fit of closing level against barometer and temperature. |
| c2 | 5 | Also credits the two secondary Rev A faults: gold sticking after deep surcharge, and diaphragms that trip low. | States both. (a) Russell is partly right: after the January surcharge unit A2-07 still closed at 2.70 kPa but reopened at 1.95 kPa, against 2.55 on the original bench sheet, so gold pull-off grew; but A2-03 was unchanged and sticking does not explain the false alarms. (b) The A2 parts trip at about 2.69 kPa against a 3.43 kPa design, so even with a proper vent Rev A would alarm about 75 mm early. |
| c3 | 9 | Vents the switch to outside air by a path that survives flooding and bypasses the sealed node box. | Specifies the die vent via AND a path out of the housing (vented cable or tube) AND where it ends. Recognizes that the node box is itself gasketed, so ending the tube inside it only makes a bigger sealed volume unless the box gets a breather. Deals with flooding: HB-140 reached 5.1 m against a node box at 4.65 m, so the end needs a water-blocking membrane or a higher position with protection. Mentions moisture in the tube (desiccant, membrane or drain). Says want W-1 is given up. |
| c4 | 5 | Uses the correct water head over the diaphragm, not the 460 mm alarm level. | Diaphragm sits 150 - 62 + 22 = 110 mm above invert, so trip head is 350 mm, about 3.43 kPa gauge (3.42 to 3.44). |
| c5 | 10 | Checks the diaphragm model against both Rev A sizes and corrects it before sizing Rev B. | Compares model and bench for A1 and A2 using the measured thickness and gap, not nominal. Finds that a textbook stiffness over-predicts (A2 by roughly 7 to 27 % depending on the modulus used) and that one adjusted modulus cannot fit both sizes (about 154 GPa for A1 and 145 GPa for A2, plate modulus). Explains the difference by net compressive film stress: 0.60 um oxide in compression less 0.20 um nitride in tension, about -120 to -160 N/m. A fit giving plate modulus about 160 to 172 GPa plus that force earns full points. |
| c6 | 14 | The drawn diaphragm diameter gives the right trip pressure for the chosen cavity depth and metal. | For SOI25, AuNi5 and lot L2611, the drawn diameter is within 36 um of: 3.0 um cavity 3378; 3.5 um 3548; 4.0 um 3695; 4.5 um 3825. That keeps the typical unit within about 15 mm of 350 mm head. With gold use 3396, 3564, 3709, 3837; with ruthenium 3421, 3585, 3727, 3854. If the design deliberately moves the housing for every unit, recompute with the formula in 'answers' for the stated head. |
| c7 | 5 | Chooses SOI25 and a cavity depth that fits the chip, and shows why the others fail. | SOI25 with a cavity of 3.0 to 4.5 um and drawn diameter no more than 3.85 mm (4.80 - 0.35 - 0.35 - 0.25). Rejects SOI50, which needs about 5 to 6.7 mm and does not fit, and SOI10, whose ±5 % thickness moves the trip by 70 mm or more and whose small area closes the contact too weakly. Notes that a 5.0 um cavity needs about 3.94 mm and does not fit. |
| c8 | 11 | Chooses AuNi5 contacts, using the load reached in a deep surcharge to check reopening. | Works out the contact force in deep water (5 to 6 m): about 100 to 160 mN if all load goes to the contact, or about 40 mN if the diaphragm also rests on the cavity floor. Uses pull-off at that load. Gold then needs a fall of about 60 to 170 mm to reopen and fails the 40 mm must; AuNi5 needs about 10 to 32 mm and passes. Ruthenium needs about 700 uN to get below 10 ohm, a 24 to 32 mm rise, and fails the 15 mm must; AuNi5 needs about 200 uN, 7 to 9 mm. Says want W-3 is given up. |
| c9 | 10 | Shows one fixed setting cannot hold ±15 mm, and solves it with a measured setting for each unit. | Builds an error budget from measured spread (thickness about 7.5 mm, gap 5 to 9 mm, stress 3 to 5 mm, one sigma) for about 10 to 12 mm one sigma, 30 to 36 mm at three sigma, against ±15 mm. Then uses Bernice's single pressure ramp to mark a number on each housing, and the bracket slot (±20 mm, 1 mm scale) to apply it: setting = 350 mm minus measured trip head, up if positive. Shows what is left (gauge 3 mm, bracket ±5 mm, temperature about ±4 mm) fits within ±15. Says W-2 is given up. |
| c10 | 4 | Keeps the soft RTV die attach and works out temperature drift for the new diaphragm, not the old one. | Rejects epoxy (about 1.5 mm/°C on Rev A, near 2 mm/°C on Rev B, more than 30 mm between 23 and 5 °C). Keeps RTV and scales its drift of about 0.23 to 0.25 mm/°C up to about 0.27 to 0.37 mm/°C for the Rev B size, 5 to 7 mm low at 5 °C. |
| c11 | 7 | Resizes the pull-up resistor using true time above 460 mm and leakage in the open state. | Takes the busiest site, HB-140, at about 17 % of the time above 460 mm from the level column, counting 9999 readings as high and leaving out -1 readings, not from the Rev A switch column. Shows 100 kohm gives about 6 uA and fails. Picks a value from 1.1 to 2.4 Mohm, showing average current at or below 1.0 uA with open-state leakage included (1.5 Mohm gives about 0.8) and the open line above 2.52 V (1.5 Mohm gives about 2.87 V). |
| c12 | 3 | Explains on what basis the switch keeps the node's hazardous-area certificate. | Says a passive mechanical contact that stores no energy is normally treated as simple apparatus in an intrinsically safe circuit (NEC Article 504 or the 60079-11 equivalent), and flags at least one thing to confirm: cable capacitance or inductance, insulation to the housing, or the changed cable, breather or resistor against the certified drawing. |
| c13 | 4 | The workbook recalculates from its inputs through to trip level, forces and current. | Changing device thickness, cavity depth, diameter or pull-up changes the trip head, contact and reopening margins, or loop current through live formulas. Inputs are separate and labelled with units and source file. Values agree with the report. |
| c14 | 4 | The section drawing is dimensioned well enough to build and install from, and matches the text. | Shows the die layers, cavity, gap, contact and vent via, and the installed heights (110 mm diaphragm, 460 mm alarm, vent route and end point), each with its dimension. Legible at page size, no clashing labels, exaggerated scale stated. |

Fatal mistakes:

- The switch still works against a sealed or vacuum reference, so the alarm level still moves by hundreds of millimetres with weather and temperature.
- The design on page one cannot be made in the purchased cell (drawn diameter over 3.85 mm or a 50 um layer), or no diaphragm diameter is given.
- The page-one diameter would put the typical unit's alarm more than 60 mm from 460 mm with no correction stated.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
