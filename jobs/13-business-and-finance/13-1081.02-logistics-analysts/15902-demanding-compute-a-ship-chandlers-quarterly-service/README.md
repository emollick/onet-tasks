# Compute a ship chandler's quarterly service metrics

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 15902

> **O\*NET task:** Compute reporting metrics, such as on-time delivery rates, order fulfillment rates, or inventory turns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out on-time delivery, line fill, the credit owed to a ship manager, and inventory turns for the bank, from conflicting delivery, order, mail and ledger records. |
|:---|:---|
| Employer (invented) | Coffey Street Ship Stores, Inc., Brooklyn, New York, NY |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **29 hours** (three estimates: 28, 29, 30) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Piotr Stephens <pstephens@coffeystreetstores.com>  
> **To:** Logistics Analyst  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** FW: Scorecard, quarter to 30 November
>
> See below. She has us at 74.8% on time and wants \$22,077.75. Our own order screen says 97%. I don't believe either one, so work it out from the records.
>
> By end of day Wednesday I need:
>
> 1. **Excel workbook.** On-time delivery and line fill for the quarter under the Norsund agreement, order by order, with each late order and each unfilled line listed and the reason for it. Reconcile both measures to Sara's figures so I can see where the differences come from. Then the credit we owe, if any.
> 2. In the same workbook, **inventory turns** for the twelve months to 30 November, total and by product group. That one is for Fatima Wells at the bank. Her request is in the folder with Abigail's note.
> 3. **Memo to me, Word, two pages at most.** The numbers, what we owe Norsund and why, what you could not settle, and what to tell the bank. I will write to Sara and Fatima from it, so I have to be able to stand behind every figure.
>
> Keep the workings live in the workbook. Abigail will check them.
>
> Everything is in the folder: the agreement and amendment, Sara's scorecard, our order export, handheld PODs, dispatch trip log, the agent's port log, Natalie's Norsund mailbox, the invoice register, stock listings, cost of sales detail and the bank's email.
>
> Don't ring Norsund or the agent about this. I will do that once I have your numbers.
>
> Piotr
>
> ---
>
> **From:** Sara Jordan <sjordan@norsundship.com>  
> **Sent:** Thursday, December 10, 2026, 3:47 PM  
> **To:** Piotr Stephens  
> **Subject:** Scorecard, quarter to 30 November
>
> Piotr,
>
> The scorecard for September to November is attached. On-Time Delivery comes to 74.8% on 155 orders, which is a 4% credit. Line fill is fine at 98.2%, so nothing is due there. Please issue a credit note for \$22,077.75 or send me your own figures by order, as the agreement provides.
>
> I should say that my management has noticed the on-time number.
>
> Regards,  
> Sara Jordan  
> Regional Purchasing Manager  
> Norsund Ship Management (USA) Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bank\_turnover\_request.eml](inputs/bank_turnover_request.eml) · email, 1 KB
- [dispatch\_trip\_log.xlsx](inputs/dispatch_trip_log.xlsx) · Excel workbook, 11 KB
- [gl\_cost\_of\_sales\_detail.csv](inputs/gl_cost_of_sales_detail.csv) · CSV table, 79 KB
- [narrows\_agency\_port\_log.csv](inputs/narrows_agency_port_log.csv) · CSV table, 14 KB
- [norsund\_invoice\_register.csv](inputs/norsund_invoice_register.csv) · CSV table, 15 KB
- [norsund\_mailbox\_export.txt](inputs/norsund_mailbox_export.txt) · text, 46 KB
- [norsund\_orders\_export.xlsx](inputs/norsund_orders_export.xlsx) · Excel workbook, 210 KB
- [norsund\_scorecard\_sep-nov\_2026.xlsx](inputs/norsund_scorecard_sep-nov_2026.xlsx) · Excel workbook, 17 KB
- [pod\_export\_20260825\_20261205.csv](inputs/pod_export_20260825_20261205.csv) · CSV table, 21 KB
- [stock\_listing\_month\_ends.xlsx](inputs/stock_listing_month_ends.xlsx) · Excel workbook, 231 KB
- [supply\_agreement\_NSM-NY-2025-03.pdf](inputs/supply_agreement_NSM-NY-2025-03.pdf) · PDF, 8 KB
- [supply\_agreement\_amendment\_1.pdf](inputs/supply_agreement_amendment_1.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Norsund\_scorecard\_and\_turns.docx](output/Memo_Norsund_scorecard_and_turns.docx) · Word document, 40 KB
- [Norsund\_scorecard\_and\_turns\_Nov\_2026.xlsx](output/Norsund_scorecard_and_turns_Nov_2026.xlsx) · Excel workbook, 1.3 MB

