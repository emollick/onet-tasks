# Write the long-term stability evaluation program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 20193

> **O\*NET task:** Develop software applications or programming for statistical modeling and graphic analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable R or Python program that models drug stability data, estimates shelf life, and draws the figures, then run it on the November and check-case files. |
|:---|:---|
| Employer (invented) | Oriskany Pharmaceuticals, Inc., Utica, NY |
| To hand over | R or Python program, with results workbooks and figure PDFs for the November and check-case runs |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Service request SR-26-11847**  
> **Queue:** QA Statistics  
> **Requested by:** Sharon Rose, Manager, Stability Program  
> **Opened:** Tuesday, November 17, 2026  
> **Needed by:** Wednesday, November 25, 2026
>
> **Subject:** Program for the long-term stability evaluation, plus the November run
>
> We evaluate long-term stability data one test at a time in an old spreadsheet. It takes Kyle most of a week every quarter, and it doesn't follow Rev 3 of the work instruction. Please write a program that replaces it.
>
> The program should read the LIMS export and the product table, do the evaluation in WI-QA-0417 Rev 3, and write the results workbook and the figures described in section 5.
>
> - R or Python, either one. Both are on the stats server, which has no internet access, so please stick to the common packages.
> - Kyle Jimenez will run it from the command line each quarter with a new export and a new product table. Products, batches and tests change, so they need to come from the files. He isn't a programmer, so put instructions for running it in the comments at the top.
> - Latoya Okafor will review the code before we use it. She will rerun the check case in Appendix A.
>
> Please attach to this ticket:
>
> 1. The program (.R or .py)
> 2. Results workbook (.xlsx) and figures (.pdf) from the November 16 export
> 3. Results workbook and figures from the check case
>
> The November figures go straight into the annual product review binder. In your reply, list any product whose labeled expiry is not supported, with the numbers, because I have to open a quality event for it.
>
> Attached:
>
> - WI-QA-0417_rev3.pdf
> - lims_stability_export_20261116.csv
> - product_table_rev12.xlsx
> - check_case_export.csv
> - check_case_products.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WI-QA-0417\_rev3.pdf](inputs/WI-QA-0417_rev3.pdf) · PDF, 12 KB
- [check\_case\_export.csv](inputs/check_case_export.csv) · CSV table, 10 KB
- [check\_case\_products.xlsx](inputs/check_case_products.xlsx) · Excel workbook, 6 KB
- [lims\_stability\_export\_20261116.csv](inputs/lims_stability_export_20261116.csv) · CSV table, 184 KB
- [product\_table\_rev12.xlsx](inputs/product_table_rev12.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [check\_case/check\_case\_export\_figures.pdf](output/check_case/check_case_export_figures.pdf) · PDF, 53 KB
- [check\_case/check\_case\_export\_results.xlsx](output/check_case/check_case_export_results.xlsx) · Excel workbook, 8 KB
- [november\_2026/lims\_stability\_export\_20261116\_figures.pdf](output/november_2026/lims_stability_export_20261116_figures.pdf) · PDF, 173 KB
- [november\_2026/lims\_stability\_export\_20261116\_results.xlsx](output/november_2026/lims_stability_export_20261116_results.xlsx) · Excel workbook, 15 KB
- [stability\_eval.py](output/stability_eval.py) · Python code, 37 KB

check\_case/check\_case\_export\_figures.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="check_case/check_case_export_figures.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="check_case/check_case_export_figures.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="check_case/check_case_export_figures.pdf, page 3" width="420"></a>

november\_2026/lims\_stability\_export\_20261116\_figures.pdf (the first 3 of 20 pages):

<a href="preview/4.webp"><img src="preview/4.webp" alt="november_2026/lims_stability_export_20261116_figures.pdf, page 1" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="november_2026/lims_stability_export_20261116_figures.pdf, page 2" width="420"></a> <a href="preview/6.webp"><img src="preview/6.webp" alt="november_2026/lims_stability_export_20261116_figures.pdf, page 3" width="420"></a>

Covering note. The graders had it too.

> Sharon,
>
> The program and both sets of results are attached. **One labeled expiry is not supported: LEV050-B1000, Levothyroxine 50 mcg, 1000 ct bottle, on assay.**
>
> | For the quality event | LEV050-B1000, assay |
> |---|---|
> | Labeled expiry | 24 months |
> | Estimated / supported shelf life | 22.3 / **22 months** |
> | Limiting batch | L23241B |
> | Model | 2 (p slopes 0.8699, p intercepts &lt;0.0001) |
> | L23241B at 24 months | fitted mean 94.96%, one-sided 95% lower limit 94.61%, specification 95.0% |
> | The other five batches | 25.2 to 28.5 months each |
>
> **L23241B also has approved results below specification at 24 months.** They are 94.6 and 94.8% (sample S25-262095, pulled 19-SEP-2025, approved 17-OCT-2025). The export doesn't show whether an out-of-specification investigation was opened, so please check. These are the only approved long-term results outside specification for the tests evaluated.
>
> **Other results**
> - The other 18 evaluated product-tests support their labeled expiry.
> - **Metformin total impurities** was not evaluated under 2.8, because 35 of 48 observations are below the LOQ. The highest result is 0.07% against a limit of 0.5%.
> - **Guaifenesin assay** is supported with the least room: 27 months against 24. That comes from batch G26058, which has only three time points (0, 3 and 6 months). The next-shortest batch is 47.6 months.
> - **Lisinopril unit-dose** is supported at 24 months, but from one batch with 12 months of data.
>
> **Before the figures go in the binder**
> - These results were not final on November 16 and are not used:
>   - Lisinopril 90 ct, K23266, month 36
>   - Metformin, M26027, month 9
>   - Hydrocortisone, H24286, month 24
>   - Hydrocortisone, H25284, month 12
> - The footers show a run date of 11-DEC-2026, which is after your due date.
>
> **For Latoya**
> - The check case agrees with Tables A1 and A2 to every decimal shown. The F values in Table A1 print on the screen, because section 5.1 doesn't list them as workbook columns.
> - I also recalculated both data sets with a separate statistics package, and the results matched.
> - I tested it in Python 3.13 here, not on your stats server. Her rerun there will confirm it works with the server's versions.
>
> **Please confirm one rule with Timothy Collins.** The WI doesn't say which batch is limiting when every batch is >60. I show the one closest to the specification limit at month 60. This affects four rows (all three Lisinopril 90 ct tests and Hydrocortisone assay), but no supported or not-supported result. My smaller assumptions are listed at the top of the program.
>
> Kyle's instructions are also at the top of the program. It stops with a plain message if an input file has a problem.
>
> Files are in output/:
> - stability_eval.py
> - november_2026/lims_stability_export_20261116_results.xlsx
> - november_2026/lims_stability_export_20261116_figures.pdf
> - check_case/check_case_export_results.xlsx
> - check_case/check_case_export_figures.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, matches the official check case, and reproduces the November workbook exactly. Figures are complete and readable in black and white. The one unsupported product, the 1000-count levothyroxine bottle, is clearly flagged with its numbers.
- **Nothing** (counts). The program runs, matches every figure in the official check case, and follows the work instruction. The November charts are ready for the binder, and the one unsupported product, levothyroxine 1000-count, is clearly flagged.
- **Nothing**. The program runs, matches the official check case and reproduces the delivered workbooks. The charts are complete and readable in black and white, and the one product failing its expiry date is clearly flagged with its numbers.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs, matches the official check case, and its November results hold up when recalculated independently. It correctly flags the one unsupported expiry: levothyroxine 1000-count assay, 22 months against 24 labeled. Figures read clearly in black and white; no mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The program follows the work instruction exactly, reproduces every check-case value, and stops or warns clearly when an input file has a problem. | The program reproduces every check-case figure and applies each rule of the work instruction correctly, with clear warnings when input files have problems. | The program follows the work instruction exactly, reproduces the check case to every decimal shown, and makes clear black-and-white figures ready for the binder. |
| What holds it back | No written reply is in the folder naming the unsupported product; the finding appears only in the workbook, its figure and the screen output. | No written reply naming the unsupported product is in the folder; Sharon must take it from the workbook, figure or screen output. | No written reply is in the folder naming the unsupported product, so the requester must find it in the workbook or the program's screen output. |
| Why this grade | I reran the program: it matches the official check case and correctly flags the one failing product, at 22 months against 24 labeled. Figures read well in black and white, and a non-programmer could follow the instructions. | The program runs, matches the official check case and correctly flags the one product failing its 24-month expiry. Instructions suit a non-programmer, and the charts read well in black and white. Only the covering reply is missing. | I reran the program: it matches the official check case and correctly finds one failing product, at 22 months against a 24-month label. Instructions suit a non-programmer, bad inputs are caught, and figures read without color. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, matches the official check case, and correctly identifies the one product whose expiry is not supported. Crowded symbols on one Metformin chart, where no evaluation was required, change nothing anyone would do.
- **Nothing** (counts). I reran the program: it matches the official check case and follows the work instruction. The one unsupported expiry is reported correctly with its numbers. Crowded symbols on one Metformin page hide nothing that matters.
- **Nothing**. The program runs, matches the official check case and reproduces the November results. The one failing product is clearly reported with its numbers. Some crowded symbols on one chart, all far below the limit, change nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Metformin total impurities page, batches sharing the same very low value are drawn on top of each other, so some symbols are nearly hidden. The work instruction wants each batch distinguishable; the symbols needed wider spacing. No conclusion changes. *(layout or craft)*

The verdict: The program follows the work instruction, reproduces the check case, and correctly finds one unsupported expiry: Levothyroxine 1000-count assay, 22 months against 24. The only fault is overlapping batch symbols on the Metformin impurities figure, which changes no result.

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
| What it does best | The program follows every rule in the work instruction, matches the check case exactly, and correctly flags the one unsupported expiry with full numbers. | It applies every rule of the work instruction correctly, reproduces the check case exactly, and flags the one unsupported expiry with the numbers needed. | It follows the work instruction exactly, reproduces the check case, and gives the manager the one unsupported expiry with every number she needs. |
| What holds it back | On the Metformin total impurities page, symbols for batches sharing the same low value overlap, so some are hard to tell apart. | On the Metformin impurities page, symbols for batches sharing the same low value overlap and are hard to tell apart. | On crowded figure pages, especially Metformin impurities, batch symbols overlap and are hard to tell apart in black and white. |
| Why this grade | I reran the program: it reproduced the required check results and the November findings. The reply gives what the quality event needs, flags failing results and thin data, and the only flaw is crowded symbols on one chart. | The program runs, matches the official check case and finds the one product that fails. It also spots out-of-specification results the manager needs to know about. Only a minor crowding of symbols on one chart falls short. | The program runs cleanly, matches the official check case, and correctly finds the one product failing its expiry. It also flags out-of-specification results and thin data, with clear instructions for a non-programmer. Only minor symbol crowding detracts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent implementation of WI-QA-0417 sections 2 to 4 and ran the check case: F, p, model, SD, df, intercepts, slopes and shelf lives all agree with Tables A1 and A2 and with the submitted workbook
- Ran the same independent code on the November export: all 20 Summary rows agree, and all 90 Batch lines rows match on batch, intercept, slope and estimate
- LEV050-B1000 assay: recalculated 22.34 months, model 2, limiting batch L23241B, fitted 94.96% and lower limit 94.61% at month 24; the message is right
- Checked the message against the export: 94.6/94.8 out-of-specification results and dates, not-final results, 35 of 48 below LOQ, Guaifenesin 27.3 with next batch 47.6, and the four all->60 rows with model 1 or 2; all correct
- Searched for approved results outside specification: only sample S25-262095, as stated
- Ran stability\_eval.py on both data sets using the header instructions: it runs cleanly and reproduces the results
- Tried altered inputs (blank or ND approved result, missing columns, swapped files, product with no data, only two time points, limit already exceeded at month 0): sensible output, CHECK lines or a plain STOPPED message
- Viewed all 20 November pages and 3 check-case pages: required titles, lines, limits, statistics and footers are present and match the workbook; one page has symbols hiding each other

Inspector 2:

- Wrote my own version of the WI-QA-0417 Rev 3 evaluation from the November export and product table. All 20 product-tests matched on observations, p-values, model, residual SD and df, shelf life and limiting batch (the limiting batch is a disclosed choice where every batch is >60).
- Reran stability\_eval.py on the check case. Every figure agrees with Tables A1 and A2 to the decimals shown, and the F values print on screen.
- Reran stability\_eval.py on the November export. The Summary and Batch lines sheets match the submitted workbook with no differences.
- Checked the LEV050-B1000 assay numbers in the message: estimate 22.3, supported 22, fitted mean 94.96 and lower limit 94.61 at month 24, other batches 25.2 to 28.5. All correct.
- Searched the approved long-term results for values outside specification. Only L23241B at month 24 (94.6 and 94.8, sample S25-262095) was found, as the message says.
- Checked status handling. Pending Review, Logged and Superseded results are excluded, and the message's list of non-final results is correct.
- Checked metformin total impurities: 35 of 48 observations are below the LOQ and the maximum is 0.07, so 'Not evaluated' is correct.
- Ran altered inputs: product with no data, '>100' result, two batches only, limit already failed at month 0, mismatched storage condition, trailing space in STATUS. All were handled sensibly with clear messages.
- Viewed all 20 November pages and 3 check-case pages. The section 5.2 content is present and in order; symbols overlap heavily on page 12.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Check case reproduces WI Appendix A: ASSAY model 3, 44.3 months; IMP\_TOT model 2, limiting CHK-C, 42.9 months; PH model 1, limiting CHK-B, 30.3 months; CHK-D (two time points) not used.
   - The work **agrees**
2. November run: one labeled expiry is not supported, LEV050-B1000 ASSAY. Model 2 (slopes p=0.870, intercepts p&lt;0.0001), limiting batch L23241B, intercept 100.358, slope -0.2251 per month; the one-sided lower limit reaches 95.0 at 22.3 months, so 22 whole months against a 24-month label.
   - The work **agrees**
3. 20 product/test rows and 20 figure pages. 19 are modeled; MET500-B100 IMP\_TOT is 'Not evaluated (>50% below LOQ)' because 35 of 48 observations (72.9%) are &lt;0.05.
   - The work **agrees**
4. Batch L26117 (LEV050-B90) has only two approved long-term time points (0 and 3 months), so it is left out of both LEV050-B90 models, shown on the figures and named in the results. It is the only excluded batch.
   - The work **agrees**
5. Model selected, in product table order: LEV050-B90 2,1; LEV050-B1000 2,1; LIS010-B90 2,1,1; LIS010-U100 3,3,3 (single batch, p-values n/a); MET500-B100 3, not evaluated; GUA100-S237 1,2,3; HYC010-T28 2,1,1; LOR002-C30 2,1.
   - The work **agrees**
6. Estimated shelf life in months, same order: 35.8, 43.8; 22.3, 35.7; >60, >60, >60; >60, 47.1, 53.7; >60, not evaluated; 27.3, 55.9, >60; >60, 36.2, 42.7; 49.2, 38.9.
   - The work **agrees**
7. GUA100-S237 ASSAY (EITHER, two-sided) is limited by young batch G26058 crossing the LOWER limit at 27.3 months: three points (0, 3, 6 months) give slope -0.217 while the other batches rise. Still supported at 24 months.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
