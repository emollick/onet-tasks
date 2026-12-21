# Figure gears and grooves for reground rolls

[All jobs](../../../README.md) › [Production](../../README.md) › [Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 10223

> **O\*NET task:** Compute data, such as gear dimensions or machine settings, applying knowledge of shop mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out new roll gears, hobber setups and corrugator setups for four reground mill rolls, with a workbook for the floor and a memo to the owner. |
|:---|:---|
| Employer (invented) | Island Roll & Gear Works, Grand Island, NE |
| To hand over | Excel workbook with setup sheets and live formulas, plus one-page Word memo |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **15 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sharon Hayes <sharon@islandrollgear.com>  
> **To:** Hiroshi Fontenot <hiroshi@islandrollgear.com>  
> **Date:** Tuesday, May 12, 2026, 7:05 AM  
> **Subject:** Job 26-118, Loup Fork rolls and gears: figures needed
>
> Hiroshi,
>
> Elijah finished grinding the four Loup Fork rolls on Friday. Before anyone cuts I need the figures for the grooves and for the new roll gears. Kathryn Riley's order and everything else we have is in the folder.
>
> Make me one Excel workbook and a one-page memo in Word.
>
> The workbook goes to the floor, so it has to print clean. I want:
>
> 1. Gear data for the fast gear and the slow gear: teeth, normal DP, pressure angle, helix angle and hand, pitch diameter, OD, depth of cut. Give Kyle the span over teeth and the size over balls, with high and low limits.
> 2. A hobber setup for each gear: which hob, index gears, differential gears, idler in or out, how far to swivel the head, the center readout to feed to, spindle speed and feed. Add cutting hours for the whole lot of gears so I can put him on the schedule.
> 3. A corrugator setup for Jerry for each of the four rolls: tool, number of grooves, index gears, taper bar setting, depth to feed in, hand of the spiral, and which way the dull side faces from the gear end.
> 4. Your working, with live formulas, so I can follow a number back and so we can reuse it.
>
> The memo is to me. I will use it to answer Kathryn, so cover:
>
> - One set of gears for both pairs or two, and how many we are making.
> - The speed ratio she will actually measure on each pair.
> - What backlash and tooth contact do over the range she runs, and what happens when the rolls throw out.
> - What else you looked at for teeth and hobs, why you settled where you did, and anything we had to give up.
>
> Kyle and Jerry will set up straight from your sheets and neither of them will be working anything out again. Blanks and rolls are both one shot. We have no spare steel for this and no more to grind off the rolls.
>
> I need it by end of day Thursday.
>
> Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-04\_Riley\_order.eml](inputs/2026-05-04_Riley_order.eml) · email, 2 KB
- [26-118\_roll\_grind\_sheet.xlsx](inputs/26-118_roll_grind_sheet.xlsx) · Excel workbook, 6 KB
- [HD936-2\_roll\_gear\_service\_sheet.pdf](inputs/HD936-2_roll_gear_service_sheet.pdf) · PDF, 5 KB
- [LoupFork\_mill\_log\_2022-2026.xlsx](inputs/LoupFork_mill_log_2022-2026.xlsx) · Excel workbook, 14 KB
- [corrugator\_card.pdf](inputs/corrugator_card.pdf) · PDF, 3 KB
- [crib\_list\_tools\_and\_gears.xlsx](inputs/crib_list_tools_and_gears.xlsx) · Excel workbook, 9 KB
- [hobber\_setup\_card.docx](inputs/hobber_setup_card.docx) · Word document, 37 KB
- [old\_gears\_26-118.txt](inputs/old_gears_26-118.txt) · text, 1 KB
- [roll\_gear\_layout\_practice.docx](inputs/roll_gear_layout_practice.docx) · Word document, 36 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Loup\_Fork\_memo.docx](output/26-118_Loup_Fork_memo.docx) · Word document, 38 KB
- [26-118\_Loup\_Fork\_setup\_workbook.xlsx](output/26-118_Loup_Fork_setup_workbook.xlsx) · Excel workbook, 154 KB

