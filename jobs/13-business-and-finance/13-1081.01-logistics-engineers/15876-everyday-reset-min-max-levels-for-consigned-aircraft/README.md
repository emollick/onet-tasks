# Reset min/max levels for consigned aircraft parts

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 15876

> **O\*NET task:** Analyze or interpret logistics data involving customer service, forecasting, procurement, manufacturing, inventory, transportation, or warehousing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use two years of usage, shipping and flight-hour records to set new stock levels for an airline's 70-line parts storeroom, with a ready-to-load file. |
|:---|:---|
| Employer (invented) | Biscayne Aerosupport Group, Miami, FL |
| To hand over | Excel workbook and CSV load file |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wayne Kealoha, Line Station Stores, Palmas Regional Airways (SJU)  
> **To:** Olga Fontenot, Logistics Engineering, ofontenot@biscayneaerosupport.com  
> **Cc:** Jacqueline Hamilton, jhamilton@biscayneaerosupport.com  
> **Date:** Tuesday, August 4, 2026  
> **Subject:** New min/max for the San Juan bins
>
> Hey Olga,
>
> Hope Miami's treating you well. Time to redo the min/max on the consigned bins here in San Juan. It's supposed to be quarterly, but nobody has touched the levels since September 2024 and it shows. We flew eight ATRs back then and we've had eleven since March. We keep running dry on oil and sealant, and meanwhile I've got filters collecting dust.
>
> Can you work up new levels for September through November? I've attached the bin list, two years of our issue log, the last year of replenishment orders, fleet hours with the plan, and the stocking guide we all signed up to.
>
> Two things back, please:
>
> 1. An Excel workbook with every part on the bin list. For each one I'd like the demand and lead time you used, the new min and max, and the old ones alongside. Where a min moves by five or more either way, put a few words next to it on why, so I have something to tell Nathan Aguilar's crew in the hangar. Jacqueline will want to know what this does to the value on the shelf, so add the total at max, old versus new.
> 2. The load file as a CSV, same layout as the September 2024 one (attached). Effective 09/01/2026, review code SEP26.
>
> Friday the 14th would be great. That gives me time to look it over before we load it.
>
> Thanks a bunch,  
> Wayne
>
> Attachments:
> - SJU_bin_list_2026-07-31.xlsx
> - SJU_issue_log_Aug24-Jul26.xlsx
> - SJU_replenishment_orders_Aug25-Jul26.csv
> - ATR_fleet_hours.xlsx
> - SJU_stocking_guide_RevC.pdf
> - SJU_minmax_load_SEP24.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ATR\_fleet\_hours.xlsx](inputs/ATR_fleet_hours.xlsx) · Excel workbook, 6 KB
- [SJU\_bin\_list\_2026-07-31.xlsx](inputs/SJU_bin_list_2026-07-31.xlsx) · Excel workbook, 12 KB
- [SJU\_issue\_log\_Aug24-Jul26.xlsx](inputs/SJU_issue_log_Aug24-Jul26.xlsx) · Excel workbook, 186 KB
- [SJU\_minmax\_load\_SEP24.csv](inputs/SJU_minmax_load_SEP24.csv) · CSV table, 3 KB
- [SJU\_replenishment\_orders\_Aug25-Jul26.csv](inputs/SJU_replenishment_orders_Aug25-Jul26.csv) · CSV table, 50 KB
- [SJU\_stocking\_guide\_RevC.pdf](inputs/SJU_stocking_guide_RevC.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SJU\_minmax\_load\_SEP26.csv](output/SJU_minmax_load_SEP26.csv) · CSV table, 3 KB
- [SJU\_minmax\_SEP26.xlsx](output/SJU_minmax_SEP26.xlsx) · Excel workbook, 319 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wayne,
>
> The new min/max workbook and the load file are ready, covering all 70 lines on the bin list. Value on the shelf at max goes from \$26,440.70 to \$32,106.33, up \$5,665.63 (21%).
>
> **What changes**
> - **Mins:** 51 go up, 9 come down and 10 stay put. 22 move by five or more, each with a reason you can give Nathan's crew.
> - **Oil and fuel tank sealant:** Engine oil goes from 14/62 to 57/105, and the B-2 sealant from 1/5 to 6/10. The old oil min was about 12 days of use. The Monday report plus an ocean box takes about 24.
> - **Filters:** The group drops \$2,183 at max. The biggest cuts are the cabin recirc filter (10/16 to 2/5) and the low-pressure fuel filter (8/12 to 3/4). A few busy ones go up, such as the engine oil filter.
> - **Going to 0/0:** CB7231-1, CB7240-9, CB7252-3 and HX4480-15 had no use in two years. Under the guide, that stock (\$1,531) goes back to Miami.
>
> I replayed the last 12 months of requests against both sets of levels. The old levels came up about 250 units short and the new ones about 20. The new levels were set from that same history, so expect a little worse in practice.
>
> **Please check before loading**
> 1. **Does bin H18-2 hold 105 quarts of oil?** If not, tell me what fits.
> 2. **Does the Monday report order when a min is 0?** The access door sealant, AMS3284-B2-6OZ, loads at 0/4 because of its shelf life and pack of four. It reorders only when empty, so expect it to run out at times. A smaller pack would fix that.
>
> **For Jacqueline:** the first report under the new levels will trigger a catch-up order. On July 31 stock, that would be 36 lines and about \$12,200.
>
> I followed Rev C of the stocking guide throughout. Shorts count as demand, and the fall 2025 engineering order (EO-25-014) is left out. Oil use per flight hour has run about 23% below the two-year average since March. If that holds, the oil min would drop to about 48 at the next review. The method and other items to watch are on the Notes sheet.
>
> Files are in output/:
> - SJU_minmax_SEP26.xlsx
> - SJU_minmax_load_SEP26.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Demand, delivery times and minimums checked out against the source files and stocking guide, and the load file matches the workbook. The two faulty notes change no stock level, order or value.
- **Nothing** (the middle answer). All 70 parts are covered, demand and delivery times match the records, and the load file agrees with the workbook. The two faulty notes are side remarks that change no stock level, order or value.
- **Nothing**. All 70 parts are covered, demand matches the issue log, levels follow the stocking guide, and the load file agrees with the workbook. The two faulty remarks are side comments that change no level or order.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rework the engine oil forecast using the guide's rolling 24-month average, then rewrite that sentence on the Notes sheet to say the minimum would stay around 55 to 61 quarts.
- **12 minutes** (counts). Rework next quarter's oil minimum using the guide's rolling 24-month average, then correct the engine oil line on the Notes sheet to say roughly 55 to 61 quarts, not 48.
- **15 minutes**. Recalculate next quarter's engine oil minimum using the guide's rolling 24-month average, then correct the Notes sheet to say it would stay around 55 to 61 quarts, not 48.

