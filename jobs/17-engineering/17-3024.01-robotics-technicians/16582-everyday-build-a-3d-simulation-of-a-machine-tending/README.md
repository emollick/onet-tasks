# Build a 3D simulation of a machine-tending cell

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › everyday assignment for O\*NET task 16582

> **O\*NET task:** Develop three-dimensional simulations of automation systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a browser-playable 3D simulation of a robot tending three machining centers, plus a one-page timing chart answering the design review's questions on rate, waiting and reach. |
|:---|:---|
| Employer (invented) | Harmon-Leake Fluid Power, Jackson Valve Plant, Jackson, MS |
| To hand over | Self-contained HTML 3D simulation and one-page PDF timing chart |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 42) |
| Left for a person after the AI | **40 minutes**, so 98.1% of a person's time is saved (three judges: 32 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Wells <cynthia.wells@harmonleake.com>  
> **To:** Joshua Nelson <joshua.nelson@harmonleake.com>  
> **Date:** Wednesday, June 10, 2026, 8:12 AM  
> **Subject:** FW: 3D simulation of the VH-3 cell
>
> Good morning Joshua,
>
> Juan's team is so close on this cell, and I know you'll do it proud. Files are attached. Could I have it by end of day Tuesday the 16th, so we can enjoy a look together first? Thank you, truly.
>
> Cynthia
>
> ---
>
> **From:** Juan Zhou  
> **Sent:** Tuesday, June 9, 2026, 4:40 PM  
> **To:** Cynthia Wells
>
> Hi Cynthia,
>
> The VH-3 design review is Thursday, June 18, and I'd love for everyone to watch the cell run instead of squinting at my plan view. Could someone build us two things?
>
> 1. **A 3D simulation of the cell, as one HTML file.** The conference room PC has a browser, no network and no sim software. Build it to scale, with the robot's joints, parts, doors and conveyors all moving to the attached sequence and times. We'll want to orbit, zoom, pause and speed it up, and see the clock, finished count and each machine's state on screen. Start with the cell empty and run through at least the tenth finished part, so Quality can see the SPC drop.
>
> 2. **A one-page PDF timing chart from the same run.** Show the robot and all three machines from empty into steady running, with average cycle time and parts per hour. Please answer these on it too:
>    - Production needs 225 housings a shift: 7.5 running hours, planned at 88% uptime. Do we make it?
>    - Which operation paces the cell, and how much of the time is the robot waiting?
>    - Once it's running steady, if the operator fills the infeed and walks off, how long until it runs dry?
>    - Does the robot reach every station, and how much room is there between the part in the high gripper and the spindle?
>
> The times come from our VH-1 study and the tooling trials, so use them as they stand.
>
> With thanks,  
> Juan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HV-4410\_housing\_and\_gripper.pdf](inputs/HV-4410_housing_and_gripper.pdf) · PDF, 41 KB
- [Norvane\_NV45-1.8\_datasheet.pdf](inputs/Norvane_NV45-1.8_datasheet.pdf) · PDF, 37 KB
- [VH3-LAY-001\_revB.dxf](inputs/VH3-LAY-001_revB.dxf) · CAD drawing (DXF), 115 KB
- [VH3-LAY-001\_revB.pdf](inputs/VH3-LAY-001_revB.pdf) · PDF, 418 KB
- [VH3-SOO-001\_rev2.docx](inputs/VH3-SOO-001_rev2.docx) · Word document, 39 KB
- [VH3\_cell\_data.xlsx](inputs/VH3_cell_data.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VH-3\_cell\_simulation.html](output/VH-3_cell_simulation.html) · web page, 58 KB
- [VH-3\_timing\_chart.pdf](output/VH-3_timing_chart.pdf) · PDF, 51 KB

VH-3\_cell\_simulation.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VH-3_cell_simulation.html, page 1" width="420"></a>

