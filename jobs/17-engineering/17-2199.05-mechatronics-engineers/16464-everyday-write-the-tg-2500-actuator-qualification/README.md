# Write the TG-2500 actuator qualification report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16464

> **O\*NET task:** Publish engineering reports documenting design details or qualification test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the customer-ready qualification test report for an electric canal gate actuator, from raw test readings, logs, the test plan and discrepancy reports. |
|:---|:---|
| Employer (invented) | Salado Gate & Controls, Inc., San Antonio, TX |
| To hand over | Qualification test report in Word and PDF |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **11 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 11 minutes, 11 minutes, 11 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alice Ford <aford@saladogatecontrols.com>  
> **To:** Ethan Tran <etran@saladogatecontrols.com>  
> **Cc:** Roy Mendez, Pedro Rice  
> **Date:** Tuesday, April 7, 2026  
> **Subject:** TG-2500 qual report
>
> Hi Ethan,
>
> Hope the long weekend was good! Pedro finished the last of the TG-2500 testing last week (hooray) and it's all in the folder, so it's time to write it up. Can you do the qualification test report, QTR-26-02, Rev A?
>
> It goes to Jeremy Simpson, the district engineer at Frio Bend. He has to accept it before we can ship their 14 units, so write it for him. He's sharp but he's never seen the actuator apart. Roy keeps a copy for our files too.
>
> Use Roy's report form (ENG-F-12). Paul's test plan has the requirements and a list of what the report has to cover, section 10 I think. Pedro's workbook is raw readings, so the speeds and position errors still need working out. The two big logs are separate CSVs.
>
> Oh, and the cold test. Please tell that story straight, what happened in February, what we changed and how the retest went. Jeremy already knows we had a grease issue, and he'd rather read it from us in full than find half of it. Both TDRs are in there. He's going to ask which revision he's getting, so make that easy to find.
>
> Pedro's setup drawing is fine to drop in as is. Plots you'll need to make.
>
> You're "prepared by", Roy reviews, I approve. Leave the signatures blank and we'll sign on paper.
>
> Send me the Word file and a PDF of it, ready to sign. Thursday end of day would be great. Cheryl is driving down to Pearsall on Friday and wants to take it with her.
>
> Thanks so much!  
> Alice
>
> Alice Ford  
> Engineering Manager  
> Salado Gate & Controls, Inc., San Antonio, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENG-F-12\_RevD\_Report\_Form.docx](inputs/ENG-F-12_RevD_Report_Form.docx) · Word document, 39 KB
- [Load\_Frame\_Setup.png](inputs/Load_Frame_Setup.png) · picture, 98 KB
- [QTP-26-02\_RevB\_TG-2500\_Test\_Plan.docx](inputs/QTP-26-02_RevB_TG-2500_Test_Plan.docx) · Word document, 42 KB
- [T3\_trip\_trace\_TG-0103\_RevD\_raise3.csv](inputs/T3_trip_trace_TG-0103_RevD_raise3.csv) · CSV table, 16 KB
- [T7\_endurance\_log\_TG-0103.csv](inputs/T7_endurance_log_TG-0103.csv) · CSV table, 307 KB
- [TDR-26-03\_and\_TDR-26-04.pdf](inputs/TDR-26-03_and_TDR-26-04.pdf) · PDF, 44 KB
- [TG-2500\_qual\_data.xlsx](inputs/TG-2500_qual_data.xlsx) · Excel workbook, 29 KB
- [Test\_Log\_QTP-26-02.docx](inputs/Test_Log_QTP-26-02.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.docx](output/QTR-26-02_RevA_TG-2500_Qualification_Report.docx) · Word document, 869 KB
- [QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.pdf](output/QTR-26-02_RevA_TG-2500_Qualification_Report.pdf) · PDF, 1.5 MB

QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.pdf (the first 1 of 17 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="QTR-26-02_RevA_TG-2500_Qualification_Report.pdf, page 1" width="300"></a>

QTR-26-02\_RevA\_TG-2500\_Qualification\_Report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="QTR-26-02_RevA_TG-2500_Qualification_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Alice,
>
> The TG-2500 qualification report, QTR-26-02 Rev A, is done as a Word file and a matching 17-page PDF on Roy's form. The design meets all twelve requirements, but only as top assembly 40-1150 Rev D. The signature lines are blank.
>
> **Where Jeremy will find things**
> - **His revision:** it's on the cover and in a box at the top of the summary. The box also warns that "Rev C" is both the new gearbox and the old, unqualified top assembly.
> - **Cold test:** the summary covers it briefly, and Section 7.1 tells it in full. Two of three units went over the 6.7 A limit in February, and one of them tripped. After the grease change, the highest reading was 6.19 A.
>
> **Please settle before you sign**
> 1. **Are the 14 units built to Rev D?** Nothing in the folder says so. The report names Rev D as the revision for their PO.
> 2. **Was the stem nut on TG-0103 replaced before endurance?** Pedro's zero-cycle note says "New stem nut, stem greased". I took that as its condition, because no log entry or TDR shows a swap. Table 15 quotes his words. If it was replaced, the report has to say so, because the plan only allows part changes under a TDR.
> 3. **What is Ethan's title?** None of the files give it, so only his name is in the signature block.
> 4. **Is April 9 the right date?** I used Thursday as the Rev A date.
>
> **What Jeremy may ask about (all in the report)**
> - **Overload trip:** the highest peak was 3,425 lbf against a 3,500 maximum, the tightest margin. The new grease raised trip thrust by about 92 lbf on average.
> - **Static hold:** it was run only on Rev C and carried over using the reasoning in TDR-26-03.
> - **Long cycling in heat:** this wasn't tested. Adding the motor temperature rise we saw in the lab to +60 °C gives about 95 °C, above the 90 °C endurance limit. The plan didn't ask for this; I added it as a limit, so please check you're comfortable with the wording.
> - **Missing readings:** lab temperature wasn't recorded for T2, T3 and T4, or supply voltage for T2, T3 and T5. If Pedro has them, we can add them.
>
> Files are in output/:
> - QTR-26-02_RevA_TG-2500_Qualification_Report.docx
> - QTR-26-02_RevA_TG-2500_Qualification_Report.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 11 minutes | 2 | 2 |
| Without it | 10 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The verdict, approved revision and February cold-test failure are stated clearly and match the test records. The small wording slips change no result or decision, the figures appear elsewhere in the report, and the missing job title can be penned at signing.
- **Nothing** (the middle answer). It answers everything asked, tells the cold-test failure in full and names the approved revision clearly. The loose sentences on margins and temperature change no result, and the correct figures appear in its own tables.
- **Nothing**. The figures I checked match the test records, the cold failure is told in full, and the approved revision is unmistakable. The few loose sentences change no result, and the 6.08 A reading is shown openly in the summary table.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add full-load motor current after endurance (6.08 A against 6.5 A, about 6.5%) to Section 8's margins list, third, noting it rises with wear, then re-export the PDF.
- **10 minutes** (counts). In the section 8 margins list, add full-load motor current after endurance (6.08 A against 6.5 A, 6.5%) above the cold-current entry, note it rises with wear, and reissue the PDF.
- **10 minutes**. In Section 8, add full-load motor current after endurance (6.08 A against 6.5 A, 6.5% margin) third in the tightest-margins list, note it rises with wear, and reissue the PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The list of tightest margins leaves out motor current at full load after the endurance run: 6.08 A against a 6.5 A limit, a 6.5% margin. That is tighter than the cold-running current listed third at 8%, and it is the one that worsens with wear. *(reasoning or advice)*

Slips that would do no harm:

1. The summary says Table 1 shows the worst result from any unit in any valid run. It shows only the official results: earlier units with the old grease, and the worn unit after endurance, gave worse valid readings, such as 6.03 A and 6.08 A against 5.89 A. *(wording)*
2. The report says motor temperature leveled off about 33 °C above room air and returned to the same level after each stop. The log shows the rise creeping from about 32 to nearly 34 °C over the run, still far below the 90 °C limit. *(fact or figure)*
3. The signature table asks for each signer's name and title, but the preparer's row gives only "Ethan Tran". His title should be added before signing. *(missing)*

The verdict: The report reaches the right conclusion, its test figures match the raw data, and it tells the cold-test failure and grease fix fully and honestly. Its main flaw is a list of tightest margins that omits motor current after wear; the other slips are small.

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
| What it does best | It tells the cold-test failure, grease change and retest fully and plainly, and makes the qualified revision impossible to miss on the first two pages. | It tells the cold-test failure, grease change and retest plainly and in full, and makes the qualified revision impossible to miss. | It tells the February cold failure, grease change and retest fully and plainly, and states up front exactly which revision is qualified. |
| What holds it back | The tightest-margins list omits full-load current after endurance, 6.08 A against 6.5 A, which is closer to its limit than the third item listed. | The list of tightest margins leaves out full-load current after endurance, 6.08 A against 6.5 A, the margin that shrinks with wear. | The list of tightest margins omits full-load current after endurance, 6.08 A against 6.5 A, which is the margin that shrinks with wear. |
| Why this grade | It covers everything the test plan asks for, gets the results right, and is candid about the failure and what was not tested. The omitted margin still appears in the results tables, and the other slips are small. | It covers everything the test plan requires, works out the results correctly and is honest about the failure and the untested conditions. The omitted margin still appears in two tables, so the customer's decision is unaffected. | The customer gets a clear verdict, the right revision, an honest failure story and candid limits, backed by full data. The omitted margin still appears in the results tables, and no pass or fail changes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report is complete, its results match the test records, and it tells the cold failure and approved revision plainly. The few loose sentences change no result, and the correct figures appear in its own tables.
- **Nothing** (the middle answer). The key results I checked match the raw records, the February cold failure is told openly, and the approved revision is easy to find. The few wording slips change no pass result or decision, so it can be signed.
- **Nothing**. The results I compared with the test records match, the February cold failure is told in full, and the approved revision is easy to find. The wording slips change no result, and the correct figures appear elsewhere in the report.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **11 minutes**
  - In Section 8, add motor current after endurance (6.08 A against 6.5 A, about 6.5% to spare) as the third-tightest margin, then re-export and check the PDF. (7 minutes)
  - In Section 6.7, add a sentence saying stem nut play was measured by pushing and pulling the stem with 50 lbf each way and reading dial indicator DI-05. (4 minutes)
- **11 minutes** (counts)
  - Add motor current after endurance (6.08 A against 6.5 A, about 6.5% to spare) as third in the conclusion's margin list, then re-export and check the PDF. (7 minutes)
  - Add a sentence to the endurance test's method saying wear play was read on dial indicator DI-05 while the stem was pushed and pulled with 50 lbf each way. (4 minutes)
- **11 minutes**
  - Add motor current after endurance (6.08 A against 6.5 A, about 6.5% to spare) as third in the conclusion's margin list, then re-export the PDF. (6 minutes)
  - Add a sentence to the endurance test method saying play was read on dial indicator DI-05 while the stem was pushed and pulled with 50 lbf each way. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The conclusion's list of tightest margins leaves out motor current after the endurance test: 6.08 A against 6.5 A, about 6.5% to spare. That is tighter than the 8% cold-current margin it lists, so it should be third. *(reasoning or advice)*
2. The report never says how wear play in the stem nut was measured, though the test plan requires a method for every test. The records show a 50 lbf push and pull on the stem, read on a dial indicator. *(missing)*

Slips that would do no harm:

1. The summary says its main table shows the worst result from any valid run. It shows only the results that count officially; valid runs before the grease change and after endurance were worse, such as 6.03 A and 6.08 A against 5.89 A shown. *(wording)*
2. The text says bronze particles from the nut appeared in the grease from 2,000 cycles on. The records show only some bronze color at 2,000, nothing noted at 3,000 or 4,000, and particles first at 5,000. *(fact or figure)*

The verdict: The report's results are accurate. It clearly names the qualified revision and tells the cold-test failure and fix honestly. Its main faults are a tight motor-current margin left out of the conclusion and no explanation of how nut wear was measured.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It tells the cold-test failure, grease fix and retest fully and honestly, and makes the qualified revision, Rev D, impossible to miss. | It tells the February cold failure, grease change and retest plainly and in full, and puts the qualified revision where the customer cannot miss it. | Tells the February cold failure, grease change and retest plainly, and makes the qualified revision impossible for the customer to miss. |
| What holds it back | The closing margins list omits the post-endurance motor current, and the report never says how stem nut wear was measured. | The tightest-margins list omits motor current after endurance, and the report never says how stem nut wear was measured. | The tightest-margins list omits post-endurance motor current (6.08 A against 6.5 A), and the report never says how stem nut backlash was measured. |
| Why this grade | The customer gets a complete, correct pass decision, a straight account of the failure and frank limits. The omissions are small: the missing current figure appears elsewhere in the report, and no conclusion changes. | The customer gets a complete, honest, nearly error-free report that is ready to sign and candid about what was not tested. The omissions are small, change no pass result, and the missed current figure appears elsewhere in the report. | Every requirement is checked against the right results, the failure is told honestly, and limits are stated frankly. The omitted margin still appears in the results tables, so the slips don't change the verdict or stop its use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every T1 speed and mean current from the workbook: Tables 1, 8, 16 and 18 agree, and void run 2 on TG-0102 is correctly excluded
- Converted all 120 T2 readings to position error and hysteresis: Tables 9, 16 and 19 agree (worst error -0.0705 in, hysteresis 0.0140 in before and 0.0192 in after endurance)
- Checked all 60 T3 trips and the 100 Hz trace: 3,280 to 3,425 lbf, 0.31 s longest, +92 lbf average shift, 6.18 s to 6.44 s and 3,385 lbf peak all agree
- Checked T4 drifts, T5 speeds, currents and soak temperatures, and the cold-minus-hot differences: all agree
- Recalculated the 5,000-cycle log: 58.1 °C at cycle 3,376, 34.5 °C rise, 4.20/4.16 A peaks, Table 22 and stop durations of 8 to 62 h all agree
- Recalculated the R12 current rise (4.85% unrounded) and the 10,000-cycle backlash projection: both right
- Compared the cold-test account, dates, revisions, ECN and both TDRs with the test log and TDR PDF: accurate
- Compared equipment IDs, calibration dates and the LC-07 to LC-09 changeover with the workbook: correct
- Recalculated the margins in Section 8: the three listed are right, but a tighter one is left out
- Checked the report against plan section 10 and form ENG-F-12: all sections and required plots are present, but the backlash measuring method is missing
- Viewed the cover, all six figures and most other pages, and re-rendered the Word file: 17 pages in both, text matches, figures readable and consistent with the data

Inspector 2:

- T1: recalculated all speeds and currents from the raw times. Worst Rev D values are 4.42 in/min and 5.89 A, as reported. All 35 rows of Table 18 match the workbook, and void run 2 is excluded.
- T2: converted all 120 mA readings. The worst error is -0.0705 in (TG-0102, 2 in, lowering). The worst hysteresis is 0.014 in before endurance and 0.019 in after. Table 19 matches.
- T3: all 60 trips match. The Rev D range is 3,280 to 3,425 lbf, the longest time is 0.31 s, and the mean rise from Rev C is 91.8 lbf. The trace crosses 7.0 A at 6.18 s, the motor goes off at 6.44 s, and the peak is 3,385 lbf.
- T4 and T6: drifts and water jet entries match the workbook and the plan limits.
- T5: speeds, currents, trip note and housing temperature tolerance all check. Cold-minus-hot gaps are 0.51, 0.67 and 0.81 A on Rev C, and 0.08, 0.11 and 0.09 A on Rev D, as reported.
- T7: the log has 5,000 cycles with no fault codes. The maximum case temperature is 58.1 °C at cycle 3,376, the maximum rise is 34.5 °C, and the peaks are 4.20 and 4.16 A. Table 22 agrees with the log, and the stop lengths of 8 to 62 h are correct.
- R12: the current rise is 6.0567 / 5.7767 = +4.8%, using the correct 02/20/26 Rev D baseline.
- Cold-test story, causes, dates, ECN and revision letters agree with both TDRs and the test log.
- Equipment table and calibration dates match the workbook. LC-07 was last used 03/02/26, before its 03/03/26 due date.
- Plan section 10 contents, the four required plots and all ENG-F-12 sections are present. Signatures are blank and the form notes are removed.
- The Word file renders to 17 pages with the same text as the PDF. All 17 pages were viewed, with no unreadable or overlapping content. Pedro's drawing is unchanged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Result: qualified. Every requirement R1 to R12 is met by the results of record and TDR-26-03 and TDR-26-04 are closed. The qualified configuration is top assembly 40-1150 Rev D with gearbox 40-1187 Rev C (ECN-0412 grease), controller 50-0231 Rev E, firmware 3.2.1, trip setting 7.0 A. Rev C did not pass.
   - The work **agrees**
2. R1/R2 at 2,500 lbf, Rev D repeat set (speed = 600 / time for 10.000 in): means TG-0101 4.56 in/min, 5.70 A; TG-0102 4.43, 5.87; TG-0103 4.50, 5.78. Worst single runs 4.42 in/min (135.7 s) and 5.89 A, both TG-0102. Limits 4.0 and 6.5. Rev C initial means were 4.53/5.84, 4.41/6.01, 4.47/5.96. The struck-through 1,622 lbf run is void and is left out.
   - The work **agrees**
3. R3/R4: error = (mA-4)/16\*24 - scale. Worst error -0.071 in (TG-0102, 2 in stop, lowering) against ±0.120. Largest hysteresis before endurance 0.012, 0.014 and 0.012 in for units 0101, 0102, 0103 (0103 is 0.0115 unrounded) against 0.060. T2 and T4 were run on Rev C only and carry over to Rev D under TDR-26-03 section 4.
   - The work **agrees**
4. R5/R6, Rev D: peak thrust 3,280 to 3,425 lbf, longest shutoff 0.31 s. Limits 2,750 to 3,500 lbf and 0.50 s. Rev C was 3,179 to 3,331 lbf, so the grease change raised mean trip thrust about 92 lbf (3,254 to 3,346) and left 75 lbf to the upper limit. The saved trace shows 7.0 A at 6.18 s, motor off at 6.44 s (0.26 s), peak 3,385 lbf.
   - The work **agrees**
5. R7: drift 0.0010, 0.0025 and 0.0015 in (end minus start) against 0.010. R9: dry inside, 68 Mohm after against 5 Mohm, unit works. Two drops outside the gasket are to be mentioned.
   - The work **agrees**
6. R8: Rev C failed at -10 °C. TG-0102 read 6.88 and 6.84 A, TG-0103 read 6.93 A then tripped at 3.1 in, limit 6.7 A. TG-0101 passed at 6.58 and 6.55. Rev D retest: no trips, highest 6.19 A (TG-0102 cold), slowest 4.19 in/min (TG-0102 hot, 143.3 s), limit 4.0. Cause was stiff NLGI 2 mineral-oil grease, changed to NLGI 1 PAO synthetic.
   - The work **agrees**
7. R10/R11, TG-0103: 5,000 cycles, no fault codes, one outage after cycle 1,501 with about 6 h lost (TDR-26-04). Highest motor case 58.1 °C against 90. Highest running peaks 4.20 A raise and 4.16 A lower. Backlash 0.0060 to 0.0130 in against 0.020, about 0.0014 in per 1,000 cycles.
   - The work **agrees**
8. R12, TG-0103 after endurance: mean current at 2,500 lbf 5.777 to 6.057 A, a rise of 4.8% against 15%. The baseline is the Rev D repeat set, not the Rev C initial set (which would give 1.7%). Slowest run 4.44 in/min, highest 6.08 A, worst position error 0.037 in, largest hysteresis 0.019 in. Evidence limits worth stating: three units, one endurance unit, endurance at 1,500 lbf and lab temperature, trip thrust not measured at temperature extremes or after endurance.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
