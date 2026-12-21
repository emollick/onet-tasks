# Complete the 2021-2025 LTD Incidence Study

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › everyday assignment for O\*NET task 3501

> **O\*NET task:** Analyze statistical information to estimate mortality, accident, sickness, disability, and retirement rates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure five years of long-term disability claim incidence for a cooperative benefits association against its current table and recommend updated incidence rates in an Excel study workbook. |
|:---|:---|
| Employer (invented) | Cumberland Cooperative Benefits Association, Lexington, KY |
| To hand over | Excel study workbook with summary, exhibits and recommended incidence table |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#experience-studies** | Cumberland Cooperative Benefits Association, Lexington, KY  
> Monday, December 7, 2026
>
> **Carolyn Thibodeaux** 8:41 AM  
> Arjun, the 2021–2025 LTD incidence study is yours. I need the finished study workbook by noon Thursday. It goes to Douglas for review and then to the Assumptions Committee on the 17th, where they vote on the table that replaces LTD-I-2022 on January 1.
>
> **Carolyn Thibodeaux** 8:43 AM  
> Follow ES-04 to the letter. Section 9 lists what has to be in the workbook. Stephen's 2016–2020 study is in the folder so you can see how we lay out exhibits.
>
> **Daniel Ruiz** 8:50 AM  
> Both extracts are posted, coverage and claims, as of 10/31/2026. Layout, control totals and the known oddities are in BDS-2026-118. Nicole's team brought the claim register up to date before we pulled it, so use the statuses as they stand.
>
> **Carolyn Thibodeaux** 8:56 AM  
> Thanks, Daniel. Arjun, a few specifics:
>
> 1. One Excel file, LTD_Incidence_Study_2021-2025.xlsx. Nothing separate.
> 2. Tie to Daniel's control totals before you calculate anything, and show the tie-out.
> 3. From the cell data tab forward I want live formulas. Douglas will change a selected rate and expect the checks to move. Member-level exposure can be done in whatever you like, but don't paste 18,000 rows into the workbook.
> 4. No COVID exclusions or adjustments. All five years count in full.
> 5. The new table is LTD-I-2027. Same layout as the current one, factors sheet included.
> 6. The Summary has to print on one page and make sense to a committee member who reads nothing else. Last time we said we would look at the Outside factor again. Tell them what we found and what you recommend.
>
> **Arjun Alvarado** 9:02 AM  
> Got it. Noon Thursday.
>
> **Carolyn Thibodeaux** 9:03 AM  
> Good. Incidence rates only. Premium rates and claim reserves are separate work and I don't want them mentioned as if we'd done them.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BDS-2026-118\_extract\_note.txt](inputs/BDS-2026-118_extract_note.txt) · text, 3 KB
- [ES-04\_LTD\_incidence\_study\_standard.docx](inputs/ES-04_LTD_incidence_study_standard.docx) · Word document, 39 KB
- [LTD-I-2022\_incidence\_table.xlsx](inputs/LTD-I-2022_incidence_table.xlsx) · Excel workbook, 7 KB
- [LTD\_incidence\_study\_2016-2020.pdf](inputs/LTD_incidence_study_2016-2020.pdf) · PDF, 9 KB
- [ltd\_claim\_register\_20261031.xlsx](inputs/ltd_claim_register_20261031.xlsx) · Excel workbook, 29 KB
- [ltd\_coverage\_20261031.csv](inputs/ltd_coverage_20261031.csv) · CSV table, 898 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LTD\_Incidence\_Study\_2021-2025.xlsx](output/LTD_Incidence_Study_2021-2025.xlsx) · Excel workbook, 132 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carolyn, the study workbook is finished: one file, with everything on the ES-04 Section 9 list. Both extracts tie to all of Daniel's control totals, and the tie-out is on the Reconciliation tab.
>
> **Recommendation:** adopt LTD-I-2027. It expects 173.3 claims on the study lives, against 157.6 on the current table (+10.0%). All the 8.2 checks pass.
>
> | | Claims | Expected | A/E | A/E on new table |
> |---|---|---|---|---|
> | Inside | 70.6 | 75.7 | 0.93 | 0.92 |
> | Outside | 122.0 | 81.9 | 1.49 | 1.26 |
> | All lives | 192.6 | 157.6 | 1.22 | 1.11 |
>
> - **Outside factor:** it goes from 1.35 to 1.55. The test statistic is 3.12 against the 1.645 threshold; last time it was 1.02. At full weight the experience points to 2.15, but credibility limits the move. Outside would still run above the new table, so the Summary asks for another review next study.
> - **180-day factor:** it stays at 0.75.
> - **Base rates:** they move between -2.7% and +6.9%. Three selected rates are more than 3% from indicated: males 40-44, 45-49 and 55-59. The reasons are in Exhibit 5.
> - **Remaining gap:** credibility is 42%, so if claims continue at this level they will run about 11% above the new table. The data do not show why claims rose.
>
> **Please get these two answers before the 17th:**
> 1. **Nicole: were the 12 late withdrawals really withdrawn before the elimination period ended?** Their decisions are dated on or after the day it ended. I used the statuses as they stand and gave them zero weight. If all 12 should count, the target claim total rises 3.3% and the base rates need reselecting. The Outside factor stays 1.55.
> 2. **Daniel: are two shared birth dates real?** 35 members have 07/04/1951 and another 35 have 01/02/2002, which his note does not mention. I kept them. Leaving them out changes little.
>
> **For Douglas:**
> - The yellow cells in Exhibit 5 are the selected rates. I changed several as a test, and the checks, the new table and the Summary all moved.
> - I added a Notes tab with the 12 claim numbers, sensitivity tests and results by occupation group. Its figures, the member-level days covered and a few facts in the Summary text are fixed values, not formulas.
> - The claim list shows claim numbers only, without member numbers or birth dates.
>
> The workbook is `output/LTD_Incidence_Study_2021-2025.xlsx`.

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

