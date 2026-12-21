# Judge a torque rod from durability data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › demanding assignment for O\*NET task 16608

> **O\*NET task:** Analyze test data for automotive systems, subsystems, or component parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze rig, road and fleet data to decide whether a new truck suspension rod lasts long enough, and how it compares with the current rod. |
|:---|:---|
| Employer (invented) | Stones River Heavy Duty, Inc., heavy truck parts maker, Nashville, TN |
| To hand over | Word report of up to six pages, with customer note, and Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **2 hours**, so 94.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 1 hour 30 minutes, 2 hours, 2 hours 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anita Perez <aperez@stonesriverhd.com>  
> **To:** Tunde Elliott <telliott@stonesriverhd.com>  
> **Date:** Monday, August 10, 2026, 8:12 AM  
> **Subject:** TR-4410N torque rod: rig and road data write-up
>
> Good morning Tunde,
>
> I hope you got some rest after that long stretch on the axle job. Thank you again for that one.
>
> The next one is the TR-4410N torque rod from Oakvale. All the rig work is done, the road load runs are in, and Tariq's teardown report is back. What we don't have yet is anyone's proper analysis of it, and I'd like that to be yours. Bruce Knight has to decide at the launch review on Wednesday, August 19 whether we ship this rod to Harpeth Valley Disposal in place of the TR-4410.
>
> I need to know two things. Does TR-4410N meet the life requirement in the test plan on Harpeth's trucks? And how does it compare with the TR-4410 in that same service? Please give me life in miles for both rods.
>
> Scott Russell at Harpeth kindly sent the history on the rods they run now, so tell us how far the rig-based numbers agree with what his trucks have seen. Wei Lucas at Oakvale has also asked us to leave out N-07. Please settle that in the report.
>
> What I'd like back:
>
> 1. A report in Word, six pages at most, written for Bruce. Put the answer on the first page, with the charts and tables he needs to trust it. Include how sure you are and what that rests on.
> 2. An Excel workbook behind it, with a result for every specimen and the working from the road data through to miles, so someone else here could check it.
> 3. At the end of the report, three or four sentences Grace Pruitt can send to Scott about how the rod did. She has a line pencilled in already, in the email thread in the folder. Fix it or replace it as you see fit.
>
> Please leave design changes and any further testing out of it. Bruce will take those up with Oakvale himself.
>
> Everything is in the folder, and the test plan is the place to start. I'd love to have it by end of day Friday so I can read it over the weekend.
>
> Thank you, Tunde. I'm glad this one is in your hands.
>
> Anita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MR-26-118\_teardown\_report.pdf](inputs/MR-26-118_teardown_report.pdf) · PDF, 54 KB
- [RE\_TR-4410N\_specimen\_N-07.eml](inputs/RE_TR-4410N_specimen_N-07.eml) · email, 2 KB
- [RLD\_run03\_residential.csv](inputs/RLD_run03_residential.csv) · CSV table, 1.2 MB
- [RLD\_run05\_transfer.csv](inputs/RLD_run05_transfer.csv) · CSV table, 609 KB
- [RLD\_run08\_landfill.csv](inputs/RLD_run08_landfill.csv) · CSV table, 761 KB
- [RLD\_run\_sheet.xlsx](inputs/RLD_run_sheet.xlsx) · Excel workbook, 7 KB
- [TP-4410-26\_test\_plan.docx](inputs/TP-4410-26_test_plan.docx) · Word document, 38 KB
- [harpeth\_rod\_history.xlsx](inputs/harpeth_rod_history.xlsx) · Excel workbook, 9 KB
- [harpeth\_zone\_mileage.xlsx](inputs/harpeth_zone_mileage.xlsx) · Excel workbook, 23 KB
- [rig\_history.csv](inputs/rig_history.csv) · CSV table, 284 KB
- [rig\_test\_log.xlsx](inputs/rig_test_log.xlsx) · Excel workbook, 9 KB
- [station\_load\_cell\_calibrations\_2026.pdf](inputs/station_load_cell_calibrations_2026.pdf) · PDF, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR-4410N\_life\_report.docx](output/TR-4410N_life_report.docx) · Word document, 294 KB
- [TR-4410N\_life\_workbook.xlsx](output/TR-4410N_life_workbook.xlsx) · Excel workbook, 116 KB

