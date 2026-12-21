# Build a payoff plan for a bakery

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Loan Officers](../README.md) › everyday assignment for O\*NET task 21637

> **O\*NET task:** Calculate amount of debt and funds available to plan methods of payoff and to estimate time for debt liquidation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what a Dorchester bakery owes nine creditors, what it can pay each month, and when it will be clear, with and without a refinance. |
|:---|:---|
| Employer (invented) | Neponset Community Loan Fund, Boston, MA |
| To hand over | Excel payoff workbook and a two-page Word plan for the borrower |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **47 minutes**, so 93.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 39 minutes, 47 minutes, 50 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 61 minutes; DeepSeek V4.1 Flash: 65 minutes |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#portfolio-servicing** | Neponset Community Loan Fund, Boston | Wednesday, September 16, 2026
>
> **Margaret Gutierrez** 9:06 AM  
> Alejandra, I need a payoff plan for Talbot Avenue Bakehouse, loan 23-0418. Mei Hawkins is two payments behind with us and owes eight other creditors. Logan and I see her Tuesday the 22nd at 10.
>
> **Margaret Gutierrez** 9:08 AM  
> Work out what she owes in total as of September 30, what she can put toward it each month, and the month she is clear of everything except the SBA disaster loan. Plan starts in October. Run it two ways:
> 1. Every creditor stays on its current terms.
> 2. We refinance the Quickwater advance and both cards, closing September 30.
>
> Same monthly limit and payoff order in both. Show me what each one costs her from October 1 and tell me which one you recommend.
>
> **Margaret Gutierrez** 9:11 AM  
> Two things back, please:
> - Excel workbook for the loan file: debt schedule, cash available, both payoff runs month by month, the 12-month cash check, and a side-by-side. Live formulas, so I can change the monthly amount if she pushes back.
> - Word document for Mei, two pages at most, laying out the plan you recommend. She will take it home. If it's the refinance, say it still needs Loan Committee approval. Alan Vandenberg has it on the agenda for the 24th.
>
> **Logan Pierce** 9:15 AM  
> Files are in the folder: creditor statements (one scan packet), her P&L and balance sheet from Gabriel Romero, our loan history, my notes from Monday's visit, and Section 7 of the Servicing Guide. All the statements are after her September payments, except ours.
>
> **Margaret Gutierrez** 9:17 AM  
> End of day Friday is fine. That gives me Monday to read it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NCLF\_Servicing\_Guide\_Sec7\_Payoff\_Plans.pdf](inputs/NCLF_Servicing_Guide_Sec7_Payoff_Plans.pdf) · PDF, 5 KB
- [NCLF\_loan\_history\_23-0418.xlsx](inputs/NCLF_loan_history_23-0418.xlsx) · Excel workbook, 8 KB
- [Talbot\_PL\_and\_balance\_sheet\_Aug2026.xlsx](inputs/Talbot_PL_and_balance_sheet_Aug2026.xlsx) · Excel workbook, 13 KB
- [Talbot\_creditor\_statements\_Sep2026.pdf](inputs/Talbot_creditor_statements_Sep2026.pdf) · PDF, 17 KB · marked "simulated" for this repository
- [Visit\_notes\_Talbot\_2026-09-14.docx](inputs/Visit_notes_Talbot_2026-09-14.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Talbot\_Payoff\_Plan\_for\_Mei\_Hawkins.docx](output/Talbot_Payoff_Plan_for_Mei_Hawkins.docx) · Word document, 39 KB
- [Talbot\_Payoff\_Plan\_Workbook\_23-0418.xlsx](output/Talbot_Payoff_Plan_Workbook_23-0418.xlsx) · Excel workbook, 97 KB

