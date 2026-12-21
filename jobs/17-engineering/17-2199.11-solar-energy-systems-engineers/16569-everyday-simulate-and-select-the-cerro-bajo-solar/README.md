# Simulate and select the Cerro Bajo solar array

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › everyday assignment for O\*NET task 16569

> **O\*NET task:** Perform computer simulation of solar photovoltaic (PV) generation system performance or energy production to optimize efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run hourly energy simulations of 40 possible solar array arrangements at a water pumping plant, choose one, and report its expected yearly production. |
|:---|:---|
| Employer (invented) | Franklin-Hueco Water Authority, El Paso, TX |
| To hand over | Excel results workbook and 3 to 4 page PDF simulation report |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Amy Ruiz  
> **From:** Sean Brown  
> **Date:** Monday 9 February 2026  
> **Re:** Cerro Bajo PV, production runs
>
> Amy,
>
> I'm on the Canutillo SCADA cutover from tomorrow, so Cerro Bajo PV is yours. What's left is the production simulation.
>
> Settled: 2,600 modules (bought, sitting at the Montana Ave. yard), ballasted fixed tilt, the pad. Still open: row layout A or B, tilt, and 8 to 11 inverters. That makes 40 cases, all listed in the run sheet. Run every one on the full 8,760 hours per EM-14, then pick one by EM-14 section 5.
>
> The plant can't export. What counts is the energy the plant uses, not what the array could make.
>
> I need two files in the project folder by noon Thursday 12 February:
>
> 1. **CB_PV_Run_Sheet.xlsx**, completed. Fill in the results for all 40 cases, then add tabs for the chosen case: monthly table, loss steps, hourly results.
> 2. **Simulation report, PDF, 3 to 4 pages**, per EM-14 section 7, addressed to Kathryn Rios. She approves the layout, tilt and inverter count on Friday. Bonnie Perez then orders the racking and Abigail Tucker the inverters, so both will work from it.
>
> Two things on the data:
>
> - The weather file is in MST all year. The meter file is on the local clock, with daylight saving. Line them up.
> - The meter hours flagged E are fine to use. Leave the November valve shutdown in as it is.
>
> Use whatever tool you like for the runs, as long as it follows EM-14. Guadalupe Myers will check the method, so say in the report how you did it.
>
> Files are in the inputs folder: EM-14, run sheet, layout sketch, weather, meter data, module and inverter datasheets.
>
> Sean

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CB-PV-SK-03\_Row\_Layouts.pdf](inputs/CB-PV-SK-03_Row_Layouts.pdf) · PDF, 9 KB
- [CB\_Meter\_2025\_Hourly.csv](inputs/CB_Meter_2025_Hourly.csv) · CSV table, 254 KB
- [CB\_PV\_Run\_Sheet.xlsx](inputs/CB_PV_Run_Sheet.xlsx) · Excel workbook, 10 KB
- [CB\_TMY\_60min.csv](inputs/CB_TMY_60min.csv) · CSV table, 342 KB
- [EM-14\_PV\_Simulation\_Basis\_Rev3.docx](inputs/EM-14_PV_Simulation_Basis_Rev3.docx) · Word document, 40 KB
- [HelionRidge\_HR-N72-580\_Datasheet.pdf](inputs/HelionRidge_HR-N72-580_Datasheet.pdf) · PDF, 47 KB
- [Kestrel\_KP-125TL-480\_Datasheet.pdf](inputs/Kestrel_KP-125TL-480_Datasheet.pdf) · PDF, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CB\_PV\_Run\_Sheet.xlsx](output/CB_PV_Run_Sheet.xlsx) · Excel workbook, 1.4 MB
- [CB\_PV\_Simulation\_Report.pdf](output/CB_PV_Simulation_Report.pdf) · PDF, 225 KB

