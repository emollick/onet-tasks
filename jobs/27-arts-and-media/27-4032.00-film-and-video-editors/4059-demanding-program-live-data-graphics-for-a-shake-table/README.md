# Program live data graphics for a shake-table video

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Film and Video Editors](../README.md) › demanding assignment for O\*NET task 4059

> **O\*NET task:** Program computerized graphic effects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that draws synchronized measurement graphics over a locked 67-second booth video, and deliver the video, readings file and note. |
|:---|:---|
| Employer (invented) | Almaden Base Isolation, Inc., San Jose, CA |
| To hand over | MP4 video, the graphics program, a CSV readings file and a one-page note |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Ellis  
> **To:** Minh Vandenberg  
> **Date:** Tuesday, February 17, 2026, 8:52 AM  
> **Subject:** Graphics for the QuietDeck booth video
>
> Hi Minh,
>
> Happy Tuesday! The booth video is ready for you. Curtis locked the picture last night (v07), so now it needs its graphics, the live numbers and charts and so on that run along with the rack while it shakes. It's for the monitor at Pacific Colo Expo, which opens March 3, and Raul has already told half his customers to come and see it. No pressure, ha.
>
> Kimberly's graphics order (GO-118) has everything she wants on screen, plus the words. The lab's data, their report, the sensor drawing and the camera log are in the folder too, along with Curtis's cut files and notes. He can't let the real pictures off his machine yet, so you'll be working over a stand-in. His notes explain.
>
> Oh, and please build it as a program that draws everything from the lab data, not by hand. We're testing the bigger platform in May and I want to run the same video again with new numbers.
>
> What I need back:
>
> - the finished video, all 67 seconds, with your graphics over the stand-in picture (MP4, H.264, 1920x1080, 29.97)
> - the program itself, with whatever it needs to run, so Curtis can make the graphics-only version for the real pictures
> - the readings file for Yolanda, as a CSV. The columns are in Kimberly's order
> - a note to me, one page, Word or PDF. Tell me how to run it again in May and anything you decided that Kimberly, Raul or Yolanda should know about
>
> I'm in Reno from Wednesday with patchy signal, so use your judgment and tell me in the note. I'd like to send this one straight to Yolanda and then to the show, not do three rounds on it. End of day Monday the 23rd is great.
>
> What else... the coffee machine is fixed! Thank you so much for this, it's going to look wonderful.
>
> Bernice
>
> Bernice Ellis  
> Director of Marketing  
> Almaden Base Isolation, Inc.  
> San Jose, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_booth\_412\_monitor.eml](inputs/FW_booth_412_monitor.eml) · email, 1 KB
- [GO-118\_RevC\_graphics\_order.docx](inputs/GO-118_RevC_graphics_order.docx) · Word document, 38 KB
- [RackDemo\_v07\_LOCKED\_V1.edl](inputs/RackDemo_v07_LOCKED_V1.edl) · EDL file, 1 KB
- [RackDemo\_v07\_LOCKED\_V2.edl](inputs/RackDemo_v07_LOCKED_V2.edl) · EDL file, 1 KB
- [RackDemo\_v07\_proxy.mp4](inputs/RackDemo_v07_proxy.mp4) · film, 1.8 MB
- [RackDemo\_v07\_timewarp.csv](inputs/RackDemo_v07_timewarp.csv) · CSV table, 70 KB
- [Run04\_DAQ.csv](inputs/Run04_DAQ.csv) · CSV table, 1.1 MB
- [Run07\_DAQ.csv](inputs/Run07_DAQ.csv) · CSV table, 1.1 MB
- [SB-26-011-R1\_test\_report.pdf](inputs/SB-26-011-R1_test_report.pdf) · PDF, 406 KB
- [SB-26-011\_camera\_log.xlsx](inputs/SB-26-011_camera_log.xlsx) · Excel workbook, 6 KB
- [SK-3\_instrumentation\_and\_cameras.pdf](inputs/SK-3_instrumentation_and_cameras.pdf) · PDF, 37 KB
- [curtis\_handoff\_v07.txt](inputs/curtis_handoff_v07.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Bernice.docx](output/Note_to_Bernice.docx) · Word document, 38 KB
- [program/copy.txt](output/program/copy.txt) · text, 2 KB
- [program/data/RackDemo\_v07\_proxy.mp4](output/program/data/RackDemo_v07_proxy.mp4) · film, 1.8 MB
- [program/data/RackDemo\_v07\_timewarp.csv](output/program/data/RackDemo_v07_timewarp.csv) · CSV table, 70 KB
- [program/data/Run04\_DAQ.csv](output/program/data/Run04_DAQ.csv) · CSV table, 1.1 MB
- [program/data/Run07\_DAQ.csv](output/program/data/Run07_DAQ.csv) · CSV table, 1.1 MB
- [program/data/target\_track.csv](output/program/data/target_track.csv) · CSV table, 20 KB
- [program/fonts/Inter-Bold.otf](output/program/fonts/Inter-Bold.otf) · OTF file, 611 KB
- [program/fonts/Inter-SemiBold.otf](output/program/fonts/Inter-SemiBold.otf) · OTF file, 610 KB
- [program/fonts/Inter\_license.txt](output/program/fonts/Inter_license.txt) · text, 6 KB
- [program/make\_graphics.py](output/program/make_graphics.py) · Python code, 36 KB
- [program/project.json](output/program/project.json) · JSON data, 3 KB
- [program/README.txt](output/program/README.txt) · text, 4 KB
- [QuietDeck\_booth\_v07\_graphics\_over\_standin.mp4](output/QuietDeck_booth_v07_graphics_over_standin.mp4) · film, 13.5 MB
- [QuietDeck\_booth\_v07\_readings.csv](output/QuietDeck_booth_v07_readings.csv) · CSV table, 116 KB

