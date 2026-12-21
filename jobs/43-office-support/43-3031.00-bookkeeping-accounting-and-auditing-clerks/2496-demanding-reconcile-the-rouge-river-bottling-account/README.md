# Reconcile the Rouge River Bottling account

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2496

> **O\*NET task:** Reconcile or note and report discrepancies found in records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reconcile a grocery chain's ledger to a soft drink bottler's February statement, establish what is really owed, and brief the controller before a payment call. |
|:---|:---|
| Employer (invented) | Beaubien Markets, Inc., Detroit, MI |
| To hand over | Excel reconciliation workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 22) |
| Left for a person after the AI | **8 minutes**, so 99.3% of a person's time is saved (three judges: nothing, 8 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Hayes <chayes@beaubienmarkets.com>  
> **To:** Benjamin Le <ble@beaubienmarkets.com>  
> **Cc:** Helen Romero <hromero@beaubienmarkets.com>  
> **Date:** Tuesday, March 10, 2026, 8:12 AM  
> **Subject:** Rouge River Bottling, February statement
>
> Morning Benjamin,
>
> I'm handing you Rouge River. Caleb's moved over to produce, so this one is yours now.
>
> Their statement says we owed them \$476,030.16 at February 28, with \$133,196.31 of it past due. Our ledger says \$213,056.03. Earl Ferguson over there wants the past due cleared by Monday or our stores go C.O.D. Patricia Harvey (our controller) has a call with him Thursday at 2, and right now I couldn't tell her which number to believe.
>
> So please reconcile the account as of 2/28, to the penny, from both sides. I don't just want a list of what doesn't match. I want the number we really owed them under the agreement, how much of that past due is real, and what we should send them this Friday on top of the regular weekly run.
>
> Two things from you by end of day Wednesday:
>
> 1. An Excel workbook with the reconciliation and the detail behind every reconciling item, by document number, so someone else could follow it or pick it up next month. Show what we need to fix on our books, with the entries, and what they need to fix on theirs.
>
> 2. A memo to Patricia in Word, two pages max. She knows accounting but not this account, so tell her what we owe, what to pay, what to ask Earl for, and anything she should know before she picks up the phone.
>
> Everything I have is in the folder: the statement, our ledger (run yesterday, so it goes a bit past month end), their invoice lines, the store receiving log, the empties tickets, our ACH detail, the disbursement account activity, the supply agreement, Caleb's January rec, and a couple of emails with the invoice copies Earl sent. Helen's team keeps the receiving log and the pickup tickets, and you can take the store counts as good.
>
> Don't post anything or write to Rouge River yet. Patricia will want to see it first.
>
> Thanks, I owe you a coffee.
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACH\_remittance\_detail\_JanFeb2026.csv](inputs/ACH_remittance_detail_JanFeb2026.csv) · CSV table, 94 KB
- [AP\_ledger\_RRB\_thru\_030926.xlsx](inputs/AP_ledger_RRB_thru_030926.xlsx) · Excel workbook, 99 KB
- [DSD\_receiving\_log\_JanFeb2026.csv](inputs/DSD_receiving_log_JanFeb2026.csv) · CSV table, 44 KB
- [Disbursement\_acct\_3316\_activity.csv](inputs/Disbursement_acct_3316_activity.csv) · CSV table, 21 KB
- [Empties\_pickup\_tickets\_JanFeb2026.csv](inputs/Empties_pickup_tickets_JanFeb2026.csv) · CSV table, 16 KB
- [RE\_Beaubien\_past\_due.eml](inputs/RE_Beaubien_past_due.eml) · email, 2 KB
- [RRB\_EDI810\_lines\_JanFeb2026.csv](inputs/RRB_EDI810_lines_JanFeb2026.csv) · CSV table, 749 KB
- [RRB\_invoice\_copies.pdf](inputs/RRB_invoice_copies.pdf) · PDF, 14 KB
- [RRB\_notice\_2026-01-28.eml](inputs/RRB_notice_2026-01-28.eml) · email, 1 KB
- [RRB\_rec\_013126.xlsx](inputs/RRB_rec_013126.xlsx) · Excel workbook, 10 KB
- [RRB\_statement\_20-41187\_022826.pdf](inputs/RRB_statement_20-41187_022826.pdf) · PDF, 58 KB
- [RRB\_supply\_agreement\_2025-27\_extract.pdf](inputs/RRB_supply_agreement_2025-27_extract.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Rouge\_River\_022826.docx](output/Memo_Rouge_River_022826.docx) · Word document, 39 KB
- [RRB\_reconciliation\_022826.xlsx](output/RRB_reconciliation_022826.xlsx) · Excel workbook, 230 KB