CB\_PV\_Simulation\_Report.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CB_PV_Simulation_Report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CB_PV_Simulation_Report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Sean,
>
> The completed run sheet and the 4-page report to Kathryn Rios are ready. All 40 cases were run on the full 8,760 hours.
>
> **EM-14 section 5 picks case 27: layout B, 15° tilt, 10 inverters.**
>
> | Year one, case 27 | |
> |---|---|
> | Energy used on site | 2,721 MWh (25.8 % of plant load) |
> | Held back | 200 MWh |
> | Net AC, P50 | 2,914 MWh |
> | Net AC, P90 | 2,677 MWh |
>
> - **Inverters:** the 10th unit adds 46 MWh a year. An 11th would add 11 MWh, short of the 25 MWh EM-14 asks for.
> - **Tilt:** the best case is 20°, also layout B with 10 inverters, but it gains only 2.3 MWh (0.08 %). EM-14 takes the lower tilt when cases are within 0.5 %. At 10° the shortfall is 0.97 %, so it is out.
> - **Layout:** the best layout A case uses 46 MWh less than the best B case.
> - **Net AC would point elsewhere:** the same rule on net AC would pick 20° and 11 inverters. The report explains why that doesn't apply here, in case someone asks on Friday.
>
> **Data:** the weather and meter files line up hour for hour in MST. The E hours and the November shutdown are used as you asked.
>
> **For Guadalupe's check:** there are no departures from EM-14, but it leaves a few points open, and the report lists how I read each one. The main one is inverter efficiency below 5 % output. Other readings move used energy by 4 to 6 MWh and don't change the choice.
>
> **Before the orders go out:**
> - Page 1 has the quantities and arrangement for Bonnie and Abigail. It leaves out ballast weights, wind load and spare inverters.
> - The choice also holds with plant load 10 % lower or higher. At 10 % lower, the 10th inverter adds only 30 MWh, close to the limit. If you expect a lasting drop in load, tell Kathryn before Friday.
>
> I put Amy as the sender, dated the report 12 February, and left a blank approval line for Kathryn.
>
> Files are in output/:
> - CB_PV_Run_Sheet.xlsx
> - CB_PV_Simulation_Report.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rerun of all 40 cases matched the results within about 0.1%. The chosen layout, tilt and inverter count follow the company's rule, and the report gives the approver and buyers what they need.
- **Nothing** (counts). I re-ran all 40 cases independently and matched them to within 0.1 %. The clock shift is right, the selection rule is applied correctly, and the report gives the approver and both buyers what they need.
- **Nothing**. All 40 cases are filled in and an independent rerun matched them to within about 0.1%. The choice follows the company's rule, and the report gives the approver and both buyers what they need.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work picks the right design: layout B, 15° tilt and 10 inverters. A separate rerun of all 40 cases matched its energy figures to within about 0.1 %. Both files are complete, clear enough to order from, and no mistakes were found.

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
| What it does best | It applies the house selection rule correctly to used energy and puts the decision, order details and trade-offs on page one. | All 40 cases follow the company method correctly, and page one gives a clear decision with ready-to-use order details for both buyers. | It runs all 40 cases by the required method and gives a clear, correct choice on page one, with order details for both buyers. |
| What holds it back | The method page is dense, and only the chosen case can be traced hour by hour in the workbook. | Hourly results are pasted values from a Python script that was not supplied, so the checker cannot rerun the other 39 cases. | Hourly and case results are pasted values from a script that was not handed over, so the method checker cannot rerun it directly. |
| Why this grade | All 40 cases are run by the required method, the right option is chosen on energy the plant can use, and the approver, both buyers and the method checker each get what they need. No significant error was found. | My independent rebuild of seven cases matched within about 0.05 %. The selection rule and the clock-change correction are right, everything requested is there, and the approver and both buyers can act from page one. | Close testing found no mistake that matters. The approver gets a clear decision, the buyers get what they need to order, and the method checker sees every assumption and its effect. Most professionals would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 40 cases are filled in, and my own separate rerun gave nearly the same energy figures and the same choice. The report follows the house method and gives the approver and both buyers what they need.
- **Nothing** (counts). All 40 cases are filled in, and my own rough rerun gave nearly the same energy figures and the same choice. The report follows the company's method and gives the approver and both buyers what they need.
- **Nothing**. All 40 cases are filled in, and my own rough rerun gave nearly the same energy figures and the same choice. The report follows the house method, states the decision clearly and gives both buyers their quantities.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report and workbook can be relied on for Friday's approval and the orders. An independent rerun of all 40 cases matched the results closely and gave the same choice: layout B, 15° tilt, 10 inverters. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It runs all 40 cases correctly, applies the standard's selection rule on used energy, and puts an approvable decision with order details on page one. | It applies the house selection rule correctly to all 40 cases and gives a clear decision with order details on page one. | It applies the company's selection rule correctly across all 40 cases and puts the decision, its reasons and the order details on page one. |
| What holds it back | Case results are pasted values from a script that was not supplied, so the checker can trace only the chosen case hour by hour. | The 40-case results are pasted values from a script that was not handed over, so the checker can trace only the chosen case. | The 40-case results are pasted values from a script that was not handed over, so the checker can trace only the chosen case. |
| Why this grade | The choice follows the company's rules and no mistake that matters was found. The manager can approve from page one, buyers can order from it, and the checker sees every assumption. Few professionals would be this thorough. | Every requested run, table and report section is there, and close testing found no mistake that matters. The approver, both buyers and the method checker each get what they need, including how firm the choice is. | All 40 cases are run, clocks are aligned and the choice follows the rulebook. The approver can decide from page one, buyers have their quantities, and the checker gets every assumption. Most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent EM-14 simulation (pvlib sun position, own shading geometry) for all 40 cases over 8,760 h. Every case matches: used energy and net AC within about 1.7 MWh (0.06 %), shading and clipping within 0.01 points, PR within 0.01 points.
- Applied EM-14 section 5 independently. Ten inverters are picked for every layout and tilt. Case 31 is best, case 27 is within 0.5 % at a lower tilt, and 10° is outside the band. Choice of case 27 confirmed.
- Time alignment: MDT hours shifted to MST give 8,760 unique hours. The load column on the hourly tab matches exactly. The 8 E hours and the 12-13 November shutdown are kept as metered.
- Weather clock check: GHI closure is about 3 W/m² RMS in daylight and gets worse when the clock is shifted either way, as the report claims.
- Hourly 27 tab compared with my own hourly run: step columns agree to a few kW at most. No blanks; 8,760 rows.
- Monthly and loss-step formulas traced to the hourly tab. Sums, percentages and cross-checks to the Cases tab are correct and match the report tables.
- P50/P90: combined sigma 6.35 %, P90 2,677 MWh, and 2,561 MWh used at P90 level all reproduced.
- Held-back breakdown reproduced: 992 hours, 39 MWh in the summer weekday hold-back, 8 MWh in the valve shutdown, 118 MWh in Jan-Mar plus Nov.
- Sensitivities reproduced: load at -10 % and +10 % still picks case 27, and the 10th inverter adds about 30 MWh at -10 %. Alternative low-load inverter readings give about -6 and +4 MWh. First row unshaded gives about +1 MWh. Ranking on net AC picks 20° with 11 inverters.
- Order data checked against the sketch and datasheets: 50 tables, 18 rows, 6.80 m pitch, 180° true, 10 strings per inverter, 150.8 kWdc against the 218 kW limit. All correct.
- Original Site, Soiling and Cases inputs are unchanged in the submitted workbook. Document dates and revisions quoted in the report match the inputs.
- EM-14 section 7 contents are all present. The report is 4 pages, and every page and chart is readable and agrees with the tables.

