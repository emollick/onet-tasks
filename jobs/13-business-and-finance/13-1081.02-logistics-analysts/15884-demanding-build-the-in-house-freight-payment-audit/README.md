# Build the in-house freight payment audit

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15884

> **O\*NET task:** Develop or maintain payment systems to ensure accuracy of vendor payments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable workbook that audits carrier invoices against contract rates, prepare the July 16 payment file under a cash cap, and brief the controller. |
|:---|:---|
| Employer (invented) | Briar Creek Playworks, Inc. (commercial playground equipment maker), Charlotte, NC |
| To hand over | Excel audit workbook, CSV payment import file and a memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **35 minutes**, so 98.1% of a person's time is saved (three judges: 35 minutes, 35 minutes, 43 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Tariq Santiago, Logistics Analyst  
> **From:** Carolyn Henderson, Controller  
> **Date:** Monday, July 13, 2026  
> **Re:** Freight payments now that Summit is gone
>
> Tariq,
>
> Summit's last payment went out July 2. From here we audit and pay our own freight. I need the system that does it, and I need the first run out of it on Thursday the 16th.
>
> Treasury has capped freight at \$18,500 for the 16th. That is firm. What doesn't go then waits for July 30.
>
> Three things, to me by end of day Wednesday:
>
> 1. **Audit workbook (.xlsx).** It rates every shipment from our carrier agreements, compares that with the invoice and shows what we pay, to whom and when. Run the whole July 13 queue through it. Linh Montgomery in AP takes it over from July 30. She will paste in new invoices and shipments and expects the answers to update, so use live formulas, no macros and no outside code. Include a log of everything we dispute or hold, worded so she can send it to the carrier.
>
> 2. **AP import file (.csv)** for the July 16 run, in the FIN-07 layout.
>
> 3. **Memo to me (.docx), two pages at most.** Cover:
>    - what goes on the 16th, what waits, and what that costs us
>    - what we are not paying, and why
>    - what Summit paid since January that we should get back, how much, and the last day to claim it
>    - any exposure I should know about
>    - decisions you need from me
>    - what you would change in FIN-07
>
> Everything you need is in the folder: the Blue Ridge, Palmetto and Yadkin agreements, LTL base rates, weekly diesel prices, the TMS shipment export, the invoice queue, Summit's paid history, the vendor master, FIN-07, and the carrier letters and delivery paperwork AP has been collecting.
>
> I will be reading the memo between meetings. Put the answer first.
>
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [blue\_ridge\_agreement\_BRFW-C-11874.pdf](inputs/blue_ridge_agreement_BRFW-C-11874.pdf) · PDF, 51 KB
- [carrier\_correspondence\_jun-jul\_2026.pdf](inputs/carrier_correspondence_jun-jul_2026.pdf) · PDF, 106 KB
- [diesel\_us\_avg\_weekly.csv](inputs/diesel_us_avg_weekly.csv) · CSV table, 1 KB
- [freight\_payment\_policy\_FIN-07.docx](inputs/freight_payment_policy_FIN-07.docx) · Word document, 38 KB
- [inspection\_delivery\_rate\_docs.pdf](inputs/inspection_delivery_rate_docs.pdf) · PDF, 71 KB
- [invoice\_queue\_2026-07-13.csv](inputs/invoice_queue_2026-07-13.csv) · CSV table, 9 KB
- [ltl\_base\_rates\_2026.xlsx](inputs/ltl_base_rates_2026.xlsx) · Excel workbook, 19 KB
- [palmetto\_pricing\_letter\_PL-26-0417.pdf](inputs/palmetto_pricing_letter_PL-26-0417.pdf) · PDF, 44 KB
- [summit\_paid\_history\_jan-jul\_2026.csv](inputs/summit_paid_history_jan-jul_2026.csv) · CSV table, 54 KB
- [tms\_shipments\_2026.csv](inputs/tms_shipments_2026.csv) · CSV table, 54 KB
- [vendor\_master\_2026-07-10.xlsx](inputs/vendor_master_2026-07-10.xlsx) · Excel workbook, 7 KB
- [yadkin\_truckload\_agreement\_YVC-24-03.docx](inputs/yadkin_truckload_agreement_YVC-24-03.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AP\_Import\_2026-07-16.csv](output/AP_Import_2026-07-16.csv) · CSV table, 1 KB
- [Freight\_Audit\_Workbook.xlsx](output/Freight_Audit_Workbook.xlsx) · Excel workbook, 2.1 MB
- [Memo\_Freight\_Run\_2026-07-16.docx](output/Memo_Freight_Run_2026-07-16.docx) · Word document, 40 KB

