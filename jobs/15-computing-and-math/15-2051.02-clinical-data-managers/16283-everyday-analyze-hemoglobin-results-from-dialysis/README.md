# Analyze hemoglobin results from dialysis drug pilot

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › everyday assignment for O\*NET task 16283

> **O\*NET task:** Analyze clinical data using appropriate statistical tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare hemoglobin, transfusions and iron measures at dialysis clinics that switched anemia drugs with those that did not, and report the findings to a medical committee. |
|:---|:---|
| Employer (invented) | Cross Timbers Kidney Centers, Oklahoma City, OK |
| To hand over | Word report with tables and charts, and Excel results workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **20 minutes**, so 98.8% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Selam Lockhart, Clinical Data Manager  
> **From:** Marisol Rodriguez, MD, Medical Director, Cross Timbers Kidney Centers  
> **Date:** Monday, January 12, 2026  
> **Re:** ESA pilot: did hemoglobin hold?
>
> Hi Selam,
>
> December labs are in, so we can finally close out the long-acting ESA pilot. Midwest City, Moore, Yukon and Del City have been on it since July, and the other four stayed on epoetin. The Medical Advisory Committee meets Thursday the 22nd, and the question on the table is whether we switch the other four clinics in March.
>
> Could you run the analysis and write it up? Lisa's analysis plan from last June spells out who counts, which months and what we said we'd look at. Please stick to it. Which models and tests to use is your call.
>
> Two things back, please:
>
> 1. **A report in Word** for the committee, about four to six pages with the tables and charts in it. They're nephrologists and clinic managers, so put the answer up front and keep the stats talk short. I'd like your read on what the numbers do and don't support for the other four clinics, and anything going on at a particular clinic that we should know about before March.
> 2. **An Excel workbook** with the results tables behind the report, plus the patient-level analysis file (one row per eligible patient, study IDs only), so Lisa can trace any number back.
>
> Everything's in the folder: the plan, Dwight's data pull with his notes on the columns, and Janice's transfusion log. Nobody has looked at results by group yet, me included, so I don't have a number in mind.
>
> Friday the 16th would be great. That gives me the weekend to read it before it goes in the packet.
>
> Thanks a bunch,  
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [analysis\_plan\_AP-2025-03.docx](inputs/analysis_plan_AP-2025-03.docx) · Word document, 39 KB
- [esa\_iron\_doses\_by\_month.csv](inputs/esa_iron_doses_by_month.csv) · CSV table, 253 KB
- [extract\_notes.txt](inputs/extract_notes.txt) · text, 2 KB
- [labs\_apr\_dec\_2025.csv](inputs/labs_apr_dec_2025.csv) · CSV table, 241 KB
- [patient\_roster.csv](inputs/patient_roster.csv) · CSV table, 27 KB
- [transfusion\_log\_2025.xlsx](inputs/transfusion_log_2025.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ESA\_pilot\_report.docx](output/ESA_pilot_report.docx) · Word document, 380 KB
- [ESA\_pilot\_results\_workbook.xlsx](output/ESA_pilot_results_workbook.xlsx) · Excel workbook, 285 KB