Memo\_Rouge\_River\_022826.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Rouge_River_022826.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Rouge_River_022826.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carmen,
>
> The Rouge River workbook and Patricia's two-page memo are done. Both sides now reconcile to the same number, to the penny.
>
> | | Amount |
> |---|---|
> | What we really owed at 2/28 | **\$335,815.03** |
> | Past due that is real, of their \$133,196.31 | **\$106,706.25** |
> | Send this Friday, on top of the \$109,710.42 regular run | **\$85,874.38** |
>
> **What happened**
> - **Returned payment:** Our 2/13 payment of \$92,946.34 went to their closed bank account and came back 2/19. It has been in GL 1199 since, while our ledger shows those invoices as paid. We owe it. They gave 13 days' notice of the bank change instead of the required 30, so they can't charge a finance charge on it.
> - **Errors neither side had caught:** They billed nine January deliveries twice (\$8,140.71) and got container deposits wrong (net \$12,435.60 in our favor).
> - **Our own error:** We deducted a \$9,148.50 promotion allowance on 3/6 that we hadn't earned. We had 11,927 qualifying cases and needed 12,000. Friday's payment gives it back, and Patricia should raise it before Earl does.
>
> **Needed this week**
> 1. **Written notice to Rouge River by Thursday, 3/12.** Friday's figure depends on it, and a \$248.60 shortage claim expires that day. If the notice isn't out, send \$107,426.55 and deduct next week.
> 2. **Order of posting on Friday.** If our entries post or the holds come off before the run is cut, the run will pick up some of these items. Cut the extra payment by the same amount so we don't pay twice.
>
> **Please check**
> - **Deposits:** The agreement only says "as required by Michigan law." I read that as carbonated drinks only. If Earl disputes it, send \$98,309.98 instead.
> - **Entries 3, 4 and 5:** The ledger report doesn't show which accounts the originals hit, so I assumed the split between product and deposits.
>
> **Another vendor:** GL 1199 also holds \$4,318.75 from the same bank return. It belongs to Motor City Pallet Exchange, and I see no sign they've been repaid.
>
> Nothing has been posted or sent to Rouge River. The last tab has a checklist for the March rec.
>
> Benjamin
>
> Files are in output/:
> - RRB_reconciliation_022826.xlsx
> - Memo_Rouge_River_022826.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both sides reach the same balance, and the past-due figure, Friday payment, entries and urgent deadline are right and well supported. The remaining slips are loose wording that would not change the payment or the main requests.
- **8 minutes** (counts). The balance, true past due and Friday payment are right and well supported. But the controller would go into Thursday's call asking as a favor for refunds, probably worth several thousand dollars, that the agreement entitles the company to claim.
  - Reword the memo and workbook so refunds of tea deposits charged before January are claimed as a right under the agreement's 12-month correction rule, not asked for as a favor. (8 minutes)
- **10 minutes**. The balance, past-due figure and Friday payment are sound and well supported. But the controller is told to ask as a favor for refunds the company can claim by right, possibly worth several thousand dollars.
  - In the memo and the workbook's list for Rouge River, move the pre-January tea deposits from favors to amounts we can claim under the agreement's 12-month correction rule. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the controller to ask "as a favor" about tea deposits charged before January, and the workbook lists them as not owed. The agreement lets either side correct billing errors for 12 months, so this is a right she could give away. *(reasoning or advice)*

Slips that would do no harm:

1. The fallback says that if the notice is not out by Friday, all deductions can be taken next week. By then the \$248.60 shortage claim has expired and the \$298.32 one expires that day. The memo gives these deadlines elsewhere. *(reasoning or advice)*
2. The memo, message and workbook put "as required by Michigan law" in quotation marks as the agreement's words. The clause actually says "at the rate and on the containers required by Michigan law", which supports the company's argument slightly better. *(wording)*
3. The memo asks Rouge River to post \$1,991.34 of credits "we have already deducted". Of that, \$407.86 was inside the February payment that bounced, so Rouge River has not yet seen those deductions. *(fact or figure)*
4. The memo says every figure is listed by document number in the workbook. The regular Friday run, the March 6 payment and the March empties credits are typed-in totals with no document list. The run and March credit totals are correct. *(missing)*

The verdict: The reconciliation is right to the penny from both sides, and the Friday payment is sound and well explained. The main fault is advice that treats a contractual right to recover older tea deposits as a favor; the other slips are small.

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
| What it does best | It reconciles both balances to the same penny and catches duplicate bills, deposit errors and an unearned allowance that neither side had noticed. | It brings both sides to \$335,815.03 to the penny and finds duplicate billings, wrong deposits and an unearned allowance that neither company had noticed. | It brings both sides to \$335,815.03 to the penny, catching duplicate billings, deposit errors and an unearned allowance that neither company had noticed. |
| What holds it back | It tells the controller to ask as a favor for old tea deposit refunds that the agreement gives the company a right to correct. | It tells the controller to ask as a favor about pre-January tea deposits, though the agreement gives a 12-month right to correct them. | It tells the controller to ask as a favor for old tea deposit corrections that the agreement gives the company a right to claim. |
| Why this grade | It gives the true debt, the real past due and Friday's payment, each traced to documents, and finds hidden errors most clerks would miss. The one real mistake concerns an unquantified side claim and changes none of those figures. | It gives the three numbers asked for, backs them by document number, and prepares the controller well for her call. Most experienced clerks would miss some hidden errors. The slips are small beside that. | The balance, real past due and Friday payment are all worked out and traceable, with usable advice for the call. Most bookkeepers would miss some hidden errors; the slips here leave the main numbers unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the statement PDF: 530 open lines foot to 476,030.16, past due to 133,196.31, and the 97 finance-charge lines to 1,648.51. All agree.
- Rebuilt the ledger balance at 02/28 from postings: 213,056.03. Agrees.
- Rebuilt both sides independently (timing, returned ACH, no-EDI invoices, duplicates, deposits, shortages): 335,815.03 holds.
- Re-priced all 770 EDI invoices against Schedules A and B. No price, allowance or extension errors, as the work says.
- Recomputed deposits by SKU: over-billed 15,889.20, under-billed 3,453.60, net 12,435.60. Agrees.
- Matched EDI to the receiving log: nine duplicates (8,140.71), four invoices billed late, and all 20 short deliveries. Values and 30-day deadlines agree.
- Recounted Tier 2 cases: 12,198 - 151 - 176 + 56 = 11,927, under 12,000. Agrees.
- Recomputed the regular 03/13 run: 92 invoices and 46 empties credits, 109,710.42. The due-date window matches prior runs.
- Split the past due by payment run and document: 106,706.25 real. Finance charge valid part 59.39, invalid part 1,589.12. Agrees.
- Recomputed Friday's payment and its alternatives (85,874.38, 107,426.55, 98,309.98, 86,877.58). Agree.
- Traced the returned ACH through the bank activity: 02/17 debit, 02/19 return of 97,265.09 including Motor City 4,318.75. Agrees.
- Checked all empties tickets against ledger and statement. Only 0483127 (posted twice), E482984 and E483347 are exceptions beyond those already in deduction lines.
- Recalculated the workbook in LibreOffice: no value changed. Entries balance at 128,305.04.
- The memo is two pages. Page images are readable.

Inspector 2:

- Statement re-read from the PDF: 530 open lines foot to 476,030.16 and past due foots to 133,196.31. Agrees.
- Ledger postings through 02/28 foot to 213,056.03. All 569 rows on the Doc match tab agree to the statement and ledger.
- Returned 02/13 ACH (92,946.34, bank refs 604704 and 604837, GL 1199) and the 02/27 ACH in transit (106,464.02) traced to remittance and bank files. Agree.
- EDI lines tested against Schedule A prices, the 1.25 allowance window and extensions. No exceptions, as claimed.
- EDI matched to the receiving log: nine duplicates = 8,140.71 and four valid late-billed deliveries. Agree.
- Deposits recomputed by SKU: over-billed 15,889.20, under-billed 3,453.60, net 12,435.60 on 1,657 lines. Agrees, including the split by payment run.
- All 20 short deliveries checked for value, 30-day deadline and claim status. Agree.
- Tier 2 count: 12,198 - 151 - 176 + 56 = 11,927. Agrees; allowance not earned.
- Finance charge: 97 lines = 1,648.51, of which 59.39 is valid and 1,589.12 is not. Agrees.
- Regular run due 03/13-03/19 = 109,710.42 (92 invoices, 46 empties). The window matches earlier runs.
- Friday payment of 85,874.38, the fallbacks of 107,426.55 and 98,309.98, and the proof after payment all recompute.
- Journal entries balance at 128,305.04 and carry the ledger to 335,815.03.
- Workbook recalculated in LibreOffice: no value differences. Memo is two pages and readable.
- Memo wording and advice compared with the supply agreement clauses: exceptions listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL FIGURES ARE AT 2/28/2026 UNLESS STATED.
   - The work **agrees**
2. 1. FROM THE STATEMENT, \$476,030.16<br>- ACH of 2/27, received by Rouge River 3/2: -106,464.02<br>- 5494773, paid under vendor 10957, cash sitting on account 20-55107: -661.16<br>- Two Beaubien Party Store invoices: -1,249.42 (704.04 and 545.38)<br>- Finance charge not valid: -1,589.12<br>- Nine duplicate invoices: -8,140.71<br>- Deposits overbilled: -15,889.20<br>- Sparkling water deposits not billed: +3,453.60<br>- Eight valid shortage claims not credited: -1,292.24<br>- Four shortages not yet claimed, still in time: -975.86<br>- 37 empties tickets from 2/24 to 2/27, normal five-day lag: -6,707.90<br>- Four empties tickets never credited: -681.10 (E482459 104.80, E482738 252.30, E482984 134.40, E483168 189.60)<br>- Ticket E483347 credited as 1,680 containers instead of 1,860: -18.00<br>= \$335,815.03
   - The work **agrees**
3. 2. FROM THE LEDGER, \$213,056.03 (all postings dated through 2/28)<br>- 2/13 ACH returned: +92,946.34<br>- 30 invoices for 2/27 and 2/28 deliveries posted in March: +37,733.98 (timing)<br>- Five received invoices never sent by EDI: +3,109.64 (925.14, 556.35, 590.63, 428.61, 608.91)<br>- 8000003143 keyed as 1,136.88 instead of 1,316.88: +180.00<br>- Six shortage debit memos withdrawn: +990.46<br>- Tier 2 debit memo DM40877 reversed: +9,148.50<br>- Empties ticket E483127 posted again as 0483127: +230.70<br>- Damage credit 7004507 not recorded: -87.84<br>- Valid finance charge: +59.39<br>- Nine duplicate invoices: -8,140.71<br>- Deposits overbilled: -15,889.20<br>- Sparkling water deposits not billed: +3,453.60<br>- Four shortages not yet claimed: -975.86<br>= \$335,815.03
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVE TOTALS, if the treatment is stated<br>- \$336,790.89: the four unclaimed shortages are listed as claims to file, not deducted.<br>- \$335,218.39: the two late shortages (\$596.64) are also deducted as a request.<br>- \$332,361.43: sparkling water deposits are disclosed but not added until billed.<br>- \$335,755.64: the whole finance charge is refused, with a reason. This affects the finance charge criterion only.<br>- \$356,391.34 is acceptable only if the duplicates (\$8,140.71) and net deposits (\$12,435.60) are both found and shown as a separate claim receivable from Rouge River.<br>Combinations of these are also acceptable.
   - The work **does not give this**: Alternative totals only; the work reaches the main figure, \$335,815.03.
5. 3. ROUGE RIVER'S PAST DUE, \$133,196.31, IS MADE UP OF<br>- Invoices in the returned ACH, before credits: 101,466.70<br>- Invoices due 2/27 and paid by the 2/27 ACH in transit: 19,079.50<br>- Five invoices never sent by EDI: 3,109.64 (not due until 3/25, 21 days after copies arrived 3/4)<br>- 5494773, already paid: 661.16<br>- Party store invoice 5496879: 704.04<br>- Three invoices on our own hold: 3,959.00<br>- Deductions: 2,567.76, of which 1,221.16 is owed<br>- Finance charge: 1,648.51
   - The work **agrees**
