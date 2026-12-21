# Prepare a vacuum pump assembly traveler

[All jobs](../../../README.md) › [Production](../../README.md) › [Engine and Other Machine Assemblers](../README.md) › everyday assignment for O\*NET task 13962

> **O\*NET task:** Read and interpret assembly blueprints or specifications manuals, and plan assembly or building operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the full assembly of a remanufactured paper mill vacuum pump and complete the shop traveler, with settings from measured parts and a parts kit list. |
|:---|:---|
| Employer (invented) | Congaree Vacuum Pump & Machine, Inc., Columbia, SC |
| To hand over | Excel workbook (assembly traveler, fits and settings, kit list) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **45 minutes**, so 93.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 40 minutes, 45 minutes, 45 minutes) |
| Judges from other companies say | Muse Ember: nothing; Gemini 4 Neon: 13 minutes; GPT-6.1 Terra: 1 hour 55 minutes |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Theresa Nakamura  
> **From:** Gerald Graham, Lead Assembler, LR cell  
> **Date:** Thursday, May 14, 2026  
> **Subject:** Job 26-0417, assembly traveler
>
> Ms. Nakamura,
>
> I leave for a field job tomorrow, and you will be taking over the LR cell in my absence. One item on my desk is unfinished: the assembly traveler for job 26-0417, the LR-2430 vacuum pump for Wateree Bend Containerboard. All parts have been inspected and released. Assembly starts Monday, May 18, at 7:00, and the pump must be on the truck on Wednesday, May 27.
>
> Please prepare the complete traveler on our form F-27 and save it as `F-27_26-0417.xlsx`. All three tabs are required:
>
> 1. **Traveler.** Every operation from kit check to crating, in build order, with work instructions, drawing items, tools, settings, hours, planned start and finish, and hold points.
> 2. **Fits and settings.** Worked from the measured parts in the inspection report, not from the drawing dimensions.
> 3. **Kit list.** Everything Stores must pull for this job, with any shortages and the operation where each part is needed.
>
> Jamal Palmer and Leilani Walsh will build from this traveler at the bench. Mr. Palmer has not built an LR-2430 before, so the instructions should stand without someone beside him. Dana Garcia will sign the hold points, Sharon McDonald will pull the kit from your list, and Brian Harper will take his dates from it. You may add rows to the form as needed.
>
> I have left you the following:
>
> - Assembly drawing LR2430-A01 Rev F
> - Assembly specification ES-114 Rev F
> - Work order 26-0417, with the shop schedule
> - Inspection report IR-26-0417
> - Stores stock status
> - Standard hours for the LR series
> - Form F-27, blank
>
> Thank you for seeing this through.
>
> Respectfully,  
> Gerald Graham

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-114\_RevF\_assembly\_spec.pdf](inputs/ES-114_RevF_assembly_spec.pdf) · PDF, 50 KB
- [F-27\_assembly\_traveler\_blank.xlsx](inputs/F-27_assembly_traveler_blank.xlsx) · Excel workbook, 10 KB
- [IR-26-0417\_inspection\_report.xlsx](inputs/IR-26-0417_inspection_report.xlsx) · Excel workbook, 8 KB
- [LR2430-A01\_RevF\_assembly\_drawing.pdf](inputs/LR2430-A01_RevF_assembly_drawing.pdf) · PDF, 137 KB
- [SH-LR\_standard\_hours.xlsx](inputs/SH-LR_standard_hours.xlsx) · Excel workbook, 7 KB
- [WO\_26-0417.pdf](inputs/WO_26-0417.pdf) · PDF, 41 KB
- [stock\_status\_26-0417.xlsx](inputs/stock_status_26-0417.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-27\_26-0417.xlsx](output/F-27_26-0417.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mr. Graham,
>
> The traveler for job 26-0417 is complete on F-27, all three tabs. The plan has the pump crated and on the dock Wednesday, May 27, at 8:30, ahead of the 10:00 truck. It takes 37.5 attended clock hours and 65.5 labor hours, with no overtime.
>
> **Settings from the measured parts** (all nine Table 1 fits are within limits)
>
> | Setting | Planned | Limit |
> |---|---|---|
> | Body gasket, both ends | LR2430-09-20 | The 1/64 standard gives only .0355 total end clearance |
> | Total end clearance | .0435 | .040 - .048 |
> | NDE shim pack | .032 (.020 + .010 + .002) | Four shims at most |
> | NDE end clearance | .0178 | .016 - .020 |
> | DE float | .0675 | .060 min |
> | Rotor oven temperature | 360 deg F, 4 h hold | 450 deg F max |
>
> **Risks to the date**
> - **Friday, May 22, is the only day we have the test stand.** From Wednesday 7:00 until the run test ends Friday at 14:30, there is one hour to spare. The customer should be told the witnessed run is planned for Friday, 12:00 to 14:00.
> - **Body bolts are 10 short.** PO 88402 is due Tuesday morning; we need them Wednesday at 13:30.
> - **Packing is 14 ft short.** PO 88417 is due Wednesday morning; we need it Thursday at 7:00.
> - **There is no spare -20 body gasket.** Stores has two and we use two. No other thickness works, so a third is worth ordering.
>
> **Please answer before you leave tomorrow**
> 1. Is the rotor marked for which end goes to the shaft collar? The drawing does not show vane direction. Op 60 tells the crew to stop and ask if there is no mark.
> 2. Will T-118 pass through the DE stuffing box? I kept it on the shaft until the DE head is on, so the shaft is always supported.
> 3. Where do you sling the rotor to enter it? ES-114 does not say. Op 150 only calls for a level trial lift first.
>
> **My judgment calls**
> - The rotor goes into the cold oven Monday at 14:30. The standard hours give no crew time for loading it, so I added none.
> - The NDE end cover is tightened before the axial check, because its screws clamp the bearing.
> - I entered Ms. Nakamura as preparer, dated May 14. Please change that if it is not right.
> - I set all three tabs to print on 11 x 17.
>
> The file is `output/F-27_26-0417.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 1 |
| Without it | 20 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The calculations, schedule, parts list and build order are sound. But a first-time builder following the bearing steps could seal a ring in the wrong place and choose a jack that does not fit. Both are short text corrections.
  - In both bearing-fitting steps, tell the builder to move the water-throwing ring back to its drawn position and check it is clear before the housing hides it. (10 minutes)
  - Correct the shaft space stated for the supporting jack at both ends, from about 2-1/4 inches to about 1.4, so a narrow enough support is ready. (8 minutes)
- **20 minutes** (counts). The calculations, parts list, schedule and sign-off points are sound. But a first-time builder following the bearing steps could close up a misplaced ring, or find the jack for a heavy shaft does not fit.
  - Add a step at both ends to set the water-throwing ring back to its drawn position and check it clears nearby parts before the bearing housing closes. (10 minutes)
  - Correct the shaft space given for the supporting jack at both ends to about 1.4 inches, and name a jack or support that fits. (10 minutes)
- **23 minutes**. The calculations, parts list, dates and build order hold up against the source papers. Two bearing-fitting instructions would mislead a first-time builder about supporting a heavy shaft and leave a ring out of place, but both are quick corrections.
  - Correct the space given for the jack holding up the shaft during bearing fitting, at both ends, and name a support narrow enough to fit about 1.4 inches. (15 minutes)
  - Add a step at both ends to slide the water-throwing ring back to its drawn position and check it clears, before the bearing housing closes it in. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When fitting each bearing, the builder is told there is about 2-1/4 in of shaft free for the supporting jack. The inner cap just slid on takes up part of that, leaving only about 1.4 to 1.5 in, so a jack chosen to suit may not fit. *(fact or figure)*

Slips that would do no harm:

1. The builder pushes the flinger (the ring that throws water off the shaft) back into the head to make room. No later step returns it to its drawn position or checks it before the housing closes the space. *(missing)*
2. Two guide studs sit in two of the eight bearing housing screw holes at each end, yet the steps go straight to tightening eight screws. They should say to remove the studs first, as the body joint step does. *(missing)*

The verdict: A thorough, usable traveler: the fits, gasket, shims, oven setting, torques, shortages and schedule all check out against the source files. Its weak spot is the bearing steps, which overstate the room for the shaft jack and skip two small instructions a first-time builder needs.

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
| What it does best | Every gasket, shim, clearance and oven setting is correctly worked from the measured parts and carried into clear bench steps with stop limits. | Gaskets, shims, oven heat and bearing float are correctly worked from measured parts and carried into clear bench steps, with a workable day-by-day schedule. | Every fit, gasket, shim and oven setting is correctly worked from the measured parts and carried into clear, scheduled bench steps. |
| What holds it back | At both bearing steps it overstates the shaft space for the supporting jack, so the crew may have to stop and find a narrower one. | It overstates the shaft room for the supporting jack when fitting each bearing, so a builder new to this pump may pick one that won't fit. | It overstates the shaft space for the supporting jack when fitting bearings, so the chosen jack may not fit. |
| Why this grade | The build order, calculated settings, shortages, hold points and dates are right and usable by a first-time builder. The jack-space error would cause a delay at the bench, but most professionals would leave more gaps. | All three tabs are complete, the critical settings are right, both shortages are caught and the dates fit every shop limit. The jack-room error could cost time at the bench but would not spoil the pump. | The gasket, shim, oven temperature, shortages and tight schedule are all right, and a newcomer could follow the steps. The wrong jack space would cause a bench delay, but most professionals would leave larger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The build order, calculated settings, dates and parts list agree with the source papers. The remaining slips, such as jack space, moving the painted pump and when to apply thread compound, are ones the crew would handle on the floor.
- **Nothing** (the middle answer). The settings, parts list, shortages, hours and dates match the source papers, and every inspection stop is in place. The remaining slips are small ones the crew would spot and handle at the bench.
- **Nothing**. The settings, parts list, shortages, dates and sign-off points agree with the measurements and shop schedule. The remaining slips are small: an experienced crew would spot and handle them at the bench without changing the paperwork.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Work out the free shaft length from the drawing, change 2-1/4 in to about 1.4 in with the cap in place in both bearing steps, and name a support narrow enough. (15 minutes)
  - Agree a drying spot with production control, then add a timed step before noon Tuesday for moving the wet pump, with crew and lifting gear, and update the drying step and day plan. (25 minutes)
- **45 minutes** (counts)
  - Re-measure the free shaft length on the drawing with the inner cap in place, then correct both bearing steps to about 1.4 in and name a support narrow enough to fit. (20 minutes)
  - Add a step moving the painted pump out before noon, stating time, crew, lifting method that spares wet paint, and an agreed drying spot; update the drying step and day plan. (25 minutes)
- **45 minutes**
  - Re-measure the free shaft length on the drawing with the inner cap in place, correct it to about 1.4 in both bearing steps, and name a support that fits. (15 minutes)
  - Agree a drying spot with production control, add a step for moving the wet 6,250 lb pump safely before noon Tuesday, and update the drying step and day plan. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The bearing steps at both ends say there is about 2-1/4 in of shaft to place the supporting jack on. The inner bearing cap takes up part of that space, leaving about 1.4 in, so a jack chosen from this figure may not fit. *(fact or figure)*
2. The freshly painted pump is to be left alone until 21:30 Tuesday, but the paint booth is available to this job only until noon. The plan never says when or how to move the wet pump, or where it will dry. *(missing)*

Slips that would do no harm:

1. The drive-end cover screws are fitted on Thursday with no mention of anti-seize, then Friday's step says to tighten them with anti-seize on. The compound should be called for when the screws go in; the torque table does list it. *(reasoning or advice)*

The verdict: The settings, parts list, shortages, build order and schedule are all correct and clear enough to build from. Two things need fixing first: the space given for the shaft jack is overstated, and the wet pump has nowhere to dry after noon.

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
| What it does best | Works every setting correctly from the measured parts, then turns them into step-by-step bench instructions with a trim table for the actual shim reading. | Gasket, shim pack, float and oven temperature are all correctly worked from measured parts and carried into clear bench steps with stop limits. | It works every setting correctly from the measured parts and turns them into step-by-step instructions a first-time builder can follow. |
| What holds it back | It overstates the shaft space for the supporting jack and never says how the wet-painted pump leaves the booth by noon. | It overstates the shaft space for the supporting jack at both bearings and ignores that the wet-painted pump must leave the booth by noon. | It overstates the room for the shaft jack at the bearings and never says how the wet-painted pump leaves the booth by noon. |
| Why this grade | Gasket, shim, oven and schedule figures are right, both shortages are caught, and a newcomer could build from it. The jack-space and wet-paint gaps are real, but a crew would spot and solve them on the floor. | Every key setting checks out, both part shortages are caught, and the schedule fits the shop's limited windows. A newcomer could build from it. The jack space and paint booth gaps can be fixed on the floor. | Gasket, shim, oven and float figures are right, the schedule fits every shop limit, and shortages are caught. The jack space and paint booth gaps are real, but the crew could sort them out on the floor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed TEC for all four gasket sizes from the IR-26-0417 averages: -20 gives .0435 and the others fall outside .040 - .048. Matches.
- Recomputed X .0498, shim pack .032, C .0178, DE clearance .0257 and DE float .0675. All match and are within limits.
- Recomputed all nine Table 1 fits, oven temperature (357.9, rounded to 360), 4 h hold, unbalance 124.8 / 62.4 oz-in, and packing (19.24 in rings, 18 ft). All match.
- Checked the shim trim table and the shop-temperature oven table row by row. Correct, and the trim shims pulled cover every row.
- Checked torque values, pass percentages, crossing sequences, wrench ranges and socket sizes against ES-114 Table 5 and Table 6. Correct.
- Checked standard hours, crew, start and finish times against SH-LR and the shop schedule (lunch, oven, balance stand, TS-1, holiday). Totals of 37.5 clock and 65.5 labor hours are right.
- Checked the paint dry period against the paint booth window. The 12 h dry runs past the 12:00 booth release and no move is given.
- Checked hold points H1 - H6. All are present at the right operations.
- Compared every kit line with the drawing parts list and stock status. Quantities, locations and both shortages (10 bolts, 14 ft packing) are right.
- Checked bolt-hole numbering, suction side by end, shaft height and stuffing-box depths against drawing sheets 1 and 2. Correct.
- Scaled the shaft space between the pushed-in inner cap and the bearing shoulder from the drawing. The traveler's 2-1/4 in is wrong; it is about 1.4 in.
- Viewed all 11 page images. No clipped or overlapping text that loses content.

Inspector 2:

- Recalculated all nine Table 1 fits from IR-26-0417: results and OK calls are right.
- Recalculated TEC .0435, X .0498, shim pack .032, C .0178, DE clearance .0257 and DE float .0675: all right.
- Recalculated oven temperature (357.9, so 360 deg F), 4 h hold, unbalance 62.4 oz-in per plane, and 18 ft of packing: all right.
- Checked the oven table and shim trim table at the band edges: temperatures, packs, the four-shim limit and kit quantities all hold.
- Compared every kit line with stock status and the drawing parts list: quantities, locations and units match. The shortages (10 bolts, 14 ft packing) and due dates are right.
- Summed the hours: 37.5 clock and 65.5 labor match SH-LR. Cost code splits add up.
- Checked the schedule against the shift, lunch, oven, balance stand, test stand, paint booth, holiday and truck limits: it fits.
- Checked torques, three-pass values, bolt orders, wrench ranges, hole 11 position, suction side and seal directions: all right.
- Checked that all six hold points (H1 - H6) sit at the right operations: they do.
- Measured the bearing end layout on the drawing (Detail B at 3:4 and sheet 1 at 1:4) to test the jack space stated in Ops 180 and 190: it does not hold.
- Looked at the page images of all three tabs: text is readable, with no clipped instructions on the pages viewed.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Neon (Google): 13 minutes**. The plan, calculations, schedule, and parts list are solid, but two bearing-step errors could cause assembly trouble: a water-throwing ring is pushed aside and never returned, and the shaft space for a supporting jack is overstated.
  - Add a step at both bearing ends to return the water-throwing ring to its drawn spot and check clearance before the housing closes the space. (8 minutes)
  - Correct the listed shaft space for the supporting jack in both bearing steps from 2-1/4 inches to 1.4–1.5 inches so the chosen jack fits. (5 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. All three are bench-level slips, not plan failures. Crew sees actual jack gap, must clear booth by noon, and Op 210 calls for anti-seize before tightening. Build order, settings, hours and dates stand.
- **GPT-6.1 Terra (OpenAI): 1 hour 55 minutes**. The traveler is detailed and largely worked out, but its support, lifting and drying arrangements need resolution before the crew can build safely to the plan.
  - Correct the available jack space at both bearings and specify a support that fits and carries the shaft safely. (20 minutes)
  - Plan the wet pump’s removal from the booth, including timing, safe handling, drying location and any resulting schedule changes. (25 minutes)
  - Call for anti-seize when the drive-end cover screws are installed, not just when they are tightened. (5 minutes)
  - Agree and record a safe rotor lifting and insertion method, including how the lifting gear is removed without losing support. (25 minutes)
  - Verify that the extension tube passes through the drive-end head and provide a workable supported sequence if it does not. (15 minutes)
  - Make the heating and shrink-fit steps use the temperature selected for the actual shop temperature, rather than always saying 360 degrees. (10 minutes)
  - Clarify that the measured-gap shim pack replaces the planned pack when the measurement calls for a different thickness. (5 minutes)
  - Count the scheduled oven-loading crew time in the hours and update the totals and handover message. (10 minutes)

After they looked for mistakes themselves:

- **Muse Ember (Meta): 15 minutes**. The traveler is otherwise complete and buildable, but the misstated labour totals and the claimed spare hour affect costing and escalation on an immovable ship date, so those two small corrections are needed before Monday's start.
  - Put 1.0 clock hour in Op 60, delete the 'adds none' note, and check totals read 38.5, 67.5 and 49.0 hours. (5 minutes)
  - Rewrite the Wed 07:00-Fri 14:30 day-plan note: Ops 120-230 total 23.0 h in 23 worked hours, so no float; call Harper on any slip. (10 minutes)
  - It found 2 mistakes that matter.
- **GPT-6.1 Terra (OpenAI): 60 minutes**. The traveler is substantially complete, but assembly instructions, the customer hold, hours and schedule need correction before the crew can rely on it.
  - Revise the bearing assembly sequence so the shaft itself stays supported at both ends until both housings are bolted up. (20 minutes)
  - Use the shop-temperature-selected setting consistently for the rotor heat, hold and shrink checks. (10 minutes)
  - Correct Op 200 so the installed shim pack is selected from the measured gap, rather than fixed at .032 inch. (8 minutes)
  - Add the specified grease coating for the end-cover lip seal, including when seals are prepared ahead. (4 minutes)
  - Require the customer to attend the run test and update the hold point accordingly. (5 minutes)
  - Include the two-person oven-loading hour in the operation and recalculate the affected hour totals and note. (8 minutes)
  - Correct the day plan to show no spare time before Friday 14:30; the extra hour is afterward. (5 minutes)
  - It found 7 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | An inspector of this study | Both steps tell the builder to slide on the flinger and inner cap, push both into the head, then put the shaft jack on the 5.000 diameter between head and bearing shoulder, with "about 2-1/4 in of room". That figure is only the bare distance from head pad to bearing shoulder. It ignores the inner cap just fitted, whose spigot still sticks out of the head over that length of shaft. The usable width is about 1.4 to 1.5 in. | yes | **confirmed**: Head pad to shoulder is 2.24 in bare, but scaling the drawing shows the pushed-back cap still covers part, leaving roughly 1.4 to 1.5 in. | **confirmed**: Bare head-to-shoulder span is 2.24 in, but the fitted inner cap projects \~0.8 in past the head pad, leaving only \~1.4–1.5 in. |
| 2 | GPT-6.1 Terra | The instruction to correct the shim pack from measured X is contradicted by the next step, which directs installation of the fixed .032 pack regardless of the correction. | yes | **not confirmed**: Step 6 says to use the trim table when the pack is not .032; step 7's sizes are the planned pack, and H4 records the pack fitted. | **confirmed**: Op 200 step 7 unconditionally specifies the .020 + .010 + .002 pack, contradicting step 6's instruction to match measured X. |
| 3 | Muse Ember | 'From Wed 7:00 to Fri 14:30 each op waits for the one before it: 23 hours of work in 24 shift hours. There is one hour to spare.' is arithmetically wrong for the window stated. Wed 05/20-Fri 05/22 14:30 worked shift time (7:00-15:30, lunch 11:30-12:00, Stated row 53) is 8+8+7=23 h, and Ops 120-230 sum to 0.5+3+1+1.5+2+2+2+2+2+0.5+1.5+5=23.0 h, so there is no spare hour before the Fri 14:30 H6 finish; the 1 h spare is only 14:30-15:30 Fri, after H6. The consequential rule 'if a must-be-done time slips by more than that [1 h], call B. Harper' would not trigger until after the Fri shift/TS-1 window. | yes | **not confirmed**: The chain is 23 h ending 14:30 Friday; the shift runs to 15:30, giving 24 h. One spare hour is correct, though loosely worded. | **confirmed**: Wed 7:00 to Fri 14:30 is 8+8+7 = 23 worked shift hours, not 24, so zero hours remain spare before 14:30. |
| 4 | GPT-6.1 Terra | The NDE shaft jack is removed before the NDE housing is bolted up, leaving the shaft supported through the loose housing and bearing. Keep the shaft supported on jacks or V-blocks at both ends until both housings are bolted up. | yes | **not confirmed**: A jack under the housing carries the shaft before the shaft jack comes out. The blank cover and no-screw gap check make this a sound method. | **not confirmed**: The NDE shaft ends inside blind housing 26 behind cover 29, so supporting the housing on guide studs and a greased jack is necessary. |
| 5 | GPT-6.1 Terra | The run-test hold treats customer attendance as optional rather than requiring the specified witness. | yes | **not confirmed**: ES-114 Table 6 itself says "customer may witness". The traveler times the run for the customer and gives a witness signature line. | **confirmed**: WO 26-0417 states the customer will witness the run test, but Op 230 and H6 ("Customer may witness") treat attendance as optional. |
| 6 | An inspector of this study | Guide studs T-122 are put in head holes 2 and 7, then the builder is told to fit and torque eight screws (36). Neither op says to take the guide studs out first and fill those two holes. | no | **confirmed**: Eight holes, two holding guide studs, eight screws called for. Removal is never stated in Ops 180 or 200, though Op 90 states it. | **confirmed**: Ops 180 and 200 direct fitting eight screws into eight holes without saying to remove the two guide studs T-122 first. |
| 7 | GPT-6.1 Terra | The NDE shaft support is removed and its load transferred to the unbolted housing before the NDE housing is fitted and bolted. Keep the shaft supported as specified until both housings are bolted up. | yes | **not confirmed**: Same as report 4: the shaft stays supported on a jack through the housing until the screws go in at Op 200. | **not confirmed**: No NDE shaft is exposed once housing 26 and cover 29 go on for Op 200, so supporting the housing on a greased jack is required. |
| 8 | GPT-6.1 Terra | The build instructions hard-code 360°F even when the measured shop temperature calls for a higher setting. Use the temperature selected for the actual shop temperature throughout heating and shrinking. | yes | **not confirmed**: Op 70's setting cell limits 360 to a 68-77°F shop and points to the table for others. Op 20 also sets it from the table. | **confirmed**: Ops 70 and 100 hard-code 360°F in their step instructions instead of using the shop-temperature-adjusted setting from Op 20. |
| 9 | An inspector of this study | The builder is told to slide on the flinger (19) and push it, with the inner cap, into the head to make room for the jack and bearing. No later step brings the flinger back out, sets its position or checks that it clears the gland. The traveler should say where it sits and have it set before the housing closes the space. | yes | **confirmed**: The flinger is pushed back in step 3 and never mentioned again. The drawing shows it standing clear between gland and cap. | **confirmed**: Flinger 19 is pushed into the head in Ops 180 and 190 and never positioned clear of the gland/sleeve before housing bolt-up. |
| 10 | GPT-6.1 Terra | The planned oven-loading work is excluded from attended clock and labor totals, understating the job's planned hours. | yes | **not confirmed**: SH-LR code R2 covers loading at crew zero. The traveler follows that standard and states openly that Op 60 adds no hours. | **confirmed**: Op 60 schedules 2 crew for 1 h on Mon 14:30–15:30, but text "in Op 70" omits 1.0 clock and 2.0 labor hours. |
| 11 | GPT-6.1 Terra | The heating and shrink instructions unconditionally require 360°F even when the measured shop temperature calls for a different setting. Use the calculated setting consistently for the hold and shrink checks. | yes | **not confirmed**: Op 70's setting cell says 360 is for a 68-77°F shop and sends other temperatures to the Part 3 table. | **confirmed**: Ops 70 and 100 hard-code 360°F even though Op 20 and Fits Part 3 adjust oven temperature for shop temperature. |
| 12 | GPT-6.1 Terra | The instruction to correct the shim pack to the measured gap is contradicted by the next step, which directs installation of the fixed .032 pack. Install the pack calculated from the measured X. | yes | **not confirmed**: Step 6 directs the builder to the trim table, which gives .035 for .0528. Step 7's list is the planned pack. | **confirmed**: Op 200 step 7 directs fitting the fixed .032 pack regardless of the trim adjustment calculated in step 6. |
| 13 | GPT-6.1 Terra | The scheduled crew time for loading the rotor is omitted from attended and labor totals. Count the one-hour, two-person operation separately from the unattended oven cycle. | yes | **not confirmed**: The standard hours put oven loading in R2 with crew zero. The totals match the standard and the note discloses it. | **confirmed**: Op 60's text entry in I14 excludes 1.0 attended clock hour and 2.0 assembly labor hours from the totals (37.5/65.5/47 vs 38.5/67.5/49). |
| 14 | Muse Ember | Op 60 is planned Mon 05/18 14:30-15:30 with Crew 2 for 1.0 clock h to load the 1,420 lb rotor into OV-1, but its Clock h cell is the text 'in Op 70', so SUMIF/SUMPRODUCT exclude it. Attended clock is understated by 1.0 h (37.5 should be 38.5), total labour by 2.0 h (65.5 should be 67.5) and labour to 26-0417-40 assembly by 2.0 h (47.0 should be 49.0). The note 'SH-LR gives no crew hours for loading the oven, so Op 60 ... adds none to the totals' does not make the crew time disappear: Palmer/Walsh are scheduled for that hour and will charge it to -40. | yes | **not confirmed**: Totals follow SH-LR, whose R2 element includes loading at zero crew hours. Row 53 explains the treatment. | **confirmed**: Op 60 is separate Monday crew work not included in Tuesday's 5.5 h Op 70, so I36–I39 understate attended, total, and -40 hours. |
| 15 | GPT-6.1 Terra | The DE end-cover lip seal is installed without an instruction to grease it. | yes | **confirmed**: ES-114 section 10 says to coat lip seals. Op 180 greases seal 22, but step 9 and Op 210 never grease seal 31. | **confirmed**: ES-114 §10 requires greasing all lip seals, but Op 180 step 9 installs outer cover seal 31 without greasing it. |
| 16 | GPT-6.1 Terra | The run-test instructions treat customer witnessing as optional rather than requiring the witness for this job. | yes | **not confirmed**: H6 wording matches ES-114 Table 6. The run is timed for the customer and a witness line is provided. | **confirmed**: H6 says "Customer may witness" and Op 230 does not require customer attendance, conflicting with WO 26-0417's required customer witness. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Body gasket (item 9): .020 sheet, LR2430-09-20, both ends. Average L 29.9930 + 2 x .018 - average R 29.9855 gives total end clearance .0435 (limit .040-.048). The standard 1/64 gives .0355, 1/32 gives .0635 and .010 gives .0255, all out of limits.
   - The work **agrees**
2. NDE shim pack: .032, made of .020 + .010 + .002 (three shims). X = (15.0010 + 2.0863) - (1.2462 + .014 + 11.4968 + 4.2805) = .0498; X - .018 = .0318, rounded to .032. Planned NDE clearance .0178, DE clearance .0257 (min .022).
   - The work **agrees**
3. DE bearing float: .0675, above the .060 minimum. (1.2471 + .014 + 11.4975 + 4.3846) - [(45.0005 - 29.9855) + 2.0864 - .0257] = 17.1432 - 17.0757.
   - The work **agrees**
4. Rotor heating: interference 6.5057 - 6.5003 = .0054; T = 75 + .0114/(6.2e-6 x 6.5) = 357.9, rounded up to 360 deg F, held at least 4 hours (hub wall (14.50 - 6.50)/2 = 4.0 in), then 12 hours of cooling.
   - The work **agrees**
5. Balance tolerance: W = 1,420 + 505 + 18 = 1,943 lb at 590 rpm, 6.015 x 6.3 x 1,943/590 = 124.8 oz-in total, 62.4 oz-in per plane.
   - The work **agrees**
6. Torque at 30/70/100 percent: item 33 60/140/200 ft-lb, item 36 33/77/110, items 35 and 37 about 17/39/55. Crossing pattern, then a circular pass at 100 percent. Item 33 rechecked at least 4 hours later, before the hydrostatic test.
   - The work **agrees**
7. Kit: two shortages. 3/4-10 x 4-1/2 screws need 32, have 22, short 10, due 05/19 (16 go in at the NDE head, 16 at the DE head on 05/20). Packing: 10 rings x 19.24 in = 16.0 ft, plus 10 percent = 17.6, draw 18 ft; have 4 ft, 25 ft due 05/20, needed for packing on 05/21. Use 2-inch item 35 screws, not the old 1-3/4.
   - The work **agrees**
8. Schedule and order: 37.5 attended clock hours (34.5 crew, 3.0 balance operator), 65.5 labor hours. Oven cycle of 5.5 h fits only Tue 05/19; runout and balance Wed 05/20 morning, rotor and DE head Wed; bearings, end clearance and packing Thu 05/21; hydrostatic and run test Fri 05/22; paint Tue 05/26; crate and ship Wed 05/27 by 10:00. Shop closed 05/25. Plates go on heads before heads go on the body, NDE head before the rotor, sleeves after balance and before rotor entry, flinger and inner cap with seal before each bearing. Hold points H1 to H6 in order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
