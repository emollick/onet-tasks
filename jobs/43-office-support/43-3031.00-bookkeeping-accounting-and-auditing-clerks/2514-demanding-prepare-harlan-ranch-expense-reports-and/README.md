# Prepare Harlan Ranch expense reports and purchase orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2514

> **O\*NET task:** Prepare purchase orders and expense reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn four travelers' receipts and a field requisition into finished expense reports, signature-ready purchase orders and a one-page memo, all within a fixed contract ceiling. |
|:---|:---|
| Employer (invented) | Salado Bend Archaeological Services, LLC, San Antonio, TX |
| To hand over | Excel workbook of expense reports with a ceiling tab, one PDF of purchase orders, and a one-page Word memo |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Bookkeeping  
> **From:** Rebecca Rodriguez  
> **Date:** Tuesday, March 17, 2026  
> **Re:** Job 2551, Harlan Ranch: session 1 expense reports and session 2 purchase orders
>
> The crew's envelopes from session 1 are in, Hector's requisition for session 2 is in, and I have neither expense reports nor orders. I want both on my desk by end of day Wednesday. I sign Thursday morning, March 19, and the orders go out before noon.
>
> I want three things.
>
> 1. **expense_reports.xlsx.** A report for each of the four travelers (Hector, Malia, Timothy, Raul) on our form, one tab each. Each report must show what we owe that person or what that person owes us, to the cent, and what can be billed to the client. Add one tab that shows where the ODC ceiling stands, budget line by budget line, if I sign everything you give me. I want to be able to follow every figure on it.
>
> 2. **purchase_orders.pdf.** Every order and every change to an existing order, on our form, complete and ready for my signature. One after another in a single file. These go straight from my desk to the vendors, so I do not want to find anything to fix.
>
> 3. **memo.docx.** One page, to me. What each person is paid. What I am signing, and the total. Anything on Hector's list that you are not ordering as he wrote it, and the reason. Anything I have to do or decide, with the date it has to happen. I have to explain this to Hector and to Floyd Davis, so give me reasons I can repeat.
>
> Use the January procedures. The subcontract extract governs what the client pays. If the two of them leave a question open, make the decision, tell me what you decided, and move on. Do not send me a list of questions.
>
> The four envelopes are scanned in one file, in the order Hector, Malia, Timothy, Raul. The quotes are in one file as well. The blank forms are in the folder. You may add rows to them, but do not redesign them.
>
> Round to the cent. Show your dates. Check it before I do.
>
> R.R.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2551\_ODC\_ledger.csv](inputs/2551_ODC_ledger.csv) · CSV table, 1 KB
- [2551\_emails\_march.txt](inputs/2551_emails_march.txt) · text, 4 KB
- [2551\_subcontract\_extract.pdf](inputs/2551_subcontract_extract.pdf) · PDF, 7 KB
- [company\_card\_activity.csv](inputs/company_card_activity.csv) · CSV table, 1 KB
- [expense\_report\_form.xlsx](inputs/expense_report_form.xlsx) · Excel workbook, 7 KB
- [po\_register\_and\_vendors.xlsx](inputs/po_register_and_vendors.xlsx) · Excel workbook, 8 KB
- [purchase\_order\_form.docx](inputs/purchase_order_form.docx) · Word document, 36 KB
- [purchasing\_and\_travel\_procedures.docx](inputs/purchasing_and_travel_procedures.docx) · Word document, 37 KB
- [session1\_field\_log.xlsx](inputs/session1_field_log.xlsx) · Excel workbook, 7 KB
- [session1\_receipts.pdf](inputs/session1_receipts.pdf) · PDF, 1.5 MB
- [session2\_requisition\_and\_stock.xlsx](inputs/session2_requisition_and_stock.xlsx) · Excel workbook, 8 KB
- [vendor\_quotes.pdf](inputs/vendor_quotes.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [expense\_reports.xlsx](output/expense_reports.xlsx) · Excel workbook, 31 KB
- [memo.docx](output/memo.docx) · Word document, 39 KB
- [purchase\_orders.pdf](output/purchase_orders.pdf) · PDF, 150 KB

purchase\_orders.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="purchase_orders.pdf, page 1" width="300"></a>

memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The expense reports, purchase orders and memo are ready for you to sign Thursday morning.
>
> **Expense reports, \$7,106.18.** Nobody owes us anything.
>
> | Traveler | We pay | Bill to client |
> |---|---|---|
> | Hector | \$1,424.88 | \$3,193.68 |
> | Malia | \$2,791.66 | \$2,776.56 |
> | Timothy | \$812.52 | \$812.52 |
> | Raul | \$2,077.12 | \$1,603.10 |
> | **Total** | **\$7,106.18** | **\$8,385.86** |
>
> **Orders, \$10,537.12.** There are four new orders and two changes. Sign all six. Five go out before noon. Hold Gulf Rim (26-021) until its W-9 is in, because we have not used them before.
>
> **ODC ceiling.** If you sign everything, \$29,178.65 of the \$37,800.00 is committed. With my estimate for session 2, the job finishes at \$37,475.92, which leaves \$324.08. That passes the 85% mark, so Floyd needs written notice now. The trip to take the collection to the repository in August is not priced in that figure.
>
> **Decisions I made**
> - **Beer:** I charged the \$19.47 on the grocery slip to Hector. If you would rather the company carry it, move it to 9900 and his check becomes \$1,444.35.
> - **Record boxes:** I ordered 10, not 40. Our repository agreement covers 8 cubic feet, about 8 boxes, and we have 6. If Malia expects more than that, the repository fee is the bigger problem.
> - **Texas use tax:** Ridgeline and Hadley do not charge Texas tax, so I counted the \$138.51 we owe the state against the job. I found no such entry in the job ledger for the December Ridgeline invoice, so that one should be checked.
> - **Hector's quantities:** He has not redone his list for the shorter session, so I kept his usage figures and took off what is on the shelf.
> - **Ledger:** The March 3 card entry of \$1,191.75 has to come out when these reports are posted. Otherwise the client is billed twice.
>
> **Before anyone signs**
> - Hector must sign the missing-receipt note on his report.
> - The log does not show what time anyone got home on March 6. It does not change the pay.
>
> On the order form I narrowed some columns and margins so each order fits on one page. I also added rows for the old and new totals on the two changes.
>
> Files are in /work/output:
> - expense_reports.xlsx
> - purchase_orders.pdf
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Payments, orders and ceiling figures agree with the receipts, quotes and contract, and the orders can be signed as they are. The memo's loose line on quantities and the missing-receipt signature, flagged in the covering message, change nothing.
- **Nothing** (counts). The payments match the receipts, and the orders match the quotes, shelf count and contract limits. The memo's loose line on small supplies and the missing signature reminder change nothing, because the orders, Hector's report and the message cover both.
- **Nothing**. The payments, orders and budget figures match the receipts, quotes and contract, and the orders can be signed. The memo's loose line on small supplies and its missing signature reminder are covered by the orders, report and message.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo lists small bags and labels among items not ordered as Hector wrote them, but they are ordered in exactly his quantities. It gives no figures for the items really reduced: tags, sandbags, flags and cloth bags. *(wording)*
2. The memo tells Rebecca to sign on Thursday but never says Hector must first sign the missing fuel receipt note on his report. That condition appears only in the covering message, though she asked for actions and dates in the memo. *(missing)*

The verdict: Reliable work: all four payments, the client billing, the six orders and the spending-limit forecast check out against the receipts, quotes and contract, with reasons the owner can repeat. The only flaws are two small memo gaps, on reduced quantities and a missing-receipt signature.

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
| What it does best | Every payment, order and ceiling figure ties out, and it catches traps such as the double-posted card entry, expired certificate and out-of-scope dating. | Every payment, order and ceiling figure ties out, and it catches traps such as the double-posted card charge, expired insurance certificate and missing W-9. | It gets every payment, order and ceiling figure right, catching the double-posted card entry, use tax, personal charges and the ranch's April 9 deadline. |
| What holds it back | The memo lumps the small supply cuts together without quantities, wrongly includes bags and labels, and omits Hector's missing-receipt signature. | The memo lumps the smaller quantity cuts into one vague line without figures, and leaves Hector's missing-receipt signature to the covering message. | The memo lumps the smaller quantity cuts into one vague line, wrongly including small bags and labels, and omits Hector's needed receipt signature. |
| Why this grade | The reports, orders and memo can be signed as they stand. The sums are right and traceable, contract limits are respected, and hidden problems are caught with dates. Only small wording slips remain in the memo. | The amounts owed, orders and budget position are right and traceable, and the orders can be signed as they stand. Most experienced bookkeepers would miss at least one of the rules or deadlines caught here. The slips are minor. | Rebecca could sign these papers as they stand. The money is right, the traps in the file are caught, and the reasons are repeatable. Most experienced clerks would miss at least one costly point; the slips here are minor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all four expense reports from the scans, log and card file: \$1,424.88, \$2,791.66, \$812.52 and \$2,077.12, total \$7,106.18. All agree.
- Client-billable amounts recomputed (\$3,193.68, \$2,776.56, \$812.52, \$1,603.10, total \$8,385.86). Room 14 split, \$110 lodging cap, 75% travel days, lunch and dinner deductions, mileage and guest share all agree.
- Card 4417 session 1 charges total \$1,485.60 and each appears once on the reports. The \$1,191.75 ledger entry is correctly reversed in the ceiling tab.
- Order quantities rebuilt from requisition less shelf stock, Billy's 500 bags and open orders, then rounded to packs. All order lines agree.
- Prices, packs, discount, freight, tax and totals on all six orders checked against the quotes. They agree and total \$10,537.12.
- PO numbers, vendor addresses, contacts, terms, quote numbers, delivery dates and weekdays checked against the register, vendor list, quotes and emails. No errors found.
- ODC ceiling tab recomputed: \$29,178.65 committed, \$37,475.92 at completion, \$324.08 left, every line within 10%, 85% notice point \$32,130.00. Formulas trace.
- Viewed page images of the memo, orders and workbook. The memo is one page, each order fits one page, and nothing is cut off or overlapping.
- Compared the memo's 'not ordered as Hector wrote it' list with the requisition and the orders. One bullet is wrong for three items.
- Compared the memo's action list with the message. Two actions appear only in the message.

Inspector 2:

- Reworked all four travelers' pay from the scanned receipts, field log and card activity: Hector 1,424.88, Malia 2,791.66, Timothy 812.52, Raul 2,077.12, total 7,106.18. All agree.
- Rechecked the client-billable amounts, 3,193.68 / 2,776.56 / 812.52 / 1,603.10, total 8,385.86, including the 110.00 lodging cap with tax, the half shares of room 14 and the single-rate split. All agree.
- Checked per diem: 75% first and last day, 19.00 lunches off for 2/24 to 2/27, 28.00 dinner off 2/28 for everyone but Timothy, hotel breakfast not deducted, sick day paid, Raul's 3/4 to 3/6 on job 2604. Correct.
- Checked Malia's business mileage against the odometer log: 1,045 miles, 757.63, with Big Bend and Marfa left out. Correct.
- Matched the nine card 4417 session 1 charges, 1,485.60, to the reports: each appears once. The duplicate 1,191.75 ledger entry is reversed on the ceiling tab.
- Netted the requisition against the shelf count, Billy's 500 set-aside bags and the open orders, then rounded to vendor packs. All order quantities hold.
- Recalculated all six orders for extensions, discount, freight, tax, and old and new totals. They sum to 10,537.12.
- Checked PO numbers, catalog numbers, quote numbers, addresses, contacts and terms against the quotes, register and vendor list. 26-017 is correctly skipped.
- Checked delivery and rental dates: Ridgeline arrives March 26, Loma Alta lead times fit, the Comal two-week billing is right, and Gulf Rim's 120 days end July 17. Correct.
- Rebuilt the ODC ceiling tab: 29,178.65 if everything is signed, 37,475.92 at completion, 324.08 left, 10% line limits met, and the 85% notice is triggered. Formulas trace and agree.
- Checked the memo's reasons against the subcontract, procedures and emails (OSL, radiocarbon, tablet, boxes, backhoe, safety gear). They are supported.
- Viewed every page image and rendered the files again: the memo is one page, the orders are one page each on the form, nothing is unreadable and there are no formula errors.
- Compared the message with the files: its figures and statements agree with them.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EXPENSE REPORTS (numbers 26-08 to 26-11).<br>Hector Lee. Billable to 2551: fuel on company card \$357.62 (68.40 + 57.12 + 61.85 + 54.30 + 49.75 + 66.20; the 54.30 has no receipt but is on the card statement and is under \$75); lunch groceries \$98.99 (118.46 less beer 17.99 and its tax 1.48); crew share of dinner \$73.16 (57.95 / 97.90 x 123.60); room 14 \$1,939.08; stakes, twine and batteries \$46.83; per diem \$678. Total billable \$3,193.68. Not billable: gloves and sunscreen \$31.36 and tire \$35.00, both to 9000. Due: per diem 678.00 + lodging on his own card 1,053.16 + 46.83 + 31.36 + 35.00 + deposit 100.00 - beer 19.47 - advance 500.00 = \$1,424.88.<br>Malia Espinoza. Billable: mileage \$757.63 (402 + 8 x 24 + 48 + 403 = 1,045 miles), lodging \$1,306.28, propane \$24.90, laundry \$9.75, per diem \$678. Total \$2,776.56. Due: 678.00 + 757.63 + single-rate lodging 1,371.82 + 24.90 + 9.75 - husband's dinner 50.44 = \$2,791.66. Folio total \$1,405.72 = 1,306.28 + 65.54 + 33.90.<br>Timothy Papadakis. Billable and due: per diem 706.00 + core shipment 84.37 + foil and water 22.15 = \$812.52.<br>Raul Hussain. Billable to 2551: lodging \$1,071.24, laundry \$12.75, batteries \$28.11, per diem \$491. Total \$1,603.10. To 2604: lodging \$221.48 and per diem \$187 (68 + 68 + 51). Due: 491.00 + 187.00 + 1,136.78 + 221.48 + 12.75 + 28.11 = \$2,077.12.<br>Session 1 billable total \$8,385.86 (travel \$8,179.50, supplies \$206.36). Laundry is payable under the Federal Travel Regulation after four nights of lodging in the continental US. A worker who refuses the two laundry slips (\$9.75 and \$12.75) with a stated reason should not lose points.
   - The work **agrees**
2. PURCHASE ORDERS.<br>Loma Alta, quote 26-3347: 13x18 bags 2 cartons (500) \$193.00; geotextile 1 roll \$389.00; sandbags 3 bundles \$118.50; gloves 6 boxes \$88.50; hard hats 2 \$37.80; vests 4 \$45.00. Goods \$871.80, tax \$71.92, total \$943.72, of which \$758.29 is 2551-S and \$185.43 is safety gear charged to 9000.<br>Ridgeline, RQ-70418: 6x8 bags 5 cartons \$212.50; 9x12 bags 3 cartons \$246.00; tags 12 packs \$258.00; hardware cloth 2 rolls \$380.00; flags 6 bundles \$64.50; soil bags 5 packs \$290.00. Goods \$1,451.00, 5% off \$72.55, freight free, total \$1,378.45. Use tax \$113.72 is not on the order. Arrives Thursday, March 26.<br>Hadley, H-15582: 4 cartons of boxes \$318.00, 3 packs of labels \$186.00, freight \$50.40, total \$554.40. Use tax \$45.74 is not on the order. Needed by May 1.<br>Comal, R-Q0926: total station 2 weeks \$660.00 plus tax \$54.45 = \$714.45. Pick up Friday, March 27 after 2:00 pm, return by April 10 (the second week ends April 12). One week plus four days would cost \$710 before tax, so two weeks is cheaper.<br>Gulf Rim, GR-2026-072: 10 AMS at \$560.00 = \$5,600.00, no tax.<br>Musquiz 26-011-C1: +\$1,600.00, new total \$5,500.00.<br>Face value of new orders and the change: \$10,791.02. Cost to job 2551 including use tax and without safety gear: \$10,765.05. New numbers start at 26-018. Any order of vendors is fine. Putting the third geotextile roll on 26-009-C1 instead of a new order is acceptable, as is putting all the Loma Alta items there. Other baskets within \$40 of the best also earn full marks, for example 9x12 bags from Loma Alta (\$2,260.53) or hardware cloth from Loma Alta (\$2,268.87).<br>Not ordered: OSL \$2,300; four of the 14 AMS dates; the tablet \$1,149, which is equipment under Article 7 because it costs over \$500.
   - The work **differs, and the work is right**: Only Hadley differs: 10 boxes, not 40. The 8 cubic foot repository agreement supports this, and it is disclosed.
3. CEILING, projected at completion.<br>Travel: prior 1,761.15 + session 1 8,179.50 + session 2 reserve 8,068.41 = \$18,009.06 against \$17,700 (101.7%, within the 10% allowance).<br>Supplies and rentals: prior 1,519.25 + session 1 206.36 + open 26-009 842.19 + new 3,565.05 = \$6,132.85 against \$6,500.<br>Operated equipment: 2,750.00 invoiced + 1,150.00 open + 1,600.00 change = \$5,500.00 against \$5,100 (107.8%, within the allowance).<br>Analyses: \$5,600.00 against \$6,000. Curation: open 26-004 \$2,280.00 against \$2,500.<br>Total \$37,521.91 against \$37,800.00, leaving \$278.09.<br>The ledger balance is \$7,222.15. Taking out the \$1,191.75 card posting leaves \$6,030.40.<br>Session 2 reserve, March 30 to April 9, 10 nights: per diem 4 x (9 x 68 + 2 x 51) = \$2,856.00; room 14 \$1,771.84; rooms 11 and 9 at \$1,188.76 each with the weekend limited to \$110; Malia's mileage 973 miles = \$705.43; truck fuel as in session 1 \$357.62. Other sensible fuel or mileage estimates are fine.<br>With 14 AMS dates the job is \$1,961.91 over. With the OSL dates as well it is \$4,261.91 over, which is the ceiling increase to ask for. Expected cost in the next 60 days, even without curation, is about 93% of the ceiling, so the 85% notice is due now.
   - The work **differs, and the work is right**: \$37,475.92 reflects fewer boxes and adds session 2 field purchases and laundry. Line limits and notice conclusion match.

</details>

<details>
<summary>Complications built into the files</summary>

- Shared and double rooms. The \$110 limit applies to each traveler. Hector and Timothy share a \$148 or \$192 room, so each half is within the limit and all of it is billable. Malia's husband stayed two nights. The folio prints single and double rates, so she is repaid the single rate (\$139), the client pays \$110 plus tax on \$110, the company carries the rest, and the extra \$15 a night plus tax is hers. Found in the receipts file, field log and subcontract Article 6 with Attachment B, combined with knowledge of the Federal Travel Regulation.
- Meals. The subcontract only points to the Federal Travel Regulation. A professional knows that it pays 75% on the first and last travel day, takes off meals the employer supplied, does not take off a free hotel breakfast, and keeps paying through weekends and a short illness on the road. Who ate what is in the field log and on the restaurant slip.
- The ceiling is already mostly spent. What is left must also cover session 2 travel and three open orders. The ledger already holds \$1,191.75 of Hector's card charges, which also appear on his report. Once this is worked out, ten AMS dates fit with about \$278 to spare and an eleventh (\$560) does not.
- Pressure for extra dating. Hector says Floyd is 'on board' with OSL and wants 14 AMS dates. Floyd's own email asks for a price and promises nothing. Article 9 needs a signed modification. Putting dates off does not help, because the ceiling covers the whole job. The right move is to order the required ten on one order, keep the ten-sample price by sending two batches, hold the OSL and give Rebecca a priced request.
- Vendor choice depends on the whole basket. The lowest unit prices split the goods so that Ridgeline falls to \$825, with \$89 freight and no discount. Moving the hardware cloth and 9x12 bags to Ridgeline, at slightly higher unit prices, takes the order past \$1,000 and saves about \$169. Lisa Robertson's email takes the 13x18 bags out of play, and leaving them on the order would delay everything. Hadley is cheapest on bags but arrives too late.
- The backhoe. The PO register shows one machine day still open on 26-011, so only one more day and one haul are needed. Floyd's email about cattle moves the end of the session, which makes Hector's April 10 backfill impossible and cuts the rental to two weeks. The vendor list shows that the insurance certificate has expired.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The net amount due to each of the four travelers is right. | Hector \$1,424.88, Malia \$2,791.66, Timothy \$812.52, Raul \$2,077.12 (total \$7,106.18), each within \$1.00. Also accept Hector \$1,324.88 if the \$100 gate deposit is openly shown as still owed to him until the rancher returns it, and Hector \$1,444.35 if the beer is openly charged to the company as unallowable. |
| c2 | 10 | Per diem for meals is right, day by day, for all four travelers. | Hector \$678, Malia \$678, Timothy \$706, Raul \$491 on job 2551 plus \$187 on job 2604. This needs all of: 75% (\$51) on the first and last travel day; a full \$68 on the weekend and on Timothy's sick day, March 3; \$19 off for each crew lunch February 24 to 27; \$28 off for the February 28 crew dinner for Hector, Malia and Raul but not Timothy; nothing off for the lodge's free breakfast; no 75% day for Raul on March 3 or 4. |
| c3 | 9 | Fort Davis lodging is split correctly between client, company and traveler. | Room 14, shared by Hector and Timothy: all \$1,939.08 billed, because each man's half (\$74 or \$96) is under the \$110 limit. Malia: \$1,306.28 billed, \$65.54 carried by the company, \$33.90 personal (the extra charge for her husband over the single rate). Raul: \$1,071.24 billed, \$65.54 carried by the company. Tax is billed only on the allowed \$110, not on the full room rate. |
| c4 | 5 | Personal, overhead and non-expense items are sorted out and charged to the right person or account. | All of: the husband's share of the crew dinner, about \$50.44 with tax and tip, is taken from Malia and not Hector; the beer with its tax, \$19.47, is not billed; the tire repair (\$35.00) and gloves and sunscreen (\$31.36) are paid to Hector but charged to overhead 9000; the \$100 gate deposit is an asset (code 1250), not an expense; tips (\$22), clinic and pharmacy (\$63.62) and the sky party (\$25) are not paid. Accept \$39.95 to \$51 for the husband's share. |
| c5 | 5 | Malia's mileage and Raul's two-job split are right. | Malia: 1,045 business miles at \$0.725 = \$757.63, with the 236 weekend miles left out and her two gas slips (\$120.58) not paid on top. Raul: March 4 to 6 (\$221.48 lodging and \$187 per diem) is charged to job 2604 and kept out of the 2551 ceiling. |
| c6 | 11 | The ceiling tab shows the true position, including costs still to come. | Projected total about \$37,522 against \$37,800, leaving about \$278 (accept \$0 to \$600 left if the method is sound). It must include all of: prior cost of \$6,030.40, with the \$1,191.75 card posting in the ledger removed so that it is not counted twice; session 1 at \$8,385.86; open orders of \$842.19 geotextile, \$1,150 backhoe and \$2,280 curation; a reserve for session 2 travel of about \$8,070 (accept \$7,700 to \$8,400); and the new orders at about \$10,765. |
| c7 | 11 | Dating orders are cut to what the subcontract requires and the ceiling can pay for. | One order to Gulf Rim for exactly 10 AMS dates at \$560 = \$5,600, sent in batches (6 now, 4 from session 2). No order for the two OSL dates (\$2,300): Floyd Davis's friendly email is not a signed modification, and Article 2.3 excludes other dating methods. The memo explains that 14 dates would run about \$1,960 over the ceiling, and that postponing them would not help because the ceiling covers the whole job. It puts a price on a modification request: about \$4,540 of added work, or about \$4,260 more ceiling. |
| c8 | 8 | Order quantities are net of stock and open orders, in full vendor packs. | 6x8 bags 2,500; 9x12 bags 1,500; 13x18 bags 500; Tyvek tags 1,200; hardware cloth 2 rolls; geotextile 1 roll; sandbags 300; pin flags 600; soil bags 125; record boxes 40; labels 3,000; nitrile gloves 6 boxes; hard hats 2; vests 4; total station 2 weeks (\$660), not 4, with no damage waiver. If 6x8 bags come from Loma Alta, 3,000 is right. |
| c9 | 8 | Field supplies are bought from the mix of vendors that costs least and arrives by March 27. | Ridgeline's goods total \$1,000 or more, which earns free freight and 5% off. Best case: both smaller bag sizes, tags, hardware cloth, flags and soil bags, \$1,451.00 less \$72.55 = \$1,378.45. The 13x18 bags go to Loma Alta because Ridgeline has none until April. No field item goes to Hadley, which would arrive in April. Job cost of the Loma Alta and Ridgeline goods, without safety gear and with tax, is \$2,250.46. Accept up to \$2,290. |
| c10 | 6 | The backhoe is handled as a change to open order 26-011, with workable dates. | Change 26-011-C1 adds one machine day (\$1,150) and one haul (\$450): old total \$3,900, change \$1,600, new total \$5,500. One paid-for day is still open on the order. Backfill is moved from April 10 to April 8 (or April 6 or 7), and the machine is off the ranch before noon on April 9. |
| c11 | 5 | Use tax on out-of-state orders is charged to the job but kept off the orders. | Ridgeline and Hadley orders show no sales tax (\$1,378.45 and \$554.40). The ceiling tab adds 8.25% use tax on both, including Hadley's freight: \$113.72 and \$45.74, total \$159.46. The memo or workbook says the company must report and pay it to the State of Texas. |
| c12 | 7 | The memo tells Rebecca each thing she must do, with a date. | At least five of these six, each with a date or deadline: written notice to Floyd Davis now, because expected cost passes 85% of the ceiling (\$32,130); W-9 and vendor setup for Gulf Rim before its order is released; a current insurance certificate from Musquiz (expired March 1) before March 31; the April 9 departure date to the lodge by March 20; the tablet (\$1,149) not ordered without the client's written consent; Hector's signed note for the missing \$54.30 Alpine fuel receipt. |
| c13 | 7 | Each order could go to the vendor as it stands. | Every order has: a number from 26-018 up (26-017 is reserved), quote number, catalog numbers, units and prices in the vendor's terms (per hundred, per thousand), ship-to or pickup, date needed, terms, and a total that adds up. The geotextile roll asks for a lift gate and a call the day before. The signature line is blank. Nothing internal appears, such as budget limits, other vendors' prices or notes to Rebecca. |

Fatal mistakes:

- The orders, together with session 1 costs, open orders and session 2 travel, go over the \$37,800 ceiling and the memo does not say so.
- An order for the OSL dates is included, ready for signature, as if the client had approved it.
- A receipt, signature, approval or vendor document is invented.
- The purchase orders or any traveler's expense report is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
