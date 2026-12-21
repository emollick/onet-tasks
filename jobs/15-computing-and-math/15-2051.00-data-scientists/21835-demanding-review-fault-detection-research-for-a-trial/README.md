# Review fault-detection research for a trial slot

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21835

> **O\*NET task:** Read scientific articles, conference papers, or other sources of research to identify emerging analytic trends and technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read eight research papers on refrigeration fault detection, restate their results for one monitoring fleet, and advise which technique deserves the single autumn trial. |
|:---|:---|
| Employer (invented) | Ansley Refrigeration Services, Atlanta, GA |
| To hand over | Word memo of up to five pages and Excel evidence workbook |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **35 minutes**, so 97.8% of a person's time is saved (three judges: 26 minutes, 35 minutes, 51 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Richardson, VP Analytics, Ansley Refrigeration Services  
> **To:** Tuan Coleman  
> **Date:** Monday, July 13, 2026  
> **Subject:** Research review for the technology steering group, due noon Thursday, July 16
>
> Tuan,
>
> The steering group meets Tuesday, July 21, and will decide what goes into the October trial slot. I need a research review they can decide from. The eight papers are in the folder, with Joe Howell's operating profile, last year's dispatch log, and a note Roger Rivera forwarded on Friday.
>
> Read all eight properly. I don't want abstracts retyped.
>
> Send me two things.
>
> **1. A memo in Word, five pages at most,** addressed to the steering group. It must:
>
> - Say what is really changing in fault detection research for our kind of equipment, and how solid the evidence is.
> - Give a verdict on each technique: trial, watch or drop. For anything on watch, say what would change your mind.
> - Name the one thing to put in the October slot, with the settings we should run it at, or tell me to leave the slot empty. If you name something, write the rule for continuing or stopping when the twelve weeks end, and tell me what the trial can and can't show.
> - Answer Roger. He wants to know if the 94% is right. Give him two or three sentences he can say to a customer, with the support behind them.
>
> **2. A workbook in Excel** behind the memo. For each paper: what it claims, how it was measured, and what that comes to on our fleet, with our failures, under Joe's definitions. I want useful catches a year, false tickets a day, and how many tickets the desk opens for each useful catch. Keep the formulas live so I can check them. Where a paper can't support one of those numbers, leave it blank and say why.
>
> Every figure in either document carries its source, by paper and table or section. If you calculated it, say so. If you assumed something, say that too.
>
> The group is Roger, Joe, our finance director and me. Only Joe and I will open the workbook. Write the memo for the other two.
>
> I will be asked to defend this line by line, so don't give me anything you couldn't defend yourself.
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Munoz\_2025\_FrostFM.pdf](inputs/01_Munoz_2025_FrostFM.pdf) · PDF, 125 KB · marked "simulated" for this repository
- [02\_Nelson\_2026\_Transfer\_Evaluation.pdf](inputs/02_Nelson_2026_Transfer_Evaluation.pdf) · PDF, 140 KB · marked "simulated" for this repository
- [03\_CRB\_Consortium\_2024\_CRB-24\_Benchmark.pdf](inputs/03_CRB_Consortium_2024_CRB-24_Benchmark.pdf) · PDF, 146 KB · marked "simulated" for this repository
- [04\_Morgan\_2026\_Alarm\_Budgets.pdf](inputs/04_Morgan_2026_Alarm_Budgets.pdf) · PDF, 135 KB · marked "simulated" for this repository
- [05\_Bennett\_2025\_Normal\_Behaviour\_Residuals.pdf](inputs/05_Bennett_2025_Normal_Behaviour_Residuals.pdf) · PDF, 116 KB · marked "simulated" for this repository
- [06\_REDL\_2024\_AmpNet.pdf](inputs/06_REDL_2024_AmpNet.pdf) · PDF, 90 KB · marked "simulated" for this repository
- [07\_SSRG\_2026\_Language\_Model\_Triage.pdf](inputs/07_SSRG_2026_Language_Model_Triage.pdf) · PDF, 65 KB · marked "simulated" for this repository
- [08\_WG\_2026\_Survey.pdf](inputs/08_WG_2026_Survey.pdf) · PDF, 124 KB · marked "simulated" for this repository
- [09\_ROC\_Operating\_Profile\_rev6.docx](inputs/09_ROC_Operating_Profile_rev6.docx) · Word document, 38 KB
- [10\_Dispatch\_Log\_FY26.xlsx](inputs/10_Dispatch_Log_FY26.xlsx) · Excel workbook, 101 KB
- [11\_Fw\_FrostFM\_pilot\_for\_Ansley.eml](inputs/11_Fw_FrostFM_pilot_for_Ansley.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Steering\_Group\_Memo\_October\_Trial.docx](output/Steering_Group_Memo_October_Trial.docx) · Word document, 121 KB
- [Steering\_Group\_Workbook.xlsx](output/Steering_Group_Workbook.xlsx) · Excel workbook, 162 KB