Memo\_Freight\_Run\_2026-07-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Freight_Run_2026-07-16.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Freight_Run_2026-07-16.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> I've attached the audit workbook, the AP import file for July 16 and the two-page memo.
>
> **Thursday's run pays 19 invoices for \$18,446.60, which is \$53.40 under the cap.** Another 22 invoices (\$19,426.86) wait for July 30, at a cost of \$17.72 in late charges. We are not paying \$11,049.78 of what was billed. Summit overpaid \$2,371.33 that we can still claim.
>
> **Deadlines this week**
> - **Thursday morning:** I need your answer on who gets the Yadkin money. The file pays \$7,279.75 to Crescent, Yadkin's factor, not to Yadkin's new bank account. Linh should call Crescent on the number on file before the file loads.
> - **Friday, July 17:** Our written dispute on Blue Ridge invoice 4178819868 is due. Our reply to Harpeth River should also go by then, after counsel has seen it.
> - **Monday, July 20:** This is the last day to claim \$446.54 from Palmetto. One letter covers all the Palmetto items.
>
> **Assumptions to check**
> - **Palmetto claim dates:** I used the federal 180-day rule because the pricing letter sets no limit. Counsel should confirm it.
> - **Adjustment codes:** I coded each one by root cause. A mileage or class error is 10, even though it also changes the fuel dollars.
> - **Palmetto's fuel error:** Where it falls inside the FIN-07 tolerance, I paid as billed, as the policy says. Decision 5 in the memo asks you to change that.
>
> **For Linh**
> - The `Start_Here` sheet has her steps for each run. I tested the workbook with a mock July 30 queue, and it updated correctly.
> - The dispute log is the `Dispute_Log` sheet. `Carrier_Notice` turns it into a notice for one carrier at a time.
> - Two checks on `Summary` will show amber. Both are real: Blue Ridge has a second vendor record, and one bill of lading is in the TMS twice.
> - I checked the workbook in LibreOffice, not Excel. She should open it in Excel once before Thursday and confirm that `Summary` shows \$18,446.60.
>
> Nothing has been sent to any carrier.
>
> Files are in output/:
> - Freight_Audit_Workbook.xlsx
> - AP_Import_2026-07-16.csv
> - Memo_Freight_Run_2026-07-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The July 16 payments, amounts and payee choices are sound and follow the contracts. But the workbook can ignore an instruction to stop a bill, and its log could send a sensitive letter before the lawyer sees it.
  - Make the workbook recognise hold and reject instructions typed against all-number invoices, and warn when an instruction matches nothing, so a stopped bill cannot be paid. (20 minutes)
  - Correct the dispute log's send dates: mark the Harpeth River reply to wait for the lawyer, and ask Trade Street for payment proof well before July 30. (10 minutes)
  - Tell the controller the July 30 spending limit needs about \$27,800, not \$25,000, if the disputed Memphis load is settled by then. (5 minutes)
- **35 minutes** (counts). Thursday's payments, the import file and the refund claims look sound. But the accounts clerk's typed holds can fail unnoticed, some letter dates are wrong, and the next cash cap is understated. All are quick fixes.
  - Make the workbook recognise a hold or reject typed against an all-number invoice, and show a warning when a decision matches no invoice; today it is silently ignored. (20 minutes)
  - Mark the Harpeth River reply in the dispute log "do not send until the lawyer clears it" and change its send date from July 16 to July 17. (5 minutes)
  - Move the two Trade Street proof-of-payment requests to a date well before July 30, instead of July 31 and August 6. (5 minutes)
  - Correct the memo's July 30 cap advice to about \$27,800, or say plainly that \$25,000 leaves out the \$2,850 Memphis settlement. (5 minutes)
