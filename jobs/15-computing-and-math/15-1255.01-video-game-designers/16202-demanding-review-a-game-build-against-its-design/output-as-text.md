# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ditch\_Rider\_0.9.4\_design\_review\_memo.docx

[Open the file](output/Ditch_Rider_0.9.4_design_review_memo.docx) · Word document, 43 KB

**To:** Jesse Yoshida (engineering), Agnieszka Kelley (art and VFX), Peter Nunez (level design), Oscar Schultz (interface and audio), Emeka Abebe (QA)

**From:** Lead Game Designer

**Copy:** Kathleen Bailey, Sven Cox, Svetlana Lynch

**Date:** March 10, 2026

**Subject:** Design review of *Ditch Rider* build 0.9.4, and the work for 0.9.5

#### 1. Decision

**Build 0.9.4 is not fit for the pilot.** It is a sound base for 0.9.5, and that work starts on March 11 as set out below. Everything that must change fits the days you have. Until the headgate scene is fixed and retested, do not show 0.9.4 to patients or run it in demonstrations.

The level layouts, jump and crab timings are right. The build fails because it breaks the photosensitivity rule and four of the five pillars in the Game Design Document (GDD):

- The headgate scene flashes four times in one second.

- The two tablets play differently, because movement depends on frame rate. The clinics have the harder jumps and the easier crabs.

- The crab’s visual warning is off, so a muted player gets no warning.

- The sluice wheel needs two fingers, and in left-hand mode the gate button is on the wrong side.

- Dialogue moves on by itself, and subtitles are off.

F-numbers below refer to rows in the feedback register, which holds the full evidence and the closing test for each finding. Priority 1 rows must be closed before any patient plays 0.9.5.

#### 2. Why: the averages hide the faults

Round 5 reported both tablets together. Split by tablet, sound and free hands, the same telemetry reads differently. Figures are first attempts by the 60 patients; shaded cells miss the target.

| **Measure**                              | **Target**  | **Both tablets** | **T11, main campus** | **T8, clinics** |
|------------------------------------------|-------------|------------------|----------------------|-----------------|
| Planted hops of 4.2 m, dry levels        | 80–90%      | 64%              | 85%                  | 37%             |
| Planted hops of 4.2 m, storm             | 80–90%      | 37%              | 39%                  | 34%             |
| Silt crab, all players                   | 60–70%      | 63%              | 49%                  | 81%             |
| Silt crab, sound muted                   | 60–70%      | 56%              | 40%                  | 77%             |
| Gate opened without help, two hands free | 75% or more | 95%              | 94%                  | 96%             |
| Gate opened without help, one hand free  | 75% or more | 29%              | 32%                  | 24%             |

**Planted hops (F02, F03).** The simulation advances once per drawn frame, and run-up, braking, dash protection, jump buffer and camera follow are set per tick. The exported values match the GDD only at 60 frames a second. At 30, Paz takes 0.50 s to reach full speed instead of 0.25 s. She leaves a stepping stone at about 5.2 m/s instead of 6.0 and can cross about 4.0 m of a 4.2 m gap. No hop at that width was landed below 5.6 m/s. The T11 storm also runs at 30 frames a second (31 on average; 93% of frames miss), so the main campus meets the same fault there. The T11 average of 57 hides this.

**Silt crabs (F05).** The 63% averages two misses. On the T8 a dash protects Paz for 0.40 s instead of 0.20 s, so crabs are too easy. On the T11 the timing is correct but the amber glow is off and most children play muted. T11 players with sound on cleared 68%, so the crab itself is right. Fixing the step without the glow would make T8 crabs as unfair as T11 crabs. The two must ship together.

**Sluice gates (F06, F07).** The reported 93% counts gates opened by a nurse or moderator. The target is for gates opened without help. That figure is 67%, down from 91% in Round 4, before the two-finger wheel.

**Headgate scene (F01).** Each effect passes alone at two flashes a second. From 38 s the beacon and the lightning run together, and all six strikes after that put four flashes inside one second. The accepted limit is three, and the beacon is saturated red, the higher-risk colour.

#### 3. What each lead is to change

##### Jesse Yoshida, engineering: 9.2 of 10.5 days

- **Fixed simulation step, DR-188 (F02).** Run 60 steps a second on both tablets, with drawing interpolated. This is now the first job, not housekeeping. Change no movement values: they are correct at 60 steps. DR-189 is not needed and stays in the backlog.

- **Profile it first.** By March 13, give me the cost of the second step and the interpolation on each tablet. I have allowed 4.4 ms for the second step on the T8. Tell me the same day if interpolation adds more than 3 ms on the T8 or 1 ms on the T11.

- **One-thumb sluice wheel, DR-195 (F06).** Merge it back: 270 degrees, no slip when the thumb lifts.

- **Two data values (F09, F10).** Set dialogue to wait for a tap, and subtitles on by default.

- **Hook up** the crab glow (DR-190), the T8 painted water (DR-204) and the two button changes.

##### Agnieszka Kelley, art and VFX: 4.5 of 5 days

- **Headgate beacon, FX-32 (F01), first.** Stop the pulse. Fade the red up once over a second at 38 s, hold it steady, and fade it out at 62 s. Leave the lightning alone. Retiming the pulses would not be safe, because dialogue will now wait for a tap and the scene’s timing will vary.

- **Crab glow, DR-190 (F05).** Re-author for the new shell, on both tablets: amber, steady, for the full 0.60 s wind-up.

- **Two rain layers, DR-206 (F03),** on both tablets, and **painted water on the T8, DR-204 (F04).** Both need the Steering Group’s decision (section 6). Start them once Kathleen confirms it. The T11 water stays as it is.

- **Keep your last half day** for rework on the beacon, or for the shadow reserve in section 6.

##### Peter Nunez, level design: 0.25 of 3 days

- **Put L2-G04 back to 4.2 m (F12).** It was cut to 3.2 m in 0.9.3 without a change request. On the T11 all 34 children cleared it, so it asks nothing of them. On the T8 only 69% did, so a narrower gap does not cure the fault. Leave every other gap and ledge alone.

- **Check the lantern count (F17).** The screen shows 12, the level export has 10. Tell me by March 13 which is right.

##### Oscar Schultz, interface and audio: 1.5 of 3 days

- **Mirror the gate button in left-hand mode (F07).** On the T8 it sits 157 mm from the playing corner. The limit is 70 mm.

- **Enlarge the gate and dash buttons (F08)** to 7.5% of screen width, from 6.25%. They measure 10.8 mm on the T8 against a 12 mm minimum. At 7.5% they are 12.9 mm on the T8 and 16.3 mm on the T11. Jump and pause already pass. Send the layout to Jesse by March 12.

- **One-thumb wheel interface, DR-195 (F06),** with Jesse. The thumb that presses the button turns the wheel.

##### Emeka Abebe, QA: 7.2 of 7.5 days

- **Test on both tablets and report each separately.** Give frame times per level, with the storm on its own. A single average per tablet no longer counts as a pass.

- **Flash (F01).** Run the analysis on the merged build, not before: captured video of the storm and the whole headgate scene, once on each tablet. Include a pause at each line of dialogue. Pass is no more than three flashes of any kind, red included, in any one second. I expect two.

