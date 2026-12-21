# Build the 2026 unemployment claim probability table

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › everyday assignment for O\*NET task 3508

> **O\*NET task:** Construct probability tables for events such as fires, natural disasters, and unemployment, based on analysis of statistical data and other pertinent information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a new table of unemployment claim probabilities for credit union loans from three years of claims and loan counts, and compare it with the current table. |
|:---|:---|
| Employer (invented) | Westheimer Member Protection, Houston, TX |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roger Bergstrom <rbergstrom@westheimermp.com>  
> **To:** Sean Mitchell <smitchell@westheimermp.com>  
> **Cc:** Jean Carlson <jcarlson@westheimermp.com>  
> **Date:** Tuesday, April 14, 2026, 9:22 AM  
> **Subject:** New unemployment table
>
> Morning Sean,
>
> Time to redo the involuntary unemployment table. We're still on the 2023 edition, which runs on 2017 to 2019 job losses, and it's showing its age. Could you build the 2026 edition from the 2023 to 2025 experience? It goes into use July 1.
>
> Everything's attached. Rosa pulled the claims as of March 31 and wrote up her codes. Igor did the loan counts. Patrick's method write-up still holds, so stick with it.
>
> What I'd like back is one Excel workbook:
>
> - The four tabs from the 2023 edition (Incidence, Continuance, Annual table, Basis), same names and same layout, with the new numbers. Jean's loader reads the first three, so please don't move anything around in there.
> - A tab comparing new with old: the 12 incidence rates, and the chance of reaching each payment.
> - Your working behind the rates, on tabs after that, so I can follow it from the claim and loan counts to the final numbers when I review.
>
> One thing to know going in. The Neches Olefins plant in Port Arthur closed in May 2024 and we took a pile of claims from it, so Golden Triangle is going to look hot. Leave those claims in. Plants do close over there and I want the table to know it. But on the comparison tab, show me what the three Golden Triangle rates would come out at without them, and put a line in Basis saying we kept them.
>
> Friday would be great. I'll review it Monday and then Jean can load it.
>
> Thanks,  
> Roger

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IU\_claims\_extract\_20260331.csv](inputs/IU_claims_extract_20260331.csv) · CSV table, 411 KB
- [IU\_loans\_in\_force\_2023-2025.xlsx](inputs/IU_loans_in_force_2023-2025.xlsx) · Excel workbook, 32 KB
- [IU\_table\_2023\_edition.xlsx](inputs/IU_table_2023_edition.xlsx) · Excel workbook, 13 KB
- [IU\_table\_method\_2022.docx](inputs/IU_table_method_2022.docx) · Word document, 37 KB
- [claims\_extract\_readme.txt](inputs/claims_extract_readme.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IU\_table\_2026\_edition.xlsx](output/IU_table_2026_edition.xlsx) · Excel workbook, 576 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Roger,
>
> The 2026 edition is ready for your review. Incidence is up 18.7% overall, and every one of the 12 rates rises, by 9% to 25%. Claims also last longer: the chance of reaching payment 6 goes from 22.3% to 25.4%, and payment 12 from 6.1% to 6.6%. Together that is about 25% more cancelled payments per loan on Standard and 27% on Plus.
>
> **Neches Olefins**
>
> The claims are kept in, with a line in Basis saying so. They are 56 of the 2,762 payable claims. These are the Golden Triangle monthly rates per 1,000:
>
> | Loan type | 2023 edition | 2026 edition | Without Neches |
> |---|---|---|---|
> | Vehicle | 0.861 | 1.069 | 0.988 |
> | Personal | 1.197 | 1.496 | 1.376 |
> | Credit card | 1.044 | 1.256 | 1.187 |
>
> - **Golden Triangle rises either way:** without Neches the three rates are still about 14% to 15% above 2023.
> - **Neches reaches the other regions too:** it raises the overall actual-to-expected ratio, which feeds every cell. The other nine rates are about 1% to 2% higher than they would be without it.
>
> **Worth a look when you review**
>
> - **Houston credit card:** it goes up 9%, to 1.020, although its own experience was 0.909 against the old 0.936. The cell has only 44% credibility, and the method fills in the rest with the old rate raised by 18.7%. I followed the method.
> - **One late pending claim:** IU26-00052 (Louisiana vehicle) was reported 132 days after the job loss. Every other claim past 90 days was denied as late. The method counts all pending claims at a fraction, so I left it in. Removing it would lower that rate by about 0.002. Rosa may want to check it.
> - **Pending fraction:** I counted borrowers who went back to work in the waiting period as decided claims, which gives 0.775 for each of the 7 pending claims. Leaving them out would add only half a claim in total.
>
> Standard and Plus showed no significant difference (p = 0.99), so they are pooled.
>
> **For Jean**
>
> The first three tabs have the same cells and layout as 2023. The monthly rates and the first two probability columns in Continuance were typed numbers before. They are now formulas linked to my working, so please keep the workbook together. I haven't run it through the loader.
>
> Basis shows your review as pending, so please fill in the date when you sign off.
>
> Sean
>
> Files are in /work/output:
> - IU_table_2026_edition.xlsx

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