ESA\_pilot\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ESA_pilot_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ESA_pilot_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marisol,
>
> I've finished the committee report (Word, six pages) and the workbook for Lisa (Excel).
>
> **Yes, hemoglobin held in the pilot clinics as a group.** After the switch, pilot patients averaged 0.08 g/dL lower than comparison patients, adjusted for baseline (95% CI −0.34 to +0.19). Lisa's plan says it held if the low end stays above −0.5. The result also held in every alternative analysis I ran.
>
> **Before March**
> - **Yukon did not hold.**
>   - Its mean hemoglobin fell from 10.82 to 10.42, while the other three pilot clinics stayed level.
>   - Its iron fell too. TSAT went from 30% to 23%, and IV iron dropped about 40%.
>   - When a Yukon patient's monthly TSAT was under 20%, IV iron was charted that month only 7 times out of 27. At the other seven clinics it was 64 of 83.
>   - The data can't prove iron is the cause or say why less was given, so someone needs to ask the clinic.
> - **Epoetin doses are climbing at Norman, Northwest Expressway and Edmond.** The average is up 20% to 34%, with hemoglobin about level. Eighteen patients account for about three-quarters of the rise, and I'd review them before converting them. They are flagged in the `EPO_DOUBLED` column of the patient file; filter to those three clinics, because the column also flags four Capitol Hill patients.
> - **Two measures lean against the pilot, but the numbers are too small to settle.** Patients below 10.0 rose from 13% to 19% in the pilot and stayed at 13% in the comparison clinics. Transfusion episodes in October to December were 12 in the pilot and 7 in the comparison clinics.
>
> **My read:** the numbers support switching the other four clinics in March if Yukon's iron problem is explained first and those 18 patients are reviewed. That recommendation is in the report, so change it if you see it differently.
>
> **How I handled a few things**
> - The plan's rules are followed as written. Anything I added, such as the single-clinic comparisons and the Yukon iron check, is labeled as an addition.
> - Two transfusions were logged at a clinic in the other group because the patients had moved. I counted them to their home clinic, as the plan requires.
> - The plan didn't say which patients to use for ESA doses, so I used the hemoglobin analysis set.
>
> Please keep the workbook out of the packet. It has patient-level rows with treatment and exit dates. The report has no patient IDs.
>
> Files are in output/:
> - ESA_pilot_report.docx
> - ESA_pilot_results_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The main answer is sound: the clinic averages match the source data and the plan was followed. But the advice for March would let four patients needing review be switched unchecked, at the clinic suggested to go first.
  - Add Capitol Hill's four dose-doubled patients to the review list (22, not 18) and qualify calling it the simplest first clinic, noting its low-hemoglobin patients rose from 1 to 5. (15 minutes)
- **20 minutes** (counts). The main answer is sound and matches the source data. But the report suggests starting at Capitol Hill without saying four patients there also doubled their dose while their blood counts fell, so they could be switched unreviewed.
  - Add Capitol Hill's four doubled-dose patients to the pre-switch review list, and rewrite the advice to start there, noting its patients with low hemoglobin rose from one to five. (20 minutes)
- **25 minutes**. The main answer is sound, follows the plan and traces to the workbook. But the committee would act on a review list missing four patients, at the very clinic the report suggests switching first.
  - Add Capitol Hill's four dose-doubled patients to the pre-switch review, making 22, and rewrite the advice to start there, mentioning its low-hemoglobin patients rose from 1 to 5. (20 minutes)
  - Remove the sentence suggesting Yukon's iron problem began before the switch, since all four pilot clinics gave less iron in May and June. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report lists 18 patients with doubled epoetin for review and calls Capitol Hill the simplest clinic to switch first. Four Capitol Hill patients also doubled, so the list should be 22. Its patients below 10.0 also rose from 1 to 5, unmentioned. *(reasoning or advice)*

Slips that would do no harm:

1. The report uses Yukon's lower iron dosing in May and June as a sign its problem predates the new drug. All four pilot clinics dropped then. Yukon's own decline came after the July switch, so this point does not support the argument. *(reasoning or advice)*

The verdict: The main finding is right: hemoglobin held overall, Yukon is the exception, and the figures trace to the source data. The weak spot is the advice on Capitol Hill, suggested as the first clinic to switch without mentioning four patients there whose epoetin doubled.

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
| What it does best | Answers the committee's question up front using the plan's own rule, then shows that Yukon's hemoglobin and iron fell behind the good average. | Answers the committee's question correctly under the plan's rule, then uncovers Yukon's iron failure and the rising epoetin doses hidden behind the averages. | Follows the plan exactly, answers the question up front, and uncovers Yukon's iron problem and the rising epoetin doses hidden behind the group average. |
| What holds it back | It leaves four Capitol Hill patients with doubled epoetin off the review list while suggesting that clinic as the simplest to switch first. | It suggests Capitol Hill as the simplest clinic to start, without saying four patients there doubled their epoetin and more fell below 10.0. | It leaves four Capitol Hill patients with doubled doses off the review list while calling that clinic the simplest to switch first. |
| Why this grade | The main answer is sound, follows the agreed plan and can be traced in a live workbook. It spots the Yukon iron problem and rising epoetin doses many would miss. The Capitol Hill omission is real but quickly fixed. | The main answer is right, follows the agreed plan, and is easy to trace. It spots clinic problems many analysts would miss. The Capitol Hill oversight needs a short correction but does not change the main conclusion. | The main answer is sound, clearly stated and traceable, and it finds clinic problems many analysts would miss. The Capitol Hill omission matters, but the workbook shows those patients and one edit fixes it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The main answer is sound, follows the plan and is clearly presented. But the committee would be told to review 18 patients when 22 need it, and to consider starting at a clinic where four were missed.
  - Add Capitol Hill's four patients with doubled doses to the recommended review, making 22, and correct the text calling that clinic unchanged and simplest to start with. (20 minutes)
