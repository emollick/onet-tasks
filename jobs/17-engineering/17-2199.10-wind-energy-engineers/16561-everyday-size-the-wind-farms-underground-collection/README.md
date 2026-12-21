# Size the wind farm's underground collection cables

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Wind Energy Engineers](../README.md) › everyday assignment for O\*NET task 16561

> **O\*NET task:** Design underground or overhead wind farm collector systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the cheapest cable sizes that pass every design limit for a 27-turbine wind farm's underground collection system, and issue the calculation, cable schedule and material takeoff. |
|:---|:---|
| Employer (invented) | Amite River Constructors, Inc., Power & Renewables Division, Baton Rouge, LA |
| To hand over | Excel workbook with sizing calculation, cable schedule and takeoff |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Ray, Collection Systems Lead  
> **To:** Jordan Ellis  
> **Date:** Monday, November 9, 2026, 7:52 AM  
> **Subject:** 4173 Tensas Flats: size the 34.5 kV collection cable, CAL-012 Rev A
>
> Jordan,
>
> Routing is frozen at Rev C. I need the 34.5 kV underground collection cable sized for all 30 segments on the five feeders. Hand it back as one Excel workbook, 4173-E-CAL-012 Rev A, by noon Thursday.
>
> Work to the design criteria, Rev 2. Section 11 lists what goes in the workbook. I want all of it: basis, segment calculation, feeder summary, cable schedule and material takeoff.
>
> - Every segment passes every limit in the criteria, and I can see the margin.
> - Sizes are the cheapest set that passes. Where you go above the ampacity size, show which limit made you do it.
> - Live formulas. If I change a size on the calculation sheet, the voltage, losses, schedule and takeoff must follow.
> - The cable schedule goes to Mark Harrison at Tensas Flats Wind on Friday as it stands, so set it up to print clean on 11x17.
> - Rosa Ortega reserves mill time from your takeoff. The 1000 and 1250 kcmil are at 30 weeks, so those footages have to be right the first time.
> - Dwight Gardner needs charging kvar and full-load current by feeder. Put them in the feeder summary. His fault levels are in his email of November 5.
>
> Use the source values as issued. Do not round in the middle of the calculation.
>
> Attached:
> - Design criteria, 4173-E-DC-001 Rev 2
> - Route table, 4173-C-TBL-004 Rev C
> - Routing plan, 4173-E-101 Rev C
> - Cable data sheet, CWC-WL35-26
> - Thermal resistivity report, DB26-0917
> - Dwight's email with bus fault levels
> - Budget prices, November 6
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4173-C-TBL-004\_RouteTable\_RevC.xlsx](inputs/4173-C-TBL-004_RouteTable_RevC.xlsx) · Excel workbook, 10 KB
- [4173-E-101\_RoutingPlan\_RevC.pdf](inputs/4173-E-101_RoutingPlan_RevC.pdf) · PDF, 51 KB
- [4173-E-DC-001\_CollectionDesignCriteria\_Rev2.docx](inputs/4173-E-DC-001_CollectionDesignCriteria_Rev2.docx) · Word document, 40 KB
- [4173\_collection\_budget\_prices\_2026-11-06.csv](inputs/4173_collection_budget_prices_2026-11-06.csv) · CSV table, 2 KB
- [CWC-WL35-26\_CableDataSheet.pdf](inputs/CWC-WL35-26_CableDataSheet.pdf) · PDF, 44 KB
- [DB26-0917\_ThermalResistivity.pdf](inputs/DB26-0917_ThermalResistivity.pdf) · PDF, 111 KB
- [Gardner\_34.5kV\_bus\_fault\_levels\_2026-11-05.eml](inputs/Gardner_34.5kV_bus_fault_levels_2026-11-05.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4173-E-CAL-012\_RevA\_CollectionCableSizing.xlsx](output/4173-E-CAL-012_RevA_CollectionCableSizing.xlsx) · Excel workbook, 101 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> CAL-012 Rev A is ready as one workbook with everything in criteria section 11. All 30 segments pass every limit, and cable at order quantity comes to \$2,768,810 at the November 6 prices. No cheaper set passes, with or without waste and rounding. An independent optimization on installed footage gave the same set.
>
> **Tightest margins**
>
> | Limit | Worst case | Allowed | Where |
> |---|---|---|---|
> | Ampacity | 396.4 A | 402.1 A | C5-1 |
> | Voltage rise | 2.440% | 2.50% | T01 on F2 |
> | System losses | 1.0887% | 1.10% | 13.8 kW to spare |
> | Conductor fault | 10.19 kA | 13.60 kA | C3-6 |
> | Neutral fault | 9.6 kA | 11.63 kA | 1/0 and 4/0 |
>
> F2 has almost no room. About 750 ft more plan length on C2-1 would break the voltage limit.
>
> **Above the ampacity size:** five segments go from 1/0 to 4/0.
> - **Short circuit:** C5-2
> - **Voltage rise:** C2-5 and C4-4
> - **System losses:** C3-3 and C3-5
>
> **For Rosa**
>
> | Size | Order, ft | Reels |
> |---|---|---|
> | 1/0 AWG | 68,000 | 18 |
> | 4/0 AWG | 117,000 | 33 |
> | 500 kcmil | 106,000 | 45 |
> | 1000 kcmil | 59,000 | 27 |
> | 1250 kcmil | 84,000 | 42 |
>
> The cable has to be ordered on cut-length reels. On full 2,500 ft reels, 59,000 ft of 1000 kcmil is fewer than 24 reels, and the runs need 27. I added a Reel Plan sheet with the cut lengths and splice positions; all splices clear the bores.
>
> **For Dwight**
>
> | Feeder | Full-load current, A | Charging, kvar |
> |---|---|---|
> | F1 | 475.6 | 836.1 |
> | F2 | 475.6 | 1,239.7 |
> | F3 | 396.4 | 916.3 |
> | F4 | 396.4 | 680.2 |
> | F5 | 396.4 | 508.2 |
>
> Current is at 0.95 power factor and 1.00 pu voltage, without cable charging. Total charging is 4,180.5 kvar.
>
> **Before it goes out**
> 1. The "Checked" box on the schedule and the revision record is blank and needs your checker.
> 2. Send Mark only the Cable Schedule sheet, which prints on one 11x17 page. Other sheets carry budget prices.
> 3. How far did T21 and T22 move at Rev C? The thermal survey used Rev B and allows shifts up to 1,000 ft within the same soil unit. C4-4 and C4-5 would still pass ampacity at the worst soil value on the data sheet.
> 4. The ICEA fault constants are standard values I supplied, not from your documents. Please have the checker confirm them.
>
> **An option, not in the workbook:** the shared three-circuit trench at the substation forces 1250 kcmil on F1 and F2. Giving F1 its own trench for those 1,835 ft would drop 1250 kcmil entirely and save about \$103,000 in cable, less the cost of the extra trench. Routing is frozen, so I left it alone, but it matters before the 1250 is reserved.
>
> Files are in /work/output:
> - 4173-E-CAL-012_RevA_CollectionCableSizing.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rerun gave the same 30 sizes, lengths, losses and cost, and test size changes carried through. The order footages and owner's schedule are sound. Six loosely worded reason labels change nothing anyone orders or builds.
- **Nothing** (counts). I re-ran the cable selection independently and got the same sizes and cost. Every limit passes, order footages are right and the schedule prints on one clean page. The six loose reason labels change no size, quantity or decision.
- **Nothing**. An independent recalculation found the same cheapest set of cable sizes, all limits pass, and order quantities follow the rules. Six labels describe the reason for a size loosely, but no size, footage or owner-facing page changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Six segments (C1-3, C2-2, C4-2, C4-3, C5-1, C5-3) are labelled as sized by soil resistivity or earth temperature. The turbine current alone already requires those sizes, so the label should say design current. Sizes and quantities are unaffected. *(reasoning or advice)*

