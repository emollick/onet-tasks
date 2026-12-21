# Build the weekly River Minute animated graphics

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Film and Video Editors](../README.md) › everyday assignment for O\*NET task 4059

> **O\*NET task:** Program computerized graphic effects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Program a one-minute animated graphics segment on river levels, barge rates and tow sizes, timed to a recorded narration, for a weekly farm TV show. |
|:---|:---|
| Employer (invented) | Meramec Farm Video, St. Louis, MO |
| To hand over | Finished MP4 graphics segment and reusable project files |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty McCoy <betty@meramecfarmvideo.com>  
> **To:** Terry Lockhart <terry@meramecfarmvideo.com>  
> **Date:** Wednesday, October 14, 2026, 4:20 PM  
> **Subject:** FW: River Minute 641, figures are final
>
> Terry,
>
> Jerry's figures are final and his read is locked. Please build the River Minute graphics for show 641. It is the first one in Isabella's new look, so build it from her style sheet and not from the old template.
>
> I need two files by 3 p.m. tomorrow:
>
> 1. **river_minute_641.mp4.** The whole segment, full frame, 1920 x 1080, 29.97p, H.264 at high quality, no audio track. Exactly 1,800 frames, first frame at 00:00:00:00. It drops in over Jerry's track at the head of the segment and I will not be sliding anything.
> 2. **river_minute_641_project.zip.** The project or code you built it from, with everything it needs to render. Mason does 642 next Wednesday. He should be able to change the figures, dates and cue times in one place and render again. Put a short note in the zip telling him how.
>
> Follow the script for what appears in each scene, the Cues sheet for when each number lands, and the style sheet for everything else. Layout inside those rules is yours.
>
> Betty
>
> ---------- Forwarded message ----------  
> **From:** Jerry Larson <jerry@meramecfarmvideo.com>  
> **Date:** Wednesday, October 14, 2026, 3:52 PM  
> **Subject:** River Minute 641, figures are final
>
> Betty,
>
> Workbook attached. I checked every figure against what I read. Three things for whoever builds it:
>
> - The gauge is below zero. That does not mean the river is empty, and I get mail when it looks that way.
> - The rate is a percent of tariff. 815% is the rate, not an increase. The increase is 125 points. Please do not turn it into a percent.
> - It is *about* 98 cents a bushel, and that is for soybeans only.
>
> Jerry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [641\_river\_minute\_data.xlsx](inputs/641_river_minute_data.xlsx) · Excel workbook, 15 KB
- [641\_river\_minute\_script.docx](inputs/641_river_minute_script.docx) · Word document, 38 KB
- [Lato-Black.ttf](inputs/Lato-Black.ttf) · TTF file, 600 KB
- [Lato-Bold.ttf](inputs/Lato-Bold.ttf) · TTF file, 642 KB
- [grw\_logo\_reversed.png](inputs/grw_logo_reversed.png) · picture, 84 KB
- [river\_minute\_style\_sheet.pdf](inputs/river_minute_style_sheet.pdf) · PDF, 162 KB
- [tow\_parts.svg](inputs/tow_parts.svg) · drawing (SVG), 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [river\_minute\_641.mp4](output/river_minute_641.mp4) · film, 13.8 MB
- [river\_minute\_641\_project.zip](output/river_minute_641_project.zip) · ZIP archive, 760 KB

Covering note. The graders had it too.

