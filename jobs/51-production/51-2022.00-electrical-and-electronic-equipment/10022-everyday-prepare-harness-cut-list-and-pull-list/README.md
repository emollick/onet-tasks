# Prepare harness cut list and pull list

[All jobs](../../../README.md) › [Production](../../README.md) › [Electrical and Electronic Equipment Assemblers](../README.md) › everyday assignment for O\*NET task 10022

> **O\*NET task:** Read and interpret schematic drawings, diagrams, blueprints, specifications, work orders, or reports to determine materials requirements or assembly instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a wiring schematic, harness layout and change notice, then produce the wire cut list and stockroom pull list for twelve bin dumper harnesses. |
|:---|:---|
| Employer (invented) | Magnolia Fruit Machinery Co., Riverside, CA |
| To hand over | Excel workbook with a wire cut list and a kit pull list |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Soto <csoto@magnoliafruitmachinery.com>  
> **To:** Jessica Meyer <jmeyer@magnoliafruitmachinery.com>  
> **Cc:** Willie Weber <wweber@magnoliafruitmachinery.com>  
> **Date:** Monday, August 17, 2026, 7:12 AM  
> **Subject:** WO 88213, BD-40 harness: cut list and pull list today
>
> Jessica,
>
> WO 88213 is released: 12 of the BD-40 machine harness, 6120-0440 Rev C. I need the cut list and the pull list from you by end of shift today.
>
> Build to Rev C plus ECN 26-118. The ECN isn't on the drawing yet, so work it in and show it in the heading on both lists.
>
> Put both in one Excel workbook, a sheet for each, laid out per WS-014 sections 8 and 9:
>
> 1. Cut list. Goes to the cutting bench. They set up spools straight from it, so every wire has to be on there with its finished cut length and what goes on each end.
> 2. Pull list for all 12. Goes to Willie in the stockroom. Check it against this morning's stock status. Where we're short, show how many we're short and how many to buy.
>
> Martha places the orders tomorrow, Tuesday the 18th. Cutting starts Thursday the 27th. On the pull list, mark any short item that won't be on the dock by the 27th, with the date it will be here, so I can talk to Ann about the schedule.
>
> Both sheets get printed and taped up at the bench, so make sure they print clean and readable.
>
> Attached:
>
> - 6120-0440_RevC_BD-40_machine_harness.pdf
> - ECN_26-118.pdf
> - WO_88213.pdf
> - WS-014_RevF_Harness_Workmanship.docx
> - Stock_Status_2026-08-17.xlsx
>
> Carolyn Soto  
> Harness Cell Supervisor, Building 2  
> Magnolia Fruit Machinery Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [6120-0440\_RevC\_BD-40\_machine\_harness.pdf](inputs/6120-0440_RevC_BD-40_machine_harness.pdf) · PDF, 25 KB
- [ECN\_26-118.pdf](inputs/ECN_26-118.pdf) · PDF, 3 KB
- [Stock\_Status\_2026-08-17.xlsx](inputs/Stock_Status_2026-08-17.xlsx) · Excel workbook, 9 KB
- [WO\_88213.pdf](inputs/WO_88213.pdf) · PDF, 3 KB
- [WS-014\_RevF\_Harness\_Workmanship.docx](inputs/WS-014_RevF_Harness_Workmanship.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO\_88213\_Cut\_List\_and\_Pull\_List.xlsx](output/WO_88213_Cut_List_and_Pull_List.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The cut list and pull list for WO 88213 are done in one workbook, a sheet for each. Both are built to Rev C plus ECN 26-118, with the ECN in the heading. Each sheet prints on letter, landscape: three pages for the cut list and two for the pull list.
>
> **One item misses the 27th: DT06-4S, the 4-way plug.** We need 60 and have 42 available, so we're short 18 and should buy 20. Ordered tomorrow on a 16-day lead, they arrive **Thursday, September 3**. For your talk with Ann:
> - **Cutting and crimping can still start on the 27th.** These plugs aren't needed until op 50, when connectors get loaded.
> - **42 plugs finish 8 harnesses.** Each harness takes five (P3, ES1, ES2, B4, B5). The last 4 harnesses wait for the September 3 delivery, and the work order is due complete September 11.
> - **There may be a way around it.** The shelf holds 62, with 20 allocated elsewhere. If that job can wait until September 3, borrowing 18 covers all 12 harnesses. That's for you, Ann and Willie to decide.
>
> **The other four shorts arrive before the 27th if Martha orders tomorrow:**
>
> | Item | Short | Buy | On dock |
> |---|---|---|---|
> | 0462-201-16141 socket | 284 | 300 | Fri 8/21 |
> | PV14-14R ring (new with the ECN) | 5 | 50 | Fri 8/21 |
> | MTW18-BLU wire | 733 ft | 1,000 ft | Sat 8/22 |
> | LM-075 loom, 3/4 in | 83 ft | 100 ft | Tue 8/25 |
>
> The wire date is a Saturday because lead times are calendar days. If the dock is closed, expect it Monday the 24th.
>
> **Cut list:** There are 47 wires per harness, 564 pieces in all, on seven spools. The ECN changes four wires, marked "ECN" in the last column:
> - **201E, 202E and 207** are each 26.5 in longer than Rev C.
> - **110** keeps its length but gets the 1/4 in ring.
>
> **Where I had to make a call:**
> - **Loom, C to G:** I used 3/4 in. The count goes from 8 wires to 12 past splice SP1, and WS-014 says to size by the higher count.
> - **Marker sleeves:** I counted the ground ring end too, per WS-014 section 7. The drawing note mentions only connector ends.
>
> The quantities are formulas, so if the order date moves, change it at the top of the pull list and the dock dates and LATE marks update.
>
> Files are in output/:
> - WO_88213_Cut_List_and_Pull_List.xlsx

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

- **Nothing**. All 47 wire lengths, end parts, and part quantities match the drawing, the change notice and the shop standard. The five shortages, purchase amounts and one late part are right, and both sheets print clearly.
- **Nothing** (counts). Every wire length, end part, pull quantity, shortage and arrival date agrees with the drawing, the change notice and the stock report. The one late item is clearly flagged, and both lists print cleanly.
- **Nothing**. All 47 wires, their lengths and end parts match the drawing plus the change notice. Pull quantities, shortages and buy amounts check out, the one late part is flagged with its date, and both sheets print cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Every wire, cut length, end part, pull quantity and shortage matches the drawing, change notice, shop standard and stock report. The one late part, the 4-way plug due September 3, is clearly marked, and both lists print cleanly. Nothing needs correcting.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 47 wire cut lengths recompute correctly, including the engineering change, the routes that double back, and the right terminal on each end. | All 47 wires carry correct cut lengths, terminals and strip lengths, with the engineering change worked in and flagged line by line. | Every wire length, splice, loom size and shortage I checked follows the drawing, change notice and shop standard, including wires that run back along the trunk. |
| What holds it back | The pull list prints in small type across 15 columns, and one delivery date falls on a Saturday without comment. | The pull list prints in fairly small type across fifteen columns, and shrink shows as odd fractions of a stick per harness. | The pull list prints in small type with many narrow columns, so it is harder to read when taped up at a bench. |
| Why this grade | Every length, part choice and shortage I checked is right. The one late connector is clearly flagged with its September 3 date. Most experienced people would slip somewhere in this much hand calculation. | The lengths, splice sizes, loom and shortages I checked against the drawing and shop standard were right. The one late part is marked with its date. Most people would slip somewhere in this much hand figuring. | The bench could cut from it and purchasing could order from it as it stands. The engineering change is worked in, and the one late part is plainly marked with its date. Most people would slip somewhere in this much figuring. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 47 wire lengths, the splices, protective tubing and part counts from the drawing and change notice, and they match. Shortages, purchase amounts and the one late part are right, and both sheets print clearly.
- **Nothing** (counts). I recalculated all 47 wire lengths, the end fittings and the stock quantities from the drawing and change notice, and they match. Shortages, buy amounts and the one late part are right, and both sheets print cleanly.
- **Nothing**. All 47 wire lengths, end parts, pull quantities, shortages and arrival dates agree with the drawing, the change notice and the stock report. The one late part is clearly flagged, and both sheets print cleanly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work is correct and ready to use: all 47 wire lengths, the engineering change, the pull quantities and the five shortages check out against the source files. It flags the one late part, prints cleanly, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every wire length, terminal, loom size and shortage I checked follows the drawing, change notice and shop standard, including the easily missed splice and loom traps. | All 47 wire lengths, terminals and splices, and the five shortages, are worked correctly from the drawing, change notice and shop standard. | Wire lengths, splices, loom sizes and shortages I recomputed are right, including the engineering change and the one part arriving after cutting starts. |
| What holds it back | Pull list type prints small for something taped up at a bench, and the sheets run to five pages. | The printed pull list type is small for a sheet taped at a bench, and shrink shows as odd fractions per harness. | Pull-list print is fairly small for a sheet taped up at a bench, and shrink shows as awkward fractions of a stick. |
| Why this grade | Both lists can be used as they stand. The figures checked were right, the one late part is clearly flagged with its date, and the message gives the supervisor practical options for the schedule talk. | The lengths and quantities I checked were right, the change notice is worked in, and the one late part is clearly flagged with its date. The message adds useful scheduling options. Most experienced people would slip somewhere. | This job has many traps: backtracking wire routes, splice sizing, loom counts and a drawing change. The work gets them right, flags the late plug, and tells the supervisor how many harnesses can still be finished. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 47 wires from drawing sheets 1 and 2 and compared number, gauge, color, from and to cavities: all match.
- Recalculated every cut length (route + 2% + end allowances, rounded up to 1/2 in) with leg B5 at 62 in: all 47 match.
- ECN changes: 201E, 202E and 207 are each 26.5 in longer than Rev C, and 110 keeps its length with the PV14-14R ring. Correct.
- Splice sizes by CMA: SP1 17,010 and SP2 13,920 take SPL-P8, SP3 10,680 takes SPL-P1210, SP4 4,860 takes SPL-P1614. Correct.
- Terminals and strip lengths: 63 sockets for 16-20 AWG, 2 sockets for 14 AWG, 5 pins and 1 ring per harness. Correct.
- Counted wires in every trunk section and leg for loom size; feet of LM-025, 038, 050 and 075 all match, including C to G at 12 wires.
- Sealing plugs 5, marker sleeves 71, flags 19, and housings and wedgelocks per harness all match the drawing and WS-014.
- Pull quantities recalculated with the 5% and rounding rules, exact counts for connectors, and whole sticks for shrink: all match.
- Stock figures, bins, packs and lead days compared with the stock status file: no differences.
- Shorts, buys and dock dates: five shorts, with only DT06-4S late (short 18, buy 20, Sept 3). Correct.
- Grouping by spool with longest wire first, ECN in both headings, and WS-014 section 8 and 9 columns: all present.
- Rendered the workbook to PDF: 5 letter landscape pages (3 + 2), headings repeat, nothing cut off or unreadable.
- Checked the claims in the message (47 wires, 564 pieces, 8 harnesses from 42 plugs, page counts, live formulas): all hold.

Inspector 2:

- Rebuilt all 47 wires from schematic sheets 1 and 2 (number, gauge, colour, from/to cavities): every line matches the cut list, none missing or extra.
- Recalculated every cut length from the sheet 3 layout with leg B5 at 62 in, plus 2 percent, end allowances and round-up to 1/2 in: all 47 match.
- Checked terminals and strip lengths at both ends against WS-014 Table 1, Table 2 and the ring rule, including PV14-14R on wire 110: all correct.
- Recalculated splice sizes by circular mil area (SP1 17,010; SP2 13,920; SP3 10,680; SP4 4,860): P8, P8, P1210 and P1614 are right, and so are the shrink covers.
- Counted wires in every trunk section and leg and sized the loom, including the higher-count rule at splices: 451, 97, 42 and 173 ft all match.
- Recounted sockets (63 and 2), pins (5), sealing plugs (5), markers (71), flags (19), housings and wedgelocks, then applied the 5 percent and rounding rules: pull quantities match.
- Compared every description, bin, unit, on hand, allocated, pack and lead time on the pull list with the stock status file: no differences.
- Checked shortages, buy quantities and dock dates: five shorts, and only DT06-4S is late (Thu 9/3); weekdays are correct.
- Checked cut list grouping by spool with longest wire first, spool footage totals, and the 47 and 564 totals: correct.
- Checked the message: 26.5 in added to 201E, 202E and 207, 8 harnesses from 42 plugs, 8 to 12 wires on C to G, and the short table all hold.
- Converted the workbook to PDF and viewed the pages: 3 plus 2 letter landscape pages, headings repeat, ECN shown in both headings, nothing cut off or unreadable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both sheets are complete and correct: lengths, terminals, splices, loom sizes, stock, shortages, buy quantities and dock dates all reconcile with the drawing plus ECN, WS-014 and the stock run, and it prints clean.
- **Muse Ember (Meta): nothing**. Both lists are complete, ECN-correct, formula-driven, and print cleanly; quantities, shorts, buy packs and LATE dock date verify against the drawing, ECN, WS-014, work order and stock status.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The cut list has 47 wires per harness, 564 pieces for 12: 17 on sheet 1 from P1 and its splices, 24 on sheet 2, 6 E-stop wires. Seven spools: 14 GRN/YEL, 14 WHT/BLU, 16 BLU, 16 WHT/BLU, 18 BLU, 18 WHT/BLU, 18 YEL.
   - The work **agrees**
2. Cut length = routed length x 1.02 + end allowances, rounded up to 1/2 in. Checks: 101 = 98.0; 108 = 81.5; 108A = 18.5; 106 = 230.5; 110 = 32.5; 201 = 79.5; 303 and 306 = 210.5; 302 and 305 = 192.0. Wires that run back from SP2: 201F to J4 = 59.0 (56 in routed), 201G to PS1 = 48.0 (45 in routed).
   - The work **agrees**
3. ECN 26-118 makes leg F to B5 62 in (was 36), so 207 = 241.0, 201E = 163.0, 202E = 159.0, and the E1 ring terminal becomes PV14-14R in place of PV14-10R.
   - The work **agrees**
4. Wire to pull in feet, with 5 percent: 18 BLU 2,483; 18 YEL 1,000; 18 WHT/BLU 824; 16 BLU 620; 16 WHT/BLU 206; 14 WHT/BLU 86; 14 GRN/YEL 35.
   - The work **agrees**
5. Splices by total CMA: SP1 17,010 and SP2 13,920 take SPL-P8; SP3 10,680 takes SPL-P1210; SP4 4,860 takes SPL-P1614. Pull 26, 13 and 13. Shrink sticks: HS-075 2, HS-050 1, HS-038 1.
   - The work **agrees**
6. Contacts and small parts to pull: 0462-201-16141 sockets 794 (63 per harness), 0462-209-16141 14 AWG sockets 26 (wires 108 and 110 at P1), 0460-202-16141 pins 63 (J4), 114017 plugs 63 (5 per harness: P1-10, P1-11, J4-6, B4-2, B5-2), MKR-125 sleeves 895 (71 per harness), PV14-14R 13. Connectors: DT06-2S 96, DT06-3S 36, DT06-4S 60, DT06-12SA 12, DT06-12SB 12, DT04-6P 12, with matching wedgelocks (W12S 24); FLAG-CON 228; TAG-HARN 12.
   - The work **agrees**
7. Loom by wire count per section: 3/4 in on A-B (25), B-C (22), C-D (22), D-E (13), C-G (12) and the P2 leg (12); 1/2 in on E-F (11) and the P1 leg (10); 3/8 in on P3, ES1, ES2 and J4 legs; 1/4 in on the rest. Pull LM-025 451 ft, LM-038 97 ft, LM-050 42 ft, LM-075 173 ft.
   - The work **agrees**
8. Five items are short (short / buy in standard packs): MTW18-BLU 733 / 1,000 ft; 0462-201-16141 284 / 300; LM-075 83 / 100 ft; DT06-4S 18 / 20; PV14-14R 5 / 50. Ordered August 18, only DT06-4S (16 days, due September 3) misses the August 27 cut start; the others arrive August 21 to 25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