The verdict: The cable sizes are the cheapest set that passes every limit, the order footages are right, and the workbook recalculates when a size changes. The only fault is that six segments name the wrong reason for their size, which changes no size or quantity.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It finds the cheapest cable set that passes every limit, and shows which limit forced each of the five upsized segments. | It finds the cheapest cable set that passes every limit and shows, segment by segment, the margin and what forced each larger size. | It finds the cheapest cable set that passes every limit, with margins shown and formulas that carry size changes through to the order quantities. |
| What holds it back | Six segments name soil resistivity or earth temperature as the sizing cause when turbine current alone already required that size. | Six segments are labelled as sized by soil or earth temperature when turbine current alone already requires that size. | Six segments name soil or earth temperature as the sizing reason when turbine current alone required that size. |
| Why this grade | All 30 segments pass with visible margins, the formulas are live, and long-lead footages can be ordered from. It adds a reel plan and proof of lowest cost that most engineers would skip. Only a few labels are off. | Sizes, footages and costs are right, formulas are live, and the owner's schedule prints cleanly on one sheet. It adds a reel plan and proof of lowest cost that most engineers would skip. Only harmless labels are off. | All 30 segments pass, the cost choice is proven, and long-lead footages are right. The owner's schedule prints cleanly, and a reel-cutting plan goes beyond the request. The only confirmed slip is a few labels that change nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Sizes, footages, limits, feeder figures and the owner's schedule are complete and hold up. Some labels name a soil or trench factor where load alone sets the size, but they still correctly say ampacity and change nothing ordered or built.
- **Nothing** (counts). The cable sizes, quantities, currents and charging figures check out, and an independent search found the same cheapest set. The schedule prints cleanly on one page. A few loosely worded reasons for sizes change nothing anyone orders or builds.
- **Nothing**. Cable sizes, footages, limits and the owner's schedule are right and complete. A few labels name a secondary reason for a size, but they change no size, order quantity or figure anyone will act on.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Set by" column blames earth temperature, soil or shared trenching for seven cable sizes. On six, the load current alone requires that size; on C3-1 the slough bore requires it too. The sizes are right. *(reasoning or advice)*