Inspector 2:

- Built an independent 8,760-hour model of EM-14 section 3 and ran all 40 cases: POA, shading, clipping, net AC, held back and used all agree within about 0.5 %. The gap is almost all the sub-5 % inverter reading, which the report discloses.
- Choice rule, EM-14 section 5: my own run also picks 10 inverters for every layout and tilt. Best case is B 20° and the lowest tilt within 0.5 % is B 15°, so case 27 is confirmed.
- Net AC alternative: the same rule gives 20° and 11 inverters, as stated.
- Clock alignment: MDT hours moved back one hour, 8,760 unique pairs, DST change days and E-flagged hours in the right place, load total 10,563.4 MWh matches.
- Hourly 27 tab: weather columns match the input file exactly. The step chain, inverter curve, 1,250 kW cap, 50 kW minimum import and used/held-back split recalculate.
- Monthly and loss-step tabs: formulas traced to the hourly tab, totals tie to the Cases tab, no formula errors, original run sheet inputs unchanged.
- P50/P90: root-sum-square is 6.35 %, P90 is 2,677 MWh, and used energy at P90 level is 2,561 MWh. All confirmed.
- Held-back breakdown: 992 hours, 118 MWh in Jan to Mar and Nov, 38.7 MWh in summer weekday 13:00 to 18:00, 8.1 MWh in the valve shutdown. All confirmed.
- Load sensitivity at ±10 %: case 27 still chosen; the 10th inverter adds about 29 to 30 MWh at 10 % lower load.
- Stated alternative readings: AC-read inverter curve about 6 MWh lower, constant loss about 4 MWh higher, one row in ten unshaded about 1 MWh. All confirmed.
- Sun position check: GHI closure is about 3 W/m² RMS and gets worse with the clock moved either way. Confirmed.
- Order data: 50 tables, 18 rows, 6.80 m pitch, 180° true, 10 strings per inverter and 150.8 kWdc against the 218 kW limit match the sketch and datasheets.
- Report contents against EM-14 section 7: 4 pages, addressed to Rios, with charts, monthly table, loss steps, P50/P90, method, dated inputs and departures all present. Page images are legible and charts match the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Chosen case is no. 27: Layout B (azimuth 180°, 6.80 m pitch), 15° tilt, 10 inverters (1,250 kW AC, DC/AC 1.21). It follows from EM-14 section 5 applied to the 40 runs.
   - The work **agrees**
