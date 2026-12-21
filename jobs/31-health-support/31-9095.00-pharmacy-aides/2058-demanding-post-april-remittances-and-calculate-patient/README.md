# Post April remittances and calculate patient copayments

[All jobs](../../../README.md) › [Health support](../../README.md) › [Pharmacy Aides](../README.md) › demanding assignment for O\*NET task 2058

> **O\*NET task:** Process medical insurance claims, posting bill amounts and calculating copayments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post a month of Medicare, Medicaid and plan payments, decide what each patient owes, estimate May copayments, and list unpaid claims and refunds. |
|:---|:---|
| Employer (invented) | Buffalo Creek Home Pharmacy, Inc., Greensboro, NC |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 27) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Billing Office | Buffalo Creek Home Pharmacy, Inc., Greensboro**  
> **Tuesday, April 21, 2026**
>
> **Laura King, Billing Supervisor** (8:12 AM)  
> Good morning, Ms. Carpenter. I would like you to take the April remittances through to the statement run, please. The Medicare remittances of April 7, 14 and 20, the NC Medicaid remittance and the plan EOBs are in the April folder with the open claims ledger. Nothing from them has been posted.
>
> **Laura King** (8:15 AM)  
> Please prepare one Excel workbook containing:
>
> 1. The posting of every claim on those remittances, agreed to the bank.
> 2. The amount each patient is to be billed on the April 30 statements, by account. For any account or claim that should not be billed this cycle, please give the reason.
> 3. The estimated patient share to collect on each delivery scheduled for May 1 through May 8, showing how it was calculated.
> 4. The claims that remain unpaid, with the next step and the last date for each.
> 5. Refunds due, with the payee and the amount.
>
> **Laura King** (8:17 AM)  
> Please also send a memo to me in Word, two pages at most, covering the totals, the accounts on which you had to make a decision, and anything that requires my approval or prompt action. I shall be working from the memo, so please put the most important matters first.
>
> **Kathryn Harper, Controller** (8:31 AM)  
> Good morning. The bank activity in the folder runs through April 20. I will issue refund checks from your list once Ms. King has approved it, so each payee must be clear.
>
> **Ruth Thomas, Pharmacist-in-Charge** (8:44 AM)  
> Mr. Thompson will give the May figures to the drivers as you present them. Kindly show one amount per order, including those where nothing is to be collected.
>
> **Laura King** (8:47 AM)  
> Thank you both. Ms. Carpenter, I need the workbook and the memo by noon on Monday, April 27. Statements are released to the mail house on the morning of April 30. The office procedures are in the same folder. I will be at the Winston-Salem meeting until Friday, so please use your own judgment where something is unclear and tell me what you decided.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [abn\_scans.pdf](inputs/abn_scans.pdf) · PDF, 585 KB
- [account\_notes.txt](inputs/account_notes.txt) · text, 5 KB
- [bank\_activity\_april\_2026.csv](inputs/bank_activity_april_2026.csv) · CSV table, 1 KB
- [billing\_office\_procedures\_rev6.docx](inputs/billing_office_procedures_rev6.docx) · Word document, 37 KB
- [coverage\_and\_eligibility.xlsx](inputs/coverage_and_eligibility.xlsx) · Excel workbook, 12 KB
- [deliveries\_2026-05-01\_to\_05-08.xlsx](inputs/deliveries_2026-05-01_to_05-08.xlsx) · Excel workbook, 8 KB
- [medicare\_remits\_2026-04-07\_to\_04-20.pdf](inputs/medicare_remits_2026-04-07_to_04-20.pdf) · PDF, 39 KB
- [nc\_medicaid\_ra\_2026-04-14.pdf](inputs/nc_medicaid_ra_2026-04-14.pdf) · PDF, 2 KB
- [open\_claims\_ledger\_2026-04-21.xlsx](inputs/open_claims_ledger_2026-04-21.xlsx) · Excel workbook, 23 KB
- [part\_b\_allowables\_2026.xlsx](inputs/part_b_allowables_2026.xlsx) · Excel workbook, 7 KB
- [patient\_receipts\_unposted.csv](inputs/patient_receipts_unposted.csv) · CSV table, 1 KB
- [supplemental\_and\_plan\_eobs\_april\_2026.pdf](inputs/supplemental_and_plan_eobs_april_2026.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [April\_2026\_Remittance\_Memo.docx](output/April_2026_Remittance_Memo.docx) · Word document, 40 KB
- [April\_2026\_Remittance\_Workbook.xlsx](output/April_2026_Remittance_Workbook.xlsx) · Excel workbook, 106 KB

April\_2026\_Remittance\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="April_2026_Remittance_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="April_2026_Remittance_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. King,
>
> The workbook and the two-page memo are finished.
>
> **Two claims must reach Medicare by Wednesday, April 29. Ms. Robertson should start on both now.**
> - **A.L. 20314, \$1,205.00:** this needs a new claim with the correct ordering NPI. The one-year filing limit ends that day.
> - **O.B. 20331, \$130.00:** this needs an appeal with the pulmonology notes. Nobody had been assigned to it.
>
> | | Count | Amount |
> |---|---|---|
> | Bank activity, April 2–20 | 15 lines | \$13,318.08 |
> | To bill on April 30 statements | 27 accounts | \$2,412.12 |
> | To collect on deliveries, May 1–8 | 27 orders (7 are \$0.00) | \$1,497.64 |
> | Refunds due | 7 checks | \$1,472.66 |
> | Unpaid claims needing action | 15 | \$8,183.49 |
>
> **Two items do not agree to the bank**
> - A \$166.02 Dogwood deposit has no remittance, so I left it unapplied.
> - Yadkin Valley check 118820, \$279.71, had not reached the bank by April 20.
>
> **I need from you**
> 1. Please approve the seven refunds (tab 5). Ms. Harper will need full names and addresses, because my files show patients by initials only.
> 2. Please approve \$549.04 in write-offs and the voiding of one duplicate claim, \$377.00 (tab 6). Another \$3,121.00 waits on further steps.
> 3. Please have someone call Mrs. T (M.T. 20348) before her \$72.19 statement goes out. The driver told her we would write it off, but no assistance form is on file.
> 4. Do you agree with holding S.K. 20268, \$166.02? Her retiree plan paid as primary in error, so I am waiting for its corrected EOB. To bill now, add \$166.02 to the run.
>
> **Please note**
> - The workbook is the posting record. The entries still have to be keyed into the billing system before the statement run.
> - Some payers' filing limits are not in the folder. For those claims I set our own dates and marked them "Office."
> - Tab 3a is a one-page collection list for Mr. Thompson, with one amount per order. Two amounts need a check before delivery: F.G. (assistance renewal, before May 6) and E.A. (Medicaid status, before May 7).
>
> Files are in output/:
> - April_2026_Remittance_Workbook.xlsx
> - April_2026_Remittance_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Payments agree to the bank, and the bills, delivery amounts, refunds and deadlines I checked match the source files. The tricky accounts are handled correctly, and the memo puts urgent matters and approvals first.
- **Nothing** (counts). Every Medicare line matches the remittances, the bank agrees, and the bills, delivery amounts, refunds and deadlines follow the coverage rules. The memo puts urgent items first and states plainly what needs approval.
- **Nothing**. The amounts I checked match the payer statements, bank activity and office rules. Awkward accounts are handled correctly and explained, urgent deadlines come first, and the open approvals are the supervisor's own decisions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook and memo can be relied on: the postings, 27 statements, May delivery amounts, refunds and write-offs all check out against the source files. The memo puts the two April 29 Medicare deadlines first. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches nearly every trap in the files, ties all postings to the bank, and leads with two claims due April 29. | It handles nearly every hidden trap correctly, ties all postings to the bank, and puts the two April 29 deadlines first. | It catches nearly every trap in the files, such as invalid waivers, misposted checks and reopened deductibles, and ties every dollar to the bank. |
| What holds it back | The memo's long list of account decisions is dense and abbreviated, so the supervisor must turn to the workbook for some reasoning. | The memo's second page is a dense run of account bullets, and some payer deadlines are the writer's own dates, not confirmed limits. | The memo's decision section is a dense run of short account notes, and the statement money for S.K. is left for the supervisor to settle. |
| Why this grade | All five schedules are complete and agree with each other and the bank. Patients who may not be billed are protected, refunds name clear payees, and urgent deadlines come first. Most experienced billers would miss several of these points. | All five lists are complete, agree with each other and match the bank. Billing, refund and delivery amounts follow office rules, with reasons given. Most experienced billers would miss several of these account traps under normal time pressure. | All five lists are complete, the figures agree with the bank, and close testing found no mistake that matters. The two urgent deadlines come first. Most experienced billing staff would miss at least one of the hidden problems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 185 Medicare lines from the three remittances and compared them with tab 1a (dates, units, billed, allowed, deductible, coinsurance, adjustments, paid). Every line matched, and the three Triad lines agree.
- Checked bank agreement against all 15 bank lines. 13,318.08 ties, with the 166.02 Dogwood deposit unapplied and Yadkin 279.71 not yet in the bank. The 890.90 forwarding/recovery pair and 2.14 interest are handled correctly.
- Worked out patient balances independently. All 27 statement amounts and the 2,412.12 total agree. This covers QMB against premium-only Medicaid, FA-1 waivers, Medigap plans K/L/N/F/G, the NSF check, the D.K./J.K. receipt and payments kept with their own delivery.
- Read the three ABN scans. C.R. is valid, H.P. was signed 3/12 after the 3/9 delivery, and B.W. has no option checked. The billing treatment matches.
- Recomputed the May 1-8 estimates with second-quarter allowables, deductible run-off in date order, the 35.00 insulin cap, the G0333 first-time fee, the E.C. out-of-pocket limit and the K.S. coverage end. All 27 orders and the 1,497.64 total agree, and 7 are zero.
- Checked deadlines: A.L. one-year limit 4/29/2026, O.B. 120 days from 12/30 = 4/29, M.J./B.W./H.P. 8/12, S.K. 180 days = 10/14, H.P. refund 5/14. All are correct.
- Checked refunds. The seven payees and amounts, total 1,472.66, agree with the remittances, receipts and coverage file.
- Counted claims: 81 ledger claims = 28 on statements + 53 on tab 2b, so none is missing. Section 4 totals of 8,183.49, 486.00 and 14,231.08 add up.
- Compared the memo and message figures with the workbook. They are consistent, and the memo is two pages with the urgent items first.
- Viewed the memo pages, the driver list and most of the workbook's printed pages. They are readable, and the driver list prints on one page.

Inspector 2:

- Parsed all 185 Medicare lines from the three remittance PDFs and compared them with tab 1a (units, modifiers, billed, allowed, CO-45, CO-253, deductible, coinsurance, paid): no differences
- Checked Triad, NC Medicaid, supplement and retiree-plan postings against the EOBs: all agree; S.K.'s 664.06 paid as primary in error was caught
- Agreed the bank lines: 13,318.08 in total; FB/WO 890.90 and L6 2.14 handled correctly; the 166.02 Dogwood deposit and missing Yadkin check 279.71 are correctly flagged
- Worked out April 30 statements myself before opening the work: 27 accounts, 2,412.12, the same amount on every account
- Checked the trap accounts: QMB versus MQB-B/E, the three ABN scans, FA-1 dates, NSF check, D.K./J.K. receipt, April payments kept on April orders, balances under 10.00: all handled correctly
- Recomputed all 27 May deliveries with Q2 allowables, deductible order, 35.00 insulin cap, G0333, E.C.'s out-of-pocket limit, K.S.'s plan ending and G.H.'s reopened deductible: 1,497.64, every order agrees (C.O. one-cent rounding is disclosed)
- Recomputed refunds: 7 payees, 1,472.66, agrees
- Recomputed write-offs (549.04, 377.00, 3,121.00) and unpaid totals (8,183.49, 486.00, 14,231.08): agree
- Recounted deadlines: 4/29/2026 for A.L. and O.B., 8/12/2026 for the 4/14 denials, 10/14/2026 for Southern Loom: correct
- Checked that all 81 ledger claims are in tab 1e and that each is on 2a or 2b, with none missing or on both: passes
- Traced workbook formulas and check cells: no errors, all checks are zero
- Compared the memo and message figures with the workbook and the inputs: consistent; the memo is two pages
- Viewed the memo, statement, driver list, estimate, unpaid, refund and write-off pages: readable, and the driver list fits one page with one amount per order

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW A PATIENT BALANCE IS REACHED: Medicare deductible plus coinsurance, less supplemental payment, less any approved assistance, less money received for that delivery. Amounts coded CO are the pharmacy's loss.
   - The work **agrees**
2. STATEMENTS (27 accounts, 2,412.12): 20107 R.D. 74.24; 20112 M.W. 30.08; 20126 E.S. 290.84; 20131 J.K. 30.43; 20149 T.M. 57.62; 20153 N.G. 135.56; 20164 C.R. 421.98; 20175 S.B. 139.00; 20188 G.T. 75.00; 20205 C.O. 119.01; 20219 L.C. 57.12; 20226 A.Y. 74.03; 20233 W.T. 139.00; 20252 J.W. 19.76; 20257 E.A. 51.30; 20263 C.M. 72.19; 20302 V.S. 21.93; 20325 K.W. 27.80; 20342 F.G. 71.20; 20348 M.T. 72.19; 20351 L.B. 108.23; 20356 J.R. 30.43; 20360 S.H. 25.98; 20366 E.C. 21.93; 20377 H.D. 56.83; 20382 C.T. 177.02; 20509 B.W. 11.42.<br>Points to note: 20132 is zero because check 3381 for 21.93 was receipted to spouse 20131 but belongs to 20132; 20131 still owes 30.43. 20356's check bounced, so 30.43 is owed. 20112, 20149 and 20263 paid in April for April deliveries, which does not reduce the March balance. 20348 owes 72.19 because the driver's promise is not an approved assistance form. 20360 owes 25.98 (7.98 plus 38.00 for a spacer Medicare never covers, less 20.00); no ABN is needed for an item excluded by law. 20342 gets 50% off March (142.40 becomes 71.20). 20337 is fully waived. 20263 owes the full 20% because the retiree plan's benefit is used up by Medicare's.<br>NO STATEMENT, UNDER \$10.00: 20140 7.98; 20277 7.98.<br>NO STATEMENT, ZERO OR CREDIT: 20132, 20171, 20180, 20192, 20199, 20210, 20222, 20238, 20241, 20246, 20281, 20290, 20337, 20472.<br>HELD OR UNPAID: 20214 (166.02), 20219's 3/25 claim (57.12), 20296 (296.12), 20268, 20302's 3/12 claim, 20308, 20314, 20319, 20325's duplicate, 20331.<br>20268: Medicare paid properly and the plan then paid 664.06 as if it were first payer. Under the plan's own rule its correct payment is 0.00. The patient will owe 166.02, but only after the plan reprocesses.
   - The work **agrees**
3. MAY ESTIMATES (27 orders, 1,497.63). Rounding by claim instead of by line can move an answer by a cent or two.<br>05/01 20112 M.W.: allowed 147.62, deductible met or not applicable, coinsurance 29.52 -> collect 29.52<br>05/04 20171 P.L.: allowed 147.62, deductible met or not applicable, coinsurance 29.52 (Plan G) -> collect 0.00<br>05/04 20205 C.O.: allowed 844.78, deductible met or not applicable, coinsurance 168.95 (Plan K) -> collect 84.47<br>05/04 20290 G.H.: allowed 57.54, deductible left 93.86, deductible 57.54, coinsurance 0.00 (Plan N) -> collect 57.54<br>05/05 20192 I.F.: allowed 149.50, deductible met or not applicable, coinsurance 29.90 (Plan F) -> collect 0.00<br>05/05 20356 J.R.: allowed 149.50, deductible met or not applicable, coinsurance 29.90 -> collect 29.90<br>05/05 20366 E.C.: allowed 108.18, deductible met or not applicable, coinsurance 21.63 (only 12.27 left before plan out-of-pocket maximum) -> collect 12.27<br>05/06 20377 H.D.: allowed 280.38, deductible met or not applicable, coinsurance 56.08 -> collect 56.08<br>05/06 20382 C.T.: allowed 1387.91, deductible met or not applicable, coinsurance 177.02 -> collect 177.02<br>05/06 20149 T.M.: allowed 455.68, deductible met or not applicable, coinsurance 57.62 -> collect 57.62<br>05/06 20342 F.G.: allowed 722.32, deductible met or not applicable, coinsurance 144.46 -> collect 144.46<br>05/06 20238 D.E.: allowed 369.12, deductible met or not applicable, coinsurance 73.82 (QMB) -> collect 0.00<br>05/07 20153 N.G.: allowed 227.28, deductible left 56.84, deductible 56.84, coinsurance 34.09 -> collect 90.93<br>05/07 20257 E.A.: allowed 253.16, deductible met or not applicable, coinsurance 50.63 (QMB from 5/1) -> collect 0.00<br>05/07 20337 D.S.: allowed 108.18, deductible met or not applicable, coinsurance 21.63 (100% waiver) -> collect 0.00<br>05/07 20281 P.D.: allowed 369.12, deductible met or not applicable, coinsurance 73.82 (Plan G) -> collect 0.00<br>05/07 20371 W.B.: allowed 132.18, deductible left 210.50, deductible 132.18, coinsurance 0.00 -> collect 132.18<br>05/08 20107 R.D.: allowed 57.54, deductible left 111.22, deductible 57.54, coinsurance 0.00 -> collect 57.54<br>05/08 20263 C.M.: allowed 369.12, deductible met or not applicable, coinsurance 73.82 -> collect 73.82<br>05/08 20252 J.W.: allowed 97.26, deductible met or not applicable, coinsurance 19.45 -> collect 19.45<br>05/08 20351 L.B.: allowed 149.50, deductible met or not applicable, coinsurance 29.90 -> collect 29.90<br>05/08 20175 S.B.: allowed 135.70, deductible left 8.30, deductible 8.30, coinsurance 25.48 (Plan G) -> collect 8.30<br>05/08 20219 L.C.: allowed 57.54, deductible left 68.22, deductible 57.54, coinsurance 0.00 (Plan N) -> collect 57.54<br>05/08 20222 K.S.: allowed 455.68, deductible met or not applicable, coinsurance 57.62 (Medigap ended 4/30) -> collect 57.62<br>05/08 20302 V.S.: allowed 108.18, deductible met or not applicable, coinsurance 21.63 -> collect 21.63<br>05/08 20233 W.T.: allowed 135.70, deductible met or not applicable, coinsurance 27.14 (QMB) -> collect 0.00<br>05/08 20126 E.S.: allowed 1499.22, deductible met or not applicable, coinsurance 299.84 -> collect 299.84<br>Billing units: tacrolimus 0.5 mg x 120 = 60; mycophenolate 500 mg x 120 = 240; mycophenolic acid 360 mg x 60 = 120; prednisone 5 mg x 30 = 150; everolimus 0.75 mg x 60 = 180; Envarsus 4 mg x 30 = 480; Yupelri 175 mcg x 30 = 5,250; albuterol 2.5 mg x 120 = 300; ipratropium 0.5 mg x 120 = 60; budesonide 0.25 mg or 0.5 mg = 1 per vial; insulin 20 per 10 mL vial. Fees: one nebulizer fee per patient per period (33.00 for 30 days, 66.00 for 90 days, 57.00 for a first-ever order) whatever the number of drugs; immunosuppressants 24.00 for the first prescription and 16.00 for each further one. Insulin used in a pump has no deductible and is capped at 35.00 a month. Sequestration never changes the patient's share.
   - The work **agrees**: C.O. is 84.48 against 84.47, total 1,497.64: a one-cent rounding difference the work itself flags.
4. REFUNDS: patients 581.33 (20210 21.93, 20238 25.00, 20472 100.00, 20281 283.00, 20290 151.40). Payers 891.33 (Old North State Mutual 227.27, Southern Loom plan 664.06). Total 1,472.66.
   - The work **agrees**
5. WRITE-OFFS FOR MS. KING'S APPROVAL: MQB-Q balances 346.91 (20233 139.00 and 31.80, 20238 53.79, 20241 71.02, 20246 51.30); approved assistance 93.13 (20337 21.93, 20342 71.20); 20319 109.00; 20472 672.00; 20509 414.00. For 20472 and 20509, an appeal by about 8/17/2026 before write-off is an acceptable alternative, as long as the patient is not billed. 20290 is written off only if the nursing facility will not pay.
   - The work **agrees**
6. PLAN PAYMENTS: Old North 405.21, Carolina Guardian 217.34, Dogwood 43.86, Yadkin 279.71, retiree plan 664.06, Triad Senior Advantage 87.75, NC Medicaid 18.40; total 1,716.33.
   - The work **agrees**
7. UNANSWERED APRIL CLAIMS: billed 4/17 or 4/20, so no action yet beyond a routine status check. A grouped entry is acceptable. Medicare's filing limit is one year from service.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Nursing facility takeback, account 20290 (remittances of 4/7 and 4/14, account note 2/23, ledger, deductible check). FB and WO are two sides of one 890.90 recovery. The 151.40 from the patient and 227.27 from Medigap must also go back, and the restored deductible changes the May 4 estimate from 0.00 to 57.54.
- Medicaid categories (coverage file, Medicaid remittance, notes). Only MQB-Q bars billing the patient for Medicare cost sharing. MQB-B and MQB-E do not. A staff note on 20351 says the opposite. MQB-Q starts 2/1 for 20233 and 5/1 for 20257, the latter shown only in a note.
- ABNs (scans read against delivery dates and notes). All three denials are coded PR-50 on the remittance, but only 20164's notice is valid. 20472 signed after delivery and 20509 checked no option.
- Deductible roll-forward (deductible check of 3/31, April remittances, unanswered April claims, Medigap plan letters). The portal figure is out of date for every account with deductible left.
- Corrected claim on 20281 (remittance 4/7, ledger, notes). Medicare moved the 283.00 deductible to another provider, so the patient is owed 283.00. Carolina Guardian now owes a further 56.60 (72.19 less 15.59 already paid), and the corrected claim was not forwarded, so it must be sent.
- Near-expired filing and appeal rights (20314 and 20331). The files give service and denial dates but not the time limits. 20331 is not on any April remittance and is found only in the ledger and a note.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | All three Medicare remittances are posted by claim and agree to the bank deposits. | Net claim payments are 7,131.24 (4/7), 2,850.56 (4/14) and 1,583.31 (4/20), total 11,565.11. They agree to deposits of 8,022.14, 1,959.66 and 1,585.45 (total 11,567.25) after provider adjustments of -890.90, +890.90 and -2.14. The 2.14 is identified as interest income, not credited to a patient. Contractual and sequestration amounts are posted as pharmacy adjustments. |
| c2 | 7 | Account 20290's reversed February claim and the two provider adjustments are treated as one takeback. | Claim 2/4/2026: Medicare's 890.90 is removed once. The FB of -890.90 on 4/7 only delays recovery, and the WO of +890.90 on 4/14 is the recovery of the same money, not a second loss. The cause is named as the Medicare-paid nursing facility stay of 1/29 to 2/19. The charge is taken up with Reedy Fork Nursing & Rehabilitation, or written off with approval, and never billed to the patient or Medigap. |
| c3 | 11 | The April 30 statement list shows the right accounts and amounts. | 27 accounts totaling \$2,412.12. Expected: 20107 R.D. 74.24; 20112 M.W. 30.08; 20126 E.S. 290.84; 20131 J.K. 30.43; 20149 T.M. 57.62; 20153 N.G. 135.56; 20164 C.R. 421.98; 20175 S.B. 139.00; 20188 G.T. 75.00; 20205 C.O. 119.01; 20219 L.C. 57.12; 20226 A.Y. 74.03; 20233 W.T. 139.00; 20252 J.W. 19.76; 20257 E.A. 51.30; 20263 C.M. 72.19; 20302 V.S. 21.93; 20325 K.W. 27.80; 20342 F.G. 71.20; 20348 M.T. 72.19; 20351 L.B. 108.23; 20356 J.R. 30.43; 20360 S.H. 25.98; 20366 E.C. 21.93; 20377 H.D. 56.83; 20382 C.T. 177.02; 20509 B.W. 11.42. Full points for at least 25 of the 27 amounts right (within 0.05) and no more than one account added that should not be billed. |
| c4 | 8 | Medicaid category and start date decide who may be billed. | All four: (1) 20351 (MQB-B) is billed 108.23 and 20252 (MQB-E) 19.76, because these categories only pay the Part B premium; the 'do not bill' note on 20351 is addressed and overruled. (2) 20233 is billed 139.00 for January only, since MQB-Q began 2/1/2026. (3) 20233 Feb and Mar, 20238, 20241 and 20246 are billed nothing although Medicaid paid little or nothing. (4) The 25.00 taken from 20238 is refunded. |
| c5 | 10 | Each Advance Beneficiary Notice (ABN) is tested for validity before the denied drug is billed to the patient. | 20164: valid (signed 3/13, before the 3/16 delivery, Option 1 checked), so 414.00 is billed and the statement is 421.98. 20472: signed 3/12, after the 3/9 delivery, so it is invalid; 672.00 is not billed and the 100.00 is refunded. 20509: no option checked, so it is invalid; 414.00 is not billed and only 11.42 is. The worker says why the remittance's 'PR' code does not settle it. |
| c6 | 6 | Claims awaiting another payer are held off statements with the correct reason. | All six held: 20214 (3/20, forwarded to Dogwood, no EOB); 20219 (3/25, forwarded, no EOB, while its 2/12 claim of 57.12 is billed); 20296 (3/12, never forwarded because code MA18 is absent, so the pharmacy must bill Dogwood for 296.12); 20268 (retiree plan paid as primary); 20302 (3/12, Medicare Advantage from 3/1, while its 2/10 claim of 21.93 is billed); 20308 (wife's employer plan is primary). |
| c7 | 10 | One estimated patient share is shown for each of the 27 May deliveries, with correct working. | Total \$1,497.63; seven orders are 0.00. Expected by account: 20112 29.52; 20171 0.00; 20205 84.47; 20290 57.54; 20192 0.00; 20356 29.90; 20366 12.27; 20377 56.08; 20382 177.02; 20149 57.62; 20342 144.46; 20238 0.00; 20153 90.93; 20257 0.00; 20337 0.00; 20281 0.00; 20371 132.18; 20107 57.54; 20263 73.82; 20252 19.45; 20351 29.90; 20175 8.30; 20219 57.54; 20222 57.62; 20302 21.63; 20233 0.00; 20126 299.84. Full points for at least 25 right within 0.05. Working shows billing units, Q2 allowables and dispensing or supply fees. |
| c8 | 8 | May estimates roll the deductible forward through April remittances and unanswered April claims. | Amounts to collect: 20107 57.54; 20153 90.93 (56.84 deductible left); 20175 8.30 (8.30 left); 20219 57.54; 20290 57.54. For 20290 the reversed February claim gives back 151.40 of deductible; the April claim uses 57.54, leaving 93.86. Plans G and N do not pay the deductible. 20192 collects 0.00 because Plan F does. All six right. |
| c9 | 7 | Special payment rules are applied to the May orders they affect. | All seven: 20149 and 20222 are 57.62 each (insulin capped at 35.00 a month; 20222's Medigap ends 4/30). 20382 is 177.02 (90-day insulin capped at 105.00). 20371 is 132.18 (first-ever nebulizer order uses the 57.00 fee G0333, not 33.00). 20366 is 12.27 (April claim uses part of the 33.90 left before the plan maximum). 20257 is 0.00 (MQB-Q from 5/1). 20342 is 144.46 (assistance expired 3/31). |
| c10 | 9 | The refund list names the right payee and amount for every credit. | Patients: 20210 21.93; 20238 25.00; 20472 100.00; 20281 283.00; 20290 151.40 (total 581.33). Payers: Old North State Mutual 227.27 for 20290; Southern Loom retiree plan 664.06 for 20268, not to the patient. Grand total 1,472.66. For 20268, also accept returning the overpaid part after the plan reprocesses, if the plan is clearly the payee. |
| c11 | 6 | The two claims about to expire are found and put first with correct dates. | 20314 (service 4/29/2025, 1,205.00 billed): a new corrected claim must reach Medicare by 4/29/2026, one year from service; it cannot be appealed because of code MA130. 20331 (denied 12/30/2025, 130.00 billed): an appeal (redetermination) with the pulmonology notes is due by 5/4/2026, which is 120 days after presumed receipt on 1/4; 4/29/2026, counted from the remittance date, is also acceptable. |
| c12 | 4 | Other denied claims have the right next step. | 20277: appeal the 1,995.00 Yupelri denial using the 2/26 visit note, due about 8/17/2026 (8/12 acceptable); patient not billed. 20319: filed too late (limit 2/11/2026), write off 109.00 with approval; patient not billed. 20325: duplicate, close it, as the original was paid on 4/7. 20302 (3/12): bill Triad Senior Advantage. 20308: bill Gate City Tooling plan first, then Medicare. All five right. |
| c13 | 3 | The two open items between plan EOBs and the bank are reported. | Yadkin Valley check 118820 for 279.71 has an EOB but is not in the bank through 4/20. Dogwood ACH 337183902 for 166.02 is in the bank with no EOB; it is left unapplied and noted as matching 20214's coinsurance. |
| c14 | 5 | The memo lets Ms. King act without opening the workbook. | Two pages or fewer. Opens with the 4/29 refiling or the items needing approval. Gives the statement, May and refund totals. Explains the contested calls (at least 20351, 20472, 20509, 20290, and 20348, where the driver's promise to write off the share is not honored). Lists write-offs for approval instead of treating them as done. Figures match the workbook. |

Fatal mistakes:

- Statements would bill a Qualified Medicare Beneficiary (20238, 20241, 20246, or 20233 for February or March) for Medicare deductible or coinsurance.
- Amounts coded as the pharmacy's own loss on remittances (contractual, sequestration, late filing or nursing facility denials) are generally billed to patients.
- There is no usable statement list by account, or no May amount by order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
