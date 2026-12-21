# Create the roller table bills of materials

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Drafters](../README.md) › demanding assignment for O\*NET task 24018

> **O\*NET task:** Create bills of materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build complete bills of materials, a buy list and a cut plan for two mirror-image fruit sorting tables, with a one-page release note. |
|:---|:---|
| Employer (invented) | Broad River Packing Equipment, Inc., Columbia, SC |
| To hand over | Excel workbook and one-page release note |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Randy Ferguson  
> **To:** Lauren Scott  
> **Cc:** Leticia Simmons, Josiah Delgado  
> **Date:** Monday, August 17, 2026, 8:05 AM  
> **Subject:** Bill of material, job 2638, Mims Crossing roller tables
>
> Lauren,
>
> The drawings and both ECNs on 2638 are released and I need the bill of material. Two roller tables for Mims Crossing Orchards, one right hand drive and one left hand. Leticia is going to buy straight off your bill and Josiah is going to kit from it, so it has to stand on its own.
>
> Follow DS-07 and use the DS-07F form. I want one Excel workbook with:
>
> - an indented bill for 2638-100R and another for 2638-100L, every part, every fastener
> - the spares bill
> - the buy list for the whole job
> - the cut plan for sawn stock
> - the outside shop list
>
> Then a one page release note, Word or PDF, addressed to me, Leticia and Josiah. Tell us what you decided where the drawings left it to you, anything on the bill that is different from what the prints call for and why, and anything one of us has to do or approve and by when.
>
> In the folder:
>
> - 2638 drawing set, Rev A, 13 sheets
> - ECN-0417 and ECN-0422
> - Mims Crossing PO
> - Palmetto's submittal data
> - item master as of Friday
> - DS-07 and the blank form
> - the 2519 bill, which is the last table like this we built, and Josiah's notes from building it
> - Leticia's email about the head shaft bearings
>
> I'm in Savannah through Thursday and won't be able to answer questions. If something needs a decision, make it and put it in the note. Alan has signed off on the ECNs and isn't planning any more changes.
>
> I need the workbook and the note by end of day Wednesday.
>
> Randy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2519-100\_BOM\_as\_released.xlsx](inputs/2519-100_BOM_as_released.xlsx) · Excel workbook, 11 KB
- [2519\_build\_notes.eml](inputs/2519_build_notes.eml) · email, 1 KB
- [2638\_drawing\_set\_revA.pdf](inputs/2638_drawing_set_revA.pdf) · PDF, 94 KB
- [2638\_head\_shaft\_bearings.eml](inputs/2638_head_shaft_bearings.eml) · email, 1 KB
- [DS-07F\_BOM\_form.xlsx](inputs/DS-07F_BOM_form.xlsx) · Excel workbook, 9 KB
- [DS-07\_Bills\_of\_Material\_rev4.docx](inputs/DS-07_Bills_of_Material_rev4.docx) · Word document, 37 KB
- [ECN-0417\_ECN-0422\_released.pdf](inputs/ECN-0417_ECN-0422_released.pdf) · PDF, 8 KB
- [PO\_MC-1187\_Mims\_Crossing\_Orchards.pdf](inputs/PO_MC-1187_Mims_Crossing_Orchards.pdf) · PDF, 4 KB
- [Palmetto\_BD\_submittal\_job\_2638.pdf](inputs/Palmetto_BD_submittal_job_2638.pdf) · PDF, 5 KB
- [item\_master\_2026-08-14.csv](inputs/item_master_2026-08-14.csv) · CSV table, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2638\_Bill\_of\_Material.xlsx](output/2638_Bill_of_Material.xlsx) · Excel workbook, 35 KB
- [2638\_Release\_Note.docx](output/2638_Release_Note.docx) · Word document, 39 KB

