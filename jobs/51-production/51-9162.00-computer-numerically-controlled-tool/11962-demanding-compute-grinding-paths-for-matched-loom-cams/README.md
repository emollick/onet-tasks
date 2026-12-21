# Compute grinding paths for matched loom cams

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11962

> **O\*NET task:** Determine reference points, machine cutting paths, or hole locations, and compute angular and linear dimensions, radii, and curvatures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out grinding path coordinates, hole positions and critical radii for a pair of loom cams, and settle the conflicts that stop them being made as specified. |
|:---|:---|
| Employer (invented) | Moshassuck Loom Works, Inc., Providence, RI |
| To hand over | Excel workbook and one-page Word memo |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** CNC Programming  
> **From:** Lauren Burton, Manufacturing Engineering  
> **Date:** Tuesday, July 14, 2026  
> **Re:** Job 26-1187, Kessler-Dunn long-dwell sley cams, 2650-111-02 and 2650-112-02
>
> Between meetings, so this is quick. Folder is attached.
>
> Gregory has MC-07 open from Thursday morning for the new cam pairs, 14 looms plus 2 spare sets. He has no path data for them and can't start without it. Amber's spec is in there at rev B with the limits. She's on a plane until Friday and I'm in budget reviews, so don't wait for either of us. Where something needs deciding, decide it and tell me what you did.
>
> I need two things by end of day Wednesday.
>
> **1. One Excel workbook** with:
>
> - Grinding path for cam A and cam B, as C and X in the form the MC-07 data sheet asks for, so Gregory can load it. It has to carry him through all sixteen sets, not just the first one. Say which wheel it's for.
> - Hole positions for both cams, X and Y as each cam sits on the vertical mill.
> - The tight spots on each finished cam: smallest outside radius, smallest hollow radius, worst pressure angle, thinnest wall at a hole, each against its limit, and where on the cam it falls.
>
> Numbers only. The post makes the program.
>
> **2. One-page memo to me, in Word.** What you settled on and why, what Gregory has to do differently, and anything Amber or Josiah must act on before the kits ship. Josiah talks to the customer, so give me words I can forward.
>
> Jerry says there are rough-milled blanks for both cams on the rack from the last −01 run, enough for the whole job. I'd like to use them and save the milling time. Tell me yes or no for each cam.
>
> We have one shot at this before the August shutdown down there. Wrong cams mean a loom that won't run Monday morning.
>
> Thanks,  
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2650-110\_Lever\_Angle\_Check\_-01.xlsx](inputs/2650-110_Lever_Angle_Check_-01.xlsx) · Excel workbook, 7 KB
- [2650-110\_Sley\_Drive\_Arrangement\_RevD.pdf](inputs/2650-110_Sley_Drive_Arrangement_RevD.pdf) · PDF, 54 KB
- [2650-113\_Cam\_Hole\_Pattern\_RevB.pdf](inputs/2650-113_Cam_Hole_Pattern_RevB.pdf) · PDF, 44 KB
- [2650-116\_Roller\_Lever\_RevE.pdf](inputs/2650-116_Roller_Lever_RevE.pdf) · PDF, 35 KB
- [CM-26-0688\_2650-111\_blank\_SN0419.csv](inputs/CM-26-0688_2650-111_blank_SN0419.csv) · CSV table, 6 KB
- [CM-26-0689\_2650-112\_blank\_SN0407.csv](inputs/CM-26-0689_2650-112_blank_SN0407.csv) · CSV table, 6 KB
- [Crib\_Wheels\_and\_Rollers\_2026-07-10.xlsx](inputs/Crib_Wheels_and_Rollers_2026-07-10.xlsx) · Excel workbook, 7 KB
- [DS-MC07\_Cam\_Grinder\_Data\_Sheet.pdf](inputs/DS-MC07_Cam_Grinder_Data_Sheet.pdf) · PDF, 5 KB
- [KS-2650-02\_Kit\_Specification\_RevB.docx](inputs/KS-2650-02_Kit_Specification_RevB.docx) · Word document, 39 KB
- [RE\_2650\_kit\_reed\_dwell.eml](inputs/RE_2650_kit_reed_dwell.eml) · email, 2 KB
- [Stores\_OnHand\_2650\_2026-07-13.xlsx](inputs/Stores_OnHand_2650_2026-07-13.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-1187\_Memo\_to\_L\_Burton.docx](output/26-1187_Memo_to_L_Burton.docx) · Word document, 38 KB
- [26-1187\_Sley\_Cam\_Data.xlsx](output/26-1187_Sley_Cam_Data.xlsx) · Excel workbook, 484 KB

