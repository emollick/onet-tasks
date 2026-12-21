# Simulate a museum figure's strumming arm

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 23947

> **O\*NET task:** Create mechanical models to simulate mechatronic design concepts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel simulation and short animation of a motor-driven guitarist's arm, so a museum board can decide whether to pay for its fabrication. |
|:---|:---|
| Employer (invented) | Deer Creek Motion Works, Leland, MS |
| To hand over | Excel simulation workbook and MP4 animation |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Gemini 4 Neon: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes; GPT-6.1 Terra: 2 hours 25 minutes; GPT-6.2 Sol: 9 hours |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 38 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen McCoy, Executive Director <hmccoy@porterbayoumuseum.org>  
> **To:** Linh Henry <lhenry@deercreekmotionworks.com>  
> **Cc:** Nicholas Franklin; Patrick Warren  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Agreement DCM-2611, Stage 2: simulation of the guitarist's strumming arm
>
> Dear Ms. Henry,
>
> On behalf of the Porter Bayou Music & Heritage Museum, I write to request the Stage 2 simulation model of the strumming arm for our seated guitarist figure. The Board meets on Monday, March 23, and will decide then whether to release funds for fabrication. I would be grateful to have your work by Wednesday, March 18.
>
> We ask for two items:
>
> 1. **An Excel workbook (.xlsx) containing the working model.** It should simulate the arm's motion and the gearmotor's response to it, including the start from rest. Mr. Warren, our exhibits technician, will keep the workbook and use it when we change songs. He must be able to enter a song's strokes per minute and obtain the drive voltage for it. He must also be able to alter the voltage, crank hole, pushrod length and gearmotor, and see the motion, speed, torque and pushrod force change accordingly. Excel is the only suitable software we have, and our computers do not permit macros.
>
>    The first sheet should state the crank hole, pushrod length and gearmotor you recommend, the drive voltage for each song, and how the arm measures against each requirement in Schedule B.
>
> 2. **A short animation (.mp4)** of the linkage in your recommended arrangement, seen from the audience side, with the guitar strings shown. Please run it at true speed for "Miss Odessa's Kitchen," for ten seconds or so. I shall show it to the Board.
>
> I enclose Schedule B, Mr. Franklin's concept drawing (PDF and DXF), Ms. Matthews's weights for the finished forearm, Mr. Warren's cue sheet, and the data sheet for the two gearmotors under consideration.
>
> Thank you for your care with this project.
>
> Yours sincerely,
>
> Helen McCoy  
> Executive Director  
> Porter Bayou Music & Heritage Museum  
> Shaw, Mississippi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AM-07\_forearm\_mass\_schedule.xlsx](inputs/AM-07_forearm_mass_schedule.xlsx) · Excel workbook, 7 KB
- [DCM-2611-SK1\_revB\_strum-arm-concept.dxf](inputs/DCM-2611-SK1_revB_strum-arm-concept.dxf) · CAD drawing (DXF), 69 KB
- [DCM-2611-SK1\_revB\_strum-arm-concept.pdf](inputs/DCM-2611-SK1_revB_strum-arm-concept.pdf) · PDF, 249 KB
- [DCM-2611\_Schedule\_B\_motion\_requirements.docx](inputs/DCM-2611_Schedule_B_motion_requirements.docx) · Word document, 38 KB
- [Gallery3\_audio\_cue\_sheet\_v4.xlsx](inputs/Gallery3_audio_cue_sheet_v4.xlsx) · Excel workbook, 6 KB
- [Tarrow\_TD-G4\_gearmotor\_data\_sheet.pdf](inputs/Tarrow_TD-G4_gearmotor_data_sheet.pdf) · PDF, 121 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DCM-2611\_strumming\_arm\_animation.mp4](output/DCM-2611_strumming_arm_animation.mp4) · film, 1.6 MB
- [DCM-2611\_strumming\_arm\_model.xlsx](output/DCM-2611_strumming_arm_model.xlsx) · Excel workbook, 3.7 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. McCoy,
>
> The Stage 2 workbook and animation are ready. In simulation, the recommended arrangement meets all ten Schedule B requirements for all six songs. Nothing has been built or tested yet.
>
> **Recommended arrangement:** crank hole H2 (25 mm), pushrod 259.5 mm, Tarrow TD45-26 gearmotor.
>
> | Song | Drive voltage |
> |---|---|
> | Sunup at the Gin | 12.9 V |
> | High Water Come Calling | 10.6 V |
> | Miss Odessa's Kitchen | 16.3 V |
> | Number Nine Highway Shuffle | 11.2 V |
> | Long Row Home | 14.3 V |
> | Porter Bayou Breakdown | 20.0 V |
>
> **Why the larger gearmotor:** the smaller TD37-24 is strong enough but not smooth enough. The arm's weight changes its speed by 12% to 19%, against the 10% allowed, so it fails on every song. With the TD45-26 the worst figure is 7.7%, on "High Water Come Calling."
>
> **Two matters for the Board**
>
> 1. **Should the arm stay on the beat through a whole song?** Schedule B does not ensure this. It allows a 1% tempo error, and the drive cannot sense or correct its own speed. Even with a gearmotor that matches its data sheet exactly, "High Water Come Calling" would finish about one full stroke ahead of the recording. For part of that song, the hand would move against the beat. A once-per-turn sensor that lets the controller correct itself would cure this. It is outside the present agreement and not priced here, and is best decided before fabrication.
> 2. **The voltages will need trimming at installation.** They rest on data-sheet values, and individual gearmotors vary. The Notes sheet gives Mr. Warren a short stopwatch method.
>
> **For Mr. Warren**
> - **Songs sheet:** he enters a song's strokes per minute and reads the voltage. Songs from 49 to 130 strokes per minute meet Schedule B with this arrangement.
> - **Try it sheet:** he can change the voltage, crank hole, pushrod length and gearmotor, and see the motion, speed, torque and pushrod force follow.
>
> The workbook has no macros. Its results agree with a separate calculation and with Ms. Matthews's bench checks. I tested it in LibreOffice, not in Excel itself, so please have Mr. Warren open it on a museum computer before the 23rd.
>
> **The animation** is silent and runs 12 seconds at true speed, beginning with the start from rest. The guitar, sleeve and seat box are see-through so that the linkage shows.
>
> Files are in output/:
> - DCM-2611_strumming_arm_model.xlsx
> - DCM-2611_strumming_arm_animation.mp4

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the voltages, speeds and start times separately and they matched. The workbook responds correctly to changed settings, and the animation fits the request. The slightly wrong swing figure for a rejected crank hole changes no decision.
- **Nothing** (counts). My separate simulation matched its speeds, smoothness and start times. The workbook responds correctly to new songs and settings, and the animation suits the Board. The one-degree slip about a rejected crank hole changes no decision.
- **Nothing**. My separate calculation gave the same speeds, smoothness and start times. The workbook responds correctly to new settings, and the animation matches it. The one-degree slip concerns a rejected crank hole and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The first sheet says the largest crank hole, H3, would swing the arm "about 31°". The workbook's own check table gives 31.7° to 32.1°, so it should say about 32°. H3 is still rightly ruled out. *(fact or figure)*

