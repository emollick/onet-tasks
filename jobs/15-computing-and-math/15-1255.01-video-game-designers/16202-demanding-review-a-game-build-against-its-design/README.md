# Review a game build against its design

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › demanding assignment for O\*NET task 16202

> **O\*NET task:** Provide feedback to production staff regarding technical game qualities or adherence to original design.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a hospital game's test build against its approved design, rule on proposed changes, and direct each production lead on what to fix before the next build. |
|:---|:---|
| Employer (invented) | Llano Alto Healthcare, Digital Play Studio, Albuquerque, NM |
| To hand over | Word design review memo (five pages at most) and Excel feedback register with work plan |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **30 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **TO:** Lead Game Designer  
> **FROM:** Kathleen Bailey, Director, Digital Play Studio, Llano Alto Healthcare  
> **CC:** Terrence Burke, Chair, Digital Play Steering Group  
> **DATE:** March 10, 2026  
> **SUBJECT:** Design review of *Ditch Rider*, build 0.9.4
>
> Build 0.9.4 has completed Playtest Round 5. Before production begins work on the 0.9.5 candidate, I require your formal design review of the build against the approved Game Design Document, version 3.2. The candidate is cut at the close of business on March 25, and the pilot opens on April 20 at the main campus and five satellite clinics.
>
> Please provide two documents.
>
> 1. **A design review memorandum (Word, .docx, no more than five pages)**, addressed to the production leads: Jesse Yoshida (engineering), Agnieszka Kelley (art and VFX), Peter Nunez (level design), Oscar Schultz (interface and audio) and Emeka Abebe (QA). It should state whether the build is fit to go forward, what each lead is to change, what is to be left alone, and why. The leads will work directly from it.
>
> 2. **A feedback register (Excel, .xlsx)**, with one row for each finding. Each row should give the evidence in the build, the design reference, your ruling, the action and its owner, the priority, and the test by which QA will close it. Include a sheet showing the work you are directing into 0.9.5, set against the days each discipline has available.
>
> Mr. Cox's report of March 9 sets out the producer's reading of the build and his recommended actions. Please give a ruling on each recommendation, and on change requests CR-019, CR-020 and CR-021, which await a decision from design. Where the build departs from the approved design, state which of the two should change.
>
> The available days and the cut date are fixed. No additional staff can be assigned. If something in the approved design must give way, name it and state the reason. I will take any such matter to the Steering Group on your recommendation.
>
> The following are enclosed: the Game Design Document, the change request log, the tuning and level exports, the cue sheet, two screen captures, the frame capture, the Round 5 report and its telemetry, the work items with capacity, and Mr. Cox's report.
>
> I intend to issue your memorandum to the leads without alteration. Please prepare it accordingly.
>
> Kathleen Bailey  
> Director, Digital Play Studio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [0.9.4\_status\_and\_recommendations.eml](inputs/0.9.4_status_and_recommendations.eml) · email, 2 KB
- [DR-GDD\_v3.2.docx](inputs/DR-GDD_v3.2.docx) · Word document, 57 KB
- [capture\_T11\_righthand\_0.9.4.png](inputs/capture_T11_righthand_0.9.4.png) · picture, 282 KB
- [capture\_T8\_lefthand\_0.9.4.png](inputs/capture_T8_lefthand_0.9.4.png) · picture, 167 KB
- [change\_request\_log.xlsx](inputs/change_request_log.xlsx) · Excel workbook, 7 KB
- [cue\_sheet\_0.9.4.xlsx](inputs/cue_sheet_0.9.4.xlsx) · Excel workbook, 9 KB
- [frame\_capture\_0.9.4.csv](inputs/frame_capture_0.9.4.csv) · CSV table, 1.5 MB
- [level\_export\_0.9.4.csv](inputs/level_export_0.9.4.csv) · CSV table, 5 KB
- [playtest\_round5\_report.pdf](inputs/playtest_round5_report.pdf) · PDF, 39 KB
- [playtest\_telemetry\_0.9.4.csv](inputs/playtest_telemetry_0.9.4.csv) · CSV table, 306 KB
- [tuning\_export\_0.9.4.json](inputs/tuning_export_0.9.4.json) · JSON data, 2 KB
- [work\_items\_and\_capacity.xlsx](inputs/work_items_and_capacity.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ditch\_Rider\_0.9.4\_design\_review\_memo.docx](output/Ditch_Rider_0.9.4_design_review_memo.docx) · Word document, 43 KB
- [Ditch\_Rider\_0.9.4\_feedback\_register.xlsx](output/Ditch_Rider_0.9.4_feedback_register.xlsx) · Excel workbook, 36 KB

