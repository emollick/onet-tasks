# Animate a power-grid control board for playback

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Special Effects Artists and Animators](../README.md) › everyday assignment for O\*NET task 6882

> **O\*NET task:** Design complex graphics and animation, using independent judgment, creativity, and computer equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and animate three joined video clips of a fictional city's power-grid control screen going dark district by district, timed to a TV scene's rehearsed cues. |
|:---|:---|
| Employer (invented) | Vineland Playback & Graphics, North Hollywood, Los Angeles, CA |
| To hand over | Three MP4 video clips (idle loop, event, aftermath loop) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **NIGHT LOAD 106, Sc. 31: system board. Yours from here.**
>
> Thu 9/17/26
>
> I'm on the car commercial from tomorrow, so this one's coming to you. It's the big wall monitor in the control room scene: a map of the city's power grid that sits there looking normal, then goes dark a district at a time while Franklin and Park watch. They act to it live, so it's playback, not post.
>
> I haven't designed anything. The layout, the type, the way it moves and the way a district dies are all your call, inside what the show has asked for.
>
> In the folder:
>
> - Sides for the scene (blue pages)
> - Vincent's cue sheet, with the frequency numbers and the event log text
> - Ann's grid data: stations, lines, and what flows where after each drop
> - Base map and the cleared logo, both SVG
> - Gregory's playback spec, and the monitor template to lay over your frame
> - An email with notes from Elizabeth, Gabriel, Ann and Minh
>
> What I need from you is the three finished clips, as MP4s, named the way the spec has them:
>
> - **A**, the idle loop
> - **B**, the event, trigger to settled
> - **C**, the aftermath loop
>
> Finished means ready to shoot. They go straight onto the playback machine and there's no comp pass after us. The cue frames are locked, the actors have already rehearsed to them.
>
> Gregory needs the files by noon Monday 9/21. He loads in Tuesday and we shoot Thursday 9/24. No project files, no style frames, just the clips.
>
> Agnieszka  
> Vineland Playback & Graphics

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMP\_logo\_cleared.svg](inputs/CMP_logo_cleared.svg) · drawing (SVG), 6 KB
- [Fwd\_Sc31\_board\_look\_and\_tech\_notes.eml](inputs/Fwd_Sc31_board_look_and_tech_notes.eml) · email, 3 KB
- [NL106\_Sc31\_board\_cues.xlsx](inputs/NL106_Sc31_board_cues.xlsx) · Excel workbook, 9 KB
- [NL106\_Sc31\_sides\_BLUE.pdf](inputs/NL106_Sc31_sides_BLUE.pdf) · PDF, 4 KB
- [board\_monitor\_template\_1920x1080.png](inputs/board_monitor_template_1920x1080.png) · picture, 39 KB
- [calloway\_basemap.svg](inputs/calloway_basemap.svg) · drawing (SVG), 36 KB
- [calloway\_system\_data\_rev3.xlsx](inputs/calloway_system_data_rev3.xlsx) · Excel workbook, 9 KB
- [playback\_spec\_system\_board\_revC.pdf](inputs/playback_spec_system_board_revC.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NL106\_SC31\_BOARD\_A-IDLE\_v01.mp4](output/NL106_SC31_BOARD_A-IDLE_v01.mp4) · film, 7.7 MB
- [NL106\_SC31\_BOARD\_B-EVENT\_v01.mp4](output/NL106_SC31_BOARD_B-EVENT_v01.mp4) · film, 26.8 MB
- [NL106\_SC31\_BOARD\_C-AFTER\_v01.mp4](output/NL106_SC31_BOARD_C-AFTER_v01.mp4) · film, 5.3 MB

Covering note. The graders had it too.

