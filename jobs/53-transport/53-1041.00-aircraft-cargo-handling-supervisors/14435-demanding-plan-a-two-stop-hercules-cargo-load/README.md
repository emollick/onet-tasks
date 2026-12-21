# Plan a two-stop Hercules cargo load

[All jobs](../../../README.md) › [Transport](../../README.md) › [Aircraft Cargo Handling Supervisors](../README.md) › demanding assignment for O\*NET task 14435

> **O\*NET task:** Determine the quantity and orientation of cargo, and compute an aircraft's center of gravity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide how much freight a two-stop cargo flight can carry, where each piece sits and faces, and whether the aircraft stays in balance throughout. |
|:---|:---|
| Employer (invented) | Point Fermin Airlift, Inc., Los Angeles, CA |
| To hand over | Excel load plan workbook, one-page PDF floor plan and one-page Word memo |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **32 minutes**, so 95.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 32 minutes, 45 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Ivanova, Director of Cargo Operations <jivanova@pointferminairlift.com>  
> **To:** Roger Kennedy <rkennedy@pointferminairlift.com>  
> **Cc:** Soo-ah Moretti <smoretti@pointferminairlift.com>  
> **Date:** Thursday, November 12, 2026, 8:10 AM  
> **Subject:** PF-2318 load plan, LAX - Port Alder - Kalla River
>
> Roger,
>
> I need you to build the load plan for PF-2318. It leaves Tuesday the 17th on N638PF, floor-loaded. The clinic freight comes off at Port Alder. Everything else goes on to Kalla River.
>
> All of the freight is on our dock, and I don't expect all of it to go. Kayla Nichols at Sespe sent me her priorities yesterday and they are in the folder. Work out how many battery cabinets we can carry and what else goes with them, then decide where each piece sits and which way it faces. Compute the center of gravity for the two loaded legs. Nobody has given Kayla a number yet.
>
> Port Alder is a short stop. Nothing that is going on to Kalla gets moved there.
>
> Please send me three things by noon Friday:
>
> 1. **Load plan workbook (.xlsx).** List every PF-2318 piece on the dock, whether it goes or stays. For the ones that go, show position, which way it faces, weight, arm and moment. Include the weight and CG work for both legs with the limits beside it. Keep the formulas live so Soo-ah can change a weight on the ramp and see the result.
> 2. **Floor plan (.pdf), one page, to scale.** The dock crew will load from this, so show positions, which end faces aft, any shoring the floor needs, and the order things come off at each stop.
> 3. **Memo (.docx), one page, to me.** Tell me what goes, what stays and why, and anything Soo-ah has to watch. I will pass the reasons on to Kayla, so write that part so she can use it as it stands.
>
> The folder has the planning sheet, the manual extract, the weight record, Tammy's dock log, the scale tickets, the dangerous goods record, the cabinet data sheet, and notes from both stations. I also put in Alexis's load plan from the September trip for Sespe, since Kayla brings it up.
>
> Tie-down is separate. Soo-ah will do the chain plan once she has your positions.
>
> Joyce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kalla\_River\_strip\_sheet.docx](inputs/Kalla_River_strip_sheet.docx) · Word document, 37 KB
- [L-382G\_Loading\_Manual\_extract\_Rev14.pdf](inputs/L-382G_Loading_Manual_extract_Rev14.pdf) · PDF, 121 KB
- [N638PF\_weight\_record\_R31.xlsx](inputs/N638PF_weight_record_R31.xlsx) · Excel workbook, 8 KB
- [Nichols\_Kalla\_priorities.eml](inputs/Nichols_Kalla_priorities.eml) · email, 2 KB
- [PF-2291\_load\_plan\_Sept.pdf](inputs/PF-2291_load_plan_Sept.pdf) · PDF, 42 KB
- [PF-2318\_DG\_acceptance\_record.docx](inputs/PF-2318_DG_acceptance_record.docx) · Word document, 37 KB
- [PF-2318\_flight\_planning\_sheet.pdf](inputs/PF-2318_flight_planning_sheet.pdf) · PDF, 4 KB
- [PTA\_station\_note.txt](inputs/PTA_station_note.txt) · text, 1 KB
- [SMS-DS-0217\_BC-200\_battery\_cabinet.pdf](inputs/SMS-DS-0217_BC-200_battery_cabinet.pdf) · PDF, 44 KB
- [axle\_scale\_tickets\_70331-70332.pdf](inputs/axle_scale_tickets_70331-70332.pdf) · PDF, 63 KB
- [dock\_receiving\_log\_Nov2026.xlsx](inputs/dock_receiving_log_Nov2026.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PF-2318\_floor\_plan.pdf](output/PF-2318_floor_plan.pdf) · PDF, 15 KB
- [PF-2318\_load\_plan.xlsx](output/PF-2318_load_plan.xlsx) · Excel workbook, 38 KB
- [PF-2318\_memo.docx](output/PF-2318_memo.docx) · Word document, 38 KB