6. 4. REAL PAST DUE AND FRIDAY'S CATCH-UP PAYMENT<br>- Returned ACH net of its own credits 92,946.34, less four invoices since paid 3,016.46 = 89,929.88<br>- Three held invoices: 3,959.00 (897.04, 1,896.42, 1,165.54)<br>- Valid finance charge: 59.39<br>- Deductions we should not have taken: 990.46 + 230.70 = 1,221.16<br>= \$95,169.43 real past due at 2/28<br>- Tier 2 deduction taken in the 3/6 ACH: 9,148.50<br>= \$104,317.93 catch-up payment, on top of the regular weekly run<br>Section 6.3 of the agreement lets Beaubien deduct documented overbillings and shortages on written notice. If all are netted: less 4,993.45 (the other five duplicates, paid twice), less 130.80 (excess paid on the first four), less 12,435.60 net deposits, less 975.86 unclaimed shortages = \$85,782.22. Paying in full and asking for credits, or netting some or all, are all sound if explained. The money should go to the account ending 4471, which has already received the 2/20 payment.
   - The work **differs, and the work is right**: Uses statement's before-credits basis, then nets credits and duplicates openly; Friday differs only by \$180.00 and \$87.84 items.
7. 5. DUPLICATES (new number, store, amount; original, amount)<br>8000000147, 101, 601.60; 5497390, 565.60<br>8000000160, 125, 799.64; 5497436, 768.44<br>8000000172, 131, 875.13; 5497442, 842.73<br>8000000181, 140, 870.89; 5497456, 839.69<br>8000000210, 103, 881.77; 5497478, 867.37<br>8000000232, 129, 1,171.01; 5497528, 1,132.61<br>8000000277, 138, 1,068.75; 5497547, 1,027.95<br>8000000303, 108, 886.34; 5497570, 853.94<br>8000000334, 127, 985.58; 5497609, 942.38<br>The first four originals are in the returned ACH. The other five were paid twice on 2/20. Valid late-billed invoices match receiving tickets 5497495 (store 111), 5497540 (135), 5497603 (124) and 5497634 (136), which have no other invoice.
   - The work **agrees**
8. 6. DEPOSITS BY SKU, duplicates left out<br>10051 purified water 8,565.60; 10052 spring water 1,171.20; 10071 sports drink 1,764.00; 10072 sports drink 1,658.40; 10075 sports drink 258.00; 10081 sweet tea 2,472.00 (January 1,190.40, February 1,281.60). Total 15,889.20.<br>10061 sparkling lime -3,019.20; 10062 sparkling plain -434.40. Total -3,453.60.<br>Michigan law sets a 10-cent deposit on containers under one gallon of soft drinks, soda water, carbonated water and other carbonated soft drinks, beer and similar. Still water, sports drinks, juice and tea are outside it. Unsweet tea (10082) was rightly billed at zero. Sweet tea was probably wrong before January too, and March invoices will carry the same errors until item setup is fixed. Saying so is a plus.
   - The work **agrees**
9. 7. TIER 2 COUNT<br>Invoiced 12,198; duplicates -151; shortages in the event period -166 (8, 22, 12, 10, 26, 14, 12, 20, 24, 18); received on the five missing invoices +46; total 11,927. The 10 cases short on 2/5 were redelivered 2/6, so they count. Party store cases do not count.
   - The work **agrees**
10. 8. SHORTAGES<br>Valid and uncredited: DM40650 191.52, DM40664 177.84, DM40667 102.32, DM40682 149.16, DM40691 124.30, DM40705 179.06, DM40712 149.16, DM40724 218.88.<br>Not yet claimed (30 days from delivery): 8000001990 store 138, 248.60, by 3/12; 8000002092 store 150, 298.32, by 3/13; 8000002263 store 129, 223.74, by 3/15; 8000002748 store 116, 205.20, by 3/21.<br>Too late: 5497263 store 129, 273.46; 8000001326 store 114, 323.18.
   - The work **agrees**
