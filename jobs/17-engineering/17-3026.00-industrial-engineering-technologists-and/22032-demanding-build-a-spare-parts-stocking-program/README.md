# Build a spare parts stocking program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22032

> **O\*NET task:** Develop production, inventory, or quality assurance programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set stocking levels for 271 spare parts at a glass plant and write the storeroom program, including where inventory value will land on 30 June. |
|:---|:---|
| Employer (invented) | Sheyenne Valley Glass, Inc., Fargo, ND |
| To hand over | Completed Excel upload with working tabs, and a Word program document of up to 8 pages |
| Time a person needs from scratch | **56 hours** (three estimates: 52, 56, 60) |
| Left for a person after the AI | **2 hours**, so 96.4% of a person's time is saved (three judges: 1 hour 40 minutes, 2 hours, 2 hours 10 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Storeroom min/max project** (chat)
>
> **Katherine Howard**, Mon 9 Feb 2026, 8:12 AM  
> Good morning! Thank you so much for saying yes to the storeroom. Beverly's crew has been running on min/max numbers that mostly haven't been looked at since 2019, and I'd love for us to give them a proper stocking program before the spring rush.
>
> **Katherine Howard**, 8:15 AM  
> Everything I have is in the folder: the item master, three years of issues, work orders and POs, the equipment register, the 2026 PM parts forecast, our service goals, Andre's email about the 30 June number, the Norline terms and Beverly's walk-round.
>
> **Katherine Howard**, 8:19 AM  
> Two things, please:
>
> 1. The CMMS upload, filled in for every stock number (.xlsx, on the template). Keep your working in extra tabs so Roy and I can follow how you got to any number.
> 2. The program itself (Word, 8 pages at most). Beverly, Karen and Christopher will run the storeroom from it, so it should cover how we decide what we stock and how much, how planned PM and shutdown parts are bought, counting, how parts are looked after on the shelf, and who reviews what and when.
>
> **Katherine Howard**, 8:21 AM  
> Please make page 1 something Jonathan can sign. He'll want to see where the storeroom value lands on 30 June against Andre's \$620,000, how we get there, and what you need him to decide. It should also list anything that has to be ordered, cancelled or sent back this month.
>
> **Roy Porter**, 8:26 AM  
> Glad someone's on this. Whatever you do, please don't leave me short on the furnaces 🙂
>
> **Katherine Howard**, 8:28 AM  
> Ha, noted, Roy! The upload goes in on Monday 23 February, so could I have both files by end of day Wednesday the 18th? If you have to assume something, just say so in the document. I really appreciate this, thank you!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cmms\_min\_max\_upload\_template.xlsx](inputs/cmms_min_max_upload_template.xlsx) · Excel workbook, 6 KB
- [equipment\_register\_and\_where\_used.xlsx](inputs/equipment_register_and_where_used.xlsx) · Excel workbook, 28 KB
- [item\_master\_2026-01-31.xlsx](inputs/item_master_2026-01-31.xlsx) · Excel workbook, 31 KB
- [norline\_supply\_agreement\_extract.pdf](inputs/norline_supply_agreement_extract.pdf) · PDF, 3 KB
- [pm\_parts\_forecast\_2026.xlsx](inputs/pm_parts_forecast_2026.xlsx) · Excel workbook, 12 KB
- [purchase\_orders\_2023-02\_to\_2026-01.csv](inputs/purchase_orders_2023-02_to_2026-01.csv) · CSV table, 70 KB
- [storeroom\_service\_goals\_2026-01-14.docx](inputs/storeroom_service_goals_2026-01-14.docx) · Word document, 37 KB
- [storeroom\_transactions\_2023-02\_to\_2026-01.csv](inputs/storeroom_transactions_2023-02_to_2026-01.csv) · CSV table, 106 KB
- [storeroom\_value\_at\_30\_june.eml](inputs/storeroom_value_at_30_june.eml) · email, 2 KB
- [storeroom\_walk\_round\_2026-01-29.docx](inputs/storeroom_walk_round_2026-01-29.docx) · Word document, 37 KB
- [work\_orders\_2023-02\_to\_2026-01.csv](inputs/work_orders_2023-02_to_2026-01.csv) · CSV table, 172 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cmms\_min\_max\_upload.xlsx](output/cmms_min_max_upload.xlsx) · Excel workbook, 421 KB
- [storeroom\_stocking\_program.docx](output/storeroom_stocking_program.docx) · Word document, 48 KB