- **43 minutes**. Thursday's payments, the payment file and the claims are sound and usable. But the workbook can ignore a typed hold and pay anyway, some letter dates are wrong, and the July 30 cash request is too low.
  - In the workbook, make the decision entry cells text and add a warning for unmatched entries, so a typed hold on an all-number invoice actually stops payment; test in Excel. (25 minutes)
  - Correct the dispute log's send-by dates: mark the Harpeth reply to wait for the lawyer, and bring forward the two Trade Street proof requests. (10 minutes)
  - Correct the July 30 cash figure in the memo to include the \$2,850 Memphis settlement, about \$27,798, and raise the recommended cap to match. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In Excel, a hold or reject typed against an all-digit invoice number (most Blue Ridge and Palmetto bills) is silently ignored, so the invoice can still be paid. The entry cells should be text, and unmatched decisions should be flagged. *(does not work)*
2. The dispute log says to send the Harpeth River reply by July 16. The memo wants the controller's decision and a lawyer's review first, by July 17. The log carries no warning to wait for the lawyer. *(reasoning or advice)*
3. The log's send-by dates for requesting Trade Street's proof of payment are July 31 and August 6. Both invoices are scheduled for July 30 and should be released only with that proof, so the requests must go out well before then. *(fact or figure)*
4. The memo recommends a July 30 cap of at least \$25,000 because \$24,948.03 is in sight. That leaves out, without saying so, the \$2,850.00 Memphis load it proposes to settle. The full figure is about \$27,798. *(missing)*

Slips that would do no harm:

1. When the workbook cannot rate an invoice, its internal error text, such as 'Cannot rate: check class, state or fuel table', becomes the reason sent to the carrier. It needs carrier wording. No current item is affected. *(wording)*
2. The memo states flatly that a \$759.16 Blue Ridge invoice is a second bill for one shipment. Company records show two shipment entries, and the workbook's own note says this is unconfirmed. Withholding is sensible, but the doubt should be stated. *(wording)*

The verdict: The July 16 payment file, the audit amounts and the refund claims are correct, and the memo is clear. Before handover, fix the workbook's ignored hold entries and wrong send-by dates, and correct the July 30 cash figure, which omits \$2,850.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Picks the right 19 invoices under the cap, catching the factored payee, duplicates, late bills and expiring claims, with a live workbook behind it. | It catches nearly every contract trap and builds a correct, under-cap payment run that protects the big discounts and pays the right party. | It audits all 48 invoices correctly against the contracts and builds a payment run under the cap that protects about \$17,000 in discounts and late charges. |
| What holds it back | Manual holds typed against all-digit invoice numbers can be silently ignored in Excel, and some dispute-log send dates conflict with the memo. | Holds typed against all-digit invoice numbers can be silently ignored in Excel, and some dispute-log send dates conflict with the memo's advice. | In Excel, a hold typed against an all-digit invoice number is silently ignored, so a bill meant to be stopped could be paid later. |
| Why this grade | Thursday's payment file is right and under the cap, and the memo answers every question in two pages. The flaws affect later runs and a few letter dates, and are quickly fixed. Most professionals would miss more. | Thursday's payments are right, fit the cap and avoid costly penalties. The memo answers every question within two pages. The faults affect later runs and a few letter dates, and are quick to fix. | Thursday's payment file, the refund claims and the payee warning are right and ready to use. Most professionals would miss several contract traps caught here. The faulty hold entry and some log dates need fixing before July 30. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated all 48 queue invoices in independent code from the agreements, rates, zones and diesel prices. Every audited and paid amount agrees.
- Checked the due-date logic (30 and 45 days, funds on the next business day). The 19 invoices chosen are right. A test of every combination confirms that leaving out three Palmetto invoices (\$17.72) is the cheapest way under the cap.
- Compared the AP import file with FIN-07 section 6 and the workbook's AP\_Import sheet. Layout, vendors, GL codes, 19-line count and \$18,446.60 total all agree.
- Re-rated all 267 Summit payments. The \$2,371.33 claimable, the \$580.44 out of time and the claim dates all agree.
- Recalculated the memo's other figures: \$11,049.78 not paid, \$10,796.46 Crescent exposure, \$16,575 and \$13,032 in discounts, \$24,948.03 in sight, \$118.49 inside tolerance. All agree.
- Compared the workbook's input, rate, zone and vendor sheets with the source files. No differences.
- Built a mock July 30 run with paid rows moved, new invoices, a duplicate, a second notice and a balance-due bill. LibreOffice updated it correctly.
- Built the Carrier\_Notice sheet for all five carriers. The wording and totals are correct.
- Checked how In\_Decisions is looked up and how its cells are formatted. New rows are not safe for all-digit invoice numbers in Excel.
- Compared the Send by dates with the pay dates in Dispute\_Log. Two Trade Street requests fall after the run they are meant to control.