- **Movement (F02).** One scripted input must give the same launch speed, jump height and dash protection on both tablets, in and out of the storm.

- **One hand (F06 to F08).** Finish all four levels on each tablet with one thumb, once left and once right, opening every gate. Nobody else touches the tablet.

- QA is the tightest discipline, with 0.3 days spare. Nothing is to be added to 0.9.5 without my agreement.

#### 4. What to leave alone

- **Jump launch speed (9.0 m/s), gravity and the 4.2 m planted hop.** On the T11 outside the storm, where the values run as designed, children clear 85%. The design is right.

- **All crab timings,** the 0.8 s dash cooldown, five hearts and the lantern bird after three falls.

- **Camera look-ahead at 3.0 m (F11).** Falls where the landing was out of sight dropped from 1.9 to 0.4 a session between Rounds 4 and 5. That is Pillar 5 working. Here the GDD changes, not the build.

- **T11 water, full shadows on both tablets, and the lightning.**

- **The checkpoint pause (F16).** No child mentioned it, and no fall or hit came within two seconds of one.

#### 5. Rulings on the change requests and the producer’s recommendations

| **Proposal**                            | **Ruling**                       | **Reason**                                                                                                                                                                       |
|-----------------------------------------|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| a\. CR-019, DR-201: jump launch 9.6 m/s | **Declined**                     | The jump would rise to 1.97 m. Four of the six cape ledges in Levels 1 to 3 are at 1.90 or 1.95 m and would open before the cape is earned. It would not repair the slow run-up. |
| b\. CR-020, DR-202: planted hops 3.6 m  | **Declined**                     | It treats the symptom. Where the game runs correctly, Paz would clear a 3.6 m hop with over a metre to spare. L2-G04 at 3.2 m shows the pattern: 100% on the T11, 69% on the T8. |
| c\. CR-021: camera back to 2.0 m        | **Declined**                     | The change had no request, but it works. I am raising a request to set the GDD to 3.0 m.                                                                                         |
| d\. DR-193: background checkpoint saves | **Not in 0.9.5**                 | It needs 3 engineering days; 1.3 remain after the work above. Review it after the pilot opens.                                                                                   |
| e\. DR-203: separate T8 tuning table    | **Declined, also as a fallback** | It breaks Pillar 4, would not help the T11 storm, and would put the T8 wrong once the step is fixed.                                                                             |
| Keep the water on both tablets          | **T11 yes, T8 no**               | The T8 cannot hold 30 frames a second with the fixed step, the crab glow and live reflections together.                                                                          |

CR-017, the two-finger wheel, is reversed. It conflicts with Pillar 1, and only the Steering Group may change a pillar. The help button at gates (DR-196) is declined for the same reason: nobody should need a helper to play. DR-197, DR-198 and DR-199 are held because QA has no days for them.

#### 6. What gives way in the approved design

I recommend three changes to GDD 3.2. Kathleen will take them to the Steering Group. A decision on the first two is needed by **Friday, March 13**.

- **Section 10, live reflections on both tablets: T8 to painted water.** With the fixed step and the glow, I project that about 75% to 95% of T8 frames in Levels 3 and 4 would be late whenever a crab or the storm is on screen. The tablet would fall to about 20 frames a second there. Painted water brings the slowest stretch to under 30 ms of the 33.3 available. Updating reflections every second frame (DR-205) does not help, because the frames that redraw still run over. The loss is real: children on both tablets stopped to look at Paz upside down. But equal play at every site is a pillar, and the reflection is not.

- **Section 10, four layers of rain: two, on both tablets.** This takes 2.6 ms off a T11 storm frame that now runs about 1 ms over.

- **Section 8, camera look-ahead 2.0 m: 3.0 m.** No work is needed.

If painted water is refused, the fixed step and the glow still go in. Play will then be fair on the T8 but visibly jerky. If two rain layers are refused, the T11 storm stays near 30 frames a second, short of its target, though the jumps will be correct. Nobody should look for other cuts without asking me.

Half-resolution T8 shadows (DR-207) are my only reserve, for use if Jesse’s profile comes in high. I am asking for approval of that now, on condition.

#### 7. Order of work

| **By**      | **What must be done**                                                                           |
|-------------|-------------------------------------------------------------------------------------------------|
| Wed, Mar 11 | Beacon made steady. Dialogue and subtitle values set. Fixed step started.                       |
| Fri, Mar 13 | Jesse’s profile. Steering Group decision. Lantern count answer. Glow art finished.              |
| Tue, Mar 17 | Fixed-step branch build to QA, on both tablets. Rain finished.                                  |
| Thu, Mar 19 | Fixed step merged. T8 water art finished.                                                       |
| Tue, Mar 24 | Glow, water and one-thumb wheel in the build. Flash analysis passed on both tablets.            |
| Wed, Mar 25 | Last tests closed. Candidate cut at close of business.                                          |
| Mar 26–27   | Round 6. Svetlana to report every target by tablet, and crabs by sound and gates by free hands. |

If the fixed step will not be merged by March 20, tell me and Kathleen that day. There is no substitute for it, and without it the game is not ready for the five clinics. Do not fill the gap with a higher jump, shorter hops or a T8 table. After Round 6, only single data values may change before content lock on April 3.

Two things to watch in Round 6. The T8 figures should move towards the T11’s: hops up, and crabs down into the target range. On the T11, children with one hand free cleared 76% of the dry 4.2 m hops, against 92% with two. I am changing nothing for that yet, but I want the figure by free hands on both tablets (F18).

I will reissue the GDD as version 3.3. It will take in the change requests approved since November and whatever the Steering Group decides. Until then, where the GDD and an approved change request differ, follow the change request. The one exception is CR-017, which is reversed.

## Ditch\_Rider\_0.9.4\_feedback\_register.xlsx

[Open the file](output/Ditch_Rider_0.9.4_feedback_register.xlsx) · Excel workbook, 36 KB

**Sheet: Register**

