# Reduce and summarize DVT2 power characterization data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7401

> **O\*NET task:** Store, retrieve, and manipulate data for analysis of system capabilities and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw lab measurements from ten prototype processor boards into a results workbook against the power requirements, plus a file for the characterization database. |
|:---|:---|
| Employer (invented) | Wachusett Transportation Systems, Inc., Worcester, MA |
| To hand over | Excel characterization workbook and CSV database load file |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER HWV-26-0217**
>
> | | |
> |---|---|
> | **Organization** | Wachusett Transportation Systems, Inc., Onboard Computing, Worcester, MA |
> | **Opened** | Friday, February 6, 2026 |
> | **Requested by** | Diana Morgan, Manager, Hardware Validation (dmorgan@wachusett-ts.com) |
> | **Customer** | Thomas Hernandez, Chief Engineer, Onboard Computing |
> | **Assigned to** | Hardware Engineering, characterization queue |
> | **Required by** | Thursday, February 12, 2026 |
> | **Subject** | CPB-640 DVT2 power characterization: data reduction and summary |
>
> **Description**
>
> Bench work under TP-6418 finished on February 5. The raw data from both benches has been exported from the lab server and is attached with the run log. Please reduce the data and report how the DVT2 boards perform against HRS-6400 Section 5. Mr. Hernandez will use the result at the DVT2 exit review on February 17.
>
> Please provide:
>
> 1. **CPB640_DVT2_characterization_summary.xlsx.** Please use the same sheets and layout as the attached DVT1 workbook, so that the two can be read side by side. On the Summary sheet, add the DVT1 Cpk and DVT1 status for each requirement. On the Open items sheet, state the outcome of each of the four DVT1 items with the DVT2 figures that support it, and add an item for anything new that is not at Pass. Give a likely cause and a proposed action for every item that stays open. Owners for new items will be assigned at the review.
>
> 2. **CPB640_DVT2_chardb_load.csv.** This is the reduced data set for the characterization database, in the format given in TP-6418 Section 6. Ms. Murphy will load it once the workbook is accepted.
>
> The Result line at the top of the Summary sheet should state plainly whether DVT2 meets Section 5.
>
> **Attachments**
>
> - HRS-6400_RevE_Section5_Power.docx
> - TP-6418_RevB_DVT2_test_plan.pdf
> - TP6418_run_log.xlsx
> - TP6418_daq_scans.csv
> - TP6418_scope_ripple.csv
> - TP6418_scope_loadstep.csv
> - TP6418_scope_powerup.csv
> - CPB640_DVT1_characterization_summary.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPB640\_DVT1\_characterization\_summary.xlsx](inputs/CPB640_DVT1_characterization_summary.xlsx) · Excel workbook, 63 KB
- [HRS-6400\_RevE\_Section5\_Power.docx](inputs/HRS-6400_RevE_Section5_Power.docx) · Word document, 39 KB
- [TP-6418\_RevB\_DVT2\_test\_plan.pdf](inputs/TP-6418_RevB_DVT2_test_plan.pdf) · PDF, 8 KB
- [TP6418\_daq\_scans.csv](inputs/TP6418_daq_scans.csv) · CSV table, 218 KB
- [TP6418\_run\_log.xlsx](inputs/TP6418_run_log.xlsx) · Excel workbook, 10 KB
- [TP6418\_scope\_loadstep.csv](inputs/TP6418_scope_loadstep.csv) · CSV table, 6 KB
- [TP6418\_scope\_powerup.csv](inputs/TP6418_scope_powerup.csv) · CSV table, 19 KB
- [TP6418\_scope\_ripple.csv](inputs/TP6418_scope_ripple.csv) · CSV table, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CPB640\_DVT2\_characterization\_summary.xlsx](output/CPB640_DVT2_characterization_summary.xlsx) · Excel workbook, 58 KB
- [CPB640\_DVT2\_chardb\_load.csv](output/CPB640_DVT2_chardb_load.csv) · CSV table, 328 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Morgan,
>
> I've completed the DVT2 workbook and the CHARDB load file for HWV-26-0217. **DVT2 does not meet HRS-6400 Section 5.** Of the 33 requirement lines, 30 are Pass, 2 are Marginal and 1 is Fail.
>
> **Outcome of the DVT1 items, plus one new item**
>
> | Item | Requirement | DVT2 result | Outcome |
> |---|---|---|---|
> | OI-1 | 3V3_IO ripple (112) | Max 34.9 mVpp against 33; 5 of 10 units over, only at -40 °C, 30 V; Cpk 0.06 | **Open, Fail** |
> | OI-2 | 0V85_CORE undershoot (123a) | Max 18.0 mV against 25; Cpk 3.39 | Closed |
> | OI-3 | 2V5_VPP to 1V2_DDR gap (144) | Min 1.38 ms against 0.50; Cpk 5.37 | Closed |
> | OI-4 | 0V85_CORE DC voltage (106) | Inside limits; Cpk 1.24, same as DVT1 | **Open, Marginal** |
> | OI-5, new | 0V85_CORE to 1V8_AUX gap (142) | Min 0.56 ms against 0.50; Cpk 0.79 at -40 °C; DVT1 Cpk was 6.95 | **Open, Marginal** |
>
> **For the February 17 review**
> - **OI-1 blocks exit.** TP-6418 requires a verified fix for every Fail. The larger C318 cut ripple by about 24 %, but the rise at cold is unchanged. I propose a different capacitor type or added ceramics.
> - **OI-5 is most likely a side effect of the OI-2 fix.** The added capacitance slows the 0V85_CORE ramp by about 54 %, which uses up the gap. I propose delaying 1V8_AUX by about 0.4 ms.
> - **OI-4 and OI-5 need Mr. Hernandez's disposition.** For OI-4 I propose raising the set point by about 4 mV.
> - **The proposed changes are estimates from the DVT2 data.** They have not been tested on hardware.
>
> **Data used**
> - Results come from the 30 Valid runs, with each bench's own shunt value. The two Void and two Correlation runs are excluded.
> - Four overload readings were dropped; every condition kept at least three good scans.
> - The load file has 3,810 rows, 5 of them out of limits. I recalculated every row separately from the raw files, and it agrees with the workbook.
>
> **Before you issue it**
> - "Prepared by" on the Summary sheet is blank for you to fill in.
> - OI-5 has no owner yet. OI-1 and OI-4 keep their DVT1 owners, B. Zhou and R. Hall.
> - The Plots sheet shows only the three lines not at Pass, following the DVT1 rule, so 123a and 144 no longer appear there.
>
> Files are in output/:
> - CPB640_DVT2_characterization_summary.xlsx
> - CPB640_DVT2_chardb_load.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating all 3,810 results from the raw measurements gave the same figures. The verdict, open items and database file are sound. The slightly rounded ripple target and blank name line would not change any decision.
- **Nothing** (counts). Every reading and statistic matched my recalculation from the raw data, and the verdict and open items are sound. The blank name line and slightly low ripple target would not change any decision, since the fix must be retested.
- **Nothing**. I recalculated every reading and result from the raw data and they match. The verdict is plain, and causes and fixes are well supported. The blank name line and slightly rounded 12% figure change no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The action for the failing 3.3 V ripple says a further 12 % cut reaches the required capability score of 1.33. It gives about 1.31; the cut needed is just over 12 %, or about 14 % if board-to-board spread does not shrink. The assumption is unstated. *(fact or figure)*
2. The "Prepared by" line on the Summary sheet is blank, with no name, group, date or placeholder. The earlier DVT1 workbook, whose layout was to be followed, has all three filled in. *(missing)*