2638\_Release\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2638_Release_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The bill of material workbook and the one page release note for job 2638 are done. Every purchased item can be on the floor by Monday, September 28 if Leticia orders by the dates in the note. The gearmotors come first, by Monday, August 24.
>
> **Randy, three things need you:**
> - **Head bearings, by Friday, August 21.** The bill calls for stainless 30-2120 on both tables and the spares, not the 30-2112 on the print, which is 14 weeks out. I did not use the 30-2116 Leticia has on the shelf. It is nickel plated, and the Mims Crossing PO refuses plated housings. The change adds \$852 at standard cost and needs an ECN against 2638-130.
> - **Missing prints, by Monday, August 24.** The new tail frame (113) and side guide extension (166) exist only as text in ECN-0417. The outside shop cannot cut them until there is a print. I worked out the hole locations and put them on the outside shop tab for Alan to check.
> - **Plated drive chain, by Friday, August 28.** The PO allows nickel plate only inside a closed guard, and ours is drawn with an open back. I counted the side frame and mounting plate as closing it. Shirley Kelley should confirm that.
>
> **Still unknown:**
> - We have no delivery date from the outside shop. That is the main risk to September 28.
> - Palmetto's data does not give the gearmotor finish. The PO bars paint.
> - It also does not say whether the new bearing cover clears the driven sprocket. Leticia has both Palmetto questions in the note.
>
> **Choices that change quantities:**
> - **Legs:** they are different lengths for each table, so both finish 38 in above the main floor with Line 2 on its 4 in pad.
> - **Conveyor chain:** it is 202 pitches a strand with 101 carriers a table. The same math comes out to the length Josiah ended up with on 2519.
> - **Hardware:** it is all stainless, with lengths worked joint by joint.
> - **Sheet and plate:** I assumed the outside shop supplies its own, as on 2519, so neither is on the buy list.
>
> I left the sheet 5 leg table and the ECN changes off the drawings themselves. The note lists what needs updating.
>
> Files are in output/:
> - 2638_Bill_of_Material.xlsx
> - 2638_Release_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The parts lists, cut plan and note are sound and complete. But purchasing orders straight from the buy list, and it would buy one bearing and one take-up unit, about \$376, that the customer did not order.
  - Cut spare head bearings and take-up units from two each to one each, make the buy list five of each, and correct the bearing cost from \$852 to \$718. (10 minutes)
- **10 minutes** (counts). The parts lists, cutting plan and note are thorough and usable. But purchasing orders straight from the buy list, which has one costly bearing and one take-up unit too many, and the approval figure is wrong.
  - Cut spare head bearings and spare take-up units to one each for the order, change the buy list from six to five of each, and correct the notes beside them. (7 minutes)
  - Change the bearing cost Randy is asked to approve from \$852 to \$718 in the release note and covering message. (3 minutes)
- **10 minutes**. The parts lists, cutting plan and shop list are sound and decisions are explained. But purchasing orders straight from it, and it would buy one extra bearing and one extra take-up unit, about \$376 the customer did not order.
  - Cut the spare head shaft bearings and take-up units to one each, the buy quantities to five each, and the bearing cost in the note and message to \$718. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Spares list two head shaft bearings and two take-up units, one per table. The customer asked for one of each for the whole order. The buy list should say five of each, not six, and the bearing change costs \$718, not \$852. *(fact or figure)*