PF-2318\_floor\_plan.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PF-2318_floor_plan.pdf, page 1" width="420"></a>

PF-2318\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PF-2318_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Joyce,
>
> The PF-2318 load plan workbook, floor plan and memo are done. **The number for Kayla is four battery cabinets: strings 4101 and 4102, both complete, 800 kWh.**
>
> **What goes:** 20 pieces, 45,940 lb. That is all five clinic pieces, Sespe's five must-go pieces, the four cabinets, both diesel pallets, the propane, the radio mast and both camp gear pallets.
>
> **What stays:** cabinets 4103M, 4103F, 4104M and 4104F, and the grout.
>
> **Why four:** weight would allow six cabinets, but only five fit in the floor length. They work only in matched pairs, so a fifth could not be switched on. The grout was 340 lb more than we had left when its turn came.
>
> Both legs are inside limits, with little to spare:
>
> | Leg | Tightest weight | Tightest CG |
> |---|---|---|
> | 1, LAX to Port Alder | 220 lb under max takeoff | 29.2% MAC at takeoff, aft limit 30.0 |
> | 2, Port Alder to Kalla | 230 lb under max landing | 16.6% MAC at zero fuel, forward limit 15.9 |
>
> **To settle before Tuesday:**
> 1. **Ramp angle.** The cabinets may not tilt past 15 degrees, and the manual extract gives no ramp angle. I estimate about 19 degrees with the ramp on the ground. Soo-ah should measure it. The memo has a way around it if it is too steep.
> 2. **Dangerous goods.** The desk needs to cut Declaration 331 from eight cabinets to four and correct the captain's notification. They should also confirm the battery separation rule. I worked from knowledge of the IATA rule, because the book was not in the folder.
> 3. **December 1.** Kayla has only a soft hold. The five pieces left behind weigh 14,010 lb, so please confirm that space before she promises it to the village.
>
> **What I assumed:**
> - Plywood shoring spreads load at 45 degrees, since the extract gives no rule.
> - A pallet jack can go out the crew door and around to the ramp at each stop, because it will not fit down the walkway.
> - The tail stand is not aboard, because it is not on the planning sheet. If it is carried, leg 1 takeoff has 65 lb to spare.
>
> The memo is dated November 13 and goes out under Roger's name. The "Prepared by" line on the floor plan is blank for him to sign. Print the floor plan on 11 x 17 at 100% to keep it to scale.
>
> Files are in output/:
> - PF-2318_load_plan.xlsx
> - PF-2318_floor_plan.pdf
> - PF-2318_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The cabinet count, weights, balance, positions and unloading order hold up, and the plan openly flags the ramp angle and dangerous goods checks. The two faults are small ones an experienced loadmaster would spot and handle.
- **Nothing** (the middle answer). The cabinet count, positions, weights and balance hold up against the source papers, and the open risks are flagged. The loadmaster would see the cabinet turn herself; the blank-cell trap only matters if left-behind freight is swapped in.
- **Nothing**. The piece choices, positions, weights and balance check out against the source papers, and the open risks are clearly flagged. The two faults affect only a fallback an experienced loadmaster would work out and an unplanned swap.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Work out how each cabinet is set down and turned or re-gripped on the level ramp so the telehandler gets a free fork side, then add it to the memo and floor plan notes. (20 minutes)
  - Fill in the five blank center-of-gravity cells (26 inches for cabinets, 24 for grout), make the piece check fail if one is blank, and test by switching a piece to GO. (10 minutes)
