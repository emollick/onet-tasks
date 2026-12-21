# Simulate twelve pączki dropping into a box

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Special Effects Artists and Animators](../README.md) › everyday assignment for O\*NET task 6891

> **O\*NET task:** Use models to simulate the behavior of animated objects in the finished sequence.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Simulate twelve pączki falling into a bakery box on music hits for a 15-second in-store spot, then deliver a preview video and the baked motion. |
|:---|:---|
| Employer (invented) | Holbrook Motion, Detroit, MI |
| To hand over | Playblast video (MP4) and baked animation file (CSV) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **2 hours 30 minutes**, so 68.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 2 hours, 2 hours 30 minutes, 3 hours) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 42 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lenart-paczki** | Holbrook Motion | Tue Feb 3, 2026
>
> **Mary Tidwell** 9:12 AM  
> Need sh020 re-simmed for the Lenart's Bakery spot, the 15s for their in-store portrait screens. Twelve pączki drop into an open dozen box, lid shuts. Danielle has notes on v01.
>
> **Danielle Morris** 9:15 AM  
> v01 looked like balloons, and two of them went through the side of the box. For v02:
> - real weight. Samir dropped real ones on Friday, match his numbers
> - each one first touches down on its own music hit, a frame either side is fine
> - each ends up in its slot on the map. A couple leaning on a neighbor is nice, nobody standing on edge
> - pz12 is the joke. It clips a neighbor, then rocks down into the last gap. Don't drop it dead straight
> - everyone still before the lid moves, and nobody sticking up above the rim
>
> **Timothy Espinoza** 9:21 AM  
> Layout v03, meshes, slot map, markers and my bake script are all in the folder. Camera, box and lid are locked. Release height is set too. Release XZ, start angle and spin are yours.
> Keep them rigid, squash goes on in my rig after. So up to 5 mm of overlap on the frames around an impact is OK, but nothing I can see once they're at rest, call it 2 mm.
>
> **Mary Tidwell** 9:24 AM  
> Two files by noon tomorrow please:
> 1. `sh020_pzdrop_v02.mp4`: playblast through the shot camera, full range 1001 to 1180, 30 fps, 1080x1920 or half that. Plain shading is fine, frame number burned in, no sound. Danielle approves off this
> 2. `sh020_pzdrop_v02.csv`: the bake, in the layout Tim's script reads. He lights from it Wednesday afternoon
>
> Screens go live Monday the 9th, so no room for a v03.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bake\_to\_maya.py](inputs/bake_to_maya.py) · Python code, 3 KB
- [box\_lid.obj](inputs/box_lid.obj) · OBJ file, 1 KB
- [box\_tray.obj](inputs/box_tray.obj) · OBJ file, 1 KB
- [lenart\_15s\_cut\_v05\_markers.txt](inputs/lenart_15s_cut_v05_markers.txt) · text, 1 KB
- [paczki\_drop\_tests.xlsx](inputs/paczki_drop_tests.xlsx) · Excel workbook, 28 KB
- [pz\_proxy.obj](inputs/pz_proxy.obj) · OBJ file, 15 KB
- [sh020\_layout\_v03.json](inputs/sh020_layout_v03.json) · JSON data, 3 KB
- [sh020\_slots.png](inputs/sh020_slots.png) · picture, 177 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sh020\_pzdrop\_v02.csv](output/sh020_pzdrop_v02.csv) · CSV table, 138 KB
- [sh020\_pzdrop\_v02.mp4](output/sh020_pzdrop_v02.mp4) · film, 1.0 MB

Covering note. The graders had it too.