> Betty,
>
> The River Minute graphics for 641 are done: the finished segment and the project Mason will need for 642.
>
> **The video**
> - It is 1920 x 1080, 29.97p, H.264, with exactly 1,800 frames and no audio. The first frame is at 00:00:00:00. It also carries a small non-drop timecode track, which is not audio.
> - I checked it frame by frame. Every number reads its final value on its cue or no more than two frames early, and all type stays inside title safe.
> - I recalculated Jerry's figures from his sheets, and they all match the Cues sheet.
>
> **Jerry's three points**
> - **Gauge:** Zero is a labeled line across the middle of the chart. There is no fill and no river bottom, and the scale runs well below the record low.
> - **Rate:** The scale is labeled "percent of tariff." The increase reads "+125 points" and is never shown as a percent.
> - **Bushel cost:** It reads "About 98¢ a bushel," with "on soybeans" right under it.
>
> **Choices I made that you may want to look at**
> - In the rate scene, the three bar labels are up from the start. The bars and numbers land on cue, so the chart isn't blank while Jerry sets it up.
> - In the tow scene, normal is on the left and now is on the right. Both barges sit at the same water level, so you can see the lighter one riding higher.
> - "ft" and "tons" are set smaller than the numbers in the recap, so all three figures fit on one line at 160 pixels.
>
> **For Mason**
> - Everything he changes is in one workbook. I added a Show sheet to Jerry's file for the show number, week, scene times and headers; Jerry's own sheets are unchanged. For 642, Mason copies that sheet into Jerry's new file.
> - A check command lists every figure and cue before he renders, and flags anything that doesn't agree. `README.txt` has the steps.
> - I tested it with made-up 642 figures, including a falling rate and a rising river, and the charts rescaled.
> - He needs Python on his computer, plus one install command that uses the internet. I have only run it on Linux, so he should try it before Wednesday.
>
> Files are in output/:
> - river_minute_641.mp4
> - river_minute_641_project.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The video has the right length and format, and the figures, wording and cue times I checked match the script and workbook. The project runs, accepts new figures from one workbook, and has clear instructions for Mason.
- **Nothing** (counts). The video has the exact length and format asked for, every figure matches the workbook, and numbers land on cue. The project reads next week's figures and dates from one workbook, with clear instructions.
- **Nothing**. The video is the right length and format, its figures match Jerry's workbook, and numbers are set to land on his cues. The project re-rendered an identical file, and trial figures for next week worked from the one workbook.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The video is ready to use: every figure, label and source line matches the script, and each number lands on its cue. The project re-renders the same video and redraws the charts correctly when next week's figures are typed in. No mistakes were found.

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
| What it does best | Every figure lands on its cue with the right wording, and next week's version re-renders from one workbook with built-in checks. | Every figure is right and lands on its cue, and the whole segment re-renders from one workbook with clear instructions and a built-in check. | Every figure lands correctly on its cue, and next week's editor can change one workbook and re-render with charts rescaling themselves. |
| What holds it back | Some layouts are plain or tight: the tow scene sits mostly empty at first, then gets crowded, and Mason must use a command line. | The tow scene is packed tight once full, with small barge drawings, and the motion is plain rather than memorable. | The tow scene is plain and crowded, with small tow drawings at the top and a lot of empty space until late. |
| Why this grade | The video meets the exact technical spec, follows the script, cues and style sheet, and respects Jerry's three warnings. I changed the figures and it rescaled correctly. Most professionals would miss a rule or hand over a clumsier template. | The video is exactly 1,800 frames, matches the script, style sheet and cue times, and respects all three of Jerry's warnings. Next week's editor changes one spreadsheet and renders again. Few professionals would deliver both parts this cleanly overnight. | The video meets the technical spec, the numbers and wording match the script, and Jerry's three warnings are respected. I changed the workbook to mock next week's figures and the stills updated correctly. Few professionals deliver reuse this dependable. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The video has the right length and format, every figure matches, and the numbers I checked land on cue. The project re-renders cleanly. The only known fault is a few pixels on chart labels in some future weeks.
- **Nothing** (counts). The video matches the script, figures, cue times and required format, and can air as delivered. The project redrew its charts correctly with new test figures. Its one flaw is a few pixels of label drift in some future weeks.
- **Nothing**. The video has the right length and format, with correct figures landing on cue and Jerry's three cautions respected. The project's check and stills commands run. The only fault is a few pixels of margin in some future week.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the reusable project, wider chart scale labels in a later week, such as '1,000' or '−12 ft', run 6 to 8 pixels past the 96-pixel safe margin, and the check command gives no warning. This week's video is not affected. *(layout or craft)*

The verdict: The finished segment is ready to use: every figure is right, lands on its cue and follows the style sheet. The project re-renders cleanly with new figures; its only flaw is that unusually wide scale labels could slip slightly past the safe margin in a later week.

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
| What it does best | Every figure is right and lands on its cue, to the exact frame count, and next week's version runs from one workbook. | Every figure is correct and lands on its cue, and one workbook drives the whole video so next week's version is easy to make. | Every figure, label and cue lands as scripted, and all three of the host's warnings are handled correctly on screen. |
| What holds it back | The design is plain, with some crowded and some empty frames, and Mason must run command-line Python tested only on Linux. | Layout is plain and a bit tight in the gauge and tow scenes, and Mason must run Python from a command line. | The layout is plain and a little crowded in places, and Mason must run Python commands that were tested only on Linux. |
| Why this grade | The video can air as delivered: correct numbers, correct timing, and the presenter's three warnings respected. The reusable project works and checks itself. Most professionals would miss a style rule or leave a clumsier template. | The video can air as delivered: exact length, correct numbers, on time with the narration, and true to the style sheet. The reusable project checks itself and has clear instructions, which most editors would not manage overnight. | The video can air as delivered: exact length, correct numbers, on time with the voice and faithful to the style sheet. Next week's editor updates one workbook and gets a built-in check, which few professionals would supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Video spec: H.264 High, 1920x1080, 30000/1001 progressive, Rec. 709 video range, exactly 1,800 decoded frames, start at 0, no audio stream (a timecode track only, and the message says so). Passes.
- Recalculated the figures from Stage, Rate and Tow: −2.8, 4.6, down 7.4, −3.1 (Oct 11), −6.2, 815/690/560%, +125 points, \$32.52, 98¢, 35/25 barges, 70,000/40,000 tons, 43%. All match the Cues sheet and the screen.
- Compared all 1,800 frames one to the next: every number settles on or just before its cue frame, no move starts more than 18 frames ahead, and nothing shifts after landing. The last frame holds.
- Gauge line starts at frame 150 and reaches Oct 13 at frame 215. Dissolves start on each scene's In time and run 12 frames. Passes.
- Looked at settled and mid-move frames of all five scenes: wording, true minus signs, colors, type sizes, labels, source lines and bar order follow the script and style sheet. No overlaps.
- Measured the type and logo in the delivered video: everything is inside x 96 to 1824 and y 54 to 1026. Header and source baselines are right.
- Tow drawings: 7x5 and 5x5 at one scale using the supplied parts. Waterline to hull bottom measures 11.5 ft and 9.5 ft at scale, with dimension lines.
- Jerry's three notes are met: zero is labeled with no fill or river bottom, the increase is in points, and 'About' and 'on soybeans' are both kept.
- Project zip: the assets are identical to the inputs, Jerry's sheets are unchanged, and only the Show sheet was added. --check runs clean.
- Full render from the zip finished in about 31 seconds and gave 1,800 frames at the right rate. Sampled frames match the delivered video.
- Ran made-up 642 workbooks (rising river, falling rate, rate over 1,000%, \$1+ a bushel, different tow sizes, no change): figures, labels and charts rescaled correctly. Only a small margin slip on wide axis labels.