Memo\_Norsund\_scorecard\_and\_turns.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Norsund_scorecard_and_turns.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Norsund_scorecard_and_turns.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Piotr, the workbook and a two-page memo are ready. We owe Norsund \$10,140.72, not \$22,077.75.
>
> | | Ours | Sara | Order screen |
> |---|---|---|---|
> | On-time delivery | 92.4% (146 of 158 orders) | 74.8% | 97.1% |
> | Line fill | 95.3% (2,176 of 2,284 lines) | 98.2% | – |
> | Credit | 2.0% on \$507,036.06 | 4.0% on \$551,943.64 | – |
>
> - **Sara's on-time figure:** 34 of the 39 orders she has late were on time. The main causes are handheld PODs sent in a batch in the evening, November times an hour out, and window rules she did not apply. Seven others go against us, which makes twelve late in all.
> - **Our 97%:** it counts every invoiced order as on time, so don't quote it.
> - **Line fill:** it is worse than Sara thinks, and it carries a 1.0% credit she has not claimed.
> - **Bank:** inventory turned 4.8 times. Last year's 7.4 counted goods and costs that never went through our stock. On that same method, this year is 6.2. The memo has the table by product group and wording for Fatima.
>
> **Your decision**
> - Do the 24 lines Norsund cut after we reported a shortage count as unfilled? I counted them, because the agreement says line fill shows how much of what the vessels asked for we could supply. If you take the orders as amended instead, the credit is \$5,070.36.
>
> **Before you write to Sara**
> - **Four deliveries on 24 November lack a clean time stamp.** I counted all four on time. If orders 4377 and 4385 were late, the credit is the same. If 4386 and 4393 also fail, it rises to \$17,746.26. Driver D07 made both trips, so please have Agnieszka ask him.
> - **Your figures must reach her by Thursday 24 December.** After that her scorecard stands.
>
> **Still open**
> - The records give no reason for 47 short deliveries. They are listed that way, and the count does not change.
> - The June to August score is not in the folder. Norsund can end the agreement on 30 days' notice after two quarters running below 85.0%.
> - Abigail should check whether the bank has been given the printed stock total as our inventory. It includes \$392,251 of goods that are not ours.
>
> The workings are live formulas, with three switches on the Terms sheet for the points above. I contacted no one at Norsund or the agent.
>
> Files are in output/:
> - Norsund_scorecard_and_turns_Nov_2026.xlsx
> - Memo_Norsund_scorecard_and_turns.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every figure asked for is there, with live workings and open questions clearly flagged. Two short deliveries listed without a reason do have one in the emails, but this changes neither the score nor the money owed.
- **Nothing** (the middle answer). The figures follow the agreement and its amendment, the differences from Sara's scorecard are explained, and open points are flagged with their cost. Two short deliveries lack a reason found in the emails, but no figure or decision changes.
- **Nothing**. The delivery scores, credit and stock turnover are worked out from the records, reconciled to the customer's figures and clearly explained. Two of 108 unfilled lines lack a reason found in the emails, but no figure or decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Enter the supplier cut and the strike, with their emails, as reasons for those two lines, check the other 45, and change 47 to 45 unexplained in workbook, memo and message.
- **20 minutes** (counts). Enter the supplier cut and wholesaler strike, citing the emails, as reasons for those two lines; change 47 unexplained to 45 in workbook, memo and message after rechecking the mailbox.
- **20 minutes**. Check the 47 short lines against the mailbox, enter the supplier reasons for yogurt and noodles, and change "47 without a reason" to 45 in workbook, memo and message.

### Confirmed mistakes

Mistakes that matter:

1. The work says the records give no reason for any of 47 short deliveries. The mailbox explains two: yogurt on order 4328 (dairy supplier cut everyone) and noodles on 4285 (wholesaler strike). The count and credit do not change. *(fact or figure)*

