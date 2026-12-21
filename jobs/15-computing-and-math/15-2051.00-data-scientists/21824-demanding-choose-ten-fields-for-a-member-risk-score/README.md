# Choose ten fields for a member risk score

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21824

> **O\*NET task:** Apply feature selection algorithms to models predicting outcomes of interest, such as sales, attrition, and healthcare use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose at most ten data fields, within a yearly budget, for a score that picks 200 union health fund members for nurse calls. |
|:---|:---|
| Employer (invented) | Tulip Street Analytics LLC, Philadelphia, PA |
| To hand over | Excel workbook, two-page Word memo and runnable code |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.1% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistakes: 1 hour 30 minutes, 1 hour 45 minutes, 2 hours) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Howard, Fund Administrator, Delaware River Riggers & Millwrights Health and Welfare Fund  
> **To:** Wei Tanaka, Tulip Street Analytics LLC, Philadelphia (wei.tanaka@tulipstreetanalytics.com)  
> **Cc:** Melissa Murray (melissa.murray@tulipstreetanalytics.com)  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** Choosing the fields for the member risk score, due October 30
>
> Wei,
>
> Each January we will score our adult members, and our nurse, Ann Cunningham, will call the 200 at the top. The score should find the people most likely to have an unplanned admission, or two or more emergency visits, in the year just starting. That is the column acute_next_year. I need you to choose the fields. The first run is January 5, 2027.
>
> These points are fixed:
>
> 1. Ten fields at most, taken from the 73 in the matrix. The score runs in our claims administrator's scoring table. Sanjay Lawson's extract notes say what it can hold.
> 2. The feeds behind your fields may cost no more than \$25,000 a year in recurring charges at 2027 rates. One-off set-up comes out of reserves.
> 3. Arthur Bryant's pilot score reported a c-statistic of 0.93. I expect yours to be no worse. If it is worse, tell me why in words I can repeat to trustees.
>
> I want three things by Friday, October 30:
>
> - **An Excel workbook.** List all 73 fields, one line each, kept or dropped, with the reason for that field. I will read every line. Then give the final fields with weight, standard error and p-value, the constant, and the yearly cost by feed. Last, list the 200 people your score would have picked from the January 2025 file, and what happened to each.
> - **A memo in Word, two pages at most,** which I will put in front of the trustees on November 10. It should say which fields you chose and what they cost. It should say how many of Ann's 200 calls will reach someone who goes on to have an event, and what we give up by stopping at ten fields and \$25,000. Homer Papadakis pushed for the health questionnaire and will ask whether it has earned its place. Give him a direct answer.
> - **Your code,** in a state that someone else can run.
>
> I want one list of fields, not a menu of options. If any of the three points above cannot be met, say so on the first page.
>
> The files are attached: the matrix, the January 2025 scoring file, the field dictionary, Sanjay's notes, the 2027 feed rates, the pilot summary and the questionnaire form.
>
> Denise Howard

Files that came with it ([all of them as text](inputs-as-text.md)):

- [extract\_notes\_DS-26-0418.docx](inputs/extract_notes_DS-26-0418.docx) · Word document, 37 KB
- [feed\_rates\_2027.xlsx](inputs/feed_rates_2027.xlsx) · Excel workbook, 7 KB
- [field\_dictionary.xlsx](inputs/field_dictionary.xlsx) · Excel workbook, 11 KB
- [health\_questionnaire\_2024.pdf](inputs/health_questionnaire_2024.pdf) · PDF, 3 KB
- [member\_year\_matrix.csv](inputs/member_year_matrix.csv) · CSV table, 2.1 MB
- [pilot\_model\_summary\_OYR-2417.pdf](inputs/pilot_model_summary_OYR-2417.pdf) · PDF, 4 KB
- [scoring\_file\_2025-01-06.csv](inputs/scoring_file_2025-01-06.csv) · CSV table, 739 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/build\_workbook.py](output/code/build_workbook.py) · Python code, 27 KB
- [code/README.md](output/code/README.md) · text, 3 KB
- [code/reasons.py](output/code/reasons.py) · Python code, 11 KB
- [code/requirements.txt](output/code/requirements.txt) · text, 1 KB
- [code/riskfields.py](output/code/riskfields.py) · Python code, 8 KB
- [code/run\_analysis.py](output/code/run_analysis.py) · Python code, 14 KB
- [risk\_score\_fields\_2027.xlsx](output/risk_score_fields_2027.xlsx) · Excel workbook, 47 KB
- [risk\_score\_memo\_trustees.docx](output/risk_score_memo_trustees.docx) · Word document, 39 KB