26-1187\_Memo\_to\_L\_Burton.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-1187_Memo_to_L_Burton.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The workbook and the one-page memo are done. The full 250° dwell can be made inside every limit in Amber's spec, but only with different rollers: KR62 on cam A and KR72 on cam B. The grinding path is for wheel W-127.
>
> **Two things need you before the first cam is ground:**
> 1. **Are any −02 blanks milled and hardened?** Nothing in the folder shows it. Gregory can't start Thursday until at least set 1, both cams, is ready.
> 2. **Can someone measure the flange on a stock hub (2650-109, location F-02-4)?** The KR72 runs 5 mm closer to the shaft than the old roller, and the folder has no hub drawing. If the flange radius is over 69 mm, hold both cams. The fallback is 245° with KR62 at both stations, and I would need to make new path data.
>
> **Rough-milled blanks**
> - **Cam A: yes.** Re-mill them to the new profile before hardening, because the flanks carry up to 11 mm extra. The bore and holes stay. Only one of the 18 blanks has been measured.
> - **Cam B: no.** They are up to 5.7 mm too small for the new profile. Use 16 of the 22 Ø265 discs in stores.
>
> **What changes for Gregory**
> - **New path for every cam:** the workbook has a separate path sheet for each of the 32 cams, plus four spares. Each one already allows for wheel dressing, so the X offset stays at zero unless the wheel gauges slightly off size. Keying the dressings into one file, as the data sheet describes, would leave the last cams about 0.13 mm oversize on the flanks.
> - **No backup wheel:** W-127 finishes the job just above the machine's minimum size, and its replacement isn't due until August 28.
>
> I read the path sheets back from the workbook and they hold the profile within 0.0004 mm, against the 0.003 allowed. I also ran the first and last sets through the lever geometry, and they give the reed motion in the spec. Nothing has been run on MC-07. The paths assume W-127 is still at Ø139.20, as gauged July 10. The run sheet says what to do if it isn't.
>
> I added one sheet you didn't ask for, with the rough-mill and finished profiles, because both cams need milling first.
>
> The memo has Amber's parts-list change and wording Josiah can forward. Please hold that wording until the hub is measured and Amber approves the roller change.
>
> Files are in output/:
> - 26-1187_Sley_Cam_Data.xlsx
> - 26-1187_Memo_to_L_Burton.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the cam shapes, hole positions, limits and a sample of grinding paths, and they match. Blank decisions are right. The hub measurement and hardened blanks are shop checks the memo rightly raises, not faults in the work.
- **Nothing** (counts). I recalculated the cam shapes, all 36 grinding paths, hole positions, tight spots and blank checks, and they agree. The memo answers every question, and plainly flags the hub measurement and roller approval that others must handle.
- **Nothing**. I recalculated both cam shapes and all 36 grinding paths from the drawings, and they match well inside the allowance. Holes, limits, wheel choice and blank decisions hold up. The memo is clear, fits one page, and can be forwarded.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The grinding paths, hole positions and tight-spot figures are correct for all sixteen sets. The memo makes sound calls on rollers, wheel and blanks, and rightly flags an unmeasured hub clearance before grinding. No real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Grinding paths are correct for every cam, with wheel wear already built in, at the full 250° dwell using the right roller on each cam. | It keeps the full 250° dwell by using a different roller on each cam, with a ready grinding path for every wheel size. | It finds the one roller pairing that keeps the full 250° dwell and gives each of the 32 cams its own wheel-corrected path. |
| What holds it back | It puts a hold on all grinding until a hub is measured, and the memo is dense for a busy reader. | The memo is dense, and the job is held on a hub measurement and hardened blanks that Lauren must chase. | The memo and run-order notes are dense, and a hold for an unmeasured hub flange leaves Lauren with work before Thursday. |
| Why this grade | I recalculated four of the paths independently and they matched almost exactly. It avoids the traps of mirrored holes, wheel wear, undersized blanks and mixed rollers, and gives clear instructions to everyone involved. Few professionals would catch all of that. | It avoids the traps most would hit: wheel wear across 32 cams, mirrored holes on cam B, undersized blanks and the wrong wheel. The numbers held up under testing, and the memo gives clear decisions and forwardable customer wording. | It keeps the customer's full dwell, avoids the wheel-wear and mirrored-hole traps, answers the blanks question correctly for each cam, and gives usable customer wording. Testing found no mistake that matters; most programmers would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt both cams from the lever geometry, the modified sine law and the dial timing. The law matches the -01 lever check sheet within 0.005°. Every tight-spot value, position and loom dial reading in the workbook agrees with mine.
- Checked all roller and dwell combinations in the workbook. KR62 on cam A and KR72 on cam B is the only pairing that passes every limit at 250°; the 245° fallback rows are also right.
- Read all 36 path sheets back as cam surface with straight-line C/X moves. Worst normal error is about 0.0004 mm against 0.003 allowed. C always rises, and no file exceeds 645 points against the 1,000 limit.
- Checked C direction, C zero at the dowel and the mirroring of cam B as seen from the tailstock. All correct.
- Checked the wheel sequence. Ø139.20 drops 0.06 per cam to Ø137.34 for cam 32 and finishes at Ø137.28, above the Ø137.0 minimum. The hollow clearance of 2.0 mm is met on both cams, and the recovery start size of Ø138.96 is right.
- Tested the keyed-offset statements. One file would leave about 0.13 mm on the flanks, as stated. The allowed 0.015 mm offset adds about 0.002 mm, which is within the path share.
- Recalculated hole X and Y for both cams, the mirrored angles on cam B and the wall at every hole. All correct.
- Compared the CMM scans with the new profiles. Cam A blank has 0.46 to 11.2 mm of stock, so it can be used after re-milling. Cam B blank is up to 5.7 mm too small, so it cannot. The memo's yes and no are right.
- Checked the Profile XY sheet. Finished points lie on the profile within 0.001 mm, and the rough points are 0.45 mm outside it.
- Checked stock counts, free rollers (52 KR62, 30 KR72), disc size and quantity, wheel delivery date, the \$16,100 price effect and drawing item numbers against inputs. All agree.
- Looked at the memo page and the first four workbook page images, and checked the first few sheet links. The memo fits one page, nothing is cut off, and the links point to the right sheets.