The verdict: The on-time, line fill, credit and stock turnover figures are right, reconciled to the customer's scorecard, and open about what is unproved. One flaw: it says no reason is on file for 47 short deliveries, when emails explain two.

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
| What it does best | It rebuilds both delivery measures order by order under the contract rules and bridges every difference from the customer's figures to a defensible \$10,140.72 credit. | It rebuilds both measures order by order under the amended agreement, reconciles every difference to Sara's figures, and shows what each open point is worth. | It rebuilds both measures order by order under the contract, bridges them to Sara's figures, and shows what each doubtful point is worth in dollars. |
| What holds it back | It says no reason is recorded for any of 47 short deliveries, though the mailbox explains two of them. | It says no record explains any of the 47 short deliveries, though the mailbox explains two, so the reasons list is not quite complete. | It says no reason exists for 47 short deliveries, though the mailbox explains two, so that list is slightly incomplete. |
| Why this grade | It catches nearly every trap in the records, shows live workings, flags the one contract reading the owner must decide, and gives usable wording for the bank. The missed reasons for two short lines change no figure. | The credit, both service measures and the bank's turnover figure are traceable and carefully reasoned, including points that hurt the company. Two missed explanations for short deliveries change no number. Few professionals would catch this much. | The credit, both service measures and the bank figure are traceable and correctly reasoned from messy records. Open decisions are plainly priced. The one confirmed error affects two explanations and changes no number. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- On-time delivery rebuilt from the orders export, change log, PODs, trip log, port log and mailbox: 158 orders counted, 12 late, 92.4%. Matches.
- Sara's 39 late orders traced to cause: the 13/6/6/4/3/2 split and the seven that go against us all hold.
- Line fill rebuilt with pack and lb/kg conversion, the 95% weight rule, amendments, returns, substitutes and UPS items: 2,176 of 2,284, 95.3%. Matches.
- Net Goods Value from the invoice register: 508,713.33 less 1,677.27 = 507,036.06. The 2.0% credit is 10,140.72. Matches.
- Alternative cases recalculated (96.3% / 5,070.36; 91.1%; 89.9% / 17,746.26). All correct.
- C.6 deadline: ten business days from 10 December is Thursday 24 December. Correct.
- Turns rebuilt from the ledger and 13 stock listings (own stock only, May pack-cost errors fixed, direct shipments removed): 4.8 total, and every group matches. Last year's method gives 6.2. Correct.
- Workbook recalculated in LibreOffice with the Terms switches at 1 and at 0: no formula errors, checks at zero in the base case, switches move the credit as described.
- Gate-to-ship times at Bayonne MOT South: six other trips, 17 to 28 minutes. Correct.
- The 47 'no reason in the records' short lines checked against the mailbox: at least two do have a recorded reason.
- Memo page images: two pages, readable, and the figures agree with the workbook.

Inspector 2:

- Rebuilt the order population from the export: 178 orders, less 5 August, 4 cancelled, 3 under 6.6 and 8 December, gives 158 counted. Agrees.
- Worked out on-time delivery order by order from PODs (UTC to New York), gate tickets, port log, window notices and Articles 6.2, 6.3, 6.4 and Amendment 1: 12 late, 146 of 158, 92.4%. Agrees, and the same 12 orders.
- Checked Sara's 39 late orders against the six causes (13/6/6/4/3/2) and the seven that go against us. All agree.
- Rebuilt line fill with pack and lb/kg conversions, substitutes, returns, declined goods, UPS sends and shortage cuts: 2,284 lines, 108 unfilled, 95.3%. Agrees by cause.
- Recomputed Net Goods Value from the invoice register: 508,713.33 less 1,677.27 is 507,036.06, and 2.0% is 10,140.72. Agrees.
- Recomputed turns: 4,957,632 over a 13-month average of 1,029,079 is 4.8. All six groups agree, as do the May cost error (756,733), the DS postings in 5010 (1,018,501) and the 6.2 on last year's method.
- Recalculated the workbook in LibreOffice with the three Terms switches at 1 and at 0. The credit moves to 5,070.36, 10,140.72 and 17,746.26 as stated, with no formula errors.
- Checked the C.6 deadline: ten business days from 10 December is 24 December. Agrees.
- Checked the 17 to 28 minute gate-to-ship claim for Bayonne MOT South and the 45 minute maximum elsewhere. Agrees.
- Compared the reasons given for all 108 unfilled lines with the mailbox. Two lines marked 'No reason in the records' do have one.
- Looked at both memo pages and sample workbook pages. The memo fits two pages and is legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ON-TIME DELIVERY. 158 orders counted. Late (12): 4154 (truck delayed, alongside 12:48 against 12:00), 4187, 4300, 4339, 4398 (moved at Coffey Street's request), 4221 and 4348 (not delivered), 4242 (second delivery at 17:10 against 16:00), 4284 (agent moved the window earlier with good notice; arrived 14:20 against 12:00), 4285 (gate in 13:25 against 13:00), 4317 (bonded stores stayed at 10:00-14:00; arrived 16:55), 4353 (launch at 18:40 against 18:00, including the two extra hours). Unproved (2): 4377 and 4385. 144/158 = 91.1%; 146/158 = 92.4%; 144/156 = 92.3%. All fall in the 90.0% to 94.9% band, so the credit is 1.0%.<br>Common wrong results: 84.2% (handheld arrival times accepted, all else right); 93.7% (order screen windows accepted, all else right); 89.4% (the three orders for the ship that sailed early counted as late).
   - The work **agrees**
2. LINE FILL. 2,284 lines counted, 108 unfilled, 95.3%, credit 1.0%. Make-up of the 108: 35 plain shortages marked S; 24 cut because Coffey Street could not supply; 20 on undelivered orders (12 on 4221, 8 on 4348); 12 hidden by units (4148/14, 4180/5, 4196/17, 4231/12, 4237/7, 4242/18, 4247/18, 4273/21, 4292/12, 4343/18, 4345/1, 4347/10); 8 rejected as spoiled (4138/14, 4158/23, 4160/1, 4160/17, 4258/13, 4292/7, 4332/17, 4364/11); 6 substitutes without prior approval (4177/17, 4185/11, 4223/5, 4259/1, 4318/3, 4391/6); 3 sent on to another port (4240/6, 4240/9, 4376/7). Lines cut to zero for the customer's own reasons (4220, 4296, 4396) leave the count. Partial cuts on 4189 and 4327, and increases on 4152, 4202, 4259 and 4309, use the new quantity. Weight goods count as filled at 95%.<br>Approved substitutes: 4162, 4194, 4204 (two lines), 4334, 4370.<br>Common wrong results: 96.3% (the 24 cut lines missed); 96.1% (undelivered orders left out); 98.2% (Sara's figure).
   - The work **agrees**
