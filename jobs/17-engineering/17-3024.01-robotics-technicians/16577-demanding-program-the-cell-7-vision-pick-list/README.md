# Program the Cell 7 vision pick list

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › demanding assignment for O\*NET task 16577

> **O\*NET task:** Program complex robotic systems, such as vision systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a vision program that finds mixed sheet-metal plates in belt images and produces a robot pick list, with overlay pictures and a release note. |
|:---|:---|
| Employer (invented) | Estrella Cooler Manufacturing, Inc., Phoenix, AZ |
| To hand over | CSV pick list, Python program, 13-page PDF overlay and Word release note of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 32) |
| Left for a person after the AI | **2 hours 15 minutes**, so 91.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 87 minutes, 2 hours 15 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ESTRELLA COOLER MANUFACTURING, INC. – WORK ORDER**
>
> **WO:** 26-1246  
> **Date:** Friday, September 18, 2026  
> **Asset:** Cell 7, infeed vision and robot R7  
> **Requested by:** Charlotte Harper, Automation Supervisor  
> **Assigned to:** Robotics Technician, Automation  
> **Priority:** 2. Required before first shift, Monday, September 21
>
> **Subject: Vision program and pick list for Cell 7, run 0917**
>
> Cell 7 returns to automatic on Monday with side plates BSP-1014, both hands mixed. The former list program was lost with the old vision PC drive and is to be replaced. The load imaged on September 17 as run 0917 is still on the belt. The first robot run will be made against it.
>
> Please write the program that turns a captured run into a robot pick list, and use it to produce the list for run 0917. The format, codes and run rules are in CI-7-04 Rev D, which applies in full.
>
> Hand over the following:
>
> 1. `picklist_0917.csv`, complete for the run and ready to load.
> 2. `make_picklist.py`, the program that produced it. One file, started from the command line as described in CI-7-04, section 5. It will be used for later runs captured with the same files and the same camera setup, by technicians who will not edit it.
> 3. `overlay_0917.pdf`, one page per frame, with each listed plate outlined and marked with its SEQ and code, and the pick center and tool direction shown on those to be picked. Dwight King will walk the belt with it.
> 4. `release_note_0917.docx`, two pages at most, addressed to me. State whether the list may be loaded on Monday and what must be done at the cell first. Give the sets the run will yield and why it is not more, the accuracy you expect at the pick and what that figure rests on, and anything you found in the setup that the rest of us need to know or act on. Put any request to another department in the note in a form I can forward.
>
> Nobody will be at the cell over the weekend, so the work is to be completed from the attached files. I will read the note first and the list second. Soo-ah Moreno in Blower Assembly will receive the set count from me.
>
> Charlotte Harper  
> Automation Supervisor
>
> **Attachments:** run frames and trigger log (run 0917); dot plate image and touch-up points (September 15); `cell7_config.json`; CI-7-04 Rev D; drawings BSP-1014 Rev E and EOAT-71-03 Rev B; profile BSP-1014-R.dxf; Cell 7 maintenance log; D. King's message on the belt load

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BSP-1014-R.dxf](inputs/BSP-1014-R.dxf) · CAD drawing (DXF), 21 KB
- [BSP-1014\_revE\_side\_plate.pdf](inputs/BSP-1014_revE_side_plate.pdf) · PDF, 33 KB
- [CI-7-04\_revD\_pick\_list.docx](inputs/CI-7-04_revD_pick_list.docx) · Word document, 39 KB
- [EOAT-71-03\_cup\_layout.pdf](inputs/EOAT-71-03_cup_layout.pdf) · PDF, 33 KB
- [RE\_run\_0917\_belt\_load.eml](inputs/RE_run_0917_belt_load.eml) · email, 1 KB
- [cal\_0915\_dotplate.png](inputs/cal_0915_dotplate.png) · picture, 593 KB
- [cal\_0915\_touchup.csv](inputs/cal_0915_touchup.csv) · CSV table, 1 KB
- [cell7\_config.json](inputs/cell7_config.json) · JSON data, 1 KB
- [cell7\_maintenance\_log\_2026.xlsx](inputs/cell7_maintenance_log_2026.xlsx) · Excel workbook, 8 KB
- [run\_0917\_frames.tif](inputs/run_0917_frames.tif) · picture, 2.1 MB
- [run\_0917\_triggers.csv](inputs/run_0917_triggers.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [make\_picklist.py](output/make_picklist.py) · Python code, 48 KB
- [overlay\_0917.pdf](output/overlay_0917.pdf) · PDF, 4.7 MB
- [picklist\_0917.csv](output/picklist_0917.csv) · CSV table, 1 KB
- [release\_note\_0917.docx](output/release_note_0917.docx) · Word document, 40 KB

overlay\_0917.pdf (the first 4 of 13 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="overlay_0917.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="overlay_0917.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="overlay_0917.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="overlay_0917.pdf, page 4" width="420"></a>

release\_note\_0917.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="release_note_0917.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> WO 26-1246 is complete: pick list, program, overlay and release note. **The list may be loaded on Monday, but only after Controls corrects the belt scale and the checks at the cell pass.**
>
> - **Set count for Soo-ah:** 5 complete sets, 5 L and 5 R. The limit is the robot's rack time at 100 mm/s. Even if all 28 plates fully seen were good and in reach, it would still be 5.
> - **Belt scale:** the config says 10.63 counts/mm, but run 0917 measures 10.371. The head pulley was relagged thicker on August 26 and the scale was not checked afterward. The old value puts a plate 37 to 42 mm off at the pick line, against a 3 mm limit. The list already uses the measured value; the robot controller still has the old one.
> - **Accuracy:** I expect the list to be within 0.5 mm and 0.2°, and the pick within about 1.5 mm and 0.5°. The pick figure includes my allowance for the gripper, valve timing and belt speed, which the files do not show. The pointer check on Monday is the proof, and the targets are in the note.
>
> **To do today, since nobody is in over the weekend:**
> 1. Forward request 1 in the note to A. Porter. The new scale must be on the robot controller and the vision PC before first shift.
> 2. Arrange for Dwight King to be there at first shift. Lockout tag 0463 is his, he works second shift, and he is to walk the belt.
> 3. Have everyone leave the camera, UFRAME 2 and the belt tracking alone until the run is done. A change to any of them voids the list.
>
> Request 2 is for the press shop. SEQ 5 and SEQ 7 each lack a punched 9 mm hole and should come out after the run.
>
> I tested the program on run 0917 and on altered copies of it, not on a second real run. On the next run, read any CHECK lines it prints before loading that list.
>
> Files are in output/:
> - picklist_0917.csv
> - make_picklist.py
> - overlay_0917.pdf
> - release_note_0917.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Rerunning the program reproduced the list exactly, and five sets is the true maximum. The note catches the wrong belt scale and sets sound checks for Monday. The remaining faults are small, flagged or cautious, and change no pick.
- **Nothing** (the middle answer). Monday's list, overlay and set count are sound, the wrong belt scale was caught, and the checks before running are clear. The remaining faults are rare program cases, cautious wording and two short Maintenance requests Charlotte can copy out.
- **Nothing**. Rerunning the program reproduced the list exactly, and the positions, pointer targets and overlay I checked hold up. The note catches the wrong belt scale and sets sound Monday checks. The remaining faults affect no pick.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **87 minutes**
  - Change the program to list a partly visible plate as an unpickable row instead of only warning, then test with cut-off plates and scrap and confirm run 0917 is unchanged. (75 minutes)
  - Add a third forwardable request box to the note, addressed to Maintenance, with both jobs, reasons and timing, and shorten the findings to point to it. (12 minutes)
- **2 hours 15 minutes** (counts)
  - Change the program so a cut-off plate at either end gets its own "never fully seen" row instead of only a warning, then retest on shortened runs and run 0917. (2 hours)
  - Add a third boxed request to the note, addressed to Maintenance, covering the belt scale check and the rail and tracking inspection, with reasons and timing, and shorten the findings. (15 minutes)
- **2 hours 45 minutes**
  - Change the program so any plate cut off at the start or end gets its own row coded E, not just a warning, then retest on shortened runs and run 0917. (2 hours 30 minutes)
  - Add a ready-to-forward request to Maintenance covering the belt scale check after pulley work and the rail and tracking inspection after Monday's run, and mention it in the message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On later runs the program can leave out a plate that is only partly in view at the start or end. The rules want a row for every visible plate. It prints a warning but still writes the incomplete list. *(does not work)*
2. Two requests to Maintenance (check the belt scale after pulley work, inspect rail and belt tracking) are buried in the findings. The brief wanted every request to another department in a form Charlotte can forward; only Controls and the press shop get one. *(missing)*

Slips that would do no harm:

1. When no plate is seen in two frames, the program tells the technician to tape-measure the belt and enter the scale by hand. Doing so brings the same stop message and no list. This needs a very sparse load. *(does not work)*
2. The note says ignoring the calibration plate's height would put picks up to 4 mm off. That is only the shift in the picture; the belt scale would also be wrong, so picks would miss by about 26 mm. The program does correct for it. *(fact or figure)*
3. The note and message say touching the camera before the run voids the list. It does not: the pictures are already taken and the robot uses only belt counts and its own coordinates. Only a new capture would be affected. *(reasoning or advice)*

The verdict: The pick list for this run is accurate and complete, with the correct five sets, and the outdated belt scale was caught. The program can omit a partly visible plate on later runs, and the requests to Maintenance are not in forwardable form.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It finds the outdated belt scale, raised calibration plate and skewed belt, corrects the pick list for all three, and gives pointer checks to prove it. | It finds the outdated belt scale, raised calibration plate and skewed belt, corrects for all three, and delivers a usable pick list yielding five sets. | It catches the wrong belt scale, belt skew and raised calibration plate, corrects all three, and gives a pick list that can be used Monday. |
| What holds it back | On later runs the program can drop a partly visible end plate with only a warning, and the Maintenance requests are not in forwardable form. | On later runs the program can omit a partly visible end plate, and two Maintenance requests are buried rather than written for forwarding. | On later runs the program can omit a partly visible end plate, and two requests to Maintenance are not in a form to forward. |
| Why this grade | The list for this run is complete, reproducible and corrected for setup faults many technicians would miss. The note gives a clear conditional release and practical Monday checks. The remaining gaps affect later runs and paperwork, not Monday's picks. | Monday's list is sound and the program reproduces it exactly. It catches setup errors many technicians would miss and gives practical pointer checks. The faults affect later runs and forwarding paperwork, not this run. | The list reproduces from the program, the hidden setup errors are found and corrected, and the note gives clear Monday checks with pass limits. The remaining faults affect later runs and paperwork, not this run. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own camera calibration (dot plate at Z 25.4, pinhole plus distortion) and hole-pattern fit, independent of the submitted code. All 28 measured rows agree: X\_A and Y\_A within 0.11 mm, THETA and R\_PICK within 0.07 deg, Y\_PICK within 0.1 mm, ENC\_PICK within about 1 count.
- Belt scale and direction: I get 10.372 counts/mm and 0.41 deg, against 10.371 and 0.41 deg. The lagging cross-check of 10.36 is right.
- HAND, flange side and missing holes checked by hole spacing at both heights: all correct. SEQ 5 lacks the 128 deg hole, and SEQ 7 lacks the 308 deg hole.
- FRAME (first whole view) checked by projecting the DXF profile to the image edges: correct for every row. E is right for the first and last plates.
- Pick plan searched exhaustively: 5 sets is the maximum and only one combination gives it. Tightest reserve is 0.18 s and the plan holds to 105 mm/s. 6 sets at 66 mm/s, 7 at 63 mm/s, and 5 sets with all 28 plates good are all confirmed.
- Release note figures recalculated and correct: pointer targets, 0.0964 mm per count, 37 to 42 mm error, up to 4 mm dot plate height effect, 58 mm/s at capture, 11 to 12 mm drift and the plates it would miscode, 4 s and 51 s pick times.
- Program run on the inputs from the command line: reproduces the submitted CSV byte for byte.
- Program run on darker, brighter and noisy frames, a corrected config, each small hole filled, the bore filled, and an encoder slip: codes were correct, or a CHECK line was printed.
- Program run on 18 shortened versions of the run (different first or last frame): 16 listed every plate, and 2 left out a cut end plate with a CHECK line.
- All 13 overlay pages viewed: outlines, SEQ and code labels, pick centers and tool arrows sit correctly and can be read.
- Release note is two pages and covers everything the work order asked for. Requests to Controls and the press shop are in a form that can be forwarded.

Inspector 2:

- Ran make\_picklist.py on inputs/: it finishes in about 8 s and its CSV is identical to the submitted picklist\_0917.csv.
- Compared all 13 frames with the list: 30 plates, and hand, flange side, missing holes (SEQ 5 at 128°, SEQ 7 at 308° mirrored) and first-whole-frame are all right. Slugs and packing are left out.
- Recomputed ENC\_PICK, Y\_PICK and R\_PICK for all 24 filled rows from X\_A, Y\_A, THETA and EOAT-71-03: all agree within rounding.
- Checked belt scale: 10.371 from plate tracking. The lagging calculation gives 10.36. Config is 10.63, so the error claim and the request values are right.
- Ran a separate count of every pick combination: 5 sets maximum at 100 mm/s, exactly one way to get 5, still 5 with all 28 whole plates good. It also gives 6 sets at 66 mm/s and 7 at 63 mm/s, and 5 still hold at 105 mm/s.
- Checked the pointer table (494.3/32.9, 1661.0/41.3, 921.5/110.9), the 0.0964 mm per count, the 4 s and 51 s times, the 58 mm/s capture speed and the 1,064 count late trigger: all right.
- Checked that SEQ 8 and 13 would be refused and SEQ 6 and 9 accepted without the belt drift: right.
- Filled each of the six holes in turn on all 28 whole plates: the code became H (or stayed F) every time. In 5 of the 28 filled-bore cases an extra false 'not in the list' CHECK line appeared.
- Ran shortened runs and darker or brighter pictures: codes and sets held, and it stopped cleanly when too few plates could be followed.
- Looked at all 13 overlay pages: outlines, SEQ and code labels, pick centers and tool arrows are readable and match the list.
- Release note is two pages. Its facts were checked against the maintenance log, CI-7-04 and the email.
- Recomputed the effect of reading the plates at the dot plate height: 4.2 mm in the picture for P plates, but belt scale 10.53 and about 26 mm at the pick line.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ANSWER TABLE (positions in mm, angles in degrees, pick values in encoder counts). Accuracy of the table is about 0.5 mm.<br>SEQ,HAND,CODE,FRAME,X\_A,Y\_A,THETA,ENC\_PICK,Y\_PICK,R\_PICK<br>1,L,E,,,,,,,<br>2,L,F,1,798.0,128.2,-132.1,,,<br>3,R,F,1,617.2,-86.1,-152.8,,,<br>4,R,P,1,513.9,145.7,-85.1,1862297,141.7,-29.1<br>5,R,H,2,598.2,-60.5,-110.7,1865627,-56.8,-54.7<br>6,L,W,2,539.2,178.3,-109.3,1865903,170.5,-165.3<br>7,L,H,3,695.0,131.4,-168.3,1868663,121.9,135.7<br>8,L,P,4,524.5,-157.4,-45.5,1874247,-144.5,-101.5<br>9,L,W,4,419.2,150.4,112.4,1875784,169.0,56.3<br>10,L,S,5,717.0,-157.6,42.2,1876639,-125.8,-13.8<br>11,L,P,5,601.9,36.9,100.4,1878022,58.4,44.4<br>12,L,F,6,418.2,55.4,106.9,,,<br>13,L,P,7,447.8,-133.1,-165.3,1884852,-141.2,138.7<br>14,R,S,8,643.0,-78.4,134.9,1886858,-46.2,-169.1<br>15,L,P,8,450.5,-52.1,139.4,1889103,-44.0,83.4<br>16,R,W,9,777.3,179.3,21.1,1890503,177.6,77.1<br>17,L,S,9,615.4,-25.5,75.7,1892517,2.9,19.7<br>18,R,P,9,400.0,-101.0,157.3,1894682,-67.8,-146.7<br>19,R,F,10,633.3,115.0,10.3,,,<br>20,L,S,10,511.2,-138.1,20.5,1897538,-106.0,-35.5<br>21,R,P,10,433.7,46.2,-135.2,1898643,60.4,-79.2<br>22,L,S,11,497.1,-135.4,61.5,1901994,-103.5,5.5<br>23,R,P,11,385.4,148.7,-128.6,1903296,160.7,-72.6<br>24,R,S,12,681.3,-66.4,-46.5,1904176,-78.2,9.5<br>25,R,W,12,474.1,196.7,-38.4,1906293,186.2,17.6<br>26,L,P,12,406.2,-5.6,-141.5,1907005,-15.5,162.5<br>27,R,S,13,620.2,157.7,-69.6,1909046,149.2,-13.6<br>28,L,S,13,501.2,-100.8,35.7,1910151,-67.5,-20.3<br>29,R,P,13,405.0,95.9,-140.8,1911388,112.4,-84.8<br>30,R,E,,,,,,,
   - The work **agrees**
2. HAND on E rows: SEQ 1 is L and SEQ 30 is R. Both can be told from the part in view. Blank is acceptable, the opposite hand is not.<br>SEQ 5 lacks the hole at 128 degrees on the drawing and SEQ 7 the hole at 308 degrees (mirrored, as it is an L plate).
   - The work **agrees**
3. HOW THE VALUES ARE REACHED<br>1. Find the 285 dots, tie them to the robot frame with the 11 touch-up points (fit about 0.15 mm, Z about 25.4), and solve for camera position and lens distortion. Camera is near X 380, Y 67, Z 1600, tilted about 8 degrees. A fixed 12 mm lens (2500 pixels) and a fitted focal length both give results within 1 mm of the table.<br>2. Find each bore and hole pattern. Test four cases, flange up or down and mirrored or not, projecting to Z 1.2 or 32. The best fit gives datum A, THETA, hand and missing holes.<br>3. Match plates between frames. Distance against encoder counts gives 10.37 counts/mm and travel 0.42 degrees toward +Y. Frame 6 was triggered by hand and the gap before frame 9 is 5,214 counts, so equal spacing must not be assumed.<br>4. Pick center in plate axes: (14, -17) for R, (14, +17) for L. Move it along the belt direction to X 2050 to get ENC\_PICK and Y\_PICK.<br>5. Apply codes in the order E, F, H, W, then choose P from the 18 remaining good plates (10 L, 8 R).
   - The work **agrees**
4. SELECTION<br>Gap rule: seconds between two picks = difference in ENC\_PICK / 10.371 / 100. It must be at least 2.9 after an L and 3.4 after an R. The five-set plan has gaps of 11.5, 3.6, 6.6, 4.1, 5.4, 3.8, 4.5, 3.6 and 4.2 s. Every combination was searched: five sets is the maximum and only one combination reaches it. The result does not change if each time limit moves by 0.025 s. Why not more: R and L plates arrive in bunches and the robot needs about 3 s after each pick, so it has to pass over 8 good plates (SEQ 10, 14, 17, 20, 22, 24, 27, 28). Four plates lie flange down, four pass outside the window and two lack holes. The first-come plan takes SEQ 4, 8, 11, 13, 15, 17, 20, 22, 26 and 28, which is one R and nine L.
   - The work **agrees**
5. TYPICAL ERRORS AND THEIR MARKS ON THE LIST<br>Old scale 10.63: ENC\_PICK 380 to 440 counts high, 37 to 42 mm. Dot plate taken as belt level: about 235 counts high, 23 mm. Skew ignored: Y\_PICK 11 to 12 mm low, SEQ 6 and 9 wrongly inside the window, SEQ 8 and 13 wrongly outside. L plates not mirrored: pick center up to 34 mm off and R\_PICK 112 degrees off.
   - The work **differs, and the work is wrong**: Old-scale and skew effects match; note gives 4 mm for dot plate height error, recalculation gives about 26 mm.
6. ACCEPTABLE ALTERNATIVES<br>Belt scale from pulley arithmetic (10.36) if also checked against the images. Any camera model that meets the tolerances. Belt scale and direction either measured in each run or held as clearly named settings. A release decision of "hold" or "load after these checks" are equally good if the checks are specific. Rows matched by plate position rather than SEQ if one row is added or lost, with that loss counted only in c5.
   - The work **agrees**
7. SIX-FRAME CHECK FOR c10<br>In a folder that holds a copy of the assignment inputs folder, run this Python, then run the program on the new folder named six:<br>from PIL import Image; import os, shutil<br>shutil.copytree('inputs','six'); im=Image.open('inputs/run\_0917\_frames.tif'); f=[]<br>for k in range(6): im.seek(k); f.append(im.convert('L').copy())<br>f[0].save('six/run\_0917\_frames.tif',save\_all=True,append\_images=f[1:])<br>p='six/run\_0917\_triggers.csv'; L=open(p).read().splitlines(); open(p,'w').write('\n'.join(L[:9])+'\n')<br>Expect 12 rows matching SEQ 1 to 12 in plate, HAND, FRAME, X\_A, Y\_A and THETA. P and S codes may differ, because only one set is possible with that shorter load. Only 11 of the 12 have a whole view; SEQ 1 is code E.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Stale belt scale. cell7\_config.json and the March 10 log entry give 10.630 counts/mm. The August 26 log entry shows the head pulley lagging going from 1/8 in. to 3/16 in., which makes the pulley larger, so there are fewer counts per mm. A professional measures the scale from plates seen in two frames against the trigger log: about 10.37. Pulley arithmetic agrees: 4096 / 10.63 / pi = 122.65 mm diameter, plus 3.175 = 125.8 mm, giving 10.36. The robot controller holds the same stale value, so Controls must change it.
- Calibration height and camera tilt. The touch-up file shows dot Z of about 25.4 and the log says the plate was up on 1 in. blocks. The camera was swung on September 14 and now leans about 8 degrees. Plate faces are at Z 1.2 (flange up) or 32 (flange down), from drawing BSP-1014. A flat image-to-belt mapping made at the dots puts every plate about 23 mm off along the belt and also spoils the measured scale (10.51). A professional solves for the camera position and projects to the correct height for each plate.
- Flange-down plates look like the opposite hand. Left and right are mirror images, and a plate seen from the back shows the mirrored outline. Face height, seen in the apparent size of the hole pattern and in how the flange shows, tells the two cases apart.
- Belt skew. The belt travels about 0.42 degrees off robot X. Between camera and pick line the plates drift about 11 mm in +Y. This moves SEQ 6 and 9 out of the pick window and SEQ 8 and 13 into it. It can only be seen by tracking plates between frames.
- Sets, not picks. The run rule asks for the most complete L and R sets, with different waiting times after each hand. Taking every plate the robot can reach gives ten picks but only one R plate and so one set. The best plan is five sets and has to be searched for.
- Opposite-hand gripping. EOAT-71-03 shows the R plate only. For L the pick center is at (14, +17) rather than (14, -17) and the tool direction is -56 rather than +56 degrees.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | ENC\_PICK is right on the plates coded P, S, H and W. | Compare SEQ 4, 8, 11, 13, 15, 18, 21, 23, 26 and 29 with the answer table. At least 9 of the 10 are within 16 counts (1.5 mm), for example SEQ 4 = 1862297, SEQ 15 = 1889103, SEQ 29 = 1911388. Match by plate position if SEQ numbers have shifted. |
| c2 | 8 | Y\_PICK allows for the belt running slightly skew to robot X. | Y\_PICK is within 1.5 mm of the table on at least 9 of these 10 rows: 4, 6, 8, 9, 11, 13, 18, 23, 26, 29. For example SEQ 6 = 170.5, SEQ 8 = -144.5, SEQ 9 = 169.0, SEQ 13 = -141.2. The belt moves +Y by about 0.42 degrees, some 11 mm between camera and pick line. |
| c3 | 5 | FRAME, X\_A, Y\_A and THETA are right for the whole plates. | Across SEQ 2 to 29, at least 26 of 28 rows have the FRAME in the table, X\_A and Y\_A within 1.5 mm and THETA within 0.5 degrees. |
| c4 | 8 | The four flange-down plates are coded F and given their true hand. | SEQ 2, 3, 12 and 19 are coded F, with HAND L, R, L, R in that order. A flange-down plate is seen from the back, so its outline looks like the opposite hand. All four codes and all four hands must be right, and no other plate is coded F. |
| c5 | 7 | Plates coded H, W and E are the right ones, with no objects listed. | H: SEQ 5 and 7 only. W: SEQ 6, 9, 16 and 25 only. E: SEQ 1 and 30 only. The list has exactly 30 rows. The round slug and the two pieces of packing are not listed, and no plate appears twice. |
| c6 | 12 | The plates coded P are the one selection that yields five complete sets. | P is exactly SEQ 4, 8, 11, 13, 15, 18, 21, 23, 26 and 29: five R (4, 18, 21, 23, 29) and five L (8, 11, 13, 15, 26). This is the only choice giving five sets within the 2.9 s and 3.4 s limits. Other good plates are coded S. |
| c7 | 5 | R\_PICK is right for both hands, mirrored for L plates. | R\_PICK is within 1 degree of the table on all ten P rows. R plates use THETA + 56. L plates use THETA - 56. For example SEQ 4 (R) = -29.1, SEQ 8 (L) = -101.5, SEQ 15 (L) = 83.4. |
| c8 | 8 | The note reports the wrong belt scale, its cause and a usable change request. | All three are present. (1) The scale measured from the frames is about 10.37 counts/mm (10.35 to 10.39), not 10.63. (2) The cause is the thicker head pulley lagging fitted August 26 (WO 26-1163). (3) A request to A. Porter, Controls, gives old value, new value and basis. cell7\_config.json itself is not edited. |
| c9 | 5 | The work corrects for the raised dot plate and the tilted camera. | The note or program comments say the dots were about 25.4 mm above the belt (1 in. blocks), that plate faces sit at 1.2 mm flange up and 32 mm flange down, and that a full camera position was solved because the camera is now tilted (about 8 degrees) and views heights differently. |
| c10 | 7 | The program runs from the command line, repeats the list and works on another run. | Run on the inputs folder, it writes the same list as handed over. Run on the six-frame folder described in the answers, it finishes and lists 12 plates with X\_A and Y\_A within 1.5 mm of SEQ 1 to 12 (row 1 blank, code E). No plate positions or per-frame results are typed into the code. |
| c11 | 4 | The program stops or warns clearly when its inputs or calibration are bad. | The code has at least three real checks that stop it or print a clear warning. Examples: frame count differs from trigger rows, dots not all found, calibration error above a limit, the same plate disagreeing between frames, measured belt scale far from the config value, plate not matched with confidence. |
| c12 | 7 | The note sets a clear condition for loading and names physical checks at the cell. | It says the list has not been proven at the robot and may be loaded only after named checks, which include both: (1) a check of predicted position against a real plate on the belt, for example jogging a plate to X 2050 and touching its bore with the pointer, or tape against encoder; (2) the controller belt scale corrected by Controls. It also calls for a slow or supervised first run. |
| c13 | 5 | The accuracy figure is honest, comes from evidence and is compared with 3 mm. | It gives a figure in mm (about 0.5 to 2 mm is sensible) built from measured evidence, such as touch-up fit about 0.15 mm, dot fit about 0.1 to 0.15 pixel, and repeat sightings of the same plate within about 0.1 mm. It compares this with 3 mm and says what is not covered, such as robot, pointer, belt speed or slip. |
| c14 | 6 | The overlay lets someone walk the belt and find every plate. | The PDF has 13 pages. Outlines sit on the plate edges by eye in every frame, including flange-down and edge plates. SEQ and code are readable at normal size and do not hide each other. P plates show a pick center, off the bore center toward the body of the plate, and a tool arrow. The same plate keeps the same SEQ on every page. |

Fatal mistakes:

- ENC\_PICK is wrong by more than 100 counts (about 10 mm) on most P rows. The robot does no correction of its own, so it would miss or crash on the plates.
- Any flange-down plate (SEQ 2, 3, 12, 19) is coded P. It cannot be gripped and the cups would strike the raised face.
- Two or more P rows carry the wrong hand, so wrong parts go into the racks.
- There is no pick list CSV, or its values are invented rather than measured from the images.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
