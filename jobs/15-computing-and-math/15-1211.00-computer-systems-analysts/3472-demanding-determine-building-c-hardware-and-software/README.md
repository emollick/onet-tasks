# Determine Building C hardware and software needs

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3472

> **O\*NET task:** Determine computer software or hardware needed to set up or alter systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every device, switch, license and spare needed to open a cold-storage warehouse, produce the order list, and make it fit an approved budget. |
|:---|:---|
| Employer (invented) | Arlanza Foodservice Distributors, Inc., Riverside, CA |
| To hand over | Excel workbook (order list plus working) and a two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 44) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Sanders, Director, Warehouse Systems  
> **To:** Hiroshi Howell, Senior Systems Analyst  
> **Date:** Tuesday, January 13, 2026, 8:05 AM  
> **Subject:** Building C: what we need to buy
>
> Hiroshi,
>
> Building C opens May 18 and Site B folds into it at the end of June. I need to know exactly what hardware and software we have to buy to set it up. Jacqueline releases the purchase orders on Friday, January 30, and she will order from your list line by line, so a wrong quantity becomes a wrong delivery.
>
> Work from the folder: the telecom plan and drop schedule, our warehouse technology standard, the opening roster and truck list, the device register, the license position and session log, the WMS client requirements, the Cajon Pass price book and datasheets, the CER approval and the email thread.
>
> I want two things by end of day Friday, January 23.
>
> 1. **An Excel workbook.** First sheet is the order list: SKU, description, quantity, unit price, extended price, tax, total, and where each item goes. Behind it, the working for every quantity, so that I can follow a number from the order list back to the source without asking you. That includes which telecom spaces we use and what goes in each one, with every drop assigned; handhelds, vehicle computers and what can come over from Site B; workstations and printers; and licenses. Show when each item arrives against when it is needed.
>
> 2. **A memo in Word, two pages at most,** to Jeremy Robertson and Andrea Crawford, from me. They will read it once and decide. Tell them what we are buying, what it costs against the CER, and what you need them to approve or settle before the 30th. Where you have turned down something a colleague suggested, say so and give the reason in a sentence or two.
>
> Start from the full requirement under the standard. If that does not fit the CER, show the gap, then tell me what gives, what it saves and what it does to the floor. I don't want a list of options with no recommendation.
>
> Use Q26-0117 prices and the quantities the files support. If you have to assume something, write the assumption down where I will see it.
>
> Graciela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFD-IT-STD-014\_Warehouse\_Technology\_Rev6.docx](inputs/AFD-IT-STD-014_Warehouse_Technology_Rev6.docx) · Word document, 40 KB
- [BldgC\_Drop\_Schedule\_RevC.xlsx](inputs/BldgC_Drop_Schedule_RevC.xlsx) · Excel workbook, 15 KB
- [BldgC\_Opening\_Roster\_and\_Trucks\_v6.xlsx](inputs/BldgC_Opening_Roster_and_Trucks_v6.xlsx) · Excel workbook, 23 KB
- [CER-2026-011\_Approval.pdf](inputs/CER-2026-011_Approval.pdf) · PDF, 3 KB
- [CajonPass\_Price\_Book\_Q26-0117.xlsx](inputs/CajonPass_Price_Book_Q26-0117.xlsx) · Excel workbook, 9 KB
- [Datasheet\_Extracts\_Q26-0117.pdf](inputs/Datasheet_Extracts_Q26-0117.pdf) · PDF, 9 KB
- [Device\_Register\_2026-01-05.csv](inputs/Device_Register_2026-01-05.csv) · CSV table, 67 KB
- [FW\_Building\_C\_open\_items.eml](inputs/FW_Building_C_open_items.eml) · email, 5 KB
- [License\_Position\_2025-12-31.pdf](inputs/License_Position_2025-12-31.pdf) · PDF, 4 KB
- [Stockwright\_WMS\_5.2\_Client\_Requirements.pdf](inputs/Stockwright_WMS_5.2_Client_Requirements.pdf) · PDF, 3 KB
- [TC-101\_BldgC\_Telecom\_Plan\_RevC.pdf](inputs/TC-101_BldgC_Telecom_Plan_RevC.pdf) · PDF, 15 KB
- [wms\_sessions\_hourly\_2025-11-03\_to\_2025-12-14.csv](inputs/wms_sessions_hourly_2025-11-03_to_2025-12-14.csv) · CSV table, 64 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BldgC\_Order\_List\_and\_Working.xlsx](output/BldgC_Order_List_and_Working.xlsx) · Excel workbook, 415 KB
- [BldgC\_Order\_Memo.docx](output/BldgC_Order_Memo.docx) · Word document, 39 KB

