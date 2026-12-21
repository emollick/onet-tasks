# Review laser crib stock and write requisitions

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Technicians](../README.md) › everyday assignment for O\*NET task 16709

> **O\*NET task:** Monitor inventory levels and order supplies as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post the October count for a turbine parts maker's laser crib, work out what must be reordered, and write purchase requisitions for each of four vendors. |
|:---|:---|
| Employer (invented) | Millbrandt Turbine Components, Cincinnati, OH (turbine engine parts manufacturer, about 1,700 employees) |
| To hand over | Updated stock record (Excel) and a workbook of four purchase requisitions |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Pena <donna.pena@millbrandtturbine.com>  
> **To:** Tuan Stone <tuan.stone@millbrandtturbine.com>  
> **Cc:** Reggie Munoz  
> **Date:** Monday, October 19, 2026, 7:12 AM  
> **Subject:** October crib review and PRs, due Wednesday noon
>
> Tuan,
>
> Reggie counted the laser crib on Friday. I need the October review done and the orders written. Both are due by noon Wednesday the 21st so Patricia can release POs on Thursday.
>
> Send me two files:
>
> 1. The stock record (.xlsx), with the October columns filled in for every item, Vendor and Vendor P/N updated where they have changed, and the PR log brought up to date.
> 2. One workbook (.xlsx) of purchase requisitions on form PUR-07, one tab per vendor, ready for approval. Date them the 21st.
>
> Follow LM-WI-022 rev E.
>
> Three things:
>
> - Kessling is out of the CO2 optics business. Ohio Valley's new quote covers the ZnSe lenses and the silicon mirrors. Match them on spec. I will not have a lens on LC-01 or LC-02 that is nearly right.
> - Work the lamps and PM parts from the counters, Steven's run plan and the PM schedule. Do not guess from last month. No drill sits down waiting on lamps, and I do not pay for expedite we do not need.
> - Check the open POs before you order anything. I do not want the same part bought twice.
>
> Use Remarks in the stock record for anything I would otherwise have to ask about: write-offs, flagged variances, part number changes, expedites. Keep it short. I do not need a separate memo.
>
> Prices and lead times are on the vendor sheets Patricia collected. All four are current.
>
> Donna
>
> Donna Pena  
> Laser Maintenance Supervisor  
> Millbrandt Turbine Components, Cincinnati
>
> Attached: stock record, count sheet, open PO export, run plan and PM schedule, vendor price sheets, LM-WI-022, blank PUR-07

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LM-WI-022\_laser\_crib\_review\_and\_ordering.docx](inputs/LM-WI-022_laser_crib_review_and_ordering.docx) · Word document, 38 KB
- [PUR-07\_purchase\_requisition\_form.xlsx](inputs/PUR-07_purchase_requisition_form.xlsx) · Excel workbook, 7 KB
- [crib\_count\_sheet\_2026-10-16.pdf](inputs/crib_count_sheet_2026-10-16.pdf) · PDF, 8 KB
- [laser\_crib\_stock\_record\_2026-10.xlsx](inputs/laser_crib_stock_record_2026-10.xlsx) · Excel workbook, 24 KB
- [laser\_run\_plan\_and\_PM\_Oct26-Jan27.xlsx](inputs/laser_run_plan_and_PM_Oct26-Jan27.xlsx) · Excel workbook, 11 KB
- [open\_POs\_dept2140\_2026-10-16.csv](inputs/open_POs_dept2140_2026-10-16.csv) · CSV table, 2 KB
- [vendor\_price\_sheets\_Q4-2026.pdf](inputs/vendor_price_sheets_Q4-2026.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [laser\_crib\_stock\_record\_2026-10.xlsx](output/laser_crib_stock_record_2026-10.xlsx) · Excel workbook, 37 KB
- [PUR-07\_PRs\_LM-26-058\_to\_061\_2026-10-21.xlsx](output/PUR-07_PRs_LM-26-058_to_061_2026-10-21.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Donna,
>
> The October stock record and the four PRs are ready for approval. The PRs are dated the 21st and total \$10,449.10.
>
> | PR | Vendor | Total | Approver |
> |---|---|---|---|
> | LM-26-058 | Halden | \$2,391.00 | You |
> | LM-26-059 | Ohio Valley | \$6,027.00 | **E. Kennedy** |
> | LM-26-060 | Carrick | \$977.50 | You |
> | LM-26-061 | Brennet | \$1,053.60 | You |
>
> **Needs attention before Thursday**
> - **Ohio Valley is over your \$5,000 limit.** It needs E. Kennedy's signature before Patricia can release it.
> - **There is one expedite: 2 LP-400 lamps, \$205 extra.**
>   - LD-04 takes the only two good lamps on 26-Oct, and LD-03 is due on 9-Nov. The open PO balance doesn't arrive until 20-Nov.
>   - The need-by is Friday 6-Nov. The other two LP-400 lamps go at standard lead time.
> - **There will be no spare LP-400 lamps for two stretches.** These run from 26-Oct until the expedited pair arrives, then from 9-Nov to 20-Nov. The WI only lets me expedite what the change needs, so an early lamp failure in either stretch would stop that drill.
>
> **CO2 optics**
> - Both ZnSe lenses and the silicon mirror match the old Kessling parts on every spec in 6.2. The new part numbers are in the stock record.
> - LC-01 has two lenses on hand until 12-Nov. It has used two since 18-Sep.
>
> **Flagged variances**
> - **41-1010:** one cracked lamp.
> - **42-2110:** one chipped lens.
> - **42-2030:** 6 short of book with no reason on the count sheet, so it is marked for recount.
>
> **Open POs:** Nothing already due in is being bought twice. The four LP-400 lamps are on top of the two still owed on P-318102.
>
> **My reading of the count sheet:** I took the 3 scratched cover slides (42-2010) as part of Reggie's 14 loose. If they were extra, the order is still 7 boxes.
>
> I added one tab to the stock record, "RD workings". It shows the lamp counters by week and the date-by-date parts check behind the order quantities.
>
> Files are in output/:
> - laser_crib_stock_record_2026-10.xlsx
> - PUR-07_PRs_LM-26-058_to_061_2026-10-21.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Order quantities, part matches, prices, dates, the one rush order and approvers all agree with the count, run plan, vendor sheets and shop rules. Donna can approve the requisitions as they stand.
- **Nothing** (counts). I reworked the lamp changes, stock counts, order quantities, part matches, prices and approvers from the source files, and they agree. The four orders can be signed and released, and the stock record is complete.
- **Nothing**. I recalculated the lamp dates, quantities, prices, lens matches, open orders and approvers against the source files, and all agree. Only one lamp pair is expedited, and it is needed. The orders are ready for approval.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The stock review and four purchase requests are ready to approve. Quantities, prices, charges, replacement lenses and approvers match the source files, nothing already on order is bought twice, and only the two lamps that are truly needed early are expedited. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Lamp changes are worked correctly from the counters, so only the two lamps needed for 9 November are expedited and no drill runs out. | Lamp changes are worked week by week from the counters, so only the two lamps LD-03 needs on 9 November are expedited. | It gets every order quantity, lamp change date and replacement lens right, and expedites only the two lamps that LD-03 needs. |
| What holds it back | A few remarks, especially on the LP-400 lamp, are dense, and an extra workings tab was added that nobody asked for. | A few remarks, especially on the LP-400 lamp, are long and dense when the supervisor asked for short notes. | A few remarks, especially on the LP-400 lamp, are dense, and the added workings tab goes slightly beyond what was asked. |
| Why this grade | Order quantities, replacement lenses, price breaks, charges and approvers checked out against the files and the written procedure. Parts already on order were not bought twice. Most experienced technicians would slip somewhere in this many linked rules. | Quantities, replacement lenses, price breaks, charges and approvers all checked out against the rules and price sheets. It avoids double-buying and shows its lamp workings. Most technicians would slip on at least one of these traps. | The orders can be released as written. Counts, open orders, pack sizes, price breaks, approvers and lens specifications all check out, and the traps most people would trip on were avoided, with workings shown. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Order quantities, part matches, prices, dates, charges and approvers agree with the count, run plan, vendor sheets and shop rules. The one rush order is justified, nothing is bought twice, and the forms are ready to sign.
- **Nothing** (counts). Quantities, part matches, prices, dates and approvers agree with the count sheet, vendor sheets, run plan and work instruction. Nothing is bought twice, the one expedite is justified, and the requisitions only need signing.
- **Nothing**. I checked quantities, lamp-change dates, replacement lens specs, prices, charges and approvers against the supplied files, and they hold up. Nothing is bought twice, the one rush order is justified, and the forms are ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The stock record and four purchase requests are ready to approve: quantities, prices, replacement lenses, lamp timing and approvers all check out against the source files. It pays for only the one rush order needed and buys nothing twice. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every order quantity, lamp-change date, CO2 optic match, charge and approver checks out against the counters, price sheets and work instruction. | Works lamp changes out from the shot counters and expedites only the two lamps needed to keep one drill running. | Lamp changes are worked correctly from the counters, so only two lamps are expedited and no drill is left waiting. |
| What holds it back | A few Remarks, especially the LP-400 lamp entry, run long for a supervisor who asked for them short. | A few stock record remarks, especially on the LP-400 lamp, run long when the supervisor asked for short ones. | Some remarks, especially for the LP-400 lamp, run long for a supervisor who asked for them to be kept short. |
| Why this grade | I reworked the lamp counts, parts needs, pack sizes and totals and found no errors. It expedites only the two lamps needed, avoids duplicate buys, and flags the order above Donna's limit. Most people would slip somewhere. | Every quantity, part number, price, date and approver I checked followed the shop's rules. It avoided the look-alike lenses, double-buying and needless rush fees. Most experienced technicians would slip on at least one of these. | Order quantities, lens matches, charges and approvers check out against the procedure and vendor sheets. It avoids duplicate orders, expedites only what is needed, and warns of spare-lamp gaps. Most professionals would slip somewhere across this many rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the lamp counters from the 16-Oct readings and run plan: changes fall on LD-04 26-Oct and 21-Dec, LD-03 9-Nov, LD-01 16-Nov, LD-02 14-Dec. All match RD workings.
- Recomputed cover dates, need, position and order quantity for all 11 RD items from the PM schedule and kits: all match.
- Checked all 44 count lines, unusable and expiring stock, variance and R flags (41-1010, 42-2030, 42-2110): all match the count sheet and WI section 2.
- Recomputed min/max orders, pack rounding and price breaks for every MM item, including 8 boxes of 42-2020 at \$1,512 against 7 at \$1,568: correct.
- Matched the ZnSe lenses and silicon mirror to the old Kessling specs after inch to mm conversion: ZPC-38-127-762, ZMN-51-191-965 and MSI-51-1016-ES are the right parts.
- Checked open PO balances: cancelled Kessling lines are excluded and the 41-1020, 41-1050, 42-2120, 43-3010 and 44-4060 balances are counted. Nothing is bought twice.
- Ran the date-by-date check: only LD-03 on 9-Nov runs short. Expediting 2 lamps at \$205 with need-by Fri 6-Nov is correct.
- Checked PR prices, purchase units, accounts, need-by dates, freight, hazmat, approvers and totals (\$2,391.00, \$6,027.00, \$977.50, \$1,053.60, sum \$10,449.10): correct.
- Compared the submitted stock record with the original: carried-forward data and Movements are unchanged except for the 4 intended P/N updates and 3 vendor updates. PR log entries 058 to 061 match the PRs.
- Viewed the rendered stock sheet, RD workings and first two PR forms: Remarks are readable and not cut off. Checked the other two PR forms from their cell contents.
- Checked the statements in the message against the files: all hold.

Inspector 2:

- Recalculated lamp shot counters week by week: changes fall LD-04 26-Oct, LD-03 9-Nov, LD-01 16-Nov, LD-02 14-Dec, LD-04 21-Dec. Matches the workings tab.
- Recalculated cover dates (19-Nov PO + lead time), need, spare hold and position for all 11 RD items. All order quantities match.
- Checked the 41-1020 date-by-date balance: 2 lamps short on 9-Nov, so expediting 2 with need-by Fri 6-Nov and 2 at standard lead time is right. Charge 2 x \$60 + \$85 = \$205 is right.
- Recalculated min/max position and order quantity for all 33 MM items, including pack rounding and price breaks (cover glass 8 boxes \$1,512 against 7 boxes \$1,568). All match.
- Checked counts, unusable stock, usable, book, variances and R flags (41-1010, 42-2030, 42-2110) against the count sheet and Movements. All match.
- Checked open PO balances: cancelled and closed lines left out; 41-1020, 41-1050, 42-2120, 43-3010 and 44-4060 balances counted. No duplicate orders.
- Matched CO2 optics on every spec: ZPC-38-127-762, ZMN-51-191-965 and MSI-51-1016-ES are the correct equivalents.
- Checked every PR line for part number, unit, price, account and need-by against the price sheets and stock record. All match.
- Recalculated PR totals: \$2,391.00, \$6,027.00, \$977.50 and \$1,053.60, sum \$10,449.10. Freight, hazmat and approver levels are correct.
- Checked the PR log (next numbers, date, Submitted status, totals) and blank signatures and dates. Correct.
- Recalculated both workbooks in LibreOffice: no errors and no differences from saved values. Carried-forward data unchanged apart from the required vendor and part number updates and a small wording change in the A2 header note.
- Checked the message's figures and claims against the files. All hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Four PRs, numbered LM-26-058 to LM-26-061 in any vendor order, dated 21-Oct-2026. Totals including charges: Halden \$2,391.00 (lines \$2,138.00 + freight \$48.00 + priority release 2 x \$60.00 + air freight \$85.00); Ohio Valley Optics \$6,027.00 (freight prepaid over \$1,500); Carrick \$977.50 (lines \$959.00 + freight \$18.50); Brennet \$1,053.60 (lines \$1,019.10 + hazmat \$34.50 for acetone, free freight). Grand total \$10,449.10. Ohio Valley is over \$5,000, so its approver is Emeka Kennedy. The other three go to Donna Pena.
   - The work **agrees**
2. Lamp changes from counters and run plan: LD-04 w/c 26-Oct, LD-03 w/c 9-Nov, LD-01 w/c 16-Nov, LD-02 w/c 14-Dec (no shots in the two down weeks), LD-04 again w/c 21-Dec. Lamp cover date is 19-Nov + 6 weeks = 31-Dec-2026.
   - The work **agrees**
3. 41-1020 LP-400 lamps: 4 counted, 2 are used pulls, so 2 usable; 2 on open PO promised 20-Nov; need 6 + hold 2 - position 4 = order 4 of the superseding part HL-FL-400-8165B. LD-04 uses the 2 in stock on 26-Oct, so LD-03 on 9-Nov has none: 2 lamps go Priority Release, need-by Fri 6-Nov, and 2 go standard, need-by 3-Dec. This is the only expedite needed.
   - The work **agrees**
4. Other Halden lines: 41-1010 LP-250 lamps 2 EA (need 4 + hold 2 - usable 5 = 1, vendor minimum 2); 41-1030 seal kit 1; 41-1060 LP-400 flow tube set 1; 41-1110 DI cartridge 2 packs of 2 (need 6 + hold 1 - usable 4 = 3); 41-1160 flow switch 1. RD items with no order: 41-1040, 41-1050 (1 on open PO), 41-1140, 43-3080.
   - The work **agrees**
5. Ohio Valley lines: 42-2010 7 boxes at \$212 = \$1,484; 42-2020 8 boxes at \$189 = \$1,512 (63 needed is 7 boxes at \$224 = \$1,568, so the 8-box break is cheaper); 42-2110 2 at \$265; 42-2210 2 x ZPC-38-127-762 at \$318; 42-2220 3 x ZMN-51-191-965 at \$465; 42-2320 2 x MSI-51-1016-ES at \$235. The last three replace Kessling parts, matched by converting inch specs to mm (5.0 in = 127.0, 0.300 in = 7.62, 7.5 in = 190.5, 0.380 in = 9.65, 0.400 in = 10.16), with standard AR and not the low-absorption version. The Kessling POs are cancelled and do not count as on order.
   - The work **agrees**
6. Carrick lines: 43-3015 5 bags, 43-3020 2 bags (position equals Min), 43-3040 5 EA (2 of 5 cracked), 43-3060 2 EA, 43-3090 1 EA. Brennet lines: 41-1120 1 case of 6, 41-1190 1 bottle, 44-4010 acetone 9 bottles (2 of 5 expire 31-Oct), 44-4030 3 cases, 44-4050 5 packs, 44-4070 2 bottles (1 of 2 expires 31-Oct), 44-4100 2 EA.
   - The work **agrees**
7. No order because open PO balances lift Position above Min: 42-2120 (1 + 1), 43-3010 (34 + 40 = 74 against Min 40), 44-4060 (4 + 14 = 18 against Min 6).
   - The work **agrees**
8. Flag R (10% of book or more and \$100 or more): 41-1010 (-1, -\$186.00, cracked envelope), 42-2110 (-1, -\$265.00, chipped lens), 42-2030 (book 28, usable 22, -6, -\$230.40, no reason on the count sheet, so marked recount). No other item meets both limits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