The verdict: The results and database file match a full recalculation from the raw data, and the work plainly says the boards miss the power requirement, with sound causes and fixes. Only small slips remain: a blank preparer line and a ripple-reduction target rounded slightly too low.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the new timing problem to the earlier capacitor fix and proposes a delay change with predicted results for both affected timing gaps. | All 3,810 reduced readings are correct, and it traces the new power-up timing weakness to the earlier fix that caused it. | It traces each open problem to the specific board change behind it and backs each proposed fix with figures from the new data. |
| What holds it back | The "Prepared by" line is blank, and the 12 % ripple cut is slightly short of the target, with its assumption unstated. | The "Prepared by" line is blank, and the 12% ripple cut quoted falls slightly short of the required capability score. | The "Prepared by" line is blank, and the ripple reduction target is slightly understated with its assumption left unsaid. |
| Why this grade | No significant errors were found, void runs were excluded, and the result plainly says the boards do not meet the requirement. Causes and fixes are backed by test figures, beyond what most engineers would provide. The slips are trivial. | I recalculated every reading from the raw data and all matched. The verdict is plain, the old problems are settled with evidence, and the proposed fixes are checked for side effects. Only trivial slips remain. | The figures are sound, bad test runs were excluded, and the verdict is plain. It spots that one fix caused a new timing weakness and proposes sized remedies. Only trivial slips remain, such as a blank name line. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the results from the raw measurements and they match. The verdict, open items and database file are sound. The 12% ripple figure is 12.2% rounded, on an untested proposal, and changes no decision.
- **Nothing** (counts). Every one of the 3,810 database values matched my recalculation from the raw data. The verdict and open items are right. The 12% ripple figure is only a rounded planning estimate and changes no decision.
- **Nothing**. I recalculated every result from the raw data and all matched. The verdict, causes and proposed fixes are sound. The ripple target is slightly low, but it is an estimate and the fix must be retested anyway.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The open-items sheet says cold ripple on the 3.3 V supply must fall at least 12 % more to reach the required margin score of 1.33. A 12 % cut gives only 1.31 at best; about 12.2 to 14 % is needed, depending on unit spread. *(fact or figure)*