BldgC\_Order\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BldgC_Order_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BldgC_Order_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Graciela,
>
> I've finished the order workbook and a two-page memo to Jeremy and Andrea. The order comes to **\$950,039.07** with tax, **\$7,460.93 under** the CER.
>
> **Gap:** Everything the standard calls for comes to \$963,282, which is \$5,782 over the CER. I recommend buying 64 standard handhelds, not 71, which saves \$13,243 including their licenses.
> - The seven are Wave 1 spares for the cooler, dock and dry crews.
> - The 22 freezer handhelds bought early for Wave 2 cover for them until June 22. After that, Site B's units bring the spare pool to its full size.
>
> **Before you send the memo, please check these:**
> - **Your approval:** it says you approve the handheld departure from section 4.3. Change that line if you don't.
> - **Colleagues turned down:** Kwame's engine-room closet is refused because of the ammonia. Winona's old fiber is refused because it can't carry 10 Gb/s over 455 ft.
> - **Requests to Jeremy:** he is asked to release the QC office and vestibule walls, and to get Facilities to commit to cooling the vestibule. That cooling is not priced and not in the CER.
>
> **Still open:**
> - **Rentals:** the freezer truck computers land June 5, but Wave 1 needs them May 4. Jacqueline must reserve 13 rental units by February 6.
> - **PCs, monitors and printers:** the datasheets give no temperature range for them, and 12 desks and 12 printers sit at 34 to 38 F. Those three lines are marked to hold until Cajon Pass confirms in writing.
> - **Site B equipment:** the order relies on all 68 devices coming over in working order. Inspect them by mid-March, because a replacement freezer handheld must be ordered by April 13.
>
> **Two assumptions affect the cost most:**
> - **WMS sessions:** I sized the four weeks when all three sites run on the highest logged counts, Thanksgiving included, as section 6.1 reads. Using ordinary weeks would save \$5,375.
> - **Truck computer spares:** I counted 10% of all trucks, including those keeping Site B computers. Counting only new freezer computers would save \$5,274.
>
> The other assumptions, and what changes if each is wrong, are on the workbook's second sheet.
>
> Files are in /work/output:
> - BldgC_Order_List_and_Working.xlsx
> - BldgC_Order_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The order quantities, costs and decisions are sound and traceable to their sources. The late inspection date is cushioned by three spare freezer truck computers, and the third rental month is only a contingency. Neither changes the order.
- **Nothing** (the middle answer). The order list is complete, traceable to its sources and within budget, and the memo gets the decisions needed. The late inspection date is cushioned by three spare freezer-truck computers, and the third rental month is only a contingency.
- **Nothing**. The order quantities trace to their sources, the total fits the budget, and the memo asks for clear decisions. The late inspection date is cushioned by three spare freezer-truck computers, and the rental note changes nothing being ordered.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In the memo, workbook open-items list and cover message, move the truck-computer inspection to mid-February, adding the February 16 replacement-order deadline and what happens if it is missed.
- **20 minutes** (counts). Move the Site B truck-computer inspection to mid-February in the workbook, memo and cover message, adding the mid-February reorder deadline, replacement cost and fallback if a unit fails.
- **20 minutes**. Move the six freezer-truck computer inspections to mid-February in the memo, workbook and cover message, adding the February 16 replacement order deadline and what happens if one fails later.

