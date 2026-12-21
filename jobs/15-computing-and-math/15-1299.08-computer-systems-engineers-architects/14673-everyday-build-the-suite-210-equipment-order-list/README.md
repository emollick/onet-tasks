# Build the Suite 210 equipment order list

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14673

> **O\*NET task:** Identify system data, hardware, or software components required to meet user needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what hardware and software a survey firm must buy or reuse to equip its new office suite, with quantities, prices and sizing numbers. |
|:---|:---|
| Employer (invented) | Meadow Point Hydrographic, Seattle, WA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara McCoy <barbara.mccoy@meadowpointhydro.com>  
> **To:** Emeka Flores <emeka.flores@meadowpointhydro.com>  
> **Date:** Monday, November 9, 2026, 9:14 AM  
> **Subject:** Suite 210 order list
>
> Hey Emeka,
>
> We're on for moving processing, charting and John's shop next door into 210 on January 4. Charlotte went around and wrote down what everybody needs over there. Can you turn that into the actual list of what we have to buy?
>
> One Excel workbook is fine. What I'm after:
>
> - The order list, with part number, quantity, price and what each thing is for. Hardware all comes from Rachel Espinoza at Harbor Island, off her price sheet. The BathyBench seats go to Halden, so keep those as their own order. I'd like to just forward each one.
> - What we're reusing, and where it goes. Use up what we have before buying new.
> - Your numbers for the storage, the switch ports and the battery backup. Richard always asks why we need the big one, and I'd like to have the answer.
>
> Richard okayed \$90,000 for the two orders together, before tax. If it comes in over that, tell me what's driving it.
>
> Everything should be here by December 11 so you have a week with it before the holidays. I want to send the orders Friday, so get it to me Thursday if you can.
>
> Attached: Charlotte's notes, Randy Hart's cabling plan, your equipment list (the house rules are on the last tab), Luz's data sizes, Rachel's price sheet, and the BathyBench 6 requirements.
>
> Cabling, rack and electrical are already paid for, so leave those out.
>
> Thanks!  
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BathyBench\_6\_system\_requirements.pdf](inputs/BathyBench_6_system_requirements.pdf) · PDF, 5 KB
- [HarborIsland\_price\_sheet\_Q-26-11847.xlsx](inputs/HarborIsland_price_sheet_Q-26-11847.xlsx) · Excel workbook, 11 KB
- [Interbay\_4471\_Suite\_210\_cabling.pdf](inputs/Interbay_4471_Suite_210_cabling.pdf) · PDF, 8 KB
- [MPH\_equipment\_and\_licenses.xlsx](inputs/MPH_equipment_and_licenses.xlsx) · Excel workbook, 12 KB
- [Suite\_210\_needs.docx](inputs/Suite_210_needs.docx) · Word document, 38 KB
- [Survey\_data\_volumes\_2026-27.xlsx](inputs/Survey_data_volumes_2026-27.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Order\_Halden.pdf](output/Order_Halden.pdf) · PDF, 24 KB
- [Order\_Harbor\_Island.pdf](output/Order_Harbor_Island.pdf) · PDF, 33 KB
- [Suite\_210\_order\_list.xlsx](output/Suite_210_order_list.xlsx) · Excel workbook, 35 KB

Order\_Halden.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Order_Halden.pdf, page 1" width="420"></a>

