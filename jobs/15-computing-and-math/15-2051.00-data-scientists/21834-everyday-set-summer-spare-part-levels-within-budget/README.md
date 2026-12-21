# Set summer spare-part levels within budget

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21834

> **O\*NET task:** Propose solutions in engineering, the sciences, and other fields using mathematical theories and techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which aircraft spare parts a regional airline should buy for summer so that shortages are as low as possible within a \$2.4 million budget. |
|:---|:---|
| Employer (invented) | Palo Verde Airlines, Phoenix, AZ |
| To hand over | Excel workbook, three-page Word technical note, and the solving script |
| Time a person needs from scratch | **26 hours** (three estimates: 25, 26, 27) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Valdez, Director, Operations Analytics <beverly.valdez@flypaloverde.com>  
> **To:** Hassan Evans <hassan.evans@flypaloverde.com>  
> **Date:** Tuesday, March 10, 2026, 8:14 AM  
> **Subject:** Summer rotables: proposal for pool levels, due noon March 18
>
> Hassan,
>
> Guadalupe Harris takes the summer rotables buy to the capital committee on Friday, March 20. MPS-07 sets each part on its own to a 95% fill rate, and that bill is far above the \$2,400,000 we have. I want a proposal that sets levels for the whole pool at once: the purchases that give the lowest total priority-weighted expected shortage for June through August within that figure.
>
> Conditions:
>
> - Every NO-GO part reaches a fill rate of at least 90%.
> - No level drops below what we own.
> - POs release April 1. Buy only what can be in stores by June 1, in the quantities quoted.
> - I want the true optimum, not a ranked list cut off at the budget.
>
> Take demand, turn times and weights as MPS-07 defines them.
>
> Send me:
>
> 1. **Excel workbook.** All 44 parts: summer demand, turn time, mean units in repair, level today and proposed, fill rate and expected shortage before and after, quantity and cost. A buy list by supplier that Natalie White can turn into POs. A comparison of today's levels, the 95% rule (priced at the quotes, ignoring availability) and your plan. Results for budgets from \$1.5M to \$4.0M in \$250,000 steps.
> 2. **Technical note, Word, three pages at most,** for Guadalupe and Natalie. State the model, its assumptions, why it suits this problem and what the plan buys us. Show whether the removals support the Poisson assumption; if a part departs from it, say what that does to its level. Show how the plan holds if turn times run 20% long. One chart: shortage against budget.
> 3. **The script** you solved it with, so we can rerun it in the fall.
>
> The note and the workbook must agree to the unit and the dollar.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MPS-07\_Rotable\_Spares\_Levels\_RevC.pdf](inputs/MPS-07_Rotable_Spares_Levels_RevC.pdf) · PDF, 7 KB
- [fleet\_flight\_hours.xlsx](inputs/fleet_flight_hours.xlsx) · Excel workbook, 14 KB
- [removals\_2024-03\_to\_2026-02.csv](inputs/removals_2024-03_to_2026-02.csv) · CSV table, 153 KB
- [repair\_orders\_2024-03\_to\_2026-02.csv](inputs/repair_orders_2024-03_to_2026-02.csv) · CSV table, 150 KB
- [rotable\_parts\_master.xlsx](inputs/rotable_parts_master.xlsx) · Excel workbook, 9 KB
- [spares\_status\_2026-02-28.csv](inputs/spares_status_2026-02-28.csv) · CSV table, 2 KB
- [summer\_2026\_quotes.xlsx](inputs/summer_2026_quotes.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rotable\_pool\_levels.py](output/rotable_pool_levels.py) · Python code, 19 KB
- [Summer\_2026\_rotables\_plan.xlsx](output/Summer_2026_rotables_plan.xlsx) · Excel workbook, 75 KB
- [Summer\_2026\_rotables\_technical\_note.docx](output/Summer_2026_rotables_technical_note.docx) · Word document, 124 KB