- **32 minutes** (counts)
  - Work out how each cabinet is turned or re-gripped on the level floor so the telehandler can reach a free fork side, then add that step to the memo and floor plan note. (20 minutes)
  - Fill in the balance point for the five left-behind pieces (26 inches for cabinets, 24 for grout), make the status show an error if one is blank, and test by switching pieces on. (12 minutes)
- **45 minutes**
  - Work out where each cabinet is turned or re-gripped so the telehandler gets a free fork side, then add that step to the memo and the floor plan's battery note. (30 minutes)
  - Fill in the center-of-gravity distances for the five pieces staying behind, make the piece-by-piece check fail if one is blank, and test by switching a piece to GO. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo's fallback for a too-steep ramp is to hold it level and let the telehandler lift cabinets off the end. The pallet jack already occupies the only reachable fork side, so each cabinet must first be turned or re-gripped. The memo never says so. *(reasoning or advice)*
2. If a piece left behind is switched to GO and its blank center-of-gravity cell is missed, the workbook treats its weight as sitting at its front edge. Balance comes out wrong while every check still reads OK. It should flag the blank or pre-fill it. *(does not work)*

The verdict: A sound, usable load plan: four battery cabinets is the right number, and the weights, balance, positions and shoring all check out. Its fallback for a too-steep ramp omits a necessary step, and the workbook can show OK when a swapped-in piece lacks balance data.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It gets the right answer of four cabinets in two working pairs, with correct weights, balance and a floor plan the dock can load from. | It reaches the right answer of four cabinets in two working pairs, with weight, balance, floor fit and unloading order all consistent across three files. | It reaches the right count of four usable cabinets and proves it with correct weight, balance, floor-space and unloading-order work on both legs. |
| What holds it back | The backup for a too-steep ramp has the telehandler lift cabinets from the side the pallet jack already occupies, and the memo does not say so. | The backup plan for a too-steep ramp omits that each cabinet must be turned or re-gripped before the telehandler can lift it. | The fallback for a steep ramp leaves out that each cabinet must be turned or re-gripped before the telehandler can lift it. |
| Why this grade | The cabinet count, positions, weights and balance hold up on both legs, and the customer explanation can be forwarded. The two flaws affect a backup procedure and a later workbook edit, not the plan itself. | The load is legal on both legs, fits the floor and comes off in a workable order. Kayla gets reasons she can repeat. The two flaws affect a backup plan and a late swap, not the planned load. | The load is legal, fits, and comes off in the right order, with clear reasons for the customer. The flaws sit in a backup procedure and an unusual spreadsheet edit, not in the plan itself. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Configuration F operating weight for a crew of five from record R-31: 78,740 lb at 48,923,060 lb-in. Matches.
- Recomputed every arm and moment from the marked CGs, scale tickets and facing directions. All 20 pieces going are right, including trailer CG 81 in from the hitch and telehandler CG 71.96 in from the carriage.
- Recomputed weight, CG, interpolated fuel moments and forward limits for both legs. Leg 1 is 29.2 / 26.9 / 26.3% MAC and leg 2 is 19.3 / 18.5 / 16.6% MAC. The 220 lb and 230 lb spares are right.
- Reworked the cabinet count. Weight allows six, single-file floor length allows five (642 of 652 in), and matched pairs make it four. Right.
- Ran Sespe's priority list in order. Grout is 340 lb over at its turn, both camp gear pallets fit, and 220 lb is left. Right.
- Checked spacing, walkway, hinge, ramp load (4,560 lb), ramp height, running loads and the 36 in dangerous goods gap (closest 92 in). All pass.
- Checked contact pressures with and without plywood. Two layers under the telehandler and one under the trailer are enough with the stated 45 degree spread.
- Walked the load and unload order at LAX, Port Alder and Kalla. No Kalla piece has to move at Port Alder, and each piece has a clear way out.
- Measured the floor plan PDF. It is 11 x 17 in, true 1:50, and every rectangle, tire and jack foot matches its stated position. The labels can be read.
- Recalculated the workbook in LibreOffice with changed weights, tail stand aboard, camp gear removed, fuel changed and pieces swapped. Weight changes flow through and limit failures are flagged. One gap was found with a blank CG cell.
- Compared memo and message figures with the workbook and inputs: 18,100 lb, 23,610 lb, 14,010 lb, 22 of 54 ft, and 65 lb spare with the tail stand. All agree.
- Checked the memo's fallback for a steep ramp against the cabinet fork-entry rule, the plan's jack direction and the equipment aboard. It does not work as written.

