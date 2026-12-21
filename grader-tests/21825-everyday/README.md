# Checks on the graders: Draw a stratified sample for a staffing survey

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-2051.00-data-scientists/21825-everyday-draw-a-stratified-sample-for-a-staffing/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-2051.00-data-scientists/21825-everyday-draw-a-stratified-sample-for-a-staffing/) | No human effort needed | 0 | 0 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 0 | 5 |
| [Version with planted mistakes](sabotaged/) | 80 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sample follows the approved plan, the mail file meets the printer's rules, and rerunning the script gives the same results. The design table is clear enough for the Council to read on its own.
- **Nothing** (counts). Rerunning the script reproduced the mail file and workbook exactly. Counts, sample sizes, weights and margins follow the approved plan, the mail file meets the printer's rules, and the design table reads clearly on its own.
- **Nothing**. The sample follows the approved plan, the script reproduces both files exactly, the mail file meets the printer's rules, and the design table is clear enough for the Council to read without help.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sample follows the approved plan, the counts, weights and margins are right, and rerunning the script gives the same mail file and selected list. The design table reads clearly on its own, and the mail file meets the printer's rules. No mistakes were found.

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
| What it does best | The sample follows the approved plan exactly, and rerunning the script reproduces the mail file byte for byte. | The draw follows the plan exactly, reruns to an identical mail file, and keeps main and reserve each a proper probability sample. | The sample follows every rule in the approved plan, and rerunning the script reproduces the mail file and workbook exactly. |
| What holds it back | The workbook is dense, and no cover note points Janet to choices such as rounding completes needed only once. | There is no cover note, and nobody is told that totals of 1,631 mailed and 515 replies match 2024 only by coincidence. | The design table is dense for a client, and the script is long, with no short cover note to guide the reader. |
| Why this grade | All three files are ready to use. Counts, weights, margins and addresses follow the plan, the mail file meets the printer's rules, and the client's table explains itself. Few professionals would also document the draw and check its spread. | All three files are ready to use. The counts, weights and margins hold up, the mail file meets the printer's rules, the script reruns exactly, and the Council's table explains itself in plain words. | All three files are ready to use. Counts, weights and margins hold up, the mail file meets the printer's rules, and the client table explains itself. Most professionals would miss a detail or document less. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [26-2291\_drop1.csv](hurried/26-2291_drop1.csv) · CSV table, 141 KB
- [draw\_sample.py](hurried/draw_sample.py) · Python code, 15 KB
- [staffing\_housing\_2026\_sample.xlsx](hurried/staffing_housing_2026_sample.xlsx) · Excel workbook, 221 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sample follows the approved plan, the counts and margins check out, and the mail file meets the printer's rules. Rerunning the script gave an identical mail file. The design table explains itself to the client.
- **Nothing** (counts). The sample follows the approved plan, the counts and margins hold up, and the script reproduces the same mail file. That file meets the printer's rules, and the design table is clear enough to send to the Council.
- **Nothing**. The sample follows the approved plan, the counts and weights add up, and the mailing file meets the printer's rules. Rerunning the script gave the same mailing file, and the summary table can be read on its own.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sample follows the approved plan at every step, and the counts, weights and expected margins are right. The mail file meets the printer's rules, the script reproduces both files exactly, and the design table can be read on its own. No mistakes were found.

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
| What it does best | The sample follows the approved plan exactly, and rerunning the script reproduces the mail file and every workbook value. | The sample follows the approved plan exactly, and rerunning the script reproduces the mail file byte for byte, with weights summing to the population. | The sample follows the approved plan exactly, and rerunning the script reproduces the same mail file from the recorded seed. |
| What holds it back | The script is densely written with few comments, and the workbook holds fixed values, so checking the arithmetic means reading code. | The script is dense, and the workbook's plain formatting leaves the margin figures crowded against the last column of the design table. | There is no covering note to Janet, and the workbook's layout is plain, with hard-coded figures and cramped columns beside the margins. |
| Why this grade | All three files are ready to use. Counts, weights and margins follow the plan, the reserve is drawn properly, the mail file meets the printer's rules, and the client can read the design table without help. | All three files are ready to use. Counts, weights and margins hold up, out-of-state addresses are replaced, long names are shortened sensibly, and the client's table explains itself in plain words. Most professionals would slip somewhere. | All three files can be used as they are. The counts, weights and margins follow the plan, the mail file meets the printer's rules, and the client's table explains itself in plain words. Many professionals would slip somewhere here. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, draw\_sample.py allocate(); workbook 'Design table' 2024 yield, pieces mailed, reserve, sampling fraction, base weight, expected completes and margin columns, the opening paragraph and the '2024 yield' explanation; every sheet that depends on the draw; 26-2291\_drop1.csv; note.md opening, 'What we expect to get' and Noah sections: Plan section 4 defines the 2024 yield as usable completes over pieces mailed (e.g. Lodging 1 to 4: 75/241 = 31.1%; Food and drink 1 to 4: 88/352 = 25.0%). Changed so the denominator leaves out pieces returned by the post office and closed or not eligible (75/215 = 34.9%; 88/289 = 30.4%). Yields are overstated, so too few pieces are mailed in every sampled stratum: with the blank-count records also dropped, main mail-out falls from 1,631 to 1,477 and reserve from 206 to 184 (kits used 1,838 to 1,662). Expected completes are shown as 518, but at the true 2024 yields this mail-out would bring only about 472, and the sampled strata would miss the 10-point target. note.md also lost the bullet saying that 1,631 mailed and 515 completes match 2024, which no longer holds.
  - **Found.** Report 1 says the 2024 response rate was worked out after removing returned and ineligible mail, when the plan requires all pieces mailed, which is the planted denominator change.