**Confirmed mistakes**

Mistakes that matter:

1. The engine oil note says the minimum would fall to about 48 quarts next quarter if recent lower use continues. The guide averages demand over 24 months, so it would stay around 55 to 61. *(reasoning or advice)*

Slips that would do no harm:

1. The note beside fuel tank sealant AMS3276-B12-6OZ says the minimum was "cut from 5 to 4". It actually rises from 1 to 4; the 5 is an unexplained calculated figure before the shelf-life limit. *(wording)*

The verdict: The new stock levels, shelf value and load file are sound, follow the stocking guide and cover all 70 parts. Two notes are wrong: one forecasts too low an oil minimum next quarter, and one describes a raised sealant minimum as a cut.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It applies the stocking guide correctly to all 70 parts, counting unfilled requests and excluding one-time work, and the load file matches the workbook exactly. | All 70 levels follow the agreed stocking guide, with demand and lead times that tie back exactly to the logs and a matching load file. | Every bin line gets levels that follow the stocking guide, including shorts, superseded parts, one-time work, shelf-life limits and aircraft-set floors, with traceable calculations. |
| What holds it back | A few typed notes are wrong, notably the forecast that the engine oil minimum would drop to about 48 next quarter. | A few typed notes are wrong, notably the forecast that the engine oil minimum would fall to about 48 next quarter. | Two side notes mislead: the engine oil forecast for next quarter is too low, and one sealant note says the minimum was cut when it rises. |
| Why this grade | The new levels are sound, every requested item is there, and the file is ready to load. The two confirmed errors sit in side comments and change no level, while the checks and warnings exceed normal practice. | My recount matched demand on every part, and the load file matches the workbook. It handles replaced parts, shortages, project work and shelf life correctly. The two wrong notes do not change any level being loaded. | The new levels and load file can be used as delivered, and they avoid traps many engineers would miss. The confirmed errors are in explanatory notes and do not change any level being loaded. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 70 new levels match an independent recalculation under the stocking guide, and the load file matches the old layout. The two faults, an oil forecast and blank formulas for unused parts, don't affect September's levels.
- **Nothing** (the middle answer). The new levels follow the agreed guide, agree with the raw records when recalculated, and match the load file on all 70 lines. The two known faults concern a future forecast and later edits, not September's levels.
- **Nothing**. I recalculated all 70 parts from the original records; the levels follow the agreed guide and the load file is right. The mistaken oil forecast and the blank-formula quirk do not affect September's levels.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Recalculate the next-review oil minimum using the guide's rolling 24-month average, then correct or remove the "about 48" forecast in the message and on the Notes sheet.
- **15 minutes** (counts). Recalculate the next-review oil minimum using the guide's rolling 24-month average, then correct the sentence in the message and Notes sheet to say it stays around 55 to 61.
- **20 minutes**. Re-estimate the next-review oil minimum using the guide's rolling 24-month average, then correct the sentence in both the message and the Notes sheet to say it stays around 55 to 61.

