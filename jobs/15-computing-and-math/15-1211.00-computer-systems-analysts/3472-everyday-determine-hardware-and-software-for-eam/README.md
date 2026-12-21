# Determine hardware and software for EAM upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3472

> **O\*NET task:** Determine computer software or hardware needed to set up or alter systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every computer, handheld, printer, server part and license a copper mine needs to upgrade its maintenance system, priced and ready to order. |
|:---|:---|
| Employer (invented) | Tortolita Copper Company, Tucson, AZ |
| To hand over | Excel workbook with needs list, device list, server list and counts |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Stallworth <opal.stallworth@tortolitacopper.com>  
> **To:** Joshua West <joshua.west@tortolitacopper.com>  
> **Date:** Thursday, April 9, 2026, 8:14 AM  
> **Subject:** FW: Mescal Ridge EAM 9.2, what do we need to buy?
>
> Joshua,
>
> This one is yours. Please work out the hardware and software Mescal Ridge needs for EAM 9.2 and send me one Excel workbook (.xlsx) by Thursday, April 16. I will raise the requisitions straight from it.
>
> I need these sheets:
>
> 1. Needs list. Every hardware and software item, with catalog number, quantity needed, quantity from stock, quantity to buy, unit price, total and order-by date. Show the grand total. If we checked something and already have enough, such as a license, list it with zero to buy.
> 2. Devices. Every PC, handheld and label printer on Tunde's lists, with what happens to it (keep, upgrade, replace, retire) and why. Include the added ones.
> 3. Servers. Each new server with its vCPU, memory, disk and software, and whether William's cluster can hold them as it stands.
> 4. Counts. How you got the device, session and license numbers.
>
> Prices before tax and freight are fine. Labor is not part of this.
>
> Opal Stallworth  
> IT Applications Manager, Tortolita Copper Company, Tucson
>
> ---
>
> **From:** Floyd Nichols <floyd.nichols@tortolitacopper.com>  
> **To:** Opal Stallworth <opal.stallworth@tortolitacopper.com>  
> **Date:** Wednesday, April 8, 2026, 3:52 PM  
> **Subject:** Mescal Ridge EAM 9.2, what do we need to buy?
>
> Opal,
>
> We go live on 9.2 on August 17 and I need to know what to buy. Most of the shop PCs are still on Windows 10 and the warehouse is scanning with the old Motorola guns.
>
> Attached are my notes from the March 31 meeting, Halvorsen's requirements guide, Tunde's PC list and his handheld and printer list, Wayne's headcount by crew, William's server export, and Roy's catalog with the license position. The rules we agreed on are in the notes.
>
> Floyd Nichols  
> Maintenance Superintendent, Mescal Ridge Mine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Halvorsen\_EAM\_9.2\_System\_Requirements\_RevC.pdf](inputs/Halvorsen_EAM_9.2_System_Requirements_RevC.pdf) · PDF, 11 KB
- [IT\_catalog\_and\_license\_position\_2026-04.xlsx](inputs/IT_catalog_and_license_position_2026-04.xlsx) · Excel workbook, 9 KB
- [MRM\_EAM\_headcount\_by\_crew.xlsx](inputs/MRM_EAM_headcount_by_crew.xlsx) · Excel workbook, 8 KB
- [MRM\_PC\_inventory\_2026-04-06.csv](inputs/MRM_PC_inventory_2026-04-06.csv) · CSV table, 14 KB
- [MRM\_handhelds\_and\_label\_printers.xlsx](inputs/MRM_handhelds_and_label_printers.xlsx) · Excel workbook, 10 KB
- [MRM\_server\_cluster\_2026-04-07.xlsx](inputs/MRM_server_cluster_2026-04-07.xlsx) · Excel workbook, 12 KB
- [Scope\_meeting\_notes\_2026-03-31.docx](inputs/Scope_meeting_notes_2026-03-31.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mescal\_Ridge\_EAM\_9.2\_needs\_list.xlsx](output/Mescal_Ridge_EAM_9.2_needs_list.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Opal,
>
> The Mescal Ridge EAM 9.2 workbook is ready. The purchases come to **\$121,201** before tax and freight: \$80,851 hardware and \$40,350 software, after using the Tucson stock. The Needs list is sorted by order-by date.
>
> **Order these first**
> - **April 24:** three server memory kits, \$16,440. William's cluster can't hold the new servers as it stands. It would be 78.4 GB over its memory limit with one host down. Processors and storage have room, and turning off 8.1 later would not close the gap.
> - **May 15:** 24 TC73 handhelds (\$35,640) and two SQL Server packs (\$9,900).
> - **May 29:** desktops, shop PCs, laptops and charging cradles.
>
> **What drives the numbers**
> - **Sessions:** 113 at peak, which is Halvorsen's Medium size. That means five new servers, including the test system.
> - **Handhelds:** 41 needed, counting spares. We keep 12; the TC73 reported lost in November is not counted.
> - **EAM licenses to buy:** 4 Planner, 7 Standard and 4 Shop packs of 10.
>
> **Please act on or check**
> 1. **Hold stock for the new planners.** They start June 15, before the July 10 delivery date. Please reserve two desktops and four monitors from Tucson for them.
> 2. **IT and support sign-ins.** I counted only the people on Wayne's headcount. Anyone else who will sign in to 9.2 needs a license, and that would add to the order.
> 3. **Minh's network work order.** It should allow for six label printers moving from USB to the network, and three added shop terminals. I listed no network parts.
> 4. **8.1 service pack.** Halvorsen upgrades directly only from 8.1 SP2 or later, and the files don't say which we run. William should confirm.
>
> **Possible saving:** Light Vehicle has one terminal more than it needs, so its enclosure comes free. Reusing it for an added terminal would save \$1,260. I kept three new kits in the list because the meeting rule calls for one per added terminal.
>
> The other assumptions are at the bottom of the Counts sheet. The four dealer laptops are on the Devices sheet, marked not in scope.
>
> The workbook is `output/Mescal_Ridge_EAM_9.2_needs_list.xlsx`.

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

- **Nothing**. All four requested sheets are there. Quantities, prices, stock, licenses, server sizes and order-by dates agree with the source files and the agreed rules, so requisitions can be raised straight from the list.
- **Nothing** (counts). Quantities, stock, prices, order dates and the \$121,201 total all agree with the source files and the agreed rules. All four sheets are there, and purchase requests can be raised straight from the list.
- **Nothing**. All four requested sheets are there. I recounted the devices, licenses, servers, stock, prices and order dates against the source files, and they agree. Opal can raise her purchase requests straight from the list.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be ordered from as it stands. Its quantities, prices, order-by dates and \$121,201 total match the source files, every listed device has a decision and a reason, and it correctly shows the servers need more memory. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every quantity traces from headcount and inventory through the meeting rules to a correct buy list, with stock, licenses and order-by dates all handled. | Every quantity, price and order-by date traces back through live formulas to the source lists and the agreed meeting rules, so requisitions can be raised directly. | Every quantity, price and order-by date traces back to the source files and meeting rules, so requisitions can be raised straight from it. |
| What holds it back | Some lines mix units, such as cores needed against two-core packs to buy, and the long notes make the buy list dense. | Useful cautions, such as the unconfirmed 8.1 service pack and unlicensed IT support staff, sit at the bottom of later sheets where Opal may miss them. | The assumptions, and the question about the current 8.1 service pack, sit at the bottom of back sheets where the buyer may miss them. |
| Why this grade | The purchase list can be ordered from directly. It catches the traps most people would miss: the server memory shortfall, the lost handheld, incompatible chargers, SQL cores already tied up, and new planners starting before the main delivery. | All four sheets are complete and the numbers I checked hold up. It catches traps most people would miss, including the server memory shortfall, the lost handheld, tied-up SQL licenses and planners starting before the July deliveries. | I reworked the device, session, server and license counts and they all matched, including traps like the lost handheld, the memory shortfall and early-starting planners. Most professionals would slip on at least one of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recounted the quantities, stock, prices, order dates, server sizes and licenses from the source files, and they all match. All four sheets are there, and purchase requests can be raised straight from the list.
- **Nothing** (counts). I recounted devices, sessions, licenses, server sizes, stock, prices and order dates against the source files and they agree. All four requested sheets are there, and open questions are stated plainly, so requisitions can be raised from it.
- **Nothing**. Quantities, stock use, prices, order dates, server sizes and license counts all match the source files and the agreed rules. All four requested sheets are there, so purchase requests can be raised straight from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook can be ordered from as it stands. Quantities, prices, stock, order dates and the \$121,201 total all match the source files, every device has a reasoned outcome, and the server memory shortfall is caught. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every quantity, price and order-by date traces back through live formulas to the meeting rules and source lists, and my recheck found them right. | Every quantity, license count and order-by date traces correctly to the meeting rules and source lists, so requisitions can be raised straight from it. | Every quantity, license count and order-by date traces correctly to the source files and meeting rules, so requisitions can be raised straight from it. |
| What holds it back | The sheets are dense with small text, and the needs list mixes cores, users and packs, so a buyer must read the units carefully. | The sheets are dense, with small text and long explanatory notes that take some effort to read. | The sheets are dense, with small text and long explanations, and the assumptions sit at the bottom of the Counts sheet. |
| Why this grade | The purchase list can be ordered from directly. It catches the traps most people would miss, such as the server memory shortfall, the lost handheld and tied-up licenses, and it flags the new planners' early start. | The sums I recomputed all came out right, including the server memory shortfall, lost handheld, spare licenses and surplus terminal. It also flags early planner starts and a possible saving. Most professionals would miss at least one of these. | The buying list is right throughout, including easy-to-miss points such as the server memory shortfall, the lost handheld and tied-up database licenses. It also flags early starters and open questions. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the whole needs list from inputs/ before opening the work: \$80,851 hardware + \$40,350 software = \$121,201. The workbook and message match on every line.
- Terminals by area (8/4/3/4/4/1 = 24), handhelds (37 + 4 spares = 41, 12 kept, 29 new, 24 to buy) and cradles (9 needed, 6 to buy) all agree.
- Peak sessions come to 26 + 26 + 24 + 37 = 113, which is Medium. Correct.
- Licenses: 13 Planner, 41 Standard and 251 Shop people against 9, 34 and 215 owned gives 4, 7 and 4 packs to buy. Correct.
- SQL Server: 8 cores needed, 4 free, so 2 packs. Correct.
- Server sizes, disk rounding (700/200/150/450 GB) and totals (24 vCPU, 144 GB, 2,800 GB) match the Halvorsen guide.
- Cluster totals recomputed from the VM list (138 vCPU, 856 GB, 20,370 GB). Memory is 78.4 GB over with one host down; processors and storage fit; each datastore placement stays under 80%.
- Compared every PC, handheld and printer row on Devices with the source lists by script: no omissions and no mismatched fields checked.
- Checked each keep, upgrade, replace or retire decision against processor support, memory, free slot, the five-year rule, Windows version and monitor rule: all correct.
- Catalog descriptions, prices, lead times and Tucson stock on the lines to buy match the catalog. Every order-by date counts back correctly from May 22, July 10 or July 31.
- Formulas traced: references and ranges are right, with no errors or missing values.
- Viewed the page images of the Needs list, Counts and part of Devices: readable, nothing overlapping.
- Message claims checked (six printers moving to the network, three added terminals, planners starting before July 10, 8.1 shutdown not closing the memory gap, \$1,260 possible saving): all supported by the files.

Inspector 2:

- Rebuilt the whole needs list from inputs before opening the work: hardware \$80,851, software \$40,350, grand total \$121,201. All match.
- Matched all 121 device rows to Tunde's PC, handheld and printer lists by script (hostname, serial, area, model, RAM, OS, date, monitors): no differences. The 11 added rows are present.
- Applied the keep/upgrade/replace rules to every PC: 11 desktops, 12 micro PCs, 2 laptops, 12 DIMMs, 2 SODIMMs, 11 monitors, 3 enclosure kits. All match.
- Handhelds: 37 in use plus 4 spares is 41, keep 12, use 5 from stock, buy 24. Cradles by area: 9 needed, 3 on site, buy 6. Match.
- Label printers: 5 keep, 2 Ethernet cards, 4 replaced (1 from stock), 1 retired. Match.
- Peak sessions 26+26+24+37 = 113, Halvorsen Medium. Server vCPU and memory sizes match guide section 3.2.
- Disk sizing 700/200/150/450 GB and 2,800 GB in total. Match guide section 3.3.
- Cluster with one host down: 1,000 GB against a 921.6 GB limit, 78.4 GB short; 944 GB with 8.1 off. vCPU 162 of 256, storage 73%. Each datastore placement stays under 80%. All correct.
- Licenses: Planner 13 against 9, Standard 41 against 34, Shop 251 against 215 (4 packs), SQL 8 cores against 4 free (2 packs). Match.
- Catalog numbers, prices, lead times and Tucson stock checked against the catalog, and order-by dates recalculated from the meeting dates: all correct.
- Traced the formulas on all four sheets: ranges cover all rows, and totals and check cells agree. No hidden sheets, rows or columns.
- Checked the claims in message.md (dates, six USB printers, three added terminals, spare Light Vehicle enclosure, SP2 caveat, stock hold for planners): all supported by the files.
- Looked at page images 1, 2, 7, 8 and 9: nothing overlaps or is unreadable in a way that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grand total to buy is \$121,201.00 before tax and freight, after using Tucson stock: the sum of quantity to buy times catalog price over the 16 bought items in the next answers.
   - The work **agrees**
2. PCs: 11 standard desktops needed (9 replacements plus 2 for new planners), 3 from stock, buy 8. 12 shop micro PCs needed, 4 from stock, buy 8. Buy 2 laptops (MRM-PL-PC10 has soldered 8 GB memory, MRM-PL-PC17 has a 7th generation processor). Buy 3 enclosure kits (2 Truck Shop, 1 Crusher). Buy 12 DIMMs (2 planner OptiPlex 5090, 10 training PCs) and 2 SODIMMs (MRM-PL-PC09, MRM-EL-SH02). 11 monitors needed, 6 from stock, buy 5.
   - The work **agrees**
3. Shop terminals needed: 24. Truck Shop 29/4 = 8, Crusher 16/4 = 4, Electrical 12/4 = 3, Light Vehicle & Tire 13/4 = 4, Main Warehouse 4, Reagent Yard 1. Light Vehicle & Tire has 5 now, so one failed terminal there is retired and not replaced.
   - The work **agrees**
4. Handhelds needed: 41 (14 Shovel & Drill, 5 Electrical, 13 storeroom, 5 yard = 37, plus 4 spares). 12 usable TC73s are kept, two of them needing the Android 13 update, and the lost one is not counted. 29 more needed, 5 from stock, buy 24. Cradles 3 + 1 + 4 + 1 = 9, 3 fit and are on site, buy 6.
   - The work **agrees**
5. Label printers: replace 4 (LP06, LP08, LP09, LP10) with ZD621t, 1 from stock, buy 3. Fit Ethernet cards to 2 ZT230s (LP04, LP07). Keep LP01, LP02, LP03, LP05, LP11. Retire the unused LP12.
   - The work **agrees**
6. Peak sessions are 113 (13 Schedule Board users x 2 = 26, 26 web, 24 terminals, 37 handhelds), which is the Medium size: 2 application servers at 4 vCPU/16 GB/120 GB, report server 4/16/570 GB, database 8/64/1,170 GB (120 system, 700 data, 200 log, 150 tempdb), test server 4/32/820 GB. Total 24 vCPU, 144 GB memory, 2,800 GB disk.
   - The work **agrees**
7. The cluster cannot hold the new servers as it stands. Memory would be 856 + 144 = 1,000 GB against a limit of 921.6 GB with one host down, so buy 3 memory kits (hosts must match), which lifts the limit to 1,843.2 GB. Processors (162 vCPU on 64 cores, 2.5 to 1) and storage (23,490 of 32,000 GB, 73.4%) are within the rules.
   - The work **agrees**
8. Licenses to buy: 4 Planner (13 less 9), 7 Standard (41 less 34), 4 packs of 10 Shop (251 less 215 = 36), and 2 SQL Server 2-core packs (8 cores needed, 4 free). Zero to buy for Windows Server, VMware, Veeam (24 free, 5 needed), SOTI, Microsoft 365 and Windows 11. SQL Developer Edition on the test server is free. Earliest order-by dates are April 24, 2026 for server memory, then May 15 for handhelds and SQL Server.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