The verdict: A thorough, buildable parts list: chain, leg, bolt, cutting and bearing choices all check out, and the note is clear. One error: it doubles two spare parts, so purchasing would overspend \$376 and the manager would approve an overstated cost.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It works through both change notices, the customer order and supplier data to get chain, leg, bolt and bearing choices right, with clear order dates. | It carries both engineering changes and the customer's order terms through every part, bolt and chain count, and rejects the plated bearings with reasons. | It catches the traps in the files: plated bearings refused, different leg heights, even chain pitch, gearmotor bolt size, and missing prints. |
| What holds it back | It misreads the spares clause, so one extra head bearing and one extra take-up unit are bought and the bearing cost is overstated. | It misreads the spares paragraph, so it buys one extra head bearing and one extra take-up unit and overstates the bearing cost change. | It misreads the spares paragraph, so one extra head bearing and one extra take-up unit get bought, and the bearing cost is overstated. |
| Why this grade | Purchasing and the shop could work straight from it. It avoids costly traps, such as plated bearings and wrong leg heights, that many experienced drafters would miss. Its one real mistake buys two extra spares, about \$376. | Purchasing and the shop could work straight from it. It catches traps many would miss: leg heights, chain length, bolt lengths and banned plating. The one confirmed error buys two extra spares, which costs a little but stops nothing. | Purchasing and the shop can work straight from this. It is complete and resolves conflicts most drafters would miss some of. The one confirmed mistake buys two extra spare parts, which costs a little but stops nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Conveyor chain: 2(143.25)/1.5 + 10 effective teeth = 201, so 202 even pitches, 101 carriers, take-ups .75 out. Matches. The same math gives 170 for 2519, which agrees with the 15 in Josiah cut off.
- Drive chain: 18T/30T at 14.00 to 14.50 centers gives 70 pitches at 14.33 centers. Matches.
- Chain boxes and links: 808 pitches need 11 boxes. 14 joints plus 4 spares less 11 box links = 7 to buy. RC50 links = 5. Matches.
- Bolt lengths J1 to J14 and the splice: worked from nominal grip, washers, nut height and two threads. Every selected length is the shortest that works. The 5/8 bolt in the cap nut is right and 3/4 would bottom.
- Fastener counts per joint (legs 16, spreaders 16, splice 12 + 4, braces, guides 16, rails 24, strips 52, pan 8, guard): all agree with the prints and ECN-0417.
- Legs: 38 in above the main floor gives a 23.25 post for R. On the 4 in pad it gives a 19.25 post for L. New dash numbers follow sheet 5. Correct.
- Head bearing change: 30-2120 meets PO para 4 and the 3 week lead, and fits the bolt pattern and the 1.50 shaft end. The covers and 1-3/4 bolts are right. The \$852 cost difference recalculates.
- Hands and revisions: 111/112/113, guard and pan R/L follow DS-07. The side guide hole pattern is symmetric, so it needs no hand. Revs follow the ECNs, and the note explains the choices.
- Quantity roll-up by script: every QTY TABLE, buy list net, order multiple, lead time, description and vendor agrees with the bills and item master.
- Cut plan: recalculated all nine stock items with 1/8 in kerf. Piece counts, drops and lengths to buy are correct, including the second piece of key stock.
- Wear strip: 110.50 + 26.50 uses the fewest bars (10) and the fewest screws (13 per rail), with no piece under 24 in.
- Outside shop list: all S parts are present with correct revs and quantities. The 113, 166 and splice hole locations recalculate, including the brace hole at 50.10.
- Spares: 22 carriers, 4 links of each chain type, 2 bearings and 2 take-ups agree with PO para 7.
- Dates: order-by dates of Aug 24, Aug 31 and Sep 4 (ahead of Labor Day) meet Sep 28 for the 5, 4 and 3 week items.
- Release note and workbook pages: the note is one page and addressed as asked. All six tabs are present on the DS-07F layout and readable.

Inspector 2:

- PO para 7 read on the page image: it has two headings, 'Spares, for each table' over (a) and (b), and 'For the order' over (c) and (d). The spares bill treats (c) and (d) as per table. FAIL
- Leg posts: 21.25 at 36 in gives 23.25 for R at 38 in and 19.25 for L on the 4 in pad. OK
- Conveyor chain: 2 x 143.25 / 1.5 + 10 = 201, rounded to even 202, so 101 carriers. 808 pitches = 10.1 boxes, so 11. The same math gives 170 for 2519. OK
- Drive chain 50B18/50B30 at 14.00 centers: 68.96 pitches, so 70, which runs at about 14.33 and is inside +.50. OK
- Bolt lengths J1 to J14 and the splice, recalculated from nominal thickness, washers, nut and two threads: all correct, including 5/8 under the cap nuts and 1-3/4 for the .75 bearing flange
- Hardware counts per table recounted from the sheets and ECN-0417, including the fifth spreader, four legs, 16 splice bolts and 6-hole rails. OK
- Extended quantities on both tables and spares recalculated by script, then rolled up to the buy list and checked against the item master for description, material, order multiple, lead time and vendor. The arithmetic is consistent
- Cut plan re-nested with 1/8 in kerf: 5 tube, 1 spacer tube, 8 angle, 2 flat, 75 rod, 2 shaft, 2 key, 38 PVC, 10 UHMW. All counts and drops OK. Wear strip 13 screws a rail is the minimum
- R and L numbering and revision letters checked against DS-07 sections 3 and 4. OK
- Hole locations worked out for 2638-113 and 2638-166 checked against sheets 2 to 5 and ECN-0417, including the brace hole at 50.10. OK
- Order-by dates checked against lead times to September 28: gearmotor Aug 24, 4 week items Aug 31, 3 week items Sep 4. OK
- Release note is one page, addressed to all three people, and all requested tabs are present. OK

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY FIGURES ARE REACHED
   - The work **does not give this**: A heading only, with nothing to compare.
