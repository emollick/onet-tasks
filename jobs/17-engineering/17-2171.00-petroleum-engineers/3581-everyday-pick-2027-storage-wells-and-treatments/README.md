# Pick 2027 storage wells and treatments

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › everyday assignment for O\*NET task 3581

> **O\*NET task:** Analyze data to recommend placement of wells and supplementary processes to enhance production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend which two new gas storage wells to drill and which four existing wells to treat so the field can meet its winter delivery target. |
|:---|:---|
| Employer (invented) | Roaring Brook Energy Corp., Scranton, PA (natural gas utility with underground storage) |
| To hand over | Excel workbook and one-page PDF map |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 23) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maria Hawkins <mhawkins@roaringbrookenergy.com>  
> **To:** Natalie Mitchell <nmitchell@roaringbrookenergy.com>  
> **Date:** Tuesday, September 15, 2026, 8:12 AM  
> **Subject:** Hopper Run: where do the 2027 wells go?
>
> Morning Natalie,
>
> Hope the drive in wasn't too bad with the paving on 81. Capital planning is next Thursday the 24th and I owe them our Hopper Run picks, so this one's yours if you can get it to me by Monday.
>
> Short version: Amber needs 98 MMcf/d out of Hopper Run on a late-February design day and I don't think the field can do it any more. We have room for two new wells and four well treatments next summer. Please work out what the field can make today, then tell me which two of Wanda's eight staked locations to drill, and which four wells to treat and with what. Give me a backup location too, since something always happens.
>
> Oh, and Lucas is still pushing the low-suction restage. I need a straight answer: do the wells and treatments get us to 98 without it, and what would it add on top?
>
> What I need back:
>
> 1. An Excel workbook with the recommendation on the first tab, short enough that I can talk from it, and your work behind it (well ratings, all eight locations, treatment picks, field total before and after). Live formulas please, because Amber will change the inventory on us.
> 2. A one-page map, PDF, 11x17, showing the two picks, the backup and the four treatment wells. This goes up on the screen.
>
> Everything's attached. The planning basis has the rules we all agreed to in August. Ravi's grid is the current one, and his base map is there as both DXF and PDF. Larry's fall tests are the latest we have; this year's aren't until late October.
>
> Don't worry about dollars, Joseph is doing the AFEs once he has your list.
>
> Thanks! And remind me I still owe you a lunch.
>
> Maria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HR\_2027\_planning\_basis.pdf](inputs/HR_2027_planning_basis.pdf) · PDF, 5 KB
- [HR\_2027\_staked\_locations.xlsx](inputs/HR_2027_staked_locations.xlsx) · Excel workbook, 6 KB
- [HR\_backpressure\_tests\_fall\_2025.xlsx](inputs/HR_backpressure_tests_fall_2025.xlsx) · Excel workbook, 9 KB
- [HR\_base\_map.dxf](inputs/HR_base_map.dxf) · CAD drawing (DXF), 139 KB
- [HR\_base\_map.pdf](inputs/HR_base_map.pdf) · PDF, 61 KB
- [HR\_oriskany\_grid\_250ft.csv](inputs/HR_oriskany_grid_250ft.csv) · CSV table, 64 KB
- [HR\_shut\_in\_pressure\_surveys.xlsx](inputs/HR_shut_in_pressure_surveys.xlsx) · Excel workbook, 8 KB
- [HR\_well\_master.xlsx](inputs/HR_well_master.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hopper\_Run\_2027\_map\_11x17.pdf](output/Hopper_Run_2027_map_11x17.pdf) · PDF, 106 KB
- [Hopper\_Run\_2027\_program.xlsx](output/Hopper_Run_2027_program.xlsx) · Excel workbook, 176 KB