- **Nothing**. I rebuilt the rates from the raw claims and loan counts and they matched. The loader tabs keep the old layout, and the comparison, plant-closing figures, Basis note and traceable working are all there. It is ready for Roger's review.
- **Nothing** (counts). I rebuilt all 12 claim rates, the payment chances and the Golden Triangle rates without the plant closing from the raw files. Every figure matched. The layout is unchanged, and the comparison, notes and working are all there.
- **Nothing**. I rebuilt the claim rates and payment chances from the raw files and every figure matched. The layout matches the old edition, the plant closing is handled as asked, and the working can be followed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The new table follows the written method, and its rates and payment chances match a fresh calculation from the claim and loan files. The layout is unchanged, the plant-closing comparison is there, and the working can be traced. Nothing was found wrong.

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
| What it does best | Follows the written method exactly, with live formulas tracing every rate from raw claims and loan counts through to the final loader tabs. | All 12 rates and the continuance table match an independent rebuild, with live formulas tracing each number back to the raw claims and loan counts. | Every rate matches an independent rebuild from the raw claims and loan files, and live formulas let the reviewer trace each number back. |
| What holds it back | Reading notes and data oddities sit deep in the working tabs, with no short summary of what moved and why. | The doubtful late-notice pending claim and other data judgments sit in notes on a working tab, where a busy reviewer could miss them. | No short summary of headline results for the reviewer, and judgment calls such as the late-notice pending claim sit deep in the working tabs. |
| Why this grade | My recount of the claims and payment chances matched. Loader tabs keep their layout, the plant-closing comparison reruns the whole method, and awkward claims are handled and explained. Most professionals would slip somewhere or document less. | Every rate I recalculated matched. The loader tabs keep their layout, the plant closing is handled as asked, and the reviewer can trace each step. Most professionals would leave a slip or thinner working. | I recalculated all 12 rates, the continuance chain and the without-plant rates, and they matched exactly. The layout suits the loader, data traps were handled, and the working is live and easy to review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the rates and payment chances from the raw claim and loan files and every number matched. The layout is unchanged, the comparison and plant-closing figures are there, and the working can be followed. It is ready for review.
- **Nothing** (counts). I rebuilt the rates and payment chances from the raw claim and loan files, and all matched. The layout matches the old edition, the plant-closing comparison is there, and the judgment calls are clearly flagged for the reviewer.
- **Nothing**. I rebuilt the rates and payment chances from the raw claims and loan counts, and every figure matched. The layout matches the old edition, the plant closing is handled as asked, and judgement calls are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new table follows the company's written method, keeps the old layout, and its numbers can be traced from the raw claims and loan counts to the final rates. The plant-closing comparison and the flagged judgement calls are sound, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Every rate and payment probability matches an independent rebuild from the raw claims and loan counts, with live formulas tracing each step. | Every rate follows the written method exactly and traces by live formula from the raw claims and loan counts to the final table. | All 12 rates and the payment chances follow the written method exactly and trace by live formula back to the raw claims and loan counts. |
| What holds it back | Typed numbers in the loader tabs became links to working tabs, and the file was not tested in the loader. | Typed numbers in the loader tabs became linked formulas, and this was not tested with Jean's loader, though the message says so. | Typed numbers in the loader tabs became formulas linked to working tabs, and this was not tested with the loader, though the message says so. |
| Why this grade | I recalculated the table from the source files and every figure matched. It handles the data traps, keeps the required layout, answers the plant-closing question fully, and flags the few items the reviewer should check. | I rebuilt the rates from the raw files and all matched. The data traps were handled, the plant-closing comparison was done properly, and the message flags the few points the reviewer should look at. | I recalculated the rates from the raw files and they matched. The old layout is kept, the plant-closing comparison is done properly, and the message flags the few points the reviewer should question. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 12 incidence rates from the raw claims and loan files: 2,814,530 loan-months, 2,762.42 payable claims, A/E 1.18665, scale factor 0.99929. Every rate matches to three decimals.
- Reran the whole method without ML-2405: Golden Triangle comes out at 0.988 / 1.376 / 1.187, and 56 approved claims are removed (25/22/9). Matches.
- Rebuilt continuance counts, Whittaker-Henderson graduation (h = 765.27), four-decimal rates and the chained probabilities. All match.
- Chained the 2023 stopping rates without intermediate rounding and got the 2023 probabilities exactly, so the submission's chaining follows the earlier edition.
- Log-rank test of Standard against Plus: chi-square 0.00005, p = 0.994. Matches, so pooling is right.
- Compared the Claims data tab with the CSV and the Loan data tab with Igor's file, cell by cell: no differences.
- Checked the AUT to VEH mapping, the 15 appeal pairs, the study-date filter, the 7 pending claims and the 0.7749 fraction: all correct.
- Compared the first three tabs and Basis with the 2023 workbook: same cells, labels and column widths. Only the values, titles and links changed, plus two added Basis lines.
- Recalculated the workbook in LibreOffice: no cell changed and there are no error values.
- Checked the figures in the message (18.7%, 9% to 25%, 25% and 27% more payments, 1% to 2% effect on the other regions, the 132-day late claim and its 0.002 effect, half a claim from the pending fraction): all hold.
- Checked the notes on credit unions 1022, 1029 and 1038 and the 52 late denials against the data: all true.
- Looked at the page images of the table, comparison and working tabs: readable, with nothing cut off or overlapping.

