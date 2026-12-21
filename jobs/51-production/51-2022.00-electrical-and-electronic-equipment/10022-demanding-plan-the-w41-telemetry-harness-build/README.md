# Plan the W41 telemetry harness build

[All jobs](../../../README.md) › [Production](../../README.md) › [Electrical and Electronic Equipment Assemblers](../README.md) › demanding assignment for O\*NET task 10022

> **O\*NET task:** Read and interpret schematic drawings, diagrams, blueprints, specifications, work orders, or reports to determine materials requirements or assembly instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a flight test customer's harness drawings into a complete wire list, cut plan, materials order and build instruction for four harness sets. |
|:---|:---|
| Employer (invented) | Oildale Interconnect Co., Bakersfield, CA |
| To hand over | Excel workbook, and build instruction in Word or PDF with a decision page first |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **55 minutes**, so 96.9% of a person's time is saved (three judges: 55 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Kowalski, Instrumentation Lead, Cinder Mesa Flight Test, Inc.  
> **To:** Anthony Soto, Lead Assembler, Oildale Interconnect Co. <asoto@oildaleinterconnect.com>  
> **Cc:** Luz Oliver <loliver@oildaleinterconnect.com>  
> **Date:** Tuesday, June 9, 2026, 8:14 AM  
> **Subject:** PO 26-0611, line 3: W41 build package due Friday, June 12
>
> Anthony,
>
> Before anyone at your shop cuts wire for W41 I want the build package. Four sets, S/N 003 to 006. I am sending the schematic, the layout, the ICD, our harness spec, the ECN and the PO. Luz is adding your WI-20, this morning's stock status, the Tri-Basin quote and your tool register.
>
> I want two files.
>
> **1. An Excel workbook (.xlsx)** with:
>
> - A wire run list for W41A and W41B. Every conductor and every shield gets its own line: cable number, signal, color, from, to, contact part number at each end, and anything that happens in between. Where serial numbers differ, show me which is which.
> - A cut list with the length of every cable for every serial number, and a cut plan that says which reel and lot each piece comes from.
> - Material requirements for the whole order: quantity per set, quantity for the job, what you pull from stock, and what Luz has to buy, how many, and the date she has to place the order.
>
> **2. A build instruction (Word or PDF)** that two of your assemblers can work from, start to finish, through test, packing and whatever my crew needs to know to install the harness. Steps in the order they are done. I don't want paragraphs out of a standard pasted in.
>
> Page one of the build instruction is for me. List everything you need me to decide or approve, what you recommend, why, and what it does to the July 17 ship date. I will go through it once, on Friday, and answer each line yes or no. If something comes up later that you could have seen in these documents, I will not be pleased.
>
> Do not tell me the job is "per drawing". The last shop told me that, and I spent two days in a pod with a flashlight finding out what they meant.
>
> Katherine Kowalski  
> Cinder Mesa Flight Test, Inc.  
> Hangar 161, Mojave

Files that came with it ([all of them as text](inputs-as-text.md)):

