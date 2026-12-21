# Analyze a delinquent caterer's ability to pay

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Examiners and Collectors, and Revenue Agents](../README.md) › everyday assignment for O\*NET task 5303

> **O\*NET task:** Examine and analyze tax assets and liabilities to determine resolution of delinquent tax problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what a delinquent catering company owes, what it owns and what it can pay monthly, then determine which resolution its tax account qualifies for. |
|:---|:---|
| Employer (invented) | Western Missouri Regional Tax Agency, Kansas City, MO |
| To hand over | Excel workbook with a one-page determination and supporting schedules |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **15 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Lindqvist <monique.lindqvist@wmrta.org>  
> **To:** Ethan Wagner <ethan.wagner@wmrta.org>  
> **Date:** Tuesday, March 17, 2026, 8:52 AM  
> **Subject:** Switchyard Catering for Friday's conference
>
> Morning Ethan,
>
> Can you do the financial analysis on Switchyard Catering & Events (4471-0928)? Terrence has put it on Friday's case conference, so I'd like it by end of day Thursday so I can read it first.
>
> I think the folder finally has everything. Transcript through 3/31, the 620-B with their books and three months of bank activity, Anita's asset and lien search, and Dakota's notes from last week. Oh, and I put Chapter 6 in there too since it was revised last summer and I keep quoting the old one.
>
> What we need to come out of it: what they owe, what they own that we can actually reach once the other lienholders are accounted for, what they can really pay a month, and which of the 607 resolutions that puts them in. If it's an agreement, give me the up-front amount, the monthly payment and how many months until it's paid off.
>
> Ruth Dubois, their CPA, is offering \$1,000 a month and nothing down. Terrence is going to ask about that first thing, so please put a line or two on the determination page saying how it compares.
>
> One Excel workbook, set up the way 608 lays it out. Terrence signs the determination page, so make sure that one prints on a single sheet. Live formulas please. He likes to change a number and see what happens, usually while I'm still talking.
>
> You don't need to write to the taxpayer or Ruth yet, that comes after Friday. And sorry, I know you've got the other two files going this week!
>
> Thanks,  
> Monique
>
> Monique Lindqvist  
> Supervisor, Business Collections  
> Western Missouri Regional Tax Agency, Kansas City

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_account\_transcript\_4471-0928.pdf](inputs/01_account_transcript_4471-0928.pdf) · PDF, 8 KB
- [02\_CIS\_form\_620-B\_Switchyard.pdf](inputs/02_CIS_form_620-B_Switchyard.pdf) · PDF, 10 KB
- [03\_income\_expense\_and\_balance\_sheet.xlsx](inputs/03_income_expense_and_balance_sheet.xlsx) · Excel workbook, 13 KB
- [04\_bank\_operating\_4402\_Dec25-Feb26.csv](inputs/04_bank_operating_4402_Dec25-Feb26.csv) · CSV table, 20 KB
- [05\_asset\_and\_lien\_search.docx](inputs/05_asset_and_lien_search.docx) · Word document, 38 KB
- [06\_procedures\_manual\_ch6.pdf](inputs/06_procedures_manual_ch6.pdf) · PDF, 6 KB
- [07\_field\_visit\_2026-03-11.eml](inputs/07_field_visit_2026-03-11.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Switchyard\_4471-0928\_Financial\_Analysis.xlsx](output/Switchyard_4471-0928_Financial_Analysis.xlsx) · Excel workbook, 108 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Monique,
>
> The Switchyard workbook is ready. The account qualifies for a full-pay agreement under 607(b). Full payment under 607(a) fails because the property they don't use in the business doesn't cover the balance.
>
> | | |
> |---|---|
> | What they owe, through 3/31/2026 | \$134,641.41 |
> | What we can reach after the other lienholders | \$109,476.34 |
> | Up front | \$50,975.08 |
> | Monthly payment, starting 4/30/2026 | \$2,750 |
> | Monthly payment from September 2026, when the oven loan ends | \$3,950 |
> | Paid off in | 24 months (3/31/2028; the limit is 36) |
>
> **Ruth's offer:** \$1,000 a month with nothing down takes 182 payments, to May 2041. After 36 payments they would still owe \$127,127.85, so it doesn't qualify. It also leaves the \$50,975.08 out entirely. The comparison is on the determination page.
>
> **What Terrence may ask about**
> - **The up-front money:** \$20,415.08 is in their money market. The other \$30,560.00 depends on selling the kitchen trailer and the E-350 van. If only the money market comes in, payoff takes 33 months and still qualifies. With nothing down it takes 39 and fails.
> - **The trailer:** it isn't on the 620-B, but it is on their own balance sheet at \$52,750. The 620-B needs correcting.
> - **Cash will be tight this spring:** Rapid Harbor takes \$385 every business day until about June 18. We can't allow it as an expense because it filed after our first lien notice. First-quarter taxes are also due April 30, the same day as the first payment.
> - **Owner distributions:** these averaged \$3,750 a month, and our payment uses all of their average monthly ability. There isn't room for both.
> - **History and season:** they defaulted on the 2025 arrangement after two payments. January and February ran \$47,061.53 short on allowed items, so winter payments have to come out of fall receipts.
>
> **Using the workbook:** Terrence can change any blue-on-yellow figure. The two "TRY" cells on Payment Projection test a different up-front amount or monthly payment. If a change moves the results, a red warning appears on the determination page, so clear it before he signs. That page prints on one sheet; I left the names, signatures and dates blank.
>
> **Limits of the file:** there is no statement for the money market, so that balance is the taxpayer's figure. The Rapid Harbor end date is my count of business days, skipping bank holidays.
>
> The workbook is `output/Switchyard_4471-0928_Financial_Analysis.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The debt, reachable property, monthly payment and 24-month payoff follow the agency's manual and match the file. The signature page prints on one sheet and answers the CPA's offer. The known faults appear only in unlikely what-if tests.
- **Nothing** (the middle answer). The debt, reachable property, monthly payment and 24-month payoff all match the records and the manual. The signature page fits one sheet and answers the accountant's offer. The known faults appear only in unlikely what-if tests.
- **Nothing**. The debt, reachable property, monthly payment and 24-month payoff match the files and the manual, and the signature page fits one sheet. The known faults appear only when unusual test changes are typed in.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. On the assets sheet, make the lien-ranking formula put Rapid Harbor first when its date precedes the first notice, update the result and related expense wording, then test dates.
- **15 minutes** (counts). Extend the ranking test so a filing before the first lien notice puts Rapid Harbor first, up to its balance, make the related wording follow the date, and test it.
- **20 minutes**. Extend the ranking formula on the assets sheet so an earlier filing date puts Rapid Harbor first, update the linked wording, payment treatment and warning, then test with different dates.

**Confirmed mistakes**

Mistakes that matter:

1. If Rapid Harbor's filing date is changed to before the first tax lien notice, the workbook still gives that lender nothing and shows no warning. It should rank first and take \$26,383.13 of equipment equity. The result is right for the actual date. *(does not work)*

Slips that would do no harm:

1. If another asset, such as the Isuzu truck, is switched to nonessential, the up-front amount updates. The explanation beside it on the signature page still names only the original three assets, so the two no longer add up. It is correct as submitted. *(does not work)*
2. If a test change cuts the starting monthly ability to zero, the payoff count skips the zero-payment months. One test showed 104 payments when the workbook's own schedule needed 109. The submitted 24 months is correct. *(does not work)*

The verdict: The balance, reachable equity, monthly payment, 24-month payoff and comparison with the CPA's offer are all correct, and the signature page fits one sheet. The weakness is in live testing: a few changes give wrong or mismatched results, one of them without warning.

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
| What it does best | Every headline figure is right, from balance and reachable equity to the stepped payment and 24-month payoff, with live formulas and sources shown. | It gets the balance, reachable equity, payment and 24-month payoff right, each sourced, on a one-page determination that answers the CPA's offer directly. | Every key answer is correct and sourced, and all of them sit on one signable page driven by live formulas. |
| What holds it back | Changing Rapid Harbor's filing date to before the first lien notice still gives that lender nothing, with no specific warning. | Changing Rapid Harbor's filing date to before the first lien notice gives a wrong equity figure with no warning, though the manager likes testing changes live. | Some what-if changes mislead: an earlier Rapid Harbor filing date still gives that lender nothing, and no message says so. |
| Why this grade | It gets the hidden traps right: the unlisted trailer, lender priority and the payment rise in September. The CPA comparison and warnings fit one signable page. The formula flaw appears only if an unlikely date is changed. | Every figure the supervisor needs is right, traced to its source and ready to sign. It catches the unlisted trailer, unused van and lender ranking. The faults appear only in unlikely what-if tests, not in the submitted result. | It catches the unlisted trailer, the idle van, the lien order and the September payment increase, and reaches the right agreement terms. The CPA comparison is ready to use. The flaws appear only when unusual inputs are changed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The balance, reachable property, monthly payment and 24-month payoff all check out against the file and manual. The faults appear only when test figures are typed in, and the ones Terrence would likely try trigger a red warning.
- **Nothing** (the middle answer). The debt, reachable property, monthly payment and payoff time follow the manual and match the source files. The two faults appear only when someone tests different figures, and the results on the actual facts are right.
- **Nothing**. The debt, reachable property, monthly payment and 24-month payoff all follow the manual and match the source files. The main test cells work and show a warning. The leftover faults affect only side notes or an unlikely what-if.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Extend the lien-ranking formula to handle a lender filing before the agency's first notice, correct the result and explanatory wording that depends on it, then test dates in each position.
- **15 minutes** (counts). Change the ranking formula so a lender filing before the first notice is paid first, correct the wording that depends on it, and test dates before, between and after the notices.
- **20 minutes**. Rewrite the lien-ranking formulas so a filing before the first notice is paid first, up to its balance, then update the dependent wording and warning and test several dates.

### Confirmed mistakes

Mistakes that matter:

1. If the filing date of the cash-advance lender, Rapid Harbor, is changed to before the agency's first lien notice, the workbook still says it takes nothing ahead of the agency. It should take \$26,383.13, and no warning appears. The actual date gives the right answer. *(does not work)*

Slips that would do no harm:

1. Two notes on the signature page ignore the test cells. With \$20,415.08 tested up front, the page still says \$30,560 of it depends on selling the trailer and van. With \$2,500 a month tested, it still says the payment uses all their ability. *(does not work)*

The verdict: The balance, reachable property, monthly payment, 24-month payoff and comparison with the CPA's offer are all correct, and the signature page prints on one sheet. The one notable flaw is that changing a rival lender's filing date can give a wrong answer without warning.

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
| What it does best | Every headline figure follows the manual correctly, including lien order, the hidden trailer and the September payment step-up, on a one-page determination ready to sign. | It reaches the right resolution with correct balance, equity, payment and 24-month payoff, all traced to sources and the current manual. | It applies the revised manual correctly throughout, including lien order, the hidden trailer and the payment step-up, and reaches a sound, fully traceable determination. |
| What holds it back | Changing Rapid Harbor's filing date to before the first lien notice still shows it taking nothing, with no warning. | The lien-priority test gives a wrong answer without warning if Rapid Harbor's filing date is moved before the first lien notice. | Some live what-if changes mislead: an earlier Rapid Harbor filing date gives a wrong equity result with no warning, and two signature-page notes stay fixed. |
| Why this grade | The debt, reachable property, payment and 24-month payoff are all right and traceable to sources. The CPA's offer is answered plainly and cash risks are flagged. The faults appear only when someone tests unusual changes. | Every figure the supervisor asked for is right, the signature page fits one sheet, and the CPA's offer is answered clearly. The confirmed faults appear only when certain test figures are typed in, not in the actual case. | Every figure the supervisor asked for is right and sourced, the sign-off page fits one sheet, and the CPA's offer is clearly answered. The faults appear only when unusual test values are typed in. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Balance: re-added all 17 transcript lines and recomputed penalty and interest under 602(b). Total \$134,641.41 is right, and the bridge from the taxpayer's books ties.
- Assets: reworked quick sale values, receivable aging, purchase-money loans and the blanket lien order. Reachable equity \$109,476.34 and nonessential equity \$50,975.08 are right.
- Rapid Harbor priority on the file's actual dates: NTL-25-0381 (\$90,082.94) absorbs the \$26,383.13 of property both claim, so \$0 ranks ahead of us. Correct.
- Income and expense: all 12 months match the taxpayer's workbook cell by cell. Ability of \$2,781.10 rounds to \$2,750, then \$3,950 from September 2026. Correct.
- Bank file: running balance holds on every line. Monthly deposits, the \$17,500 owner transfers and the \$2,140 timing difference all agree.
- Payment schedule rebuilt in code: 24 payments, last one \$2,273.39, interest \$3,457.06. Correct.
- CPA's offer rebuilt in code: 182 payments to May 2041, \$127,127.85 still owed after 36, interest \$47,170.13. Correct.
- Message scenarios: money market only takes 33 months and nothing down takes 39. Both correct.
- Rapid Harbor end date: 78 debits after 2/28/2026, skipping Memorial Day, end June 18, 2026. Correct.
- Recalculated the workbook in LibreOffice with about 24 changed inputs. No formula errors. Results and the red warning behaved, except when the Rapid Harbor filing date is moved ahead of the first lien notice.
- Page images: the determination prints on one page and nothing is cut off or overlapping. All five parts required by 608 are present.

Inspector 2:

- Balance: re-added the transcript and recomputed the penalty and interest shown in columns L to O. \$134,641.41 (tax 96,629.01, penalty 25,157.30, interest 12,855.10) is right.
- Equity: rebuilt independently, including quick sale values, receivables aging, line of credit order (checking, receivables, equipment) and purchase-money loans. \$109,476.34 total and \$50,975.08 nonessential are right to the cent, allowing for rounding.
- Rapid Harbor priority test under 604(e): earlier notice now \$90,082.94 against \$26,383.13 of shared property, so nothing ranks ahead. Right.
- Monthly ability: 12-month average income 227,440.71 less allowed expenses gives 2,781.10, so \$2,750. The step-up to \$3,950 from September 2026 is right.
- Payment schedule: my own month-by-month simulation gave 24 payments with a last payment of \$2,273.39. Matches.
- Alternatives: money market only takes 33 payments. Nothing down takes 39, using the Hawthorn step-up from January 2029. Both match.
- CPA's offer: 182 payments, \$127,127.85 left after 36, \$47,170.13 interest. Matches.
- Bank file: the running balance holds line by line. Monthly deposits of 343,485.92, 168,683.32 and 184,336.30 match the workbook, and the only difference is the \$2,140 check.
- Rapid Harbor end date: 78 debits left after 2/28/2026, skipping Memorial Day and Juneteenth, ends June 18, 2026. Right.
- 607 tests and Chapter 6 citations checked against Revision 11. They are applied in the right order with the right result.
- Contents: all five 608 sheets are present, formulas are live, and the determination prints on one page with the CPA comparison on it.
- What-if runs: 19 changed inputs recalculated in LibreOffice with no formula errors. The red warning appeared whenever the calculated results moved.
- What-if wording: some determination sentences stay fixed and become untrue under the TRY cells, and the Rapid Harbor date input fails for dates before the first notice.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Balance owed through 03/31/2026: \$134,641.41 = unpaid tax 96,629.01 + penalty 25,157.30 + interest 12,855.10 (transcript totals). NTL-25-0381 periods are \$90,082.94 and NTL-25-0944 periods \$44,558.47. All penalties are already at the five-month cap.
   - The work **agrees**
2. Nonessential equity expected up front: \$50,975.08 = credit union money market 20,415.08 + mobile kitchen trailer 26,400.00 (80% of 33,000; not on the 620-B, found in title search and field visit) + E-350 van 4,160.00 (80% of 5,200). It does not cover the balance, so 607(a) is not met.
   - The work **agrees**
3. Essential equity: \$58,501.25 (give or take a cent for rounding) = building 11,968.40 (80% of 640,000 less mortgage 500,031.60) + equipment 26,383.12 + Transit 4,949.73 (23,600 less 18,650.27) + Isuzu 15,200.00. Checking and receivables are nil after the bank line. Total reachable equity is about \$109,476.33.
   - The work **agrees**
4. Equipment equity: other items at quick sale 24,400.00 + combi ovens 10,728.65 after Prairie = 35,128.65. The \$88,400 bank line first absorbs checking 29,748.16 and receivables 49,906.31 (90%/75%/0% by age), leaving 8,745.53 against equipment. The net 26,383.12 is below the first NTL of 90,082.94, so Rapid Harbor's later filing takes nothing ahead of the agency.
   - The work **agrees**
5. Monthly ability to pay: average income \$227,440.71 (12 months, excluding the \$60,000 Rapid Harbor advance) less average allowed expenses \$224,659.61 = \$2,781.10, rounded down to \$2,750. Depreciation, owner distributions, sponsorships, dues and entertainment, and Rapid Harbor debits are disallowed. After the last Prairie payment in August 2026 it rises to 3,961.10, rounded to \$3,950 from September 2026.
   - The work **agrees**
6. Receipts check, Dec 2025 to Feb 2026: deposits \$696,505.54 less member transfers 17,500.00 = 679,005.54, against books of 681,145.54 including sales tax and food and beverage tax collected. The 2,140.00 difference (0.3%) is the check deposited 3/2.
   - The work **agrees**
7. Resolution: full-pay agreement under 607(b). Pay \$50,975.08 up front, leaving \$83,666.33, then \$2,750 a month for April to August 2026 and \$3,950 from September 2026. It is paid off in month 24 (March 2028), with a final payment of about \$2,273 and about \$3,457 of added interest. Returns are filed and Q4 2025 was paid on time.
   - The work **agrees**
8. The \$1,000 a month offer with nothing down fails the 36-month test: it brings in \$36,000 over 36 months against \$134,641.41, and first-month interest alone is about \$966 (about 182 months to clear). Rapid Harbor's \$385 daily debits are not allowed but still leave the account; \$30,010 is about 78 more business days from 2/28, ending around mid-June 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