VH-3\_timing\_chart.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="VH-3_timing_chart.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Cynthia,
>
> I've built the 3D simulation as one HTML file and the timing chart as a one-page PDF (11x17). Both come from the same run. The simulation covers the first hour from an empty cell, 32 finished parts. It opens paused, so press Play. The **Part 10 to SPC** button jumps straight to the drop Quality wants to see.
>
> **Answers to Juan's questions**
> - **225 a shift:** Yes, but only just. The cell makes 230 at 88% uptime, averaging 103.3 s a part, or 34.8 an hour while running. Below 86.1% uptime it misses 225. A shift that starts with the cell empty makes 227.
> - **Pace:** OP10 paces the cell, even with two machines. The robot waits 40% of the time.
> - **Infeed:** A full infeed lasts about 20 minutes after the operator walks off.
> - **Reach:** The robot reaches every station, with at least 245 mm of arm stretch to spare.
> - **Spindle gap:** The least gap is 100 mm, as the robot enters and leaves. Juan's section drawing shows the part seated, where the gap is 200 mm.
>
> **For Juan to look at before Thursday**
> 1. The 230 includes 23 parts sent to the SPC drawer. If Quality does not return them, 207 reach the outfeed, short of 225.
> 2. The tightest gap is not at the spindle. The open low jaws pass 20 mm above the part in the fixture.
> 3. The plan shows no fence above the SPC drawer cabinet (900 high) or above the conveyor tunnels (1250 high), while the fence is 2000. I drew it that way. Hannah Abebe in EHS may want to check it.
>
> **What I assumed**
> - I used the study and trial times as given. I split each robot step into its down, grip and up moves myself, keeping the step totals.
> - Spindle motion while cutting, the air jet, and when people take finished parts away are for looks only. The **About** button lists these.
>
> Please open the simulation once on the conference room PC before the review. I tested it only in Chrome on my machine. It needs a current browser with 3D graphics turned on, and shows a message if it can't run.
>
> Files are in output/:
> - VH-3_cell_simulation.html
> - VH-3_timing_chart.pdf
>
> Joshua

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 1 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The timing chart's answers are sound, and the simulation follows the supplied layout, sequence and times. But playback can lock up until the page is reloaded, quite possibly in front of the review meeting.
  - Fix the fault that can freeze the 3D simulation for good when a machine starts its cycle, then play it past the tenth part at several speeds to confirm. (20 minutes)
- **20 minutes** (counts). The timing chart answers every question correctly and the simulation follows the given sequence and layout. But playback can lock up for good, a real chance in any showing, and this is meant to run live in a review.
  - Fix the simulation so it cannot lock up when a machine starts its cycle, then play it through at several speeds to confirm it keeps running. (20 minutes)
- **25 minutes**. The timing, answers and 3D model match the supplied files and read clearly. But the simulation can lock up mid-run, with a real chance of that happening in front of the design review, so that small fault must be fixed first.
  - Fix the fault that can freeze the simulation for good when a machine starts its cycle, then play it through at several speeds to confirm it never stops. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The simulation can freeze for good during playback when a frame lands on the instant a machine starts its cycle. Play, Start over and the Go to buttons then do nothing until the page is reloaded. It should play through without stopping. *(does not work)*

The verdict: The timing chart is sound and answers every question correctly, and the 3D cell follows the supplied layout, sequence and times. The simulation, though, can freeze at random during playback and needs a page reload, a real risk in a live design review.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 2 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | worse |
| What it does best | A to-scale, jointed 3D cell runs the exact given sequence, and a one-page chart answers every question with correct, shown arithmetic. | A to-scale, correctly timed 3D cell and a one-page chart that answers every one of Juan's questions with the working shown. | The timing answers are right and checkable, including the true 100 mm spindle gap on entry rather than the 200 mm the drawing suggests. |
| What holds it back | Playback can occasionally freeze when a frame lands on a machine's cycle start, forcing a page reload, possibly mid-review. | The simulation can lock up during playback when a machine starts its cycle, and only reloading the page brings it back. | The simulation can lock up mid-playback, sometimes 14 seconds in, and every control stays dead until the page is reloaded. |
| Why this grade | Both pieces do what was asked, the numbers check out against the source files, and the tight margin is explained. The freeze is a real flaw, but it is occasional and a reload recovers it. | The numbers, robot motion and sequence match the source files, and the chart is ready for the review. A possible freeze in front of the audience is a real flaw, but reloading and jumping ahead recovers it. | The chart is excellent and the 3D cell is accurate and clear. But the simulation froze in two of my six test plays, and it must run live before a design review. It needs a fix first. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The model, timings and answers are sound, but the simulation can freeze for good during the review, often from one of its own buttons. The chart also misdescribes the tightest clearance. Both are short repairs.
  - Fix the simulation so it no longer locks up when the clock lands on a machine's start moment, then retest the jump buttons, arrow keys and full run. (20 minutes)
  - Correct the tightest-gap statement in the chart and message: the open jaws straddle the part with 15 mm each side, rather than passing 20 mm above it. (12 minutes)