- **Nothing**. Recounting member coverage and claims from the original files matched the workbook exactly. The rates follow the department's standard, the checks are live, and the one-page summary is clear and openly flags two data questions.
- **Nothing** (counts). My recount of covered days and claim groupings from the source files matched exactly. The new rates follow the company's standard, test changes flow through, the one-page summary is clear, and doubtful data is openly flagged for the reviewer.
- **5 minutes**. I rebuilt the exposure, claims, factors and indicated rates from the raw files and they match. The recommendation follows the standard and doubts are disclosed. Only one overlong formula, likely to trigger an Excel warning, needs fixing.
  - Split the overlong text inside the Summary's "About the data" formula (cell A31), which exceeds Excel's limit and will probably trigger a file-repair warning on opening, then re-save. (5 minutes)

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The study can be relied on: its exposure, claims and factor results match an independent recalculation, and the recommended rates meet every limit in the standard. The one-page summary is clear, the checks respond when a rate is changed, and doubtful data is disclosed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Follows the study standard exactly, with figures that tie to source data, live checks, and a clear, well-supported recommendation on the Outside factor. | Exposure, claim counts and the Outside factor follow the written standard exactly, and the checks and Summary update when a selected rate is changed. | Follows the study standard exactly, ties to every control total, and keeps live formulas from the cell data through to the Summary wording. |
| What holds it back | The one-page Summary is dense, and the question about twelve late-withdrawn claims, which could reopen the base rates, sits at the very bottom. | The one-page Summary is dense, with data caveats packed into a long paragraph that a lay committee member must work through. | The one-page Summary is dense, with long paragraphs and some technical statistics that a lay committee member must work through. |
| Why this grade | My recount matched its exposure and claim totals. Every required exhibit is there, the formulas are live, and it found suspicious birth dates and withdrawals the data note never mentioned. Most professionals would miss some of that. | I rebuilt the exposure and claim counts from the raw files and they matched. Every required exhibit is there, the formulas work, and it flags suspicious birth dates and late withdrawals that many analysts would miss. | My recount of exposure matched exactly, and the factor and rates follow the required method. It also caught suspicious birth dates and late withdrawals nobody had flagged, tested their effect, and gave the committee a clear recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the exposure and claim assignments from the raw files and they matched exactly. The method follows the standard, all checks pass, the summary fits one page, and the open data questions are clearly disclosed.
- **Nothing** (counts). I rebuilt the exposure, claim weights and totals from the raw files and they matched exactly. The new rates follow the company standard, every required exhibit is there, the Summary fits one page, and open data questions are disclosed.
- **Nothing**. I recalculated the exposure, claims, factors, rates and checks from the raw files and they all matched. Every required exhibit is there, the Summary fits one page, and the open data questions are clearly disclosed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The study is sound and ready for review: its exposure, claims, factor decisions and indicated rates match an independent rebuild from the raw files. The recommended rates meet every limit in the standard, and the one-page summary openly flags the doubtful data. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every figure I recomputed matched, and changing one selected rate moved the checks, new table and Summary, with a warning when a limit failed. | Follows the department standard exactly, ties to every control total, and stays live so a changed rate moves checks, table and Summary. | It follows the company's study standard exactly, ties to every control total, and keeps the rates, checks and summary linked by live formulas. |
| What holds it back | The one-page Summary is dense with text and technical terms for a committee member who reads nothing else. | The one-page Summary is dense, with test statistics and long paragraphs that a lay committee member must work through. | The Summary is dense and does not tell the Committee that the Outside gap widened sharply in 2024 and 2025 as Inside claims fell. |
| Why this grade | It follows the company's study standard exactly and the numbers hold up. It answers the Outside question clearly and flags two data oddities nobody had mentioned, showing how much each matters before the vote. | The numbers reconcile, the rates pass every required check, and the Outside factor question is answered plainly. It also spots doubtful withdrawals and shared birth dates that many analysts would miss, and tests their effect. | The exposure total matched my own recalculation and the method follows the standard. It flags doubtful withdrawals and suspicious birth dates many would miss, tests their effect, and gives the Committee a clear, usable recommendation on one page. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Control totals: I recounted rows, members, lives in force at 7 dates, END\_RSN and STATUS from the raw extracts. All match the extract note and the Reconciliation tab.
- Exposure: I rebuilt life-years from the coverage file under ES-04 section 2. All 360 cells match on days covered, for a total of 52,120.8. The exclusions match too (12 members, 13 rows, 53.5 life-years).
- Claim list: all 282 claims match my own build on status, dates, cause, cell and weight. The 10 recurrences, 2 pending claims and the approval ratio 191/232 = 0.8233 are right.
- A/E: total 192.6 against 157.6 = 1.22. Splits by year, age band, sex, class and elimination period all agree, as do the 90% intervals.
- Credibility and T: Z = 0.422 and T = 172.39 both reproduce.
- Factor review: Outside Q = 1.594, test statistic 3.12, indicated 1.555, rounded to 1.55. The 180-day test statistic is 0.25, so there is no change. Both are right.
- Indicated rates: all 18 cells reproduce with L = 1.0156. Exactly three selected rates are more than 3% from indicated, and each has a reason.
- ES-04 8.2 checks: rates do not decrease by age, the largest move is 6.9%, and the selected total of 173.3 is +0.52% from T. All pass.
- Live formulas: I changed the male 45-49 rate to 3.65 and then to 1.95 and recalculated. The checks, new table, Exhibit 3 and Summary moved, and the failure warning appeared.
- Notes tab: all ten sensitivity cases, the occupation group table, the 12 late withdrawals, the shared birth dates and the appeal and pending claim numbers reproduce.
- Prior-study figures quoted (127 claims, 2.67, 0.85, test statistic 1.02, cause shares) match the 2016-2020 PDF.
- Content: every ES-04 Section 9 item is present, the Summary prints on one page and is readable, and the new table and factors sheets follow the current layout. Premium rates and reserves are not mentioned.
- Message: the figures and statements agree with the workbook and with my recalculation.