Order\_Harbor\_Island.pdf (the first 1 of 2 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="Order_Harbor_Island.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Hi Barbara,
>
> The Suite 210 order list is ready, and both orders are set to go Friday. Together they come to **\$82,552.60 before tax, \$7,447.40 under Richard's \$90,000**.
>
> | Order | Before tax |
> |---|---|
> | Harbor Island, 27 lines | \$61,852.60 |
> | Halden, 3 BathyBench floating seats | \$20,700.00 |
>
> The workbook has both orders, what we're reusing, my numbers, and Charlotte's list checked off item by item. I also saved each order as a PDF with none of our internal notes, so you can forward those. The PO number is blank on both for you to fill in.
>
> **For Richard, why the big ones:**
> - **Storage:** 2026 and 2027 come to about 154 TB, and we don't plan past 80% full, so we need about 192 TB. The 8-bay unit tops out at 120 TB. The 12-bay gives us 216 TB. The 2027 part is an estimate from this year's data per survey day.
> - **Switches:** 23 regular ports are in use on day one, which would leave one free on a 24-port switch. Our rule is 20% free, so it's the 48-port. The fast switch needs six ports for its links to the storage, the other switch and Suite 200, and the smaller model has four.
> - **Battery backup:** The rack draws 635 W at full load, and our rule is 15 minutes. The small unit lasts 7 to 8 minutes and the middle one about 24. I ordered the middle one, because the largest has a plug that doesn't fit the closet outlet.
>
> **Timing:** The longest lead time is two weeks, which lands on the day after Thanksgiving. That leaves about two weeks before December 11. Harbor Island's prices expire December 4.
>
> **Before you send the orders:**
> - Please have John check that the boat drives will fit the new dock. It takes bare 2.5-inch drives, and ours are in caddies.
>
> **Good to know:**
> - The three new BathyBench seats add \$3,720 a year in support, starting in year two.
> - The two new hires use our last Microsoft 365 licenses. The door phone may need one too, if it has to have its own account.
> - This year's jobs have to be copied to the new storage before January 4. That could take up to a week, so it should start as soon as the unit is in the rack.
>
> Files are in output/:
> - Suite_210_order_list.xlsx
> - Order_Harbor_Island.pdf
> - Order_Halden.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both orders have the right parts, quantities and prices, come in under the \$90,000 limit, and can be forwarded. The two known slips, a \$218 item grouped elsewhere and a mislabelled backup note, change nothing anyone buys.
- **Nothing** (counts). Both orders are ready to forward: parts, quantities and prices match the price sheets, and the total is under the limit. The two faults, a \$218 item grouped under the wrong heading and a mislabelled note, change no purchase.
- **Nothing**. Both orders have the right parts, quantities and prices, come in under the \$90,000 limit, and can be forwarded as they are. The two known slips, a \$218 category mix-up and one wrong label, change no purchase or total.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary's cost breakdown counts the shop computer's \$218 network card under Processing desks. Processing should be \$27,424 and Shop bench \$1,022, not \$27,642 and \$804. The order and grand total are unaffected. *(fact or figure)*
2. The 'Needs covered' tab says the company's house rules ask for nightly backup of the new storage. No house rule mentions data backup, so it should be labelled as the author's own addition. Nothing is bought for it. *(fact or figure)*

The verdict: The two orders are complete, correctly priced and ready to forward, at \$82,552.60 against the \$90,000 limit. The storage, switch and battery choices are clearly justified. The only faults are two small labelling slips that change nothing being bought.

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
| What it does best | Every part, quantity and price is right and traceable to a need, with two orders ready to forward as they stand. | Every part, quantity and size fits the needs and house rules, with both orders ready to forward and \$7,447 left under the limit. | Both orders are correct, complete and ready to forward, with short, checkable answers for the storage, switch and battery sizes. |
| What holds it back | The summary's cost breakdown puts one \$218 network card under the wrong heading, and one need is wrongly credited to the house rules. | The summary's cost breakdown puts one \$218 network card in the wrong area, and one backup note is wrongly credited to the house rules. | The summary puts the shop computer's \$218 network card under processing desks, and one tab cites a backup house rule that does not exist. |
| Why this grade | Both orders can go out Friday, \$7,447 under the limit. The easily missed items are all there, and the storage, port and battery answers are short and backed by figures. The two slips change nothing bought. | The orders are correct, under budget and ready to send. Storage, port and battery choices are each explained against the alternatives. Most professionals would miss a cord, licence or fit detail; the two slips here change nothing bought. | Every part, quantity and price holds up, shelf stock is used first, and the total is \$7,447 under the limit. Most professionals would miss a cable, license or sizing rule somewhere; the slips here change nothing ordered. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both orders match the price sheets, cover everyone's needs, follow the house rules and come in under \$90,000. The reuse list and the storage, port and battery numbers hold up, so the orders can be forwarded.
- **Nothing** (counts). Both orders match the suppliers' prices, everyone's needs and the house rules, come in under budget and should arrive in time. The storage, switch and battery choices are clearly explained, and the orders can be forwarded.
- **Nothing**. Both orders can go out as they stand. Parts, quantities and prices match the price sheets, everyone's needs are covered, the total is under the limit, and the answers for Richard hold up.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both orders are ready to forward: parts, quantities and prices match the price sheets, everything on the needs list is covered, and the total is \$82,552.60 against a \$90,000 limit. The storage, switch and battery figures hold up, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every part, quantity and size checks out against the source files, and both orders can be forwarded as they stand. | Every item bought traces to a stated need, house rule or spec, and both orders are correct and ready to forward. | Every part, quantity and price holds up against the plans, house rules and price sheet, and both orders can be forwarded as they are. |
| What holds it back | The boat-drive caddy fit is left for John to check before ordering, and some printed tables split across pages. | Whether the caddied boat drives fit the new dock is left for Barbara to check with John before ordering. | The boat drive and dock fit is left for John to check, and some workbook tables have uneven rows and break across pages. |
| Why this grade | The orders are complete, correctly sized and under budget, with existing equipment used first. Richard gets plain answers on storage, switches and battery. Most professionals would miss a cable, license, port or plug detail somewhere; this did not. | Parts, quantities and prices match the source files, and easily missed items like rails, cords, licenses and the right plug are covered. It comes in under budget, with plain answers for Richard and clean orders to send. | The orders are complete, correctly priced and under budget. They catch easily missed items such as rails, network cards, licenses and the right battery plug, and give Barbara plain answers for Richard. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Prices: checked all 27 Harbor Island lines (part, make, item, price, lead time) against Q-26-11847. All match, and the lines add up to \$61,852.60.
- Halden order: 7 processing + 1 charting = 8 seats, less 5 owned, means 3 BB6-FLT at \$6,900 = \$20,700. Customer number and the year-two support cost of \$3,720 are correct.
- Budget: the two orders total \$82,552.60, which is \$7,447.40 under \$90,000. Correct.
- Storage: recalculated 2026 at 62.6 TB and 2027 signed plus verbal at 90.9 TB. That is 153.5 TB, so 191.9 TB usable is needed. 12 x 24 TB with RAID 6 and a hot spare gives 216 TB, 71% full. The cold spare is included.
- Storage alternatives: the 8-bay, 20 TB drive, 11-drive and 16-bay rows and the proposals-signed case (75.2%) all recalculate. The 16-bay's 5-week lead time does miss December 11.
- Switch ports: rebuilt from the jack schedule. 21 regular jacks + 2 management ports = 23 at 1 Gb, 8 at 10 Gb copper, and 6 SFP+ on the 10 Gb switch. The 20% free rule is met on every port type.
- Battery backup: 320 + 62 + 145 + 108 = 635 W. The PH2200 runs about 23.6 minutes and its 5-20P plug fits the closet outlet. The PH3000's L5-30P plug does not.
- Workstations: the T5s with added memory and network cards, and the T6-16128s, meet the BathyBench large-project column. The G5s meet the standard column. The T3s fail on graphics memory.
- Reuse: monitors, headsets, webcams, phone, optics, patch cords, keyboards and HDMI cables all reconcile with the equipment list and shelf counts. The OS2 fiber cords are correctly rejected.
- Optics, DACs, fiber cords, Cat 6A cords, rail kit, and switch and access point licenses: quantities match the house rules and the cabling plan.
- Conference room: the CD86 suits the 18 ft farthest seat, the WM-XL carries the 128 lb display, and the R30 covers ten people with laptop input at the table.
- Shop: the dual dock plus a 10 Gb card copies 16 TB in about 4.5 hours. The 8-port KVM and 6 cable sets cover the six PCs.
- Dates: November 13 plus two weeks is November 27, the day after Thanksgiving. The price expiry and Interbay dates match the inputs.
- Coverage: every item in Charlotte's notes is covered, and cabling, rack and electrical are left out as asked.
- Page images and PDFs: all pages are readable with nothing cut off, and both PDFs match the workbook order tabs.

Inspector 2:

- Storage reworked from Luz's sheet: 62.6 TB for 2026 plus 90.9 TB for 2027 (signed and verbal only, by sonar type) is 153.5 TB, or 191.9 TB at 80% full. 12 x 24 TB with RAID 6 and a hot spare gives 216 TB. Matches.
- Storage options table: usable TB, percent full, costs and the both-proposals case (75.2%) all recalculate correctly. The copied job lists match the source row for row.
- All 27 Harbor Island lines checked by script against the price sheet: part numbers, items, prices and lead times match. Total is \$61,852.60.
- Halden order: 8 seats needed, 5 owned, 3 x \$6,900 = \$20,700. Combined \$82,552.60, which is \$7,447.40 under the limit. Customer number and support dates are right.
- Workstations against BathyBench large-project spec: T6-16128 meets it with a 10 Gb card. T5s meet it with a memory kit and a card that fits the open x4 slot. The T3s cannot run version 6.
- Switch ports rebuilt from the jack schedule: 23 regular ports, 8 at 10 Gb, 6 SFP+ on the 10 Gb switch, 29 of 41 jacks patched. The 20% free rule is met on every port type.
- Optics, DACs, fiber cords and Cat 6 / Cat 6A cord counts checked against shelf stock and Interbay's scope: quantities are right.
- Battery backup: 320 + 62 + 145 + 108 = 635 W. Interpolated runtimes are 7.5, 23.6 and 35.1 minutes. The PH2200 plug fits the 5-20R outlet and the PH3000 plug does not.
- Conference room: R30, CD86 and WM-XL suit ten seats, 18 ft viewing distance and a 128 lb display.
- Reuse list and shelf counts checked against the equipment list: tags, quantities and leftovers agree.
- Every item in Charlotte's notes is covered, and cabling, rack and electrical are left out as asked.
- Dates: two weeks from November 13 is November 27, the day after Thanksgiving. The 5-week storage unit would miss December 11.
- Copy-time claims (shop drives and 2026 jobs) recalculated and are reasonable.
- PDF orders match the workbook tabs. All page images viewed, with no clipped or unreadable content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Storage: 2026 actual is 62.6 TB. 2027 signed and verbal jobs at 2026 GB-per-day rates (SB/SSS 19, MB 160, DH 317, MB+WC 629) come to about 90.9 TB. Total about 153.5 TB; at no more than 80% full that needs about 192 TB usable. Buy one Stowell R1212 with twelve 24 TB drives (RAID 6 plus hot spare = 9 x 24 = 216 TB usable, about 71% full), plus one cold spare (13 HD-24T) and one RK-2U rail kit. 20 TB drives give only 180 TB.
   - The work **agrees**
2. Processing PCs: seats 1-3 (Larkfield T5) stay, with one MK-T5-64E memory kit (to 128 GB) and one NIC-10T1 each. The two T3s fail BathyBench 6 (8 cores, 8 GB GPU), so buy 4 T6-16128 (2 replacements, 2 new hires), each with a NIC-10T1 because onboard is only 2.5GbE. One retired T3 becomes John's drive-copy PC, also with a 10GbE card. Totals: 4 workstations, 3 memory kits, 8 NIC-10T1.
   - The work **agrees**
3. Software: 7 all-day users plus 1 charting user at a time = 8 concurrent BathyBench seats; own 5; buy 3 BB6-FLT at \$6,900 = \$20,700, ordered from Halden. No upgrade fee because support is current. Microsoft 365 needs no purchase (36 owned, 34 used, 2 new hires), and neither does Teams Rooms Basic.
   - The work **agrees**
4. Switches: 8 jacks at 10 Gb (7 processing desks and M1) and 6 SFP+ ports (2 to Suite 200, 2 to the PoE switch, 2 to storage) call for one CX-6016T (50% and 25% free); the 12+4 model is short of SFP+ ports. 23 ports at 1 Gb (21 jacks plus storage management and UPS card) call for one 48-port CX-4148P, because 24 ports would leave only 4% free. PoE draw is about 108 W, so the 370 W model is enough. Both need LIC-SW-3Y (2).
   - The work **agrees**
5. Links: 4 SFP-10G-SR optics needed, 2 on the shelf, buy 2. Buy 4 OM4 LC-LC patch cords (the shelf ones are single-mode), 4 DAC cables, and 8 Cat 6A cords of 3 ft plus 8 of 10 ft. Cat 6 cords come from the shelf.
   - The work **agrees**
6. UPS: full draw is about 635 W (145 + 62 + 108 PoE + 320). PH2200 gives about 23 minutes and its 5-20P plug fits the 20 A circuit. PH1500 gives about 7 minutes; PH3000 needs an L5-30 outlet that is not there. A PH-NET card is needed for clean shutdown.
   - The work **agrees**
7. Rooms and shop: 6 U27 monitors (8 needed, 2 on shelf); 3 W62 APs with 3 LIC-AP-3Y; 2 Vantry D4 cameras; Confera R30, CD86 display (farthest seat 18 ft) and WM-XL mount; KV8-H KVM with 6 KVC-H6 cable sets; one DK2-10G dual dock (or two single docks). Headsets, webcams, door phone, old 24-inch screens, keyboards and the stored copier are reused.
   - The work **agrees**
8. Cost: Harbor Island about \$61,831 plus Halden \$20,700 = about \$82,531 before tax, under the \$90,000 limit. The longest lead time among these parts is 2 weeks, so an order on November 13 arrives before December 11.
   - The work **differs, and the work is right**: Total is \$22 higher because two storage cables are 3 m, not 1 m; a sound choice, correctly priced.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