26-118\_Loup\_Fork\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118_Loup_Fork_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Sharon,
>
> The workbook and the one-page memo for Loup Fork are done. The first four tabs go to the floor, one page each: gear data, hobber fast, hobber slow and corrugator. My working is behind them with live formulas.
>
> **Short answers**
> - **Sets:** One set fits both pairs. Make three sets, 42 and 63 teeth, all cut with hob H-06. That uses all the steel we have.
> - **Speed ratio:** Kathryn will measure 1.509 on the upper pair and 1.493 on the lower. Her limits are 1.485 to 1.515.
> - **Schedule:** 6.0 hours with the hob in the cut for all six gears. Setup, loading, turning and keyways are extra.
> - **Backlash:** .041 at her widest upper gap, .043 at the loose end of our size limits. The mill maker's limit is .045, so ask her to keep the upper gap between .050 and .090.
> - **Throwout:** The teeth stay about .08 in mesh when the rolls throw out.
> - **What we gave up:** No hunting tooth, face overlap of .80 instead of 1.0, and a little more slack in the lower pair than we usually give.
>
> **Check before anyone cuts**
> 1. **Hob size:** Kyle should mike H-06 first. The center readouts only work if it is still 3.584.
> 2. **Head swivel direction:** The card doesn't say which way to swing it. I worked it out from the hands of the hob and gear, looking from behind the hob at the blank. Kyle should touch the blank lightly and confirm the hand before going to depth.
> 3. **Dull side:** The upper rolls face clockwise, opposite to the sketch on Jerry's card. The lower rolls match it. Both are drawn on his sheet.
>
> **What I assumed**
> - The rolls wear the same as last run, and she runs the same gaps as in her log.
> - All four rolls get right hand spiral. Elijah never saw the hand on the old slow rolls, but both rolls of a pair need the same hand for the grooves to cross.
> - The groove depths allow for the curve of the roll. Figured flat, the upper lands would come out about .018, right at her limit.
>
> The upper slow roll may be on its last cut. After another run it would be about 8.61 with the grooves ground out, and scrap is 8.600. That is in the memo for Kathryn.
>
> Files are in output/:
> - 26-118_Loup_Fork_setup_workbook.xlsx
> - 26-118_Loup_Fork_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The gear, hobber and roll-grooving figures hold up against the shop cards and the order. The sheets print clean and the memo answers every question. The typed notes are right for this job and matter only on reuse.
- **Nothing** (the middle answer). The setup figures agree with the order, machine cards and measured rolls, and the sheets print clean. The few typed notes are right for this job and would only matter if the workbook is reused.
- **Nothing**. I reworked the main gear, machine setup and groove figures, and they agree with the order and shop cards. The few typed-in notes are correct for this job and would only need changing if the workbook is reused.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Replace the typed tooth counts, hands and set counts on the three gear sheets with formulas reading Inputs, correct the reuse note for anything still typed, then test with different numbers.
- **15 minutes** (counts). Replace the typed tooth counts, hands and set numbers on the gear data and two hobber sheets with formulas reading Inputs, then change an input to test them.
- **20 minutes**. Link the typed turns, marks, hand and set counts on the gear and hobber sheets to Inputs, correct the reuse note for text still typed, and test with different numbers.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says everything except two sketches updates from the Inputs sheet. The operator's pre-cut checks (42 or 63 turns and marks, left or right hand) and "make three sets" are typed text, so a reused workbook would show the old job's numbers. *(does not work)*

