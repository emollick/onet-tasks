# Animate the VF-120 filler-capper machine cycle

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Special Effects Artists and Animators](../README.md) › everyday assignment for O\*NET task 6883

> **O\*NET task:** Create two-dimensional and three-dimensional images depicting objects in motion or illustrating a process, using computer animation or modeling programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a 24-second looping 2D animation of a bottle filling and capping machine from its drawing and timing chart, plus a matching still and working files. |
|:---|:---|
| Employer (invented) | Harrow & Stark Packaging Machinery, Inc., Manchester, NH |
| To hand over | Looping MP4 animation, 4K PNG still and ZIP of working files |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 27) |
| Left for a person after the AI | **1 hour 50 minutes**, so 91.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 1 hour 40 minutes, 1 hour 50 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HARROW & STARK PACKAGING MACHINERY, INC.**  
> **MEMO**
>
> **To:** Tamika Franklin, Technical Animator  
> **From:** Lorraine Stewart, Product Marketing (lstewart@harrowstark.com)  
> **Cc:** Hassan Ivanova, Tuan Marquez  
> **Date:** Monday, May 11, 2026  
> **Re:** VF-120 cycle loop
>
> Tamika,
>
> I need the VF-120 cycle animation for the June 10 open house. It will loop on the monitor beside the machine, then go on the product page and the reps' laptops. Customers can't see the tooling work at full speed with the guards shut, so this has to show them.
>
> **What I want**
>
> - A flat 2D animation, straight on, built from the front elevation. Camera locked, S1 through S7 all in frame.
> - Four machine cycles at half speed, 24 seconds, looping cleanly. No sound.
> - Every station working in every cycle, as on Hassan's timing chart. Customers will be standing next to the real machine, so the motion has to match it.
> - One callout per cycle, from the approved text.
> - House style throughout. If you need room for type, crop the top beam and the conveyor bed.
>
> **Also**
>
> - One still for the data sheet, taken at 220 degrees in the cycle, when both nozzles are filling and the chuck is turning. Keep the title, station labels, guard line and logo. Leave off the callout and the speed line.
> - Your working files. Tuan starts the 240 mL version next month and will build it from yours.
>
> **Hand over by Friday, May 22**
>
> 1. The loop, MP4
> 2. The still, PNG
> 3. Working files, ZIP
>
> Name them per the style guide, v01.
>
> **Attached:** front elevation (DXF and PDF), timing chart, bottle and cap drawing, on-screen text, style guide, logo (SVG and PNG).
>
> Lorraine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HS\_logo\_color.png](inputs/HS_logo_color.png) · picture, 57 KB
- [HS\_logo\_color.svg](inputs/HS_logo_color.svg) · drawing (SVG), 10 KB
- [HS\_motion-style-guide\_2026.pdf](inputs/HS_motion-style-guide_2026.pdf) · PDF, 122 KB
- [VF120-GA-014\_front-elevation\_revC.dxf](inputs/VF120-GA-014_front-elevation_revC.dxf) · CAD drawing (DXF), 87 KB
- [VF120-GA-014\_front-elevation\_revC.pdf](inputs/VF120-GA-014_front-elevation_revC.pdf) · PDF, 265 KB
- [VF120-PK-031\_bottle-and-cap\_revB.pdf](inputs/VF120-PK-031_bottle-and-cap_revB.pdf) · PDF, 42 KB
- [VF120-TC-006\_timing-chart\_revD.xlsx](inputs/VF120-TC-006_timing-chart_revD.xlsx) · Excel workbook, 12 KB
- [VF120\_on-screen-text\_v3.docx](inputs/VF120_on-screen-text_v3.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VF120\_cycle\_1080p30\_v01.mp4](output/VF120_cycle_1080p30_v01.mp4) · film, 4.7 MB
- [VF120\_cycle\_still\_v01.png](output/VF120_cycle_still_v01.png) · picture, 158 KB
- [VF120\_cycle\_working\_v01.zip](output/VF120_cycle_working_v01.zip) · ZIP archive, 964 KB

VF120\_cycle\_still\_v01.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VF120_cycle_still_v01.png, page 1" width="420"></a>

Covering note. The graders had it too.

