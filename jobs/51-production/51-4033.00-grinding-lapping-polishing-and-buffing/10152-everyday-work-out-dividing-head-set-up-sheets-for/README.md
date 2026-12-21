# Work out dividing-head set-up sheets for core rods

[All jobs](../../../README.md) › [Production](../../README.md) › [Grinding, Lapping, Polishing, and Buffing Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10152

> **O\*NET task:** Compute machine indexings and settings for specified dimensions and base reference points.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute the indexing, wheel height, crossfeed and downfeed settings a customer needs to grind five core rods on its own surface grinder, one printable sheet per rod. |
|:---|:---|
| Employer (invented) | Walnut Creek Compaction Tooling, Erie, PA |
| To hand over | Excel workbook of five one-page machine set-up sheets |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Harold Hayes <h.hayes@elkridgesintered.com>  
> **To:** Tamika Wells <t.wells@walnutcreektooling.com>  
> **Cc:** Astrid Hall <a.hall@elkridgesintered.com>  
> **Date:** Tuesday, April 14, 2026, 7:42 AM  
> **Subject:** PO 61842 line 7, set-up sheets for core rods 4471, 4472, 4480, 4483, 4491
>
> Tamika,
>
> You're grinding the first lot of these five core rods for us. After that, Astrid will grind the spares here from your blanks, on our G-07 surface grinder with the dividing head. I need the set-up sheets from you, worked out for our machine, so she can go straight to grinding.
>
> Send one Excel workbook with one sheet per rod. Each sheet should print on one page, because it gets taped up at the machine.
>
> On each sheet I need:
>
> - Plate and hole circle. Use one circle for the whole rod so she isn't changing plates partway through.
> - A line for every flat, slot or groove, in grinding order. Give the crank turns and holes from zero, and the move from the last position. If our plates can't hit an angle exactly, show how far off it is.
> - Wheel height off the chuck, and the gage blocks to make it.
> - Crossfeed DRO reading for each cut.
> - Downfeed handwheel reading at first touch on the blank, and where to stop roughing.
> - What the mike should read across the rod when that cut is finished.
> - For 4480, the block stack for the sine dresser.
>
> Work everything to the middle of the print limits.
>
> Attached are the five prints, our data on the grinder and head (with the plates, center height, wheels and what's in the gage block box), and the PO. The blanks will come in at nominal diameter, so figure from that.
>
> I need the workbook by Friday, April 17. Astrid starts on the 4471 the week of April 27.
>
> Thanks,
>
> Harold Hayes  
> Toolroom Supervisor  
> Elk Ridge Sintered Metals, St. Marys, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Core\_rod\_drawings\_4471-4491.pdf](inputs/Core_rod_drawings_4471-4491.pdf) · PDF, 121 KB
- [G-07\_grinder\_setup\_data.xlsx](inputs/G-07_grinder_setup_data.xlsx) · Excel workbook, 10 KB
- [PO\_61842\_core\_rods.pdf](inputs/PO_61842_core_rods.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PO61842\_G-07\_setup\_sheets.xlsx](output/PO61842_G-07_setup_sheets.xlsx) · Excel workbook, 334 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Harold,
>
> The set-up sheets for the five core rods are ready: one workbook, one sheet per rod. Each sheet prints on one letter page. I rebuilt each rod on the computer from only the numbers on its sheet, and all five came out to the print.
>
> | Rod | Plate / circle | Wheel height off chuck | Angles |
> |---|---|---|---|
> | 4471 | 1 / 18 | 4.2200 | exact |
> | 4472 | 1 / 19 | 4.2832 for flats 1 and 3, 4.2817 for flat 2 | flat 2 is 0.8' past |
> | 4480 | 2 / 23 | 4.2167 | exact |
> | 4483 | 2 / 21 | 4.2792 | exact |
> | 4491 | 3 / 41 | 4.2349 flat 1, 4.2412 flat 2, 4.1762 slot 3 | flat 2 is 0.7' short, slot 3 is 1.1' past |
>
> Your plates can't hit the angles on 4472 flat 2 or 4491 flat 2 and slot 3. The circles shown come closest, and the print allows ±5'.
>
> **For Astrid before she starts**
> - **Center height:** I used 4.0012, from the February 24 check after the bases were reground. If the head or tailstock is worked on again, the wheel heights and block stacks have to be refigured.
> - **Gage blocks:** no stack uses the .1007 or the .137, since both are out of the box.
> - **4480 dresser:** the stack is 2.3640. That is for 52°, because the dresser sits level at zero and each side of the V is 38° off the wheel centerline.
> - **4480 mike reading:** .4655 is from the groove bottom to the tooth tip opposite. An ordinary point mike is too blunt to reach the .004 root and will read high. The sheet also gives .5154 over a .0400 pin.
> - **Slots on 4483 and 4491:** she needs a blade mike. The rear-side crossfeed reading depends on wheel thickness, so she should mike the wheel after dressing. First touch on the rear side is slightly lower because the front cut has already taken the top off.
>
> I added a ± limit beside each mike reading. Where only one side of a flat-to-flat size has been ground, I gave it half the print limit so the form stays central.
>
> **One question for you:** does Astrid need a center hole in the tip of the blanks? Your set-up carries the tip on the tailstock center, but the prints don't show a hole. Please let us know before the blanks ship for April 24.
>
> The workbook is output/PO61842_G-07_setup_sheets.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The crank counts, wheel heights, block stacks, crossfeed and mike readings agree with the prints and machine data, and each rod fits one page. One note on 4491 is worded wrongly, but its settings are right.
- **Nothing** (counts). All five sheets match the drawings and machine data: crank counts, wheel heights, gage blocks, crossfeed and mike readings. One side note about hole circles is worded wrongly, but the settings are right and the operator would do nothing differently.
- **Nothing**. Every setting checks out against the prints, machine data and gage block list, and each sheet prints on one page. One explanatory note about hole circles is wrong, but the settings beside it are right, so grinding is unaffected.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on the CR-4491 sheet says no hole circle hits 104°30' and that the 41 is closest for both angles. The 18-hole circle hits 104°30' exactly; the 41 is only the best single circle for both. The settings given are still right. *(fact or figure)*

The verdict: The five sheets can be used at the machine: crank counts, wheel heights, block stacks, crossfeed, touch and mike readings all check out, and each prints on one page. The only fault is one wrong explanatory note on CR-4491, which changes no setting.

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
| What it does best | Every setting is right for this machine, using the latest center height, available gage blocks, correct crank direction and one hole circle per rod. | Every setting the operator needs is right for this machine, including the latest center height and only gage blocks actually in the box. | Every setting checks out against the prints, the latest center height and the blocks actually in the box, on one clear page per rod. |
| What holds it back | The notes are small and dense for a taped-up sheet, and one CR-4491 note wrongly says no circle hits 104°30'. | A note on the 4491 sheet wrongly says no hole circle hits 104°30', and the 4480 sheet prints small for reading at a machine. | A note on the 4491 sheet wrongly says no hole circle hits 104°30', though the plate and settings given are still right. |
| Why this grade | Astrid could tape these up and grind. All five one-page sheets give correct settings, with diagrams, missed-count checks and practical measuring warnings most shops would leave out. The only error found is a harmless remark. | All five sheets give correct, usable settings on one page each, with diagrams, a check for miscounted cranks and practical measuring advice. The one wrong remark changes no setting. Most experienced setters would deliver less. | The operator could tape these up and grind good parts. The numbers are right, the hidden traps were caught, and the sketches, count checks and measuring advice go beyond what most shops would send. The one slip changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The settings I checked against the prints and machine data are right, and each sheet fits one page. One note gives a slightly wrong reason for choosing a hole circle, but the choice is correct and grinding is unaffected.
- **Nothing** (counts). I checked the index settings, wheel heights, block stacks, crossfeed, touch and mike readings against the prints and machine data, and they hold. One note misstates why a hole circle was chosen, but the choice and settings are right.
- **Nothing**. The settings I checked agree with the prints and machine data, and each sheet fits one page. One note gives a wrong reason for choosing a hole circle, but the circle and settings are right, so the grinding is unaffected.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The CR-4491 sheet and the message say no hole circle hits flat 2's 104°30'. The 18-hole circle hits it exactly. The true reason for using the 41 is that no single circle hits both angles; the printed settings are still right. *(fact or figure)*

The verdict: The five set-up sheets are ready to grind from: crank counts, wheel heights, block stacks, crossfeed, touch and mike readings all check out. The only error is a note wrongly saying the plates cannot hit one CR-4491 angle, which changes no setting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every setting is right, including the reground center height, missing gage blocks, 52° dresser tilt and lower rear-side touch on the slots. | Every setting checks out, including the traps: current center height, missing gage blocks, 52° dresser tilt and the lower touch on slot rear sides. | Every setting is correct for this machine, including the reground center height, missing gage blocks, 52° dresser tilt and lower rear-side touch on slots. |
| What holds it back | The 4491 sheet wrongly says no hole circle hits 104°30', and the notes and small print are dense for a sheet taped at a machine. | The notes are dense and small for a sheet taped to a machine, and one note misstates why the 41-hole circle was chosen. | The 4491 note wrongly says no circle hits 104°30', and the notes under each table are small and dense for a taped-up sheet. |
| Why this grade | The operator could tape these up and grind good parts. All requested numbers are present and correct, the traps in the data were avoided, and practical checks were added. The one wrong statement changes no setting. | The operator could grind all five rods straight from these one-page sheets. The numbers are right, every requested item is there, and the added checks and warnings prevent scrap. The only slip is a harmless explanatory note. | The operator could grind all five rods straight from these one-page sheets. The numbers check out, the traps in the machine data were avoided, and useful measuring advice was added. The only error is a harmless explanatory remark. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Index angles: recalculated every crank position, move and closing check on all five rods. All are right, and the crank direction suits clockwise angles looking at the tip.
- Circle choice: ran all 18 circles against 112°15', 104°30' and 221°15'. 19 is best for 4472 and 41 is the best single circle for 4491. However, the 18 circle hits 104°30' exactly.
- Wheel heights: refigured from center height 4.0012 and mid-limits. 4.2200, 4.2832/4.2817, 4.2167, 4.2792 and 4.2349/4.2412/4.1762 are all right.
- Gage blocks: every stack adds up, no block is used twice within a stack, and .1007 and .137 are not used. The notes on shared blocks are true.
- Sine dresser: 3 x sin 52° = 2.3640. The stack, the .0026 point dress and the .0040 root flat are right.
- Crossfeed: front and rear slot positions, +.2500 for flats and +.1250 for grooves agree with the DRO zero and sign convention.
- First touch: checked on the blank and on the rear side of the slots (.0639 and .1051). Right.
- Mike readings: all agree with the prints, including .5147 from the .3120 flat width and .5154 over a .0400 pin.
- Page images and diagrams: one letter page per sheet, readable, and the diagrams match the prints in orientation and numbering.

Inspector 2:

- Index counts on all five rods (angle/9 turns): every crank-from-0, move-from-last and end-check count closes on 40 turns. No errors.
- Circle choice: ran all 18 circles for 4472 and 4491. The 19 is best for 4472, and the 41 is the best single circle for 4491. But the 18 circle hits 4491 flat 2 exactly, which the sheet and message deny.
- Wheel heights from center height 4.0012 (02/24/2026 log): 4.2200, 4.2832/4.2817, 4.2167, 4.2792, 4.2349/4.2412/4.1762. All correct.
- Gage block stacks: all sums are right, no block repeats within a stack, the missing .1007 and .137 are not used, and the 'no shared blocks' notes are true.
- Crossfeed DRO: +.2500 for flats, +.1250 for the V, +.0470/+.0330 for 4483, +.0390/+.0230 for 4491. Signs and values are correct.
- First touch, including the lower rear-side slot touch (.0639 and .1051), and the .0020 rough stop: correct.
- Mike readings and limits, including 4491 flat 1 worked from its .3120 width (.5147) and 4480 over a .0400 pin (.5154): correct.
- Sine dresser: 3 x sin 52° = 2.3640, stack 2 + .25 + .114. The .0026 dressed off the point for the .004 flat is correct.
- Diagrams: feature positions, numbering, rotation arrow, operator side and wheel positions agree with the prints and the grinder data.
- Printing: converted to PDF, it gives five letter pages, one per rod, with nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Basis: 40:1 head, so turns = degrees/9, all clockwise on the crank from the timing flat (clockwise features come up). Wheel height = 4.0012 (02/24/2026 center height) + center-to-surface distance h. Handwheel at touch = blank radius - h; stop roughing at .0020. Single-cut mike reading = blank radius + h. Any block stack is good if it sums right and avoids .1007 and .137, which are not in the box.
   - The work **agrees**
2. CR-4471 hex: first flat at 15 deg = 1 2/3 turns, then 6 2/3 turns each. Exact on any circle divisible by 3 (15, 18, 21, 27, 33, 39); e.g. 18 circle: 1+12, 8+6, 15+0, 21+12, 28+6, 35+0 from zero. h .2188, wheel height 4.2200 (e.g. 4.000+.120+.100), DRO +.2500, touch .0287. Mike .4663 on flats 1-3, .4376 across flats on 4-6.
   - The work **agrees**
3. CR-4472 double-D: positions 0, 112 deg 15 min, 180 deg. 112.25/9 = 12 17/36, not exact on any plate; best is 19 circle, 12 turns + 9 holes, about +0.8 min (0 deg 00 min 47 sec) over; then 7 turns + 10 holes to 20 turns. (17 circle 12+8 is -0.9 min, also in the 5 min limit.) Flats 1 and 3: h .2820, height 4.2832 (4.000+.133+.1002+.050), touch .0305. Flat 2: h .5930-.3125 = .2805, height 4.2817 (e.g. 3.000+.950+.131+.1003+.1004), touch .0320. DRO +.2500. Mike .5945, .5930, then .5640 across flats.
   - The work **agrees**
4. CR-4480 serration: 23 circle (plate 2), 1 turn + 17 holes per groove, 23 positions, first at zero. h .2155, height 4.2167 (e.g. 3.000+.900+.116+.1003+.1004), touch .0345, DRO +.1250 (V at middle of .2500 wheel), mike .4655 root to opposite land. Sine dresser: 76 deg included is 38 deg from vertical, 52 deg from diamond level travel, so 3.0000 x sin 52 = 2.3640 (2.000+.250+.114), both sides; not 3 x sin 38 = 1.8470. Dress point flat to .004.
   - The work **agrees**
5. CR-4483 seven slots: 5 5/7 turns, exact on 21 circle (5+15) or 49 circle (5+35). 21 circle from zero: 0, 5+15, 11+9, 17+3, 22+18, 28+12, 34+6. h .6215-.3435 = .2780, height 4.2792 (4.000+.129+.1002+.050), touch .0655 = one turn + .0155. DRO +.0470 for the front side and +.0330 (= -.0470 + .0800 wheel) for the back side. Mike .6215.
   - The work **agrees**
6. CR-4491 indexing: 0, 104 deg 30 min (11 11/18), 221 deg 15 min (24 7/12). No one circle hits both. Best is 41 circle (plate 3): 11 turns + 25 holes (-0.7 min) and 24 turns + 24 holes (+1.1 min); move between them 12 turns + 40 holes. 31 circle (11+19 at +1.0 min, 24+18 at -1.5 min) is also good; 33, 39, 43 and 49 are inside 5 min but worse.
   - The work **agrees**
7. CR-4491 heights: flat 1 from chord, h = sqrt(.2810^2 - .1560^2) = .2337, height 4.2349 (4.000+.134+.1009), touch .0473, mike .5147. Flat 2 h .2400, height 4.2412 (4.000+.141+.1002), touch .0410, mike .5210. Slot 3 h .1750, height 4.1762 (3.000+.950+.126+.1002), touch .1060 = two turns + .0060, mike .4560. DRO +.2500 for flats; +.0390 and +.0230 (= -.0390 + .0620 wheel) for the slot sides.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