Hopper\_Run\_2027\_map\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hopper_Run_2027_map_11x17.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Maria,
>
> The workbook and the 11x17 map are ready. You're right about the field: it makes 80.5 MMcf/d today on the design day. Two new wells and four treatments bring it to 101.3, which is 3.3 over the 98 Amber needs.
>
> **Drill**
> - **27-B:** 8.5 MMcf/d on the East lateral. The owner wants work to start after first cutting, in mid-June.
> - **27-D:** 5.8 MMcf/d on the West lateral. Land lists no seasonal limit, so it can go first.
> - **Backup, 27-H:** 4.0 MMcf/d on the South lateral. Its access crosses a stream and needs a GP-7 permit.
>
> **Treat**
>
> | Well | Problem | Treatment | Gain, MMcf/d |
> |---|---|---|---|
> | HR-2 | Scale | Acid wash | 2.3 |
> | HR-12 | Scale | Acid wash | 1.5 |
> | HR-11 | Fill | Cleanout | 1.4 |
> | HR-6 | Compressor oil | Solvent soak, then acid | 1.3 |
>
> **Lucas's restage:** we don't need it to reach 98. It would add 6.7 on top, for 108.0. On its own, it only gets today's field to 85.9.
>
> **Before Thursday**
> - **The margin is thin.** The ratings come from the fall 2025 tests. If wells keep declining at their past average, about 3.5 MMcf/d is gone by February 2028, which uses up the margin. This check is mine, not part of the planning basis. I'd keep the restage request ready until Larry's October tests are in, since approval is needed by December.
> - **Inventory matters more than anything else.** Each 0.1 Bcf is worth about 1.5 MMcf/d. The plan holds 98 down to 10.78 Bcf, or 10.31 with the restage. Change the yellow cell on the first tab and everything recalculates.
> - **The backup fully covers only one pick.** If we lose 27-D, 27-H still gets us to 99.5. If we lose 27-B, 27-H gets us to 96.8, which is 1.2 short. 27-C would make 98.8 in that case, but its trees must be cleared by March 31. It is too close to 27-B to replace 27-D.
>
> **Question for Wanda and field operations**
> - Can 27-A tie into the South lateral? It has the best rock on the list, but Land ties it to Central, which has room for only 1.9 of its 9.1 MMcf/d. On Ravi's map, South is slightly closer and has room for all of it. If that works, 27-A with 27-B makes 104.6 and beats my picks. Nobody has checked a route, so I didn't count on it.
>
> The totals assume every well is flowing on the design day.
>
> Files are in output/:
> - Hopper_Run_2027_program.xlsx
> - Hopper_Run_2027_map_11x17.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 5 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The well picks, backup, treatments and field totals follow the agreed rules and hold up when checked. The restage question gets a straight answer. The remaining faults are cosmetic or affect only later test updates, not this decision.
- **Nothing** (the middle answer). The picks follow the agreed rules, today's field total matched my own recalculation, and the summary updates when inventory changes. The map reads clearly. Remaining faults are cosmetic or only matter when October's tests are loaded.
- **Nothing**. The picks, treatments and restage answer follow the agreed rules, and the workbook updates correctly when inventory changes. The flaws are cosmetic, or affect only October's test results and show up as obvious errors with a quick fix.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. On the Well\_Tests tab, copy the calculation columns (L to S) down from row 128 to row 400, then paste in a trial round to check the ratings and totals work.
- **5 minutes** (counts). On the well tests sheet, copy the calculation columns (L to S) down from row 128 to row 400, then paste in trial tests to check the ratings and totals still work.
- **10 minutes**. On the well tests tab, copy the calculation columns (L to S) from row 128 down to row 400, then paste in a trial round to confirm ratings and totals still work.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says October's well tests can be added below the old ones, with formulas reading to row 400. The calculation columns stop at row 128, so a full round turns ten wells' ratings and the headline totals into errors. They should be filled down. *(does not work)*

Slips that would do no harm:

1. When inventory is raised to 11.5 Bcf or more, the Locations tab says the Central pipeline 'can take only -0.3' for 27-A and 27-F. It should say zero, or that the line is full. *(wording)*
2. On the map, the end of the 'Central lateral' label is hidden at HR-14, the plugged-well cross at HR-9 is half covered, and several depth contours break off with no label in the gap. Labels should sit clear and contours run unbroken. *(layout or craft)*

The verdict: The well picks, treatments, field totals and restage answer are right and clearly explained, and changing the inventory works. The main fault is that loading October's tests as instructed breaks the workbook; the map also has small drafting flaws.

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
| What it does best | It picks the right wells and treatments under every agreed rule, with live formulas and a first tab Maria can talk from. | It picks the right wells and treatments under every planning rule and shows honestly how thin the 3.3 MMcf/d margin is. | It picks the right wells and treatments under pipeline limits, answers the restage question plainly, and warns how thin the margin is. |
| What holds it back | Adding October's tests as instructed breaks ten well ratings and the headline totals, because the calculation columns were not filled down. | Adding October's well tests as the workbook instructs breaks ten ratings and the headline totals, because calculation columns were not filled down. | Adding October's tests as the workbook instructs breaks ten wells' ratings and the headline totals until someone fills the formulas down. |
| Why this grade | The picks, backup, treatments and restage answer are sound, and the thin margin is stated honestly. The October loading fault is real but shows as obvious errors, is quickly fixed and doesn't affect next week's meeting. | The picks, treatments and restage answer are sound, live to inventory changes, and ready to present. It also covers losing a pick and well decline. The October fault is real but comes after the meeting and is quickly fixed. | The picks follow every agreed rule and the totals respond to inventory changes. It also covers losing a pick and well decline. The October-test fault is real but visible, quickly fixed, and does not affect this decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The picks, treatments, backup and restage answer follow the agreed rules and the source data. The map faults are cosmetic. The October test rows only need formulas copied down later, and any miss shows as obvious errors.
- **Nothing** (the middle answer). I recalculated the main figures and they hold: the picks follow the agreed rules and the totals update when inventory changes. The map blemishes mislead nobody, and the October-test formulas only need copying down later.
- **Nothing**. The picks, treatments and restage answer follow the agreed rules and hold together, and changing the inventory works. The map flaws are cosmetic. The October-test gap comes after this meeting, shows up plainly and takes moments to fix.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the well tests tab, copy the calculation columns from row 128 down to row 400, then paste in a trial full test round to confirm ratings and totals still work.
- **10 minutes** (counts). On the well tests tab, copy the calculation columns down from row 128 to row 400, then paste in a trial round of tests to confirm ratings and totals still work.
- **10 minutes**. On the well test sheet, copy the calculation columns down from row 128 to row 400, then paste in a full trial round to confirm ratings and totals work, and remove it.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says to add the October well tests below the old ones, but the supporting formulas run out after 40 rows and a full round needs about 80. Following the note turns eleven well ratings and the front-page totals into errors. *(does not work)*