Inspector 2:

- Decoded the MP4: 1,800 frames, 1920x1080, 30000/1001, H.264 High, Rec. 709 video range, starts at 0, no audio stream. The non-drop timecode track is disclosed in the message.
- Recalculated every figure from the Stage, Rate and Tow sheets (−2.8, 4.6, 7.4, −3.1 on Oct 11, −6.2, 815, +125, 690, 560, \$32.52, 98¢, 70,000, 40,000, 43%). All match the Cues sheet, the script and the screen.
- Converted all 21 cue timecodes to frames and measured motion in the decoded video. Every number is final on its cue or a frame or so early, and none starts more than 20 frames ahead.
- Dissolves start on the In times (frames 135, 690, 1230, 1655). The gauge line starts at frame 150 and lands at 215. The last frame holds.
- Read full-size final frames from all five scenes: wording, true minus signs, source lines, headers, labels and colours match the style sheet. No overlaps or unreadable parts.
- Measured the ink bounds on the final frame of each scene: all type and logos sit inside title safe (x 96 to 1824). Headers and source lines start at x 96.
- Checked drawing geometry: bars start at zero on one scale, tows are 7x5 and 5x5 at one scale, and drafts are measured from waterline to hull bottom to scale.
- Jerry's five sheets in the project workbook are unchanged from the input file. Fonts, logo and SVG are byte-identical to the inputs.
- Ran the project from the zip on Linux: it rendered in about 36 s, and the result is identical to the submitted MP4 (infinite PSNR). Not tried on Windows or Mac.
- Built six made-up 642 workbooks (rate falling, flat, and up past 1,000%; river rising, near the record and below it; over \$1 a bushel). All ran, and stills of the gauge and rate scenes showed charts rescaled with correct labels and signs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Movie format: 1920x1080, 29.97p (30000/1001), H.264, no audio, exactly 1,800 frames (about 60.06 seconds of real time). Scenes start at frames 0, 135, 690, 1230 and 1655, each change a 12-frame dissolve starting there.
   - The work **agrees**
2. Gauge scene: 30 daily readings from 4.6 ft (Sept 14) to −2.8 ft (Oct 13), a drop of 7.4 ft; low so far −3.1 ft on Sunday Oct 11; record low −6.2 ft, January 1940. Final values land at frames 215 (−2.8), 360 (4.6), 426 (down 7.4), 496 (−3.1) and 590 (−6.2), within 3 frames.
   - The work **agrees**
3. Rate scene: bars from zero on one scale, left to right 560% (a year ago), 690% (last week), 815% (this week); change is +125 points (815 less 690). They land at frames 824 (815%), 920 (690% and +125) and 1024 (560%).
   - The work **agrees**
4. Dollar figures: 815% x \$3.99 = \$32.52 a ton (frame 1076); divided by 33.33 bushels a ton = about 98 cents a bushel on soybeans (frame 1136).
   - The work **agrees**
5. Tow scene: 35 barges (7 x 5) at frame 1284 and 25 (5 x 5) at 1328, same scale; draft 11 ft 6 in at 1402 and 9 ft 6 in at 1428; 35 x 2,000 = 70,000 tons at 1502; 25 x 1,600 = 40,000 tons at 1552; 1 − 40/70 = 43% less at 1590.
   - The work **agrees**
6. Recap: −2.8 ft at frame 1670, 815% of tariff at 1700, 40,000 tons per tow at 1732, all three held with the logo through frame 1799 and no fade out.
   - The work **agrees**
7. Style rules that can be seen in the frames: gauge zero line labeled '0 on the gauge' with no river bottom or fill; true minus signs; wheat only for this week/now and rust only for the record low; everything inside 96 px / 54 px title safe; exact source line in scenes 2, 3 and 4.
   - The work **agrees**
8. Project zip: figures, dates, source lines and cue times are read from the workbook or one control point, charts rescale when they change, and a short note tells Mason how to render show 642.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
