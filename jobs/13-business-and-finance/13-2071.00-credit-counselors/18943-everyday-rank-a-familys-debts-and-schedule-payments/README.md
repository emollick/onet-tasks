# Rank a family's debts and schedule payments

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Credit Counselors](../README.md) › everyday assignment for O\*NET task 18943

> **O\*NET task:** Prioritize client debt repayment to avoid dire consequences, such as bankruptcy or foreclosure or to reduce overall costs, such as by paying high-interest or short-term loans first.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rank fifteen debts of a family that has fallen behind, and schedule every payment from July 21 to October 30 within the cash they have. |
|:---|:---|
| Employer (invented) | Cumberland Bend Employee Assistance Services, Nashville, TN |
| To hand over | Excel workbook with a ranked debt priority list and a dated payment schedule |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **40 minutes**, so 88.9% of a person's time is saved (three judges: nothing, nothing, 40 minutes; three more on the confirmed mistake: 40 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **TO:** Folake Nakamura, Financial Counselor  
> **FROM:** Laura Mensah, Director of Financial Counseling, Cumberland Bend Employee Assistance Services (lmensah@cumberlandbendeap.com)  
> **DATE:** July 20, 2026  
> **RE:** Debt priority schedule, case CB-26-0417 (Ruiz / Robertson)
>
> Harold Ruiz and Madison Robertson see you at 4:00 tomorrow. They have back pay in the bank and fifteen debts, and they cannot pay everyone. I want their debt priority schedule by noon tomorrow so I can read it before they arrive. They will make the first payments from your office that afternoon.
>
> Send one Excel workbook, two sheets, in the form set by CS-7:
>
> 1. **Priority list.** All fifteen debts, ranked 1 to 15. "High interest" is not a reason. Say what happens on this debt, and when.
> 2. **Payment schedule.** Every payment from July 21 through October 30, 2026, by date and creditor, with the running balance.
>
> Requirements:
>
> - The \$5,986.40 on hand and the \$1,450.00 each payday are settled. Do not reopen the budget.
> - The account never drops below \$150.00.
> - They are keeping the house and both vehicles, and they have declined a debt management plan. Work inside those decisions.
> - Amounts are to the cent and come from the creditors' papers. If a figure changes with the payment date, use the figure for the date you schedule.
> - Someone will have to wait. Name who, how far behind they will get, and when they are caught up.
> - The clients take this home. They must be able to follow it on October 2 without calling you.
>
> No cover memo. Name the file CB-26-0417_priority_schedule.xlsx.
>
> Marilyn's intake record, her creditor list, the scanned creditor papers and CS-7 are attached.
>
> L.M.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_intake\_record.docx](inputs/01_intake_record.docx) · Word document, 38 KB
- [02\_creditor\_papers.pdf](inputs/02_creditor_papers.pdf) · PDF, 29 KB · marked "simulated" for this repository
- [03\_creditor\_list.xlsx](inputs/03_creditor_list.xlsx) · Excel workbook, 8 KB
- [04\_CS-7\_debt\_priority\_schedules.docx](inputs/04_CS-7_debt_priority_schedules.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CB-26-0417\_priority\_schedule.xlsx](output/CB-26-0417_priority_schedule.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The priority schedule for Ruiz / Robertson is done: one workbook, two sheets, in the CS-7 form. The running balances and totals are live formulas. The account ends at \$150.00 and never goes below it.
>
> **First payments, July 21 (from the office)**
>
> | Creditor | Amount |
> |---|---|
> | Old Hickory (house) | \$4,315.50 |
> | Volunteer State (truck) | \$858.48 |
> | Midstate Electric | \$312.46 |
> | Parkline (furniture) | \$35.00 |
>
> The \$464.96 left over has to stay in the account. The Civic title (\$1,464.00) comes out of the July 24 payday, along with the IRS and BrightPath debits.
>
> **Who waits**
> - **Harpeth River Visa:** The July 22 minimum is paid August 21, 30 days late. They are never more than one \$162.00 minimum behind, and they are caught up October 16. Paying it on July 21 would leave the account \$31.08 under the floor on July 24.
> - **Ellery's:** They get nothing until September 4. The most they fall behind is \$180.00, with the oldest minimum 99 days late. They are caught up October 16, ahead of the November 24 charge-off.
> - **Palisade Ridge and Cheyenne Stevens:** They get nothing in this period. The reasons are on the list.
>
> By October 30 the title loan, electric, BrightPath and Parkline are paid off, and the house is paid through November.
>
> **Judgment calls to check**
> - **BrightPath:** On August 21 I leave \$5.50 owing, which the September 4 debit clears for \$0.59 in fees. Paying it off that day would leave the Visa short of its minimum.
> - **Card minimums:** I assumed they stay at \$162.00 and \$45.00. Card interest and late fees are left out, as CS-7 requires. The \$387.57 extra to Ellery's on October 16 can absorb late fees, and the clients' notes explain how.
> - **Extra money in October:** It goes to Ellery's, which has the highest rate left.
>
> **To raise at 4:00**
> - **Court agreement:** Harold's first \$160.00 can only be paid on August 21, the deadline itself. He should sign the order at the session and mail it by August 7. He should also plan to be in court August 26 unless the lawyer excuses him in writing.
> - **Debit card limit:** Madison should ask her bank whether her card allows \$1,464.00 in one day.
>
> The workbook is `output/CB-26-0417_priority_schedule.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All fifteen debts are ranked with sound reasons. Amounts match the creditors' papers for the dates chosen, the account never drops below \$150.00, every serious deadline is met, and the family can follow it at home.
- **Nothing** (counts). All fifteen debts are ranked with specific reasons, amounts match the creditors' papers, every urgent deadline is met, and the account never falls below \$150. Who waits is clear, and the couple can follow it at home.
- **Nothing**. All fifteen debts are ranked with real consequences and dates. Payments match the creditors' papers, the account never drops below \$150, and it says clearly who waits and until when. The couple can follow it by themselves.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A sound, ready-to-use plan: it protects the house, both vehicles, power and wages on time. The figures match the creditors' papers, the account never falls below \$150.00, and it says plainly who waits and until when. No real mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | about the same |
| What it does best | Every payment is dated, exact to the cent and tied to the creditor's own deadline, and the account never falls below \$150.00. | Every payment is timed to the right deadline and price, the account never drops below \$150.00, and each ranking reason is specific to that debt. | Every dated payment ties to the creditors' papers, saves the house, both vehicles and the power, and never drops the account below \$150.00. |
| What holds it back | It is wordy for a take-home sheet: nine printed pages, with the October 16 card instructions tucked into notes at the end. | It is dense for a take-home sheet: nine printed pages, long cells, and several odd split amounts to Ellery's that clients may find hard to follow. | It lets the Visa run late three months in a row to clear the flex loan faster, without weighing the possible late fees. |
| Why this grade | It protects the house, truck, power and car in time, gets the changing payoff figures and daily fees right, and says plainly who waits and until when. Most counselors would slip somewhere on these details. | The house, truck, power and car are protected on time and at the lowest price. The figures match the creditors' papers, and those who wait are named with catch-up dates. Most counselors would slip somewhere in this puzzle. | The sums are right to the cent, urgent debts are paid before their deadlines, and the plan says plainly who waits and until when. The couple could follow any payday alone. Few counselors would be this exact. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every urgent debt is paid on time, amounts match the creditors' papers, and the balance never drops below \$150. Clearing the costliest loan before the Visa is a defensible choice, and the late Visa payments and possible fees are disclosed.
- **Nothing** (the middle answer). The urgent payments, dates and balances match the creditors' papers, and the clients can follow it. Clearing the very expensive loan before the Visa is a defensible choice, and the late payments and possible fees are shown.
- **40 minutes**. The urgent debts, amounts and dates are right and clear. But the plan makes the couple late on the Visa twice more when they have the money, risking up to \$80 in fees to save much less, without telling them.
  - Pay the August Visa minimum on August 21 from the extra flex loan money, then update later payments, catch-up dates, reasons and notes on both sheets. (40 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Pay August's Visa minimum on August 21 by cutting the extra flex loan payment, then rework later payments, balances, catch-up dates and explanations on both sheets and in the message.
- **40 minutes** (counts). Pay both the July and August Visa minimums on August 21, shrink the extra flex loan payment, then rework later payments, balances, catch-up dates and explanations on both sheets.
- **45 minutes**. Pay August's Visa minimum on August 21 from the extra flex loan money, then rework later flex, Visa and Ellery's payments, balances, catch-up dates, explanations and the message to match.

### Confirmed mistakes

Mistakes that matter:

1. On August 21 the plan sends \$520.68 extra to the flex loan and skips the Visa minimum due next day, making two more payments late. It explains only July's lateness, never saying this is a choice risking up to \$80 in fees to save about \$40. *(reasoning or advice)*

The verdict: An accurate, easy-to-follow plan that protects the house, vehicles, power and wages and never drops below \$150. Its one weakness is not telling the clients or director that the later Visa late payments are a choice, not forced by lack of money.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It secures the house, both vehicles, power and court deadline on the right dates, with exact amounts and a balance that never breaks \$150. | Every deadline that could cost the house, truck, power, car or wages is met, to the cent, with the account never below \$150.00. | Every urgent deadline is met to the cent, the \$150.00 floor holds, and each payday has plain instructions the clients can follow alone. |
| What holds it back | On August 21 it sends \$520.68 extra to the flex loan while leaving the Visa late again, without saying this is a choice with fee risk. | On August 21 it prepays the flex loan instead of the Visa minimum due next day, risking late fees without saying this is a choice. | On August 21 it sends \$520.68 extra to the flex loan while leaving the Visa late twice more, without saying this is a choice. |
| Why this grade | All fifteen debts are ranked with real consequences and dates, the cash timing works to the cent, and the family can follow it at home. One debatable, under-explained choice keeps the Visa late longer than necessary. | All fifteen debts are ranked with real dates and consequences, the cash works, and the clients can follow it at home. Letting the Visa run late in August is a modest, fixable misjudgment that threatens nothing essential. | The house, truck, power, Civic and paycheck are all protected on the right dates with correct amounts. The avoidable Visa lateness could cost up to \$80 in fees and should be questioned, but the plan is usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole cash flow from \$5,986.40 plus 8 x \$1,450.00: every running balance matches, the lowest balance is \$150.00, total out is \$17,436.40, and the per-creditor totals agree.
- Checked all 15 balances, APRs, last-four digits, phone numbers, deadlines and cure amounts against the creditor papers, creditor list and intake record: no errors found.
- Recomputed the BrightPath daily fee at 0.76575% (75.04, 60.70, 58.55, 0.59) and the principal after each payment: correct.
- Checked the payoff, cure and late-charge figures for the date each payment is scheduled (house \$4,315.50, truck \$858.48, title \$1,464.00, Parkline \$570.00): correct.
- Checked the late-charge grace windows, 120-day, 60-day and 99-day counts, the Ellery's arrears allocation and the \$408.66 and \$387.57 figures: correct.
- Tested the claim that paying the Visa on July 21 breaks the floor by \$31.08 on July 24: true.
- Tested whether the August and September Visa minimums also had to be late: they did not. The August 21 money was enough to bring the Visa current.
- Checked CS-7 form: two sheets, required columns, live formulas, left-out line and totals by creditor are all present.
- Viewed all nine page images: no cut-off, overlapping or unreadable text.

Inspector 2:

- Recomputed all 44 schedule rows: running balance, totals (\$17,586.40 in, \$17,436.40 out, \$150.00 left) and the lowest balance of \$150.00 are right, and the formulas are live.
- Checked each amount against the creditor papers: mortgage cure \$4,315.50, truck \$858.48, electric \$312.46, title \$1,464.00, Parkline \$35/\$35/\$570. All are right for the dates scheduled.
- Recalculated BrightPath at 0.76575% a day: \$95.04, \$80.70, \$78.55 and \$6.09, and the principal after each payment, are all right.
- Checked grace periods and deadlines for the mortgage, truck, Broadmoor, Parkline, IRS and title loan. All are met.
- Tested whether the July Visa minimum could be paid earlier. July 21 would leave the account \$31.08 under the floor on July 24, and August 7 has only \$101.62 spare, so August 21 is the earliest date.
- Tested whether the August Visa minimum could be paid on time on August 21. It can, and the rest of the plan still works.
- Checked Ellery's arrears: \$180.00 peak, 99 days late, caught up October 16, 39 days before November 24. All are right.
- Compared balances, APRs, last four digits, phone numbers and the store address with the inputs. No errors found.
- Checked the CS-7 form: columns, 15 ranks, totals by creditor, the left-out line and privacy. All are present.
- Viewed all nine page images. The text is readable and nothing is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. First payments on July 21 from the \$5,986.40: mortgage cure \$4,315.50 (July 17-31 figure; waiting to August makes it \$5,701.90), truck \$858.48 (by July 22; \$879.42 after) and electric \$312.46 (before July 29 disconnection). Total \$5,486.44, leaving \$499.96. These three rank at the top (order among them is judgment; mortgage first is usual).
   - The work **agrees**
2. Title pledge on the Civic is redeemed in full for \$1,464.00 from the July 24 payday, because maturity on August 5 falls before the August 7 payday. Renewing would cost \$324.00 for 30 more days and keep the car at risk. It goes ahead of paying off the flex loan, which has a slightly higher APR (279.50% against 267.67%) but is unsecured.
   - The work **agrees**
3. IRS agreement \$75.00 (July 28, August 28, September 28, October 28, total \$300.00) and Broadmoor agreed order \$160.00 (August 21, then by September 21 and October 21, total \$480.00) are never missed: one risks levy, the other judgment on August 26 and wage garnishment.
   - The work **agrees**
4. Flex loan is paid off on the August 21 payday. With minimums only, \$95.04 on July 24 (14 days x 0.76575% x \$700.00 = \$75.04, plus \$20.00) and \$92.90 on August 7 (principal \$680.00), the payoff is \$730.76 (principal \$660.00 plus \$70.76; a cent either way for rounding). Putting spare cash on it earlier is better and fits CS-7 rule 7: \$208.85 on July 24 and \$80.70 on August 7 leave a payoff of \$604.74. Either way some July 24 cash must be carried, because the August 7 mortgage and flex debit together exceed \$1,450.00.
   - The work **differs, and the work is right**: Leaves \$5.50 on August 21, cleared September 4 for \$0.59 in fees, so one Visa minimum can be paid.
5. Parkline furniture: \$35.00 from July 24, \$35.00 from August 21, \$570.00 on September 18, the last payday before the promotion expires September 25. Total \$640.00; avoids \$294.86 of deferred interest.
   - The work **agrees**
6. Regular secured payments stay on time: mortgage \$1,386.40 on August 7, September 4, October 2 and October 30 (for November 1); truck \$418.77 on August 21, September 18 and October 16, each within the 10-day grace period. Over the period the mortgage gets \$9,861.10 and the truck \$2,114.79.
   - The work **agrees**
7. The Visa and Ellery's card wait. Paying the Visa minimum due July 22 does not fit the \$150.00 floor. A workable path: Visa \$162.00 on September 4 (before it is 60 days late on September 20), \$162.00 on September 18, \$324.00 on October 16; Ellery's starts September 18 and is current by October 16, before the November 24 charge-off. Most behind: Visa \$324.00 (two minimums), Ellery's \$180.00 (four minimums). Spare cash after that goes to Ellery's, the highest remaining APR at 31.99%. Timing between the two cards may vary.
   - The work **differs, and the work is right**: Visa starts August 21 and stays one minimum behind, not two; both cards are still caught up October 16.
8. Nothing is paid in the period to the hospital (on hold, assistance application), student loans (forbearance to October 31), Cheyenne Stevens or Palisade Ridge (last payment February 11, 2019, past Tennessee's six-year limit; not even the \$25.00). The 401(k) loan continues by payroll and is not in the schedule. Money in is \$5,986.40 + 8 x \$1,450.00 = \$17,586.40; with the floor kept, up to \$17,436.40 is paid out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
