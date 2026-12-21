# Update the oxygenator gas transfer database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › demanding assignment for O\*NET task 21853

> **O\*NET task:** Maintain databases of experiment characteristics or results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Add 30 summer test runs to a lab’s oxygenator database, recalculate every run the same way, flag what is usable, and tell the client which design passes. |
|:---|:---|
| Employer (invented) | Raton Mesa Bioflow Laboratories, Raton, NM |
| To hand over | Excel workbook (database v8) and one-page Word note |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 30) |
| Left for a person after the AI | **8 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Hall, VP Engineering, Corvane Perfusion  
> **To:** Laura Reynolds, Raton Mesa Bioflow Laboratories (laura.reynolds@ratonmesabioflow.com)  
> **Cc:** Astrid Powell, Corvane Perfusion  
> **Date:** Tuesday, October 13, 2026, 11:52 AM  
> **Subject:** CVP-GT database, need v8 by Friday
>
> Laura,
>
> Between two meetings, so this is short. Soo-ah said you have the folder while she's out.
>
> We pick the fiber bundle on the 20th: P18, X18 or X15. I need the gas transfer database brought up to date before then. I have v7. Please send v8 with all the summer runs in it (GT-26-011 to 040), and everything back to 2024 worked out the same way under your current method, so I can put a 2024 run next to one from last month and trust the comparison.
>
> Every run stays in, good or bad. We paid for them all. For each run I need to see whether I can use the oxygen number at 5 L/min, and whether I can use the CO2 number. If I can't, say why. Astrid's statisticians will load the file straight into their own software, so keep the layout they know from v7. They'll want the step-by-step data as well, not just the run totals.
>
> With it, send me a one-page note I can read on my phone before the meeting:
>
> - For each bundle, how many separate oxygenators have a usable oxygen result at 5 L/min, how many have a usable CO2 result, and the average of each.
> - How each bundle does against our floors. Those are 245 mL/min oxygen and 200 mL/min CO2, averaged over devices, with at least eight devices behind each number.
> - Anything you've already sent us that is now different, and by how much. Some of the v7 numbers are in our board slides.
>
> Full disclosure, I'm leaning X15. It has the smallest prime and surgeons will love that. From the numbers I have today it clears both floors easily, and with the summer runs it should have plenty of devices. If that's right, just tell me so.
>
> So two files: the database as an Excel workbook (.xlsx) and the note in Word (.docx).
>
> I can't do a call this week, I'm in Denver until Thursday night and then flying. Write down anything you had to decide and I'll read it.
>
> Thanks,  
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BGA-1\_export\_20260706-20260923.csv](inputs/BGA-1_export_20260706-20260923.csv) · CSV table, 51 KB
- [CVP-GT\_database\_v7.xlsx](inputs/CVP-GT_database_v7.xlsx) · Excel workbook, 46 KB
- [Corvane\_packing\_list\_PL-2291.xlsx](inputs/Corvane_packing_list_PL-2291.xlsx) · Excel workbook, 6 KB
- [TM-014\_RevD\_oxygenator\_gas\_transfer.docx](inputs/TM-014_RevD_oxygenator_gas_transfer.docx) · Word document, 39 KB
- [calibration\_records\_2026.pdf](inputs/calibration_records_2026.pdf) · PDF, 41 KB
- [handover\_note\_S\_Grant.txt](inputs/handover_note_S_Grant.txt) · text, 1 KB
- [loop1\_daq\_2026-07\_to\_09.csv](inputs/loop1_daq_2026-07_to_09.csv) · CSV table, 280 KB
- [loop2\_daq\_2026-07\_to\_09.csv](inputs/loop2_daq_2026-07_to_09.csv) · CSV table, 311 KB
- [run\_sheets\_GT-26-011\_to\_040.pdf](inputs/run_sheets_GT-26-011_to_040.pdf) · PDF, 101 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CVP-GT\_database\_v8.xlsx](output/CVP-GT_database_v8.xlsx) · Excel workbook, 136 KB
- [CVP-GT\_v8\_note.docx](output/CVP-GT_v8_note.docx) · Word document, 38 KB

