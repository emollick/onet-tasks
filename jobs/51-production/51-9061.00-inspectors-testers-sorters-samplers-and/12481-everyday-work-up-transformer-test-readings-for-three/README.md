# Work up transformer test readings for three orders

[All jobs](../../../README.md) › [Production](../../README.md) › [Inspectors, Testers, Sorters, Samplers, and Weighers](../README.md) › everyday assignment for O\*NET task 12481

> **O\*NET task:** Analyze test data, making computations as necessary, to determine test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of raw electrical test readings on 24 transformers into corrected results, and determine which units and orders meet their limits. |
|:---|:---|
| Employer (invented) | Omussee Transformer Company, Dothan, AL |
| To hand over | Excel workbook |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Test Floor chat, Friday, November 20, 2026**
>
> **Frances Long** 7:38 AM  
> Morning. Bay 2 finished three shop orders this week: 48213 (ten 300s), 48227 (eight 750s) and 48240 (six 1500s). The readings are saved but none of it has been worked up. I need you to do the calculations and tell me which units pass.
>
> **Frances Long** 7:40 AM  
> Files are in the folder:
> - ratio, winding resistance and power analyzer exports
> - Bay 2 test log
> - order data sheets with the guaranteed values
> - WI-T-118, the calculation instruction
>
> **Frances Long** 7:43 AM  
> One Excel workbook for all 24 units, please. For every serial I want:
> - worst ratio deviation, and which tap and phase
> - HV and LV resistance unbalance
> - excitation current
> - no-load loss at 20 °C
> - load loss and total loss at 85 °C
> - impedance at 85 °C
> - efficiency at 50% load
> - pass or fail on each, and pass or fail for the unit
>
> Then the order averages against their limits for each shop order.
>
> **Frances Long** 7:45 AM  
> Put the results on the front sheet so it prints clean, with the calculations behind it. Leave the formulas live. Henry in Quality checks a couple of serials by hand every week and he needs to follow it from the raw reading to the result.
>
> **Omar Mitchell** 7:52 AM  
> I'm releasing trucks off this. 48213 is booked for Monday, the other two for Tuesday. If a unit fails, or an order average does, I need the serial or order number, what it failed on and by how much, right there on the front sheet.
>
> **Frances Long** 7:54 AM  
> Applied, induced and leak tests are already signed off on the travelers, so leave those out. I'm only after the one workbook. End of day is fine.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Order\_Data\_Sheets\_48213\_48227\_48240.pdf](inputs/Order_Data_Sheets_48213_48227_48240.pdf) · PDF, 7 KB
- [WI-T-118\_RevF\_Test\_Data\_Reduction.pdf](inputs/WI-T-118_RevF_Test_Data_Reduction.pdf) · PDF, 6 KB
- [bay2\_power\_analyzer\_wk47.csv](inputs/bay2_power_analyzer_wk47.csv) · CSV table, 7 KB
- [bay2\_test\_log\_wk47.xlsx](inputs/bay2_test_log_wk47.xlsx) · Excel workbook, 7 KB
- [bay2\_ttr\_wk47.csv](inputs/bay2_ttr_wk47.csv) · CSV table, 8 KB
- [bay2\_winding\_res\_wk47.csv](inputs/bay2_winding_res_wk47.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bay2\_wk47\_Test\_Results\_48213\_48227\_48240.xlsx](output/Bay2_wk47_Test_Results_48213_48227_48240.xlsx) · Excel workbook, 141 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Frances, the workbook is done. 22 of the 24 units pass. Two units fail, and one order average fails.
>
> | Serial or order | Failed on | Result | Limit | Outside by |
> |---|---|---|---|---|
> | **48213-07** | Ratio, tap D, phase 2 | −2.49% | ±0.50% | 1.99 points |
> | **48213-07** | Ratio, tap E, phase 2 | +2.59% | ±0.50% | 2.09 points |
> | **48240-03** | Total loss at 85 °C | 12,166 W | 12,031 W | 135 W (1.1%) |
> | **48227** (order average) | No-load loss at 20 °C | 970 W | 950 W | 20 W (2.1%) |
>
> **Omar, for the trucks**
> - **48213, Monday:** nine units pass. Hold 48213-07. The order averages pass.
> - **48240, Tuesday:** five units pass. Hold 48240-03. The order averages pass.
> - **48227, Tuesday:** all eight units pass, but the order average does not. Wait for Frances's answer to the question below before releasing this one.
>
> **Frances, one decision before Tuesday:** can 48227 ship with its no-load average over the guarantee? WI-T-118 says the average doesn't change the unit results, but it doesn't say whether the order can go. Holding back the worst unit doesn't fix it. Six of the eight are over 950 W, and without 48227-04 the average is still 961 W.
>
> **Likely causes**
> - **48213-07:** phase 2 reads tap E's ratio on D and tap D's ratio on E, on both runs. That fits two leads swapped at the tap switch.
> - **48240-03:** stray loss is 26% of its load loss. The other five 1500s run 17 to 20%.
>
> **How I worked it**
> - **Runs not used:** I used the repeat runs for 48213-07 (ratio, taps D and E), 48227-05 (LV resistance) and 48240-05 (load loss). The earlier runs stay in the raw data, marked "Not used".
> - **No unit pass/fail on two items:** WI-T-118 sets no unit limit for load loss, and unit efficiency is report only. 48227-04 (99.39%) and 48240-03 (99.45%) are under their order minimums, but both order averages pass.
> - **Reduced current on the 1500s:** load loss was run at about 72% of rated current and corrected to full. WI-T-118 allows 50% or more.
>
> **For Henry:** on the Calc sheet, each serial is one column, reading down from raw reading to result. Each step shows how it is worked and its WI-T-118 section. The formulas are live, and the front sheet prints on one landscape page.
>
> The workbook is `output/Bay2_wk47_Test_Results_48213_48227_48240.xlsx`.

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