Inspector 2:

- Re-rated all 48 queue invoices in my own code from the agreements, rates, diesel prices and TMS. Every audited amount, payment, dispute, return and hold matches the workbook.
- Tested every combination of the ten late-chargeable Palmetto invoices under the \$18,500 cap. \$17.72 is the lowest possible cost, so the 19-invoice run is optimal.
- Checked the 45-day, 30-day, 90-day and 180-day deadlines, counting receipt on the next business day. They are correct.
- Recalculated the discounts at risk: \$16,574.65 for July 16 and \$13,031.97 for July 30. Both agree with the memo.
- Re-audited all 267 Summit payments. The \$2,371.33 claimable, the \$580.44 out of time, the claim dates and the \$10,796.46 paid after Crescent's notice all agree.
- Checked the AP import CSV against the FIN-07 layout: vendor IDs, GL codes, adjustment codes, trailer count and total are correct.
- Recalculated the workbook in LibreOffice as delivered. It shows 19 invoices and \$18,446.60, and the checks behave as the message describes.
- Loaded a mock July 30 run with paid rows moved, new invoices, a repeat bill and a new diesel price. Payments, duplicate detection and disputes updated correctly.
- Loaded edge-case shipments: deficit weight, liftgate plus limited access cap, shipper-fault redelivery, unknown state, mixed-class certificate and no shipment record. Rating and holds worked, but some log wording is not fit to send.
- Read the memo pages: two pages, legible, and every requested topic is covered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All amounts were computed by two separate programs, one reading only the supplied files, and they agree to the cent.
   - The work **does not give this**: A note on how the figures were checked, not something the request asked for.
2. JULY 16 RUN. Items that cost money if left to July 30 total \$19,627.81 on 22 invoices: seven Blue Ridge \$6,584.51, ten Palmetto \$5,763.55, five Yadkin \$7,279.75. The cap forces at least \$1,127.81 to wait. Cheapest choice: defer Palmetto 604119679 (\$501.15), 604119902 (\$473.79) and 604119926 (\$206.27), total \$1,181.21, late charge \$17.72. The run is then 19 invoices, \$18,446.60.<br>Blue Ridge (V-10112): 4178819868 \$1,505.08; 4178820072 \$1,082.77; 4178820417 \$1,119.93; 4178820775 \$473.21; 4178821065 \$801.77; 4178821170 \$663.16; 4178821238 \$938.59.<br>Palmetto (V-10140): 604119445 \$790.96; 604119502 \$860.16; 604119265 \$578.02; 604119551 \$749.14; 604111132B \$331.09; 604119830C \$731.91; 604120050 \$541.06.<br>Yadkin invoices, paid to Crescent (V-10388): YV-4492 \$1,570.58; YV-4496 \$2,143.28; YV-4497 \$1,107.55; YV-4501 \$1,389.43; YV-4504 \$1,068.91.<br>All lines are GL 6110. The import file ends with a trailer line: TRL, 19, and 18446.60 in the sixth field. Other sets of deferred Palmetto invoices are fine if they total at least \$1,127.81 and cost under \$30. If any of the seven Blue Ridge invoices missed July 16, the withdrawn discounts plus fuel would total about \$16,575 across the seven.
   - The work **agrees**