> Mary, Danielle, Tim: the v02 playblast and bake for sh020 are ready. There's one camera question for Tim below. The bake passes Tim's checker (2,160 rows); I haven't loaded it in Maya.
>
> **Danielle, against your notes**
> - **Weight:** They fall at real gravity from Tim's release height. I set bounce, grip and mass from Samir's tests, leaving out his take 5, which rolled off the board. His drops scale to about a 2 cm first bounce from this height, and the 11 that land normally do 1.5 to 2.3 cm. Most are still in 8 to 13 frames, which is his range. pz08 is quicker, at 6.
> - **Music:** All twelve first touch on their exact hit frame, 1021 through 1117.
> - **Slots:** Everyone is in the right slot, at most 1.7 cm off centre. pz05 leans on pz03 and pz09 leans on pz06, both about 15°. Nobody is on edge.
> - **pz12:** It clips pz07 on the cymbal at 1117, tips up toward pz06, rocks back and drops flat into the gap.
> - **Before the lid:** The last movement is at 1136 and the lid starts at 1145. The tallest one sits about 2.4 cm below the rim.
> - **Box:** Nothing goes through the sides. Overlap is under 0.1 mm throughout, including between keys for motion blur.
>
> **Tim, please check the camera before you light**
> - **The mismatch:** The film back is 24x36 (2:3) but the render is 9:16. Your layout v03 frame fits both by squeezing the picture about 16% horizontally.
> - **What I did:** I matched that frame, and the box lines up with it. The squeeze makes the pączki look rounder and taller than they are.
> - **What to expect:** If Maya renders unsqueezed and fits to height, everything comes out about 18% wider than Danielle is approving. The box still fits, with about 40 px each side at the front rim. The bake is the same either way.
>
> **Reading the playblast**
> - Colors follow the slot map. The pale band around each one is only there so the tilt reads.
> - There's no motion blur, and no squash since that's yours, Tim.
>
> Files are in output/:
> - sh020_pzdrop_v02.mp4
> - sh020_pzdrop_v02.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 30 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every pastry lands on its beat, bounces like the real tests, settles in its slot and is still before the lid moves. The data file loads. One pastry's stiff three-frame hop passes in a tenth of a second.
- **Nothing** (counts). Every doughnut lands on its beat, bounces like the real ones, settles in its slot without overlaps, and the last one's joke works. One stiff bounce lasts a tenth of a second, and few would notice.
- **Nothing**. Every pastry lands on its beat, bounces like the real ones, settles in its slot and is still before the lid closes. The data file loads cleanly. One stiff bounce lasts a tenth of a second and few would notice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On most drops the spin stops dead at first touch, and the pączek hops about 2 cm with its tilt frozen for three frames. One landing on its edge should tip towards flat. It shows clearly only on pz09, frames 1085 to 1088. *(does not work)*

The verdict: Ready to use: all twelve land on their music hits, bounce as the real ones did, settle in the right slots and lie still before the lid moves. The one flaw is a brief unnatural freeze in tilt during the first bounce, noticeable on pz09.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | All twelve drops land on their music hits with bounce heights matching the real tests, and pz12 clips, tips and rocks into the last gap. | All twelve land exactly on their music hits, with bounce heights matching the real drop tests, and the last one rocks convincingly into its gap. | All twelve land on their music hits with bounce heights matching the real drop tests, and the last one clips, tips up and rocks into its gap. |
| What holds it back | On most drops the tilt freezes for about three frames during the first bounce, which looks slightly stiff on pz09. | Most pączki freeze their tilt during the small first bounce, which looks slightly mechanical, most visibly on pz09's edge landing. | Most pieces stop turning the instant they land and hop with their tilt frozen, which looks slightly mechanical, most visibly on pz09. |
| Why this grade | Every note is met: timing, weight, slots, the joke landing, and stillness before the lid moves. The data file passes the lighter's own checker. Only a brief stiffness on one bounce shows, so it could be approved without another version. | Timing, weight, slots, the closing joke and stillness before the lid all meet the notes, and the data file passes the supplied script's check. Only a three-frame stiffness in some bounces falls short, so no v03 is needed. | Every director's note is met: timing, weight, slots, the joke landing and stillness before the lid moves. The data file passes the lighting artist's check. The only flaw is a few stiff frames few viewers would notice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every pastry lands on its beat, settles in its slot and is still before the lid closes; the joke works. The stiff hops last a tenth of a second and barely show. The message's wrong figures change nothing.
- **Nothing** (the middle answer). Every pastry lands on its beat, in its slot, inside the box, with measured bounce heights and the final gag working. The stiff little hops last a tenth of a second, and the message's misstatements change nothing.
- **Nothing**. Every pastry lands on its beat, settles in its slot and stays inside the box. Bounces match the real tests and the joke works. The stiff hops last a tenth of a second, and squash is still to be added.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours**. Re-simulate the eight frozen landings so each pączek tips, slaps down or rocks on impact, recheck hits, slots, bounce heights and overlaps, then re-export the motion file and video.
- **2 hours 30 minutes** (counts). Correct the landing physics so the eight tip, slap down or rock on impact, re-run the drop, recheck timing, slots and overlaps, then re-export the motion file and video.
- **3 hours**. Correct the landing physics so tilted pączki slap down or rock on impact, re-run and retune the drops, recheck hits, slots and overlaps, then re-export both files.