- **Nothing**. An independent recalculation from the raw readings matched every unit and order average. The right repeat tests were used, failures appear on the front page with amounts, and the live formulas can be followed step by step.
- **Nothing** (counts). An independent recalculation of losses, impedance and efficiency from the raw readings matched for all 24 units. The right repeat runs were used, and the front sheet clearly names the two failed units and one failed order average.
- **Nothing**. I recalculated the main results for all 24 units from the raw readings and they matched. Repeat tests were handled correctly, and the front sheet shows what failed and by how much. Formulas are live and traceable.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly clears 22 of 24 units, and its one-page front sheet names the two failed units and the failed order average, each with the amount over. Recalculating from the raw readings gave the same results, and the live formulas are traceable. No mistakes found.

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
| What it does best | Every result checks out against the raw readings, and the front sheet opens with exactly what failed and by how much. | Every result is correct and traceable by live formula from raw reading to front sheet, with failures and their margins listed at the top. | Every loss, impedance and efficiency figure recalculates exactly, and the one-page front sheet says what failed, on which test and by how much. |
| What holds it back | The likely swapped-lead cause on 48213-07 and the repeat-run choices sit on the back Notes sheet, with no pointer from the front. | The front sheet is dense when printed on one page, and the likely cause of the ratio failure sits only on the Notes sheet. | The likely cause of each failure sits only on the last sheet, so the person releasing trucks could miss it. |
| Why this grade | I recalculated all 24 units and the order averages, and they matched. It avoids the traps in the data, shows failures up front, and lets Quality trace each figure. Few working inspectors would deliver this in a day. | It handles the traps many testers would miss: mixed metals, delta connection, reduced test current and repeated runs. It names both failed units and the failed order average with margins, and the checker can follow every step. | My independent recalculation of losses, impedance and efficiency matched for all 24 units. It avoids the traps in the data, flags the right two units and one order average, and lets Quality trace each result by hand. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 24 units and the order averages from the raw readings, and every result matched. The front sheet names each failure, its limit and the overshoot, and the live formulas can be followed by hand.
- **Nothing** (counts). I recalculated all 24 units from the raw readings and every result, failure and order average matched. The right repeat runs were used, failures are on the front sheet, formulas are live, and each step can be followed.
- **Nothing**. The raw readings match the files supplied, the calculations follow the company's instruction, and all 24 units are judged correctly. The one-page front sheet shows what failed and by how much, so trucks can be released from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly finds the two failing transformers and the one order whose average no-load loss is too high, and shows each on the front sheet with the amount. Every result matched an independent recalculation from the raw readings; no mistakes were found.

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
| What it does best | Every reading is correctly worked to the instruction with live, step-labelled formulas, and failures with margins sit at the top of a one-page front sheet. | Every result traces by live formula from raw reading to verdict, with failures and their margins listed first on the front sheet. | Every loss, impedance and efficiency figure I recalculated matched, and the failures sit at the top of the front sheet with amounts. |
| What holds it back | The front sheet is dense, with small print, so the 24-unit table takes some effort to read on paper. | The front sheet packs 24 units and 20 columns onto one landscape page, so the print is small. | The front sheet is dense and prints small, and likely causes and excluded runs are explained mainly in the message. |
| Why this grade | It finds both failed units and the failed order average, uses the right repeat runs and correction constants, lets Quality trace each number, and tells shipping what to hold. Most professionals would slip somewhere or explain less. | It picks the right repeat runs, handles mixed metals and winding connections correctly, and finds both bad units and the failing order average. Shipping gets clear holds, and Quality can follow every step. Most professionals would slip somewhere. | It handles the traps many testers would miss: mixed metals, repeated runs and reduced test current. It names the right two failed units and one failed order average, and every step can be traced by hand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked all 24 units from the raw CSVs with independent code, following WI-T-118 Rev F: ratio, unbalance, excitation, no-load loss at 20 °C, load and total loss at 85 °C, impedance and efficiency. Every figure on the Results sheet matches.
- Order averages recalculated: no-load loss 473 / 970 / 1,630 W, total loss 3,042 / 6,379 / 11,200 W, efficiency 99.30 / 99.41 / 99.49 %. They match, and only the 48227 no-load average fails (970 W against 950 W).
- Failures confirmed: 48213-07 tap D phase 2 at -2.49 % and tap E phase 2 at +2.59 %; 48240-03 total loss 12,166 W against 12,031 W, over by 135 W (1.1 %). No other unit fails a limit.
- Run of record checked against the test log: 48213-07 TTR run 2 on taps D and E, 48227-05 LV resistance run 2, 48240-05 load loss run 2. The superseded runs are marked Not used and stay out of the results.
- Order data sheet values, conductor constants (including 229 for the mixed copper/aluminum order), tolerances and ship dates on 'Orders & limits' match the PDFs.
- All three raw data sheets compared cell by cell with the source CSVs: no differences.
- Calc formulas traced row by row. They are live and consistent across all 24 serial columns, and the row references I followed in the 'How it is worked' text are right.
- Live test: changed the 48213-07 D and E readings to good values and recalculated in LibreOffice. The unit turned to PASS and the failure list, heading and unit count updated correctly.
- Claims in message.md and Notes checked: six of eight 48227 units over 950 W, 961 W average without 48227-04, stray loss 26 % against 17 to 20 %, test current about 72 %, effect of using rounded phase voltages. All hold.
- Viewed the front sheet, two Calc pages, the limits page and one Checks page. The front sheet is set to one landscape page and is readable, with failures, limits and amounts outside shown at the top. The only clipping seen was the end of one explanatory note on Calc row 157, which does no harm.