- **40 minutes** (counts). The animation, timings and answers are sound and cover the request. But one jump button freezes the simulation about one time in five, which would spoil a live review, and one clearance warning is wrong.
  - Fix the simulation so it no longer freezes when the clock lands on a machine's start, then retest the jump buttons and arrow keys. (25 minutes)
  - Correct the tightest-gap statement on the chart and in the message: the open jaws straddle the part with 15 mm each side, not 20 mm above it. (15 minutes)
- **45 minutes**. The timing answers and the model follow the supplied data. But the simulation can lock up in front of the review audience, and the chart misdescribes the tightest clearance. Both are quick fixes.
  - Stop the simulation freezing when the clock lands on the instant a machine starts, then retest the jump buttons, arrow keys and full run. (30 minutes)
  - Correct the tightest-gap statement on the chart and in the message: open jaws straddle the part with 15 mm each side, not pass 20 mm above it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The simulation can freeze for good when the clock lands on the instant a machine starts. The 'First finished part' button froze it in about one try in five, and stepping with the arrow keys can too. Only reloading the page recovers it. *(does not work)*
2. The message and chart say the tightest gap is the open gripper jaws passing 20 mm above the part. The jaws never pass over it. They straddle it with 15 mm clearance on each side, and 20 mm is only a height difference. *(fact or figure)*

Slips that would do no harm:

1. On a normal widescreen display, the 'Plan' view button cuts off the back of machine M-102 and its status light at the top of the picture. The view should sit further back. Zooming out corrects it. *(layout or craft)*

The verdict: The timing, output, infeed, reach and spindle-gap answers are all correct, and the simulation follows the given sequence to scale. But it can freeze mid-demonstration, notably from the 'First finished part' button, and the note on the tightest gap is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | A to-scale, fully moving 3D cell and matching timing chart that answer every question correctly, including the true 100 mm spindle gap. | A to-scale, working 3D cell with live clock, counts and machine states, matched by a chart that answers every question with checkable numbers. | A to-scale, working 3D cell with live states and jump buttons, matched by a one-page chart that answers every question with its arithmetic. |
| What holds it back | The simulation can freeze until reloaded, most often from the "First finished part" button, which would be embarrassing in the design review. | The simulation can freeze until reloaded, notably from the "First finished part" button, which would be awkward in a live design review. | The simulation sometimes freezes until the page is reloaded, notably from the "First finished part" button, which could embarrass the presenter at the review. |
| Why this grade | It delivers both items, with correct output, pacing, infeed and clearance answers and useful warnings. The occasional freeze and one misdescribed gap are real faults, but reloading fixes the first and neither changes the main conclusions. | It delivers both items fully, with sound cycle figures and useful warnings about SPC parts and fencing. The occasional freeze and one wrong clearance claim need fixing, but most professionals would hand in a plainer, less complete simulation. | It delivers both items, gets the main production answers right and flags the thin margin, SPC losses and fence gaps. An occasional freeze and one wrong clearance claim are real faults, but most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own schedule from the Timing sheet and SOO Rev 2. All finish times match: part 1 at 5:43, part 10 at 21:32, steady from 10:17, 32 parts in the first hour.
- Recalculated 103.3 s a part, 34.8 parts an hour, 40% robot wait (24% M-101, 15% M-103, 1% M-102), 230 a shift, 227 from empty, 86.1% break-even, 4.6 s OP10 margin and 251 with OP20 pacing. All correct.
- Infeed run-out: 12 x 103.3 s = 20.7 min, or 19 min if filled just before a pick. Correct.
- Reach: wrist radius and arm stretch recalculated at every station from the datasheet links. The table is correct, with 245 mm least spare.
- Part-to-spindle gap: 100 mm entering and leaving, 200 mm seated. Correct.
- Joint angles and speeds sampled every 0.01 s for the hour. All are within datasheet range and rated speed, as the About box claims.
- Compared fence, gate, posts, machines and conveyors with the DXF and the Equipment sheet. They match.
- Forearm clears the machine door header by about 165 mm in the model.
- Rendered every main view and the PDF page. No unreadable or overlapping parts found; the PDF is one 17 x 11 in page.
- Ran the HTML in Chrome and clicked 'First finished part' from fresh page loads. It crashed and froze in 2 of 10 runs, and in 2 of 12 in a second batch.
- Played from empty in Chrome: 1x for 32 s (6 runs), 10x to about 1,400 s (1 run), 20x to about 1,500 s (2 runs), 60x for the full hour (4 runs). No crash in those runs.