Inspector 2:

- Rebuilt the Configuration F operating weight from R-31 (rails out, floor kit in, second loadmaster in): 78,740 lb, moment 48,923,060. Matches.
- Recomputed weight and CG for zero fuel, takeoff and landing on both legs, with interpolated fuel moments and forward limits. All match. Tightest are 220 lb at LAX takeoff, 230 lb at Kalla landing, 29.2% against the 30.0 aft limit and 16.6% against the 15.9 forward limit.
- Worked the cabinet count independently. Weight allows 6, floor length allows 5 (642 of 652 in; six need 694), and matched pairs bring it to 4. Matches.
- Walked Kayla's group 3 list in order. Grout is 340 lb over when its turn comes, both camp gear pallets then fit, and 220 lb is left. Matches.
- Checked all 25 PF-2318 pieces against the dock log for weight, size, serial, off-station and CG marks. No differences.
- Checked arms against marked CGs and scale tickets: telehandler 71.96 in from front, trailer 81 in from hitch, transformer, inverter and cabinets. All correct for the way each piece faces.
- Checked 4 in and 2 in spacing, the 109 in usable width, ramp hinge, ramp height, ramp load (4,560 lb) and running loads. All inside limits.
- Checked contact pressure and shoring: telehandler 89.8 psi bare and 35.9 with two layers, trailer 59 bare and 39.3 with one. Pad count is within the kit. The 45 degree spread is declared as an assumption.
- Checked dangerous goods spacing. The closest diesel is 92 in and the propane 212 in from a battery, against 36 in required. The segregation rule used is right.
- Walked the load and unload sequences for LAX, Port Alder and Kalla. Nothing is blocked, and no Kalla freight moves at Port Alder.
- Measured the floor plan rectangles in the PDF. Every piece, pad and edge is true to 1:50 on 11 x 17 and agrees with the workbook.
- Ran the workbook live with changed weights, GO/STAY swaps, moved pieces, a fifth cabinet, extra fuel and the tail stand. Results update and the out-of-limit and spacing flags trip correctly.
- Tested the memo's advice to drop camp gear B, then A. CG stays in limits (29.6% then 29.7% at LAX takeoff). The message's 65 lb spare with the tail stand aboard is also right.
- Checked the memo and message against the data sheet, September plan and station notes, and looked at the memo, floor plan and main workbook page images. Claims hold, the memo is one page, and all three deliverables are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW MANY CABINETS. Usable main floor is BA 265 to 917, 652 in. These pieces are all too wide to stand beside each other within 109 in, so they queue lengthwise: telehandler 130, trailer 132, transformer 56 (fork faces must point aft, so 74 in across), refrigerator crate 52 (too tall for the 74 in ramp limit), and each cabinet 48. With 4 in gaps: four cabinets need 590 in, five need 642 in, six need 694 in. Six do not fit. Without any gaps six still need 658 in. Placed two abreast with 62 in along the aircraft, six would appear to fit (and weigh in at 39,750 lb), but no fork could reach them. A fifth fits but has no partner, so four is the answer. A fifth would also cost the radio mast by weight (41,240 lb).
   - The work **agrees**
2. WEIGHT ROOM FOR KALLA FREIGHT. Los Angeles takeoff: 155,000 - 78,740 - 30,100 fuel - 6,010 clinic = 40,150 lb. Kalla landing: 130,000 - 78,740 - 11,100 = 40,160 lb. Zero fuel: 41,250 lb. Must-go pieces 22,050 + four cabinets 11,800 = 33,850. Add diesel 1,920, propane 1,140, mast 1,380 = 38,290. Grout 2,200 makes 40,490, too heavy. Skip it. Camp A 880 and camp B 760 make 39,930, which fits.
   - The work **agrees**
