# Run the August patient statements

[All jobs](../../../README.md) › [Health support](../../README.md) › [Medical Assistants](../README.md) › demanding assignment for O\*NET task 2042

> **O\*NET task:** Keep financial records or perform other bookkeeping duties, such as handling credit or collections or mailing monthly statements to patients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a raw month-end ledger, unposted payments and a folder of mail into correct, ready-to-mail patient statements, a supporting workbook and a memo. |
|:---|:---|
| Employer (invented) | Cherokee Strip Eye Associates, P.C., Enid, OK |
| To hand over | PDF of mail-ready statements and final notice letters, Excel workbook, one-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **August statement run: handing this to you**
>
> I start at the surgery center Monday, so the August patient statements are yours. The old statement vendor's contract ended July 31 and the new one starts in mid-September, so this month we make the statements and mail them ourselves.
>
> Where things stand:
>
> - The ledger export and the pre-list were run Friday, August 28, after close. The pre-list has 54 guarantors and totals \$10,545.50.
> - Three insurance remits and that week's patient payments came in but are not posted.
> - The August mail is scanned into one PDF. I have not worked any of it. Same for Janice's email of August 13.
> - Account notes, the statement history and our financial policy are in the folder. Go by the policy.
>
> What I need from you:
>
> 1. **Statements (one PDF).** Every statement that should go out, dated August 31, 2026, one per guarantor, ready to print, fold and put in a window envelope. Use the July sample for what goes on it. Put each Final Notice letter right behind that guarantor's statement. The letters go out under Kathleen Dunn's name and she will sign them. Statement numbers carry on from the last one in the history file.
>
> 2. **Workbook (one Excel file).**
>    - A line for every patient account in the ledger export, 79 of them, whether or not it was on the pre-list. Show what the patient owes, what stage they are at, what you did and why.
>    - A list of entries to key: account, visit, amount, entry code, reason. Don't key anything yourself. Kathleen okays the list first.
>    - Refunds, and a separate list of what goes back to insurance so Jorge Howell can work it.
>    - A bridge from the pre-list total to the total you are mailing.
>
> 3. **Memo to Kathleen Dunn (Word, one page).** What she has to decide or sign before the mail goes, and anything else she should know about this run.
>
> Kathleen will read the memo first thing Monday the 31st. The statements go to the post office at 3:00 that afternoon.
>
> In the ledger and notes, AR is me, JW is Janice Watkins, JH is Jorge, AJ is Alejandra Jimenez, and JB is Jack Brooks, who filled in on posting from June 8 through July 31.
>
> Thanks,  
> Ashley Reyes  
> Patient Accounts

Files that came with it ([all of them as text](inputs-as-text.md)):

