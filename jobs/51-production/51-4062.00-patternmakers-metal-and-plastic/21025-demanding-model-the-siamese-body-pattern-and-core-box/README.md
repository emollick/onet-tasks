# Model the siamese body pattern and core box

[All jobs](../../../README.md) › [Production](../../README.md) › [Patternmakers, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 21025

> **O\*NET task:** Create computer models of patterns or parts, using modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build five 3D models of pattern equipment for a new brass fire-hose connection body, plus a sheet explaining the sizes and decisions. |
|:---|:---|
| Employer (invented) | Maspeth Standpipe & Brass Co., New York, NY |
| To hand over | Five STL models (two master pattern halves, two core box halves, one core) and a PDF model sheet of up to four pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 86 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket PAT-2641: Pattern and core box models, 3417 siamese body**
>
> **From:** Latoya Carlson, Pattern and Tooling (lcarlson@maspethstandpipe.com)  
> **Assigned:** Friday, April 10, 2026  
> **Needed:** Wednesday, April 15, 2026, start of shift
>
> Hi there,
>
> I'm so glad this one is coming to you. We have a new 3 x 3 x 4 two-way siamese body, part 3417, and it needs pattern equipment from scratch. Could you build the computer models for the whole set?
>
> Arthur will print the two master halves from your files. Zachary will pour the working pattern off them in aluminum, and Arthur will cut the core box directly from your box models. They both work straight from what you send.
>
> What I need back:
>
> 1. Five STL files, in inches, one solid body in each:
>    - `3417-MC.stl`, master pattern, cope half
>    - `3417-MD.stl`, master pattern, drag half
>    - `3417-BC.stl`, core box, cope half
>    - `3417-BD.stl`, core box, drag half
>    - `3417-CORE.stl`, the core as it comes out of the box
> 2. `3417_model_sheet.pdf`, four pages or fewer, for the bench and for Amber in Quality. Please show:
>    - views of each piece
>    - the main sizes, from the finished drawing through to the model, with the allowances you used and why
>    - the core prints, and how the working pattern sits in the 16 x 20 flask
>    - the rough casting weight, which Russell needs for the melt sheet
>    - anything you decided that Lauren, Zachary or I should know about before we spend the aluminum
>
> Keep every file on the drawing's origin and axes, so the pieces drop together when Arthur opens them. Any modeling software is fine. Gates and risers are Russell's, so leave those off.
>
> Everything we have is attached to the ticket: the drawing, our pattern standard, the card, layout and scrap log for the 2417 (the closest body we make), the shop equipment list, and the comments from everyone involved. We won't have time for a second round before the aluminum is poured, so please settle any open points yourself and tell me what you chose.
>
> Thank you so much. I know it's a big one, and I really appreciate the care you take.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [3417\_revC\_body.dxf](inputs/3417_revC_body.dxf) · CAD drawing (DXF), 172 KB
- [3417\_revC\_body.pdf](inputs/3417_revC_body.pdf) · PDF, 275 KB
- [LR-26-038\_2417\_layout.xlsx](inputs/LR-26-038_2417_layout.xlsx) · Excel workbook, 13 KB
- [PAT-2641\_activity.pdf](inputs/PAT-2641_activity.pdf) · PDF, 5 KB
- [PS-12\_rev7\_pattern\_standard.docx](inputs/PS-12_rev7_pattern_standard.docx) · Word document, 39 KB
- [equipment\_card\_2417.pdf](inputs/equipment_card_2417.pdf) · PDF, 3 KB
- [scrap\_log\_2025-01\_to\_2026-03.csv](inputs/scrap_log_2025-01_to_2026-03.csv) · CSV table, 10 KB
- [shop\_equipment\_2026-04.csv](inputs/shop_equipment_2026-04.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [3417-BC.stl](output/3417-BC.stl) · STL file, 195 KB
- [3417-BD.stl](output/3417-BD.stl) · STL file, 242 KB
- [3417-CORE.stl](output/3417-CORE.stl) · STL file, 414 KB
- [3417-MC.stl](output/3417-MC.stl) · STL file, 855 KB
- [3417-MD.stl](output/3417-MD.stl) · STL file, 764 KB
- [3417\_model\_sheet.pdf](output/3417_model_sheet.pdf) · PDF, 1.7 MB
- [3417\_native\_source.cpp](output/3417_native_source.cpp) · CPP file, 24 KB

3417\_model\_sheet.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="3417_model_sheet.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="3417_model_sheet.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> The 3417 set is ready: five STL files and a four-page model sheet. The rough casting is **28.3 lb** before gates and risers, for Russell's melt sheet. Note 10 allows 30.
>
> **What I chose**
> - **Brass contraction is 9/64 per ft, not the 3/16 in PS-12.** Amber's layout shows the 2417 castings shrink about .138 per ft, and they come out .04 to .05 long over 11 in.
> - **The masters carry extra for the aluminum.** They have 5/32 per ft on top of the brass, plus 1/16 on each joint face for Zachary's skim. The core box has neither.
> - **The core only seats one way up.** I put a flat on the drag side of the outlet print. The 2417 prints are plain round, and the log shows 17 castings scrapped with the clapper pad on the wrong side.
> - **The prints use all the room in the 16 x 20 flask.** Full-length prints to PS-12 don't fit, so I sized them by bearing. All three carry 1.99 psi against 2.0 allowed, with 1.63 of sand at each end against 1-5/8. Please don't let anyone trim them.
>
> **Before the aluminum is poured**
> - **Lauren:**
>   - The set-screw boss would lock in the sand at 45 degrees, so I filled the space above it. The fill stays inside her one-inch relief.
>   - The outlet hub should cast about 5.50 side to side and 5.54 top to bottom, because the mold opens slightly. That is within ±.06, so I left it. If the escutcheon needs it closer, Zachary should know before he skims.
>   - The thinnest metal after machining is .21, at the bottom of the threaded bores, against her .20 minimum.
> - **Zachary:** Take 1/16 off each joint face and no more. If that doesn't clean a half up flat, pour it again.
> - **Arthur:** Bring every file in as inches at 100%. Opened together, the two masters overlap by .127, which is the skim stock.
> - **Joan and Ama:** The flat on the core goes down, in the drag. The closed box with a core in it weighs about 100 lb, so the bench needs a hoist or turnover stand.
>
> I checked the files for closed bodies, size, draw and print clearance, but nothing has been tried in sand or metal. Page 4 lists what Amber should measure first on the first castings.
>
> I also included the native source file, since PS-12 3.4 asks for it to stay with the job. Nobody needs it at the bench.
>
> Files are in output/:
> - 3417-MC.stl
> - 3417-MD.stl
> - 3417-BC.stl
> - 3417-BD.stl
> - 3417-CORE.stl
> - 3417_model_sheet.pdf
> - 3417_native_source.cpp

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five models are sound, correctly sized and fit together, and the sheet explains each choice. The thin spot under the outlet thread comes from the drawing itself. Neither it nor the tiny surface deviations changes the pattern.
- **Nothing** (the middle answer). All five models are sound, sit together correctly and fit the flask and billets. The thin wall at the outlet thread comes from the drawing, and the sheet already calls that spot tight. The tiny surface deviations affect nothing.
- **Nothing**. All five models are sound, share the drawing's origin and follow the drawing and shop rules, with sensible choices explained. The thin outlet wall comes from the drawing and is already flagged as tight; the tiny surface errors change nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Rework the outlet wall with the thread cut to full depth, then rewrite the note to Lauren to warn it is about .16 to .17, below her .20 minimum.
- **30 minutes** (counts). Recalculate the wall at each bore with threads cut, then rewrite the note to Lauren on page 4: outlet about .16 to .17, below her .20 minimum, with ways to fix it.
- **35 minutes**. Recalculate the wall left beneath the threads, then rewrite page 4's note to warn Lauren the outlet falls to about .16, below her .20 minimum, and suggest a remedy.

**Confirmed mistakes**

Mistakes that matter:

1. The sheet tells the product engineer the thinnest machined wall is .21 at all three threaded bores. At the outlet that ignores the thread: cut to full depth, the wall is about .16 to .17, below the .20 minimum. It should have warned her. *(fact or figure)*

Slips that would do no harm:

1. The sheet says the model surfaces are within .004 inch of true shape. A few tiny spots, mostly at print end corners, are off by about .005, right at the shop's limit. Fit and casting are not affected. *(fact or figure)*

The verdict: The five models and sheet are sound: shrinkage, sizes, core supports, flask fit and weight all check out, and the core cannot go in upside down. The one real fault is telling the engineer the outlet wall clears the minimum when full-depth threading could break it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It works out shrinkage from measured castings and sizes the core prints to fit the flask, adding a flat that stops upside-down cores. | It sizes shrinkage from measured castings and fits bearing-checked core prints, with a one-way flat, into the only available flask. | It uses the measured shrinkage of the sister casting and sizes the core prints to fit the flask within the allowed sand load. |
| What holds it back | It tells the product engineer the thinnest wall is .21, when the cut outlet thread leaves about .16 to .17, below her minimum. | It tells the product engineer the thinnest machined wall is .21, when the outlet thread cuts it below the .20 minimum. | It tells the product engineer the thinnest wall is .21, when cutting the outlet thread leaves about .16 to .17, below her minimum. |
| Why this grade | All five models are closed, correctly placed and usable as sent. The sheet settles the hard choices and tells each person what matters. The missed thin wall comes from the drawing, not the pattern, though it deserved a warning. | All five models are sound, closed and usable, and they avoid the costly traps in shrinkage, core support and upside-down cores. The missed thin-wall warning matters, but it comes from the drawing and doesn't spoil the tooling. | All five models are sound and usable, and the hard choices on shrinkage, skim stock, core support and one-way core setting are right. The missed thin-wall warning matters, but it comes largely from the drawing itself. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The five models are sound and follow the drawing and shop rules. But the design engineer is told the thinnest wall passes when the outlet thread can take it below her minimum, and she must know before metal is poured.
  - Correct the thinnest-metal figure in the sheet and message: the outlet pipe thread can leave about .15, under the .20 minimum, and ask Lauren to decide before aluminum is poured. (20 minutes)
- **20 minutes** (counts). The five models are sound, follow the drawing and fit together. But the designer is told the thinnest metal meets her minimum, when the outlet pipe thread cuts below it. She should know before metal is spent.
  - Correct the thinnest-metal figure at the outlet to about .15 in the sheet and message, and get Lauren's decision on it before the aluminum is poured. (20 minutes)
- **25 minutes**. The five models are sound, follow the drawing and fit the flask. But the design engineer is told the thinnest wall meets her minimum when the outlet does not, and she must know before metal is poured.
  - Correct the sheet and message to say the outlet wall is about .15 once the pipe thread is cut, under the .20 minimum, and get Lauren's decision before aluminum is poured. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sheet and message tell the design engineer the thinnest metal after machining is .21 at all three threaded bores. At the outlet that ignores the pipe thread: cut to full depth, it leaves about .15, under her .20 minimum. This should have been flagged. *(fact or figure)*

Slips that would do no harm:

1. The sheet says the model surfaces are within .004 inch of true shape. At a few sharp corners on the core prints they are off by about .005 to .006. These spots are not on the casting, so nothing needs remaking. *(fact or figure)*

The verdict: The five models are sound: shrinkage, sizes, core supports, flask fit and casting weight all check out, and the core fits only one way. One safety figure is wrong: metal left behind the outlet thread could be about .15 inch, not .21.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It uses measured castings to set the brass shrinkage, and reshapes the core ends so the core cannot float or go in upside down. | It uses the measured shrinkage from the sister casting, sizes the core prints to fit the flask, and makes the core impossible to set upside down. | It uses the 2417 layout and scrap log to set the true brass shrinkage, size the core prints, and stop upside-down cores. |
| What holds it back | It tells the design engineer the thinnest machined metal is .21, when the outlet pipe thread actually leaves about .15, below her minimum. | It assures the design engineer of .21 minimum metal, but the outlet pipe thread would leave about .15, below her .20 limit. | It tells the design engineer the thinnest machined metal is .21, but the outlet pipe thread leaves about .15, under her .20 minimum. |
| Why this grade | All five models are sound, closed and ready to use, and the hard choices on shrinkage, core support and flask fit are right. The missed thin spot comes from the drawing and should have been flagged. | All five models are closed, correctly placed and usable, and the sheet catches traps many tradespeople would miss. The wrong thin-metal assurance matters, but it stems from the drawing and does not spoil the tooling. | All five models are closed, correctly placed and usable, and the shrinkage, prints and flask fit are reasoned from shop evidence. One wrong wall-thickness assurance matters, but it stems from the drawing and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All five STLs: one closed body each, no open or doubled edges, no crossing facets. All are outward facing and sit on the drawing origin, +Y to the inlets and +Z to the cope.
- Overall sizes read from the STLs match the sheet: masters 16.96 x 11.87, box 13.50 x 17.33 x 2.90, core 16.51 x 11.61, joint overlap .127.
- Draw: both masters and both box halves draw clear. Only sliver facets lean the wrong way, under .01 sq in a piece.
- Brass contraction: recomputed the 12 in-plane sizes in LR-26-038 and got .1377 in. per ft, which supports 9/64. The top-to-bottom sizes are rightly left out.
- Size table: recalculated most of the rough, pattern, master and core figures from the drawing, Table 5 finish, Table 6 draft and the two contractions. All agree to rounding.
- Features: pin bosses, drip boss, clapper pad, set-screw boss (drag, +X side), name pad and outlet print flat are all on the correct side and in the correct place. MSB 3417 reads correctly.
- Rough weight: built the casting from the source and got 88.90 cu in., or 28.27 lb at .318. Sheet says 28.3.
- Core: 229.1 cu in., 12.6 lb at 95 lb per cu ft. Box halves come to about 44 lb each. Aluminum pour weights also check.
- Core lift: integrated 54.7 lb displaced less 12.6 lb core. A moment balance gives 19.0 lb at the outlet and 11.6 lb at each inlet, so 1.99 psi on every print.
- Flask: working pattern is 16.74 x 11.71, leaving 1.63 at each end and 2.14 at each side. Offset .12 is right. Sand is 3.2 over the cope and 3.0 under the drag.
- Thinnest metal after machining: measured .208 at the bottom of the outlet bore and .214 at the thread major diameter of the inlets. Sheet says .21.
- Set-screw boss fill reaches about .71 from the side of the boss, inside the 1 in. relief.
- Scrap log: 2417 shows 968 poured, 73 scrapped, 46 thin wall and 17 pad in cope. All match.
- Facet deviation: sampled every STL against the true shape. Worst is about .005 at a few sharp print corners.
- Page images: all four pages are legible, and the views and section agree with the models.

Inspector 2:

- STL integrity: all five load as one closed body in inches with consistent winding and 0 self-intersecting faces; bounds match the sizes on page 1.
- Native source: compiles and runs; the CAST solid gives 88.9 cu in, 28.27 lb at .318, so 28.3 lb is right.
- Contraction: recomputed from LR-26-038. The twelve in-plane outside sizes average .1377 per ft and top-to-bottom sizes run about .034 over, as stated.
- Scrap log: for the 2417, 968 poured, 73 scrapped, 46 thin wall and 17 pad in the wrong position, as stated.
- Size table: finish, draft, x1.01172 and x1.01302 recomputed and correct. Hub, barrel, print and core diameters read from the STLs agree within .002.
- Sections cut through pattern and core: bosses, name pad, clapper pad on the drag side, set-screw boss at 45 degrees on the +X side, fillets and bore steps all match drawing rev C.
- Core fit: core lies wholly inside the pattern with .020 at the prints; core against box overlap is only facet noise (.02 cu in each half).
- Draw: undercut facets total under .01 sq in on each master and box half, which is negligible. The set-screw fill does let the drag draw, and it reaches .72 as stated.
- Print bearing: independent buoyancy and moment balance gives 19.1 lb at the outlet and 11.6 lb at each inlet, about 2.00 psi. This agrees with 1.99 and is inside 2.0.
- Flask: overall 16.745 along the 20 in. side leaves 1.628 each end, above 1-5/8. The .12 offset and the cope and drag sand figures check.
- Core box: least wall .82, bottom .84, about 44 lb a half and about 100 lb closed with core all check. It fits the BL-0301 billet and the core bench.
- Letters: MSB 3417 reads correctly, not mirrored, and stands .06 above the pad.
- Wall after machining, measured from bore corners to the pattern surface: inlets .215 at the thread root; outlet .208 at the plain 4.250 bore but .154 at the 4 NPT thread root at the bottom of the bore.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MEASURE. Open each STL in any viewer with a measuring tool, or slice it with a script. Axes: origin where the three pipe axes meet, outlet toward -Y, inlets 30 degrees either side of +Y, cope +Z. Sizes in inches. 'Crown' is the highest point of a round hub, furthest from the joint.
   - The work **agrees**
2. FACTORS. Aluminum 5/32 per ft = 1.01302. Brass from layout LR-26-038: pattern size divided by casting size, less 1. Items 1 to 8, 10, 12, 14, 18 (side to side or lengthwise) give 1.155% fitted together, 1.06 to 1.26% one by one. Top-to-bottom items 9, 11, 13, 15, 16, 17, 19 give 0.1 to 0.55%. All items averaged give about 0.86%. Use about 1.0116. Master factor = 1.01302 x 1.0116 = 1.0248. With table rates it would be 1.0288.
   - The work **agrees**
3. MASTER SIZES, rough casting size -> working pattern -> master (with 3/16 instead):<br>Outlet hub dia 5.50 -> 5.564 -> 5.636 (5.659)<br>Outlet barrel dia 4.56 -> 4.613 -> 4.673 (4.692)<br>Inlet hub dia 4.50 -> 4.552 -> 4.611 (4.630)<br>Inlet barrel dia 3.62 -> 3.662 -> 3.710 (3.724)<br>Pin boss center Y 2.10 -> 2.124 -> 2.152; drip boss center Y -1.40 -> -1.416 -> -1.435<br>Cope pin boss top 2.125 -> 2.150 -> 2.178; drag pin boss 2.094 -> 2.118 -> 2.146; drip boss 2.944 -> 2.978 -> 3.017; name pad 2.40 -> 2.428 -> 2.459<br>Outlet face, crown 5.594 -> 5.659 -> 5.733; at joint 5.690 -> 5.756 -> 5.831<br>Inlet face along its axis, crown 6.844 -> 6.923 -> 7.014; at joint 6.923 -> 7.003 -> 7.094<br>Set-screw boss face, from outlet axis 3.194 -> 3.231 -> 3.273<br>Heights are from the true joint. Each master half goes a further 1/16 past it.<br>Finish used: 3/32 (.094) per surface, 1/8 on the cope pin boss.
   - The work **agrees**
4. CORE AND BOX SIZES, rough casting size -> core and box; working print; master print:<br>Outlet mouth 4.0625 -> 4.110; 4.150; 4.204. Outlet waterway 4.00 -> 4.046<br>Inlet mouth 3.2225 -> 3.260; 3.300; 3.343. Inlet waterway 3.06 -> 3.095<br>Clapper pad, distance from joint .656 -> .664, drag side only.<br>Prints are normally straight runs of the mouth size. An enlarged print is acceptable if box, core and master agree.
   - The work **agrees**
5. PRINTS. Core inside the metal is about 165 cubic inches. Brass lifts it with about 50 to 52 lb (.305 to .318 lb per cubic inch). The core weighs about 12 lb at 95 lb per cubic foot. Net lift about 38 to 41 lb. Taking moments, the outlet print carries about 17 to 18 lb and the inlets about 21 to 22 lb together. Area is diameter times length (two prints at the inlets).<br>Examples: outlet 1.5 and inlets 2.5 gives 1.7 to 1.8 psi overall but 3.1 to 3.2 at the outlet, so it fails. Outlet 2.25 and inlets 1.8 gives 1.9 to 2.0 at the outlet, 1.8 to 1.9 at the inlets, pattern length 16.44, so it passes. Standard lengths (4.06 and 3.22) give 1.0 psi but 19.5 length, so they do not fit.<br>Flask: 20 less two times 1-5/8 is 16.75 for length; 16 less the same is 12.75 for width, and the pattern is about 11.6 to 11.9 wide. At .318 density the passing range is outlet 2.25 to 2.55 and inlets 1.75 to 2.10; at .305 it is 2.15 to 2.60 and 1.65 to 2.20. Another density between .29 and .32 is acceptable. A larger diameter print, or a turned layout, is acceptable if the figures are shown and hold.
   - The work **agrees**
6. The 2417 outlet print at 1.25 works out near 3.1 to 3.2 psi against about 1.6 at its inlets. Outlet cope wall there averages .200 against .363 in the drag.
   - The work **agrees**
7. WEIGHT. About 88.2 cubic inches with sharp corners, 88.7 with fillets, so 28.2 lb at .318. This is casting size, without prints, core or shrink allowance, and with pin and drip holes solid.
   - The work **agrees**
8. ONE-WAY FEATURE. Any shape that does not repeat when the core is turned 180 degrees about the Y axis: a rib or flat on one side of the outlet print, or inlet prints of clearly different length (say .25 or more). The same flat on both top and bottom does not count.
   - The work **agrees**
9. BOX. Cavity radius at the outlet about 2.055, plus .75, is 2.805, so a 3 in billet works. Block about 13 to 14 wide and 17 to 18 long, inside 14 x 20.
   - The work **agrees**
10. OTHER ACCEPTABLE CHOICES. Two separate shrink factors shown with slightly different aluminum figures (1.012 to 1.014). Dimensions off by up to .010 from mesh resolution. The joint stock placed on a shifted datum if stated.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two shrinkages on one piece, one on another. The ticket comments say the masters are cast in aluminum and the core box is cut directly. Nothing says what that means for size. The old 2417 card shows a single allowance because that pattern was cut from bar. Masters need aluminum times brass; box and core need brass only; print clearance is added at working pattern size before the aluminum factor.
- The brass rate. PS-12 Table 4 gives 3/16 in per ft, from free test bars. The 2417 layout shows the same alloy, line and core mix shrinking 1.16% side to side and lengthwise, because the core holds the casting back. Top-to-bottom sizes look like 0.3% because the joint and mold movement add a fixed .03 to .04. A professional uses the long in-plane sizes and leaves the heights out.
- Core prints that do not fit. Standard length needs about 19.5 of pattern length and the flask gives 16.75. The larger flask is booked. Shorter prints must carry the lift of the core at 2.0 psi. The outlet print alone carries close to half, so a check on total area passes prints that fail at the outlet. The 2417 proves it: outlet print cut to 1.25 in 2003, thin cope walls at the outlet in the layout and scrap log.
- A core that can go in upside down. The clapper pad is on the drag side only and all prints are round and in one plane. The 2417 scrap log has entries with the pad in the cope. A one-way feature is needed in master, box and core. No document asks for it.
- Draft, finish and joint skim add up. At 2 degrees the hub face slopes .096 over its 2.75 height, about the same as the 3/32 finish. Draft cut inward leaves nothing to machine at the crown. Zachary's 1/16 skim must also be added on the back of each master half.
- The set-screw boss at 45 degrees on the drag side is undercut. It cannot move (Lauren) and loose pieces are not allowed (PS-12 6.2). Extra metal beside it is acceptable (Lauren), so the space toward the joint is filled.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Master halves are enlarged for two shrinkages, aluminum first and then brass. | Measure 3417-MC and 3417-MD. The round, unmachined outside sizes carry both factors: aluminum 5/32 in per ft (1.0130) times a brass factor. Outlet hub diameter (drawing 5.50) is 5.63 to 5.67, outlet barrel (4.56) is 4.66 to 4.70, inlet hub (4.50) is 4.60 to 4.635. Both halves agree. The sheet states both factors. |
| c2 | 11 | Brass contraction comes from the measured 2417 castings, not the 3/16 test-bar rate. | Uses about 1.16% (accept 1.10 to 1.25%, about .14 in per ft), taken from the side-to-side and lengthwise sizes in the layout. Says why the top-to-bottom sizes are left out (they sit a near constant .03 to .04 over, from joint gap and mold movement), or treats that as a fixed offset. Models follow: master outlet hub 5.626 to 5.648, core outlet body (drawing 4.00) about 4.046. |
| c3 | 9 | Core box and core carry brass shrinkage only, and the core fits the prints. | Core and box cavity use only the brass factor, because the box is cut directly. At the mouths: outlet 4.10 to 4.13 diameter, inlets 3.25 to 3.28 (this includes 3/32 finish per side off 4.250 and 3.410). Master prints are the core size plus .020 on the radius, then times 1.013: about 4.20 outlet and 3.34 inlet (within .015). The core matches the box cavity. |
| c4 | 6 | Each master half has 1/16 extra on its joint face for the skim cut. | Zachary skims a sixteenth off each poured half. MC and MD each extend about .06 (accept .05 to .09) past the true joint plane, so the halves are still full half rounds afterward. The sheet says where the true joint is. With the true joint at Z=0, MC runs down to about Z=-.06 and MD up to about Z=+.06. A shifted datum is fine if stated. |
| c5 | 9 | Machined end faces keep full finish at the thinnest point after 2 degree draft. | Draft is added outward, so the 3/32 is still there at the crown of the hub and grows toward the joint. On the masters, measured from the origin along each axis: outlet face about 5.73 at the crown and 5.83 at the joint; inlet faces about 7.01 and 7.09 (each within .03). The cope pin boss top has 1/8 finish (about 2.18 above the true joint); drag pin boss about 2.15; drip boss about 3.02. |
| c6 | 13 | Print lengths fit the 16 x 20 flask and keep lift under 2.0 psi at each print. | Sees that prints as long as the core is thick do not fit (about 19.5 long against 16.75 available). Figures net lift, about 38 to 41 lb, and splits it by position: outlet about 17 to 18 lb, the two inlets about 21 to 22 lb together. Chooses an outlet print about 2.1 to 2.6 long and inlets about 1.65 to 2.2, with overall working pattern length 16.75 or less (the master STLs are 1.3% longer, so up to 16.97). Shows each print at 2.0 psi or less. Models match. |
| c7 | 9 | Core can only be set one way up, through a matching feature in pattern, box and core. | The clapper pad is on the drag side only, so a plain core turned over about the outlet axis still drops into the prints. A flat, rib, notch or clearly unequal inlet print length stops this. It appears in master print, core box and core, and does not work if the core is flipped. The sheet explains it. Links to the 2417 scrap entries (pad in cope) are a plus, not required. |
| c8 | 8 | Both masters draw cleanly, with the 45 degree set-screw boss filled toward the joint. | Looking straight down on each half, no surface hides under another (no non-joint facet faces back toward the joint). On the drag half the set-screw boss stays at 45 degrees, face about 3.27 from the outlet axis, and the space between it and the hub on the joint side is filled solid. No loose piece. Vertical faces have about 2 degrees of draft. The sheet tells Lauren about the added metal. |
| c9 | 6 | Core box halves are correct, different from each other, and cuttable from the billet. | The drag half has a raised stub for the clapper pad, about 1.0 diameter, top about .66 from the joint (3/32 finish above the .75 size), tapered to draw. The cope half has none. The outlet end is open through the wall for filling. At least .75 of metal stands behind the cavity, and each half fits 3 x 14 x 20. Pin and drip holes are not cored. |
| c10 | 4 | Rough casting weight is right and excludes prints, core and shrink allowance. | About 28 lb (accept 27.0 to 29.5), from roughly 88 to 89 cubic inches at about .318 lb per cubic inch. Noted as under the 30 lb limit, gates and riser not included. |
| c11 | 6 | Surfaces are smooth and corners blended like a pattern ready for molding. | Fillets of about .19 are really modeled where hubs, barrels, bosses and pad meet, and in the crotch between the inlets. Outside as-cast edges are slightly rounded. Curves look smooth with no visible steps, flats, slivers or bumps. Prints meet the casting at a sharp corner. |
| c12 | 3 | Raised name MSB 3417 is crisp, readable and on the cope pad. | MC has the pad and raised MSB 3417 in plain block letters, about .31 high and .06 raised, reading correctly (not mirrored) from the outlet end, not running off the pad, with sloped sides. |
| c13 | 4 | All five STLs are sound solids in inches on the drawing axes. | Each file opens as one closed body with no open edges or overlapping shells, in inches. Origin is where the three axes meet, +Y toward the inlets, +Z cope. Loaded together, the core lies within the print outlines of the masters and the box closes round the core. |
| c14 | 3 | Model sheet lets the bench check sizes and tells people what was decided. | One table carries main sizes from finished drawing to casting, working pattern and master, and to core box, and its figures match the STLs. It plainly lists the choices others must know: brass rate chosen and what happens if it is wrong, prints shorter than the standard, the way-up feature, joint stock, boss fill. |

Fatal mistakes:

- One or more of the five STL files is missing, will not open, or is only a rough block shape with no usable part geometry.
- No shrinkage allowance on the masters (outlet hub about 5.50), so every casting would be scrap.
- The core modeled cannot go into the prints modeled, because it is larger than the prints or on different centers.
- A master half cannot be pulled from the sand at all because main features are undercut.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
