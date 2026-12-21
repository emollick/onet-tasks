# Update the weekly inbound railcar pipeline report

[All jobs](../../../README.md) › [Office support](../../README.md) › [Cargo and Freight Agents](../README.md) › everyday assignment for O\*NET task 20271

> **O\*NET task:** Track delivery progress of shipments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Track 34 inbound plastic-resin railcars from trace data and yard records, work out when each will arrive, and report which are late and what can cover them. |
|:---|:---|
| Employer (invented) | Frankford Polymer Distribution Co., Philadelphia, PA |
| To hand over | Excel workbook with four tabs: pipeline, exceptions, arrivals and closed cars |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **FRANKFORD POLYMER DISTRIBUTION CO.**  
> **MEMO**
>
> **To:** Traffic desk  
> **From:** Theresa Harper, Traffic Manager  
> **Cc:** Arthur Harris, Marisol Kaplan  
> **Date:** Monday, April 13, 2026  
> **Re:** This week's railcar pipeline report
>
> Patrick is out until the 20th, so the Monday pipeline report is yours this week. I need it by noon. Arthur, Marisol and I go through it car by car on the 1:00 call.
>
> Make it the same workbook as last week's, same four tabs, same columns: Pipeline, Exceptions, Arrivals, Closed. As of 07:00 this morning. Every open car goes on, plus the orders with no car yet.
>
> What you have:
>
> - Last week's report (April 6)
> - This morning's trace export
> - Marisol's open rail orders, run this morning. Some need dates moved last week, so use hers.
> - Larry's track sheet from 06:30
> - Patrick's handoff from Friday, with the open traces and what customers told him
> - The rail desk sheet, which has the ETA rules, the running days and what counts as an exception
>
> Put your effort into Exceptions. For each one I want what happened and what we do next, in a couple of lines. Where a car is going to be late, tell me if another car can cover it and which one, so Marisol can decide on the call. If nothing covers it, say so and give me the next best thing.
>
> Keep comments on the Pipeline tab short, and only where there is something to say.
>
> Send back one Excel file, Pipeline_Report_2026-04-13.xlsx. It gets printed for the yard office, so set it up to print landscape like last week's.
>
> T.H.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Open\_Rail\_Orders\_2026-04-13.xlsx](inputs/Open_Rail_Orders_2026-04-13.xlsx) · Excel workbook, 9 KB
- [Pipeline\_Report\_2026-04-06.xlsx](inputs/Pipeline_Report_2026-04-06.xlsx) · Excel workbook, 15 KB
- [RailTrace\_CLM\_export\_20260413\_0645.csv](inputs/RailTrace_CLM_export_20260413_0645.csv) · CSV table, 55 KB
- [Rail\_Desk\_Handoff\_2026-04-10.docx](inputs/Rail_Desk_Handoff_2026-04-10.docx) · Word document, 37 KB
- [Rail\_Desk\_Sheet.pdf](inputs/Rail_Desk_Sheet.pdf) · PDF, 6 KB
- [Track\_Sheet\_2026-04-13.xlsx](inputs/Track_Sheet_2026-04-13.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pipeline\_Report\_2026-04-13.xlsx](output/Pipeline_Report_2026-04-13.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Theresa,
>
> This week's pipeline report is ready: `output/Pipeline_Report_2026-04-13.xlsx`. It shows 27 cars open, 3 orders with no car, 7 cars closed and 7 exceptions. Five of the exceptions are LATE.
>
> **No cover**
> - **Burlington, SHPX 463522** (ETA Fri 4/17, need 4/15): This is the off-route car at Oak Island. They'll only take this lot, and they can run through Thursday. We need a train from Conrail today, or the ETA goes to Mon 4/20.
> - **Lehigh, UTCX 49318** (ETA Mon 4/20, need 4/17): The car is still sitting at Atlanta. Next best is one truckload off Tri-County's TILX 630771, if Tri-County agrees. If 49318 doesn't leave today, the ETA goes to Wed 4/22.
>
> **Swaps for Marisol to decide**
>
> | Late order | Cover | Then |
> |---|---|---|
> | Brandywine RO-26-0146, need 4/16 | NCHX 621533 (stock), due Wed 4/15 | NCHX 621508 goes to stock |
> | Norristown RO-26-0163, need 4/21 | CEFX 31977 (Camden's), due 4/20 | Camden gets UTCX 49405, due 4/24, need 4/29 |
> | Norristown RO-26-0193, need 4/30 | ACFX 59031 (stock), due 4/27 | That order's car goes to stock |
>
> - CSXT still can't find UTCX 49405. If it stays lost, ACFX 59031 is Camden's only fallback, and it can't cover both orders.
>
> **The other two exceptions** are Keystone cars held in the yard. Both still make their dates if they come in as ordered, today and Wednesday.
>
> **For Arthur:** Five cars are due Wednesday. I count six open spots if the cars due empty by Tuesday are pulled and spots 9 and 10 are back. Without those two it's four, and GACX 9113 can wait. Six more cars are due Mon 4/20.
>
> **Please note**
> - "Prepared by" is blank for you to fill in.
> - Case status is as of Patrick's Friday note, and the trace shows no movement since on those four cars. I haven't called the railroads or customers.
> - The Lehigh plan assumes about 45,000 lb a truckload.
> - Where the trace and Larry's sheet disagree, I used Larry's. ACFX 57391 is spotted and CEFX 31865 is empty.
> - Marisol's order sheet still lists the seven closed orders.
> - I narrowed the margins, widened a few columns and added a page footer. Each tab prints on one landscape page.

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

- **Nothing**. Every open car and order is listed, the arrival dates I checked follow the desk's rules, and each late car has a workable cover or fallback. It matches last week's layout and prints properly. Only the preparer's name is blank.
- **Nothing** (counts). Every open car and order is there, and dates match the trace, track sheet and desk rules. Each problem car has a sound cover plan or next-best step. It prints landscape and is ready for the 1:00 call.
- **Nothing**. All four tabs are there, the arrival dates I checked follow the desk's rules, and each late car has a workable cover or fallback. It prints landscape like last week's. Only the preparer's name is blank.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report is ready to use: every open car, arrival date and closed car matches the source files. Each late shipment has a workable substitute car, or a plain statement that none exists with a sensible fallback. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every late car gets a workable answer: a named cover car checked against the other customer's date, or a sensible fallback with a deadline. | For every late order it names a workable cover car or the next best step, and checks the swap does not hurt the other customer. | For every late car it names a workable cover car or the next best step, and checks that no other customer is made late. |
| What holds it back | Some exception entries run longer than the couple of lines requested, and the "Prepared by" name is left blank. | Some cover notes are dense for a live call, and the "Prepared by" line is left blank. | The Exceptions notes run longer than a couple of lines, "Prepared by" is blank, and the two out-of-service track spots are never mentioned. |
| Why this grade | The dates, statuses and exceptions follow the desk's rules, with no significant error found. It avoids swaps that would hurt another customer and gives practical fallbacks, so the manager can run the call from it. | The arrival dates I checked follow the desk rules, all seven problem orders are listed with every reason, and the proposed swaps work. It matches last week's format and is ready for the 1:00 call; most desks would miss something. | The dates follow the desk's rules, all seven problem shipments are caught, and the swaps hold up, including one spare car that two customers might need. Most experienced clerks would slip somewhere in this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every open car and order is listed, arrival dates follow the desk's rules, and each late car has a workable cover or fallback. It matches last week's layout and prints cleanly, so it can go straight to the call.
- **Nothing** (counts). Car positions match the railroad trace, the arrival dates I checked follow the desk's rules, and each late order has a workable cover or fallback. It matches last week's layout and prints landscape, ready for the 1:00 call.
- **Nothing**. The arrival dates I checked follow the desk's rules, the late cars are caught with workable swaps or fallbacks, and the workbook matches last week's layout and prints landscape. It can go straight to the 1:00 call.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report is accurate and ready for the call: every car, arrival date and late flag matches the source files. It names workable cover for three late orders, says plainly where none exists, and gives sensible next steps. No errors were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every late car gets a correct, workable cover decision, including the knock-on effect on the other customer and a dated fallback. | Every late car gets a workable cover or fallback that checks lot restrictions, the other customer's date and what happens if the plan slips. | Each late order gets a workable cover car or fallback, checked against customer limits, with deadlines, case numbers and knock-on effects. |
| What holds it back | Exceptions entries run longer than the couple of lines asked for, and the one-page Pipeline tab prints very small. | Some exception entries run past the couple of lines asked for, and the Pipeline tab prints very small on one letter page. | Exceptions entries run longer than the couple of lines requested, and the Pipeline tab prints small. |
| Why this grade | The arrival dates and late flags I checked follow the desk's rules, all seven problem cars are caught, and the swaps hold up. Most experienced clerks would miss one of these traps in a morning. | The arrival dates I checked follow the desk's rules, all seven problem shipments are caught, and the swap proposals hold up. It warns that one spare car cannot rescue two orders, which many would miss. | Every car, date and exception I checked matches the records and house rules. The swap proposals work, including one stock car that cannot cover two orders. The manager could run her 1:00 call straight from it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Yard ETA, ETA, prior ETA, change, days to spare and vs-need for all 27 cars and 3 no-car orders from the trace, track sheet, running-day tables and switch rules: all match.
- Compared order, PO, customer, grade, net lbs, shipper, origin, route, ship date and need date with the 4/13 open order sheet: no differences. The moved need dates (4/14, 4/17, 4/22, 4/29) are picked up.
- Checked last event, location, road, time and hours since event against the latest trace record for each car: all match.
- Checked track-sheet precedence: ACFX 57391 is shown as spotted and CEFX 31865 as closed, both correct.
- Applied every exception trigger (LATE, NO MOVE, BAD ORDER, OFF ROUTE, CP over 2 days, SLIP): the same 7 lines result, with the right reasons on each.
- Tested each cover proposal and fallback date against grade, spot date, need date and the other customer's need: all hold, including the Tri-County load count and the 'if it doesn't leave today' dates.
- Compared case numbers and customer statements with Patrick's handoff: correct.
- Recomputed the Arrivals tab by switch day, grade, car count, pounds and car numbers: all match, 22 cars and 4,247,820 lb.
- Recomputed the Closed tab: 7 cars, with days to spot, days on spot and made-need all correct.
- Checked the message's counts and its Wednesday track-room figure (six spots, four without 9 and 10): correct.
- Rendered the workbook to PDF: four tabs, each on one landscape letter page, with no clipped text in the Comment column or on the Exceptions tab.

Inspector 2:

- Rebuilt all 30 Pipeline rows in code from the order sheet, trace, desk-sheet day table and last week's report: no differences in order data, last event, hours, Yard ETA, ETA, prior, change, need or days to spare
- Applied the special ETA rules by hand (sitting cars from 4/13, bad order from the 4/15 release, CP cars by Larry's order-in day, no-car orders from estimated ship date): all match
- Applied every exception test to every open car and order: the same 7 exceptions, with all the reasons that apply
- Checked each cover proposal for grade, lot limits, ETA against both customers' need dates and stock-first: 621533, 31977 and 59031 all work, and no car covers Lehigh or Burlington
- Checked the 'if it doesn't leave by' dates (4/20, 4/22, 4/24, 4/29): all follow from the running days and switch days
- Checked the Tri-County load count (45% of 57391 plus 630771, at about 45,000 lb a load): about 6 loads, or 5 after one goes to Lehigh, as stated
- Compared case numbers, customer statements and track sheet facts with the handoff and Larry's sheet: all match
- Re-added the Arrivals counts, grades and pounds: 22 cars and 4,247,820 lb, correct
- Checked the 7 Closed cars against the trace and track sheet for spotted and empty dates, day counts and made-need: correct
- Checked the message's counts and Wednesday track room (6 open spots, or 4 without spots 9 and 10): correct
- Rendered the workbook to PDF: four tabs, same columns as last week, one landscape letter page each, no clipped text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Open and closed: 27 cars open (18 in transit, 1 bad order, 1 at yard, 2 CP, 5 spotted) plus 3 orders with no car (RO-26-0193, 0196, 0199). 7 cars closed: ACFX 57214, TILX 645038, GACX 8846, UTCX 49172, SHPX 463307, CEFX 31865, ACFX 58840, all spotted by need date. CEFX 31865 is closed and ACFX 57391 is spotted 4/10 on the track sheet only; the trace has not caught up.
   - The work **agrees**
2. Late: 4 cars and 1 order. NCHX 621508 ETA Mon 4/20 vs need 4/16 (release 4/15 + 4 days = 4/19, next switch 4/20). UTCX 49318 ETA 4/20 vs 4/17 (sitting at Atlanta, 4/13 + 6 = 4/19). UTCX 49405 ETA Fri 4/24 vs 4/21 (sitting at New Orleans, 4/13 + 9 = 4/22, a switch day, so the next one). SHPX 463522 ETA Fri 4/17 vs 4/15 (sitting at Oak Island, 4/13 + 3 = 4/16). RO-26-0193 ETA Fri 5/1 vs 4/30 (4/14 + 15 = 4/29, a switch day, so the next one).
   - The work **agrees**
3. Cover: NCHX 621508 (Brandywine) by STOCK car NCHX 621533, ETA 4/15. UTCX 49405 (Norristown) by a swap with Camden's CEFX 31977, ETA 4/20, since Camden's need moved to 4/29 and 49405 arrives 4/24. RO-26-0193 (Norristown) by STOCK car ACFX 59031, ETA 4/27, with the new car then refilling stock on 5/1 against a 5/4 need.
   - The work **agrees**
4. No cover: SHPX 463522, because Burlington will only take that lot (GACX 9113, same grade, ETA 4/15, is ruled out), so press Conrail and NS for a train and warn Burlington of a possible gap after 4/16. UTCX 49318, because every other PH-0350 car is Tri-County's or arrives later; next best is a truckload or two for Lehigh from Tri-County's TILX 630771 or ACFX 57391, if Marisol can arrange it.
   - The work **agrees**
5. Exceptions tab has 7 entries: the five late ones plus CEFX 31902 (CP 4 days, slipped 5 days to 4/15, still makes 4/17) and SHPX 463415 (CP 3 days, slipped 3 days to 4/13, still makes 4/15). Slips on the late cars against last week: 621508 +5, 49318 +5, 49405 +4, 463522 +4.
   - The work **agrees**
6. Arrivals, 22 cars still to be spotted, 4,247,820 lbs: Mon 4/13 2 cars, Wed 4/15 5, Fri 4/17 2, Mon 4/20 6, Wed 4/22 1, Fri 4/24 4, Mon 4/27 2. Monday 4/20 is the heaviest switch.
   - The work **agrees**
7. Against need, the 27 open cars are 11 OK, 7 TIGHT, 4 LATE and 5 SPOTTED. The tight ones are SHPX 463415, TILX 630771, ACFX 58902, CEFX 31902, ACFX 57466, GACX 9158 and CEFX 32040. Need dates that changed since last week: ACFX 58902 to 4/17, ACFX 57466 to 4/22, CEFX 31977 to 4/29, UTCX 49260 to 4/14.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