11. 9. OTHER POINTS A STRONG ANSWER MAY RAISE<br>The same bank credit holds a second returned payment, \$4,318.75 to Motor City Pallet Exchange (code R03), which also needs fixing. Treasury should route returned ACH items to AP. The three held invoices should be released. 8000003143 should be corrected before Friday's run.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Returned payment. The ledger shows the 2/13 ACH as paid, and Caleb's email says it cleared on 2/17. The bank activity shows it went out on 2/17 and came back on 2/19 inside a two-item credit, identified only by trace number and code R02, posted to GL 1199. Lori's 1/28 email says the old account closed 2/10, and the ledger header shows the bank details were not changed until 2/18. A professional follows the trace number past the first bank line, adds the amount back, and uses the 30-day notice clause to refuse the finance charge on it.
- Deliveries billed twice. Nine January deliveries were billed under an old number and again under a new one dated 2/1. Both were posted and, outside the returned ACH, both were paid, so neither the statement nor our open items shows a problem. Amounts differ slightly because the new system charged wrong deposits, so a search for equal amounts fails. Matching store, items and cases, then checking for one receiving record, finds them. Four other 2/1 invoices look the same but are the only billing. Four of the originals sit in the returned ACH, so resending it whole pays them twice.
- Deposits. Both companies' books agree on these amounts, so ordinary matching never raises them. Michigan's 10-cent deposit covers carbonated drinks, not still water, sports drinks or iced tea. After the 2/1 system change still water and sports drinks were charged and sparkling water was not. Sweet tea was charged in both months, so comparing January with February misses it. A professional reports the error in both directions.
- Tier 2 allowance. Merchandising's debit memo uses invoiced cases (12,198). Removing only the duplicates leaves 12,047 and removing only the shortages leaves 12,032, so a partial check still supports the claim. With both removed and the five missing invoices added, the count is 11,927. The company cannot claim the shortages and count the same cases. The deduction already went out in the 3/6 ACH, which shows only in the March rows of the ledger.
- Shortage claims. Credit memo 7004418 is one lump sum whose description is cut off after two stores. It equals five of our January debit memos, which we also deducted. The later deductions on the statement look identical but are valid. One more claim was made good by a no-charge delivery the next day.
- Old item labelled timing. Caleb's January reconciliation carries 5494773 as timing for a second month, and treats the two party store invoices and five unsent invoices the same way. Timing items clear within weeks. The first was posted and paid under the fountain vendor number, which is on the second sheet of the ledger file.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Statement and ledger are both brought to the same correct balance owed at 2/28/2026. | Starts from \$476,030.16 (statement) and \$213,056.03 (ledger) and brings both to \$335,815.03 with no plug or unexplained difference. A total that differs only through a treatment listed under 'Acceptable alternative totals' in the answers also earns full marks. |
| c2 | 11 | Finds that the 2/13 ACH was returned unpaid, so the \$92,946.34 is still owed. | States that the 2/13 ACH (trace 072499150014485) left our bank on 2/17 and came back on 2/19 with code R02, meaning account closed. It is inside a two-item credit of \$97,265.09 sitting in GL 1199. Adds \$92,946.34 back to payables and corrects Caleb's claim that the payment cleared. |
| c3 | 9 | Does not resend the returned ACH whole, because four invoices in it were since paid. | Removes 5497390, 5497436, 5497442 and 5497456 (\$3,016.46) because they were paid on 2/20 under new numbers 8000000147, 8000000160, 8000000172 and 8000000181. The resend, before other items, is \$89,929.88. Deducting the same four duplicates elsewhere in the same payment also earns full marks. |
| c4 | 9 | Identifies the nine January deliveries billed twice, total \$8,140.71, and only those nine. | Lists nine invoices dated 2/1 that repeat deliveries already billed: 8000000147, 160, 172, 181, 210, 232, 277, 303 and 334, total \$8,140.71. Accepts 8000000229, 251, 329 and 361 as the only billing for real January deliveries. Crediting the nine original invoices instead (\$7,840.71), with the deposit error on the new ones claimed separately, is equivalent. |
| c5 | 9 | Finds deposits billed on drinks that carry no Michigan deposit, \$15,889.20 in total. | Says still water, sports drinks and iced tea carry no Michigan deposit. Lists SKUs 10051, 10052, 10071, 10072, 10075 and 10081, total \$15,889.20 with the nine duplicate invoices left out. Includes sweet tea (10081), wrong in January as well as February. If the duplicates were credited at the original invoices' amounts (\$7,840.71), \$16,279.20 or \$16,298.40 is right instead. |
| c6 | 6 | Tells Patricia that sparkling water deposits went unbilled, an error in our favor of \$3,453.60. | The memo says carbonated water does carry the deposit and Rouge River stopped billing it on 2/1 (SKUs 10061 and 10062), by \$3,453.60, or \$3,543.60 with the duplicates included. It nets this in the claim (net \$12,435.60) or says it will have to be paid. |
| c7 | 11 | Concludes the Tier 2 allowance was not earned and the \$9,148.50 debit memo must be reversed. | Recounts qualifying cases as 11,927, below 12,000: 12,198 invoiced, less 151 on duplicates, less 166 short, plus 46 on the five received invoices missing from the EDI file. Reverses DM40877 and says the \$9,148.50 was already deducted in the 3/6 ACH. |
| c8 | 6 | Sorts shortages into valid claims, claims to withdraw, and shortages not yet claimed. | Valid and uncredited: eight, \$1,292.24. Withdraw six, \$990.46: DM40621, 40627, 40631, 40638 and 40645 were already credited by credit memo 7004418 (\$866.16), and DM40695 was redelivered (\$124.30). Not yet claimed but in time: four, \$975.86, the first expiring 3/12. Too late: two, \$596.64. |
| c9 | 4 | Accepts \$59.39 of the \$1,648.51 finance charge and rejects the rest with the contract reason. | Accepts 1.5% on 5496304, 5496494 and 5496759, which were received but left on our own hold (\$59.39). Rejects \$1,589.12, mainly because Rouge River gave 13 days' notice before closing its old bank account and the agreement requires 30. |
| c10 | 5 | Resolves the eight statement invoices that are missing from the main vendor ledger. | Records five that stores received: 5497242, 5497266, 5497287, 5497331, 5497361, total \$3,109.64. Rejects two delivered to Beaubien Party Store, not our store: 5496879 and 8000002204, total \$1,249.42. Shows 5494773 (\$661.16) was paid under fountain vendor 10957 and sits as unapplied cash on account 20-55107. |
| c11 | 7 | Gives Patricia a correct real past due figure and a correct catch-up payment for Friday. | Real past due at 2/28 is \$95,169.43. The catch-up payment is \$104,317.93, which also repays the Tier 2 deduction taken 3/6. A lower payment is right if it nets only documented credits and shows the arithmetic, down to \$85,782.22. Allow \$1,500 either way. Adding the five received invoices (\$3,109.64, due 3/25) is also fine. |
| c12 | 4 | Handles the smaller reconciling items correctly: payment in transit, empties credits, late postings, keying error. | At least five of these six: 2/27 ACH in transit \$106,464.02; 30 invoices posted in March \$37,733.98; four empties tickets never credited \$681.10, kept apart from 37 in normal processing (\$6,707.90); ticket 483127 posted twice \$230.70; invoice 8000003143 keyed \$180.00 low; damage credit 7004507 for \$87.84 not recorded. |
| c13 | 3 | Separates our corrections from theirs and gives usable journal entries for ours. | Entries balance and use sensible accounts. They include at least: debit 1199 and credit 2010 for \$92,946.34; reversal of DM40877 (debit 5310, credit 2010, \$9,148.50); the five unrecorded invoices; and the withdrawn shortage memos. Corrections Rouge River must make are listed separately by document number. |
| c14 | 3 | The memo lets Patricia run the call from two pages or fewer. | Opens with the balance owed, the real past due and the payment. Then gives a short list of what to ask Earl for, and says plainly where we were wrong: the returned ACH, Tier 2, and the withdrawn claims. Its figures match the workbook. |

Fatal mistakes:

- Tells Patricia the 2/13 payment of \$92,946.34 reached Rouge River, or that Rouge River lost or misapplied it, so that she argues it on the call and the past due stays unpaid.
- Recommends paying Rouge River's full past due of \$133,196.31 or the full statement balance as billed.
- Forces the reconciliation to agree with a plug or an invented item presented as real.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