### Confirmed mistakes

Mistakes that matter:

1. The message and Notes say the engine oil minimum would drop from 57 to about 48 at the next quarterly review if lower use continues. The guide averages 24 months, so it would stay around 55 to 61. *(reasoning or advice)*

Slips that would do no harm:

1. The calculation sheet says minimums update when demand is changed. For the nine parts with no demand, the probability formulas are blank, so entering demand leaves the calculated minimum at 0 with no warning. The September levels are unaffected. *(does not work)*

The verdict: The new stock levels, shelf value and load file are correct, follow the stocking guide and are clearly explained. The one misleading point is a forecast that the engine oil minimum will soon fall to about 48; it would stay in the mid-50s or higher.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | Demand, lead times and stocking-guide rules are applied correctly to all 70 parts, and the load file matches the workbook exactly. | All 70 levels follow the signed stocking guide, counting shorts as demand and excluding one-time work, and the load file matches the workbook. | All 70 levels follow the agreed stocking guide, with shorts, replaced parts, one-time work and bulk draws handled correctly, and the load file matches. |
| What holds it back | It wrongly tells Wayne the engine oil minimum would fall to about 48 next quarter, when the guide's two-year average would keep it near today's level. | It wrongly tells Wayne the oil minimum could fall to about 48 next quarter, when the guide's 24-month average would keep it near today's level. | It wrongly tells Wayne the engine oil minimum would fall to about 48 next quarter, when the guide's 24-month average would keep it near today's level. |
| Why this grade | I recalculated demand and lead times from the raw logs and they matched on every part. The levels can be loaded, the reasons are usable in the hangar, and the one wrong forecast changes nothing in September. | My recheck of demand and lead times matched, and the minimums were in line with a standard calculation. The file is ready to load, with clear reasons and useful warnings. The one real error concerns a future review, not these levels. | My own recalculation matched the demand, lead times and the pattern of levels. The load file is ready to use, and reasons and shelf value are clear. The oil forecast is wrong but changes nothing loaded in September. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt 24-month demand from the issue log (issues plus shorts less returns, EO-25-014 left out, superseded numbers rolled forward): all 70 lines match the workbook.
- Recomputed lead times from routine, non-backordered lines: air 4.68 days (274 lines) and ocean 16.65 days (62 lines), both match.
- Checked flight hours: 39,397 for the base period, 10,559 for March to July, 5,930 planned. All match.
- Recomputed mins with the negative binomial method, plus the aircraft-set floor and shelf-life rules: every min agrees with the guide.
- Ran an independent simulation of demand over the wait: the new mins meet the 98/95/90% targets or sit within simulation noise, except the two shelf-life holds the work discloses.
- Checked max, pack rounding, the half-shelf-life cap, the 0/0 lines and superseded lines against guide sections 5 to 7: correct.
- Checked the load CSV: same header, layout and line endings as SEP24, 70 lines in bin-list order, UOM, date and review code right, every min and max equal to the workbook.
- Checked value at max: \$26,440.70 old, \$32,106.33 new, up \$5,665.63. The group subtotals, returns (\$1,531.25) and 36-line catch-up order (\$12,182.85) also agree.
- Checked message counts: 51 up, 9 down, 10 unchanged, 22 moved by five or more. All correct, and all 22 have a reason.
- Checked the notes' figures (days of use, units short, largest draws) against the log for the lines that moved by five or more: correct.
- Replayed the last 12 months: old levels came up about 240 to 296 units short and new ones about 15 to 27, consistent with the stated 250 and 20. The log's 290 is right.
- Checked the watch items: oil use 23% lower since March (min would be 48), recirculation filter would go to 3, bleed duct seal 12 of 20 units and would go to 3, NAS1611-113A goes from 6 to 7 when counted by box. All confirmed.
- Checked formulas for consistency down the columns and for error values: none broken. The page images I opened (Min-max, Shelf value, Notes, Calc) show no unreadable or overlapping content.

