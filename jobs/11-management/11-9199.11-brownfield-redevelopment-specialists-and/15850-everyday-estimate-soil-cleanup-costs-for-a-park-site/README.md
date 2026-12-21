# Estimate soil cleanup costs for a park site

[All jobs](../../../README.md) › [Management](../../README.md) › [Brownfield Redevelopment Specialists and Site Managers](../README.md) › everyday assignment for O\*NET task 15850

> **O\*NET task:** Estimate costs for environmental cleanup and remediation of land redevelopment projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a cost estimate workbook for digging out, hauling away and replacing contaminated soil on a half-acre Los Angeles lot planned as a park. |
|:---|:---|
| Employer (invented) | Pueblo Verde Land Trust, Los Angeles, CA |
| To hand over | Excel workbook with takeoff, estimate and basis tabs |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **23 minutes**, so 95.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 23 minutes, 27 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruben Ramirez <rramirez@puebloverdelandtrust.org>  
> **To:** Samir Armstrong <sarmstrong@puebloverdelandtrust.org>  
> **Date:** Monday, July 13, 2026, 9:12 AM  
> **Subject:** Cleanup cost estimate for Whitlock
>
> Morning Samir,
>
> Can you put together the cleanup cost estimate for 2916 Whitlock? Mesa Crest's Phase II is in and it's a dig-and-haul job: four areas, then clean fill back in. Yasmin takes the site budget to the board on the 21st and the cleanup line is still blank. Thursday would be great.
>
> One Excel workbook, the usual three tabs:
>
> - **Takeoff:** area by area. Cubic yards, what kind of waste it is, tons, truckloads, fill, samples, field days.
> - **Estimate:** line by line with quantity, unit, price and where the price came from. Subtotals, contingency, then one budget number with a low and a high.
> - **Basis:** a page, tops. What you assumed, what's in and out, and what could move the number most. Yasmin will read this one, so keep it plain.
>
> Keep the formulas live. I'll be poking at quantities once Mesa Crest starts the workplan.
>
> Figure the whole thing happens in one go in January 2027.
>
> Attached:
>
> - Whitlock_Phase_II_report.pdf: the report, with the site plan on the last page
> - Whitlock_soil_results.xlsx: all the lab numbers. Mesa Crest didn't sort the soil by waste type, so that's you.
> - Harbor_Basin_quote_HB-26-0731.pdf: hauling and disposal, from William
> - PVLT_cleanup_unit_prices.xlsx: our price list. The second tab has how we do escalation, field days, contingency and so on.
> - Noah_park_budget_split.eml: what Noah's already carrying in the park budget
>
> Thanks, this one's a good lot. I'd love to see it happen.
>
> Ruben

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Harbor\_Basin\_quote\_HB-26-0731.pdf](inputs/Harbor_Basin_quote_HB-26-0731.pdf) · PDF, 3 KB
- [Noah\_park\_budget\_split.eml](inputs/Noah_park_budget_split.eml) · email, 1 KB
- [PVLT\_cleanup\_unit\_prices.xlsx](inputs/PVLT_cleanup_unit_prices.xlsx) · Excel workbook, 11 KB
- [Whitlock\_Phase\_II\_report.pdf](inputs/Whitlock_Phase_II_report.pdf) · PDF, 161 KB
- [Whitlock\_soil\_results.xlsx](inputs/Whitlock_soil_results.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Whitlock\_cleanup\_cost\_estimate.xlsx](output/Whitlock_cleanup_cost_estimate.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ruben,
>
> The Whitlock cleanup estimate is ready, in one workbook with your three tabs. **The number for Yasmin's cleanup line is \$740,000, with a low of \$630,000 and a high of \$965,000.** That is \$618,000 of cost plus our 20% contingency, with the work done in January 2027.
>
> **How the soil sorted**
>
> | Soil | Waste type | Tons | Loads |
> |---|---|---|---|
> | Area A, top 2 ft | RCRA hazardous (lead) | 237 | 11 |
> | Area A, 2 to 4 ft, and all of B | California-only hazardous (lead) | 519 | 24 |
> | Area C pit | Non-hazardous, petroleum | 222 | 11 |
> | Area D | Non-hazardous, metals (arsenic) | 80 | 4 |
>
> In all, 661 cubic yards go out and the same volume of import comes in. Another 239 cubic yards of clean soil from the Area C slopes gets stockpiled and put back. The job runs 18 field days.
>
> **To settle before the 21st, if you can**
> 1. **State hazardous waste fee:** is \$65 a ton still right? It's our own carry number, and it adds \$49,000 before contingency.
> 2. **Area B, for Mesa Crest:** what defines the west edge? Figure 1 shows no step-out boring on that side. If the lead runs the 15 feet to the property line, it adds about \$39,000. Area D also has no boring on its east side, 2 feet from the line.
>
> **What to watch**
> - **Area A layers:** the price depends on digging and loading the two layers separately. If the lower layer has to go as RCRA, add about \$65,000. The workplan should spell this out.
> - **Schedule:** Harbor Basin's prices hold through March 31, 2027. The April lab data is good for waste profiles until mid-April. January works, but a long slip would hit both.
> - **Not carried:** I put in no rain days and no truck waiting time (\$140 an hour after the first hour).
>
> **Judgment calls**
> - The low and high are figured on the unrounded total, then rounded once. Working from the rounded \$740,000 would make the high \$960,000.
> - The stockpile and import fill tests are priced at standard turnaround. Only the after-dig samples are rushed.
>
> Inputs are blue on yellow, and changes carry through all three tabs. If a quantity passes a price-list limit, such as 1,500 cubic yards dug, a check on the Takeoff tab flags it.
>
> The file is `output/Whitlock_cleanup_cost_estimate.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 2 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The \$740,000 budget and its range follow the site report, the hauling quote and the trust's own pricing rules, and the formulas work. The two wording slips change neither the budget nor any decision.
- **Nothing** (counts). The budget and range follow the report, quote and price list, and the formulas are live. The loosely worded hauling line and one typed date note change neither the budget nor what the board decides.
- **Nothing**. Quantities, waste types, prices and the \$740,000 budget agree with the report, quote and price list. The loose "hauling" label and one typed date note change neither the budget nor any decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary page says a 10% rise in hauling prices adds \$23,000. That figure covers hauling and disposal together; hauling alone would add about \$8,000. The line should say "hauling and disposal prices". *(wording)*
2. The schedule note "18 days runs to January 28" is typed text, though the sheet says everything except the marked inputs is a formula. It is right today but stays at 18 days when changed quantities lengthen the job. *(does not work)*

The verdict: A sound, usable estimate: the soil is sorted correctly, quantities and prices trace to the files, and the \$740,000 budget holds up. Two small slips remain: a risk line that says hauling but includes disposal, and a schedule note that does not update.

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
| What it does best | It sorts the lead soil correctly into federal and California hazardous waste and carries that through live formulas to a sound \$740,000 budget. | It sorts the soil correctly into four waste types, splits Area A into two layers, and carries that through live formulas to a sound \$740,000 budget. | It sorts the soil correctly by waste type and layer, then carries live quantities through to a sound \$740,000 budget with a clear range. |
| What holds it back | A few labels are loose: the "hauling prices" risk also includes disposal, and the January 28 finish note will not update. | The Basis page blames "hauling prices" for a \$23,000 risk that actually covers hauling and disposal together. | The board page calls a combined hauling and disposal price rise "hauling prices", and one schedule note will not update when quantities change. |
| Why this grade | The budget number is right, avoids the traps in the files, and follows the trust's own pricing rules. The one-page summary is plain enough for the board, with priced risks most estimators would leave vague. Only harmless wording slips remain. | The budget follows the trust's own pricing rules, avoids double-counting the park budget, and stays adjustable. The one-page summary is plain and puts dollar figures on the main risks. Only two harmless wording slips were found. | The budget number is right, the traps in the files were avoided, formulas are live, and the one-page summary is plain with priced risks. Only a loose label and one typed note need fixing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The budget, low and high are right and follow the land trust's own rules, the soil is sorted correctly, and the totals recalculate. The faults are loose wording in a few notes and would not change the board's decision.
- **Nothing** (the middle answer). The budget, range, soil sorting and quantities are right and follow the trust's own rules and the live quote. The faults are loose wording and a few typed figures that match today's numbers and change no decision.
- **Nothing**. The budget, low and high are right and follow the trust's own rules, quote and lab results. Quantities recalculate. The remaining faults are loose wording and a few typed notes, which would not change the board's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - On the Basis page, change "Hauling prices rise 10%" to "Hauling and disposal prices rise 10%"; the \$23,000 already matches that wording and stays. (2 minutes)
  - Replace the typed fee, escalation rate, Area A depths and finish date in the Basis, Takeoff and Estimate wording with formulas linked to the inputs, then test by changing each. (20 minutes)
- **23 minutes** (counts)
  - On the Basis page, reword the line to say "Hauling and disposal prices rise 10%", after checking that the \$23,000 behind it covers both. (3 minutes)
  - Replace the typed fee, escalation rate, Area A depths and finish date with formulas tied to the inputs, then change each input to test that the wording follows. (20 minutes)
- **27 minutes**
  - On the Basis page, change "Hauling prices rise 10%" to "Hauling and disposal prices rise 10%"; the \$23,000 figure and its formula stay as they are. (2 minutes)
  - Replace the typed fee, escalation rate, Area A depths and finish date with formulas tied to the inputs, wherever they appear, then change each input to test it. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Basis page says a 10% rise in hauling prices adds \$23,000. That figure covers hauling and disposal together; hauling alone would add about \$8,400. The line should say "hauling and disposal prices". *(wording)*
2. The message says changes carry through all three tabs, but some figures are typed text: the \$65 fee, 4% escalation, Area A layer depths and the 18-day finish date. Change those inputs and the board-facing page contradicts its own totals. *(does not work)*

Slips that would do no harm:

1. The message and Basis page say all 239 or so cubic yards of reusable clean soil come from the Area C slopes. About a third is the clean top 3 feet over the pit. The quantity and cost are right. *(wording)*

The verdict: The \$740,000 budget is sound: soil sorting, quantities, prices and contingency all check out against the source files. The plain-language page needs small repairs: one price risk is mislabelled, and several typed figures will not update when inputs change.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It sorts the soil correctly by waste type and carries every quantity through live formulas to a correct, traceable \$740,000 budget. | It sorts the soil correctly by layer and waste type, then carries every quantity and price through live formulas to a sound \$740,000 budget. | It sorts the soil correctly by waste type and carries it through a fully traceable, live estimate to a sound \$740,000 budget. |
| What holds it back | The board page labels a combined hauling and disposal increase as hauling alone, and some typed figures will not update when inputs change. | The board page mislabels a combined hauling and disposal increase as hauling only, and some typed text will not update when inputs change. | The board page labels a hauling-and-disposal increase as hauling alone, and a few typed figures there will not update when inputs change. |
| Why this grade | The budget, range and waste sorting are right and follow the trust's own rules. It also prices the real risks and spots a gap in the testing. The faults are wording fixes that leave the total unchanged. | The budget, range, waste sorting and quantities hold up against the source files, and the risks are priced usefully. One mislabeled risk line and a few fixed text entries need quick fixes but leave the budget unchanged. | The budget, range, quantities and prices hold up against the source files, and the risks are priced and explained plainly. The mislabelled hauling line and a few typed figures are quick fixes that leave the total unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the whole estimate out independently from inputs/ before comparing: \$617,553 before contingency, \$741,063 with it, so \$740,000 / \$630,000 / \$965,000. All match the submission.
- Volumes: A 148.1 + 148.1 cy, B 175.9, C 138.9, D 50.0, for 661.1 cy out. Area C clean soil by exact integration of the 1:1 cut is 239.0 cy. All match.
- Waste typing checked against every lab row. A 0-2 ft has TCLP 9.4-38.4 (RCRA). A 2-4 ft and B have TCLP under 5 and STLC over 5 (California only). C and D are non-hazardous. The maximums, minimums and sample counts typed into the sorting table are correct.
- Loads 11/24/11/4 = 50, samples 47 + 9 including duplicates, 3 stockpile and 3 import tests, 18 field days, and the PID, flagger and water truck days all match the price list rules.
- Prices, price dates, newer-of-two choices, straight-line escalation months, the unescalated quote and state fee, 12% fuel, 4 profiles, 35 manifests and the 3% bond line all match the sources.
- Scope against Noah's email: whole-lot paving removal and fill to the soil surface are in. Topsoil, fence and park items are out. Correct.
- Figure 1: no step-out west of Area B (about 15 ft to the line) or east of Area D (2 ft). The Area C cut stays inside the lot and clear of Area D. The claims are true.
- Recalculated the workbook in LibreOffice with changed fee, depths, widths, soil weight, waste type, field month and contingency. Budget, range, days and checks respond correctly, but some text on Basis and Takeoff does not.
- What-if figures recomputed. The arithmetic holds, but the wording of the 10% price-rise line on Basis does not match what was calculated.
- Page images: all 7 pages are readable and Basis fits on one page.

Inspector 2:

- Built the estimate independently from inputs/: \$617,553 before contingency, \$741,063 with 20%. This matches the workbook to the dollar; budget \$740,000, low \$630,000, high \$965,000.
- Checked volumes: A 148.1 + 148.1 cy, B 175.9, C pit 138.9, D 50.0, clean Area C soil 239.0 (sloped-pit formula). All match.
- Checked waste sorting against every lab result in the dig layers (sample counts, highs and lows, TCLP/STLC/total limits). All correct.
- Checked tons, whole loads (11/24/11/4), sample counts with duplicates, import and stockpile tests, and the 18 field days. All match the price-list rules and the Phase II.
- Checked every unit price, price date, escalation month count and live-quote price against the price list and the Harbor Basin quote. The newer of each duplicate price was used and the state fee was not escalated. All correct.
- Checked scope against Noah's email: whole-lot paving removal and fill to soil surface are in; topsoil, new fence and fence removal are out. Correct.
- Recalculated in LibreOffice with changed depths, dimensions, soil weight, waste type, contingency and an April 2027 date. Totals flowed through, the limit checks fired and there were no formula errors.
- Recomputed the six what-if amounts. The arithmetic is right; the label on the hauling one does not match what it calculates.
- Checked the message's claims on Figure 1 boring gaps (Area B west side, 15 ft; Area D east side, 2 ft), quote expiry, lab data age and the January calendar. All true.
- Viewed all seven page images. Nothing is cut off or overlapping, and the Basis fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Waste types: Area A 0-2 ft is RCRA hazardous (every lead TCLP is 9.4 to 38.4 mg/L, over 5.0). Area A 2-4 ft and all of Area B are California-only hazardous (lead STLC 8.7 to 44.1 mg/L, over 5.0; TCLP 3.1 or less). Area C is non-hazardous petroleum soil. Area D is non-hazardous arsenic soil (max total 61.8 mg/kg, STLC 1.6 mg/L, under 5.0).
   - The work **agrees**
2. Soil to export: 148.1 cy RCRA, 324.1 cy California hazardous (148.1 from A, 175.9 from B), 138.9 cy petroleum, 50.0 cy arsenic; 661.1 cy total. At 1.6 tons/cy: 237.0, 518.5, 222.2 and 80.0 tons; 1,057.8 tons total. At 22 tons a load, rounded up by stream: 11, 24, 11 and 4 loads; 50 total.
   - The work **agrees**
3. Area C open cut: 25 by 30 ft bottom, 8 ft deep, 1:1 slopes to a 41 by 46 ft top, is about 378 cy. Less 138.9 cy of impacted soil leaves about 239 cy of clean soil to stockpile, test (3 samples) and reuse. Import fill is 661.1 cy x 1.7 = about 1,124 tons.
   - The work **agrees**
4. After-dig samples: A 5 floor + 9 wall, B 5 + 10, D 3 + 10 = 42 lead/arsenic plus 5 duplicates = 47. C 2 + 6 = 8 TPH plus 1 duplicate = 9. All carry the 50% 48-hour rush.
   - The work **agrees**
5. Field days: mobilize 1, demo 4 (4,800 sf slab + 14,280 sf asphalt at 5,000 sf/day), overburden 1, export 5, lab wait 2, fill 4 (900 cy at 250/day), demobilize 1 = 18. Dig and fill days = 10.
   - The work **agrees**
6. Hauling and disposal at the Harbor Basin quote, not escalated: disposal \$120,604, hauling \$62,670, 12% fuel \$7,520, four profiles \$1,800, 35 manifests \$1,225 = about \$193,820. State hazardous waste fee: 755.6 tons x \$65 = about \$49,111, not escalated.
   - The work **agrees**
7. Other subtotals, escalated 4% a year straight line from price date to January 2027: contractor work about \$242,300 plus 3% bonds and insurance about \$7,270; monitoring, lab, consultant, permits and agency about \$124,400.
   - The work **agrees**
8. Subtotal about \$616,900, 20% contingency about \$123,400, total about \$740,300: budget \$740,000, low about \$630,000 (-15%), high about \$960,000 (+30%). Small differences in partial days or PID days move this only by a few thousand dollars.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