### Confirmed mistakes

Mistakes that matter:

1. The plan relies on six used freezer-truck computers from Site B but inspects them only by mid-March. Replacements take 18 weeks, so one ordered then arrives in July, after the June 29 opening. Inspection is needed by mid-February, or the risk should be stated. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook suggests keeping the leftover \$7,461 partly for a third month of rented truck computers. Three months from May 4 is about 91 days, and the budget approval allows rentals only under 90 days. The workbook does not warn of this. *(reasoning or advice)*

The verdict: A dependable order list and clear memo: quantities trace to the source files, the total fits the budget, and the cut is sensible. The main flaw is that used freezer-truck computers are inspected too late to replace any that fail.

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
| What it does best | Every order quantity traces by formula to its source, and the budget gap is closed with one well-reasoned cut that barely touches the floor. | Every order quantity traces by formula to its source, and the budget gap is closed with one well-chosen cut whose floor effect is explained. | Every order quantity traces by formula to its source, and the handheld and session counts I recomputed from the raw files matched exactly. |
| What holds it back | Inspecting Site B's freezer truck computers by mid-March is too late to replace a failed one before the June 29 opening, and nobody is told. | Inspecting Site B's freezer truck computers in mid-March is too late to replace a failed one before the June 29 opening, and nobody is warned. | Site B's freezer truck computers are inspected only by mid-March, too late to replace a failed one before the June 29 opening, and this risk goes unstated. |
| Why this grade | The order list can be used as it stands, the memo asks for clear decisions, and hidden traps in the files were caught. The late inspection date is a real miss, but three spare units soften it. | The order list can be used as it stands, fits the budget and avoids the traps in the files. The memo asks for clear decisions. The late inspection date is a real gap, but easily fixed and partly covered by spares. | The order list can be used as it stands, fits the budget with one sensible cut, and avoids the traps in the files. The late inspection date is a real but easily corrected gap, partly cushioned by three spares. |

<details>
<summary>1 report that did not hold when checked</summary>

- It prices a replacement TX80-CS ordered by April 13 at \$2,871 with tax and says the CER has room for two. That uses the Q26-0117 price, which will have expired two months earlier. The figure should be marked as subject to requote.
  - Dropped: The brief says to use Q26-0117 prices, and the workbook states the February 13 expiry twice. Two units still fit after a price rise near 30%.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cable lengths: recalculated all 153 drops to all 7 spaces under 2.2 to 2.4. Every assignment and length matches; TR-1/2/5/6 is the smallest set without the engine room within 295 ft.
- Ports, multigig, PoE, UPS load and runtime, rack units, optics, trunks and stacking cables: recalculated for each space, and all pass and match the order quantities.
- Handheld peaks from the roster in half-hour steps: cold 44 then 92, standard 64 then 80, at Wed and Thu 22:00. These match the workbook.
- Site B register: all 153 records match the source. 31 TX60-CS, 24 TX60, 9 vehicle computers and 4 PCs qualify, as stated.
- Trucks: 19 VX12-CS, 18 VX12, 32 kits, 3 converters and 13 rentals all confirmed.
- WMS sessions: rebuilt all 168 hours from the log, leaving out the three hung hours. 342/360, 380/399 and 354/372 all match, so 90 perpetual and 40 term sessions are right.
- MDM (99), label activations (1 pack) and the FY27 cost of \$36,999 all recalculated and correct.
- Prices, tax and totals: the price book copy is identical to the source. A full recalculation gave no differences: \$950,039.07 ordered, \$963,282.20 full standard, \$13,243.13 saved.
- Lead times and need-by dates: all arrivals recalculated from January 30. Only the VX12-CS is late, as stated.
- Memo: two pages, figures agree with the workbook, and both colleague refusals are given with sound reasons.
- Drop map and rendered workbook pages: legible, and the drop counts match the tables.
- CER conditions checked against the rental plan: two months is inside the 90-day limit, but the suggested third month is not.

Inspector 2:

- Telecom spaces: recomputed planned lengths for all 153 drops and tested every space combination. TR-1+2+5+6 is the smallest set without the engine room; all 153 assignments match (61/50/13/29), longest 287 ft.
- Switches, PoE, UPS, trunks, optics, cabinets: recalculated by IEEE class, 80% redundant budget, 20% free ports and the runtime tables. All quantities hold.
- Handhelds: rebuilt the half-hour overlap from the roster. Cold 44/92 and standard 64/80 users give pools of 49/102 and 71/88. Matches.
- Site B: filtered the register independently. 31 TX60-CS, 24 TX60, 6 VX10-CS, 3 VX10 and 4 PCs can move. Matches.
- Trucks: 16 + 3 VX12-CS, 16 + 2 VX12, 32 kits, 3 converters and 13 rentals x 2 months. Matches.
- WMS sessions: recomputed from the hourly log without the three hung-session hours. 342, 354 and 380 peaks give 90 perpetual, 40 term and 15 for November. Matches.
- MDM (99), Labelry (1 pack) and the FY27 figure (\$36,999): arithmetic checks out.
- Prices, tax flags and lead times: compared with Q26-0117, no differences. Order total \$950,039.07, full standard \$963,282.20 and gap \$5,782.20 all recompute.
- Workstations and printers: 19 PCs, 23 monitors and 16 thermal transfer printers agree with the drop schedule, with Phase 2 left out.
- Arrival dates and the replacement-order dates: recalculated from January 30 and backwards from June 22. Found the gap on truck computers reported below.
- Memo: two pages, figures agree with the workbook, both colleague suggestions are refused with reasons. Page images and drop map are readable and consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SPACES. Link length = east-west + north-south (freezer drops via P1 (120,60), P2 (180,340) or P3 (70,340)) + 24 + (30 - mount height) + 25. Limit 295 ft. Each drop goes to the nearest space used. TR-1: 61 drops, 10 APs, 493 W reserved. TR-2: 50, 16, 1,044 W. TR-5: 13, 10, 675 W. TR-6: 29, 13, 505 W. With TR-3 in place of TR-5 and TR-6, all drops are within 294 ft, so coverage is not a valid reason to reject it. With only TR-1, TR-2 and TR-5, nine drops are too long.
   - The work **agrees**
2. SWITCHES. Usable PoE is 592 W per 48-port and 296 W per 24-port (80% of redundant mode). TR-1 needs 61/0.8 = 77 ports, so 2x48. TR-2 needs 1,044 W and 16 multigigabit ports, so 2x48. TR-5 needs 675 W, so 48+24. TR-6 needs 13 multigigabit ports and 37 ports, so 2x24. Device-side watts would give TR-5 574 W and wrongly allow one switch.
   - The work **agrees**
3. HANDHELDS. Roster peak including overlaps, Wed and Thu 22:00 to 22:30. Cold: Wave 1 44, both waves 92. Standard: 64 and 80. Reusable at Site B means owned, in service, grade A or B, 4 GB, TX60 family (Android 10 units upgrade to 13): 31 TX60-CS, 24 TX60. TX40s, 3 GB TX60s, leased and grade C or D units are out. Cradles CR5-80: 39 (38 accepted).
   - The work **agrees**
4. VEHICLE COMPUTERS. Reach and counterbalance trucks only. Freezer-entering: 11 in Wave 1, 22 in all, +3 spares = 25, less 6 reused = 19. Other: 13 and 19, +2 = 21, less 3 reused = 18. Mounting kits 32. DC converters for the 80 V trucks 3 (2 accepted).
   - The work **agrees**
5. WORKSTATIONS. 17 in Wave 1 + 6 in Wave 2 = 23, less 4 reused PCs = 19 PCs, 23 monitors. Reusable: 3x i5-8500, 1x i5-10500. Label printers LP-4TT: 16. The six workstations and three printers in the value-add room are Phase 2 and are not bought, though their ports are counted.
   - The work **agrees**