> Agnieszka, the three clips are done and ready for Gregory to load. I checked them by decoding the files. I haven't run them in QLab or seen them on the 55-inch, so Tuesday's load-in will be the first time on that screen.
>
> | File | Frames | Size |
> |---|---|---|
> | NL106_SC31_BOARD_A-IDLE_v01.mp4 | 240 | 8 MB |
> | NL106_SC31_BOARD_B-EVENT_v01.mp4 | 960 | 28 MB |
> | NL106_SC31_BOARD_C-AFTER_v01.mp4 | 240 | 6 MB |
>
> All three match Gregory's spec: 1920x1080, 23.976, H.264 High, Rec. 709, no audio track. The busiest second runs about 8 Mbps. A and C loop with no repeated frame, and A into B and B into C carry on mid-motion. Everything readable sits inside the template's readable area.
>
> **What you'll see**
> - **Layout:** The map fills about 70% of the frame, with the numbers, frequency trace and event log down the right side.
> - **A district going:** The streetlights, the ground and every line touching it go out together over about a third of a second, starting on the cue frame. There is no flash.
> - **Cannery hold (frames 516 to 696):** The east side is black. Cannery is still lit, outlined in amber, with one thick amber line feeding it from Quarry. At 696 it all goes out the same way the others did.
> - **Flow arrows:** They follow Ann's table after every drop. Eastgate to Mill Street turns around when Ridgeline opens.
>
> **Choices to check with the show**
> 1. **Frequency recovery (Vincent, Ann):** It bottoms at 59.08 on 768 and ends on 59.94 at 960, as the cue sheet has it. I bring it back to about 59.94 by 852 and let it hover there. The trace shows the last 4.5 seconds, so a slower climb would make it jump every time C loops. When Franklin says "It's stopped" at 792, the number has just turned and reads 59.25.
> 2. **Red (Elizabeth):** Only Ridgeline goes red, because it's the one thing that failed. The dropped districts are dark with grey markers.
> 3. **Logo (Minh):** It's the cleared artwork, not redrawn, in lighter tints of one blue-grey so its gold doesn't read as a warning.
> 4. **Event log:** It shows eight lines, so the Ridgeline entry scrolls off the bottom when SYSTEM ISLANDED comes in at 768.
>
> The type is Roboto Condensed, which is open license. The only wording I added is plain labels, such as "System Operations" and "Customers Out".

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three clips match the playback spec, join cleanly and hit the rehearsed cues with the right numbers. The frequency recovers a few seconds early, but no line or action depends on it, and it ends where it should.
- **Nothing** (counts). All three clips match the playback spec, hit the rehearsed cues and join cleanly. The frequency recovers about four seconds early, but no line depends on it and it lands on the right number.
- **Nothing**. All three clips match the playback spec, join cleanly and hit every rehearsed cue. The frequency number recovers a few seconds early near the end, but no line depends on it and viewers would not notice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the event clip, the frequency climbs back to 59.94 by about frame 852, then sits there and dips to 59.93. The cue sheet asks for a smooth climb from frame 768 that arrives at 59.94 only as the aftermath clip begins. *(fact or figure)*

The verdict: The three clips look ready to shoot: they join cleanly, every district goes dark on its locked cue, the numbers and flow directions are right, and Cannery's last line reads clearly. The one slip is the frequency recovering about four seconds early.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Cannery's last stand reads instantly: one amber line feeds one outlined, still-lit district against a blacked-out east side, exactly as the director asked. | The Cannery hold reads instantly: one amber line feeds one outlined district beside a blacked-out east side, with every cue on its frame. | Cannery's last stand reads instantly: one amber line feeds one outlined district beside a dark city, then it quietly fades out. |
| What holds it back | The frequency recovers about four seconds early and then sits flat, instead of climbing smoothly to the end of the event clip. | The frequency recovers to 59.94 about four seconds early and then sits, instead of climbing smoothly to the end of the event clip. | The frequency recovers about four seconds early, then sits and dips slightly instead of climbing smoothly to the end of the event clip. |
| Why this grade | All three clips look ready to shoot: cues land on the locked frames, the checked numbers and power directions match the data, and the joins are clean. The one timing slip is barely noticeable on set. | All three clips are ready to shoot: drops land on the locked frames, numbers and power directions I checked match the data, joins are clean, and the key story moment is obvious. The only slip is one nobody would notice. | All three clips look ready to shoot: checked cues, power directions, figures and joins follow the paperwork, and the key moment is clear from a distance. The only confirmed slip is a small frequency drift nobody watching would notice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The clips hit the locked cues, numbers, arrow directions and file requirements, and they join cleanly. The thin dark outline on the small arrows breaks the letter of the spec, but it is low contrast and unlikely to show on camera.
- **Nothing** (counts). All three clips meet the delivery spec, hit the locked cues, show the right numbers and join cleanly. The thin dark edge on the small arrows is technically under the limit but is unlikely to show on camera.
- **Nothing**. The three clips hit the rehearsed cues I checked, show the right numbers, join cleanly and tell the Cannery moment clearly. The arrows' thin dark edge breaks the letter of the spec but is barely visible against the lines' own dark borders.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The small moving arrows on the power lines have a dark outline only about 1 to 1.5 pixels wide. The playback spec bans any stroke thinner than 3 pixels, to avoid shimmer on camera; the outline should be thicker or removed. *(layout or craft)*

