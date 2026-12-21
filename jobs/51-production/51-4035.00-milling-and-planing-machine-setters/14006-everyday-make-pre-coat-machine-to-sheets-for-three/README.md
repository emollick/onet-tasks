# Make pre-coat machine-to sheets for three parts

[All jobs](../../../README.md) › [Production](../../README.md) › [Milling and Planing Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 14006

> **O\*NET task:** Compute dimensions, tolerances, and angles of workpieces or machines according to specifications and knowledge of metal properties and shop mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the sizes, limits, angles and hole positions to mill three camera-support parts so they finish on print after hard anodizing. |
|:---|:---|
| Employer (invented) | Corlears Camera Works, Inc., New York, NY |
| To hand over | Excel workbook of machine-to sheets, one tab per part |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Production meeting, Tuesday September 15, 2026**  
> Nicole Snyder, Angela Yoshida, Clyde Lewis, Emma Ross, Juan Larson
>
> - Lot 0826 (CW-212 plates, CW-214 bases): we milled to print size and the hard coat put them over. Plates bind in the bases and 15 mm rods drag. Angela's before and after readings are in the folder. That lot is on hold, separate job.
> - October run is 40 sets. Prints stay as they are. We cut to pre-coat sizes this time.
> - CW-231 rosette comes in house, 50 pcs. Clyde will cut it on the dividing head.
>
> **Action: Juan. Machine-to sheets for CW-212, CW-214 and CW-231. Due Friday September 18. Stock goes on the machines Monday.**
>
> - One Excel workbook on our MT-1 form, one tab per part.
> - Every numbered dimension on the three prints gets a line, with machine-to limits and an aim. Coating figures are on Bronx River's process sheet. Limits have to hold if the coat comes in thin or heavy.
> - Dovetails: size over pins for the plate and between pins for the base, before coat for Clyde and after coat for Angela. Say which pins.
> - Rod bores and spacing in inches.
> - Hole and slot positions as X and Y for the DRO, with the plus or minus allowed each way.
> - CW-214 sloped faces: bar stack for the 5 inch sine bar from the blocks we have, and the distance up the slope to the lock screw holes.
> - CW-231: head angle, index moves, tooth depth at the O.D., X and Y for the five holes.
> - On the CW-214 tab, give the tightest and loosest side clearance of plate in base after coat, so we know they will slide.
> - Show the working. Angela checks it before it goes to the floor.
>
> No speeds, feeds or tool lists. Clyde has those.
>
> Nicole  
> nsnyder@corlearscamera.com
>
> Folder: the three prints, Bronx River process sheet, lot 0826 readings, gage room list, blank MT-1 form.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bronx\_River\_hard\_coat\_process\_sheet.pdf](inputs/Bronx_River_hard_coat_process_sheet.pdf) · PDF, 41 KB
- [CW-212\_RevC\_top\_plate.pdf](inputs/CW-212_RevC_top_plate.pdf) · PDF, 38 KB
- [CW-214\_RevB\_base.pdf](inputs/CW-214_RevB_base.pdf) · PDF, 37 KB
- [CW-231\_RevA\_rosette.pdf](inputs/CW-231_RevA_rosette.pdf) · PDF, 39 KB
- [MT-1\_machine-to\_sheet\_form.xlsx](inputs/MT-1_machine-to_sheet_form.xlsx) · Excel workbook, 8 KB
- [gage\_room\_list.xlsx](inputs/gage_room_list.xlsx) · Excel workbook, 7 KB
- [lot\_0826\_readings.xlsx](inputs/lot_0826_readings.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MT-1\_CW-212\_CW-214\_CW-231\_machine-to.xlsx](output/MT-1_CW-212_CW-214_CW-231_machine-to.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Nicole, the machine-to sheets are ready for Angela to check. They are one workbook on the MT-1 form, with a tab each for CW-212, CW-214 and CW-231 and the working at the bottom of each tab. I rechecked every coated size at thin and heavy coat, and each one lands on print.
>
> **They will slide.** Total side clearance of plate in base after coat is .0023 tightest and .0107 loosest. If the flank angles are also at their 5′ limit, it is .0011 to .0119. The same sum on Angela's 0826 readings comes out at −.0016 to +.0003, which matches how those plates bound.
>
> | Key figure | Before coat (Clyde) | After coat (Angela) |
> |---|---|---|
> | CW-212, over .2500 pins | 3.3043–3.3058 | 3.3071–3.3100 |
> | CW-214, between .2500 pins | 2.3212–2.3227 | 2.3170–2.3199 |
> | CW-214 rod bores | .5938–.5953 | .5914–.5937 |
>
> - **CW-214 rod spacing:** 2.3603–2.3641, no change in coat.
> - **CW-214 slopes:** the sine bar stack is 1.0822 (.1002 + .132 + .850). The lock screw holes are .4250 up the slope from its lower edge.
> - **CW-231:** head angle is 88°30′. Index 12 holes on the 18 circle, and cut teeth .0441 deep at the O.D.
>
> **Tell Clyde**
> - Bare plates will feel loose in the bases, by .011 to .016 total. That is the room for the coat.
> - The pin window is only .0015, and a flank 5′ off moves the reading .0007. Check the flank angle first.
> - Set X from the bare left end. Hole and slot positions are .0010 under print because that end grows.
> - On CW-231, cut on the high side of the tilted blank. Hold H1 to ±.0004 in X, because its position tolerance alone won't keep the groove in line with it.
>
> **Gage room**
> - The .5–.6 bore gage is due for calibration in October, and the rod bores depend on it.
> - There are no 1/4-20 or 3/8-16 thread plug gages on the list.
>
> **For Angela to agree**
> - I took the coat as even across any one part, so the .310 rail height and .320 slot depth carry the print limits. If one face came thin and the other heavy, they could move .0004. Holding ±.0006 would cover that.
> - I read "centered within .005" on the slots as ±.0025.
> - Tap minor diameters come from the standard 2B table, not the prints.
>
> Juan's and Angela's names are in the Made by and Checked by boxes. Both still need to sign and date.
>
> The workbook is in output/: MT-1_CW-212_CW-214_CW-231_machine-to.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 4 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Cutting sizes, pin readings, block stacks, positions and fit all check out against the prints and coating sheet. The two known slips are small checking notes that would not spoil parts, and a machinist would work around them.
- **Nothing** (the middle answer). Cutting limits, pin sizes, block stacks, hole positions and fit figures agree with the prints and coating sheet, and match last lot's readings. The two checking-note slips are tiny or something any machinist works around, and Angela checks it anyway.
- **Nothing**. The cutting sizes, pin readings, hole positions, angles and fit agree with the prints and coating figures. The two faults are in side notes about checking; a machinist would work around them and no part would be cut wrong.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the rosette tab's depth check note (cell G35), change ".0005 low" to ".0002 low", since the pin top drops about 1.2 times the pin's undersize.
- **4 minutes** (counts). In the rosette tab's depth check note (cell G35), change ".0005 low" to ".0002 low", since the reading drops 1.207 times the pin's undersize.
- **5 minutes**. In the rosette tab's depth check note, change the reading error for a pin .0002 undersize from .0005 low to about .00024 low, after reworking the pin sum.

**Confirmed mistakes**

Mistakes that matter:

1. On the rosette tab, the tooth depth check says a pin .0002 undersize reads .0005 low. It really reads about .00024 low, so anyone applying the correction shifts the depth reading by about .00026 in a window of roughly ±.0015. *(fact or figure)*

Slips that would do no harm:

1. Two checks name a test indicator with only .008 travel for bigger gaps: the .0295 step to the pin top, and 12-inch plates up to .0116 under the block stack. The sheet should say to use the machine readout or a closer stack. *(does not work)*

The verdict: A thorough, dependable set of sheets: the cutting limits, pin sizes, hole positions, angles and fit all check out against the prints and coating data. The faults are in inspection notes: one pin correction is double what it should be, and one indicator lacks the travel.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Gets the dovetail pin sizes right before and after coat, including the shoulder and floor shift, and proves them against the failed lot's readings. | Dovetail pin sizes correctly allow for coating on flanks and shoulders, and are proved against the readings from the failed lot. | Machine-to limits and dovetail pin sizes are right for thin or heavy coat, and are proven against the failed lot's own readings. |
| What holds it back | The rosette depth check gives a wrong pin-size correction, and two checks name an indicator with too little travel for the gap. | The rosette depth check gives a wrong correction for an undersize pin, and two checks name an indicator with too little travel. | The rosette depth check gives the wrong pin correction, and two checks name an indicator with too little travel. |
| Why this grade | Every cutting limit, position, angle and index move I checked is right, and the plate is shown to slide after coating. The confirmed errors touch only secondary checks and would not by themselves scrap parts. | Every size, position, angle and fit asked for is there with live working, and the key figures are right. The wrong pin correction touches one secondary check and uses up only a small part of its tolerance. | Every size, position, angle and fit requested is there, and the key figures check out with working shown. The wrong pin note affects one secondary check by about a quarter thousandth. Most shops would hand in less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every numbered dimension is covered, and the limits, pin sizes, block stacks and positions agree with the prints and coating sheet. The one wrong note shifts a tooth depth check by .0003, well inside the .0014 allowed.
- **Nothing** (counts). The cutting sizes, positions, block stacks, fit and index settings agree with the prints and coating sheet. The one wrong note shifts a secondary depth check by .0003 inch, well inside its .0015 allowance, so parts stay good.
- **Nothing**. The cutting sizes, positions, settings and fit agree with the drawings and coating data. The one wrong remark, about a slightly small checking pin, shifts a reading by .0003 inch, well inside the allowance, so no part would be spoiled.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the CW-231 tab, the tooth depth check says a gage pin .0002 undersize reads .0005 low. By the sheet's own formula it reads only about .0002 low, so correcting by the note puts the check off by about .0003. *(fact or figure)*

The verdict: The sheets cover every numbered dimension, and the cutting limits, pin sizes, hole positions, settings and fit all check out against the prints and coating data. The one error is a doubled correction figure in a side note on checking rosette tooth depth.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | Works out the coating growth correctly on every feature, including dovetail pin sizes, and proves it against the failed lot's actual readings. | Coating growth is worked correctly into every dimension, including the dovetail pin sizes, and checked against the failed lot's real readings. | Gets the dovetail pin sizes right before and after coat, including the shoulder's shift, and proves the method against the failed lot's readings. |
| What holds it back | Notes and setting instructions are packed densely into small cells, and one gage pin remark overstates the error slightly. | The tabs are dense with small-print notes, and one gage pin correction on the rosette tab is slightly overstated. | The sheets are dense with small-print notes, and one pin-check note overstates the effect of an undersize pin. |
| Why this grade | Every requested size, position and setting is there and correct, with working a checker can follow. It proves the parts will slide after coating and warns of real shop-floor traps. The only confirmed slip is trivial. | Everything asked for is there, on the shop's form, with correct limits and live working. It proves the parts will slide and warns the machinist of real traps. The one slip found is harmless. | Every requested size, position and setting is there, correct and shown with working. It confirms the parts will slide and explains why the last lot bound. The one slip is tiny. Most experienced machinists would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every machine-to limit and aim for CW-212 and CW-214 from the prints and PS-3307 (build-up .0008/.0012 per face). All agree and hold print at thin and heavy coat.
- Dovetail pin sizes with .2500 pins: plate 3.3043-3.3058 before and 3.3071-3.3100 after; base 2.3212-2.3227 before and 2.3170-2.3199 after. All correct. Pin contact height and clearance past the rail top are also correct.
- Compared the coat model with lot 0826: thickness change .0020, pin change .0035, after-coat clearance -.0016 to +.0003. All confirmed.
- Side clearance of plate in base: .0023 to .0107 at 60 degrees, .0011 to .0119 with the angles at their limits, .0107 to .0161 bare. All confirmed.
- Rod bores and spacing, mm to inch with coat: correct, and rounded to the inside.
- Hole and slot X/Y and allowances: end-face shift, position squares and slot end centers are all correct.
- Sloped faces: the 1.0822 stack adds up from blocks on the list. Up-slope distances .4250 and .9120 are correct. The 60 degree stack and the between-pin stacks also add up.
- CW-231: head angle 88°30′, high-side cut, 12 spaces on the 18 circle, depth .0441 (.0426-.0455) and the five hole coordinates are all correct.
- CW-231 pin-over-groove check: the .0295 reading is correct, but the pin-size correction in the note is wrong.
- Coverage: every numbered dimension on the three prints has a line, and the form header, working and fit section are present. Page images show no unreadable or missing figures.

Inspector 2:

- Coat build-up (.0008/.0012 per surface) reworked for every CW-212 and CW-214 size, with limits rounded to the inside: all machine-to limits and aims agree, and both thin and heavy coat land on print.
- Dovetail dim 5 and .2500 pin sizes worked independently (coat change 3.4641b, pin constant .68301): plate 3.3043-3.3058 before and 3.3071-3.3100 after, base 2.3212-2.3227 before and 2.3170-2.3199 after. All agree.
- Plate-in-base clearance reworked: .0023/.0107 at 60 degrees, .0011/.0119 with flanks at 5 minutes off, .0107/.0161 bare. Agrees.
- Same clearance sum run on the ten lot 0826 after-coat pairs: -.0016 to +.0003. Average coat changes are .0020 on thickness and bores and .0035 on pins. Agrees with the notes.
- Rod bores and spacing converted from mm: .5914-.5937 finished, .5938-.5953 machined, spacing 2.3603-2.3641. Correct.
- Hole and slot X/Y checked against both hole tables, with the .0010 shift off end B and the position allowances. Correct.
- Sine bar stack 1.0822, the 60 degree stack and the pin stacks added up and checked against the gage block list: sums are right and every block is in the set.
- Slope distances .4250 from the slope edge and .9120 from the bottom corner worked from geometry, including coat growth. Correct.
- CW-231 head angle 88 deg 30 min, high-side cutting, 12 holes on the 18 circle, depth .0441 (.0426-.0455) and the five hole X/Y reworked. Correct.
- CW-231 .061 pin depth check: the .0295 reading is right, but the stated effect of a small pin is wrong.
- All numbered dimensions on the three prints have a line. Page images checked: nothing unreadable or cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coating growth is .0010 in per surface nominal, .0008 thin to .0012 heavy (half of .0020 +/-.0004 total thickness), so .0016 to .0024 across two opposed surfaces. External limits: low = print low - thin growth, high = print high - heavy growth. Internal limits: low = print low + heavy, high = print high + thin. Lot 0826 averages agree (thickness +.0020, pins +.0035, bores -.0020).
   - The work **agrees**
2. CW-212 machine to: length 11.9884-12.0076; width 3.9934-4.0026; thickness .6854-.6906 (aim .688); slot width .3994-.4036; slot length 3.4924-3.5116; c'bore slot width .6424-.6466 and length 3.7354-3.7546. Rail height .309-.311 and c'bore depth .395-.405 do not change, because both faces grow the same way. Masked holes A1-A4 and D1-D2 do not change.
   - The work **agrees**
3. CW-212 dovetail over pins: M = w + D(1 + cot 30). With .2500 pins, after coat 3.3070-3.3100 and before coat 3.3042-3.3059 (3.3043-3.3058 rounded inward), aim about 3.3050. Coating moves the pin reading by 2g x cot 30 = .0028 to .0042 (.0035 nominal), not .0020. With .3125 pins: after 3.4778-3.4808, before 3.4750-3.4766. With .1875 pins: after 3.1363-3.1393, before 3.1335-3.1351.
   - The work **agrees**
4. CW-214 dovetail between pins: M = W - D(1 + cot 30). With .2500 pins, after coat 2.3170-2.3200 and before coat 2.3211-2.3228 (2.3212-2.3227 rounded inward), aim about 2.3220. With .3125 pins: after 2.1462-2.1492, before 2.1504-2.1520. With .1875 pins: after 2.4877-2.4907, before 2.4919-2.4935. The .3750 pair is out for calibration.
   - The work **agrees**
5. CW-214 machine to: length 5.9884-6.0076; width 4.4934-4.5026; height 1.7454-1.7506; slot depth .319-.321 unchanged; rod bores .5938-.5953 (finished .5913-.5937 from 15.02-15.08 mm); bore spacing 2.3622 +/-.0019 unchanged (60 mm); bore centerline height .6962-.7018 and slope start .4892-.5088 (one coated surface, the bottom).
   - The work **differs, and the work is right**: Only slope start differs: .5086 against .5088. The coated corner also climbs b × tan 6°15′, which the work includes.
6. CW-214 sloped face: sine bar stack = 5 x sin 12 deg 30 min = 1.0822, for example .1002 + .132 + .850 (the .147 block is missing). Lock screw holes are (.915 - .500)/cos 12.5 deg = .4251 up the slope from its lower edge.
   - The work **agrees**
7. Finished side clearance of plate in base, total: tightest (3.000 - 2 x .321/tan 60) - 2.627 = .0023; loosest (3.003 - 2 x .319/tan 60) - 2.624 = .0107. The plate slides at the worst case.
   - The work **agrees**
8. CW-231: no coating change. Groove angle has sin = tan(90/60 deg) x cot 45, giving 1.50 deg, so head at 88 deg 30 min (1 deg 30 min off vertical). Index 40/60 = 2/3 turn: 10 holes on the 15 circle, 12 on 18, 14 on 21, 18 on 27, 22 on 33 or 26 on 39. Tooth depth at O.D. = .0491 sharp - .005 for the crest flat = .0441 +/-.0015. Holes: H1 0, .5000; H2 -.4755, .1545; H3 -.2939, -.4045; H4 .2939, -.4045; H5 .4755, .1545. Position zones as plus or minus each way: dia .005 = .0017, .007 = .0024, .010 = .0035, .014 = .0049. On CW-212 and CW-214, X set from the uncoated left end is .001 less than print, since that end grows.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