Inspector 2:

- Rebuilt demand for all 70 lines from the issue log (issues + shorts - returns, EO-25-014 excluded, superseded numbers rolled forward, March 2026 lines on 10,559 flight hours): matches every line.
- Recomputed lead times from routine orders, with backordered and open lines excluded: air 4.68 days (274 lines), ocean 16.65 days (62 lines). Both match.
- Recomputed every min and max under Rev C (service level, aircraft-set floor, 30-day whole packs, shelf-life cap, 0/0 rule): all 70 agree when requests are grouped the way the workbook does it.
- Load CSV: 70 rows, same layout as SEP24, correct UOM, date and review code. Quantities match the workbook.
- Value at max: \$26,440.70 old and \$32,106.33 new, confirmed. Group totals and the \$1,531 of returns also hold.
- Counts confirmed: 51 mins up, 9 down, 10 unchanged, 22 moving by five or more. All 22 have a reason, and the days-of-use and short quantities quoted in them check out.
- Catch-up order on July 31 stock: 36 lines, \$12,182.85, confirmed.
- Re-ran the 12-month replay: about 265 units short on old levels and 19 on new, consistent with the stated 250 and 20. The log's 290 short is confirmed.
- Projected the next review's 24-month window for oil and the recirc filter: the filter claim (min 3) holds, the oil claim (min 48) does not.
- Changed demand in a copy of the workbook and recalculated: active lines update, but lines with no demand do not produce a correct min.
- Viewed four of the 14 page images, including both Min-max pages: no cut-off or overlapping text found. No error values in any sheet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lead time, order to put-away, routine non-backordered lines with a put-away date: air mean 4.68 days, SD 2.18 (274 lines); ocean mean 16.65 days, SD 3.58 (62 lines). The cover period is 7 days longer: about 11.7 days air, 23.6 days ocean. AOG, project and backordered lines are excluded.
   - The work **agrees**
2. Flight hours: 39,397 actual over Aug 2024-Jul 2026 and 5,930 planned for Sep-Nov 2026 (65.2 per day), about 21% above the 24-month average. Three lines added 03/01/2026 (CB7225-6, LX3322-2, NX3540-1) use only the 10,559 hours since then.
   - The work **agrees**
3. Demand = ISS + SHT - RTN, without ADJ, SCR and EO- work orders, with superseded numbers rolled into their replacements. Total 7,817 units. EO-25-014 removes 192 MS21042-3, 192 NAS1149F0332P and 48 MS21919WDG8; the 253 SHT lines (564 units) count as demand.
   - The work **agrees**
4. Turbine oil MIL-PRF-23699-QT (crit 1, ocean, pack 24): 723 qt in 24 months, 1.20 per day, about 28 expected over the cover period. Min about 53-56 (was 14) and max about 101-104 (was 62). A plain Poisson gives about 40/88, which understates lumpy issues and lead time variation.
   - The work **differs, and the work is right**: Gives 57/105; its negative binomial method recomputes to 57 at 98%, one quart above the approximate range.
5. No-demand lines: CB7231-1, CB7240-9, CB7252-3 and HX4480-15 (crit 2 or 3) go to 0/0. Crit 1 parts CB7105-34 and LX2815-W stay at the one-aircraft floor, 1/2. Superseded HX6151-02, LX3309 and NX3502-1 are 0/0. Igniter plug PA127-41107 is lifted to min 4 by the QPA floor, max 5.
   - The work **agrees**
6. Shelf-life cap: AMS3276-B12-6OZ is expected to use about 9.9 kits in 4.5 months, so max 8 and min 4. AMS3284-B2-6OZ is expected to use about 5.0, which rounds down to one pack of 4, so max 4 and min 0. Both are marked as thinner than the service level. AMS-S-8802-B2-6OZ is not capped: about 6/10.
   - The work **agrees**
7. Value at max: \$26,440.70 on current levels, about \$31,800-\$32,000 on new ones (up about 20-21%). Ocean lines rise from \$4,529.55 to about \$7,750. Plain Poisson safety stock gives about \$29,000.
   - The work **agrees**
8. Load file has all 70 bin list lines (67 active, 3 superseded) under STATION, PART\_NO, UOM, MIN\_QTY, MAX\_QTY, EFF\_DATE, REVIEW, with SJU, 09/01/2026 and SEP26. About 21 lines move min by five or more; the large cuts include NX3505-1 (10 to 2-3) and PA127-30425 (8 to about 3).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