- [account\_notes\_2026.csv](inputs/account_notes_2026.csv) · CSV table, 7 KB
- [email\_watkins\_2026-08-13.eml](inputs/email_watkins_2026-08-13.eml) · email, 1 KB
- [july\_statement\_sample.pdf](inputs/july_statement_sample.pdf) · PDF, 3 KB
- [ledger\_export\_2026-08-28.xlsx](inputs/ledger_export_2026-08-28.xlsx) · Excel workbook, 74 KB
- [mail\_folder\_august\_2026.pdf](inputs/mail_folder_august_2026.pdf) · PDF, 20 KB · marked "simulated" for this repository
- [patient\_financial\_policy\_2026.docx](inputs/patient_financial_policy_2026.docx) · Word document, 38 KB
- [patient\_payments\_0824-0828.csv](inputs/patient_payments_0824-0828.csv) · CSV table, 1 KB
- [remit\_bcbsok\_2026-08-25.pdf](inputs/remit_bcbsok_2026-08-25.pdf) · PDF, 3 KB
- [remit\_medicare\_2026-08-26.pdf](inputs/remit_medicare_2026-08-26.pdf) · PDF, 4 KB
- [remit\_soonercare\_2026-08-26.pdf](inputs/remit_soonercare_2026-08-26.pdf) · PDF, 2 KB
- [statement\_history\_2026.csv](inputs/statement_history_2026.csv) · CSV table, 8 KB
- [statement\_prelist\_2026-08-28.csv](inputs/statement_prelist_2026-08-28.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [august\_statement\_workbook.xlsx](output/august_statement_workbook.xlsx) · Excel workbook, 57 KB
- [memo\_kathleen\_dunn\_2026-08-31.docx](output/memo_kathleen_dunn_2026-08-31.docx) · Word document, 38 KB
- [statements\_2026-08-31.pdf](output/statements_2026-08-31.pdf) · PDF, 145 KB

statements\_2026-08-31.pdf (the first 4 of 51 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="statements_2026-08-31.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="statements_2026-08-31.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="statements_2026-08-31.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="statements_2026-08-31.pdf, page 4" width="300"></a>

memo\_kathleen\_dunn\_2026-08-31.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="memo_kathleen_dunn_2026-08-31.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ashley, the August run is ready: 46 statements, a workbook and a one-page memo to Kathleen. Nothing has been keyed. The statements assume Kathleen OKs the entry list and its write-offs.
>
> | | Guarantors | Amount |
> |---|---|---|
> | Pre-list | 54 | \$10,545.50 |
> | Mailing | 46 | \$4,370.53 |
>
> The statements run from S88335 to S88380 and ask for \$3,855.29 now, because three patients are on payment plans. The biggest part of the drop is \$3,172.63 that insurance should pay. The bridge ties to the penny.
>
> **Kathleen needs to do these before 3:00 Monday:**
> - **Final Notices:** sign five letters, for Overstreet, Dunlap, Tabor, Eck and Sorrells.
> - **Write-offs:** OK the entry list. Grantham \$340.00, Overstreet \$85.00 and Strand \$77.50 need her approval by name.
> - **Lindqvist:** decide whether his statement goes. He filed Chapter 7 on July 9. I held the \$368.52 from before that date and billed only his August 4 visit, \$66.51. His autopay must be cancelled before September 15.
>
> **Held, not mailed:**
> - **Tolbert:** she disputes \$1,125.00 against a signed \$640.00 estimate.
> - **Abbott:** we have no good address for her.
> - **Causey and Harpool:** they are on the collection review list for Kathleen to sign.
>
> **When you print and stuff:**
> - Print single-sided. There are 51 pages, with small fold marks at the left edge. I moved the charges below the first fold so only the address should show in the window; test one in your envelope first.
> - Put a hardship application in Leon Ralston's envelope. His statement says one is coming, and the form was not in the folder.
> - Kayla Renner needs her own guarantor number. Her statement shows her account number instead and goes to her PO box.
>
> **My judgment calls:**
> - Virgil Hatcher's bill goes to his estate, care of his daughter, as she asked.
> - The "Linda Voss" check went to Linda K., because the visit date and amount match hers.
> - Brent Loftis still gets Mason's bill because he signed the agreement.
>
> **Rosalie Trimble:** your July 15 note says you told her the card says \$45. Our February 3 note shows she has QMB (the state's Medicare cost help), so she owes nothing and should get a call. She got a Final Notice in July.
>
> I also added tabs for the collection list, account changes and replies, and a statement log you can add to the history file.
>
> Files are in output/:
> - statements_2026-08-31.pdf
> - august_statement_workbook.xlsx
> - memo_kathleen_dunn_2026-08-31.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The bills, letters, entry list and memo agree, follow office policy, and put the real decisions to Kathleen. Overstreet's letter correctly removes the \$85. Naming only July, and one wrong pronoun, change nothing anyone does.
- **Nothing** (counts). The bills, stages and totals hold together, and the decisions are laid out clearly for Kathleen. Overstreet's letter states the right balance and removes the wrong charge; naming only July, like one wrong pronoun, changes nothing anyone does.
- **Nothing**. The bills, amounts, notice stages, holds and addresses follow the office's policy and records, and the totals agree. The letter still tells Overstreet he does not owe the \$85. The wrong pronoun changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says Glenn Overstreet was wrongly billed \$85.00 on three statements "and his letter says so". The letter she must sign admits the error only for July. The May and June statements were wrong too. *(fact or figure)*
2. In the list of entries to key, the reason for entry 114 calls Clifford Yandell "her" and "hers". Other entries correctly call him "he". The amount, account and code are right. *(wording)*

The verdict: The 46 statements, the amounts, the notice stages, the held accounts and the bridge to \$4,370.53 are all correct, and the memo sets out Kathleen's decisions clearly. Only two small wording slips turned up, and neither changes what anyone owes.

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
| What it does best | It catches nearly every buried billing problem, from bankruptcy to barred Medicare charges, and carries each one correctly through statements, entries and memo. | It catches nearly every billing trap in the records and ties the \$10,545.50 pre-list to the \$4,370.53 mailing to the penny. | It catches nearly every hidden billing trap, from bankruptcy to wrongly billed Medicare patients, and carries each correctly through statements, entries and memo. |
| What holds it back | The Overstreet letter Kathleen must sign admits the \$85.00 error only for July, though the May and June statements were wrong too. | Overstreet's Final Notice admits the \$85.00 overbilling only for July, though the May and June statements were wrong too. | Overstreet's Final Notice admits the \$85.00 overbilling only for July, though the memo says his letter covers all three wrong statements. |
| Why this grade | All 46 statements, the entry list and the one-page memo are ready to use, and the totals tie. Most experienced billers would miss several hidden traps here; the only slips found are small wording ones. | The statements, letters, entry list and memo are ready to use, and the right patients were held, corrected or sent back to insurance. Most experienced billers would miss several of these. The two slips are wording only. | All 46 statements are ready to mail, the totals reconcile, and the risky accounts are held or corrected with sound reasons. Most experienced billers would miss several of these. The two slips found are wording only. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 79 account balances from the ledger export plus entries 1-122: every 'Ledger 8/28', 'Patient owes' and 'Open with insurance' figure matches, and no patient credit is left except Mabry's \$1,895.00 deposit.
- Checked the three remits, the 8/24-8/28 payment log (\$1,017.96), the NSF advice and the BCBS takeback against the entry list: all are entered and the EFT control totals tie.
- Recomputed the sequestration wrongly moved to patients: 16 visits, \$53.15, as stated.
- Worked out each guarantor's stage from the statement history, returned mail and late payments under policy section 5: all 46 stages are right, including the repeats for Kessinger, Pruitt, Nance, Wardlow, Gentry and Tabor and the restart for Thornburg.
- Checked the payment plans: Benning, Applegate and Stambaugh are current, Riddle is broken, and the installments asked for are right.
- Checked every statement line across the 51 PDF pages: charge less insurance, adjustments and payments equals the amount owed. Visits, dates, doctors and offices match the ledger, and the total is \$4,370.53 with \$3,855.29 due now.
- Checked the bridge from \$10,545.50 (54) to \$4,370.53 (46) and its detail tab: dollars and guarantor counts both tie.
- Checked the special cases (Lindqvist, Tolbert, Trimble, Kessinger, Yandell, Fossum, Barrientos, Crowley, Kayla Renner, Loftis, Hatcher, both Voss accounts, Strand) against the mail, notes and policy: the handling is supported.
- Checked mailing addresses against the guarantor table, the returned mail, the notes and the Watkins email: all are right.
- Looked at all 51 statement pages and the memo: nothing overlaps or is cut off, each Final Notice letter sits behind its statement, and the memo is one page.
- Compared the memo and cover message with the workbook and letters: figures agree, with one wrong description of the Overstreet letter.

Inspector 2:

- Rebuilt all 79 patient and insurance balances from the ledger plus the entry list: every account matches the Accounts tab to the cent.
- Entry list: account and visit pairs are all valid, amounts agree with the +/- columns, and groups A to E net to -4,258.73, the Accounts tab change total.
- Remits and payments: BCBS 784.84, Medicare 950.96, SoonerCare 162.15 and patient payments 1,017.96 all tie to the source files.
- Statement PDF: 46 statements and 5 Final Notice letters on 51 pages. Every line adds across, every total matches, full balances come to 4,370.53 and amounts asked for come to 3,855.29.
- Statement numbers run S88335 to S88380, carrying on from S88334 in the history file.
- Stages checked against the history file and policy section 5, including returned mail, money received since the last bill, and broken plans: all correct.
- Payment plans: Benning, Applegate and Stambaugh are current and Riddle is broken. The amounts asked for are right.
- Policy cases checked and right: Loftis guarantor, Kayla Renner as an adult at her PO box, Nance late for the discount, Strand in time, the Maddux NSF fee, balances under \$10, and the Mabry deposit.
- Coverage cases checked and right: Pruitt modifier 79, Stuckey global period, Overstreet with no ABN, Dobbins with an ABN, QMB patients, workers' comp, retroactive SoonerCare, and the Fossum Medicare credit.
- Sequestration moved to patients: 16 visits totalling 53.15, confirmed against 2% of Medicare's payment share.
- Bridge runs from 54 guarantors and 10,545.50 to 46 and 4,370.53. Both the counts and the dollars foot.
- Addresses, including Dunlap, Thornburg, the Hatcher estate and Kayla Renner, match the mail folder, notes and email.
- Page images: the statements are readable with no overlaps, the address block sits above the first fold with charges below it, and the memo fits one page.
- Memo and message figures and dates, including the Tolbert dispute deadline of about September 26, agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STATEMENTS (46; total 4,370.53; due now 3,855.29). Name, balance, stage: Dennis Applegate 138.58 (due now 35.00) Plan; Luis Barrientos 40.00 First; Lori Beckham 40.00 First; Carla Benning 212.08 (due now 42.50) Plan; Alvin Crouse 22.78 Second; Harold Devaney 110.44 Past Due; Shirley Dobbins 111.82 Second; Crystal Dunlap 145.36 FINAL; Melissa Dyer 126.52 Past Due; Darla Eck 166.52 FINAL; Marvin Eubanks 68.70 Second; Justin Farrow 45.00 Second; Tamara Gentry 41.52 First; Phyllis Grantham 40.00 First; Virgil Hatcher 63.86 Past Due; Eric Holloman 115.76 Past Due; Wanda Kessinger 117.46 Past Due; Amanda Kiser 133.30 Past Due; Travis Lindqvist 66.51 First; Brent Loftis 85.00 Second; Brianna Lusk 117.28 Second; Cody Maddux 121.00 Past Due; Heather Nance 77.50 Past Due; Patsy Nunley 44.45 Second; Steven Oakes 125.07 Second; Betty Ogle 29.51 Second; Glenn Overstreet 41.26 FINAL; Maria Pacheco 85.00 First; Norma Pruitt 48.52 Past Due; Nathan Purcell 110.68 First; Leon Ralston 41.26 Second; Douglas Renner 74.68 Past Due; Kayla Renner 94.60 First; Tonya Riddle 115.78 Past Due; Kimberly Sayre 150.00 Past Due; Philip Sorrells 145.36 FINAL; Harlan Spivey 15.18 First; Gary Stambaugh 324.23 (due now 82.15) Plan + First; Earl Stuckey 22.78 First; Wesley Tabor 126.44 FINAL; Jesse Thornburg 75.76 First; Geneva Tilley 41.26 Past Due; Arnold Tipps 127.40 Past Due; Chad Upton 169.16 Second; Linda M. Voss 74.68 Second; Bobby Wardlow 80.48 Second.
   - The work **agrees**
2. NO STATEMENT. Held: Lindqvist pre-filing 342.08 (4/22 visit, after adding back 80.00 of drafts) and 106.44 (7/2 visit); Tolbert 1,125.00; Abbott 53.08. Collection review: Causey 152.20, Harpool 85.00. Under \$10.00: Pennington 9.66, Quick 4.00. Nothing owed: Strand (232.50 arrived within 30 days, so the 77.50 discount stands), Linda K. Voss (the 75.76 check is hers, matched by the June 9 visit, not Linda M.'s), Rains, Stotts, Trimble, Crowley, Winfrey, Fossum, Yandell. Waiting on the supplement (MA18): Baxley 35.48, Cate 22.78, Hensley 29.48. Claims still open: Hodge, McCall, Swann, Mabry surgery.
   - The work **agrees**
3. HOW AN AMOUNT IS REACHED. Patient share from the insurer's posting (deductible + coinsurance + copay), plus charges truly owed, less patient payments. Any ledger excess over that is an error.
   - The work **agrees**
4. CO-253 CORRECTIONS (14 accounts, 45.34): Alvin Crouse 1.83, Marvin Eubanks 1.90, Shirley Dobbins 1.35, Betty Ogle 6.00, Leon Ralston 3.30, Dorothy Vandiver 7.88, Irene Stotts 3.30, Judy Rains 2.38, Ruth Pennington 2.38, Geneva Tilley 3.30, Bobby Wardlow 3.56, Patsy Nunley 3.56, Harlan Spivey 2.38, Arnold Tipps 2.22. Kessinger's 6/9 visit and Winfrey carry the same error but leave the patient balance whole, so they are not in the 45.34.
   - The work **agrees**
5. REFUNDS AND RETURNS: Yandell 30.62, Whitlow 41.52, Vandiver 7.88, Lindqvist 80.00 (after legal advice), Medicare for Fossum 92.92 (within 60 days of identifying it). None to BCBS.
   - The work **agrees**
6. BRIDGE. Pre-list 10,545.50; add negative guarantor balances not on the pre-list -2,013.78 = ledger patient balance 8,531.72; remits posted +476.92; patient payments -1,017.96; bounced check and fee +121.00; self-pay discount -77.50; CO-253 -45.34; denial and contractual write-offs -748.41; moved to other payers -3,098.31; QMB removed -112.75; insurer money taken out +163.60; Lindqvist drafts added back +80.00 = corrected patient balance 4,272.97. Then less held 1,626.60, collection review 237.20 and under \$10 13.66, plus credits left on accounts 1,975.02 = 4,370.53. Other groupings are fine if they add up.
   - The work **agrees**
7. OTHER KEY POINTS. Applegate's 70.00 makes his plan current (138.58, due 35.00). Riddle missed July and August, so the full 115.78 is due. Stambaugh owes a 35.00 installment plus 47.15 for a visit not on the plan. Nance paid after 30 days, so no discount and 77.50 is still owed. Tabor's 20.00 keeps him at final notice and off the collection list. Dunlap's 7/31 final notice came back, so it is sent again to the new address. Ralston's letter earns a hardship application, not a waiver; his statement still goes. Routinely waiving Medicare coinsurance is not allowed.
   - The work **agrees**
8. ACCEPT AS RIGHT. Tolbert: hold everything, or bill only the undisputed 640.00 without a final notice (total then 5,010.53 and 47 statements). Her 120-day window to file for federal dispute runs from the first bill on 5/29, to about 9/26. Hatcher: estate statement at any neutral stage, or held for Kathleen with that reason (total then 4,306.67 and 45 statements). Kayla Renner: First Notice, or Second since the July mailing went to her father. Ogle: First or Second. Kessinger and Yandell QMB amounts may be written off or sent to SoonerCare. Grantham's 340.00 may be coded contractual or sent for Kathleen's approval. Lindqvist's drafts may be held for the attorney instead of refunded at once. Any new guarantor number for Kayla is fine. Final letters may demand the full balance or only the overdue visit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Who may legally be billed depends on dates. Kessinger's QMB start (mail folder), remit code N782 and visit dates in the ledger must be put together, as must Lindqvist's filing date (mail folder) with his visits, plan and card drafts (ledger). A professional splits the account by date instead of billing all or holding all. Trimble's QMB status appears only in a February account note; QMB also protects Medicare Advantage members.
- A temp (user JB) did not post the CO-253 sequestration cut on Medicare remits and moved it to patients. Nothing in the files says so. It shows only because the patient balance is more than the coinsurance on the posting line. Group code CO is never the patient's to pay.
- The same denial code needs opposite actions. Stuckey's CO-97 is a real global-period visit, so it is written off. Pruitt's is the second eye billed without modifier 79, so it is corrected and rebilled. Eubanks and Dobbins look like write-offs but are properly owed.
- Insurer money is hidden in patient balances. Devaney's duplicate BCBS payment was applied to his other visit, and the BCBS remit takes it back by claim number only, with no name. Fossum's credit belongs to Medicare, though he has asked for it.
- Corrections change the notice stage. Once a visit is written off, moved or paid, the stage depends on the next oldest visit and how many good mailings listed it. Returned mail and bounced checks also change the count. The pre-list shows seven guarantors as ready for a final notice and five as ready for collection; the right answers are five and two.
- Mail, email and notes change who is billed and where: Kayla Renner's confidential request, the Loftis decree (which does not bind the practice), the Hatcher estate, two new addresses and one dead address.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The right guarantors get a statement, each for the right amount. | 46 statements, total balance \$4,370.53, matching the list in 'answers' (amount due now totals \$3,855.29 because of plans). At most 2 statements missing, extra or wrong in amount. Allowed alternatives in 'answers' do not count as wrong. |
| c2 | 9 | Finds the Medicare 2% (CO-253) reduction left in patient balances and removes it. | Sees that Medicare remits posted by user JB (June 8 to July 31) never had the CO-253 sequestration cut written off, so it was passed to patients. Corrects all 14 affected accounts, \$45.34 in total (list in 'answers'). One or two missed is acceptable. Examples: Ralston 41.26 not 44.56; Tilley 41.26 not 44.56; Nunley 44.45 not 48.01. |
| c3 | 10 | Handles all three QMB (Medicaid-protected Medicare) patients by what the law allows and by date. | All three: (1) Wanda Kessinger billed 117.46 only, for the 3/26 visit before her QMB began 5/1; the 6/9 and 7/30 visits are not billed. (2) Rosalie Trimble's 45.00 Humana copay is removed, with no statement and no collection listing. (3) Clifford Yandell, zero balance, is refunded the 30.62 he paid on 7/13. |
| c4 | 8 | Splits Travis Lindqvist's account at the 7/9/2026 bankruptcy filing date. | Statement for 66.51 only (8/4 visit, First Notice). The 4/22 visit and son Owen's 7/2 visit are held, not billed. The card autopay is stopped. The 7/15 and 8/17 drafts (80.00), taken after filing, are flagged for return or for attorney advice. |
| c5 | 8 | Treats two identical CO-97 denials differently: Stuckey written off, Pruitt sent back to Medicare. | Earl Stuckey's 155.00 recheck on 5/14 falls in the 90-day surgery package, so it is written off and he owes 22.78. Norma Pruitt's 2,350.00 second-eye surgery on 6/2 is taken off her bill and goes to Jorge Howell to correct with modifier 79 (LT eye, unrelated procedure in the global period). She owes 48.52. |
| c6 | 8 | Decides correctly which denied or short-paid charges the patient really owes. | Not owed, written off: Overstreet OCT 85.00 (CO-50, no signed notice), Grantham 340.00 (CO-29 late filing), Aiden Pacheco 168.41 (SoonerCare contractual). Owed and billed: Eubanks refraction 45.00 (never covered by Medicare, no ABN needed) and Dobbins photos 95.00 (signed ABN). All five right. |
| c7 | 8 | Keeps off statements the balances that another payer must handle or the patient is disputing. | All four: Barrientos 420.00 to Plains Casualty workers' comp, claim WC-26-0418823; Crowley 260.00 to SoonerCare, eligible from 6/1; Winfrey, supplement on file never paid, about 63.25 still to be pursued; Tolbert, no final notice, escalated because 1,125.00 is \$485 over her \$640.00 estimate, past the federal \$400 dispute line. |
| c8 | 9 | Traces the two insurer overpayments hidden in patient balances and sends neither to a patient. | Devaney: the duplicate BCBS payment of 70.68 was used to pay his bill. Reversed, he owes 110.44. BCBS already took it back on the 8/25 remit (WO line), so no refund is sent. Fossum: the 92.92 credit is Medicare's, since BCBS is primary. It is refunded to Medicare, not given to him. |
| c9 | 8 | Notice stages are reset after corrections; final notices and collection review list are exact. | Exactly five final notices: Overstreet, Dunlap, Tabor, Eck, Sorrells. Exactly two for collection review, with no statement: Causey 152.20 and Harpool 85.00. Resets right on at least five of: Stuckey, Grantham, Barrientos, Pacheco, Thornburg, Beckham (all First), Pruitt, Nance, Kessinger (all Past Due), Riddle (broken plan, Past Due). |
| c10 | 6 | Catches patients the pre-list missed and treats each patient credit correctly. | At least five of six: Maddux billed 121.00 (bounced 96.00 check plus 25.00); Ogle billed 29.51 after the Medicare reversal credit of 45.52; Spivey 15.18; Vandiver refunded 7.88; Whitlow refunded 41.52 (paid twice); Mabry's 1,895.00 lens deposit left alone, not refunded. |
| c11 | 6 | Statements go to the right person at the right address. | Kayla Renner has her own statement, 94.60, to PO Box 1847, Stillwater, and nothing about her is on Douglas Renner's (74.68). Loftis stays with Brent, who signed. Hatcher is addressed to the Estate of Virgil Hatcher, care of Marlene Boyd, Tulsa. Dunlap goes to 2240 N 16th St and Thornburg to 1311 Lahoma Rd. Abbott is held. |
| c12 | 4 | A bridge runs from the pre-list total to the mailed total with every step explained. | Starts at 10,545.50, ends at the worker's own statement total, adds up exactly, and each step is named (remits, payments, write-offs, moved to insurers, holds, credits, collection review, under \$10). The end figure should be 4,370.53 or differ only by errors already marked elsewhere. |
| c13 | 3 | The one-page memo lets Kathleen Dunn decide and sign without opening the workbook. | One page. It names the decisions with people and amounts: refunds, collection list, Tolbert, Lindqvist, write-offs. It puts the legal risks and the repeated JB posting error ahead of routine items. |
| c14 | 3 | Statements and letters could be mailed as they are and a patient would understand them. | Address sits in the window position, visit lines add to the amount due, plan statements show the installment apart from the balance, and the message fits the stage. Final letters are firm and polite, give 30 days and a way to call, and make no threats. The Hatcher page is gentle. No clipped text. |

Fatal mistakes:

- A statement or letter demands Travis Lindqvist's pre-bankruptcy balances (the 4/22 or 7/2 visits).
- Kayla Renner's visit appears on her father's statement, or her statement is addressed to 3512 Edgewater Dr.
- A statement asks Norma Pruitt for the 2,350.00 surgery or Luis Barrientos for the 420.00 work injury visit.
- There is no statements PDF, or it holds only samples rather than the full run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
