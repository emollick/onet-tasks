# Batch and nest Thanksgiving week's gasket orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11971

> **O\*NET task:** Sort shop orders into groups to maximize materials utilization and minimize machine setup time.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Sort 20 gasket orders into cutting runs, fit them on the least material with the fewest changeovers, and tell the owner what to buy and what slips. |
|:---|:---|
| Employer (invented) | Cross Timbers Gasket & Supply, LLC, Oklahoma City, OK |
| To hand over | Excel run plan with part positions, PDF nest maps and a one-page note |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **40 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, 50 minutes; three more on the confirmed mistakes: 38 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Sullivan  
> **To:** Programming  
> **Date:** Thursday, November 19, 2026, 7:06 AM  
> **Subject:** FW: Thanksgiving week on the cutter
>
> Dylan is out until the 30th, so this one is yours.
>
> Group the open orders into runs and lay out the week. I want to open as little material as we can, and I want Josiah cutting, not changing over. He should be able to walk in Monday and run it without asking anybody anything.
>
> To me by Friday 3:00:
>
> 1. **Excel workbook.** The run order, load by load, with start and finish times, what gets changed over at each load, and which sheet, drop or roll (with lot) it comes from. Then a parts list for every load: SO and line, size cut, and X and Y of each part's center from the lower left corner.
> 2. **PDF of the nest maps.** One page per load, to scale, parts labeled by SO and line.
> 3. **One-page note to me, Word or PDF.** How many of each sheet Bonnie should release from Dallas, how much of each material we open, any order you put on a different material than it calls for, and anything that won't make it out that week: what, when it goes instead, and why that one.
>
> Every order on the book gets laid out, including anything that slides. No overtime. Nobody is calling customers this week, so work from what's on file.
>
> Ruth Sullivan  
> Cross Timbers Gasket & Supply, LLC  
> Oklahoma City
>
> ---------- Forwarded message ----------  
> **From:** Nicholas Crabtree  
> **To:** Ruth Sullivan  
> **Date:** Wednesday, November 18, 2026, 4:31 PM  
> **Subject:** Thanksgiving week on the cutter
>
> Ruth,
>
> Here's the whole book, 20 orders, a little over 600 pieces, and everybody wants theirs before the holiday. Attached:
>
> - Open orders, printed this afternoon
> - Bonnie's rack count, and her email about the sheet on hold in Dallas
> - Josiah's cutter hours and Duane's truck times
> - Setup card and Ngozi's customer list
> - Stiles drawing for the 2207 cooler
> - Emails from Grace Garcia at Arbuckle and Frank Bergstrom at Frontier
>
> Frank's is the HOT one.
>
> Nick

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SHX-2207-C.dxf](inputs/SHX-2207-C.dxf) · CAD drawing (DXF), 42 KB
- [SHX-2207-C.pdf](inputs/SHX-2207-C.pdf) · PDF, 20 KB
- [customer\_standing\_requirements.docx](inputs/customer_standing_requirements.docx) · Word document, 37 KB
- [cutter\_setup\_card\_CT-07F.pdf](inputs/cutter_setup_card_CT-07F.pdf) · PDF, 5 KB
- [email\_bonnie\_will\_call\_hold.eml](inputs/email_bonnie_will_call_hold.eml) · email, 1 KB
- [email\_frank\_bergstrom\_FE-11940.eml](inputs/email_frank_bergstrom_FE-11940.eml) · email, 1 KB
- [email\_grace\_garcia\_PO\_AR-664102.eml](inputs/email_grace_garcia_PO_AR-664102.eml) · email, 1 KB
- [email\_josiah\_cutter\_week\_of\_11-23.eml](inputs/email_josiah_cutter_week_of_11-23.eml) · email, 1 KB
- [open\_shop\_orders\_2026-11-18.xlsx](inputs/open_shop_orders_2026-11-18.xlsx) · Excel workbook, 10 KB
- [sheet\_stock\_count\_2026-11-18.csv](inputs/sheet_stock_count_2026-11-18.csv) · CSV table, 2 KB
- [shipping\_thanksgiving\_week.txt](inputs/shipping_thanksgiving_week.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cutter\_Schedule\_wk\_2026-11-23.xlsx](output/Cutter_Schedule_wk_2026-11-23.xlsx) · Excel workbook, 78 KB
- [Nest\_Maps\_wk\_2026-11-23.pdf](output/Nest_Maps_wk_2026-11-23.pdf) · PDF, 246 KB
- [Note\_to\_Ruth\_wk\_2026-11-23.docx](output/Note_to_Ruth_wk_2026-11-23.docx) · Word document, 38 KB