TR-4410N\_life\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-4410N_life_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR-4410N_life_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anita,
>
> The TR-4410N report (four pages, written for Bruce) and the workbook behind it are done.
>
> **TR-4410N does not meet the 60,000-mile requirement on Harpeth's trucks, and we expect it to fail sooner than the TR-4410.** I recommend we don't ship it to Harpeth in its place. These are the figures for unit 2614, Harpeth's 90th percentile truck:
>
> | | TR-4410N | TR-4410 |
> |---|---|---|
> | B10 (one rod in ten failed), best estimate | 49,000 mi | 78,000 mi |
> | B10 at 90% confidence, which the plan tests | 27,000 mi | 57,000 mi |
>
> - **Why July looked better:** TR-4410N does last longer at the heavy rig loads. Harpeth's trucks do most of their damage at lighter loads, where the tube-to-eye weld gives out first.
> - **Harpeth's history:** For their 88 rods, our method predicts 13.5 bushing failures, and they have had 13. Adding their rods raises the TR-4410's 90% figure to 69,000 miles.
> - **N-07:** It stays in. It was a random rod from the production lot. Without it the best estimate rises to 63,000 miles, but the 90% figure is only 39,000, so the rod still falls short.
> - **How sure we are:** About 72% that TR-4410N's B10 is under 60,000 miles, and about 87% that it is shorter than TR-4410's. The weak spot is that no rod was tested below 8,400 lbf, where about 85% of the weld's life is used. Harpeth's history can't check the weld.
>
> **Corrections to the data**
> - The station 3 load cell read 7% high from June 8, so four rods saw less load than the log says.
> - The landfill run used a second signal conditioner that read 10% low.
> - I removed 34 electrical spikes from the road data.
> - I used the plan's 25% stiffness loss as failure, not the rig shutdown count.
>
> **Assumptions:** The three short road runs on unit 2611 stand for all running of each kind. Last year's zone mix stands for each truck's whole life.
>
> **Grace's line to Scott:** It shouldn't go out. A four-sentence replacement is at the end of the report. Please have her hold it until Bruce has decided, because it tells Scott the rod fell short.
>
> Tunde
>
> Files are in output/:
> - TR-4410N_life_report.docx
> - TR-4410N_life_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours | 1 | 2 |
| Without it | 3 hours | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answer is clear, sound and checked against the customer's own trucks, and the main calculation can be followed in the workbook. The known slips are in side figures, and correcting them would not change the decision.
- **Nothing** (the middle answer). The answer is clear, and the main mileage figures trace from rig and road data through working formulas. The known faults, some unexplained side figures and slightly flattering rig averages, would not change Bruce's decision or the customer note.
- **Nothing**. It answers both questions clearly on page one, and the main mileage figures can be traced from road data to result. The unadjusted averages, typed-in side results and wrong colour key do not change the decision against shipping.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 hours**. Add working formulas or runnable code, with inputs and method notes, for every typed-in confidence figure, combined-data lower bound and sensitivity case, then confirm each matches the report.
- **3 hours** (counts). Add formulas or the code, inputs and settings behind every typed-in result (confidence figures, combined-data lower bound, Harpeth fits, sensitivity cases), rerun them, and correct any figure that differs.
- **4 hours**. Replace the typed-in confidence figures, Harpeth-based results and sensitivity rows with live formulas or included code, inputs and outputs, then confirm they match the report.

**Confirmed mistakes**

Mistakes that matter:

1. Several reported results, including the 87% confidence, the 69,000-mile lower bound for the current rod and most of the sensitivity table, are typed into the workbook without working. The request was for a workbook a colleague could check, so these needed their method shown. *(missing)*

Slips that would do no harm:

1. Table 2's averages at 12,500 and 9,000 lbf include three rods that really ran 6.5% lighter, unadjusted and without a note. The new rod's advantage at 12,500 lbf is about 1.53 times, not 1.68, and overall about 1.51, not 1.56. *(fact or figure)*
2. The workbook's assumptions say the average load within the big road cycles is about 500 lbf or less. Many are higher: around 600 lbf on residential routes and typically 930 lbf in the largest landfill cycles. The life results barely change. *(fact or figure)*
3. The workbook says every figure in black is a live formula, but many black figures are typed in, such as the failed or not-failed flags and the failure counts. The values are correct; the colour key is wrong. *(wording)*