Talbot\_Payoff\_Plan\_for\_Mei\_Hawkins.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Talbot_Payoff_Plan_for_Mei_Hawkins.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Talbot_Payoff_Plan_for_Mei_Hawkins.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Margaret, the workbook and Mei's two-page handout are ready. I recommend the refinance: it is the only run that passes the Section 7 cash test. It still needs Loan Committee approval on the 24th, and the handout says so at the top.
>
> - **What she owes September 30:** \$225,188, of which \$47,215 is the SBA loan. That is after she brings our loan current with \$3,109.44 from her operating account. She can cover that and still keep the one-payroll reserve of \$15,341. Before the catch-up, the total is \$228,298.
> - **What she can pay:** \$8,500 a month on all debt together.
>
> | | Current terms | Refinance |
> |---|---|---|
> | Clear of all but the SBA loan | August 2028 | September 2028 |
> | Most she pays in one month | \$13,456 | \$8,500 |
> | Months over \$8,500 | 5 (October–February) | 0 |
> | Lowest month-end cash, first 12 months | \$11,943 (March) | \$25,175 (October) |
> | Interest and fees from October 1, net of the Quickwater discount | \$15,479 | \$13,656 |
> | Total paid from October 1, excluding SBA | \$193,452 | \$191,630 |
>
> The refinance is \$57,900 at 9.75% for 36 months, or \$1,861.48 a month. It finishes a month later and saves her about \$1,823. The main reason to do it is that current terms take her below the payroll reserve in February and March.
>
> **Before Tuesday and the 24th:**
> - **The Quickwater deadline is tight.** The 10% discount needs one wire by October 2. If we miss it, the loan grows to about \$61,200. The refinance then costs about \$2,150 more than current terms, though it still fits the \$8,500.
> - **If Committee declines, there is no fallback that works.** Current terms fail unless a creditor, most likely Quickwater, agrees to take less.
> - **Our exposure doubles,** from \$56,303 to \$114,203.
> - **If Mei pushes back,** \$8,000 a month finishes in October 2028 and \$7,500 in December 2028. Below about \$7,000, the 36-month loan no longer fits. Type any amount in the outlined cell on the first sheet of the workbook to test it.
> - **The SBA loan has a balance left at the end.** At \$244 a month, about \$2,976 is still due when the note ends in June 2050. The handout tells her this.
>
> **My assumptions:**
> - In the current-terms run, creditors get their full required payments even when the total is over \$8,500.
> - The \$13.39 left from rounding the loan up goes back to her account.
> - The handout is dated September 22, the day you meet.
>
> Files are in output/:
> - Talbot_Payoff_Plan_Workbook_23-0418.xlsx
> - Talbot_Payoff_Plan_for_Mei_Hawkins.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 3 | 3 |
| Without it | 25 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The monthly payment, payoff date, new loan terms and recommendation are sound, and the workbook recalculates properly. The faults are small: savings are slightly understated, and card balances come from the latest statements. None changes what anyone would do.
- **Nothing** (the middle answer). The monthly amount, payoff dates, loan terms and cash test all hold up. The slips are small: savings are understated by a few hundred dollars, and no payment, date or recommendation changes.
- **Nothing**. The monthly payment, loan size, finish date and winter cash test all hold up. The flaws are a few hundred dollars, mostly understate the refinance's advantage, and would not change the recommendation or what Mei does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Start the current-terms run from the September 30 card balances, count the \$380 on both sides, correct the workbook note, and change Mei's letter to about \$2,350.
- **25 minutes** (counts). Start the current-terms run from the September 30 card payoff figures, count the \$380 in both cost columns, correct the note, and change \$1,820 to about \$2,350 in Mei's letter.
- **35 minutes**. Start both options from card balances that include September interest, recalculate the stay-as-is option and comparison, and correct the saving to about \$2,350 in the workbook and Mei's letter.

**Confirmed mistakes**

Mistakes that matter:

1. The cost comparison charges \$380 of September card interest to the refinance only, though she owes it either way. Both files say refinancing saves about \$1,820; on equal starting balances it saves about \$2,350. The recommendation does not change. *(fact or figure)*

Slips that would do no harm:

1. The total owed 'on September 30' uses card balances from September 9 statements. The card companies' own September 30 figures are \$380 higher, so the total should be \$225,568.79 after the catch-up payment, not \$225,188.42. *(fact or figure)*
2. The workbook's 'Plan works' test checks payments against whatever amount is typed in, not the lender's \$8,500 limit. Typing \$9,000 still gives 'Yes' and a recommendation, although a warning does appear beside the input. *(does not work)*
3. The letter says missing Quickwater's October 2 deadline would cost Mei 'up to \$3,172 more'. The new loan would also grow, adding fee and interest, so the workbook's own figures put the extra cost at about \$3,970. *(fact or figure)*
4. The letter's payment table lists the SBA loan as 'Paid off' in June 2050. That is only the date the loan falls due; about \$2,976 would still be owed, as the sentence below the table says. *(wording)*

The verdict: The plan is sound: the \$8,500 monthly amount, new loan terms, September 2028 payoff date and refinance recommendation all check out. Its main fault is an uneven comparison that understates the refinance saving by about \$530; the other slips are small.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It correctly works out the \$8,500 limit, payoff order, refinance loan and winter cash test in a live workbook, and gives Mei a clear two-page plan. | It gets the \$8,500 limit, payoff order, loan terms and September 2028 date right, in a live workbook and a clear two-page letter. | It applies the lender's own rules correctly, reaching the right \$8,500 limit, loan size, payoff dates and recommendation in a live, checkable workbook. |
| What holds it back | The cost comparison charges \$380 of September card interest to the refinance only, so the stated saving of \$1,820 should be about \$2,350. | The side-by-side charges \$380 of September card interest to the refinance only, so the stated saving of \$1,820 should be about \$2,350. | The cost comparison charges \$380 of September card interest to the refinance only, so the stated saving of \$1,820 is about \$530 too low. |
| Why this grade | The monthly amount, payoff dates, loan size and recommendation are right and follow the lender's guide. The errors understate the refinance's saving but change no decision. Most loan officers would make more or larger mistakes on this file. | The monthly amount, payoff date, cash check and recommendation are sound, and both files are ready to use. The cost error understates the refinance's saving, so it misleads no one into a worse choice. | Everything requested is here and usable, and it avoids traps many would miss, such as the oven loan where paying early saves nothing. The cost saving is understated, but the recommendation, payments and dates hold. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The monthly amount, new loan, payoff dates and recommendation hold up. The known slips are small, mostly disclosed, and change nobody's decision. The cover message already warns that missing the October 2 deadline makes refinancing dearer.
- **Nothing** (the middle answer). The monthly amount, payoff dates, new loan and recommendation hold up. The errors are small and change no decision. The refinance is still the only workable option, and the message warns Margaret what missing the Quickwater deadline costs.
- **Nothing**. The monthly amount, loan size, payment split and payoff dates are sound. The faults are a few hundred dollars or loose wording. None changes the recommendation, and the covering message already warns of the real cost of missing the deadline.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **39 minutes**
  - Rerun the workbook with a late Quickwater payment, then rewrite the handout's warning with the bigger loan, the added cost and that refinancing then costs more than current terms. (12 minutes)
  - Enter both cards at their September 30 payoff amounts in the debt schedule, then correct the card balances, totals and related notes in the workbook, handout and message. (15 minutes)
  - Start current terms from those same card payoffs, remove the now-empty card interest line, refresh the typed-in cost figures, and correct costs and savings in the handout and message. (12 minutes)
- **47 minutes** (counts)
  - Rerun the workbook with a late wire date, then rewrite the handout's deadline warning: loan \$3,300 bigger, about \$3,970 more in total, costing more than current terms. (15 minutes)
  - Replace both card balances with the lenders' September 30 payoff figures in the debt schedule, then correct the card lines, totals and related notes in workbook, handout and message. (20 minutes)
  - With both options now starting from the same card balances, remove the leftover card-interest line, refresh the typed-in cost table, and update costs and savings in handout and message. (12 minutes)