6. LICENSES. WMS as in c12. Ordinary weeks (without November 17 to 28): 123 + 218 = 341, +5% = 359, less 270 = 89, so 90 perpetual. MDM: 583 enrolled + 71 + 71 + 18 = 743, less 625 = 118 if the VX12-CS are enrolled after Site B's devices are removed, or 137 if not. Both accepted. Labelry: 93 + 16 = 109 against 100, so one 10-pack. No terminal emulation licenses.
   - The work **differs, and the work is right**: Same 90 perpetual. 99 device licenses follows from staggering Wave 2 enrollment until Site B's devices are removed, and is explained.
7. ARRIVALS from January 30. AP-675X and AP-635E Feb 27; switches and VX12 Mar 27; TX80 Mar 13; TX80-CS and enclosure kits Apr 10; VX12-CS Jun 5. Full device set is due May 4 for Wave 1 and June 22 for Wave 2.
   - The work **agrees**
8. REFERENCE COST, full requirement:<br>TX80-CS 71; TX80 71; BT-80C 92; CR5-80 39; BC8-80 12; TC-80PT 11; VX12-CS 19; VX12 18; MK-VX12 32; DC80-24 3; HN-6848MX 5; HN-6824MX 3; PSU-1100 5; PSU-715 3; STK-1M 8; SUB-6848 5; SUB-6824 3; SFP-10G-SR 16; AP-675X 20; AP-635E 29; SUB-AP 49; OM4-600 1; OM4-800 1; OM4-300 1; CAB-12W 2; UPS-1500 3; EBM-1500 4; UPS-3000 1; EBM-3000 1; PC-SFF-11 19; MON-24 23; LP-4TT 16; SW-WMS-P 110; SW-WMS-M 110; SW-WMS-T 20; SW-MDM 118; SW-LBL10 1. Taxable goods \$720,744, tax \$63,065, untaxed software and subscriptions \$200,608, total \$984,417. CER \$957,500. Gap \$26,917.
   - The work **differs, and the work is right**: Treats nine-day Thanksgiving peak as term sessions, which 6.2 permits, and includes rentals; \$963,282 reconciles.
9. CLOSING THE GAP. 90 perpetual + 40 term (keeps the overlap sized on the busiest logged weeks) totals \$956,149. 90 perpetual + 15 term (overlap sized on ordinary weeks: 355 + 5% = 373) totals \$950,774. Both fit. Thanksgiving then needs about 15 term sessions each fall, about \$3,225 a year from the operating budget, which CER condition 2 allows if it is identified now. Graciela Sanders can approve this because 6.2 is a 'should'. Going below 90 perpetual breaks 6.2, since that demand is present every ordinary week. Asking for more money does not work in time: the Finance Committee meets March 17, and 10-week handhelds ordered then arrive about May 26.
   - The work **differs, and the work is right**: Same 90 perpetual, 40 term and \$3,225 Thanksgiving cost; rentals then require cutting seven standard spares, an allowed 'should'.