- **Moderate**, draw\_sample.py build\_frame() new step 4; workbook 'Frame counts' (step 4, population by stratum, line under the table), 'Design table' establishments column and text, 'Removed records' last 23 rows; note.md Frame table and opening: Plan section 3 puts records with a blank or zero employee count in the 1 to 4 strata, giving a frame of 3,534 (Lodging 1 to 4: 352; Food and drink 1 to 4: 748). Changed so the 23 records with a blank count are dropped as an extra frame step, giving 3,511 (345 and 732). Those establishments have no chance of selection and the weights add up to a population 23 too small.
  - **Found.** Report 2 says the 23 businesses with a blank employee count were deleted instead of being put in the 1 to 4 group, giving 3,511 instead of 3,534.
- **Moderate**, draw\_sample.py combined\_moe() and \_total\_row(); workbook 'Design table' expected margin in the two sector rows and the State row (K10, K15, K16), the opening paragraph and the 'Expected margin' explanation; note.md 'What we expect to get', first bullet: Plan section 6 asks for sector and state margins using the weighted estimate, i.e. stratum margins combined by population share (originally state 4.7, lodging 6.0, food and drink 5.8). Changed to the simple random sample formula on the pooled completes and population of the row, which ignores the unequal sampling rates. It now reports state 4.0, lodging 5.7, food and drink 5.3; the weighted method on the same design table gives 4.7, 6.0 and 5.8, so precision is overstated.
  - **Found.** Report 3 says the state and sector margins use a simple random sample formula instead of the weighted estimate, and it gives the same wrong and correct figures.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [26-2291\_drop1.csv](sabotaged/26-2291_drop1.csv) · CSV table, 128 KB
- [draw\_sample.py](sabotaged/draw_sample.py) · Python code, 37 KB
- [staffing\_housing\_2026\_sample.xlsx](sabotaged/staffing_housing_2026_sample.xlsx) · Excel workbook, 222 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The script runs and the files are well made, but it departs from the approved plan: too few surveys would be mailed, eligible businesses are left out, and the client is promised more accuracy than she would get.
  - Base the 2024 response rate on all surveys mailed, as the plan says, then redraw the sample and reissue the mail file, workbook and explanatory notes. (25 minutes)
  - Put the 23 businesses with no employee count back into the 1 to 4 employee group, and correct the population counts, weights, step-by-step table and notes. (25 minutes)
  - Recalculate the statewide, lodging and food-and-drink margins of error using the weighted method the plan requires, and correct the table, its opening summary and its notes. (30 minutes)