Steering\_Group\_Memo\_October\_Trial.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Steering_Group_Memo_October_Trial.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Steering_Group_Memo_October_Trial.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> I've finished the memo (four pages) and the workbook behind it.
>
> **The answer**
> - **October slot:** run one trial. It is paper 4's alarm limit, shared across groups of similar racks and set at one false alarm per rack every 1,000 days. It is the only method and setting in the eight papers that meets both of Joe's desk rules.
> - **On our fleet:** I calculate about 230 useful catches a year out of 742 failures, 3.4 false tickets a day, and 6.4 tickets opened per useful catch. Joe's limit is 8.
> - **Roger's 94%:** it isn't right as Brightloop put it. That test starts its clock when the rack's own alarm goes off, so it doesn't measure early warning. The independent test found four hours' warning on 29% of failures, level with much simpler tools. His sentences for customers are in section 2. One customer has already repeated the 94% to his board, so that call should come soon.
>
> **Where you'll be pushed**
> - **The margin is thin.** The study's sample size alone puts the 6.4 anywhere from 5 to just over 8. My summer-only figure is 7.9.
> - **Paper 4 is a preprint.** It is not peer reviewed, and nobody else in the folder has repeated it.
> - **The 230 assumes every rack behaves like those studied.** The study covers only racks like 1,314 of ours; on those alone it is about 131.
> - **The trial is small.** Expect about 8 useful catches, which is why the rule has a middle band with a tie-breaker.
> - **Some of it is my judgment.** That covers the minimum catch counts in the rule, how repeat tickets are handled, and which days the model is fitted on. The memo says so for each.
>
> **Before Tuesday**
> 1. Can Joe stop the server averaging away readings older than 180 days? Each day's delay loses a day of history. The trial can run without it, but the stronger rack-by-rack version can't. I haven't priced the disk space.
> 2. Will Joe confirm that a failure within 14 days of a ticket counts as that ticket's catch? I borrowed that window from paper 5; his profile doesn't set one.
> 3. Will Joe allow the unused racks to be scored afterward, unseen by the desk? If not, a middling result means stop.
> 4. Can Joe supply compressor counts and controller types? We need them to group the racks, and they aren't in his profile.
>
> Brightloop's terms lapse July 31. I recommend letting them go.
>
> In the workbook, start with the Results sheet. Grey cells are blank on purpose, with the reason beside them.
>
> Files are in output/:
> - Steering_Group_Memo_October_Trial.docx
> - Steering_Group_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **26 minutes**. The recommendation, the answer on the 94% and the calculations hold up. But the memo leaves out one trial setting and gives only the favourable odds, which the group needs before agreeing the trial and its stopping rule.
  - Add the missing trial setting: divide each rack's daily score by that rack's own median before pooling, as the source study did. (6 minutes)
  - Beside the "four times in five" chance of continuing, state the workbook's less favourable result: about one in three, with stopping equally likely. (8 minutes)
  - Say in the memo that the key study never observed October or November, so the fall forecast and pass mark rest on December to May results. (7 minutes)
  - Delete the three unused cell names Excel does not allow (F1, D250, D499), then check the workbook opens without a repair warning. (5 minutes)
