# Design a free-cooling retrofit for process chilled water

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 19628

> **O\*NET task:** Design integrated mechanical or alternative systems, such as mechanical cooling systems with natural ventilation systems, to improve energy efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a tower free-cooling addition to a pipe plant's chilled water system, with calculations, a modified flow diagram, and a control sequence. |
|:---|:---|
| Employer (invented) | Tierra Blanca Pipe & Irrigation Co., Hereford, TX |
| To hand over | Excel calculation workbook, flow diagram sheet (PDF and DXF), and control sequence sheet (PDF) |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **1 hour 55 minutes**, so 95.6% of a person's time is saved (three judges: 1 hour 55 minutes, 1 hour 55 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gerald Moore, Plant Engineering Manager <gmoore@tierrablancapipe.com>  
> **To:** Sanjay Gonzales, Mechanical Engineer <sgonzales@tierrablancapipe.com>  
> **Cc:** Brandon Ortega; Yolanda Harvey  
> **Date:** Monday, August 17, 2026, 7:12 AM  
> **Subject:** FW: Tower free cooling, CUP chilled water
>
> Sanjay,
>
> Yours. I need the design for review Thursday, August 27, with Brandon, Billy Scott and Brenda Stevens from extrusion. Get it to me by Tuesday the 25th.
>
> Send:
>
> 1. **Calculation workbook (.xlsx), live formulas.** Exchanger selection, pipe and pump check, changeover points, hours in each mode, and annual net kWh and dollars saved. Yolanda will put the kWh in her 2027 energy plan.
> 2. **Sheet M-602 (11x17 PDF, plus DXF).** Modified flow diagram, built off M-601, with the exchanger and valve schedules and valve positions by mode.
> 3. **Sheet M-603 (11x17 PDF).** Sequence of operation, setpoints, alarms and points list. Billy programs from this one.
>
> Follow ES-M-07.
>
> Gerald
>
> ---
>
> **From:** Brandon Ortega, Utilities Supervisor <bortega@tierrablancapipe.com>  
> **To:** Gerald Moore  
> **Date:** Friday, August 14, 2026, 3:48 PM  
> **Subject:** Tower free cooling, CUP chilled water
>
> Gerald,
>
> Here's everything for the plate exchanger. What we settled on in July:
>
> - One exchanger, in series ahead of the chillers. Process return goes through one side. Tower water goes through the other side, then on to the condenser.
> - Chiller off when the tower can carry the load. When it can't, the tower does what it can and one chiller trims.
> - Size for 360 tons, 65 in and 55 out.
> - Existing pumps and tower stay. MCC-4 is full.
>
> Michael Gutierrez quoted three selections. Pick the one that saves the most and works with the pumps and floor space we have.
>
> Attached: M-601 (PDF and DXF), 12 months of hourly trend, equipment data, tower tables, exchanger quote, ES-M-07, walkdown notes.
>
> Brandon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CT-1\_tower\_performance\_tables.pdf](inputs/CT-1_tower_performance_tables.pdf) · PDF, 107 KB
- [CUP\_equipment\_data.xlsx](inputs/CUP_equipment_data.xlsx) · Excel workbook, 11 KB
- [CUP\_hourly\_trend\_Aug2025-Jul2026.csv](inputs/CUP_hourly_trend_Aug2025-Jul2026.csv) · CSV table, 725 KB
- [ES-M-07\_process\_cooling\_water.docx](inputs/ES-M-07_process_cooling_water.docx) · Word document, 38 KB
- [M-601\_CHW\_flow\_diagram\_existing.dxf](inputs/M-601_CHW_flow_diagram_existing.dxf) · CAD drawing (DXF), 101 KB
- [M-601\_CHW\_flow\_diagram\_existing.pdf](inputs/M-601_CHW_flow_diagram_existing.pdf) · PDF, 275 KB
- [OTE\_quote\_26-0817\_plate\_exchanger\_selections.pdf](inputs/OTE_quote_26-0817_plate_exchanger_selections.pdf) · PDF, 4 KB
- [walkdown\_notes\_2026-08-13.txt](inputs/walkdown_notes_2026-08-13.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CUP\_free\_cooling\_calculations.xlsx](output/CUP_free_cooling_calculations.xlsx) · Excel workbook, 16.2 MB
- [M-602\_CHW\_flow\_diagram\_free\_cooling.dxf](output/M-602_CHW_flow_diagram_free_cooling.dxf) · CAD drawing (DXF), 177 KB
- [M-602\_CHW\_flow\_diagram\_free\_cooling.pdf](output/M-602_CHW_flow_diagram_free_cooling.pdf) · PDF, 744 KB
- [M-603\_sequence\_of\_operation.pdf](output/M-603_sequence_of_operation.pdf) · PDF, 51 KB

