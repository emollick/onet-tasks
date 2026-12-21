# Write a reusable survey weighting function

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21838

> **O\*NET task:** Write new functions or applications in programming languages to conduct analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python function that weights any general population survey to the firm's standard, check it against last year's weights, and use it to weight the 2026 county survey. |
|:---|:---|
| Employer (invented) | Nolana Opinion Research, McAllen, TX |
| To hand over | Python weighting module, run and check scripts, weighted CSV data file, and Excel weighting summary |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara Mendez <bmendez@nolanaresearch.com>  
> **To:** Hannah Schultz <hschultz@nolanaresearch.com>  
> **Cc:** Frank Jacobs, Kyle Fowler  
> **Date:** Wednesday, September 9, 2026, 9:12 AM  
> **Subject:** A weighting function, and the 2026 county survey
>
> Hi Hannah,
>
> Thank you for the lovely job on the hospital tables. The client called just to say so.
>
> The next one will save us all some grief. Frank has weighted every general population study by hand in Excel, about two days each time, and we have three more coming this fall. Please write it as a Python function that any of us can use on any of these studies, following Hiroshi's standard (WS-03). Other studies will have different raking variables, and more or fewer of them, so please keep anything specific to the county survey out of the function itself.
>
> Then use it to weight the 2026 Hidalgo County Community Survey, which came out of the field last month.
>
> Frank's 2025 weights are in the 2025 data file. Run on that year's data, your function should come within 0.01 of his wt_final on every case. Please set that check up so we can rerun it whenever the code changes.
>
> Could you send me:
>
> - the weighting module (.py)
> - the script that runs the 2026 survey, and the 2025 check (.py)
> - the 2026 data file with wt_final added (.csv)
> - the 2026 weighting summary (.xlsx), laid out like Frank's from 2025 and written by the code
>
> Kyle will run the Edinburg school district study himself in October. He can call a function and edit a script, but he isn't a programmer, so please put a short how-to at the top of the module and make the error messages plain. Our shared machine has Python 3.11 with pandas, numpy and openpyxl, so please stick to those.
>
> Tuesday the 15th would be perfect, since Laura starts the client's tables on Wednesday.
>
> Thank you, as always!
>
> Barbara
>
> Attached: WS-03_weighting_standard.docx, hccs_2026_data.csv, hccs_2025_data_weighted.csv, hccs_targets_and_sample.xlsx, hccs_codebook.xlsx, hccs_2025_weighting_summary.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WS-03\_weighting\_standard.docx](inputs/WS-03_weighting_standard.docx) · Word document, 39 KB
- [hccs\_2025\_data\_weighted.csv](inputs/hccs_2025_data_weighted.csv) · CSV table, 49 KB
- [hccs\_2025\_weighting\_summary.xlsx](inputs/hccs_2025_weighting_summary.xlsx) · Excel workbook, 9 KB
- [hccs\_2026\_data.csv](inputs/hccs_2026_data.csv) · CSV table, 54 KB
- [hccs\_codebook.xlsx](inputs/hccs_codebook.xlsx) · Excel workbook, 10 KB
- [hccs\_targets\_and\_sample.xlsx](inputs/hccs_targets_and_sample.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hccs\_2025\_check.py](output/hccs_2025_check.py) · Python code, 4 KB
- [hccs\_2026\_data\_weighted.csv](output/hccs_2026_data_weighted.csv) · CSV table, 59 KB
- [hccs\_2026\_weighting.py](output/hccs_2026_weighting.py) · Python code, 5 KB
- [hccs\_2026\_weighting\_summary.xlsx](output/hccs_2026_weighting_summary.xlsx) · Excel workbook, 10 KB
- [weighting.py](output/weighting.py) · Python code, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Barbara,
>
> The weighting function is written and the 2026 survey is weighted, so Laura can start her tables from the data file. On the 2025 data, the function matches Frank's `wt_final` to all four decimals on all 662 completes. The check also compares every figure in his 2025 summary, and those match too.
>
> **2026 results**
>
> | | |
> |---|---|
> | Completes weighted | 786 (27 partials left blank) |
> | Range of weights | 0.200 to 5.004 |
> | Design effect | 1.78 |
> | Effective sample size | 441 |
> | Margin of error | 4.7 points |
>
> - **Categories combined:** only men 18–29, with 27 completes, went in with men 30–44. Women 18–29 had 51, so they stand alone this year; in 2025 they were combined.
> - **Largest headline change:** going without medical care because of cost rises from 24.9% to 29.3% once weighted.
> - **Comparing with 2025:** owning or renting is a new raking variable this year. I ran 2026 without it, and no headline moved by more than 0.4 points.
>
> **Before you file the summary**
> - "Weighted by" is blank. Put the name in `WEIGHTED_BY` near the top of the 2026 script and run it again.
> - "Date weighted" comes from the computer's clock, so it currently reads December 11, 2026. Running the script again will update it.
> - I assumed the client is the same as in 2025. The field dates, July 13 to August 23, are the first and last interview dates in the data.
>
> **Running it**
> - **First step:** please run `hccs_2025_check.py` once on the shared machine; it should end with PASSED. I confirmed the code is valid for Python 3.11, but could only run it on a newer version.
> - **Where files go:** keep the three scripts together, with the input files in the same folder.
> - **What the check misses:** 2025 had no held-back addresses and no owner/renter question. For those I compared the 2026 weights with a separate calculation, and they agreed.
>
> **For Kyle:** the how-to is at the top of `weighting.py`. He copies `hccs_2026_weighting.py` and edits the settings, codes, raking variables and column names. His targets, sample and codebook sheets need the same headings as the county's. If something is wrong, the script stops and says what to fix.
>
> I added one stop that isn't in WS-03: if the completes or partials in the data don't match the field counts in the sample sheet, it won't run.
>
> Files are in output/:
> - weighting.py
> - hccs_2026_weighting.py
> - hccs_2025_check.py
> - hccs_2026_data_weighted.csv
> - hccs_2026_weighting_summary.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 2 minutes | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The weights are sound: the code reproduces last year's hand-made weights and summary exactly, and rerunning it gives the same 2026 weights. Only the analyst's name is missing from the summary. The slips in the instructions can stay.
  - Put the analyst's name in the script's "Weighted by" setting and run it again, so the 2026 summary names who did the weighting, as last year's does. (2 minutes)