- **50 minutes**
  - Run the workbook with a late Quickwater payment, then rewrite the handout bullet: loan up \$3,300, total cost up about \$3,970, making refinancing dearer than current terms by about \$1,620. (15 minutes)
  - Enter the September 30 card payoffs (\$18,462.17 and \$9,718.44) as the balances owed, then correct the card lines, totals and notes in the workbook, handout and message. (20 minutes)
  - Start both options from the same September 30 card balances, remove the separate card-interest line, refresh the typed-in cost figures, and correct the costs and savings in handout and message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Mei's handout says missing Quickwater's October 2 deadline means owing "up to \$3,172 more". The new loan would grow by \$3,300 and her total cost by about \$3,970. The refinance would then cost more than current terms, which the handout never says. *(fact or figure)*
2. The total owed at September 30 uses card balances from September 9 statements, leaving out three weeks of interest. It is \$380 too low in the workbook, handout and message: \$225,188 after the catch-up payment should be \$225,569. *(fact or figure)*
3. The cost comparison starts the cards at the older, lower balance under current terms but at the full September 30 payoff under the refinance. Current terms really cost about \$193,979, so refinancing saves about \$2,350, not the \$1,820 stated. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's "Plan works" test compares payments with whatever amount is typed in, not the \$8,500 limit. At \$9,000 it still says "Yes" and recommends the refinance, though a separate over-limit warning does appear. *(does not work)*
2. The handout's payment table lists the SBA loan as paid off in June 2050. That is only when the loan term ends; about \$2,976 would still be due, as the handout's own sentence below the table says. *(fact or figure)*
3. The workbook's check that the NCLF balance matches the loan history can never fail, because it compares the typed balance with a figure worked out from itself. The balance now in the file is correct. *(does not work)*

The verdict: The \$8,500 limit, refinance recommendation and September 2028 payoff date are sound, and the workbook recalculates properly. But the debt total is \$380 low, the refinance saving is understated by about \$530, and Mei's handout understates the cost of missing Quickwater's deadline.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It applies the lender's rules correctly to nine debts, giving a sound \$8,500 limit, payoff dates, winter cash test and a well-supported refinance recommendation. | It applies the fund's payoff rules correctly in a live workbook and reaches a sound recommendation, explained in a plain two-page handout. | It applies the lender's own rules correctly in a live workbook and reaches a well-supported refinance recommendation with exact monthly payments. |
| What holds it back | Mei's handout understates what missing the October 2 Quickwater deadline costs, and card balances omit \$380 of September interest. | The handout understates what missing Quickwater's October 2 deadline would cost Mei, and September card interest is left out of the total owed. | Mei's handout understates the cost of missing the Quickwater deadline and never says the refinance would then cost more than current terms. |
| Why this grade | The limit, payoff months and recommendation are right, and the live workbook and two-page handout are ready to use. The errors are small or fixed with one sentence, and none changes the decision. | The monthly limit, loan size, payoff months and recommendation all hold up. The errors are a few hundred dollars on \$225,000 and one understated warning, which the cover message largely corrects for Margaret. Most professionals would slip more. | The monthly limit, payoff dates, cash test and recommendation all hold up. The \$380 card-interest gap and the soft deadline warning need a quick fix but change no decision. Most professionals would make larger slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt cash available, limit and reserve from the P&L: average \$10,256.61, limit \$8,500, payroll reserve \$15,341.47. All match.
- Checked all nine balances, rates, payments and payoff quotes against the statements and loan history. Total \$225,188.42 (\$228,297.86 before catch-up) matches.
- Rebuilt both payoff runs month by month in separate code. Current terms: Aug 2028, cost \$15,478.61, total paid \$193,452.43. Refinance: Sep 2028, cost \$13,655.92, total paid \$191,629.74. All match.
- Refinance loan sizing and term test: payoffs \$56,728.61 / 0.98 rounds up to \$57,900; 36 months at 9.75% is \$1,861.48. Correct under Guide 7.7.
- 12-month cash check: lows of \$11,943.02 (March, current terms) and \$25,175.32 (October, refinance), with the rent step and Tidewater in the right months. Matches.
- SBA balance left at June 2050: \$2,976.13. Matches.
- Recalculated the workbook at \$6,000, \$6,500, \$6,900, \$7,000, \$7,500, \$8,000, \$9,000 and \$14,000. The runs follow the typed amount, no formula errors, and the fixed sensitivity table is right. The pass/fail row ignores the Guide limit at \$9,000.
- Set the wire date to October 5: loan becomes \$61,200 and refinance cost becomes \$17,627.82, which is \$2,149 more than current terms. This matches message.md but not the handout's wording.
- Handout split table: every column adds to its total and agrees with Run B. The \$2,300-a-month cushion is confirmed (\$2,320.74).
- Source P&L sheet compared cell by cell with the bookkeeper's file: no differences.
- Viewed the handout and workbook page images: handout is two pages, legible, with the Committee approval notice at the top.