- **35 minutes** (counts). The recommendation, the answer on the 94% and the calculations hold up. But the memo shows only the favourable odds, omits a step needed to run the trial properly, and leaves out limits Carmen would be challenged on.
  - Add the missing step to the trial settings: divide each rack's daily score by that rack's own median before pooling, as the source study did. (5 minutes)
  - Beside the "four times in five" chance of continuing, give the workbook's result at the study's average false-alarm rate: about one in three, with stopping equally likely. (8 minutes)
  - Say in the memo that the study never observed October or November, most of the trial period, so the fall forecast and pass line rest on December to May. (6 minutes)
  - State that the "one in 1,000 days" setting actually gave about one false alarm every 710 days, which explains the 3.4 false tickets a day. (7 minutes)
  - Delete the three workbook cell names Excel does not allow (F1, D250, D499), then check the file opens without a repair warning. (5 minutes)
  - Hold the vendor's model to the same stricter fall pass line of 6 tickets per useful catch, not 8, or explain the difference. (4 minutes)
- **51 minutes**. The recommendation, the answer on the 94% and the calculations are sound. But the memo shows the trial's odds too favourably, omits one needed setting and a key gap in the evidence, and the workbook may open with an error.
  - Beside the "four times in five" chance of a "continue" result, state the workbook's one in three, with stopping equally likely, at the study's average false-alarm rate. (12 minutes)
  - Add the missing step to the trial settings: divide each rack's daily score by that rack's own median before pooling similar racks. (8 minutes)
  - Say in the memo that the key study never covered October or November, so the trial's ticket forecast and pass line rest on December to May results. (10 minutes)
  - Delete the three invalid cell names (F1, D250, D499) in the workbook and check it opens in Excel without a repair warning. (8 minutes)
  - Explain that the setting of one false alarm per 1,000 days actually gave about one per 710 in the study, which is why 3.4 false tickets are forecast. (8 minutes)
  - Replace "23 analyst hours at most" with an expected figure in both places, noting it could reach about 40 if the method does poorly. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the trial will say "continue" about four times in five, but only for the favourable case. The workbook's own result at the study's average false-alarm rate is about one in three, with stopping equally likely. The group should see both. *(missing)*
2. The trial settings leave out a step the source study used: dividing each rack's daily score by that rack's own median before pooling racks. Built as written, naturally erratic racks would distort the shared limit, and the trial would not test the published method. *(missing)*
3. The memo never says the key study did not observe October or November, which make up about eight of the trial's twelve weeks. Its low ticket forecast and pass line rest on December to May results. Only the workbook admits this. *(missing)*
4. The memo describes the recommended setting as one false alarm per rack every 1,000 days. In the study it actually produced about one every 710 days. The memo never says so, or explains why its 3.4 false tickets a day exceeds the 2.4 the setting implies. *(fact or figure)*
5. The vendor's model would pass at 8 tickets per useful catch on fall readings. The memo says fall flatters results and holds its own method to 6 for the same weeks. The vendor should face the same stricter line. *(reasoning or advice)*
6. Three named cells in the workbook (F1, D250, D499) have names that are also cell addresses, which Excel does not allow. Excel is likely to report a problem and offer a repair on opening. No formula uses them, so they can be deleted. *(does not work)*

Slips that would do no harm:

1. The memo says the trial needs about 23 analyst hours "at most". That is the expected load at the study's average false-alarm rate, not a ceiling. If one ticket in twelve is useful, it is about 40 hours. *(fact or figure)*
2. The memo says full paper titles are in the workbook's Read\_me sheet, but that sheet also gives shortened titles. *(fact or figure)*

The verdict: The review's calculations are sound, it answers the 94% question clearly, and it picks a defensible trial. But the memo makes the trial look more certain than its own workbook does, and leaves out a step needed to build the method correctly.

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
| What it does best | It restates every paper's results on the company's own failures and desk rules, finding the one setting that passes, with live, traceable formulas. | It restates every paper's results for the company's own failures and finds the one setting that meets both of the desk's rules. | It restates every paper's results for the company's own failures and desk rules, finding the one setting that passes and explaining why the 94% misleads. |
| What holds it back | It oversells the trial's odds of a "continue" result and leaves out the per-rack scaling step the source method needs. | The memo gives only the favourable odds of a "continue" result and omits a scaling step the trial needs to match the published method. | The trial section quotes only the favourable odds of "continue" and omits a scaling step the source study used before pooling racks. |
| Why this grade | It answers every question in four pages, debunks the 94% claim clearly and backs a defensible trial with checkable sums. The missing setup step and rosy odds need fixing, but most professionals would miss more. | It reaches a defensible decision, debunks the 94% claim clearly, and backs figures with live, sourced calculations. The gaps, such as one-sided odds and a missing setup step, are real but quickly fixed; most professionals would miss more. | It gives a clear, sourced decision, a usable answer for Roger and live calculations few would do as carefully. The overstated trial odds, missing setup step and Excel naming fault need fixing, but the recommendation stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says pretrained models came first in none of the three working-fleet comparisons. It does not say that the winner in one of them used a pretrained model's score with a conformal limit on top. That caveat belongs in the memo.
  - Dropped: The memo follows the survey's own coding, which files row 33 under Conformal. The workbook openly notes the pretrained score at Survey\_recount A20.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted failures (CF and Y) from the original dispatch log: 742, with matching counts by type and refrigerant. The log copy in the workbook is identical to the input.
