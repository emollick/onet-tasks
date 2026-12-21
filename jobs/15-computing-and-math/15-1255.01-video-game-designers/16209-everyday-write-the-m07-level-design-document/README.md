# Write the M07 level design document

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16209

> **O\*NET task:** Develop and maintain design level documentation, including mechanics, guidelines, and mission outlines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete level design document for a finished greybox mission in a middle-school science adventure game, so outside artists, QA and curriculum staff can work from it. |
|:---|:---|
| Employer (invented) | Larkfield Learning, San Francisco, CA |
| To hand over | Word document with annotated level map |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **40 minutes**, so 96.3% of a person's time is saved (three judges: 37 minutes, 40 minutes, 50 minutes) |
| Judges from other companies say | Gemini 4 Neon: 25 minutes; DeepSeek V4.1 Flash: 35 minutes; GPT-6.1 Terra: 55 minutes |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** WSD-2218  
> **Project:** Watershed / Level Design  
> **Type:** Documentation  
> **Requested by:** Kayla Smith, Lead Level Designer, Larkfield Learning, San Francisco  
> **Opened:** Wed, March 18, 2026  
> **Due:** Tue, March 24, 2026, end of day
>
> **Write the level design document for M07, The Weir at Cold Fork**
>
> Hi! Thank you so much for picking this one up. M07 played really well with the kids yesterday and I'd love its document to do it justice.
>
> Joshua finished the greybox but moved to M09 before he could write the LDD. Pell & Rook, our outside environment art team, start on M07 on Wednesday the 25th. They've never opened our editor, so this document is how they'll know the mission. Emily's QA team will build their test grid from it, and Judith will check the learning side.
>
> Please write the full LDD for greybox r14 on our v4 template, all sections filled in, as version 1.0 with status "For art". Draw the critical path over Joshua's top-down and put it in the map section. I'm the owner.
>
> The outline was approved back in February and some things have changed since. Where it differs from r14, go with r14. The review notes say what changed and why.
>
> Please hand over one Word file, `M07_LDD_v1.0.docx`.
>
> Attached:
> - `LDD_template_v4.docx`
> - `M07_mission_outline_approved.docx`
> - `M07_greybox_review_notes.docx`
> - `M07_entities_r14.csv` (editor export)
> - `M07_greybox_r14_plan.png` and `M07_greybox_r14_heights.png`
> - `Watershed_mechanics_and_metrics.xlsx`
> - `M07_playtest_2026-03-17.xlsx`
>
> Katherine asked me to pass on that the part about what can't move matters most to her. I'm really looking forward to reading it. Thank you!
>
> Kayla  
> kayla.smith@larkfieldlearning.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LDD\_template\_v4.docx](inputs/LDD_template_v4.docx) · Word document, 39 KB
- [M07\_entities\_r14.csv](inputs/M07_entities_r14.csv) · CSV table, 8 KB
- [M07\_greybox\_r14\_heights.png](inputs/M07_greybox_r14_heights.png) · picture, 154 KB
- [M07\_greybox\_r14\_plan.png](inputs/M07_greybox_r14_plan.png) · picture, 272 KB
- [M07\_greybox\_review\_notes.docx](inputs/M07_greybox_review_notes.docx) · Word document, 39 KB
- [M07\_mission\_outline\_approved.docx](inputs/M07_mission_outline_approved.docx) · Word document, 39 KB
- [M07\_playtest\_2026-03-17.xlsx](inputs/M07_playtest_2026-03-17.xlsx) · Excel workbook, 9 KB
- [Watershed\_mechanics\_and\_metrics.xlsx](inputs/Watershed_mechanics_and_metrics.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [M07\_LDD\_v1.0.docx](output/M07_LDD_v1.0.docx) · Word document, 4.5 MB

M07\_LDD\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="M07_LDD_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="M07_LDD_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kayla, the M07 level design document is ready: 23 pages on the v4 template, all sections filled in, version 1.0, status "For art". The critical path is drawn over Joshua's top-down in section 3. Katherine's part, what can't move, opens section 9. It leads with the five things that matter most, then lists every locked item with its position, height and reason.
>
> **Please settle before Pell & Rook start on the 25th.** The files don't answer these, so the document asks art to hold off on the affected areas. They are N1 to N4 in section 13:
> 1. **How much of the mill does the gate room floor cover?** It sits only 2.0 m above the main floor, and our ceiling rule is 2.8 m. The main floor door is also taller than that space.
> 2. **Is the mill's main floor flooded at HIGH?** It sits 1.4 m below the water line. I assumed it is.
> 3. **How high is the mill roof?** The sightline aims at 11.0 m, but the heights drawing stops at 8.6 m.
> 4. **What closes the open edges?** The export has no blocker on several, including the east end of the crest walk and most of the trailhead and yard. They're marked in red on the art map.
>
> **Less urgent:**
> - There is no hint for "Cross to the mill".
> - A failed rain test runs 20 s, against our 10 s rule for wrong answers.
> - Bram's line has no draft text.
> - Thirteen of the 35 QA cases are marked "Confirm" because the files don't settle the result.
>
> **Timing:** the mission passes, with a median of 33:51. The first half is close to its 20:00 limit at 19:26, and the second half is 15:07. The review notes say moving the bell break evened out the halves. With the tailrace sample cut, the old spot would split them about 17:00 and 17:50. I'd still keep the new spot, because it's a better place to stop.
>
> **Please check:**
> - I dated the document 24 March, the due date.
> - I left "By" in the change log blank for you.
> - Owners and dates on N1 to N8 are my proposals.
> - The ladder platform FL_04 is given at its r15 position, as the review notes ask. Everything else is r14.
>
> The file is `/work/output/M07_LDD_v1.0.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 4 | 3 |
| Without it | 20 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every section is filled in, follows the current build, and states clearly what artists must not move. The rock is drawn in the raft's lane and only matters at unusual water levels. The other slips are small.
- **20 minutes** (counts). The document is thorough and nearly ready. But outside artists would build from a wrong instruction about the raft's path, and testers would report false faults on hints. Both are short text corrections.
  - Correct the artists' instructions for the raft's route: say the rock lies under the cable and must move, and keep the lane clear for shallow water too. (10 minutes)
  - Correct the statement that only one objective lacks a hint, list all four, and change the testers' hint check to match. (10 minutes)
- **30 minutes**. The document is thorough, matches the current build and puts what cannot move first. Two instructions would mislead the outside artists and the testers, but both are short text corrections.
  - Correct the artists' instructions for the rock under the raft cable: move it out of the raft's lane, and replace the 2.5 m height allowance with a safe limit. (15 minutes)
  - Say that four objectives have no hint, not one, wherever hints are covered, and change the hint test so testers only wait where a hint exists. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Artists are told a rock sits beside the raft cable and anything under 2.5 m is safe in the raft's lane. The rock is directly under the cable, and the raft runs in water as shallow as 0.5 m, so it could hit it. *(reasoning or advice)*
2. The document says only the 'Cross to the mill' objective lacks a hint. Four of the nine have none, including the river sample, where four testers went to the locked gate first. The test telling QA to wait for a hint at each objective would wrongly fail. *(fact or figure)*

Slips that would do no harm:

1. The change log leaves the 'By' column blank for version 1.0, so it does not say who wrote the document. The template asks for this. *(missing)*
2. The second raft ride, from the mill to the fish ladder, is given as about 11 seconds. At the raft's speed over that distance it is about 12. *(fact or figure)*

The verdict: A thorough, accurate level document that artists and testers can largely work from, with clear maps, water states and fixed heights. Two things need correcting first: unsafe clearance advice under the raft, and a wrong claim that only one objective lacks a hint.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It tells outside artists exactly what cannot move and why, backed by clear maps, full water-state tables and 35 worked test cases. | The locked-items section gives outside artists exact positions, heights and reasons, backed by clear drawings of sightlines, jumps and the critical path. | It tells outside artists exactly what cannot move and why, with positions, heights and clear drawn overlays for every locked piece. |
| What holds it back | It says only one objective lacks a hint when four do, and its clearance advice for the rock under the raft cable is wrong. | Artists are told a rock under the raft cable is safe below 2.5 m, though the raft can run in much shallower water. | It gives a wrong safe height for a rock under the raft cable and miscounts which objectives lack hints. |
| Why this grade | Every template section is filled, the route is drawn clearly, and real gaps in the build are flagged with owners. The rock and hint errors need a quick correction but do not undermine the document's use. | Every template section is filled, follows the current build and puts what cannot move first. It also catches real gaps in the source files. The rock clearance and missing-hint errors need quick fixes but don't undermine its use. | Every template section is filled, the numbers largely match the build, and it catches real gaps such as mill headroom. The rock and hint errors need a quick correction but don't undermine a document most designers wouldn't match. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The document is thorough, clear and honest about open questions. But outside artists will build directly from it, and three instructions would lead them to block the raft, leave an edge open or weaken the main lesson.
  - Correct the height limit for objects under the raft's route, since the raft also crosses in shallow water, and say one rock lies directly beneath the cable and must move. (15 minutes)
  - Add the missing 11 metres of the starting area's east side to the map and written list of open edges that need a barrier. (12 minutes)
  - Redraw the yard picture so rainwater visibly runs past the wrongly angled barrier position, matching the written instructions. (10 minutes)
- **40 minutes** (counts). The document is complete, clear and careful, and nearly all of it can be used as written. Three instructions to the outside artists would lead them to build something wrong, so those need quick corrections before it goes out.
  - Correct the rock guidance: one rock sits directly under the raft's cable, so tell artists to move it clear or keep it very low, not up to 2.5 m. (10 minutes)
  - Mark the missing 11 m or so of the starting area's east side as an open edge, on the art map and in the open items list. (15 minutes)
  - Redraw the yard picture so runoff passes the wrongly angled barrier position, matching the text and keeping the lesson about barrier direction. (15 minutes)
- **50 minutes**. The document is thorough and nearly ready. But outside artists will build directly from it, and three instructions would lead them to block the raft, miss an open edge or weaken the barrier lesson.
  - Correct the height limit for anything under the raft's route, which also runs in shallower water, and say that one rock sits directly beneath the cable. (20 minutes)
  - Add the unmarked 11 m on the starting area's east side to the art map and to the list of open edges needing a barrier. (15 minutes)
  - Redraw the yard picture so runoff passes alongside the wrongly angled barrier position, matching the written instructions. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Artists are told anything under the raft's route may stand up to 2.5 m. The raft also runs in much shallower water while the pond fills, so it would hit a rock that tall. One rock described as "next to" the cable is directly under it. *(reasoning or advice)*
2. The map and list of open edges needing a barrier miss about 11 m of the starting area's east side. Artists would not be told to close it, and testers are told to walk only the marked edges. *(missing)*
3. The document says crossing to the mill is the only sticking point without a hint. Sampling the river has none either, and four testers went the wrong way there. Finding the gauge keeper and naming the source also lack hints. *(fact or figure)*
4. The yard drawing shows no runoff near the wrongly angled barrier position, though the text says water should run past it. An artist following the drawing would leave it dry and weaken the lesson about barrier direction. *(layout or craft)*

Slips that would do no harm:

1. The change log says moving the break "evens out the two halves". Playtest times show the opposite: 19:26 and 15:07 now, against about 17:00 and 17:50 at the old spot. The covering message admits this, but the document does not. *(fact or figure)*
2. The covering message says thirteen of the 35 test cases are marked "Confirm". The document marks twelve. *(fact or figure)*
3. The raft ride from the mill to the fish ladder is given as about 11 seconds. The distance and speed give about 12. *(fact or figure)*

The verdict: A thorough, usable design document: the route, water levels, locked items and timings match the source files. Before art starts, fix the height limit under the raft, an unmarked open edge, the understated hint gaps and a runoff drawing that contradicts the text.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It tells outside artists exactly what cannot move and why, with positions, heights and clear drawings, and flags real gaps in the build before work starts. | It tells outside artists exactly what cannot move, with position, height and reason, and gives testers a complete water-level and access grid. | It tells outside artists exactly what cannot move and why, and gives testers a complete table of routes at each water level. |
| What holds it back | The raft-lane height limit is unsafe in shallow water, and the open-edge map misses part of the trailhead's east side. | The rock height allowed under the raft route is unsafe while the pond fills, and one open trailhead edge is missed. | Some art guidance is wrong or incomplete: rock height under the raft, an unmarked open edge, and missing runoff in the yard drawing. |
| Why this grade | Every template section is filled, the route is drawn clearly, and the current build is followed over the old outline. It catches problems most designers would miss. The errors are few and can be fixed with short edits. | Every section is filled in, the route is clearly drawn, and the document follows the current build. It also catches real problems in the source files. The few errors are local and quick to correct. | Every section is filled, the route is clearly drawn, and it catches real problems in the source files before artists start. The few wrong details are local and quickly fixed. Most professionals would deliver less. |

<details>
<summary>1 report that did not hold when checked</summary>

- The document says BANK\_01 serves the Pound and gives 'Swept to BANK\_01' as the intended result of stepping off the raft at MID beside stop 3. The workbook rule is that Juno goes to the nearest bank marker, which there is BANK\_02 on FL\_00. Section 5 drops the word 'nearest'. By the written rule this is a sequence break that skips the mill, and it should be an open item. It appears only as an 'if' inside one QA case, and not in section 13 or the message.
  - Dropped: The export ties BANK\_01 to the Pound and BANK\_02 to the ladder pools. Case 20 flags the skip risk, and N8 assigns it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the medians and slowest times for all 8 beats, both halves and the full mission from the playtest sheet: all match section 11 (19:26, 15:07, 33:51)
- Recomputed the fish ladder gaps, rises, the FL\_05 jump, the shed climb and the r15 FL\_04 position from the export: all correct
- Compared every HARD, SOFT and FREE row in the export with sections 9.1 to 9.3: none missing
- Checked the gate combinations, the route table, raft deck heights and jet timing against the mechanics workbook: correct
- Checked the VIEW\_02 clearance over RAIL\_01: about 7 cm, as stated
- Worked out raft ride times from the cable geometry: stop 1 to 2 is 11.0 s, stop 2 to 3 is 11.8 s
- Counted the QA cases marked Confirm: 12 of 35, not the 13 in the message
- Compared hint coverage with the objectives in the export: OBJ\_01, OBJ\_02, OBJ\_05 and OBJ\_08 have no hint
- Looked at all seven figures: the critical path is drawn and readable, but Figure 5 leaves some open edges unmarked
- Rendered the document: 23 pages, all template sections present

Inspector 2:

- Recalculated all beat, half and full-mission medians and slowest times from the playtest sheet: all match (19:26, 15:07, 33:51; slowest 22:10, 18:31, 39:25)
- Checked every HARD, SOFT and FREE entity in section 9 against the export for lock class, position, height and size: all match, with FL\_04 correctly given at its r15 position
- Recalculated fish ladder, raft, dock and shed gaps and rises from the export: all correct, including 2.5 m in r14 and 2.4 m in r15 at FL\_03 to FL\_04
- Checked the gate combinations, route table and wheel-turn table against the mechanics sheet: correct
- Checked the sweep return rule against the bank marker positions: the document departs from the workbook
- Compared the red 'no blocker' edges in Figure 5 and N4 with the plan and the export's blockers: the trailhead's east side is missing
- Compared Figure 7 with the runoff text and decision D8: ANCH\_01 is drawn with no runoff
- Listed the objectives that have a hint in the export: four have none, and the document names only one
- Counted the QA cases by status: 35 in total, 23 Expected and 12 Confirm
- Checked raft ride times and walking distances: the beat 6 ride and the beat 2 walk are slightly off
- Checked the VIEW\_02 line over RAIL\_01: the 7 cm clearance is right
- Rendered the document: 23 pages, all template sections present, figures readable

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Neon (Google): 25 minutes**. Thorough and well organized, but two errors would mislead the teams using it: artists get unsafe clearance around a rock under the raft path, and testers are told to expect missing hints.
  - Correct the art rules to show the rock sits under the raft path and require full shallow-water clearance so the raft cannot hit it. (10 minutes)
  - Update the hint notes, open issues, and testing checklist so they list all four tasks without hints, preventing testers from logging false failures. (15 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 35 minutes**. The LDD is complete, well organised and faithful to r14, and art, QA and curriculum can work from it. Two of the four faults would send artists and QA wrong, so they need fixing before handover.
  - Fix the raft-lane advice: ROCK\_03 sits in the lane, and the raft floats in as little as 0.5 m of water, so 'keep below z 2.5' is unsafe; move the rock and correct the rule. (10 minutes)
  - Correct the hint claims in beat 2, beat 4, the LR-07 row, QA case 34 and N5: only five of the nine objectives have hints, not eight. (20 minutes)
  - Change the mill-to-fish-ladder raft ride in beat 6 from about 11 s to about 12 s. (2 minutes)
  - Fill the blank 'By' cell in the change log for version 1.0 with the document author's name. (3 minutes)
- **GPT-6.1 Terra (OpenAI): 55 minutes**. The current art guidance could obstruct the raft, and the hint test would give QA false failures. The author field and approximate ride time can remain as they are.
  - Correct the raft-lane clearance and ROCK\_03 guidance, including the art overlay, for every water level at which the raft can move. (30 minutes)
  - Correct which objectives have hints, flag the missing ones, and update the QA test and related references. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Water states: G1 open + G2 open = MID 3.0 m (start); G1 closed + G2 open = LOW 0.4 m; G1 open + G2 closed = HIGH 5.0 m; both closed = level holds (in play only LOW or HIGH can be held). From Mechanics sheet and WTR\_01.
   - The work **differs, and the work is right**: States match, but gates answer mid-change, so water can also be held part-way, as the document says.
2. Access by level: LOW only = Pound bed, S\_02, DOOR\_01/wheel pit with HW\_01 and FN\_02, and LAD\_01 once kicked down (raft grounded, 0.4 m &lt; 0.5 m). MID = raft to LND\_01 and DCK\_02 (deck 3.3, rise 0.3); balcony (gate shut, 2.3 m up) and FL\_00 (2.5 m up) are out of reach, over the 1.8 m climb. HIGH = raft (deck 5.3) to LND\_02, BALC\_01 (0.3) and FL\_00 (0.5); the mill dock and main floor are under 1.4 m of water, so FN\_03 is closed.
   - The work **agrees**
3. Critical path order: A talk to Odile > S\_01 (8 NTU) > close G1, LOW > S\_02 (210 NTU) and HW\_01 > back up West Stair, CP\_03 > open G1, MID > raft to DCK\_02 > STAIR\_02 to gate room > fit handwheel, close G2, HIGH, CP\_04 > balcony, raft to FL\_00 > FL\_01 to FL\_04, S\_03 (14 NTU) > EB\_01, claim culvert > GATE\_03 > wattles on ANCH\_02, 03 and 05 > RAIN\_01 reads 28 NTU (pass is 50 or less) > END\_01.
   - The work **agrees**
4. r14 supersedes the February outline: three samples, not four; handwheel in the wheel pit, not the Gauge House locker; bell break at CP\_04 in the gate room, not the mill dock; two spill jets (2.0 s on, 3.0 s off), not three; five wattle anchors with three good, not four.
   - The work **agrees**
5. Metrics check: fish ladder gaps are 1.8, 2.0, 2.2 and 2.5 m, each rising 0.6 m. FL\_03 to FL\_04 at 2.5 m is over the 2.4 m critical path limit (open item O1: FL\_04 moves 0.1 m west in r15 and art builds to that position). Optional FL\_02 to FL\_05 is 2.8 m against 2.9; shed roof climb is 1.7 m against 1.8.
   - The work **agrees**
6. Playtest medians by beat (slowest): 2:08 (2:21), 3:42 (4:33), 7:40 (9:05), 3:28 (4:17), 2:50 (3:11), 5:05 (6:11), 2:55 (3:28), 7:11 (9:07). Beats 7 and 8 have 11 testers because P09 left after beat 6.
   - The work **agrees**
7. Timing against LR-08: median full run is 33:51 for the 11 who finished (slowest 39:25), inside 30 to 36 minutes. Start to bell break median is 19:26 for 12 testers (19:19 for the 11), and bell break to end is 15:07, both within 20 minutes. Adding beat medians gives 34:59, 19:48 and 15:11, with the same result.
   - The work **agrees**
8. Art lock classes from gp\_lock: 60 HARD, 15 SOFT, 5 FREE and 19 logic-only entries. HARD includes the three view cones: mill roof from the trailhead, culvert plume from the crest walk, fish ladder from the balcony.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