- **2 minutes** (counts). The weights follow the house standard, the 2025 check matches Frank's figures, and rerunning the script reproduces the 2026 data file exactly. Only the analyst's name is missing from the summary; the small how-to inaccuracies can stay.
  - Fill in the name of the person who did the weighting, which is blank in the 2026 summary, by adding it to the script's settings and running it again. (2 minutes)
- **2 minutes**. The weights follow the company standard, and the code matches Frank's 2025 weights on every case when rerun. The 2026 figures are ready to use; only the analyst's name is missing from the summary.
  - Put the analyst's name in the blank "Weighted by" line of the 2026 summary, and in the matching setting in the script. (2 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Weighted by" line in the delivered 2026 summary is blank. Frank's 2025 summary, which it was meant to match, names the analyst there. The name needs filling in before the workbook is filed; no figure is affected. *(missing)*
2. The how-to says a STOPPED run leaves no new weights. If the summary is open in Excel, the run stops after writing a new weighted data file. The on-screen message does say not to use the files and to run again. *(fact or figure)*
3. The how-to says the run prints how many people had a blank answer on a weighting question. It prints only one "Not answered" total, mixing blanks with refusals. The 2026 weights are unaffected. *(fact or figure)*

The verdict: The weights are right: an independent recalculation matches every 2026 case, and the 2025 check reproduces Frank's weights. The function is reusable and its error messages are plain. Only small slips remain: a blank \"Weighted by\" line and two inaccurate sentences in the how-to.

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
| What it does best | It reproduces Frank's 2025 weights on every case and checks his whole summary workbook too, so the 2026 weights can be trusted. | It reproduces Frank's 2025 weights on every case and his whole summary workbook, using a function with nothing county-specific inside it. | It reproduces Frank's 2025 weights and summary exactly, and weights 2026 correctly, with a rerunnable check that proves it. |
| What holds it back | The "Weighted by" line is blank in the delivered summary, and two how-to statements do not quite match what the script does. | The "Weighted by" line in the delivered summary is blank, and two how-to statements do not quite match what the code does. | The delivered 2026 summary leaves "Weighted by" blank, and two lines in the how-to slightly misdescribe what the run does. |
| Why this grade | Everything requested is there and runs. The 2025 check matches Frank's weights, the function works for other studies, and error messages tell a non-programmer what to fix. The remaining slips take a minute to correct. | I ran both scripts. The 2025 check passes exactly and the 2026 file reproduces. It follows the firm's standard, including the held-back addresses, and stops with plain messages a non-programmer can act on. Only trivial slips remain. | I ran it: last year's weights match on every person, and the new survey follows the firm's standard. The tool is reusable, with plain error messages a non-programmer can act on. Only a blank name needs filling in. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran both scripts: the 2025 check matches Frank's weights and summary, and the 2026 weights reproduce exactly and follow the standard. The how-to slips change no results, and the blank name is flagged and trivial.
- **Nothing** (counts). The 2025 check passes exactly, and a separate recalculation reproduced the 2026 weights. The summary matches last year's layout and the instructions are clear. The wording slips change no result, and the blank name is openly flagged.
- **Nothing**. The 2026 weights match my separate calculation, and the 2025 check passes on Python 3.11. The summary follows Frank's layout. The how-to slips change no results, and the message already flags the blank name.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The how-to says the run prints how many people had a blank answer on a weighting question. It prints one "Not answered" total that mixes blanks with refusals, so blanks from a faulty export would not stand out. *(wording)*
2. The how-to says that after a STOPPED message any output files are from an earlier run. If the summary is open in Excel, the new data file has already been written beside the old summary. The on-screen message does say to rerun. *(wording)*

