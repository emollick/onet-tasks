# Design a tree water monitoring station

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Agricultural Engineers](../README.md) › everyday assignment for O\*NET task 5338

> **O\*NET task:** Design sensing, measuring, and recording devices, and other instrumentation used to study plant or animal life.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the wiring, calibration settings, power supply and logger program for a station that records sap flow, stem growth and soil water at four city trees. |
|:---|:---|
| Employer (invented) | Knickerbocker Parks Conservancy, New York, NY |
| To hand over | Wiring and power workbook, datalogger program and one-page wiring diagram |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 22) |
| Left for a person after the AI | **18 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 18 minutes, 18 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TW-03 tree water station, planning meeting**  
> Tuesday 10 March 2026, 10:00, shop office  
> Present: Deepa Miller, Carolyn Spencer, Pedro Ferguson, Douglas Stewart, Yolanda Morrison  
> Notes: Deepa
>
> - Carolyn's measurement plan (v3) is agreed. Four London planes at Corlears Slip, two in soil cells and two in the open bed.
> - Pedro has the sensors, logger and regulator board set aside. Nothing new to buy.
> - Yolanda confirmed the enclosure goes on pole LP-7-12. Power there is only on with the plaza lights.
> - Pedro bench-builds from Monday 23 March. Install is 6 April, before leaf-out.
>
> **Action item: instrument design for TW-03. Due to Deepa, Tuesday 17 March.**
>
> Please work out the station from the plan and the equipment sheet, and hand over three files:
>
> 1. **TW-03_wiring.xlsx.** Wiring schedule, terminal by terminal, same columns as TW-02, so Pedro can build from it without asking. Include every sensor's serial number and SDI-12 address. Add a sheet with the channels and calibration constants, a sheet with the voltage to set on each heater output, and a sheet with the power budget, showing which battery, charger and fuses to use and why.
> 2. **TW-03.CR1X.** The complete logger program, ready for Douglas to compile and load. Follow the TW-02 layout and naming. Comment it well enough that Carolyn can follow it.
> 3. **TW-03_wiring_diagram.pdf.** One page, to go inside the enclosure door. It should match the schedule.
>
> If you had to choose something the plan doesn't settle, note it on the sheet where it applies.
>
> Files: measurement plan, site sketch with cable lengths, equipment sheet, maker's certificates, Pedro's dendrometer bench readings, 2025 lighting log, and the TW-02 program and wiring for reference.
>
> Deepa Miller  
> Manager, Research Instrumentation  
> Knickerbocker Parks Conservancy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LC-7\_lighting\_log\_2025.csv](inputs/LC-7_lighting_log_2025.csv) · CSV table, 13 KB
- [TW-02.CR1X](inputs/TW-02.CR1X) · CR1X file, 3 KB
- [TW-02\_wiring.xlsx](inputs/TW-02_wiring.xlsx) · Excel workbook, 8 KB
- [TW-03\_equipment\_sheet.xlsx](inputs/TW-03_equipment_sheet.xlsx) · Excel workbook, 10 KB
- [TW-03\_measurement\_plan.docx](inputs/TW-03_measurement_plan.docx) · Word document, 38 KB
- [TW-03\_site\_sketch.pdf](inputs/TW-03_site_sketch.pdf) · PDF, 3 KB
- [calibration\_certificates.pdf](inputs/calibration_certificates.pdf) · PDF, 4 KB
- [dendrometer\_bench\_cal\_2026-03-05.xlsx](inputs/dendrometer_bench_cal_2026-03-05.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TW-03.CR1X](output/TW-03.CR1X) · CR1X file, 9 KB
- [TW-03\_wiring.xlsx](output/TW-03_wiring.xlsx) · Excel workbook, 34 KB
- [TW-03\_wiring\_diagram.pdf](output/TW-03_wiring_diagram.pdf) · PDF, 14 KB