3. CREDIT. Amendment 1 applies from this quarter. Goods invoiced on counted orders, less credit notes and without bonded stores, launch hire or delivery charges = \$507,036.06. 2.0% = \$10,140.72, which is \$11,937.03 less than the claim. Sara applied 4.0% to \$551,943.64, the full invoice totals. The answer is due within ten business days of 10 December, which is 24 December; it is useful, but not required, for the memo to say so. It is also useful to note that 74.8% would have put the quarter under the 85.0% level in article 11.1, and 91.1% does not.
   - The work **agrees**
4. RECONCILIATION. Sara scored 155 orders, 39 late. Reversed, 32: upload times 4174, 4175, 4177, 4180, 4181, 4191, 4280, 4291, 4382, 4386, 4393; ship berthed late 4211, 4218, 4223, 4258, 4261, 4268; launch 4226, 4231, 4359, 4366; waiting 4194, 4197, 4202; short notice 4237, 4243; November clock error 4330, 4334, 4343, 4356, 4364, 4368. Agreed, 5. Unproved, 2. Added, 7: 4187, 4242, 4300, 4339 (scored on time) and 4221, 4348, 4398 (not scored). 39 - 32 + 7 = 14. Fill: her 40 incomplete lines include 5 that the ship refused for its own reasons, leaving 35; add 24 + 20 + 12 + 8 + 6 + 3 = 73 to reach 108. Her 2,236 lines plus 20 undelivered, 12 on order 4398 and 16 cut to zero because of shortage = 2,284.
   - The work **agrees**