Inspector 2:

- Rebuilt the lever and cam geometry independently. My motion law matches the calculated column of the -01 lever check within 0.005 degrees.
- All 36 path sheets: C always rises, 4-decimal resolution, 643 to 645 points (limit 1,000). Interpolated profile error is within 0.0004 mm against 0.003 allowed. C direction, dowel zero and the cam B mirror are right. A first, finer-sampled run of this check was stopped at its time limit; these results are from a coarser run that finished.
- Run order: wheel size drops 0.06 mm on diameter per cam, from 139.20 to 137.34 at cam 32 and 137.28 after the last dress, above the 137.0 limit. The recovery rule start size of 138.96 is right.
- Claim that one file with keyed offsets leaves the last cams about 0.13 mm oversize: I get 0.125 mm on cam A and 0.132 mm on cam B. Correct.
- Tight spots: outside radius, hollow radius, pressure angle and wall for both cams match my figures, as do the positions and dial readings.
- Roller and dwell options table (250 and 245 degrees, KR62 and KR72): all values and pass/fail results match. KR62 on A with KR72 on B is the only pairing that passes at 250.
- Hole positions: X and Y for both cams are correct, including the mirror for cam B. Wall values at every hole match.
- Blanks against the CMM scans: cam A has 0.46 to 11.2 mm of stock over the new profile. Cam B is up to 5.7 mm undersize. Yes for A and no for B are right.
- Profile XY sheet: finished points lie within 0.001 mm of the profile, and rough points are at +0.45.
- Stock counts, free rollers (52 KR62, 30 KR72), the 22 discs, wheel status, the 16,100 dollar fallback cost and the W-121 at 245 degrees fallback all check against the inputs.
- Memo renders on one page and is legible. The Run order, Holes and Tight spots pages are readable, and the message agrees with the files. I did not open the other workbook page images.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GENERAL METHOD. Lever angle follows the modified sine law, a standard published curve: for stroke fraction u, s = [πu − sin(4πu)/4]/(4+π) up to u = 1/8; [2 + πu − (9/4) sin((4πu+π)/3)]/(4+π) up to 7/8; [4 + πu − sin(4πu)/4]/(4+π) to the end. Arm A is at 33° from line Q–O with the reed back and 55° at beat-up. Arm B is at 91° minus arm A, so 58° and 36°. Roller centres swing on arcs of 110 and 135 mm about a shaft 180 mm from the cam shaft. The cam surface is offset from the roller-centre path by the roller radius along the normal, and the wheel centre lies a further wheel radius out along the same normal. Angle from the dowel, counterclockwise from the drive side, is the roller direction plus dial angle plus 35°. On MC-07, C is minus that angle for cam A and plus that angle for cam B, using the wheel centre direction.
   - The work **agrees**