The verdict: The main answer is sound: the new rod misses the 60,000-mile requirement and probably wears out sooner than the current one, and the mileages hold up when recalculated. The weak spots are some headline figures without working and a slightly flattering rig comparison table.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows why good rig averages become shorter life on real trucks, after correcting the bad load cell, road-data spikes and calibration error. | It finds the hidden data faults, treats weld and bushing separately, and gives Bruce a clear, correct no in miles on page one. | It finds the hidden data faults, fits weld and bushing separately, and shows the new rod falls short in miles, checked against Harpeth's own rods. |
| What holds it back | Several confidence figures and most sensitivity results are typed into the workbook without working, so a colleague cannot fully check them. | Several secondary workbook results, including the 87% confidence, 69,000-mile bound and most sensitivity cases, are typed in without working a colleague could check. | Several confidence figures and most sensitivity results are typed into the workbook without working, so a colleague cannot fully check them. |
| Why this grade | The launch decision is clear on page one and well supported, including a close match to the customer's own failures. Most professionals would miss some hidden data faults. The unexplained workbook figures do not change the answer. | The main answer is right, traceable from road data to miles, and checked against the customer's own trucks. Most professionals would miss some of the data faults it caught. The untraced figures are supporting ones and don't change the decision. | The answer is right, on page one, and well supported. It catches the bad load cell, the landfill calibration error and the misleading averages, which many professionals would miss. The unexplained workbook figures do not change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The verdict, both rods' mileages, the field check and the N-07 ruling are sound and traceable. The remaining slips sit in a background comparison and workbook notes, and would not change Bruce's decision or the customer note.
- **Nothing** (the middle answer). It answers both questions clearly, catches the faults in the test data, and its mileage predictions match Harpeth's own rod history. The known slips are in side figures and would not change Bruce's decision.
- **Nothing**. The verdict, both rods' mileages, the check against Harpeth's trucks and the N-07 ruling are sound and traceable. The slips, such as one comparison ratio slightly high and two untraced figures, would not change Bruce's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**. Add sheets showing the 2,000 simulated test repeats behind the 87%, and the combined rig-and-Harpeth calculation behind the 69,000 miles, then link both results to them.
- **2 hours** (counts). Add sheets showing the 2,000 simulated rig repeats behind the 87% and the combined rig-and-Harpeth fit behind the 69,000 miles, then link both typed results to them.
- **2 hours 30 minutes**. Add workbook sheets showing the 2,000 simulated rig repeats and the combined rig-and-Harpeth fit behind the 69,000-mile limit, then link both typed results to them.

### Confirmed mistakes

Mistakes that matter:

1. Two page-one results, the 87% confidence that the new rod is shorter lived and the current rod's 69,000-mile lower limit, are typed into the workbook with no working. The request wanted a workbook others could check. The values do hold up when recalculated. *(missing)*

Slips that would do no harm:

1. Table 2 averages three rods that ran 6.5% below the stated load without adjusting or noting it, though the workbook says this was put right. The new rod's advantage at 12,500 lbf should be about 1.53, not 1.68, and overall about 1.51, not 1.56. *(fact or figure)*
2. The workbook's assumptions say the big road load cycles have an average offset of about 500 lbf or less. Around half exceed that, and some reach 1,000 to 1,800 lbf. The effect on the life figures is small. *(fact or figure)*