| Ditch Rider 0.9.4: feedback register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each finding. Priority 1: breaks a pillar or the safety rule, or is needed to fix something that does; must be closed before any patient plays 0.9.5. Priority 2: departs from the design; goes into 0.9.5. Priority 3: no 0.9.5 work. Telemetry figures are first attempts by the 60 patients … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Finding | Evidence in the build | Where to find it | Design reference | Which should change | Ruling | Action | Owner | Priority | Work item | Test by which QA closes it | Answers | State | Closed on |
| F01 | Headgate scene flashes four times in one second | FX-32 beacon pulses every 0.50 s from 38.0 to 61.5 s (45% of screen, luminance 0.06 to 0.22, red #F01810). FX-31 lightning is two pulses 0.16 s apart (100% of screen). Six strikes fall while the beacon is on: 41.2, 45.7, 49.2, 52.7, 56.2 and 59.7 s. Each puts four flashes in one second, e.g. 41.0, … | Cue sheet: Full-screen effects; L4 headgate scene | GDD 10, Safety. Accepted limit: no more than three flashes in any one second, general or red. | Build | Not acceptable. Do not show 0.9.4 to patients or run it in demonstrations. The beacon stops pulsing; the lightning stays. | FX-32: fade up once over 1.0 s at 38 s, hold steady red, fade out at 62 s. No pulse. Do not retime the pulses: dialogue will wait for a tap (F09), so the scene timing will vary. | A. Kelley (effect)<br>E. Abebe (analysis) | 1 | New: effect timing; two flash analyses | On the merged build, capture the storm and the whole headgate scene on each tablet, waiting at least 10 s at every line of dialogue. The analysis finds no more than three general or red flashes in any one second (two expected). No two lightning strikes start less than 1.5 s apart, including when … | Cox reading 6 | Open |   |
| F02 | Movement and dash change with frame rate; the two tablets play differently | sim.advance = on\_render\_frame, no interpolation; acceleration, braking, jump buffer, dash protection and camera follow are per tick. They match the GDD only at 60 ticks a second.<br>At 30: rest to run 0.50 s (GDD 0.25); dash protection 400 ms (GDD 200); buffer 0.27 s (GDD 0.13); camera settle 0.78 … | Tuning export: sim, paz\_move, paz\_dash, camera. Telemetry: launch\_speed\_mps, apex\_m, dash\_invuln\_ms | Pillar 4. GDD 4, 4.1, 8, 12 | Build | The values are right; the step is wrong. DR-188 moves from low priority to first job. DR-189 is not needed (and at 13 days exceeds the 10.5 available). | Run the simulation at a fixed 60 steps a second on both tablets, drawing interpolated. Change no tuning value. Profile cost on both tablets by March 13. Branch build to QA by March 17; merge by March 19. Must ship with F05. | J. Yoshida | 1 | DR-188 | One scripted input, run on each tablet in a dry level and in the storm, and once with drawing held to 30 fps on the T11. Every run: 0 to 6.0 m/s in 0.25 s and back to rest in 0.17 s, within one step; take-off 6.0 m/s from a 1.35 m run-up; apex 1.72 m within 0.02; dash\_invuln\_ms 200; buffer 0.13 s; … | Cox readings 1 and 4 | Open |   |
| F03 | T11 storm runs at about 30 frames a second | L4 storm on T11: 30.6 fps, 93% of frames late. Mean cost 17.4 ms against 16.7; rain is 5.2 ms of it. The T11 average of 57 fps hides this. With movement tied to frames, 4.2 m hops on T11 fall from 85% dry to 22/56 (39%) in the storm, and running gaps to 21/28 (75%). | Frame capture: T11, L4 storm. Telemetry: L4-G15, G16, G17 | GDD 10, Performance (60 fps held through every level) and Look (four rain layers) | GDD (rain layers), then build | The two lines of GDD 10 cannot both be met. The frame rate stays; two rain layers go. F02 repairs the jumps; this repairs the frame rate. | Cut the storm from four rain layers to two on both tablets, once the Steering Group agrees. | A. Kelley | 2 | DR-206 | Frame capture of the full storm and headgate scene on T11: at least 99% of frames at 16.7 ms, checkpoint saves excluded. Projected 95th percentile is 15.6 ms. Storm reported on its own line. | Cox reading 2 | Open: needs Steering Group |   |
| F04 | T8 cannot carry the fixed step, the crab glow and live reflections together | T8 storm now costs 29.8 ms of 33.3. The fixed step adds a second 4.4 ms step per frame and the glow 1.5 ms. Projected late frames: 74% in L3 and 87% in L4 with a crab on screen, 95% in the storm. A late frame lasts 50 ms. Painted water saves 5.5 ms net: 95th percentile under 30 ms in every segment, … | Frame capture: T8. Work items DR-188, 190, 204, 205, 206, 207. See Evidence sheet | GDD 10, Look (real-time reflections on both tablets). Pillar 4 | GDD (T8 reflections), then build | The T8 goes to painted water. The T11 is unchanged. DR-205 declined. The look may differ between sites; reach, timing and difficulty may not. | Bake the banks and sky into T8 water and remove its live reflections, once the Steering Group agrees. T11 untouched. If interpolation adds more than 3 ms on T8, bring in DR-207 (reserve, F19). | A. Kelley (art)<br>J. Yoshida (hook-up) | 1 | DR-204 | Frame capture of all four levels on T8 with DR-188 and the glow in: at least 99% of frames at 33.3 ms in every level and in the storm, checkpoint saves excluded. T11 water matches 0.9.4 by eye. | Cox: keep the water on both tablets | Open: needs Steering Group |   |
| F05 | The crab has no visual warning | vfx.crab\_windup\_glow = false on both tablets. Cue sheet: wind-up picture Off, sound On. The T11 capture at +0.40 s of the wind-up shows a plain shell. CR-016, which asked for this on T8 only, was withdrawn.<br>First-attempt clears: T11 154/316 (49%), T8 201/248 (81%); pooled 63%. T11 muted 87/217 … | Tuning export: vfx. Cue sheet row 13. T11 capture. Telemetry: crab\_lunge | Pillar 3. GDD 6.1, 12 | Build | Put the glow back on both tablets. Change no crab value. The 63% is not a pass: neither tablet is in range. | Re-author vfx\_crab\_glow for the new shell mesh: amber, steady, for the full 0.60 s. Set crab\_windup\_glow true. Ship with F02, which removes the doubled T8 dash protection. | A. Kelley (effect)<br>J. Yoshida (enable) | 1 | DR-190 | With sound off, on each tablet, the glow starts with the wind-up, lasts 0.60 s and does not flicker, on all ten crabs. dash\_invuln\_ms is 200 on both tablets.<br>Round 6 check: 60 to 70% on each tablet; muted reported separately. | Cox reading 3; CR-016 | Open |   |
| F06 | The sluice wheel needs two fingers | sluice\_gate.gesture = two\_finger\_twist (CR-017, in from 0.9.3). Opened without help: 146/217 (67%), against 91% in Round 4. Two hands free 120/126 (95%); one hand free 26/91 (29%). One-handed children had help 52 times and skipped 13 gates. The reported 93% includes gates opened with help. | Tuning export: sluice\_gate. Telemetry: sluice\_gate, free\_hands. Round 5 notes S13, S40 | Pillar 1. GDD 7, 12 (opened without help, 75% or more) | Build | CR-017 is reversed. It conflicts with Pillar 1, and GDD 1.1 reserves changes to pillars to the Steering Group. The one-thumb wheel returns. | Merge back the archived one-thumb wheel: 270 degrees, no slip, turned by the thumb that pressed the button, in both hand modes. | J. Yoshida (code)<br>O. Schultz (interface) | 1 | DR-195 | One tester opens all four gates with one thumb, left then right, on each tablet, second hand off the device. Lifting the thumb halfway keeps the progress.<br>Round 6 check: 75% or more opened without help by children with one hand free, on each tablet. | Cox reading 5; CR-017 | Open |   |
| F07 | Gate button is not mirrored in left-hand mode | T8 left-hand capture: jump, dash and pause are mirrored; gate stays at the right edge. Its centre is at pixel (1140, 534), 157 mm from the bottom left corner. Mirrored, it would be about 40 mm. | T8 left-hand capture, measured at 189 ppi | Pillar 1. GDD 9: every control mirrored; centre within 70 mm | Build | The button moves. The layout is shared, so I take the fault to be on both tablets. | Mirror the gate button in left-hand mode, to the place shown in GDD Figure 1. | O. Schultz (layout)<br>J. Yoshida (hook-up) | 1 | New: one control (with F08) | Captures in left-hand mode on both tablets: centres of jump, dash and gate each within 70 mm of the bottom left corner. |   | Open |   |
| F08 | Dash and gate buttons are too small on the T8 | Both measure 80 px on the T8: 10.8 mm. On the T11 they are 120 px: 13.6 mm. Jump (13.4 mm) and pause (10.1 mm) pass on the T8. | Both captures, measured to the outside of the white ring | GDD 9: at least 12 mm on either tablet | Build | Enlarge both. Keep the fraction-of-width layout. | Set gate and dash to 7.5% of screen width, from 6.25%. That gives 96 px, 12.9 mm on the T8 and 144 px, 16.3 mm on the T11. Keep the gaps between buttons clear. | O. Schultz (layout)<br>J. Yoshida (hook-up) | 2 | New: two controls (gate shared with F07) | Captures on both tablets, both hand modes: gate, dash and jump at least 12 mm, pause at least 9 mm, no two rings touching, reach still within 70 mm. |   | Open |   |
| F09 | Dialogue moves on by itself | dialogue.advance = auto, 3.0 s. This is the change declined in CR-014. S17 had a blood pressure check during the talk with Tía Remedios and asked what she had said. | Tuning export: dialogue. Change log CR-014. Round 5 note S17 | Pillar 2. GDD 8: dialogue waits for a tap | Build | Restore the approved behaviour. | Set dialogue.advance to wait for a tap. | J. Yoshida | 1 | New: one data value | On each tablet, leave one line in every scene for two minutes, including all three lines of the headgate scene. The line stays until tapped and the scene then carries on. | CR-014 | Open |   |
| F10 | Subtitles are off by default | dialogue.subtitles\_default = false. CR-011 was approved on December 18 and due in 0.9.0. 42 of 60 patients played muted, so speech was lost to them unless they opened settings. | Tuning export: dialogue. Change log CR-011. Round 5 report, table 1 | Pillar 3. CR-011 (amends GDD 8) | Build | Put in the approved change. | Set dialogue.subtitles\_default to true. | J. Yoshida | 1 | New: one data value | Fresh install on the ward profile, each tablet, English and Spanish: subtitles show from the first line without opening settings. | CR-011 | Open |   |
| F11 | Camera look-ahead is 3.0 m; the GDD says 2.0 m | camera.look\_ahead\_m = 3.0 since 0.9.3, with no change request. Falls with the landing out of sight fell from 1.9 to 0.4 a session, Round 4 to Round 5. S28: "I like that I can see over there before I go." | Tuning export: camera. Round 5 report, table 2 and note S28 | Pillar 5. GDD 8 | GDD | Keep 3.0 m in the build and change the GDD. CR-021 declined. Camera settling on the T8 is put right by F02. | No build work. Raise a change request to set GDD 8 to 3.0 m. | Lead Game Designer | 2 | None | look\_ahead\_m still reads 3.0 in the 0.9.5 export.<br>Round 6 check: out-of-sight falls 0.4 a session or fewer. | CR-021; Cox reading 7 and recommendation c | No build work: GDD change to approve |   |
| F12 | Planted hop L2-G04 was narrowed to 3.2 m | Level export: L2-G04 planted, 3.2 m, last edited 0.9.3. No change request. The other six planted hops are 4.2 m. First attempts: T11 34/34, T8 18/26 (69%). Including it lifts the pooled hop figure from 56% to 61%. | Level export: L2-G04. Telemetry | GDD 5: planted hop 4.2 m | Build | Restore the approved width. The narrower gap hid the T8 fault and did not cure it. | Set L2-G04 to 4.2 m, run-up 1.35 m. Touch no other gap. | P. Nunez | 2 | New: one gap | The 0.9.5 level export shows all seven planted hops at 4.2 m. With F02 in, the scripted jump clears L2-G04 on both tablets. |   | Open |   |
| F13 | Proposal: raise jump launch to 9.6 m/s | Bare-jump apex would rise from 1.72 to 1.97 m. Cape ledges L1-E02 and L2-E08 (1.90 m) and L2-E06 and L3-E10 (1.95 m) would open without the cape: four of the six in Levels 1 to 3. Apex would break its own range (1.65 to 1.85 m). The slow T8 run-up would remain. | Tuning export. Level export: ledges. Jump arithmetic on Evidence sheet | GDD 4, 5 (cape ledges out of reach until the cape is earned) | Neither | CR-019 declined. Launch speed stays at 9.0 m/s. | None. | Lead Game Designer | 3 | DR-201, not scheduled | jump\_launch\_mps still reads 9.0 in the 0.9.5 export, and no cape ledge can be mantled with a bare jump on either tablet. | CR-019; Cox recommendation a | Closed by ruling |   |
| F14 | Proposal: shorten every planted hop to 3.6 m | Where the game runs as designed (T11, dry), 4.2 m gives 85%: inside the target. Paz can cover 4.7 m from a full-speed take-off, so 3.6 m would leave 1.1 m to spare. L2-G04 at 3.2 m gave 100% on T11 and 69% on T8. | Telemetry. Level export | GDD 5, 12 | Neither | CR-020 declined. Planted hops stay at 4.2 m. | None. | Lead Game Designer | 3 | DR-202, not scheduled | Covered by the F12 export check. | CR-020; Cox recommendation b | Closed by ruling |   |
| F15 | Proposal: separate T8 tuning table, held as a fallback | The table would be chosen by model number. The T11 storm has the same fault as the T8, so the table would miss it. Once F02 is in, a T8 table would make the T8 wrong. | Work item DR-203. Frame capture: T11 storm | Pillar 4 | Neither | Declined, and not to be held as a fallback. | None. | Lead Game Designer | 3 | DR-203, not scheduled | The 0.9.5 tuning export holds one set of movement and dash values. | Cox recommendation e | Closed by ruling |   |
| F16 | Short pause when a checkpoint saves | About 0.13 to 0.15 s per save (32 in the frame capture). No child mentioned it. No fall or hit in the telemetry came within two seconds of a checkpoint. Saves work: the longest play between checkpoints was 91 s. | Frame capture: checkpoint\_save. Telemetry. Round 5 report, section 3 | Pillar 2 (met). GDD 8 | Neither, for 0.9.5 | Leave it. DR-193 needs 3 engineering days and 1.3 remain. It does not outrank a pillar. | None in 0.9.5. Review after the pilot opens. | Lead Game Designer | 3 | DR-193, deferred | No regression: save on touch and on app suspend still work on both tablets with F02 in. | Cox recommendation d | Deferred |   |
| F17 | Lantern tally shows 12; the levels hold 10 | Both captures read 7 / 12. The level export has ten lanterns (L1-N01 to L4-N10) and telemetry records the same ten. As it stands, a child cannot complete the tally. | Both captures. Level export. Telemetry: lantern\_lit | GDD 2 (Tía Remedios and the lantern tally), 7. The GDD gives no total. | To be settled | No ruling until the cause is known. If the total is a single data value it may be corrected before content lock. No new lanterns in 0.9.5. | Tell me by March 13 whether two lanterns are missing or the total is wrong. | P. Nunez | 3 | Not scheduled | The total on screen equals the number of lantern objects in the level export. |   | Open: answer due March 13 |   |
| F18 | One-handed players land fewer planted hops | 4.2 m hops on T11, dry: one hand free 41/54 (76%), two hands 65/71 (92%). The one-hand sample is 14 children. On the T8 the frame-rate fault hides any comparison. | Telemetry: free\_hands | Pillar 1. GDD 12 | Neither yet | Watch it. Do not change the hop on this evidence. | Report hops, crabs and gates by free hands, and every target by tablet, in Round 6. | S. Lynch | 3 | None | The Round 6 report has these tables. If one-handed players are below 80% on both tablets, the finding returns to me before content lock. |   | Watch in Round 6 |   |
| F19 | T8 shadows are the only reserve | shadow\_resolution is full on both, as designed. DR-207 would save 1.1 ms on the T8. With painted water in, the projected T8 margin is already 3.6 ms at the 95th percentile. | Tuning export: vfx. Frame capture | GDD 10: shadows full resolution | Neither, unless the reserve is used | Leave shadows full. Use DR-207 only if the DR-188 profile shows interpolation adding more than 3 ms on the T8. | Hold. Ask the Steering Group now for conditional approval. | Lead Game Designer | 3 | DR-207, reserve | shadow\_resolution reads full on both tablets in the export. If the reserve is used, T8 reads half and F04 is retested. |   | Held in reserve |   |
| F20 | Averages were taken as passes | Performance was passed on one average per tablet, play targets on both tablets pooled, and flashes on each effect alone. Each hid a fault (F01 to F06). | Producer’s report, March 9. Round 5 report, table 2 | GDD 10, 12. Pillar 4 | Method | From 0.9.5, results are reported by tablet and by level, with the storm separate. Effects that can overlap are flash-checked together. | Use the split in all 0.9.5 test reports and in Round 6. | E. Abebe<br>S. Lynch | 2 | Inside existing test days | The 0.9.5 test report has a line for each tablet in each level and the storm. | Cox readings 2, 3 and 6 | Open |   |
| F21 | GDD 3.2 is behind the approved change requests | The build correctly follows CR-009 (cooldown 0.8 s), CR-010 (crab rest 1.4 s), CR-012 (five hearts), CR-013 (dust 0.8 s) and CR-015 (rest prompt 20 min); GDD 3.2 still shows the old values. CR-018 (menu music 90 s) cannot be checked from the exports supplied. | Change log. Tuning export. See Values checked sheet | GDD: changes after approval by numbered change request | GDD | The build is right. The GDD catches up. | Issue GDD 3.3 with CR-009 to CR-013, CR-015 and CR-018, plus the Steering Group’s decisions. Leave out CR-017. | Lead Game Designer | 2 | None | Every value in the 0.9.5 export matches GDD 3.3. QA to confirm the music loop by ear. |   | No build work: document |   |
| F22 | Other proposed items | DR-196 help card at gates; DR-197 parallax trees (T8 +0.7 ms); DR-198 haptic tick; DR-199 Spanish voice for Abuelo Chon, L2. Each needs 0.25 to 0.5 QA days; together 1.75. QA has 0.3 spare. | Work items and capacity | Pillar 1 (DR-196) | Neither | DR-196 declined: with one-thumb gates nobody should need a helper. DR-197, DR-198 and DR-199 held for a later build. | None in 0.9.5. | Lead Game Designer | 3 | DR-196 to 199, not scheduled | None of the four appears in 0.9.5. |   | Closed by ruling |   |

**Sheet: Work for 0.9.5**

| Work directed into 0.9.5, against days available |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Estimates are those in the work items file and its standard estimates. Totals and balances are formulas. Moving and resizing the gate button is counted as one job on one control. |   |   |   |   |   |   |   |   |   |
| Order | Work | Item | Finding | Engineering | Art and VFX | Level design | UI and audio | QA | Basis and note |
| 1 | Headgate beacon made steady | New | F01 |   | 0.5 |   |   | 0.25 | Standard: timing of one effect |
| 2 | Flash analysis, storm and headgate scene, T11 and T8 | New | F01 |   |   |   |   | 0.5 | Standard: one analysis, twice. Run on the merged build. |
| 3 | Dialogue waits for a tap | New | F09 | 0.1 |   |   |   | 0.1 | Standard: one data value |
| 4 | Subtitles on by default | New | F10 | 0.1 |   |   |   | 0.1 | Standard: one data value |
| 5 | Fixed simulation step | DR-188 | F02 | 6 |   |   |   | 3 | Work item. Profile due March 13. |
| 6 | Crab glow back on | DR-190 | F05 | 0.5 | 1 |   |   | 0.5 | Work item. Same build as DR-188. |
| 7 | One-thumb sluice wheel | DR-195 | F06 | 1.5 |   |   | 0.5 | 1 | Work item |
| 8 | Gate button mirrored and enlarged | New | F07, F08 | 0.25 |   |   | 0.5 | 0.25 | Standard: one control |
| 9 | Dash button enlarged | New | F08 | 0.25 |   |   | 0.5 | 0.25 | Standard: one control |
| 10 | Painted water on T8 | DR-204 | F04 | 0.5 | 2 |   |   | 0.5 | Work item. Needs Steering Group decision by March 13. |
| 11 | Two rain layers, both tablets | DR-206 | F03 |   | 1 |   |   | 0.5 | Work item. Needs Steering Group decision by March 13. |
| 12 | L2-G04 back to 4.2 m | New | F12 |   |   | 0.25 |   | 0.25 | Standard: one gap |
|   | Total directed |   |   | 9.2 | 4.5 | 0.25 | 1.5 | 7.2 |   |
|   | Days available, March 11 to 25 |   |   | 10.5 | 5 | 3 | 3 | 7.5 | Capacity sheet. Engineering is net of the half day held for build support. |
|   | Balance |   |   | 1.3 | 0.5 | 2.75 | 1.5 | 0.3 | QA is the limit. Spare days elsewhere cannot be used without QA time. |
| Reserve: use only if the DR-188 profile comes in high |   |   |   |   |   |   |   |   |   |
|   | Work | Item | Finding | Engineering | Art and VFX | Level design | UI and audio | QA | Basis and note |
|   | Half-resolution shadows on T8 | DR-207 | F19 |   | 0.5 |   |   | 0.25 | Trigger: interpolation adds more than 3 ms on T8. Same half day of art is the allowance for beacon rework. |
|   | Balance if the reserve is used |   |   | 1.3 | 0 | 2.75 | 1.5 | 0.05 |   |
| Not going into 0.9.5 |   |   |   |   |   |   |   |   |   |
|   | Work | Item | Finding | Engineering | Art and VFX | Level design | UI and audio | QA | Why |
|   | Save checkpoints in the background | DR-193 | F16 | 3 |   |   |   | 1 | Engineering would be 1.7 days over and QA 0.7 over. Deferred. |
|   | Raise jump launch speed (CR-019) | DR-201 | F13 | 0.1 |   |   |   | 1 | Declined |
|   | Shorten planted hops (CR-020) | DR-202 | F14 |   |   | 1 |   | 0.5 | Declined |
|   | Camera back to 2.0 m (CR-021) | New | F11 | 0.1 |   |   |   | 0.1 | Declined. The GDD changes. |
|   | Second tuning table for T8 | DR-203 | F15 | 2 |   |   |   | 1.5 | Declined |
|   | Convert per-tick values to per-second | DR-189 | F02 | 13 |   |   |   | 4 | Exceeds capacity alone. Not needed with DR-188. |
|   | Reflections every second frame on T8 | DR-205 | F04 | 0.5 |   |   |   | 0.5 | Declined. Frames that redraw still run over. |
|   | Ask-for-help button at gates | DR-196 | F22 | 0.5 |   |   | 0.5 | 0.5 | Declined |
|   | L1 cottonwood parallax | DR-197 | F22 |   | 1.5 |   |   | 0.25 | Held |
|   | Haptic tick when a lantern lights | DR-198 | F22 | 1 |   |   | 0.5 | 0.5 | Held |
|   | Spanish voice for Abuelo Chon, L2 | DR-199 | F22 |   |   |   | 1.5 | 0.5 | Held |

**Sheet: Sequence**

| Order of work, day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planned days for engineering and QA, the two disciplines whose order matters. It assumes both can be drawn on evenly, up to one day a day; J. Yoshida and E. Abebe should move work within it as their calendars need, holding the dates in the memorandum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discipline | Work | 2026-03-11 | 2026-03-12 | 2026-03-13 | 2026-03-16 | 2026-03-17 | 2026-03-18 | 2026-03-19 | 2026-03-20 | 2026-03-23 | 2026-03-24 | 2026-03-25 | Total | Estimate |
| Engineering | Dialogue and subtitle values | 0.2 |   |   |   |   |   |   |   |   |   |   | 0.2 | 0.2 |
| Engineering | DR-188 fixed step (branch build March 17, merge March 19) | 0.8 | 1 | 0.5 | 1 | 1 | 1 | 0.7 |   |   |   |   | 6 | 6 |
| Engineering | Gate and dash buttons hook-up |   |   | 0.5 |   |   |   |   |   |   |   |   | 0.5 | 0.5 |
| Engineering | DR-190 crab glow hook-up |   |   |   |   |   |   | 0.3 | 0.2 |   |   |   | 0.5 | 0.5 |
| Engineering | DR-204 T8 painted water hook-up |   |   |   |   |   |   |   | 0.5 |   |   |   | 0.5 | 0.5 |
| Engineering | DR-195 one-thumb wheel |   |   |   |   |   |   |   | 0.3 | 1 | 0.2 |   | 1.5 | 1.5 |
| Engineering | Day total | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.2 | 0 | 9.2 | 9.2 |
| QA | Dialogue and subtitle values | 0.2 |   |   |   |   |   |   |   |   |   |   | 0.2 | 0.2 |
| QA | Beacon effect check |   | 0.25 |   |   |   |   |   |   |   |   |   | 0.25 | 0.25 |
| QA | L2-G04 width |   | 0.25 |   |   |   |   |   |   |   |   |   | 0.25 | 0.25 |
| QA | Gate and dash buttons |   |   |   | 0.5 |   |   |   |   |   |   |   | 0.5 | 0.5 |
| QA | DR-188 fixed step |   |   |   |   | 1 | 0.5 | 0.5 | 1 |   |   |   | 3 | 3 |
| QA | DR-206 two rain layers |   |   |   |   |   | 0.5 |   |   |   |   |   | 0.5 | 0.5 |
| QA | DR-190 crab glow |   |   |   |   |   |   |   |   | 0.5 |   |   | 0.5 | 0.5 |
| QA | DR-204 T8 painted water and frame capture |   |   |   |   |   |   |   |   | 0.5 |   |   | 0.5 | 0.5 |
| QA | Flash analysis, both tablets |   |   |   |   |   |   |   |   |   | 0.5 |   | 0.5 | 0.5 |
| QA | DR-195 one-thumb wheel |   |   |   |   |   |   |   |   |   | 0.5 | 0.5 | 1 | 1 |
| QA | Day total | 0.2 | 0.5 | 0 | 0.5 | 1 | 1 | 0.5 | 1 | 1 | 1 | 0.5 | 7.2 | 7.2 |
| Hand-in dates for the other disciplines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Kelley | Beacon March 11. Glow March 13. Rain March 17. T8 water March 19. Rain and water start on the Steering Group’s decision. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P. Nunez | L2-G04 March 11. Lantern answer March 13. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O. Schultz | Button layout to engineering March 12. Wheel interface March 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead Game Designer | Change requests raised March 11. Decision on the reserve March 13, from the DR-188 profile. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Design changes**

| Changes recommended to the approved design (GDD 3.2) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For K. Bailey to take to the Steering Group. Change request numbers are the next free in the log. |   |   |   |   |   |   |   |
| Proposed no. | GDD | Now reads | Should read | Reason | If it is refused | Decision by | Finding |
| CR-022 | 10 | Open water carries real-time reflections of Paz, the banks and the sky on both tablets. | Real-time reflections on the T11. On the T8, painted water showing the banks and the sky. | The T8 cannot hold 30 fps with the fixed step (Pillar 4), the crab glow (Pillar 3) and live reflections. Pillars stand over features. Seven children, two of them on the T8, stopped to look at the reflection, so this is a real loss. | The fixed step and glow still go in. Play is fair, but the T8 drops to about 20 fps with a crab or the storm on screen and misses its target in L3 and L4. | March 13, 2026 | F04 |
| CR-023 | 10 | The Level 4 storm has four layers of rain. | The Level 4 storm has two layers of rain. | The T11 storm runs near 30 fps against a target of 60. Two layers save 2.6 ms; about 1 ms is needed. | Jumps are still correct with the fixed step. The T11 storm stays near 30 fps and misses its target. | March 13, 2026 | F03 |
| CR-024 | 8 | Camera look-ahead 2.0 m | Camera look-ahead 3.0 m | Out-of-sight falls dropped from 1.9 to 0.4 a session with 3.0 m in the build (Pillar 5). | The build would go back to 2.0 m: one data value, 0.1 engineering and 0.1 QA days. | March 25, 2026 | F11 |
| CR-025 | 10 | Shadows are full resolution. | Shadows are full resolution; on the T8, half resolution if needed to hold 30 fps. | Conditional. The fixed step’s interpolation has not been profiled. This is the only reserve left that fits the days. | No reserve. If the profile is high, the T8 misses its target in places. | March 13, 2026 | F19 |
| Handled without the Steering Group |   |   |   |   |   |   |   |
| CR-026 | 7 | Log entry: CR-017 approved, two-finger twist | CR-017 reversed. GDD 7 stands as written: one thumb, 270 degrees. | Restores the approved design and Pillar 1. Only a decision to keep two fingers would need the Steering Group. |   |   | F06 |

**Sheet: Values checked**

| Build values checked against the design |   |   |   |   |
|---|---|---|---|---|
| Every design value in the tuning export, and the level classes in the level export. “Agrees at 60 steps only” means the value is right but the T8, and the T11 in the storm, do not deliver it until F02 is done. |   |   |   |   |
| Value | Build 0.9.4 | Approved design | Result | Finding |
| Run speed | 6.0 m/s | 6.0 m/s | Agrees |   |
| Acceleration | 0.4 per tick | 0.25 s to run speed | Agrees at 60 steps only | F02 |
| Braking | 0.6 per tick | 0.17 s to rest | Agrees at 60 steps only | F02 |
| Jump launch | 9.0 m/s | 9.0 m/s | Agrees | F13 |
| Gravity | 22.5 m/s² | 22.5 m/s² | Agrees |   |
| Jump apex (telemetry) | T11 1.72 m; T8 and T11 storm 1.65 m | 1.65 to 1.85 m | Agrees at 60 steps only (lower limit at 30) | F02 |
| Air control | 0 | None gained | Agrees |   |
| Coyote time | 0.10 s | 0.10 s | Agrees |   |
| Jump buffer | 8 ticks | 0.13 s | Agrees at 60 steps only | F02 |
| Mantle | feet\_reach\_ledge | Any ledge her feet reach | Agrees |   |
| Cape fall | 2.4 m/s | 2.4 m/s | Agrees |   |
| Dash distance and duration | 3.0 m, 0.20 s | 3.0 m, 0.20 s | Agrees |   |
| Dash protection | 12 ticks | 0.20 s | Agrees at 60 steps only | F02 |
| Dash cooldown | 0.8 s | 0.8 s (CR-009) | Agrees with CR-009 | F21 |
| Hearts | 5 | 5 (CR-012) | Agrees with CR-012 | F21 |
| Costs: fall, crab, tumbleweed | 1, 1, 1 | 1 each | Agrees |   |
| Safe time after a hit | 1.5 s | 1.5 s | Agrees |   |
| Refill at checkpoint | true | Yes | Agrees |   |
| Crab wind-up, lunge, speed | 0.6 s, 2.5 m, 9.0 m/s | 0.60 s, 2.5 m, 9.0 m/s | Agrees |   |
| Crab rest | 1.4 s | 1.4 s (CR-010) | Agrees with CR-010 | F21 |
| Crab patrol and wake | 1.1 m/s, 5.0 m | 1.1 m/s, 5.0 m | Agrees |   |
| Crab wind-up glow | false | Amber glow in the wind-up | Departs: build changes | F05 |
| Tumbleweed speed, bounce, interval | 3.2 m/s, 0.9 m, 6.0 s | 3.2 m/s, 0.9 m, 6.0 s | Agrees |   |
| Tumbleweed dust warning | 0.8 s | 0.8 s (CR-013) | Agrees with CR-013 | F21 |
| Lantern bird | 3 falls, 4.5 m/s | 3 falls, 4.5 m/s | Agrees |   |
| Sluice gesture | two\_finger\_twist | One-thumb circle | Departs: build changes | F06 |
| Sluice turn and slip-back | 270 degrees, none | 270 degrees, none | Agrees |   |
| Camera look-ahead | 3.0 m | 2.0 m | Departs: GDD changes | F11 |
| Camera follow | 0.12 per tick | Settles in 0.4 s | Agrees at 60 steps only | F02 |
| Vertical dead zone | 0.8 m | 0.8 m | Agrees |   |
| Checkpoint saves | On touch and on suspend | Same | Agrees |   |
| Return to play | 6.0 s | 10 s or less | Agrees |   |
| Dialogue advance | auto, 3.0 s | Waits for a tap | Departs: build changes | F09 |
| Text speed | 28 characters/s | 28 characters/s | Agrees |   |
| Subtitles by default | false | On (CR-011) | Departs: build changes | F10 |
| Languages | en-US, es-US | English and Spanish | Agrees |   |
| Mix, ward mute, music duck | -18 LUFS, true, -6 dB | Same | Agrees |   |
| Lantern glow, lightning, beacon | true, true, true | Present | Agrees (overlap fails) | F01 |
| Rain layers | 4 | 4 | Agrees; GDD to change | F03 |
| Water reflections | realtime on both | Real-time on both | Agrees; GDD to change (T8) | F04 |
| Shadows | full on both | Full | Agrees | F19 |
| Left-hand mode | true | Every control mirrored | Departs: gate button not mirrored | F07 |
| Button sizes (captures) | Dash and gate 10.8 mm on T8 | 12 mm or more | Departs: build changes | F08 |
| Target frame rates | 60 and 30 | 60 and 30 held throughout | T11 storm misses | F03 |
| Rest prompt | 20 min, skippable | 20 min (CR-015) | Agrees with CR-015 | F21 |
| Intro gaps (3) | 3.0, 3.2, 3.4 m | 3.0 to 3.4 m, L1 | Agrees |   |
| Running gaps (5) | All 4.15 m | 4.15 m, L2 to L4 | Agrees |   |
| Stretch gaps (2) | Both 4.25 m | 4.25 m, L3 and L4 | Agrees |   |
| Planted hops (7) | Six at 4.2 m; L2-G04 at 3.2 m | 4.2 m, run-up 1.35 m | Departs: L2-G04 changes | F12 |
| Ordinary ledges | 1.2 to 1.6 m | 1.6 m or lower | Agrees |   |
| Cape ledges | 1.90 to 2.30 m | 1.9 m or higher | Agrees | F13 |
| Sluice gates by level | 0, 1, 2, 1 | 0, 1, 2, 1 | Agrees |   |
| Lanterns | 10 placed; screen shows 12 | No total given | Conflict inside the build | F17 |

**Sheet: Evidence**

| Working behind the findings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Telemetry: first attempts by patients, from playtest\_telemetry\_0.9.4.csv. Frame figures leave out the checkpoint-save frames. |   |   |   |   |   |   |   |   |   |   |
| A. Play targets split by tablet (shaded: misses the target) |   |   |   |   |   |   |   |   |   |   |
| Measure | Target | All: passed | All: tries | All | T11: passed | T11: tries | T11 | T8: passed | T8: tries | T8 |
| Intro gaps | 95% or more | 178 | 180 | 0.9889 | 101 | 102 | 0.9902 | 77 | 78 | 0.9872 |
| Running gaps, dry | 80 to 90% | 196 | 229 | 0.8559 | 114 | 128 | 0.8906 | 82 | 101 | 0.8119 |
| Running gap, storm (L4-G17) | 80 to 90% | 41 | 48 | 0.8542 | 21 | 28 | 0.75 | 20 | 20 | 1 |
| Stretch gaps | 70 to 85% | 85 | 109 | 0.7798 | 49 | 61 | 0.8033 | 36 | 48 | 0.75 |
| Planted hops, all seven | 80 to 90% | 230 | 379 | 0.6069 | 162 | 215 | 0.7535 | 68 | 164 | 0.4146 |
| Planted hops at 4.2 m, dry | 80 to 90% | 142 | 222 | 0.6396 | 106 | 125 | 0.848 | 36 | 97 | 0.3711 |
| Planted hops at 4.2 m, storm | 80 to 90% | 36 | 97 | 0.3711 | 22 | 56 | 0.3929 | 14 | 41 | 0.3415 |
| Planted hop L2-G04 at 3.2 m | 80 to 90% | 52 | 60 | 0.8667 | 34 | 34 | 1 | 18 | 26 | 0.6923 |
| 4.2 m dry, one hand free | 80 to 90% | 53 | 94 | 0.5638 | 41 | 54 | 0.7593 | 12 | 40 | 0.3 |
| 4.2 m dry, two hands free | 80 to 90% | 89 | 128 | 0.6953 | 65 | 71 | 0.9155 | 24 | 57 | 0.4211 |
| Silt crab, all | 60 to 70% | 355 | 564 | 0.6294 | 154 | 316 | 0.4873 | 201 | 248 | 0.8105 |
| Silt crab, sound muted | 60 to 70% | 216 | 385 | 0.561 | 87 | 217 | 0.4009 | 129 | 168 | 0.7679 |
| Silt crab, sound on | 60 to 70% | 139 | 179 | 0.7765 | 67 | 99 | 0.6768 | 72 | 80 | 0.9 |
| Gate without help, all | 75% or more | 146 | 217 | 0.6728 | 82 | 122 | 0.6721 | 64 | 95 | 0.6737 |
| Gate without help, two hands free | 75% or more | 120 | 126 | 0.9524 | 65 | 69 | 0.942 | 55 | 57 | 0.9649 |
| Gate without help, one hand free | 75% or more | 26 | 91 | 0.2857 | 17 | 53 | 0.3208 | 9 | 38 | 0.2368 |
| Results above a range’s upper end are shaded for crabs only. Other gap results above target are not a fault to fix in 0.9.5. |   |   |   |   |   |   |   |   |   |   |
| B. Frame cost now and projected, 95th percentile, ms (T11 limit 16.7, T8 limit 33.3) |   |   |   |   |   |   |   |   |   |   |
| Tablet and segment | Frame rate now, fps | Late now | Now | Fixed step | + crab glow | + T8 painted water | + two rain layers (plan) | Late, step and glow only | Late, DR-205 instead | Late, plan |
| T11 L1 | 59.4 | 0 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 0 | 0 | 0 |
| T11 L2 | 59.4 | 0 | 13.4 | 13.4 | 13.8 | 13.8 | 13.8 | 0 | 0 | 0 |
| T11 L3 | 59.4 | 0 | 14.1 | 14.1 | 14.5 | 14.5 | 14.5 | 0 | 0 | 0 |
| T11 L4 | 59.5 | 0 | 14.5 | 14.5 | 14.9 | 14.9 | 14.9 | 0 | 0 | 0 |
| T11 L4 storm | 30.6 | 0.931 | 18.2 | 18.2 | 18.2 | 18.2 | 15.6 | 0.931 | 0.931 | 0 |
| T8 L1 | 29.8 | 0 | 24.7 | 29.2 | 29.2 | 23.7 | 23.7 | 0 | 0 | 0 |
| T8 L2 | 29.8 | 0 | 26.7 | 31.2 | 32.7 | 27.2 | 27.2 | 0.009 | 0.004 | 0 |
| T8 L3 | 29.8 | 0 | 28.8 | 33.3 | 34.8 | 29.3 | 29.3 | 0.742 | 0.37 | 0 |
| T8 L4 | 29.9 | 0 | 29.1 | 33.6 | 35.1 | 29.5 | 29.5 | 0.868 | 0.431 | 0 |
| T8 L4 storm | 29.8 | 0 | 30.8 | 35.2 | 35.2 | 29.7 | 27.7 | 0.947 | 0.474 | 0 |
| Projection: the T8 takes two steps per drawn frame, so one more sim\_ms is added. Glow is added to every frame in L2 to L4 outside the storm, which is the case with a crab on screen; there are no crabs in the storm. Interpolation cost is not known and is not included: that is what the March 13 … |   |   |   |   |   |   |   |   |   |   |
| C. Jump arithmetic, from the tuning export |   |   |   |   |   |   |   |   |   |   |
| Case | Steps a second | Launch, m/s | Apex, m | Take-off after 1.35 m, m/s | Reach, m | Spare on 4.2 m | Spare on 3.6 m |   |   |   |
| T11 dry, as built; both tablets after F02 | 60 | 9 | 1.725 | 6 | 4.7 | 0.5 | 1.1 |   |   |   |
| T8 and T11 storm, as built | 30 | 9 | 1.65 | 5.2 | 3.9867 | -0.2133 | 0.3867 |   |   |   |
| T8 as built, take-off at the very lip | 30 | 9 | 1.65 | 5.6 | 4.2933 | 0.0933 | 0.6933 |   |   |   |
| After F02 with CR-019 | 60 | 9.6 | 1.968 | 6 | 5.02 | 0.82 | 1.42 |   |   |   |
| T8 as built with CR-019 | 30 | 9.6 | 1.888 | 5.2 | 4.264 | 0.064 | 0.664 |   |   |   |
| Apex matches the telemetry (1.725 m and 1.650 m). Reach is level-to-level, measured at the feet from the point of take-off. |   |   |   |   |   |   |   |   |   |   |
| D. Headgate scene: flashes in the worst one-second window around each strike |   |   |   |   |   |   |   |   |   |   |
| Strike at, s | Beacon on | Flashes in one second | Window starts, s |   |   |   |   |   |   |   |
| 4.3 | No | 2 | 4.3 |   |   |   |   |   |   |   |
| 11.8 | No | 2 | 11.8 |   |   |   |   |   |   |   |
| 19.6 | No | 2 | 19.6 |   |   |   |   |   |   |   |
| 27.1 | No | 2 | 27.1 |   |   |   |   |   |   |   |
| 34.4 | No | 2 | 34.4 |   |   |   |   |   |   |   |
| 41.2 | Yes | 4 | 40.5 |   |   |   |   |   |   |   |
| 45.7 | Yes | 4 | 45 |   |   |   |   |   |   |   |
| 49.2 | Yes | 4 | 48.5 |   |   |   |   |   |   |   |
| 52.7 | Yes | 4 | 52 |   |   |   |   |   |   |   |
| 56.2 | Yes | 4 | 55.5 |   |   |   |   |   |   |   |
| 59.7 | Yes | 4 | 59 |   |   |   |   |   |   |   |
| E. Buttons, measured on the captures to the outside of the white ring |   |   |   |   |   |   |   |   |   |   |
| Button | Tablet | Width, px | Pixels per inch | Width, mm | Minimum, mm | Centre to playing corner, mm | Limit, mm |   |   |   |
| Jump | T11 | 150 | 224 | 17.0089 | 12 | 29.7 | 70 |   |   |   |
| Dash | T11 | 120 | 224 | 13.6071 | 12 | 48.4 | 70 |   |   |   |
| Gate | T11 | 120 | 224 | 13.6071 | 12 | 51.2 | 70 |   |   |   |

… (5 more rows in the original file)
