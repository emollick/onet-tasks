# Plan housing machining sequence and tools

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11959

> **O\*NET task:** Determine the sequence of machine operations, and select the proper cutting tools needed to machine workpieces into the desired shapes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the setups, cutting order and tool choices for machining 24 aluminum bearing housings on a customer's three-axis mill, using its existing tools. |
|:---|:---|
| Employer (invented) | Arroyo Toolpath Services, Los Angeles, CA |
| To hand over | Operation sheet and tool load (Excel workbook) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **30 minutes**, so 91.7% of a person's time is saved (three judges: 28 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Clark, Sawtelle Camera Support  
> **To:** Hiroshi Hayes <hiroshi@arroyotoolpath.com>  
> **Date:** Tuesday, December 8, 2026  
> **Subject:** Operation sheet for tilt bearing housing, SCS-2207-03 rev C
>
> Hi Hiroshi,
>
> We're going ahead with 24 of the tilt bearing housings on our VF-2. Before you start programming, please send me the operation sheet for the whole part, from sawn blank to ready for anodize.
>
> I need every setup in the order we'll run it, which side is up, and how the part is held and located. Under each setup, list every cut in sequence with the tool for it. Wayne will cut soft jaws and pull tools from this sheet.
>
> Some things to work to:
>
> - Pick tools from our crib. The list is from Friday's count. If the job needs a cutter we don't have, give me the exact size and what it's for, and I'll order it. Please keep that to what's really needed.
> - The whole job should fit in the 20 pockets at one time. T1 and T20 stay where they are. I don't want Wayne changing tools between setups.
> - We're using the 2-1/2 plate we have on the rack. Tell me what size to saw the blanks.
> - Extra setups are OK if the part needs them. Bore B has to be right on every piece, because the bearing goes straight in after anodize.
>
> No speeds and feeds yet. Those can come with the program.
>
> Please use your usual operation sheet. I've attached the blank with the top filled in. Fill in both tabs and send it back as Excel. I'm sawing Monday morning, so I need it by end of day Friday the 11th.
>
> Attached:
> - SCS-2207-03_RevC.pdf (the print), and the same sheet as a DXF
> - Mill_Tool_Crib_2026-12-04.xlsx
> - VF-2_Shop_Sheet.pdf
> - Operation_Sheet_SCS-2207-03_blank.xlsx
>
> Thanks,  
> Tammy Clark  
> Shop Manager, Sawtelle Camera Support, Inc.  
> Los Angeles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Mill\_Tool\_Crib\_2026-12-04.xlsx](inputs/Mill_Tool_Crib_2026-12-04.xlsx) · Excel workbook, 12 KB
- [Operation\_Sheet\_SCS-2207-03\_blank.xlsx](inputs/Operation_Sheet_SCS-2207-03_blank.xlsx) · Excel workbook, 8 KB
- [SCS-2207-03\_RevC.dxf](inputs/SCS-2207-03_RevC.dxf) · CAD drawing (DXF), 144 KB
- [SCS-2207-03\_RevC.pdf](inputs/SCS-2207-03_RevC.pdf) · PDF, 460 KB
- [VF-2\_Shop\_Sheet.pdf](inputs/VF-2_Shop_Sheet.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Operation\_Sheet\_SCS-2207-03.xlsx](output/Operation_Sheet_SCS-2207-03.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tammy,
>
> The operation sheet for SCS-2207-03 rev C is attached, with both tabs filled in.
>
> **Saw size:** 6.25 x 4.25, at full plate thickness. Crosscut the 12 in plate into 6.25 strips, then cut two 4.25 blanks from each strip. Eleven strips (22 blanks) fit on the first plate, and the twelfth comes off the second. I'd saw one more strip for two spare blanks, so Wayne can dial in the boring head on one.
>
> **To buy, one cutter:** keyseat cutter, .750 dia x .0625 wide, 1/2 shank, square corners. It cuts the ring groove in Bore B, which is .086 to .090 wide. The thinnest cutter in your crib is .094, too wide. It's only used in setup 5, so you can start the job before it arrives.
>
> **The five setups:**
>
> | Setup | Side up | Held in | Main work |
> |---|---|---|---|
> | 1 | Top | Serrated step jaws | Full outside profile, pocket, top holes, rough bores |
> | 2 | Bottom | Soft jaws | Face A, boss, seal bore, Ø1.875 bore, dowel hole P1 |
> | 3 | Right end | Soft jaws | Connector holes |
> | 4 | Front | One soft jaw, one hard jaw | Set screw hole F1 |
> | 5 | Top | Soft jaws | Groove, chamfer, then finish Bore B |
>
> **Bore B:** It is the last cut on the part, after F1 breaks through and after deburring. The part sits on face A, clamped lightly below the bore. Each piece is probed off the Ø1.875 bore, which is finished in the same setup as the boss and P1. Nothing gets tumbled after setup 5.
>
> **For Wayne:**
> - All 20 pockets are used, with T1 and T20 left where they are. There are no tool changes between setups, but there is also no open pocket for a spare.
> - All 8 ER16 chucks are used.
> - The job takes 7 of the 10 soft jaw blanks. Jaw cut sizes are in the first lines of each setup.
> - Use EM-112 for the pocket floor. EM-114 was bought for rev A, and its .125 radius is wrong for rev C.
>
> **Please check:**
> - I assumed EM-118 and EM-119 have flats for the side lock holders. If they don't, put them in the two spare ER32 chucks.
> - The 20 ft-lb clamp in setup 5 is my starting point. Gauge the first bore in the vise and again after unclamping. If it changes, clamp lighter.
> - "Prepared by / date" is blank on both tabs and still needs to be filled in.
>
> Speeds and feeds will come with the program.
>
> The file is `output/Operation_Sheet_SCS-2207-03.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 0 |
| Without it | 17 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The setup order, tools, saw size and bearing bore plan are sound and fit the shop. But jaws will be cut from this sheet, and the setup 3 ledges would miss the part's flat end.
  - Correct how the part is supported in setup 3: widen the jaw ledges past the rounded corners, or add a support bar under the flat end, before Wayne cuts those jaws. (12 minutes)
  - Add the edge where the bearing floor meets the 1.875 bore to the final hand-clean line, because setup 5 leaves a new burr there. (2 minutes)
  - Fill in the programmer's name and the date in the empty 'Prepared by / Date' box on both tabs. (1 minute)
- **17 minutes** (counts). The saw size, cutting order, tool choices and single tool to buy hold up. But the shop will cut holding jaws straight from this sheet, and one set would not support the part properly.
  - Correct the third setup's holding instructions so the part stands on its flat end, using a parallel or wider ledges; the specified ledges only meet the rounded corners. (15 minutes)
  - Add the edge where the bearing floor meets the smaller through bore to the final hand-cleaning line, because the last setup leaves a fresh burr there. (2 minutes)
- **18 minutes**. The order of work, tools, saw size and purchase are sound. But the shop cuts holding jaws from this sheet, and one set would support the part only under its rounded corners, so it could sit crooked.
  - Correct the setup 3 holding instructions so the part's flat end actually rests on something, using longer ledges or a parallel, and check that the jaws still have enough thickness. (15 minutes)
  - Add the edge where the bearing floor meets the 1.875 through hole to the final hand clean, because setup 5 leaves a fresh burr there. (2 minutes)
  - Fill in the programmer's name and the date on both tabs. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. In setup 3 the part stands on its left end on .40 wide jaw ledges, but those ledges fall entirely under the rounded R.500 corners. The flat end never touches them. The ledges must reach well past .500, or a parallel must support the flat. *(reasoning or advice)*
2. Setup 5 recuts the bearing floor after the bench deburr, leaving a fresh burr where it meets the Ø1.875 bore. The final hand clean lists only the groove and F1 edges. This edge should be added, since the print requires all burrs removed. *(missing)*

Slips that would do no harm:

1. The 'Prepared by / Date' box is blank on both tabs, though the customer asked for both tabs to be filled in. It needs the programmer's name and the date. *(missing)*

The verdict: A thorough, well-ordered plan: the critical bearing bore is finished last, the tools suit the part and fit the machine, and only one cutter must be bought. But the setup 3 jaws would not seat the part, and one bearing-floor edge is never deburred.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It gives a complete, workable five-setup sequence that cuts the critical bearing bore last, seated on face A, using crib tools plus one small purchase. | The setup order protects Bore B: it is finished last, off a probed reference bore, with every tool fitting the 20 pockets and available holders. | It finishes Bore B last under a light clamp, centered on the bore cut with the boss and pin hole, and orders only one cutter. |
| What holds it back | The setup 3 soft jaw ledges sit under the rounded corners, so the part's flat end is not supported as the sheet claims. | Setup 3 jaw ledges sit only under the rounded corners, so the part's flat end is unsupported and Wayne would cut those jaws wrong. | The setup 3 soft jaw ledges sit only under the rounded corners, so the part never rests on its flat end as stated. |
| Why this grade | The shop could saw blanks, pull tools and order the one missing cutter from this sheet. Depths, tool reach and part orientation check out. One jaw detail needs correcting and one burr note is missing, both quick fixes. | The shop could saw blanks, order the one missing cutter and pull tools from this sheet. One set of holding jaws needs correcting and one deburring note is missing, but both are quick fixes to a sound plan. | The shop could saw, order the cutter and load tools from this sheet. The sequence protects the critical bore. One jaw dimension needs correcting before cutting, and one burr is missed, but both are quick fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The plan, tool choices, saw size and cutter order are sound, and sawing can go ahead. But jaws cut from this sheet would not support the part in setup 3, and the probe would hit leftover stock in setup 2.
  - Redesign the support in setup 3: the jaw ledges touch only rounded corners, so the part needs a flat seat further in, such as a block or parallels underneath. (15 minutes)
  - Change how setup 2 finds its starting position: leftover sawn stock blocks the probe, so use the jaw and stop, or probe after that stock is cut away. (10 minutes)
  - Add a line to the final step to break the sharp edge left around the 1.875 hole when setup 5 recuts the bearing floor. (3 minutes)
- **30 minutes** (counts). The saw size, tool choices and order of work are sound. But Wayne would cut one set of jaws that cannot seat the part, one probing step would hit leftover stock, and one sharp edge is never removed.
  - Redesign the setup 3 jaw support so the standing part rests on the flat of its end, not its rounded corners, and correct the jaw dimensions Wayne will cut. (15 minutes)
  - Change how setup 2 finds its starting position: use the jaw and stop, or probe only after the overhanging sawn stock is milled away. (10 minutes)
  - Add a step after the last bearing floor cut to break and clean the new sharp edge at the 1.875 hole, without touching the finished bore. (5 minutes)
- **35 minutes**. The sequence, tools, saw size and cutter order are sound. But one setup leaves the part without a flat seat, another probes surfaces that are blocked, and one sharp edge is never removed.
  - Redesign the support under the part in setup 3, because the jaw ledges meet only its rounded corners, and correct the jaw dimensions before Wayne cuts them. (20 minutes)
  - Change how setup 2 finds its starting position, because leftover sawn stock blocks the measuring probe from reaching the finished end and sides. (10 minutes)
  - Add a step to smooth the sharp edge left where the bearing floor meets the center hole, since setup 5 recuts it after deburring. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Setup 3 stands the part on its left end on .40 wide jaw ledges. The rounded corners take up the outer .500 on each side, so the ledges touch only curves. The part has no flat seat; the support must reach further in. *(does not work)*
2. Setup 2 starts by probing the finished left end and sides, but leftover sawn stock still overhangs them by about .125 until step 3. The probe would hit that stock. Zero should come from the jaw and stop, or probing should follow its removal. *(does not work)*
3. Setup 5 recuts the bearing floor after bench deburring, leaving a fresh sharp edge where the Ø1.875 hole meets it. No later step breaks or cleans that edge, though the print requires all burrs removed and edges broken. *(missing)*

The verdict: The cutting order, tool choices, 20-pocket load, saw size and single cutter to buy are all sound, and the bearing bore is protected. But two setups cannot be run as written, one for seating and one for probing, and one edge is never deburred.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finishes Bore B last, after the set screw hole breaks through, in a light clamp, with every tool in 20 pockets and only one to buy. | It covers every feature with suitable crib tools in exactly 20 pockets, and leaves critical Bore B as the last cut, located from a finished bore. | It leaves the critical bearing bore until last, seated on face A, and fits the whole job into 20 pockets with one cutter to buy. |
| What holds it back | Setup 3 jaw ledges touch only the part's rounded corners, and setup 2 probes edges still covered by leftover sawn stock. | The setup 3 jaw ledges touch only the part's rounded corners, and setup 2 probes sides still covered by leftover stock. | The setup 3 jaw ledges only touch the part's rounded corners, so soft jaws cut from this sheet would not give a flat seat. |
| Why this grade | The saw size, tools, order of work and critical bore plan are sound and usable Monday. One jaw ledge, one probing step and one missed deburr need correcting, but these are quick fixes before programming. | The saw size, tool list, single purchase and bearing bore plan are sound and usable now. Two setup errors and a missed edge need correcting, but they are quick fixes that don't upset the overall plan. | A complete, usable plan with sound tool choices and good protection of the critical bore. One jaw design, one probing step and one missed deburr need correcting, but each is a quick fix within a sound sequence. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Saw size and plate yield: 6.25 x 4.25 leaves .125/side, .095 at -.06 saw error. 11 strips fit in 72 in and two 4.25 blanks fit across 12 in, so 22 blanks on the first plate. Correct.
- Setup 1 Z stack: Z0 is .440 above the step, the jaw top is at -.190, and the profile goes to -.020. .17 clearance, about .060 facing stock. Correct.
- Setup 2: P1 sign flip to X+1.750 Y+1.650, .315 facing stock, 1.265 depth for the Ø1.875, seal bore and boss sizes. All agree with the print.
- Setups 3, 4 and 5: part orientation, ledge to boss clearance (±1.6 against ±1.5), boss relief height (1.20 against 1.25) and Bore B above the .75 grip. All work.
- Cutter reach against depth for every tool, including EM-112 (1.625 reach, 1.500 pocket) and EM-118/119 (2.25 flute, 2.02 to 2.14 deep). All reach.
- Corner radii: R.313 pocket corners, R.060 pocket floor, R.030 max bearing floor. The cutters chosen can make them.
- Tap drills, tap depths and full thread for S, V, E2-E5 and F1 against the hole chart. All meet the print.
- Ring groove: the .750 x .0625 cutter (#206) clears the Ø2.559 depth with a 1/2 shank and cuts .086 to .090 in two passes. The crib's thinnest is .094. The purchase is justified.
- Bore B: the head range covers 2.4412. It is the last cut, after F1 and deburr, with no tumbling after. Chamfer Ø2.501 is correct.
- Tool Load: 20 pockets, T1 and T20 unchanged, 8 ER16 and 7 of 9 ER32 used, 7 of 10 soft jaws. The used-in-setups column matches the Operations tab.
- Every print feature (H, P1, S, V, E, F1, bores, groove, boss, pocket, profile) has an operation. The only gap found is one edge break.
- All five page images are readable, with no cut-off text.

Inspector 2:

- Z stack in setup 1 and 2 (2.50 plate, .060 off the top, .440 to the jaw step, .315 off the bottom, .170 clear of the jaws): adds up
- Saw size and plate yield (6.25 x 4.25, 11 strips, 22 blanks from the first plate): correct
- Every hole in the chart plus bore, groove, pocket, boss, seal bore and chamfer checked for a cutting step: all present
- Tool sizes, flute length and reach checked against the crib, including EM-112 (.060R, 1.625 reach) and RM-404: all suit the cuts
- Drill, tap and ream depths against print minimums and maximums, including chamfer lead: all meet the print
- Ring groove: crib cutters are .094 or wider, so a purchase is needed. .750 x .0625 (#206) fits, and the two-pass width and .633 location work
- Holder counts (7 ER32, 8 ER16, 2 side lock 3/4), 20 pockets, T1 and T20 fixed, 7 soft jaws: correct, and both tabs agree
- Part orientation and sign changes in setups 2, 3 and 4: correct
- Setup 4 boss relief and parallel heights (boss starts 1.25 above the bed, relief from 1.20): clears
- Setup 2 probing checked against the leftover sawn flange: the probe cannot reach the finished sides
- Soft jaw ledges checked against the part outline: setups 2 and 5 are fine, setup 3 ledges miss the flat of the left end
- Setup 5 grip height, chamfer diameter 2.501, semi-finish stock of .008 per side and Bore B aim size: correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sequence at bore B: hole F1 (Z1.415, dia .159) breaks into the bearing seat, which runs from Z1.100 to about Z1.730. F1 must be drilled and tapped before the final pass on bore B, or the burr and tap damage land in a +.0006 bore that print note 5 says must be burr free. A sound order is: bottom side first, top side with bore B left rough, F1 and right-end holes, then back on face A to finish bore B, the groove and chamfer. Other orders are acceptable if the finish bore follows F1. Finishing B first and deburring F1 by hand afterwards is weak.
   - The work **agrees**
2. Datums: face A, boss dia 3.000, seal bore, dia 1.875 bore and pin hole P1 belong in one setup, bottom up. Bore B is then finished seated on face A (perpendicular within .001 to A) with X0 Y0 probed from the dia 1.875 bore or another feature cut with the boss, because boss and P1 are held to dia .002 to B. Parallels or soft jaws must clear the .125 boss.
   - The work **agrees**
3. Saw size about 6.25 x 4.25 x 2.50 (roughly .10-.15 per side on 6.000 x 4.000 with a saw good to +/-.06). Height is 2.125 over the boss, so 2.50 plate leaves .375: about .03 faced off the boss side, .250 held in the step jaws and about .095 clearance between jaws and finished top.
   - The work **agrees**
4. Outside profile: 3/4 end mills with 2.25 LOC (EM-119 rough, EM-118 finish) reach the 2.155 needed to cut full height from the first setup, so there is no blend step (print note 6 allows .003). The 1.5 LOC end mills do not reach.
   - The work **agrees**
5. Pocket finish: EM-112, 1/2 dia, .060R, reach 1.625. Floor fillet is R.060 +/-.010, depth 1.500, corners R.313. EM-114 is .125R for the old revision A floor, EM-113 has only 1.0 reach, and EM-108/EM-111 are .030R.
   - The work **agrees**
6. To buy: one keyseat cutter narrower than the .086 +.004 ring groove, for example Woodruff #204, 1/2 dia x 1/16 (.0625) wide, cutting the groove in two axial passes. Radial depth is .059 and the groove ends .267 below the top face. The narrowest in the crib is 3/32 (.094), wider than the .090 maximum. Nothing else has to be bought.
   - The work **agrees**
7. Holes: bore B finished with boring head BH-601 (range 1.970-2.680, .016R insert under the R.030 max). P1 drilled 15/64 (DR-311) and reamed with RM-404 (.2500, cuts .2501-.2503), since .2490 and .2510 reamers miss the tolerance. Blind S1-S6: #29 drill, spiral flute TP-508. Blind V1-V4: #43 drill, spiral flute TP-503, which can also do E2-E5. F1: #21 drill, #10-32 tap. H1-H4: H drill DR-314, with C'bores .438 by 3/8 end mill EM-107. Spiral point taps are wrong for the blind holes. The #4-40 form tap with #38 drill is an acceptable alternative.
   - The work **agrees**
8. Carousel: the job fits in 20 pockets with T1 face mill and T20 probe fixed. One working count is exactly 20: face mill, EM-119, EM-118, EM-112, EM-107, spot drill, chamfer mill, 1.0 drill, H, 15/64, .2500 reamer, #29, #8-32 tap, #43, #4-40 tap, #21, #10-32 tap, boring head, keyseat cutter, probe. One #4-40 tap must serve both V and E holes if all of these are used.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