M-602\_CHW\_flow\_diagram\_free\_cooling.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="M-602_CHW_flow_diagram_free_cooling.dxf, page 1" width="420"></a>

M-602\_CHW\_flow\_diagram\_free\_cooling.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="M-602_CHW_flow_diagram_free_cooling.pdf, page 1" width="420"></a>

M-603\_sequence\_of\_operation.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="M-603_sequence_of_operation.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Gerald,
>
> The calculation workbook, M-602 and M-603 are ready for the August 27 review. Both sheets are Rev A, marked NOT FOR CONSTRUCTION. DRAWN and CHECKED are blank for you to fill in.
>
> **Result**
> - **Exchanger:** Selection B, GX-85-143, \$41,900. C saves about the same on paper, but it is 10 in. too long for the floor and puts the condenser water pump over the ES-M-07 head limit. Its 14-week lead time also misses the Thanksgiving tie-in. A meets every limit but saves 36,000 kWh a year less.
> - **Savings for Yolanda's plan:** 434,800 kWh a year net, or \$22,400 at \$0.0516. That is 32% of the chiller, tower and pump energy in the trend, after added fan and pump energy.
> - **Pipe and pumps:** 8 in. on the process side and 10 in. on the tower side. The existing pumps work: worst-case condenser water head is 90.3 ft against 96.9 ft allowed.
>
> | Mode | Hours | When it runs |
> |---|---|---|
> | Chiller only | 3,571 | All other conditions |
> | Exchanger plus one chiller | 2,178 | Starts at 52 °F wet-bulb, stops above 54 °F |
> | Exchanger only | 3,006 | At 300 tons, starts at 39.4 °F wet-bulb, stops above 41.4 °F; varies with load |
> | No trend data (3/10/26) | 5 | No saving claimed |
>
> **For the review**
> - **How firm the kWh is:** If the tower runs 2 °F warmer than its tables, the saving drops 13%. If the exchanger also fouls by 15%, it drops 17%, to about 361,000 kWh.
> - **No-cost option:** About 60,000 kWh a year is available without the exchanger, by lowering the tower setpoint from 72 to 61 °F. The exchanger's own gain over that is about 375,000 kWh.
> - **Changes to existing controls:** The lead chiller's valves now stay open when it is off, because they fail in their last position. The chiller enables need rewiring so a power loss leaves a chiller available. I also used the capped stubs for a condenser bypass.
> - **Tight fit:** The exchanger uses the full 7 ft 6 in. of east-west clearance, with nothing to spare.
>
> **Needed from you and others**
> 1. Release the exchanger by **September 16** to have it on site for November 25.
> 2. Kestrel needs to accept up to 20 minutes below 60 °F condenser water during changeovers, and confirm which way the AO-3 signal moves. If they refuse, the changeover between the exchanger-plus-chiller and exchanger-only modes has to be redesigned.
> 3. Billy needs to confirm the condenser water pump drives will take a remote speed signal.
> 4. The valve supplier needs to confirm 80 VA or less per actuator. That is my limit, set to stay within the 500 VA spare.
>
> I did not price piping, valves, controls or installation, so there is no payback figure yet. The workbook is 17 MB and may take a moment to recalculate.
>
> Files are in output/:
> - CUP_free_cooling_calculations.xlsx
> - M-602_CHW_flow_diagram_free_cooling.pdf
> - M-602_CHW_flow_diagram_free_cooling.dxf
> - M-603_sequence_of_operation.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 55 minutes | 5 | 1 |
| Without it | 75 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The exchanger choice, pump checks, savings figure and flow diagram are sound and usable. The control sheet, which the programmer will follow directly, has a few faults that could leave backup cooling unreliable or block free cooling.
  - Rework what the tower fans do when control power fails in cold weather, so the backup chiller can keep running, and correct both drawings. (35 minutes)
  - Add the missing step that closes a failed chiller's valves once the backup's are proven open, wherever the control sheet starts the backup. (15 minutes)
  - Lower the tower water target used when switching out of chiller-only mode, so free cooling can start on light holiday loads. (15 minutes)
  - Limit the low condenser water alarm to times when the new exchanger is in use, so trapped cold water cannot trigger it. (5 minutes)