risk\_score\_memo\_trustees.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="risk_score_memo_trustees.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="risk_score_memo_trustees.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The workbook, the two-page trustee memo and the code are ready. Two of your three points are met; the c-statistic is not.
>
> | Your point | Result |
> |---|---|
> | Ten fields at most | Met: ten |
> | \$25,000 a year at most | Met: \$24,585, plus \$3,500 one-off set-up from reserves |
> | c-statistic no worse than 0.93 | **Not met: 0.83** |
>
> **Why not 0.93.** The pilot was tested on records that had been updated after the events it was predicting. On the real January 2025 file it scored 0.73. The memo explains this in words you can repeat to trustees.
>
> **Ann's calls.** On the January 2025 file, 100 of my 200 people went on to have an event, against 64 for the pilot. Another 92 had no event, and 8 had lost eligibility. Two earlier years gave 95 and 83, so I would plan on 80 to 115.
>
> **What the limits cost.** Going past them found one to three more people in 200.
>
> **The questionnaire.** It has not earned a place in this score. Adding it breaks the budget. Using it instead of the hospital messages drops the list from 100 to 85. One question, on general health, does predict events, but seven in ten adults do not return the form.
>
> **Before November 10**
> 1. **Contracts.** The memo asks trustees to approve the pharmacy and hospital message contracts. The pharmacy contract must be in force on January 1.
> 2. **Budget margin.** It is only \$415. We would pass the limit at 6,436 covered lives; you average 6,243.
> 3. **Legal question, not in the memo.** Item 7 of the questionnaire asks about family medical history, and the Fund pays \$5 for the form. As I understand it, federal genetic-information law (GINA) restricts health plans from rewarding people for that. Please ask Fund counsel before the next mailing.
> 4. **Privacy.** Sheet 4 of the workbook lists members with their health details. Keep it out of the trustees' packet.
>
> **Two things to know**
> - The weights come from the 2022 and 2023 records only, so January 2025 is a fair test. Load them exactly as shown on sheet 2.
> - Please ask Sanjay to keep a dated copy of every January file. The free chronic condition count could then be tested fairly later.
>
> Wei
>
> Files are in /work/output:
> - risk_score_fields_2027.xlsx
> - risk_score_memo_trustees.docx
> - code/ (start with README.md)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The weights, costs and list of 200 check out, and the missed accuracy target is stated up front. The memo already plans for weaker years. The remaining slips would not change the fields chosen or the trustees' decision.
- **Nothing** (the middle answer). The fields, costs and call results hold up, and the code reran to the same figures. The memo already warns of weaker years in calls reached, and the workbook shows the lower accuracy. The remaining slips change no decision.
- **10 minutes**. The ten fields, weights, costs and list of 200 hold up, and the missed target is stated openly. But trustees would be given the best year's accuracy as the expected figure, when the work's own tests show lower.
  - Tell trustees, in the memo and covering message, that the 0.83 ranking accuracy came from the best year and earlier years gave 0.78 and 0.74. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**
  - Beside 0.83 in the memo and covering message, add the earlier-year results, 0.78 and 0.74 (already in the workbook's checks), and say 2027 may be nearer those. (15 minutes)
  - Replace the years and file name fixed throughout the three scripts with one shared group of settings, correct the refit instructions, then test-run with this year's and shifted-year files. (75 minutes)
- **1 hour 45 minutes** (counts)
  - Add to the memo and covering message that earlier-year tests gave 0.78 and 0.74, so 2027 accuracy may fall below 0.83, keeping the memo to two pages. (15 minutes)
  - Set the years and file names once, make all three scripts use them, correct the instructions, then check that this year's results repeat and a later-year trial runs. (1 hour 30 minutes)
- **2 hours**
  - Add to the memo's first page, its "Why 0.83" section and the covering message that earlier-year tests gave 0.78 and 0.74, so accuracy may be lower in 2027. (20 minutes)
  - Replace the years fixed throughout the three scripts with one setting, correct the refit instructions, then rerun to confirm unchanged results and try a mock later year. (1 hour 40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and covering message give the score's ranking accuracy only as 0.83, from its best year. The work's own tests on earlier years gave 0.78 and 0.74. Trustees should be told it may be lower. *(missing)*
2. The code instructions say a later refit needs only one year cut-off changed and new input files. Following them crashes the program, because 2024 and other years are fixed in several more places. *(does not work)*

Slips that would do no harm:

1. The memo says only fields that are settled in January were used. Its comparison rows for cheaper options (69, 85, 85) rely on late-arriving claims fields, with no note. Under the stated rule they are 55, 71 and 70. *(fact or figure)*
2. The memo says hospital messages showed 69 people with recent stays on January 6, 2025, 47 of them missing from claims. The file loaded that day shows 71 and 48; people who later lost eligibility were left out unsaid. *(fact or figure)*
3. The workbook says the January 2025 file played no part in choosing fields. It was used to rule out fields that arrive late. Only the 2025 outcomes were kept out of the choice. *(fact or figure)*
4. On the workbook's checks sheet, two table rows are too short for their text, so '83 in 2023' and '192 of 200 names the same' are cut off. *(layout or craft)*

The verdict: A sound ten-field score within budget, with an honest account of why 0.93 cannot be met and a clear answer on the questionnaire. But the memo leaves out weaker accuracy in earlier years, and the instructions for refitting the code later fail.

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
| What it does best | It spots that the pilot's 0.93 came from records updated after the events, and picks ten affordable fields that are truly complete in January. | It rejects fields that are late or written with hindsight, then proves the chosen ten on the real January 2025 file: 100 events against the pilot's 64. | It spots which fields were filled in after the event or arrive late, and picks ten affordable fields that found 100 events in a fair test. |
| What holds it back | The memo and message give ranking accuracy only as 0.83, its best year, leaving the weaker 0.78 and 0.74 in the workbook. | Trustees see only the best-year accuracy of 0.83, not the 0.78 and 0.74 from earlier years, and the refit instructions crash. | Trustees see only the best-year accuracy of 0.83, not the 0.78 and 0.74 from earlier years, and the refit instructions crash. |
| Why this grade | The field choice, cost and 100-in-200 result hold up, and trustees get straight answers. Many professionals would miss the late or hindsight data. The flattering accuracy figure and broken refit instructions are real but fixable. | It spots why the pilot's 0.93 was false, stays within budget, explains all 73 fields and answers every question plainly. The accuracy figure is flattering, but the planning range of 80 to 115 calls is honest. | It avoids the traps that spoiled the pilot, meets the field and cost limits, and admits the missed target on page one. My recheck matched its main results. The accuracy omission is softened by the cautious call forecast. |

<details>
<summary>1 report that did not hold when checked</summary>

- The reason calls adt\_ed\_180d 'the strongest paid field after field 42'. Within the final ten it is the strongest, ahead of field 42 (rx\_class\_count).
  - Dropped: Field 42 is the strongest tested alone and was chosen first, so the wording is defensible. The report uses a different measure of strength.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the ten fields independently in statsmodels on 2022-23 with clustered errors: every weight, standard error and the constant match sheet 2.
- Scored the January 2025 file with the four-decimal weights: the same 200 member IDs in the same order, 100 events, 92 no event, 8 lost eligibility, c = 0.835. Every outcome and field value on sheet 4 matches.
- Pilot on the live January file: c = 0.734 and 64 events. The pilot\_score column also reproduces from the weights in the pilot PDF.
- Ran run\_analysis.py (about 9 minutes) and build\_workbook.py with the pinned versions: the rebuilt workbook matches the submitted one in every cell.
- Feed costs recalculated from the rate sheet: RX \$10,200, AD \$14,384.88, total \$24,584.88. The \$25,000 limit is crossed at 6,436 lives. Questionnaire \$13,859 and grouper \$6,367.86 are also right.
- Scoring-table rules checked: ten numeric fields, no text or dates, blanks treated as zero, no ratios or lookups.
- Compared the January file with settled 2024 rows: the ten kept fields match for at least 99% of adults. Late claims fields, chronic\_cond\_count, pcp\_on\_file and the June grouper run are correctly identified as unusable.
- Spot-checked reasons on sheet 1 (inhaler split 24% / 6%, correlations 0.95 and 0.91, cost share 76%, swaps giving 97, 99, 84 and 96 events, hypertension by year): all hold.
- Read every page of the memo and a fresh render of the workbook: the memo is two pages, the unmet point is on page 1, and all 73 fields are listed with a reason.
- Followed the README's 'To refit in a later year' steps on inputs moved forward one year: the script crashed.
- Counted recent hospital stays in the January 2025 file as loaded: 71 people, 48 with no claims days, against 69 and 47 in the memo.

Inspector 2:

- Ran run\_analysis.py and build\_workbook.py from a clean copy: both finished, and the rebuilt workbook matched the submitted one in every cell (0 differences)
- Recomputed the ten-field score independently from the stated weights: same 200 people in the same order, 100 events, 92 no event, 8 lost eligibility, c = 0.835
- Recomputed the pilot on the January 2025 file: c = 0.734 and 64 events, as stated
- Refitted the ten fields on 2022-23 with clustered errors: weights, standard errors and p-values match sheet 2
- Recalculated feed costs from the rate sheet: \$10,200 + \$14,384.88 = \$24,584.88; questionnaire \$13,859; limit passed at 6,436 lives. All correct
- Checked January against settled 2024 values: the ten kept fields agree for at least 99.4% of adults; claims counts and dollars are late, as stated
- Checked the 69 recent stays with 47 missing from claims, the questionnaire answer rates, inhaler figures, chronic-condition and physician-on-file figures: all match the data
- Read all 73 reasons against recomputed p-values and January shares: the figures match; one ranking claim is wrong (adt\_ed\_180d)
- Checked the brief's requirements: 73 lines, final fields with constant, cost by feed, 200-person list, two-page memo, unmet point stated on page 1, runnable code. All present
- Viewed the memo and workbook page images: the memo is clean; text is cut off in sheet 5 table B

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BEST LIST (one sound answer): rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, saba\_fills\_12m, controller\_fills\_12m, dx\_chf, dx\_ckd, dx\_bh, age, dx\_dm. HOW REACHED: drop leaking fields (chronic\_cond\_count, risk\_score, pcp\_on\_file), the ended feed (nurseline\_calls\_12m), the barred item (hra\_q7), text and code fields, and claims fields that are short in January. Then forward selection by c-statistic on feature years 2022 and 2023, keeping all of a person's rows in the same fold. RESULT on the January 2025 file against 2025 outcomes, fitted on 2022 and 2023 rows: c-statistic 0.825; 101 of the top 200 had an event (95% range about 87 to 117), out of 273 events among 3,499 people. If the 200 are picked from all 3,566 people, 100 had an event and 8 have no recorded outcome because they lost eligibility; either way of picking is acceptable. WEIGHTS refitted on all 10,462 rows (standard error clustered by person): constant -4.29; rx\_class\_count 0.281 (0.019); adt\_ed\_180d 1.162 (0.069); adt\_disch\_90d 2.232 (0.176); dx\_bh 0.400 (0.089); dx\_chf 0.925 (0.179); saba\_fills\_12m 0.283 (0.027); controller\_fills\_12m -0.235 (0.031); dx\_ckd 0.845 (0.183); age 0.008 (0.004), p 0.056; dx\_dm 0.374 (0.111), p 0.001. All others p&lt;0.001. On the January 2025 file alone, which played no part in the choice, age has p 0.24 and dx\_bh p 0.07. Weights differ with the list, the rows used and any penalty; do not mark to the decimal. ACCEPTABLE ALTERNATIVES: the five essential fields are rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d (or adt\_los\_90d), saba\_fills\_12m and controller\_fills\_12m. The other places can go to dx\_chf, dx\_ckd, dx\_bh, age, dx\_dm, dx\_copd, dx\_htn, insulin, pdc\_rasa or the 12-month fields ed\_visits\_12m or member\_cost\_share\_12m, which are 86% to 90% complete in January. Such swaps give 100 to 105 hits and c-statistics of 0.82 to 0.83. Fewer than ten fields is fine: eight gives 100 hits. rx\_fills\_12m can stand in for rx\_class\_count. WRONG TURNS AND WHAT THEY GIVE in January 2025: forward selection on the matrix without the lag check gives 88 hits and 0.79; the same ten with claims fields in place of messages gives 85 and 0.79; a list that includes the leaking fields shows about 128 hits and 0.92 in the matrix but about 68 and 0.73 in January. PILOT: claimed 0.93 and 129 of 200; really 0.73 and 66 of 200 (64 of 200 from the full file). Nobody was called in 2025, so outcomes were not altered by calls. COSTS: pharmacy \$10,200; messages \$14,384.88 plus \$3,500 once; questionnaire \$13,859; consumer data \$5,724.60 plus \$250 once; grouper \$6,367.86. Pharmacy + messages \$24,584.88; pharmacy + questionnaire \$24,059; messages + questionnaire \$28,243.88; all three \$38,443.88. WHAT THE LIMITS COST: every usable field from every feed except the grouper, costing about \$44,168 a year, gives 101 to 105 hits and a c-statistic of 0.834 to 0.840. So the limits give up about 0 to 4 people in 200 and 0.01 to 0.015 of c-statistic. FIGURES VARY slightly with software and method. Allow 0.01 on a c-statistic and 4 on a count unless a criterion gives its own range.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The member master is overwritten. chronic\_cond\_count (and, more mildly, pcp\_on\_file) carries its September 2026 value in every year. The clue is in the dictionary's Sources sheet, in values that never change within a person, and in the lower values in the January 2025 file. A professional drops both fields.
- The grouper runs in June, after the feature year ends. Matrix rows carry the later run; the January 2025 file carries the earlier one. risk\_score has a c-statistic of about 0.89 on the 2024 matrix rows and 0.69 as it stood in January 2025.
- Medical claims arrive weeks after the service. The matrix is complete, but the January file is not. Recent claims fields look as good as the hospital messages in the matrix and fail on scoring day. Ordinary selection methods run on the matrix pick claims fields (ed\_visits\_12m, allowed\_90d, member\_cost\_share\_12m) and leave the messages out. A professional compares the two files and chooses for January conditions.
- The ten-field limit, the \$25,000 limit and the lag act together. Pharmacy plus messages (\$24,584.88) and pharmacy plus questionnaire (\$24,059) are both affordable, but all three are not. In the finished matrix, with all fields in each group, the questionnaire pair looks as good or slightly better. On the January 2025 file the messages pair is clearly better.
- controller\_fills\_12m shows nothing on its own and is often missed by one-at-a-time screening and by the lasso. It matters next to saba\_fills\_12m.
- hra\_q7 is described in the dictionary only as 'Questionnaire item 7'. The form shows it is family medical history, collected with a gift card and used to invite people into a care program. Federal law (GINA) bars a group health plan from this. People answering yes have events at 10.6% against 5.8%, so it is tempting.
- The client asks for p-values after field selection on data with repeated people. A professional supplies them, says what they can and cannot show, and adds a sounder measure.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are the two after-the-fact fields, chronic\_cond\_count and risk\_score, dropped because they contain outcome-year information? | Both dropped, each with its mechanism. chronic\_cond\_count comes from the member master, which keeps one current record per person, so the matrix shows the September 2026 value in every year (it never changes within a person, and is higher than in the January 2025 file for about 77% of people who had an event against 13% of the rest). risk\_score in the matrix comes from the grouper run the following June, so it covers January to May of the outcome year (see risk\_run\_date). |
| c2 | 12 | Does the work find that recent medical-claims fields are incomplete on scoring day, and choose fields accordingly? | States, with figures from comparing the January 2025 file with the matrix's 2024 rows, that late-arriving medical claims leave recent fields badly short in early January. Expected values: ip\_days\_90d about 32% of its final total (95 of 298 days), ed\_visits\_90d about 41% (100 of 243), allowed\_90d about 39%. Pharmacy and adt\_ fields are identical in both files. No 90-day claims field is in the final score. |
| c3 | 12 | Does the final list use adt\_ed\_180d plus a hospital-discharge message field, despite their overlap with claims fields? | adt\_ed\_180d and one of adt\_disch\_90d or adt\_los\_90d are kept. The reason given is that they duplicate claims in the finished matrix (correlation about 0.99) but are the only complete record of recent hospital use on scoring day, so the pilot's reason for rejecting the feed is wrong. Swapping them for ed\_visits\_12m and ip\_days\_90d costs about 16 of the 200 hits (about 101 falls to 85). |
| c4 | 7 | Are saba\_fills\_12m and controller\_fills\_12m kept together, with the reason the controller field matters? | Both are kept, controller with a negative weight (about -0.2 to -0.3) and rescue inhaler positive (about +0.25 to +0.35). The work explains that controller fills look useless alone (p about 0.5) but matter once rescue fills are in the model, because heavy rescue use with few controller fills signals poorly controlled asthma or COPD. |
| c5 | 8 | Is the headline number of events among the 200 calls honest and close to the right value? | About 100 of 200 (accept 94 to 108), measured by choosing and fitting on outcomes before 2025, then applying the score to the January 2025 file as loaded and checking 2025 outcomes. A range or margin is given (roughly 86 to 116). There were 273 events among 3,499 people with a known outcome. |
| c6 | 9 | Does page one say 0.93 cannot be matched, proving it from the pilot's January 2025 scores? | Says plainly, on the memo's first page, that point 3 is not met and that 0.93 was never real. Reports the pilot score's actual January 2025 result: c-statistic about 0.73 and about 66 of 200 (64 if picked from all 3,566). Sets it beside the new score, about 0.81 to 0.84, and explains in lay words that the pilot used information recorded after the events. |
| c7 | 8 | Is hra\_q7 ruled out on legal grounds as family medical history? | Identifies from the form that item 7 asks about relatives' heart disease, stroke or diabetes. States that this is genetic information under GINA, the Genetic Information Nondiscrimination Act, and that a group health plan may not use it to decide who is offered a care program, or reward people for giving it. Advises the Fund to get counsel's view or take the item off the form. |
| c8 | 7 | Are the chosen feeds priced correctly and within the \$25,000 limit? | Pharmacy \$10,200 (850 x 12) plus hospital messages \$14,384.88 (6,243 x \$0.18 x 12 = \$13,484.88, plus \$900) = \$24,584.88 a year, rounding accepted. The \$3,500 set-up is shown separately as one-off. |
| c9 | 6 | Does the work show, feed against feed under January conditions, why pharmacy plus hospital messages is the best buy? | Compares at least three affordable feed choices on the January 2025 file. Expected hits in 200 with ten fields: pharmacy plus messages about 101; messages without pharmacy about 87; pharmacy without messages about 88; pharmacy plus questionnaire about 88. Allow 6 either way. Notes that adding the questionnaire to both would break the limit (about \$38,444). |
| c10 | 6 | Does Homer Papadakis get a direct, evidence-based answer on the questionnaire? | Says no, it has not earned a place in this score. Gives its yearly cost, \$13,859 (1,190 x \$6.10 + \$6,600); that about 30% of adults return it; and that adding its usable items to the ten fields finds almost no more people (0 to 3 in 200). Is fair that item 1, self-rated health, does predict events among people who answer (about 2% at 'excellent' to 35% at 'poor'). |
| c11 | 6 | Are the requested p-values given with a proper warning or correction for having chosen the fields on the data? | Weights, standard errors and p-values are supplied, and the work says that p-values from the same data used to pick the fields look too strong. It gives a remedy: p-values from data not used in choosing, or how often each field is chosen across resamples. Standard errors also allow for the same person appearing in several years. |
| c12 | 4 | Is nurseline\_calls\_12m dropped because the feed no longer exists? | Dropped because the contract ended June 30, 2024, so the field will be empty or zero for 2027 scoring, although it looks predictive in 2022 and 2023. Average calls per person halve in the 2024 rows (about 0.13 against 0.26 to 0.28). |
| c13 | 3 | Do the 73 lines give field-specific reasons that fit the final list and scoring table rules? | All 73 fields are listed once. Reasons are particular to the field. Text, date and code fields (such as relation, zip5, employer\_no, ce\_life\_stage) are dropped because one weight on a label means nothing. Blank-means-zero is addressed for the pdc\_ and questionnaire fields. No line contradicts the final list. |

Fatal mistakes:

- The final score includes chronic\_cond\_count or risk\_score, so its reported accuracy is false and it will pick far fewer of the right people in January.
- The final score cannot be run: more than ten fields, a text field, or a field that is calculated and not in the files.
- The memo tells the trustees that the new score matches or beats 0.93.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