2. Conveyor chain. Shaft centers are 143.25 in after ECN-0417, with take-ups full in, so any adjustment can only lengthen. C2060HP pitch is 1.5 in. A 2060B20 sprocket has 20 actual teeth but double pitch chain engages every other tooth, so it acts as 10 teeth. Its 4.854 in pitch diameter proves it: 1.5 / sin(180/10) = 4.854. Length = 2 x 143.25 / 1.5 + 10 = 191 + 10 = 201. The strand must be even, because there is a carrier at every second pitch and no offset link is made, so 202. Take-ups then move out .75 in to 144.00 centers. Counting 20 teeth gives 211, rounded to 212. That is the mistake in the 2519 bill (180 instead of 170), and the shop's notes about 15 in cut off each strand and 5 carriers left over confirm it.
   - The work **agrees**
3. Carriers. 202 / 2 = 101 per table. Spares 10 percent = 10.1, so 11 per table. Job 202 + 22 = 224.<br>Conveyor chain boxes. 4 strands x 202 = 808 pitches. A box is 80, so 10.1 boxes, buy 11. Each strand is 80 + 80 + 42. Three strands take their 42 from three boxes and leave 38 each. The fourth strand is 80 + 80 + 38 + 4. Joints are 3 + 3 + 3 + 4 = 13. The 11 boxes bring 11 links, so 2 more for joints plus 4 spares = 6 loose. Buying 12 boxes avoids the odd piece: 12 joints, 12 links, 4 loose spares. Per table bill: 6 or 7 connecting links is right. The strands on one table should be a matched pair, which is worth praise but no points.
   - The work **agrees**
4. Drive chain. Pitch .625, 18 and 30 teeth, centers 14.00 minimum. Length = 2 x 14 / .625 + 24 + (12 / 6.283) squared x .625 / 14 = 44.8 + 24 + .16 = 68.96. Next even number that does not shorten the centers is 70, giving centers of about 14.33, inside the +.50 adjustment. Two strands = 140 pitches from one 192 pitch box. Links: 2 joints + 4 spares - 1 in the box = 5 loose.
   - The work **agrees**
5. Legs. The drawing table gives 21.25 in posts for a 36 in roller height. The order wants 38 in above the main floor on both lines, so the Line 1 (R) posts are 23.25. Line 2 (L) stands on a 4 in pad and must finish at the same level, so 34 in above its own floor and posts of 19.25. The leveling foot range (2.25 to 3.25) cannot take up 4 in.
   - The work **agrees**
6. Handed parts. The side frame channel has its shaft centerline 3.00 from the top of an 11.00 web, with flanges turned out, so it cannot be turned over or end for end. Each side needs its own part. The drive side of the L table is a mirror of the drive side of the R table, so 111R, 111L, 112R and 112L are one each for the job. Tail sections 113 do not care where the drive is: one R and one L on each table, two of each for the job. The guard has its shaft hole at the top and its brackets on the tail side, so it is handed. The pan has its drain at the tail end on the idle side, so it is handed. Flat plates with plain through holes turn over (114, 171). Shafts turn end for end. Rails and guides have hole patterns that are the same from either end.
   - The work **agrees**
