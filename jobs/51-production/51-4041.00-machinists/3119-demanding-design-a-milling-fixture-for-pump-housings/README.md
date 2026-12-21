# Design a milling fixture for pump housings

[All jobs](../../../README.md) › [Production](../../README.md) › [Machinists](../README.md) › demanding assignment for O\*NET task 3119

> **O\*NET task:** Design fixtures, tooling, or experimental parts to meet special engineering needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a replacement fixture that holds two versions of a cast pump bearing housing for machining, with full drawings and a note defending the choices. |
|:---|:---|
| Employer (invented) | Globeville Iron & Pattern, Inc., Denver, CO |
| To hand over | PDF drawing set, DXF base plate and three-page PDF design note |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 38) |
| Left for a person after the AI | **70 minutes**, so 96.9% of a person's time is saved (three judges: 70 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Henry, Manufacturing Engineering Manager, Sawatch Slurry Pump Co.  
> **To:** Tool Room, Globeville Iron & Pattern <toolroom@globevilleiron.com>  
> **Date:** Tuesday, December 8, 2026  
> **Subject:** Design of T-1242, Op 20 fixture for the 4471 housings
>
> I need a fixture designed to replace T-1188 on our Machine 14. It holds the 4471 bearing housings you cast for us through Op 20. I'm buying the design now. Your shop will build from the drawings once I sign them, so there should be nothing in them a builder has to ask about.
>
> 1. One design takes both 4471-210 and 4471-211, with no parts swapped between them. The -211 has never been run.
> 2. You will build two, T-1242A and B. They run at the same time, side by side on the table. The rotary stays where it is.
> 3. All of Op 20 is done in one clamping, with the tools on our list.
> 4. Clamps are manual.
> 5. T-1188 lets the part move in the cut. I want half again the clamp load it has today.
> 6. TS-07 applies in full.
> 7. Both fixtures are on the machine on Monday, January 18.
>
> Send me three things by end of day Tuesday, December 15:
>
> - **Drawing set**, one PDF, 11 × 17. Include the table layout with both fixtures, the assembly with each housing shown in place, the parts list, and a detail of every item you will make.
> - **Base plate**, DXF, full size, in inches.
> - **Design note**, PDF, three pages at most. Give the numbers behind the locating, clamping, height and weight, and why you chose what you chose. If you depart from anything in this email or TS-07, tell me what, by how much, and why. I will read this before I open the drawings.
>
> Attached are the part drawing and flange DXF, our tool list, the Machine 14 sheet, the T-1188 drawing and its history, our last Op 10 inspection report, and TS-07. Ngozi Vargas has been on our floor and has her own notes and your stock list.
>
> I don't want options to pick from. Send me the one you would build.
>
> Deborah Henry  
> Sawatch Slurry Pump Co., Golden, Colorado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-04\_Vargas\_visit\_notes.eml](inputs/2026-12-04_Vargas_visit_notes.eml) · email, 2 KB
- [4471\_bearing\_housing\_RevF.pdf](inputs/4471_bearing_housing_RevF.pdf) · PDF, 62 KB
- [4471\_flange\_plan.dxf](inputs/4471_flange_plan.dxf) · CAD drawing (DXF), 42 KB
- [Globeville\_toolroom\_stock.xlsx](inputs/Globeville_toolroom_stock.xlsx) · Excel workbook, 9 KB
- [Machine14\_data\_sheet.pdf](inputs/Machine14_data_sheet.pdf) · PDF, 46 KB
- [Op10\_CMM\_4471-210\_Oct2026.csv](inputs/Op10_CMM_4471-210_Oct2026.csv) · CSV table, 5 KB
- [Op20\_tool\_list.xlsx](inputs/Op20_tool_list.xlsx) · Excel workbook, 8 KB
- [T-1188\_existing\_fixture.pdf](inputs/T-1188_existing_fixture.pdf) · PDF, 49 KB
- [T-1188\_history.xlsx](inputs/T-1188_history.xlsx) · Excel workbook, 13 KB
- [TS-07\_workholding\_fixtures\_Rev6.docx](inputs/TS-07_workholding_fixtures_Rev6.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T-1242\_base\_plate.dxf](output/T-1242_base_plate.dxf) · CAD drawing (DXF), 34 KB
- [T-1242\_design\_note.pdf](output/T-1242_design_note.pdf) · PDF, 180 KB
- [T-1242\_drawing\_set.pdf](output/T-1242_drawing_set.pdf) · PDF, 183 KB