Inspector 2:

- Cash available and monthly limit rebuilt from the P&L: average \$10,256.61, divided by 1.20 = \$8,547.18, rounded down to \$8,500. Matches.
- Reserve \$15,341.47, catch-up \$3,109.44 and opening cash \$20,761.00 recomputed. All match.
- Balances, payoff figures, rates, payments and end dates for all nine creditors traced to the statements and loan history. All match; total \$225,188.42.
- Run A simulated independently in Python: clear August 2028, interest \$15,478.61, total paid \$193,452.43. Matches to the cent.
- Run B simulated independently: \$57,900 over 36 months at \$1,861.48, clear September 2028, cost \$13,655.92, total paid \$191,629.74. Matches to the cent.
- 12-month cash check rebuilt: lowest A \$11,943.02 (March), lowest B \$25,175.32 (October). Matches. The \$2,300 a month sales cushion also holds.
- Workbook recalculated at \$6,300, \$6,400, \$6,900, \$7,000, \$7,500, \$8,000, \$9,000 and \$14,000. The loan term, dates and warnings respond correctly, with no formula errors. The fixed what-if table matches.
- Quickwater wire date set to October 5: loan \$61,200, payment \$1,967.58, Run B cost \$17,627.82. This agrees with the cover message but not with the handout's wording.
- Handout payment table checked month by month. All splits and totals are right, it fits two pages, and the Loan Committee notice is prominent.
- Workbook checks tested by putting a wrong NCLF balance in. The tie-out to loan history still showed OK.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 61 minutes**. The recommendation is supported, but the starting balances, comparison and borrower disclosures need correction. The interactive workbook can also incorrectly endorse a plan above the lender’s limit.
  - Correct the September 30 card balances, rerun the current-terms plan, and update the debt totals and cost comparison in both files. (40 minutes)
  - Make the workbook’s pass test and recommendation respect the \$8,500 limit when a higher amount is entered. (10 minutes)
  - Correct the letter’s late-Quickwater estimate to include the larger refinance fee and interest. (8 minutes)
  - Show June 2050 as the SBA loan’s maturity, not its payoff date, in the letter’s table. (3 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 65 minutes**. The plan and refinance recommendation are sound, but confirmed errors in the borrower letter and workbook (September 30 balances, total owed, saving, deadline cost, SBA label, over-limit test) must be fixed before issue.
  - In both files, use the 30 September card payoff figures: Visa \$18,462.17, Mastercard \$9,718.44, total owed \$225,568.79 (not \$225,188.42). (20 minutes)
  - Recalculate both runs from those equal card balances and change the stated refinance saving from about \$1,820 to about \$2,350 in the workbook and letter; update the what-if cost figures. (15 minutes)
  - Make the workbook's 'Plan works' test and recommendation reject any monthly amount above the \$8,500 Guide limit, so typing \$9,000 gives No. (15 minutes)
  - Correct the letter's lost-discount warning to about \$3,970 more, not up to \$3,172, and call the \$3,172 a discount. (10 minutes)
  - Change the SBA row in the letter's payment table so June 2050 shows the about \$2,976 still due, not 'Paid off'. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total debt at September 30, 2026 is \$228,678.23: NCLF \$59,412.77 (\$56,303.33 principal after catch-up plus \$3,109.44 past due: two payments of \$1,480.69 and two late charges of \$74.03), oven \$27,189.12, van \$14,024.61, flour supplier \$12,000.00, MA DOR \$8,936.52, SBA EIDL \$47,214.60, Quickwater \$31,720.00, Visa \$18,462.17, Mastercard \$9,718.44. After the catch-up payment it is \$225,568.79. The oven payoff figure of \$29,774.91 is shown separately.
   - The work **differs, and the work is wrong**: Work uses September 9 card balances, so totals are \$380.37 low: \$228,297.86 before catch-up, \$225,188.42 after.
2. Average monthly cash available is \$10,256.61: net income \$162,919.27 + interest \$17,848.27 + merchant advance cost \$8,901.82 + depreciation \$17,760.00 - insurance recovery \$9,200 + freezer repair \$6,850 - lost Tidewater account \$19,000 (10 months x \$1,900) - rent step \$5,400 - owner's draw \$57,600 = \$123,079.36, divided by 12. Divided by 1.20 that is \$8,547.18, so the monthly limit is \$8,500.
   - The work **agrees**
3. Reserve is \$15,341.47 (wages and payroll taxes \$398,878.15 / 26). Cash of \$23,870.44 less the reserve leaves \$8,528.97, enough to pay the \$3,109.44 arrears; \$20,761.00 stays in the account at the start of the plan.
   - The work **agrees**
4. Refinance Loan: payoffs are Quickwater at 90% \$28,548.00 + cards \$18,462.17 and \$9,718.44 = \$56,728.61; divided by 0.98 and rounded up gives \$57,900 (fee \$1,158). At 9.75% the 36-month payment is \$1,861.48; all required payments then total \$6,996.77, within \$8,500, so 36 months is the term. \$1,503.23 a month is left for extra payoff.
   - The work **agrees**
5. Run 1 (current terms): required payments are \$13,116 in October, \$12,436 in November, \$13,456 in December, \$12,436 in January and \$10,156 in February, all over the \$8,500 limit until Quickwater ends February 18, 2027. Cash falls below the reserve in February (about \$13,180) and March 2027 (about \$11,940). On paper it clears everything but the EIDL in August 2028 (23 months), when the oven contract ends.
   - The work **agrees**
6. Run 2 (refinance): \$8,500 every month from October 2026, clear of everything but the EIDL in September 2028 (24 months), with a final month of about \$1,986. Order cleared: MA DOR February 2027, flour supplier September 2027, Refinance Loan March 2028, oven August 2028, our term loan and the van September 2028. Lowest month-end cash in the first 12 months is about \$25,180 (October 2026), so the cash check passes.
   - The work **agrees**
7. Cost from October 1, leaving out the EIDL: run 1 pays about \$193,979 in total, including about \$15,625 interest; run 2 pays about \$191,630, including about \$15,276 interest and the \$1,158 fee, less the \$3,172 Quickwater discount. The refinance costs about \$2,350 less. It is the recommendation, subject to Loan Committee approval on September 24, because it is the only run that stays within the limit and the reserve, even though it ends one month later.
   - The work **differs, and the work is wrong**: Current-terms run omits September card interest: \$193,452 should be \$193,979, so the saving is about \$2,350, not \$1,823.
8. The EIDL stays on schedule at \$244 a month, with about \$44,800 still owed in September 2028 and note maturity June 19, 2050. Extra money does not go to the flour supplier (no interest) or the oven contract (extra payments do not reduce the balance).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
