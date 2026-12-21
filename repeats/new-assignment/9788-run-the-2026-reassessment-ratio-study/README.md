# Run the 2026 reassessment ratio study

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 9788 of [Statistical Assistants](../../../jobs/43-office-support/43-9111.00-statistical-assistants/README.md)

> **O\*NET task:** Compute and analyze data, using statistical formulas and computers or calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/43-office-support/43-9111.00-statistical-assistants/9788-everyday-run-the-fall-exam-item-analysis/README.md).

| What was asked | Measure how closely a town's old and new property assessments track actual sale prices, by property type, neighborhood and price, and work out correction factors. |
|:---|:---|
| Employer (invented) | Genesee Ridge Valuation Services, Inc., Rochester, NY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **12 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Novak, Assessor, Town of Pellbrook  
> **To:** Tyrone Rahman (t.rahman@geneseeridgeval.com)  
> **Cc:** Lars Day  
> **Date:** Tuesday, March 17, 2026  
> **Subject:** Ratio study for our new values
>
> Hi Tyrone,
>
> Lars said you're the one to send this to. Our preliminary 2026 values came out of the March 12 run, and I'd like the ratio study done before we start mailing notices.
>
> Attached:
> - our sales file, with the 2025 roll and 2026 preliminary values on every sale
> - the spec Judith and I settled on in February
> - the study your office did for us in 2021, because I like how those tables read
>
> Please run all three tables in the spec, 2025 roll next to 2026 preliminary, so I can see where we got better and where we didn't. Go with my Usable column. I've been through every one of those sales already.
>
> One extra thing. For any residential neighborhood whose 2026 median lands outside the target range, give me the factor that would bring it to 1.00, rounded to two decimals. Then show me the Residential line again with those factors applied to the 2026 values in those neighborhoods. Same sales, same outliers out, and don't round the new values.
>
> I'd like it all in one Excel workbook, with a sale-by-sale sheet so I can trace any ratio back to the house. Put a few plain lines up front saying what misses the targets and which neighborhoods you'd have the field guys look at again. No separate report needed.
>
> I'm sitting down with the Town Supervisor on Thursday the 26th, so if I could have it by end of day Tuesday the 24th, that'd be great.
>
> Thanks a bunch,  
> Betty

Files that came with it ([all of them as text](inputs-as-text.md)):

- [25-117\_Ratio\_Study\_Spec.docx](inputs/25-117_Ratio_Study_Spec.docx) · Word document, 38 KB
- [Pellbrook\_2021\_final\_ratio\_study.pdf](inputs/Pellbrook_2021_final_ratio_study.pdf) · PDF, 4 KB
- [Pellbrook\_sales\_0723-0625.xlsx](inputs/Pellbrook_sales_0723-0625.xlsx) · Excel workbook, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pellbrook\_2026\_preliminary\_ratio\_study.xlsx](output/Pellbrook_2026_preliminary_ratio_study.xlsx) · Excel workbook, 155 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Hi Betty,
>
> The ratio study is done. It's one Excel workbook, with the plain-language page first, and the new values are in good shape overall. All four property groups meet the median and COD targets.
>
> **2026 preliminary values by group**
>
> | Group | Sales | Median | COD, 2025 roll | COD, 2026 |
> |---|---|---|---|---|
> | Residential | 227 | 1.006 | 11.7 | 9.9 |
> | Seasonal | 27 | 1.053 | 18.5 | 9.0 |
> | Vacant land | 30 | 0.951 | 15.4 | 17.3 |
> | Commercial | 15 | 0.956 | 19.0 | 9.9 |
>
> **What misses the targets**
> - **170 Lakeshore:** the median is 0.888, about 11% low.
> - **130 Orchard Meadows:** the median is 1.070, about 7% high.
> - **101 Village - old core:** the median is fine, but the PRD is 1.032 against a 1.03 limit. Smaller, cheaper homes run high and larger ones run low.
> - **Vacant land:** the PRD is 0.973 against a 0.98 minimum. This is mostly one 54-acre tract, 0 Pease Rd.
>
> **Where I'd send the field staff:** 170 first, then 101, then 130. The summary page lists houses to start with in each.
>
> **Your factors:** they are 1.13 for 170 and 0.93 for 130. With them applied, the Residential median goes from 1.006 to 1.002, the COD from 9.9 to 9.2, and the PRD from 1.015 to 1.008. They don't help 101, where the problem is between houses. They come from year-round homes only, so I wouldn't use them on seasonal property or vacant land.
>
> **Before you mail notices:** four sales dropped out as outliers, and their preliminary values look wrong. Please have someone check them:
>
> | Property | Sale price | 2026 preliminary |
> |---|---|---|
> | 146 Mill St | \$108,000 | \$219,500 |
> | 7018 Townline Rd | \$155,000 | \$293,700 |
> | 4353 Pease Rd | \$196,000 | \$81,800 |
> | 3449 Furnace Rd (land) | \$55,000 | \$130,000 |
>
> **How I read a few things**
> - I used your Usable column as it stands, 308 sales. Five are farm sales, which the spec leaves out, so 299 remain after the four outliers.
> - The tables follow the 2021 layout, with the 2025 roll directly above 2026 on each line.
> - The numbers recalculate if you change a sale. The summary wording and the list of dropped sales don't.
>
> The workbook is `output/Pellbrook_2026_preliminary_ratio_study.xlsx`. Good luck with the Supervisor on Thursday.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every table, factor and dropped sale from the original file, and all matched. The Canal St explanation leans too heavily on one house, but that small group meets its targets and no decision depends on it.
- **Nothing** (the middle answer). I recalculated the tables, factors and dropped sales from the original file and all matched. One remark overstates a single house's effect in an eight-sale neighborhood that meets its targets; it changes no result or decision.
- **Nothing**. I recalculated every table, factor and dropped sale, and all match the agreed rules. The one slip overstates one house's role in a small neighborhood that still meets its targets. It changes no result or main recommendation.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Recheck the Canal St spread without each outlying house, rewrite the Summary sentence to name both 93 Canal St and 174 Lock Rd, and add 174 Lock Rd to the houses to check.
- **12 minutes** (counts). Recheck the Canal St figures without each house, reword the Summary to say the worsening is wider than 93 Canal St, and add 174 Lock Rd there and to the field-check list.
- **15 minutes**. Recheck the eight Canal St sales, rewrite the Summary sentence to name both 93 Canal St and 174 Lock Rd (0.762), and add 174 Lock Rd to the properties to check.