storeroom\_stocking\_program.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="storeroom_stocking_program.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="storeroom_stocking_program.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The CMMS upload and the storeroom program are ready. The upload has all 271 stock numbers on the template. The program is 6 pages, and page 1 is for Jonathan to sign.
>
> **We miss Andre's number in June.** I expect about \$692,000 on 30 June, which is \$72,000 over the \$620,000. The likely range is \$679,000 to \$704,000. By 31 July it should be near \$589,000, once the furnace overhaul has used its parts and the next write-offs go through. Both figures are estimates from 400 test runs on past usage.
>
> June stays high for two reasons:
> - IG lines 4 and 5 need about \$73,700 of spares.
> - The \$49,000 of overhaul parts has to be here before 30 June.
>
> Waiting until 1 July to buy the IG spares would bring June to about \$618,000. But a part ran out on those lines in every test run, so I don't recommend it.
>
> **Needed by Friday 20 February**
> - **Jonathan, decision 2:** buy the IG 4 and 5 spares now, by air. If he says no, the upload must be changed before Monday, because it would order them itself.
> - **Jonathan, decision 5:** hold seven costly IG parts at lower levels if Vetrix promises 21-day air freight in writing. That brings June to about \$669,000. If he says yes, put the AIR_OPTION tab numbers into the upload and cut the first air order to match before either goes out.
> - **Karen:** cancel Norline PO 46944 by the 20th, then Vetrix POs 46807 and 46831 by the 27th. Chase Vetrix POs 46849 and 46871 today.
>
> The August promotion returns to Norline follow by 6 March, for a credit of \$20,418.
>
> **For Roy**
> - **July overhaul:** the books show every part on the shelf except fresh UPS batteries; order 16 by 5 June. The last count found 14% of bins wrong, so please have these parts counted by 27 February. The planner should not buy them again.
> - **Washer 1 brushes:** the 9 March PM leaves one spare brush for both furnace washers until late April. Roy can accept that or move the PM to the last week of April.
> - **Motor fit:** please confirm that 240118 and 240233 fit in place of the plain motors before anyone uses the last one.
>
> **For Andre:** only 9 of his 42 parts are obsolete (\$55,650). The other 33 are for machines we still run, and ten of those are for the furnaces and quench blowers. Seven more obsolete parts were not on his list. Total obsolete stock is \$83,810, so part of it waits for next year's reserve.
>
> **Please check**
> - My records stop at 31 January. Anything ordered, received or used since then is not counted.
> - The files don't name the PM planner, so I wrote "planner". The split of work between Karen and Christopher is my suggestion.
> - Twenty parts have no past order to test their lead time. I kept the old values until Karen gets quotes.
>
> Section 8 of the program lists the other assumptions. The workbook's extra tabs show how each number was reached.
>
> Files are in output/:
> - cmms_min_max_upload.xlsx
> - storeroom_stocking_program.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The stocking numbers and most of the program are sound and usable. But page 1 could have Jonathan sign conflicting figures, furnace brush cover is overstated, and the planner's buying rule would make parts late.
  - Fix page 1 so the bank figure and the air order match whichever answer Jonathan gives on the cheaper air-freight option: \$692,000 or \$669,000. (20 minutes)
  - Correct the furnace washer brush advice: past breakdowns used two brushes, so one spare is no real cover. Offer Roy air freight at about 19 days. (15 minutes)
  - Change the planner's monthly ordering rule so it also looks ahead to the next monthly check; otherwise many planned maintenance parts arrive late. (10 minutes)
  - Add to page 1 the request, due 27 February, to cut the heated hose order from two to one, and mention the smaller Kessmark order. (10 minutes)
  - Add a workbook tab showing how the simulation works and its run results, so Katherine can trace the June and July values and stock-out chances. (45 minutes)
- **2 hours** (counts). The stock levels and upload are sound and well explained. But page 1 asks the plant manager to approve two things that conflict, one buying rule would make parts late, and the bank figure cannot be traced.
  - Rewrite page 1 so the bank figure and first air order depend on the air-freight decision: \$692,000 with the full order, or about \$669,000 with the smaller one. (20 minutes)
  - Add a workbook tab showing how the 400 test runs worked and their results, so Katherine and Roy can trace the June, July and stock-out figures. (60 minutes)
  - Correct the furnace washer brush warning: one spare is effectively no cover because past repairs took two. Offer Roy air freight, about 19 days, in the program, workbook and message. (20 minutes)
  - Change the monthly maintenance parts rule to look ahead by delivery time, plus 10 days, plus the month until the next check, so parts do not arrive late. (10 minutes)
  - Add to page 1 the 27 February request to cut the heated hose order from two to one, and mention the small Kessmark order that exceeds its maximum. (10 minutes)