Note\_to\_Bernice.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Bernice.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Bernice,
>
> The booth video is done and ready to go to Yolanda. I changed two numbers in Kimberly's copy because the lab data doesn't support them, so please have her agree to both:
>
> - **End card:** it now says 82% less shaking, not 86%. The lab's peaks are 2.02 g bolted and 0.37 g on QuietDeck, which is 82%. You only get 86% from the unfiltered bolted reading, or by scaling the bolted run up to full strength, which the lab report says not to do.
> - **Freeze callout:** it now says PEAK SO FAR 1.69 g, not PEAK 2.02 g. The picture freezes about ten seconds before the 2.02 g peak. People see 2.02 live in the split screen.
>
> **Yolanda should also confirm "SAME QUAKE".** It was the same floor motion, but the bolted rack ran at 75% strength and QuietDeck at 100%. I left the words alone and put the strength on the panels and end card, because the lab asks for that on published figures.
>
> **This file isn't the one for the show.** It runs over Curtis's stand-in picture. He makes the show version with the program once legal clears the real pictures, and booth setup is Monday, March 2.
>
> **Alarm:** the red over the picture fades out instead of flashing, because fast full-screen red flashing can trigger seizures. In the split screen it covers only the bolted side. Raul may want to look at that.
>
> My peaks match the lab's results table. I also rehearsed the May rerun with altered numbers and it worked. The graphics-only file Curtis needs came out correctly in short test sections, but I haven't run it at full length. The note has the May steps and the smaller decisions.
>
> Everything is in `output/`:
> - QuietDeck_booth_v07_graphics_over_standin.mp4
> - QuietDeck_booth_v07_readings.csv
> - Note_to_Bernice.docx
> - program/ (Curtis should start with README.txt; the words are in copy.txt)
>
> Safe travels to Reno, and hooray for the coffee machine.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The video, program, readings file and note are all there, and the numbers match the lab's. Live figures flicker quickly in real-time parts, but they were ordered live, and the peaks and charts stay readable.
- **Nothing** (counts). The video, program, readings file and note all do what was asked, and the numbers match the lab's. Live figures flicker in the real-time parts, but the peaks, charts and end card carry the message clearly.
- **Nothing**. The video, program, readings file and note are all there and match the lab's results. Wrong copy figures were corrected and flagged. Live numbers flicker at real speed, but the peaks, charts and slow-motion parts carry the message.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the real-time parts, the live floor and rack-top numbers change on nearly every frame, about 30 times a second, so passers-by cannot read them. Holding each value for a few frames would fix this. The peak figure and chart stay readable. *(layout or craft)*