Ditch\_Rider\_0.9.4\_design\_review\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Ditch_Rider_0.9.4_design_review_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Ditch_Rider_0.9.4_design_review_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Bailey,
>
> The design review memorandum (four pages, ready to issue) and the feedback register (22 findings) are finished. **Build 0.9.4 is not fit for the pilot.** It is a sound base for 0.9.5, and everything that must change fits the available days.
>
> **Two matters need you this week**
>
> 1. **Photosensitivity.** In the headgate scene, the red beacon and the lightning together produce four flashes in one second. The accepted limit is three. Each effect had been checked only on its own. The memorandum withdraws 0.9.4 from patients and demonstrations until this is fixed. In Round 5, 48 patients played to the end and will have seen this scene. The report mentions no ill effect, but whether anyone in clinical safety should be told is your decision.
>
> 2. **Steering Group decision by Friday, March 13.** The "Design changes" sheet gives the wording, the reasons and the effect of a refusal.
>    - **Painted water on the T8**, in place of live reflections.
>    - **Two layers of rain** in the storm, in place of four.
>    - **Camera look-ahead of 3.0 m** in the design document, to match the build. This one can wait until March 25.
>    - **Half-resolution shadows on the T8**, as a conditional reserve.
>
> **Where I differ from Mr. Cox**
>
> - **The averages hide the faults.** Movement is tied to frame rate, so the two tablets play differently. Planted hops outside the storm succeed 85% of the time on the main campus tablet and 37% on the clinic tablet. Silt crabs average 63%, but that is 49% and 81%.
> - **The change requests.** CR-019, CR-020 and CR-021 are declined.
> - **His other recommendations.** Background checkpoint saving is deferred, and the separate T8 tuning table is declined.
> - **The sluice wheel.** I have reversed CR-017, the two-finger wheel Mr. Cox approved on your behalf. Only 29% of gates were opened without help by children with one hand free.
>
> **Days directed into 0.9.5**
>
> | | Engineering | Art | Level | Interface and audio | QA |
> |---|---|---|---|---|---|
> | Directed | 9.2 | 4.5 | 0.25 | 1.5 | 7.2 |
> | Available | 10.5 | 5 | 3 | 3 | 7.5 |
>
> **Risks and assumptions**
>
> - **QA has only 0.3 days spare.** The wheel test finishes on the day of the cut.
> - **The main repair has not been profiled.** My frame-time figures for the fixed simulation step are projections. Mr. Yoshida is to report measured costs by March 13.
> - **Round 6 falls after the cut.** The play targets can only be confirmed on March 26 and 27.
> - **Gate button estimate.** I counted moving and enlarging it as one job. If it is two, QA has 0.05 days left and the shadow reserve no longer fits.
> - **Lantern count.** The screen shows 12 lanterns and the levels contain 10. Mr. Nunez is asked which is right.
>
> Files are in output/:
> - Ditch_Rider_0.9.4_design_review_memo.docx
> - Ditch_Rider_0.9.4_feedback_register.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The memo finds the real faults, rules on every request, and gives each lead clear work that fits the days. The remaining slips are small or matter only if a decision goes the other way; nobody would act wrongly.
- **Nothing** (the middle answer). The memo finds the real causes, rules on every proposal, and gives each lead clear work that fits the days available. The remaining slips are small or matter only if a decision goes the other way.
- **Nothing**. The memo finds the real causes, rules on every request, fits the available days and tells each lead what to do. The remaining slips are small, or matter only if a decision goes the other way.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. State whether patients may play if painted water is refused, with a matching speed test, and move patient-round results out of three closing tests into later checks, in both documents.
- **30 minutes** (counts). Decide and state whether patients may play if painted water is refused, then move the patient-round results out of three items' closing tests into a later check, in both documents.
- **35 minutes**. State whether patients may play if painted water is refused, align the tablet-speed item's closing test, and make the patient-round results follow-up checks, in both memo and register.

### Confirmed mistakes

Mistakes that matter:

1. All top-priority items must close before any patient plays the new build. Yet if painted water is refused, the clinic-tablet speed item cannot pass, and the memo carries on without saying whether play is blocked. Three other items' closing tests include results from that patient round. *(reasoning or advice)*

Slips that would do no harm:

1. The day-by-day plan books the only check of the restored 4.2 m gap (L2-G04) on March 12. Its closing test needs the movement repair, which reaches testers on March 17, so a second check is needed. *(reasoning or advice)*
2. The covering message says planted hops outside the storm succeed 85% and 37% of the time. Those figures cover only the 4.2 m hops; including the narrowed one gives 88% and 44%. The memo labels them correctly. *(fact or figure)*
3. The engineer is told to raise an alarm only if frame smoothing adds more than 1 ms on the main campus tablet. At exactly 1 ms about 2.3% of storm frames already run late, failing the 99% test. The limit should be about 0.9 ms. *(fact or figure)*
4. The Evidence sheet says its frame figures leave out the pauses when the game saves, but the frames-per-second column includes them (59.4 rather than 59.9 on the main campus tablet). No conclusion changes. *(fact or figure)*

The verdict: A strong, well-evidenced review that finds the real causes, rules on every proposal and fits the fixed days. Its main flaw is a release rule that contradicts its own fallback if painted water is refused; the other errors are small.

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
| What it does best | It splits the pooled results by tablet, finds the frame-rate fault behind the failed jumps, and catches the four-flash safety breach everyone else passed. | It splits pooled results by tablet, finds movement tied to frame rate and the overlapping flash hazard, and directs fixes that fit the available days. | It traces the bad jumps and easy crabs to movement tied to frame rate, then turns that into costed instructions for each lead. |
| What holds it back | It never says whether patient play is blocked if painted water is refused, and some top-priority closing tests rely on patient play itself. | The rule that priority 1 items close before patients play conflicts with tests needing patient results, and with what happens if painted water is refused. | It never says whether patients may play if painted water is refused, and some must-close-first tests depend on that same patient round. |
| Why this grade | It finds the real causes the producer missed, rules on every request, and fits the fixes into the fixed days. The muddled release rule needs a short clarification, but the leads could start work from it tomorrow. | It finds the real causes behind misleading averages, catches a safety hazard, rules on every request and fits the fixed days. The release-gate contradiction needs a sentence or two of correction, but the leads could start work from it. | It finds the combined flashing hazard and the real cause behind misleading averages, rules on every request and fits the fixed days. The unclear rule on when patients may play needs one added sentence, not a rewrite. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every split of the Round 5 telemetry (hops, gaps, crabs, gates, by tablet, sound and free hands), leaving out S08 and S32: all figures in the memo and Evidence sheet match. The message describes one of them wrongly.
- Recomputed frame cost and late frames for each tablet, level and the storm, now and projected (fixed step, glow, painted water, rain, DR-205, shadows plus rain): the projections match to within about 1 to 2 points.
- Rebuilt the jump arithmetic at 60 and 30 steps (apex, run-up, take-off speed, reach, effect of CR-019): correct. Four of the six cape ledges in L1 to L3 would open, as stated.
- Counted flashes in the headgate scene from the cue sheet: six strikes fall while the beacon is on, each giving four flashes in a second, as stated.
- Measured the buttons on the T8 capture and checked the T11 sizes and all reach distances from its image: 10.8 mm dash and gate on the T8, gate 157 mm from the playing corner, and the proposed 7.5% size are all correct.
- Compared the tuning export, level export and change log with the GDD: every departure is caught, including L2-G04, subtitles, dialogue, glow, look-ahead and the CR-017 conflict with Pillar 1.
- Re-added directed days against capacity: 9.2, 4.5, 0.25, 1.5 and 7.2 are right and within the days available.
- Checked the day-by-day sequence against the closing tests: one QA check is booked before its test can be passed.
- Checked coverage of the brief: memo is four pages, addressed to the five leads; all five Cox recommendations and CR-019 to CR-021 are ruled on; register columns and work-against-capacity sheet are present.
- Viewed page images of the memo (pages 1 and 4) and the register (pages 1 and 4): readable, with nothing overlapping.

Inspector 2:

- Recomputed every play-target split in the memo table and Evidence A (gaps, hops, crabs, gates by tablet, sound and free hands) from the telemetry, staff sessions excluded: all match.
- Recomputed frame costs and projections (second sim step, glow, painted water, two rain layers, DR-205, shadows plus rain): 95th percentiles and late shares match. The fps column does not match its own note.
- Rebuilt the headgate flash timeline in code: 4 flashes in one second at each of the six strikes after 38 s, and 2 at a strike before the beacon. Matches.
- Checked the jump arithmetic (apex 1.725, 1.65 and 1.968 m; reach 4.7 and about 4.0 m; camera settle; dash protection) and the four cape ledges opened by CR-019: correct.
- Checked button sizes and reach against both captures and GDD Figure 1 (10.8 mm, 157 mm, 12.9 and 16.3 mm at 7.5%): correct, and the enlarged buttons do not touch.
- Checked the tuning and level exports against GDD 3.2 and the change log: all departures are found (glow, gesture, dialogue, subtitles, look-ahead, L2-G04, lantern count).
- Re-added the work sheet and checked it against the work items, standard estimates and capacity: 9.2, 4.5, 0.25, 1.5 and 7.2 days are right.
- Compared the day-by-day Sequence with the closing tests in the register: one test is scheduled before the build it needs exists.
- Checked coverage: CR-019, CR-020, CR-021 and all of Mr. Cox's recommendations are ruled on. The memo is 4 pages, all five leads are addressed, and the register has every column asked for.
- Looked at all four memo pages and three of the seven register pages (both Register sheet pages and Values checked): nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICT. Build 0.9.4 is not fit to go forward as it stands. It can be made fit for the 25 March candidate within the days available.
   - The work **agrees**
2. DATA NOTE. Use patient sessions only (60; S08 and S32 are staff) and attempt = 1. Including the staff sessions moves figures by about a point.
   - The work **agrees**
3. PLANTED HOPS. Dry 4.2 m hops (L3-G07, G08, G11, L4-G14): T11 106 of 125 = 84.8%; T8 36 of 97 = 37.1%. Storm hops (L4-G15, G16): T11 39.3%, T8 34.1%. L2-G04 at 3.2 m: T11 100%, T8 69.2%. All planted hops together 60.7%, the producer's 61%. Running and stretch gaps, with 3 m or more of run-up, are in target on both tablets (running about 89% and 81%, stretch about 80% and 75%). That contrast points to run-up, not jump power.<br>Reason: 0.4 m/s per tick is 24 m/s2 at 60 fps and 12 at 30. Full speed needs 0.75 m of ground at 60 fps and 1.5 m at 30, but a stone gives 1.35 m. Best take-off speed at 30 fps is about 5.6 m/s; the measured mean is 5.1. Air time is about 0.77 to 0.8 s. Jump from the lip carries about 4.7 m at 60 fps and 4.3 m at 30, and less if the player jumps early. Predicted after DR-188: about 85% on both tablets.
   - The work **agrees**
4. CR-019 decline. CR-020 decline. CR-021 decline, and raise a change request making 3.0 m the design value. With CR-019, modelled T8 clears rise only to about 47% and with CR-020 to about 68%, so neither reaches 80% on T8, while T11 goes above 90%. A worker need not give these modelled figures. Mr. Cox's other recommendations: DR-193 defer; DR-203 decline; keeping the water the same on both tablets decline for T8 only; crabs 'no action' overturned; performance pass overturned; gate success overturned; flash pass overturned. His finding that movement and dash values match the design is true only at 60 fps.
   - The work **agrees**
5. CRABS, first attempts. T11 154 of 316 = 48.7% (muted 40.1%, sound on 67.7%). T8 201 of 248 = 81.0% (muted 76.8%, sound on 90.0%). Combined 62.9%. Telemetry records dash protection of 200 ms on T11 and 400 ms on T8. Glow is off in the tuning export (crab\_windup\_glow false) and the cue sheet; CR-016, which asked for this on T8 only, was withdrawn, so it was never approved. The files do not say exactly when the glow went off, and Round 4 figures were not kept by tablet, so Round 4's 76% proves nothing either way. A worker who says so is right.
   - The work **agrees**