- **20 minutes** (counts). The main answer is sound and clinic hemoglobin averages match the source data. But the committee would be told to review 18 patients when 22 qualify, and pointed to Capitol Hill first without knowing about its four.
  - Add Capitol Hill's four dose-doubled patients to the report's review list, making it 22 to match the workbook, and correct the wording that calls that clinic unchanged and simplest to start. (20 minutes)
- **25 minutes**. The main answer, tables and Yukon warning are sound and follow the plan. But the committee would be told to review too few patients, missing four at the very clinic suggested to switch first.
  - Widen the pre-switch patient review from 18 to 22 by adding the four Capitol Hill patients whose doses doubled, so the report matches the workbook's flags. (15 minutes)
  - Correct the statements that Capitol Hill's dose did not change and is the simplest place to start, noting its four patients with doubled doses and falling average hemoglobin. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says Capitol Hill's epoetin dose "did not change" and calls it the simplest place to start. Four patients there at least doubled their dose while their hemoglobin fell. The pre-switch review should cover 22 patients, not 18. *(missing)*

Slips that would do no harm:

1. The report says the workbook flags the 18 patients to review, but the flag column marks 22, including four at Capitol Hill. Only the cover message explains this, and the committee will not see that message. *(wording)*

The verdict: The analysis is accurate, follows the plan and clearly answers that hemoglobin held overall but not at Yukon. Its one real gap is recommending Capitol Hill as the easy first switch without saying four patients there also doubled their epoetin.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It answers the committee's question correctly under the plan's rule, then shows that Yukon's hemoglobin and iron fell behind the good average. | Follows the plan exactly, answers the question up front, and finds Yukon's iron problem and the rising epoetin doses hidden behind the averages. | It answers the main question correctly under the plan, then surfaces Yukon's iron failure and rising epoetin doses hidden behind the averages. |
| What holds it back | It calls Capitol Hill the simplest place to start, missing four patients there whose doses doubled, so the pre-switch review list is short. | It calls Capitol Hill's dose unchanged and the simplest place to start, missing four patients there whose doses doubled while hemoglobin fell. | It calls Capitol Hill the simplest starting clinic and leaves its four dose-doubling patients out of the pre-switch review. |
| Why this grade | The main answer and clinic figures matched my recalculation from the raw files. It finds the Yukon iron problem and rising epoetin doses, and states limits honestly. Missing four Capitol Hill patients is a real but easily corrected gap. | The main answer is sound, honestly limited and traceable, and the key clinic problems are found. The Capitol Hill oversight needs a short correction, but most professionals would miss more than this. | The main result is right, follows the agreed plan and is easy to trace. It finds clinic problems many analysts would miss. The Capitol Hill oversight needs a short correction but does not change the overall advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cohort from the roster: 486 on census, 446 in-center, 398 on epoetin, 367 eligible, 319 in the analysis set (155 pilot, 164 comparison). Exclusion reasons match Table 2.
- Refit the primary mixed model (REML, 6 df): -0.078, 95% CI -0.344 to +0.188. This matches, as do the leave-one-clinic-out, any-value, last-value-carried-forward and movers/switchers-excluded results.
- Recomputed every secondary measure in Table 4, including shares, 1.0 g/dL falls, transfusion rates, TSAT, ferritin and IV iron. All match.
- Recomputed Table 5 by clinic and the low-TSAT counts (Yukon 7 of 27, other clinics 64 of 83). All match.
- Checked transfusions by home clinic, including the two logged at another clinic (nos. 87 and 93). Counts of 10 to 12 and 12 to 7 match.
- Recomputed the epoetin and MPG-epoetin doses, injections per month, and the 18 of 121 patients whose dose doubled (74% of the rise). All match.
- Compared the Patient file's monthly hemoglobin, TSAT, ferritin, iron, ESA and census columns with the source files for all 367 patients. No differences and no formula errors.
- Looked at all six report page images. Charts are readable and agree with the tables.
- Compared the EPO\_DOUBLED flag with the report's recommendations. It flags 22 patients, not 18, and the four at Capitol Hill are never mentioned in the report.

Inspector 2:

- Rebuilt eligibility and patient flow from the roster and labs: 486 / 446 / 398 / 367 eligible, 155 pilot and 164 comparison in the analysis set. All match, including reasons for loss.
- Re-fitted the primary model with my own REML code: -0.078, 95% CI -0.344 to +0.188, 6 df. It matches, and so do the clinic-level analysis, all eight leave-one-clinic-out runs, the any-value run and the last-value-carried-forward run.
- Recomputed the secondary measures (bands, falls of 1.0 or more, TSAT, ferritin, IV iron, transfusions per 100 patient-months). All match within rounding or denominator choice.
- Recomputed Table 3 baseline characteristics and Table 5 clinic results. All match.
- Checked the Yukon claims: 30 of 31 patients with lower TSAT, 7 of 27 low-TSAT months treated against 64 of 83 elsewhere, weak within-clinic correlation. All match.
- Compared the workbook's patient file with the source CSVs for monthly hemoglobin, iron, epoetin and MPG-epoetin. There were no differences and no error cells.
- Traced the transfusion log to home clinic and group: 10 to 12 pilot and 12 to 7 comparison. The two cross-group episodes are handled as the plan says.
- Recomputed the epoetin dose rise and the dose-doubled flag: 18 of 121 at three clinics, accounting for 74% of the rise, plus 4 of 42 at Capitol Hill that the report never mentions.
- Looked at all six report pages. Charts and tables are legible and agree with the text, and no patient IDs appear.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Patient flow: 581 on the roster; 367 eligible (175 pilot, 192 comparison) after requiring in-center hemodialysis and epoetin on 30 June 2025, first treatment by 1 Jan 2025 and no exit by 30 June. Hemoglobin analysis set is 319 (155 pilot, 164 comparison) with at least 2 usable MONTHLY/REDRAW values in both periods. Left out: pilot 20 (9 death, 6 transfer, 3 transplant, 2 withdrew), comparison 28 (15 death, 8 transfer, 2 transplant, 3 still active but too few results).
   - The work **agrees**
2. Primary: mean hemoglobin went 10.77 to 10.72 in pilot (-0.05) and 10.70 to 10.75 in comparison (+0.05). Baseline-adjusted difference is about -0.07 g/dL. 95% CI allowing for clinics is about -0.29 to 0.16 (cluster-robust ANCOVA, t with 7 df), -0.27 to 0.12 (mixed model, difference -0.07), or -0.43 to 0.19 (t-test on eight clinic mean changes, difference -0.12). ANCOVA ignoring clinics gives -0.22 to 0.09.
   - The work **agrees**
3. Decision rule: the lower limit is above -0.5 g/dL under every reasonable method, so hemoglobin held overall.
   - The work **agrees**
4. By clinic, mean change: Yukon -0.41 (10.82 to 10.42, n=31); Midwest City -0.02, Moore +0.12, Del City +0.01; Capitol Hill -0.08, Edmond +0.10, Norman +0.14, Northwest Expressway +0.02. Yukon against the comparison patients is about -0.40 (95% CI -0.67 to -0.13, patient-level), so Yukon alone does not meet the rule. Without Yukon the overall adjusted difference is about +0.02.
   - The work **agrees**
5. Yukon's iron fell after the switch while the other seven clinics stayed roughly level: TSAT 30.1% to 23.1% (period means), median ferritin 764 (June) to 517 (December) ng/mL, IV iron 215 to 126 mg per patient per month. This points to an iron-dosing problem at Yukon to be checked before March; the data show association, not cause.
   - The work **agrees**
6. Evaluation bands: pilot 29 of 155 below 10.0 (18.7%), 101 in target (65.2%), 25 above 11.5 (16.1%); comparison 22 of 164 (13.4%), 114 (69.5%), 28 (17.1%). In-target difference not significant (chi-square p about 0.41). Baseline in target: 119 of 155 (76.8%) and 127 of 164 (77.4%). Falls of 1.0 g/dL or more: 17 (11.0%) pilot, 15 (9.1%) comparison.
   - The work **agrees**
7. Transfusions, all eligible patients: evaluation 12 episodes in 466 patient-months (2.58 per 100) in pilot and 7 in 508 (1.38) in comparison; baseline 10 in 525 (1.90) and 12 in 576 (2.08). Evaluation rate ratio about 1.87, 95% CI about 0.74 to 4.75: too few events to show a difference or rule one out.
   - The work **agrees**
8. ESA dose, analysis set: median monthly epoetin in comparison patients rose from 39,000 units in April-June to about 46,000-47,500 units in October-December, so their steady hemoglobin came with more drug. The report should also say that clinics volunteered, were not randomized, and number only eight.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