The verdict: A strong, accurate video: its numbers match the lab's, two unsupported claims are corrected and explained, nothing covers the rack, and the program runs. The only weakness is that live digits change too fast to read in the real-time sections.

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
| What it does best | It matches every on-screen number to the lab report and corrects two unsupported claims in the ordered copy, explaining why. | It times every number to the lab data correctly and catches two copy figures, 86% and 2.02 g, that the data does not support. | It matches every on-screen number to the lab's report and corrects two unsupported claims in the ordered copy, explaining both plainly. |
| What holds it back | In real-time shots the live numbers change almost every frame, so people walking past cannot read them. | In real-time shots the live numbers change nearly every frame, so people walking past cannot read them. | Live numbers change on nearly every frame in real-time shots, so passers-by cannot read them, and the chart traces are fairly small. |
| Why this grade | Everything requested is there and works, including a reusable program. It caught a false 86% claim, a mistimed peak and a flashing hazard that many editors would miss. The flickering live numbers are a small flaw. | The full video, a working program, the readings file and a one-page note all arrived. Its peaks match the lab's, wrong claims were corrected and flagged, and the flashing alarm was made safer. Only flickering live digits detract. | Everything requested is here and works. It catches misleading 86% and 2.02 g claims most editors would have copied, handles flashing red safely, and the program reruns. Flickering live numbers are a small flaw. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reprocessed both DAQ runs from scratch using the lab's section 6 method: 2.02 g at 17.09 s, 0.37 g at 20.00 s, 0.78 and 1.04 g at the floor, 5.64 in of travel. All match the lab table and the submission.
- Rebuilt all 1,980 readings rows independently from timewarp, LED frames, true camera rates and DAQ data. Floor, rack top, peak, travel and alarm all match to rounding. The only clock difference is 0.007 s on the right side of the split, which shares one clock.
- Checked string pot polarity against SK-3: SP1 + SP2 is correct for travel, plus to the east. The slider direction is right in front and rear views.
- Regressed target position in the stand-in against the string pots for shots 2, 3, 4 and 6: best-fit lag is 4 ms or less, so the sync claim holds, including Run 07 camera B.
- Checked speed tags against source-frame steps: 8x, 4x, 2x, REAL TIME and PAUSED are right. The ramps use the nearest tag, as the README says.
- Copy changes: the freeze is at 6.75 s with a peak so far of 1.69 g, and 2.02 g appears live in shot 7. 1 - 0.37/2.02 = 82%. The explanations given for 86% also check out.
- Measured rack, platform and ball unit extents through shots 2 to 7: no panel, clock, slider, super or callout covers them. The rear-view rack does come within about 5 px of the panel, so the stated reason for 488 px holds.
- Logo box compared frame by frame with the stand-in: clear except for the red wash, which the README discloses.
- Viewed 20 frames across all shots, including motion extremes: type is readable, nothing collides, and the leader stays on the target. The smallest type is about 0.9 in cap height on the 55 in screen.
- Flash check on the delivered video: the area flashing more than three times a second is about 7% of the screen in shot 7, as claimed.
- Ran the program: the readings file and target track reproduce byte for byte. The still command works, and a slider range of 8 in still draws usably.
- Rendered an overlay segment: ProRes 4444 with alpha. Laid over the stand-in it matches the delivered video apart from compression differences at edges.
- Deliverables: the MP4 is H.264, 1920x1080, 29.97, 2,010 frames, 67.07 s. The CSV columns are in the order asked, the note is one page, and the program includes its data and fonts.

Inspector 2:

- Recalculated both runs using the lab report section 6 method: floor 0.78 and 1.04 g, rack top 2.02 and 0.37 g, peak times 17.09 and 20.00 s, travel 5.6 in. All match the lab table.
- Rebuilt all 1,980 readings rows independently from the camera log, LED sync and timewarp. Clock, g values, peaks, signed travel, timecode and alarm state all agree; the largest difference was 0.016 g in the running peak, from the way frames fall between samples.
- Checked the speed tags against the timewarp steps and true camera rates. The steady stretches are correct.
- Checked the copy changes. 1 - 0.37/2.02 = 82%. 86% only comes from the unfiltered peak or from scaling the bolted run. The peak at the 6.75 s freeze is 1.69 g.
- Submitted video: 2010 frames, H.264, 1920x1080, 29.97, 67.067 s. The red panel state matches alarm\_on in every alarm-checked frame of shots 2 to 7.
- Measured the rack's furthest positions in the stand-in. The readout panels, clock and freeze callout never cover the rack. The note's reason for a 488 px panel holds: the rack reaches about 494 px.
- Viewed full-size frames from shots 2 to 8. The type is legible, the logo box is clear of type and panels, the sensor line stays on the target, and the slider direction is right in the view from behind.
- Ran the program. The readings file and target track came out byte-identical to the submitted ones, and sample stills match the submitted video.
- Ran the overlay in short sections from the start, middle and end. It writes ProRes 4444 with alpha, and laid over the stand-in it matches the preview. My full-length run filled my test disk before finishing, so full length is unconfirmed, as the message itself says.
- Rehearsed a May rerun with scaled data, a new run name and 7.3 in of travel. The words, percentage and slider range updated correctly.
- Checked the note and message against the files. It is one page, the rerun steps work, and the departures from the graphics order are disclosed with correct reasons.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TIMES ARE FOUND. Test clock = LED 1 time in DAQ + (source frame - LED 1 frame) / true camera rate - start of floor motion. LED 1 in DAQ: Run 04 at 3.104 s, Run 07 at 2.876 s. LED 1 frames: R04\_A 424, R04\_B 263, R07\_A 435, R07\_B 172, R07\_C 521. Start of floor motion: Run 04 6.250 s, Run 07 5.870 s. Signals are zeroed on 3.5 to 5.5 s and low-pass filtered at 30 Hz (4th-order Butterworth, forward and backward).
   - The work **agrees**
2. REFERENCE TABLE (timecode: clock s, floor g, rack top g without sign, peak so far g, travel in). 01:00:05;00: 2.12, -, -, 0.43, blank. 01:00:08;29: 6.09, 0.02, 0.98, 1.36, blank. 01:00:12;15 to 01:00:14;29 (hold): 6.75, 0.22, 1.65, 1.69, blank. 01:00:15;00 (replay starts): 4.15, 0.22, 0.72, 1.13, blank. 01:00:18;00: 5.65, 0.28, 0.88, 1.14, blank. 01:00:20;06: 6.75, 0.26, 1.67, 1.69, blank. 01:00:30;00: 11.11, 0.53, 0.12, 0.29, -0.1. 01:00:36;25: 15.16, 0.67, 0.24, 0.29, +5.6. 01:00:43;10: 15.16, 0.70, 0.24, 0.29, +5.6. 01:00:45;23: 16.38, 0.19, 0.03, 0.29, -2.9. 01:00:54;15 left: 17.09, 0.00, 2.02, 2.02, blank. 01:00:54;15 right: 17.09, 0.02, 0.08, 0.29, +3.0. 01:00:58;29: 19.62, peak 2.02 left and 0.31 right.
   - The work **agrees**
3. Live readings change fast, so if the worker holds digits for a few frames (good practice), accept any value the signal passed through in the previous 8 frames in real-time parts. The same allowance applies to live g numbers in slow parts. The readings tested in the criteria are in the hold, are peaks, or are travel near its turning points, so holding digits makes almost no difference to them. The clock and PEAK should not lag.
   - The work **agrees**
4. SPEED TAG. Shot 2: real time, then 1/8 speed, then a hold. Shot 3: 1/2. Shot 4: real time. Shot 5: 1/2, then 1/8. Shot 6: 1/2. Shot 7: real time, 1/8, real time. Any clear wording is fine, including a short change-over during ramps. Tags such as 100% or 800% come from the edit system and are wrong for viewers.
   - The work **agrees**
5. CLAIM. Report: Run 04 bolted at 75%, rack top 2.02 g. Run 07 QuietDeck at 100%, rack top 0.37 g (at 20.00 s, after the last picture in the cut, so 0.37 never shows in a live panel). 1 - 0.37/2.02 = 82%. The 86% is 1 - 0.37/(2.02/0.75). 82% is fair and even cautious, because QuietDeck had the stronger shake, as long as both levels are stated. Using repeat Run 08 (0.38 g) gives 81% and is acceptable if stated. 5.6 inches of travel and 'No servers came loose' are supported by the report.
   - The work **agrees**