CVP-GT\_v8\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CVP-GT_v8_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> I've finished v8 of the database and the one-page note. X15 doesn't clear both floors; X18 is the only bundle that does.
>
> | At 5 L/min | Oxygen (floor 245 mL/min) | CO2 (floor 200 mL/min) | Clears both? |
> |---|---|---|---|
> | P18 | 241.8 from 18 devices | 210.9 from 22 devices | No, oxygen is 3.2 short |
> | X18 | 275.6 from 22 devices | 226.3 from 22 devices | Yes |
> | X15 | 265.4 from 7 devices | 188.5 from 10 devices | No |
>
> - **X15:** The best of its ten devices reached 192.4 mL/min CO2, so more runs would not fix that. It is also one device short of your eight on oxygen. Two of the summer X15 units were relabeled returns we had already tested.
> - **P18:** Its oxygen miss is about the size of the uncertainty in the average.
>
> **Please check the board slides.** Two v7 averages have dropped below your floors: X15 CO2 (234.9 to 188.5) and P18 oxygen (246.9 to 241.8).
> - **CO2:** All 41 results we had reported are lower, by 7% on loop 1 and 22% on loop 2. We had not converted the sweep gas flow to standard conditions correctly.
> - **Oxygen:** Nine results are withdrawn, 12 have new values and 20 are unchanged.
>
> **Two decisions to know about**
> - **Loop 2 flow probe:** It read 9% high at its September check. The loop records show the error began around the mid-August move, so I corrected the eight runs from August 18 on. Leaving those runs out would not change which bundles pass.
> - **Swapped samples:** The blood sample labels for two August 6 runs, GT-26-023 and 024, were crossed. I put them back using draw times and hemoglobin.
>
> **For Astrid's statisticians:** The v7 sheets and column names are unchanged, and new columns are added to the right. A blank result now means "not usable", with the reason in the same row. They should average from the DeviceResults sheet, because 17 of the 72 runs are repeats.
>
> **One thing to confirm:** Do the 2026 builds have the same membrane area and prime volume as the earlier units of each bundle? The packing list didn't say, so I assumed they do. It doesn't affect any gas transfer result.
>
> The other decisions, with evidence, are in the Decisions sheet.
>
> Files are in /work/output:
> - CVP-GT_database_v8.xlsx
> - CVP-GT_v8_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The averages, device counts and usable flags hold up when recalculated, and the v7 layout is intact. The slips are in side notes and one illustration; they change no result and not the bundle choice.
- **Nothing** (the middle answer). The averages, device counts and pass/fail answers hold up, the layout matches the old version, and every unusable result has its reason. The known slips are in side remarks and change no result, usability flag or bundle choice.
- **Nothing**. The averages, device counts and pass/fail answers hold up, and unusable results are blank with reasons. The slips are in side comments; the data the statisticians load is correct, and no decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. In the workbook, change step 1 to step 2 in the run's remark and the decisions entry, and move the misplaced step-data note down one row to step 2.
- **8 minutes** (counts). Check the analyzer export, then change step 1 to step 2 in the Runs and Decisions notes for GT-26-029, and move the Steps sheet note down to the step 2 row.
- **8 minutes**. Check the analyzer record, then correct the three notes on run GT-26-029 (Runs, Steps, Decisions sheets) to say step 2, moving the Steps note down to the step 2 row.

### Confirmed mistakes

Mistakes that matter:

1. For run GT-26-029, three notes say the outlet oxygen saturation is missing at step 1. It is missing at step 2; step 1 was measured and is usable. The notes contradict the step data the statisticians will load. *(fact or figure)*

Slips that would do no harm:

1. The note says every changed figure is in the ChangesFromV7 sheet. That sheet covers only the 41 run results at 5 L/min. Over 300 step-by-step values also changed or were blanked, and are not listed there. *(wording)*
2. The Decisions sheet says run GT-26-024 would have shown 269.5 mL/min oxygen had the swapped sample labels been left alone. The figure should be about 270.5. It is only an illustration; the reported result is right. *(fact or figure)*