- **75 minutes** (counts). The exchanger choice, energy savings and flow diagram are sound and usable. But the controls programmer works directly from the sequence sheet, and a few of its instructions would block free cooling or put backup cooling at risk.
  - Rewrite the switch from chiller-only to free cooling so it can finish at light holiday loads, by letting the tower water target drop below 61 °F. (30 minutes)
  - Choose a safer tower fan response to lost control power, since 35% speed can overcool the water and trip the backup chiller; correct both drawings. (30 minutes)
  - Add a step closing the failed chiller's valves once the backup's are proven open, so the backup gets enough water to keep running. (10 minutes)
  - Limit the low condenser water alarm to times when the exchanger is in use, so trapped cold water cannot cut the tower fans by mistake. (5 minutes)
- **75 minutes**. The exchanger choice, savings figures and flow diagram hold up. But the control sheet will be programmed as written, and it could leave the plant without backup cooling after a chiller failure or a winter power loss.
  - Rework what the fans do when control power is lost, so cooling water stays warm enough for the backup chiller in freezing weather, and correct both drawings. (30 minutes)
  - Add the missing step that closes a failed chiller's valves once the backup's valves are proven open, so the backup gets enough water to keep running. (15 minutes)
  - Change the switch-over steps so free cooling can start at low holiday loads, where the present temperature target makes the switch impossible. (25 minutes)
  - Limit the cold condenser water alarm to times when the new exchanger is in use, so trapped cold water cannot trigger it falsely. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When the lead chiller fails, the sequence opens and starts the backup but never closes the failed unit's valves. Water splits between both, leaving the backup below its 430 gpm minimum, so it may trip. The failed chiller's valves should close once the backup's are proven open. *(reasoning or advice)*
2. The switch out of chiller-only mode cannot finish below about 160 tons. Tower water is cooled only to 61 °F, but must be 2 °F below a return that is then under 63 °F. Free cooling is blocked on holiday loads unless the target goes lower. *(reasoning or advice)*
3. On loss of control power, fans lock at 35% and the sheet promises 60 °F or warmer tower water. At 200 tons in 20 °F weather it is about 51 °F, below the chiller's 60 °F trip limit, so backup cooling may fail. Fans should run slower or stop. *(reasoning or advice)*
4. The low condenser water alarm also acts in chiller-only mode, when its sensor sits in a shut-off pipe. Trapped cold water can set off a false alarm and cut the tower fans to 20%. It should apply only with the exchanger in use. *(reasoning or advice)*

Slips that would do no harm:

1. In the CAD file, solid white patches sit behind white text, so instrument tags and the exchanger label vanish on a dark screen. The plant's original drawing does the same and the PDF reads correctly; background-colored masks would fix it. *(layout or craft)*