The verdict: The workbook and animation do what was asked: the recommended settings, song voltages and Schedule B results hold up when recalculated, and the model responds correctly to changed inputs. The only fault found is a harmless rounding slip about a rejected crank hole.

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
| What it does best | A live, macro-free model gives correct voltages and settings, checked against bench data, the drawing and a separate calculation. | A live, macro-free workbook turns strokes per minute into drive voltage and rechecks all ten requirements whenever a setting changes. | A live, macro-free Excel simulation that gives the voltage for any new song and correctly rejects the smaller gearmotor on smoothness. |
| What holds it back | The first sheet slightly misstates the swing of the rejected largest crank hole, about 31° instead of about 32°. | The first sheet understates the H3 swing as about 31° when its own check table shows about 32°, which changes nothing. | The first sheet misstates the H3 crank swing as about 31° when its own check table shows about 32°. |
| Why this grade | It picks the right crank hole, rod and motor, gives usable voltages, and lets the technician test changes easily. It also warns the Board that the arm will drift off the beat, which many would miss. | It recommends a sound arrangement, gives every song's voltage, and recalculated correctly when I changed the settings. It also warns the Board that the arm can drift off the beat. The animation is clear and at true speed. | Everything requested is there and works: entering a new song returned its voltage at once. The recommendation is sound, the Board is warned about drift from the music, and the only slip changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My own recalculation matched the voltages, speeds and start times, and confirmed the smaller motor is too uneven. The workbook and animation deliver what was asked. The known slips don't affect the recommendation or any song's voltage.
- **Nothing** (counts). My own separate simulation gave the same speeds, start times and smoothness for all six songs. The recommendation is sound and both requested files are complete. The known slips affect only unrealistic trial voltages and one rounded figure.
- **Nothing**. An independent calculation gave the same speeds, smoothness and start times for all six songs. The recommendation, voltages and animation answer the request. The known faults touch only unrealistic trial settings and one rounded figure, changing no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Try it sheet, the "Your own voltage" cell accepts 0 but treats it as blank. The sheet then shows the arm running normally at 16.3 V and meeting every requirement, when it should show the arm not moving. *(does not work)*
2. At a few very low trial voltages, such as 2.0 V on the smaller gearmotor, the Try it sheet says the arm stalls. It would in fact creep round at about 5 strokes a minute. No song runs anywhere near this slowly. *(does not work)*
3. The Summary sheet says crank hole H3 swings the arm about 31°. The workbook's own Checks sheet gives 31.7° to 32.1°, so it should say about 32°. H3 is still rightly ruled out. *(fact or figure)*

