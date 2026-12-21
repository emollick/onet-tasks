# Write the tilt base work procedure

[All jobs](../../../README.md) › [Production](../../README.md) › [Machinists](../README.md) › everyday assignment for O\*NET task 3114

> **O\*NET task:** Establish work procedures for fabricating new structural products, using a variety of metalworking machines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A machinist writes the step-by-step shop procedure, with cut list and machine hours, for making 12 hinged steel mast bases the shop has never built before. |
|:---|:---|
| Employer (invented) | Turnagain Mast & Tower, Inc., Anchorage, AK |
| To hand over | Word work procedure on the shop form |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **23 minutes**, so 98.1% of a person's time is saved (three judges: 21 minutes, 23 minutes, 28 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Piotr Papadakis <ppapadakis@turnagainmast.com>  
> **To:** Adam Harvey <aharvey@turnagainmast.com>  
> **Date:** Thursday, November 12, 2026  
> **Subject:** Work procedure for the TB-30 tilt base, job 26-118
>
> Adam,
>
> Wei has released the TB-30 tilt base drawings at Rev 0. We have never built one, and I want the work procedure written before anybody cuts metal. First lot is 12 assemblies on job 26-118, starting November 30.
>
> Please write it up as WP-127 on our form (WP_form_blank.docx). One Word document covering all of it:
>
> - Material and cut list for the 12: what comes off the rack, by tag, and what we are short, including hardware. Betty will order from it.
> - Operations in order for each part we make, then the two weldments, then coating and final assembly. For every operation give the machine, how the work is held, tools, spindle speed and feed, the size to hold and how it is checked, and setup and run time.
> - Hold points.
> - Hours by machine for the whole lot. I will load the schedule from that.
>
> Olivia's evening crew will run about half of this, and most of them have not seen the drawings. Write it so they can work from the procedure with the print next to it.
>
> Use the machines and tooling we have. Capacities, spindle speeds, the tool crib, planning times, our planning notes and the weld procedures are in shop_data.xlsx. Betty's rack count from Monday is in rack_inventory_2026-11-09.xlsx. WP-121 is attached as the last one Wei and I approved. Same level of detail, please.
>
> Everything runs on the manual machines except the plasma table. Joseph makes his own nests, so just tell him which parts come out of which plate and how much stock to leave. Don't count on new fixtures for 12 pieces.
>
> I need it by end of day Wednesday, November 18. Leave the approval lines for Wei and me blank.
>
> Piotr

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TB30\_drawings\_Rev0.pdf](inputs/TB30_drawings_Rev0.pdf) · PDF, 40 KB
- [WP-121\_GA-12\_guy\_anchor\_link.pdf](inputs/WP-121_GA-12_guy_anchor_link.pdf) · PDF, 137 KB
- [WP\_form\_blank.docx](inputs/WP_form_blank.docx) · Word document, 39 KB
- [rack\_inventory\_2026-11-09.xlsx](inputs/rack_inventory_2026-11-09.xlsx) · Excel workbook, 8 KB
- [shop\_data.xlsx](inputs/shop_data.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WP-127\_TB-30\_tilt\_base.docx](output/WP-127_TB-30_tilt_base.docx) · Word document, 53 KB