- **2 hours 10 minutes**. The upload is complete and the plan is sound, but page 1 asks Jonathan to approve two conflicting figures, Roy is wrongly reassured about furnace washer brushes, and the monthly buying rule would deliver some parts late.
  - Make page 1 consistent: tie the bank figure and the air order list to whether Jonathan accepts the cheaper air-freight option, showing \$669,000 and the smaller order if he does. (25 minutes)
  - Change the planner's monthly rule to look ahead by delivery time plus 10 days plus the month until the next check, so planned parts stop arriving late. (15 minutes)
  - Tell Roy that one spare brush will not cover a washer breakdown, which takes two, and offer air freight at about 19 days; correct the program, order list and message. (20 minutes)
  - Add a workbook tab showing how the 400 test runs were done and their results, so Katherine can trace the June and July figures and the range. (45 minutes)
  - Add to page 1 the 27 February request to cut the \$1,237 heated hose order from two to one, and mention the small Kessmark order that exceeds its new maximum. (10 minutes)
  - Get the supplier's real delivery times for the spare compressor airend and controller, or flag them as untested, before the upload marks them not to be replaced. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The planner is told to check maintenance needs monthly, looking ahead only the delivery time plus 10 days. Jobs just past that window wait a month, so over 20 of 67 planned purchases would arrive late. The window must also cover the gap between checks. *(reasoning or advice)*
2. Roy is told one spare brush will cover both furnace washers until late April. Past breakdowns each used two, so there is effectively no cover. He should also have been offered air freight, about 19 days instead of 66. *(reasoning or advice)*
3. Page 1 tells Jonathan to give the bank \$692,000 now, yet also recommends an option that cuts June to \$669,000. Saying yes to both leaves the bank figure and the listed air order too high. *(reasoning or advice)*
4. The routine-use estimate, likely range, July figure and stock-out chances come from a simulation pasted in as plain numbers. No tab shows its method or runs, though Katherine asked to be able to follow any number. *(missing)*
5. The delivery-time table labels figures "actual" that include old, never-tested values for parts with no orders. Hallgren's longest is shown as 182 days and typical as 83; its real orders support about 98 and 70. *(fact or figure)*

Slips that would do no harm:

1. Page 1 omits the request, due 27 February, to cut a Vetrix order for a \$1,237 heated hose from two to one. A smaller Kessmark order that also exceeds its new maximum is not mentioned anywhere. *(missing)*
2. The program says about \$145,000 of surplus good stock cannot be sent back. That total includes the promotion items page 1 returns to Norline; the stock that truly cannot go back is about \$118,000. *(fact or figure)*
3. The spare compressor airend (\$16,240) and controller (\$3,480) are marked not to be replaced because of 10- and 8-day delivery times that no order has tested. The work flags this doubt for other parts but not these. *(missing)*

