# Write bindery set-ups for five work orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Print Binding and Finishing Workers](../README.md) › everyday assignment for O\*NET task 19453

> **O\*NET task:** Read work orders to determine instructions and specifications for machine set-up.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn five transit agency print work orders into machine set-up forms for the cutter, folder, creaser, booklet maker and perfect binder, ready for the night crew. |
|:---|:---|
| Employer (invented) | Angeles Basin Transit Authority, Print and Distribution Services, Los Angeles, CA |
| To hand over | Excel workbook of 13 set-up forms |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **8 minutes**, so 98.1% of a person's time is saved (three judges: 8 minutes, 8 minutes, 10 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 10 minutes; GPT-6.1 Terra: 10 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Raymond Carr, Bindery Supervisor <raymond.carr@angelesbasintransit.org>  
> **To:** Cheyenne Anderson <cheyenne.anderson@angelesbasintransit.org>  
> **Date:** Monday, April 13, 2026, 7:12 AM  
> **Subject:** Set-up forms for five work orders, needed before nights start Wednesday
>
> Cheyenne,
>
> Five work orders come to us this week: 26-1142, 1147, 1150, 1158 and 1163. Jorge Mills and Sara Edwards run them on nights starting Wednesday 4/15. I want every machine set-up written before they touch a skid.
>
> Read the work orders against Stephen's layouts and give me one Excel workbook on our BND-14 form:
>
> - One filled form per machine run, covering every operation on the five tickets. Text and cover get separate cutter forms. P-1 and T-1 share a form.
> - One tab per form, named with the WO number, machine and component (26-1163 C-2 Text). Put them in ticket order, then operation order.
> - Cutter forms carry the full program in sequence, with the edge at the back gauge and the gauge setting for every cut.
> - Folder forms carry every plate, including the ones you deflect, and the plies at every nip.
> - Each form prints on one letter page. They get taped to the machines.
>
> Use the mic averages for the lots on the tickets, not the nominal caliper. Our starting settings are in the make-ready standards. Your 26-0987 forms from March are attached. That is the level of detail I expect, every time.
>
> Put real numbers in the boxes. "Per ticket" and "see layout" are not settings. Jorge and Sara should be able to set each machine from its form alone and know what to measure on the first-offs. Leave "Set by / shift" and "First-off OK" blank for them.
>
> Name the file BND-14_setups_2026-04-15.xlsx.
>
> Raymond

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BND-14\_setup\_form\_blank.xlsx](inputs/BND-14_setup_form_blank.xlsx) · Excel workbook, 14 KB
- [Bindery\_makeready\_standards.pdf](inputs/Bindery_makeready_standards.pdf) · PDF, 5 KB
- [Press\_layouts.pdf](inputs/Press_layouts.pdf) · PDF, 11 KB
- [Stock\_receiving\_mic\_log.xlsx](inputs/Stock_receiving_mic_log.xlsx) · Excel workbook, 7 KB
- [WO\_26-0987\_setup\_filed.pdf](inputs/WO_26-0987_setup_filed.pdf) · PDF, 35 KB
- [Work\_orders\_26-1142\_to\_26-1163.pdf](inputs/Work_orders_26-1142_to_26-1163.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BND-14\_setups\_2026-04-15.xlsx](output/BND-14_setups_2026-04-15.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Raymond,
>
> The BND-14 workbook is done: 13 forms, one tab each, in ticket then operation order. Each prints on one letter page. Only "Set by / shift" and "First-off OK" are blank.
>
> | WO | Forms |
> |---|---|
> | 26-1142 | C-2, F-1 |
> | 26-1147 | C-2, F-1 |
> | 26-1150 | C-2, F-1 |
> | 26-1158 | C-2 Text, C-2 Cover, B-1 |
> | 26-1163 | C-2 Text, C-2 Cover, CR-1, P-1/T-1 |
>
> Banding and carton counts are in the pack-out box on the last machine form for each job.
>
> **Please decide before 26-1158 runs**
> - Do you want the 80# gloss cover creased? The folder standards call for a pre-score on any cover stock, but this cover folds on B-1 and the ticket has no CR-1 operation. I followed the ticket, since the fold runs with the grain. The B-1 form tells them to stop and call you if the spine cracks. If you want it creased, use one crease at 5.625, matrix 1, channel .040, and I'll add a form.
>
> **Settings to know about**
> - **26-1147 folder:** the last fold is on plate 4, with plate 3 deflected. Plate 3 is above and would turn the front cover in, side B out. I worked this out on paper, so have them check the first folded piece.
> - **26-1150 folder:** all four parallel plates are set, then RA 1 at 9. The right-angle fold goes through 5 plies, so the score wheel is on at 9.
> - **26-1142 cutter:** the four lines separate at cuts 5 and 6, and the form shows where each line lands. Line 117 has to be checked as Rev. 1.
> - **26-1163 spine:** it works out to 0.6272 and sets at 0.625, which matches the 5/8 art.
> - **26-1163 spares:** there are only 32 spare text blocks over the 1,200, so make ready on scrap.
>
> **Stock timing:** 26-1163 doesn't reach the bindery until 4/16, so it can't run Wednesday night. 26-1150 and 26-1158 are due in on 4/15.
>
> **What I assumed**
> - Skids are loaded side A up, as the layouts show. The piece positions on the cutter forms depend on it.
> - "Set-up written by" is C. Anderson, as on the March forms, and the date written is 4/13/2026.
> - Unused program steps are marked n/a, per the standards. The March forms left them blank.
> - Run counts are everything delivered. The good count needed is in Notes on the folder, booklet and binder forms.
>
> The file is output/BND-14_setups_2026-04-15.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 0 |
| Without it | 8 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The measurements, cut order and folder settings match the tickets and shop standards. But every cutter form carries a loading note that contradicts its first cut, and the night crew working from it could spoil a stack.
  - On all seven cutter forms, change the loading note so the stack's marked corner starts at back left, not near left, to agree with the first cut. (6 minutes)
- **8 minutes** (counts). The settings, counts and fold plans match the tickets and shop standards. But every cutter form tells the night crew to load the paper the wrong way round for its first cut, which could spoil stock.
  - On all seven cutter forms, change the loading note so the stack's marked guide corner starts at back left, not near left, matching the first cut. (8 minutes)
- **8 minutes**. All thirteen set-ups are there, and the settings agree with the tickets, layouts and standards. But the cutter forms' loading note contradicts their first step, and a night crew following it could spoil stock.
  - On all seven cutter forms, change the loading note from guide corner "near left" to "back left", so it agrees with the first cut, then check the printout. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. All seven cutter forms say to load the stack with its guide corner "near left", but step 1 puts the side-guide edge against the back gauge. The corner must start at back left; loaded as the note says, the first cut would be wrong. *(reasoning or advice)*

The verdict: All thirteen set-up forms are complete, one page each, and their cut, fold, stitch, crease and binding settings check out against the tickets and shop standards. The one fault is a loading note on every cutter form that contradicts the first cut.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | better |
| What it does best | All thirteen machine forms carry correct, worked-out settings, including the less obvious choice of plate 4 for the last roll fold. | Every machine run has a complete one-page form with correct settings, including the roll fold's last fold correctly placed on plate 4. | All thirteen machine runs have real, correct settings, including the difficult fold plate sequence, whole-set lifts, stitch, crease and binding figures. |
| What holds it back | The loading note on all seven cutter forms puts the guide corner near left, contradicting step 1, which needs it at the back gauge. | All seven cutter forms tell the crew to load the guide corner near left, which contradicts step 1 and could spoil a first lift. | All seven cutter forms give the wrong loading corner, contradicting step 1 and risking a spoiled first lift if followed. |
| Why this grade | Cuts, lifts, folds, stitching and binding numbers check out and each form fits one page. One repeated loading note is wrong and needs correcting before nights, though the cutting steps themselves name the right edge. | All 13 forms are there, and the cut, fold, stitch and binding numbers check out against the tickets and standards. One wrong loading note repeats on every cutter form and must be corrected before the night shift starts. | The settings are complete, correctly calculated and usable at each machine. One repeated loading note is wrong and must be fixed before cutting, but the cutting program itself is right and the correction is quick. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The sizes, cuts, folds and binding settings check out against the tickets and standards. But every cutter form tells the night crew to load the paper the wrong way round, contradicting its first cut and risking ruined sheets.
  - On all seven cutter forms, change the loading note so the marked guide corner goes far left, matching the first cut, then reprint those pages. (8 minutes)
- **8 minutes** (counts). The machine settings, counts and folding steps check out against the tickets and shop standards. But every cutter form's loading note contradicts its first cut, and a night crew following it could ruin printed sheets with few spares.
  - On all seven cutter forms, correct the loading note so the marked guide corner sits far left, matching the first cut, then reprint those pages. (8 minutes)
- **10 minutes**. The measurements, cutting sequences, folds and binding settings check out against the tickets and standards. But every cutter form's loading note contradicts its first cut, and night operators working from the form alone could ruin a stack.
  - On all seven cutter forms, correct the loading note from "guide corner near left" to "far left" so it agrees with the first cut, then reprint them. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. All seven cutter forms say to load the stack with the guide corner near left, but cut 1 puts the side guide edge at the back, which places that corner far left. Followed literally, the note could cut the smaller sheets through the printing. *(reasoning or advice)*

The verdict: All 13 machine forms are complete, each fits one page, and the cutting, folding, stitching and binding settings check out. The one fault is a loading note on every cutter form that contradicts the first cut and should be corrected before use.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 13 forms carry real, correct numbers, including the tricky plate 4 fold, the score wheel, and where each timetable line lands after cutting. | Every machine run has a complete form with correct settings, including the tricky roll fold moved to plate 4 and the four-line split tracked. | Gauge, plate, lift and binder numbers all check against the tickets, including the hard roll-fold call of using plate 4 instead of plate 3. |
| What holds it back | All seven cutter forms say to load the guide corner near left, which contradicts cut 1 and could spoil sheets if followed. | All seven cutter forms say to load the guide corner near left, which contradicts cut 1 and could spoil a lift if followed literally. | Every cutter form's loading note puts the guide corner near left, which contradicts cut 1 and could spoil printed sheets if followed literally. |
| Why this grade | The settings I checked against the tickets, layouts and shop standards are right, and the cover-crease question is raised early. One wrong loading note, repeated on seven cutter forms, must be fixed before the night shift uses them. | All thirteen forms are filled with sound numbers and useful checks. One wrong loading note repeats on seven cutter forms, but the cutting steps themselves name the right edge, so it is a quick correction before use. | All 13 forms are there, filled with correct, usable settings and good first-piece checks. One wrong loading note repeats on seven cutter forms. The cut table contradicts it, so operators would likely catch it, but it needs fixing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scope: 13 tabs cover every machine operation on the five tickets, in ticket then operation order, with text and cover cutter forms separate and P-1/T-1 on one form. All labels match the blank form.
- Cutter programs (7 forms): recalculated every gauge setting from the layout margins, gutters and sheet sizes. All are correct, with the right edge at the back gauge and the guide or gripper edge first.
- Cutter piece positions: traced the turn at cut 6 on 26-1142 and 26-1163. Lines 33/48/117/204 and Books A-D land where the forms say, as do head and spine directions.
- Lifts: recalculated sheets per lift, number of lifts, last lift and lift height from lot mic averages and max heights, with whole sets for collated text. All are correct.
- Caliper, lot, stock and grain: matched to the mic log and tickets for all lots. No nominal or wrong-lot values found.
- 26-1142 folder: simulated the plates. 3.5/3.5/3.5 with plate 4 deflected gives a 4-panel accordion, cover out, plies 1-2-3-4-4.
- 26-1147 folder: simulated the plates. 10.4375, 3.4375, plate 3 deflected, plate 4 at 3.5 gives a roll fold with flap in and front cover out. Plate 3 would turn the cover in, as the form states.
- 26-1150 folder: simulated the plates. Four plates at 4.5 leave the cover face down, so RA 1 (above) at 9 puts the cover out with its head at the fold. 5 plies in, 10 out, score wheel on at 9, all correct.
- 26-1158 booklet maker: thickness 0.0546, No. 26 wire, draw 0.984, stitches 2.125 and 6.375, fold 5.625 and face knife 5.5 are all correct.
- 26-1158 cover pre-score: the conflict between the ticket and the standards is raised openly in the message, and the suggested matrix and position are right.
- 26-1163 creaser: positions 5.375, 5.625, 6.25, 6.5 and matrix 2 (.055) are correct.
- 26-1163 binder and trimmer: bulk 0.6072, spine 0.6272 set to 0.625, clamp, mill, glue, nip, trim-offs and 5 books per pile are all correct.
- Counts, carton pack-outs, ship-to splits, stock arrival dates and spares (32 blocks, 68 covers) agree with the tickets.
- Print check: converted the workbook to PDF and got 13 letter pages, one per form. No clipped or overlapping text, and only 'Set by / shift' and 'First-off OK' are blank.
- Message claims: form count, n/a steps, 26-1163 arriving 4/16 and good counts in Notes all match the workbook and inputs.

Inspector 2:

- Cutter programs: recalculated every gauge setting on all 7 C-2 forms from the layout margins, gutters and piece sizes. All agree.
- Lifts: recalculated sheets per lift, number of lifts, last lift and lift height from the lot mic averages and the standards. All agree, with whole sets kept on 26-1158 and 26-1163 text.
- Lots, calipers, stocks, grain, quantities, pack-out and delivery dates: checked against the tickets and the mic log. All agree.
- Folders: traced the fold direction through plates 1 to 4 and RA 1. The 26-1142 and 26-1150 accordions at equal stops, and the 26-1147 roll fold at 10.4375 / 3.4375 / deflect / 3.5, all put the cover out. Ply counts are right.
- B-1: thickness .0546, No. 26 wire, draw .984, stitches at 2.125 and 6.375, fold at 5.625 and face knife at 5.5. All right.
- CR-1, P-1 and T-1: creases at 5.375 / 5.625 / 6.25 / 6.5, matrix 2, bulk .6072, spine .625, glue, mill, dwell and 5 books per pile. All right.
- Where the pieces land after cut 6 on 26-1142 and 26-1163 text: worked out by rotating the layout with side A up. The positions stated on the forms are right.
- Skid loading note: compared with step 1 using the guide corner on the layouts. They conflict.
- Tabs, names and order: 13 tabs, all operations covered, in ticket then operation order. Only the two sign-off boxes are blank.
- Printing: converted the workbook to PDF and got 13 letter pages, one per form, with no cut-off text on the pages viewed.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. All 13 forms are complete, correctly ordered, calculated from the mic averages, and print one page each. Only the cutter load note contradicts its own first cut, so the stack would be loaded the wrong way round.
  - Correct the load note on all seven C-2 cutter forms from "guide corner near left" to "back left", so it matches step 1, where the side-guide edge goes to the back gauge. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 10 minutes**. The loading notes conflict with the cutter programs and could cause the first cuts to be made against the wrong edge.
  - Change the loading note on all seven cutter forms so the guide corner starts at back left, consistent with the first cut. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 13 tabs in this order: 1142 C-2, F-1; 1147 C-2, F-1; 1150 C-2, F-1; 1158 C-2 text, C-2 cover, B-1; 1163 C-2 text, C-2 cover, CR-1, P-1/T-1.
   - The work **agrees**
2. Cutter programs (gauge settings; step order may vary if all four sides are squared before splitting; first cut each way has side guide or gripper/lead edge at gauge, then the fresh edges). 1142: side guide 28.5, gripper 17.75, fresh 28.0, fresh 17.0, split 8.5, split 14.0. 1147: 28.4375, 17.875, 27.875, 17.25, 8.75, 8.5, 14.0625, 13.8125. 1150: 24.25, 18.75, 22.5, 18.0. 1158 text and cover: 11.625, 17.625, 11.25, 17.25, 8.75, 8.5. 1163 text: 11.75, 17.75, 11.5, 17.5, 8.75, 5.75. 1163 cover: 12.4375, 18.25, 11.875, 17.5, 8.75. From layout margins plus piece and gutter sizes.
   - The work **agrees**
3. Sheets per lift / lifts, from max lift height divided by lot mic average, rounded down to 25 or to whole sets: 1142 725 / 43 (.0047); 1147 575 / 23 (.0051); 1150 725 / 58 (.0041); 1158 text 666 = 74 sets of 9 / 21 (.0052); 1158 cover 300 / 6 (.0078); 1163 text 660 = 5 sets of 132 / 62 (.0046); 1163 cover 250 / 3 (.0100). Clamp 1,200 psi uncoated, 900 gloss text, 1,000 cover.
   - The work **agrees**
4. Folder 1142, 4 panel accordion: plates 1, 2 and 3 at 3.5, plate 4 deflected. Plies by nip: infeed 1, then 2, 3, 4, 4. 124,000 pieces. No score, 450 ft/min. Side A down. The four lines stay separate.
   - The work **agrees**
5. Folder 1147, 4 panel roll fold with flap trailing: front cover edge leads, side A down. Plate 1 at 10.4375 (3.5+3.5+3.4375), plate 2 at 3.4375, plate 3 deflected, plate 4 at 3.5. Plies 1, 2, 3, 3, 4. 52,400 pieces. With grain, so no pre-score. 400 ft/min, light powder. Checked by fold simulation: 3.375 flap ends up inside, covers outside.
   - The work **agrees**
6. Folder 1150: plates 1 to 4 all at 4.5 (plies 1, 2, 3, 4, 5), then RA fold at 9.0, plies 5 in and 10 out. Score wheel on, 9.0 from side guide, because the RA fold goes through more than 4 plies. Accordion folds run across the grain but 80# text needs no pre-score. With the cover panel leading and side A down, RA plate 1 (above) puts the cover outside.
   - The work **agrees**
7. Booklet maker 1158: 9 text sheets + cover = 9 x .0052 + .0078 = .0546 flat thickness, so No. 26 wire; wire draw .5 + 2 x (.0546 + .1875) = .984. Stitch centers 2.125 and 6.375 from head, 4.25 apart. Stitch/fold line 5.625 from lay edge, face knife 5.5 from spine, .125 face trim.
   - The work **agrees**
8. Rulebook 1163: 132 leaves x .0046 = .607 text bulk and clamp opening; + 2 x .0100 = .627, spine .625 to nearest 1/64, matching cover art. Creases at 5.375, 5.625, 6.25, 6.5 on the 11.875 cover, matrix 2. Mill .125, glue 350 F, side glue 3/16, nip .625 for 1.5 sec, glue stop 1/16, cool 2 hr. T-1: face 5.5 from spine, .125 off head, foot and face, 5 books per pile.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