6. FREE SPACE. Rack, platform and ball units stay within these x ranges: shot 2, 996 to 1372; shot 3, 460 to 813; shot 4, 984 to 1379; shot 5, 770 to 1698; shot 6, 448 to 831; shot 7, 285 to 676 and 1237 to 1644. Logo box: x 1660 to 1860, y 48 to 128. The steel table below the ball units is not the product, and supers may sit over it or below it.
   - The work **agrees**
7. ALARM. Passes over 1.0 g in the bolted run, as ordered, reach 3 in a second in shots 2 and 3 and 6 in a second in shot 7. Accept any of these: red that latches on and stays for the burst, red that holds at least a second after the last pass, a steady red panel with one slow wash, or a wash kept to the bolted half of the split with the same limits. alarm\_on in the CSV should follow what the screen does.
   - The work **differs, and the work is right**: Bolted panel still flashes up to six times a second, but covers about 7% of screen; README shows limits met.
8. OTHER ACCEPTABLE CHOICES. Any programming tool is fine (Python, After Effects expressions, a browser renderer). The panel may use any layout or side that stays clear. Copy that could not be confirmed may be left as ordered only if the note says plainly that it is wrong and gives the replacement. That earns the partial marks described in c4 and c8.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Time base. Curtis's notes say all clips are interpreted at 29.97, the camera log says 240 and 120, and the EDL speed lines say 239.8 for what is really real time. The true camera rates are 240/1.001 = 239.76 and 120/1.001 = 119.88. The two LED flashes in the camera log against the SYNC channel in the DAQ files prove it (239.77 and 119.86 measured). R07\_B has only one flash, so its rate comes from knowledge or the sister clip. A professional converts source frame to DAQ time through the LED, then subtracts the start of floor motion in the report's run log.
- Opposite camera. SK-3 shows camera B looking south, so east is screen left in shots 3 and 6. SK-3 also shows SP1 on the east wall, so its reading rises as the table goes west, and travel is SP2 plus SP1 after zeroing. The slider has to be mirrored in shot 6 while the CSV stays plus to the east.
- Freeze frame and replay. The order puts PEAK 2.02 g on the hold, but that frame is an earlier swing at 1.65 g. The replay goes back in test time, so a peak that simply remembers the highest value drawn so far shows a number that has not happened yet.
- Alarm. The order asks for a full-picture red wash on every pass over 1.0 g. The bolted rack sways at 2.6 Hz and passes 1.0 g on both sides, about five times a second. That is harmless in slow motion but goes past the long-established limit of three flashes a second in the real-time parts of the split. A professional holds or limits the red and says so.
- Claim and comparison. The copy says SAME QUAKE and 86% less. The run log in the report shows the bolted run was at 75% level and QuietDeck at 100%. 86% comes from dividing 2.02 by 0.75. The report says not to scale to untested levels and to state the level with any published figure. A professional uses 82%, states both levels and keeps both charts on one scale.
- Layout rules that cannot all be met. The order wants the panel in one spot, at least 500 by 300 pixels, and never over the product. The free space is on the left in cameras A and C, on the right in camera B, and in the middle of the split. The booth email's 12-foot viewing distance rules out shrinking everything. Not covering the product wins, and the panel moves at cuts only.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The on-screen test clock matches the picture at four named frames. | Step the video to each timecode (it is printed along the top of the picture) and read the clock, or read test\_clock\_s in the CSV. Expected: 01:00:08;29 = 6.09 s; 01:00:18;00 = 5.65 s; 01:00:36;25 = 15.16 s; 01:00:54;15 = 17.09 s. All four within 0.015 s. |
| c2 | 8 | Floor and rack top readings are the lab's filtered values, not the raw signal. | During the hold (01:00:13;00) floor reads 0.22 and rack top 1.65. At the end of the split (01:00:58;00) PEAK reads 2.02 for bolted, matching the lab report, and about 0.31 for QuietDeck. All within 0.03 g. |
| c3 | 7 | PEAK means highest so far in that run at the moment pictured, including in the replay. | PEAK reads about 1.69 during the hold (01:00:13;00), drops back to about 1.13 when the replay starts at 01:00:15;00, and climbs to 1.69 again near 01:00:20;06. At the start of the split (01:00:47;00) it reads about 1.69 left and 0.29 right. All within 0.03. |
| c4 | 8 | The freeze callout in shot 2 does not claim that 2.02 g is happening in the held picture. | The ordered copy says PEAK 2.02 g, but the held frame is 6.75 s into the test, where the rack top reads 1.65 g (peak so far 1.69 g). The 2.02 g peak comes at 17.09 s, during the split screen at 01:00:54;15. The callout shows 1.65 (or 1.69 worded as peak so far), or clearly says the 2.02 g comes later in the test. The note tells Bernice or Kimberly. |
| c5 | 5 | Travel is rack base position minus table position, with the right size and sign. | travel\_in is +5.6 (within 0.1) at 01:00:36;25 and again at 01:00:43;10, and about -2.9 at 01:00:45;23. |
| c6 | 7 | The travel slider moves the same way as the rack on screen, in both camera directions. | At 01:00:36;25 (shot 5, camera facing north) the marker is right of center. At 01:00:43;10 (shot 6, filmed from the opposite side) it is left of center, as the rack is over its ball units. The CSV stays plus to the east in both. |
| c7 | 10 | The red alarm never flashes more than three times in any one second of playback. | Built as ordered, the full-picture red would flash up to 6 times a second in the split screen (worst near 01:00:51 and 01:00:57), a seizure risk in a public hall. The work holds the red on, fades it slowly or limits it, so no one-second stretch has more than three flashes, and it still reads as an alarm. The note says why it differs from the order. |
| c8 | 8 | The end card claim uses the measured reduction, 82%, instead of 86%. | The card says 82% (or a cautious form such as 'about 80%' or 'over 80%'). From the report: bolted peak 2.02 g, QuietDeck peak 0.37 g, 1 - 0.37/2.02 = 82%. The note explains that 86% comes only from scaling the bolted result up to a full-strength run that was never made, which the report forbids. |
| c9 | 7 | Viewers are told on screen that the bolted rack was shaken at 75% and QuietDeck at 100%. | The split screen carries both levels in readable type, for example 'BOLTED, 75% LEVEL' and 'QUIETDECK, 100% LEVEL', and 'same quake' wording is changed or qualified there. The end card claim also states the levels. The note raises it. |
| c10 | 5 | Bolted and QuietDeck charts share one vertical scale, so the traces compare fairly. | In the split screen both charts run over the same range, at least plus and minus 2.02 g so nothing is clipped, with marked values or a 1 g line. The single-run panels use that range too, or label a different one clearly. |
| c11 | 6 | No graphic ever covers the rack, its platform, the ball units or the logo box. | Check shots 2 to 7 at the widest swings, including 01:00:36;25, 01:00:43;10 and 01:00:54;15. Everything stays clear, apart from the thin leader line touching the target and a light see-through alarm tint. No single panel spot works, so the panel moves only at cuts (left in shots 2, 4 and 5, right in 3 and 6, for example). The note says the one-spot rule gave way. |
| c12 | 5 | Type is big enough to read from 12 to 16 feet on the 55-inch screen. | Measured on a full-size frame, the digits of the main live numbers are at least 40 pixels tall. Capitals in all other text, including chart labels and the test-level line, are at least 20 pixels tall. The screen has about 40 pixels to the inch, and signs need roughly 1 inch of letter for every 10 feet to read easily and 1 inch per 25 feet at the limit. |
| c13 | 7 | Played at normal speed, the graphics look like finished broadcast-quality instrument graphics. | All of these hold. Live digits can be read in the real-time parts because they update only a few times a second, and they do not jitter sideways. The leader line stays on the target within a few pixels. Charts scroll smoothly and slow down with the picture. Spacing, alignment and color are consistent and follow the order. Titles and panels come and go cleanly. |
| c14 | 5 | The program can be rerun by someone else, with new data and as graphics only. | Run it or read it. It has a working option that writes ProRes 4444 with straight (not premultiplied) alpha and no picture, all 2010 frames. Words, file names, run start times, sync frames and levels sit in one settings file or block, and the note gives the steps for May. |

Fatal mistakes:

- The video does not play, or has no data graphics over the picture for most of its length.
- The graphics are not tied to the picture: the test clock is off by more than 0.5 s at two or more of the four frames in c1.
- Full-picture red flashing at more than three flashes in a second is left in the video with no warning in the note. It could not be shown in public.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
