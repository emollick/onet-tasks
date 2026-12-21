# Build the July shutdown maintenance work list

[All jobs](../../../README.md) › [Repair](../../README.md) › [Maintenance Workers, Machinery](../README.md) › everyday assignment for O\*NET task 11835

> **O\*NET task:** Read work orders and specifications to determine machines and equipment requiring repair or maintenance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read open work orders, meter readings and service specifications to decide which laundry machines need work during a one-day shutdown, then list the tasks, parts and lubricants. |
|:---|:---|
| Employer (invented) | Stones River Linen Services, Plant 2, Nashville, TN |
| To hand over | Excel workbook: shutdown work list, parts and lubricant pull list, and work orders held over |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order 26-04618**  
> **Stones River Linen Services, Plant 2, Nashville**  
> **Raised:** Monday, July 13, 2026, 10:15  
> **Requested by:** Marisol Castro, Maintenance Supervisor (marisol.castro@stonesriverlinen.com)  
> **Assigned to:** Machinery Maintenance, first shift  
> **Due:** Wednesday, July 15, 2026, 14:00  
> **Subject:** Work list and pull list for the July 19 shutdown
>
> Please read the open work orders against the service specifications and determine which Plant 2 machines are to be serviced or repaired during the shutdown on Sunday, July 19.
>
> Return one Excel workbook (.xlsx) with three sheets:
>
> 1. **Shutdown work list.** One entry per machine: location, work order number or numbers, service level due and any repair, the tasks to be done, lubricants with points and amounts, parts, standard hours and lockout procedure. Show total hours. The crew will work from this sheet, and five of them are on loan from Plant 4, so write the tasks out in full.
> 2. **Parts and lubricant pull list.** One line per stock number: description, bin, total quantity, the machines it is for, quantity available, and any shortage to be ordered.
> 3. **Work orders not on the list.** Every other open work order, with the reason and where it goes next.
>
> Each open work order in the export must appear on either the first sheet or the third.
>
> I will post the work list in the shop and use it to assign the crew, so it must print cleanly on letter paper. The pull list goes to Selam Abernathy in the Storeroom, who will order shortages on Wednesday afternoon and stage the parts on Friday, July 17.
>
> Attached:
> - Open work orders, exported July 13
> - Equipment register
> - Meter readings through July 13
> - Planned maintenance history from January 2025
> - MS-200 Machine Service Specifications, Rev. 7
> - Storeroom stock, July 13
> - Shutdown notice SN-2026-07
>
> M. Castro

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-200\_service\_specifications\_rev7.pdf](inputs/MS-200_service_specifications_rev7.pdf) · PDF, 19 KB
- [equipment\_register\_plant2.xlsx](inputs/equipment_register_plant2.xlsx) · Excel workbook, 8 KB
- [meter\_readings\_2026-07-13.csv](inputs/meter_readings_2026-07-13.csv) · CSV table, 1 KB
- [open\_work\_orders\_2026-07-13.xlsx](inputs/open_work_orders_2026-07-13.xlsx) · Excel workbook, 10 KB
- [pm\_history\_2025-01\_to\_2026-07.csv](inputs/pm_history_2025-01_to_2026-07.csv) · CSV table, 15 KB
- [shutdown\_notice\_SN-2026-07.docx](inputs/shutdown_notice_SN-2026-07.docx) · Word document, 37 KB
- [storeroom\_stock\_2026-07-13.xlsx](inputs/storeroom_stock_2026-07-13.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Plant2\_Shutdown\_2026-07-19\_Work\_and\_Pull\_List.xlsx](output/Plant2_Shutdown_2026-07-19_Work_and_Pull_List.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Marisol,
>
> The shutdown workbook is ready, with the three sheets you asked for. The July 19 list has **25 machines and 76.25 standard hours**, against the 85 crew hours in the shutdown notice. No machine is over 8.5 hours. Of the 54 open work orders, 32 are on the work list and 22 are on the third sheet.
>
> **Shortages for Selam to order Wednesday** (all 1-day lead, so due Thursday, before Friday staging):
>
> | Stock no. | Item | Order | For |
> |---|---|---|---|
> | 3140-316 | Adapter sleeve, H 316 | 1 | IR-02 roll bearing; the repair can't be done without it |
> | 3001-075 | V-belt, B75 | 2 | DR-03 and DR-05; order 3 if new belts can't be matched to the one left over |
> | 5100-020 | High-temperature grease (G-2) | 1 cartridge | Dryers, ironers and motors; one of the 4 on hand is reserved for Plant 4 |
>
> **Please also have her order one intake air filter, 6010-102.** AC-01 takes the last one on Sunday, and AC-02 needs one for its service on July 21. It is a note on the pull list, not a shutdown shortage.
>
> **Before and on the day**
> - **IR-02:** The burning smell was reported July 9, the day after roll 1 was checked and greased. I treated that order (26-04525) as a duplicate of 26-04474. It has no inspection recorded, so I would check that bearing again now.
> - **Ironers:** Start them right after the briefing. Steam goes off at 05:00, and the roll bearings must be greased warm.
> - **FD-01:** It gets its Level 1 service, but the carriage drive fault is still with the Electrical shop. Agree access and locks with them.
> - **TW-02:** It needs two oil sample bottles, which are not in the stock list.
>
> **Not on the list, but still needing action**
> - **WE-03 and AC-02:** They stay in production on July 19. The WE-03 drain valve goes to July 22 and the AC-02 Level 1 service to July 21.
> - **IR-03 roll 2 padding and SH-02 lift chains:** Both are inside their limits, so they stay in service and are measured again on August 16.
> - **CV-04 gearmotor:** It waits for PO 88213, due August 5, and is planned for August 16.
> - **26-04543 (DR-01 door latch):** The work is done and the order is ready to close.
>
> I set service levels by projecting each machine to August 16, as MS-200 requires. DR-07 gets air filter 3010-031, which replaces the number printed in MS-200.
>
> The work list prints on six letter pages, landscape. I added a blank "Assigned to" column for you to fill in.
>
> Files are in /work/output:
> - Plant2_Shutdown_2026-07-19_Work_and_Pull_List.xlsx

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

- **Nothing**. The service levels match the meter readings and history, all 54 work orders are accounted for, and the hours, parts and shortages agree with the source files. It prints cleanly on letter paper and can be posted as is.
- **Nothing** (counts). I recalculated which machines are due and checked repairs, parts, hours and shortages against the source files; everything agreed. All 54 work orders are accounted for, and the sheets print readably on letter paper.
- **Nothing**. Recalculating the service levels gave the same machines and levels. Parts, grease totals, shortages and hours agree with the specifications and stock. All 54 work orders are accounted for, and the sheets print cleanly on letter paper.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook picks the right 25 machines, service levels, repairs, parts and grease, totals 76.25 hours correctly, and accounts for all 54 open orders. It flags the three shortages to order and prints cleanly on letter paper. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It gets every service level, repair, part and shortage right, including reserved stock, superseded filters and belts already covered by a service. | It picks the right service level and repair for every machine, with full tasks, correct parts and hours, and all 54 orders accounted for. | Every machine's service level, repair, hours and parts match the records, including superseded parts, reserved stock, a duplicate order and machines not released. |
| What holds it back | The posted work list prints in small type over six landscape pages, with some cramped cells and a nearly empty last page. | The posted work list prints in small, dense type across six landscape pages, with the last page nearly empty. | The posted work list prints in small type over six landscape pages with uneven white space, making it harder to read on a shop wall. |
| Why this grade | All 54 work orders are accounted for, hours and quantities hold up, and the three real shortages are flagged. Borrowed mechanics get full tasks and safety steps. Most experienced people would miss at least one of these traps. | It avoids the traps in the files: a duplicate order, a replaced part number, reserved grease and an early service. The crew and storeroom could use it as it stands; most professionals would miss something. | All 54 orders are accounted for, and the service levels, 76.25 hours and three shortages check out against the records. It avoids traps most people would partly miss and flags follow-up needs. Only the small print detracts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right machines, service levels, parts, grease amounts, hours and shortages are all there and match the source records. Every open order is accounted for, and the sheets print cleanly for the shop and storeroom.
- **Nothing** (counts). Every machine's service level, the hours, parts, grease amounts and shortages agree with the plant's own records. All 54 orders are accounted for, the tasks are written out in full, and the sheets print cleanly.
- **Nothing**. I recalculated every service level and checked the repairs, hours, parts and shortages against the source files; all agree. Every open order is accounted for, the tasks are written out in full, and the sheets print cleanly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook picks the right 25 machines, service levels and repairs, totals 76.25 hours correctly, orders the right three shortages and accounts for all 54 open work orders. It prints cleanly, and checking it against the source files turned up nothing wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every service level, repair, part quantity and hour total I recomputed from the files matches, and all three real shortages are caught. | Every service level, repair, part and shortage checks out against the records, including the superseded filter, reserved grease and belts already covered by the service. | Every machine's service level, parts, grease amounts and hours follow the specification and records, and all 54 work orders are accounted for. |
| What holds it back | The posted work list prints in small type across nine tight columns, and task wording stays close to the specification for borrowed mechanics. | The posted work list prints in small, dense type over six landscape pages, with uneven white space and the last page nearly empty. | The printed work list is small and dense for a shop wall, and IR-02 has the crew grease a bearing they then replace. |
| Why this grade | It picks the right 25 machines and levels, accounts for all 54 orders, orders the right shortages, and warns about the hot bearing and next week's filter. Most experienced people would slip somewhere in this much cross-checking. | All 54 orders are accounted for, and the service levels, hours and shortages I checked are right. Tasks are written out so borrowed mechanics can follow them. Most experienced people would miss at least one of the hidden catches. | The service decisions, totals and shortages check out against the records. It catches the superseded filter, reserved grease and duplicate order, and warns about the hot bearing. Most experienced people would slip on at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the service level due for all 32 machines from meter readings, 28-day average hours, PM history and calendar intervals, projected to Aug 16: every level, and every hours or due-date figure, matches the workbook.
- Checked the DR-04 unscheduled Level 2 on 07/08, the AC-01 Level 2 and the FL-01 Level 3 due 07/20: all handled correctly.
- Compared each corrective order with the Section 4 limits (padding 3/8 in, chains 12.13, 12.28 and 12.25 in, 56°F housing difference, 217°F discharge): replace or keep decisions are right.
- Checked release status: WE-03 and AC-02 are held out with the correct dates, July 22 second shift and July 21 first shift.
- Checked standard hours by level, model and repair: 25 machines, total 76.25 h, formula correct; no hours double-counted for the DR-03 belts.
- Matched tasks, safety notes, lubricant points and amounts, parts and lockout numbers against MS-200 and the register: no errors found.
- Cross-footed work list parts to the pull list by script: all 33 part lines agree on quantity, with none missing or extra.
- Recomputed lubricants: G-1 17.2 oz, G-2 49 oz, G-3 19 oz, O-1 1 gal, O-3 2 gal, O-5 0.75 gal; container rounding is correct.
- Checked bins, descriptions, available quantities, suppliers and lead times for all 39 lines against the stock file: all match.
- Confirmed shortages: 2 of 3001-075, 1 of 3140-316 and 1 of 5100-020 (reserved cartridge excluded); the superseded filter 3010-030 is replaced by 3010-031.
- Reconciled work orders by script: 54 in the export, 32 on the list and 22 off it, none missing or duplicated, each against the right asset.
- Viewed all 9 page images and the print setup: letter landscape, repeated headers, no cut-off text; the work list is 6 pages as stated.
- Checked the message's figures, dates and claims against the workbook and inputs: consistent.

Inspector 2:

- Recomputed the service level due for all 32 machines from meter readings (28-day average, 34 days to Aug 16), PM history and calendar intervals: every level, projected hour figure and next due date on sheets 1 and 3 matches, including the DR-04 Level 2 done early on 07/08
- Reconciled all 54 open work orders: 32 on sheet 1, 22 on sheet 3, no overlaps, none missing; type, priority and asset match the export
- Checked every repair against the MS-200 Section 4 limits (SH-01 chains, SH-02 chains, IR-03 padding, IR-02 bearing, DR-02 rollers and others): repair and stay-in-service decisions are right
- Checked standard hours by model and repair, with no double count for the DR-03 belts: the 25 machines sum to 76.25 h, and the SUM formula covers all rows
- Checked tasks, lubricant points and amounts, parts and safety notes against service sheets S-01 to S-10: they match
- Checked location, model and lockout procedure for each machine against the equipment register: no mismatches
- Rebuilt the pull list from the work list parts: every quantity and machine allocation agrees, with no part missing
- Checked bins, units, descriptions, available stock, suppliers and lead times against the stock file: no mismatches
- Recalculated lubricants: G-1 17.2 oz = 2 cartridges, G-2 49 oz = 4, G-3 19 oz = 2, O-1 1 gal, O-3 2 gal, O-5 0.75 gal; all correct
- Checked shortages: 2 of 3001-075, 1 of 3140-316 and 1 of 5100-020 (after the reserve); correct, and delivery dates fit Friday staging
- Checked the AC-02 and WE-03 exclusions and their July 21 and July 22 release dates against the shutdown notice: correct
- Checked supersession of 3010-030 by 3010-031 for DR-07: handled correctly
- Viewed all 9 page images and re-rendered to PDF: letter landscape, repeated headers, no cut-off text, work list on 6 pages as stated
- Checked the figures and claims in message.md against the workbook and inputs: consistent

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 25 machines go on the July 19 list. 20 have a planned service due by August 16 (history plus meter projected 34 days from July 13, or months elapsed): Level 1 on CV-01, TW-01, EP-02, SH-02, DR-02, WE-01, IR-01, IR-02, FD-01, FL-03; Level 2 on CV-02, TW-02, EP-01, DR-03, DR-07, IR-03, FD-03, AC-01; Level 3 on DR-05 and FL-01.
   - The work **agrees**
2. Repairs going ahead: SH-01 lift chains (12.28 and 12.25 in, limit 12.240), DR-02 roller pair, TW-01 shell seal 7/8, CV-03 take-up bearings, WE-02 door gasket, EP-01 main hose, IR-02 roll 1 bearing (56°F difference, limit 40), DR-06 blower belts, FL-02 air unit, AC-01 cooler, FL-03 guard. SH-01, CV-03, WE-02, DR-06 and FL-02 are repair only, with no planned level due. DR-03 glazed belts are covered by its Level 2, with no added hours or parts.
   - The work **agrees**
3. Total standard hours are 76.25: 53.0 for planned services and 23.25 for repairs, against 85 crew hours in the shutdown notice.
   - The work **agrees**
4. Planned orders with no level due move to the August 16 cycle: CV-03, CV-04, SH-01, DR-01, DR-04 (Level 2 done July 8), DR-06, DR-08, WE-02, WE-03, FD-02, FL-02. AC-02 is due for Level 1 (about 2,115 h projected against 2,000) but stays on line, so it is done July 21.
   - The work **agrees**
5. Corrective orders held: CV-04 gearmotor to August 16 (part due August 5); IR-03 padding (3/8 in, limit 5/16) and SH-02 chain (12.13 in) inside limits, measure again August 16; WE-03 drain valve to July 22; FD-01 drive to Electrical; BLR-01 to contractor July 23; BRK-ICE and DOCK-3 to Building Facilities; DR-01 latch complete, close. 26-04525 duplicates 26-04474 on IR-02.
   - The work **agrees**
6. Lubricants in whole containers: G-1 17.2 oz = 2 cartridges; G-2 49 oz (including 4 oz to pack the IR-02 bearing) = 4 cartridges; G-3 19 oz = 2 cartridges; O-1 1.0 gal = 1 pail; O-3 2 gal = 1 pail; O-5 0.75 gal = 1 jug.
   - The work **agrees**
7. Three shortages to order, all with one-day lead time: B75 belts 3001-075, need 6 (DR-03, DR-05), available 4, order 2; H 316 sleeve 3140-316, need 1 (IR-02), available 0, order 1; G-2 grease 5100-020, need 4, available 3 after the reserve, order 1.
   - The work **agrees**
8. Other key pull quantities: BX90 belts 3001-190, 8 (DR-06 and DR-07); A68 belts 3101-068, 6 (IR-03); FRL elements 3210-011, 4 (FD-01, FD-03, FL-01, FL-03); lint panels 3020-014, 8; DR-07 combustion filter drawn as 3010-031, which replaces 3010-030.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