> Lorraine,
>
> The VF-120 loop, the data sheet still and the working files are ready.
>
> - **Loop:** 24 seconds, four cycles at half speed, 1920 x 1080 at 30 fps, no sound, 5 MB. Every station works in every cycle, with one approved callout per cycle. The last frame runs straight into the first.
> - **Still:** taken at 220 degrees and rendered fresh at 3840 x 2160. Both nozzles are filling and the chuck is turning.
> - **Working files:** start with `README.txt`.
>
> The motion is calculated directly from Hassan's chart (Rev D) and the front elevation (Rev C). I measured the carriers, nozzles, cap head, chuck and liquid levels in the finished video, and they follow the chart. The chart, elevation and bottle drawing agree with each other.
>
> **Choices I made that you may notice**
> - **Beam and conveyor bed:** both are cropped to thin strips. I also cut the beam off just past the S6 chuck, so the callouts sit on clear background. On the real machine it continues over S7.
> - **Caps:** they have 12 grooves instead of 60. At 60, the turning cap would flicker on video and could seem to spin backward.
> - **Chuck grip pads:** I drew these bolder than on the elevation, so the clockwise turn is easy to see.
> - **Still framing:** the machine is centered in the still. In the loop it sits left of center to leave room for the callouts.
> - **Type:** it is set in Liberation Sans, the Arial-metric substitute the style guide allows.
>
> **For Tuan**
> - The project is a set of Python scripts, not an After Effects file. He swaps in the 240 mL drawing and timing chart, edits one settings file and re-renders. A built-in check flags mismatches between them.
> - I tried this with a made-up larger bottle. It rendered, and the check caught the mismatched numbers.
> - If he prefers to animate by hand, the ZIP also has a layered SVG and a table of every part's position at every frame.
> - The 240 mL version will need newly approved callout text, because the current wording quotes 120 mL figures.
>
> Before June 10, please have Hassan watch the loop once beside the running machine. I could only check it against his chart.
>
> Files are in output/:
> - VF120_cycle_1080p30_v01.mp4
> - VF120_cycle_still_v01.png
> - VF120_cycle_working_v01.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 50 minutes | 2 | 0 |
| Without it | 1 hour 45 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loop and still follow the timing chart, approved text and house style. The working files rebuild the still exactly and explain the 240 mL version. The faults sit only in an extra layered drawing that route doesn't need.
- **Nothing** (the middle answer). The loop and still follow the timing chart, approved wording and house style. The working files rebuild both exactly and explain the 240 mL version. The flawed layered drawing is only a side route for hand animation.
- **Nothing**. The loop and still match the timing chart, approved wording and house style. The working files rebuild the still exactly and are set up for the 240 mL version. The faults affect only an optional extra drawing.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 42 minutes**
  - Lengthen the cap head's rod by at least 70 mm in the export script, hide any excess at the top, re-export the drawing and check it at the lowest position. (12 minutes)
  - Rework the export so liquids, caps, fill streams and callouts each get their own correctly stacked layer, then re-export, test filling and capping, and correct the read-me. (1 hour 30 minutes)
- **1 hour 45 minutes** (counts)
  - Lengthen the cap head's rod in the script that makes the layered drawing, export it again, and check the rod stays joined at its lowest point and hidden when raised. (15 minutes)
  - Change the export script to put liquids, caps, fill streams and the four callouts on separate named layers, then re-export, test filling and capping, and correct the read-me. (1 hour 30 minutes)