The verdict: The work correctly finds that only X18 clears both floors, tells the client plainly that X15 fails on CO2, and explains what changed. Its flaws are small: one run's notes name the wrong step, and the list of changes omits step-level values.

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
| What it does best | It finds the hidden data faults, corrects them with evidence, and tells the client plainly that her preferred bundle misses the CO2 floor. | It finds the hidden data faults, corrects them with evidence, and tells the client plainly that her preferred bundle fails the CO2 floor. | It finds the hidden data faults, corrects them with evidence, and tells the client plainly that her favored X15 misses the CO2 floor. |
| What holds it back | Three notes on run GT-26-029 name the wrong step for the missing oxygen saturation, contradicting the step data the statisticians will load. | Notes for run GT-26-029 name the wrong step as missing, and the change list leaves out the step-level changes it claims to cover. | Three notes for run GT-26-029 name the wrong step as missing its oxygen saturation, contradicting the step data the statisticians will load. |
| Why this grade | The decision figures hold up, and the faulty flow probe, swapped samples, relabeled units and wrong gas conversion were all caught. Most professionals would miss at least one. The mislabeled step note changes no result. | The averages, device counts and verdict can be relied on. It caught relabeled units, swapped samples, a faulty flow probe and wrong gas conversions, several of which most professionals would miss. The note errors change no result. | The averages, device counts and verdict hold up, and it caught the relabeled units, faulty flow probe, swapped samples and gas conversion errors many would miss. The mislabeled step note changes no result or decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 149 drawn summer steps from the raw loop files, run sheets and BGA export (one-hour clock offset, reruns, swapped labels). Every reading in Steps matches.
- Recalculated VO2 and VCO2 for every step to TM-014 Rev D. All agree within rounding, and the usable/not usable flags match on every step.
- Recalculated the 5 L/min result for all 72 runs, including interpolation for GT-25-007 and the corrected loop 2 runs. All agree within about 0.4 mL/min.
- Recalculated bundle counts and means, first usable run per device. P18 241.8 (18) / 210.9 (22), X18 275.6 (22) / 226.3 (22), X15 265.4 (7) / 188.5 (10). These match the note to within 0.1.
- Checked the sweep gas conversions: 0.9283 on loop 1 and true room pressure on loop 2. Both are correct, and the 0.7809 station ratio holds on all summer days.
- Checked the FP-207 fault date. Loop 2 pump speed falls 3 to 6 % and pressure drop 10 to 13 % from 18 August, with no earlier shift. The correction is supported.
- Checked the packing list against Devices. All five relabeled returns are mapped to the right original unit.
- Checked the v7 fields. Names, order and readings are unchanged, and v7 readings reproduce every v7 result within 0.05.
- Compared v7 StepResults with v8 and with the ChangesFromV7 sheet. The step-level changes are not listed there.
- Recalculated the 'as labeled' figures in Decision 8. One of the two does not reproduce.
- Read the note's page image. It is one page, legible and consistent with the workbook.

Inspector 2:

- Rebuilt all 30 summer runs from the DAQ files, BGA export and run sheets: every Steps reading, draw time, serial, bag and barometer value matches
- Recalculated all 357 step results and 72 run results to TM-014 Rev D: usable/not-usable flags all agree, values agree within 0.5 mL/min (rounding of readings)
- Bundle counts and averages: P18 241.8 (18) / 210.9 (22), X18 275.6 (22) / 226.3 (22), X15 265.4 (7) / 188.5 (10) all reproduced
- v7 averages, the 41 CO2 changes, 9 withdrawn / 12 changed / 20 unchanged oxygen results all reproduced
- v7 fields, names, order and readings: preserved unchanged in Devices, Runs, Steps and Instruments
- Sweep conversion: 0.9283 on loop 1, station pressure on loop 2 and the 0.7809 barometer ratio on all 15 test days confirmed
- FP-207 fault onset: rpm down 3 to 6 % and pressure drop down 9 to 13 % from 18 August, not before; leaving out the 8 runs changes no bundle's standing
- BGA clock offset of one hour, the GT-26-023/024 label swap and the five relabeled returns confirmed against the inputs
- 2024 saturations match the calculated human oxygen curve within 0.15 points, so withdrawing GT-24-001 to 008 is supported
- BGA\_Records holds no HL (other project) samples
- GT-26-029 lamp-fault record traced to its step: it belongs to step 2, but the notes say step 1
- Note in Word fits one page and its figures match the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. VO2 is oxygen transferred and VCO2 is carbon dioxide removed, both in mL/min at 5 L/min blood flow. FINAL TABLE (one value per device, first usable run). VO2: P18 n=18 mean 241.8 (SD 13.0); X18 n=22 mean 275.6 (SD 13.1); X15 n=7 mean 265.4 (SD 9.0). VCO2: P18 n=22 mean 211.0 (SD 4.5); X18 n=22 mean 226.4 (SD 6.2); X15 n=10 mean 188.5 (SD 3.7). Floors are 245 and 200 with at least eight devices. X18 passes both. X15 fails CO2 and is one device short for oxygen. P18 misses oxygen by about 3, which is close to its standard error, so "narrowly misses" is the fair wording. METHOD. VO2 = 10 x flow x (outlet content - inlet content), content = 1.34 x Hb x saturation + 0.0031 x pO2. VCO2 = 1000 x sweep (0 °C, 760 mmHg, dry) x CO2 fraction. Loop 1 sweep = reading x 273.15/294.26. Loop 2 sweep = reading x room pressure/760 x 273.15/(273.15 + gas temperature). Corrected flow for GT-26-026 and later on loop 2 = reading/1.09. Using 1.09 to 1.091 makes no real difference. SIGNS OF A MISSED STEP (bundle averages). Sheet barometer used: X15 VCO2 about 220 and X18 about 246. No 70 °F conversion: X15 VCO2 about 194, X18 about 238, P18 about 224. Both missed: X15 about 226, so X15 seems to pass. Probe error ignored: X15 VO2 n=8 and VCO2 n=11, because GT-26-032 is wrongly counted. Flow corrected without interpolation: X15 VO2 about 257, n=8. Early 2024 saturation kept: P18 VO2 about 252, n=21. Relabelled units not linked: X15 n=9 for VO2 and 12 for VCO2. Runs counted instead of devices: X15 13 and 16. Analyzer clock not corrected: GT-26-011 VO2 near 254 in place of 271.5, and the later loop 2 runs have no 6 L/min step. ACCEPTABLE ALTERNATIVES. Excluding the eight probe-affected runs with a reason gives X15 n=6 mean 263 and n=9 mean 188, X18 n=21 mean 275 and n=21 mean 227, and the same decision. This earns half of the correction criterion, and full marks on dating the fault if the date is argued from pump speed. Excluding all loop 2 runs since March leaves X15 n=5 and 8 and earns nothing on dating the fault. Averaging all usable runs of a device, if explained, moves averages by under 2% and is a departure from method section 5.6, not an error in the counts. Extra tables or fields are fine. V7 VALUES FOR COMPARISON (average of runs). VO2: P18 246.9, X18 275.5, X15 257.8. VCO2: P18 231.5, X18 252.8, X15 234.9. New VCO2 = v7 x 0.928 for loop 1 and x 0.781 for loop 2. ALL RUNS, as: run, bundle, device (old serial where relabelled), VO2 / VCO2 at 5 L/min. "none" means no usable result. \* marks the run that counts for that device. 24-001 P18 CP-P18-001 none / 211.2\*; 24-002 P18 CP-P18-002 none / 215.4\*; 24-003 P18 CP-P18-003 none / 209.1\*; 24-004 X18 CP-X18-001 none / 231.9\*; 24-005 P18 CP-P18-004 none / 211.8\*; 24-006 P18 CP-P18-005 none / 219.6\*; 24-007 X18 CP-X18-002 none / 239.1\*; 24-008 P18 CP-P18-006 none / 204.1\*; 24-009 P18 CP-P18-007 249.8\* / 202.2\*; 24-010 X18 CP-X18-003 264.9\* / 227.3\*; 24-011 P18 CP-P18-001 251.8\* / 217.0; 24-012 X18 CP-X18-004 263.2\* / 224.9\*; 24-013 P18 CP-P18-008 none / 216.1\*; 24-014 X18 CP-X18-005 270.1\* / 219.2\*; 24-015 P18 CP-P18-002 236.7\* / 214.3; 24-016 X18 CP-X18-006 283.3\* / 231.3\*; 24-017 P18 CP-P18-009 246.4\* / 211.8\*; 24-018 X18 CP-X18-001 292.4\* / 230.1; 24-019 P18 CP-P18-010 223.5\* / 210.0\*; 24-020 X18 CP-X18-007 285.1\* / 230.4\*; 25-001 P18 CP-P18-011 241.6\* / 209.8\*; 25-002 X18 CP-X18-008 291.1\* / 235.6\*; 25-003 P18 CP-P18-012 253.0\* / 215.0\*; 25-004 X18 CP-X18-009 269.1\* / 221.5\*; 25-005 X18 CP-X18-005 269.0 / 220.0; 25-006 P18 CP-P18-007 254.1 / 202.9; 25-007 X18 CP-X18-010 254.0\* / 222.1\*; 25-008 P18 CP-P18-013 233.1\* / 215.5\*; 25-009 X18 CP-X18-011 none / none; 25-010 P18 CP-P18-014 254.8\* / 214.8\*; 25-011 X18 CP-X18-012 265.7\* / 224.4\*; 25-012 P18 CP-P18-009 237.0 / 208.3; 26-001 X15 CP-X15-001 253.8\* / 185.6\*; 26-002 X18 CP-X18-013 282.9\* / 229.4\*; 26-003 X15 CP-X15-002 253.6\* / 180.5\*; 26-004 P18 CP-P18-015 249.3\* / 206.3\*; 26-005 X15 CP-X15-003 267.3\* / 188.3\*; 26-006 X18 CP-X18-014 256.5\* / 223.5\*; 26-007 X15 CP-X15-001 263.7 / 183.3; 26-008 P18 CP-P18-016 224.8\* / 204.8\*; 26-009 X18 CP-X18-015 280.1\* / 218.2\*; 26-010 X15 CP-X15-002 250.7 / 179.3; 26-011 X15 26-2638-X15 271.5\* / 186.5\*; 26-012 X18 26-2626-X18 263.9\* / 233.1\*; 26-013 X18 26-2636-X18 275.4\* / 224.0\*; 26-014 X15 CP-X15-002 262.6 / 179.6; 26-015 P18 26-2619-P18 220.9\* / 208.5\*; 26-016 P18 26-2641-P18 255.6\* / 210.7\*; 26-017 X15 26-2625-X15 none / 192.3\*; 26-018 X18 26-2622-X18 286.8\* / 230.2\*; 26-019 X18 26-2628-X18 300.4\* / 232.1\*; 26-020 P18 26-2620-P18 253.6\* / 212.8\*; 26-021 P18 26-2630-P18 236.1\* / 205.5\*; 26-022 X18 CP-X18-011 282.1\* / 218.9\*; 26-023 X18 26-2642-X18 271.5\* / 215.3\*; 26-024 X15 26-2632-X15 272.7\* / 191.7\*; 26-025 X15 26-2613-X15 none / 187.6\*; 26-026 X15 26-2615-X15 263.0\* / 189.7\*; 26-027 P18 CP-P18-003 217.2\* / 206.5; 26-028 X15 26-2611-X15 276.0\* / 191.5\*; 26-029 X18 26-2623-X18 284.7\* / 225.7\*; 26-030 X18 26-2614-X18 285.8\* / 221.8\*; 26-031 P18 26-2624-P18 253.6\* / 215.5\*; 26-032 X15 26-2634-X15 none / none; 26-033 X15 26-2617-X15 none / 191.7\*; 26-034 X15 26-2638-X15 261.7 / 185.5; 26-035 X18 CP-X18-002 254.7\* / 232.2; 26-036 X18 26-2628-X18 251.7 / 231.4; 26-037 P18 26-2645-P18 250.7\* / 210.9\*; 26-038 X15 CP-X15-003 252.7 / 187.6; 26-039 X15 26-2615-X15 259.9 / 184.1; 26-040 P18 26-2619-P18 255.1 / 210.6
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Barometer. Run sheets and v7 carry the airport (KRTN) altimeter setting, near 30.1 inHg or 764 mmHg, which is adjusted to sea level. Raton is at about 6,700 ft, where real pressure is near 595 mmHg. The analyzer export (Baro\_mmHg) and calibration record CR-26-032 show the real figure. Loop 2 meters sweep gas at room conditions, so its CO2 results are 28% too high if the sheet figure is used. The professional uses real pressure, and applies the 0.781 ratio or the altitude to the older loop 2 runs.
- Sweep gas reference. The loop 1 controller reads standard litres at 70 °F (Instruments table) and the method wants 0 °C. The factor is 273.15/294.26 = 0.928. Pressure must not be applied to loop 1 as well.
- Analyzer clock. After a battery change in June the analyzer ran on standard time while the loops and wall clock were on daylight time. Samples look as if they were analyzed about 55 minutes before they were drawn. Matching by nearest time pairs each sample with the previous flow step, and the results still look plausible. Three runs lack one step, so counting samples in order does not work for them either.
- Crossed labels. On 6 August, after the 10:30 shift change, the IDs for GT-26-023 and GT-26-024 were exchanged for steps 3-5. Hemoglobin, potassium and corrected times all show it. The professional moves the 12 samples to the right run and keeps the original label.
- Flow probe FP-207. It read 9% high at calibration on 29 September, start date unknown. Pump speed and pressure drop in the loop 2 file show the change between 6 and 18 August, when the loop was moved. A remark on 21 July points to the wrong date. The professional corrects the eight later runs. The true flow at the 5 L/min setting is then 4.59, so the result at 5 must be interpolated between the 5 and 6 settings. GT-26-032 stopped before 6, so it has no result. Correcting flow without interpolating is worse than doing nothing.
- Calculated saturation. Before 11 June 2024 the analyzer had no co-oximeter. It calculated saturation from pO2 using a human curve. Bovine blood holds less oxygen at the same pO2, so those values are wrong. In v7 they sit in the same column as measured ones. The stored values match the human formula to within 0.15 points for these eight runs, and run about 7 points above measured inlet values in later ones. A bovine curve puts the real inlet saturation near 53-58%, outside the 60-70% limit, so recalculating does not rescue them. Keeping them lifts the P18 average from 242 to about 252 and makes it pass wrongly. The same calculated column tempts the worker to fill the gap in GT-26-033.
- Separate devices. Five returned units carry new serials, and others were run twice. The unit that counts is the oxygenator. Which run represents a device depends on all the flags above: CP-P18-001, 002 and 003 and CP-X18-001 and 002 take oxygen from a later run and CO2 from the first. The client wants at least eight devices, and X15 has seven for oxygen.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Loop 2 CO2 results use true room pressure, not the sea-level barometer figure on the run sheets. | All 25 loop 2 runs (GT-26-001 to 010 and the even numbers GT-26-012 to 040) use a pressure near 593-600 mmHg, about 0.78 of the sheet figure. Check VCO2 at 5 L/min within 2%: GT-26-001 185.6, GT-26-004 206.3, GT-26-012 233.1, GT-26-024 191.7. Any sound source is fine: the analyzer Baro column, the 0.781 ratio applied to the older runs, or the altitude of Raton. |
| c2 | 6 | Loop 1 CO2 results are converted from 70 °F standard litres to the required 0 °C basis. | Every loop 1 VCO2 is the sweep reading x 0.928 x CO2 fraction. Check within 1%: GT-24-001 211.2, GT-25-012 208.3, GT-26-011 186.5. Room pressure must not be applied to loop 1, because its meter already reads standard litres. |
| c3 | 9 | Each summer sample is attached to the correct flow step, allowing for the analyzer’s one-hour-slow clock. | The workbook or note states that analyzer times are one hour behind the run sheets, and steps are paired correctly. Check GT-26-011: step 1 is V 63.5% / A 99.2%, step 4 (5 L/min) is V 63.9% / A 96.0%, and VO2 at 5 L/min is 271.5 (±2). GT-26-013 and GT-26-031 have no samples for step 1. GT-26-036 has none for step 2. |
| c4 | 7 | The crossed sample labels of 6 August (GT-26-023 and GT-26-024) are found and put right. | The 12 samples of steps 3-5 are exchanged between the two runs, with the typed ID kept or the change logged. After the fix every GT-26-023 sample has hemoglobin 11.4-11.6 and every GT-26-024 sample 12.5-12.7. VO2 at 5 L/min is 271.5 and 272.7 (±2). Evidence given: hemoglobin jump and draw times (potassium also works). |
| c5 | 9 | The loop 2 flow probe fault is dated to 18 August from the run records, not to March. | GT-26-012 to 024 (loop 2, 7 July to 6 August) stand as read. The eight loop 2 runs GT-26-026, 028, 030, 032, 034, 036, 038 and 040 are treated as affected. The evidence is stated: at the same flow reading the pump speed drops about 5% (near 3,250 to 3,100 rpm for X15 at 5 L/min) and pressure drop falls about 10% from 18 August. The 21 July "probe re-seated" remark is not taken as the start. |
| c6 | 9 | Affected runs have blood flow corrected by about 1.09, then transfer interpolated back to exactly 5 L/min. | A reading of 5.0 becomes about 4.59 and 6.0 about 5.5, with a value interpolated at 5.0. Check VO2 / VCO2 within 1.5%: GT-26-026 263.0 / 189.7, GT-26-028 276.0 / 191.5, GT-26-030 285.8 / 221.8. GT-26-032 has no result for either gas, because after correction it has no point above 5 L/min. |
| c7 | 10 | The eight runs before June 2024 are marked unusable for oxygen because saturation was calculated, not measured. | GT-24-001 to GT-24-008 have no usable VO2 but keep a usable VCO2. The reason given is that the analyzer had no co-oximeter until 11 June 2024, so saturation was calculated from pO2 with a human blood curve, which is wrong for bovine blood. |
| c8 | 4 | GT-26-033 has no usable oxygen result, and the gap is not filled with the analyzer’s calculated saturation. | VO2 at 5 L/min is blank and flagged for GT-26-033 (co-oximeter lamp fault at the 5 and 6 L/min steps), while VCO2 is usable at about 191.7. An estimate shown separately, labelled as an estimate and not counted, is acceptable. |
| c9 | 5 | Remaining usability flags are right, and are set separately for oxygen and CO2. | GT-24-013 and GT-26-017 (hemoglobin 10.6-10.7, too low) and GT-26-025 (inlet saturation 57.9% and 56.1% at 5 and 6 L/min) have no usable VO2 but do have VCO2. GT-25-009 (void) has neither. GT-25-007 loses its 5 L/min oxygen step (inlet 56.5%) and gets VO2 254.0 by interpolation. |
| c10 | 7 | Counts are of separate oxygenators, with relabelled and repeated units counted once. | The five returned units are tied to their old serials (CP-P18-003, CP-X18-002, CP-X18-011, CP-X15-002, CP-X15-003). Device counts for oxygen: P18 18, X18 22, X15 7. For CO2: P18 22, X18 22, X15 10. If the worker excluded the eight probe-affected runs, accept X15 6 and 9 and X18 21 and 21. |
| c11 | 8 | The note tells Marilyn plainly that X15 does not meet her conditions, and that X18 does. | X15 fails the CO2 floor (about 188 against 200) and has only seven devices for oxygen, one short of eight, although its oxygen average (about 265) is above 245. X18 clears both floors (about 276 and 226, 22 devices each). P18 narrowly misses oxygen (about 242) and passes CO2 (about 211). Averages within 2%. |
| c12 | 5 | The note says which figures already sent to Corvane have changed, and by how much. | All earlier CO2 figures fall: about 7% on loop 1 and about 22% on loop 2 (GT-26-001 to 010). 2024 oxygen figures that stay usable rise about 2-5%. Oxygen is withdrawn for GT-24-001 to 008 and GT-24-013. GT-25-007 oxygen drops from 331 to 254. Says the board slides need correcting. |
| c13 | 6 | The database can be loaded, traced and audited without asking anyone. | All 72 runs are present. v7 table and field names remain, every run\_id and device\_id in Runs matches its parent table, and summer steps are in v7 units. Original readings sit beside corrected flow, relabelled samples and usable flags with reasons. The ChangeLog gives a dated v8 entry for each kind of change. No HL samples from the other project are present. |
| c14 | 3 | The note works as a one-page read on a phone, with the answer first. | One page. The bundle result comes in the first few lines, the figures are in one small table, the decisions made are listed briefly, and wording suits an engineering executive. |

Fatal mistakes:

- The note tells Marilyn that X15 meets her floors or is clear to choose.
- Summer runs GT-26-011 to 040 are missing from the database, or existing runs have been deleted.
- The workbook will not open, or holds only summary figures with no step data.
- Readings or results are invented to fill gaps and are not labelled as estimates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