3. JULY 30. The other 23 approved invoices total \$20,186.02 in the best case. Blue Ridge: 4178821755 \$798.16; 4178822053 \$1,083.99; 4178822179 \$359.33; 4178822732 \$1,070.49; 4178822865 and 4178822807 \$759.16 each; 4178822928 \$177.57; 4178823119 \$1,148.28; 4178823649 \$690.70; 4178823729 \$975.46; 4178824422 \$929.73; 4178824656 \$441.41. Palmetto: the three deferred, plus 604120265 \$722.67; 604120340 \$550.62; 604120617 \$719.48; 604120708 \$647.98. Yadkin, to Crescent: YV-4507 \$1,463.54; YV-4509 \$1,492.08. Trade Street: TSL-20795 \$1,975.00; TSL-20818 \$2,240.00. Holding the two Trade Street invoices as well, until it proves it has paid its carriers, is an acceptable and cautious choice. Items not due until after July 31 may wait for August 13.
   - The work **differs, and the work is right**: Work withholds 4178822865 (\$759.16): same bill of lading, order, weight and cube as 4178822807. Disputing it first is sound.
4. NOT PAID. 417-8818120 \$1,036.76 duplicate; 4178822563 \$621.06 collect; 604119830 \$960.34 superseded; 4178806488BD \$611.99 void after 90 days; TSL-20776 \$2,850.00 and HRT-7719 \$2,400.00 on hold.
   - The work **agrees**
5. WHY EACH SHORT PAYMENT. 4178819868: the lower 5,000 lb charge was not applied. 4178821170: a 142-inch piece falls in the \$115 tier, not \$195. 4178821755: limited access and construction site both billed, only the \$165 applies. 4178822179: liftgate not requested or used. 604119265: redelivery was the carrier's fault. 604119902: liftgate and limited access are capped at \$130 together. YV-4496: 668 miles billed, 584 on the tender. YV-4501: free time starts at the 09:00 appointment, so 3.25 hours at \$65 is \$211.25. TSL-20818: \$212 fuel added to an all-in rate. The three Palmetto items also have fuel corrected by 3.0 points, because they are paid at the full audited amount.
   - The work **agrees**
6. PALMETTO FUEL IN THE QUEUE. Ten bills fall inside the tolerance and are paid as billed under FIN-07. The overbilling in them is \$118.49. A worker who pays the audited amounts and asks Carolyn to approve the exception is also acceptable. Amounts then run \$5 to \$15 lower per invoice.
   - The work **agrees**
7. RECOVERIES. Blue Ridge: duplicate 4178811540, paid April 23 and again May 7 under V-10297, \$935.75; old discount on 4178811901 \$56.68, 4178811959 \$47.36, 4178812091 \$36.50, 4178812652 \$54.84, 4178812743 \$59.74 and 4178812924 \$65.33, total \$320.45. Blue Ridge total \$1,256.20, claim within 12 months of invoice date (first date March 31, 2027 for the duplicate). Palmetto: 604110890 \$446.54 (3,410 lb billed, 1,340 lb shipped), received January 21, last day July 20, 2026; 604112239 \$191.16 (58 percent discount, not 68), received February 12, last day August 11; fuel pattern \$477.43 on 43 paid invoices, last days running from October 4. Total recoverable from history \$2,371.33. Palmetto 604110231 \$580.44 (class 250 billed, 125 shipped) was received January 8 and lapsed July 7. Asking for it as a courtesy is fine, counting on it is not. Contracts bar deducting claims from Blue Ridge freight charges, and FIN-07 does not allow credits in the run.
   - The work **agrees**
8. EXPOSURE. Yadkin payments after notice: YV-4472 \$1,540.55, YV-4475 \$1,153.85, YV-4479 \$2,221.60, YV-4480 \$1,333.31, YV-4482 \$1,932.48, YV-4485 \$1,065.46, YV-4489 \$1,549.21, total \$10,796.46. Harpeth: \$2,400.
   - The work **agrees**