2. CHECK TABLE, RECOMMENDED SET (250°, KR62 at A, KR72 at B, wheel Ø139.20). X in mm; number in brackets is the wheel-radius factor. CAM A: C120 144.848 (1.0000); C240 144.951 (1.0030); C250 159.155 (1.1504); C260 173.556 (1.0804); C270 183.104 (1.0200); C280 186.191 (1.0000); C290 186.161 (1.0001); C300 183.381 (1.0141); C310 175.648 (1.0494); C320 164.806 (1.0752); C330 154.022 (1.0631); C340 146.364 (1.0190). CAM B: C160 191.305 (1.0000); C300 189.990 (1.0074); C310 182.438 (1.0576); C320 168.872 (1.1292); C330 153.381 (1.1378); C340 141.781 (1.0438); C350 139.933 (1.0000); C355 140.093 (1.0147); C0 145.992 (1.1541); C10 162.060 (1.1542); C20 177.125 (1.0883); C30 187.654 (1.0249). X in the long dwell: A 144.848 from C347.7 round to C237.7; B 191.305 from C41.5 to C291.4. C values may be written past 360; subtract 360. Full listings are in reference\_path\_cam\_A\_dia139.20.csv (309 points) and reference\_path\_cam\_B\_dia139.20.csv (326 points) beside this guide.
   - The work **agrees**