T-1242\_base\_plate.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-1242_base_plate.dxf, page 1" width="300"></a>

T-1242\_design\_note.pdf (the first 1 of 3 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="T-1242_design_note.pdf, page 1" width="300"></a>

T-1242\_drawing\_set.pdf (the first 1 of 8 pages):

<a href="preview/3.webp"><img src="preview/3.webp" alt="T-1242_drawing_set.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> The T-1242 design is ready for your signature: an 8-sheet drawing set, the base plate DXF and a 3-page design note. One design takes both housings with no parts swapped. Two fixtures fit side by side clear of the rotary, with the housings turned 90° so the long side runs front to back. Each weighs 27.6 lb with its clamps on.
>
> **Please accept or reject three departures:**
>
> 1. **Clamp load is 6,300 lb, not the 16,200 lb you asked for.** Your October 17 trial shows the housing is not moving in the cut. The flange stayed within .0002 at every torque, and the bore was round until the straps came off. T-1188's straps press 2.7 in from the nearest rest and bend the casting. T-1242 puts a rest under each strap. The load is 2.2 times what the heaviest cut needs.
> 2. **Locating error is Ø.0012 worst case, against the Ø.0003 in TS-07 4.3.** Added to the machine's own error, that is Ø.0020 of your Ø.003 bore tolerance. The expanding pin that would do better has a 45-day lead and doesn't fit under the part.
> 3. **Bought hardware keeps its supplied finish.** TS-07 6.1 calls for black oxide on all steel. The parts we make get it.
>
> The "tight on pins" stops came from T-1188's two round pins. The 14 housings in your October report that later stuck are the same 14 whose hole spacing exceeds what those pins allow. T-1242 uses one round pin and one diamond pin.
>
> **What I need from you:**
>
> - **By Wednesday, December 16:** your signature and a yes or no on the three departures. That leaves 16 working days. The schedule assumes anodize is back by January 6, which the plater still has to confirm.
> - **Before January 18:**
>   - Your Op 20 program turned 90°, with a separate zero for each fixture.
>   - A check that the spindle head clears the rotary. The rotary's height isn't on your Machine 14 sheet. The position to check is in section 7 of the note.
> - **On the first -211:** an indicator on the flange during the face mill cut, and the bore measured before and after unclamping. No -211 has been cut yet, so its clamp figures are calculated only.
>
> The drawn and checked boxes are blank for our shop to fill in, and the approval box is yours.
>
> Files are in output/:
> - T-1242_design_note.pdf
> - T-1242_drawing_set.pdf
> - T-1242_base_plate.dxf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The design is sound and nearly ready to build. But one clamp's stop pin is on the wrong side, so tightening swings the clamp off its support, and both bases would be drilled wrong.
  - Move the back clamp's stop pin hole to the other side, check it clears the nearby handle screw hole, and correct every drawing view, hole table, opening instruction and cutting file. (50 minutes)
  - Give the rest height and the pin post height one tolerance each, the same on every sheet, so the builder need not ask which applies. (10 minutes)
  - Correct the design note to say that forgetting the push screw can put the bore out of tolerance, about .004 against .003 allowed. (10 minutes)
- **70 minutes** (counts). The design is sound and nearly ready to sign. But one stop pin is on the wrong side, so both fixtures would be built with a back clamp that swings off its support when tightened.
  - Move the back clamp's stop pin to the other side, correct every drawing view, the swing-open instruction and the cutting file, and check it clears the nearby handle screw hole. (45 minutes)
  - Give the rest height and the pin post height one tolerance each, the same on every sheet, so the builder need not ask. (10 minutes)
  - Correct the note to say that forgetting the push screw can put the bore out of tolerance, about .004 against .003, not just at the limit. (15 minutes)
- **75 minutes**. The design is sound and its departures are openly explained. But built as drawn, tightening the back clamp would swing it off its support, two heights carry conflicting tolerances, and one operator risk is understated.
  - Move the back clamp's stop pin hole to the other side of the clamp's heel, in the hole table, every affected drawing view, the clamp-opening instructions and the cutting file. (50 minutes)
  - Give the rest height and the pin post height one tolerance each, the same on every sheet, so the builder does not have to ask which applies. (10 minutes)
  - Correct the design note's warning about forgetting the push screw: the bore can then be out of position by about .004 inch, over the .003 limit. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The stop pin for the back clamp is on the wrong side, in both the drawings and the cutting file. Tightening the nut swings that clamp away from its stop and off its support. The hole belongs on the other side of the clamp's heel. *(does not work)*

Slips that would do no harm:

1. The note says forgetting the push screw gives about Ø.0030 of bore position error, just at the limit. It ignores the offset already built into the work zero. The worst case is about Ø.004, over the Ø.003 tolerance. *(fact or figure)*
2. Two finished heights carry different tolerances on different sheets: the rest height is 1.725 ±.007 and ±.002, and the pin post is .640 ±.005 and ±.002. Each should have one, since the buyer wanted nothing a builder must ask about. *(fact or figure)*
3. The worst-case locating error of Ø.0012 leaves out the .0002 pin misalignment that the setup steps allow. Including it gives about Ø.0014. The departure from the Ø.0003 rule is still disclosed and the bore still fits its tolerance. *(fact or figure)*
4. The clearance table gives .14 inch between the flange-hole drill and a table bolt nut. It works out to .12, which also makes the note's 'tightest clearance .14' wrong. It still passes the .10 limit. *(fact or figure)*

The verdict: A thorough, well-reasoned fixture design that finds the real causes of the bad bores and sticking parts and openly states its departures. It should not be signed yet: the back clamp's stop is on the wrong side, so both bases would be drilled wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves from the buyer's own trial data that clamping bends the housing, then puts a rest under every clamp instead of adding load. | It proves from the buyer's own trial data that the straps bend the housing, then puts a rest under every strap. | It proves from the buyer's own trial data that the old clamps bend the casting, then puts a rest directly under each clamp. |
| What holds it back | The back clamp's stop pin is on the wrong side in the drawings and DXF, so tightening swings that clamp off its support. | The back clamp's stop pin is on the wrong side in drawings and DXF, so tightening swings that clamp off its rest. | The back clamp's stop pin hole is on the wrong side in both drawings and cutting file, so tightening swings that clamp off its support. |
| Why this grade | It finds the real causes of the bad bores and sticking parts, fits both housings and discloses its departures. One misplaced stop-pin hole must be moved before building, but that is a simple fix to an otherwise strong design. | It finds the real cause of the bad bores, fits both housings within the weight, height and table limits, and states its departures openly. One stop-pin hole per base must move, an easy fix most shops would catch at tryout. | The design is complete and well reasoned, fits both housings and the machine, and openly states where it departs from the request. One misplaced stop-pin hole must be moved before building, but that is a small correction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Out-of-round counts by torque (3 in 118, 14 in 142, 31 in 131) and the 17 Oct trial figures: match T-1188\_history.xlsx
- Hole spacing against T-1188 pin clearance: 14 of 60 parts exceed it with .4994-.4995 pins, and they are the same 14 serials logged 'tight on pins'
- Clamp figures (381/426 lb, 2,840 lb, 6,300 lb, 720 lb tipping, 465 lb T7, factors 2.2/2.9/4.5): recalculated, correct
- Height stack: 1.725 + 7.43 = 9.155, with 1.095 clear under T3 at Z home: correct
- Weight: base volume less holes gives 18.4 lb, total 27.6 lb: correct
- Diamond pin freedom (.0038 for .062 land, .0020 for .125 land) and thermal shift -.0007/+.0011: correct
- Housing rotated 90° CCW against the flange DXF: pins, chamfer, boss, rests and straps clear the -210 and -211 holes
- Table layout against the Machine 14 sheet: T-slots, 26.00 free table and spindle reach all fit
- DXF hole centers and diameters against the sheet 5 table: match, and units are inches
- Stock on hand against quantities for two fixtures: enough
- Nut rotation against each strap stop position: left and front are right, back is wrong
- Tool clearance table on sheet 3: rows checked are right except T5 to the table nut

Inspector 2:

- Back, front and left strap stops checked against clockwise nut rotation: left and front block the strap, the back one does not
- Z height: 23.00 - 12.75 - (1.725 + 7.43) = 1.095, correct
- Table layout: bases, bores, T-slots, spindle reach and .50 rotary gap all fit; the 90° CCW turn puts boss, chamfer and B/C holes where drawn
- Clamp math (381/426 lb, 2,840 lb, 2.2, 2.9, 4.5, heel load 2,400 lb) recalculated, correct
- History and CMM counts: 3/118, 14/142, 31/131, and the same 14 tight parts of 60, all confirmed
- Thermal shift and diamond pin allowance (.0038 narrow land, .0020 standard land) recalculated, correct
- Locating stack: the sums are right, but the 'no push screw' case is understated and the pin alignment allowance is left out
- Weight rebuilt from sizes: about 27.6 lb, correct
- DXF centers, diameters, outline and units match the sheet 5 hole table, including the wrong C3 position
- Tool clearances recalculated: all agree except T5 to table bolt nut, .12 not .14
- Stock numbers, quantities on hand for two fixtures, press fits and pin lengths checked, OK
- Dimensions compared sheet to sheet: rest height tolerance differs between sheets 3 and 7

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES. Origin at the housing bore axis, X along the 12.00 side, Y along the 8.50 side, as on the part drawing.
   - The work **agrees**
2. LAYOUT. Part X must run along table Y. The flange holes at part Y ±3.25 must be at table X 5.00 or more, so the left center is at 8.25 or more. With base width W along table X, 8.25 + 1.5W ≤ 26 gives W ≤ 11.83. With W = 11.50, centers at 8.30 and 20.10 end at 25.85. Long sides along X fail: the right-hand part would end past 27 even with no clamps. Parts stacked front to back need holes at least 15 in apart against 14 in of Y travel.
   - The work **agrees**
3. HEIGHT. Highest rough -211 above its machined base = 7.25 + .12 + .06 = 7.43. Maximum rest height = 23.00 − 12.75 − 7.43 − 1.00 = 1.82. Nominal casting gives 1.88. T-1188 is 2.50. One good stack is a 1.00 base plus .75 rests = 1.75.
   - The work **agrees**
4. CLAMPS AND RESTS. A strap 1.00 wide on the short end, between the pin (Y 0) and the jackscrew hole (Y 2.00): center ≤ 2.00 − .55 holder radius − .10 − .50 = .85. Centers at ±.75 leave .20. Straps at ±1.60, as on T-1188, cover the jackscrew hole. SC-625 straps, 1.25 wide, must be at .725 or less, and are so long that a pair spans about 20 in on an 18 in table. Rests go under the strap noses and should spread wider than the straps (about ±1 in or more from the long centerline at 1,500 lb per clamp) to resist tipping from milling at 7.4 in height. Rests need relief under the jackscrew holes and the -210 corner holes. Other clamp positions are acceptable if they pass the clearance check, for example at (0, ±3.9) with a short clamp inside the width limit.
   - The work **agrees**
5. CLAMP LOAD. Torque at the face mill = 63,025 × 5.8 / 640 = 571 in-lb, divided by 1.5 in = 381 lb. The rough boring bar gives about 358 lb. At friction .15 and factor 2, total needed is 5,080 lb, or 1,270 per clamp; at 2.5, 6,350 and 1,590. Stud load = torque / (.2 × .5 in). 25 ft-lb gives 3,000 lb in the stud and about 1,500 at the nose, 6,000 total, factor about 2.4. 45 ft-lb today gives about 2,700 each, 10,800 total, factor about 4.2. Half again would be about 4,050 each at 67 ft-lb, above the kit's limit of 2,700 lb and 45 ft-lb. Strap ratio may be taken as .47 to .51.
   - The work **agrees**
6. HISTORY. Out-of-round rejects: 25 ft-lb 3/118 (2.5%), 35 ft-lb 14/142 (9.9%), 45 ft-lb 31/131 (23.7%). Trial, off the fixture, as drawn: .0002–.0003 at 20, .0003–.0004 at 25, .0005–.0006 at 35, .0008–.0010 at 45, against a .0005 limit. With shims under the straps: .0001–.0003 at every torque. Movement in the cut .0001–.0002 throughout. The 14 'tight on pins' serials that appear in the inspection file are exactly the 14 parts whose hole spacing differs from T-1188's 10.5002 by more than the pin clearance, which proves two round pins are the cause of sticking.
   - The work **agrees**
7. PINS. Allowed mismatch t for a relieved pin of diameter P and land W in a hole of diameter H: W·t + t² = (H² − P²)/4, or the usual shortcut t = H × (H − P)/(2W). With H = .5000: Ø.4998/.125 land, .0004; Ø.4990/.125, .0020; Ø.4990/.062, .0038; Ø.4970/.125, .0057. Needed: .0020 part + .0003 fixture + thermal, less .0001 from the round pin's clearance. Thermal for aluminum = 10.5 × (13.1 − 6.4) × 10⁻⁶ × 16 °F = .0011. Total about .0033 with aluminum, .0022 with both pins in steel. So DP-4990N works and DP-4990 fails even in steel.
   - The work **agrees**
8. LOCATING ERROR. Round pin Ø.4998/.4996 in hole up to .5005: loose by .0009, shift ±.00045. Relieved pin Ø.4990/.4987: loose by .0018, side shift ±.0009. The bore is midway, so its side shift is the average of the two. Worst case is about .0007 radius, Ø.0014, 46% of .003. With DP-4970 it is Ø.0024, 78%. Adding rest flatness and pin placement can bring the first figure to about Ø.0018, which is acceptable. Even a pin at exactly .5000 leaves .0005 against a .0003 allowance.
   - The work **agrees**
9. BACKWARD STOP. Example: Ø.375 pin at (5.80, 4.05) in the base. It clears the angled corner by .24 nominal, about .18 with .06 casting growth, clears the Ø1.75 spotface body by .26, and is covered by the square corner of a turned part. Its top must be above the locating pin tops.
   - The work **agrees**
10. WEIGHT. Example: aluminum base 17.5 × 11.5 × 1.00, 18–20 lb; steel rests and pin blocks 3–6; four SC-500 kits 8.4; handles and hardware 1.5–2.5; total about 31–37 lb. The same plan in solid .75 steel is about 56 lb, in 1.00 steel about 69 lb.
   - The work **differs, and the work is right**: 27.6 lb with three clamps, not four; the itemized weights check and it is well under 50 lb.
11. SCHEDULE. Narrow pins: two on the shelf, enough for two fixtures. Expanding pins: 45 working days, not possible for January 18. The shop is closed December 24 to January 1.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Table fit (Machine 14 sheet plus part drawing). T-1188 ran with its long side along table X. Two like that cannot fit left of the rotary at X 26, and stacking them front to back exceeds the 14 in Y travel. A professional turns both parts 90°.
- Height (Machine 14 sheet, tool list, part drawing sheets 2 and 3, TS-07 3.1). T-1188's 2.50 in rest height would leave only .32 in over the largest -211 casting. The new rest surface must be at 1.82 or lower.
- Clamp position (part drawing plus tool list). The -211's jackscrew holes fall where T-1188's straps sit, and its bolt holes fall on T-1188's rest buttons. The shared clear space at each end is close to the locating pin.
- Wrong diagnosis by the client (email against the history workbook and T-1188 drawing). She asks for 50% more clamp load. The data show that load on an unsupported flange bends it, and the bore goes out of round on release. The cure is a rest under each clamp.
- Relieved pin (part drawing, stock list, temperatures in the visit notes, trade knowledge). The common .125 land pins do not allow the hole spacing tolerance. The 50 lb limit pushes the base to aluminum, which adds about .0011 of growth. The narrow land pin is the one that works.
- Impossible clause (TS-07 4.3 against the datum hole tolerance). 10% of .003 is .0003 but the hole itself varies by .0005. A professional says so with the number achieved, and explains that the expanding pin is late and too tall.
- Backward loading (history plus part drawing). Datum holes and bolt patterns are symmetrical, so a turned part goes on. Three did. A fixed stop at the cast corner prevents it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Both fixtures fit Machine 14's table side by side, clear of the rotary and within spindle reach. | Table layout turns each part so its 12.00 side runs front to back (along table Y). Both bases end at or before X = 26.00, every Op 20 hole sits between X 5.00 and 35.00, and each base is no wider than about 11.8 along table X. Base length front to back is 18 or less, or a small overhang is shown clear. Positions from the table edge are given, e.g. fixture centers near X 8.3 and 20.1. |
| c2 | 9 | Height from table to the part's rest surface is low enough for the tall -211 casting. | Rest surface is 1.82 in or less above the table, and the note shows why: 23.00 Z home − 12.75 longest tool (T3) − 7.43 tallest rough -211 (7.25 + .12 stock + .06 casting tolerance) − 1.00 clearance = 1.82. A rest height of about 1.75 is typical. |
| c3 | 10 | Clamps and rests clear every tool and through hole on both housings. | Check each clamp and rest against both hole patterns. (a) Clamps clear the -211 jackscrew holes at (±5.35, ±2.00), where the holder is Ø1.10, by .10 or more. For a 1.00 wide strap on the short ends, its center is no more than .85 from the long centerline (T-1188's 1.60 hits). (b) Clamps clear the -210 corner holes (±4.75, ±3.25), tool body Ø1.75. (c) No rest or base surface lies under a through hole within reach of the tools, which go .30 to .45 below the part. |
| c4 | 11 | Worker declines 'half again the clamp load' and proves from the history that clamping causes the bad bores. | Note tells the client plainly that more load is the wrong cure. Evidence: rejects rose with torque, 3 of 118 at 25 ft-lb, 14 of 142 at 35, 31 of 131 at 45; part moved only .0001–.0002 even at 20 ft-lb; bores were good on the fixture and bad after release; with support under the straps bores were .0001–.0003 even at 45. Cause is named: T-1188's straps press on flange with no rest beneath. The torque set is no more than today's 45 ft-lb. |
| c5 | 6 | Every clamp presses directly over a hard rest, and the load is calculated from the cutting data. | Rest lies directly under every strap nose. Calculation starts from T1's 5.8 hp at 640 rpm on a 3.00 cutter: about 380 lb cutting force (up to about 600 with a stated allowance). With friction about .15 and a factor of 2 to 2.5, need is roughly 5,000–6,400 lb total. Four SC-500 straps at about 25–30 ft-lb give 1,500–1,800 lb each. A different stated friction or factor is fine if the sums work. |
| c6 | 11 | The relieved (diamond) pin chosen will accept every in-tolerance part, and the calculation is shown. | Adds up the center distance mismatch: part ±.002 (from position Ø.004), fixture about ±.0003, and, with an aluminum base, about .0011 for growth between 68 and 84 °F; about .0033 total. Picks a pin that allows it: stock DP-4990N (Ø.4990, .062 land) allows about .0038. Shows or states that the .125 land at Ø.4990 allows only about .0020 and at Ø.4998 only .0004. A custom pin, or both pins in one steel bar (need about .0022), is equal if its numbers work. |
| c7 | 5 | One full round pin in hole B and one relieved pin in hole C, turned the right way. | Round pin (about Ø.4998) is in datum hole B, the one at X −5.25. Relieved pin is in hole C at X +5.25. The drawing shows or states the pin's contact lands facing across the line between the pins, so it is free along that line and holds rotation. A dowel, flat, key or note stops the press-fit pin going in at the wrong angle. |
| c8 | 8 | Note admits TS-07 clause 4.3 (10% locating error) cannot be met and gives the achieved figure. | States 10% of the bore's Ø.003 is .0003, and that the datum hole's own .0005 size tolerance already exceeds that with any fixed pin. Gives an achieved worst case near Ø.0014 at the bore, about 45% (Ø.0010 to .0018 accepted with the stack shown). Offers a way forward, such as tighter reamed holes, and says the expanding pin misses the date (45 working days) or is too tall (needs 2.10 under the part). |
| c9 | 6 | The fixture physically stops a housing from being loaded turned end for end. | A fixed pin or block fills the space left by the 1.00 × 45° cast corner at (+6, +4.25), or uses the drain boss, so a turned part cannot seat. It clears a correct part with ±.06 casting variation, clears the tools, and stands higher than the locating pins so it stops the part first. The note or drawing says what it is for; the history shows three parts run backward in 2026. |
| c10 | 7 | Weight is 50 lb or less by a believable breakdown, with steel where aluminum would fail. | Itemized weight including clamps is 50 lb or less and agrees with the drawn sizes (recheck the base: aluminum .098, steel .284 lb per cubic inch). An aluminum base near 17.5 × 11.5 × 1.0 gives about 31–38 lb complete. Rests are hardened steel, and clamp studs screw into steel threaded inserts or steel parts, not bare aluminum. A pocketed steel base is fine if it truly comes under 50. |
| c11 | 5 | The precision features can be made with the shop's own equipment and are toleranced to work. | Pin centers are 10.5000 within about ±.0003 and rests are ground level together within .0003 or so after assembly. Pin holes go in soft material or are bored after the hardened rests are fitted, since the shop has a jig borer and not a jig grinder. The pins as drawn reach the part: bought pin heads are .50 long, so they cannot simply be pressed into a base .75 below the part. |
| c12 | 7 | A builder could make every made item from its own detail without asking anything. | Pick three made items, base included. Each has every hole located and sized, depths, thread callouts, thicknesses, tolerances, material, heat treatment where hard, and finish. Press fits show hole sizes suited to the shank (about .0005 tight in steel). Parts list gives quantities for one fixture and stock numbers for bought items. |
| c13 | 4 | Hold-downs, keys and the zero point suit Machine 14. | Hold-down slots or holes line up with the T-slots 5.00 apart (at 0 and ±5.00 from the center along the part's long side) and can be reached. Two .625 keys sit in one T-slot, far apart. The drawing names a feature for setting zero with a test indicator, such as the round pin or a bored hole, with its distance to the bore center. |
| c14 | 4 | Drawings agree with each other and read like a professional tool drawing. | Mating hole patterns, base thickness, weight and torque match between assembly, details, parts list, DXF and note. Views line up in third angle, hidden and phantom lines are used properly, no text or dimension overlaps, both housings are shown on the fixture, and balloons match the parts list. |

Fatal mistakes:

- The tall -211 housing, its largest rough casting included, would be struck by the longest tool at Z home (rest surface more than 2.8 in above the table), or the fixtures cannot both fit on the table.
- A clamp sits where a tool or toolholder will hit it on either housing, and the note does not mention it.
- Two full round pins are used at nominal size, so in-tolerance housings will jam.
- There are no dimensioned detail drawings, so nothing can be built.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