Summer\_2026\_rotables\_technical\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Summer_2026_rotables_technical_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Summer_2026_rotables_technical_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> I've attached the workbook, the three-page technical note and the script. The proposal is to buy **79 units across 39 parts for \$2,399,500**. It meets all your conditions on the MPS-07 measure, with one caution on the engine FADEC below.
>
> | | Today | 95% rule | Plan |
> |---|---|---|---|
> | Cost at the quotes | \$0 | \$4,678,150 | \$2,399,500 |
> | Priority-weighted expected shortage | 8.79 | 0.26 | 1.36 |
> | NO-GO parts below 90% fill (of 20) | 18 | 0 | 0 |
>
> This is the true optimum. Two independent exact methods gave the same shortage at every budget. A ranked list cut off at the budget ends slightly worse, at 1.362 against 1.357. The note and the workbook take their figures from the same run.
>
> **Before Friday's committee**
> - **The engine FADEC probably misses your 90% floor in practice.** Its removals come in clusters, so I estimate 87% fill at the proposed level of 5, not the 93% that Poisson gives. Holding 90% takes a sixth unit. Only two are quoted and the plan buys both, so Natalie would need another source. At the quoted price that is \$118,500 beyond the budget.
> - **Some GO-IF parts stay thin.** The integrated drive generator, air cycle machine and weather radar end near 50% fill. The APU FADEC stays at 49% because its 75-day lead misses June 1.
> - **If turn times run 20% long, shortage rises to 2.62.** That is still 81% below what today's levels would give, but eight NO-GO parts slip below 90%, the lowest to 84.8%. One more of each except the FADEC would fix that for \$354,300. I tested protecting the floor within the \$2.4M, and it left more shortage overall, so I don't recommend it.
>
> **Assumptions to confirm**
> - Levels owned are the February 28 figures. The files show no spares already on order, so I counted none. Natalie should confirm before releasing POs.
> - I dated the note March 18 and put it out from Operations Analytics, with no author named.
>
> For the fall, change the settings at the top of the script. They cover files, dates, budget and the summer-only rule for hot-season parts. It writes plain result tables, not this formatted workbook.
>
> Files are in output/:
> - Summer_2026_rotables_plan.xlsx
> - Summer_2026_rotables_technical_note.docx
> - rotable_pool_levels.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 0 |
| Without it | 50 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The plan is the true best buy, meets every condition, and the note, workbook and script agree. The script's two gaps affect only much lower budgets and one side calculation, which the workbook already shows.
- **Nothing** (the middle answer). I reran the script and it reproduced the workbook's purchases, with matching totals in the note. The budget and conditions are met. The script's two gaps do not affect this summer's decision or the orders.
- **Nothing**. Note and workbook agree, every condition is met, and I reran the script and got the same plan. The script's two gaps touch only much smaller budgets and a side calculation, already disclosed, not the March purchase.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Make the script skip the longer-repair-time comparison plan when none is affordable, say so in the results, still save the main plan, and test it at low budgets. (15 minutes)
  - Have the script run its unused clustering calculation for the engine FADEC, save fill rates, shortages and the adjusted 1.53 total in the results file, and check them against the note. (35 minutes)
- **50 minutes** (counts)
  - Make the script skip the longer-repair-time comparison plan when the budget cannot cover it, say so in the results, and still save the main plan; then test at low budgets. (15 minutes)
  - Have the script run its existing clustered-removals calculation for the engine FADEC, save fill rates, shortages and the adjusted 1.53 total in the results file, and check them against the note. (35 minutes)