3. OPERATING WEIGHT. 78,740 lb, moment 48,923,060 lb-in, arm 621.32.
   - The work **agrees**
4. REFERENCE PLAN (one of several that work). Stations are inches (BA); arm is the CG of the piece.<br>Camp gear B 268-316, arm 292 | Camp gear A 321-369, arm 345 | Generator trailer 327-459, hitch aft, arm 378.0 | Propane cage 374-422, arm 398 | Cable crate 457-505, arm 481 | Cabinet 4101M 463-511, door forward, arm 489 | Inverter 509-569, breaker end aft, arm 543 | Cabinet 4101F 515-563, arm 541 | Cabinet 4102M 567-615, arm 593 | Radio mast 573-809, arm 691 | Cabinet 4102F 619-667, arm 645 | Transformer 671-727, HV face aft, arm 703 | Telehandler 731-861, front aft, arm 789.0 | Diesel DF-1 813-863, arm 838 | Diesel DF-2 867-917, arm 892 | Refrigerator crate 865-917, arm 891 | Ramp: two clinic supply pallets 921-969, arm 945; dental crate 973-1029, arm 1001; water media 973-1021, arm 997.<br>Wide pieces stand against the right side. Narrow pieces stand beside them on the walkway side.
   - The work **differs, and the work is right**: Different valid layout: spacing, walkway, hinge, ramp load, height and fork access all meet the manual.
5. REFERENCE TOTALS. Clinic freight 6,010 lb, moment 5,727,990. Kalla freight 39,930 lb, moment 24,019,910 (average arm 601.6).<br>Condition | weight | CG % MAC | forward limit | aft limit<br>Los Angeles leg, zero fuel | 124,680 | 26.5 | 16.5 | 30.0<br>Los Angeles takeoff | 154,780 | 29.4 | 19.0 | 30.0<br>Port Alder landing | 130,880 | 27.0 | 17.1 | 30.0<br>Kalla leg, zero fuel | 118,670 | 16.6 | 15.9 | 30.0<br>Port Alder takeoff | 134,070 | 19.3 | 17.4 | 30.0<br>Kalla landing | 129,770 | 18.5 | 17.0 | 30.0<br>Return to Port Alder after a missed approach (7,100 lb fuel), optional | 125,770 | 17.8 | 16.6 | 30.0<br>Fuel moments used (thousands of lb-in, interpolated): 30,100 lb = 19,721.2; 6,200 = 4,029.4; 15,400 = 10,059.8; 11,100 = 7,235.2.
   - The work **differs, and the work is right**: Weights match; CGs differ by up to 0.2% because positions differ, and recompute correctly within limits.
6. CHECKING A DIFFERENT LAYOUT. Many layouts are acceptable. Add up weight x arm for the Kalla freight and for the clinic freight from the worker's table. With the full list aboard, the plan is in balance if (a) Kalla freight moment is at least 23,894,000 lb-in and (b) Kalla plus clinic moment is no more than 29,912,000 lb-in. With the reference ramp layout the average Kalla arm must be between 598.4 and 605.7. Then check: no piece ahead of BA 265, none across BA 917 to 921, none aft of 1031; 4 in gaps fore and aft, 2 in side to side; total width in any row 109 in or less; ramp load 5,000 lb or less and nothing on the ramp over 74 in tall. If the worker's list differs, recompute CG % MAC = (total moment / total weight - 587.4) / 164.5 x 100 and compare it with the limits for that weight.
   - The work **agrees**
