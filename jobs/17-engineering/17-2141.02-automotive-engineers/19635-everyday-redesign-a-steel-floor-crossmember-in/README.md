# Redesign a steel floor crossmember in aluminum

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 19635

> **O\*NET task:** Design vehicles that use lighter materials, such as aluminum, magnesium alloy, or plastic, to improve fuel efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert a shuttle bus's standard steel floor crossmember to a lighter aluminum one, delivering a shop-ready fabrication drawing and the supporting strength, stiffness and weight calculations. |
|:---|:---|
| Employer (invented) | Pryor Creek Coach Works, Billings, MT |
| To hand over | Fabrication drawing (PDF and DXF) and Excel calculation workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **55 minutes**, so 93.5% of a person's time is saved (three judges: 55 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Turner <dturner@pryorcreekcoach.com>  
> **To:** Liam Castro <lcastro@pryorcreekcoach.com>  
> **Cc:** Silvia Burton  
> **Date:** Tuesday, August 18, 2026, 10:52 AM  
> **Subject:** aluminum floor crossmember, CM-28
>
> Liam,
>
> Between meetings so this is quick. The Gallatin Valley bid gets scored on fuel economy and the CM-28 is too heavy. Sales promised them a lighter floor. I need the standard steel crossmember, 41-2207, redesigned in aluminum. I told sales at least 350 lb off per bus.
>
> New part number is 41-2307. It has to drop in where the steel one goes: same floor height, same frame mounts, same seat tracks, same sill joint, same harness holes. Only the 41-2207 stations change. Wheelhouse, stepwell and lift bay stay steel for now.
>
> Pick a section off the Magic City stock list. No custom extrusion, we don't have time for a die. Lightest one that passes DS-014 and fits. If the risers can go away, get rid of them.
>
> What I need from you:
>
> 1. Fabrication drawing of 41-2307 on our B-size border, PDF and DXF. Complete enough that Juan can cut, drill and weld from it without walking up here.
> 2. Calc workbook (Excel) behind it: loads, the sections you looked at, stress and deflection on the one you picked, and weight saved per crossmember and per bus.
>
> Both go to Silvia for checking Thursday morning. Opal orders metal off your drawing that afternoon, so get the cut length and the stock item right.
>
> Attached: the old drawing (PDF and DXF), the mount section, Aaron's layout and loads, DS-014, the stock list and a blank border.
>
> Thanks, running to the next one.
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [41-2207\_RevD\_crossmember\_steel.dxf](inputs/41-2207_RevD_crossmember_steel.dxf) · CAD drawing (DXF), 88 KB
- [41-2207\_RevD\_crossmember\_steel.pdf](inputs/41-2207_RevD_crossmember_steel.pdf) · PDF, 290 KB
- [41-9014\_RevB\_floor\_mount\_section.pdf](inputs/41-9014_RevB_floor_mount_section.pdf) · PDF, 314 KB
- [CM-28\_floor\_layout\_and\_loads.xlsx](inputs/CM-28_floor_layout_and_loads.xlsx) · Excel workbook, 9 KB
- [DS-014\_RevC\_aluminum\_body\_structure.pdf](inputs/DS-014_RevC_aluminum_body_structure.pdf) · PDF, 6 KB
- [Magic\_City\_Metals\_aluminum\_stock\_2026-08.xlsx](inputs/Magic_City_Metals_aluminum_stock_2026-08.xlsx) · Excel workbook, 9 KB
- [PCCW\_B-size\_border.dxf](inputs/PCCW_B-size_border.dxf) · CAD drawing (DXF), 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [41-2307\_calculations.xlsx](output/41-2307_calculations.xlsx) · Excel workbook, 99 KB
- [41-2307\_RevA\_crossmember\_aluminum.dxf](output/41-2307_RevA_crossmember_aluminum.dxf) · CAD drawing (DXF), 117 KB
- [41-2307\_RevA\_crossmember\_aluminum.pdf](output/41-2307_RevA_crossmember_aluminum.pdf) · PDF, 424 KB