The verdict: The work correctly finds that the new rod misses the 60,000-mile requirement and will probably fail sooner than the current one, with data faults caught and a sound field check. Two headline figures lack working, and one comparison table slightly flatters the new rod.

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
| What it does best | It separates weld wear from rubber wear and shows why a rod that won on the rig loses on Harpeth's lighter road loads. | It finds the hidden data faults and separates weld from rubber wear, reaching a correct, well-supported no on page one. | It separates weld life from bushing life and shows why a rod that won on the rig would fail sooner on Harpeth's trucks. |
| What holds it back | Two page-one figures, the 87% confidence and the 69,000-mile bound, are typed into the workbook without working, so a colleague cannot trace them. | Two page-one figures, the 87% confidence and the 69,000-mile bound, sit in the workbook as typed values that a colleague cannot trace. | Two page-one figures, the 87% confidence and the 69,000-mile bound, are typed into the workbook with no working for a colleague to check. |
| Why this grade | It gives a clear, correct no on page one, catches the faulty load cell, the low-reading road recorder and the electrical spikes, and checks itself against Harpeth's rods. The untraced figures hold up and don't change the decision. | The decision is right, clear and checked against the customer's own trucks. It catches a bad load cell, a misreading amplifier and false spikes that many would miss. The remaining slips do not change the answer. | It gives Bruce a clear, correct no on page one, finds the hidden faults in the rig and road data, and checks itself against Harpeth's history. The untraced figures hold up and do not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Stiffness-loss and fracture life for all 34 rods, recomputed from rig\_history.csv and the log: matches the Specimens and Stiffness sheets.
- Station 3 load cell fault (7% high, rods C-09, N-11, N-14, N-16): confirmed from calibration record LC-26-089 and the stiffness step. Correctly used in the life-curve fits.
- Road data: miles, 34 spikes (4 + 30), zero drift, 1.11 shunt scaling and peak loads all reproduced. The workbook's rainflow code runs and gives the same counts.
- Weibull/load-life fits for TR-4410 bushing, TR-4410N bushing and TR-4410N weld: my own maximum-likelihood fit gives the same parameters.
- B10 on unit 2614: I get 48,755 and 78,258 miles, with 90% bounds of 27,190 and 57,375. These match the reported 49,000/78,000 and 27,000/57,000.
- 90th percentile truck: unit 2614 ranks 4th of 44 for both rods. Fleet medians, 26 trucks below 60,000, and about 10 vs 1-2 failures all reproduce.
- Harpeth history: 88 rods, 13 bushing failures and 75 survivors are classified correctly. Expected failures 13.5, life ratio 1.01, fleet B10 95,500 and joint bound about 69,100 all reproduce.
- N-07 left out: best estimate 63,300 and bound 38,700. Matches the report.
- What-if cases (loads +/-10%, weld slope 3, no shunt correction, no station 3 correction, spikes left in, weld curve flattening): all reproduce.
- Confidence of 72% (B10 under 60,000) reproduced. My 500-run bootstrap gives 0.89 for 'shorter than TR-4410' against the reported 0.87, with the same 0.3 to 1.2 range.
- Table 2 averages: the arithmetic matches the Specimens sheet, but the station 3 rods are averaged at the wrong load (see mistakes).
- Teardown facts, the Oakvale email quotations, calibration tolerances and dates checked against inputs: correct.
- Request checklist: four pages, answer on page 1, charts present, N-07 settled, four-sentence note for Scott, no design or further-testing advice. All met.
- Page images of the report: charts and tables are readable and agree with the text.

Inspector 2:

- Recomputed the 25% stiffness-loss life for all 34 rods from rig\_history.csv: every value matches the Specimens and Stiffness sheets.
- Station 3 cell: 1.07 ratio and June 8 start confirmed from the calibration record and the step in rig stiffness. The right four rods are corrected.
- Reprocessed the three road runs: 34 spikes (4, 0, 30), shunt scale 1.1106, miles 1.748, 11.284 and 2.159, and peak loads all match.
- Ran the rainflow code printed in the workbook: its counts match the Rainflow sheet exactly in all 150 bins.
- Refitted the bushing and weld Weibull curves by maximum likelihood: all parameters match.
- B10 on unit 2614: I get 48,755 and 78,258 miles against 48,762 and 78,294 reported. The 90% bounds are 27,186 and 57,375, also matching.
- Without N-07: best estimate 63,328 and bound 38,662 miles, matching the report.
- Fleet ranking: unit 2614 is 4th of 44 for both rods, 26 trucks fall below 60,000 miles for TR-4410N and none for TR-4410. Matches.
- Harpeth check: 13 failures, 75 survivors, 13.47 expected, life ratio 1.01 (0.90 to 1.15), combined bound 69,098 miles. Matches.
- Simulated repeats of the rig program: about 88% chance TR-4410N has the shorter B10, against 87% reported.
- Table 4 cases (loads +/-10%, weld slope 3.0) and the one-curve fit reproduce. The flattening cases reproduce with a shallower second slope below the knee.
- Table 2 averages: they reproduce only if rods run at reduced true load are averaged in uncorrected with the full-load rods.
- Teardown counts, N-07 facts, Wei Lucas's statements and Grace's quoted line all check against the source files.
- Scope: four pages, answer on page 1, four-sentence note to Scott, no design changes or further testing. All as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICT. TR-4410N does not meet the requirement. On the 90th percentile Harpeth truck its B10 life (miles by which 10% of rods have failed) is about 50,000 miles, with a 90% lower limit of about 27,000 to 32,000, against 60,000 required. TR-4410 is about 80,000 miles, with a lower limit of about 57,000 to 60,000. The limits are wide and overlap, so a careful report says the new rod is probably about a third shorter-lived and certainly not shown to be better. It may also note that rig data alone put the current rod's lower limit right at 60,000.
   - The work **agrees**
2. HOW IT IS REACHED.<br>1) Road data. Load = mV/V x 9,850 lbf, times 1.250/1.1255 for the landfill run. Replace single-sample spikes (30 landfill, 4 residential, 0 highway). Rainflow count (ASTM E1049 or equal). Distances from speed: residential 1.75 mi, highway 11.28 mi, landfill 2.16 mi. Damage per mile as equivalent cycles of 18,000 lbf range (that is, +/-9,000 lbf): at slope 3, residential 10.1, highway 0.27, landfill 87; at slope 5, 3.4, 0.02 and 66. Slow zero drift does not matter, because ranges are used. Mixing up amplitude and range puts lives out by 8 to 30 times.<br>2) Rig data. Failure cycles at 25% stiffness loss / cycles at shutdown, by specimen: C-01 34731/39150; C-02 77612/88765; C-03 19541/21564; C-04 738366/841306; C-05 26467/29421; C-06 192493/220691; C-07 118593/135237; C-08 18499/20392; C-09 439386/501879; C-10 32140/35991; C-11 185872/211628; C-12 142511/162200; C-13 926519/1061473; C-14 29569/32985; C-15 745993/848538; C-16 234452/266216; C-17 605068/685591; N-01 47627/59460; N-02 132662/178710; N-03 51468/67715; N-04 none/791606; N-05 114308/152143; N-06 43898/57235; N-07 none/355527; N-08 none/48396; N-09 420741/428186; N-10 none/667731; N-11 none/174857; N-12 62763/82296; N-13 none/1208593; N-14 412108/416995; N-15 44977/58640; N-16 none/959881; N-17 none/253452. N-09 and N-14 cross 25% only as the weld is letting go, so counting them as bushing failures or not is acceptable. N-11 is a fixture failure: unfailed at 174,857. Station 3 loads after June 8 are divided by 1.07.<br>3) Fits, Weibull with a straight load-life line on log scales, by maximum likelihood. Characteristic life at +/-9,000 lbf, slope, Weibull shape: TR-4410N weld 911,000, 3.2, 3.4 (10 failures); TR-4410N bushing 1.76 million, 5.1, 3.8; TR-4410 bushing 778,000, 4.7, 3.9. Lognormal fits give about 51,000 miles for the weld and 74,000 for TR-4410. Regression by mode is acceptable if unfailed rods are dealt with.<br>4) Fleet. For each truck, damage per mile = sum of zone share x zone damage. 90th percentile truck B10: weld 50,300; TR-4410N bushing alone about 194,000; both TR-4410N modes together about 50,200; TR-4410 79,500. Typical (median) truck: weld 58,400; TR-4410 98,700. Chance of one rod failing by 60,000 miles on the 90th percentile truck: about 18% TR-4410N, 3% TR-4410.<br>5) Field check. 88 positions, 29 removed: 13 bushing failures, 8 changed with the other side, 8 other work. Predicted failures at the miles run: 13.5. Field Weibull B10 95,500, shape 3.4, against 98,700 predicted for the typical truck.
   - The work **agrees**