WP-127\_TB-30\_tilt\_base.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WP-127_TB-30_tilt_base.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WP-127_TB-30_tilt_base.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Piotr,
>
> WP-127 for the TB-30 is ready on the form: 11 pages, your approval line and Wei's left blank. The lot comes to 142.3 hours, with RD-1 (21.9), LA-2 (19.9) and HBM-1 (17.2) carrying the most. Overnight cures, weld cooling and the HBM-1 run-in are not in those hours.
>
> **For Betty to order**
> - 4140 HT round, 2-1/4 in, 28-32 HRC with cert: 4 ft, for 4 pins.
> - C93200 cored bar, 2-1/4 x 1-1/4 x 13 in: 2 bars, for 12 bushings.
> - 7/8-9 x 3-1/4 A325 galvanized bolts: 18, but wait for Wei's answer below.
> - 1-1/2 in F844 galvanized washers: 7.
> - Grease: 3 cartridges, once Wei names the type.
> - A 3/4 x 10 in steel lifting bar, if there isn't one in the shop.
>
> No plate or pipe to buy. What is on the rack covers about the first 5 units. Y-PL-34 and Y-PP-04 have to be inside 24 hours before cutting, so get them in before Monday, November 30.
>
> **Questions for Wei**
> 1. Are the 3-1/4 bolts long enough? Two plates, two washers and the nut stack to 3.10-3.26 in, so some bolts could end short of the nut face. The usual length rule gives 3-1/2. If he changes it, we buy 48, not 18.
> 2. Is he fine with tighter hinge heights? The print allows 2.500 ±.010 on each half, but the pin only has .007 to spare. Primer between the plates also lifts the upper half .006. I wrote 2.503 for the lower and 2.497 for the upper, ±.003 each. Both are inside his print.
> 3. What grease? The drawing doesn't say.
> 4. Can the center-drill mark stay in the end of the pin? I assumed yes.
>
> **Watch these**
> - **Lug boring:** this is the riskiest cut. The only bar that fits the rough hole is the 1-1/8, hanging out 9 in. The first piece will tell us, and a slower fallback speed is in the op.
> - **Hinge block weld:** it needs 225 F preheat because the block is 3 in thick.
> - **Drilling order:** the first flange has to be signed off before any base plate is drilled, because it is the pattern for the bolt holes.
>
> Times marked E are my estimates where the planning sheet has nothing. I dated it November 18.
>
> Adam
>
> Files are in /work/output:
> - WP-127_TB-30_tilt_base.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 4 | 1 |
| Without it | 23 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Materials, steps, sizes, checks and machine hours are complete and match the drawings and shop rules. The remaining slips are small: about two hours in 142, and details a machinist handles on the spot and later checks catch.
- **Nothing** (the middle answer). The procedure is complete, follows the drawings and shop rules, and catches the hard problems. Its slips are small: about two hours in 142, one drill speed, and a hole check that later steps back up.
- **Nothing**. Materials, operations, sizes, hold points and hours are complete, and those I checked match the drawings and shop data. The known faults are small: about two hours in 142, and details a machinist or inspector would handle.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Add 6 minutes per pattern lift to the base plate and flange drilling times, then correct their lot hours, the radial drill total (about 24.2) and the overall total (about 144.6). (12 minutes)
  - Reword the run order and the gusset cutting step so one gusset is cut, cleaned up and signed off before the other 47 are cut. (5 minutes)
  - In the socket cross-hole step, replace the drill-shank check with a straight 13/16 pin or bar passed through both walls, and add that pin to the tool list. (5 minutes)
- **23 minutes** (counts)
  - Add 6 minutes per pattern-flange lift to the base plate and flange drilling steps, then raise their lot hours, the radial drill hours and the job total by about 2.3 hours. (12 minutes)
  - Change the run order and gusset steps so one gusset is cut, cleaned and signed off before the other 47 are cut, and match the hold-point table. (7 minutes)
  - In the mast socket drilling step, replace the drill-shank check with a straight 13/16 pin or bar passed through both walls, and add it to the tool list. (4 minutes)
- **26 minutes**
  - Add 6 minutes per pattern lift to the base plate and flange drilling times, then correct both lot hours, the radial drill total (about 24.2) and the grand total (about 144.6). (15 minutes)
  - Reword the run order and gusset steps so one gusset is cut, cleaned and signed off by the inspector before the other 47 are cut. (6 minutes)
  - In the socket cross-hole step, replace the drill-shank check with a straight 13/16 pin or bar passed through both walls, and add it to the tools and hold-point check. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Radial drill hours are too low. Drilling the base plates and 11 flanges means lifting a 55 lb pattern flange on and off each time, but no time is allowed. At the shop's 6 minutes per lift, about 2.3 hours are missing from the schedule. *(fact or figure)*
2. The run order lets all 48 gussets be plasma cut as a lot, but the first-piece check of their shape comes after that. This contradicts the procedure's own hold rule; the first gusset should be approved before the rest are cut. *(reasoning or advice)*
3. The mast socket's cross holes are checked by passing the 13/16 drill's shank through both walls. That shank is a taper smaller than the hole, so misaligned holes could pass. A 13/16 pin or bar should be used. *(reasoning or advice)*