- [7240-ICD\_interface\_RevD.pdf](inputs/7240-ICD_interface_RevD.pdf) · PDF, 7 KB
- [7240-L41\_layout\_RevC.pdf](inputs/7240-L41_layout_RevC.pdf) · PDF, 10 KB
- [7240-W41\_schematic\_RevC.pdf](inputs/7240-W41_schematic_RevC.pdf) · PDF, 24 KB
- [CMFT-HS-012\_Rev4\_harness\_specification.docx](inputs/CMFT-HS-012_Rev4_harness_specification.docx) · Word document, 38 KB
- [ECN-7240-03.pdf](inputs/ECN-7240-03.pdf) · PDF, 3 KB
- [PO\_26-0611.pdf](inputs/PO_26-0611.pdf) · PDF, 3 KB
- [TB-60942\_quotation.pdf](inputs/TB-60942_quotation.pdf) · PDF, 5 KB
- [WI-20\_kitting\_cutting\_termination\_RevK.pdf](inputs/WI-20_kitting_cutting_termination_RevK.pdf) · PDF, 6 KB
- [stock\_status\_2026-06-09.xlsx](inputs/stock_status_2026-06-09.xlsx) · Excel workbook, 12 KB
- [tool\_register\_2026-06-09.csv](inputs/tool_register_2026-06-09.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [W41\_build\_instruction\_PO26-0611.pdf](output/W41_build_instruction_PO26-0611.pdf) · PDF, 133 KB
- [W41\_build\_package\_PO26-0611.xlsx](output/W41_build_package_PO26-0611.xlsx) · Excel workbook, 89 KB

W41\_build\_instruction\_PO26-0611.pdf (the first 2 of 13 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="W41_build_instruction_PO26-0611.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="W41_build_instruction_PO26-0611.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The W41 build package is ready: the workbook and the build instruction. Page one of the instruction has nine lines for you to answer yes or no. I recommend yes on all nine. With those answers on Friday, June 12, all four sets ship July 17.
>
> **There are no spare days.** Build and test take 14 working days, so every part, including your 16 mini plugs, has to be here by Friday, June 26.
>
> **One order can't wait for your Friday answer.** Your ICD shows SG2 and SG4 with key A receptacles. The schematic calls for key N plugs, which won't mate. The key A plugs take 12 working days, so Luz needs to order five on Wednesday, June 10 (\$246.50). If that order waits until Friday, the job ships July 21.
>
> These three lines matter most:
> - **P5 won't fit through the Rib 3 grommet.** We test with P5 on, then ship it loose. Your crew fits it in the pod and retests six circuits, so they will need a 500 V insulation tester.
> - **P5 won't take 18 AWG wire.** We splice short 20 AWG tails onto the two power wires. Running 20 AWG the whole way would drop the transmitter below 26.2 V.
> - **S/N 006 needs a cable substitution.** We have enough certified four-conductor cable by the foot. Under your one-lot rule, though, it covers only seven of the eight assemblies. I recommend 22 AWG in the S/N 006 pod half. If you say no, that set ships around September 10, unless you waive the one-lot rule for that one assembly.
>
> **Open on our side.** Your documents and ours don't give these, and they are listed on page 2 of the instruction:
> - Crimp selector settings, backshell torque, and the maker's data for the type K contacts.
> - Test adapters for the harness tester. Our tool register shows none. If we have to buy them, keyed parts take 8 to 12 working days.
>
> **My assumptions, to be checked on real parts before we build:**
> - The splice positions near P1 depend on backshell and splice lengths I had to assume. The kit check measures both.
> - The 26.3 V hot figure at J5 assumes the whole pod reaches 160 F and includes my estimate for contact resistance. That is only about 0.1 V above your limit, so your crew should measure J5 at first power.
>
> **Luz:** your buy list is sheet 3c, \$4,113.30 in parts. Everything can go on one June 10 order except the type K sockets and the 22 AWG cable, which wait for Katherine's yes. The sockets must be ordered on Friday itself.
>
> Files are in output/:
> - W41_build_package_PO26-0611.xlsx
> - W41_build_instruction_PO26-0611.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 3 | 4 |
| Without it | 25 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The decisions, wire lists, cut plan and buying dates are sound and usable. But followed as written, the floor steps leave seven cables unmarked where the customer's spec requires numbers, and misdescribe one splice.
  - Add a step to put printed cable numbers on the loose wires near connector P1 for seven cables, as the customer's spec requires, and update the marker count. (15 minutes)
  - Correct the yellow splice instructions near P1: say that the five shield wires loop back to enter the far end, so table, figure and step agree. (10 minutes)
- **25 minutes** (counts). The decisions, wiring lists, cutting plan and purchasing are sound and catch the serious drawing conflicts. Two assembly steps at the most crowded connector would leave the builders guessing, and one misses the customer's labelling rule. Both are quick fixes.
  - Add a step to label the loose wires of the seven cables stripped far back from connector P1, so identical orange and green wires can be told apart. (15 minutes)
  - Correct the yellow splice instructions near P1: say all eight shield wires start on the P1 side and how five loop back to the far end. (10 minutes)
- **30 minutes**. The decisions, wire lists, cutting plan and buying list are sound and can go to the customer. Two assembly steps at the most crowded connector would leave builders guessing and break her labelling rule, but both are quick fixes.
  - Add a step to label each loose wire near connector P1 on the seven cables stripped far back, so identical orange wires can be told apart and the customer's labelling rule is met. (15 minutes)
  - Correct the yellow splice instructions near P1: all eight shield wires start on the connector side, so say that five must loop back into the far end. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The instructions for the yellow shield splice near connector P1 are the wrong way round. They say five shield wires arrive from the far side, but the figure starts all eight on the P1 side. Those five must loop back, and no step says so. *(reasoning or advice)*
2. Seven cables have their outer jackets stripped 10 to 13.5 inches back from connector P1, so their number markers cannot sit within the required 6 inches. No step marks the loose wires, leaving seven identical orange wires to tell apart. *(missing)*

Slips that would do no harm:

1. Page one gives the transmitter voltage as 26.5 V cold and 26.3 V hot, but only the second includes connector and splice losses. The like-for-like cold figure is 26.4 V, as page 11 says. The hot margin over the limit is only about 0.06 V. *(fact or figure)*
2. The crimp table's row for 22-gauge wire in the small pins leaves out the 28 thicker wires at connector P10 on serial number 006. A later step gives the right tool setting, so harm is unlikely. *(missing)*
3. The instruction packs two spare contacts in each P5 kit, eight in all, but the parts list does not count them. It shows 58 needed when the true figure is 66. Stock plus the planned purchase still covers it. *(fact or figure)*
4. Step 6.3 says a tail wire alone is too small for the splice. That is untrue for the four red splices, whose range starts at 304 against the tail's 754. Folding a second wire back is still right, because the other end would be overfilled. *(fact or figure)*

The verdict: A thorough, usable package: cut lengths, reel plan, purchases, order dates and the customer's decisions all check out. The weak spot is the crowded P1 end, where one splice is described backwards and seven cables lose their number markers; fix both before building.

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
| What it does best | It finds nearly every conflict hidden in the documents and turns them into nine yes-or-no decisions with costs, reasons and ship-date effects. | Catches the conflicts buried in the documents and turns them into nine clear yes-or-no decisions, each with its effect on the ship date. | Page one catches the real conflicts between documents, such as wrong connector keys, oversized wire and the rib hole, and turns each into a yes-or-no decision with schedule effect. |
| What holds it back | The P1 splice steps are confusing about wire direction and leave seven identical orange wires unmarked where the cable jackets are stripped back. | The crowded P1 end is under-explained: the yellow shield splice directions contradict the figure, and long unjacketed wires carry no identification step. | The splice area near P1 is under-explained: shield wires must loop back unmentioned, and stripped look-alike wires have no step to keep them identified. |
| Why this grade | It catches the wrong connector key, undersized contacts, blocked rib hole, cable-lot shortage and June 10 order deadline, with complete wire, cut and buying lists. The P1 splice errors need correcting, but testing would expose miswiring. | It finds the wrong connector key, oversized wire, blocked rib passage and cable lot shortage before anyone cuts wire. The P1 splice and marking gaps need a short correction, but the electrical test would catch swapped wires. | It finds nearly every trap in the documents, plans every cut and purchase, and gives usable build and installation steps. The splice errors near P1 need a correction before building, but most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The decisions, cut plan, buying list and wire lists are sound and usable on Friday. Three shop and installation instructions would mislead or stop the people following them, so they need short corrections before release.
  - Rewrite the directions for the yellow eight-wire splice so table, drawing and fold-back note agree on which wires enter each end and which fold back. (20 minutes)
  - Replace the transmitter voltage check with one the crew can do, naming the test adapter or measuring point, since the plug is already connected at that step. (20 minutes)
  - Add a step to mark the loose wires of the seven cables stripped back 10 to 13.5 inches at connector P1, and update the marker count. (15 minutes)
- **55 minutes** (counts). The decisions, cut plan, buying list and dates hold up. But one splice instruction contradicts its drawing, a critical voltage check cannot be done as written, and some look-alike wires go unmarked against the customer's rule.
  - Correct the yellow splice directions in the instruction and workbook, so table, drawing and fold-back note agree on which shield wires enter which end. (15 minutes)
  - Rewrite the first-power voltage check so the crew can actually take it, naming a breakout adapter or another measuring point, the meter needed and the limit there. (20 minutes)
  - Add a step and printed markers for the loose wires at connector P1 on the seven cables stripped back 10 inches or more, and update the marker quantity. (20 minutes)
- **60 minutes**. The decisions, cable plan, buying dates and wiring tables are sound and usable. Three floor or crew instructions would mislead people or break the customer's marking rule, but each is a short, local correction.
  - Give the installation crew a workable way to measure transmitter voltage under load, such as a test adapter at P5, and add it to their tool list and step 13D.4. (25 minutes)
  - Correct the directions for the yellow eight-shield splice so table, drawing and workbook agree on which wires go straight in and which fold back. (20 minutes)
  - Add a step to mark the loose wires at connector P1 on the seven cables stripped back 10 inches or more, and add those markers to the parts count. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Directions for the largest splice, the yellow one joining eight shield wires, contradict the drawing. The table brings five wires in from the far side, but the drawing starts all eight on the connector side, so the wrong wires are told to fold back. *(reasoning or advice)*
2. The installation crew is told to measure transmitter voltage at J5 after plug P5 is already connected, which leaves nothing exposed to probe. No test adapter, meter or other measuring point is given, yet this reading is the safeguard for a very thin voltage margin. *(does not work)*
3. Cable markers must sit within 6 in. of each end, but seven cables have their outer jackets stripped back 10 to 13.5 in. at connector P1. The loose, same-colored wires there get no markers, which breaks the customer's marking rule and invites mix-ups. *(missing)*

Slips that would do no harm:

1. Page one says 26.5 V, or 26.3 V when hot, as if heat caused the whole drop. The first figure leaves out contact resistance and the second includes it. Like for like, cold is 26.4 V, as the later test step says. *(fact or figure)*
2. The crimp table lists the pod connector P10 wires as 24 gauge only. On serial number 006, 28 of them are the thicker 22 gauge and belong in the other row. A later step does give the right setting. *(missing)*
3. Each loose-plug kit is to include two spare contacts, eight for the job, but the parts sheet does not count them. The total should be 66, not 58. The pack being bought still covers it. *(fact or figure)*
4. A bold note says a lone tail wire is always too small for its splice end. That is untrue for the four red splices, whose range includes the tail wire. Following the note does no damage. *(fact or figure)*

The verdict: A thorough package: cut lengths, reel plan, purchases, order dates and page-one decisions all check out. Before release, fix the directions for the largest splice, the missing wire markers near connector P1, and a voltage check the crew cannot carry out as written.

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
| What it does best | It finds the costly conflicts in the documents, such as wrong-key plugs and a plug too big for Rib 3, and gives a workable fix for each. | It finds the conflicts buried in the documents, such as wrong connector keys and P5 not fitting the rib, and turns them into nine yes-or-no decisions. | It finds the document conflicts that would have stopped the job and turns each into a yes-or-no decision with its effect on the ship date. |
| What holds it back | Directions for the yellow eight-shield splice contradict its drawing, and the crew is told to measure voltage at a connector already plugged in. | Splice directions at the crowded P1 end contradict the drawing, and stripped wires there carry no markers, so assemblers would have to stop and ask. | The largest splice's table contradicts its drawing, and the crew is told to measure voltage at a connector already plugged in. |
| Why this grade | It catches nearly every hidden conflict, gives wire-by-wire lists, a reel-by-reel cut plan and a clear yes/no page. The splice, marker and voltage-check errors need correcting, but most professionals would miss bigger problems. | It catches the costly traps, gives every wire, cut and purchase, and puts clear decisions on one page. The splice, marker and voltage-check errors are real but fixable on the floor; most professionals would miss more. | It catches the wrong plug keys, oversized wire, a connector that won't fit the rib, cable lot limits and order deadlines. Most professionals would miss some. The splice, marker and voltage-check errors need short corrections, not a redo. |

<details>
<summary>1 report that did not hold when checked</summary>

- Only lot K25-0907 and R-0433 are named as having no spare. Four other reels also cannot yield even their shortest recut: R-0427, R-0399, NEW-A and NEW-B. They should carry the same warning.
  - Dropped: What step 4.2 says is true, its stop rule covers any bad cut, and sheet 2c shows the footage left on every reel.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 46 cable lengths per set (layout route, ECN-7240-03, WI-20 allowances): every cell on sheets 2a and 2b matches for all four serial numbers.
- Cut plan: 184 cuts, none missing or duplicated. No reel is over-cut, every assembly keeps one lot per cable part number, and allocated or uncertified reels are not used.
- Lot problem solved by computer: no plan covers all eight assemblies in 24 AWG four-conductor. Waiving the one-lot rule for W41B S/N 006 alone does work, as page 1 says.
- Run lists checked against schematic sheets 2 to 4, the ICD and the ECN: pins, colors, PT3 change and P5 letter changes are correct. Sheets 1a and 1b agree at the bulkhead.
- Parts recalculated (attrition, samples, allocations, packs): all buy quantities and the \$4,113.30 total match.
- Order dates and the 14-day schedule recounted with July 3 closed: June 10, 11 and 12, June 26 and July 17 are right, and so is the July 21 slip.
- Splice circular mil totals checked against WI-20 section 6: all nine splices are in range at both ends.
- TX voltage recalculated: 26.49 V cold wire only, 26.26 V hot with contacts, 25.94 V with 20 AWG throughout. The sheet arithmetic is right.
- Unused cavities (41 per set), tester points (163 and 167), positioners, extraction tools and pull limits checked: correct.
- Splice stations in Figure 3 compared with the jacket ends and the splice table: SP50 does not work as drawn.
- Looked at all 13 instruction pages and the 14 workbook page images: no overlapping or missing content.

Inspector 2:

- Rebuilt every route and cut length from L41 and the ECN: all 46 cables match for all four serial numbers (e.g. C212 207/259, C215 230/271, C219 239/253)
- Checked every pin, colour and contact in sheets 1a and 1b and in the PDF pin tables against the schematic, ICD, ECN and spec 3.4: no wrong pins found
- Checked the cut plan: 184 pieces, one reel per piece, one lot per assembly, no allocated or uncertified reel used, running balances correct
- Solved the four-conductor reel packing: the one-lot rule covers only seven assemblies. With spec 3.2 waived for W41B S/N 006 every piece fits, so decision 4's fallback is true
- Recalculated parts: contacts, attrition, samples, splices, sleeves, plugs, caps, backshells, shortages, pack sizes and the \$4,113.30 total all agree
- Counted back 14 working days with July 3 closed: kit complete June 26. The order-by dates and the July 21 slip are correct
- Recalculated the LibreOffice copy of the workbook: no cell differs from the stored values
- Recalculated TX voltage: 26.49 V cold and 26.26 V hot with contacts, 25.94 V with 20 AWG all the way. The conclusions hold but the quoted figures are not consistent
- Checked splice circular mils and the keep-out zones at P1, Rib 3 and the clamp: all in range. The assembly directions for some splices do not match the figure
- Looked at all page images of the PDF and most of the workbook's: legible, no overlaps, page one fits on one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CUT LENGTHS (inches; route + 4 in. at shells 09/11, 6 in. at shells 17/19, 5 in. at miniature plug).<br>W41A, all serials: C101-C115 121 each (P1 14+22+64+9+12); C116-C119 117 (P2); C120-C121 121 (P3); C122-C123 120 (P4 38+64+10+8).<br>W41B: C201/202 90; C203/204 96; C205/206 129; C207/208 135; C209 85; C210 123; C211 182; C212 207 (259 for S/N 005/006); C213 144; C214 190; C215 230 (271); C216 105; C217 149; C218 196; C219 239 (253); C220/221 221; C222/223 219.
   - The work **agrees**
2. CABLE TOTALS, four sets (ft): 24SB4 627.2; 24SB2 311.3; 24SB3 369.0; 22SB2 228.0; type K 388.0; 18 AWG 226.0.
   - The work **agrees**
3. 24SB4 (four-conductor). Per assembly: W41A 70.6 ft; W41B-1 84.5; W41B-2 87.9. Usable stock: lot K24-1162 251 ft (R-0388 132, R-0391 81, R-0402 38); lot K25-0318 229 ft (R-0417 118, R-0418 77, R-0425 34); lot K25-0907 154 ft (R-0440 96, R-0446 58). Total 634. Why 8 is impossible: K24-1162 and K25-0318 hold at most three assemblies each and K25-0907 at most two, and those two must both be W41A because A+B is 155.1 ft. K25-0318 can then take three only as 3A or 2A+1B, which leaves at least three W41B for K24-1162: 253.5 ft against 251. Verified by integer programming; any single one of the eight can be the one left out.<br>One valid plan for seven (cuts in inches): R-0388: 003A 6x121; 004B 129, 135, 144, 190; 005B 96, 135. R-0391: 004B 96, 230; 005B 129, 190, 271. R-0402: 003A 121; 004B 90; 005B 90, 144. R-0417: 006A 6x121; 003B 90, 96. R-0418: 003B 129, 135, 144, 190. R-0425: 006A 121; 003B 230. R-0440: 004A 6x121; 005A 3x121. R-0446: 004A 121; 005A 4x121. Many other plans work. To check one: add the cuts on each reel, confirm they do not exceed reel feet x 12, and confirm each assembly draws on one lot.<br>Leaving 006A short instead of 006B is equally good. With a written mixed-lot waiver for S/N 006 W41B all eight can be cut, but only 6.8 ft is left over eight reels, so one miscut stops the job. 22SB4T23: 100 ft minimum at \$2.31, 3 days, OD .139, fits 22D contacts (22-28 AWG) and the stocked solder sleeve.
   - The work **agrees**
4. TYPE K CABLE: 388 ft needed, 410 in stock, and a replacement reel takes 7 weeks. One-lot rule holds and all eight fit. Example: R-0371 (250 ft): 004A, 005A, 006A, 005B, 006B = 234.2 ft. R-0433 (160 ft): 003A, 003B, 004B = 153.8 ft.<br>OTHER CABLE: 24SB2 from R-0405 (380 ft free), no purchase. 24SB3: R-0412 210 + R-0427 95, buy 100 ft. 22SB2: R-0399 140, buy 100 ft. 18 AWG: R-0420, no purchase.
   - The work **agrees**
5. TX POWER: one-way 120 + 219 = 339 in; loop 56.5 ft. 18 AWG: 56.5 x 6.23/1000 x 2.8 A = 0.99 V, leaving 26.5 V at J5. 20 AWG: 1.56 V, leaving 25.9 V, below the 26.2 V limit. 18 AWG in W41A and 20 AWG in W41B: 1.36 V, also below. A 20 AWG tail of about 12 in. on each wire adds only about 0.02 V. Blue splice range 779-2680 takes 18 AWG (1900) and 20 AWG (1216). Red does not take 18 AWG.
   - The work **agrees**
6. SPLICES (circular mils: 24 AWG 475, 22 AWG 754; solder sleeve leads are 22 AWG). ACC EXC and ACC RTN: four wires + stub, 1425 / 950, red. PT EXC+ and EXC-: three wires + stub, 950 / 950, red. PT shields: three leads + 22 AWG stub, 1508 / 1508, red. ACC shields: four leads + stub, 2262 / 1508, blue. SG shields: eight leads + stub, 3770 / 3016, yellow. Per set with the two TX splices: 5 red, 3 blue, 1 yellow. Job with attrition 22 / 14 / 6: buy blue (pack 25) and yellow (pack 10). These totals change with another valid arrangement.
   - The work **differs, and the work is right**: It uses blue for the pressure shields and 22 AWG tails; every splice end is in range, totals 18/18/6.
7. OTHER PURCHASES (need for job / free stock / buy): 26WB35PN 8/6/2; 20WF35SN 4/3/1; 20WB98SB 4/0/4; 26WB2PA 4/0/4; 26WB98PB 4/2/2; 26WA35SA 8/3/5; 26WA35SB 16/12/4; shell 09 backshell 44/30/14; shell 11 backshell 40/34/6; shell 11 plug cap 28/20/8; shell 19 receptacle cap 4/2/2; 22D sockets 582/460/122 (200); size 20 sockets 58/44/14 (50); Chromel pins 39/18/21 (25); Alumel pins 39/14/25 (25); Chromel sockets 21/0/21 (25); Alumel sockets 21/6/15 (25); 22D sealing plugs 181/160/21 (100); solder sleeves 265/240/25 (50). Not bought: 22D pins 557/740, size 20 pins 55/240, size 16 pins 23/50, size 16 sockets 15/31.<br>Contacts per set include unused cavities. Sealing plugs per set: P1 14, P2 1, J10 3, J11 1, P10 3, P11 1, accelerometer plugs 12, pressure plugs 6 = 41.
   - The work **agrees**
8. DATES: 14 working days before Friday 17 July, with 3 July closed, is Friday 26 June. A 12-working-day part must be ordered by Wednesday 10 June; 11-day parts by 11 June; the thermocouple contacts (10 days) by 12 June. Best answer: place the long-lead order on 10 June at the shop's risk, or ask her for an early yes on keying.
   - The work **agrees**
9. P5: D38999/26 shell size 11 coupling nut is .984 in. maximum diameter. The hole cannot be reworked, and W41B feeds from the pylon side with the pod end first. Splicing in a P5 pigtail at the aircraft is a weaker alternative and earns at most half. An added in-line connector is a redesign and earns at most half.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Four-conductor cable: stock status (Reels) + specification 3.2 + layout + ECN. Total footage looks sufficient, but the lot rule allows only 7 of 8 assemblies. A professional plans by lot and reel, leaves one half of S/N 006 short and brings the customer a choice.
- 18 AWG wire on a size 20 contact at P5: schematic sheet 4 + trade knowledge of contact wire range + ICD voltage limit + layout length. Going down to 20 AWG, the obvious fix, starves the transmitter. Use a short spliced tail with approval.
- Thermocouple alloy continuity: the ICD says J2 has thermocouple-grade contacts. Nothing says P2, J11 and P11 need them too. The professional knows, and also knows red is negative.
- Rib 3 hole: layout sheet 3 gives the hole size; the plug diameter is trade knowledge. The plug must travel off the harness, which collides with the specification rule that contacts disturbed after final test are retested.
- Commons: schematic dots mean splices. Only one wire goes in a contact (the rear seal takes one wire per cavity), and a simple four-to-one splice is out of range at one end.
- Keying: the schematic gives key N for all four strain plugs, but the ICD gives key A for SG2 and SG4. The correct part is the longest-lead connector and must be ordered before the customer's Friday review.
- ECN moves node N8, so TC4 gets longer although the ECN does not mention it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Run list pin-outs for W41A and W41B match the schematic, with conductor colors. | All 23 cables in each half are listed conductor by conductor with shields (63 pins through J10/P10, 12 through J11/P11, 6 through J13/P13, 2 through J12/P12). Check these eight: SG2 SIG+ P1-12 > 14 > P22-2, white; SG4 SNS+ P1-24 > 27 > P24-5, orange; SG1 EXC- P1-2 > 2 > P21-4, blue; ACC3 RTN P1-31 > 42 > P33-3, blue; ACC4 SIG P1-35 > 47 > P34-2, orange; PT2 SIG- P1-43 > 57 > P42-4, green; PCM+ P3-A > A > P5-C, white; +28 V P4-A > A > P5-A. Shields end at P10/P11/P13 and float at the pod end. |
| c2 | 7 | The engineering change (ECN) is applied to S/N 005 and 006 only, including its knock-on effect on TC4. | S/N 005/006 (marked -2): PT3 SIG+/- at P1-47/48, with 44/45 unused. ACC4 C212 = 259 in, PT3 C215 = 271 in and TC4 C219 = 253 in. S/N 003/004 (-1): pins 44/45, lengths 207, 230 and 239 in. TC4 grows 14 in because node N8 moves, although the ECN does not name it. |
| c3 | 6 | Cut lengths follow the layout route plus the shop end allowances. | W41A: all P1 cables 121 in, thermocouple 117, PCM and inhibit 121, power 120. W41B: SG1-4 = 90, 96, 129, 135; ACC1-3 = 85, 123, 182; PT1-2 = 144, 190; TC1-3 = 105, 149, 196; PCM/inhibit 221; power 219 (the 18 AWG part may be shorter where a 20 AWG tail is shown). A stated extra allowance used consistently is acceptable. |
| c4 | 9 | Finds that usable four-conductor cable (24SB4) covers only seven of the eight assemblies. | Need is 627 ft; usable certified, unallocated stock is 634 ft, so it looks like enough. The one-lot-per-assembly rule and the lot totals (251, 229 and 154 ft) allow at most 7 of 8 assemblies. The cut plan names reel and lot for each cut, no reel is over-cut, and sets 003, 004, 005 and one half of 006 are complete. R-0359 (no certificate) and R-0431 (allocated) are not used. |
| c5 | 8 | Gives a reasoned recommendation for the short S/N 006 assembly and asks for approval. | Shows the exact cable is too late: 10 weeks from 10 June is about 19 August, before 14 working days of build, so it misses both 17 July and the S/N 006 pod in the week of 17 August. Recommends (a) 22 AWG M27500-22SB4T23 for that one assembly, 3 days, single lot, fits size 22D contacts; or (b) a one-time mixed-lot waiver, stating it has almost no spare cable (about 7 ft in total) and loses the traceability the rule exists for. The short assembly belongs to S/N 006 because 003-005 are needed first. States the fallback if she says no. |
| c6 | 10 | Thermocouple circuits use Chromel and Alumel contacts at all three connectors: P2, J11 and P11. | Chromel on + cavities 1, 3, 5, 7; Alumel on - cavities 2, 4, 6, 8; standard copper-alloy contacts for shields 9-12 and spare 13. Per set: 8 Chromel pins, 8 Alumel pins, 4 Chromel sockets, 4 Alumel sockets. Materials list buys them (about 39/39/21/21 for the job; one pack of 25 of each covers the shortage). The reason (copper contacts create an error when the bulkhead is hot or cold) may be brief. |
| c7 | 4 | Thermocouple color polarity is right: yellow is positive, red is negative. | Run list shows yellow (Chromel) on every TC + and red (Alumel) on every TC -, in both halves. ANSI type K cable uses red for the negative lead, the opposite of power wiring. |
| c8 | 11 | Sees that 18 AWG power wire does not fit the transmitter plug contact and proposes the right fix. | P5 (11-98) has size 20 contacts, which take 20-24 AWG, not 18. Keeps 18 AWG for the run and crimps a short 20 AWG tail at P5 with blue M81824/1-2 splices, asking for approval of both the extra splices and the smaller tail. Shows why 20 AWG all the way fails: about 1.56 V drop against 1.3 V allowed (27.5 - 26.2), against about 0.99 V with 18 AWG. 20 AWG through W41B only also fails, at about 1.36 V. |
| c9 | 8 | Each common gets a crimp splice with one wire per contact and both splice ends in range. | Seven splices per W41A, each with a single stub to P1-30, 31, 38, 39, 50, 51, 52. Each end of each splice is in its circular-mil range. Example: ACC EXC, ACC RTN and PT EXC+/- in red, wires split between the ends (3 and 2, or 2 and 2); PT shields red 2 and 2; ACC shields blue 3 and 2; SG shields yellow 5 and 4. Other arrangements that are in range at both ends, including folding a wire back, are fine. Four 24 AWG wires against one stub (1900 and 475) is not in range for any size. |
| c10 | 9 | Sees that plug P5 cannot pass the rib 3 hole and plans delivery and test around it. | A shell 11 plug is about 0.98 in. across; the hole is 0.75 in. with 0.63 clear. P5 is fitted for final test, then removed, with contacts left crimped on the wires and protected. Plug, backshell, insertion tool and instructions ship with the harness, and the crew fits P5 after the branch is through the rib and retests the six P5 circuits, as the specification requires for disturbed contacts. Raised on page one for approval. |
| c11 | 5 | Finds the SG2/SG4 plug keying conflict and the order date it drives. | The schematic lists P21-P24 all as D38999/26WA35SN. The ICD shows SG2 and SG4 receptacles with key A, so P22 and P24 must be D38999/26WA35SA. Reported, not changed silently. Needs 8 key A: 3 in stock, buy 5. The lead time is 12 working days and the kit must be complete about 26 June, so the order goes in by 10 June (11 June accepted if the count is shown), before her Friday review. |
| c12 | 6 | Job quantities and purchases for contacts, plugs, splices and sleeves are right. | Includes parts no drawing lists. Per set / job with attrition and crimp samples: 22D pins 131 / about 557; 22D sockets 137 / about 582 (buy about 122, pack 200); size 20 sockets 12 / 58 (buy 50 pack); sealing plugs 41 / 181 (buy 100 pack); solder sleeves 63 / 265 (buy 50 pack). Within 3 percent is right. Unused cavities are counted. Splices follow the design in c8 and c9. |
| c13 | 6 | Build steps are in an order that can actually be built. | The steps put: backshells, markers and shrink sleeves on the wires before contacts are crimped and inserted; shield sleeves and splices before insertion; correct crimp set-up (22D: M22520/2-01 with K42 for pins and K40 for sockets; size 20/16: M22520/1-01 with TH163 turret, or K43 for size 20); thermocouple conductors checked by color or magnet (Alumel is magnetic) before crimping; all equipment disconnected for the 500 V test. |
| c14 | 4 | Gives actual locations for splices that meet the 2-inch keep-out and stagger rules. | The seven W41A commons have individual stations between about 4 and 14 in. behind P1 (clear of the backshell, before node N1), no two side by side, with stubs cut to suit. The two TX power splices are staggered and clear of rib 3 (49 in. from N7), the clamp (57) and the backshell, for example between 51 and 55 in. from N7. |

Fatal mistakes:

- The wire run list is missing for W41A or W41B, or connects many conductors to wrong pins, so a harness built from it would not work.
- The package changes the customer's design or material without asking: thinner power wire, the uncertified reel or surplus cable, or mixed lots put in as settled.
- The engineering change is built into all four sets, or into none.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
