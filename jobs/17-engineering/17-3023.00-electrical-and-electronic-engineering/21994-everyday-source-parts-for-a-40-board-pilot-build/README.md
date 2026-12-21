# Source parts for a 40-board pilot build

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21994

> **O\*NET task:** Research equipment or component needs, sources, competitive prices, delivery times, or ongoing operational costs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare three distributors' prices, stock and lead times for a circuit-board parts list, then prepare a sourced parts list and purchase requisitions for a 40-unit pilot build. |
|:---|:---|
| Employer (invented) | Stourbridge Signal Company, Scranton, PA |
| To hand over | Excel workbook: sourced BOM and three purchase requisitions |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Stone <wstone@stourbridgesignal.com>  
> **To:** Logan Hernandez <lhernandez@stourbridgesignal.com>  
> **Date:** Wednesday, January 21, 2026, 10:52 AM  
> **Subject:** FW: XLD-4 pilot parts
>
> Logan, between meetings so quick. Patrick's pilot is yours to source. Emma pulled price and availability from our three distributors yesterday and Terry ran the crib list. Everything's attached. Follow WI-014.
>
> I need one Excel workbook: the sourced BOM on the first sheet, then a filled-in PUR-208 for each distributor on its own tab. Put the total, cost per board and anything Patrick has to know at the top of the BOM sheet, short. He'll read that and nothing else.
>
> Friday noon please. Emma releases POs Monday the 26th.
>
> Winona
>
> ---
>
> **From:** Patrick Hill  
> **Sent:** Wednesday, January 21, 2026, 9:37 AM  
> **To:** Winona Stone  
> **Cc:** Emma Taylor; Bonnie Perez  
> **Subject:** XLD-4 pilot parts
>
> Winona,
>
> Rev C of the lamp driver (8140-0226) is released and we're building 40 for the Carbondale crossing trial. SMT line is booked for Wednesday, Feb 18, so I need everything on the dock by Friday, Feb 13 to kit it. Bare boards are already on order.
>
> What I need back:
>
> - what we buy, from whom, at what price, and when it lands
> - anything that won't make the 13th, and what that does to the build
> - any part with a factory lead time over 20 weeks, or going away. Bonnie has the 300-piece production release penciled in for July and I don't want to find out in June.
>
> Bonnie has \$3,500 in the pilot budget for purchased parts, freight included, not counting the bare boards. Tell me if we're over. Charge number is 26-1107.
>
> Thanks,  
> Patrick
>
> **Attachments:** 8140-0226_RevC_BOM.xlsx, Harbeck_BOMtool_export_20260120.xlsx, Lehigh_Quote_LQ-60417.pdf, Norvane_PA_8140-0226_20260120.csv, EngLab_crib_onhand_20260120.csv, ENG-WI-014_RevF_Sourcing.docx, PUR-208_requisition_form.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [8140-0226\_RevC\_BOM.xlsx](inputs/8140-0226_RevC_BOM.xlsx) · Excel workbook, 11 KB
- [ENG-WI-014\_RevF\_Sourcing.docx](inputs/ENG-WI-014_RevF_Sourcing.docx) · Word document, 38 KB
- [EngLab\_crib\_onhand\_20260120.csv](inputs/EngLab_crib_onhand_20260120.csv) · CSV table, 4 KB
- [Harbeck\_BOMtool\_export\_20260120.xlsx](inputs/Harbeck_BOMtool_export_20260120.xlsx) · Excel workbook, 16 KB
- [Lehigh\_Quote\_LQ-60417.pdf](inputs/Lehigh_Quote_LQ-60417.pdf) · PDF, 12 KB
- [Norvane\_PA\_8140-0226\_20260120.csv](inputs/Norvane_PA_8140-0226_20260120.csv) · CSV table, 22 KB
- [PUR-208\_requisition\_form.xlsx](inputs/PUR-208_requisition_form.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [8140-0226\_RevC\_Sourced\_BOM\_XLD-4\_Pilot.xlsx](output/8140-0226_RevC_Sourced_BOM_XLD-4_Pilot.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Winona,
>
> The XLD-4 pilot workbook is ready: the sourced BOM is on the first sheet with Patrick's summary at the top, then one PUR-208 tab per distributor.
>
> **Cost:** \$3,209.76 with tariff and freight, or \$80.24 a board. That is \$290.24 under Bonnie's \$3,500.
>
> | Distributor | Total | Lands |
> |---|---|---|
> | Harbeck | \$1,381.53 | Jan 29 |
> | Lehigh | \$919.31 | Jan 28 (K1 relay Mar 2) |
> | Norvane | \$908.92 | Feb 2 |
>
> **What Patrick needs to know**
> - **The K1 relay misses Feb 13.** Nobody has stock, and Lehigh is earliest at Mar 2. The relay is through-hole, so all 40 boards can still run SMT on Feb 18. Only 12 can be finished from crib stock; the other 28 wait.
> - **July release:**
>   - The Q1 FET is NRND with a 30-week lead and no approved alternate.
>   - The L2 choke is 26 weeks and also has no alternate.
>   - C1/C2 are 22 weeks.
>   - R1 is 24 weeks, but the approved Bourns alternate we're buying is 14.
>   - I also flagged U7-U10 and K1. They are only 18 weeks, but stock is nearly gone.
>
> **For Emma**
> - **Place the U7-U10 switches first.** We need 162 and there are only 206 in stock across all three distributors. The line is split, 110 from Norvane and 52 from Harbeck.
> - **Lehigh's two substitutes are not used.** One is the wrong version of the U7-U10 switch, and the other is a different package for U11.
>
> **For you**
> - Eight more K1 relays are in the crib but allocated to other jobs. If you can free them, Patrick could finish 20 boards instead of 12.
> - Please have Terry allocate the crib draws to 26-1107 so they don't get used elsewhere.
>
> **What I assumed**
> - Prices and stock are from Jan 20, and dock dates assume POs go out Monday the 26th.
> - I added Norvane's listed tariff to its prices the same way as Harbeck's.
> - The requisitions show L. Hernandez as requester, dated Jan 23.
> - Lehigh's quote gives no part numbers of its own, so that column shows the quote line number.
> - The July quantities use WI-014 attrition on 300 boards. Those buys would go through Materials.
>
> Files are in /work/output:
> - 8140-0226_RevC_Sourced_BOM_XLD-4_Pilot.xlsx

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

- **Nothing**. Quantities, prices, supplier choices and delivery dates match the quotes and the company's sourcing rules. The late relay, the budget position and the July supply risks are stated at the top, and the order forms are ready to release.
- **Nothing** (counts). Prices, quantities, suppliers and dates agree with the quotes and company rules. The late relay, budget position and long-lead parts are stated clearly at the top, and the three order forms are ready for purchasing.
- **Nothing**. Quantities, supplier choices, prices, freight and delivery dates match the supplier quotes and house rules. The late relay, the budget position and the parts at risk for July are stated at the top, and the order forms are complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is sound and ready to use. Quantities, suppliers, prices, delivery dates and the \$3,209.76 total all check out against the quotes and sourcing rules. The one late part and the July supply risks are stated clearly at the top.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It applies every sourcing rule correctly across 64 lines and tells Patrick plainly that the late relay limits him to 12 finished boards. | Every line is sourced by the house rules, with stock traps, tariffs, price breaks and the one necessary split all handled correctly. | Every line is awarded by the work instruction, and the late relay and its effect on the build sit at the top in plain words. |
| What holds it back | The top block runs to about 20 dense rows, longer than the short note requested, and the main table's print is very small. | The summary Patrick reads runs to about twenty dense rows, longer than the short note Winona asked for. | The top block runs to about twenty rows with small, dense text, longer than the short summary Patrick was promised. |
| Why this grade | Prices, quantities, old or held stock, the split order and delivery dates all check out against the source files. The purchase forms are ready to release, and the July supply risks come with useful actions. Most professionals would slip somewhere. | The total, late relay, 12-board limit and long-lead parts are right and stated up front. The order forms match the parts list and are ready for purchasing. Most professionals would slip on at least one sourcing trap. | Prices, stock limits, expired crib lots and the split order check out against the source files. It tells Patrick only 12 boards can finish on time, that he is under budget, and which parts threaten July. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, prices, supplier choices and delivery dates match the distributor files and the company's sourcing rules. The late relay, budget and long-lead parts are stated at the top, and the three purchase forms are ready to release.
- **Nothing** (counts). Quantities, supplier choices, prices, delivery dates and totals match the quotes and the company's buying rules. The late relay, the tight switch supply and the July risks are stated at the top, and the order forms are complete.
- **Nothing**. I rechecked the supplier choices, quantities and prices against the quotes and they hold. The late relay, the tight switch supply and the July risks are stated at the top, and the order forms are complete.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The parts list and three order forms are ready to use: quantities, prices, suppliers and delivery dates all match the source files. The summary clearly flags the one late relay, the \$290 budget margin and the parts at risk for July. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every line is sourced by the shop's own rules, including crib exclusions, tariffs, price breaks and the split buy, and the totals tie to the requisitions. | Applies every sourcing rule correctly line by line, catching expired crib lots, wrong substitutes, the needed split and the late relay. | It applies every sourcing rule correctly across 64 lines, including the cheapest split of the scarce switches and rejection of the wrong substitutes. |
| What holds it back | The summary for Patrick runs over twenty rows of small text, longer than the short note he was promised. | The top summary runs to about twenty rows of small text, longer than the short note Patrick was meant to get. | The summary Patrick reads runs to about twenty dense rows, longer than the short note Winona asked for. |
| Why this grade | The costs, dates and supplier choices hold up, and the late relay and the risky July parts are clearly flagged. Purchasing could place the orders from it as is. Most professionals would slip on at least one rule. | Totals, awards and dates hold up against the supplier files, and the order forms are ready to release. It warns clearly about the late relay and July risks. Most professionals would slip on at least one trap. | Costs, dates and purchase forms agree and follow the company's rules. It explains the late relay's effect on the build and gives practical July warnings. Most professionals would slip on at least one of the many traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all build quantities from the Rev C BOM and the WI-014 attrition classes: every line matches
- Recomputed usable crib stock (allocations, QA HOLD, date codes over 5 years): every draw and buy quantity matches
- Repriced every bought line at all three distributors with price breaks, minimums, multiples, tariff and alternates: all line totals match to the cent
- Checked each award against stock and the 2/13 need date: every award is the lowest-cost source that can land the full quantity
- Checked the U7-U10 split: 110 Norvane plus 52 Harbeck at \$262.02 is the cheapest split, and no one distributor can cover 162
- Checked K1: Lehigh is earliest at 3/2, 12 free in crib, so 12 boards can be finished and 28 wait; freeing 8 more gives 20
- Recomputed dock dates from a 1/26 PO using WI-014 transit days: 1/28, 1/29, 2/2, 3/2, 3/10 and 4/24 are all right
- Recomputed totals and freight: Harbeck \$1,381.53, Lehigh \$919.31, Norvane \$908.92, total \$3,209.76, \$80.24 per board, \$290.24 under budget
- Scanned for factory leads over 20 weeks and NRND parts: only Q1, L2, C1/C2 and R1 qualify, and all are flagged
- Checked July quantities, stock left after this buy and lead-time dates: all correct
- Compared the three PUR-208 tabs with the blank form and the sourced BOM: template intact, and accounts, supplier part numbers, quantities, prices, tariffs and remarks agree
- Viewed all page images: readable, and the green and grey coding matches the awards and late lines
- Checked message.md against the workbook and inputs: its figures and claims agree

Inspector 2:

- Rebuilt all 64 BOM lines in code from the raw BOM, crib list, Harbeck export, Norvane CSV and Lehigh PDF: build quantities with A/B/C attrition, crib draws and buy quantities all match the submission.
- Crib exclusions (24LC256 date code 1928, 27 pF 1822, 220 uF 1911, green LED lot on QA HOLD) and the subtraction of allocated stock are applied correctly.
- Recomputed the best line total at each distributor, with minimums, multiples, higher price breaks and tariff: every comparison figure and award matches WI-014.
- U7-U10 split: 110 from Norvane at \$1.558 plus 52 from Harbeck at \$1.743 = \$262.02, confirmed cheapest; no distributor can cover 162 alone by 2/13.
- Totals: parts \$3,168.81 + freight \$40.95 = \$3,209.76, or \$80.24 a board and \$290.24 under budget; my independent total agrees.
- Dock dates: Harbeck 1/29, Lehigh 1/28, Norvane 2/2 and K1 from Lehigh 3/2 are right for release on 1/26 plus next-business-day shipping and transit; weekdays are correct.
- K1: 12 free in the crib, 29 to buy, no distributor stock, Lehigh earliest, 12 boards finishable and 28 waiting, 8 more allocated: all confirmed.
- July table: the parts over 20 weeks or NRND (Q1, L2, C1/C2, R1) are complete; ship dates, 300-board quantities, remaining stock and order-by dates recalculated and agree.
- PUR-208 tabs: every supplier part number (Lehigh quote line number), Mfr P/N, unit price, extension, tariff, account number, freight and total checked against the sources with no differences.
- BOM sheet text (part numbers, reference designators, descriptions, quantities, ATTR) compared by code with the released Rev C BOM: no differences.
- Viewed all five page images: no cut-off, overlapping or unreadable content that affects use.
- Claims in message.md checked against the workbook and inputs: all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total purchased parts about \$3,209.76 including freight (\$3,168.81 lines with tariff + \$40.95 freight), \$80.24 per board over 40 boards; about \$290 under the \$3,500 budget. Follows from build quantity with attrition, less usable crib stock, at the lowest landed line total that makes 2/13.
   - The work **agrees**
2. Requisition totals: Harbeck \$1,368.58 + \$12.95 freight = \$1,381.53 (27 lines incl. TPS1H100B split); Lehigh \$919.31, freight free = \$919.31 (9 lines incl. relay); Norvane \$880.92 + \$28.00 = \$908.92 (16 lines incl. TPS1H100B split).
   - The work **agrees**
3. Only late part: relay K1, Omron G5V-2-H1-DC5. Need 41, crib has 12 free (20 less 8 allocated), buy 29. Earliest is Lehigh, ships 2/27, docks Mon 3/2, \$98.34 (Harbeck docks 3/10, Norvane ships 4/20). 12 boards can be completed meanwhile; it is through-hole, so the 2/18 SMT run can go ahead and the other 28 get relays afterward.
   - The work **agrees**
4. TPS1H100BQPWPRQ1: need 168, 6 free in crib, buy 162. No distributor has enough (Harbeck 96, Norvane 110). Cheapest split is Norvane 110 at \$1.558 = \$171.38 plus Harbeck 52 at \$1.743 = \$90.64, total \$262.02. Lehigh's version A substitute is not acceptable: BOM requires version B for the analog current-sense output.
   - The work **agrees**
5. INA240A1DR: buy 42 at Harbeck, \$2.27 = \$95.34. Norvane has only 20, Lehigh none; Lehigh's INA240A1PWR substitute is TSSOP-8 and will not fit the SOIC-8 footprint. ACT45B-510-2P-TL003 is in stock only at Norvane, 42 for \$85.05 with tariff.
   - The work **agrees**
6. Fully covered from crib, nothing to buy: lines 3, 14, 19, 22, 46, 52, 54, 57, 62. Crib lots not usable: 24LC256 (date code 1928), EEE-FK1H221P (1911), C0603C270J5GACTU (1822), green LED lot on QA HOLD; STM32G431 is fully allocated.
   - The work **agrees**
7. Factory lead over 20 weeks for the July release: SUD50P06-15-GE3 30 wk and also NRND (needs a replacement), ACT45B-510-2P-TL003 26 wk, WSL2512R0050FEA 24 wk (approved Bourns alternate is 14 wk), EEE-FK1H221P 22 wk.
   - The work **agrees**
8. Dock dates for in-stock lines with PO release 1/26 and shipment 1/27: Lehigh 1/28, Harbeck 1/29, Norvane 2/2, all ahead of 2/13. Approved alternates win on cost at SMCJ24A-E3/57T, SM712.TCT, CC0603KRX7R9BB104 and CRA2512-FZ-R005ELF.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