The verdict: The weighting is correct and ready to use: it reproduces the 2025 weights, follows the standard for 2026, and stops with plain messages when data are wrong. Only two sentences in the how-to are slightly inaccurate, and neither affects the results.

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
| What it does best | It reproduces Frank's 2025 weights and every summary figure exactly, in a rerunnable check, using a function free of county-specific details. | It matches last year's hand-made weights exactly on all 662 cases, and the 2026 weights rerun identically and follow the written standard. | The function reproduces Frank's 2025 weights on all 662 completes, and the rerunnable check also compares every cell of his summary workbook. |
| What holds it back | The how-to slightly misdescribes two on-screen behaviours, and the module is long for a non-programmer to open. | The module is long for non-programmers, and the run lumps blank answers with refusals, so a faulty export could pass unnoticed. | The how-to slightly misdescribes two things: blank answers are counted together with refusals, and a stopped run can leave a new data file. |
| Why this grade | I ran it: the 2025 check passes with no differences and the 2026 file reproduces exactly. It follows the house standard, explains errors plainly and flags what needs attention. Only trivial wording slips remain. | Everything asked for is there and runs. It reproduces last year's weights, handles the held-back addresses and new owner/renter question correctly, and gives plain instructions and error messages. The only slips are small wording points. | I reran it: the 2025 check passed and the 2026 file came out identical. It follows the written standard closely, stops with plain messages a non-programmer can act on, and its only flaws are small wording slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate WS-03 calculation of the 2026 weights: largest difference from the delivered wt\_final is 0.00005 (rounding only); 5 cases above 5.0 and 38 below 0.2 after the first rake, 6 trimming rounds, design effect 1.784, all agree
- Ran hccs\_2025\_check.py on Python 3.13, and on Python 3.11 with pandas 1.5.3 and numpy 1.26: PASSED both times, largest difference 0.0000 on 662 completes, 254 summary cells compared
- Re-ran the 2026 script on both versions: the data file is byte-identical to the one delivered
- Compared the delivered CSV with the input: 813 records, same order, nothing changed except wt\_final added last; all 27 partials blank; mean 1.000001
- Recalculated all five headline items (n, unweighted and weighted): all match the summary workbook
- Re-ran 2026 without Tenure: the largest headline movement is 0.37 points, so the message's 0.4 claim holds
- Checked base weights (addresses released, adults capped at 4, refused set to 2), the Not answered targets, sex = 3 handling, the age\_grp fallback and the combining of Men 18-29 (27): all follow WS-03
- Compared the summary's layout, number formats and column widths with Frank's 2025 workbook, and looked at the page images: they match
- Tried future-study cases: one raking variable, no tenure, changed limits, unknown code, unknown stratum, age 17, adults 0, no renters, trimming that will not settle: each gave correct weights or a plain stop message
- Simulated the summary workbook being open in Excel: the script says STOPPED, but a new weighted data file has already been written
- Blanked two educ values: the run printed only the combined Not answered count, with no count of blanks