Inspector 2:

- Recalculated all 24 units independently from the raw CSVs under WI-T-118 Rev F: ratio, unbalance, excitation, no-load loss, load loss, total loss, impedance and efficiency all match the workbook.
- Order averages for all three orders match: no-load 473.3 / 969.8 / 1630.4 W, total 3041.6 / 6378.7 / 11200.5 W, efficiency 99.296 / 99.411 / 99.487%.
- Pass/fail results confirmed: 48213-07 fails ratio (tap D -2.49%, tap E +2.59%, phase 2), 48240-03 fails total loss by 135 W, and the 48227 no-load average is 20 W over. Everything else passes.
- Runs of record are right: 48213-07 taps D and E run 2, 48227-05 LV run 2, 48240-05 load loss run 2. The earlier runs are kept and marked Not used.
- Compared the three raw data sheets cell by cell with the input files: no differences.
- Order data, Tk constants, reference temperatures and limits match the order data sheets and WI-T-118, including the 10% impedance tolerance on 48213 and Tk 229 for stray loss on 48227.
- Traced the Calc formulas: they are live, consistent across all 24 serial columns, and the row descriptions match what the formulas do.
- Changed raw readings and a limit, then recalculated: the front-sheet failure list, averages and results updated correctly.
- Rendered the workbook: the front sheet fits one landscape page, is readable, and shows serial or order, what failed and by how much.
- Checked the message and Notes claims (six of eight 48227 units over 950 W, 961 W average without 48227-04, stray loss 26% against 17 to 20%, about 72% test current, 31% on the tripped run): all hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 22 of 24 units pass. The two failures are 48213-07 (ratio) and 48240-03 (total loss). All 24 pass on resistance unbalance, excitation current, no-load loss and impedance.
   - The work **agrees**
