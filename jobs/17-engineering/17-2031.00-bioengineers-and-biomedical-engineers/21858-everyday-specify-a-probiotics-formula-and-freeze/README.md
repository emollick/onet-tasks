# Specify a probiotic's formula and freeze-drying cycle

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 21858

> **O\*NET task:** Recommend process formulas, instrumentation, or equipment specifications, based on results of bench or pilot experimentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use bench results to recommend the protectant formula, batch weights and freeze-dryer settings for a horse-feed company's 120 kg pilot lot of live bacteria. |
|:---|:---|
| Employer (invented) | Cane Run Fermentation & Nutrition, Lexington, KY |
| To hand over | Word formula and cycle sheet, with Excel calculation workbook |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **12 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Guerrero, Product Development, Fairlead Equine Nutrition  
> **To:** Ama Johnston, Bioprocess Engineer, Cane Run Fermentation & Nutrition <ama.johnston@canerunfermentation.com>  
> **Cc:** Jamal Patterson <jamal.patterson@canerunfermentation.com>  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** LP-212 pilot lot: protectant formula and FD-3 cycle
>
> Ama,
>
> The bench study on LP-212 is finished and we have FD-3 booked for November 9. I need your recommendation for what goes in the tank and how the dryer is run, so I can sign off and our people can plan the concentrate delivery.
>
> Please send two files:
>
> 1. A formula and cycle sheet in Word, about two to four pages. It should have the protectant formula and the concentrate ratio you recommend, the weigh-out for our 120 kg lot by item number, the order of addition, the tray loading, and the full FD-3 cycle step by step with setpoints, ramps, times and endpoints. Include the limits the operators need to hold during the run and what we should expect out: kg of milled powder, count, moisture and ingredient cost. I also need a short explanation of why you chose this formula and this cycle over the others that were tested. Put a sign-off block at the end for me and for you.
> 2. The Excel workbook with the calculations behind it, including the product temperatures and drying times you read from the dryer logs.
>
> Attached are our requirements (FEN-PR-031), Jamal's bench data, lab notes and dryer logs, the FD-3 suite data sheet, and your October materials price list.
>
> Hector Silva will run the dryer from your sheet, so please write the cycle so he can enter it as is. We have one load and one slot this year, so I would rather have a cycle you are confident in than the fastest one.
>
> I need both files by Tuesday, October 20.
>
> Thanks,  
> Linda Guerrero

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BPL-2026-118\_bench\_data.xlsx](inputs/BPL-2026-118_bench_data.xlsx) · Excel workbook, 17 KB
- [BPL-2026-118\_lab\_notes.docx](inputs/BPL-2026-118_lab_notes.docx) · Word document, 37 KB
- [FD-3\_suite\_data\_sheet.pdf](inputs/FD-3_suite_data_sheet.pdf) · PDF, 45 KB
- [FEN-PR-031\_LP-212\_product\_requirements.pdf](inputs/FEN-PR-031_LP-212_product_requirements.pdf) · PDF, 45 KB
- [LD-1\_dryer\_logs\_BL-26-041\_to\_047.csv](inputs/LD-1_dryer_logs_BL-26-041_to_047.csv) · CSV table, 154 KB
- [Toll\_materials\_price\_list\_Oct2026.xlsx](inputs/Toll_materials_price_list_Oct2026.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LP-212-PL1\_calculations.xlsx](output/LP-212-PL1_calculations.xlsx) · Excel workbook, 216 KB
- [LP-212-PL1\_formula\_and\_cycle\_sheet.docx](output/LP-212-PL1_formula_and_cycle_sheet.docx) · Word document, 143 KB