3. OTHER ACCEPTABLE CHOICES. Weld slope fixed at 3: 43,800, lower limit 32,400. Reduced damage for small weld cycles (Haibach, slope 5 beyond 10 million cycles): 45,800 to 52,800. None reaches 60,000. Weld life should be based on load range with no mean-load correction, since welds carry high built-in stress. Good reports may say so, but it is not required.
   - The work **agrees**
4. WHAT COMMON MISTAKES GIVE (TR-4410N B10). One line through all failures at shutdown: about 70,700 (lower limit 45,000). One line at first failure: 69,500. N-07 dropped: 65,800 (lower limit 39,000). Average truck, weld: 59,800. Landfill gain not corrected: 55,800, with TR-4410 at 102,800. Pooled line and gain not corrected: 83,000. Station 3 not corrected: 53,000. Only spikes above 20,000 lbf removed: 41,700, with TR-4410 at 47,800. Five-point median filter: 58,800, with TR-4410 at 105,400. Spikes left in: 15,800, with TR-4410 at 3,000. TR-4410 from shutdown counts: 91,000. A life inside an accepted range can still hide one of these, so check the steps in c5 to c9 in the workbook.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Failure mode changes with load. At the heavy rig load the TR-4410N bushings usually fail first. At the light load every rod breaks at the weld. Weld life rises more slowly as load falls (slope about 3, the accepted value for welded steel) than bushing life (about 5). One line through all failures gives about 70,000 miles and a false pass. Files: rig\_test\_log.xlsx, rig\_history.csv, teardown report, plus knowledge of competing failure modes.
- The rig averages favor the new rod at 2.08, 1.58 and 1.01 times the current one. Truck loads lie mostly below the lightest rig load, where the order reverses. The professional compares lives in service, not rig averages.
- Cycles at shutdown are not failure cycles. The rig trips at about 40% stiffness loss, while the plan defines failure at 25%. The new bushings soften gradually, so shutdown overstates them by about 30%, against 10 to 15% for the current rod. For the weld mode, though, the full shutdown count is the correct unfailed run time.
- The landfill road run has single-sample connector spikes, half of them of believable size. It also reads 10% low, which only the shunt checks on the run sheet show. Damage rises with the 3rd to 5th power of load, so both matter greatly.
- Station 3 was reading 7% high at the June 29 calibration, so true loads were lower. The calibration record does not say when this began. The hard-over remark on C-09 (June 8) and the 7% step in apparent stiffness of later station 3 rods date it.
- The supplier asks to drop N-07, the earliest light-load weld break, for lack of fusion. Dropping it lifts the best estimate above 60,000. It is a random production piece, so it stays. The result is shown both ways.
- Only 13 of the 29 rods removed by Harpeth failed. The rest came off with the other side or for other work. Counting all 29 gives a field B10 of about 75,000 and a false mismatch with the rig.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Says TR-4410N does not meet the 60,000 mile requirement, with a correct B10 life. | Plain statement on page one that the requirement is not met (or not shown). Best-estimate B10 for TR-4410N on the 90th percentile truck is about 50,000 miles. Accept 43,000 to 57,000. |
| c2 | 12 | Analyzes weld fracture and bushing failure in TR-4410N as two separate failure modes. | Two load-life lines for TR-4410N: weld slope about 3.2 (accept 2.8 to 3.6) and bushing slope about 5 (accept 4.5 to 5.6). In each, rods that ended by the other mode, and N-11, stay in as unfailed run time (suspensions). Says the weld governs on the trucks. |
| c3 | 10 | Finds that TR-4410N is worse than TR-4410 in truck service, although it looks better on the rig. | TR-4410 B10 about 80,000 miles (accept 70,000 to 92,000) against about 50,000 for TR-4410N, roughly a third less. Explains why the 1.56 average misleads: the advantage shrinks from 2.1 to 1.6 to 1.0 as load falls, because the flatter weld line takes over, and truck loads are mostly below the lowest rig load. |
| c4 | 7 | Gives a 90% one-sided lower confidence limit on the TR-4410N B10 and compares it with 60,000. | Lower limit between 26,000 and 43,000 miles, with the method named (likelihood ratio gives about 27,000, normal approximation about 31,000, weld slope fixed at 3 about 32,000). Uses the limit, not just the best estimate, to judge the requirement. |
| c5 | 7 | Removes the single-sample electrical spikes from the road data and keeps the real load peaks. | Finds about 30 one-sample spikes in the landfill run and 4 in the residential run, including those of believable size, and replaces them before cycle counting. Real peaks of 10 to 20 samples are kept: corrected landfill extremes are about +13,800 and -14,600 lbf. |
| c6 | 7 | Corrects the landfill run for the low signal gain shown by the shunt checks. | Landfill loads are multiplied by about 1.11 (1.250 / 1.1255) because the shunt step fell when conditioner SC-07 was fitted. The other two runs are unchanged. Effect is stated or visible: uncorrected landfill loads lengthen TR-4410 life by about 30%. |
| c7 | 7 | Takes bushing failure from the 25% stiffness loss, not from cycles at shutdown. | Failure cycles are worked out for every bushing failure from the cyclic history. Examples, within 4%: N-02 133,000 (shutdown 178,710), N-05 114,000, N-15 45,000, C-04 738,000, C-13 927,000. N-01 is shown to have lost 25% at about 47,600 cycles, before its weld broke at 59,460. |
| c8 | 6 | Corrects station 3 loads for the load cell error, only for rods run after the 8 June incident. | Actual load is indicated load divided by 1.07 for C-09, N-11, N-14 and N-16 (about 8,411 and 11,682 lbf). C-02, N-04 and N-08 are left alone. The start date is supported by the 7% jump in apparent stiffness or the hard-over remark on C-09. |
| c9 | 5 | Picks the 90th percentile truck by damage per mile, calculated from each truck's own zone mix. | Damage per mile is calculated for all 44 trucks from their residential, highway and landfill shares, and the 90th percentile is taken separately for each failure mode. The ranking differs by mode: near units 2754 and 2614 for the weld, 3220 and 2614 for the bushing. |
| c10 | 8 | Checks the rig-based TR-4410 prediction against Harpeth's rod history, counting only true failures. | Counts 13 bushing failures among 29 removals. The 8 changed with the other side, the 8 removed for collision or axle work, and the 59 still running are kept as unfailed miles. Finds good agreement: about 13 failures predicted, or field B10 about 95,000 miles against about 99,000 predicted for a typical truck (within 20%). Notes that this supports the road loads and bushing method, not the TR-4410N weld life. |
| c11 | 6 | Keeps N-07 in the analysis, gives sound reasons, and shows the result without it. | N-07 stays because it was a random piece from the production lot and broke by the same weld mode. Lesser root defects were also seen in N-04 and N-16. Without it the B10 is about 66,000 miles (accept 58,000 to 74,000), but the lower limit, about 39,000, still misses 60,000. |
| c12 | 5 | The note for Scott Russell is true, plain and safe to send. | Three or four sentences that drop both of Grace's claims ("half again as long" and "better than 60,000 miles in hand"). Says the new rod did not show the required life for Harpeth's work, or is not being offered on these results. No blame on the supplier and no new promise. |
| c13 | 4 | States the limits that really matter to the confidence in the answer. | Names at least three: most truck damage comes from loads below the lowest rig level, so the line is extended; one truck and one short run per segment, about 2/3 loaded; small sample, with five rods at level C; how small weld cycles are treated; one production lot. Says whether each could change the verdict. |
| c14 | 4 | A chart shows both rods and both failure modes against load, with truck loads placed on it. | One clear load-life chart, log scales, units labelled, unfailed rods marked differently, separate lines for the weld and the two bushings. The reader can see the weld line take over as load falls to truck levels. |

Fatal mistakes:

- Tells Bruce Knight that TR-4410N meets the 60,000 mile requirement, or is fit to ship to Harpeth on this evidence.
- The note for Scott Russell claims that TR-4410N outlasts the current rod or has 60,000 miles in hand.
- Cycle-counts the road data with the electrical spikes left in, so that lives come out at a few thousand miles and are reported as real.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
