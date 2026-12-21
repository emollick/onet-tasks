# Post insurance payment and prepare patient statements

[All jobs](../../../README.md) › [Health support](../../README.md) › [Dental Assistants](../README.md) › everyday assignment for O\*NET task 563

> **O\*NET task:** Schedule appointments, prepare bills and receive payment for dental services, complete insurance forms, and maintain records, manually or using computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post a dental insurer's bulk payment and recent patient payments to 15 family accounts, then prepare the bills for patients who still owe. |
|:---|:---|
| Employer (invented) | Picacho Regional Health Dental Clinic, Las Cruces, NM |
| To hand over | Excel posting batch and PDF of patient statements |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Dental front desk chat, Tuesday, November 17, 2026**
>
> **Bradley Ramos** 10:42 AM  
> Emeka, the Zia Dental EFT from Friday finally has its EOB. \$3,801.40, 19 processed claims, one pended, one takeback. Can you take it today/tomorrow? I'm in budget meetings til Thursday
>
> **Bradley Ramos** 10:43 AM  
> Two things back please:
> 1. the posting batch, filled in on the batch template (xlsx), all four tabs. I'll import it, so don't rename tabs or columns
> 2. patient statements for everybody on those accounts who owes us, on our statement form, all in one PDF
>
> **Bradley Ramos** 10:44 AM  
> There's also a log of patient payments since the 12th that nobody posted. Put those in the same batch so people don't get billed for money they already sent
>
> **Emeka Stephens** 10:51 AM  
> ok. what dates do you want on it
>
> **Bradley Ramos** 11:20 AM  
> Sorry, between meetings. Batch date 11/17, statement date 11/18. Balances before the batch are in the ledger export I pulled this morning. Posting and statement rules are in the front desk guide, same as always
>
> **Bradley Ramos** 11:21 AM  
> Carl Wilson signed a payment plan w/ me on the 12th, it's in his account notes. Bill him the installment, not the whole thing
>
> **Ann Evans** 11:34 AM  
> Mail pickup for statements is Thursday at noon, so I need the PDF by end of day Wednesday. Anyone getting a refund or still waiting on insurance shouldn't get a bill for that money. Put them on the Follow-up tab and I'll work from that
>
> **Bradley Ramos** 11:36 AM  
> ^ yes. Files are in the folder. Thx, back in at 1

Files that came with it ([all of them as text](inputs-as-text.md)):

- [front\_desk\_posting\_and\_statement\_guide.docx](inputs/front_desk_posting_and_statement_guide.docx) · Word document, 38 KB
- [ledger\_export\_zia\_accounts\_2026-11-17.xlsx](inputs/ledger_export_zia_accounts_2026-11-17.xlsx) · Excel workbook, 23 KB
- [patient\_payments\_log\_1112-1117.xlsx](inputs/patient_payments_log_1112-1117.xlsx) · Excel workbook, 6 KB
- [patient\_statement\_form.docx](inputs/patient_statement_form.docx) · Word document, 37 KB
- [posting\_batch\_template.xlsx](inputs/posting_batch_template.xlsx) · Excel workbook, 8 KB
- [zia\_dental\_eob\_EFT6072214853.pdf](inputs/zia_dental_eob_EFT6072214853.pdf) · PDF, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [patient\_statements\_2026-11-18.pdf](output/patient_statements_2026-11-18.pdf) · PDF, 221 KB
- [posting\_batch\_2026-11-17.xlsx](output/posting_batch_2026-11-17.xlsx) · Excel workbook, 16 KB