Slips that would do no harm:

1. On the map, the end of the "Central lateral" pipeline label is hidden under the HR-14 well label. It should be moved clear, as the other three pipeline labels are. *(layout or craft)*
2. Several depth contour lines on the map break off and restart in the south-east part of the field. The gaps were left for depth labels on the original base map, but those labels were moved, so the breaks look like errors. *(layout or craft)*

The verdict: The well picks, treatments, backup and restage answer are all sound, clearly explained and match the source files. The one real fault is that loading October's well tests as instructed fills the workbook with errors; the map has small labelling flaws.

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
| What it does best | It picks the right wells and treatments, gives a straight answer on the restage, and the first tab updates correctly when inventory changes. | It picks the right wells and treatments, answers the restage question directly, and shows how thin the margin is. | It picks wells and treatments that respect every planning rule and pipeline limit, and gives a straight, well-supported answer on the restage. |
| What holds it back | Following its own note for loading the October tests breaks eleven well ratings and the front-page totals, because the helper formulas stop too early. | Adding the October tests as the workbook instructs produces errors, because the supporting formulas stop after about 40 new rows. | Following the workbook's own note for loading October tests produces errors, because the supporting formulas stop after about 40 new rows. |
| Why this grade | My recalculation matched its field totals, and the picks avoid the pipeline-limit trap. It warns honestly about the thin margin. The October loading fault is real but shows up as obvious errors, is easily fixed, and doesn't affect Thursday's meeting. | The field total matched my independent recalculation, and the picks respect every agreed rule. It warns about ageing tests and backup limits. The October update fault is real, but obvious, quickly fixed and irrelevant to Thursday's meeting. | The picks, totals and restage answer hold up and can be used Thursday. It also warns how thin the margin is. The October loading fault is real, but visible, fixable and outside this week's decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated all 20 wells from the raw fall tests (void HR-17 test and unstabilised HR-15/HR-22 points left out): 80.49 MMcf/d today, 85.85 with the restage. Both match.
- Refitted shut-in pressure to the 21 surveys: 1,048.4 psig at 11.00 Bcf. Matches.
- Interpolated the Geology grid at all eight stakes and refitted the kh trend: 27-A 9.14, 27-B 8.45, 27-D 5.82, 27-H 4.01. All match.
- Checked spacing, fault and gas-water contact rules: 27-E fails (46 ft above contact), 27-G fails (1,063 ft from HR-23), 27-B and 27-C are too close (1,051 ft). The work says the same.
- Recomputed treatment shares and gains: 65% scale, 50% oil, 75% fill. The four picks and their gains match, and HR-14, HR-15 and HR-22 are handled correctly.
- Ran all 1,764 combinations of pairs and treatments with lateral limits: 27-B and 27-D with HR-2, 6, 11 and 12 is the best at both suctions, at 101.26 and 108.01.
- Checked the break-even inventories (10.78 and 10.31 Bcf), the backup cases (99.5, 96.8, 98.8) and 27-A to South (104.6; 1,741 ft against 1,911 ft). All match.
- Checked the source data copied into the workbook (tests, grid, well master) against inputs: identical.
- Recalculated the workbook at 8.5, 10.1, 10.5 and 12 Bcf, and with other picks and a changed lateral: results and warning text update correctly with no errors.
- Loaded a full set of 84 new test rows as the Well\_Tests tab instructs: the ratings fail with #DIV/0! and the first tab breaks.
- Checked the map: one 11x17 page, with picks, backup, treatment wells, callout figures and 1,200 ft circles correct and readable.

Inspector 2:

- Field today rebuilt from the raw fall 2025 tests (void HR-17 test and unstable HR-15/HR-22 points dropped) and the 21-survey pressure fit: 80.49 MMcf/d at 400 psig. Matches.
- Program total, restage total and lateral caps recalculated independently: 101.26 and 108.01. Matches.
- All eight locations checked for grid values, height above contact, fault distance and spacing. 27-E (46 ft above contact) and 27-G (1,063 ft from HR-23) are correctly ruled out, and 27-B/27-C are 1,051 ft apart. Matches.
- Every allowed pair run with every set of four treatable wells: 27-B + 27-D with HR-2, HR-12, HR-11 and HR-6 is the best at 11.00 Bcf at both suctions. Matches.
- Treatment shares recalculated from job history: 65% scale, 50% oil, 75% fill. HR-14, HR-15 and HR-22 are handled correctly. Matches.
- Loss-of-pick cases (99.5, 96.8, 98.8) and 27-A on the South lateral (104.6) recalculated. Matches.
- Notes figures checked: 100.8 to 101.7 range, 10.25 Bcf crossover, 1,764 combinations, individual-well-pressure check. All hold.
- Inventory cell changed to 8.5, 10, 10.5, 10.9, 11.5 and 12.5 Bcf and recalculated in LibreOffice: totals and text update with no errors.
- Copied test data and geology grid compared with inputs: no differences.
- Followed the Well\_Tests instruction for loading a new season of tests with an 84-row set: the workbook fails with #DIV/0! on 11 wells and on the first tab.
- Map checked for page size (11x17), scale bar, well and stake positions, 1,200 ft circles and callout values: correct. One lateral label is partly covered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design-day field shut-in wellhead pressure at 11.00 Bcf is about 1,049 psig (1,062-1,063 psia), from the survey inventory-pressure trend. With 440 psig (453.7 psia) flowing, the pressure-squared difference is about 0.923 million psia^2.
   - The work **agrees**
2. The field makes about 80.6 MMcf/d today (about 80-81), against 98 needed: short about 17.4. Found by fitting C and n to each of 20 wells' fall 2025 tests, using the HR-17 retest of 11/12 and leaving out the unstabilised first points on HR-15 and HR-22. By lateral: West 17.9, Central 30.6, South 13.9, East 18.2. Reference total is about 103.4.
   - The work **agrees**
3. New-well trend: reference design-day rate is about 0.033 x kh^0.93. Location rates in MMcf/d: 27-A 9.0, 27-B 8.3, 27-C 5.9, 27-D 5.8, 27-E 3.4, 27-F 4.7, 27-G 5.4, 27-H 4.0 (a few percent either way by fit and grid interpolation).
   - The work **agrees**
4. Drill 27-B and 27-D, adding about 14.2 MMcf/d. 27-A has the best kh but the Central lateral has only about 1.9 MMcf/d of room (32.5 limit less 30.6), which also limits 27-F. 27-E is only 46 ft above gas-water contact (60 needed). 27-G is 1,063 ft from HR-23 and about 1,180 ft from HR-6 (1,200 needed). 27-B also sits in the east end, where spring 2026 shut-in pressures ran about 30-80 psi above field average, a sign of poorly drained gas.
   - The work **agrees**
5. Backup: 27-C is the natural replacement for 27-B (program still about 98.8), but is about 1,050 ft from 27-B so cannot be drilled with it. If 27-D is the one lost, 27-H is the valid replacement (about 99.5). 27-H in place of 27-B gives only about 96.9. Either backup is acceptable if this is explained.
   - The work **agrees**
6. Treat HR-2 (acid wash for scale, +2.3), HR-12 (acid wash for scale, +1.5), HR-11 (cleanout for fill, +1.4) and HR-6 (solvent soak plus acid for compressor oil, +1.3), about 6.5 MMcf/d in all. Average recovery of lost rate from job history: scale acid 65%, fill cleanout 75%, solvent plus acid 50%, straight acid on oil 16%, acid on wells making water about 6%. HR-15 and HR-22 are left out for water, HR-14 for casing metal loss. Next best is HR-1 at about +0.75.
   - The work **agrees**
7. After the program the field makes about 101.3 MMcf/d, about 3.3 above the 98 target, with every lateral inside its limit (West about 27.3 of 31, East about 28.0 of 32, South about 15.3 of 26, Central 30.6 of 32.5). Wells alone give about 94.7 and treatments alone about 87.1, so both are needed.
   - The work **agrees**
8. The low-suction restage is not needed to reach 98. At 275 psig suction (335 psig flowing) it adds about 5.4 MMcf/d to today's field (to about 85.9, so it cannot close the gap alone) and about 6.6-6.8 on top of the program (to about 108), all laterals still within limits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