### Confirmed mistakes

Mistakes that matter:

1. The Summary blames Canal St's worse uniformity (7.9 to 14.3) mostly on one house, 93 Canal St. Without that house it still nearly doubles, 5.3 to 10.1. 174 Lock Rd, valued well under its price, added slightly more to the rise and is never mentioned. *(reasoning or advice)*

The verdict: The tables, outliers, factors and re-run Residential line all check out against the sales file, and every ratio traces back to its sale. One Summary sentence wrongly explains away the Canal St area's decline as mostly one house; correct it before the Supervisor meeting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every table figure I recalculated from the sales file matches the spec, and live formulas let the assessor trace any ratio to a house. | All three tables, the outliers and the factors recompute correctly, with live formulas that trace every ratio back to a house. | All three tables, the factors and the re-run Residential line follow the spec, recompute correctly, and trace by live formula to each house. |
| What holds it back | The Summary blames Canal St's worse uniformity mostly on one house and never mentions 174 Lock Rd, which contributed slightly more. | The Summary pins Canal Street's worse uniformity mostly on one house and never mentions 174 Lock Rd, which contributed as much. | The Summary blames Canal St's worse uniformity mostly on one house, missing 174 Lock Rd, and runs longer than the few plain lines requested. |
| Why this grade | The tables, outliers, factors and rerun Residential line are all correct and traceable, and the front page gives useful field advice. The one confirmed error is a side comment on an eight-sale neighborhood and changes no figure. | I recomputed the main figures and they match. The workbook answers every request, names specific houses to recheck and warns where factors should not be used. The one misjudged explanation concerns a flagged eight-sale neighborhood and changes no result. | I recomputed the main figures from the raw sales and they matched. It names the misses, gives correct factors and names houses to check. The one wrong explanation concerns an eight-sale neighborhood and changes no target result or factor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the study from the sales file and spec in Python: 308 marked usable, less 5 farm sales, less 4 outliers, leaves 299. Matches.
- Outlier limits (QUARTILE.INC, 3.0 x IQR by group, one pass): the same four sales drop out, 146 Mill St, 7018 Townline Rd, 4353 Pease Rd and 3449 Furnace Rd.
- Tables 1, 2 and 3, all lines for both rolls: count, median, mean, weighted mean, median interval, COD, PRD, and PRB with its interval all match to within rounding error.
- Factors: 130 x 0.93 and 170 x 1.13 are right, and no other neighborhood is outside 0.95 to 1.05. The refigured Residential line (1.002, COD 9.2, PRD 1.008, PRB -0.014) matches, with values not rounded.
- Sale-by-sale sheet: all 395 rows match the client's file on every field checked. Time adjustment, net price and ratios match my figures.
- Formulas: traced the statistics, outlier, factor and flag formulas. A full recalculation in LibreOffice gave no differences and no errors.
- Summary wording: checked the counts over and under 1.00, the house ratios named, the 101 price and size splits, the PRD without 0 Pease Rd (1.004), the 2025-to-2026 comparisons and the share of low-priced sales in 101. All hold.
- Target flags: checked against spec section 6, including the rule that PRB is a concern only if its interval is clear of zero, the note for COD under 5.0, and the low-count mark on 110. All correct.
- Dropped and Factors notes: checked multiples, acreage, house sizes, the two vacant lots in 130, the four seasonal sales in 170 and the factored examples. All correct.
- Request coverage: three tables, factors, refigured Residential line, plain summary, field-review neighborhoods, sale-by-sale sheet and dropped list are all in one workbook. The page images I viewed (1-5, 10, 11) are readable with nothing cut off.