The verdict: A thorough, well-organized program with sound stock levels and an honest finding that the June target will be missed. Before use, fix the monthly buying rule, which orders parts too late, the washer brush advice, and the conflicting June figures on the sign-off page.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It gives a load-ready, traceable min/max for all 271 parts and tells the manager plainly that June misses the bank figure, and why. | A complete 271-line upload with live formulas, plus a signable page that honestly tells Jonathan June misses \$620,000 and what to do about it. | All 271 stock numbers are set by traceable formulas, and it tells the plant manager plainly that June will miss the bank figure, and why. |
| What holds it back | The monthly planned-parts check looks too short a distance ahead, so many planned purchases would arrive late if staff followed the rule as written. | The monthly planned-parts check looks ahead too short a time, and one spare washer brush is wrongly presented as enough cover for both furnaces. | The monthly planned-parts check looks ahead too short a time, so many purchases would arrive late, and the furnace washer brush risk is understated. |
| Why this grade | It catches traps most would miss: slower suppliers, duplicate parts, double-bought overhaul stock and a wrong obsolete list. The planning window, brush cover and clashing bank figures need correcting, but those are quick fixes. | It catches duplicates, scrapped-line parts, slower suppliers and the wrong obsolete list, which most professionals would partly miss. The buying window, brush advice and bank figure need correcting, but these are quick fixes to a usable program. | It finds most of what others would miss: duplicate parts, slower suppliers, wrongly listed obsolete stock and double-bought overhaul parts. The planner's timing rule, brush advice and clashing June figures need correcting, but those are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Upload format: 271 stock numbers, once each, template headers unchanged, order multiples unchanged, remarks 60 characters or less. All fine.
- Rebuilt jobs, units, goals and lead times from the issues, work orders, register and POs. They match WORKING; only three parts' unit totals differ slightly (returns).
- Checked the ceramic roller example and the jobs-to-cover table against Poisson. Correct.
- Ran my own February to June simulation (60 runs). It averaged \$691,000 with a range of \$678,000 to \$704,000, which agrees with the \$692,000 stated.
- Andre's list of 42 (\$281,854), the 9, 33 and 7 split, and the \$83,810 of obsolete stock all agree.
- Checked the bridge, returns credit (\$20,418), restocking charge (\$3,603), reserve use (\$44,930) and PO cancellation dates. They agree with the inputs.
- Checked July overhaul quantities, on-hand figures and order-by dates. They agree with the forecast and item master, and the set is worth \$48,942.
- Ran the section 3 monthly look-ahead rule against the buy lines in PM\_PLAN. It fails: 25 of 67 lines would land after the job is due.
- Checked the washer brush advice against past brush jobs. It fails: both unplanned jobs used two brushes, not one.
- Checked the vendor lead-time table against received POs. Several figures are old keyed values, not actual ones.
- Looked at pages 1 to 5 of the program. They are readable, with no overlaps.

Inspector 2:

- Upload format: 271 stock numbers, each once, types S/I/P/N/D only, whole-number MIN/MAX, P/N/D at zero, remarks 60 characters or fewer, order multiples unchanged. All passed.
- Lead times recalculated from the 875 closed POs (last three normal orders, Vetrix since April 2025 or times 1.9): matched apart from seven one-day roundings and 240019, which is explained.
- Jobs rebuilt from transactions and work orders (PM and project use out, returns netted): every stock number and work order matched the JOBS tab.
- Service goals rebuilt from machine class and effect: matched except 180049, which is added by hand and disclosed.
- Count codes rebuilt: 88 A, 85 B, 98 C, all matched.
- Andre's list: 42 parts worth \$281,854, split 9 and 33. Ten furnace and blower parts come to \$114,611. All correct.
- 30 June value: I ran my own 200-run simulation of routine use less reorders and got about \$46,900 against their \$45,429. The \$692,000 and its range hold up.
- First air order and the 05:00 system orders recalculated from on hand, on order, MIN and MAX: quantities matched.
- Returns, restocking, PO cancellations and reserve arithmetic (\$45,000 limit): correct against the Norline agreement and PO notes.
- July overhaul quantities, \$48,942 value and order-by dates: correct.
- Section 3 monthly PM ordering rule run against their own PM\_PLAN order lines: failed, parts land on or after the job date on many lines.
- RUSH history by vendor checked: Hallgren air took 18 and 19 days, and Norline's no-rush exclusions are respected in the remarks.
- Looked at rendered pages 1, 2 and 4 of the program and the first UPLOAD page: page 1 fits on one sheet, is readable and can be signed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each part: take Breakdown and Corrective issues, less returns on the same work order, on machines still running. Divide by the months each machine ran between 1 Feb 2023 and 31 Jan 2026 (line 4: 17 months; others 36). Count line 4's rate twice to cover line 5. Multiply by the average lead time from non-RUSH POs (Vetrix: orders since April 2025). MIN is the smallest quantity that covers lead time demand at the goal (98, 95 or 90%), treating demands as rare random events (Poisson) of the usual job size. MAX is MIN plus an order quantity: at least one job and the order multiple, roughly the economic quantity at \$60 and 20%, no more than about a year's use. MAX is a judgment; accept any reasoned value. MIN may differ by 1 from those below with a sound method, including normal-curve methods that give the same range.
   - The work **agrees**