The verdict: The workbook picks the cheapest cable sizes that pass every limit. Its order quantities, feeder figures and live formulas all check out, and the schedule prints cleanly on one page. The only flaw is a column that misstates why seven sizes were needed.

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
| What it does best | It finds the cheapest cable set that passes every limit and shows, segment by segment, the margin and which limit forced each larger size. | It finds the cheapest cable set that passes every limit, shows each margin, and proves it with live formulas and a recorded search. | It finds the cheapest cable set that passes every limit, with live formulas, visible margins and dependable order footages backed by a reel plan. |
| What holds it back | The "Set by" column blames soil, earth temperature or shared trenching on several segments where load current alone already requires that size. | The "Set by" column credits soil, earth temperature or shared trenching for several sizes that load current alone would require. | The "Set by" column credits soil, earth temperature or trenching for some sizes that the load current alone already requires. |
| Why this grade | Sizes, quantities and feeder figures are right, and the workbook recalculates when a size changes. The owner's schedule prints cleanly on one page. The reel plan and cost-saving option go beyond usual practice; the only slip is harmless labelling. | All 30 cable sizes and the long-lead footages are right, the owner's schedule prints on one sheet, and the reel plan and trench-saving option go beyond usual practice. The only confirmed slip is harmless labelling. | All 30 cable sizes are right and proven cheapest, the owner's schedule prints on one clean page, and order quantities are sound. It also flags reel-cutting and cost-saving points most engineers would miss. Its labelling slip is harmless. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says giving F1 its own trench would drop 1250 kcmil entirely and save about \$103,000. It does not say that this needs other size changes. Changing only C1-1 and C2-1 to 1000 kcmil fails the voltage and loss limits. The \$103,000 case also needs C2-4 and C4-3 raised from 4/0 to 500 kcmil. It would also raise the 30-week 1000 kcmil order from 59,000 to about 142,000 ft. The message mentions only the effect on the 1250 reservation.
  - Dropped: Re-optimizing confirms 1250 kcmil drops out and \$102,592 is saved. The claim is true, net of the other upsizes; detail on an unrequested option isn't owed.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 30 segments from the inputs: lengths, turbine counts, currents, derating, voltage rise, losses, fault current and charging. All match the workbook.
- Searched the sizes against every limit. The issued set is the cheapest on installed footage (\$2,692,391.19) and at order quantity (\$2,768,810). The runner-up sets in Size Selection part C also match.
- Recounted the takeoff: cable 68,000 / 117,000 / 106,000 / 59,000 / 84,000 ft, 75 splices, 165 T-bodies, 15 terminations, 24 arresters, 3 cabinets, total \$2,871,461. All correct.
- Checked reel counts (18/33/45/27/42), cut lengths and splice positions against the bores. All correct, and no splice falls in a bore.
- Checked the feeder summary for Gardner: full-load amps and charging kvar by feeder. Correct.
- Changed sizes on Segment Calc in five trials and recalculated. Voltage, losses, checks, schedule and takeoff all followed, failures were flagged, and there were no formula errors.
- Compared inputs on Basis and Data with the criteria, data sheet, soil report, Gardner's email and the price file. They match.
- Rendered the workbook to PDF. The Cable Schedule prints on one clean 11x17 page with nothing cut off.
- Checked the message's figures: margins, about 750 ft of spare length on C2-1, and C4-4 and C4-5 passing at 150 °C-cm/W. All hold.
- Re-ran the optimization with F1 in its own getaway trench. The \$103,000 saving holds (\$102,592), but only with two other segments upsized.