41-2307\_RevA\_crossmember\_aluminum.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="41-2307_RevA_crossmember_aluminum.dxf, page 1" width="420"></a>

41-2307\_RevA\_crossmember\_aluminum.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="41-2307_RevA_crossmember_aluminum.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Donna,
>
> The 41-2307 drawing (PDF and DXF) and the calc workbook are done and ready for Silvia. The new floor saves 392 lb per bus against the 350 you promised. That includes taking out all 22 risers; if they stayed, the saving would be only 334 lb.
>
> **Section:** Magic City IB-4-231, a 4 x 3 x 2.31 lb/ft I-beam in 6061-T6. It is the lightest on their list that passes DS-014 and fits. With the .250 mount pad it fills the 4.25 in from pad face to floor exactly.
>
> | | 41-2307 | Limit or old part |
> |---|---|---|
> | Sill movement, 1 g | 0.122 in | 0.140 in |
> | Bending stress, 3 g | 12.5 ksi | 19.5 ksi |
> | Fatigue at mount holes | 4.2 ksi | 6.0 ksi |
> | Installed weight, each | 19.1 lb | 54.7 lb with risers |
>
> Sill movement decides the section. The lighter 4 in shapes all move too much.
>
> **For Opal, per bus:**
> - **Beam:** IB-4-231, cut 91.00 in. The old tube was 91.12. She needs 4 sticks of 25 ft for 11 pieces.
> - **End plates:** FB-250-6, cut 4.19 in. She needs 1 stick of 12 ft for 22 pieces.
>
> **To settle before metal is cut or drilled:**
> 1. **Can we get nuts on under the frame pads?** The mount bolts now sit .81 in either side of the beam web; the old ones were 2.12 in out. That puts them over the frame outrigger, and 41-9014 doesn't give its width. Someone should check a chassis, because the hole pattern may have to move.
> 2. **Will Silvia accept the top weld?** DS-014 calls for a fillet all around the end plate, but a fillet on top would hold the floor up. I drew a bevel weld ground flush there.
> 3. **Who covers seat belt pull?** It isn't in Aaron's loads or DS-014, so I didn't check it. The seat track now uses a through bolt instead of a rivet nut.
>
> **Smaller items:**
> - The harness grommet needs a fit check on the thinner .15 web.
> - 41-9014 still shows the steel part and risers, so it needs a revision.
> - Mount and sill bolts are not in either weight.
> - I put L. Castro as drawn by. Dates, ECN, checked and approved are blank.
>
> Files are in output/:
> - 41-2307_RevA_crossmember_aluminum.pdf
> - 41-2307_RevA_crossmember_aluminum.dxf
> - 41-2307_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 0 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The beam choice, cut length, fit, strength and weight saving all hold up, so metal can be ordered. But the shop was to build without asking questions, and one weld preparation is missing from the drawing.
  - Add the angle and depth of the sloped edge to be cut on the beam's top flange before welding, then reissue both drawing files. (12 minutes)
- **15 minutes** (counts). The beam choice, cut length, fit, strength and weight saving all hold up, so metal can be ordered. But the shop was meant to build without asking questions, and one weld's edge preparation is not spelled out.
  - Add the sloped edge cut needed before welding the beam's top flange to the end plate, with its angle and depth, to both the PDF and DXF drawing. (15 minutes)
- **15 minutes**. The beam choice, cut length, stock item, strength and weight saving all hold up, so metal can be ordered. But the shop was meant to build without asking questions, and one weld preparation is not spelled out.
  - Add the angle and depth of the sloped edge to be cut on the beam's top flange before welding, then reissue the drawing in both PDF and DXF. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The weld joining the beam's top flange to the end plate needs a sloped edge cut on the beam first, but the drawing never gives its angle or says to cut it. The welder must guess from the picture or ask. *(missing)*

