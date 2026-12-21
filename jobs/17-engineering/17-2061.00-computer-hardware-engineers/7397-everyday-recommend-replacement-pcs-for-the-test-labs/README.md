# Recommend replacement PCs for the test labs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7397

> **O\*NET task:** Analyze user needs and recommend appropriate hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what eight lab groups need from 14 new computers, and recommend what to buy from the company catalog, with costs and order dates. |
|:---|:---|
| Employer (invented) | Ferris-Holt Climate Systems, Dallas, TX (heating and cooling equipment manufacturer) |
| To hand over | Word recommendation and Excel workbook with sizing and parts list |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistake: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Billy Myers <billy.myers@ferrisholt.com>  
> **To:** Lab Computing Hardware  
> **Date:** Wednesday, October 14, 2026  
> **Subject:** Lab PC refresh: what should we buy?
>
> Hey,
>
> I finished my rounds of the test labs and everybody has sent in their intake form, so the PC refresh is yours now. It's 14 machines across eight groups, from the psych rooms to the field laptops.
>
> Can you work out what each group really needs and tell us what to buy for them out of the FY27 catalog? Two things to hand over:
>
> 1. A recommendation in Word, addressed to Kathryn Weber, who runs the test center. She's taking it to the capital meeting on November 4. She's a test person, not a computer person, so for each group she needs to see what they're getting, why, what it costs and when we have to order it. The lab leads will read their own part too, so if someone asked for something they're not getting, tell them why. Five or six pages is plenty.
>
> 2. The Excel workbook behind it: your sizing numbers for every station, and a parts list by station with catalog numbers, quantities and prices that purchasing can order straight from.
>
> Use the LC-014 margins like always. If you think an upgrade is worth having, price it separately and leave it out of the total.
>
> Everything's in the folder:
>
> - the intake form responses, with the list of current machines
> - my walk-through notes
> - two weeks of performance logs (the field laptops aren't on the monitoring, so they're not in there)
> - the software requirements
> - LC-014
> - the catalog
>
> No fire drill on this one. If I have it by next Wednesday, the 21st, I can read it over before it goes to Kathryn.
>
> Thanks!  
> Billy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LC-014\_sizing\_guide\_rev\_D.pdf](inputs/LC-014_sizing_guide_rev_D.pdf) · PDF, 5 KB
- [intake\_form\_responses.xlsx](inputs/intake_form_responses.xlsx) · Excel workbook, 11 KB
- [lab\_pc\_catalog\_FY27.xlsx](inputs/lab_pc_catalog_FY27.xlsx) · Excel workbook, 14 KB
- [perf\_log\_2026-09-14\_to\_2026-09-27.csv](inputs/perf_log_2026-09-14_to_2026-09-27.csv) · CSV table, 227 KB
- [software\_requirements.pdf](inputs/software_requirements.pdf) · PDF, 4 KB
- [walkthrough\_notes.docx](inputs/walkthrough_notes.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lab\_PC\_refresh\_FY27\_recommendation.docx](output/Lab_PC_refresh_FY27_recommendation.docx) · Word document, 44 KB
- [Lab\_PC\_refresh\_FY27\_sizing\_and\_parts.xlsx](output/Lab_PC_refresh_FY27_sizing_and_parts.xlsx) · Excel workbook, 55 KB