Inspector 2:

- Rebuilt the sizing from the criteria, route table, data sheet, geotech Section 5 and fault email: installed lengths (140,809 ft per phase), design currents and derated ampacities match all 30 segments checked
- Enumerated every passing size combination per feeder against the system loss limit: same cheapest set, \$2,692,391.19 installed and \$2,768,810 at order quantity. Ranks 2 to 6 also match
- Voltage rise (F2 2.440% at T01), system losses (1,322.74 kW, 1.0887%), conductor withstand (13.60 kA for 1/0) and neutral withstand (11.63 kA): all reproduced
- Charging kvar and full-load current by feeder: all five match, total 4,180.5 kvar
- Takeoff: order feet 68,000 / 117,000 / 106,000 / 59,000 / 84,000, 75 splices, 165 T-bodies, 15 terminations, 24 arresters and 3 cabinets all match. Unit prices and lead times match the CSV
- Reel plan: cut lengths fit the maximum reels, reel counts are correct, and splices fall outside all four bores
- Live formulas: changed four sizes on Segment Calc and recalculated in LibreOffice. Voltage, losses, schedule, reels and takeoff all followed, with no errors
- Cable Schedule prints on one 11x17 landscape page, with nothing clipped and no prices shown
- Message claims: the 750 ft margin on C2-1, the C4-4 and C4-5 check at 150 °C-cm/W, and the \$103,000 separate-trench saving all reproduced
- 'Set by' labels: removed the named derating factor and re-sized. Seven ampacity labels name a factor that does not set the size

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design current is 79.27 A per turbine (4.5 MW, 34.5 kV, 0.95 pf), so F1 and F2 carry 475.6 A at the bus and F3, F4 and F5 carry 396.4 A. Losses use 75.31 A per turbine (unity pf).
   - The work **agrees**
2. Derated ampacity is base x resistivity x sqrt((90-T)/70) x depth x grouping. Examples: 1250 kcmil in TS-3, Unit 2 = 526.4 A (F1 and F2 homeruns at 90.4%); 1000 kcmil there = 482.2 A, which fails the 95% limit for 475.6 A. 4/0 in Unit 1 = 237.5 A, too small for three turbines; 4/0 in a bore = 232.9 A, so C3-2 needs 500 kcmil.
   - The work **agrees**
3. Ampacity alone gives 1,442.7 kW losses (1.187%), and voltage rises of 2.61% at T01, 2.55% at T21 and 2.89% at T22, so losses and voltage both fail. It also leaves 1/0 on C5-2, where the fault at JB-5 is about 15.0 kA against a 1/0 withstand of 13.6 kA at 8 cycles.
   - The work **agrees**
4. Lowest-cost passing set: 1250 kcmil on C1-1, C2-1; 1000 on C1-2, C3-1, C4-1; 500 on C1-3, C1-4, C2-2, C2-3, C3-2, C4-2, C5-1, C5-3, C5-4; 4/0 on C1-5, C2-4, C2-5, C2-6, C3-3, C3-5, C4-3, C4-4, C5-2, C5-5; 1/0 on C1-6, C2-7, C3-4, C3-6, C4-5, C5-6.
   - The work **agrees**
5. Five segments go from 1/0 to 4/0 above ampacity size: C5-2 for fault withstand, C2-5 and C4-4 for voltage rise, C3-3 and C3-5 for losses. Installed cable cost (before waste) is \$2,692,391. The next cheapest passing set costs \$2,699,268.
   - The work **agrees**
6. Final losses are 1,322.7 kW, 1.089% of 121.5 MW (limit 1,336.5 kW). Highest voltage rise is 2.44% at T01 on F2. Others: F1 2.04%, F3 1.90%, F4 2.36%, F5 1.60%. Smallest neutral withstands 11.6 kA against 9.6 kA.
   - The work **agrees**
7. Charging at 34.5 kV: F1 836, F2 1,240, F3 916, F4 680, F5 508 kvar; total 4,181 kvar.
   - The work **agrees**
8. Cable order footage with 2% waste, rounded up to 1,000 ft: 1/0 68,000; 4/0 117,000; 500 kcmil 106,000; 1000 kcmil 59,000; 1250 kcmil 84,000. Also 75 splices (4/0 3, 500 18, 1000 18, 1250 36), 165 T-bodies, 15 outdoor terminations, 24 elbow arresters, 3 junction cabinets. Takeoff total at budget prices is about \$2,871,461.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