Inspector 2:

- Recounted every control total from both extracts (rows, members, seven in-force dates, END\_RSN, STATUS): all match BDS-2026-118 and the Reconciliation tab.
- Rebuilt member-level exposure under ES-04 section 2: 52,120.8 life-years. Days covered agree in all 360 cells of Cell Data. 12 members (13 rows, 53.5 life-years) are correctly excluded.
- Rebuilt the claim list: 282 claims in the period, 191 approved, 41 denied, 38 withdrawn, 2 pending at 0.8233, 10 recurrences at 0. Cell, weight, dates, status and cause agree on every line. Total is 192.647.
- Checked expected claims, A/E and the figures by year, age, sex, class and elimination period: all agree with mine (E 157.601, A/E 1.222).
- Checked credibility and factor review: Z 0.422, T 172.389, Outside Q 1.594, test statistic 3.12, indicated 1.555 to 1.55. The 180-day statistic is 0.25, so 0.75 is kept. All agree.
- Checked E', L and all 18 indicated rates: agree. Selected rates meet the 8.2 limits (173.3 against T, +0.52%), and the three rates over 3% from indicated each have a reason.
- Changed two selected rates and recalculated: the Exhibit 5 checks, totals and Summary text moved as promised, and the failure warning appeared.
- Recomputed every sensitivity case, the occupation group table, the 12 late withdrawals and the shared birth dates on the Notes tab: all agree.
- Checked the reconciliation walk (1,045 rows and 930 members starting after 2025; 19 claims from 2020 and 30 from 2026): agrees.
- Compared the 2016-2020 figures quoted with the prior study PDF, and the LTD-I-2022 rates and factors with the source table: agree.
- Rendered the workbook: the Summary prints on one page, I saw no cut-off or overlapping text on the pages viewed, and there are no formula errors.
- Compared the contents with ES-04 section 9 and the brief: all items are present, there is no mention of premium or reserves, and no member-level exposure rows are pasted in.
- Checked the figures in message.md against the workbook and my own results: all agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exposure is 52,120.8 life-years for 2021-2025 (10,180.3 / 10,269.5 / 10,419.0 / 10,585.4 / 10,666.6 by year). Days covered inclusive / 365.25, segments cut at 12/31/2025, after leaving out 12 members (13 rows, about 53.5 life-years, no claims) with DOB 01/01/1900.
   - The work **agrees**