2. Inverter count is 10 in every layout and tilt. Energy used on site for Layout B at 15° is about 2,596 / 2,679 / 2,727 / 2,738 MWh for 8 / 9 / 10 / 11 units; the tenth adds about 47 MWh and the eleventh about 11 MWh, against the 25 MWh threshold.
   - The work **agrees**
3. Tilt: with 10 inverters the highest used energy is Layout B at 20° (case 31, about 2,731 MWh). 15° is 0.17 % lower (about 4.5 MWh), inside the 0.5 % band; 10° is about 1.1 % lower, outside it. 25° is also in the band at about -0.46 %. The lowest tilt in the band is 15°.
   - The work **differs, and the work is right**: Same pick; gaps 0.08 % at 15°, 0.57 % at 25°. Work's sky-blocking geometry is exact; my rerun matches.
4. Layout A (azimuth 210°) is lower despite its wider pitch: its best 10-inverter case is about 2,682 MWh used, about 1.8 % below case 31, so no Layout A case is in the band.
   - The work **agrees**
5. Chosen case, year one: plane-of-array about 2,312 kWh/m², net AC about 2,920 MWh, held back about 200 MWh (6.9 %), used on site about 2,727 MWh, or about 26 % of the 10,563 MWh plant load. Specific yield about 1,936 kWh/kWdc, PR about 84 %. Other sound solar position and hourly methods should land within about 1 to 2 %.
   - The work **agrees**
6. Chosen case losses: row shading about 0.3 % of plane-of-array, inverter clipping about 0.9 %, temperature about 4 %, soiling about 2.6 %.
   - The work **differs, and the work is right**: Shading 0.46 % against 0.3 %: the work uses the true sky view at mid-table. Other losses match.
7. Ranking on net AC alone would point elsewhere: the highest net AC is case 36, Layout B at 25° with 11 inverters, about 3,001 MWh, but it holds back about 280 MWh.
   - The work **agrees**
8. P50 net AC about 2,920 MWh; combined standard deviation 6.35 % (root sum of squares of 4.5, 2.6, 3.0, 1.5, 1.0, 1.0); one-year P90 = P50 x (1 - 1.282 x 0.0635) = about 2,683 MWh.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