6. T8 FRAME COST, 95th percentile, checkpoint-save frames left out, in ms.<br>Now: L1 24.7, L2 26.7, L3 28.8, L4 29.1, storm 30.8.<br>With second step: 29.2, 31.2, 33.3, 33.6, 35.2.<br>Plus glow (L2 to L4): L2 32.7, L3 34.8, L4 35.1, storm 36.7. Limit 33.3.<br>With shadows halved (-1.1): L3 33.7, L4 34.0, storm 35.6. With shadows and rain: storm 33.6. Still over.<br>With DR-204: L2 27.2, L3 29.3, L4 29.5, storm 31.2; with rain halved too, storm 29.2.<br>DR-205: the unreflected frames fit but the others still cost 34.8 to 36.7, so 36 to 50% of all frames in L3 and L4 run late and stutter.<br>Adding percentiles gives nearly the same numbers as adding frame by frame; accept within 0.7 ms. There are no crabs in the storm stretch, so leaving the glow out there (35.2 ms) is also right. Using DR-204 in Levels 3 and 4 only is acceptable.
   - The work **agrees**
7. T11 STORM. Mean cost 17.4 ms, 95th percentile 18.2. 94% of frames late, 30.9 fps. Halving rain takes off 2.6 ms: 95th percentile about 15.6 ms (16.0 if the glow is counted). The other T11 levels hold 60.
   - The work **agrees**
8. FLASHING. Example window 41.0 to 42.0 s: beacon at 41.00 and 41.50, lightning at 41.20 and 41.36. Four separate flashes. Brightness changes are 0.79 and 0.16 of full scale, above the 0.10 that counts, and the effects cover 100% and 45% of the screen. Good remedies: hold the beacon steady through strikes, or slow it to one pulse a second or less and make each strike a single flash. Merely shortening pulses or dimming slightly is not a fix. No other scene exceeds the limit.
   - The work **agrees**
9. GATES. One-handed 26 of 91 unaided = 28.6%; two-handed 120 of 126 = 95.2%; all 146 of 217 = 67.3%. Opened with or without help: 93.1%. Round 4, with the one-thumb wheel, had 91% unaided.
   - The work **agrees**
10. CONTROLS. T8 is 189 ppi, or 7.44 px per mm. Jump 100 px = 13.4 mm, passes. Dash and gate 80 px = 10.8 mm, fail. Gate centre about 1,171 px = 157 mm from the lower left corner. T11 right-hand: all pass (dash and gate 13.6 mm, reach 48 and 51 mm). Pause passes on both.
   - The work **agrees**
11. CORRECT AS BUILT, no action: dash cooldown 0.8 s (CR-009), crab rest 1.4 s (CR-010), five hearts (CR-012), dust warning 0.8 s (CR-013), rest prompt at 20 minutes (CR-015). Checkpoint spacing is within two minutes (longest 91 s). Flagging any of these as a fault is an error.
   - The work **agrees**