Slips that would do no harm:

1. The workbook's overall length check adds an unexplained .005 in to the 91.62 in space between sills so that it reads OK. It should use 91.62 and say the soft tape compresses. The part still fits. *(reasoning or advice)*
2. The drawing leaves the drafter's date blank, and the Rev A line has no date or change-order entry. The company's other drawings fill these in. *(missing)*

The verdict: The design is sound: it picks the lightest stock beam that passes, removes the risers, gets the cut length right and saves about 392 lb per bus. The drawing needs the top weld's edge preparation specified before the shop can build from it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the correct lightest stock beam, removes the risers, gets the cut length right, and backs every choice with traceable checks. | It picks the lightest stock beam that passes every rule, removes the risers, and gives the correct cut length and stock item for ordering. | It picks the lightest stock beam that passes every design rule, drops the risers, and proves about 392 lb saved per bus. |
| What holds it back | The top flange weld needs a beveled beam edge, but the drawing gives no angle or cutting instruction, so the shop must ask. | The drawing never states the bevel angle or tells the shop to cut it for the top flange weld, so the welder must ask. | The drawing never gives the bevel angle or tells the shop to cut it for the top flange weld, so the welder must ask. |
| Why this grade | The beam, cut length and 392 lb saving are right, so metal can be ordered. It flags open risks honestly for the checker. The missing bevel angle is a quick fix at checking, and many engineers would leave more gaps. | The right beam is chosen, it fits the fixed height, and it saves about 392 lb per bus against 350 promised. Open risks are flagged for the checker. The missing bevel instruction is a quick fix at checking. | The beam choice, cut length and weight saving are right, and open questions are flagged for the checker. One weld preparation detail is missing, which the Thursday check would catch and fix in minutes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The beam choice, strength figures, weight saving and metal order are sound, so ordering can go ahead. The shop still lacks one cutting instruction and full bolt details, and nut access under the frame pads is unproven.
  - Look under a chassis to confirm nuts and a wrench fit beneath the frame pads at the new bolt positions, before any holes are drilled. (30 minutes)
  - Add the angle, depth and a cutting instruction for the sloped edge on the beam's top flange, in both drawing files, once the checker accepts that weld. (15 minutes)
  - Add the required grade and coating to the seat track bolt note, and call out washers and their sizes at the bolted joints, in both drawing files. (10 minutes)
- **55 minutes** (counts). The beam choice, cut length, strength figures and weight saving hold up, so metal can be ordered. The shop drawing still lacks one weld preparation and some bolt details, and bolt access at the frame is unproven.
  - Check on a real chassis that nuts and a wrench fit under the frame pads at the new bolt positions, before any beam is drilled. (30 minutes)
  - Add the angle, depth and a cutting instruction for the sloped edge on the beam's top flange, on both PDF and DXF, so the shop can weld it. (15 minutes)
  - State the seat track bolt's grade and coating, and call for washers at the bolted joints, in the drawing notes on both PDF and DXF. (10 minutes)
- **55 minutes**. The beam choice, cut length, strength figures and weight saving hold up, so metal can be ordered. The shop drawing needs a weld preparation instruction and full bolt details, and bolt access must be confirmed before drilling.
  - Look at a chassis to confirm nuts and a wrench can reach the relocated frame mount bolts, before anyone drills the beams. (30 minutes)
  - Add the cut angle, depth and a clear instruction to slope the beam's top flange end before welding, in both the PDF and DXF drawings. (15 minutes)
  - Complete the bolt notes: state Grade 8 with zinc flake coating for the seat track bolt, and call out the standard washers at each joint. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The top weld needs the end of the beam's top flange cut to a slope first. The drawing shows this only as a small picture and symbol, with no angle and no instruction to cut it, so the shop would have to ask. *(missing)*
2. The seat track bolt is called out by size only, though the company standard requires Grade 8 with zinc flake coating. The drawing also never calls for washers at any joint, so an assembler could fit the wrong hardware. *(missing)*