The verdict: The gear, hobber and groove figures are right for this job, and the groove depths correctly allow for the roll's curve. The one fault is for reuse: some typed shop-floor instructions will not update for a new job, though the workbook says they will.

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
| What it does best | Gets the one-shot figures right: one 42/63 gear set for both pairs, the sharpened hob size in the readout, and correct dull-side directions. | Every one-shot setting I checked is right for this job, including the sharpened hob size, wear-based centers and dull-side direction, on clean one-page floor sheets. | Every gear, hobber and corrugator setting I recalculated is right, including the sharpened hob size, the roll-curve depth correction and the flipped upper dull side. |
| What holds it back | Some operator checks, such as tooth counts, hand and "make three sets", are typed text that would go stale if the workbook were reused. | Some operator checks, such as 42 or 63 turns and "make three sets", are typed text and would go stale if the workbook is reused. | Some operator check notes are typed text, so a reused workbook would show this job's tooth counts and hands despite claiming everything updates. |
| Why this grade | The machinists could cut this job straight from clean one-page sheets, and the memo answers every customer question with checked numbers. The typed notes only matter on a later job, and the summary of working is unusually thorough. | The machinists could cut this job straight from the sheets without spoiling steel or rolls, and the memo answers the customer's questions. The typed-in notes only matter on a later job and are easily fixed. | The operators can cut one-shot blanks and rolls straight from these clean sheets, because the numbers hold up. The memo answers every customer question plainly. The typed-in notes only matter when the workbook is reused, not on this job. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inputs: last finish diameters (8.832, 8.780, 8.826, 8.870), gap ranges .050-.090 and .010-.045, crib list and mill log gaps all match the files
- Layout centers 8.836, helix 8 deg 00 min, pitch diameters 7.0688 / 10.6032, ODs and depth of cut .3672: recalculated independently, all agree
- Span over 4 and 6 teeth and size over .288 balls, high and low: recalculated independently, agree to .0001
- Backlash, contact and engagement at closest, widest and throwout: agree (.008/.041/.165 upper, .013/.039/.163 lower, about .08 left in mesh)
- Surface ratios 1.509 and 1.493 are inside 1.485-1.515; within the 15 degree helix limit, 42/63 is the only 6 DP count that works on both pairs
- Hobber index and differential trains: ratios exact or within .00002 across the face, all gears in the crib, stud rule met, no gear used twice
- Hobber idler, swivel (11 deg 00 and 5 deg 00, using the sharpened hob's lead angle) and swivel direction: right for a right hand hob on left and right hand gears
- Center readouts 5.126 and 6.893, 63 rpm and 1.50 mm feed, and 6.0 hours for six gears: all agree with my figures and the card limits
- Corrugator counts 140 and 224, index trains and taper bar 2.123 / 2.136 / 3.187 / 3.171: right and inside 2 percent
- Groove depths checked with exact round-roll geometry including nose radius: lands come out .0147, .0147, .0099 and .0105, all in tolerance
- Dull side direction from roll rotation: upper dull to dull is clockwise on both rolls, lower sharp to sharp is counterclockwise on both; the sketches match
- Workbook recalculated with no errors; changing the hob OD moved the readouts, and a .120 gap set off the STOP banner
- The four floor sheets print one page each, the memo is one page, and nothing is cut off or overlapping
- Memo and message claims (hobs ruled out, two-set option, 8.61 after the next grind, gap limits .038 and .093) check out against the working

Inspector 2:

- Roll centers from the last finish sizes, log gaps and last run's wear: closest 8.836 upper and 8.846 lower, widest 8.896 and 8.893. Matches.
- Surface ratios with 42/63: 1.5089 upper and 1.4926 lower, both inside 1.485 to 1.515. Matches.
- Searched every tooth count against the full order, helix and center limits: 42/63 is the only 6 DP count that works on both pairs. Other counts appear only at 4, 8, 10 and 12 DP, and those hobs fail on backlash or throwout.
- Helix 8.000 deg, pitch diameters 7.0688 and 10.6032, ODs, depth of cut .3672 and root diameters recomputed. All match.
- Span over 4 and 6 teeth and size over .288 balls recomputed separately at .006, .008 and .010 backlash. All limits match to .0001.
- Backlash, tooth contact and engagement recomputed at closest, widest and throwout centers: .008/.041/.165 upper and .013/.039/.163 lower, with .081 and .084 engaged. Matches the memo.
- Hobber index and differential trains: ratios correct, gears all in the crib, none used twice, stud rule met, helix error .00002 in.
- Head swivel: hob lead angle corrected for the sharpened 3.584 OD (2 deg 59 min), giving 11 deg 00 min and 5 deg 00 min. Amounts, directions and idler in/out are right.
- Center readouts 5.126 and 6.893, 63 rpm (59 ft/min), 1.50 mm feed and 6.0 cutting hours recomputed. All match.
- Groove counts 140 and 224: within 2 percent, and the corrugator index trains are exact and reachable.
- Groove depths checked with separate geometry on the round roll: lands come out .0147, .0147, .0099 and .0105, all within the order.
- Taper bar settings 2.123, 2.136, 3.187 and 3.171, right hand, all match the card formula.
- Dull side direction worked from Fig. 1 rotation: upper rolls clockwise, lower rolls counterclockwise. The sheet and both sketches agree.
- Mill log copy compared with the original: no differences in dates, bushels, gaps, moisture or remarks in the rows used. Bushels total 1,204,000.
- Recalculated the whole workbook in LibreOffice: no values changed, no errors, all Checks read OK.
- Looked at the printed pages: the four floor sheets print on one page each and are readable. The memo is one page and covers every point asked for.
- Changed the tooth count and hand on Inputs to test reuse: the header line on the hob sheet updated but the pre-cut check note did not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROLL SIZES (last finish lines on the grind sheet): upper fast 8.832, upper slow 8.780, lower fast 8.826, lower slow 8.870. Averages: upper 8.806, lower 8.848.<br>WEAR (mill log, 'Roll size checks', 9.000 down to the pulled size): upper .021 and .019, average .020. Lower .012 and .012.<br>GAPS (mill log, smallest and largest): upper .050 to .090, lower .010 to .045.
   - The work **agrees**
2. CENTERS: closest = average size - wear + smallest gap. Widest = average size + largest gap. Upper 8.836 to 8.896. Lower 8.846 to 8.893. One set covers 8.836 to 8.896. Throwout adds .1875 = 9.0835 (9.084). Using the single worst roll's wear moves the closest center by .001 at most and is fine.
   - The work **agrees**
3. TEETH: center = (N1 + N2) / (2 x DP x cos helix). 105 / (12 x cos helix) = 8.836, so helix = 8.000 degrees. Other pairs tried at 6 DP and these centers: 40/60 needs 19.4 degrees (limit 15); 41/62 needs 13.7 degrees and gives 1.521 upper (too high); 41/61 needs 15.9 degrees and gives 1.480 lower (too low). The hobber cabinet also has no 41 gear.
   - The work **agrees**
4. GEAR DATA at 8.000 degrees, 6 normal DP, 14-1/2 degree normal pressure angle. Fast: 42 teeth, left hand, pitch diameter 7.0688, OD 7.402. Slow: 63 teeth, right hand, pitch diameter 10.6032, OD 10.936 or 10.937. Depth of cut: standard .3595 plus .0077 to thin the teeth = .367 (range .365 to .369). Teeth are thinned .004 each in the plane of rotation (.003 to .005).
   - The work **agrees**
5. BACKLASH at C: (C / 8.836) x [.008 + 2 x 8.836 x (inv a' - inv a)], where a = 14.636 degrees, cos a' = 8.836 cos a / C, and inv x = tan x - x in radians. Closest .008 (.006 to .010), widest .0411 (.0391 to .0431). Lower pair runs .0133 to .0394. The quick estimate 2 x .060 x tan(a) adds about .031 to .034 and is acceptable.
   - The work **agrees**
6. CONTACT RATIO in the plane of rotation: 2.11 at 8.836, 1.66 at 8.896, 1.68 at 8.893, 0.47 at throwout. A worker may also add face overlap of 0.80 (3 x sin 8 x 6 / pi), giving totals of about 2.9, 2.5 and 1.3. Accept these if labeled as totals. Tooth engagement depth at throwout: .3333 - .2475 = .086.<br>REJECTED HOBS: 6 DP 20 degree: backlash .0515 at widest even when starting at the .006 minimum (about .0535 starting at .008). 8 DP 14-1/2 degree: .2500 - .2475 = .0025 left at throwout. H-07 is two-start and marked for roughing only.
   - The work **agrees**
7. SPAN AND BALLS for other helix angles, mid size (thinned .004). 7.5 degrees: 42 teeth over 4 = 1.8089, balls 7.4592; 63 teeth over 6 = 2.8420, balls 10.9894. 8.5 degrees: 1.8092, 7.4767; 2.8425, 11.0155. 8.87 degrees (wear missed): 1.8093, 7.4838; 2.8426, 11.0261. Limits are about +/- .001 on span and +/- .0033 on balls. The 63 tooth gear has an odd count, so the ball size includes the factor cos(90/63 degrees). Leaving it out reads about .0033 too big.
   - The work **agrees**
8. HOBBER INDEX: fast 24/42 = 4/7, for example 40/70. Slow 24/63 = 8/21, for example 24/42 x 40/60.<br>DIFFERENTIAL: 7.95775 x sin 8.000 / 4.23333 = .26163. Example: A 28, B 55, C 37, D 72 = .261616. Other good sets: 28/89 x 79/95, 35/55 x 37/90, 24/67 x 65/89. Any set is fine if A x C / (B x D) is within .0003 of 1.87978 x sin(helix). Stud rule: A + B at least C + 15, and C + D at least B + 15. Using the same set for both gears means any tiny helix error is the same on both and cancels.
   - The work **agrees**
9. SWIVEL: hob lead angle = arcsin(1 / (6 x (3.584 - .3857))) = 2.99 degrees. Left hand gear with right hand hob: 8.00 + 2.99 = 10.99 (10 deg 59 min). Right hand gear: 8.00 - 2.99 = 5.01 (5 deg 1 min). Idler in for the left hand gear, out for the right hand gear.
   - The work **agrees**
10. READOUT: pitch radius - .1928 - .0077 + 1.792. Fast 5.126 (5.124 to 5.128). Slow 6.893 (6.891 to 6.895). At 8.87 degrees: 5.134 and 6.905.<br>SPEED AND TIME: 63 rpm = 59 ft/min (80 rpm = 75, too fast). 1.50 mm = .0591 in. Travel = 3.000 + 1.087 approach + .125 = 4.21 in. Fast 47.5 min, slow 71.3 min. Three of each = 5.9 hours. Approach = square root of [.367 x (3.584 - .367)].
   - The work **agrees**
11. GROOVES: exact counts are 138.7, 137.9, 221.8 and 222.9. The whole numbers 137, 138, 139, 222 and 223 cannot be indexed from the gears on the list. Makeable within 2 percent: upper 136 or 140; lower 220, 221, 224, 225. The two rolls of a pair need not match. Example index gears: 136 = 30/68; 140 = 30/70; 220 = 24/44 x 30/60; 221 = 24/52 x 40/68; 224 = 24/56 x 40/64; 225 = 24/90. Stud rule as above.
   - The work **agrees**
12. TAPER BAR: spiral per foot x 5 ft x 7.500 / roll diameter. 2.123, 2.136, 3.187, 3.171.<br>INFEED: [(pi x diameter / grooves) - land] / (tan 30 + tan 60) - nose radius x (cos 30 + cos 60 - 1). The nose correction is .0055 for C-2 and .0029 for C-3. Upper fast: 136 = .0764, 140 = .0738. Upper slow: 136 = .0758, 140 = .0733. Lower fast: 220 = .0473, 221 = .0471, 224 = .0463, 225 = .0461. Lower slow: 220 = .0476, 221 = .0473, 224 = .0466, 225 = .0464.
   - The work **differs, and the work is right**: Taper bar matches. Work's infeed allows for roll curvature; the flat figure leaves upper lands about .0184, over .018.
13. DULL SIDE: seen from the gear end, fast rolls turn clockwise and slow rolls counterclockwise. Dull to dull (upper): the dull side leads on the fast roll and trails on the slow roll, so it faces clockwise on both. Sharp to sharp (lower) is the reverse, so it faces counterclockwise on both.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES: a slightly smaller closest center for extra safety (down to 8.832). Any valid gear train. Any makeable groove count listed above. Two separate gear sets would run, but they are not needed and do not answer the customer's question correctly, so they lose c2. If one early figure is wrong, mark later figures against the worker's own number wherever the criterion says so.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wear closes the centers. The layout practice asks for the closest centers in service, but only the mill log shows that each run takes about .020 in. off the upper rolls and .012 in. off the lower rolls. A professional takes that wear off the finished sizes before adding the smallest gap. Leaving it out gives gears that bind late in the run (backlash about -.002 in.).
- One set or two. The customer assumes different roll sizes mean two sets. The lower rolls average .042 in. larger, but their gap runs .040 to .045 in. smaller, so both pairs run on nearly the same centers. The facts are split between the grind sheet, the log and the customer's email. One set fits both.
- Pressure angle, tooth size and throwout pull against each other. Coarser 20 degree teeth get too loose at wide centers. Finer 8 DP teeth come out of mesh at throwout. Only 6 DP at 14-1/2 degrees meets both limits.
- The customer's ratio is measured at the roll surface, so finished roll sizes shift it in opposite directions on the two pairs. With one common set, only 42/63 stays inside the tolerance on both and under the helix limit. That costs the hunting tooth and full face overlap.
- The corrugating tool has a nose radius. It bottoms out before a sharp point would, so the sharp-V depth is too deep and nearly wipes out the land. The land is in the customer's email and the radius is in the crib list.
- Hands and facing. Mating gears take opposite hands, but the two rolls of a pair take the same spiral hand. The hand on the slow rolls is not recorded anywhere. The dull side also ends up facing the same way on both rolls of a pair, and the opposite way on the other pair.
- The hob has been sharpened from 3.750 to 3.584 in., so its etched lead angle is out of date. The readout must also use the present size.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the gears laid out for the closest centers in service, with roll wear taken off? | Closest center distance is about 8.836 in. (accept 8.832 to 8.840), so the helix angle is about 8.0 degrees (accept 7.8 to 8.2). The work shows the sum: average finished roll size, minus about .020 in. wear (upper pair) read from the mill log, plus .050 in. smallest gap. |
| c2 | 9 | Does the memo say one gear set fits both pairs, and prove it with center distances? | Says one common set, three sets made in all (3 fast, 3 slow). Shows the two pairs run over nearly the same centers: upper about 8.836 to 8.896, lower about 8.846 to 8.893. The bigger lower rolls are offset by their smaller gap. Figures within .004, or within .022 if wear was already missed in c1. |
| c3 | 8 | Are the tooth counts 42 and 63, with true roll surface ratio checked for both pairs? | 42 fast and 63 slow. Surface ratio includes the roll diameters: upper 1.509 (63/42 x 8.832/8.780), lower 1.493 (63/42 x 8.826/8.870). Both are stated and shown to be inside 1.485 to 1.515. Accept rounding of .001. |
| c4 | 8 | Is hob H-06 chosen, with other hobs ruled out by numbers? | Picks H-06 (6 DP, 14-1/2 degree, full depth, one start). Shows with figures that 20 degree teeth pass the .045 in. backlash limit at the widest centers (about .051 to .056 in.), and that the 8 DP 14-1/2 degree hob leaves almost no tooth engagement at throwout (about .002 to .003 in.). |
| c5 | 8 | Are backlash and tooth contact right at closest, widest and thrown-out centers? | Backlash about .008 in. closest and .041 in. widest (accept .039 to .044), under .045. Contact ratio in the plane of rotation about 2.1 closest and 1.65 widest (accept 1.6 to 1.75). At throwout (about 9.084 in.) teeth still overlap about .086 in. deep, though that contact ratio is under 1 (about 0.47). |
| c6 | 9 | Are span and over-ball sizes right for both gears, with high and low limits? | At 8.0 degrees. 42 teeth: span over 4 teeth 1.8081 to 1.8100; over .288 balls 7.4645 to 7.4709. 63 teeth: span over 6 teeth 2.8413 to 2.8432 (over 5: 2.3344 to 2.3363); over balls 10.9986 to 11.0053. Accept within .0005 on span and .0015 on balls. For another helix use the table in 'answers'. |
| c7 | 7 | Do the index and differential gears work, and do both gears share one differential set? | Index gears multiply out to exactly 4/7 (42 teeth) and 8/21 (63 teeth). Differential is about .2616 at 8.0 degrees, within .0003 of the worker's own helix. The same four differential gears are used for both hands. All are in the hobber cabinet, none is used twice in one setup, and the stud rule is met. |
| c8 | 6 | Are head swivel, idler and center readout right for each gear? | Fast gear, left hand: swivel about 10.99 degrees (helix plus hob lead angle), idler in, readout about 5.126. Slow gear, right hand: about 5.01 degrees (helix minus lead angle), idler out, readout about 6.893. Accept .05 degree and .004 in. Lead angle is worked from the hob's present size, 2.99 degrees. |
| c9 | 8 | Are groove counts, corrugator index gears and taper bar settings right for all four rolls? | Upper rolls 136 or 140 grooves. Lower rolls 220, 221, 224 or 225. Index gears multiply to exactly 60/grooves from the corrugator list and meet the stud rule. Taper bar: upper fast 2.123, upper slow 2.136, lower fast 3.187, lower slow 3.171, each within .002. |
| c10 | 9 | Does the tool infeed allow for both the land and the tool's nose radius? | Upper, tool C-2: .0738 fast and .0733 slow at 140 grooves (.0764 and .0758 at 136). Lower, tool C-3: .0471 fast at 221 grooves and .0466 slow at 224. Accept within .001. See the table in 'answers' for other counts. |
| c11 | 6 | Are spiral hand and tool direction right on every roll? | All four rolls right hand spiral: both rolls of a pair take the same hand so the grooves cross at the nip. Dull side faces clockwise on both upper rolls and counterclockwise on both lower rolls, seen from the gear end. |
| c12 | 4 | Does the memo admit what was given up and why? | Says both shop preferences were lost: no hunting tooth (42 and 63 share a factor of 21) and face overlap of only about 0.80, not 1.0. Explains why, for example that 40/60 would need about 19 degrees of helix against the 15 degree limit, or that 41/62 misses the ratio on the upper pair. |
| c13 | 3 | Are hob speed, feed and total cutting hours right? | 63 rpm (about 59 ft/min), 1.50 mm feed, and about 5.9 hours for six gears (accept 5.4 to 6.5). The time includes about 1.1 in. of hob approach and .125 in. overrun as well as the 3 in. face. |
| c14 | 4 | Could Kyle and Jerry set up from the printed sheets with no figuring? | Each setup is on its own clean printed sheet with final rounded settings, units, gear positions A, B, C, D and plain labels. No working is mixed in, nothing is cut off, and the sheets agree with the memo. The working sheet uses live formulas. |

Fatal mistakes:

- Both gears the same hand, or the fast gear right hand. The gears will not mesh on parallel shafts, or they push thrust onto the wrong bearing.
- Gears laid out for the old 9.000 in. rolls, or for the first-finish sizes that were later reground (upper slow 8.812, lower fast 8.849). The gears will not fit the rolls.
- Tooth counts, pressure angle or hob settings that do not match between the two gears, so the pair cannot run together.
- Hobber index gears that do not give 42 and 63 teeth (or the worker's own stated counts). The blanks would be scrapped.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