Inspector 2:

- Rebuilt the study independently from the sales file: 395 sales, 308 usable, 5 farm, 4 outliers, 299 used. All match.
- Checked net price, month count, time rates, outlier limits and the four dropped sales against spec sections 1 to 3. All match.
- Recomputed every line of Tables 1, 2 and 3 for both rolls (median, mean, weighted mean, median interval, COD, PRD, PRB with interval). All match.
- Recomputed the factors (130 x 0.93, 170 x 1.13) and the factored Residential line (1.002, COD 9.2, PRD 1.008) on the same 227 sales, unrounded. All match.
- Compared all 395 rows of the Sales sheet with the input file, field by field. No differences.
- Recalculated the whole workbook in LibreOffice. No cell changed and no errors appeared.
- Checked the target flags, low-count mark, and the Summary's medians, counts, addresses and ratios. All right except the 110 Canal St explanation.
- Tested the 110 Canal St claim by taking 93 Canal St out of both rolls. The claim does not hold.
- Looked at page images of the Summary, Tables, Factors, Dropped and Method sheets and the first Sales page. Readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sales set: 395 sales in the file, 308 marked usable, 5 of those agricultural and left out, giving 303 (Residential 230, Seasonal 27, Vacant 31, Commercial 15). Four outliers drop on the 3.0 x IQR rule: 067.00-3-79 (7018 Townline Rd, ratio 1.790), 068.11-3-7.1 (146 Mill St, 1.930), 061.00-1-63 (4353 Pease Rd, 0.410) and vacant lot 067.00-2-35 (3449 Furnace Rd, 2.350). 299 remain: 227 / 27 / 30 / 15.
   - The work **agrees**
2. Residential (n=227), 2025 roll vs 2026 preliminary: median 0.717 vs 1.006 (2026 CI 0.980-1.027), mean 0.717 vs 1.004, weighted mean 0.702 vs 0.989, COD 11.7 vs 9.9, PRD 1.021 vs 1.015, PRB -0.033 vs -0.025 (2026 CI -0.050 to -0.001). All 2026 targets met.
   - The work **differs, and the work is right**: Only the 2025 mean differs: it is 0.71648, so 0.716 as shown, not 0.717. Everything else matches.
3. Other groups, 2026 (2025 COD in brackets): Seasonal n=27 median 1.053, COD 9.0 (18.5), PRD 1.007, PRB -0.005; Vacant n=30 median 0.951, COD 17.3 (15.4, so worse), PRD 0.973 which is below the 0.98 floor, PRB 0.091 with CI -0.005 to 0.186 spanning zero; Commercial n=15 median 0.956, COD 9.9 (19.0), PRD 1.016, no PRB because n is under 20.
   - The work **agrees**
4. 2026 residential neighborhood medians: 101 1.027, 102 0.968, 110 1.026 (n=8, low count), 120 1.019, 130 1.070, 140 1.040, 150 0.969, 160 0.972, 170 0.888. Only 130 Orchard Meadows (high) and 170 Lakeshore (low) fall outside 0.95-1.05.
   - The work **agrees**
5. Factors: 130 Orchard Meadows 1/1.0697 = 0.93; 170 Lakeshore 1/0.8879 = 1.13. Their own medians become 0.995 and 1.003.
   - The work **agrees**
6. Residential line with those factors applied (n=227): median 1.002 (1.0015), CI 0.979-1.022, mean 1.006, weighted mean 0.998, COD 9.2, PRD 1.008 (1.0085), PRB -0.014 (CI -0.038 to 0.009).
   - The work **agrees**
7. Other 2026 notes: 101 Village old core PRD 1.032 is just over 1.03 (2025: 1.024, so worse), with PRB -0.132 but CI -0.273 to 0.009 spanning zero; its COD improved 15.3 to 13.8. 140 Whitbeck Farms COD 4.6 is under 5.0 (2025: 4.8). 130 PRB -0.157 and 140 PRB 0.086 are outside +/-0.05 but their CIs span zero. 110 Canal St COD worsened 7.9 to 14.3 on 8 sales.
   - The work **agrees**
8. Price bands, 2026 median / COD: under \$125,000 n=27 1.091 / 11.2; \$125,000-199,999 n=65 1.013 / 9.1; \$200,000-299,999 n=60 0.969 / 10.7; \$300,000 and up n=75 1.009 / 8.4. Bands use price net of personal property, adjusted to July 1, 2025.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