2. KEY VALUES (MIN/MAX). Line 4/5: 130035 3/4; 140035 3/4; 240007 3/4; 140031 2/3; 170007 4/7; 170014 4/8; 130022 3/4; 240020 3/5; 240042 3/5; 180017 2/3. Furnace: 210003 3/6; 210006 4/9; 210009 2/5; 210012 150/650 ft; 210015 2/4; 210018 10/40; 170022 2/9. Sets: 120014 6/12; 110066 2/4; 230019 2/4; 180030 6/18 or 6/19. Standby: 130013 0/1; 140012 0/1; 220010 1/2. Others: 180049 2/5; 120033 4/8; 240011 50/200; 230003 12/52. Cheap parts with 3-day Norline delivery often come out at MIN 0 to 2; MIN 0 is correct when MAX is at least one job.
   - The work **differs, and the work is right**: Most match within one; 210006, 210012, 210018 and 230003 run higher from a deliberate, defensible part-job allowance.
3. INTERCHANGEABLE GROUPS. Near-identical part numbers: (1) 140003 = 140071 PowerFlex 525 2 HP; (2) 110080 = 110191 UCP205-16. Trade knowledge: (3) 110012 = 110047 = 110163 6205 contact-sealed bearing (2RS1, LLU and DDU are SKF, NTN and NSK codes for the same seal type); (4) 110040 = 110118 6308 shielded C3; (5) 120005 = 120077 B68 V-belt; (6) 160003 = 160041 = 160058 Class J 30 A time-delay fuse (LPJ, AJT, JTD); (7) 160009 = 160047 Class RK5 60 A fuse (FRS-R, FLSR); (8) 410003 = 410031 size 214 nitrile O-ring, nominal 1 x 1-1/4 x 1/8; (9) 120040 = 120086 ANSI 60 riveted chain; (10) 130004 = 240118 Baldor VM3546T motor; (11) 130019 = 240233 SEW R37 DT71D4 gearmotor. Asking for a check of shaft and mounting on the gearmotor, or using up old stock first, is good practice and earns full credit. A 6306 C3 bearing may be offered as a substitute for 6306 normal clearance (110033/110034) only with an engineering check.
   - The work **agrees**
4. DEAD STOCK (16 numbers, \$83,810). Line 2: 120032, 130031, 130032, 140021, 140032, 140036, 170015, 180010, 240008, 240021, 240038, 240048, 240051 (\$73,162). Edger: 230029, 230030, 230031 (\$10,648). Seven of these are not on Andre's list: 120032, 130031, 140032, 170015, 180010, 230029, 240038.
   - The work **agrees**
5. INSURANCE SPARES, one each: 130016 \$19,850; 130025 \$11,420; 130028 \$7,930; 140009 \$21,600; 140015 \$9,120 (two on hand, one is surplus); 140063 \$9,680; 210027 \$14,560; 210036 \$2,980. Total \$97,140. Standby or quick-exchange items that may be released later: 320003 \$16,240, 320022 \$3,480, 220011 \$8,960. Keeping these for now because no reserve is left is also fine.
   - The work **agrees**
6. 30 JUNE VALUE. Start 31 January: \$723,506. With the new levels, expected use, replenishment and July parts on the books, the value drifts UP to about \$757,000 if nothing else is done. Norline returns take off about \$28,000 net by 30 June, giving about \$729,000. The list is 140003 (4-6), 140006 (5), 140028 (4), 140042 (3-4), 170018 (5), and optionally 130019 (1), 110066 (1) and small items: \$26,150 for the promotion items alone, \$29,500 for all. The charge is about \$3,600 to \$4,400. The remaining reserve, about \$41,000, is written off against dead stock. Result about \$688,000, roughly \$68,000 over target. Line 4/5 Vetrix orders to MAX cost about \$73,000, or about \$36,000 if only brought to MIN, which explains much of the accepted range. Even writing off all the dead stock would leave about \$645,000, so the target is out of reach in any safe plan. On 6 July, \$48,900 of overhaul parts is used, bringing it to about \$640,000. Writing off the last \$43,000 of dead stock from the FY27 reserve then gives about \$597,000, so the target is reachable in the second half of July. A later date is acceptable if it is reasoned. Decisions for Jonathan: accept the miss and tell the bank, keep the insurance spares, approve the line 5 spares order, approve the write-offs and the FY27 reserve request. Asking Andre for an exception to the reserve is a good extra.
   - The work **agrees**