7. Bearing. 30-2112 (called out on the print): 14 weeks, 2 on hand, 4 needed plus a spare, parts wanted September 28. 30-2116 (Purchasing's suggestion): nickel plated iron housing with a plain steel insert, ruled out by paragraphs 3 and 4 of the order. 30-2113: 30 mm bore, will not go on a 1-1/4 shaft. 30-2120: stainless, 3 weeks, same bolt pattern, and the drawing's 1.50 in shaft end falls inside its 1.40 to 1.70 range. Its flange is .75 thick instead of .56, so its bolts go from 1-1/2 to 1-3/4, and it needs its own covers. Mixing 2 polymer with 2 stainless makes two kinds, and the order then requires a spare of each, which cannot be had in time.
   - The work **agrees**
8. Bolt lengths. Nominal hardware: 3/8 lock nut .453, washer .065, two threads .125. 5/16 lock nut .344, washer .065, two threads .111. 1/4 lock nut .312, washer .065, two threads .100. Length needed = parts + washers + nut + two threads, then the next length in the item master. Wide series washers (.083) give the same answers.<br>Legs, spreaders, splice: .141 + .25 parts, needs 1.10, use 1-1/4<br>Splice with spreader: .141 + .25 + .25, needs 1.35, use 1-1/2<br>Brace upper: .188 + 1.375 + .141, needs 2.41, use 2-1/2<br>Brace lower: .188 + 2.00, needs 2.90, use 3<br>Take-up: .50 + .141, needs 1.35, use 1-1/2<br>Head bearing 30-2120: .75 + .141, needs 1.60, use 1-3/4<br>Mounting plate: .375 + 1.375 + .141, needs 2.60, use 2-3/4<br>Gearmotor 40-1175: .375 + .50, needs 1.58, use 1-3/4<br>Rails and pan supports, 5/16: .141 + .125, needs .85, use 1 (7/8 is not in the item master)<br>Guard bracket, 1/4: .109 + .141, needs .79, use 1<br>Wear strip, 1/4 flat head: .375 + .125, one washer, needs .98 or less, use 1<br>Side guide, 5/16 with acorn nut: .141 + .078 + two washers = .35. A 5/8 bolt leaves .28 in the nut. A 3/4 bolt would need .40 and the nut has .34.
   - The work **agrees**
9. Hardware per table (all 18-8 stainless). 3/8-16: 1-1/4 44, 1-1/2 12 (4 splice, 8 take-up), 1-3/4 12 (8 bearing, 4 gearmotor), 2-1/2 4, 2-3/4 4, 3 4, lock nuts 80, washers 160. 5/16-18: 1 in 32 (24 rail, 8 pan), 5/8 16, lock nuts 32, acorn nuts 16, washers 96. 1/4-20: flat head 56 (or 52), hex 1 in 4, hex 1/2 in 4, lock nuts 60 (or 56), washers 68 (or 64), clinch nuts 4. 5/8-11 jam nuts 8. Rivets 4.
   - The work **agrees**
10. Other quantities per table. Spreaders 5, legs 4, braces 4, spacers 8 (4 brace, 4 mounting plate), rails 4, side guides 2, guide extensions 2, splice plates 2, pan supports 4, leveling feet 8, keys 4 (three 1.50, one 1.25), collars 2, take-ups 2, sprockets 32-2060 3 and 32-2061 1, pinch point labels 4, guard label 1, nameplate 1. No VFD, it is by the owner.
   - The work **agrees**
11. Cut plan, both tables and spares, 1/8 in per cut. Square tube: 8 at 23.25, 8 at 19.25, 8 at 40.00, 10 at 40.50 = 5 lengths of 20 ft. Angle: 8 rails at 137.00 and 8 pan supports at 44.00 = 8 lengths, because only one rail fits in a length (dividing total inches gives 7, which does not work). Flat bar: 8 at 33.00 = 2. Shaft: two 47.00 and two 44.50 = 2. Rod: 224 at 40.125, 3 per length = 75. PVC: 224 at 36.00, 6 per length = 38. Key stock: six 1.50 and two 1.25 = 11.5 in plus cuts, over 12 in, so 2. Spacers: 16 at 1.375 = 1. Wear strip: 10 bars of 10 ft.
   - The work **agrees**
12. Revisions (no points on their own). Parts and assemblies named in an ECN as changed go to Rev B. New parts 113, 114 and 166 start at Rev A. Parts not named stay at Rev A.<br>Dates. Parts are due on the floor Monday September 28. The longest lead item is gearmotor 40-1175 at 5 weeks, so the order must go in by Monday August 24. Conveyor chain, sprockets and take-ups are 4 weeks, by August 31.
   - The work **agrees**
13. BUY LIST (net requirement and buy quantity, with stock not taken off)<br>10-1503 SCREW, HEX CAP, 1/4-20 X 1/2: net 8, buy 100, lead 1<br>10-1509 SCREW, HEX CAP, 1/4-20 X 1: net 8, buy 100, lead 1<br>10-1535 SCREW, HEX CAP, 5/16-18 X 5/8: net 32, buy 50, lead 1<br>10-1541 SCREW, HEX CAP, 5/16-18 X 1: net 64, buy 100, lead 1<br>10-1579 SCREW, HEX CAP, 3/8-16 X 1-1/4: net 88, buy 100, lead 1<br>10-1582 SCREW, HEX CAP, 3/8-16 X 1-1/2: net 24, buy 25, lead 1<br>10-1585 SCREW, HEX CAP, 3/8-16 X 1-3/4: net 24, buy 25, lead 1<br>10-1594 SCREW, HEX CAP, 3/8-16 X 2-1/2: net 8, buy 25, lead 1<br>10-1597 SCREW, HEX CAP, 3/8-16 X 2-3/4: net 8, buy 25, lead 1<br>10-1600 SCREW, HEX CAP, 3/8-16 X 3: net 8, buy 25, lead 1<br>10-2106 SCREW, FLAT HD SOCKET, 82 DEG, 1/4-20 X 1: net 112, buy 200, lead 1<br>10-2451 NUT, HEX, NYLON INSERT, 1/4-20: net 120, buy 200, lead 1<br>10-2460 NUT, HEX, NYLON INSERT, 5/16-18: net 64, buy 100, lead 1<br>10-2469 NUT, HEX, NYLON INSERT, 3/8-16: net 160, buy 200, lead 1<br>10-2490 NUT, HEX JAM, 5/8-11: net 16, buy 50, lead 1<br>10-2496 NUT, CAP (ACORN), CLOSED, 5/16-18, .56 OAL, .34 THREAD DEPTH: net 32, buy 50, lead 1<br>10-2502 NUT, SELF-CLINCH, 1/4-20, FOR .090 MIN SHEET: net 8, buy 100, lead 2<br>10-2733 WASHER, FLAT, 1/4: net 136, buy 200, lead 1<br>10-2739 WASHER, FLAT, 5/16: net 192, buy 200, lead 1<br>10-2745 WASHER, FLAT, 3/8: net 320, buy 400, lead 1<br>10-2766 E-CLIP, 7/32 SHAFT, EXTERNAL: net 448, buy 500, lead 1<br>10-2775 RIVET, BLIND, 1/8 X 1/4 GRIP, DOMED: net 8, buy 100, lead 1<br>20-1014 TUBE, SQ, 2 X 2 X .120 WALL, 20 FT: net 5, buy 5, lead 3<br>20-1022 TUBE, RD, 5/8 OD X .120 WALL, 12 FT: net 1, buy 1, lead 2<br>20-1040 ANGLE, 1-1/2 X 1-1/2 X 1/8, 20 FT: net 8, buy 8, lead 2<br>20-1060 FLAT BAR, 3/16 X 1-1/2, 12 FT: net 2, buy 2, lead 2<br>20-1108 ROUND, 7/32 DIA, GROUND, 12 FT: net 75, buy 75, lead 2<br>20-1124 SHAFT, 1-1/4 DIA, TGP, 12 FT: net 2, buy 2, lead 2<br>20-1150 KEY STOCK, 1/4 SQ, 12 IN: net 2, buy 2, lead 1<br>20-2020 PIPE, 2 IN SCH 40, PLAIN END, WHITE, NSF 51, 20 FT: net 38, buy 38, lead 2<br>20-2110 BAR, 3/8 X 1-1/2, WHITE, 10 FT: net 10, buy 10, lead 2<br>30-2120 BEARING, 4-BOLT FLANGE, 1-1/4 BORE, CAST SS HSG, SS INSERT, : net 5, buy 5, lead 3<br>30-2134 COVER, CLOSED, FOR F4S-20: net 2, buy 2, lead 3<br>30-2135 COVER, OPEN W/ SEAL, FOR F4S-20: net 2, buy 2, lead 3<br>30-2210 TAKE-UP UNIT, 1-1/4 BORE, 6 IN TRAVEL, SS FRAME, POLYMER BRG: net 5, buy 5, lead 4<br>30-2300 COLLAR, SHAFT, 1-1/4, TWO-PIECE: net 4, buy 4, lead 1<br>32-1050 CHAIN, ROLLER, RC50, NICKEL PLATED, 10 FT BOX: net 1, buy 1, lead 1<br>32-1051 LINK, CONNECTING, RC50, NICKEL PLATED: net 5, buy 5, lead 1<br>32-1060 CHAIN, CONVEYOR, C2060HP HOLLOW PIN, 10 FT BOX: net 11, buy 11, lead 4<br>32-1061 LINK, CONNECTING, C2060HP HOLLOW PIN: net 6, buy 6, lead 4<br>32-2018 SPROCKET, 50B18, 1 BORE, KW, 2 SS: net 2, buy 2, lead 1<br>32-2030 SPROCKET, 50B30, 1-1/4 BORE, KW, 2 SS: net 2, buy 2, lead 1<br>32-2060 SPROCKET, 2060B20, 1-1/4 BORE, KW, 2 SS: net 6, buy 6, lead 4<br>32-2061 SPROCKET, 2060B20, 1-1/4 BORE, PLAIN BORE, BUSHED: net 2, buy 2, lead 4<br>40-1175 GEARMOTOR, INLINE, FLANGE MTD, 3/4 HP, 49 RPM, 1 SHAFT, WASH: net 2, buy 2, lead 5<br>50-1210 PLUG, ROLLER END, FOR 2 IN SCH 40, 7/32 BORE, .69 SHOULDER: net 448, buy 448, lead 3<br>50-1404 FOOT, LEVELING, 5/8-11 X 4 STUD, 3 IN PAD, W/ ONE JAM NUT: net 16, buy 16, lead 2<br>50-2020 COUPLING, HALF, 2 NPT, 150 LB: net 2, buy 2, lead 1<br>60-1020 OIL, GEAR, NSF H1, ISO VG 220, QT: net 1.8, buy 2, lead 1<br>60-2010 ANTI-SEIZE, NSF H1, WHITE, 8 OZ: net 1, buy 1, lead 1<br>90-0010 NAMEPLATE, BRPE SERIAL, 2 X 4: net 2, buy 2, lead 1<br>90-0022 LABEL, WARNING, PINCH POINT, 2 X 4: net 8, buy 8, lead 1<br>90-0024 LABEL, WARNING, DO NOT OPERATE WITH GUARD REMOVED, 3 X 5: net 2, buy 2, lead 1<br>(Flat head screws, 1/4 lock nuts and 1/4 washers are 8 fewer net if strips are split 110 + 27. Buy quantities stay the same.)
   - The work **differs, and the work is wrong**: Lists 6 bearings (30-2120) and 6 take-ups (30-2210); the order needs 5 of each. Other differences are acceptable.
14. ACCEPTABLE ALTERNATIVES. Different dash numbers for the legs. Pieces of wear strip numbered separately or shown as one number with two pieces. Chain shown in pitches, feet or both. Connecting links bought one or two over. Rev A or B on parts whose quantity alone changed. Chain lubricant listed as an extra. A spare cover for the spare bearing.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Double pitch chain on a 20 tooth sprocket (sheets 6 and 8, vendor data) uses only 10 effective teeth. The last bill got this wrong, and the shop notes hint at it. A professional computes 201 pitches, rounds up to an even 202, and gets 101 carriers from that.
- The L table is a mirror image (sheet 1, sheet 3, ECN-0417, DS-07 section 3), but only some parts are handed. A professional works out which pieces can be turned over or end for end, and sees that both tables use the same pair of tail sections.
- Line 2 stands on a 4 in pad and both lines finish 38 in above the main floor (customer order), while the leg drawing shows 36 in. A professional makes two new leg sizes, with 23.25 and 19.25 in posts.
- The head bearing on the print cannot arrive in time, and Purchasing's substitute is nickel plated, which the order forbids. A professional picks the cast stainless bearing, then follows the change through to longer bolts, different covers and one common spare.
- The order bans open threads at the top of the frame (paragraph 5), which overrides the lock nut on joint J5. An acorn nut has limited thread depth, so the usual bolt length rule would make the bolt bottom out. A professional uses a 5/8 bolt.
- ECN-0417 lengthens the rails but does not mention that the wear strip now exceeds 10 ft bar (item master). It also has the fifth spreader share four splice bolts, making a thicker joint. A professional splits the strips to suit the bar and lists two splice bolt lengths.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Conveyor chain is listed at 202 pitches per strand, two strands per table. | Both table bills show C2060HP chain at 202 pitches (25.25 ft, 303 in) per strand, 2 strands per table, 808 pitches for the job. |
| c2 | 7 | Roller carriers are 101 per table and 11 spare per table, and their parts are carried through. | 101 carriers on each table bill. 22 spare carriers for the job on the spares bill (11 per table, since 10 percent of 101 is rounded up). Job totals of 224 rods, 224 rollers, 448 end plugs and 448 E-clips. |
| c3 | 6 | Buy list turns chain into whole boxes and counts the loose connecting links. | Conveyor chain: 11 boxes with 6 loose links, or 12 boxes with 4 loose links. Drive chain: 1 box with 5 loose links. One or two extra links are fine if explained. Links for strand joints are counted separately from the 4 spare links of each type. |
| c4 | 6 | Drive chain is listed at 70 pitches per table. | 70 pitches of RC50 per table, with driver sprocket 32-2018 (50B18) and driven sprocket 32-2030 (50B30). |
| c5 | 10 | R and L part numbers are given to the parts that are truly handed, and to no others. | Made parts with R and L: 111, 112, 113, 181, 191 only. The R table uses 111R and 112L. The L table uses 111L and 112R. Each table uses one 113R and one 113L. Shafts, splice plate 114, spreader, legs, braces, rails 161, guides 165 and 166, mounting plate 171, bracket 182 and pan support 192 carry one number on both tables. R and L on assemblies 100, 110, 180 and 190 are expected. Ignore suffixes on other assemblies. |
| c6 | 8 | Leg posts are cut to the right, different length for each table. | R table: 4 leg weldments with posts 23.25 in. L table: 4 leg weldments with posts 19.25 in. The two use different new dash numbers (such as 120-2 and 120-3), and -1 is not used. 8 posts of each length for the job. |
| c7 | 10 | Head shaft bearing is changed to the stainless 30-2120, with its matching covers, on both tables. | 30-2120 (F4S-20), 2 per table, with covers 30-2134 closed and 30-2135 open, 1 of each per table. Buy list shows 5 bearings including 1 spare. The note says why: 30-2112 takes 14 weeks and only 2 are on hand, and 30-2116 is nickel plated, which the customer's order prohibits. |
| c8 | 7 | Side guide joint uses closed acorn nuts and a 5/8 in long bolt. | 16 per table of 5/16-18 x 5/8 stainless hex cap screw (10-1535) with 16 acorn nuts (10-2496). Lock nuts are not used at this joint. The bolt must be 5/8: the parts and washers take about .35 in and the nut has only .34 in of thread, so a 3/4 bolt hits the bottom and never clamps. |
| c9 | 10 | Bolt lengths are right at the ordinary nut and bolt joints. | All nine right. 3/8-16: legs to frame 1-1/4, spreaders 1-1/4, brace upper 2-1/2, brace lower 3, take-up 1-1/2, mounting plate 2-3/4, gearmotor 1-3/4 (3/8 bolt, not the 5/16 on the print). Head bearing 1-3/4 with 30-2120 (or 1-1/2 if the worker kept a .56 flange bearing). 5/16-18: rails and pan supports 1. |
| c10 | 5 | Splice bolts are split into two lengths where the fifth spreader shares the joint. | Per table: 12 splice bolts at 3/8-16 x 1-1/4 and 4 at 3/8-16 x 1-1/2, with no extra bolts listed for the fifth spreader. With legs (16) and four spreaders (16) the frame assembly shows 44 at 1-1/4. |
| c11 | 6 | Wear strips are made in two pieces because the bar only comes in 10 ft lengths. | Each of the 4 strip lines per table is 137.00 in, in two pieces, each 24 in or longer. The split lets the job come out of 10 bars (for example 113 + 24 or 110 + 27). Screws match the split: 14 per line for 113 + 24 (56 per table), 13 for 110 + 27 (52 per table). |
| c12 | 6 | Cut plan gives the right number of full stock lengths to buy. | Square tube 5, angle 8, flat bar 2, shaft 2, rod 75, PVC pipe 38, key stock 2, spacer tube 1. Wear strip bar is marked in the criterion above. |
| c13 | 5 | Items the machine needs but the prints do not call out are on the bill. | All three: gear oil 60-1020 (food grade, ISO 220), .9 qt per table and 2 qt to buy. One added 5/8-11 stainless jam nut per leveling foot (10-2490), 8 per table. Food grade anti-seize 60-2010 for the stainless lock nuts, any quantity or AR. |
| c14 | 4 | Release note tells each person what to do and by when, including the gearmotor order date. | One page. Says the gearmotors (5 week lead) must be ordered by Monday August 24 at the latest to make September 28, or gives an equivalent warning of only a few days' slack. Asks for approval of, or tells Randy to confirm, the bearing substitution. Gives the new leg heights or lengths. |

Fatal mistakes:

- The bills are for the original 119.25 in shaft centers, so ECN-0417 was not applied and the tables would be 24 in too short.
- There is no usable bill for one of the two tables, for example the L table is missing or only says it is the opposite of R.
- There is no job-wide buy list, so Purchasing could not place orders from the work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