Inspector 2:

- Wrote a separate WS-03 weighting of the 2026 data: all 786 wt\_final values agree to within 0.00005 (rounding only)
- Recomputed 5 cases above 5.0 and 38 below 0.2 after the first rake, 6 trimming rounds, range 0.200 to 5.004, design effect 1.784, effective n 440.5, margin of error 4.67: all match
- Recomputed all five 2026 headline items, with bases, unweighted and weighted percentages: all match
- Re-ran 2026 without tenure: largest headline move 0.37 points, so the message's 'no more than 0.4' is true
- Ran hccs\_2025\_check.py on Python 3.13 and 3.11: PASSED, largest difference 0.0000 on 662 completes, 254 summary cells compared
- Ran hccs\_2026\_weighting.py on Python 3.13 and 3.11: it finishes, and the 3.13 output CSV is identical to the one handed in
- Compared the delivered CSV with the original: record order and all original columns unchanged, wt\_final last, 27 partials blank
- Checked base weights use addresses released (810 and 1,350 in strata B and C), adults capped at 4, 16 refusals set to 2: correct
- Checked category recodes, 'Not answered' handling and the single combination (Men 18-29, 27 completes) against the codebook, targets and WS-03: correct
- Checked field dates against first and last ivw\_date in the data: July 13 to August 23, 2026 is right, and 2025 follows the same convention
- Fed the function bad codes, age 17, adults 0, duplicate IDs, unknown stratum, misspelled names, small categories and limits that cannot settle: each stopped with a plain message
- Ran the function with one raking variable, with a different variable (mode) and with changed limits: it worked
- Compared the 2026 workbook with Frank's 2025 workbook for sheets, labels, column widths, number formats and freeze panes, and viewed all page images: layout matches and is readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2025 check: the function run on the 2025 file (four raking variables, 662 completes) reproduces wt\_final within 0.01 on every case. A straightforward implementation differs only by rounding, about 0.00005; changing the raking order or stopping rule within the standard moves a weight by at most about 0.006. Design effect 1.90, effective n 349, margin 5.2 points.
   - The work **agrees**
2. 2026 cases weighted: 786 completes of 813 records. The 27 partials (disp 120) stay in the file with wt\_final blank. 16 completes with adults\_hh = 99 get 2 adults; counts of 5 or more (27 completes) are capped at 4.
   - The work **agrees**
3. 2026 base weights use addresses released, so strata B and C divide by 810 and 1,350 rather than the 900 and 1,500 sampled: A 55,640/1,000, B 45,790/810, C 84,730/1,350, D 46,050/900, E 54,420/1,300, each times adults in household.
   - The work **agrees**
4. 2026 small categories: only Men 18-29 (27 completes) is under 30. It is combined with Men 30-44, giving 79 completes and an adjusted target of 25.0%. In 2025 both Men 18-29 (15) and Women 18-29 (24) were combined.
   - The work **agrees**
5. 2026 Not answered categories keep their base-weighted share as the target: sex by age 36 cases, 3.9%; education 21 cases, 2.7%; Hispanic origin 15 cases, 2.0%; tenure 21 cases, 3.0%. Published targets are scaled down to fit, for example less than high school 29.9%, Hispanic 88.9%, owner 66.7%.
   - The work **agrees**
6. 2026 trimming: after the first rake 5 cases are above 5.0 and 38 below 0.2 (largest about 8.16, smallest about 0.13). After repeated trimming and raking the final weights run from about 0.200 to 5.00 with a mean of 1.000, and every margin meets its target.
   - The work **agrees**
7. 2026 precision: design effect 1.78, effective sample size about 441, margin of error 4.7 points at 95% for a percentage of 50.
   - The work **agrees**
8. 2026 headline items, unweighted to weighted: Q1 excellent or good 56.6% to 54.6% (n 777); Q2 right direction 44.9% to 42.1% (n 775; 42.15 before rounding); Q5 major flooding problem 35.3% to 35.1% (n 776); Q8 went without care because of cost 24.9% to 29.3% (n 776); Q11 internet unreliable or none 30.4% to 27.1% (n 776).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