7. SHUTDOWN PARTS DUE 6 JULY (needed / on hand): 170022 24/34; 210003 24/35; 210006 32/58; 210009 16/23; 210012 7,000/10,993 ft; 210015 4/6; 210018 120/234; 210021 24/42; 210033 16/24; 310028 4/8; 510006 2/4. Value \$48,942. All are covered by stock on hand. Very strong answers notice that most of the 24 UPS batteries have sat uncharged since 2023, so a fresh set should be bought or the old ones tested, and that 210015 needs a 96-day reorder after July.
   - The work **agrees**
8. OPEN ORDERS. Cancel 140036 x2 and 240021 x2 (total \$7,949 at PO price) by 27 February. Cancelling 130019 x1 (Norline, \$1,284, six already on hand in the pooled group) is also right if not yet shipped. Keep 180049 x2, 240007, 240004, 240042 and 240019.
   - The work **agrees**
9. COUNTING. About 250 working days at 10 bins gives 2,500 counts a year. A typical plan is A monthly, B quarterly, C once or twice a year, about 900 to 1,300 counts, which fits. Any plan that fits is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Planned use hides in the issue history. The transactions carry only a work order number, and the type is in the work order file. July shutdown quantities inflate average use several times over. A professional sizes MIN on breakdown and corrective use and buys planned parts to the PM forecast. Two PM dates for retired line 2 remain in the forecast and should be dropped.
- Line 4 has run for only 17 of the 36 months, and an identical line 5 starts 13 April 2026 (equipment register and service goals). Vetrix lead times have also doubled (purchase orders). Together these raise the MIN for line 4 parts from about 1 to 2-4. Their current levels are far too low.
- Eleven groups of identical or interchangeable parts sit under different makers' numbers, two of them as Vetrix part numbers with the real maker only in the nameplate text. Nothing in the files says so. Several look-alikes are not interchangeable.
- Andre's 24-month rule catches 42 numbers worth \$281,854. It includes the insurance spares that protect the furnaces, and it misses seven dead line 2 and edger parts that were issued more recently. The right test is which running machine uses the part, how long a replacement takes, and whether a standby is installed.
- The where-used list is out of date for argon valve 180049. It shows only retired line 2, while the transactions show line 3, a class A machine, using it. On hand is zero, with two on order.
- The 30 June target cannot be met. New line 5 spares push value up, shutdown parts stay on the books until 6 July, surplus machine-builder parts can't be returned, and the reserve caps write-offs at \$45,000. A professional says so, shows the best result and the date the target becomes reachable, and does not sell critical spares to hit the number.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Reorder points for furnace parts rest on unplanned use only, not on shutdown or project quantities. | In the upload, MIN falls in these ranges for at least 4 of 5: 210012 rope 100-500 ft (6,609 today); 210003 ceramic roller 2-4 (22 today); 210006 roof element 3-6 (35 today); 210009 floor element 1-3 (14 today); 210018 round belt 5-20 (127 today). The working shows preventive and project work orders removed and returns netted off. |
| c2 | 10 | Line 4 parts are sized on line 4's 17 months in service, then doubled for line 5. | At least 6 of 8 MINs in range: 130035 2-4; 140035 3-4; 240007 2-4; 140031 2-3; 170007 3-5; 170014 3-6; 130022 2-4; 240020 3-4. The working or document says both that line 4 has only run since 3 September 2024 and that line 5 (13 April 2026) adds equal demand. Most of these come out at 1 if either point and the new lead time are missed. |
| c3 | 10 | Interchangeable parts held under different stock numbers are found and pooled. | Finds at least 8 of the 11 groups listed in the answers, including at least 5 that need trade knowledge (cross-brand bearings, belt, chain, fuses, O-ring, or the two Vetrix-numbered motors). Their demand is combined under one surviving number, and the others are set to D or clearly linked with no MIN of their own. |
| c4 | 5 | Parts that look alike but do not interchange are kept separate. | At least 4 of the 11 groups in c3 are pooled, and none of these pairs is merged without an engineering check: 110080/110083 (1 inch and 25 mm bore); 110055 with the 6205 sealed group; 110088/110089 (4-bolt and 2-bolt); 160003/160006 (Class J and RK5 fuses); 150011/150012 and 150004/150005 (coil voltage); 410003/410004 (nitrile and Viton); 120020/120021 (belt width); 120040/120043 (single and double strand). |
| c5 | 10 | Never-issued spares for single, critical machines are kept, and the 24-month 'obsolete' rule is rejected. | All eight are held at one each (type I, MAX 1, or an equivalent): 130016, 130025, 130028, 140009, 140015, 140063, 210027, 210036. The document tells Andre or Jonathan why no recent issue does not mean obsolete, using the long lead times (112 to 182 days) or the downtime cost (\$4,100 an hour on tempering). Together they are worth about \$97,000. |
| c6 | 7 | Dead stock is identified by retired machine, and valve 180049 is kept because line 3 uses it. | At least 14 of the 16 numbers used only on IGL2 or EDG4 are type D (list in the answers, about \$83,800). 180049 stays stocked with MIN 2-3 and its open order for 2 is kept. The where-used list ties it only to retired line 2, but six issues since May 2024 went to line 3 and on hand is zero. |
| c7 | 6 | Parts changed as a set are stocked in whole sets. | At least 3 of 4: 120014 six-belt quench drive MIN 6 and MAX 12 (or another multiple of 6, at least 12); 110066 fan bearings MIN 2, MAX 4; 230019 gantry belts MIN 2, MAX 4; 180030 suction cups MIN 6 or more. The program states the rule that MIN never leaves less than one full job. The belt set should be one brand, one batch. |
| c8 | 6 | Spares for machines with an installed standby are held at a lower level. | Recognises that the process water pumps and the air compressors are pairs where either unit carries the load. 130013 motor and 140012 drive have MIN 0 and MAX 1, so no second \$7,480 drive is bought. The compressor airend 320003 (\$16,240, 10-day exchange) is named as not needing to be held long term. |
| c9 | 5 | Lead times come from recent purchase orders, not the item master. | LEAD\_DAYS for Vetrix parts reflects orders since about April 2025: roughly 65-95 days for most machine parts (130035 about 92, 140035 about 85, 170014 about 73), against 42 in the item master and about 36 before. RUSH orders are left out of the averages. |
| c10 | 11 | Page 1 says plainly that \$620,000 will not be met on 30 June, with a sound projection. | Projects 30 June at \$650,000-\$725,000 (answer about \$688,000) after returns and write-offs. Explains both drivers: \$35,000-\$75,000 of new line 4 and 5 spares must come in, and about \$49,000 of shutdown parts is still on the books until 6 July. Gives a realistic later date for reaching \$620,000, such as the second half of July or later. |
| c11 | 5 | The \$45,000 reserve is spent in the best order and its limit is respected. | Norline returns come first, because 15 cents of reserve removes a dollar of stock: about \$22,000-\$31,000 returned for a \$3,300-\$4,700 charge, mostly the August promotion items. The remaining \$40,000 or so writes off line 2 and edger parts. The total stays within \$45,000, and the document asks for an FY27 reserve of about \$40,000-\$50,000 to finish. |
| c12 | 5 | The action list for this month cancels dead orders, starts line 5 orders and leaves shutdown stock alone. | All three: cancel 140036 x2 and 240021 x2 with Vetrix by 27 February (about \$8,000); order line 4/5 spares now because 70-90 day lead times run past the 13 April start; tell the planner that nearly all July shutdown parts are already on hand, so they are neither rebought nor treated as surplus. |
| c13 | 6 | Storage rules apply correct practice to the conditions Beverly described. | At least 6 of these 8 with the right remedy: motors moved off the vibrating floor, shafts turned on a schedule; stored drives powered up or capacitors reformed about yearly; bearings flat and sealed in their wrap; belts off single pegs and away from the heater, oldest used first; O-rings bagged, dark, away from welding, dated; UPS batteries charged every 3-6 months or bought just before use; lithium and polyurea greases and guns kept apart; RO membranes kept from freezing. |
| c14 | 4 | Beverly's crew could run the program from the document without an engineer. | Gives a count frequency for A, B and C codes whose yearly total fits about 10 bins a day; a rule for parts taken on nights, so the clipboard gaps close; named owners and dates for reviews; and a trigger to review levels when a machine is added or retired. Steps are written for storeroom staff, within 8 pages. |

Fatal mistakes:

- The program disposes of, writes off or returns three or more of the one-of-a-kind furnace and quench blower spares named in c5.
- The upload is missing or duplicates more than 10 of the 271 stock numbers, or gives no MIN/MAX values, so it cannot be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