Inspector 2:

- Rebuilt the sequence independently from the Timing sheet and SOO. First finish 5:43.3, part 10 at 21:31.8, 32 parts in 1 h and steady 103.3 s all match the PDF and the HTML.
- Shift answers: 23,760 s / 103.3 s = 230; 227 from an empty start; 86.1% break-even uptime; 4.6 s OP10 margin; 17.4 s to the OP20 crossover at 251 a shift. All correct.
- Robot waiting: 24.2% at M-101, 14.9% at M-103 and 0.7% at M-102, about 40% in total. Matches.
- Infeed run-dry: 12 picks take 20.7 min, or about 19 min if filled just before a pick. Matches.
- Reach: wrist radii 1490, 1437, 1143 and 1090 mm, with spare stretch 245, 295, 574 and 623 mm. All correct.
- Clearances: 100 mm from high part to spindle on entry, 200 mm seated, 20 mm from open low jaws to the part in the fixture. All correct.
- Joint ranges and speeds sampled every 0.01 s over the hour: all inside the datasheet limits.
- Sampled the robot, gripper and carried parts against machines, booth, conveyors and fence for one full repeat plus an SPC trip: no collisions.
- Compared layout geometry with the DXF and Equipment sheet (machines, doors, fence, tunnels, columns, booth, SPC cabinet): matches.
- Ran the HTML in Chrome from a local file: no network requests. Play, pause, 60x, Go to buttons, SPC drop, drawer and run to 60:00 all work.
- Stepped through the run with the arrow keys from a paused start: the display froze at 34:40.
- Checked the Plan view at 1600x900 and 1920x1080: the rear of M-102 is cut off.
- PDF is one 11x17 page, legible, with no overlaps, and it answers all four questions.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Steady average cycle is 103.3 s per part, 34.85 parts per hour gross: OP10 loop is (2.0 + 186.0 + 2.0 + 16.6 exchange) = 206.6 s per machine, two machines in turn. Parts leave in alternating gaps of about 94.6 s and 112.0 s, not evenly (about 92.9 and 113.7 around an SPC part).
   - The work **agrees**
2. From empty, the first finished part is complete at 343.3 s and the tenth at 1291.8 s (21.5 min); 32 parts are finished in the first hour. Tenth part goes to the SPC drawer. A part counts when the robot is back at the ready point after the place.
   - The work **agrees**
3. Shift target is met, narrowly: 7.5 h x 3600 x 0.88 / 103.3 = 230 housings against 225 needed (needed pace 105.6 s per part, about 2 percent margin).
   - The work **agrees**
4. OP10 (M-101/M-102) paces the cell. M-103 needs 78.0 + 16.6 = 94.6 s per part. Robot work averages 62.0 s per part (62.1 via M-101, 61.9 via M-102), so it waits about 41.3 s per part, 40 percent of the time. The SPC trip adds 1.9 s and is absorbed by waiting, so the average does not change.
   - The work **agrees**
5. Infeed runs dry about 20.7 min after filling: 12 castings x 103.3 s = 1240 s until the robot comes for a thirteenth. The last casting is picked at about 19 min; either figure is sound if its basis is stated.
   - The work **agrees**
6. All stations are in reach. Farthest wrist center is 1490 mm from J1 at the machine fixtures (1750 - 160 - 100), against 1790 mm, leaving 300 mm. Joint angles stay inside the data sheet limits (J2 about -21 to 43 deg, J3 about -56 to 16 deg, J5 under 60 deg). Outfeed to infeed must turn J1 the long way by the north, about 287 deg.
   - The work **agrees**
7. Part in the high gripper to spindle: at approach height its top is 1160 + 230 + 230 + 60 = 1680 mm, spindle nose 1780 mm, so 100 mm is the least room; 200 mm with the part seated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