Slips that would do no harm:

1. Two drill press steps mishandle the 1/2 in spotting drill speed. The hinge block step gives none (should be 440 rpm), and the hinge pin step gives 440 where the shop's rule for that harder steel gives 260. *(fact or figure)*

The verdict: A thorough, usable shop procedure: the material list, shortages, machining sequence, weld preheats and hour totals hold up against the shop's data. It needs small fixes: understated radial drill hours, a gusset check that comes too late, and a weak hole-alignment check.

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
| What it does best | It plans the welded hinge properly: rough drilling first, preheating the thick block, then finish boring both halves to matched heights that allow for primer. | It foresees the hard parts of this job, setting bore heights to allow for primer, preheating the thick block, and roughing before welding then boring afterwards. | It plans the hard parts well: rough before welding, correct preheat, bore in one setup, and ream bushings after pressing, all on shop tooling. |
| What holds it back | Radial drill hours are about 2.3 short because lifting the pattern flange on and off is not timed, so the schedule is light there. | Radial drill time is about 2.3 hours short because repeated lifting of the pattern flange is not counted, which affects the schedule. | Radial drill hours are about 2.3 short because repeated lifts of the pattern flange are not counted, so the schedule loads light. |
| Why this grade | The evening crew could build from this. Material, shortages, setups, speeds and hold points are nearly all right, and it catches traps many would miss. The drill hours, gusset check order and socket hole check are quick corrections. | A crew new to the job could build from it. Material, shortages, setups, speeds and checks are nearly all right, and it spots fit problems many would miss. The errors are few and quickly corrected. | A crew new to this product could build from it, and the buyer could order from it. It catches material, weld and fit problems many would miss. The errors are few and fixable with small edits. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The material list, order of work, sizes, hold points and hours are sound and can be scheduled from. A few steps lack lifting, holding or pin-support instructions that an evening crew new to the job needs.
  - In the step for reaming the bushings by hand, say how the 110 lb upper half is lifted to the bench and held still. (8 minutes)
  - Add the weight and crane lift to the cutting steps for the gusset plate, the pin bars and the short pipe. (8 minutes)
  - In the lower-half boring step, tell the operator to put supports under the locating pins so they stand above the plate and can be measured from. (5 minutes)
- **23 minutes** (counts). The materials, sequence, sizes, inspections and hours are sound enough to order and schedule from. But an evening crew new to the job needs the missing lifting, holding and pin support instructions before starting.
  - In the hand reaming step, say how the 110 lb upper half is lifted to the bench and how it is held while the bushings are reamed. (8 minutes)
  - Add the weight and lifting method to the cutting steps for the gusset plate, both pin bars and the short pipe, as shop rules require. (10 minutes)
  - In the lower half boring step, specify supports under the bolt holes so the locating pins stand above the plate and can be measured from. (5 minutes)
- **28 minutes**. The materials, sequence, sizes and hours are sound and follow the drawings. But an evening crew new to the job would lack lifting and holding instructions for some heavy pieces, and two measuring instructions do not work as written.
  - In the step for hand reaming the bushings, add how the 110 lb upper half is lifted to the bench, supported and clamped while the reamer is turned. (10 minutes)
  - Add the weight and crane instruction to the cutting steps that omit them: gusset plate, both pin bars and the short pipe. (10 minutes)
  - In the lower-half boring step, specify supports under the four bolt holes so the locating pins stand above the plate and can be measured from. (5 minutes)
  - Change the socket cross-hole check to a 3/4 in bar long enough to pass through both walls, because the drill named cannot reach. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The step for hand reaming the bushings never says how the 110 lb upper half is held, what it weighs or how it is lifted to the bench. The request asked for holding on every operation, and shop rules require weight and lift. *(missing)*
2. Several cutting steps load heavy stock with no weight or lifting method: the gusset plate (about 306 lb), the pin bars (92 and 54 lb) and the short pipe (181 lb). The procedure claims the weight is always in the step. *(missing)*
3. When boring the lower half, the operator lines up on 3 in locating pins in the bolt holes. Nothing says to support them, so they can drop flush with the plate, leaving nothing to measure from. Supports under those holes should be specified. *(missing)*
4. The socket's cross holes are to be checked by passing the drill through both walls, but the same step says the drill is too short to reach across. A longer 3/4 in bar or pin is needed to prove the holes line up. *(does not work)*