TW-03\_wiring\_diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TW-03_wiring_diagram.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Deepa,
>
> The three TW-03 files are ready: the wiring workbook, the logger program and the door diagram. I have no CRBasic compiler here, so Douglas's compile will be the first. I did run the program's logic in a simulation, and the heater cut-off, the 24 h flag and the calibrations behaved as intended.
>
> **The design**
> - **Heater outputs:** set OUT1 to 2.22 V, OUT2 to 2.28 V, OUT3 to 2.27 V and OUT4 to 2.36 V. These include probe lead and cable resistance, so 0.20 W reaches each needle.
> - **Battery:** use the DC100. The worst two missed nights mean 63.8 hours on battery, not 48. That leaves the DC100 at 71 % charge, but takes the DC55 to 48 %, which fails the plan.
> - **Charger:** use the BC-5. The BC-2 is too slow to recover in three nights, and the BC-10 exceeds the 120 W allowed on the pole.
> - **Fuses:** 5 A for the battery, 7.5 A for the charger, 2 A for the modem, and 1 A each for the logger, heater board and sensors. All are in stock.
>
> **Question for you and Carolyn**
> - Should the heater cut-off stay at 11.8 V? I programmed it as the plan says. By the stock sheet, 11.8 V is below 25 % charge, so it does not protect the 50 % limit. I suggest 12.2 V, which is one constant in the program. A new DC100 stays above that through two missed nights.
>
> **To check before Pedro starts on 23 March**
> - **Conduit (Pedro, Yolanda):** the first 6 m has to carry 16 cables in the 1 in conduit, which is probably too tight. Pedro should measure the cables, and Yolanda should arrange a trial pull.
> - **Charger voltage (Pedro):** the BC-5's charging voltage is not on the stock sheet. It must stay under 15.0 V, the limit for the soil sensors.
> - **Parts not on the equipment sheet:** four tree boxes with splices, the modem data cable, hook-up wire, fuse mounts for the battery box, and a ground rod at the pole.
>
> **For the build**
> - The sap flow probe's red wire is the negative, so it joins the **black** extension wire. This is marked on the schedule and the diagram.
> - I assigned the soil sensors to trees in serial order and gave each tree its own SDI-12 port. My other choices are noted on the sheets where they apply.
> - I added a fifth sheet showing the dendrometer calibration fit.
> - The initials in the program's revision line are blank for you to fill in.
> - Print the diagram at 11 x 17.
>
> Files are in output/:
> - TW-03_wiring.xlsx
> - TW-03.CR1X
> - TW-03_wiring_diagram.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 2 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Wiring, program, settings and power sums agree with each other and the source papers. One build step is out of order, but the heater sheet says the board must be switched on first, so the builder will manage.
- **Nothing** (counts). Wiring, program and diagram agree with each other and with the equipment records. The heater step is listed slightly early, but the heater sheet says the board must be switched on first, so the builder will manage.
- **Nothing**. Wiring, program, diagram and power sums agree with each other and the source papers. The build order slip is harmless: the heater sheet already says the board must be switched on when setting voltages, so Pedro will manage.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The build order has Pedro set the heater voltages at step 2, but the heater board stays off until the logger program is loaded at step 4. The program should go first, or the step should say to put a temporary 5 V on the enable terminal. *(reasoning or advice)*

The verdict: The wiring schedule, logger program and door diagram agree with each other, and the heater settings, calibrations, battery, charger and fuses are correct. The one slip is a bench step out of order, which the builder can easily work round.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Wiring schedule, logger program and door diagram agree terminal by terminal, with every constant, heater voltage and battery choice worked out from the source files. | Heater voltages, calibration constants, battery and charger sizing, logger program and wiring all check out against the source files and agree with each other. | Schedule, logger program and door diagram agree terminal by terminal, with heater voltages, calibrations and battery sizing correctly worked from the source files. |
| What holds it back | The build order sets heater voltages before the program is loaded, when the heater board would still be switched off. | The build order sets heater voltages before the program is loaded, though the heater board stays off until the logger enables it. | The build order sets heater voltages before the program that switches the heater board on is loaded, so Pedro would pause there. |
| Why this grade | All three files are complete, correct and consistent. It avoids the usual traps, such as cable resistance, the true outage length and number storage limits, and flags open issues. The one slip is a step order Pedro would quickly sort out. | All three files are complete and consistent, and the hard points are handled correctly: cable losses, the true length of a two-night outage, and number storage limits. The only slip is one build step out of order. | All three files are complete, consistent and ready to build from. It handles the easy-to-miss points, such as cable losses, reversed wire colours and 64 hours on battery. The only confirmed fault is a small step-order slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Wiring, program and diagram agree, and the sizing holds up. The two faults are small: the heater sheet already says the board must be switched on, and the message already warns about the charger's 15 V limit.
- **Nothing** (the middle answer). Wiring, program, heater settings and power sizing agree with the source documents. The heater sheet already says the board must be switched on first, and an experienced technician would handle both bench-check slips without changing the design.
- **Nothing**. Wiring, program, diagram and power sums agree with each other and the plan. The two test-step slips are small: the sheets already say heaters must be switched on and charging must stay below 15 V.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - Move loading the logger program ahead of setting the heater voltages in the build steps, renumber them, and state in the heater instructions that the running program switches the board on. (10 minutes)
  - Rewrite the charger check so battery voltage is watched until it peaks as charging current tapers, staying below 15.0 V, and match the reminder on the power sheet. (8 minutes)