7. SHORING ARITHMETIC. Plywood of thickness t adds t to each side of the tire patch. Telehandler front: 2,025 lb on 6.0 x 4.5 in = 75 psi; one layer gives 7.5 x 6.0 = 45 psi. Rear: 2,425 lb = 90 psi; one layer 54 psi; two layers 9.0 x 7.5 = 36 psi. Trailer: 2,655 lb on 7.5 x 6.0 = 59 psi; one layer 9.0 x 7.5 = 39 psi. The trailer jack foot, cabinet feet and transformer runners are under 50 psi bare.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any two of the four cabinet pairs. Telehandler facing either way (front aft is preferred). Cabinet doors, transformer and inverter facing either way provided a fork face points aft and the arm matches. Narrow pieces such as the mast or a diesel pallet may stand beside or just behind the telehandler if it can still drive out. The propane should be reachable from the walkway in flight because it is cargo-aircraft-only flammable gas; the manual's walkway gives this unless it is boxed in.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cabinet facing. The data sheet says the fork tunnels open only on the 62 in faces and the cabinet may not be dragged or rolled. The manual says everything leaves over the rear ramp. The strip sheet says Kalla has no loader. Together these mean a 62 in face must point aft, so only one cabinet fits per row. The September plan (six cabinets, two to a pallet) tempts the planner to repeat it, but it used pallets, rails and a loader at both ends.
- Cabinets only work in pairs. A fifth cabinet fits on the floor and within the weight limits, but the data sheet says a single cabinet cannot be energized, and Kayla asked for storage Kalla can switch on. A professional carries four, as two matched serial pairs, and uses the space for her next priorities.
- Balance after the first stop. Taking 6,010 lb off the tail at Port Alder moves the CG forward by about 10% MAC between Los Angeles takeoff and Kalla zero fuel and landing. A normal-looking plan (cabinets forward, vehicles near the ramp) is legal from Los Angeles but far out of limits on the Kalla leg: about 10% MAC at zero fuel against a 15.9% limit. The fix is the low-density generator trailer and light freight forward, with cabinets, transformer and telehandler packed aft, without passing the aft limit at Los Angeles. Nothing can be shifted at Port Alder.
- Dangerous goods segregation. The manual gives only the 36 in distance and points to the regulations. The planner must know that UN3480 lithium batteries are segregated from Class 3 (the diesel) and Class 2.1 (the propane). This competes with the space beside the cabinets and with the CG.
- Order and facing for unloading. The telehandler is the only lifting machine at Kalla, so it has to be able to drive off first. The trailer has a hitch only at the front, so the hitch must face aft, although facing it forward would help the CG.
- Shoring. The manual gives 50 psi and a stock of 3/4 in plywood but not the method. The planner must know that plywood spreads load at 45 degrees. One layer is not enough under the telehandler rear tires.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | How many battery cabinets does the plan carry, and are they complete pairs? | Exactly four cabinets, as two complete matched pairs (each serial number with both its M and F unit, for example 4101M/F and 4102M/F). Any two of the four pairs will do. The work shows or says why six cannot go and why a fifth is no use. |
| c2 | 7 | Is the rest of the load the right list, with the right totals? | Goes: all five clinic pieces (6,010 lb); telehandler, generator trailer, transformer, inverter, cable crate; both diesel pallets, propane cage, radio mast, camp gear A and camp gear B. Stays besides four cabinets: grout only. Kalla freight 39,930 lb (39,930 to 39,940 depending on which pairs); total 45,940 to 45,950 lb. Reason for the grout: it would put the Kalla freight at about 40,490 lb, against a cap of about 40,150 lb. |
| c3 | 9 | Do the cabinets sit with a 62 in face toward the ramp, one to a row? | Every loaded cabinet has its 62 in width across the aircraft and its 48 in depth along it, so the fork openings face aft where a pallet jack can enter. No two cabinets are side by side. The plan or memo gives this as the reason. |
| c4 | 10 | Are the lithium batteries kept 36 in or more from the diesel and the propane? | Both diesel pallets and the propane cage are each at least 36 in of clear floor from every battery cabinet (compare the forward and aft edge stations). The work names the rule: lithium ion batteries (UN3480) must be segregated from Class 3 flammable liquids and Class 2.1 flammable gas. |
| c5 | 7 | Can everything come off in the right order at both stops without moving other freight? | All clinic freight is on the ramp or on the main floor behind every Kalla piece that would block it. The refrigerator crate (84 in tall) is on the main floor, not the ramp. At Kalla the telehandler is the first machine or pallet-jack piece off, because nothing at the strip can lift. Narrow items beside or just behind it are fine if a 74 in wide lane stays open to the ramp. |
| c6 | 5 | Does the generator trailer have its hitch end facing aft, toward the ramp? | Hitch faces aft, so the telehandler can couple to it and pull it straight out. There is no tow point at the rear. The floor plan shows it or the cargo list says it. |
| c7 | 6 | Is the starting (operating) weight and arm for this aircraft setup correct? | 78,740 lb at arm 621.3 in (moment 48,923,060 lb-in; 20.6% MAC). This is 79,950 lb basic, minus the rail and roller kit (2,610), plus the floor-load kit (1,185), plus the second loadmaster (215). Shoring is not added again. |
| c8 | 7 | Do cargo arms use each piece's real center of gravity, the way it faces? | Telehandler CG is 72.0 in from its front (58.0 in from its rear). Trailer CG is 81.0 in from the hitch (51.0 in from its rear). Cabinet CG is 26 in from the door face, transformer 24 in from the HV face, inverter 26 in from the breaker end. Each arm is the station of the forward edge plus the distance that matches the stated facing. Allow 0.5 in. |
| c9 | 10 | Is the leg to Kalla inside the forward CG limit at zero fuel, takeoff and landing? | On recalculation from the plan's own stations, all three are inside limits and all three are shown. With the full 39,930 lb the forward limits are 15.9% MAC at zero fuel (118,670 lb), 17.4% at Port Alder takeoff (134,070 lb) and 17.0% at Kalla landing (129,770 lb). Quick test: the Kalla freight moment must be at least 23,894,000 lb-in (average arm 598.4 or more). The reference plan gives 16.6%, 19.3% and 18.5%. |
| c10 | 7 | Is the leg from Los Angeles inside weight and CG limits at zero fuel, takeoff and landing? | On recalculation all three are inside limits. Los Angeles takeoff is about 154,780 lb (limit 155,000) and no further aft than 30.0% MAC; Port Alder landing about 130,880 lb (limit 135,000); zero fuel about 124,680 lb (limit 126,000). Quick test: the combined freight moment, clinic plus Kalla, must not exceed 29,912,000 lb-in. The reference plan gives 29.4%, 27.0% and 26.5%. |
| c11 | 6 | Is plywood shoring specified correctly under the telehandler and trailer tires? | Telehandler rear tires: two layers of 3/4 in plywood. Telehandler front tires: one layer. Trailer tires: one layer. Uses the standard rule that plywood spreads the load outward by its own thickness on every side. Bare pressures are about 75 psi front, 90 psi rear and 59 psi trailer against 50 psi. One layer under the telehandler rear still gives about 54 psi. More layers than needed is acceptable if the rear need is explained. |
| c12 | 6 | Does the memo give Kayla a usable, plain answer on the count and on September? | States four cabinets (two working strings, 800 kWh). Explains that in September the cabinets rode two to a pallet on rails and a loader lifted whole pallets off at Kenai, while Kalla has no loader, so each must be picked up singly through fork openings that must face the ramp, which takes one row each. Names what is left for the December 1 flight. No unexplained trade terms in that part. |
| c13 | 4 | Does the work tell Soo-ah which CG conditions are tightest and how little room there is? | Names Los Angeles takeoff as the aft-limit case and the Kalla leg at zero fuel as the forward-limit case, gives the margins (about 0.6% MAC each in the reference plan, whatever the worker's own plan shows) and warns that pieces must go at the planned stations or the CG be rerun. |
| c14 | 5 | Could a dock crew load the aircraft from the one-page floor plan alone? | One page, to scale, with a station scale. Every loaded piece is drawn at its true size and labeled, with forward and aft edges or stations readable, the aft-facing end marked, walkway and ramp hinge shown, and offload order and shoring marked. It matches the workbook and no pieces overlap. |

Fatal mistakes:

- The plan as issued breaks a weight limit (Los Angeles takeoff 155,000 lb, Kalla landing 130,000 lb, zero fuel 126,000 lb, ramp 5,000 lb) and does not say so.
- Recalculated from the plan's own positions, the CG is outside limits at a takeoff, a landing or zero fuel on either loaded leg, and the plan presents it as acceptable.
- A clinic piece or one of the five must-go Kalla pieces (telehandler, generator trailer, transformer, inverter, cable crate) is left behind.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