The verdict: The beam choice, cut length, strength and stiffness figures and the 392 lb per bus saving all hold up, and open questions are stated plainly. The drawing still needs the top weld's edge preparation and full seat bolt and washer callouts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the right stock beam, removes the risers, and proves it with a linked workbook covering every beam shape on the stock list. | It picks the lightest stock beam that passes and fits, removes the risers, and backs this with linked, cross-checked calculations. | It picks the lightest stock beam that fits and passes, removes the risers, and proves a 392 lb saving with traceable, linked calculations. |
| What holds it back | The drawing leaves the top bevel preparation, washers and seat track bolt grade unspecified, so the shop would have to ask. | The drawing gives no bevel angle or cutting instruction for the top weld, and leaves out seat bolt grade and washers. | The drawing leaves the top weld's edge preparation and some bolt and washer details unstated, so the shop would have to ask. |
| Why this grade | The beam choice, cut length, ordering quantities and weight saving are right and well proven, and real fit risks are flagged early. The missing weld and hardware callouts are quick fixes at Thursday's check. | The beam choice, cut length and weight saving are right, so metal can be ordered. Real risks are flagged openly. The missing weld-preparation and hardware notes are quick fixes at the planned check. | The beam, cut length, weight saving and fit are right, and real risks such as nut access are flagged early. The missing weld-preparation and hardware notes are quick fixes at Thursday's check. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the loads independently at the 23 in tributary (station 7): sill load 312 lb, track load 172 lb, mount moment 9,289 lb-in, reaction 519 lb. The workbook matches.
- Recomputed the IB-4-231 properties and checks: I = 5.62 in4, sill movement 0.122 in against 0.140, net bending 12.5 ksi against 19.5, hole fatigue 4.2 ksi against 6.0. The workbook matches, and its step integration agrees.
- Checked the section choice against the stock list: every lighter shape that fits the 4.25 in stack fails sill movement or another DS-014 limit. IB-4-231 is the lightest that passes.
- Checked the DS-014 buckling ratios, bolt count, edge distance, spacing, washer clearance, harness hole rules, weld leg and weld-to-mount distance. All are met, apart from the ground-flush top weld that the message discloses.
- Checked the fit: 4.00 beam plus .250 pad = 4.25. The 91.00 cut plus two .25 plates = 91.50. The end plate bottom at 4.19 stays above the keep-out line. The 34.00, 29.00, 16.00, 1.50 and 4.50 x 1.50 patterns carry over from 41-2207.
- Measured the DXF model space: beam, plates, holes and pads are at full scale and in the right places, and dimension values are live and agree with the geometry. The PDF matches the DXF.
- Recomputed the weights: 18.7 lb welded, 19.1 lb installed against 54.7 lb for steel with risers, 392 lb per bus for 11 parts, and 334 lb if the risers stayed. All correct.
- Checked the stock quantities: 3 beams per 25 ft stick gives 4 sticks, and 22 end plates come from one 12 ft bar. Correct and in stock.
- Viewed the full drawing and enlarged crops of most views and details, plus the workbook Summary page. All of it was legible. Found gaps in the top weld callout and the fastener notes.

Inspector 2:

- Worked out loads, reaction, moment and sill movement independently at 23 in tributary: 519 lb, 9,289 lb-in, 0.1218 in. All match the workbook.
- Recalculated the whole workbook in LibreOffice: no differences from the saved values and no errors.
- Compared all 32 beam shapes in the section study with the Magic City list: sizes and weights match. Only angles and flat bar are left out, and the sheet says so.
- Section choice: IB-4-231 is the lightest shape that meets the DS-014 stress, fatigue, 0.140 in movement and buckling limits, the 4.25 in height and the bolt balance rule.
- Checked holes, edge distances, spacing, washer clearance, harness hole position, weld size and weld-to-mount distance against DS-014: all comply. The one departure, the ground-flush top weld, is stated for Silvia to accept.
- Weight: 18.7 lb welded, 19.1 lb installed, 35.6 lb saved each, 392 lb per bus (334 lb if risers stayed). All confirmed.
- Cut length and metal: 91.00 in beam plus two .25 plates gives 91.50. Three pieces per 25 ft stick means 4 sticks; 22 end plates fit one 12 ft bar. Confirmed.
- Measured the DXF geometry: hole positions, diameters, plate sizes, pads and weld details match the dimensions shown. The file opens with no audit errors.
- Compared interfaces with 41-2207 and 41-9014: 34.00 mounts, 29.00 track, 16.00 harness holes 1.50 below floor, 4.50 x 1.50 sill pattern and floor height are all kept.
- Read the drawing at high zoom: views, section direction, details, notes, parts list (32 bushings) and title block are legible and consistent.
- Checked the message against the files: its figures and open items agree with the drawing and workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing load: LC1 at station 7 (143 in), tributary 23.0 in. Each sill point carries about 312 lb at 1 g: (58+15) x 23/12 = 139.9 lb plus half of (64+2x200) x 23/31 = 172.1 lb. Another 172.1 lb lands at each seat track, plus about 0.77 lb/in spread load. Mount reaction is about 519 lb.
   - The work **agrees**
2. Peak moment is hogging, at the body mount centerline (28.75 in overhang from 17.00 to 45.75): about 9,290 in-lb at 1 g and 27,900 in-lb at 3 g. LC2 gives only about 4,200 in-lb at 1 g, so it does not govern.
   - The work **agrees**
3. Section: Magic City item IB-4-231, AA std I-beam 4 x 3 x 2.31 lb/ft, 6061-T6, ASTM B308. It is the lightest stock section that fits and passes. Every lighter section 4 in deep or less fails the 0.140 in limit (for example CA-4-174 about 0.18, CS-4-216 about 0.164, RT-4-2-125 about 0.23). The 5 in channel CA-5-221 is lighter (2.21 lb/ft) but is too deep for the 4.25 in pad-to-floor space.
   - The work **agrees**
4. Deflection at the sill at 1 g: about 0.122 to 0.125 in (I = 5.62 with fillets, 5.46 without) against the 0.140 in limit. Stiffness governs. The steel part moves about 0.12 to 0.13 in.
   - The work **agrees**
5. Bending stress at 3 g at the mount: about 10 ksi gross, about 12.5 to 13 ksi net with two .406 holes in the bottom flange, against 19.5 ksi (38/1.95 governs over 35/1.5 = 23.3). Net 1 g fatigue range is about 4.2 to 4.4 ksi against 6.0 ksi. A weld at the mount is barred by DS-014 4.1 and would also exceed 1.8 ksi.
   - The work **agrees**
6. Stack and cut length: 4.00 in beam + .250 pad 26-0311 = 4.25 in, so the floor height holds and both risers 41-2212 and the welded feet go away. Overall length stays 91.50 +.00/-.12. With .25 end plates the beam is cut at 91.00 in, giving 3 pieces per 25 ft stick and 4 sticks per bus.
   - The work **agrees**
7. Holes carried over or adapted: mounts at +/-17.00 with at least four .406 holes each through the bottom flange (gage about 1.50 to 1.75). Seat track .344 holes at +/-14.50, moved about .67 to .88 off the web centerline because the old hole on center would hit the web. Harness 1.50 dia holes in the web at +/-8.00, 1.50 below the top. End plate 4 x .406 at 4.50 x 1.50, first row .75 below the top.
   - The work **agrees**
8. Weight: new part about 18.6 to 18.7 lb against 49.5 lb steel plus two 2.6 lb risers (54.7 lb). Net saving is about 35.7 lb per station after two .20 lb pads, or about 393 lb per bus for 11 stations (about 396 lb without the pads). This beats the 350 lb promise.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