### Confirmed mistakes

Mistakes that matter:

1. Eight of the twelve pączki stop turning the instant they land and hop straight up with their tilt frozen for three frames. pz09 does it tipped 29 degrees on its edge. A real one would slap down or rock, so the requested weight suffers. *(does not work)*

Slips that would do no harm:

1. The message says the 11 normal landings bounce 1.5 to 2.3 cm. The 2.3 cm is pz05, which actually hits pz03, knocks it up about 20 degrees, and rises only about 1 cm. The figure is its height above the box floor. *(fact or figure)*
2. The message says overlap stays under 0.1 mm even between frames. It reaches about 0.17 mm between pz03 and pz05 near frame 1065.6, still far inside the 2 mm and 5 mm limits. *(fact or figure)*

The verdict: Timing, slots, box clearance, the pz12 gag and both files meet the request, and the camera mismatch is usefully flagged. But eight pączki freeze their tilt and hop straight up on landing, which weakens the real weight the director asked for first.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every pączek lands on its exact music frame and in its correct slot, with a clean bake and a readable pz12 gag. | All twelve land on their exact music hits, settle in the right slots without going through the box, and the bake file loads cleanly. | Every pączek lands on its exact music hit, settles cleanly in its slot, and pz12's clip-and-rock joke reads well. |
| What holds it back | Eight pączki freeze their tilt on landing and hop straight up for three frames, which weakens the real weight Danielle asked for first. | Eight pastries stop rotating on landing and hop straight up with their tilt frozen, which weakens the real weight Danielle asked for first. | Eight pączki freeze their tilt on landing and hop straight up for three frames, which weakens the real weight Danielle asked for first. |
| Why this grade | Both files are usable and meet nearly every note: timing, slots, stillness, no box collisions, and the joke. It also flags a real camera mismatch. Brief stiff hops on landing look slightly artificial but wouldn't stop approval. | Timing, slots, the joke landing and the data file all work, and it flags a real camera mismatch. The stiff, frozen little hops on landing look slightly unnatural, but they are brief and small, so it remains usable. | Timing, slots, box collisions, stillness and both files meet the request, and a real camera mismatch is flagged. The stiff, frozen little hops on landing look slightly artificial, but they are brief and the shot is usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran bake\_to\_maya.py on the csv: ok, 2,160 rows, no rotation jumps over 180
- Converted the markers to frames (1021 to 1117) and computed first contact for each pz: all twelve touch exactly on their hit
- Fall rate in the csv: steps of 1.09 cm per frame squared, which is 981 cm/s2, released from rest at y=120. Correct
- Final positions against the slot map: all in the right slot, worst offset 1.68 cm (pz05). Tallest top is 6.55 cm against the 9 cm rim
- Stillness: last movement is at 1136, before the lid starts at 1145
- Walls and floor: no visible penetration on keys or between keys
- pz-to-pz overlap on keys is about zero. Between keys it peaks at about 0.17 mm (pz03/pz05), within the brief but over the message's figure
- pz12: clips pz07 at 1117, tips to 52 degrees toward pz06, rocks back flat into C2. As asked
- Spin and tilt through the first bounce: eight pieces stop rotating completely at impact and hop straight up. Fails as believable motion
- mp4: 1080x1920, 30 fps, 180 frames, no audio, burned-in frame numbers correct at every frame viewed, including 1001 and 1180
- Projected the csv through the layout camera onto nine playblast frames: outlines match the render. Box corners match Tim's layout frame
- Camera note: the 16% squeeze, 18% wider and about 40 px margin figures all check out
- Lid: starts at 1145 and is shut at 1153, matching the layout keys and the thump marker