- **18 minutes** (counts)
  - On the wiring sheet, move loading the logger program ahead of setting the heater voltages, say the heaters must show as on, then renumber the steps and references to them. (10 minutes)
  - Rewrite the charger check to watch battery voltage until it peaks as charging current tapers off, confirm the peak stays below 15.0 V, and match the power budget note. (8 minutes)
- **20 minutes**
  - Reorder the workbook's build steps so the logger program is loaded and the heater board confirmed on before voltages are set, then renumber steps and match the heater sheet's instructions. (10 minutes)
  - Rewrite the charger check to watch battery voltage until it peaks as charging current tapers off, staying below 15.0 V throughout, and update the matching power-sheet note. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The build steps set the heater voltages before the logger program is loaded. The heater board stays off until that program switches it on, so there is nothing to measure. Load the program first, or explain how to switch the board on by hand. *(does not work)*
2. The check that the charger stays below the soil sensors' 15.0 V limit is made at full output, when battery voltage may still be climbing. It can pass too early. Voltage should be watched until it peaks, as the charging current tapers off. *(reasoning or advice)*

The verdict: The design is sound: heater settings, battery, charger, calibrations, program and wiring agree with the source files and each other. Two bench instructions need fixing: heater voltages are set before the heaters can switch on, and the charger voltage check can miss the peak.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gets the hard design points right: heater voltages allow for cable loss, and the battery is sized for 64 hours, not 48. | Wiring, program, heater voltages and power sizing agree with each other and are correctly worked from the certificates, bench readings and lighting log. | Wiring schedule, logger program and door diagram agree terminal by terminal, with heater voltages, calibrations and battery size all correctly worked from the source files. |
| What holds it back | The bench build steps are out of order for setting heater voltages, and the charger voltage check could pass too early. | The build steps are out of order: heater voltages are set before the program that switches the heater board on, and the charger-voltage check can pass too early. | The bench steps are out of order: heater voltages are set before the program that powers the board is loaded, and the charger check can pass too early. |
| Why this grade | Wiring, program and door diagram agree with each other, and the numbers hold up against the source files. Two bench-check steps need correcting, but the design is sound and flags real problems most engineers would miss. | All three files are complete, consistent and buildable, and they avoid traps many professionals would miss. The two faulty bench checks need correcting, but a technician would soon notice the first, and neither undermines the design. | The design is right and buildable, and it catches traps many would miss, such as 64 hours on battery rather than 48. The two faulty bench steps are quickly fixed and do not affect the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Heater voltages: recalculated from the certificate needle and lead resistance plus the HC-18 loop. Got 2.223, 2.280, 2.269 and 2.364 V. The settings match and the total is 0.380 A.
- Dendrometer fits: traced the ratio, slope and intercept formulas to Pedro's bench readings. The readings match and the program constants agree with the sheet.
- PAR multiplier: 1000/(8.14 x 0.604) = 203.39. It uses the new certificate value, so it is correct.
- VWC equations: soil cell mix on T1 and T2, mineral soil on T3 and T4. Correct in the program and the sheet.
- Lighting log: scanned every pair of nights from 7 April to 30 November with clock changes handled. The worst outage is 63.83 h (23 and 24 June), as stated.
- Power budget: 451 mA and 10.83 Ah per day. DC55 ends at 47.6 %, DC100 at 71.2 %. BC-5 recovers in time, BC-2 does not, and BC-10 exceeds 120 W. All confirmed.
- Fuses: ratings checked against loads and stock. No fault found.
- Program: read line by line for channels, ranges, SDI-12 ports and addresses, heater hysteresis, 24 h flag, tables, data types and VPD. No error found. Not compiled, as there is no CRBasic compiler here.
- Serials, addresses, terminals and wire colours: compared across the schedule, program, diagram and equipment sheet. All agree.
- Cable lengths and totals: match the site sketch and stock. The conduit fill figure of 4.2 mm average is correct.
- Diagram and workbook pages: viewed as images. The diagram is one 11 x 17 page, legible, and matches the schedule.
- Build order: walked through against the equipment data. Step 2 cannot be done before step 4, and the check in step 3 is made at the wrong charging stage.

Inspector 2:

- Heater voltages recalculated from the certificate, 21 ohm/km cable and sketch lengths: 2.22, 2.28, 2.27, 2.36 V. All correct.
- Dendrometer lines refitted to all 14 readings per sensor: slopes and offsets match the sheet and the program.
- PAR multiplier 1000/(8.14 x 0.604) = 203.39, TDP multiplier 25, IMON multiplier, both VWC equations and rain: correct, and the same in sheet and program.
- Lighting log rerun for every two-night outage from 7 April to 30 November: worst case 63.83 h (23 and 24 June), August 62.6 h. Matches.
- Load 451 mA, 28.8 Ah used, DC100 at 71 %, DC55 at 48 %, 43.0 Ah to replace, and the BC-2, BC-5 and BC-10 results: all confirmed.
- Fuse ratings checked against normal and peak currents and stock: sound.
- Program read line by line (not compiled): channels, ranges, BrHalf, SDI-12 ports and addresses, heater hysteresis, 24 h flag, table contents and data types agree with the plan and schedule.
- Schedule, program and door diagram compared for terminals, serials, addresses, colours and fuses: they agree. The diagram is one page and legible at 11 x 17.
- Cable totals (95, 95 and 190 m) and the 16-cable conduit fill figure (4.2 mm average at 40 %): correct.
- Build order walked through as Pedro would do it: step 2 cannot be done as written, and the charger check in step 3 measures at the wrong time.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Heater output settings for 0.20 W in each needle, from V = sqrt(0.20/Rh) x (Rh + probe lead + 2 x run x 0.0210 ohm/m): T1 2.22 V, T2 2.28 V, T3 2.27 V, T4 2.36 V. Currents 95.8, 94.5, 96.5 and 93.5 mA, total 0.380 A (expected IMON reading about 380 mV; one open heater drops it by about 95 mV).
   - The work **agrees**
2. Station load is about 0.45 A continuous, 10.8 Ah/day: linear regulator input 0.380 A + 0.020 A board, modem 0.045 A, logger 0.005 A, SDI-12 sensors about 0.0014 A. Using heater watts / 12 V (0.8 W, 0.07 A) is wrong because the regulators are linear.
   - The work **agrees**
3. Battery: the shortest night in the 2025 log is 8.18 h (night of 23 June). Two missed nights in a row give 72 - 8.18 = 63.8 h on battery, x 0.4515 A = 28.8 Ah. At 50 % minimum charge this needs at least 57.6 Ah, so DC100. DC55 would fall to about 48 % and DC35 to about 18 %.
   - The work **agrees**
4. Charger: BC-5. Recovering 28.8 Ah plus the two intervening days in three 8.18 h nights at 85 % efficiency, while carrying the load, needs about 2.5 A. BC-2 is too small; BC-10 draws 175 W, over the 120 W pole allowance. 5 A is within the DC100 limit of 25 A. Fuses are a judgement: for example 1 A for the heater board, 2 or 3 A for the modem, 7.5 A for the charger output.
   - The work **agrees**
5. Analog channels fit the one logger without a multiplexer: 4 thermocouple pairs differential (8 SE), 4 dendrometer half bridges (4 SE), PAR differential (2 SE), IMON (1 SE) = 15 of 16 SE. Floating thermocouple pairs need a ground reference on the low side, as TW-02 does for PAR. IMON and dendrometers must not share a differential pair that is in use.
   - The work **agrees**
6. Multipliers: sap probe 1/0.0400 = 25.0 C per mV, range mV200. PAR 1000/(8.14 uA x 0.604 kohm) = 203.4 umol m-2 s-1 per mV (12.3 mV at 2500, so mV200). Rain 0.254 mm per tip. VWC for T1 and T2 = 3.640E-4 x RAW - 0.622; for T3 and T4 = 3.910E-4 x RAW - 0.701.
   - The work **agrees**
7. Dendrometer fits of position (um) on wiper/excitation ratio, all 14 readings each: T1 PD-118 11310 and -215; T2 PD-121 11269 and -190; T3 PD-122 11402 and -242; T4 PD-125 11347 and -166 (slope within about 10, offset within about 5 for other reasonable fits). With 4000 mV excitation the range is mV5000. Store as IEEE4: FP2 cannot hold 1 um above 7999.
   - The work **agrees**
8. Program behaviour: 13 SDI-12 sensors with unique addresses on each port (10 per port at most, so at least two ports); heaters off below 11.8 V and on above 12.8 V through a C terminal to EN, state held between; a not-valid flag for 24 h after each heater start, including power-up; PAR total = PAR x 30 s x 1E-6 summed to mol per day; VPD from air temperature and RH; 60 days is 5760 fifteen-minute records.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