LP-212-PL1\_formula\_and\_cycle\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LP-212-PL1_formula_and_cycle_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LP-212-PL1_formula_and_cycle_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Linda,
>
> The formula and cycle sheet (Word, four pages) and the calculations workbook are ready for your sign-off.
>
> **Recommendation:** use protectant P-7 (trehalose, maltodextrin, MSG, ascorbate) at 2 parts concentrate to 1 part solution. Dry at −5 °C shelf and 100 mTorr, then hold at 25 °C for 6 hours. Of everything run in trays, only this meets your powder limits, stays cold enough and fits the slot.
>
> | | Expected | Your limit |
> |---|---|---|
> | Milled powder | 41.3 kg | at least 40 kg |
> | Count | 2.8 × 10¹¹ CFU/g | at least 2.5 × 10¹¹ |
> | Moisture | 2.8% | at most 3.5% |
> | Ingredient cost | \$3.34 per kg of powder, \$138 for the lot | none set |
> | Time on FD-3 | 42.0 h | 44 h |
>
> **Why not P-8:** it would save about \$74 on the lot and also passed storage. It collapsed at this shelf temperature, and a shelf cold enough to protect it would run past 44 hours.
>
> **Before you sign:**
> - **Yield is tight.** Losing one tray puts the lot at 39.6 kg. We need the full 120 kg of concentrate, at 19.5% solids or better.
> - **Product temperature is the closest limit.** The bench run stayed only 0.5 °C inside our safety margin at the tray centers and 0.2 °C at the edges. The sheet tells Hector what to do if a probe reaches the limit.
> - **The reserve is 2 hours.** I used 1 hour of the spare time to confirm the ice is gone before warming. If primary drying runs late, the 25 °C ramp must start by 16:15 on Tuesday, November 10.
> - **Storage results came from thin lab pans, not trays.** Your stability pulls will be the first storage data on tray-dried powder.
>
> **Delivery:** Sunday, November 8 at 15:00 works as planned. Please send the lot certificate with solids and count.
>
> **For Hector to confirm by November 2:**
> - Are 90 minutes to fill the trays and 3¾ hours for the protectant batch realistic? Neither is in the data sheet, so both are my assumptions.
> - Could the November 11 booking start a few hours late if we need it?
>
> Items marked † in the sheet are engineering judgment, not figures from the bench study or the dryer data sheet. Cost uses the October price list.
>
> Files are in output/:
> - LP-212-PL1_formula_and_cycle_sheet.docx
> - LP-212-PL1_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 4 |
| Without it | 21 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recipe, weights, dryer settings, timings and expected output follow from the test data and fit the booking. The faults are in side explanations; the temperature limit, chart and clock times still keep operators safe.
- **Nothing** (the middle answer). The recipe, weights, dryer settings and safety limits agree with the lab data and dryer rules. The known slips sit in explanations or side remarks; the stated limits and expected-readings chart still steer the operator correctly.
- **Nothing**. The recipe, weights, dryer steps, safety limit and timings match the test data and fit the booked slot. The small slips change no setting, and the sheet already warns how tight the temperature margin is at the tray edges.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - Recalculate the warmest safe shelf temperature from the tray-edge reading in the workbook, then correct −2.5 to about −4 °C in its note and in section 7 of the sheet. (12 minutes)
  - Reword the dry-probe paragraph in section 6 so the rule applies only once the shelf is at setpoint, and say faster rises are normal during warm-up, when the limit still applies. (6 minutes)
- **21 minutes** (counts)
  - Recalculate the warmest safe shelf temperature from the tray-edge reading in the workbook, then change −2.5 °C to about −4 °C in its note and the sheet's cycle explanation. (15 minutes)
  - Reword the dry-probe paragraph in section 6 so the test counts only once the shelf is at setpoint, and say frozen product rises 2 to 3 °C per 10 minutes during warm-up. (6 minutes)
- **21 minutes**
  - Recalculate the warmest safe shelf temperature from the tray-edge readings, giving about −4 °C, then correct the workbook formula and note and the matching sentence in the sheet. (15 minutes)
  - Reword the dry-probe paragraph so the 1 °C in 10 minutes test counts only once the shelf is at setpoint, noting that frozen product rises faster during warm-up. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The sheet says the shelf can warm to about −2.5 °C before the temperature safety margin is gone. That uses tray-center readings, but the rule covers the warmest probe, at the tray edge. The true figure is about −4 °C, only 1 °C above the setpoint. *(reasoning or advice)*
2. The operator sheet says a probe rising over 1 °C in 10 minutes is dry, so the temperature limit no longer applies. Fully frozen product rose 2 to 3 °C per 10 minutes during the shelf warm-up. The rule needs 'only once the shelf is at setpoint'. *(reasoning or advice)*