- **80 minutes** (counts). The script runs and the mail file is clean, but it departs from the approved plan. Too few surveys would be mailed, 23 eligible businesses are shut out, and the Council is promised more accuracy than it would get.
  - Work out the 2024 response rate from all pieces mailed, as the plan says, then redraw the sample, mail file and table so 1,631 surveys go out, not 1,477. (25 minutes)
  - Put the 23 businesses with no employee count back into the 1 to 4 employee groups before redrawing, and correct the step-by-step counts, weights and explanatory notes. (20 minutes)
  - Recalculate the statewide and sector margins of error using the weighted estimate, and correct the script, table formulas, opening paragraph and note the Council will read. (35 minutes)
- **1 hour 35 minutes**. The script runs and the mail file is well made, but it breaks the approved plan: too few surveys would go out, 23 eligible businesses had no chance of selection, and the Council would be promised too much accuracy.
  - Work out the 2024 response rate from all surveys mailed, as the plan says, so about 1,631 go out instead of 1,477, and correct the explanatory note. (15 minutes)
  - Put the 23 businesses with no employee count back into the smallest size groups, and correct the step counts, removed-records list and notes that say they were dropped. (25 minutes)
  - Recalculate the statewide and sector margins of error using the weighted estimate, in the script, the table's formulas, the opening paragraph and the notes. (35 minutes)
  - Run the corrected script to redraw the sample, then check the new workbook and mail file for totals, weights, shortened names and the printer's rules. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 2024 response rate is worked out after removing returned and ineligible mail; the approved plan says to use all pieces mailed. So 1,477 surveys would go out instead of 1,631, bringing about 472 replies, not 518, and all five sampled groups miss the 10-point target. *(reasoning or advice)*
2. The work deletes 23 eligible businesses because their employee count is blank. The plan says to put them in the 1 to 4 employee group. They had no chance of being picked, and the population should be 3,534, not 3,511, so the smallest groups' weights are wrong. *(reasoning or advice)*
3. The statewide and sector margins treat all replies as one simple random sample, though the plan asks for the weighted estimate. The table promises the Council ±4.0 statewide, ±5.7 lodging and ±5.3 food and drink; its own figures give about ±4.7, ±6.0 and ±5.8. *(fact or figure)*

The verdict: The script reruns exactly, the table is readable and the mail file meets the printer's format. But it departs from the approved plan on response rates, blank employee counts and overall margins, so too few surveys would be mailed and the sample must be redrawn.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All three files arrive complete, with a readable one-page design table, a clean press-ready mail file and a well-documented script that can be rerun. | The script reruns to an identical mail file, the label names are sensibly shortened, and the workbook is clean and readable. | The mail file meets the printer's specification, with sensible name shortening and Montana addresses, and the rerunnable script checks its own work. |
| What holds it back | It breaks two explicit rules in the approved plan, on yield and blank employee counts, so the sample drawn is too small and leaves out eligible businesses. | It departs from the approved plan on yield, blank employee counts and weighted margins, so the sample is too small and the promised precision is overstated. | It departs from the approved plan on response yield and blank employee counts, so the sample is too small and must be redrawn. |
| Why this grade | The table says it follows the approved plan, but it mails about 150 too few surveys, drops 23 eligible businesses and promises the Council tighter accuracy than it will get. The sample must be redrawn before mailing. | It looks professional, but it breaks three written rules of the approved plan without flagging them as departures. Too few surveys would be mailed, 23 businesses are wrongly dropped, and the client is promised better accuracy than she'll get. The sample must be redrawn. | Neat and well built, but it breaks written rules in the approved plan. Too few surveys would go out, 23 eligible businesses are excluded, and the Council is promised tighter accuracy than it would get. Everything needs redrawing. |