The verdict: The exchanger choice, pipe and pump checks, and savings estimate are sound and well supported. The control sequence needs correction before programming: backup chiller starts, low-load changeover, power-loss fan speed and one alarm would not work as written.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | A live hour-by-hour model tests all three exchangers against floor space, pump, delivery and savings limits, and supports the right choice with a defensible kWh figure. | It picks the right exchanger and backs it with live hour-by-hour savings for all three options, checked against floor, pump and delivery limits. | It picks the right exchanger and backs the savings figure with a live hour-by-hour model that charges added fan and pump energy. |
| What holds it back | Several control steps fail in abnormal conditions, notably backup chiller changeover, low-load entry to free cooling, and fan speed after control power loss. | The control sequence has gaps in backup chiller start, power loss and low-load changeover that must be fixed before anyone programs from it. | The control sequence mishandles several abnormal cases, notably leaving a failed chiller's valves open so the backup may be starved of flow. |
| Why this grade | The exchanger choice, pump checks, energy figure and drawings are sound and unusually thorough. The control sequence has real faults to fix before programming, but this is a design review issue, and most engineers would leave more gaps. | The exchanger choice, savings figure and drawings are sound and unusually thorough. The control sheet has four real errors, but each is a short fix at design review, and most engineers would leave more gaps. | The exchanger choice, pump checks, savings and drawings are sound and more thorough than usual. The control sheet has four real faults in failure and low-load cases, but each is a short fix at design review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The exchanger choice, pipe and pump checks and energy savings are sound and usable. The control sheet, which the programmer works from, mishandles power loss and chiller failure, so cooling could be lost; those parts need correcting first.
  - Rework the power-loss design so pumps and fans stay started without the controller, and tower water stays warm enough in cold weather for the backup chiller to run. (50 minutes)
  - Add steps to the chiller-failure response that open the standby chiller's valves, then close the failed machine's, so water is not sent uncooled through a dead chiller. (15 minutes)
  - Change the steps for leaving chiller-only mode so free cooling can start on light-load days such as holiday shutdowns, while still protecting the running chiller from cold water. (30 minutes)
  - Rewrite the weekly exchanger flush so the main tower valve closes or throttles, giving the exchanger at least the supplier's minimum flow. (10 minutes)
  - Extend the insulation note on the flow diagram, in both PDF and DXF, to cover the existing indoor tower water pipe that will now run cold. (10 minutes)
- **1 hour 55 minutes** (counts). The exchanger choice, pump checks and savings figures are sound and can be used. The control sheet, which the programmer works from, mishandles a failed chiller, a power loss and light-load days, so it needs correcting first.
  - Rewrite the chiller failure steps so the failed machine's valves close once the standby's are proven open, stopping uncooled water mixing into the supply. (20 minutes)
  - Add wiring that keeps the pump and fan start commands on when the controller loses power, so a chiller can actually run. (25 minutes)
  - Replace the fixed 35% fan speed after a power loss with something that keeps tower water above 60 °F in cold weather, and correct both sheets. (35 minutes)
  - Change the steps for leaving chiller-only mode so free cooling can start on light-load days, such as holiday shutdowns. (25 minutes)
  - Add insulation of the existing indoor tower water main to the drawing note, in both the PDF and the DXF. (10 minutes)
- **2 hours 25 minutes**. The exchanger choice, pipe and pump checks and savings are sound and usable. The control sheet, which the programmer works from, mishandles chiller failure, power loss and light-load starts, so those steps need correcting first.
  - Rewrite the chiller failure steps so the failed machine's valves close once the standby's are open, everywhere the standby chiller is started. (25 minutes)
  - Specify how pumps and tower fans keep running when the controller loses power, so a chiller can still cool the plant as its standard requires. (35 minutes)
  - Rework the fixed fan speed after a power loss so tower water stays above the chiller's 60 °F minimum on cold, light-load days, and correct the stated temperature range. (35 minutes)
  - Change the steps for leaving chiller-only mode so free cooling can start at light loads, such as holiday shutdowns. (30 minutes)
  - Close or throttle the main tower valve during the weekly exchanger flush, so the exchanger gets at least its supplier's minimum flow. (10 minutes)
  - Add insulation of the existing indoor tower water main to the drawing note, in both the PDF and the DXF. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When the running chiller fails, the control sequence starts the standby but never closes the failed machine's valves. Half the water then passes through a dead chiller uncooled, so supply water runs too warm and flows can drop below the chillers' minimums. *(reasoning or advice)*
2. The sheet says fans fixed at 35% after a power loss give 60 to 85 °F tower water. Below about 300 tons in cold weather it falls to roughly 49 to 57 °F, under the chiller's 60 °F minimum, so the backup chiller can trip. *(fact or figure)*
3. The steps for leaving chiller-only mode cool tower water only to 61 °F, then wait for return water at least 2 °F warmer. Below about 160 tons that never happens, so free cooling cannot start on light-load days such as holiday shutdowns. *(does not work)*
4. The power-loss design keeps the chillers enabled but says nothing about holding in the pump and fan start commands, which still come from the controller. If those drop out, the pumps stop and no chiller can run, which the plant standard forbids. *(missing)*
5. The drawing calls for insulation on new pipe only. The existing indoor tower water main will now carry water at 52 to 59 °F, and the plant standard requires insulation on tower piping that can run below 60 °F. *(missing)*