The verdict: The three clips are ready to shoot: they join cleanly, hit every locked cue, show the right numbers and flow directions, and make Cannery's last line easy to read. The only fault is a hairline outline on the arrows, thinner than the spec allows.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The Cannery hold reads instantly from a distance: a black east side, one lit district outlined in amber, and one thick amber line feeding it. | The Cannery hold reads instantly: one lit district outlined in amber, fed by one thick amber line, against a blacked-out east side. | The Cannery hold reads instantly: a dark east side, one amber-outlined district, and one thick amber line keeping it alive. |
| What holds it back | The moving arrows have dark outlines thinner than the 3-pixel minimum, so they could shimmer slightly on camera. | Thin dark outlines on the moving flow arrows break the 3-pixel stroke rule and could shimmer slightly on camera. | Thin dark outlines on the moving flow arrows break the 3-pixel minimum and could shimmer slightly on camera. |
| Why this grade | All three clips are ready to shoot: cues, numbers and power-flow directions match the show's paperwork, loops join cleanly, and the key story moment is obvious. Only a hairline outline breaks the spec. Most professionals would miss more. | All three clips are ready to load, hit the locked cues, join cleanly and show the right numbers and flow directions. The key story moment is clear to anyone. Only a tiny outline breaks the spec. | All three clips are ready to shoot: drops start on the locked frames, the numbers and flow directions I checked match the data, and joins are clean. The key story moment is obvious, and the only slip is tiny. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- File spec: 1920x1080, 24000/1001 constant, H.264 High, 4:2:0, Rec. 709, no audio. Decoded 240/960/240 frames, names match the spec, busiest second 8.2 Mbps. Pass.
- Joins A-A, A-B, B-C and C-C: no repeated frame, and tracked arrow positions advance by the normal step across each join. B frame 0 is identical to A frame 0. Pass.
- Cue frames, by frame differencing: changes start exactly on 48, 144, 216, 276, 300, 480, 516, 696 and 768, and the clock flips on 864. Pass.
- Banner wording and event log text, order and timestamps match the cue sheet. The Ridgeline entry scrolls off at 768, as the message says. Pass.
- Frequency readout matches the cue sheet at 0, 48, 144, 216, 276, 300, 384-432, 480, 516, 696, 768 and the end. Idle stays within 59.98-60.02 and aftermath within 59.93-59.95.
- Recovery reaches 59.94 by 852, early but disclosed. The stated reason holds: a slower climb would leave a slope in the trace that jumps when C loops.
- System load recomputed from the station table: 1180, 1118, 1030, 976, 880, 809, 725, 640. Import goes 540 to 0. All match the board.
- Customers out recomputed: the settled totals seen on the board (123,300, 174,200 and 218,400) match. The final total is still by 792, before the 816 limit. Pass.
- Flow direction on every line checked against Ann's table after each drop, including the Eastgate-Mill Street reversal, lines under 10 MW sitting still and dead lines grey. All correct.
- Cannery hold, 516 to 696: only Cannery is lit on the dark side, outlined in amber with one amber line from Quarry. It then fades out with no flash. Pass.
- Text heights: frequency 78 px, customers 60 px, load and import 40 px or more, station names about 21 px, log and trace labels 16 px. All meet the spec.
- Levels: sampled frames peak at RGB 219, and dead districts sit at about 17,18,23. Within limits.
- Readable area: all text and the logo sit inside x 60-1860, y 60-930. Station names match rev 3. The logo looks the same as the cleared artwork, in lighter tints. Pass.

Inspector 2:

- Decoded all three clips: 240 / 960 / 240 frames, 1920x1080, 24000/1001, H.264 High, 4:2:0, Rec. 709, one video stream and no audio. Busiest second is about 8.2 Mbps. Names match the spec.
- Frame differences at A>A, A>B, B>C and C>C: each join looks like its neighbouring frames, with no duplicate frame anywhere.
- Cue frames: changes start exactly on 48, 144, 216, 276, 300, 480, 516, 696 and 768. The clock flips to 02:48 on 864.
- Frequency read on every frame: it passes through the cue sheet values, including 59.30 held 384-432, 59.08 at 768 and 59.94 at the end. A stays within 59.98-60.02 and C within 59.93-59.95. The quicker recovery (59.94 by 852) is disclosed, and the trace loop gives a reason for it.
- Customers out: worked out independently as 27,400 / 62,300 / 82,100 / 123,300 / 145,900 / 174,200 / 218,400. All match, and the last figure is still by 792, ahead of the 816 limit.
- System load: 1,180 / 1,118 / 1,030 / 976 / 880 / 809 / 725 / 640 all match. Import goes from 540 to 0 at Ridgeline.
- Flow arrows checked line by line against Ann's table for the states viewed. Directions are right, lines under 10 MW sit still, dead lines are dead, and Eastgate-Mill Street reverses.
- Event log wording, times, MW values, order and banners match the cue sheet. Station names match rev 3.
- Text heights: frequency about 78 px, customers about 60 px, load and import about 41 px, station names about 20 px, log and axis labels about 16 px. All meet the minimums, and all text is inside the readable area.
- Levels: peak channel value is 221, and the darkest flat background is about RGB 17,18,23. No full-screen flash.
- Stroke widths measured on enlarged frames: most are 3 px or more, but the flow-arrow outlines are not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Three silent MP4s, H.264 High 4:2:0 8-bit, 1920x1080, 24000/1001 fps: NL106\_SC31\_BOARD\_A-IDLE\_v01.mp4 (240 frames, 10.01 s), NL106\_SC31\_BOARD\_B-EVENT\_v01.mp4 (960 frames, 40.04 s), NL106\_SC31\_BOARD\_C-AFTER\_v01.mp4 (240 frames, 10.01 s), from the playback spec.
   - The work **agrees**
2. Every join is seamless (A to A, A to B, B to C, C to C): B opens on the idle state, C's first frame is what B frame 960 would be, with no repeated frame, including line-flow motion and frequency trace.
   - The work **agrees**
3. Drops land on the locked cue frames in B: Ridgeline 48, Orchard 144, Eastgate 216, Tannery 276, Mill Street 300, Union Yard 480, Harbor 516, Cannery 696; frequency turns at 768; clock 02:47 to 02:48 at 864.
   - The work **agrees**
4. System load is the sum of stations still on: 1,180 MW at idle and after Ridgeline, then 1,118 / 1,030 / 976 / 880 / 809 / 725 / 640 after Orchard, Eastgate, Tannery, Mill Street, Union Yard, Harbor, Cannery. Import goes 540 to 0 MW at frame 48.
   - The work **agrees**
5. Customers out accumulates 0, 27,400 / 62,300 / 82,100 / 123,300 / 145,900 / 174,200 / 218,400; the last figure is still by frame 816 and matches Franklin's line in the sides.
   - The work **agrees**
6. Frequency follows the keyframes: 60.00 until frame 48, 59.50 at 144, 59.30 held 384 to 432 for the line 'Fifty-nine three', bottom 59.08 at 768, reaching 59.94 going into C; A stays 59.98-60.02 and C 59.93-59.95.
   - The work **agrees**
7. Lines go dead with either end station. From 516 to 696 Cannery is fed only by L-109 from Quarry (85 MW), and this reads as the focus of the picture. After 696, eight lines stay live: L-204, L-206, L-207, L-208, L-209, L-101, L-102, L-103.
   - The work **agrees**
8. Flow direction follows the sign in the line data: L-203 Eastgate-Mill Street reverses at frame 48 (+176 to -132 MW) and L-204 Northfield-College reverses at Orchard (+5 to -4, visibly by Eastgate at -16, ending at -68).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