- **1 hour 55 minutes**
  - Lengthen the cap head's rod in the script that exports the layered drawing, re-export, and check it stays joined at the lowest position with nothing showing above the carriage. (15 minutes)
  - Change the export so liquid, caps, fill streams and the four callouts each get their own movable layer, then re-export, test filling and capping, and update the read-me and ZIP. (1 hour 40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In the layered drawing supplied for hand animation, the cap head's rod is too short. Lowered to the bottle as the timing chart requires, it pulls out of its carriage and floats about 65 mm below. It should stay joined, as it does in the video. *(does not work)*
2. The read-me says every part has its own layer in the layered drawing. Liquid and caps are merged into the bottle carriers, and the fill streams and callouts are missing, so filling and capping cannot be animated from it without separating or redrawing artwork. *(fact or figure)*

The verdict: The loop and still are accurate and ready to use: motion, fill levels, wording and house style match the supplied documents. The scripts also work, but the layered drawing for hand animation has a rod that detaches and lacks the separate parts promised.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | about the same | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The loop's motion is driven directly from the engineering timing chart, so every station moves as the real machine does, in clean house style. | Every station's motion is driven straight from engineering's timing chart, so the loop matches the real machine and repeats without a jump. | Every station moves exactly as the engineering timing chart says, in a clean loop with the approved text and house style. |
| What holds it back | The layered drawing for hand animation has a too-short cap-head rod and merged liquid and caps, so a colleague must repair it or use the scripts. | The layered drawing for hand animation has a too-short cap-head rod and merged liquid and caps, so Tuan must use Python or redraw. | The layered drawing for hand animation has a short cap-head rod and merged liquid and caps, so the next animator must repair it or use Python. |
| Why this grade | The video and still can be used as delivered: timing, fill levels, wording and style match the source documents. The faults sit in a secondary working file, and the main, well-explained source rebuilds everything correctly. | The video and still can be used as delivered: correct motion, approved wording, house style. The scripts run and can be adapted for the next bottle size, but the hand-animation drawing is flawed and its read-me overstates it. | The loop and still are accurate, on style and ready for the open house. The scripts can rebuild the next version, but the layered artwork is flawed and its read-me overstates it, which will cost a colleague time. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loop and still follow the timing chart, approved wording and house style. The working files run and rebuild the picture. The flaws affect only a backup drawing and one extra check, so nothing needs fixing first.
- **Nothing** (the middle answer). The loop and still match the timing chart, approved text and house style, and the loop closes cleanly. The working files run and can be adapted. The gaps in the spare layered drawing and checker don't stop anyone.
- **Nothing**. The loop and still match the timing chart, approved wording and house style, and the working files run and rebuild the still. The faults touch only a fallback drawing and one automatic check; a wrong pick height would show on screen.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**
  - Change the layer export so liquid, bottles, caps, track caps and all four callouts are separate layers, add liquid for the filling bottle, then re-export, check and correct the README. (75 minutes)
  - Add checks comparing pick height, cap-feed distance and placing height with the drawing, then enter wrong values on purpose to prove each one is flagged. (25 minutes)
- **1 hour 50 minutes** (counts)
  - Change the export script so liquid, bottle caps, each track cap and all four callouts get separate layers, add liquid to the filling bottle, then re-export, test and correct the README. (80 minutes)
  - Add checks comparing pick and place heights and cap-feed distance with the drawing, confirm deliberately wrong values get flagged, then update the README wording and repack the ZIP. (30 minutes)
- **1 hour 55 minutes**
  - Change the layer export so liquids (including the bottle being filled), every cap and all four callouts get separate named layers, then re-export, test in a drawing program and correct the README. (1 hour 30 minutes)
  - Add checks comparing pick height and cap-feed distance with the drawing, prove each fails on deliberately wrong numbers, then update the README's check description and repack the ZIP. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The README says the layered drawing has every part on its own layer. Liquid and bottle caps are merged into the carriers, track caps share one layer, the bottle being filled has no liquid, and callouts are missing. Hand animation would need redrawing. *(does not work)*
2. The built-in check is said to flag pick positions that don't match the drawing, but it tests only the sideways position. A wrong pick height or cap-feed distance passes as OK, so Tuan could miss an error in the 240 mL version. *(does not work)*

The verdict: The loop and still are accurate and ready to use: motion, fill levels, wording and house style match the chart and brief. The working files overpromise: the layered drawing isn't fully separated, and the built-in check misses some mismatches.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every station moves as the engineer's timing chart says, in all four cycles, with a clean loop and the approved wording. | Every station moves as the engineering chart says, with correct liquid levels, cap handling and chuck turn, in a clean, seamless 24-second loop. | The loop follows the engineering timing chart at every station, loops cleanly, and uses the approved text and house style throughout. |
| What holds it back | The working files are Python scripts, and the layered drawing and built-in check do less for Tuan than the notes claim. | The working files are Python scripts with an incompletely layered drawing and a check that misses some errors, making Tuan's 240 mL job harder. | Working files are Python scripts with an incompletely layered drawing and an overstated check, which makes Tuan's 240 mL version harder to build. |
| Why this grade | The loop and still are ready for the open house, true to the machine and in house style. Most animators would be less exact on timing. The flaws sit in the handover files for next month's version. | The loop and still can go on show as they are: motion matches the machine, wording is exact and house style is followed. The faults sit in the working files, which remain usable but are oversold in places. | The video and still can be used as delivered, and their motion matches the real machine more closely than most hand-animated versions would. The faults are confined to the working files, which remain usable with some care. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- MP4 spec: H.264 High, yuv420p, 1920x1080, 30 fps, 720 frames, 24.000 s, Rec. 709 tagged, no audio, 4.9 MB. Passes the style guide.
- Motion: I wrote the chart's CYC and CV laws separately and measured carrier edge, nozzle 1 and chuck height in 60 video frames of one cycle. All were within about 1 px of the chart.
- Fill: levels of 96 mL and 120 mL, the 4 mm tip gap, and valve open and close at 150/290 and 150/230 degrees all agree with the chart, the bottle drawing and the 45.2 mm bore.
- Capping: vacuum pick at 40, release at 190, track advance 90-150, and the 5.3 mm follow-down over 1.25 turns are right. The front face moves right to left, which is clockwise from above.
- Loop: frame 719 to frame 0 is a normal one-frame step with no jump or repeated frame. Callouts fade over 10 frames and are gone by the last frame of each cycle.
- Text: title, station labels, speed line, guard line and all four callouts match the approved v3 wording. S4 is unlabeled as instructed.
- Still: 3840x2160, sRGB tagged. Re-rendering with --still gives a pixel-identical file. It shows 220 degrees, with no callout or speed line.
- Working files: installed the pinned packages on Python 3.13. --check, --frame, --still and export\_layers.py all run, and the layers files regenerate identically.
- Linked inputs in the ZIP are byte-identical to the files in inputs/.
- Built-in check: I fed it altered charts and settings. It caught wrong bore, seated cap height, pick X, place Z and fill volume. It missed a wrong pick height and a wrong cap-feed stroke.
- Layered SVG: rendered it and listed its layers. It matches the loop at 0 degrees but has no callout art, and several moving parts share a layer.

Inspector 2:

- Read the brief, style guide, on-screen text, DXF, timing chart and bottle drawing. The chart, bar chart, elevation and bottle figures agree with each other (liquid 59.8 and 74.8 mm above the inside bottom, tips 4 mm above the liquid).
- MP4 specification: H.264 High, yuv420p, 1920 x 1080, 30 fps, 720 frames, 24.0 s, Rec. 709 tagged, no audio, 4.9 MB. All pass.
- Traced the motion code row by row against timing chart Rev D (CYC and CV laws, valve windows, vacuum on at 40 and off at 190, 1.25 turns clockwise from above). It is correct.
- Re-rendered all 720 frames from the working files and compared them with the delivered MP4. They match apart from small compression differences at edges.
- Loop join: the last frame leads into the first with no jump and no repeated frame. Callouts fade over 10 frames and are gone by the last frame of each cycle.
- Wording of the title, labels, speed line, guard line and four callouts matches approved text v3. S4 is left unlabeled.
- Still: 3840 x 2160 sRGB PNG at 220 degrees, with no callout or speed line. It is pixel-identical to a fresh render from the working files.
- Working files: requirements install on Python 3.13. --check, --still, --video and export\_layers.py all run, and the video renders in 26 s.
- Opened the layered SVG in Inkscape and listed the contents of every layer. Liquid, bottle caps and callouts are not on layers of their own.
- Put a deliberate 20 mm error in the cap pick height in a copy of the timing chart. --check still reported every line OK.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Length: 20 cycles/min is 3.000 s per cycle; at half speed that is 6 s, or 180 frames at 30 fps (2 degrees per frame). Four cycles are 720 frames, 24.0 s. The frame after the last (720) would equal frame 0, so it is not rendered.
   - The work **agrees**
2. Index: all pucks, bottles and chain move 80 mm left to right with a cycloidal ease over 0-110 degrees (frames 0-55 of each cycle), then stand still to frame 180. New empty bottles enter from the left and capped ones leave at the right.
   - The work **agrees**
3. Fill: at S2 the liquid rises at a constant rate from empty to 96 mL (59.8 mm above the inside bottom) over 150-290 degrees, frames 75-145. At S3 it rises from 96 to 120 mL (74.8 mm) over 150-230 degrees, frames 75-115. Bore 45.2 mm gives 1,604.6 sq mm. Each nozzle tip stays 4 mm above the surface, rising Z16 to Z75.8 and Z75.8 to Z90.8.
   - The work **agrees**
4. Bottle states left to right after each index: empty at S1, filling at S2, topping off at S3, full and uncapped at S4, cap placed loose at S5, tightened at S6, capped at S7. No bottle changes level or gains a cap anywhere else.
   - The work **agrees**
5. Cap pick and place: vacuum on at 40 degrees (frame 20) at X360, lift, traverse to X400 over 80-130, lower to Z109.3 by 180 (frame 90), release at 190 (frame 95), then return empty. The cap row advances 30 mm over 90-150 degrees (frames 45-75).
   - The work **agrees**
6. Tightening: chuck turns 450 degrees (1.25 turns) over 170-270 degrees, frames 85-135, while cap and chuck drop 5.3 mm together (cap top Z127.3 to Z122.0). Clockwise from above means the knurls on the near face move right to left in the front view.
   - The work **agrees**
7. Still at 220 degrees (frame 110 of a cycle), 3840 x 2160: S2 holds 48 mL (29.9 mm deep, tip Z45.9); S3 holds 117 mL (72.9 mm deep, tip Z88.9); cap head empty and rising at X400 (Z168.7 reference, vacuum face Z186.7) above a loose cap; chuck halfway through its turn (225 degrees, face Z124.7). No callout or speed line; title, station labels, guard line and logo stay.
   - The work **agrees**
8. Callouts: Index in frames 0-179, Bottom-up fill 180-359, Cap placed 360-539, Cap tightened 540-719, each with 10-frame fades inside its own cycle and wording exactly as approved. Title, speed line, guard line, six station labels (S4 unlabeled) and logo are on throughout.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