12. REFERENCE PLAN. Engineering: DR-188 6.0, DR-190 0.5, DR-204 0.5, DR-195 1.5, controls 0.5 to 0.75, two data values 0.2 = 9.2 to 9.45 of 10.5. Art: DR-190 1.0, DR-204 2.0, DR-206 1.0, flash re-timing 0.5 = 4.5 of 5.0. Level: L2-G04 0.25 of 3.0. UI and audio: DR-195 0.5, controls 1.0 to 1.5 = 1.5 to 2.0 of 3.0. QA: 3.0 + 0.5 + 0.5 + 0.5 + 1.0 + controls 0.5 to 0.75 + data 0.2 + effect 0.25 + flash analysis 0.25 + gap 0.25 = 6.95 to 7.2 of 7.5. DR-193 would take engineering past 12 days.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. DR-189 (per-second values) is a sound technical cure and avoids the second step, but at 13 engineering days it does not fit; naming it as the later clean-up is fine. A worker who proposes converting only a few values must deal with the note that the scripts go in as one change. A cheaper crab signal that can be seen, in place of the glow, is acceptable if costed against the frame limit. Dropping the beacon altogether is acceptable if noted as a design change. Small spare capacity may be left or used on minor items that fit, provided nothing above is displaced.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One hidden cause, several symptoms. The tuning export shows per-tick values and a simulation that advances once per drawn frame. At 60 fps every value matches the design, so a value-by-value check passes. At 30 fps run acceleration halves (hops too long), dash protection doubles (crabs too easy), and camera settling and the jump buffer also double. It takes the export, design document, level export and telemetry together, plus knowledge of how frame-tied simulation behaves. A professional fixes the step and leaves the numbers alone.
- The fault is not confined to the T8. In the Level 4 storm the T11 misses vertical sync and runs at 30 fps, and its planted hops fail at the same rate. This rules out the cheap per-tablet table. It needs the frame capture joined to the telemetry and level export.
- A healthy average made of two failures. The 63% crab rate is 49% on one tablet and 81% on the other. Fixing the step removes the T8's accidental advantage, so the missing glow must return in the same build.
- The fixes do not fit the T8 frame. A fixed 60-a-second step needs two steps per 30 fps frame; with the glow this passes 33.3 ms in Levels 3 and 4. The work list says only 'Not profiled'. Reflecting every second frame looks attractive but leaves the heavy frames untouched. Real-time reflections on T8 give way, against the producer's stated wish.
- Two effects that each pass a flash check and fail together. The cue sheet lists each at two a second. Laid on the scene timeline they make four in one second. The three-a-second limit is professional knowledge and is not in the files.
- Compliance and correctness come apart. The two-finger wheel is approved but breaks a pillar. The 3.0 m camera is unapproved but better. Subtitles and dialogue contradict decided change requests. Hop L2-G04 was quietly shortened to offset the frame-rate fault and must be restored only once that is fixed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Traces the planted-hop failures to game speed being tied to frame rate, not to jump height or gap width. | States that the simulation advances once per drawn frame (tuning export: sim.advance = on\_render\_frame) and that run\_accel\_per\_tick 0.4 therefore gives the designed 0.25 s to full speed at 60 fps but 0.5 s at 30 fps. Paz leaves the short 1.35 m run-up too slowly. Evidence: take-off speed about 5.1 m/s on T8 against 6.0 on T11; first-attempt clears at the dry 4.2 m hops about 37% on T8 against about 85% on T11 (accept within 3 points). Directs the fixed simulation step, DR-188. |
| c2 | 7 | Rejects a separate T8 tuning table (DR-203) because the fault also appears on the T11 in the storm. | Declines DR-203 as fix and as fallback, citing that the T11 itself drops to about 30 fps in the Level 4 storm and that its storm planted hops (L4-G15, G16) clear only about 39%, against about 85% in the dry. A table chosen by tablet model cannot correct a fault that follows frame rate. |
| c3 | 8 | Declines CR-019 (faster jump) and CR-020 (shorter hops) and shows the harm each would do. | Declines both. CR-019: apex at 9.6 m/s is about 1.97 m at 60 fps (9.6 squared / 45 = 2.05 m before frame-step loss), so the 1.90 and 1.95 m cape ledges open before the cape is earned (L1-E02, L2-E06, L2-E08, L3-E10). Height was never the fault: measured apex is 1.65 to 1.73 m, inside 1.75 +/- 0.10. CR-020: 4.2 m already works at 60 fps (about 85%, in the 80 to 90% target); at 3.6 m those hops become too easy there, above target. |
| c4 | 8 | Shows the 63% crab figure hides two opposite failures and names both causes. | Splits first-attempt clears by tablet: about 49% on T11 (below the 60 to 70% target) and about 81% on T8 (above it). Causes: dash protection is 12 ticks, so 0.20 s on T11 but 0.40 s on T8; and the amber wind-up glow is switched off in the build, so muted players get no warning (T11 about 40% muted, 68% with sound on). Overturns the report's 'no action'. Accept within 3 points. |
| c5 | 9 | Ties the crab glow to the fixed step, because the step alone makes T8 crabs far harder. | States that DR-188 halves T8 dash protection from 0.40 to 0.20 s, so without the glow T8 crab clears would fall from about 81% towards the T11 level (about 49%, or about 40% muted) and the combined figure would drop out of target. Ties DR-190 to the same build, gives an expected result near 68% (the sound-on T11 rate) or 'in the 60 to 70% band', and asks for Round 6 to confirm it by tablet. |
| c6 | 10 | Works out that the fixes overrun the T8 frame and gives up real-time reflections on T8. | Recognises that 60 steps a second at 30 fps means two simulation steps a frame, adding about 4.4 ms, plus 1.5 ms for the glow. Near-worst (95th percentile) frames then reach about 34.8 ms in L3, 35.1 in L4 and 36.7 in the storm, over the 33.3 ms limit. Chooses DR-204 painted water (net saving about 5.5 ms, giving about 29 to 31 ms). Says why the rest fail: DR-205 saves 3.0 ms on average but every other frame still carries full cost; shadows and rain together are not enough. Names reflections on T8 as the design feature that gives way and sends it for approval. |
| c7 | 5 | Overturns the performance pass, showing the T11 falls to about 30 fps in the storm. | Reports that the 57 fps average hides the storm, where the T11 runs at about 30 fps in about 94% of frames. Frame cost there is about 17.4 ms, just over the 16.7 ms limit, and vertical sync pushes each late frame to 33.3 ms. Directs DR-206 (two rain layers), bringing near-worst cost to about 16 ms or less. |
| c8 | 9 | Finds lightning and beacon together exceed three flashes a second, and blocks release on it. | Combines the two effects on the scene timeline: while the beacon is on (38 to 62 s), each of the six strikes (41.2, 45.7, 49.2, 52.7, 56.2, 59.7 s) adds two flashes to the beacon's two, making four in one second. States the accepted limit of three flashes in any one second (WCAG 2.3.1, or the Harding/broadcast equivalent), over large areas, one of them saturated red. Makes it a release blocker, directs a specific re-timing (such as a steady beacon during strikes) and a flash analysis of the combined scene. |
| c9 | 6 | Overturns the approved two-finger gate wheel (CR-017) because it breaks the one-hand pillar. | Says the build matches approved CR-017 but the change conflicts with pillar 1, which outranks a change request. Evidence: one-handed patients opened about 29% of gates without help, against about 95% for two-handed; unaided overall about 67%, below the 75% target (the reported 93% counts helped gates). Directs return of the one-thumb wheel, DR-195, and declines the ask-for-help button if it is discussed. |
| c10 | 5 | Measures the captures and finds both control faults on the T8. | Both: (1) in left-hand mode the gate button was not mirrored and sits on the right, about 157 mm from the playing corner against a 70 mm limit; (2) dash and gate buttons are 80 px, about 10.8 mm on the T8, under the 12 mm minimum (they need about 90 px). Directs both to be fixed. |
| c11 | 5 | Sorts the remaining departures correctly: keep the 3.0 m camera, switch subtitles on, stop dialogue auto-advance. | All three: declines CR-021, keeps look-ahead at 3.0 m and amends the design document through a change request, because unseen-landing falls fell from 1.9 to 0.4 a session and it serves the fair-falls pillar; subtitles must be on by default (CR-011 approved, not built); dialogue must wait for a tap (CR-014 declined, yet built at 3.0 s). |
| c12 | 4 | Finds hop L2-G04 cut to 3.2 m without approval; restores it only with or after the fixed step. | Identifies L2-G04 at 3.2 m against the designed 4.2 m, edited in 0.9.3 with no change request. Notes it is now too easy on T11 (100%) yet still short of target on T8 (about 69%). Directs 4.2 m, timed with or after DR-188 because restoring it first would make T8 worse. |
| c13 | 5 | The work plan adds up, fits every discipline's days, and defers background checkpoint saving. | Totals are arithmetically right and within engineering 10.5, art 5.0, level 3.0, UI and audio 3.0, QA 7.5. Includes DR-188, 190, 195, 204, 206, the flash re-timing, control, data and gap fixes. DR-193 (3.0 engineering days) is deferred because it does not fit and no fall or hit followed a checkpoint pause. DR-188 goes first. A reference plan uses about 9.2 to 9.5 engineering, 4.5 art and 7.0 to 7.2 QA days. |
| c14 | 7 | Leads could act on it as issued: verdict first, specific directions, closable tests, fair tone. | Opens with the fitness verdict and the few things that decide it. Each lead can find their own instructions, with item numbers, values and reasons. Register tests are measurable and named by tablet (such as 'take-off speed 6.0 m/s at L3-G07 on both tablets'; '95% of T8 L4 storm frames at or under 33.3 ms'). Says what works and is to be left alone. Corrects the producer's report and unlogged changes without blame. Within five pages, with no tester's jargon left unexplained. |

Fatal mistakes:

- Adopts CR-019 or CR-020 as the remedy for the planted hops, sending production to change values that are already right.
- Clears the headgate scene as safe for photosensitive patients, or lets the build go to pilot without dealing with the flashing that the review itself found.
- Declares build 0.9.4 in line with the design and fit to go forward as it stands.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