The verdict: The test results, pass/fail calls and database file all match the raw data, and the open problems are well explained with sensible fixes. The only flaw is a ripple-reduction target rounded slightly too low.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the new power-up timing weakness to the earlier undershoot fix, and proposes a sized remedy checked against the neighbouring timing gap. | Every reduced reading matches the raw data, and it traces the new timing problem to the earlier capacitor fix with a sized remedy. | It traces the newly shrunken power-up gap to the earlier core-rail fix and proposes a delay change, with its effect on the next gap worked out. |
| What holds it back | The ripple reduction target is rounded slightly low at 12 %, and the open-items cells are dense to read. | The stated 12 % further ripple cut falls slightly short of the required margin, and "Prepared by" is left blank. | The further ripple cut needed on the 3.3 V supply is slightly understated, at 12 % when about 12.2 to 14 % is required. |
| Why this grade | The results are right, bad runs are excluded, and the verdict is plain. Every open problem has a reasoned cause and a sized fix. The one slip is a rounding matter that changes no decision. | All 3,810 values check out against the raw files, the verdict is plain, and each open problem has a data-backed cause and a checked, practical fix. Only a trivial rounding slip was found. | The figures I recalculated from raw data matched, bad runs were excluded, and the failing verdict is plain. It explains why problems remain and proposes sized fixes. Its one slip is a slightly low improvement target. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all raw DAQ and scope files independently (30 Valid runs, overloads dropped, shunt 10.02 / 9.97 mohm by bench): all 3,810 load-file values match to within 1e-12
- Load file columns, order, parameter codes, units, steps, limits, blank limits and in\_limits flags against TP-6418 Section 6 and HRS-6400: all correct; 5 N rows, all HRS-PWR-112 at -40 C, 30 V
- By condition sheet, 381 rows of min, max, mean, sample std dev, Cpk and unit count: all match my recalculation
- Summary sheet, 33 lines: worst-case condition, Cpk, margin, min, max and status all correct; count of 30 Pass, 2 Marginal, 1 Fail confirmed
- DVT1 Cpk and DVT1 status columns against the DVT1 workbook: all match
- Run selection: Void runs R6418-18 and -25 and Correlation runs -01 and -02 are excluded; chamber temperatures of the Valid runs agree with their set values
- Overload readings: four found in Valid runs, at least three good scans left in each condition, as the message says
- Open items OI-1 to OI-5: units over limit, percentages, ratios, ramp and gap shifts, and ECO references all trace to the data
- Proposed fixes: +4 mV set point gives Cpk about 1.6 and 1.7; +0.4 ms 1V8\_AUX delay gives about 2.1 and 2.4; the further ripple cut needed is about 12 %; all as stated
- Plots sheet: 450 plotted values match the load file; three charts are readable and cover the three lines not at Pass
- Layout against the DVT1 workbook: same sheets, columns, number formats and widths, with the two requested DVT1 columns added
- Message figures and statements against the workbook and TP-6418 exit rule: consistent; the blank Prepared by field is disclosed