- **60 minutes**
  - Make the script skip the longer-repair-time comparison plan, with a clear message, when the budget cannot cover it, then test that low budgets still save the main plan. (20 minutes)
  - Have the script run its existing clustered-removals calculation for the engine FADEC, save fill rates, shortages and the adjusted total in the results file, and check them against the note. (40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The script crashes and saves nothing if the budget is set to about \$1.8M or less, although valid plans exist from \$1,414,160. A side calculation for longer repair times has no answer there, and the script should skip it and still deliver the main plan. *(does not work)*
2. The script contains the calculation for clustered engine FADEC (engine control computer) removals but never runs it. A fall rerun will not reproduce the note's 87% fill rate warning or the 1.53 adjusted shortage; the script should calculate and save them. *(missing)*

The verdict: The purchase plan is sound: 79 units for \$2,399,500 is the true best buy, and the note and workbook agree and state the risks. The weakness is the script for the fall rerun, which crashes at lower budgets and omits the engine FADEC clustering results.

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
| What it does best | It finds the proven best \$2,399,500 purchase plan, meets every condition, and warns plainly that engine FADEC cover is weaker than the standard measure shows. | It delivers a cross-checked optimal plan of 79 units for \$2,399,500 and openly warns that clustered engine FADEC removals leave that part below the floor. | It finds the proven best purchase plan within budget, checks it by a second method, and matches note, workbook and script to the dollar. |
| What holds it back | The script never runs its clustered-FADEC calculation and stops without output at budgets near \$1.8M or below, so the fall rerun needs a fix. | The script never runs its clustered FADEC calculation and crashes at budgets near \$1.8M or less, so a fall rerun needs fixing. | The script never runs its clustered engine FADEC calculation and stops at budgets near \$1.8M or less, so the fall rerun needs a fix. |
| Why this grade | The plan is optimal, reruns to the same dollar, and comes with an order-ready buy list and a clear three-page note. The script's two faults affect later reruns, not this week's decision. | The plan meets every condition, the script reproduces its main figures, and the buy list is ready for purchase orders. The script faults affect later reruns, not this month's decision. Most professionals would deliver less. | The plan is correct, follows the company standard and is ready for the committee and purchasing. It openly flags the one part whose cover is overstated. The script faults affect later reruns, not this decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I reran the script: it reproduced the plan, costs and shortages, and note and workbook agree. The engine computer warning is clearly stated. The script leaves out that side calculation but still flags the part, so nothing blocks use.
- **Nothing** (the middle answer). Rerunning the script reproduced the plan, and the note and workbook agree. The engine computer warning is stated clearly. The script doesn't print that one estimate, but still flags the part's unusual removals, so nothing changes for the committee.
- **Nothing**. The script reruns cleanly and reproduces the plan's figures; buy list, workbook and note agree, and every condition is met. The engine computer warning is stated clearly. The script's missing clustering printout changes no decision now, and its outputs still flag that part.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Make the script run its clustering calculation for every part failing the randomness test, report true fill rate and level needed in results and on-screen warning, then check against the note.
- **45 minutes** (counts). Make the script run its unused clustering calculation on parts failing the randomness test, report adjusted fill and level needed, print a warning, then rerun to match the note.
- **45 minutes**. Make the script run its clustering calculation on every part failing the randomness test, report adjusted fill and level needed, warn below 90%, then rerun to match the note.

### Confirmed mistakes

Mistakes that matter:

1. The script never runs its own calculation for clustered removals. A fall rerun will show the engine FADEC passing at 93% and omit the note's main warning: about 87% fill, with a sixth unit needed. It should calculate and report this automatically. *(does not work)*

The verdict: The plan is the true best buy: 79 units for \$2,399,500, with note, workbook and script agreeing and risks stated plainly. The one gap is that rerunning the script does not reproduce the engine FADEC warning.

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
| What it does best | It finds the proven best purchase plan within budget and plainly warns that the engine FADEC will probably still miss the 90% floor. | It finds the true best purchase plan, checks it by a second exact method, and warns that the engine FADEC probably misses the 90% floor. | It finds and cross-checks the true optimum, and openly warns that the engine FADEC likely misses the 90% floor. |
| What holds it back | The script defines the clustered-removals calculation but never runs it, so a fall rerun would silently omit the FADEC warning. | The script defines the clustered-removals calculation but never runs it, so a fall rerun would show the FADEC passing without the warning. | The script defines the clustered-removal calculation but never runs it, so a fall rerun would not report the FADEC shortfall. |
| Why this grade | The script reran cleanly and matched the note and workbook to the dollar. Every condition is met and the buy list is ready to use. The script's missing cluster check affects the fall rerun, not this decision. | The script reran cleanly and matched the note and workbook to the dollar. Every condition is met, and the awkward FADEC finding is stated openly. The rerun gap affects the fall, not this week's decision. | The plan meets every condition, the script reruns to the same dollar, and the note and workbook agree. The FADEC risk is clearly flagged. The script's missing step affects the fall rerun, not this week's decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt demand, turn time, mean in repair and owned levels for all 44 parts from the raw files under MPS-07: all match the workbook (reason codes, dash-number merging, hot-season months, E170/E175 effectivity, closed orders only).
- Solved the allocation with my own dynamic programme: 79 units, \$2,399,500, weighted shortage 1.35712, with the same quantities on every part.
- Checked the conditions: all 20 NO-GO parts at or above 91.2% fill, no level below owned, quoted quantities respected, RPC6410-2 (84 days) and AFC-4960-5 (75 days) correctly excluded.
- 95% rule: 132 units, \$4,678,150, 10 units not obtainable by June 1. Confirmed.
- Ran the submitted script: it finishes in 7 seconds, its two solvers agree at all 12 budgets, and its output matches the workbook and the note.
- Ran the script with changed settings (non-summer review, different PO date and budget): it worked.
- Recalculated the workbook in LibreOffice: every figure unchanged, no formula errors.
- Buy list: supplier subtotals, quote references, conditions, prices, arrival dates and total agree with the quotes and the parts plan.
- Poisson test: pool ratio 1.02 (p 0.32), FADEC 2.23 (p 0.001), TCAS 1.63 (p 0.03), the other 42 parts 0.57 to 1.48. Confirmed.
- FADEC: clustered fill rates of 86.6%, 91.8% and 95.1%, the four bursts (21 of 27 removals) and the replay (25 of 27 covered) all confirmed.
- Turn times 20% long: 2.62 against 13.81, the eight NO-GO parts named, \$354,300 to restore them, the hedged plan and the 55.8-day limit all confirmed.
- Summer turn-time difference of +1.3% and TCAS fill of 91% at the recent rate both reproduced.
- Note: three pages, one readable chart whose points match the budget table, and figures that agree with the workbook and the message.
- Looked over the page images of the workbook and the note: no overlapping or cut-off content found.

Inspector 2:

- Rebuilt demand, turn time, mean units in repair and levels owned for all 44 parts from the raw files under MPS-07: every figure matches the workbook.
- Solved the \$2.4M problem with my own dynamic programme: 79 units, 39 parts, \$2,399,500, weighted shortage 1.3571. Identical to the plan, so it is the true optimum.
- Checked today's levels (8.79) and the 95% rule (132 units, \$4,678,150, 0.26, 10 units not obtainable by June 1): all correct.
- Ran the submitted script on inputs/: it finishes cleanly and reproduces the plan, the scenarios, the 20% stress and all budget steps in the workbook and note.
- Budget steps \$1.5M to \$4.0M: the submitted shortages and spends are within budget and agree with my independent solve to within its \$50 rounding.
- Checked the conditions: NO-GO floor (lowest 91.2%), no level below owned, quoted quantities and lead of 61 days or less are all met.
- Turn times 20% long: 2.62, eight NO-GO parts below 90%, and \$354,300 for one more unit of each except the FADEC all confirmed.
- Poisson check: dispersion ratios, p-values, TCAS 18 then 5 removals with 91% fill, FADEC bursts, negative binomial table and 25 of 27 replay all confirmed.
- Buy list: supplier, quote reference, condition, price, quantity, dates, subtotals and total agree with the quotes file.
- Traced the workbook formulas and compared note, workbook and message: the figures agree to the unit and the dollar.
- Viewed every page of the note (three pages, one chart) and the workbook: all readable, nothing overlapping or cut off.
- Searched the script and its output file for the clustered FADEC figures: the function exists but is never called.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Optimal plan at \$2,400,000: 79 units for \$2,399,500; priority-weighted expected shortage falls from 8.794 today to 1.357 (unweighted 18.41 to 3.73; NO-GO parts alone 4.91 to 0.43). Follows from counting UNS/SCH/CON removals, combining dash numbers, summer-only rates for HOT SEASON parts, planned 37,290 E175 + 6,140 E170 hours over 92 days, mean removal-to-receipt turn time, Poisson units in repair, then an exact integer optimization. The next-best distinct plan is about 0.002 worse.
   - The work **agrees**
2. Optimal buy list: 782140-5 x1, FCV4410-02 x3, RF2208-1 x3, CPC-7130-11 x1, OFV6021-4 x2, SVO-3345-2 x2, VHF-900-017 x2, ACP2650-3 x3, IDG-40-118 x2, GCU1172-6 x2, BTY-27-44A x6, TRU3390-1 x1, PDU8804-7 x1, SFE-2116-3 x2, EPC6407-5 x2, SPC6422-9 x1, FQP-175-03 x1, FQP-170-01 x1, FBP1940-2 x1, EMP5060-4 x1, EDP5044-8 x2, WHC-3021-2 x2, DU-1310-203 x4, BCU4470-6 x2, WST0915-1 x4, NSM4408-3 x2, IRU-4200-07 x1, ADP2015-12 x2, WXR-880-4 x1, RAX-550-3 x2, BSV7716-2 x3, FAV7730-1 x2, ASG4905-3 x3, PSM-5270-1 x1, FDC-7300-22 x2, FMU7318-4 x2, ATS8010-6 x3, CFM2541-1 x2, LLB3340-2 x1. No purchase: FDC-5518-2, RPC6410-2, TCS-9400-2, AFC-4960-5, OVN2530-2.
   - The work **agrees**
3. Quotes with lead time over 61 days (April 1 to June 1) cannot be used: RPC6410-2 rudder PCU (84 days) and AFC-4960-5 APU controller (75 days). The rudder PCU already meets the NO-GO floor at 94.0%.
   - The work **agrees**
4. Current MPS-07 rule (each part at 95%): 132 units, \$4,678,150, weighted expected shortage 0.264. It also asks for units that cannot be had in time or quantity on six parts: IDG-40-118, RPC6410-2, WXR-880-4, ASG4905-3, AFC-4960-5, FDC-7300-22.
   - The work **agrees**
5. Meeting the 90% floor alone takes 35 units and \$1,414,160; today 18 of the 20 NO-GO parts are below 90%, after the plan none is (lowest is FMU7318-4 at 91.2%).
   - The work **agrees**
6. Budget curve (weighted expected shortage at the optimum): \$1.50M 3.618; \$1.75M 2.564; \$2.00M 1.997; \$2.25M 1.573; \$2.50M 1.245; \$2.75M 1.002; \$3.00M 0.820; \$3.25M 0.692; \$3.50M 0.590; \$3.75M 0.509; \$4.00M 0.448.
   - The work **agrees**
7. Turn times 20% longer with the plan held: weighted expected shortage rises to 2.617 and eight NO-GO parts slip below 90% (FDC-5518-2, EPC6407-5, EDP5044-8, DU-1310-203, IRU-4200-07, ADP2015-12, FDC-7300-22, FMU7318-4), lowest FMU7318-4 at 84.8%. Restoring every floor would cost \$1,920,500 in floor purchases and need three FADECs where only two are quoted.
   - The work **agrees**
8. Poisson check: monthly counts adjusted for flight hours (and for season on HOT parts) give a pooled variance-to-mean index near 1.02 (p about 0.32), so Poisson holds overall. FDC-7300-22 engine FADEC stands out (index about 2.2, p about 0.001); with a negative binomial of that spread its fill rate at the proposed level of 5 is about 87% rather than 93%, and 90% would need level 6, one more than the two quoted units allow.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