The verdict: The recommended settings and all six song voltages are correct, the workbook responds properly to changes, and the animation runs at true speed. The only faults are one misrounded angle and two odd readings at zero or very low trial voltages.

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
| What it does best | A live, macro-free workbook turns strokes per minute into drive voltage, checks every requirement, and is verified against bench data and a separate calculation. | A live, macro-free Excel model gives correct song voltages, rejects the smaller gearmotor for the right reason, and warns that songs will drift off the beat. | A live, macro-free model picks the right parts and voltages, is cross-checked three ways, and warns the Board about drifting off the beat. |
| What holds it back | The trial sheet mishandles a zero voltage and a few very low ones, and the workbook was not opened in Excel itself. | The trial sheet mishandles zero and a few very low voltages, and the file was never opened in Excel itself, though the message says so. | It was never opened in Excel itself, and typing zero volts on the trial sheet wrongly shows the arm running normally. |
| Why this grade | It picks the right parts, gives a voltage for every song, and lets the technician experiment safely. It also warns the Board the arm can drift off the beat, which many would miss. The slips are trivial. | The recommendation is correct and checked, the technician can use the workbook for new songs, and the animation follows the drawing at true speed. It also raises a timing problem the specification missed. The known slips are harmless. | Everything asked for is there and correct: a usable workbook, a clear first page and a true-speed animation. It also raises a timing problem the requirements missed. The few slips would not affect any real song. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Own geometry model over all three holes and every 0.5 mm rod setting: only H2 gives the swing, with 258.0 to 261.0 mm in tolerance. 259.5 mm gives 15.84° to 42.11°, as submitted.
- Pick clearance (41.3 mm top, 29.5 mm bottom) and rod angle (76.2° to 104.8°) recomputed: match.
- Own time-domain simulation with a rigid rod, for all six songs at the stated voltages: strokes per minute, speed variation, first-stroke time, RMS and peak torque all match. Rod force is within about 0.4 N, as the Notes say.
- TD37-24 re-simulated: speed variation 12.1% to 18.9%, so it fails B2.5 on every song. The choice of TD45-26 is right.
- Data sheet, mass schedule, cue sheet and drawing values checked against the Data sheet: all correct. The 2.306 N·m weight moment agrees with the bench pulls.
- Workbook recalculated in LibreOffice with 20 Try it cases (holes, rods, motors, tempos, own voltages): results follow correctly and match my simulation, except the stall message at very low voltage.
- Songs sheet tested with a spare row, a blank row, a changed hole and motor, and trimmed motor data: voltages, findings and the change warning all respond correctly.
- Claimed range of 49 to 130 strokes per minute checked at its ends: holds. 131 needs 22.2 V.
- Claim that 'High Water Come Calling' ends about one stroke ahead: 0.998 stroke, correct.
- Animation: 12 s at 60 fps, stroke period 37.5 frames = 96 per minute. Counter-clockwise crank, H2 pin, strings and audience-side view all correct.
- Macros and external links: none. Input cells are unlocked on the protected sheets.

Inspector 2:

- Forearm mass, moment and inertia rebuilt from AM-07: 1199 g, 0.2351 kg·m, 0.0617 kg·m². These match the workbook and the bench pulls.
- Scanned all three crank holes and every 0.5 mm rod setting. Only H2 with 258.0 to 261.0 mm meets B2.1 and B2.2, and 259.5 mm (15.8°/42.1°) is sound.
- Pick clearance (41 mm top, 29 mm bottom) and rod-to-forearm angle (76° to 105°) recalculated. Both agree.
- Wrote an independent time-step simulation with a full rigid-body pushrod. Strokes per minute, speed variation, first-stroke time, torque and rod force agree for all six songs, and all six voltages are confirmed.
- TD37-24 check: speed variation is about 12% to 19%, so it fails B2.5 on every song. The choice of TD45-26 is right.
- Recalculated the workbook in LibreOffice with about 25 changed inputs (voltage, hole, rod, gearmotor, tempo, weights, motor data). Results followed correctly with no error cells, except for an entry of 0 V.
- Low-voltage stall behaviour (0.5 to 1.5 V) compared with my simulation. It agrees.
- Claimed range of 49 to 130 strokes per minute tested at 48, 49, 50, 129, 130 and 131. It holds.
- Claims of 25% softer motor and 25% heavier forearm tested. Both still pass, at 9.8% speed variation.
- The 3% slow trimming recipe was run. The voltages rise as described.
- "High Water Come Calling" drift recalculated: about +1.0 stroke by the end, as stated.
- Animation: tracked the pick over all 720 frames against my simulation at 16.3 V. Mean error is 0.03°, true speed is confirmed, and the crank turns counter-clockwise. It runs 12 s with the strings shown.
- Page images of Summary, Try it, Songs, Notes and Checks viewed. They are legible with no overlaps.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Neon (Google): nothing**. Both the macro-free Excel model and true-speed Board animation accurately meet every requirement and update cleanly. The only slip is calling the rejected largest crank hole's swing about 31° instead of 32°, which changes nothing.

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The three faults affect only a 0 V edge case, an irrelevant \~5 strokes/min creep, and rounding H3 from 32° to 31°. None changes the recommendation, voltages, gearmotor choice, song compliance, or Warren's normal use, so it can be used as handed in.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. Complete and consistent with the drawing, bench checks and a separate calculation. One real fault: an entered 0 V is ignored and shown as a full pass. The low-voltage creep and H3 rounding change no result.
  - Make the Try it sheet treat an entered 0 V as a real voltage: today it ignores 0 and shows 16.3 V with full speed and all requirements met. (15 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both requested items are delivered: a macro-free workbook that meets all ten Schedule B requirements in simulation and provides song voltages and what-if checks, plus a 12-second true-speed animation. The remaining points are documented caveats, not work needed.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Workbook and true-speed animation give Board and technician a sound, checked recommendation and voltages for all six listed songs. The 48-stroke note and 0V Try-it edge case affect no listed song or fabrication choice, so they do not block use.
  - It found 2 mistakes that matter.
- **GPT-6.1 Terra (OpenAI): 2 hours 25 minutes**. The recommended arrangement and animation are usable, but misleading song-end figures and input handling could affect the Board’s decision or the technician’s later settings.
  - Correct the song-end position calculations to include the start from rest, and revise the Board summary and related explanations. (1 hour 30 minutes)
  - Make Try it distinguish 0 V from a blank, and check that its results and charts reflect the entered voltage. (35 minutes)
  - Restrict both pushrod-length inputs to available 0.5 mm settings and check the resulting requirement findings. (20 minutes)
  - It found 3 mistakes that matter.
- **GPT-6.2 Sol (OpenAI): 9 hours**. The motion model is reusable and the animation can stay if Miss Odessa’s settings are unchanged. The workbook is not ready for fabrication sign-off: an abrupt stop predicts 93 N of pull against the bracket’s 60 N limit.
  - Define and simulate how the controller stops and holds the arm at bottom throughout the 25-second gap; check each cue’s bracket force and motor torque before signing off. (4 hours)
  - Search permitted voltages for a passing setting in Songs and Try it; report no match, retest 47.7 and 131 strokes/min, and correct the stated tempo range. (2 hours 25 minutes)
  - Use the simulated position at the end of the music, including startup, for lead and lag; correct the Summary and remove instructions to start during the gap. (35 minutes)
  - Replace the one-reading calibration advice with warm, loaded verification of each cue, or enough measurements to identify both motor parameters independently. (20 minutes)
  - Make an entered zero run at zero volts and only a blank select automatic voltage; enforce or clearly flag off-step rod lengths and manual voltages. (25 minutes)
  - Show ‘Not evaluated’ for song-dependent checks when no cues are entered, instead of reporting zero results and an all-pass verdict. (20 minutes)
  - Distinguish slow turns from stalls, and separate full-turn geometry from the angles and clearances the simulated arm actually reaches. (45 minutes)
  - Label the work-per-turn comparison as a steady-turn balance check, not a check against the time trace. (10 minutes)
  - It found 9 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | Muse Ember | Notes states 'songs from 49 to 130 strokes per minute meet Schedule B; slower songs fail on smoothness (B2.5)'. The workbook's own calculation at 48 spm gives 8.2 V, 48.03 spm, speed variation 9.996% (Meets B2.5), first stroke 1.67 s, all other requirements Meets, and Songs 'Meets all' for a 48 spm spare cue. My independent simulation also passes 48 spm (9.9% variation). The correct lower bound on the workbook's own figures is 48, not 49 (upper bound 130 is correct: 131 needs 22.2 V). | no | **confirmed**: Recalculated at 48: 8.2 V, 9.996% variation, "Meets all"; 47 fails at 10.26%. The Notes' lower bound of 49 is one too high. | **confirmed**: LibreOffice recalc at 48 spm gives 8.2 V, 9.996% variation, and 'Meets all', contradicting Notes B6's lower bound of 49. |
| 2 | Muse Ember | Entering 0 V (or a negative voltage) as your own voltage is silently ignored and the calculated voltage is used instead, because N(0)=0 and N(negative)>0 is false. The sheet instructs 'Leave blank to use the voltage below', so blank and 0 must be distinguishable (e.g. ISNUMBER/="" check). Setting 0 V to test stall/off shows 16.3 V, 96.1 spm, 'Meets' instead of a stopped arm. | yes | **confirmed**: With 0 entered, the sheet still showed 16.3 V and 96.1 strokes, all "Meets". The cell's own entry rule says 0 to 24 V is allowed. | **confirmed**: Try it C10 validation allows 0 to 24 V, yet Turn try O196 and Try it D12 test >0, silently ignoring 0 V and using 16.3 V. |
| 3 | An inspector of this study | The text says H3 swings the arm "about 31°". It should say about 32°. | no | **confirmed**: Checks row 34 gives 32.07°, 31.66° and 31.93° for H3. All round to 32°, not the 31° stated on the Summary. | **confirmed**: Checks row 34 gives H3 swings of 32.07°, 31.66°, and 31.93° (all rounding to 32°), so Summary A33 saying 'about 31°' is wrong. |
| 4 | An inspector of this study | The text says crank hole H3 swings the arm "about 31°". The right figure is about 32°. | no | **confirmed**: Same slip as the previous report: the workbook's own H3 swings all round to 32°, while Summary A33 says 31°. | **confirmed**: Same mistake as report 3: Checks row 34 shows H3 swings 31.66° to 32.07°, rounding to 32° rather than 31°. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Crank hole H2 (25 mm radius). With the fixed pivots and 110 mm rocker it sweeps about 26.3 degrees; H1 gives about 21.0 and H3 about 31.7, so neither can meet both stroke limits of 16 and 42 degrees within 1 degree at any pushrod length.
   - The work **agrees**
2. Pushrod length about 259.5 mm (258.0 to 261.0 mm passes). At 259.5 mm the forearm runs from 15.8 to 42.1 degrees below horizontal; the pushrod-to-forearm angle stays between about 76 and 105 degrees.
   - The work **agrees**
3. Pick clearance at 259.5 mm: about 41 mm above the upper outer string at the top of stroke and about 30 mm below the lower outer string at the bottom, against 20 mm required.
   - The work **agrees**
4. Forearm totals from AM-07: mass 1.199 kg, center of mass 196 mm from the elbow (first moment 0.2351 kg.m), inertia about the elbow 0.0617 kg.m2. These agree with the bench checks (1201 g; mean pull 7.54 N at 306 mm). Adding half the 74 g rod at the pin changes results by only 1 to 2 percent.
   - The work **agrees**
5. Gearmotor TD45-26. Crank speed variation in steady running is at most about +7.5/-7.3 percent (at 62 strokes/min) and +4.8/-4.6 percent at 118. TD37-24 fails the 10 percent limit for every song: about +18/-16 percent at 62 and +11.7/-9.9 percent at 118.
   - The work **agrees**
6. Drive voltage with TD45-26, to 0.1 V: cue 1 (76/min) 12.9 V; cue 2 (62) 10.5 or 10.6 V; cue 3 (96) 16.3 V; cue 4 (66, not the 132 beats/min) 11.2 V; cue 5 (84) 14.3 V; cue 6 (118) 20.0 V. All are below 22 V and within 1 percent of tempo.
   - The work **agrees**
7. Gearmotor torque with TD45-26: RMS about 0.33 to 0.36 N.m against 2.0 rated; peak about 0.6 N.m in steady running and about 0.7 N.m during the start, against 6.0 permitted.
   - The work **agrees**
8. Pushrod force peaks at about 37 N (cue 6) against the 60 N limit, and just reverses to about -4 N in that song, so slight rod-end knock is possible. First full stroke from rest takes about 1.4 s at 62/min (slowest) and 0.9 s at 118/min, against 2.0 s.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