3. ANOTHER WHEEL SIZE: X = table X + (worker's wheel radius − 69.60) × factor. Good to 0.002 mm for changes up to about 0.5 mm. Example: wheel radius 69.00, cam B at C10: 162.060 − 0.60 × 1.1542 = 161.367.
   - The work **agrees**
4. IF THE WORKER CHOSE 245° WITH KR62 AT BOTH, wheel Ø139.20. CAM A: C120 144.848; C240 146.636; C250 161.018; C260 174.518; C270 183.374; C280 186.193; C290 186.165; C300 183.608; C310 176.378; C320 166.062; C330 155.490; C340 147.441. CAM B: C160 196.305; C300 194.041; C310 185.706; C320 172.284; C330 157.554; C340 146.619; C350 144.933; C355 145.054; C0 150.514; C10 165.734; C20 180.359; C30 191.222. With KR72 on cam B at 245°: C160 191.305; C310 180.394; C320 166.679; C330 151.955; C350 139.933; C0 144.863; C10 160.024; C20 174.917.<br>IF 240° WITH KR62 AT BOTH. CAM A: C120 144.848; C240 148.704; C250 162.723; C260 175.391; C270 183.618; C280 186.194; C300 183.814; C310 177.049; C320 167.236; C330 156.908; C340 148.610. CAM B: C160 196.305; C300 192.840; C310 183.675; C320 170.226; C330 156.231; C340 146.316; C350 144.933; C0 149.468; C10 163.829; C20 178.234; C30 189.546.
   - The work **does not give this**: The work chose 250°, so 245° and 240° path coordinates were not needed.
5. CRITICAL RADII (mm) BY CHOICE, outside / hollow. 250°: cam A with KR62 14.0 / 71.8, with KR72 9.0 / 76.8; cam B with KR62 16.9 / 68.7, with KR72 11.9 / 73.7; pressure angles A 40.3°, B 43.2°. 245°: A KR62 17.2 / 78.5, A KR72 12.2 / 83.5, B KR62 20.1 / 74.2, B KR72 15.1 / 79.2; angles 39.5°, 41.8°. 240°: A KR62 20.3 / 86.4, B KR62 23.3 / 80.5; angles 38.7°, 40.6°. Locations at 250°: A outside at dial 11.7°, hollow at dial 46.3° (C240.2), pressure angle at dial 323°. B outside at dial 47.7°, hollow at dial 11.3° (C355.0), pressure angle at dial 29.9°. Dial, C or angle from the dowel are all acceptable ways to give a location. The wheel must be 2.0 mm less in radius than the hollow: W-127 at 69.60 needs 71.60, so cam A passes at 71.80 by 0.2 mm. Wheel minimum is 68.50. No other ready wheel fits: W-121, W-118, W-114 and W-130 are too large for these hollows, and W-109 is on hold and under the minimum size. Dressing W-121 down to a radius of 69.8 or less is acceptable in principle but wasteful. Rollers: only KR62 and KR72 have the 24 mm stud and 28 or 29 mm width the lever takes. Stock is enough (52 and 30 free).
   - The work **agrees**
6. WHEEL WEAR. A plain offset leaves metal on the flanks equal to radius loss × (1 − cosine of contact angle). The largest contact angle is 30.5° on A and 31.4° on B, giving 0.138 and 0.146 mm per mm. Loss of 0.03 gives 0.004; 0.07 gives 0.010; 0.96 gives 0.13 to 0.14. The factor method from one base table stays within 0.001 mm for 0.3 mm of loss and reaches 0.008 mm on cam A at 0.96 mm, so the best work resets the base table once or twice in the run, or lists a path for each cam. Any of these earns full marks on c6.
   - The work **agrees**
7. POINT SPACING. Largest path error with even spacing, cam A / cam B: 0.5° 0.054 / 0.022; 0.36° 0.030 / 0.016; 0.2° 0.010 / 0.005; 0.1° 0.003 / 0.002. About 300 to 400 well-placed points meet 0.002 mm.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 250° cannot be made with one roller size. Cam B needs the larger roller so that its hollow admits the wheel (specification, lever and roller data, MC-07 sheet, crib list). Cam A needs the smaller roller so that its nose stays above 10 mm radius. The stations are separate items on the parts list, and KR62 and KR72 share stud and width. The obvious response is to take the permitted 245° fallback; the email shows what that costs.
- The two cams are opposite hand on the machine. The arrangement drawing puts the register faces toward each other; the MC-07 sheet puts the register face on the faceplate. Cam A is therefore seen as from the drive side and cam B from the far side. This reverses C for cam B and the Y signs of its holes. The dowel is also 35° from the dial zero position (pinned at dial 325°).
- Wheel wear cannot be handled by a plain X offset. The data sheet describes the plain offset as shop practice without comment. A professional knows that the contact point is not on the line of centres except in the dwells, so the offset must be divided by the cosine of the contact angle, or the path recalculated. Dressing per cam (data sheet) and batch size (specification) combine to give 0.93 to 0.96 mm of radius loss.
- The wheel centre turns through a very small curve in the hollows: radius about 2.2 mm on cam A and 4.1 mm on cam B. Even spacing within the 1,000-point limit gives 0.030 mm error on A and 0.016 mm on B, against an allowance of 0.003 mm. Points must be crowded there and thinned in the dwell.
- The rough blanks were milled to the old cam shape. The longer dwell on cam B is at its large radius, so the new B needs metal where the old blank has already been cut away. The new A lies inside the old blank but carries up to 11 mm on the flanks, which must come off before induction hardening or the case is lost.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Cam A grinding path: X agrees with the reference at the check angles. | Read X (interpolating between rows) at these C angles for a Ø139.20 wheel, 250° dwell, KR62 roller. All within 0.02 mm: C120 144.848; C250 159.155; C260 173.556; C270 183.104; C280 186.191; C300 183.381; C320 164.806; C330 154.022. X peaks at 186.202 between C281.4 and C287.4. If the table is for another wheel size, or the worker chose 245° or 240°, use the conversion and tables in "answers". |
| c2 | 10 | Cam B grinding path: X agrees with the reference at the check angles, opposite hand included. | For a Ø139.20 wheel, 250° dwell, KR72 roller, all within 0.02 mm: C160 191.305; C310 182.438; C320 168.872; C330 153.381; C350 139.933; C0 145.992; C10 162.060; C20 177.125. X is lowest, 139.933, between C346.7 and C352.7. Other wheel, roller or dwell choices: see "answers". |
| c3 | 13 | Finds the change that keeps the full 250° dwell: KR62 at station A, KR72 at station B. | Dwell stays at 250°. Roller A stays KR62 and roller B becomes KR72, with no change to lever, stroke or timing. The choice is shown to meet every limit and is preferred to a shorter dwell because a fallback costs the customer speed (298 or 286 picks a minute against 310) and Moshassuck \$1,150 a loom per 5°. |
| c4 | 7 | Shows with figures why 250° fails with the same roller at both stations. | Two figures. (1) KR62 on both: cam B hollow radius is about 68.7 mm, smaller than the 69.6 mm wheel radius and short of the 2 mm clearance; even the smallest permitted wheel (68.5 mm radius) leaves only 0.2 mm. (2) KR72 on both: cam A outside radius falls to about 9.0 mm, below the 10.0 mm limit. Tolerance ±0.2 mm. |
| c5 | 5 | Reports smallest outside radius, smallest hollow radius and worst pressure angle for both finished cams. | For 250° with KR62/KR72. Cam A: outside 14.0, hollow 71.8, pressure angle 40.3°. Cam B: outside 11.9, hollow 73.7, pressure angle 43.2°. Radii within 0.2 mm, angles within 0.5°, each with its place on the cam. For other choices use the table in "answers". |
| c6 | 12 | Deals with wheel wear by more than a plain X offset. | Says that keying the loss of wheel radius as one X offset distorts the profile, and supplies data that avoids it for the whole run: separate paths for stepped wheel sizes, or a correction at each point equal to radius change divided by the cosine of the angle between wheel-centre line and surface normal (factor 1.00 to about 1.15). Gives a size for the error: about 0.14 mm per mm of wheel radius, so roughly 0.004 mm after one dressing, past ±0.010 mm after two or three cams, and 0.13 mm by the end. New data is needed at least every 0.07 mm of radius if plain offsets are used in between. |
| c7 | 10 | Points are close enough together in the tightest part of each path and total no more than 1,000. | No file exceeds 1,000 points. Point spacing is about 0.09° or finer at the tightest spot on cam A (C240.1 to C240.4) and about 0.12° or finer at the tightest spot on cam B (C354.8 to C355.2). It may open out away from these. That holds path error to the 0.003 mm allowance. An error check is shown. (Fallback sets: at 245° up to 0.17° on A and 0.12° on B; at 240° up to 0.2° on both.) |
| c8 | 4 | Each path starts and ends in the long dwell and overlaps itself. | First and last points lie where X is constant: cam A between C348 and C237, cam B between C42 and C291. The path runs at least 5° past a full turn, so the wheel does not leave a step on a working flank. |
| c9 | 8 | Gives the right yes or no on the rough-milled blanks for each cam. | Cam B: no. The −01 blank is short of metal on both flanks by about 5.7 mm at worst (about 5.6 to 5.8; near dial 320° and 39°). Make B from the Ø265 discs; 22 are on hand for 16 needed. Cam A: yes, 18 on hand, but the flanks carry up to about 11.2 mm of stock and must be re-milled to +0.40 to 0.50 before hardening. If KR62 was kept on B, the shortage is 10.7 mm at 250°, 8.7 at 245°, 6.8 at 240°. |
| c10 | 6 | Hole coordinates are right for both cams, with cam B mirrored. | Cam A (X, Y): 47.128, 21.976; 4.532, 51.802; −42.596, 29.826; −47.128, −21.976; −4.532, −51.802; 45.033, −26.000. Cam B: the same X values with every Y sign reversed, so the odd hole is at 45.033, +26.000. Dowel 58.000, 0 on both. |
| c11 | 2 | Finds the thinnest wall between a hole and the finished profile. | The dowel hole on cam B, about 7.8 mm of metal against the 7.5 mm limit (KR72, 250°). Cam A is thinnest at its dowel hole too, about 12.2 mm. With KR62 on cam B the B figure is about 5 mm larger. |
| c12 | 3 | Picks wheel W-127 and checks that it lasts the batch. | Wheel W-127, Ø139.20, radius 69.60. Thirty-two cams at 0.03 mm of radius per dressing bring it to about 68.67 for the last cam (68.64 after the last dressing), against a 68.50 minimum. Says the margin is only four or five dressings, or that no other ready wheel fits both cams. |
| c13 | 4 | Proves the path by an independent check and reports the result. | Shows at least one real check with a number: working back from the wheel path to the lever angle; comparing a calculated −01 profile with the measured blanks (offset should be 0.45 to 0.54 mm all round); or comparing the motion with the measured lever-angle sheet (within about 0.05°). |
| c14 | 6 | Memo tells each person what to do, in words that can be forwarded. | On one page: Amber changes parts list item 8 to KR72 and sees the kits ship with 16 KR62 and 16 KR72; Josiah tells the customer that 250° is kept and that the larger roller goes only at station B, because swapping or reusing old rollers puts the reed out of position; Gregory gets the wheel-wear instruction; someone gets cam B milled from disc in time. The customer wording is plain. (For a fallback dwell: the speed and price effect replaces the roller message.) |

Fatal mistakes:

- Either cam path is mirror-image or turned well out of position (cam A peak near C76, or cam B low point near C10). The hardened cams would be scrap.
- The X values are roller-centre or cam-surface distances instead of wheel-centre distances, or were made by adding wheel radius straight to the cam radius at the same angle.
- The path data is for a set that cannot be ground or breaks the radius limit: 250° with KR62 at station B, or KR72 at station A.
- Lever swing, beat-up timing, lever or centre distance was changed to make the numbers work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