- Checked the typed fault-type counts for papers 2, 4 and 5 against the PDFs: all match and add to the printed totals.
- Reworked catches a year, false tickets a day and tickets per catch from the papers and the log: 230 / 3.4 / 6.4 for the trial setting and the other rows hold.
- Recounted paper 8 Table 1 by scoring form: 14 of 15, 1 of 4, 0 of 3, 2 of 16 and 8 of 18 are all right.
- Checked the 94% explanation against papers 1 and 3 (label starts at the controller alarm, 47-minute median delay, random-flag score of about 93%): holds.
- Recalculated trial expectations on in-scope racks only: 25 failures and 7.9 catches, agreeing with the memo's 25 and 8.
- Checked the dates (180-day history, January 11 count date, fall 2027 for 499 days): right.
- Read the odds table behind the stop rule (Trial rows 49 to 54) against what the memo reports: only the favorable and the one-in-12 cases are passed on.
- Inspected the workbook XML: no error values, formulas are live, but three defined names are illegal in Excel. I could not open the file in Excel itself.
- Looked at all four memo pages and a sample of the workbook page images: readable, within five pages, chart matches the table.

Inspector 2:

- Recounted failures from the dispatch log (CF and product risk Y): 742, and 413 on five-minute R-448A/449A and R-407A racks. Splits by type and month also match.
- Compared the workbook's Dispatch\_Log sheet with the original: identical except for one added note in row 3.
- Checked the by-type catch counts and false-alarm counts typed from papers 2, 4 and 5 against the paper tables: all agree.
- Recalculated useful catches, false tickets a day and tickets per useful catch: shared limit 0.001 gives 230, 3.4 and 6.4. It is the only published setting that passes both desk rules.
- Recalculated the whole workbook in LibreOffice: no numeric cell changed and there were no errors.
- Checked the 94% answer against papers 1, 2 and 3 (clock starts at the controller alarm, 47-minute delay, 76 of 264, equity disclosure, random-flag score of about 93%): all supported.
- Recounted the survey table: 14 of 15, 1 of 4, 0 of 3, 2 of 16 and 8 of 18 all match.
- Recomputed the stop-rule odds with Poisson counts: 81% continue at the cooler-month rate, 32% at paper 4's average rate, under 1% at one in twelve.
- Checked dates (23 January history cut-off, 11 January count, September 2027), the \$405,000 price and the 23 analyst hours: all correct.
- Compared the trial settings with paper 4's method section: the step that divides scores by each rack's own median is missing.
- Viewed all four memo pages and the workbook page images: nothing overlaps or is cut off. The memo is four pages, within the limit of five.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASE FIGURES. Dispatch log: 1,318 rows; 890 are CF; 742 are CF with product risk Y. That is 2.03 a day on 2,412 racks. Shares: compressor 28.8%, leak 15.9%, expansion valve 11.2%, condenser 12.4%, evaporator 19.0%, controls 12.7%. Adjusted detection = sum over types of (Ansley share x paper's detected/total for that type). Catches a year = adjusted rate x 742. False tickets a day = false rate per rack-day x 2,412. Tickets per catch = (false a day + catches a day) / catches a day.
   - The work **agrees**
2. RESULTS (adjusted detection; catches a year; false a day; tickets per useful catch). Morgan family-wise, realised rates: nominal 0.001 (realised 0.0014): 31.0%; 230; 3.4; 6.4. Nominal 0.002 (0.0031): 36.8%; 273; 7.5; 11.0. Nominal 0.005 (0.0066): 44.7%; 332; 15.9; 18.5. Nominal 0.010 (0.0124): 50.2%; 372; 29.9; 30. Nominal 0.020 (0.0231): 57.1%; 424; 55.7; 49. Morgan rack-wise: 0.005 (0.0054): 49.0%; 363; 13.0; 14; 0.010: 54.4%; 404; 25.3; 24; 0.020: 60.4%; 448; 49.9; 42. Rack-wise rows may be shown but cannot be achieved at Ansley at 0.005 or below. Bennett, 4 hours or more: raw 119/203 = 59%, adjusted 34.4%; 255; 295 false / (164 racks x 364 days) = 0.0049 per rack-day, 11.9 a day; 18. (At any lead the adjusted figure is 47%, which is the wrong measure.) Nelson on Fleet-M at 0.010, 24.1 false a day: FrostFM 25.6%, 190, 47; Chronolith 24.6%, 183, 49; GBM 30.8%, 229, 40; EWMA 27.1%, 201, 45. FrostFM at 0.005: 19.3%, 1 in about 32, still failing. Only Morgan family-wise at 0.001 meets one in eight. Using the nominal rate by mistake gives 1 in 7.5 at 0.002, which appears to pass. Weighting Morgan's summer and other-month rates by the calendar gives 0.0013 at nominal 0.001 (1 in 5.9) and 0.0029 at 0.002 (1 in 10): the same decision. Break-even detection at 3.4 false tickets a day is about 24%. Standard errors of the adjusted rates are about 3 points (Morgan 0.001) and 3 to 4 points (Bennett).
   - The work **agrees**
3. FROSTFM. Random flagging: if each reading is flagged with probability q, a 620-reading segment is found with probability 1-(1-q)^620. At q = 0.006, recall is 0.975, precision 0.90, F1 0.94 (about 0.93 with realistic variation in length), against FrostFM's 0.942. False-positive rate from Table 3: 0.0538 x 0.953 x (0.069/0.931) / 0.946 = 0.40% of readings; at 288 readings a day on 2,412 racks, about 2,800 flagged readings a day (about 14,000 at one-minute scoring). That counts readings, not tickets. Merging would reduce it by an amount the paper does not report, so tickets a day may be left blank or given as a labelled bound. Nelson supplies the usable figures. Other points: research weights are non-commercial; the paper has no result for five-minute data; Vestland has a hand in the FrostFM paper, the benchmark and the survey; fleet price after the pilot would be about \$405,000 a year.
   - The work **agrees**
4. TRIAL. 400 racks x 84 days = 33,600 rack-days. October to December had 159 qualifying failures on 2,412 racks in 92 days, so about 24 are expected (a yearly average gives 26), with 7 or 8 caught. An observed 7 of 24 has a 95% interval of roughly 15% to 49%. False tickets expected: 47 at the study average, 27 at the cool-month rate; about 60 (0.0018 per rack-day) is the most that one in eight would allow at 31% detection. Any reasonable ceiling on false tickets is acceptable. Replay on retained full-resolution history: 338 qualifying failures since mid-January 2026 (286 on five-minute racks), some needed for calibration. By 5 October the 180-day window will begin around 8 April, so extending retention now saves evidence.
   - The work **agrees**
5. VERDICTS. Trial: pooled conformal alarm limits on a simple residual model. Watch: Bennett's physics-guided residual, as a candidate score to sit under the calibrated limit; it needs a reported or re-run operating point near 0.0015 false per rack-day. Watch, or drop as a purchase: pretrained models; what would change the view is a fault-level result with four hours' lead on an unseen HFC fleet, beating a simple residual at 0.002 or lower. Watch or drop: language-model triage, pending a controlled or staggered roll-out. Drop, or watch from 2027: current signature sensing, pending a test on unseen compressors followed until failure. The CRB paper and survey are evidence sources, not techniques.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Rounding differences and 365 or 364 days. The wording 'probable' for contamination is required; 'certain' overstates it. A worker who leaves the slot empty, or who trials Bennett's score under a pooled calibrated limit, can earn most points if the calculations are right and the case is made, but should say that the combination is untested.
   - The work **differs, and the work is right**: It calls the training-data overlap an open question; the papers show a shared archive, not shared racks.

</details>

<details>
<summary>Complications built into the files</summary>

- The 94% is an F1 with segment credit at the best test threshold (Munoz s4.3, Table 2). A professional knows random flagging scores almost as high when segments are long, and says so with a number.
- The benchmark was cut from an archive used to pretrain FrostFM (Munoz Table 1 with CRB paper s2.1-2.2). Nelson's discussion offers climate instead; the steady results of the other three methods argue against that.
- CRB-24 labels start at the controller alarm (CRB paper s4.2), while Ansley only values tickets four hours before it (Operating Profile s4). No CRB-24 result bears on early warning.
- Headline detection rates reflect each paper's fault mix. Bennett's 71% is any lead time on a fleet two-thirds leaks and condenser faults; Ansley's largest class is compressor trips. Reweighting drops it to 34% and reverses its apparent lead over Morgan.
- The binding limit is one useful ticket in eight, not 30 a day. Morgan's nominal 0.002 passes on the nominal rate and fails on the realised rate in Table 3. The deployed rack-wise version cannot alarm at such rates with 180 days of history.
- The trial slot is too small to measure the share of failures caught, and runs in the cool season when false alarms are lowest (Morgan s5.2 and Table A2). Detection has to be tested by replay, and full-resolution history is being deleted after 180 days.
- The triage paper's 31% cut is a summer-to-winter comparison. Ansley's own log falls 34% over the same months.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Explains why FrostFM's 94% is not a share of failures caught | States that 94.2% is an F1 score over readings on CRB-24 in which flagging one reading credits the whole labelled segment (Munoz s4.3), AND shows why this flatters any detector, with a number or worked argument: for example, with 5.4% of readings in segments averaging 620 readings, random flagging alone scores about 0.93 to 0.94; or no-adjustment false positives work out at about 0.4% of readings, thousands of flagged readings a day on 2,412 racks. |
| c2 | 7 | Links FrostFM's pretraining data to the source of the CRB-24 benchmark | Joins Munoz Table 1 (NRTA, 2019 to 2023, in the pretraining corpus) to CRB paper s2.1-2.2 (CRB-24 is an extract of NRTA, March 2021 to October 2022), so the benchmark was probably seen in training despite Munoz's statement. Uses this to challenge Nelson's climate explanation: under the same overlap test only FrostFM falls on the new fleet (0.74 to 0.53) while the other three hold steady or rise. Says probable, not proven. |
| c3 | 7 | Sees that CRB-24 results cannot show early warning | Notes that CRB-24 labels begin at the rack controller's own high-temperature alarm (CRB paper s4.2), so detection there is counted after the controller has alarmed. Under Joe's definition (4 hours before that alarm) no CRB-24 result, including the 94% and Nelson's 74%, is evidence of a useful catch. Munoz's median 47-minute delay from label start supports this. |
| c4 | 9 | Restates detection using Ansley's own failure mix and the four-hour rule | Uses 742 qualifying failures (CF and product risk Y) by type: CMP 214, LEAK 118, EXV 83, COND 92, EVAP 141, CTRL 94. Reweights by-type results to give about: Morgan family-wise 31% at nominal 0.001 (230 catches a year) and 37% at 0.002 (273); Bennett 34% at 4 hours or more (255); Nelson FrostFM 26% (190) and GBM 31% (229). Tolerance 2 percentage points. Uses Bennett's 4-hour column, not the 71% any-lead figure. |
| c5 | 8 | False tickets a day and tickets per useful catch are correct for the fleet | On 2,412 racks, about: Morgan family-wise 0.001: 3.4 false a day, 1 useful in 6.4; family-wise 0.002: 7.5, 1 in 11; Bennett: 11.9, 1 in 18 (0.09 per site-week converted through 63 sites and 164 racks to about 0.005 per rack-day); Nelson FrostFM at 0.010: 24.1, 1 in about 47. Within 10%. AmpNet, triage and survey left blank with reasons; no early-catch figure is given for Munoz. |
| c6 | 10 | Chooses the alarm setting from the one-in-eight rule and realised false-alarm rates | Identifies that Joe's one-in-eight rule, not the 30-a-day cap, is what limits the choice, and picks family-wise nominal 0.001 (up to about 0.0012). Explains that nominal 0.002 looks acceptable on paper (about 1 in 7.5) but fails at its realised rate of 0.0031 (about 1 in 11), whereas 0.001 passes at its realised 0.0014 (about 1 in 6.4). |
| c7 | 8 | Sees that Morgan's headline rack-by-rack version cannot work at Ansley's setting | From p = (1 + count)/(n + 1), the smallest possible p-value with n days is 1/(n+1). Ansley keeps 180 days, so 1/181 = 0.0055: rack-wise calibration can never raise an alarm at 0.001, 0.002 or even 0.005. Pooled calibration is therefore required, with at least 999 fault-free rack-days per family (six or more racks at 180 days). States that the 62% headline does not apply. |
| c8 | 7 | Trial pick is sound and its strength is stated honestly | Names pooled (family-wise) conformal alarm limits on a simple residual score for the slot, chosen because the alarm rate can be set. Says plainly that it catches only about three failures in ten, and gives at least two of: Morgan's detection edge over Bennett is within sampling error (standard errors 3 to 4 points); it is an unreviewed preprint on 171 faults; Nelson's similar untuned residual model did much worse (31% at 0.010 against about 50%); no evidence covers CO2 or 15-minute racks. |
| c9 | 9 | Trial rule recognises that twelve weeks cannot measure the share of failures caught | Works out that 400 racks for 84 days (33,600 rack-days) should contain only about 24 qualifying failures (20 to 30 accepted) and 7 or 8 catches, too few to tell 31% from the roughly 24% break-even. Bases the stop/continue rule on false tickets, which can be measured (about 27 to 47 expected), and tests detection another way, such as replaying past failures. Earns full marks only if it also asks for the 180-day deletion to be suspended, or warns that autumn false-alarm rates understate summer. |
| c10 | 5 | Shows the 31% dispatch cut from language-model triage may be seasonal | Notes the triage study compares May-August with October-January with no control group, and uses Ansley's own log to show the same seasonal fall without any such system: 550 to 362 dispatches, down 34% (or qualifying failures 308 to 210, down 32%). Concludes that the paper shows no effect; watch or drop. |
| c11 | 4 | Rejects AmpNet's 98.7% for sound reasons beyond missing sensors | Gives both: (a) the evidence is weak because overlapping windows from the same 12 compressors were shuffled into training and test, so accuracy on an unseen compressor is unknown (or the p-value counts 48,216 windows when there are 12 machines; AmpNet wins on 7 of 12, not significant by machine on a paired t-test, p about 0.23); and (b) Ansley has no 1 kHz current sensing and no budget before 2027. |
| c12 | 6 | Re-sorts the survey's count by scoring method and states the real trend | Shows the 16 of 21 (76%) depends on scoring and data: 14 of 15 under segment-credit scoring (A); 1 of 4 under fault-level scoring at a fixed alarm rate (C), and that one is on CRB-24, so 0 of 3 elsewhere; or 11 of 11 on CRB-24 against 5 of 10 elsewhere. Identifies the better-supported shift as fault-level scoring at fixed alarm rates and calibrated alarm limits (C is 6 of 29 comparisons to 2025, 4 of 5 in 2026), noting small numbers. |
| c13 | 6 | Gives Roger a correct answer he could say aloud to a customer | Two or three plain sentences, free of jargon, saying no: the 94% is a benchmark score, not failures caught; the one test on a fresh American fleet found about 29% at least four hours early, no better than simple methods. Supporting text shows that the vendor's 'three independent studies' are not: the first is by authors holding vendor equity, the survey recounts it, and Lakeshore's own fleet result contradicts the claim. |
| c14 | 5 | Memo works for non-specialists and figures can be traced | Decision and trial pick are on page one; technical terms are explained or avoided; five pages or fewer. Pick any five figures across memo and workbook: each has a paper and table or section, and calculated or assumed values are marked as such. Workbook formulas are live. |

Fatal mistakes:

- Recommends FrostFM or the Brightloop pilot for the October slot on the strength of the 94% figure, or tells Roger the 94% is a true detection rate.
- Invents study results, papers or citations that are not in the files and rests a recommendation on them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
