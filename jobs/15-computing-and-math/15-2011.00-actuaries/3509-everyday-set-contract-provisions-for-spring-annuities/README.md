# Set contract provisions for spring annuities

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › everyday assignment for O\*NET task 3509

> **O\*NET task:** Determine policy contract provisions for each type of insurance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set the nonforfeiture rate, test the surrender charges and complete the contract data pages for three deferred annuities an insurer will sell this spring. |
|:---|:---|
| Employer (invented) | Tri-Basin Growers Life Insurance Company, a subsidiary of Tri-Basin Growers Cooperative (about 6,400 employees), Milton-Freewater, OR |
| To hand over | Contract data pages (Word) and nonforfeiture workbook (Excel) |
| Time a person needs from scratch | **12 hours** (three estimates: 9, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#annuity-series** · Thursday, January 15, 2026
>
> **Melissa Harvey** 8:41 AM  
> Kai, Spring annuity series (S26) is yours. Committee settled terms Tuesday, minutes attached. I need the contract data pages for all three: Harvest 5, Harvest 7, Orchard Flex.
>
> **Melissa Harvey** 8:42 AM  
> Set the nonforfeiture rate, run the ACT-14 tests, fix any surrender charges that don't hold, then fill the pages. Raymond's Treasury feed is in the folder, through yesterday.
>
> **Kai Banks** 8:44 AM  
> Roll last fall's workbook?
>
> **Melissa Harvey** 8:45 AM  
> No. It tests the old way and it's mostly pasted values. Build a clean one. Eric reviews Wednesday and wants live formulas he can trace.
>
> **Crystal Yoshida** 8:49 AM  
> F25 pages are there as the Word file. Same layout, same section order, same fixed wording. Only change what the statement of variability lets us change. Series code in the footer too, please.
>
> **Amanda Schultz** 8:52 AM  
> My team keys straight off those pages. Keep the same specimen people and premiums, with contract date February 1, 2026. Final numbers only, no brackets or notes to us.
>
> **Melissa Harvey** 8:55 AM  
> So two files by end of day Tuesday:
> 1. S26 contract data pages, one Word file, all three contracts
> 2. S26 nonforfeiture workbook, Excel
>
> Post them here. If any charge moved from what the committee approved, say which in one line when you post so Linda can fix her agent bulletin.
>
> *Attached: rate_committee_minutes_2026-01-13.docx, ACT-14_annuity_nonforfeiture_standard_rev4.pdf, statement_of_variability_TGL-21_forms.pdf, F25_contract_data_pages.docx, cmt_daily_feed_2025-07-01_to_2026-01-14.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACT-14\_annuity\_nonforfeiture\_standard\_rev4.pdf](inputs/ACT-14_annuity_nonforfeiture_standard_rev4.pdf) · PDF, 5 KB
- [F25\_contract\_data\_pages.docx](inputs/F25_contract_data_pages.docx) · Word document, 47 KB
- [cmt\_daily\_feed\_2025-07-01\_to\_2026-01-14.csv](inputs/cmt_daily_feed_2025-07-01_to_2026-01-14.csv) · CSV table, 5 KB
- [rate\_committee\_minutes\_2026-01-13.docx](inputs/rate_committee_minutes_2026-01-13.docx) · Word document, 38 KB
- [statement\_of\_variability\_TGL-21\_forms.pdf](inputs/statement_of_variability_TGL-21_forms.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [S26\_contract\_data\_pages.docx](output/S26_contract_data_pages.docx) · Word document, 47 KB
- [S26\_nonforfeiture\_workbook.xlsx](output/S26_nonforfeiture_workbook.xlsx) · Excel workbook, 69 KB

S26\_contract\_data\_pages.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="S26_contract_data_pages.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="S26_contract_data_pages.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The S26 contract data pages (all three contracts) and the S26 nonforfeiture workbook are done.
>
> **Linda: only Harvest 7 moved from what the committee approved. Years 2–7 are now 7.4, 6.5, 5.6, 4.7, 3.8, 2.9% (were 8, 7, 6, 5, 4, 3%). Year 1 stays at 8.0%.**
>
> - **Nonforfeiture Rate:** 2.40% on all three forms. The fourth-quarter average of the 5-year Treasury was 3.6585%, which rounds to 3.65%, less 1.25%.
> - **Initial Index Rates, January 14:** Harvest 5 is 3.76% and Harvest 7 is 3.93%.
> - **Surrender charge test:** Harvest 5 and Orchard Flex pass as approved. Harvest 7 failed in years 2–7 in both premium bands, so I cut each year to the highest 0.1% that passes.
> - **Minimum value test:** The minimum first governs in year 20 on Orchard Flex. It doesn't govern on either Harvest contract through year 20.
>
> **Amanda:** Please don't load the pages until Eric signs off; ACT-14 requires his review first. These changes are easy to miss:
> - **Harvest Annuity Date:** It is now February 1, 2061, not 2060. With a February contract date, the 2060 anniversary falls before John Doe's 95th birthday in June.
> - **Harvest 7 minimum premium:** \$15,000.
> - **Orchard Flex free withdrawal:** 15%.
>
> **Crystal:** The fixed wording and layout are unchanged from F25, and the footers read Series S26. Every changed term is within its filed range.
>
> **Eric:** The formulas are live, and the typed inputs are on their own tabs. My judgment calls are listed on the Summary tab. As a check, I put the F25 terms through the workbook, and it matched the F25 rate and every printed Account Value and Minimum Guaranteed Surrender Value. The sign-off block is blank for you.
>
> Files are in output/:
> - S26_contract_data_pages.docx
> - S26_nonforfeiture_workbook.xlsx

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

- **Nothing**. I recalculated the rates, surrender charges and printed values, and they all agree. The contract pages change only what is allowed, and the workbook has live formulas the reviewer can trace. Both files can be used as they stand.
- **Nothing** (counts). The rate, the tests and the lowered Harvest 7 charges follow the company's standard. The contract pages match the workbook and keep the fixed wording. The formulas are live, so the planned reviewer can trace them.
- **Nothing**. I recalculated the rates, surrender charges and printed values, and all matched. Only the permitted items changed from last fall's pages. The workbook has live, traceable formulas, so it is ready for Eric's planned review.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The contract pages and workbook are right and ready for review. Rates, surrender charges, dates and every printed dollar value hold up when recalculated, the fixed wording is untouched, and the formulas are live and traceable. No mistakes were found.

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
| What it does best | Rate, surrender charge reductions and printed contract values are right, and the reviewer can trace them through live formulas and built-in checks. | Every rate, reduced Harvest 7 charge and printed value is right, and each traces through live formulas to a sourced input. | Every rate, surrender charge and guaranteed value is right, and the workbook shows each one through live formulas a reviewer can trace. |
| What holds it back | The one-line notice of which Harvest 7 charges moved is not in the files as a ready-to-post message, only as a summary table. | The one-line notice of which charges moved is not a ready-to-post sentence; it must be read off the workbook's summary table. | The one-line notice of which Harvest 7 charges moved is not written out; it must be read from the workbook summary. |
| Why this grade | My recalculation matched its surrender charge limits, six Harvest 7 charges were correctly lowered, and the contract pages changed only what is allowed. The workbook is cleaner and better checked than most professionals would deliver. | The rate, the six lowered Harvest 7 charges and the contract pages checked out against the company's standard. Only permitted wording changed, and the workbook is easier to review and better self-checked than most professionals would deliver. | My recalculation matched the 2.40% rate, the six lowered Harvest 7 charges and the Orchard Flex values. The contract pages change only what is allowed, and the workbook is clean, live and self-checking. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rate, lowered charges and printed values hold up against the company's standard, and only permitted wording changed. A few correct numbers typed outside the input tabs affect no result, so it can go to Eric's planned review.
- **Nothing** (counts). I recalculated the test limits, charges and printed values, and all matched. Only permitted wording changed, and the one schedule that moved is clearly flagged. A slightly overstated note about typed numbers affects no result.
- **Nothing**. The rate, the reduced charges and the printed values I recalculated all agree with the company's rules. Wording matches last fall's pages. A few fixed numbers typed outside the input tabs change no result.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Inputs note says every typed number is on the input tabs. In fact the 0% charges after the charge period, and the rate limits in one check, are typed into calculation sheets. The values are correct, so no result changes. *(wording)*

The verdict: The contract pages and workbook are correct and ready for review: the rate, the reduced Harvest 7 charges, the dates and the value tables all hold up. The only flaw is a note that overstates how completely typed numbers are kept on the input tabs.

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
| What it does best | Every rate, surrender charge and guaranteed value is right, and a reviewer can trace each one through live formulas to a sourced input. | Every rate, surrender charge and guaranteed value is right, including the easily missed 2061 Annuity Date, and the live formulas can be traced. | Every rate, test result, reduced charge and printed value is right, and each traces through live formulas to the source documents. |
| What holds it back | A few fixed values are typed into calculation sheets although the workbook says all typed numbers sit on input tabs. | The Inputs tab claims every typed number sits on input tabs, but a few harmless constants are typed into calculation sheets. | The workbook says all typed numbers sit on input tabs, but a few harmless constants are typed into calculation sheets. |
| Why this grade | I recomputed the rate, the charge limits and key table values, and they matched. It caught the easily missed Annuity Date change, cut only the failing charges, kept the filed wording, and told each colleague what they needed. | My recalculation matched the rates, charges and values I checked. The contract pages change only what was allowed, the workbook is easy to review, and the message flags the changed charges and the sign-off needed before loading. | I recalculated the charge tests and spot-checked the guaranteed values; all agreed. It lowered only the failing Harvest 7 charges, caught the shifted annuity date, kept the fixed wording, and gave the reviewer a traceable workbook. Few professionals would be this clean. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Nonforfeiture Rate: averaged the 62 published Q4 2025 5-year rates myself: 3.6585%, rounds to 3.65%, less 1.25% = 2.40%. Agrees.
- Treasury feed in the workbook against the CSV: 142 rows, no differences. The January 14 index rates of 3.76% and 3.93% are right.
- ACT-14 section 4 surrender charge test recomputed for all forms and bands: Harvest 5 and Orchard Flex pass. Harvest 7 fails years 2-7 in both bands, and the highest passing charges are 7.4, 6.5, 5.6, 4.7, 3.8, 2.9%. Agrees.
- Minimum value test recomputed: the minimum never governs on the Harvest forms through year 20 and first governs in year 20 on Orchard Flex. Agrees.
- Recomputed the three guaranteed value tables, then compared all 259 printed table cells with the recalculated workbook: no differences.
- Full LibreOffice recalculation of the workbook: every cached value reproduced, no errors, 19 of 19 checks OK.
- Put the F25 terms through the workbook: it returned 2.55% and every F25 Account Value and Minimum Guaranteed Surrender Value, as the message claims.
- Text and XML comparison of the S26 pages with F25: only variable items and the footer series code changed. Fixed wording, section order and layout are intact.
- Dates and ages: Annuity Dates 2061 and 2076, guarantee period end dates, issue ages and attained ages are all right.
- Committee terms (rates, 15% Flex withdrawal, \$15,000 Harvest 7 minimum, fee, margin) carried through correctly and within the filed ranges.
- Page images of the Word file (6 pages) and workbook pages viewed: no clipped or overlapping content.

Inspector 2:

- Nonforfeiture Rate recomputed from the raw feed: Q4 2025 5-year average is 3.6585% over 62 days, which rounds to 3.65%; less 1.25% gives 2.40%. Matches.
- Initial Index Rates on January 14, 2026: 3.76% (5-year) and 3.93% (7-year). Match the feed.
- CMT feed tab compared with the CSV: all 142 rows are identical.
- Surrender charge test rebuilt independently for all forms and bands: Harvest 5 and Orchard Flex pass as approved. Harvest 7 fails in years 2-7, and the highest passing charges are 7.4, 6.5, 5.6, 4.7, 3.8 and 2.9%. Matches.
- Minimum value test rebuilt: the minimum first governs in year 20 on Orchard Flex and never through year 20 on either Harvest form. Matches.
- All three guaranteed value tables recomputed, including the Flex fee waiver at \$25,000 and the \$50 annual deduction: every printed dollar figure agrees.
- Dates checked: guarantee periods end January 31, 2031 and January 31, 2033. Annuity Dates are February 1, 2061 (Harvest) and February 1, 2076 (Flex). Issue ages are 60 and 45. All correct.
- Contract data pages compared with the F25 Word file: the XML structure is identical, only permitted variable items changed, and the footers read Series S26.
- Approved terms checked against the minutes and filed ranges: rates, \$15,000 Harvest 7 minimum premium, 15% Flex free withdrawal, margin and fee are all correct and in range.
- Workbook recalculated in LibreOffice: no errors, 19 of 19 checks OK, and the Page values tab matches every page table and text field.
- F25 terms run through the workbook: it returned 2.55% and every printed F25 Account Value and Minimum Guaranteed Surrender Value, as the message claims.
- Page images reviewed: no clipped, overlapping or unreadable content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nonforfeiture Rate 2.40% for all three contracts: the 62 published daily 5-year CMT rates for October to December 2025 average 3.6585%, which rounds to 3.65%, less 1.25% (within the 1.00% to 3.00% limits).
   - The work **agrees**
2. Harvest 7 surrender charges become 8.0, 7.4, 6.5, 5.6, 4.7, 3.8, 2.9%. The committee's 8, 8, 7, 6, 5, 4, 3% passes only in year 1. Maximum charges at the end of years 1 to 7, with a year 10 maturity and a discount rate 1% above the guaranteed rates, are 8.282, 7.409, 6.526, 5.636, 4.736, 3.829, 2.912% in the 4.95% band, which is the tighter one, and slightly higher in the 4.80% band. Failing years round down to 0.1%.
   - The work **agrees**
3. Harvest 5 (8, 7, 6, 5, 4%) and Orchard Flex (8, 7, 6, 5, 4, 3, 2, 1%) pass in every year and stay as approved. Harvest 5 maximums in the 4.85% band: 8.353, 7.479, 6.597, 5.706, 4.807%. Flex maximums: 8.485, 7.579, 6.664, 5.740, 4.807, 3.864, 2.912, 1.951%.
   - The work **agrees**
4. Initial Index Rates on January 14, 2026, from the feed: 3.76% (5-year CMT) for Harvest 5 and 3.93% (7-year CMT) for Harvest 7.
   - The work **agrees**
5. Harvest specimen, \$50,000: Harvest 5 cash surrender value is \$48,162 at the end of year 1, \$60,391 at year 5 and \$66,117 at year 10. Harvest 7 is \$48,208 at year 1, \$50,851 at year 2, \$67,409 at year 7 and \$71,526 at year 10. The guaranteed minimum is \$44,800 at year 1 and \$55,460 at year 10, and it never governs through year 20.
   - The work **agrees**
6. Orchard Flex specimen, \$3,600 a year: cash surrender value is \$3,412 at year 1, \$17,761 at year 5 and \$37,961 at year 10. The minimum first governs at the end of year 20 (\$80,308 against an account value of \$79,973), and the value is \$107,077 at year 25. The \$30 fee is waived from year 7, when the account value first reaches \$25,000.
   - The work **agrees**
7. Dates and terms carried to the pages: contract date February 1, 2026; guarantee periods end January 31, 2031 (Harvest 5) and January 31, 2033 (Harvest 7); annuity dates February 1, 2061 (Harvest) and February 1, 2076 (Flex); Harvest 7 minimum premium \$15,000; Flex free withdrawal 15%; minimum guaranteed interest rate 1.00%; series code S26.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