Lab\_PC\_refresh\_FY27\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Lab_PC_refresh_FY27_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Lab_PC_refresh_FY27_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Billy,
>
> I've put together the recommendation for Kathryn (Word, five pages) and the workbook behind it. All 14 PCs come to **\$67,149**, with freight included and before sales tax.
>
> | Group | Cost | Order by |
> |---|---|---|
> | Psych rooms (2) | \$3,546 | Dec 7, Dec 21 |
> | Sound chamber | \$4,403 | **Nov 9** |
> | Compressor stand | \$11,455 | Nov 23 |
> | Life-test cells (2) | \$6,410 | Dec 7, Jan 4 |
> | Airflow lab | \$5,820 | Dec 7 |
> | Motor dyno | \$3,690 | Nov 16 |
> | Analysts (3) | \$17,815 | **Nov 9** (ANL-3), Nov 30 (ANL-1 and ANL-2) |
> | Field crew (3) | \$14,010 | Feb 15 |
>
> **Please look at these as you read:**
> - **The first orders are tight.** SND-1 and ANL-3 have to be ordered by November 9, three working days after the capital meeting.
> - **The field laptop modems are not in the total.** Your notes say you'd include them. The crew can work without them, so under LC-014 I priced them as a recommended add-on at \$810. The data plan is extra.
> - **I added one option of my own.** It's a spare data drive for Floyd's stand at \$1,640, because those drives take eight weeks to arrive.
> - **Four requests are turned down, with reasons.** They are Lauren's Xeon, the analysts' big graphics cards, James's yearly desktops, and Elijah's room for a 128-mic array.
>
> **Questions to settle before ordering:**
> 1. Does the 24 V supply in the life-test cabinets have capacity to spare for the new PC and its battery module? I assumed it does.
> 2. Can the psych room DAQ chassis share the PC's UPS and stay under 500 W? If it isn't on the UPS, a power bump still ends the test.
> 3. Does the server end of Floyd's new network drop run at 10 gigabits? The half-hour copy time in the memo depends on it.
> 4. Does the rugged laptop have two USB ports, one of them USB 3? The catalog doesn't say.
>
> I sized the compressor stand's UPS from my own estimate of 450 to 500 W for the PC and two displays. The airflow PC passes the temperature rule by only 1 C.
>
> In the workbook, purchasing can order from "Parts list" or from "Orders by date", which has the same parts grouped by order date. The memo is dated "October 2026", so put in the exact date when you send it.
>
> Files are in output/:
> - Lab_PC_refresh_FY27_recommendation.docx
> - Lab_PC_refresh_FY27_sizing_and_parts.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every PC meets the sizing rules, and the prices, totals and order dates agree between memo and workbook. Refused requests are explained plainly. The few open questions are flagged with deadlines and don't hold up the approval.
- **Nothing** (counts). Every PC meets the sizing rules, the prices and order dates match the catalog, and the totals agree. The memo is clear for a non-specialist and explains each refusal. Purchasing can order from the workbook.
- **Nothing**. Every PC meets its lab's needs and the sizing rules. Prices, totals and order dates agree across both files, refused requests are explained plainly, and purchasing can order from the list. Remaining site checks are clearly flagged with dates.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The memo and workbook give all 14 stations PCs that meet their needs, with correct prices, order dates and plain reasons for refused requests. No real mistakes were found; the \$810 field modems are recommended but clearly kept outside the \$67,149 total.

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
| What it does best | Every station's PC correctly meets the sizing rules at lowest catalog cost, with slots, drive life, heat and order dates all checked and traceable. | Every station gets the cheapest catalog build that truly fits, with slots, drive life, heat and order dates all checked and explained in plain words. | Every station gets the cheapest catalog build that truly meets its needs, with correct totals, order dates and plain reasons for refused requests. |
| What holds it back | The memo is dense with technical figures for a non-computer reader, and a few checks, such as laptop USB ports, are left open. | The memo is dense in places, with some technical figures a non-computer reader must work through, and the sizing sheet is very wide. | The memo is dense in places for a non-computer reader, and the one-degree heat margin on the airflow PC appears only in the workbook. |
| Why this grade | The right machine is chosen for all eight groups, the totals and order dates hold up, refused requests are explained politely, and purchasing can order from the workbook. Most professionals would miss at least one trap. | The purchases, prices and order dates hold up against the catalog and sizing rules. Refused requests are explained fairly, add-ons stay out of the total, and purchasing can order straight from the workbook. Most professionals would miss something here. | The sizing, prices and order dates I checked hold up, and it avoids the traps in the files. Kathryn can take the five-page memo to her meeting, and purchasing can order straight from the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Equipment choices, prices and order dates hold up. The laptop modems sit outside the total, but they are priced, recommended and flagged openly, as the request asked for upgrades, so the meeting can simply approve them.
- **Nothing** (the middle answer). The PCs suit each lab, and prices and order dates agree throughout. The laptop modems sit outside the total, but the memo's first page prices and recommends them, so the meeting can approve them without any rewriting.
- **25 minutes**. The computer choices, reasons and order dates hold up. But the field laptops leave out modems Billy wanted included, so the amount going to the capital meeting is \$810 short and the order list is incomplete.
  - Add the three factory-fitted cellular modems to the field laptops in the memo and order lists, remove them from the add-ons, and correct the totals to \$14,820 and \$67,959. (25 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Add a factory-fitted modem to each field laptop in the parts and order lists, remove the add-on, and correct the costs, totals and wording in workbook, memo and message.
- **35 minutes** (counts). Move the three modems from the optional extras into the laptop order in the workbook, then correct the field cost, grand total and wording throughout the memo and cover message.
- **40 minutes**. Add a modem to each field laptop in the parts and order lists, remove the add-on, and correct costs, totals and wording throughout the workbook, memo and cover message.

### Confirmed mistakes

Mistakes that matter:

1. The three field laptops are listed without cellular modems, which appear only as an \$810 add-on. Billy's notes said to include them, and they can only be factory-fitted. The field cost should be \$14,820 and the total \$67,959, not \$14,010 and \$67,149. *(reasoning or advice)*

The verdict: The equipment choices, sizing, prices and order dates hold up, and the memo is clear for a non-specialist. The one fault is leaving the field laptops' cellular modems out of the parts list and total, so the request is \$810 short.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every station is sized against each rule with live formulas, matched to the right catalog parts, and explained in plain words to a non-computer reader. | Every station is correctly sized against the rules, with slots, drive wear, heat and order dates checked and explained in plain language. | Every station is sized correctly against the guide, slots and drive wear included, and explained in plain words a non-computer reader can take into the meeting. |
| What holds it back | The field laptop modems Billy said to include sit outside the total as an \$810 option, so the field cost and the capital request are understated. | The field laptop modems Billy said to include are left out of the parts list and total, understating the request by \$810. | The field laptops' cellular modems are left out of the total as an \$810 add-on, though Billy's notes said to include them. |
| Why this grade | Thirteen of fourteen-odd hard sizing traps are handled correctly, with a clear memo and orderable parts list. The modem miss is about one percent of the total, openly flagged and priced, so it is fixed in minutes. | The PC choices, prices and dates hold up, and refusals are explained kindly and clearly. The one real mistake, leaving out \$810 of modems, is openly flagged and quick to fix before the meeting. | All 14 PCs are the right choice, with correct order dates, clear reasons and an order-ready parts list. The one real miss, \$810 of modems kept out of the total, is openly flagged, priced and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independently sized all 14 stations from the intake form, log, software list and LC-014 (data rate, retention, TBW, memory, temperature, network load): my results match the Sizing tab.
- Checked every base unit, card, drive and UPS against catalog slots, electrical widths, port counts, memory limits and temperature ratings: all the builds fit and pass.
- Compared the workbook's copied catalog prices and lead times with the source catalog: no differences.
- Re-added every station, group and order-date total: \$67,149 holds in the memo, message, Summary, Parts list and Orders by date.
- Recomputed the order-by dates (swap date less longest lead less 2 weeks), weekdays and the three-working-days claim: all correct.
- Recomputed the log statistics (95th percentile CPU, peak committed memory, hours over 70%, data written, peak graphics use, SND-1 working-day average of 89%): all match.
- Recomputed the alternatives and options costs (\$10,640 Xeon, \$5,230 T210 for CMP, \$5,225 yearly desktops, \$810 modems, \$1,640 spare drive): correct.
- Looked for cheaper catalog builds that meet every need at each station: found none. The UPS-1500 choice rests on a load estimate that is disclosed.
- Checked the memo's quotations, names, refused requests and reasons against the intake form and walk-through notes: they agree.
- Traced formulas in the Sizing, Summary, Parts list and Orders by date tabs: live, correct ranges, and the reconciliation line is zero.
- Looked at the page images of the memo and workbook: readable, five pages, nothing overlapping or missing.

Inspector 2:

- Sized all 14 stations independently from the intake form, log, software list and LC-014 (memory, cores, write speed, space, TBW, temperature, network, mirror and UPS rules). Every recommended build meets its need.
- Recomputed the performance log: 95th percentile CPU, peak committed memory, hours over 70% CPU, hours over fitted memory, data written, and the two missing hours. All match the Log summary tab, and the memo's 89% sound chamber figure holds.
- Compared all 47 catalog items in the workbook with the FY27 catalog for price and lead time. No differences.
- Re-added every station, group, order-date and grand total. \$67,149 ties across the memo, message, Summary, Parts list and Orders by date.
- Recalculated each order-by date as swap date less longest lead less 2 weeks. All are right, all fall on Mondays, and all are within the catalog price window.
- Checked slots and ports for every card against electrical width and fit: PSY two slots, SND double-width card, CMP x8 host card, AIR x4 10GbE card, DYN two PCI cards. All fit.
- Looked for cheaper catalog builds for each station (FX-80, C110, T210 for CMP, 2 TB stripe for AIR, Tuffline Lite). Each fails at least one stated need, as the Alternatives tab says.
- Repriced the alternatives: Xeon for AIR \$10,640, SND with 24 GB card \$6,133, T210 for CMP \$5,230, yearly desktops \$5,225. All correct.
- Traced the Sizing, Summary, Orders by date and Options formulas. Ranges and references are correct, and the check rows test what they claim.
- Checked the memo for coverage: every group has what, why, cost and order date. Turned-down requests are explained, and options are priced outside the total. It runs five pages.
- Viewed the memo pages and most of the workbook pages as images. Nothing is clipped, overlapping or unreadable in a way that loses information.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total for all 14 machines is \$67,959 before sales tax, using the lowest-cost configuration that meets every need. By group: PSY \$3,546 (2 x \$1,773), SND \$4,403, CMP \$11,455, LIF \$6,410 (2 x \$3,205), AIR \$5,820, DYN \$3,690, ANL \$17,815 (\$4,040 + \$4,040 + \$9,735), FLD \$14,820 (3 x \$4,940).
   - The work **differs, and the work is wrong**: Work totals \$67,149; it leaves out \$810 of field modems Billy's notes said to include. Other groups match.
2. CMP-1: FHW-410 workstation, MEM-W128, two SSD-U7 mirrored, GPU-04, UPS-1500. 48 ch x 1 MS/s x 2 B = 96 MB/s, 2.07 TB per 6 h run, 2,074 TB in 5 years (2,592 TBW with margin), 5.18 TB usable needed. A mirrored 4 TB client drive (2,400 TBW) fails on both life and space. The PXIe host card needs a x8 electrical slot. The Xeon has no built-in graphics, so a display card is needed. Memory: 57.3 GB peak x 1.25 = 71.6 GB, so 128 GB.
   - The work **agrees**
3. AIR-1: FHD-210 tower, MEM-T128, two SSD-M4 striped, GPU-20, NIC-10. Each camera is 995 MB/s (7.96 Gb/s, 80% of a 10 Gb/s link), 1,991 MB/s together, so 2,986 MB/s sustained is needed. Two 4 TB drives give 3,400 MB/s. One week held x 1.25 = 6.72 TB. The current log is at 240 frames/s and understates the need. The Xeon workstation she asked for is not needed.
   - The work **agrees**
4. SND-1: FHD-210 tower, MEM-T64, two SSD-M4 (8 TB), GPU-16, NIC-1, one MON-27. 76 ch x 102.4 kS/s x 4 B = 31.1 MB/s, 37.4 GB per run, 150 runs held x 1.25 = 7.00 TB. CPU 95th percentile is about 95% because maps run on the processor; the new graphics card fixes that. 64 map channels need 16 GB of graphics memory. The 128-mic array is unfunded, so a 24 GB card is at most a separately priced option.
   - The work **agrees**
5. LIF-1 and LIF-2: FHR-150 fanless box, two SSD-S480 mirrored, UPS-DC each. 52 C measured + 5 C = 57 C, which only the 60 C units meet; the cabinet also rules out rack gear and dust rules out fans. Four built-in isolated serial ports cover the four loops. Two 90-day runs are 149 GB, 187 GB with margin. Disposable desktops (35 C rating) are turned down.
   - The work **agrees**
6. DYN-1: FHI-320 with one SSD-S960, the only catalog unit with the two 5 V PCI slots. 43 C needed against a 50 C rating; 4 weeks held x 1.25 = 864 GB. PSY-1 and PSY-2: FHD-110, SSD-M1, NIC-1, SER-2, UPS-750 each, with a separate instrument network port and card-based serial; the N97 mini PC is cheaper-looking but its processor is not supported.
   - The work **agrees**
7. ANL-1 and ANL-2: FHD-210, MEM-T128, SSD-M4, two MON-27 each (peaks 97.4 and 88.6 GB x 1.25 = 121.8 and 110.8 GB). ANL-3: FHW-410, MEM-W256, SSD-M4, GPU-04, two MON-27 (171.2 GB x 1.25 = 214 GB, above the tower's 128 GB limit). Large graphics cards are turned down: log shows GPU use under 2% and no scripts use gpuArray. FLD-1 to -3: FHL-500, BAT-500, SER-U, LTE-500 each (46 C + 5 = 51 C, 1,200 nit screen, IP66, 6 h per battery at full brightness).
   - The work **differs, and the work is wrong**: Analyst PCs match; field laptops lack the LTE-500 modem, offered only as an add-on.
8. Order-by dates (swap window less longest lead less 2 weeks): SND-1 Nov 9, 2026; ANL-3 Nov 9; DYN-1 Nov 16; CMP-1 Nov 23; ANL-1 and ANL-2 Nov 30; PSY-1 Dec 7; LIF-1 Dec 7; AIR-1 Dec 7; PSY-2 Dec 21; LIF-2 Jan 4, 2027; FLD Feb 15, 2027. If ANL is ordered as one lot, Nov 9 governs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