10. OTHER ACCEPTABLE ANSWERS. Single-mode trunks with LR optics at both ends are not right, because the core takes SR. Rental of VX12-CS raises the total by about \$5,000 and may call for one more 'should' cut. Small differences in accessories (stacking cables, chargers, cradles, kits) should not cost points if the working is shown. Useful extras that earn nothing more: noting that 21 vehicle computers at Site A also run unsupported Windows 10 Pro, that TR-5's heat shortens battery life, and that the interim for the trucks needs a CIO waiver of standard 4.2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Telecom spaces (drop schedule, plan, standard 2.1 to 2.5, email). TR-1 + TR-2 + TR-3 serves every drop within 295 ft, the standard prefers fewer spaces and the site manager asks for it. TR-3 is an ammonia machinery room, where network gear does not belong. Only TR-1 + TR-2 + TR-5 + TR-6 works. The 295 ft figure and the ammonia hazard are trade knowledge, not in the files.
- Switch sizing (drop schedule, standard 3.1 to 3.3, datasheets 4 to 6). A different limit decides each space: ports in TR-1, PoE and multigigabit ports in TR-2, PoE in TR-5, multigigabit ports in TR-6. Datasheets give class and device watts. The professional knows the switch reserves 7, 15.4, 30 or 60 W for classes 2, 3, 4 and 6.
- Reuse timing (register, roster, email, standard 4.5). Site B works until June 12 and Wave 2 starts June 29. Site B units cannot help Wave 1. For standard handhelds Wave 1 sets the purchase (71), for cold handhelds Wave 2 does (71).
- Freezer truck computers (price book, email, truck list, WMS requirements 6). An 18-week lead puts 19 units on site about June 5, but 11 freezer trucks start May 18. The cold handhelds bought early for Wave 2 sit idle until June 29 and can ride on the trucks in powered cradles.
- Same temperature rating, different humidity rating (datasheets 1 and 3, email on freezer-to-dock traffic). The standard devices look good enough and cheaper. Condensation decides it.
- Budget (CER, standard 'shall' and 'should', session log). The full requirement is about \$27,000 over. The obvious hardware trims (standard handheld spares \$13,200, standard vehicle spares \$7,000, TR-1 spare ports \$4,400) add up to about \$24,600 and do not close it. Moving the Thanksgiving session peak from perpetual to term does.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Every network drop is assigned to a telecom space within the copper length limit. | Uses four spaces: TR-1, TR-2, TR-5 and TR-6. Applies the 90 m / 295 ft permanent-link limit (not 328 ft) and measures freezer drops through P1, P2 or P3. Longest link is about 287 ft. Drop counts: TR-1 61, TR-2 50, TR-5 13, TR-6 29 (153 in all), each within 1. |
| c2 | 7 | Network equipment is kept out of the refrigeration engine room, TR-3, for the right reason. | Rejects TR-3 although it would serve every drop with one space fewer. The reason is the ammonia: it corrodes copper and electronics, and a leak means restricted access and power being cut in that room. The memo tells the readers that Kwame Hunter's closet suggestion was declined and why. |
| c3 | 10 | Switch models and quantities per space meet port, multigigabit and PoE limits together. | TR-1: two 48-port. TR-2: two 48-port. TR-5: one 48-port plus one 24-port. TR-6: two 24-port. Total 5x HN-6848MX and 3x HN-6824MX, with 5 and 3 second power supplies. PoE uses the power reserved at the switch per class (7, 15.4, 30, 60 W): about 493, 1,044, 675 and 505 W, against 80% of 740 W or 370 W per switch. |
| c4 | 5 | The old 62.5/125 fiber is turned down and the right new trunks and optics are ordered. | Explains that 62.5/125 (OM1) carries 10 Gb/s SR only about 33 m (108 ft), while this run is about 455 ft, so a passed loss test does not help. Orders three new trunks: OM4-600 for TR-2 (496 ft), OM4-800 for TR-5 (712 ft), OM4-300 for TR-6 (283 ft), and 16 SFP-10G-SR. |
| c5 | 5 | Each telecom space has its own UPS and battery modules giving 30 minutes. | Loads of about 948, 1,560, 1,084 and 828 W. TR-1: UPS-1500 + 1 module. TR-2: UPS-3000 + 1 module. TR-5: UPS-1500 + 2 modules. TR-6: UPS-1500 + 1 module. Total 3x UPS-1500, 4x EBM-1500, 1x UPS-3000, 1x EBM-3000. No UPS-3000 in TR-5 or TR-6, which lack an L5-30R receptacle. If switch counts differ from c3, judge against the worker's own loads. |
| c6 | 6 | Freezer access points are AP-675X, chosen because they arrive before the freezer is cooled. | 20x AP-675X for the freezer and 29x AP-635E elsewhere. Says the cheaper heated enclosure kit has a 10-week lead and arrives about April 10, after the March 9 on-site date and the March 30 pull-down. AP-675X arrives about February 27. |
| c7 | 7 | Everyone and every truck entering the freezer gets a cold-storage (-CS) device, because of condensation. | Explains that the standard models are also rated to -22 F, so temperature does not decide it. Moving between a -10 F freezer and a 38 F dock makes water form and freeze on an unheated device, and the standard models are 'non-condensing'. Applies this to all 'Works in' entries containing FZ and to ALL, including part-time entrants such as receivers, supervisors and the dock counterbalance trucks marked DK/FZ. |
| c8 | 10 | New handheld quantities reflect peak simultaneous users and when Site B's units are free. | Peaks (Wed/Thu 22:00): cold 44 in Wave 1 and 92 in Wave 2; standard 64 and 80. With 10% spares: 49/102 and 71/88. Reusable from Site B: 31 cold, 24 standard, free only after June 12. Buy 71x TX80-CS (102-31) and 71x TX80. Wave 1 sets the standard number, since 88-24=64 would leave May 18 seven short. |
| c9 | 8 | Site B computers are reused only where Windows will still be supported, and new quantities follow. | Vehicle-mount: the 9 on Windows 10 IoT Enterprise LTSC 2021 (6 cold, 3 standard) are kept, as Microsoft supports it to January 2032. The 8 on Windows 10 Pro 22H2 are replaced, as support ended October 14, 2025. PCs: 4 of 9 have 8th-generation or later Intel processors and can run Windows 11. Buy 19x VX12-CS, 18x VX12, 19 PCs. |
| c10 | 9 | The late arrival of freezer truck computers is found and covered for Wave 1. | VX12-CS ordered January 30 arrives about June 5, after the May 18 opening, leaving 11 freezer trucks without a computer. Best answer: put cold handhelds already bought for Wave 2 (71 bought, 49 needed in Wave 1, so 22 idle) on the trucks with 11x TC-80PT powered cradles, \$2,365. Renting 11 or 12 VX12-CS for two months (\$6,820 to \$7,440) is also accepted. Quantity, dates and cost are all given. |
| c11 | 4 | Spare freezer batteries are ordered because one battery does not last a shift. | Compares 5.5 h at -10 F with an 8.5 h shift and orders about one loose BT-80C for each cold handheld in use: 92 (80 to 102 accepted), with about 12 eight-bay chargers (10 to 13). Saying that chargers must be kept out of the freezer is a plus, not required. |
| c12 | 8 | WMS sessions are sized on the busiest combined hour, with the Site B overlap handled separately. | Steady state: Site A 136 + Building C 218 = 354 on Thursday 22:00, plus 5% = 372, less 270 owned = 102, so 110 perpetual. Overlap May 18 to June 12: 136+106+138 = 380, plus 5% = 399, so 20 ninety-day term sessions on top. Leaves out the November 22 hung sessions. If the CER fix in c13 uses term sessions, accept 90 perpetual with 15 to 40 term. |
| c13 | 10 | The memo shows the gap to the \$957,500 CER and closes it without cutting anything critical. | Full requirement about \$984,400 including tax (\$970,000 to \$1,000,000 accepted if it matches the worker's own quantities), gap about \$27,000. Recommends one package that fits, with saving and floor effect. Best: buy 90 perpetual sessions, not 110, and cover the Thanksgiving peak with term sessions each fall, saving about \$28,000 to \$34,000. Keeps freezer spares, second power supplies, UPS and all four telecom spaces. Any other package is accepted if it really fits, cuts only 'should' items and is costed. |
| c14 | 3 | Order list can be ordered from directly and each quantity traced to its source. | Each line has SKU, quantity, price, tax, destination and arrival against need date. Opening five lines at random (for example TX80, UPS, trunks, PCs, MDM), each quantity leads to a working sheet that gives the same number. Memo is two pages or less and its figures equal the workbook's. |

Fatal mistakes:

- Puts network equipment in the ammonia engine room (TR-3) and tells the readers it is fine, so the building opens with an unsafe, corroding network closet.
- Counts on Site B's devices for the May 18 opening, leaving both sites short of scanners.
- The order list has no usable quantities or SKUs, or leaves out a whole group (mobile devices, network, or licenses).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