Slips that would do no harm:

1. The allowed pressure band of 90 to 110 mTorr is justified using tray-center temperature only. At 110 mTorr the warmer tray edges would reach about −28.4 °C, just past the −28.5 °C limit, and neither file says so. *(reasoning or advice)*
2. The first water charge, 38.9 kg or about 39 L, is just under the mixing kettle's 40 L minimum working volume, yet operators are told to heat and stir it well. The shortfall ends once the maltodextrin is in, but it is not flagged. *(reasoning or advice)*
3. The sheet says the cheaper sucrose formula would need 50 h in the dryer. That leaves out the 1 h soak included in the table beside it; the matching figure is about 51.4 h. It still does not fit the 44 h slot. *(fact or figure)*

The verdict: The formula, weigh-out, dryer settings, schedule and expected output are sound and match the source data. The weak spot is the temperature guidance: it overstates how much warmer the shelf can run, and its dry-probe test is wrong during warm-up.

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
| What it does best | It picks the one tested formula and cycle that meets every limit, then gives an enterable step table with endpoints, latest-start times and alarm actions. | It picks the one formula and cycle that meets every limit, and sets it out step by step with clock times, endpoints and alarm actions. | Picks the one workable formula and cycle, then gives a weigh-out and step table, with clock times and fallback actions, that Hector can enter directly. |
| What holds it back | The dry-probe rule omits "only once the shelf is at setpoint", and the stated upper shelf limit of −2.5 °C ignores the warmer tray edges. | The dry-probe rule omits "only once the shelf is at setpoint", and the stated warm-shelf margin relies on tray centers rather than the warmer edges. | Temperature guidance is loose in places: the warm-side shelf window ignores the hotter tray edges, and the dry-probe rule lacks an 'only at setpoint' condition. |
| Why this grade | The formula, weigh-out, yield, cost and dryer cycle are right and traceable, including easily missed corrections for crystal water and equipment losses. The two real errors concern guidance around the cycle, not its settings, and need one-line fixes. | The recipe, weights, yield, cost and dryer settings are right and ready to use, including easily missed corrections for crystal water and equipment losses. The two real mistakes concern side guidance and leave the recommended cycle unchanged. | The recipe, weights, yield, cost and dryer schedule are right and catch traps many would miss, such as crystal water in the trehalose. The temperature slips sit in supporting guidance and do not change the recommended run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recipe, weights, dryer settings, limits and expected output match the source data and fit the booked slot. The confirmed slips sit in side explanations or amount to about a litre of water, and change no decision.
- **Nothing** (the middle answer). The recipe, weights, tray loading and dryer settings are right and fit the booked slot. The slips sit in side explanations, or are small points the dryer crew would handle, and change neither the choice nor the run.
- **Nothing**. The recipe, weights, tray loading and dryer settings are right and fit the slot. The confirmed slips sit in the explanation or are tiny, and none changes what anyone would sign, weigh or run.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Recalculate the warmest safe shelf temperature from the tray-edge probe reading, giving about -4 °C, and correct it in the workbook formula, the workbook note and section 7 of the sheet.
- **12 minutes** (counts). Recalculate the warmest safe shelf temperature from the tray-edge reading, giving about -4 °C, then correct the workbook formula and note and the matching sentence in the Word sheet.
- **15 minutes**. Recalculate the warmest safe shelf temperature from the tray-edge reading, giving about -4 °C, and correct it in the workbook formula, the workbook note and the sheet's cycle explanation.

### Confirmed mistakes

Mistakes that matter:

1. The sheet says the shelf could warm to about -2.5 °C before the temperature safety margin is gone. That ignores the warmer tray-edge probes, which the dryer rule covers. The true figure is about -4 °C, only 1 °C above the setpoint. *(reasoning or advice)*

Slips that would do no harm:

1. The operator is told a probe in ice rises only a few tenths of a degree per 10 minutes. While the shelf is warming up, frozen probes rose up to 2.8 °C. The test should apply only once the shelf is steady. *(reasoning or advice)*
2. The first water charge, 38.9 kg or about 39 litres, is heated and stirred alone in a kettle with a 40-litre working minimum. The sheet does not mention this; slightly more water should go in first. *(reasoning or advice)*
3. The sheet says the cheaper sucrose formula 'would save \$74 on the lot (\$1.55 per kg)'. The \$1.55 is that formula's total cost per kg of powder; the saving is about \$1.79 per kg. *(wording)*
4. The 50 hours quoted for the sucrose formula leaves out the 1-hour soak included in every other dryer time shown. On the same basis it is about 51.4 hours, still too long for the 44-hour slot. *(fact or figure)*

The verdict: The formula, weigh-out, dryer cycle and expected output are right and follow from the test data, and the operator can run from the sheet. Its main error is overstating how much warmer the shelf could safely run: about 1 °C, not 2.5 °C.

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
| What it does best | Gives the dryer operator a clocked, step-by-step cycle with clear endpoints, alarm actions and latest-start times, all traceable to a live workbook. | It picks the right formula and cycle, then gives the dryer operator a clock-timed step table with clear endpoints, alarm limits and fallback actions. | It picks the one tested formula and cycle that meets every limit, and turns it into a clock-timed run sheet with clear operator actions. |
| What holds it back | It overstates how far the shelf could warm safely, about −2.5 °C instead of −4 °C, because it ignores the warmer tray-edge probes. | It overstates how warm the shelf could safely run, because that figure ignores the warmer tray-edge probes. | It overstates how warm the shelf could run, giving −2.5 °C when the warmer edge probes allow only about −4 °C. |
| Why this grade | The formula, weigh-out and dryer cycle are right and ready to run, including the crystal-water correction many would miss. The confirmed errors sit in explanatory text and leave the settings and operator limits unchanged. | The recipe, weights, drying times and expected output check out against the source data, and the operator can run from it. The errors sit in supporting explanation, not in the settings, and tight margins are openly stated. | The formula, weigh-out, cycle, yield and cost are right and ready to use. The overstated shelf margin sits in the explanation; the operator's actual temperature limit is correct and the tight edge margin is disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Dryer logs re-read in code with the lab-note definitions: all seven primary times and plateau temperatures match the sheet and workbook (run 043: 20.0 h, center -29.0 °C, edge -28.7 °C)
- Log data sheet compared cell by cell with the CSV: 1,785 rows, no differences
- Weigh-out recalculated, including the trehalose dihydrate correction (8.70 kg), water cut, 3 kg heel and item numbers: correct, totals 63.00 kg
- Cost recalculated from the October price list: \$137.99 for the lot and \$3.34/kg; P-8 saving of \$74: correct
- Yield, range, one-tray loss, count, fill depth and tray weight recalculated: 41.3 kg, 40.7 to 41.9 kg, 39.6 kg, 2.8E11, 9.5 mm and 7.39 kg are all correct
- Storage log losses recalculated for all formulas and ratios: correct, and only P-7 and P-8 at 2:1 pass
- FD-3 schedule recalculated from ramps, the 1.20 factor and fixed times: 42.03 h, with clock times and latest-start times (16:15 and 16:05) correct
- Vapor load, ice load and secondary hold choices checked against the data sheet and bench data: correct
- Shelf window and P-8 shelf interpolation retested using the edge probes: the stated window does not hold for the warmest probe
- Equipment working ranges checked: T-215 is fine; the T-210 first water charge is just under the minimum working volume
- All four Word pages viewed: readable, sign-off block present, requested contents present

Inspector 2:

- Re-read all LD-1 runs from the CSV using the lab-note definitions. Primary times (27.83, 27.83, 20.0, 20.0, 15.83, 47.5, 19.0 h) and center and edge plateau temperatures all match the workbook.
- Compared the workbook's Log data sheet with the source CSV: 1,785 rows, no differences.
- Recalculated the weigh-out, including the trehalose dihydrate conversion, water correction, 3.0 kg heel and prices. 63.00 kg and \$138 are correct.
- Recalculated yield (41.3 kg), count (2.8E11), fill depth (9.5 mm), tray weight, ice load (135 kg), one-tray loss (39.6 kg) and \$3.34/kg. All correct.
- Recalculated the FD-3 schedule: 42.03 h, with step clock times, 16:15 and 16:05 latest starts, and probe breakaway times. All correct.
- Checked storage log losses, the secondary hold table, and formula and ratio rejections against the bench data. All correct.
- Recalculated FD-3 slot hours and vapor load for every bench run. All correct.
- Tested the interpolated shelf window and P-8 comparison. The upper shelf limit uses center probes only, and the P-8 hours leave out the soak.
- Compared the dry-probe rule with the shelf-ramp rows of run 043. It does not hold during the ramp.
- Viewed all four Word pages and the workbook page images from p1 to p12. Nothing overlapped or was unreadable, and the sign-off block, † legend and all requested sections are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Formula: P-7 (trehalose 12.5% anhydrous basis, maltodextrin DE 10 12.5%, MSG 3%, sodium ascorbate 2%). Only P-7 and P-8 meet both storage limits without dairy; P-7 loses 0.23 log at 25 °C/12 wk and 0.79-0.80 log at 37 °C/4 wk. P-8 also passes the powder tests but cannot be dried safely inside the 44 h slot.
   - The work **agrees**
2. Ratio: 2:1 concentrate to protectant solution (120 kg + 60 kg = 180 kg feed). 3:1 fails storage (0.37 and 1.22 log) and gives only about 35 kg milled; 1:1 fails release count (about 2.1E11 against 2.5E11 CFU/g) and would fill trays to about 12.6 mm against a 12 mm limit.
   - The work **agrees**
3. Weigh-out for 63.0 kg solution (60 kg dosed + 3.0 kg left in T-210 and line): trehalose dihydrate RM-1140 8.70 kg (7.875 kg anhydrous x 378.3/342.3), maltodextrin RM-1127 7.875 kg, MSG RM-1155 1.89 kg, sodium ascorbate RM-1163 1.26 kg (after the heat step and cooling), water about 43.27 kg.
   - The work **agrees**
4. Tray loading: 180 - 2.5 kg heel = 177.5 kg over 24 trays = 7.40 kg per tray, 9.5 mm deep at 1.08 kg/L over 17.28 m2, comparable to the 10 mm bench fill. Ice about 136 kg against 180 kg condenser capacity.
   - The work **agrees**
5. Primary drying: shelf -5 °C, 100 mTorr. Run BL-26-043 log: warmest center-probe plateau -29.0 °C against Tc -25.5 °C (limit -28.5 °C), bench time 20.0 h, x1.20 = 24.0 h on FD-3. Peak vapor load 0.50 x 17.28 = about 8.6-8.7 kg/h against 10.5 kg/h.
   - The work **agrees**
6. Rejected cycles from the logs: P-7 at +5 °C reads -27.0 °C, 15.8 h, about 11.2 kg/h (over temperature limit and vapor limit); P-7 at -5 °C/200 mTorr reads -25.9 °C, 19.0 h; P-7 at -15 °C reads -31.4 °C, 27.8 h (about 51 h in the slot); P-8 at -15 °C reads -31.2 °C (limit -31.0), 27.8 h (about 51 h); P-8 at -5 °C reads -28.8 °C and collapsed; P-8 at -25 °C takes 47.5 h.
   - The work **differs, and the work is right**: Temperatures, times and rejections match; slot hours are 52.3, not 51, because a stated 1 h soak is included.
7. Secondary drying: ramp 0.2 °C/min to 25 °C (2.5 h), hold 6 h, giving 2.8% moisture and aw 0.13. 25 °C/4 h has aw 0.18 (fails 0.15); 30 °C/4 h gives about 2.45E11 CFU/g (fails). Whole slot: load 1.5 + cool 2.1 + hold 3.0 + evacuate 0.7 + primary 24.0 + ramp 2.5 + hold 6.0 + unload 1.25 = about 41.0 h against 44 h.
   - The work **differs, and the work is right**: 42.0 h, not 41.0, because it adds a disclosed 1 h soak to confirm the endpoint; still inside 44 h.
8. Expected output: 41.4 kg dry solids, 42.6 kg cake at 2.8% moisture, about 41.3 kg after 3% mill loss (needs 40 kg); about 2.8E11 CFU/g at release; ingredients about \$138 for the lot, about \$3.34 per kg of milled powder.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