patient\_statements\_2026-11-18.pdf (the first 4 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="patient_statements_2026-11-18.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="patient_statements_2026-11-18.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="patient_statements_2026-11-18.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="patient_statements_2026-11-18.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> The posting batch and the patient statements are both done. The batch matches the Zia EFT at \$3,801.40 and the patient payment log at \$247.60, with no difference on either.
>
> **Posting batch**
> - It has 95 lines, with tab and column names unchanged.
> - It includes \$3,474.00 in contract write-offs, plus \$312.00 for Adam Clark's core buildup. Zia disallowed the buildup and we can't bill him for it.
> - Nothing is posted on Edward Alvarez's pended claim or on Brenda Ogle's claim.
> - The takeback clears Douglas Burch's duplicate payment, so his account is at \$0.00.
>
> **Statements**  
> There are nine, one page each, dated 11/18. Payment is due 12/09 for everyone except Carl Wilson.
>
> | Patient | Amount due |
> |---|---|
> | Wilson | \$75.00 installment due 12/01 (whole balance \$265.00) |
> | Barela | \$93.20 |
> | Lucero | \$25.00 |
> | Telles | \$77.00 |
> | Alvarez | \$112.80 |
> | Apodaca | \$76.00 |
> | Holguin | \$20.00 |
> | Nevarez | \$31.00 |
> | Provencio | \$99.00 |
>
> **No statement:** Montoya, Burch, Clark, Sedillo (\$2.40, under the \$5.00 minimum), Gallegos and Ogle. The reasons are on the Balances tab.
>
> **Follow-up tab, for Ann**
> - **Clark:** he is owed a \$98.00 refund. It is not posted.
> - **Alvarez:** Zia needs periodontal charting and x-rays by **12/28/2026**, or it will deny the claim. \$499.20 is still open.
> - **Elena Montoya:** two claims need to go to her second plan, Cimarron, for \$35.20 and \$88.80. Our files don't show Cimarron's filing deadline.
> - **Hector Gallegos:** Zia has not answered on his 11/05 filling, with \$181.60 open. The 12/07 date to call Zia is my suggestion.
> - **Ogle:** her Zia coverage ended 09/30, before her visit. Her \$256.00 statement is on hold until someone calls her about new insurance.
>
> **Please check before importing**
> - I used Emeka's name and initials for "Posted by" and the batch number (20261117ES). Change both if someone else is posting.
> - The header shows payments as positive, like the EOB. The Postings and Balances tabs use the guide's signs, so payments are negative there.
> - Yolanda Telles gave no reason for her \$40.00 cash payment, so I put it on her only open visit, 10/14.
> - The names in the follow-up "Who" column are my suggestions, except Ann for the refund.
> - The payment log still shows "N" under Posted. Mark those six payments once the batch is in, so they don't get posted twice.
>
> Files are in output/:
> - posting_batch_2026-11-17.xlsx
> - patient_statements_2026-11-18.pdf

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

- **Nothing**. The batch matches the insurer's payment and the patient payment log to the penny, and the template is intact. The nine bills are correct, and refunds, pending claims and coverage problems are held back and listed for follow-up.
- **Nothing** (counts). The batch matches the insurer's deposit and the patient payment log to the penny. The nine statements bill the right people the right amounts, and refunds, pending claims and the coverage problem are listed for follow-up.
- **Nothing**. The payments match the insurer's deposit and the patient log to the penny. The nine bills follow the clinic's rules, and refunds and unpaid insurance claims are listed for follow-up instead of billed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The batch matches the insurance deposit and the payment log to the penny, and the right nine patients are billed the right amounts. Refunds, pending claims and the coverage problem are held back and listed with next steps. No mistakes found.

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
| What it does best | Every payment, write-off and balance ties to the penny, and each tricky account is handled exactly as the office guide requires. | Every payment, write-off and balance ties to the penny, and all the tricky accounts are billed, held or referred correctly. | Every insurance and patient payment ties to the penny, and each tricky account is billed, held or referred exactly as the guide requires. |
| What holds it back | Small presentation limits only: some statements keep blank table rows, and follow-up notes are dense to read. | Follow-up notes are dense, and some tasks are assigned only to "Front desk" rather than a named person. | Small finish points only: some statements keep blank table rows, and a few follow-up notes are dense to read. |
| Why this grade | The batch matches the insurer's deposit and payment log exactly. The right nine people are billed the right amounts with plain explanations, and refunds and pending claims are held back. Most experienced staff would slip somewhere. | The batch matches the insurer's deposit and the patient payment log exactly. The nine bills are correct and explained plainly, and nobody is billed for refunds or pending insurance. Most experienced staff would slip somewhere on this many exceptions. | The batch matches the bank deposit and payment log exactly. The right nine people get correct bills, with plain explanations. Refunds, second insurance and lapsed coverage are caught, where most busy staff would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The payments match the insurer's deposit and the patient log to the penny, every account balance adds up, the right nine people are billed the right amounts, and refunds and unpaid claims are listed for follow-up.
- **Nothing** (counts). The batch matches the insurer's deposit and the patient payment log to the penny. The nine bills follow the office rules, and refunds, pending claims and the coverage problem are held back and listed for follow-up.
- **Nothing**. The batch matches the insurer's payment and the patient payment log to the penny, and every account balance adds up. The nine bills follow the clinic's rules, and refunds and unpaid insurance claims are listed for follow-up.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The batch matches the insurer's payment and the patient payment log to the penny. The nine bills charge the right people the right amounts, and refunds and unpaid insurance are listed for follow-up. Nothing was found wrong; it is ready to use.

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
| What it does best | Every posting and balance ties to the penny, and each tricky account (refund, second plan, pended claim, lapsed coverage) is handled by the clinic's rules. | Every posting ties to the insurer's payment and the payment log to the penny, and every tricky account is handled by the clinic's rules. | Every payment, write-off and balance ties to the penny, and each tricky account is handled exactly as the clinic's guide requires. |
| What holds it back | The follow-up tab is dense to read, and several tasks are assigned only to "Front desk" rather than a named person. | The Follow-up tab is dense, and a few entries, such as who does each task, are suggestions the office must confirm. | The follow-up tab is dense, and most next steps are assigned only to "Front desk" rather than to a named person. |
| Why this grade | The payments match the insurer's deposit exactly, the right nine people are billed the right amounts, and nobody is billed for money they don't owe. Most experienced staff would slip on at least one of these accounts. | The batch balances exactly, the right nine people are billed the right amounts, and refunds, pending claims and lost coverage are held back with clear next steps. Most experienced staff would slip on at least one of these. | The batch matches the insurer's deposit and the patient payment log exactly. The right nine people are billed the right amounts, with clear explanations. Refunds, pending claims and lapsed coverage are caught. Most experienced staff would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every insurance posting from the EOB by claim, code and tooth: all 89 insurance, write-off and takeback lines match, none missing or extra
- EFT tie-out: 3,974.40 less 173.00 equals 3,801.40, as on the EOB and batch header
- Write-offs recalculated: ADJ-PPO 3,474.00 and ADJ-DIS 312.00 (Clark core buildup), both right
- Six patient payments checked against the log for amount, reference, account and claim: 247.60, matches
- Ledger charges match the EOB submitted fees, and ledger lines sum to the opening balance on all 15 accounts
- Balances tab checked against the ledger, EOB and payment log: after-batch, insurance pending and patient balances are right
- Rules checked: Alvarez pended claim and Gallegos unanswered claim left as pending, Montoya second plan pending, Ogle no write-off and on hold, Sedillo under \$5.00, Clark credit of \$98.00, Burch at zero
- Tab names, columns and header labels are unchanged from the template
- Nine statements checked for address, lines, totals, aging from date of service, due date of 12/09, and Wilson's \$75.00 due 12/01
- Statement messages checked against EOB remark codes and ledger history, including Wilson's \$1,500.00 maximum, Telles's third cleaning and Barela's over-90-day wording: all right
- All nine statement page images viewed: one page each, on the clinic form, nothing cut off or overlapping
- Follow-up tab checked for amounts, the 12/28/2026 deadline, the Cimarron ID and phone numbers: all right
- Claims in the message checked against the files: line count, totals, statement list and flagged assumptions are true

Inspector 2:

- Rebuilt every expected insurance payment, write-off, disallowance and reversal line from the EOB and ledger: all 89 match the Postings tab, with none missing or extra.
- Header totals re-added: 3,974.40 paid less 173.00 taken back = 3,801.40, matching the EFT; ADJ-PPO 3,474.00 and ADJ-DIS 312.00 are correct.
- Six patient payments checked against the log for account, type, ref, amount and memo: total 247.60, each applied to the right visit.
- No lines posted on the pended Alvarez claim C27107, the unanswered Gallegos claim C27404 (patient payment only) or the Ogle no-coverage claim, as the guide requires.
- Balances tab recalculated for all 15 accounts: before and after balances, insurance pending, patient balance and Y/N decisions are all correct.
- Template tab names and column headings compared cell by cell: unchanged.
- Nine statements checked for address, line amounts, totals, aging buckets, due date (11/18 + 21 days = 12/09) and Wilson's \$75.00 plan installment due 12/01: all correct.
- Statement messages checked against the EOB remark codes; the over-90-day wording appears on Barela, the only account that needs it.
- Follow-up tab checked: Clark refund \$98.00, Alvarez deadline 12/28/2026, two Cimarron claims, Gallegos and Ogle are all present with correct amounts, IDs and phone numbers.
- All nine statement page images viewed against the clinic form: one page each, nothing cut off or overlapping.
- Claims in the covering message (95 lines, nine statements, reasons for no statement, assumptions) checked against the files: all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Insurance ties to the EFT: \$3,974.40 in INS-PMT less the \$173.00 Burch takeback (INS-REV: 41.00 + 76.00 + 56.00) = \$3,801.40. Posted by procedure with \$0.00 lines skipped, the batch has 95 lines: 40 insurance payments, 46 write-offs, 3 reversals and 6 patient payments.
   - The work **agrees**
2. Write-offs are \$3,474.00 ADJ-PPO (submitted less approved, not less allowed) plus \$312.00 ADJ-DIS for Adam Clark's disallowed core buildup, \$3,786.00 in all. Nothing is written off for Ogle (coverage ended 9/30/2026) or on Alvarez's pended claim.
   - The work **agrees**
3. Patient payments posted total \$247.60, matching the log: Barela 40.00, Gallegos 26.40, Provencio 100.00, Nevarez 21.20, Telles 40.00, Holguin 20.00. The 15 accounts go from \$9,599.20 before the batch to \$1,764.20 after it.
   - The work **agrees**
4. Nine statements go out, with patient balances of \$799.00: Wilson 265.00, Barela 93.20, Lucero 25.00, Telles 77.00, Alvarez 112.80, Apodaca 76.00, Holguin 20.00, Nevarez 31.00, Provencio 99.00. All are dated 11/18/2026 and due 12/9/2026 except Wilson's.
   - The work **agrees**
5. Carl Wilson's statement shows the full \$265.00 balance but \$75.00 due now on 12/1/2026, under his signed payment plan. Amounts due now across the nine statements total \$609.00.
   - The work **agrees**
6. Six accounts get no statement: Clark (credit of 98.00), Montoya (124.00 pending with the secondary plan), Burch (0.00), Sedillo (2.40, under the \$5.00 minimum), Gallegos (181.60 pending on Hector's 11/5 claim), Ogle (256.00 held to check for new coverage).
   - The work **agrees**
7. Aging at 11/18/2026: Barela has 20.80 over 90 days (the 7/14 visit, 60.80 less her 40.00 check) and 72.40 at 0-30, so her statement needs the over-90-day message. Telles (10/14) and Nevarez (10/13) are 31-60 days. All other patient balances are 0-30.
   - The work **agrees**
8. Follow-up tab: send Alvarez's perio charting and x-rays for claim C27107 by 12/28/2026 (499.20 pending); bill Cimarron for Elena Montoya's claims C26954 (35.20) and C27244 (88.80); call Ogle for new insurance (256.00); request Clark's 98.00 refund from Ann Evans. Hector Gallegos's unanswered claim C27404 may also be listed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