2. Counted claims are 192.65: 191 approved (139 AC + 52 AO) plus 2 pending x 0.8233. Approval ratio = 191 / (191 + 41 denied, including 2 under appeal). Excluded: 10 recurrences, 38 withdrawn, 41 denied, and claims with 2020 or 2026 disability dates. Crude rate is 3.70 per 1,000.
   - The work **agrees**
3. Expected on LTD-I-2022 is 157.60, so total A/E is 1.222 (90% interval about 1.08 to 1.37). By year: 1.36, 1.26, 1.14, 1.12, 1.23. Male 1.29, Female 1.08.
   - The work **agrees**
4. Class review: Inside A/E 0.934 (70.65 / 75.65), Outside 1.489 (122 / 81.95), Q = 1.594, test statistic 3.12 > 1.645. Z = 0.2555, indicated factor 1.555, so the Outside factor goes from 1.35 to 1.55.
   - The work **agrees**
5. Elimination period review: 90-day A/E 1.205 (114.82 / 95.33), 180-day 1.250 (77.82 / 62.28), Q = 1.037, test statistic 0.25, so the 180-day factor stays at 0.75.
   - The work **agrees**
6. Study Z = 0.4220 and T = 172.39 claims. Expected on current age-sex rates with the 1.55 factor is E' = 169.74, so L = 1.0156. The age-sex rates therefore need only a small overall lift, because most of the adverse experience is in the Outside class.
   - The work **agrees**
7. Indicated rates per 1,000, under 30 to 65+: Male 0.69, 0.94, 1.40, 1.93, 3.24, 4.60, 7.07, 8.29, 6.30; Female 1.09, 1.52, 2.16, 2.72, 3.71, 5.29, 6.72, 7.40, 6.04. Largest indicated move is Male 45-49 at +11.8%.
   - The work **agrees**
8. Selected rates are a judgment but must give 170.67 to 174.11 expected claims with factors 1.55 and 0.75. Indicated rates merely rounded to 0.05 give about 176.7 (+2.5%) and fail, so they must be brought down roughly 1.5% to 3.5% overall. One passing set: Male 0.70, 0.90, 1.35, 1.90, 3.15, 4.50, 6.90, 8.10, 6.15; Female 1.05, 1.50, 2.10, 2.65, 3.60, 5.15, 6.55, 7.20, 5.90, giving 172.2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