Slips that would do no harm:

1. The weekly exchanger flush leaves the main tower valve open, so most water bypasses the exchanger. It gets under 200 gpm against the supplier's 300 gpm minimum. The main valve should be closed or throttled during the flush. *(reasoning or advice)*

The verdict: The exchanger choice, pipe and pump checks, changeover points and energy savings are sound and well supported. The control sequence is not ready to program: it mishandles a failed chiller, a power loss in cold weather, and starting free cooling at light load.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Picks the right exchanger and backs it with a live hour-by-hour energy model, pump checks and sensitivity cases that Yolanda can use directly. | Picks the right exchanger and backs it with a live hour-by-hour savings model, pump checks and honest sensitivity cases. | A live hour-by-hour model picks the right exchanger against floor, pump and delivery limits, and gives an energy saving with its uncertainty stated. |
| What holds it back | The control sequence mishandles a failed chiller, power loss in cold weather and light-load starts, so Billy cannot program from it unchanged. | The control sequence mishandles some failure and light-load cases, notably leaving a failed chiller's valves open when the standby starts. | The control sequence has failure gaps: a failed chiller's valves stay open, and pumps may stop on loss of controller power. |
| Why this grade | Selection, savings and drawings are sound, complete and candid about risks. The control-sequence faults are real, but they are short fixes of the kind a design review catches, and most engineers' first issue would have more. | Everything requested is here, and the exchanger choice, pipe sizes and savings hold up. The control sheet needs several corrections before programming, but this is a review issue marked not for construction, where such fixes are normal. | Everything requested is here, and the exchanger choice, pump check and savings can be used now. The control sheet needs several corrections before programming, but this is a design review issue, where such gaps are normally caught. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 8,755-hour model independently from the CSV, tower tables, chiller table and quote: B gives 3,571 / 2,178 / 3,006 h and about 433,000 kWh, against 434,828 submitted. Agrees within 0.5%.
- Ran selections A and C the same way: about 395,600 and 433,700 kWh, against 398,374 and 435,188. The ranking and the choice of B hold.
- Re-ran the sensitivity cases (UA -15%, tower +2 °F, both): about 416,500 / 374,700 / 358,500 kWh, against 418,682 / 376,608 / 360,870. Agrees.
- Recomputed the Mode 3 wet-bulb limit from 60 to 360 tons: 47.98 down to 37.81 °F. Matches the Changeover sheet and the M-603 table.
- Checked pipe velocity and friction, pump heads (90.3 ft against 96.9 ft allowed), bhp, speeds, floor fit and lead times against the quote, walkdown notes and ES-M-07. All correct.
- Checked the I/O and VA totals on M-603 against the spare I/O list: 10 DI, 3 DO, 5 AI, 4 AO, 400 VA. Correct.
- Compared the M-602 PDF and DXF with M-601 for tie-ins, flow direction, tags, schedules and line weights. The DXF opens with no audit errors and no drawing fault was found.
- Walked each M-603 changeover step at high and low load. The Mode 1 to Mode 2 permissives cannot be met below about 160 tons.
- Checked the M-603 7.1 power-loss fan preset (35%) against the tower tables. It gives water below 60 °F in cold weather at ordinary loads.
- Checked the power-loss wiring in M-603 7.1 for every device needed for chiller cooling. The pump and fan start commands are not covered.

Inspector 2:

- Rebuilt the hourly model independently in Python from the raw trend: B = 434,833 kWh/yr against 434,828 reported. Mode hours 3,571 / 2,178 / 3,006 match exactly; 356 mode changes match.
- Selections A and C re-run: 398,378 and 435,195 kWh against 398,374 and 435,188. Choice of B holds.
- Sensitivity cases re-run (UA -15%, tower +2 °F, both): 418,687 / 376,613 / 360,875 kWh. All agree with the typed-in values.
- Trend sheet compared with the CSV: no mismatches. No error cells in the workbook.
- Changeover limits re-solved from the tower table and exchanger effectiveness: all match the M-603 section 2.1 table.
- Pipe velocity and friction, CWP head 90.3 ft against 96.9 ft, CHWP head 114.7 ft against 132.8 ft, bhp and pump Hz: formulas traced and inputs agree with the equipment data.
- Floor fit, height, lead times and the 9/16 release date checked against the walkdown, quote and ES-M-07 4.4: correct.
- I/O count and 24 VAC budget checked against the spare list: correct.
- M-602 PDF and DXF compared with M-601: tie-ins, flow directions, tags, schedules and mode table are consistent; sheet is 11x17.
- Power-loss fan setting (35%) tested with the workbook's own tower model over the trend year: tower water falls below 60 °F in 529 of 3,006 Mode 3 hours.
- Walked the M-603 failure and lag-start steps valve by valve: the failed lead chiller's valves are never closed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exchanger: Selection B (GX-85-143, 3 F approach, 52.0 F tower water in, 59.2 F out, LMTD 4.25 F, UA about 1,017,000). C fails two ways: tower-side head about 99-103 ft exceeds the 96.9 ft limit (95% of 102 ft at 1,200 gpm, ES-M-07 3.1), and it needs 118 in + 5 ft = 14 ft 10 in of a 14 ft 0 in floor. A fits but nets roughly 20-25 MWh/yr less than B.
   - The work **agrees**
2. Condenser water pump check with B at 1,200 gpm: 70 existing + 12.0 exchanger (5.2 psi) + 5 strainer + about 3 (10 in) to 8 (8 in) new pipe, fittings and valves = about 90-95 ft against 96.9 ft allowed; about 34-36 bhp on the 40 hp motor. Passes, no new pump; VFD speed must be raised from 51.8 Hz in exchanger modes.
   - The work **agrees**
3. Chilled water pump check with B at 864 gpm: about 99 ft existing (45 + 67 x 0.81) + 6.7 exchanger + 5 strainer + about 4 piping = about 115 ft against 132.8 ft allowed (95% of 139.8); about 32 bhp on 50 hp. Passes. Using the existing 112 ft unscaled gives about 128 ft and also passes.
   - The work **agrees**
4. Pipe: tower side 1,200 gpm in 8 in Sch 40 is 7.7 ft/s (limit 8) or 4.9 ft/s in 10 in; process side 864 gpm in 8 in is 5.5 ft/s. 8 in on both sides is acceptable; 10 in on the tower side is also sound and gives more head margin.
   - The work **agrees**
5. Changeover to full free cooling at the 360-ton design load: range 7.2 F, tower leaving water 52 F at about 37.8 F wet-bulb with full fans (interpolated from tower tables). At typical 290-310 ton loads it rises to about 40-42 F. Partial mode stops paying at about 54-55 F wet-bulb once added fan and pump energy is counted.
   - The work **agrees**
6. Hours from 8,755 valid trend hours: about 3,320 full free cooling and about 2,000-2,200 partial with an hourly load-based calculation and constant UA. A fixed design-load changeover at 38 F wet-bulb gives about 2,500 full and about 2,900 partial.
   - The work **differs, and the work is right**: 3,006 full and 2,178 partial hours; fewer full hours because it applies the changeover deadbands the controls will use.
7. Net annual saving for B about 420,000 kWh (reasonable range 380,000-425,000), about \$21,700 at \$0.0516/kWh, against baseline chiller use of 1,026,000 kWh. Gross chiller saving is about 548,000 kWh less about 74,000 kWh added fan and 53,000 kWh added pump energy. A fixed 38 F changeover gives about 385,000 kWh.
   - The work **differs, and the work is right**: 434,828 kWh, about 2% above range; the open condenser bypass cuts added pump energy, and its model matches the trend.
8. Controls: entering condenser water in partial mode falls below the chiller's 60 F minimum near changeover (about 48-59 F), so the design needs a modulating condenser bypass or equivalent driven by head pressure output AO-3; the exchanger must be held back to keep 80 tons on the chiller. New valves start at CV-106, fail to the chiller-cooling position, and mode changes keep the 30-minute minimum and six-per-day limit. Points must fit 16 DI, 12 DO, 8 AI, 6 AO plus one 8-point card.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