Slips that would do no harm:

1. Speeds for the small starter drill are off in two drill press steps. The pin step shows 440 rpm where the shop rule gives 260, and the hinge block step gives none where it should be 440. *(fact or figure)*

The verdict: A thorough, usable procedure: the material, shortages, machining order, nearly all speeds and the hours total hold up. Before the evening crew uses it, a few steps need missing lifting and holding instructions, and one hole check cannot be done as written.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It plans the hard parts properly: roughing before welding, boring after, and tightened hinge heights so the pin still fits once painted. | It spots the real traps before metal is cut: tight hinge heights, possibly short bolts, 225 F preheat, and the right drilling and boring order. | It spots real build problems before metal is cut, such as hinge height against primer thickness, short bolts and block preheat, and gives workable answers. |
| What holds it back | Some steps handle heavy stock without giving weight or lift, and the bushing reaming step never says how the 110 lb part is held. | Some heavy loads and the bushing reaming step lack weight, lifting or holding instructions, and the locating pins at boring have nothing supporting them. | Several heavy lifts, and the bushing reaming step, lack the weight, lifting or holding instructions that shop rules require. |
| Why this grade | Material, shortages, speeds, hold points and hours are nearly all right, and it catches design problems many would miss. The missing lifting notes and locating pin supports are quick additions, not reasons to reject it. | Complete on the company form, with sound material counts, speeds, hold points and hours, plus sharp questions for the engineer. The missing lifting notes and pin supports are quick fixes; most experienced machinists would miss more. | Complete, usable procedure with sound stock choices, speeds, sequence, inspections and hours. It catches fit problems many would miss. The missing lifting notes and locating-pin supports are quick fixes in review, not reasons to reject it. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both ops tell the operator to jib a second plate (the 55 lb first TB30-04) onto each workpiece, line it up to the edges and C/L, punch four holes through it and lift it off. The run times allow only one load and clamp of the workpiece. The pattern handling should have been added as an E estimate, as was done for rolling the pipe in TB30-05 op 40. RD-1 is therefore understated.
  - Dropped: Times follow the planning sheet, which says elements include normal handling and allows a minute per hole to locate. The 2.3 h shortfall is an assumption.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every lot-hour line and the whole hours-by-machine table from setup, run time and quantity: all agree, total 15.00 + 127.3 = 142.3 h
- Rebuilt most run times from the Planning Times sheet (plasma, saw, drill, turn, bore, weld, coat, assembly): all agree
- Checked spindle speeds against SFM, diameter and the at-or-below rule, including half speed for long bars: right except the 1/2 in spotting speeds on DP-1
- Nested the 1 in plate on PL-18 and Y-PL-34 with the shop spacing: the stated counts fit and the 18 in drop is right
- Recounted pieces per bar for SQ-01, PP-05, Y-PP-04, RD-10 and BZ-02 with kerf, vise end and chucking: all right; the pin and bushing shortages are right
- Checked hardware quantities, shortages, reserved stock and the bolt stack length: right
- Checked hinge geometry: 8.750 and 3.25 offsets, .007 pin float, primer lift, bar height settings 1.940 and 3.747, 4 in spacer to dowels, spindle clearance: all right
- Checked WPS choice, preheat by thickness, fillet sizes and weld sequence against the prints and the weld sheet: right
- Checked hold points against planning note 9: every part number and both weldments are covered
- Checked weights and lifting instructions op by op against planning note 11: several ops over 50 lb say nothing
- Viewed all 11 page images: readable, no overlaps, approval lines for engineering and shop manager blank

Inspector 2:

- Cut list re-figured with kerf, vise end and nest gaps (8 pins from RD-10, 3 + 9 sockets, 6 bushings per bar, 1 in plate nest): all counts and shortages agree
- Hardware needs against rack count: 18 bolts and 7 washers short, rest covered; correct
- Spindle speeds recalculated at 3.82 x SFM / dia and set at or below: the drill, tap, turn, bore and face mill settings are sound; HBM bars are correctly at half SFM
- Run times rebuilt from the planning sheet: they reproduce, but the pattern-plate handling in the two RD-1 plate ops is not counted
- Lot hours and machine totals re-added: 15.00 setup + 127.3 run = 142.3, correct from the listed times
- Hinge geometry (3.25 bore offset, 1.940 and 3.747 bar heights, 4 in spacer to dowels, .007 pin float, primer .006): all correct
- Preheat and WPS against the welding sheet (70 F on 1 in plate, 225 F on 3 in block, WPS-03): correct
- Hold points against planning note 9: first piece for all 10 numbers plus a hold after welding and before boring are present
- Dowel length checked against the HBM-1 setup stack for TB30-110: the dowel ends flush with face A
- Page images, form headings and blank approval lines checked: readable, 11 pages, approvals blank

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sequence: lug bores and block bore are roughed before welding (lug about 1-3/8, block 1-3/4 or 1-7/8; at least .12 stock on diameter), then finish bored on HBM-1 after welding, cooling and any straightening: lugs 1.505/1.508 in one line, block 2.000/2.001, both 2.500 ±.010 from the mating face and 8.750 ±.015 from the bolt pattern centerline. Bushings are pressed in after coating and the ID is brought to 1.503/1.505 after pressing.
   - The work **agrees**
2. 1 in A572 plate (12 base, 12 flange, 24 lugs) fits on unreserved stock: Y-PL-34 (60 x 120) gives 10 base plates and 8 flanges; remnant PL-18 (48 x 72) gives 2 base plates, 4 flanges and 24 lugs, with 3/4 spacing and 1/2 edge. Y-PL-31 is reserved to 26-112 and Y-PL-29 is A36. No 1 in plate to buy.
   - The work **differs, and the work is right**: Different split between the same two plates; I laid it out and it fits. Nothing to buy either way.
3. Pin bar 4140 HT 2-1/4: saw 9-5/8, with 1/16 kerf and 3 in vise end RD-10 (82 in) gives 8 of 12 pins. Short 4 pins, about 42 in, so buy about 4 ft. RD-09 is 1045 and not usable.
   - The work **agrees**
4. Bronze: 1.50 + 1/16 + 1/8 = 1.69 in per bushing and 11.5 in usable per 13 in bar gives 6 per bar. 24 bushings need 4 bars; 2 on hand; buy 2.
   - The work **agrees**
5. Sockets: saw 12-1/8; 10 pieces from Y-PP-04 (10 ft 6 in) and 2 from PP-05 (4 ft), none to buy. Blocks: saw 6-1/8, 12 pieces need about 77 in of SQ-01 (122 in), none to buy. Gussets (48) come from PL-23 or FB-03, none to buy.
   - The work **differs, and the work is right**: Takes 3 sockets from PP-05, not 2; 48 in less 3 in vise end yields 3. Nothing to buy.
6. Hardware short: 7/8-9 x 3-1/4 A325 bolts, need 48, have 30, buy 18. 1-1/2 F844 washers, need 12, have 5, buy 7. Nuts (48 of 64), 7/8 washers (96 of 140), cotter pins (12 of 38) and grease fittings (12 of 50) are covered.
   - The work **agrees**
7. Spindle settings at or below 3.82 x SFM / D: RD-1 15/16 drill 290 rpm, 1-5/16 and 1-3/8 drills 200 rpm, 13/16 drill 290 rpm; LA-2 socket bore 5.64 dia 230 rpm; pin finish turning 780 rpm on LA-1 or LA-2; HBM-1 lug bore 1.505 at half SFM for bar overhang (8 in on a 1-1/8 bar) 290 rpm.
   - The work **differs, and the work is right**: Only the socket bore differs: 9-1/2 in overhang on a 2 in bar exceeds 4 diameters, so half speed gives 104.
8. Preheat by thickest part: hinge block joint (3 in) 225 F; 1 in plate joints 70 F; WPS-03. Lot hours from the planning times come to about 135 h in all (roughly 115 to 155 depending on routing choices), with HBM-1 about 19 h, welding about 17 h, LA-1 and LA-2 together about 30 h and RD-1 about 16 h. Whatever the route, section 6 must equal the sum of the operation lines.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