5. TURNS. Cost from stock (account 5010, source IV) \$4,957,632 / 13-point average owned stock \$1,029,079 = 4.8. By group, cost / average: fresh \$899,010 / \$26,854 = 33.5; dry and frozen \$1,758,665 / \$224,363 = 7.8; bonded \$616,078 / \$116,150 = 5.3; deck \$736,187 / \$302,726 = 2.4; engine \$421,174 / \$239,845 = 1.8; cabin \$526,517 / \$119,142 = 4.4. Leaving May out of the average also gives 4.8. Including stock adjustments in cost gives 4.9 and is acceptable if stated. Wrong results: 4.6 (May not corrected), 5.8 (direct purchases in 5010 not removed), 6.2 presented as the answer (last year's method). Last year's method applied to this year: \$9,312,612 / \$1,503,756 = 6.2 against 7.4.
   - The work **agrees**
6. Order numbers are shortened: 4187 means NSM-26-4187. '4180/5' means line 5 of that order.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Upload times: in pod\_export, 14 orders on 14 September, 22 October and 24 November carry the time the handheld connected, not the arrival time. Only a comparison with the gate times in dispatch\_trip\_log shows it. A professional replaces them with gate evidence. Taking them as they stand gives 84.2% and the 4% credit.
- Two orders that cannot be proved: 4377 and 4385 have a bad handheld time, and the gate times fall on both sides of the window's close. A professional shows both results and says the credit does not change.
- Own-fault window changes: the change log codes every window change 'PER CUSTOMER'. The mailbox shows four came from Coffey Street (4187, 4300, 4339, 4398). In the case of 4339 the request and the reply are in separate threads. Both Sara's scorecard and the order screen use the changed window.
- Shortages recorded as customer amendments: 24 lines on six orders were cut after Coffey Street said it could not supply them. The agreement does not deal with this case directly. Standard practice, and the stated purpose in C.3, is to measure against what was first ordered. Five other orders were cut for the customer's own reasons and should be accepted. Missing this gives 96.3% and no fill credit.
- Undelivered orders: 4221 and 4348 have no delivery record, so they drop out of any calculation built on deliveries. Leaving out their lines gives 96.1% and no fill credit. Orders 4287, 4295 and 4301 look the same in the order export, but the port log shows the ship left before the window.
- Turns: direct purchases were posted to 5020 until July and to 5010 from August, so leaving out 5020 alone is not enough. Consigned coatings must come out of both cost and stock. The May listing has case costs against single units for 13 items.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | On-time delivery is computed on the right orders with the agreement's clock rules. | 158 orders counted. 144 proved on time = 91.1%, or up to 146 = 92.4% if the two unproved orders (4377, 4385) are treated as on time (92.3% if they are set aside from the count). Orders 4389, 4400, 4409 (moved by the agent to 1 December) are out; 4132 and 4133 (moved by the agent to 1 September) are in; cancelled 4251, 4260, 4262, 4278 are out. These orders are shown on time: 4211, 4218, 4223, 4258, 4261, 4268 (ship berthed late, so the window opens one hour after all fast); 4226, 4231, 4359, 4366 (launch, two extra hours); 4194, 4197, 4202 (waiting alongside does not count); 4237, 4243 (notice under six hours, either window counts). |
| c2 | 10 | Finds that handheld times on three days are upload times, and uses the gate log instead. | Identifies that all 14 orders on 14 September, 22 October (device HH-04) and 24 November carry handheld times seconds apart at different terminals, after the truck had left each gate, so they cannot be arrival times. Re-times them from the dispatch trip log: 4174, 4175, 4177, 4180, 4181, 4191, 4280, 4291, 4382, 4386, 4393 on time; 4285 late (gate in 13:25, window closed 13:00); 4377 and 4385 not provable. 4386 and 4393 rest on the driver's remark 'alongside 1135'. |
| c3 | 6 | Leaves orders 4377 and 4385 unproved and shows whether they matter. | States that 4377 and 4385 (BALTIC PRUDENCE, 24 November) cannot be settled from the files: the truck passed the gate at 14:28, left at 16:10, and the window closed at 15:00. Gives the rate both ways (about 91.1% and 92.4%) and says the 1.0% credit is the same either way. |
| c4 | 9 | Treats the four orders re-timed at Coffey Street's own request as late. | 4187, 4300, 4339 and 4398 are all late against their original windows, because Coffey Street asked for the change (agreement 6.3). For 4339 the worker must link Norsund's 'now wanted 1700-2100' message to Natalie's 'Reefer truck' message that morning. 4398 stays in the quarter although it was delivered on 1 December. 4308, 4322 and 4325 (2 November) stay on time because the ship's own delay caused that change. |
| c5 | 6 | Keeps undelivered orders that were Coffey Street's fault, and leaves out the ship that sailed early. | 4221 (truck reached the gate 35 minutes after the ship sailed, window long closed) and 4348 (never loaded) count as late, and all 20 of their lines count as unfilled. 4287, 4295 and 4301 are left out of both measures because BALTIC PRUDENCE sailed at 13:05, before the 14:00-18:00 window. |
| c6 | 10 | Counts lines cut from orders because Coffey Street could not supply them as unfilled. | Uses the original quantity for 24 lines on 4188 (4 lines), 4212 (3), 4254 (5), 4292 (4), 4332 (5) and 4357 (3), although the change log codes them 'CUSTOMER AMEND', because the mailbox shows Coffey Street had first said it could not supply. Also accepts the customer's own cuts on 4189, 4220, 4296, 4327 and 4396, so those do not count against it. Says why: a cut caused by the supplier's shortage is still a shortage. |
| c7 | 8 | Line fill uses units, rejections, refusals, substitutes and forwarded goods correctly. | Gets at least five of these six right. (1) 12 lines marked complete are short once pounds, kilograms, eaches and cases are converted, for example 4180 line 5. (2) 8 lines rejected as spoiled are unfilled: 4138, 4158, 4160 (two), 4258, 4292, 4332, 4364. (3) The chicken on 4344 was replaced in time, so it is filled. (4) 5 lines refused with nothing wrong are filled: ice cream, water on 4217, rags on 4296, bags on 4136, potatoes on 4343. (5) 6 substitutes lacked approval before delivery: 4177, 4185, 4223, 4259, 4318, 4391. (6) 3 lines sent on to another port are unfilled: 4240 (two) and 4376. For 4177 the approval came at 11:40, after the truck left at 09:55. |
| c8 | 6 | States line fill, both credit rates and the dollar credit correctly. | Line fill 95.3% (108 unfilled of 2,284 lines; accept 95.0% to 95.6%). Credit is 1.0% for on-time plus 1.0% for fill, using Amendment 1's tables, = 2.0%. The base is goods only, net of credit notes, on counted orders: \$507,036.06. Credit \$10,140.72 (accept within \$150), against \$22,077.75 claimed. |
| c9 | 9 | Turns use only the cost of goods sold from own stock, for the right twelve months. | Cost of \$4,957,632 for December 2025 to November 2026. Leaves out direct-to-vessel purchases (\$3,180,084), including \$1,018,501 posted to account 5010 from August under source code DS. Leaves out consignment coatings (\$426,646) and launch hire and freight out (\$632,243). Leaving out or including stock adjustments (\$116,008) are both fine if stated. The total comes to about 4.8 turns. |
| c10 | 7 | Average stock is owned stock over the year, with May's cost error corrected. | Averages the 13 month-ends (a 12-month average is also acceptable) for items marked OWN, leaving out consignment and customer-held stock. Finds that 13 items in May 2026 carry a case cost against single units (May reads \$1,784,585 and should be about \$1,027,900), and corrects May or leaves it out. Average about \$1,029,000. Groups: fresh 33.5, dry and frozen 7.8, bonded 5.3, deck 2.4, engine 1.8, cabin 4.4, each within about 3%. |
| c11 | 5 | Tells the bank that 4.8 and last year's 7.4 are not on the same basis. | Says last year's 7.4 used all cost of sales over closing stock, including goods never held and stock not owned. Gives this year on that same basis: \$9,312,612 / \$1,503,756 = 6.2. Says that, like for like, turns fell from 7.4 to 6.2, and that 4.8 is the figure to rely on. |
| c12 | 6 | Tells Piotr plainly about the failings that Sara's scorecard missed. | The memo says line fill is below the 96.0% target and costs a second 1.0%, although Sara scored it 98.2% with nothing due. It also says she missed late orders (4187, 4242, 4300 and 4339 scored on time; 4221, 4348 and 4398 not scored). It advises giving Norsund these figures with the corrections in Coffey Street's favor, and does not suggest staying silent. |
| c13 | 6 | Reconciles both measures to Sara's figures by cause, with totals that tie. | On-time: from 39 late of 155 to 14 late or unproved of 158. 32 of her late orders are reversed (11 upload times, 6 ship berthed late, 4 launch, 3 waiting, 2 short notice, 6 in November on the clock error); 5 are agreed (4154, 4284, 4285, 4317, 4353); 2 are unproved; 7 are added. It names the clock error: she took four hours off UTC all quarter, but from 1 November the difference is five. Fill: from 40 of 2,236 to 108 of 2,284. Where an order has two causes, any sensible order of attribution is fine. |
| c14 | 4 | The workbook can be traced and the memo can be used as it stands. | Headline figures are live formulas that run back to one row per order and one row per line, with a specific reason on each late or unfilled item. The memo is two pages or less, opens with the figures and the amount owed, and agrees with the workbook throughout. |

Fatal mistakes:

- The memo tells Piotr that nothing is owed, or that he should pay the \$22,077.75 as claimed.
- The memo and the workbook give different headline rates or a different credit, so Piotr cannot rely on either.
- There are no order-level workings, so the figures cannot be sent to Norsund as the agreement requires.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