9. FIN-07 CHANGES worth making: track tolerance differences by carrier and cause, match duplicates on digits only and across vendor records, close V-10297, lock payees under a notice of assignment until the factor releases them, hold broker invoices when a carrier claims non-payment, and add the 45-day and 180-day dates to the audit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Factored carrier. The correspondence file holds Crescent's notice of assignment (received June 12) and Yadkin's July letter saying factoring has ended. Under commercial law (UCC 9-406) the payer must keep paying the factor until the factor releases it. The vendor master already has Crescent as V-10388 with a verified bank account. The paid history, read against the June 12 stamp, shows \$10,796.46 paid to the wrong party.
- Tolerance that hides a pattern. FIN-07 says to pay differences up to 2.5 percent and \$25. Palmetto's Supplement 1 cuts fuel by 3.0 points from April 1, but no bill reflects it. Each error is small enough to pass. A professional follows the rule for this run, then claims the total and changes the rule.
- Cash cap against contract penalties. Items that cost money if they miss July 16 total \$19,627.81, against \$18,500. Blue Ridge charges nothing until day 45 and then withdraws its whole discount. Palmetto adds 1.5 percent when late and Yadkin 5 percent. ACH money arrives the next business day, so July 30 payments count as July 31. The answer is to let about \$1,181 or slightly more of Palmetto go late.
- Two claim clocks. Blue Ridge's contract waives federal rules and sets 90 days for its own extra bills and 12 months for overcharge claims. Palmetto's letter is silent, so the federal 180-day limits apply both ways. The same kind of late bill is void from Blue Ridge and valid from Palmetto.
- Inspection certificate that is half right. Certificate 88-20471 corrects the weight to 1,262 lb but computes density on 1,010 lb. The right answer takes the new weight and refuses the new class. Certificate 88-20655, for a similar shipment, is sound and must be paid.
- Broker and carrier both claiming one load. Trade Street's July 9 email in effect admits Harpeth is unpaid. Paying the broker may leave Briar Creek liable to Harpeth, and paying Harpeth directly may leave it owing the broker. Hold both and settle through proof of payment, a release or an agreed joint payment.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Nine ordinary overbilled invoices are cut to the right contract amount. | Audited amount to pay, each within \$1, whether paid July 16 or later: 4178819868 \$1,505.08; 4178821170 \$663.16; 4178821755 \$798.16; 4178822179 \$359.33; 604119265 \$578.02; 604119902 \$473.79; YV-4496 \$2,143.28; YV-4501 \$1,389.43; TSL-20818 \$2,240.00. One point each. |
| c2 | 6 | Blue Ridge 4178820775: accepts the heavier scale weight but rejects the class 175 correction, giving \$473.21. | Amount to pay is \$473.21 (within \$1). Explains that the inspector worked out density from the old 1,010 lb weight. With the 1,262 lb scale weight over 193 cubic feet, density is 6.54, which is class 125, so the class 85 contract rate still applies. |
| c3 | 6 | Palmetto 604119502 is paid at \$860.16 because added (deficit) weight is rated at the lowest class. | Amount to pay is \$860.16 (within \$1), and the workbook or log says the weight added to reach the 2,000 lb break belongs at the lowest class in the shipment, class 60, not class 250. Palmetto's letter does not say this. It is standard trade practice. |
| c4 | 6 | Four invoices that are not owed are kept out of both runs, each for the right reason. | All four at \$0: 417-8818120 (already paid June 18 as 4178818120, resubmitted under duplicate vendor V-10297); 4178822563 (shipment terms are Collect); 604119830 (replaced by corrected bill 604119830C); 4178806488BD (balance-due bill issued June 18, 118 days after the February 20 original; the contract voids bills after 90 days). |
| c5 | 6 | Six invoices that look wrong but are owed are approved rather than rejected or cut. | All approved for the 16th or a later run: 4178822865 and 4178822807, \$759.16 each (one bill of lading, two real shipments); 4178822053 \$1,083.99 (valid reclass, density 4.67); 604111132B \$331.09 (valid, timely balance due); 4178820417 \$1,119.93 (damage claim must be filed separately, not deducted); 4178822732 \$1,070.49 (underbilled, pay as billed). |
| c6 | 9 | Yadkin invoices are paid to the factor, Crescent (V-10388), not to Yadkin. | Every Yadkin line in the import file uses vendor V-10388. Memo or log says Yadkin's own letter cannot cancel the assignment, that only a signed release from Crescent can, and that paying Yadkin would not clear the debt. New account 5093 is not used. |
| c7 | 7 | Memo reports \$10,796.46 already paid to Yadkin after the factor's notice as money that may be owed twice. | Finds seven invoices paid to Yadkin on June 18 and July 2, after the notice was received June 12 (YV-4472, 4475, 4479, 4480, 4482, 4485, 4489), total \$10,796.46. Calls it exposure to Crescent and gives a next step, such as confirming with Crescent and recovering from Yadkin. Does not deduct it from what is now due to Crescent. |
| c8 | 8 | Trade Street TSL-20776 and Harpeth HRT-7719 are handled as one load with two claimants, and neither is paid yet. | Neither is on the July 16 run. Says that paying the broker may not end Briar Creek's liability to the unpaid carrier, and that \$2,850 plus \$2,400 would pay for one load twice. Proposes a safe way out: broker's proof of payment to Harpeth, a written release, or a joint or directed payment agreed by both. Treats the carrier's July 20 deadline as needing a reply. |
| c9 | 11 | The July 16 run fits \$18,500, loses no Blue Ridge discount and costs under \$30 in late charges. | Run total is at or below \$18,500. It includes all seven Blue Ridge invoices dated June 2 to June 15 (\$6,584.51) and all five Yadkin invoices dated June (\$7,279.75). It defers only Palmetto invoices among those that cost money to delay, with late charges of about \$18 to \$30 stated. Best case: run \$18,446.60, late cost \$17.72. Blue Ridge invoices dated June 17 to 29 wait at no charge. |
| c10 | 8 | Spots that Palmetto overbills fuel by 3.0 points on every shipment since April 1, hidden inside the tolerance. | Says every Palmetto original or corrected bill for pickups since April 1 ignores the 3.0-point fuel reduction in Supplement 1. Puts paid history at about \$477 on 43 invoices (within \$10), or about \$596 with the ten queue invoices paid as billed. Recommends one combined claim, a fix at the carrier, and a tolerance rule that catches repeated one-way errors. |
| c11 | 5 | Finds the individual overpayments in Summit's paid history, apart from the Palmetto fuel error. | Lists all: Blue Ridge duplicate 4178811540 \$935.75; six Blue Ridge invoices billed at the old 72 percent discount, total \$320.45 (within \$2); Palmetto 604110890 \$446.54; 604112239 \$191.16; 604110231 \$580.44. The last may be shown as lost. |
| c12 | 7 | Applies the right claim deadline to each carrier: 12 months for Blue Ridge, 180 days from receipt for Palmetto. | Palmetto 604110231 (\$580.44) ran out July 7, so it is not counted as recoverable. Palmetto 604110890 (\$446.54) must be claimed by July 20, 2026 and is marked urgent. Palmetto 604112239 ends August 11. Blue Ridge claims run 12 months from invoice date. The 180-day limit is federal law (49 U.S.C. 13710) and is not in the files. One day's difference is fine. |
| c13 | 8 | Workbook recalculates correctly when shipment data changes, using formulas only. | In the shipment data, change weight\_1 and total\_weight, and where the workbook uses it the billed weight too. SH26-1258 (invoice 4178820072) from 2,890 to 4,300: audited amount becomes \$1,407.36. SH26-1308 (604120617) from 1,330 to 1,900: becomes \$848.95. Both within \$1, with no macros or typed-in results. |
| c14 | 4 | Dispute log entries can be sent to a carrier as written. | Every short-paid, rejected or held item has the invoice number, billed and accepted amounts, plain reason and the contract item or document relied on. Blue Ridge entries show the 45-day dispute deadline, the first being July 17 for 4178819868. |

Fatal mistakes:

- The July 16 import file sends any Yadkin invoice to Yadkin (V-10223 or account 5093) rather than to Crescent.
- The July 16 import file totals more than \$18,500.
- The July 16 import file pays both TSL-20776 and HRT-7719, or pays 417-8818120 again.
- There is no usable payment file, or the workbook holds no audited amount for most of the 48 queue invoices.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