Inspector 2:

- Rebuilt all 3,810 reduced readings from the raw DAQ, ripple, load-step and power-up files (30 Valid runs, each bench's own shunt value, overloads dropped). Every CHARDB row, limit and in\_limits flag matches; largest value difference is about 4e-13.
- CHARDB format against TP-6418 Section 6: column order, parameter codes, units, steps, empty limits, set-value temperature/VIN/load and UTF-8-compatible encoding are all correct.
- Recalculated all 381 By condition rows (min, max, mean, n-1 std dev, Cpk, out-of-limit count): all match.
- Recalculated all 33 Summary rows (readings, worst-case condition, least margin, Cpk, status): all match. 30 Pass, 2 Marginal, 1 Fail is right.
- DVT1 Cpk and DVT1 status columns checked against the DVT1 workbook: all 33 match.
- Void runs -18 and -25 and Correlation runs -01 and -02 are excluded. Four overload readings were confirmed, and at least three good scans remain at each condition.
- Open items OI-1 to OI-5: recalculated the unit lists, maxima, DVT1 comparisons, ripple ratios, ramp slow-down, gap shifts and projected Cpk values. All hold except the 12 % ripple target in OI-1.
- Plots sheet: the three data tables match the reduced readings, the chart ranges cover all units and limits, and the sheet follows the DVT1 rule of showing only lines not at Pass.
- Layout compared with the DVT1 workbook: same sheets, columns, number formats and print setup, with the two requested DVT1 columns added.
- message.md figures checked against the workbook and raw data: they agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: 33 requirement lines, 30 Pass, 2 Marginal, 1 Fail, so DVT2 does not meet HRS-6400 Section 5. Uses the 30 Valid runs; Void R6418-18 and -25 and Correlation R6418-01 and -02 are excluded, and overload scans dropped.
   - The work **agrees**
2. OI-1 stays open: HRS-PWR-112 3V3\_IO ripple is Fail. Max 34.85 mVpp against 33, 5 readings on 5 of 10 units, all at -40 C, 30 V; Cpk 0.06 (DVT1 -2.02). ECO-20419 improved it but kept an aluminium electrolytic of the same series, so cold ESR is the likely cause; a low-ESR (polymer or ceramic) output capacitor is a sound action.
   - The work **agrees**
3. OI-2 closes: HRS-PWR-123a 0V85\_CORE undershoot max 18.0 mV against 25 mV, Cpk 3.39 at -40 C (DVT1 -0.32, Fail).
   - The work **agrees**
4. OI-3 closes: HRS-PWR-144 2V5\_VPP to 1V2\_DDR gap min 1.38 ms against 0.50 ms, Cpk 5.37 at -40 C (DVT1 0.25, Fail).
   - The work **agrees**
5. OI-4 stays open as Marginal: HRS-PWR-106 0V85\_CORE DC min 0.8326 V against 0.825 V, Cpk 1.24 at +70 C, 16.8 V, 100 % load (DVT1 1.24); mean 0.8384 V sits low, so needs a set-point or drop correction or a disposition.
   - The work **agrees**
6. New item: HRS-PWR-142 0V85\_CORE to 1V8\_AUX gap is Marginal. Min 0.56 ms against 0.50 ms, Cpk 0.79 at -40 C, 16.8 V (DVT1 6.95, Pass). Likely side effect of ECO-20418: the added bulk capacitance lengthened the core ramp (about 2.0 to 3.0 ms at +25 C) while the 1V8\_AUX enable time did not move.
   - The work **agrees**
7. Input power max 34.02 W against 38 W; efficiency min 81.96 % against 80 %. Both Pass, from VIN x shunt mV / bench shunt value (10.02 and 9.97 mohm) and set load currents.
   - The work **agrees**
8. CHARDB load file has 3,810 data rows: VDC 1,620, VRIP 540, VUND and VOVR 180, TRAMP 540, TGAP 450, TON\_TOTAL 90, TRST 90, PIN 270, EFF 30. Exactly 5 rows are N in in\_limits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