Inspector 2:

- Rebuilt the study claims from the CSV: 3,853 rows less 15 overturned denials, 72 early and 201 late losses leaves 3,565 (2,757 approved, 511 denied, 290 no-pay, 7 pending). All agree.
- Pending fraction 0.7749 and payable claims 2,762.42 agree. Excluding no-pay claims gives 0.8436 and adds about 0.5 of a claim, as stated.
- Loan-months: all 3,888 monthly counts match Igor's file. Cell totals and the 2,814,530 total agree.
- Recalculated all 12 incidence rates and 12-month probabilities independently (A/E 1.18665, credibility, scale 0.99929). All match to the last decimal.
- Reran the whole method without ML-2405 claims: Golden Triangle rates 0.988, 1.376 and 1.187 match. The other nine cells are 0.8% to 2.0% higher with Neches in, as the message says.
- Continuance: stop and known counts for payments 1 to 11, h = 765.27, Whittaker-Henderson rates and the chained probabilities all match my own solve.
- Log-rank test of Standard against Plus: chi-square 0.00005, p = 0.994. Matches, so pooling is right.
- Annual table: all 144 values recomputed and match. Formulas are identical to the 2023 edition.
- Layout of Incidence, Continuance and Annual table compared cell by cell with 2023: same cells, headings, formats and widths. Basis keeps its rows and adds two.
- Claims data tab compared with the CSV row by row: no differences.
- Full recalculation in LibreOffice: no value changed and no errors on any tab.
- Message claims checked: 18.7% overall, 9% to 25% range, 25% and 27% more payments per loan, the 132-day late pending claim and its 0.002 effect, 52 late denials. All hold.
- Viewed all 14 page images: nothing cut off, overlapping or at odds with the cells.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Study base: 2,814,530 loan-months and 2,762.4 payable claims. That is 2,757 approved claims with loss dates in 2023-2025 plus 7 pending at 0.7749 (2,757 / 3,558 decided), after dropping the 15 superseded denials (the -A row stands) and reading AUT as VEH.
   - The work **agrees**
2. Overall actual-to-expected against the 2023 edition is 1.187 (2,762.4 / 2,327.9). The final balancing factor is 0.9993.
   - The work **agrees**
3. Monthly incidence per 1,000 (VEH/PER/CRD): Houston 0.892/1.334/1.020; Golden Triangle 1.069/1.496/1.256; Rest of Texas 0.699/1.075/0.866; Louisiana 0.926/1.263/1.124. Credibility Z = sqrt(claims/1,082), from 0.81 (Houston vehicle) to 0.23 (Louisiana card).
   - The work **agrees**
4. 12-month probabilities from 1-(1-q)^12 (VEH/PER/CRD): Houston 0.01065/0.01589/0.01217; Golden Triangle 0.01275/0.01781/0.01497; Rest of Texas 0.00836/0.01282/0.01034; Louisiana 0.01106/0.01505/0.01340.
   - The work **agrees**
5. Golden Triangle without the 56 approved Neches Olefins claims (ML-2405), full recalculation: 0.988/1.376/1.187. The overall ratio falls to 1.163. Holding the overall ratio at 1.187 and changing only these cells gives slightly higher figures, also reasonable if stated.
   - The work **agrees**
6. Standard and Plus do not differ over payments 1 to 6: log-rank chi-square about 0.00, p about 0.99, so the claims are pooled.
   - The work **agrees**
7. Graduated stopping rates after payments 1 to 11 (Whittaker-Henderson, second differences, h = 765.3): 0.2609, 0.2504, 0.2401, 0.2262, 0.2220, 0.2147, 0.2067, 0.1998, 0.1968, 0.1956, 0.1955. Known-outcome claims run from 2,706 at step 1 to 42 at step 11.
   - The work **agrees**
8. Chance of reaching payments 1 to 12: 1.0000, 0.7391, 0.5540, 0.4210, 0.3258, 0.2535, 0.1990, 0.1579, 0.1263, 0.1015, 0.0816, 0.0657. Average payments per payable claim: 3.29 Standard (was 3.13) and 4.03 Plus (was 3.77).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