2. 48213-07 fails ratio on phase 2, taps D and E: about -2.49% on D (57.003 against 58.462) and +2.59% on E (58.444 against 56.971), limit 0.5%. The D and E readings are interchanged on that phase; run 2 repeated run 1. Worst ratio deviation on any other unit is under 0.2%, using line voltage ratio for the wye-wye orders and HV line / LV phase voltage for the delta-wye order.
   - The work **agrees**
3. 48240-03 fails total loss: no-load 1,675 W + load loss 10,492 W = 12,166 W at reference temperatures, 7.2% over the 11,350 W guarantee (limit +6%, 12,031 W). Watts are scaled from about 50 A to rated 69.45 A, I2R = 1.5 x I^2 x mean line-to-line R for each winding, I2R corrected up and stray corrected down to 85 C.
   - The work **agrees**
4. Order 48227 fails the order average for no-load loss: 970 W against 950 W guaranteed, 2.1% over, although all eight units pass individually. The highest unit is 48227-04 at 1,033 W, +8.7% (limit +10%).
   - The work **agrees**
5. All other order averages pass. Total loss: 48213 3,042 W against 3,080; 48227 6,379 W against 6,550; 48240 11,200 W against 11,350. No-load: 48213 473 W against 480; 48240 1,630 W against 1,650.
   - The work **agrees**
6. Average efficiency at 50% load passes on every order: 48213 99.30% (min 99.27), 48227 99.41% (min 99.40), 48240 99.49% (min 99.48). 48227-04 and 48240-03 are individually below the minimum at 99.39% and 99.45%, which is report-only.
   - The work **agrees**
7. Impedance at 85 C is within tolerance on all units. The largest deviation is 48240-06 at 6.11%, +6.2% of 5.75 (limit 7.5%). Order 48213 is at 2.40% so its tolerance is 10%; its largest deviation is 48213-09 at 2.48%, +3.3%.
   - The work **agrees**
8. Runs of record: 48227-05 LV resistance run 2 (unbalance 0.37%; run 1 had a loose clamp) and 48240-05 load loss run 2 (load loss 9,399 W at 85 C; run 1 was saved at about 31% current).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