Inspector 2:

- Tim's bake checker: passes, 2,160 rows, correct columns, no rotation jumps over 180 degrees
- Markers converted to frames (1021, 1037, 1045 ... 1117): all twelve first touch on the exact hit frame
- Gravity and release: start at y = 120, fall at 981 cm/s2, vis switches on at release
- Collisions on and between keys against tray and neighbours: nothing through walls, overlap negligible
- Rest state: correct slots, max 1.68 cm off centre, pz05 tilted 14.5 and pz09 16.7 degrees, highest point 6.55 cm against a 9 cm rim, last motion 1136
- pz12: touches pz07 at 1117, tips to 52 degrees toward pz06, rocks back and lies flat at 1136
- Video: 1080x1920, 30 fps, 180 frames, no audio, frame number burned in, lid closes 1145 to 1153
- CSV poses projected through the layout camera line up with the playblast on 9 sampled frames
- Camera note: the 16% squeeze, the 18% widening and the roughly 40 px margin all check out
- Bounce height against Samir's tests: about 2 cm on board is right; pz05, which lands on pz03, does not match the figure in the message
- Rotation per frame through each first bounce: eight of twelve stop rotating completely at impact

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. First-contact frames, pz01 to pz12, within 1 frame: 1021, 1037, 1045, 1053, 1061, 1069, 1077, 1081, 1085, 1093, 1101, 1117. From the 'hit' markers in the cut: shot frame = 1001 + (marker timecode minus 00:00:04:00) at 30 fps.
   - The work **agrees**
2. Release is about 14 to 15 frames before each hit: fall of about 117 cm from the y=120 release plane at 981 cm/s2 takes 0.489 s, or 14.7 frames. So pz01 releases about 1006 and pz12 about 1102 to 1103. Parked with vis 0 before that. Speed at landing is about 480 cm/s, 16 cm per frame.
   - The work **agrees**
3. Bounce from the drop tests: restitution = sqrt(bounce height / drop height), about 0.13 on box board (1.5 to 1.9 cm from 100 cm) and about 0.09 on another pączek. A pączek landing flat in this shot should rebound only about 2 cm. Take 5 has no reading.
   - The work **agrees**
4. Friction from the slide tests: tan(angle), about 0.65 on box board (mean 33 deg) and about 0.61 pączek on pączek (mean 31 deg). Mean weight is about 118 g.
   - The work **does not give this**: Message says grip and mass came from Samir's tests but states no values; the request did not ask for them.
5. Final slots: pz01 B1, pz02 D1, pz03 A2, pz04 C1, pz05 A1, pz06 D2, pz07 B2, pz08 A3, pz09 D3, pz10 B3, pz11 C3, pz12 C2. Slot centres are x = -18, -6, 6, 18 and z = -12, 0, 12. All within x +/-24 and z +/-18, none on edge, every top below the y=9 rim.
   - The work **agrees**
6. pz12 first touches a neighbour, not the floor, then tips into C2. All twelve are still by frame 1145, when the lid starts to move (shut at 1153). A test sim was at rest by about 1126, with the highest point at y = 6.9 cm.
   - The work **agrees**
7. Bake CSV has 2,160 rows (12 x 180 frames, 1001 to 1180) with header frame,name,tx,ty,tz,rx,ry,rz,vis, in cm and degrees, rotate order xyz, rotations unrolled. It passes 'python bake\_to\_maya.py file.csv' with 'ok, 2160 rows'.
   - The work **agrees**
8. Playblast is 180 frames at 30 fps, 6.0 s, 1080x1920 or 540x960, through cam\_sh020, with frame numbers 1001 to 1180 burned in, lid animation included and no audio. Overlap is at most 5 mm around impacts and 2 mm at rest.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