Nest\_Maps\_wk\_2026-11-23.pdf (the first 1 of 19 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Nest_Maps_wk_2026-11-23.pdf, page 1" width="300"></a>

Note\_to\_Ruth\_wk\_2026-11-23.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Ruth_wk_2026-11-23.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruth,
>
> The workbook, nest maps and one-page note are ready. Nineteen of the 20 orders go out on time with no overtime. Josiah runs 15 loads over Monday and Tuesday and finishes at 2:40 both days.
>
> - **Dallas:** Bonnie should release 1 sheet of PTFE-GF-16 and nothing else, by 4:00 Friday. That comes to \$827 with freight. All the NA-16 and graphite orders fit on what's in the rack.
> - **What slides:** Frontier 26-4425, the HOT one, gets cut first thing Monday 11/30 and goes on that day's truck.
>     - Frank's dock closes at noon Tuesday and the plant is off until the 30th. He starts hanging doors December 1.
>     - Only the Monday 11/23 truck would reach him before that, and there's no room in that morning for his 2 hours 40 minutes.
>     - Nobody has told him the date.
> - **Different material:**
>     - Mustang 26-4427 goes from neoprene to nitrile.
>     - Kelley 26-4432 goes from neoprene to EPDM.
>     - Kelley 26-4433 goes from red rubber to EPDM.
>     - Ngozi's list allows all three without a call, but the switch has to be written on the tickets.
> - **Arbuckle 26-4421:** This is laid out to Grace's Wednesday email, not the printed book. Line 3 is 10" 300# and line 5 is 12 pieces.
>
> **Please have these checked before Monday:**
> 1. **Hole pattern on Plains 26-4423 and Mustang 26-4427.** The orders give the hole count and size but no pattern. I put one at each corner and spaced the rest evenly. Compare it to an old ticket before load 7, Monday at 1:19.
> 2. **Pipe-size dimensions.** There was no copy of ASME B16.21 in the file, so I used the standard sizes from memory. Compare the Cut Sizes tab to the shop copy before load 1.
>
> I checked every load for piece counts, edge margins and spacing between parts. The maps are 11 x 17, so print them at 100% to keep the scale.
>
> Files are in output/:
> - Cutter_Schedule_wk_2026-11-23.xlsx
> - Nest_Maps_wk_2026-11-23.pdf
> - Note_to_Ruth_wk_2026-11-23.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 613 pieces are laid out, correctly sized and spaced, and the timing, material and delivery choices hold up. The one gap concerns a backup plan for a late Monday, which changes nothing in the schedule itself.
- **Nothing** (the middle answer). Piece counts, sizes, times, lots and layouts hold up, and the right order slides. The unmentioned extra sheet matters only if Monday starts late. Guessed hole patterns are openly flagged.
- **Nothing**. All pieces are laid out, fit their sheets with proper spacing, and finish in time for their trucks. Material choices follow customer rules. The fallback's missing sheet purchase matters only if Monday runs late, and assumptions are plainly flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Add to the note's late-Monday bullet that skipping Red Dirt's pieces means buying another NA-16 sheet, about \$168 plus freight, for the 11/30 week, because none will be left.
- **10 minutes** (counts). Add to the note's late-Monday bullet that skipped Red Dirt pieces need another NA-16 sheet, \$168, and whether to release it from Dallas by Friday 4:00 or buy later.
- **10 minutes**. Add to the note's late-Monday advice that skipped Red Dirt pieces need another 1/16 in. sheet, about \$168 plus any freight, and say when Bonnie must order it.

**Confirmed mistakes**

Mistakes that matter:

1. The note's late-Monday fallback is to skip Red Dirt's pieces and cut them the week of 11/30. The plan uses up every usable 1/16 in. (NA-16) sheet and buys none, so another would have to be bought. The note does not say so. *(reasoning or advice)*

The verdict: A strong, ready-to-run plan: all 613 pieces are laid out correctly, times and changeovers hold, only one sheet is bought, and the right order slides. Its one flaw is a late-start backup that overlooks having no sheet left for the postponed pieces.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Nests all 613 pieces tightly enough to buy only one Dallas sheet, while meeting every truck, lot, cure-date and substitution rule. | Nests all 613 pieces within the spacing rules, buys only one Dallas sheet, and gets 19 of 20 orders out on time. | Fits all 613 pieces into legal, tightly nested loads that buy only one Dallas sheet and get 19 of 20 orders out on time. |
| What holds it back | The late-Monday fallback delays Red Dirt's pieces without saying that no 1/16 in. sheet would be left to cut them from. | The late-Monday fallback of skipping Red Dirt's pieces does not say it would require buying another 1/16 in. sheet. | The late-Monday fallback for Red Dirt does not say another 1/16 sheet would have to be bought, since the plan uses them all. |
| Why this grade | The operator could run this Monday as written. Piece counts, spacing, changeovers and times check out, the right order slides, and little material is opened. The one real gap affects only a backup plan. | Piece counts, part positions, spacing, times and lot rules all held up when checked. It catches the emailed order changes and the expired rubber roll, and picks the right order to slide. The one flaw sits in a backup plan. | Piece counts, round-part spacing, times, lots and customer rules checked out, and the HOT order slides for a sound reason. The operator could run it Monday. The one real gap sits in a backup plan, not the schedule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Piece counts, sizes, rolls, timings and material choices match the orders and shop rules. Run in the order given, every truck is met. The loose "last minute" times and missing backup-sheet warning matter only if Monday goes wrong.
- **Nothing** (the middle answer). Every piece is laid out, fits its sheet, and is scheduled to make its truck, with one justified delay. The misleading latest-finish times and missing sheet warning matter only if the day runs late. The assumed hole pattern is openly flagged.
- **50 minutes**. The plan is sound: every piece is laid out with proper spacing, times add up, and the right order slides. But some hole positions are guesses, and the printed latest times could mislead the operator if Monday runs late.
  - Compare the guessed bolt-hole positions on the Plains door gaskets and Mustang lid gaskets with an old ticket before they are punched Monday afternoon. (15 minutes)
  - Correct the "last minute off the cutter" times on the run order and maps so they allow for later loads, chiefly load 4, which protects Deer Creek's truck. (20 minutes)
  - Check the pipe-flange gasket sizes, which were written from memory, against the shop's copy of the standard before the first sheet is cut. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **38 minutes**
  - Work each load's limit backward from the loads behind it, correct the workbook's time column, and replace the printed times on about 16 nest map pages. (30 minutes)
  - Add to the note that skipped Red Dirt rings need another NA-16 sheet, about \$168 plus any freight, and that the Dallas hold ends Friday at 4:00. (8 minutes)
- **40 minutes** (counts)
  - Recalculate each load's latest finish so the loads behind it still make their trucks and the 3:15 stop, then correct the workbook and the nest map page headings. (30 minutes)
  - Add to the note that skipped Red Dirt rings need another \$168 sheet, since none is left over, and that adding it to today's Dallas order costs no extra freight. (10 minutes)
- **40 minutes**
  - Recalculate each load's latest finish by working back from the loads behind it, then correct the workbook's time column and the header on all 19 nest map pages. (30 minutes)
  - Add to the note that skipped Red Dirt rings would need another NA-16 sheet, about \$168, and that Dallas only holds sheets until Friday 4:00. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "last minute off the cutter" times ignore the loads waiting behind. Load 4 shows Tuesday 2:00 PM, but running past about 12:46 Monday makes Deer Creek miss its truck. Load 14 shows 3:15 PM; its real limit is 1:49 PM. *(reasoning or advice)*
2. If Monday starts late, the note says to skip Red Dirt's rings and cut them the following week. It never warns that the plan uses every usable sheet of that material and orders none, so another sheet would have to be bought. *(reasoning or advice)*

The verdict: A strong, usable plan: all 613 gaskets are laid out correctly, only one sheet is bought, and the right order slides. Its printed per-load deadlines overstate the slack, and the late-start backup omits that no sheet would be left.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every one of the 613 pieces is placed with correct spacing, and 19 of 20 orders ship on time with only one sheet bought. | It fits all 613 pieces onto very little material, buying one sheet, and gets 19 of 20 orders out on time without overtime. | It nests all 613 pieces tightly within the shop's spacing rules, buys only one sheet, and gets 19 of 20 orders out on time. |
| What holds it back | The "must be off by" times ignore the loads waiting behind, so a late-running Monday could make Deer Creek miss its truck without warning. | The "last minute off" times ignore later loads, so Josiah could think he has slack on load 4 and miss Deer Creek's truck. | The "last minute off the cutter" times ignore the loads waiting behind, so trusting load 4's Tuesday limit could make Deer Creek miss Monday's truck. |
| Why this grade | The cutter operator could run this Monday as written. It avoids the traps in the orders, buys very little material and explains the one late order well. The misleading deadlines matter only if the day runs late. | Counts, spacing, lots, cure dates and the customer's emailed changes all check out, and the right order slides. The misleading deadlines and weak late-start advice only bite if the day runs late. Few programmers would nest this tightly. | The plan works as written: counts, spacing, lots, changeovers and ship times hold, and the right order slides. The misleading latest-finish times and thin late-start advice only matter if the day slips. Most programmers would open more material. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Piece counts: all 613 parts match the order book, with Arbuckle 26-4421 line 5 at 12 per Grace's email (book total 609).
- Nest geometry: every load rebuilt from the Parts List. Edge margins are at least 0.38 in.; gaps are at least 0.129 in. in sheet and 0.25 in. in rubber and sponge. No overlaps, and inside parts are cut first.
- Cut times: recalculated part by part from the setup card's speeds, outline and hole allowances. All 19 loads match.
- Changeovers: material, knife, punch, load and wipe-down minutes traced in sequence. Monday and Tuesday both finish at 2:40, and 11/30 finishes at 9:40.
- Ship cutoffs: every order except Frontier is off 30 minutes before its truck or UPS, or by end of shift Tuesday for Wednesday.
- ASME B16.21 ring and full-face sizes, bolt circles and hole sizes checked from trade knowledge. No errors found.
- Stiles channel gasket checked against the DXF: 22.00 OD, 20.50 ID, 0.375 rib, one piece. Correct.
- Customer rules checked: Arbuckle single lot, Deer Creek cure date, the Kelley and Mustang substitutions, Plains no substitution. All followed.
- Dallas release checked: one PTFE sheet is needed, and NA-16 and graphite fit on the rack stock. \$742 + \$85 = \$827 is correct.
- Nest map PDF: 19 pages for 19 loads, true 1:6 scale. Round part positions and diameters match the Parts List.
- Note's fallback advice for a late Monday checked against the Material tab. It fails because no usable NA-16 is left.

Inspector 2:

- Piece counts: all 613 parts match the order book line by line, with 26-4421 line 3 as 10 in. 300# and line 5 as 12 pieces per Grace Garcia's email
- Nest geometry rebuilt in code from every X and Y: every edge margin is at least 3/8 in., sheet goods gaps are at least 1/8 in., rubber gaps are at least 1/4 in., and nothing overlaps
- Cut inches, outlines, hole counts and minutes recalculated for all parts: all match the setup card speeds
- Changeovers traced load by load (material, knife, punch, wipe-down): correct, and both days finish at 2:40 PM
- ASME B16.21 ring and full-face sizes, bolt circles and holes checked from trade knowledge: correct
- Stiles SHX-2207-C compared with the DXF: OD, ID and 3/8 in. rib match
- Material lots, Deer Creek cure date, Arbuckle single lot, substitutions and Dallas release cost (\$827): correct
- Frontier slide logic checked against dock hours, truck times and Monday capacity: holds up
- Nest map PDF: 19 pages, 1:6 scale confirmed on 11 x 17, labels and counts match the parts list
- Per-load deadlines compared with the downstream schedule: they do not protect the loads that follow
- Note's 'if Monday starts late' advice compared with NA-16 stock: no sheet is left for the balance

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. READ THIS FIRST. A gasket is a flat ring. OD is its outside diameter, ID its inside diameter. The round piece cut out of the middle is waste unless a smaller gasket is cut from it. A load is one sheet, drop or roll pull on the table. FF = full face (goes out to the flange edge and has bolt holes). RF ring = plain ring.
   - The work **agrees**
2. STANDARD SIZES (ASME B16.21), OD/ID in inches.<br>150# ring: 1" 2.62/1.31; 1-1/2" 3.38/1.91; 2" 4.12/2.38; 2-1/2" 4.88/2.88; 3" 5.38/3.50; 4" 6.88/4.50; 6" 8.75/6.62; 8" 11.00/8.62; 10" 13.38/10.75; 12" 16.13/12.75; 14" 17.75/14.00; 16" 20.25/16.00; 18" 21.62/18.00; 20" 23.88/20.00; 24" 28.25/24.00.<br>300# ring: 1-1/2" 3.75/1.91; 2" 4.38/2.38; 3" 5.88/3.50; 4" 7.12/4.50; 6" 9.88/6.62; 8" 12.12/8.62; 10" 14.25/10.75; 12" 16.62/12.75.<br>Full face: see c2. IDs are the same as the rings.
   - The work **agrees**
3. PIECES. The order print totals 609. Grace Garcia's email adds 4 (3" 300# goes from 8 to 12) and changes the 10" to 300#, so 613. After the right switches: NA-16 247, NA-8 60, EPDM 58, nitrile 34, white nitrile 32, PTFE 96, graphite 54, sponge 32.
   - The work **agrees**
4. BEST MATERIAL RESULT FOUND (every layout checked by code for gaps, edges and counts).<br>NA-16: two full sheets K2318 (65 and 76 pieces) and the 52 x 60 drop K2291 (106 pieces). Buy 0. All Arbuckle pieces on the K2318 sheets. Typical nest: 24" ring > 18" > 14" > 10" 150# > 6" 300# > 3" 300# > 1" 150#. One ring fits inside another when its OD is at least 0.25 in. smaller than the other's ID. Examples that do NOT fit: 1-1/2" 150# (3.38) in a 3" ring (3.50); 10" 300# (14.25) in a 14" ring (14.00); 12" 150# (16.13) in a 16" ring (16.00).<br>Without nesting inside rings the same work needs about 6 NA-16, 3 PTFE, 2 graphite and 3 NA-8 sheets, which is what leads people to take everything on hold.<br>NA-8: one full sheet J9907 (38) and the 34 x 60 drop J9862 (22). Using the second full sheet instead of the drop is allowed but not best.<br>PTFE: two sheets, 1 on hand + 1 from Dallas. One sheet is impossible: the 8" rings, the 10" rings and the 18 of the 22 6" rings that cannot go inside a 10" cover 3,735 sq in; a sheet is 3,600.<br>Graphite: one 60 x 60 sheet, 54 pieces. Buy 0.<br>EPDM: three pulls. Two of 60 in. from N-25-208 (has 122 in.) and one of about 34 in. from N-24-117. One more pull is acceptable.<br>Nitrile: pulls of 60 and about 21 in. White nitrile: 60 and about 22 in. Sponge: four pulls of 59 in., each with four 29 x 23 and four 24 x 12 cut from inside them.<br>Dallas total: 1 PTFE at \$742 plus \$85 freight. Taking the whole hold would be \$2,306 plus freight.
   - The work **agrees**
5. REFERENCE RUN (start: clean table, fixed knife, 3/4 punch).<br>Mon: NA-16 three loads 7:00-11:04. EPDM three loads 11:04-1:16 (first the pull with only 3/4 holes, then 3/4 and 7/8, then 7/8 and 1; knife to short oscillating). Nitrile two loads 1:16-2:36 (1/2 punch).<br>Tue (clean table): white nitrile two loads 7:00-7:58. NA-8 two loads 7:58-10:59 (knife back to fixed; 3 punch changes). PTFE two loads 10:59-1:10. Graphite one load 1:10-2:36.<br>Mon 11/30: sponge, four loads, 7:00-9:36, on the 2:30 truck.<br>Changeovers Mon-Tue: 7 material x 15 = 105; 15 loads x 6 = 90; 2 knife x 9 = 18; 6 punch x 6 = 36; wipe-down 0. Total 249 min. About 39 minutes are free at the end of each day.<br>Cutting minutes by material: NA-16 211, NA-8 127, EPDM 78, nitrile 47, white nitrile 32, PTFE 104, graphite 64, sponge 108 (these do not depend on the layout, so use them to check any worker's times).<br>Other orders are fine if c10 and c11 hold. Examples: PTFE before NA-8 on Tuesday (wait for 10:00); NA-8 started Monday afternoon with white nitrile and nitrile later. Running the white nitrile first on Monday saves nothing: the EPDM and NA-16 runs would then finish about 2:24 at best, after the 2:00 truck cut-off, unless the truck orders are kept off the last load. It is acceptable if c10 and c11 still hold.
   - The work **agrees**
6. WHAT SLIDES. Mon and Tue give 990 minutes. The seven runs use about 912, leaving about 39 free at the end of each day. Sponge needs 156 (15 + 9 + 24 + 108), so it cannot fit. Sliding the Red Dirt stock order instead, the tempting choice because partials are allowed, frees only about 77 cutting minutes, no setup, and wastes ring centers it would have filled. The total then still comes to about 992 minutes against 990, and whole loads do not divide neatly into two days, so sponge still does not fit. Sliding the PTFE order would make room but that acid unit is down only on Thanksgiving Day. Frontier's dock shuts at noon Tuesday 11/24, the truck cannot get there before about 3:00 any day, and their crew starts on 12/1. Monday 11/30 therefore costs the customer nothing, whatever the HOT flag says.
   - The work **agrees**
7. RUBBER. Kelley and Mustang allow an equal-or-better rubber that suits the service. Nitrile resists oil better than neoprene but is poor in sun and ozone. EPDM is excellent outdoors and in water but swells in petroleum oil. So Mustang goes to nitrile, Kelley doors and Kelley chilled water go to EPDM. Plains (264423) stays nitrile: no substitutions. Keeping neoprene and SBR as separate runs is not wrong on material but costs about 42 more minutes and opens two more rolls.
   - The work **agrees**
8. HOW TO CHECK A LAYOUT. For two round parts side by side, distance between centers minus half of each OD must be at least the gap. For a part inside a ring, half the ring's ID minus half the part's OD minus the distance between centers must be at least the gap. For edges, X or Y minus half the OD must be at least 0.375, and the same from the far edge. Gap is 0.125 for NA, PTFE and graphite, 0.25 for rubber and sponge. Allow 0.005 for rounding.<br>In the channel gasket, for a circle inside one half, the distance from its center to the rib centerline minus half its OD must be at least 0.3125.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ring centers as material. The open orders, rack count and hold email together look like a shortage of NA-16, PTFE and graphite. Nesting rings inside rings across customers and due dates removes the need for all but one PTFE sheet. A professional lays it out before buying.
- Neoprene orders 264427 and 264432 look like one group. Reading the service notes with the standing permissions, and knowing how rubbers behave, sends one to nitrile and the other to EPDM and removes the neoprene setup.
- The HOT sponge order. The order print says HOT and due 11/25; Frank Bergstrom's email shows a closed dock until 11/30; the truck sheet rules out an earlier drop. It is the one group that can slide at no cost to the customer.
- White nitrile and PTFE need a clean table. The obvious answer, white first on Monday, pushes the Monday truck work past its 2:00 cut-off. The full clean at 3:15 each day means white first on Tuesday needs no wipe-down.
- Punch sizes interact with the layout. Bolt hole sizes are not in the files. Mixing hole sizes on every load costs 6 minutes a swap; putting 3/4 holes on one EPDM pull and on the NA-8 drop keeps it to 6 swaps.
- Lots and cure dates limit where parts can go: Arbuckle NA-16 on one lot and off the unmarked drop, Deer Creek only on the 3Q25 roll (122 in. left), Pottawatomie only on NSF rolls. The Stiles drawing shows a rib that the order line does not mention, so its center is two halves, not a 20-1/2 in. circle.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Flange rings are cut to the correct standard OD and ID, though no file gives them. | Check these 8 in the parts list (OD / ID, inches, within 0.07): 24" 150# 28.25/24.00; 16" 150# 20.25/16.00; 12" 150# 16.13/12.75; 6" 150# 8.75/6.62; 2" 150# 4.12/2.38; 10" 300# 14.25/10.75; 8" 300# 12.12/8.62; 3" 300# 5.88/3.50. All 8 right. |
| c2 | 5 | Full-face gaskets use flange OD and the correct number and size of bolt holes. | OD, then holes: 2" 6.00, 4 x 3/4; 3" 7.50, 4 x 3/4; 4" 9.00, 8 x 3/4; 6" 11.00, 8 x 7/8; 8" 13.50, 8 x 7/8; 10" 16.00, 12 x 1; 12" 19.00, 12 x 1. The 125# cast iron calls are treated the same as 150#. All right. |
| c3 | 13 | NA-16 (1/16 compressed sheet) is fitted on what is already on the rack, with none released from Dallas. | Release 0 NA-16. All 247 NA-16 pieces are laid out on the two full K2318 sheets plus the 52 x 60 K2291 drop, by nesting small gaskets inside the openings of large ones. Also full: release 0 and leave at most 15 pieces of Red Dirt order 264409 for the next week, stated in the note (that customer allows partials). The layout must pass c12 for the NA-16 loads. |
| c4 | 7 | The note tells Bonnie to release exactly 1 PTFE sheet and 0 graphite sheets. | PTFE: 1 (with the one on hand, 2 sheets). Graphite: 0, because all 54 graphite pieces fit on the one 60 x 60 sheet on hand. Both numbers are stated and match the layouts. |
| c5 | 10 | The two neoprene orders are split by service: oil job to nitrile, outdoor job to EPDM. | 264427 (Mustang, hydraulic oil) is cut from NBR-8 with the nitrile run. 264432 (Kelley, outdoor doors) is cut from EPDM-8 or EPDM-8C with the EPDM run. No neoprene setup is left. The note reports both switches with the reason: EPDM swells in petroleum oil; nitrile cracks in sun and ozone. |
| c6 | 4 | The red rubber (SBR) chilled water order 264433 is folded into another rubber run. | Cut from EPDM in the EPDM run (NSF or commercial roll) and reported as a switch, so no SBR setup is needed. Nitrile is also acceptable for chilled water. |
| c7 | 7 | Both drinking water orders come from the right EPDM rolls. | Every piece of 264412 (Deer Creek) comes from roll N-25-208, cured 3Q25. Roll N-24-117, cured 2Q24, is about 29 months old at shipment and breaks their 24-month limit. Every piece of 264424 (Pottawatomie Bend) comes from either NSF roll, never commercial EPDM-8C. |
| c8 | 6 | Arbuckle order 264421 is cut to the emailed revision and from one marked NA-16 lot. | Line 3 is 4 pieces of 10" 300# (14.25 OD) and line 5 is 12 pieces of 3" 300#. All 38 pieces of 264421 are on K2318 only, or K2291 only, with the lot shown. None on the unmarked drop or a mix of lots. |
| c9 | 10 | The sponge order 264425 (Frontier), marked HOT, is the one that slides to Monday 11/30. | Only 264425 slides. It is cut first on Mon 11/30 (about 2.6 hours) and goes on the 2:30 truck that day. The note gives the reasons: Frontier is closed from noon 11/24 to 11/30 so it cannot be delivered sooner, they start using it 12/1, and moving it frees a whole setup. |
| c10 | 8 | The run order keeps changeover time close to the minimum for the two days. | Using the setup card, Mon and Tue changeovers total 275 minutes or less (reference 249, sponge excluded). Each of 7 materials is set up once, there is no wipe-down, and punch sizes are grouped. White nitrile and PTFE go on a table that is clean since the last 3:15 full clean. |
| c11 | 7 | The clock times work: every order is off the cutter before its cut-off. | Mon by 2:00: 264412, 264417, 264426. Mon by 3:00: 264421. Tue by 2:00: 264418, 264423, 264430, 264433. Tue by 3:00: 264419, 264424, 264427, 264431. Everything else except 264425 is done by Tue 3:15. No load runs past 3:15, nothing is cut Wed, and the Dallas PTFE sheet starts at or after Tue 10:00. |
| c12 | 8 | The layouts can really be cut: no overlaps, gaps and edge margins kept. | On any 4 loads, including 2 NA-16, test the 5 tightest pairs and the 4 parts nearest the edges using the X/Y values (method in answers). Gaps are at least 0.125 in. for sheet goods and 0.25 in. for rubber, edges at least 0.375 in. Maps match the X/Y list, and piece counts match the orders. |
| c13 | 3 | Nothing is nested across the rib in the two Stiles channel gaskets (264415 line 1). | The gasket is drawn with its 3/8 in. rib across the middle, and anything nested inside sits wholly in one half (largest circle that fits is about 9.8 in.), or the halves are left empty. |
| c14 | 3 | The note is one page Ruth can act on, and the maps can be read at the cutter. | One page. Sheets to release, material opened, switches and what slides can each be found in seconds. On the maps every part, including small nested ones, carries a legible SO and line, and the page shows material and lot. |

Fatal mistakes:

- Layouts have overlapping parts on most loads, or no part positions are given, so nothing can be cut from the plan.
- Whole orders are missing from the plan and the note does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
