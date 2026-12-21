# Reconcile May receivables to the general ledger

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › everyday assignment for O\*NET task 23243

> **O\*NET task:** Resolve discrepancies in accounting records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a linen service's customer balances and its general ledger disagree for May, then prepare the reconciliation and the correcting entries for approval. |
|:---|:---|
| Employer (invented) | Red Hills Linen & Uniform Service, Tallahassee, FL |
| To hand over | Excel reconciliation workbook with correcting entries |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket BIL-26-0611**  
> **Queue:** Billing Office, Red Hills Linen & Uniform Service, Tallahassee  
> **Opened:** Wed 06/03/2026, 8:40 AM  
> **Requested by:** Amy Sanders, Controller  
> **Type:** Month-end, AR reconciliation  
> **Due:** Fri 06/05/2026, noon
>
> **Subject: May AR aging does not agree to GL 1200**
>
> The May 31 aging and GL account 1200 are apart, and I can't close period 05 until they reconcile. Please find every item that makes up the difference and prepare the entries to correct it.
>
> Use the same workbook layout Josiah used for April: Rec, Batch Tie-Out, JE, AR Adj. His April file is attached. Please check that his open items cleared.
>
> Also, Fatima Hall at Lake Ella Cafe & Catering says her statement shows two invoices she already paid. Her email is attached. Find where that payment went and put the correction on the AR Adj tab with the others.
>
> What I need back is one Excel workbook, `AR_Control_Rec_2026-05.xlsx`, with all four tabs filled in. Date the entries 05/31/2026. I will approve and post the JEs, and Vikram will approve the AR adjustments, so leave the approval lines blank. You don't need to post anything or write to the customer. Vikram will send her a new statement once the adjustment is in.
>
> **Attachments**
> - AR_Aging_2026-05-31.xlsx (summary and open items)
> - AR_Transaction_Register_2026-05.csv
> - GL_Detail_1200_2026-05.xlsx (1200 detail, plus the full journal listing for the other side of each entry)
> - Deposit_Log_2026-05.xlsx (Henry's log)
> - AR_Control_Rec_2026-04.xlsx
> - AR_Posting_Procedure.docx
> - Backup_Packet_2026-05.pdf (interface log, credit batch AB-0522, bank return notice, 5/20 ACH detail, deposit scans for 5/8 and 5/12)
> - Email_Lake_Ella_Cafe_2026-06-02.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR\_Aging\_2026-05-31.xlsx](inputs/AR_Aging_2026-05-31.xlsx) · Excel workbook, 37 KB
- [AR\_Control\_Rec\_2026-04.xlsx](inputs/AR_Control_Rec_2026-04.xlsx) · Excel workbook, 14 KB
- [AR\_Posting\_Procedure.docx](inputs/AR_Posting_Procedure.docx) · Word document, 38 KB
- [AR\_Transaction\_Register\_2026-05.csv](inputs/AR_Transaction_Register_2026-05.csv) · CSV table, 106 KB
- [Backup\_Packet\_2026-05.pdf](inputs/Backup_Packet_2026-05.pdf) · PDF, 20 KB
- [Deposit\_Log\_2026-05.xlsx](inputs/Deposit_Log_2026-05.xlsx) · Excel workbook, 7 KB
- [Email\_Lake\_Ella\_Cafe\_2026-06-02.eml](inputs/Email_Lake_Ella_Cafe_2026-06-02.eml) · email, 1 KB
- [GL\_Detail\_1200\_2026-05.xlsx](inputs/GL_Detail_1200_2026-05.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AR\_Control\_Rec\_2026-05.xlsx](output/AR_Control_Rec_2026-05.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Amy, the May workbook is ready with all four tabs filled in, and account 1200 reconciles to zero. GL 1200 was 275,378.25 and the aging was 270,620.97, a difference of 4,757.28. Both adjust to **272,460.25**.
>
> **GL corrections (JE tab, five sets, dated 05/31/2026)**
>
> | Set | Item | Effect on 1200 |
> |---|---|---|
> | 1 | WO-0428, April write-off never posted | (218.36) |
> | 2 | IB-0514, linen keyed 7,690.20 instead of 7,960.20 | 270.00 |
> | 3 | CR-0514, deposit posted twice (05/14 and 05/15) | 2,262.77 |
> | 4 | CR-0520E, State of Florida ACH posted to Other Income | (3,506.60) |
> | 5 | AB-0522, customer credits rejected by the interface | (573.89) |
>
> **Customer account corrections (AR Adj tab, for Vikram)**
> - **Railroad Square Taproom:** check 4327 was returned, so three invoices go back on the account for 1,389.28.
> - **Persimmon Hill Event Catering:** check 9507 was keyed 450.00 too high.
> - **Lake Ella Cafe & Catering:** Fatima is right. Check 1366 for 876.72 was posted to Lake Ella Inn (10658) instead of her account (10651). The adjustment moves it to invoices 419544 and 419649, with no effect on the total.
>
> **Timing item, no entry:** CR-0529 for 1,151.92 was deposited 06/01. After everything is posted, GL 1200 will read 273,612.17 and the aging 272,460.25. That 1,151.92 gap is expected.
>
> **April open items:** CR-0430 cleared on 05/01. WO-0428 did not clear. Set 1 replaces Josiah's 05/01 entry, so please post only one of them.
>
> **Before you approve**
> - The entries lower May income by 3,770.45. They also lower book cash by 2,262.77, which affects the bank rec, and sales tax payable by 40.04.
> - Fatima wants this cleared before her Friday check run, so Vikram may want to approve those lines first. Her corrected balance is 2,369.09, including invoice 419964 (507.35, dated 04/30), which is still open.
> - The May 31 balances for Lake Ella Inn, Persimmon Hill and Railroad Square were understated, so they may need new statements too.
> - Railroad Square's \$40 returned-check charge is not in these entries. It goes on their next route invoice.
> - Big Bend Diesel has a 35.00 unapplied credit from check 6456. It isn't part of the difference, and I had no check copy or stub for it, so I left it alone.
>
> I left the preparer, reviewer, approval, date and batch number lines blank. I added three small sections to Josiah's layout: April item status and expected balances on Rec, and a balance proof on Batch Tie-Out.
>
> The file is `output/AR_Control_Rec_2026-05.xlsx`.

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

- **Nothing**. The two ledgers reconcile to zero. Every error is traced to its source and corrected on the right tab, the customer's missing payment is found and moved, and April's open items are checked. The entries are ready for approval.
- **Nothing** (counts). Every cause of the gap is found and traced to its source document. The two ledgers agree to the penny, the corrections are in the right places, and the customer's missing payment is located and fixed.
- **Nothing**. Every difference between the two ledgers is found, traced to its source and corrected on the right side, leaving zero unexplained. The customer's missing payment is located and fixed. Entries are ready for approval.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook explains the full \$4,757.28 gap between the ledger and the customer balances. Its correcting entries match the source records, and it traces Lake Ella Cafe's missing payment to Lake Ella Inn's account. No mistakes were found, and it is ready for approval.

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
| What it does best | It finds every reconciling item, corrects each in the right ledger, and brings the unreconciled difference to zero with support cited line by line. | It finds every item behind the difference, corrects each in the right ledger with traceable support, and reconciles to exactly zero. | Finds every item behind the difference, corrects each in the right ledger, and reconciles to exactly zero with support cited line by line. |
| What holds it back | The preparer line is blank and the missing April write-off and Lake Ella answer sit in table rows rather than being flagged up front. | The "Prepared by" lines are blank, and the note that the April write-off was never posted sits low on the Rec tab. | The uncleared April write-off and the Lake Ella answer sit inside the tabs, with no short note up front pointing the controller to them. |
| Why this grade | Both ledgers agree at 272,460.25, every entry is ready to approve, and the customer's missing payment is traced and moved. It also catches the unposted April entry and warns against posting it twice. Many clerks would miss something. | Every error checked against the source records is right, the two balances agree exactly, and the customer's missing payment is traced and fixed. It also shows the balances to expect after posting, which many clerks would omit. | Both ledgers reconcile to the same balance, and the entries match the bank notices, check scans and procedure. It catches the unposted April write-off, traces the customer's missing payment and can be approved as it stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every item behind the difference is found, traced to the records and corrected in the right ledger. The two balances agree, the customer's missing payment is located, and approval lines are blank as asked.
- **Nothing** (counts). I checked the differences against the ledgers, bank papers and check stubs. Every item is found, corrected in the right place, and the two balances agree. Lake Ella's payment is traced, and approval lines are left blank as asked.
- **Nothing**. Every item behind the difference is found and agrees with the source records. The corrections balance, the accounts reconcile to zero, and the customer's missing payment is traced and fixed. It is ready for approval and posting.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook explains the whole 4,757.28 gap between the customer balances and the general ledger, with correct, well-supported entries. It also traces Lake Ella Cafe's missing payment to the wrong account. Every figure checked agrees with the source files, and nothing needs correcting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every item in the 4,757.28 difference is found, corrected in the right ledger, and traced to its source document, leaving zero unreconciled. | Finds every item behind the 4,757.28 difference, corrects each in the right ledger with cited support, and reconciles to exactly zero. | Finds every item behind the 4,757.28 difference, corrects each in the right ledger, and brings both sides to 272,460.25 with support cited. |
| What holds it back | The covering message is long, and the extra proof sections add a little reading beyond the April layout. | The journal and adjustment descriptions are dense and repeated on every line, and the covering message is somewhat long. | The covering message is long, and full explanations repeat on every journal line, so the controller has more to read than she needs. |
| Why this grade | I checked the figures against the source files and they agree. The controller can approve and close. It also warns about double-posting the April entry, income and cash effects, and customers needing new statements, which many clerks would omit. | Every error was found and fixed in the right place, and the books agree. It also traces the customer's missing payment, warns against posting April's entry twice, and shows the effect on income and cash. | Every error was found and fixed in the right place, the books agree to the penny, and the customer's payment was traced. It also warns about double posting and income effects, which many clerks would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all AR register batches and GL 1200 postings with code: every amount and date on Batch Tie-Out agrees, no batch missing, and the total difference is 4,757.28.
- Worked out the reconciling items independently: the same five GL errors, one timing item and three AR items. Both sides adjust to 272,460.25 with zero unreconciled.
- AR roll-forward (263,978.98 + 264,104.33 - 255,125.08 - 2,039.98 - 297.28) agrees to the aging at 270,620.97.
- Checked each JE set against the journal listing, interface log, credit batch edit list and ACH detail: accounts, debit/credit direction, amounts, journal numbers and trace number are right. Debits equal credits at 6,831.62.
- IB-0514: register linen is 7,960.20 against 7,690.20 keyed in the GL. Uniform, facility and tax agree, so the 270.00 entry to 4010 is right.
- CR-0514: the deposit log shows one deposit, D70684, and the GL has both GJ05-004 and CR05-014. The reversal is right.
- Matched 70 invoice lines from the check stubs and ACH addenda to the register: the only exceptions are invoices 419544 and 419649 (Lake Ella check 1366).
- AR Adj lines: customer numbers, invoices, receipt numbers, reason codes, amounts and directions agree to the register, aging and bank notice. The \$40 charge is correctly left out, as the procedure requires.
- April open items: CR-0430 cleared through CR05-001 on 05/01. WO-0428 has no entry in period 05, as reported.
- Message figures recomputed: income effect 3,770.45, cash 2,262.77, sales tax 40.04, Lake Ella Cafe balance 2,369.09, expected GL 273,612.17 and expected gap 1,151.92 all agree.
- Recomputed open balances for all May invoices from the register: they agree to the aging, with no receipt applied to another customer's May invoice.
- Looked at all four page images and traced the formulas: all four tabs are filled in and readable, the links are correct, and the approval lines are blank as asked.

Inspector 2:

- Summed the AR register by batch and by type: all May batch totals, invoices 264,104.33, receipts (255,125.08), credits (2,039.98) and write-offs (297.28) agree to the Batch Tie-Out and roll-forward
- Rebuilt GL 1200 by batch from the 1200 detail: every 'Per GL 1200' figure agrees, and the total difference is 4,757.28
- Compared every invoice batch in the journal listing with the register by revenue and tax account: only IB-0514 differs, linen 7,690.20 against 7,960.20
- Reworked both sides of the Rec: GL and AR each adjust to 272,460.25, the unreconciled difference is zero, and the CR-0529 timing item leaves 1,151.92 after posting
- Checked each JE set against the journal listing, deposit log, interface log and credit edit list: accounts, debit and credit direction, amounts, references and the 05/31 date are right; debits equal credits at 6,831.62
- Matched the deposit scans for CR-0508 and CR-0512 and the 5/20 ACH addenda to the register line by line: only check 1366 (wrong account) and check 9507 (450.00 over) differ
- Checked the AR Adj lines against the procedure: invoices, amounts, original dates, reason codes RC/KE/TR and directions are right; net change is 1,839.28
- Tested open items against register activity and summary balances: no other misposting found; the Big Bend Diesel 35.00 credit exists and is disclosed
- Checked the April open items: CR-0430 cleared through CR05-001 on 05/01, and WO-0428 has no May entry
- Checked the claims in the message: income effect 3,770.45, cash 2,262.77, sales tax 40.04, Lake Ella Cafe balance 2,369.09 and invoice 419964 at 507.35 all agree
- Viewed all four page images: all four tabs are present and readable, and the approval lines are blank as asked

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Starting point: GL 1200 is \$275,378.25 and the AR aging is \$270,620.97 at 05/31/2026, a difference of \$4,757.28. The register activity of +\$6,641.99 rolls the April aging of \$263,978.98 forward to the May aging.
   - The work **agrees**
2. Adjusted balance on both sides is \$272,460.25, unreconciled difference zero. After the JEs post, GL 1200 will be \$273,612.17, which exceeds adjusted AR only by the \$1,151.92 timing item.
   - The work **agrees**
3. Five GL entries. (1) IB-0514 keyed by hand with linen revenue 7,690.20 instead of 7,960.20: Dr 1200 / Cr 4010 \$270.00. (2) Deposit CR-0514 posted twice (GJ05-004 and CR05-014): Dr 1200 / Cr 1010 \$2,262.77. (3) State of Florida ACH in CR-0520E coded to Other Income: Dr 4900 / Cr 1200 \$3,506.60. (4) Rejected credit batch AB-0522: Dr 4090 \$533.85, Dr 2200 \$40.04 / Cr 1200 \$573.89. (5) April write-off WO-0428 never posted: Dr 1290 / Cr 1200 \$218.36. Net effect on 1200 is a \$1,766.08 decrease.
   - The work **agrees**
4. Returned check 4327, Railroad Square Taproom (10884), \$1,389.28: already in the GL (GJ05-001) but not in AR. Reinstate invoices 419617 \$459.89, 419722 \$462.73 and 419827 \$466.66, code RC. No GL entry, and the \$40 returned-check charge is left out.
   - The work **agrees**
5. Persimmon Hill Event Catering (10854), check 9507, receipt R05816: keyed as \$2,612.26 but the check and deposit were \$2,162.26. Increase AR by \$450.00 to remove the false on-account credit, code KE. No GL entry.
   - The work **agrees**
6. Lake Ella Cafe & Catering (10651), check 1366 for \$876.72, was posted on account to Lake Ella Inn (10658) as receipt R05794 in CR-0508. Transfer it, code TR: increase 10658 by \$876.72 and apply to 10651 invoices 419544 \$432.31 and 419649 \$444.41. Net effect on total AR is zero.
   - The work **agrees**
7. Timing item with no entry: check batch CR-0529, \$1,151.92, posted in AR 05/29 and deposited 06/01.
   - The work **agrees**
8. April open items: CR-0430, \$2,225.90, cleared with the 05/01 deposit. WO-0428, \$218.36, did not clear and still needs its JE.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
